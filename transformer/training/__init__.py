"""Training utilities for the sample-dataset Transformer demo."""

from __future__ import annotations

from typing import Any

from .checkpoint import load_checkpoint, save_checkpoint
from .decode import evaluate, greedy_decode
from .loop import train
from .loss import LabelSmoothingLoss, noam_lambda

__all__ = [
    "train",
    "evaluate",
    "greedy_decode",
    "LabelSmoothingLoss",
    "noam_lambda",
    "save_checkpoint",
    "load_checkpoint",
    "predict",
]


def __getattr__(name: str) -> Any:
    # Lazy import so `python -m training.predict` does not preload this module.
    if name == "predict":
        from .predict import predict

        return predict
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
