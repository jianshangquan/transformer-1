"""Save / load mini GPT checkpoints under gpt/output/.

မြန်မာရှင်းလင်းချက်
-----------------
သင်ပြီးသား မော်ဒယ်ကို သိမ်း / ပြန်ဖွင့်သည်။
သိမ်းသည့် ဖိုင်များ:
  - model.pt     → အလေးချိန်များ
  - vocab.json   → စကားလုံး ↔ id
  - config.json  → မော်ဒယ် အရွယ်အစား သတ်မှတ်ချက်
"""

from __future__ import annotations

import json
from pathlib import Path

import torch

from config import D_FF, D_MODEL, DROPOUT, H, MAX_LEN, N
from dataset import Vocab
from gpt_model import GPT


def save_checkpoint(
    output_dir: Path,
    model: GPT,
    vocab: Vocab,
    loss: float,
) -> Path:
    """မော်ဒယ် + vocab + config ကို gpt/output/ ထဲ ရေးသည်။"""
    output_dir.mkdir(parents=True, exist_ok=True)
    ckpt = output_dir / "model.pt"
    torch.save(model.state_dict(), ckpt)
    (output_dir / "vocab.json").write_text(
        json.dumps(vocab.word_to_idx, indent=2) + "\n", encoding="utf-8"
    )
    config = {
        "vocab_size": len(vocab),
        "max_len": MAX_LEN,
        "N": N,
        "d_model": D_MODEL,
        "d_ff": D_FF,
        "h": H,
        "dropout": DROPOUT,
        "final_loss": loss,
    }
    (output_dir / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    return ckpt


def load_checkpoint(
    output_dir: str | Path,
    device: torch.device | None = None,
) -> tuple[GPT, Vocab, dict]:
    """သိမ်းထားသော checkpoint မှ မော်ဒယ် ပြန်တည်ဆောက်သည် (chat အတွက်)။"""
    output_dir = Path(output_dir)
    if device is None:
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    config = json.loads((output_dir / "config.json").read_text(encoding="utf-8"))
    word_to_idx = json.loads((output_dir / "vocab.json").read_text(encoding="utf-8"))
    vocab = Vocab(word_to_idx)
    # ထုတ်လုပ်ချိန်မှာ train max_len ထက် ပိုရှည်နိုင် — PE buffer ပိုကြီးခွင့်ပြု
    # sinusoidal PE ဖြစ်၍ ပုံစံ မတူရင် pe.pe ကို ကျော်နိုင်သည်
    max_len = max(int(config["max_len"]), 256)
    model = GPT(
        config["vocab_size"],
        N=config["N"],
        d_model=config["d_model"],
        d_ff=config["d_ff"],
        h=config["h"],
        dropout=config["dropout"],
        max_len=max_len,
    )
    state = torch.load(output_dir / "model.pt", map_location=device, weights_only=True)
    if "pe.pe" in state and state["pe.pe"].shape != model.pe.pe.shape:
        del state["pe.pe"]
    model.load_state_dict(state, strict=False)
    model.to(device)
    model.eval()
    return model, vocab, config
