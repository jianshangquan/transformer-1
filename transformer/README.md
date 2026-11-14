# Paper Transformer (encoder–decoder)

Vaswani et al. encoder–decoder + copy-task demo.

| Path | Role |
|------|------|
| [`model/`](model/) | Architecture (attention, encoder, decoder, …) |
| [`training/`](training/) | Copy-task train / predict |
| [`sample-dataset/`](sample-dataset/) | `train.tsv` / `test.tsv` |
| [`output/`](output/) | Saved copy-task checkpoint |

From the **repo root**:

```bash
make train
make predict TEXT="fast big bird song want"
```

(`makefile` sets `PYTHONPATH=transformer` so `python -m training` resolves.)
