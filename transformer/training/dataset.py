"""Load and encode the sample-dataset train/test TSV files."""

from __future__ import annotations

from pathlib import Path

import torch

from .config import BOS_IDX, PAD_IDX, UNK_IDX


class Vocab:
    """Word vocabulary with PAD/BOS/UNK reserved ids."""

    def __init__(self, word_to_idx: dict[str, int]) -> None:
        self.word_to_idx = word_to_idx
        self.idx_to_word = {i: w for w, i in word_to_idx.items()}

    def __len__(self) -> int:
        return len(self.word_to_idx)

    def encode(self, tokens: list[str]) -> list[int]:
        return [self.word_to_idx.get(t, UNK_IDX) for t in tokens]

    def decode(self, ids: list[int], skip_special: bool = True) -> list[str]:
        special = {PAD_IDX, BOS_IDX} if skip_special else set()
        return [self.idx_to_word[i] for i in ids if i not in special and i in self.idx_to_word]


def load_tsv_pairs(path: Path) -> list[tuple[list[str], list[str]]]:
    """Load src/tgt token pairs from a TSV with a header row."""
    pairs: list[tuple[list[str], list[str]]] = []
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    for line in lines[1:]:
        if not line.strip():
            continue
        src, tgt = line.split("\t")
        pairs.append((src.split(), tgt.split()))
    return pairs


def build_vocab(pairs: list[tuple[list[str], list[str]]]) -> Vocab:
    words = sorted({w for src, tgt in pairs for w in src + tgt})
    word_to_idx = {
        "<pad>": PAD_IDX,
        "<bos>": BOS_IDX,
        "<unk>": UNK_IDX,
    }
    for word in words:
        if word not in word_to_idx:
            word_to_idx[word] = len(word_to_idx)
    return Vocab(word_to_idx)


def encode_example(
    src_tokens: list[str],
    tgt_tokens: list[str],
    vocab: Vocab,
    max_len: int,
) -> tuple[list[int], list[int], list[int]] | None:
    """Encode like the Annotated Transformer copy demo.

    seq     = [BOS] + tokens[:max_len-1]   # exact length max_len (no padding)
    tgt_inp = seq[:-1]
    tgt_out = seq[1:]
    """
    content_len = max_len - 1
    if len(src_tokens) != content_len or len(tgt_tokens) != content_len:
        return None

    src = [BOS_IDX] + vocab.encode(src_tokens)
    tgt_seq = [BOS_IDX] + vocab.encode(tgt_tokens)
    return src, tgt_seq[:-1], tgt_seq[1:]


class CopyDataset:
    """In-memory encoded copy/translation pairs from a TSV file."""

    def __init__(
        self,
        pairs: list[tuple[list[str], list[str]]],
        vocab: Vocab,
        max_len: int,
    ) -> None:
        self.vocab = vocab
        self.max_len = max_len
        self.examples: list[tuple[list[int], list[int], list[int]]] = []
        for src, tgt in pairs:
            encoded = encode_example(src, tgt, vocab, max_len)
            if encoded is not None:
                self.examples.append(encoded)

    def __len__(self) -> int:
        return len(self.examples)

    def __getitem__(self, idx: int) -> tuple[list[int], list[int], list[int]]:
        return self.examples[idx]


def load_sample_datasets(
    data_dir: Path,
    max_len: int,
) -> tuple[CopyDataset, CopyDataset, Vocab]:
    """Build vocab from train.tsv and return train/test datasets."""
    train_pairs = load_tsv_pairs(data_dir / "train.tsv")
    test_pairs = load_tsv_pairs(data_dir / "test.tsv")
    vocab = build_vocab(train_pairs)
    train_ds = CopyDataset(train_pairs, vocab, max_len)
    test_ds = CopyDataset(test_pairs, vocab, max_len)
    return train_ds, test_ds, vocab


def collate_batch(
    examples: list[tuple[list[int], list[int], list[int]]],
    device: torch.device,
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    src = torch.tensor([e[0] for e in examples], dtype=torch.long, device=device)
    tgt_inp = torch.tensor([e[1] for e in examples], dtype=torch.long, device=device)
    tgt_out = torch.tensor([e[2] for e in examples], dtype=torch.long, device=device)
    return src, tgt_inp, tgt_out
