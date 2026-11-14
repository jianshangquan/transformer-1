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
    print(f"Device: {device}")
    print(f"Chat lines: {len(dataset)} | Vocab: {len(vocab)}")
    print(f"Model: N={N}, d_model={D_MODEL}, d_ff={D_FF}, h={H}, epochs={EPOCHS}")

    # --- ၃) မော်ဒယ် + optimizer + Noam LR ---
    model = GPT(
        len(vocab),
        N=N, 
        d_model=D_MODEL, 
        d_ff=D_FF, 
        h=H, 
        dropout=DROPOUT, 
        max_len=MAX_LEN
    ).to(device)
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
    optimizer = torch.optim.Adam(model.parameters(), lr=1.0, betas=(0.9, 0.98), eps=1e-9)
    # step တိုင်း Adam ၏ lr ကို noam_lambda ဖြင့် မြှောက် (warmup ပြီးမှ ကျ)
    scheduler = LambdaLR(optimizer, lr_lambda=noam_lambda(D_MODEL, WARMUP))

    step = 0
    last_loss = 0.0
    model.train()  # train မုဒ်: dropout ဖွင့် (ကျပန်း ပိတ်ပြီး overfitting လျှော့)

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
                print(
                    f"epoch {epoch:3d} step {step:4d} | loss {last_loss:.4f} | "
                    f"lr {scheduler.get_last_lr()[0]:.6f}"
                )

        # epoch တစ်ခုလုံး ပျမ်းမျှ loss
        print(f"epoch {epoch:3d} done | avg loss {total / max(n_batches, 1):.4f}")

    # --- ၆) မော်ဒယ် + vocab + config သိမ်း ---
    ckpt = save_checkpoint(OUTPUT_DIR, model, vocab, last_loss)
    print(f"Saved mini GPT to {OUTPUT_DIR}/ ({ckpt.name})")
    print('Chat with: make chat   or   python -m chat')


if __name__ == "__main__":
    train()


