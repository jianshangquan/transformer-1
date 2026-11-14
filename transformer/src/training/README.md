# Training

Copy-task training and evaluation over [`sample-dataset/`](../../sample-dataset/).

## Run

From the repo root:

From the **repo root**:

```bash
make train
# or: PYTHONPATH=transformer/src:gpt/src .venv/bin/python -m training
```

## Use after training

```bash
make predict TEXT="fast big bird song want"
# or: PYTHONPATH=transformer/src:gpt/src .venv/bin/python -m training.predict "fast big bird song want"
```

```python
from training.predict import predict

print(predict("cat dog blue to he"))
```

Input should be space-separated words from the train vocab (see `../../output/vocab.json`). The demo uses 5 content tokens.

## Layout

| File | Role |
|------|------|
| [`config.py`](config.py) | Special token ids, paths, model/train hyperparameters |
| [`dataset.py`](dataset.py) | Load TSV pairs, build vocab, encode with leading BOS |
| [`data.py`](data.py) | Shuffled mini-batch iteration per epoch |
| [`loss.py`](loss.py) | Label smoothing (§5.4) and Noam LR schedule (§5.3) |
| [`decode.py`](decode.py) | Greedy decode and test-set token accuracy |
| [`loop.py`](loop.py) | Full train → evaluate → save loop |
| [`checkpoint.py`](checkpoint.py) | Save/load `../../output/model.pt`, vocab, config |
| [`__main__.py`](__main__.py) | Entry point (`python -m training`) |
| [`__init__.py`](__init__.py) | Exports `train`, `evaluate`, `load_checkpoint`, … |

## Data format

TSV with header `src\ttgt`. This demo is a **copy** task (`src == tgt`), fixed **5 content tokens** per line:

```text
src	tgt
fast big bird song want	fast big bird song want
cat dog blue to he	cat dog blue to he
```

Encoding (Annotated Transformer style):

```text
seq     = [BOS] + tokens          # length MAX_LEN (6)
tgt_inp = seq[:-1]
tgt_out = seq[1:]
```

Vocab is built from **train.tsv** only. Special ids: `<pad>=0`, `<bos>=1`, `<unk>=2`.

Regenerate train/test:

```bash
python transformer/sample-dataset/generate.py
```

## Defaults ([`config.py`](config.py))

| Setting | Value |
|---------|-------|
| `MAX_LEN` | 6 (BOS + 5 tokens) |
| `BATCH_SIZE` | 32 |
| `EPOCHS` | 60 |
| `WARMUP` | 400 |
| `N` / `d_model` / `d_ff` / `h` | 2 / 128 / 512 / 4 |
| `LABEL_SMOOTHING` | 0.1 |

## Schedule and loss

Noam LR (optimizer base `lr=1.0`, Adam β=(0.9, 0.98), ε=1e-9):

```text
lr = d_model^(-0.5) * min(step^(-0.5), step * warmup^(-1.5))
```

Label smoothing uses KL divergence with confidence `1 - ε` on the true class and uniform mass on the others (pad column zeroed; pad targets ignored).

## Evaluation

After training, [`decode.py`](decode.py) greedy-decodes the full test set and reports token accuracy. Success threshold in [`loop.py`](loop.py) is **≥ 90%**.

## Output

On success, artifacts are written to [`../../output/`](../../output/):

| File | Contents |
|------|----------|
| `model.pt` | `state_dict` |
| `vocab.json` | `word → id` |
| `config.json` | `N`, `d_model`, `d_ff`, `h`, `dropout`, `vocab_size`, `max_len`, `test_accuracy` |

```python
from training import load_checkpoint

model, vocab, config = load_checkpoint("transformer/output")
```

