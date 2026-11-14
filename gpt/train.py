"""Train the mini GPT on gpt/sample-dataset/chat-train.txt."""

from __future__ import annotations

import torch
import torch.nn.functional as F
from torch.optim.lr_scheduler import LambdaLR

from .checkpoint import save_checkpoint
from .config import (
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
from .dataset import collate, load_chat_dataset
from .model import GPT


def noam_lambda(d_model: int, warmup: int):
    factor = d_model ** -0.5

    def lr_lambda(step: int) -> float:
        step = max(step, 1)
        return factor * min(step ** -0.5, step * warmup ** -1.5)

    return lr_lambda


def train() -> None:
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
        order = torch.randperm(len(dataset)).tolist()
        total = 0.0
        n_batches = 0
        for start in range(0, len(dataset), BATCH_SIZE):
            batch = [dataset[i] for i in order[start : start + BATCH_SIZE]]
            x, y = collate(batch, device)

            optimizer.zero_grad(set_to_none=True)
            logits = model(x)
            loss = F.cross_entropy(
                logits.reshape(-1, logits.size(-1)),
                y.reshape(-1),
                ignore_index=PAD_IDX,
            )
            loss.backward()
            optimizer.step()
            scheduler.step()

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
    print('Chat with: make chat   or   python -m gpt.chat')
