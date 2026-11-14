# Mini GPT — full step-by-step explanation

This document walks through **exactly** what this repo’s mini GPT does: data → tokens → causal Transformer → next-word loss → chat generation.

It is ChatGPT-**style** (decoder-only next-token LM). It is **not** ChatGPT-scale.

မြန်မာမူ: [`EXPLAIN.mm.md`](EXPLAIN.mm.md)

---

## 0. Big picture: what changed from the paper demo?

Your earlier demo (`transformer/src/model/` + `transformer/src/training/`) is the **encoder–decoder** Transformer from *Attention Is All You Need*, trained to **copy** a source sentence to a target sentence.

This package (`gpt/`) drops the encoder and cross-attention. It keeps only a **stack of causal decoder blocks** and trains them to predict the **next word**. That is the GPT / ChatGPT family architecture.

![Paper Transformer vs Mini GPT](assets/01-big-picture.svg)

| | Paper demo (`transformer/`) | Mini GPT (`gpt/`) |
|---|---|---|
| Stacks | Encoder + Decoder | Decoder only |
| Looks at | `src` and partial `tgt` | Only previous tokens |
| Cross-attention | Yes | No |
| Training objective | Match target sequence (copy) | Next-token prediction |
| Interactive use | `make predict` (copy) | `make chat` (generate reply) |

**Intuition:** ChatGPT does not “translate” your message into an answer with a separate encoder. It continues a text stream: *given everything so far, what token comes next?*

---

## 1. The data: scripted chat lines

Training text comes from `gpt/sample-dataset/chat-train.txt` (built by `gpt/sample-dataset/generate_chat.py`).

One line looks like:

```text
user : hello bot : hi there
```

So the model never sees “chat UI.” It sees a **flat string of words** with markers `user`, `bot`, and `:`.

At train time we wrap each line as:

```text
<bos> user : hello bot : hi there <eos>
```

Special IDs (from `gpt/src/config.py`):

| Token | Index | Role |
|-------|------:|------|
| `<pad>` | 0 | Padding (ignored in loss) |
| `<bos>` | 1 | Start of sequence |
| `<eos>` | 2 | End of sequence |
| `<unk>` | 3 | Unknown word |

Everything else is a closed **word vocabulary** built from the chat file (`gpt/src/dataset.py` → `build_vocab`).

---

## 2. Step: turn text into integer IDs

```text
"user : hello bot : hi there"
   ↓ split on spaces
["user", ":", "hello", "bot", ":", "hi", "there"]
   ↓ vocab.encode
[12, 5, 18, 8, 5, 19, 27]   # example IDs
   ↓ add BOS / EOS / pad to MAX_LEN=32
[1, 12, 5, 18, 8, 5, 19, 27, 2, 0, 0, ...]
```

That integer tensor is what the network actually consumes.

---

## 3. Step: next-token training pairs (the core idea)

Language modeling here is: **at every position, predict the next token**.

`collate()` in `gpt/src/dataset.py` shifts the sequence:

- input `x` = tokens without the last
- target `y` = tokens without the first

![Next-token training](assets/02-next-token.svg)

So if the full sequence is:

```text
<bos> user : hello bot : hi there <eos>
```

then roughly:

| Position | Model sees (prefix) | Must predict |
|---------:|---------------------|--------------|
| 0 | `<bos>` | `user` |
| 1 | `<bos> user` | `:` |
| 2 | `… user :` | `hello` |
| … | … | … |
| last | `… hi there` | `<eos>` |

Loss is **cross-entropy** between predicted distribution and the true next id (`gpt/src/train.py`), ignoring `<pad>`.

After many epochs, the network learns patterns like:

> after `user : hello bot :` the likely continuation is `hi there <eos>`

That is all “chat” is, at train time.

---

## 4. Step: embeddings + positions

In `GPT.forward` (`gpt/src/gpt_model.py`):

1. **Token embedding** — each id → vector of size `d_model=128`
2. **Positional encoding** — add sine/cosine position vectors so order matters
3. Result shape: `(batch, seq, 128)`

Without positions, `"hi there"` and `"there hi"` would look the same to self-attention.

---

## 5. Step: the causal mask (why it can’t cheat)

Self-attention normally lets every position look at every other position. For next-token LM that would leak the answer (attend to the future word you are supposed to predict).

So we apply a **lower-triangular causal mask** from `transformer/src/model/masks.py` → `subsequent_mask`:

```python
mask = subsequent_mask(tokens.size(1), device=tokens.device)
```

![Causal mask](assets/03-causal-mask.svg)

- Teal ✓ = allowed attention
- Gray ✗ = blocked (scores set to `-inf` before softmax)

Position `i` may only use positions `0 … i`. That forces left-to-right prediction — the defining GPT property.

---

## 6. Step: one forward pass through the mini GPT

![Forward pass](assets/04-forward-pass.svg)

Code path in `gpt/src/gpt_model.py`:

```text
tokens
  → embed + PE
  → GPTBlock × N=4
  → LayerNorm
  → lm_head  → logits (batch, seq, vocab_size)
```

### Inside one `GPTBlock`

Two sublayers (each with residual + dropout + LayerNorm via `SublayerConnection`):

1. **Causal multi-head self-attention** — `Q=K=V=x`, mask = causal  
2. **Position-wise FFN** — expand to `d_ff=512`, ReLU, project back to 128

There is **no** encoder and **no** cross-attention.

### Default size (toy)

| Hyperparam | Value | Meaning |
|------------|------:|---------|
| `N` | 4 | Number of GPT blocks |
| `d_model` | 128 | Vector size per token |
| `h` | 4 | Attention heads |
| `d_ff` | 512 | FFN hidden size |
| `dropout` | 0.1 | Regularization |
| `MAX_LEN` | 32 | Train sequence length |
| `EPOCHS` | 80 | Training passes |

Real GPT-class models use far larger `N`, `d_model`, data, and compute.

### Weight tying

`lm_head.weight` shares the embedding matrix (`self.embed.lut.weight`). Same idea as the paper / many LMs: input and output token spaces stay linked.

---

## 7. Step: what attention computes (one head)

![Attention steps](assets/06-attention-step.svg)

For each head (`transformer/src/model/attention.py`):

1. Project inputs to **Q**, **K**, **V**
2. `scores = (Q Kᵀ) / √d_k`
3. Apply **causal mask** (future → `-inf`)
4. `softmax` → attention weights
5. Weighted sum of **V** → head output

**Multi-head (`h=4`):** run 4 heads in parallel on slices of the 128-dim space (`d_k = 32`), concatenate, final linear.

Intuition: heads can specialize (e.g. one tracks `user`/`bot` markers, another nearby words).

---

## 8. Step: training loop

`python -m train` / `make gpt-train` runs `gpt/src/train.py`:

1. Load `chat-train.txt`, build vocab, pad sequences
2. Create `GPT(...)` on CPU/CUDA
3. Optimizer: Adam + **Noam** LR schedule (warmup then decay)
4. Each batch:
   - `logits = model(x)`
   - `loss = cross_entropy(logits, y, ignore_index=PAD)`
   - `backward` → `optimizer.step` → `scheduler.step`
5. Save to `gpt/output/`:
   - `model.pt`
   - `vocab.json`
   - `config.json`

Nothing magical: gradient descent pushes next-token predictions toward the dialogue script.

---

## 9. Step: chat / generation (how replies appear)

At inference (`gpt/src/chat.py` + `GPT.generate`):

![Chat generation](assets/05-chat-generate.svg)

### Concrete example: you type `hello`

**Step A — format like training**

```text
<bos> user : hello bot :
```

(`encode_prompt` adds `user : … bot :` so the model is primed to continue the bot side.)

**Step B — autoregressive loop** (`generate`)

Repeat up to `MAX_NEW_TOKENS=20`:

1. Run full forward on current token list
2. Take logits at the **last** position
3. Divide by `temperature` (default `0.8`), softmax → probabilities
4. **Sample** one next id (`multinomial`)
5. Append it
6. Stop if id is `<eos>`

Example growth:

```text
… bot :
… bot : hi
… bot : hi there
… bot : hi there <eos>   ← stop
```

**Step C — decode only new tokens**

Strip the prompt prefix; map ids → words → `"hi there"`.

That is the entire chat system.

---

## 10. End-to-end map (files ↔ stages)

```text
gpt/sample-dataset/generate_chat.py
        │
        ▼
gpt/sample-dataset/chat-train.txt
        │
        ▼
gpt/src/dataset.py     tokenize, BOS/EOS/pad, shift x/y
        │
        ▼
gpt/src/train.py       next-token CE loss, Noam LR
        │
        ▼
gpt/output/model.pt (+ vocab.json, config.json)
        │
        ▼
gpt/src/chat.py        wrap user text → generate() → print reply
```

Shared building blocks reused from the paper package:

| Piece | File |
|-------|------|
| Attention | `transformer/src/model/attention.py` |
| Causal mask | `transformer/src/model/masks.py` |
| Embeddings / PE | `transformer/src/model/embeddings.py` |
| FFN + residual/LN | `transformer/src/model/layers.py` |

Only the **wiring** in `gpt/src/gpt_model.py` is GPT-specific.

---

## 11. Why it works on `hello` but fails on random English

The model only saw a **tiny closed vocab** and a few dozen dialogue templates (repeated). It memorizes / generalizes those patterns.

| Input | Likely result |
|-------|----------------|
| `hello` / `how are you` / `what is a cat` | Matches training → decent reply |
| `who am i` / long novel sentences | Many `<unk>` or unseen patterns → garbage |

ChatGPT works on open language because of **huge** data, tokenizer (BPE/sentencepiece), and model size — same *algorithm family*, different scale.

---

## 12. Mental checklist (read this once more)

1. **Data** is flat text: `user : … bot : …`
2. **Train** = at every position, predict the next word (with causal mask)
3. **Model** = embed → N causal blocks → LM head
4. **Chat** = start with `user : YOUR_TEXT bot :`, then keep sampling next words until `<eos>`
5. **Quality** is limited by toy data + toy size — architecture can grow; this demo stays small on purpose

---

## Commands

```bash
make gpt-train          # regenerate chat data + train
make chat MSG="hello"   # one-shot reply
make chat-i             # interactive
```

See also [`README.md`](README.md) for a shorter usage guide.
