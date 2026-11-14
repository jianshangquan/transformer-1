"""Padding and causal attention masks."""

from __future__ import annotations

from typing import Optional

import torch


def subsequent_mask(size: int, device: Optional[torch.device] = None) -> torch.Tensor:
    """Causal mask: True where position i may attend to j (j <= i). Shape (1, size, size)."""
    return torch.tril(torch.ones(size, size, dtype=torch.bool, device=device)).unsqueeze(0)


def make_pad_mask(tokens: torch.Tensor, pad_idx: int = 0) -> torch.Tensor:
    """True where tokens are non-pad. Shape (batch, 1, seq)."""
    return (tokens != pad_idx).unsqueeze(1)


def make_src_mask(src: torch.Tensor, pad_idx: int = 0) -> torch.Tensor:
    """Encoder self-attention / cross-attention key mask. Shape (batch, 1, src_len)."""
    return make_pad_mask(src, pad_idx)


def make_tgt_mask(tgt: torch.Tensor, pad_idx: int = 0) -> torch.Tensor:
    """Decoder self-attention mask: pad + causal. Shape (batch, tgt_len, tgt_len)."""
    pad = make_pad_mask(tgt, pad_idx)  # (batch, 1, tgt_len)
    causal = subsequent_mask(tgt.size(1), device=tgt.device)  # (1, tgt_len, tgt_len)
    return pad & causal
