# Output

Trained checkpoint directory. Populated by:

```bash
python -m training
```

| File | Contents |
|------|----------|
| `model.pt` | Model `state_dict` |
| `vocab.json` | Word → id vocabulary |
| `config.json` | Architecture hyperparameters + test accuracy |

### Inference

```bash
source .venv/bin/activate
python -m training.predict "fast big bird song want"
```

```python
from training import load_checkpoint, predict

print(predict("cat dog blue to he"))

model, vocab, config = load_checkpoint("transformer/output")
```

Run from the **repo root** with `PYTHONPATH=transformer/src:gpt/src` (or use `make predict`).

