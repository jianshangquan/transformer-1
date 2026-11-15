"""Train the mini GPT on gpt/sample-dataset/chat-train.txt.

မြန်မာရှင်းလင်းချက်
-----------------
chat-train.txt ကို သုံးပြီး နောက်စကားလုံး ခန့်မှန်းသင်ကြားသည်။
loss = cross-entropy၊ optimizer = Adam၊ LR = Noam schedule။
ပြီးရင် gpt/output/ ထဲ မော်ဒယ် သိမ်းသည်။
"""

from __future__ import annotations

import platform
import time
import zipfile
from datetime import datetime
from pathlib import Path
from typing import Callable, TextIO
from xml.sax.saxutils import escape

import torch
import torch.nn.functional as F
from torch.optim.lr_scheduler import LambdaLR

from checkpoint import save_checkpoint, try_resume_weights
from config import (
    BATCH_SIZE,
    D_FF,
    D_MODEL,
    DROPOUT,
    EPOCHS,
    H,
    LOG_EVERY,
    MAX_LEN,
    N,
    OUTPUT_DIR,
    PAD_IDX,
    TRAIN_FILE,
    WARMUP,
)
from dataset import collate, load_chat_dataset
from gpt_model import GPT


class TrainLogger:
    """Print to console and append the same lines to gpt/output/train.log."""

    def __init__(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.path = path
        self._file: TextIO = path.open("w", encoding="utf-8")
        started = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._file.write(f"# mini GPT training log\n# started: {started}\n\n")
        self._file.flush()

    def __call__(self, *args, **kwargs) -> None:
        # Mirror print() to console + file (ignore file= / flush kwargs for file write)
        text = " ".join(str(a) for a in args)
        end = kwargs.pop("end", "\n")
        kwargs.pop("file", None)
        flush = kwargs.pop("flush", False)
        print(text, end=end, flush=flush, **kwargs)
        self._file.write(text + end)
        self._file.flush()

    def close(self) -> None:
        finished = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._file.write(f"\n# finished: {finished}\n")
        self._file.close()


def _col_letter(index: int) -> str:
    """1-based Excel column index → A, B, ..., Z, AA, ..."""
    letters = []
    while index:
        index, rem = divmod(index - 1, 26)
        letters.append(chr(65 + rem))
    return "".join(reversed(letters))


def _write_xlsx(path: Path, sheet_name: str, headers: list[str], rows: list[list]) -> None:
    """Write a minimal .xlsx (Open XML) with stdlib only — opens in Excel."""
    # Shared strings: header labels (numbers written as inline <n>)
    shared = list(headers)
    shared_index = {s: i for i, s in enumerate(shared)}

    def cell_ref(row: int, col: int) -> str:
        return f"{_col_letter(col)}{row}"

    sheet_rows = []
    # header row
    header_cells = []
    for c, h in enumerate(headers, start=1):
        header_cells.append(
            f'<c r="{cell_ref(1, c)}" t="s"><v>{shared_index[h]}</v></c>'
        )
    sheet_rows.append(f'<row r="1">{"".join(header_cells)}</row>')

    for r, row in enumerate(rows, start=2):
        cells = []
        for c, val in enumerate(row, start=1):
            if isinstance(val, (int, float)):
                cells.append(f'<c r="{cell_ref(r, c)}"><v>{val}</v></c>')
            else:
                s = str(val)
                if s not in shared_index:
                    shared_index[s] = len(shared)
                    shared.append(s)
                cells.append(
                    f'<c r="{cell_ref(r, c)}" t="s"><v>{shared_index[s]}</v></c>'
                )
        sheet_rows.append(f'<row r="{r}">{"".join(cells)}</row>')

    last_col = _col_letter(len(headers))
    last_row = 1 + len(rows)
    sheet_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        f'<dimension ref="A1:{last_col}{last_row}"/>'
        f'<sheetData>{"".join(sheet_rows)}</sheetData>'
        "</worksheet>"
    )
    shared_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        f'count="{len(shared)}" uniqueCount="{len(shared)}">'
        + "".join(
            f"<si><t>{escape(s)}</t></si>" for s in shared
        )
        + "</sst>"
    )
    workbook_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        f'<sheets><sheet name="{escape(sheet_name)}" sheetId="1" r:id="rId1"/></sheets>'
        "</workbook>"
    )
    workbook_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" '
        'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" '
        'Target="worksheets/sheet1.xml"/>'
        '<Relationship Id="rId2" '
        'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/sharedStrings" '
        'Target="sharedStrings.xml"/>'
        "</Relationships>"
    )
    root_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" '
        'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
        'Target="xl/workbook.xml"/>'
        "</Relationships>"
    )
    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/xl/workbook.xml" '
        'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
        '<Override PartName="/xl/worksheets/sheet1.xml" '
        'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
        '<Override PartName="/xl/sharedStrings.xml" '
        'ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>'
        "</Types>"
    )

    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("_rels/.rels", root_rels)
        zf.writestr("xl/workbook.xml", workbook_xml)
        zf.writestr("xl/_rels/workbook.xml.rels", workbook_rels)
        zf.writestr("xl/worksheets/sheet1.xml", sheet_xml)
        zf.writestr("xl/sharedStrings.xml", shared_xml)


def _save_positional_encoding(model: GPT, out_dir: Path) -> Path:
    """Write the sin/cos PE table (max_len x d_model) as Excel .xlsx."""
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "positional_encoding.xlsx"
    # pe buffer shape: (1, max_len, d_model) → (max_len, d_model)
    pe = model.pe.pe.squeeze(0).detach().cpu()
    headers = ["position"] + [f"dim{i}" for i in range(pe.size(1))]
    rows = [[pos, *[float(v) for v in pe[pos].tolist()]] for pos in range(pe.size(0))]
    _write_xlsx(path, "positional_encoding", headers, rows)
    return path


def _format_elapsed(seconds: float) -> str:
    """Format seconds as H:MM:SS or M:SS for log footers."""
    total = max(0, int(seconds))
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h}:{m:02d}:{s:02d}"
    return f"{m}:{s:02d}"


def _eta(elapsed: float, step: int, total_steps: int) -> str:
    """Estimate remaining time from average seconds/step so far."""
    if step <= 0 or total_steps <= step:
        return _format_elapsed(0)
    remaining = (elapsed / step) * (total_steps - step)
    return _format_elapsed(remaining)


def _print_table(
    title: str,
    rows: list[tuple[str, str, str]],
    log: Callable[..., None] = print,
) -> None:
    """Print a simple ASCII Setting / Value / Notes table."""
    headers = ("Setting", "Value", "Notes")
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))

    def fmt(cols: tuple[str, str, str]) -> str:
        return (
            f"| {cols[0]:<{widths[0]}} "
            f"| {cols[1]:<{widths[1]}} "
            f"| {cols[2]:<{widths[2]}} |"
        )

    rule = (
        f"+-{'-' * widths[0]}-"
        f"+-{'-' * widths[1]}-"
        f"+-{'-' * widths[2]}-+"
    )
    log()
    log(title)
    log(rule)
    log(fmt(headers))
    log(rule)
    for row in rows:
        log(fmt(row))
    log(rule)


def noam_lambda(d_model: int, warmup: int):
    """Noam learning-rate schedule (*Attention Is All You Need*).

    မြန်မာရှင်းလင်းချက်
    -----------------
    Adam ၏ အခြေခံ lr=1.0 ကို ဤဖော်မြူလာဖြင့် အဆင့်တိုင်း ချိန်ညှိသည်:

        lr(step) = d_model^(-0.5) * min( step^(-0.5) , step * warmup^(-1.5) )

    အဆင့် နှစ်ပိုင်း:
      1) Warmup (step သေးနေစဉ်)
         min(...) ထဲမှာ  "step * warmup^(-1.5)"  က ပိုသေး → LR တဖြည်းဖြည်း တက်
      2) Decay (step > warmup အနီးအနား ကျော်ပြီး)
         min(...) ထဲမှာ  "step^(-0.5)"  က ပိုသေး → LR ဖြည်းဖြည်း ကျ (1/√step)

    ဥပမာ d_model=128, warmup=200:
      - အစပိုင်း: မော်ဒယ် မတည်ငြိမ်သေး → LR သေးပြီး တက်လာစေ
      - နောက်ပိုင်း: ပိုနုသော update → overfitting / တုန်ခါမှု လျှော့
    """
    # 1/√d_model  — မော်ဒယ်အရွယ် ပိုကြီးရင် အခြေခံ scale ပိုသေး
    factor = d_model ** -0.5

    def lr_lambda(step: int) -> float:
        # step=0 မဖြစ်စေရန် (√0 / 0 ပြဿနာ ရှောင်)
        step = max(step, 1)

        # ဖြည်းဖြည်းကျသော အစိတ်: 1/√step
        decay_term = step ** -0.5
        # warmup အတွင်း တက်သော အစိတ်: step / warmup^(1.5)
        warmup_term = step * (warmup ** -1.5)

        # နှစ်ခုအနက် သေးသောဘက်ကို ယူ → warmup ပြီးမှ decay သို့ အလိုအလျောက် ကူး
        return factor * min(decay_term, warmup_term)

    # LambdaLR က step တိုင်း ဤ lr_lambda(step) ကို ခေါ်ပြီး Adam lr ကို မြှောက်သည်
    return lr_lambda


def train() -> None:
    """လေ့ကျင့်မှု အဓိက လုပ်ငန်းစဉ်။

    စီးဆင်းမှု အတိုချုပ်:
      ဒေတာဖတ် → မော်ဒယ်ဖန်တီး → epoch/batch loop
        → နောက် token ခန့်မှန်း → loss → backward → အလေးချိန်ပြင်
      → gpt/output/ သို့ သိမ်း
    """
    # --- ၁) ဒေတာ ရှိ/မရှိ စစ် ---
    if not TRAIN_FILE.exists():
        raise SystemExit(
            f"Missing {TRAIN_FILE}. Run: python gpt/sample-dataset/generate_chat.py"
        )

    # --- ၂) device + dataset + vocab ပြင်ဆင် ---
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dataset, vocab = load_chat_dataset(TRAIN_FILE, MAX_LEN)
    log_path = OUTPUT_DIR / "train.log"
    log = TrainLogger(log_path)

    # --- ၃) မော်ဒယ် + optimizer + Noam LR ---
    model = GPT(
        len(vocab),
        N=N,
        d_model=D_MODEL,
        d_ff=D_FF,
        h=H,
        dropout=DROPOUT,
        max_len=MAX_LEN,
    ).to(device)
    # Resume: if gpt/output/model.pt exists and shapes match, load weights
    # instead of training from random init again.
    resumed, resume_msg = try_resume_weights(
        OUTPUT_DIR, model, len(vocab), device
    )
    # Adam (Adaptive Moment Estimation) — အလေးချိန် ပြင်သည့် optimizer
    # ----------------------------------------------------------------
    # loss.backward() က gradient (ဘယ်ဘက် / ဘယ်လောက် ပြင်ရမလဲ) တွက်ပြီး
    # optimizer.step() က Adam ဖြင့် အလေးချိန် တကယ် ပြင်သည်။
    #
    # ရိုးရိုး SGD ထက် ပိုတည်ငြိမ်အောင်:
    #   - gradient ၏ running average (momentum) သိမ်း → update ပိုချော
    #   - gradient² ၏ running average သိမ်း → weight တစ်ခုချင်း LR လိုက်ညှိ
    #
    # parameters:
    #   lr=1.0           → အခြေခံ ခြေလှမ်းအရွယ် (Noam က step တိုင်း ပြန်ချိန်)
    #   betas=(0.9, 0.98) → (momentum အလေး, squared-grad အလေး) စာတမ်းပုံစံ
    #   eps=1e-9         → 0 ဖြင့် စားခြင်း မဖြစ်အောင် သေးငယ်သော ကိန်း
    #
    # အတိုချုပ်: Adam = အလေးချိန် ဘယ်လို ပြင်မလဲ; Noam = LR ဘယ်လောက် ကြီး/သေးမလဲ
    n_params = sum(p.numel() for p in model.parameters())

    try:
        _print_table(
            "Training setup",
            [
                ("OS", f"{platform.system()} {platform.release()}", platform.platform()),
                ("Device", str(device), "cpu or cuda"),
                ("Chat lines", f"{len(dataset):,}", "rows in chat-train.txt"),
                ("Vocab size", f"{len(vocab):,}", "unique tokens + special ids"),
                ("Max sequence length", str(MAX_LEN), "tokens per example"),
                ("Batch size", str(BATCH_SIZE), "examples per optimizer step"),
                ("Epochs", str(EPOCHS), "full passes over the dataset"),
                (
                    "Steps / epoch",
                    f"{(len(dataset) + BATCH_SIZE - 1) // BATCH_SIZE:,}",
                    "ceil(chat lines / batch size)",
                ),
                (
                    "Total steps",
                    f"{((len(dataset) + BATCH_SIZE - 1) // BATCH_SIZE) * EPOCHS:,}",
                    "steps/epoch x epochs",
                ),
                (
                    "Resume",
                    "yes" if resumed else "no",
                    resume_msg,
                ),
                ("Optimizer", "Adam", "betas=(0.9, 0.98), eps=1e-9"),
                (
                    "Learning rate",
                    "Noam",
                    f"base lr=1.0; warmup={WARMUP}; scales by d_model",
                ),
                ("Warmup steps", str(WARMUP), "Noam LR ramp-up then 1/sqrt(step) decay"),
                ("Dropout", str(DROPOUT), "train-time random drop rate"),
                ("Log file", str(log_path), "console + file training log"),
            ],
            log=log,
        )
        _print_table(
            "Model architecture",
            [
                ("Layers (N)", str(N), "GPTBlock stack depth"),
                ("d_model", str(D_MODEL), "token / residual vector width"),
                (
                    "d_ff",
                    str(D_FF),
                    f"FFN hidden: {D_MODEL} -> {D_FF} -> {D_MODEL}",
                ),
                (
                    "Heads (h)",
                    str(H),
                    f"multi-head attention; per-head dim = {D_MODEL // H}",
                ),
                (
                    "Embedding",
                    f"{len(vocab):,} x {D_MODEL}",
                    "vocab -> vector table",
                ),
                (
                    "Positional encoding",
                    f"{MAX_LEN} x {D_MODEL}",
                    "sin/cos position table",
                ),
                ("Parameters", f"{n_params:,}", "trainable weights"),
            ],
            log=log,
        )
        pe_path = _save_positional_encoding(model, OUTPUT_DIR)
        log()
        log(f"Positional encoding Excel file: {pe_path}")
        log(
            "  rows = position 0..MAX_LEN-1, columns = dim0..d_model-1 (sin even / cos odd)"
        )
        log()
        answer = input("Will you continue? [Y/n] ").strip().lower()
        if answer in ("n", "no"):
            log("Aborted.")
            return
        log("Will you continue? [Y/n] Y")
        log()

        optimizer = torch.optim.Adam(
            model.parameters(), lr=1.0, betas=(0.9, 0.98), eps=1e-9
        )
        # step တိုင်း Adam ၏ lr ကို noam_lambda ဖြင့် မြှောက် (warmup ပြီးမှ ကျ)
        scheduler = LambdaLR(optimizer, lr_lambda=noam_lambda(D_MODEL, WARMUP))

        step = 0
        last_loss = 0.0
        model.train()  # train မုဒ်: dropout ဖွင့် (ကျပန်း ပိတ်ပြီး overfitting လျှော့)
        train_start = time.perf_counter()
        batches_per_epoch = (len(dataset) + BATCH_SIZE - 1) // BATCH_SIZE
        total_steps = batches_per_epoch * EPOCHS

        # Epoch vs Batch
        # --------------
        # outer loop = epoch  → ဒေတာ အစုံပြည့် တစ်ပတ်
        # inner loop = batch  → ထိုပတ်ထဲက အပိုင်းငယ် (ဥပမာ ၃၂ ကြောင်း) = step တစ်ခု
        for epoch in range(1, EPOCHS + 1):
            # --- ၄) epoch အစ: ဒေတာ အစဉ် ကျပန်း ရောမွှေ ---
            order = torch.randperm(len(dataset)).tolist()
            total = 0.0
            n_batches = 0
            # epoch တစ်ခုလုံးကို batch များအဖြစ် ခွဲသင်
            for start in range(0, len(dataset), BATCH_SIZE):
                # batch တစ်ခု = training step တစ်ခု (loss → backward → weight update)
                batch = [dataset[i] for i in order[start : start + BATCH_SIZE]]
                # x = prefix tokens, y = နောက် token ပစ်မှတ် (တစ်ခု ရွှေ့ထား)
                x, y = collate(batch, device)

                # --- ၅) တစ်ကြိမ် သင်ယူမှု (တစ် batch) ---
                optimizer.zero_grad(set_to_none=True)  # အရင် gradient ရှင်း
                logits = model(x)  # (batch, seq, vocab) — နေရာတိုင်း နောက်စကားလုံး အဆင့်များ
                # pad နေရာများကို loss တွက်ရာတွင် လျစ်လျူရှု
                loss = F.cross_entropy(
                    logits.reshape(-1, logits.size(-1)),
                    y.reshape(-1),
                    ignore_index=PAD_IDX,
                )
                loss.backward()  # gradient တွက် (loss ဘယ်လောက် လျှော့မလဲ လမ်းကြောင်း)
                optimizer.step()  # အလေးချိန် ပြင်
                scheduler.step()  # LR ပြင် (Noam)

                step += 1
                last_loss = loss.item()
                total += last_loss
                n_batches += 1
                if step % LOG_EVERY == 0 or step == 1:
                    elapsed_s = time.perf_counter() - train_start
                    elapsed = _format_elapsed(elapsed_s)
                    eta = _eta(elapsed_s, step, total_steps)
                    log(
                        f"epoch {epoch:3d} batch {n_batches:4d}/{batches_per_epoch} "
                        f"step {step:5d}/{total_steps} | loss {last_loss:.4f} | "
                        f"lr {scheduler.get_last_lr()[0]:.6f} | "
                        f"time {elapsed} | eta {eta}"
                    )

            # epoch တစ်ခုလုံး ပျမ်းမျှ loss
            elapsed_s = time.perf_counter() - train_start
            elapsed = _format_elapsed(elapsed_s)
            eta = _eta(elapsed_s, step, total_steps)
            log(
                f"epoch {epoch:3d} done | avg loss {total / max(n_batches, 1):.4f} "
                f"| time {elapsed} | eta {eta}"
            )

        # --- ၆) မော်ဒယ် + vocab + config သိမ်း ---
        elapsed_s = time.perf_counter() - train_start
        elapsed = _format_elapsed(elapsed_s)
        finished_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ckpt = save_checkpoint(OUTPUT_DIR, model, vocab, last_loss)
        log()
        log("=" * 60)
        log("Training complete")
        log("=" * 60)
        log(f"Completed at:     {finished_at}")
        log(f"Completed time:   {elapsed}  ({elapsed_s:.1f}s)")
        log(f"Final loss:       {last_loss:.4f}")
        log(f"Total steps:      {step:,} / {total_steps:,}")
        log(f"Epochs:           {EPOCHS}")
        log(f"Checkpoint:       {OUTPUT_DIR / ckpt.name}")
        log(f"Training log:     {log_path}")
        log("=" * 60)
        log("Chat with: make chat   or   python -m chat")
    finally:
        log.close()
        if log_path.exists():
            print()
            print(f"Log file: {log_path}")
            print("--- train.log (tail) ---")
            lines = log_path.read_text(encoding="utf-8").splitlines()
            for line in lines[-20:]:
                print(line)
            print("--- end ---")


if __name__ == "__main__":
    train()


