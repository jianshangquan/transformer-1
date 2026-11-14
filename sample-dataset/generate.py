"""Regenerate train.tsv / test.tsv with a closed-vocab fixed-length copy task."""

from __future__ import annotations

import random
from pathlib import Path

WORDS = [
    "i",
    "you",
    "he",
    "she",
    "we",
    "they",
    "like",
    "see",
    "want",
    "read",
    "play",
    "sing",
    "cat",
    "dog",
    "bird",
    "book",
    "car",
    "song",
    "red",
    "blue",
    "big",
    "small",
    "fast",
    "slow",
    "the",
    "a",
    "to",
    "and",
    "is",
    "can",
]

SEQ_LEN = 5  # content tokens; BOS is added at encode time


def make_pairs(n: int) -> list[str]:
    pairs = []
    for _ in range(n):
        seq = " ".join(random.choices(WORDS, k=SEQ_LEN))
        pairs.append(f"{seq}\t{seq}")
    return pairs


def main() -> None:
    random.seed(42)
    out = Path(__file__).resolve().parent
    train = ["src\ttgt", *make_pairs(2000)]
    test = ["src\ttgt", *make_pairs(200)]
    (out / "train.tsv").write_text("\n".join(train) + "\n", encoding="utf-8")
    (out / "test.tsv").write_text("\n".join(test) + "\n", encoding="utf-8")
    print(f"Wrote {len(train) - 1} train and {len(test) - 1} test examples to {out}")


if __name__ == "__main__":
    main()
