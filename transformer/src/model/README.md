# Model

PyTorch implementation of the Transformer from [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762) (Vaswani et al., 2017).

Tensors are **batch-first**: `(batch, seq, d_model)`.

## Quick start

From the repo root with `PYTHONPATH=transformer/src:gpt/src` (or via `make train` / `make predict`):

```python
from model import make_model, make_src_mask, make_tgt_mask


model = make_model(src_vocab=1000, tgt_vocab=1000)  # base Table-3 defaults
# or a small demo config:
model = make_model(33, 33, N=2, d_model=128, d_ff=512, h=4, dropout=0.1)

src_mask = make_src_mask(src, pad_idx=0)
tgt_mask = make_tgt_mask(tgt, pad_idx=0)
out = model(src, tgt, src_mask, tgt_mask)
logits = model.generator(out)
```

## Layout

| File | Role |
|------|------|
| [`attention.py`](attention.py) | Scaled dot-product attention and multi-head attention (§3.2) |
| [`embeddings.py`](embeddings.py) | Token embeddings × √d_model and sinusoidal positional encoding (§3.4–3.5) |
| [`layers.py`](layers.py) | Position-wise FFN, residual + LayerNorm, output generator (§3.1, §3.3) |
| [`encoder.py`](encoder.py) | Encoder layer and N-layer stack |
| [`decoder.py`](decoder.py) | Decoder layer (masked self-attn, cross-attn, FFN) and stack |
| [`masks.py`](masks.py) | Padding mask and causal (subsequent) mask |
| [`transformer.py`](transformer.py) | `EncoderDecoder` and `make_model()` factory |
| [`__init__.py`](__init__.py) | Public exports |

## Architecture

```text
src tokens ──► Embed × √d_model + PE ──► Encoder × N ──► memory
                                                    │
tgt tokens ──► Embed × √d_model + PE ──► Decoder × N ◄─┘
                                           │
                                           ▼
                                      Generator → logits
```

Each encoder layer: **self-attention → FFN**, with post-norm residuals  
`LayerNorm(x + Dropout(sublayer(x)))`.

Each decoder layer: **masked self-attention → cross-attention → FFN**, same residual style.

### Attention (§3.2)

\[
\mathrm{Attention}(Q,K,V) = \mathrm{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
\]

Multi-head: \(h\) heads with \(d_k = d_v = d_{\mathrm{model}} / h\), then concat and \(W^O\).

### Positional encoding (§3.5)

\[
\begin{align*}
PE_{(pos, 2i)} &= \sin(pos / 10000^{2i / d_{\mathrm{model}}}) \\
PE_{(pos, 2i+1)} &= \cos(pos / 10000^{2i / d_{\mathrm{model}}})
\end{align*}
\]

### Defaults (`make_model`)

Base model from Table 3:

| Hyperparameter | Default |
|----------------|---------|
| `N` | 6 |
| `d_model` | 512 |
| `d_ff` | 2048 |
| `h` | 8 |
| `dropout` | 0.1 |

When `src_vocab == tgt_vocab`, encoder/decoder embeddings and the generator projection **share weights** (§3.4). Parameters with `dim > 1` use Xavier uniform init.

## Masks

- **`make_src_mask(src, pad_idx)`** — key padding mask for encoder self-attn and cross-attn  
- **`make_tgt_mask(tgt, pad_idx)`** — padding ∧ causal upper triangle so position \(i\) cannot see \(j > i\)

`True` = keep, `False` = block (filled with `-inf` before softmax).
