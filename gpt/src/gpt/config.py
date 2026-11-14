"""Hyperparameters for the mini GPT (decoder-only) chat demo."""

from pathlib import Path

PAD_IDX = 0
BOS_IDX = 1
EOS_IDX = 2
UNK_IDX = 3

# gpt/src/gpt/config.py → package root is gpt/
_GPT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = _GPT_ROOT / "sample-dataset"
OUTPUT_DIR = _GPT_ROOT / "output"
TRAIN_FILE = DATA_DIR / "chat-train.txt"
MAX_LEN = 32
BATCH_SIZE = 32
EPOCHS = 80
WARMUP = 200

D_MODEL = 128
N = 4
D_FF = 512
H = 4
DROPOUT = 0.1

LOG_EVERY = 50
MAX_NEW_TOKENS = 20
