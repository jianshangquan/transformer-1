"""Train the mini GPT on gpt/sample-dataset/chat-train.txt.

မြန်မာရှင်းလင်းချက်
-----------------
chat-train.txt ကို သုံးပြီး နောက်စကားလုံး ခန့်မှန်းသင်ကြားသည်။
loss = cross-entropy၊ optimizer = Adam၊ LR = Noam schedule။
ပြီးရင် gpt/output/ ထဲ မော်ဒယ် သိမ်းသည်။
"""

from __future__ import annotations

import torch
import torch.nn.functional as F
from torch.optim.lr_scheduler import LambdaLR

from checkpoint import save_checkpoint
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


def noam_lambda(d_model: int, warmup: int):
    """Attention Is All You Need စာတမ်းမှ Noam learning-rate အချိန်ဇယား။

    အစပိုင်း warmup အတွင်း LR တက်၊ ပြီးမှ ဖြည်းဖြည်း ကျသည်။
    """
    factor = d_model ** -0.5

    def lr_lambda(step: int) -> float:
        step = max(step, 1)
        return factor * min(step ** -0.5, step * warmup ** -1.5)

    return lr_lambda


def train() -> None:
    """လေ့ကျင့်မှု အဓိက လုပ်ငန်းစဉ်။"""
    if not TRAIN_FILE.exists():
        raise SystemExit(
            f"Missing {TRAIN_FILE}. Run: python gpt/sample-dataset/generate_chat.py"
        )

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dataset, vocab = load_chat_dataset(TRAIN_FILE, MAX_LEN)
    print(f"Device: {device}")
    print(f"Chat lines: {len(dataset)} | Vocab: {len(vocab)}")
    print(f"Model: N={N}, d_model={D_MODEL}, d_ff={D_FF}, h={H}, epochs={EPOCHS}")

    model = GPT(
        len(vocab), N=N, d_model=D_MODEL, d_ff=D_FF, h=H, dropout=DROPOUT, max_len=MAX_LEN
    ).to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=1.0, betas=(0.9, 0.98), eps=1e-9)
    scheduler = LambdaLR(optimizer, lr_lambda=noam_lambda(D_MODEL, WARMUP))

    step = 0
    last_loss = 0.0
    model.train()
    for epoch in range(1, EPOCHS + 1):
        # epoch တိုင်း ဒေတာ အစဉ် ကျပန်း ရောမွှေ
        order = torch.randperm(len(dataset)).tolist()
        total = 0.0
        n_batches = 0
        for start in range(0, len(dataset), BATCH_SIZE):
            batch = [dataset[i] for i in order[start : start + BATCH_SIZE]]
            x, y = collate(batch, device)

            optimizer.zero_grad(set_to_none=True)
            logits = model(x)
            # pad နေရာများကို loss တွက်ရာတွင် လျစ်လျူရှု
            loss = F.cross_entropy(
                logits.reshape(-1, logits.size(-1)),
                y.reshape(-1),
                ignore_index=PAD_IDX,
            )
            loss.backward()  # gradient တွက်
            optimizer.step()  # အလေးချိန် ပြင်
            scheduler.step()  # LR ပြင်

            step += 1
            last_loss = loss.item()
            total += last_loss
            n_batches += 1
            if step % LOG_EVERY == 0 or step == 1:
                print(
                    f"epoch {epoch:3d} step {step:4d} | loss {last_loss:.4f} | "
                    f"lr {scheduler.get_last_lr()[0]:.6f}"
                )

        print(f"epoch {epoch:3d} done | avg loss {total / max(n_batches, 1):.4f}")

    ckpt = save_checkpoint(OUTPUT_DIR, model, vocab, last_loss)
    print(f"Saved mini GPT to {OUTPUT_DIR}/ ({ckpt.name})")
    print('Chat with: make chat   or   python -m chat')


if __name__ == "__main__":
    train()

