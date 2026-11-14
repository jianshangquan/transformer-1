"""Save and load trained model checkpoints under output/."""

from __future__ import annotations

import json
from pathlib import Path

import torch
import torch.nn as nn

from model import make_model

from .config import D_FF, D_MODEL, DROPOUT, H, MAX_LEN, N
from .dataset import Vocab


def save_checkpoint(
    output_dir: Path,
    model: nn.Module,
    vocab: Vocab,
    accuracy: float,
) -> Path:
    """Write model.pt, vocab.json, and config.json to output_dir."""
    output_dir.mkdir(parents=True, exist_ok=True)

    ckpt_path = output_dir / "model.pt"
    torch.save(model.state_dict(), ckpt_path)

    vocab_path = output_dir / "vocab.json"
    vocab_path.write_text(
        json.dumps(vocab.word_to_idx, indent=2, ensure_ascii=True) + "\n",
        encoding="utf-8",
    )

    config = {
        "vocab_size": len(vocab),
        "max_len": MAX_LEN,
        "N": N,
        "d_model": D_MODEL,
        "d_ff": D_FF,
        "h": H,
        "dropout": DROPOUT,
        "test_accuracy": accuracy,
    }
    config_path = output_dir / "config.json"
    config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")

    return ckpt_path


def load_checkpoint(
    output_dir: str | Path,
    device: torch.device | None = None,
) -> tuple[nn.Module, Vocab, dict]:
    """Load model, vocab, and config from a previous save_checkpoint run."""
    output_dir = Path(output_dir)
    if device is None:
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    config = json.loads((output_dir / "config.json").read_text(encoding="utf-8"))
    word_to_idx = json.loads((output_dir / "vocab.json").read_text(encoding="utf-8"))
    vocab = Vocab(word_to_idx)

    model = make_model(
        config["vocab_size"],
        config["vocab_size"],
        N=config["N"],
        d_model=config["d_model"],
        d_ff=config["d_ff"],
        h=config["h"],
        dropout=config["dropout"],
    )
    state = torch.load(output_dir / "model.pt", map_location=device, weights_only=True)
    model.load_state_dict(state)
    model.to(device)
    model.eval()
    return model, vocab, config
