"""Full encoder–decoder Transformer and factory (sections 3.1–3.5)."""

from __future__ import annotations

from typing import Optional

import torch
import torch.nn as nn

from .attention import MultiHeadAttention
from .decoder import Decoder, DecoderLayer
from .embeddings import Embeddings, PositionalEncoding
from .encoder import Encoder, EncoderLayer
from .layers import Generator, PositionwiseFeedForward


class EncoderDecoder(nn.Module):
    """Full encoder–decoder Transformer."""

    def __init__(
        self,
        encoder: Encoder,
        decoder: Decoder,
        src_embed: nn.Module,
        tgt_embed: nn.Module,
        generator: Generator,
    ) -> None:
        super().__init__()
        self.encoder = encoder
        self.decoder = decoder
        self.src_embed = src_embed
        self.tgt_embed = tgt_embed
        self.generator = generator

    def forward(
        self,
        src: torch.Tensor,
        tgt: torch.Tensor,
        src_mask: Optional[torch.Tensor],
        tgt_mask: Optional[torch.Tensor],
    ) -> torch.Tensor:
        return self.decode(self.encode(src, src_mask), src_mask, tgt, tgt_mask)

    def encode(self, src: torch.Tensor, src_mask: Optional[torch.Tensor]) -> torch.Tensor:
        return self.encoder(self.src_embed(src), src_mask)

    def decode(
        self,
        memory: torch.Tensor,
        src_mask: Optional[torch.Tensor],
        tgt: torch.Tensor,
        tgt_mask: Optional[torch.Tensor],
    ) -> torch.Tensor:
        return self.decoder(self.tgt_embed(tgt), memory, src_mask, tgt_mask)


def make_model(
    src_vocab: int,
    tgt_vocab: int,
    N: int = 6,
    d_model: int = 512,
    d_ff: int = 2048,
    h: int = 8,
    dropout: float = 0.1,
) -> EncoderDecoder:
    """Build a Transformer with base Table-3 defaults (or overrides)."""
    encoder_layers = nn.ModuleList(
        [
            EncoderLayer(
                d_model,
                MultiHeadAttention(d_model, h, dropout),
                PositionwiseFeedForward(d_model, d_ff, dropout),
                dropout,
            )
            for _ in range(N)
        ]
    )
    decoder_layers = nn.ModuleList(
        [
            DecoderLayer(
                d_model,
                MultiHeadAttention(d_model, h, dropout),
                MultiHeadAttention(d_model, h, dropout),
                PositionwiseFeedForward(d_model, d_ff, dropout),
                dropout,
            )
            for _ in range(N)
        ]
    )

    model = EncoderDecoder(
        Encoder(encoder_layers, d_model),
        Decoder(decoder_layers, d_model),
        nn.Sequential(Embeddings(d_model, src_vocab), PositionalEncoding(d_model, dropout)),
        nn.Sequential(Embeddings(d_model, tgt_vocab), PositionalEncoding(d_model, dropout)),
        Generator(d_model, tgt_vocab),
    )

    # Share embedding weights across encoder, decoder, and generator (section 3.4)
    # when source and target vocab sizes match (as in the copy-task demo).
    if src_vocab == tgt_vocab:
        model.src_embed[0].lut.weight = model.tgt_embed[0].lut.weight
        model.generator.proj.weight = model.tgt_embed[0].lut.weight

    # Xavier uniform init for parameters with dim > 1
    for p in model.parameters():
        if p.dim() > 1:
            nn.init.xavier_uniform_(p)

    return model
