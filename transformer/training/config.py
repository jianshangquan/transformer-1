"""Hyperparameters for the sample-dataset training demo."""

from pathlib import Path

# Special tokens
PAD_IDX = 0
BOS_IDX = 1
UNK_IDX = 2

# Data (content length 5 + leading BOS => MAX_LEN 6)
DATA_DIR = Path(__file__).resolve().parent.parent / "sample-dataset"
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"
MAX_LEN = 6
BATCH_SIZE = 32
EPOCHS = 150
WARMUP = 400

# Model (small demo config)
D_MODEL = 128
N = 2
D_FF = 512
H = 4
DROPOUT = 0.1
LABEL_SMOOTHING = 0.0  # exact copy; smoothing softens the target distribution

# Logging / eval
LOG_EVERY = 50
EVAL_EXAMPLES = 5
