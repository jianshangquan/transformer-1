"""Training loop over sample-dataset/train.tsv with eval on test.tsv."""

from __future__ import annotations

import math

import torch
from torch.optim.lr_scheduler import LambdaLR

from model import make_model, make_src_mask, make_tgt_mask

from .checkpoint import save_checkpoint
from .config import (
    BATCH_SIZE,
    DATA_DIR,
    D_FF,
    D_MODEL,
    DROPOUT,
    EPOCHS,
    H,
    LABEL_SMOOTHING,
    LOG_EVERY,
    MAX_LEN,
    N,
    OUTPUT_DIR,
    PAD_IDX,
    WARMUP,
)
from .data import epoch_batches
from .dataset import load_sample_datasets
from .decode import evaluate
from .loss import LabelSmoothingLoss, noam_lambda


def train() -> None:
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    train_ds, test_ds, vocab = load_sample_datasets(DATA_DIR, MAX_LEN)
    vocab_size = len(vocab)

    print(f"Device: {device}")
    print(f"Data: {DATA_DIR}")
    print(f"Train examples: {len(train_ds)} | Test examples: {len(test_ds)} | Vocab: {vocab_size}")
    print(
        f"Model: N={N}, d_model={D_MODEL}, d_ff={D_FF}, h={H}, "
        f"dropout={DROPOUT}, epochs={EPOCHS}, warmup={WARMUP}"
    )
    print(f"Random-guess loss baseline ≈ {math.log(max(vocab_size - 1, 2)):.3f}")

    model = make_model(
        vocab_size,
        vocab_size,
        N=N,
        d_model=D_MODEL,
        d_ff=D_FF,
        h=H,
        dropout=DROPOUT,
    ).to(device)

    criterion = LabelSmoothingLoss(vocab_size, PAD_IDX, LABEL_SMOOTHING)
    optimizer = torch.optim.Adam(model.parameters(), lr=1.0, betas=(0.9, 0.98), eps=1e-9)
    scheduler = LambdaLR(optimizer, lr_lambda=noam_lambda(D_MODEL, WARMUP))

    step = 0
    model.train()
    for epoch in range(1, EPOCHS + 1):
        total_loss = 0.0
        n_batches = 0
        for src, tgt_inp, tgt_out in epoch_batches(train_ds, BATCH_SIZE, device, shuffle=True):
            src_mask = make_src_mask(src, PAD_IDX)
            tgt_mask = make_tgt_mask(tgt_inp, PAD_IDX)

            optimizer.zero_grad(set_to_none=True)
            out = model(src, tgt_inp, src_mask, tgt_mask)
            logits = model.generator(out)
            loss = criterion(logits.reshape(-1, vocab_size), tgt_out.reshape(-1))
            loss.backward()
            optimizer.step()
            scheduler.step()

            step += 1
            total_loss += loss.item()
            n_batches += 1

            if step % LOG_EVERY == 0 or step == 1:
                lr = scheduler.get_last_lr()[0]
                print(f"epoch {epoch:2d} step {step:4d} | loss {loss.item():.4f} | lr {lr:.6f}")

        avg = total_loss / max(n_batches, 1)
        print(f"epoch {epoch:2d} done | avg loss {avg:.4f}")

    accuracy = evaluate(model, test_ds, vocab, device)
    print(f"\nTest token accuracy: {accuracy * 100:.1f}%")

    ckpt = save_checkpoint(OUTPUT_DIR, model, vocab, accuracy)
    print(f"Saved model to {OUTPUT_DIR}/")
    print(f"  {ckpt.name}")
    print(f"  vocab.json")
    print(f"  config.json")

    if accuracy < 0.98:
        raise SystemExit(
            f"Accuracy {accuracy * 100:.1f}% is below 98%. "
            "Check the model wiring or train longer."
        )
    print("Sample-dataset train/test succeeded.")
