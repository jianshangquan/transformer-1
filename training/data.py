"""Batching helpers over the sample dataset."""

from __future__ import annotations

from typing import Iterator

import torch

from .dataset import CopyDataset, collate_batch


def epoch_batches(
    dataset: CopyDataset,
    batch_size: int,
    device: torch.device,
    shuffle: bool = True,
) -> Iterator[tuple[torch.Tensor, torch.Tensor, torch.Tensor]]:
    """Yield padded mini-batches for one epoch."""
    n = len(dataset)
    order = torch.randperm(n).tolist() if shuffle else list(range(n))
    for start in range(0, n, batch_size):
        idxs = order[start : start + batch_size]
        examples = [dataset[i] for i in idxs]
        yield collate_batch(examples, device)
