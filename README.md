# Transformer (Attention Is All You Need)

From-scratch PyTorch implementation of the Transformer from [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762), plus:

1. **Paper demo** — encoder–decoder **copy** task (under [`transformer/`](transformer/))  
2. **Mini GPT** — decoder-only **chat** (ChatGPT-style architecture, toy scale)

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Train (paper copy demo)

```bash
make train
# or: PYTHONPATH=transformer .venv/bin/python -m training
```

Trains on `transformer/sample-dataset/train.tsv` and evaluates on `transformer/sample-dataset/test.tsv`. Expect test token accuracy near 100% after ~150 epochs on CPU (~1–2 min).

Writes checkpoints to [`transformer/output/`](transformer/output/):

- `transformer/output/model.pt` — weights
- `transformer/output/vocab.json` — word → id map
- `transformer/output/config.json` — architecture hyperparameters + test accuracy

## Use after training

```bash
make predict
make predict TEXT="cat dog blue to he"
# or: PYTHONPATH=transformer .venv/bin/python -m training.predict "fast big bird song want"
```

Example output:

```text
src:  fast big bird song want
pred: fast big bird song want
```

Or in Python (from repo root, with `PYTHONPATH=transformer`):

```python
from training.predict import predict
from training import load_checkpoint

print(predict("cat dog blue to he"))

model, vocab, config = load_checkpoint("transformer/output")
```

Regenerate the copy sample data:

```bash
python transformer/sample-dataset/generate.py
```

## Mini GPT chat (ChatGPT-style)

Decoder-only next-token model. **Toy** — not real ChatGPT quality.

```bash
make gpt-train          # build chat data + train → output/gpt/
make chat MSG="hello"   # one-shot
make chat-i             # interactive
```

See [`gpt/README.md`](gpt/README.md) and [`gpt/EXPLAIN.md`](gpt/EXPLAIN.md).

## Layout

| Path | Description |
|------|-------------|
| [`transformer/`](transformer/) | Paper encoder–decoder demo — see [`transformer/README.md`](transformer/README.md) |
| [`transformer/model/`](transformer/model/) | Architecture blocks |
| [`transformer/training/`](transformer/training/) | Copy-task train/predict |
| [`transformer/sample-dataset/`](transformer/sample-dataset/) | Copy TSV pairs |
| [`transformer/output/`](transformer/output/) | Copy-task checkpoint |
| [`gpt/`](gpt/) | Mini GPT train/chat |
| [`gpt/sample-dataset/`](gpt/sample-dataset/) | Chat corpus generator |
| [`output/gpt/`](output/gpt/) | Mini GPT checkpoint |

## Paper mapping

| Paper | This repo |
|-------|-----------|
| §3.2 Scaled / multi-head attention | `transformer/model/attention.py` |
| §3.3 Position-wise FFN | `transformer/model/layers.py` |
| §3.4 Embeddings (+ weight tying) | `transformer/model/embeddings.py`, `make_model` |
| §3.5 Positional encoding | `transformer/model/embeddings.py` |
| §5.3 Noam LR schedule | `transformer/training/loss.py` |
| §5.4 Label smoothing | `transformer/training/loss.py` |
| Table 3 base hyperparameters | `make_model(...)` defaults |
