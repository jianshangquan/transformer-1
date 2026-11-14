"""Mini GPT: decoder-only Transformer language model (ChatGPT-style architecture)."""

from __future__ import annotations

import math
from typing import Optional

import torch
import torch.nn as nn

from model.attention import MultiHeadAttention
from model.embeddings import Embeddings, PositionalEncoding
from model.layers import PositionwiseFeedForward, SublayerConnection
from model.masks import subsequent_mask


class GPTBlock(nn.Module):
    """One decoder-only block: causal self-attention + FFN."""

    def __init__(self, d_model: int, h: int, d_ff: int, dropout: float) -> None:
        super().__init__()
        self.self_attn = MultiHeadAttention(d_model, h, dropout)
        self.ff = PositionwiseFeedForward(d_model, d_ff, dropout)
        self.sublayer = nn.ModuleList(
            [SublayerConnection(d_model, dropout) for _ in range(2)]
        )

    def forward(self, x: torch.Tensor, mask: Optional[torch.Tensor]) -> torch.Tensor:
        x = self.sublayer[0](x, lambda x: self.self_attn(x, x, x, mask))
        return self.sublayer[1](x, self.ff)


class GPT(nn.Module):
    """Decoder-only LM: embed → N causal blocks → tied lm head."""

    def __init__(
        self,
        vocab_size: int,
        N: int = 4,
        d_model: int = 128,
        d_ff: int = 512,
        h: int = 4,
        dropout: float = 0.1,
        max_len: int = 256,
    ) -> None:
        super().__init__()
        self.d_model = d_model
        self.embed = Embeddings(d_model, vocab_size)
        self.pe = PositionalEncoding(d_model, dropout, max_len=max_len)
        self.blocks = nn.ModuleList(
            [GPTBlock(d_model, h, d_ff, dropout) for _ in range(N)]
        )
        self.norm = nn.LayerNorm(d_model)
        self.lm_head = nn.Linear(d_model, vocab_size, bias=False)
        # Weight tying (like GPT / the paper)
        self.lm_head.weight = self.embed.lut.weight

        for p in self.parameters():
            if p.dim() > 1:
                nn.init.xavier_uniform_(p)

    def forward(self, tokens: torch.Tensor) -> torch.Tensor:
        """tokens: (batch, seq) → logits (batch, seq, vocab)."""
        mask = subsequent_mask(tokens.size(1), device=tokens.device)
        x = self.pe(self.embed(tokens))
        for block in self.blocks:
            x = block(x, mask)
        x = self.norm(x)
        return self.lm_head(x)

    @torch.no_grad()
    def generate(
        self,
        prompt: torch.Tensor,
        max_new_tokens: int,
        eos_idx: int,
        temperature: float = 0.8,
    ) -> torch.Tensor:
        """Autoregressive sample. prompt: (1, prompt_len) → (1, prompt_len+...)."""
        self.eval()
        ys = prompt
        for _ in range(max_new_tokens):
            logits = self(ys)[:, -1, :] / max(temperature, 1e-5)
            probs = torch.softmax(logits, dim=-1)
            next_tok = torch.multinomial(probs, num_samples=1)
            ys = torch.cat([ys, next_tok], dim=1)
            if int(next_tok.item()) == eos_idx:
                break
        return ys
