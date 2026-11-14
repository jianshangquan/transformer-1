"""Label smoothing loss and Noam learning-rate schedule (sections 5.3–5.4)."""

from __future__ import annotations

import torch
import torch.nn as nn
import torch.nn.functional as F


def noam_lambda(d_model: int, warmup: int):
    """Learning-rate factor from section 5.3 (base lr of the optimizer is 1.0)."""
    factor = d_model ** -0.5

    def lr_lambda(step: int) -> float:
        step = max(step, 1)
        return factor * min(step ** -0.5, step * warmup ** -1.5)

    return lr_lambda


class LabelSmoothingLoss(nn.Module):
    """KL-divergence label smoothing (section 5.4)."""

    def __init__(self, vocab_size: int, pad_idx: int, smoothing: float = 0.1) -> None:
        super().__init__()
        self.vocab_size = vocab_size
        self.pad_idx = pad_idx
        self.smoothing = smoothing
        self.confidence = 1.0 - smoothing

    def forward(self, logits: torch.Tensor, target: torch.Tensor) -> torch.Tensor:
        # logits: (batch * seq, vocab), target: (batch * seq,)
        log_probs = F.log_softmax(logits, dim=-1)
        with torch.no_grad():
            true_dist = torch.zeros_like(log_probs)
            true_dist.fill_(self.smoothing / (self.vocab_size - 2))
            true_dist.scatter_(1, target.unsqueeze(1), self.confidence)
            true_dist[:, self.pad_idx] = 0
            mask = target == self.pad_idx
            true_dist.masked_fill_(mask.unsqueeze(1), 0.0)

        loss = F.kl_div(log_probs, true_dist, reduction="none").sum(dim=-1)
        n_tokens = (~mask).sum().clamp(min=1)
        return loss.masked_fill(mask, 0.0).sum() / n_tokens
