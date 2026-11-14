"""
Transformer from Attention Is All You Need (Vaswani et al., 2017).

Architecture follows sections 3.1–3.5 with base hyperparameters from Table 3.
Tensors are batch-first: (batch, seq, d_model).
"""

from .attention import MultiHeadAttention, attention
from .decoder import Decoder, DecoderLayer
from .embeddings import Embeddings, PositionalEncoding
from .encoder import Encoder, EncoderLayer
from .layers import Generator, PositionwiseFeedForward, SublayerConnection
from .masks import make_pad_mask, make_src_mask, make_tgt_mask, subsequent_mask
from .transformer import EncoderDecoder, make_model

__all__ = [
    "attention",
    "MultiHeadAttention",
    "PositionwiseFeedForward",
    "SublayerConnection",
    "Generator",
    "Embeddings",
    "PositionalEncoding",
    "EncoderLayer",
    "Encoder",
    "DecoderLayer",
    "Decoder",
    "EncoderDecoder",
    "make_model",
    "subsequent_mask",
    "make_pad_mask",
    "make_src_mask",
    "make_tgt_mask",
]
