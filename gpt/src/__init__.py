"""Mini GPT package root (`gpt/src/` on PYTHONPATH).

မြန်မာ
-----
ဤဖိုလ်ဒါကို PYTHONPATH ထဲ ထည့်သောအခါ
  train, chat, gpt_model, … ကို module အဖြစ် တင်နိုင်သည်။

__getattr__ lazy import:
  python -m chat ပြေးလျှင် package init က chat ကို ကြိုတင် import မလုပ်စေရန်
  (RuntimeWarning ရှောင်ရန်)။
"""

from __future__ import annotations

from typing import Any

__all__ = ["train", "reply", "load_checkpoint"]


def __getattr__(name: str) -> Any:
    # Lazy imports so `python -m chat` / `python -m train` are not preloaded wrongly.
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
