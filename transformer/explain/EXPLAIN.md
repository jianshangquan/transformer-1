# Paper Transformer — full step-by-step explanation

This document walks through **exactly** what the `transformer/` demo does: copy-task data → encoder–decoder → train → greedy predict.

It implements [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762) (Vaswani et al.).  
The demo task is **copy** (`src == tgt`) — a wiring check, **not** ChatGPT.

မြန်မာမူ: [`EXPLAIN.mm.md`](EXPLAIN.mm.md)

---

## 0. Big picture

![Encoder + Decoder](assets/01-big-picture.svg)

| Piece | Role |
|-------|------|
| **Encoder** | Reads the source sequence → `memory` |
| **Decoder** | Reads partial target + `memory` → next tokens |
| **Generator** | Vectors → vocab logits |

Compared to mini GPT (`gpt/`):

| | Paper demo (`transformer/`) | Mini GPT (`gpt/`) |
|---|---|---|
| Stacks | Encoder + Decoder | Decoder only |
| Cross-attention | Yes | No |
| Demo task | Copy `src → tgt` | Next-word chat |
| Command | `make train` / `make predict` | `make gpt-train` / `make chat` |

---

## 1. The data: copy pairs

Files: `transformer/sample-dataset/train.tsv` and `test.tsv`  
(built by `transformer/sample-dataset/generate.py`).

```text
src	tgt
fast big bird song want	fast big bird song want
```

![Copy task](assets/02-copy-task.svg)

- Fixed **5 content words** per line  
- `src` and `tgt` are the **same** (copy)  
- Closed word vocabulary from train only  

Special ids (`transformer/src/training/config.py`):

| Token | Index | Role |
|-------|------:|------|
| `<pad>` | 0 | Padding |
| `<bos>` | 1 | Start of sequence |
| `<unk>` | 2 | Unknown word |

Encoding (length `MAX_LEN = 6`):

```text
seq     = [BOS] + 5 words
tgt_inp = seq[:-1]     # what the decoder sees (teacher forcing)
tgt_out = seq[1:]      # what it must predict
```

---

## 2. Step: turn words into ids

```text
"fast big bird song want"
   ↓ split
["fast", "big", "bird", "song", "want"]
   ↓ vocab + BOS
[1, 14, 7, 9, 22, 28]   # example
```

That integer tensor is what the network consumes.

---

## 3. Step: one training forward pass

![Encode–decode train step](assets/03-encode-decode.svg)

Code path (`EncoderDecoder` in `transformer/src/model/transformer.py`):

```text
src  → src_embed + PE → Encoder × N  → memory
tgt_inp → tgt_embed + PE → Decoder × N (uses memory) → hidden
hidden → Generator → logits
loss = cross-entropy(logits, tgt_out)   # pad ignored; optional label smoothing
```

**Teacher forcing:** during training the decoder is given the **true** previous tokens (`tgt_inp`), not its own predictions. That makes learning stable.

---

## 4. Step: masks (padding + causal)

![Masks](assets/04-masks.svg)

From `transformer/src/model/masks.py`:

1. **`make_src_mask(src)`** — block `<pad>` in encoder / cross-attention  
2. **`make_tgt_mask(tgt)`** — pad **and** causal triangle so position `i` cannot see future `j > i`

`True` = keep, `False` = block (`-inf` before softmax).

---

## 5. Inside the stacks

### Encoder layer (`encoder.py`)

1. Self-attention (`Q=K=V=src` representation)  
2. Position-wise FFN  
Each with residual + LayerNorm (post-norm, as in the paper).

### Decoder layer (`decoder.py`)

1. **Masked** self-attention on target  
2. **Cross-attention** — queries from decoder, keys/values from encoder `memory`  
3. FFN  

Cross-attention is why this model can “look at” the source while generating the target. Mini GPT has no such path.

### Attention math (§3.2)

![Attention](assets/06-attention.svg)

\[
\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
\]

Multi-head: `h=4` heads in this demo (`d_k = d_model / h = 32`).

### Positional encoding (§3.5)

Sinusoidal PE added to embeddings so order matters.

### Demo size (toy, not Table-3 full)

| Hyperparam | Demo value | Paper base default |
|------------|----------:|-------------------:|
| `N` | 2 | 6 |
| `d_model` | 128 | 512 |
| `d_ff` | 512 | 2048 |
| `h` | 4 | 8 |
| `EPOCHS` | 150 | — |
| `WARMUP` | 400 | 4000 (paper) |

When `src_vocab == tgt_vocab`, embeddings and generator **share weights** (weight tying).

---

## 6. Step: training loop

`make train` → `python -m training` → `transformer/src/training/loop.py`:

1. Load train/test TSV, build vocab  
2. `make_model(...)` small config  
3. Adam + **Noam** LR schedule (§5.3)  
4. Each batch: forward → loss → backward → step  
5. Evaluate with greedy decode on test set  
6. Save to `transformer/output/`:
   - `model.pt`
   - `vocab.json`
   - `config.json`

Success gate in the loop: high test token accuracy (near 100% for this easy copy task).

---

## 7. Step: predict (greedy decode)

![Predict](assets/05-predict.svg)

`make predict TEXT="fast big bird song want"`:

1. Encode `src` → `memory`  
2. Start `ys = [BOS]`  
3. Repeatedly: decode → take **argmax** next token → append  
4. Stop at fixed length (`MAX_LEN`)  
5. Print `pred` words  

If training worked:

```text
src:  fast big bird song want
pred: fast big bird song want
```

This is **not** free chat. Out-of-vocab or wrong-length phrases fail or look wrong.

---

## 8. End-to-end file map

```text
transformer/sample-dataset/generate.py
        │
        ▼
transformer/sample-dataset/train.tsv (+ test.tsv)
        │
        ▼
transformer/src/training/dataset.py   encode BOS / batches
        │
        ▼
transformer/src/training/loop.py      train + eval
        │ uses
        ▼
transformer/src/model/                EncoderDecoder
        │
        ▼
transformer/output/model.pt
        │
        ▼
transformer/src/training/predict.py   greedy decode
```

| Piece | File |
|-------|------|
| Attention | `src/model/attention.py` |
| Embeddings / PE | `src/model/embeddings.py` |
| Encoder | `src/model/encoder.py` |
| Decoder | `src/model/decoder.py` |
| Masks | `src/model/masks.py` |
| Factory | `src/model/transformer.py` |
| Loss / Noam | `src/training/loss.py` |

---

## 9. Mental checklist

1. **Data** = identical src/tgt word lists (copy)  
2. **Encoder** compresses src into memory  
3. **Decoder** predicts next tgt token using memory + causal mask  
4. **Train** uses teacher forcing; **predict** uses greedy autoregressive decode  
5. **Quality** on this demo ≈ “did attention + masks wire correctly?”  

For ChatGPT-style next-word chat, see [`../../gpt/explain/EXPLAIN.md`](../../gpt/explain/EXPLAIN.md).

---

## Commands

```bash
make train
make predict TEXT="fast big bird song want"
python transformer/sample-dataset/generate.py
```

See also [`../README.md`](../README.md).
