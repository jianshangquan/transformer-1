# Mini GPT (ChatGPT-style architecture)

Decoder-only Transformer language model: **next-token prediction**, then a simple chat loop.

This is a **toy**. Same *kind* of model as GPT (causal decoder), not ChatGPT quality.

**Full walkthrough with step-by-step diagrams:** [`EXPLAIN.md`](EXPLAIN.md)

## Layout

| Path | Role |
|------|------|
| [`src/gpt/`](src/gpt/) | Python package (`model`, `train`, `chat`, …) |
| [`sample-dataset/`](sample-dataset/) | Chat corpus |
| [`output/`](output/) | Saved checkpoint |
| [`assets/`](assets/) | Diagrams for EXPLAIN.md |

## Difference from the paper Transformer

| | `transformer/src/model/` (paper) | `gpt/src/gpt/` (this) |
|---|---|---|
| Structure | Encoder + decoder | Decoder only |
| Task in demo | Copy `src → tgt` | Next word / chat |
| Like | Translation model | GPT / ChatGPT family |

## Setup data

```bash
python gpt/sample-dataset/generate_chat.py
```

Writes `gpt/sample-dataset/chat-train.txt` (tiny scripted dialogues).

## Train

```bash
make gpt-train
# or: PYTHONPATH=gpt/src:transformer/src .venv/bin/python -m gpt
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
