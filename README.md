# Transformer (Attention Is All You Need)

From-scratch PyTorch implementation of the Transformer from [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762), plus:

1. **Paper demo** — encoder–decoder **copy** task  
2. **Mini GPT** — decoder-only **chat** (ChatGPT-style architecture, toy scale)

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Train

```bash
make train
# or: source .venv/bin/activate && python -m training
```

Trains on `sample-dataset/train.tsv` and evaluates on `sample-dataset/test.tsv`. Expect test token accuracy near 100% after ~150 epochs on CPU (~1–2 min).

Writes checkpoints to [`output/`](output/):

- `output/model.pt` — weights
- `output/vocab.json` — word → id map
- `output/config.json` — architecture hyperparameters + test accuracy

## Use after training

Activate the venv, then copy-decode a sentence (use words from the training vocab; 5 content words works best):

```bash
make predict
make predict TEXT="cat dog blue to he"
# or: source .venv/bin/activate && python -m training.predict "fast big bird song want"
```

Example output:

```text
src:  fast big bird song want
pred: fast big bird song want
```

Or in Python:

```python
from training.predict import predict
from training import load_checkpoint

print(predict("cat dog blue to he"))

model, vocab, config = load_checkpoint("output")
# model is ready for encode / decode / generator
```

Regenerate the sample data:

```bash
python sample-dataset/generate.py
```

## Mini GPT chat (ChatGPT-style)

Decoder-only next-token model. **Toy** — not real ChatGPT quality.

```bash
make gpt-train          # build chat data + train → output/gpt/
make chat MSG="hello"   # one-shot
make chat-i             # interactive
```

See [`gpt/README.md`](gpt/README.md).

## Layout

| Path | Description |
|------|-------------|
| [`model/`](model/) | Paper Transformer blocks — see [`model/README.md`](model/README.md) |
| [`training/`](training/) | Copy-task train/predict — see [`training/README.md`](training/README.md) |
| [`gpt/`](gpt/) | Mini GPT train/chat — see [`gpt/README.md`](gpt/README.md) |
| [`sample-dataset/`](sample-dataset/) | Copy TSV + chat corpus generators |

## Paper mapping

| Paper | This repo |
|-------|-----------|
| §3.2 Scaled / multi-head attention | `model/attention.py` |
| §3.3 Position-wise FFN | `model/layers.py` |
| §3.4 Embeddings (+ weight tying) | `model/embeddings.py`, `make_model` |
| §3.5 Positional encoding | `model/embeddings.py` |
| §5.3 Noam LR schedule | `training/loss.py` |
| §5.4 Label smoothing | `training/loss.py` |
| Table 3 base hyperparameters | `make_model(...)` defaults |
