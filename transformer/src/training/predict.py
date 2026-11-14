"""Run greedy copy inference with a checkpoint from output/."""

from __future__ import annotations

import argparse
import sys

import torch

from model import make_src_mask

from .checkpoint import load_checkpoint
from .config import BOS_IDX, OUTPUT_DIR, PAD_IDX
from .decode import greedy_decode
from .dataset import Vocab


def encode_src(text: str, vocab: Vocab, max_len: int, device: torch.device) -> torch.Tensor:
    """Encode a space-separated sentence as [BOS] + tokens (padded/truncated to max_len)."""
    tokens = text.strip().split()
    content_len = max_len - 1
    ids = [BOS_IDX] + vocab.encode(tokens)[:content_len]
    if len(ids) < max_len:
        ids = ids + [PAD_IDX] * (max_len - len(ids))
    return torch.tensor([ids], dtype=torch.long, device=device)


@torch.no_grad()
def predict(text: str, output_dir: str | None = None) -> str:
    """Load the checkpoint and copy-decode one sentence. Returns predicted words."""
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model, vocab, config = load_checkpoint(output_dir or OUTPUT_DIR, device=device)
    max_len = int(config["max_len"])

    src = encode_src(text, vocab, max_len, device)
    src_mask = make_src_mask(src, PAD_IDX)
    pred_ids = greedy_decode(model, src, src_mask, max_len=max_len - 1)
    words = vocab.decode(pred_ids[0].tolist())
    return " ".join(words)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Copy-decode text with the trained Transformer")
    parser.add_argument(
        "text",
        nargs="?",
        default=None,
        help='Input words, e.g. "fast big bird song want"',
    )
    parser.add_argument(
        "--output-dir",
        default=str(OUTPUT_DIR),
        help="Checkpoint directory (default: output/)",
    )
    args = parser.parse_args(argv)

    if args.text is None:
        print('Usage: python -m training.predict "fast big bird song want"')
        sys.exit(1)

    result = predict(args.text, output_dir=args.output_dir)
    print(f"src:  {args.text}")
    print(f"pred: {result}")


if __name__ == "__main__":
    main()
