# Paper Transformer (encoder–decoder)

Vaswani et al. encoder–decoder + copy-task demo.

| Path | Role |
|------|------|
| [`src/model/`](src/model/) | Architecture (attention, encoder, decoder, …) |
| [`src/training/`](src/training/) | Copy-task train / predict |
| [`sample-dataset/`](sample-dataset/) | `train.tsv` / `test.tsv` |
| [`output/`](output/) | Saved copy-task checkpoint |

From the **repo root**:

```bash
make train
make predict TEXT="fast big bird song want"
```

(`makefile` sets `PYTHONPATH=gpt/src:transformer/src` so `python -m training` / `python -m train` / `python -m chat` resolve.)
