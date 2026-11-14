"""
Train the paper Transformer on sample-dataset/ (copy task).

Uses sample-dataset/train.tsv for training and sample-dataset/test.tsv for eval.

Run: python -m training
"""

from .loop import train

if __name__ == "__main__":
    train()
