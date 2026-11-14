"""Mini GPT: decoder-only Transformer chat demo (modules live in gpt/src/)."""

from __future__ import annotations

from typing import Any

__all__ = ["train", "reply", "load_checkpoint"]


def __getattr__(name: str) -> Any:
    # Lazy imports so `python -m chat` does not preload chat via package init.
    if name == "train":
        from train import train

        return train
    if name == "reply":
        from chat import reply

        return reply
    if name == "load_checkpoint":
        from checkpoint import load_checkpoint

        return load_checkpoint
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
