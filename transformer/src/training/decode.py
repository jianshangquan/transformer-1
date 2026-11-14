"""Greedy decoding and test-set evaluation."""

from __future__ import annotations

import torch
import torch.nn as nn

from model import make_src_mask, make_tgt_mask

from .config import BOS_IDX, EVAL_EXAMPLES, PAD_IDX
from .dataset import CopyDataset, Vocab, collate_batch


@torch.no_grad()
def greedy_decode(
    model: nn.Module,
    src: torch.Tensor,
    src_mask: torch.Tensor,
    max_len: int,
    bos_idx: int = BOS_IDX,
    pad_idx: int = PAD_IDX,
) -> torch.Tensor:
    """Autoregressive greedy decode for max_len tokens after BOS."""
    memory = model.encode(src, src_mask)
    batch_size = src.size(0)
    ys = torch.full((batch_size, 1), bos_idx, dtype=torch.long, device=src.device)

    for _ in range(max_len):
        tgt_mask = make_tgt_mask(ys, pad_idx)
        out = model.decode(memory, src_mask, ys, tgt_mask)
        logits = model.generator(out[:, -1])
        next_tok = logits.argmax(dim=-1, keepdim=True)
        ys = torch.cat([ys, next_tok], dim=1)

    return ys[:, 1:]  # drop BOS; length == max_len


@torch.no_grad()
def evaluate(
    model: nn.Module,
    dataset: CopyDataset,
    vocab: Vocab,
    device: torch.device,
) -> float:
    """Token accuracy on the full test set."""
    model.eval()
    if len(dataset) == 0:
        return 0.0

    src, _, tgt_out = collate_batch([dataset[i] for i in range(len(dataset))], device)
    src_mask = make_src_mask(src, PAD_IDX)
    pred = greedy_decode(model, src, src_mask, max_len=tgt_out.size(1))

    correct = (pred == tgt_out).sum().item()
    total = tgt_out.numel()
    accuracy = correct / total

    print("\nSample test predictions (src -> pred / gold):")
    for i in range(min(EVAL_EXAMPLES, src.size(0))):
        src_toks = vocab.decode(src[i, 1:].tolist())
        pred_toks = vocab.decode(pred[i].tolist())
        gold_toks = vocab.decode(tgt_out[i].tolist())
        print(f"  {' '.join(src_toks)}")
        print(f"    pred: {' '.join(pred_toks)}")
        print(f"    gold: {' '.join(gold_toks)}")

    return accuracy
