# Mini GPT (ChatGPT-style architecture)

Decoder-only Transformer language model: **next-token prediction**, then a simple chat loop.

This is a **toy**. Same *kind* of model as GPT (causal decoder), not ChatGPT quality.

**Full walkthrough with step-by-step diagrams:** [`explain/EXPLAIN.md`](explain/EXPLAIN.md) · မြန်မာ: [`explain/EXPLAIN.mm.md`](explain/EXPLAIN.mm.md)

## Layout

| Path | Role |
|------|------|
| [`src/`](src/) | Code (`gpt_model`, `train`, `chat`, …) — မြန်မာအသေးစိတ်: [`src/README.mm.md`](src/README.mm.md) |
| [`sample-dataset/`](sample-dataset/) | Chat corpus + `generate_chat.py` |
| [`output/`](output/) | Saved checkpoint |
| [`explain/`](explain/) | Walkthrough docs + diagrams |

## Difference from the paper Transformer

| | `transformer/src/model/` (paper) | `gpt/src/` (this) |
|---|---|---|
| Structure | Encoder + decoder | Decoder only |
| Task in demo | Copy `src → tgt` | Next word / chat |
| Like | Translation model | GPT / ChatGPT family |

## Setup data

```bash
make gpt-data
# or: python gpt/sample-dataset/generate_chat.py
```

Writes `gpt/sample-dataset/chat-train.txt` (tiny scripted dialogues).

## Train

```bash
make gpt-train
# or: PYTHONPATH=gpt/src:transformer/src .venv/bin/python -m train
```

Saves to `gpt/output/` (`model.pt`, `vocab.json`, `config.json`).

## Chat

```bash
make chat
# one shot:
make chat MSG="hello"
```

Use short phrases close to the training set, e.g.:

- `hello`
- `how are you`
- `what is a cat`
- `who are you`
