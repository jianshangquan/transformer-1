"""Save / load mini GPT checkpoints under gpt/output/.

မြန်မာ — အသေးစိတ်
-----------------
သင်ပြီးလျှင် မော်ဒယ်ကို ဖိုင်သို့ ရေး၊ chat ချိန်တွင် ပြန်ဖွင့်သည်။

သိမ်းသည့် ဖိုင် ၃ ခု (OUTPUT_DIR = gpt/output/):
  model.pt     — အလေးချိန်များ (state_dict)
  vocab.json   — စကားလုံး → id (chat encode/decode အတွက် မဖြစ်မနေ)
  config.json  — N, d_model, d_ff, h, dropout, vocab_size, …

ဘာကြောင့် ခွဲသိမ်းသလဲ
  - model.pt တစ်ခုတည်းဖြင့် vocab မသိရ → စာသား ပြန်မဖော်နိုင်
  - config မရှိရင် မော်ဒယ် အရွယ် မှားတည်ဆောက်နိုင်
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
    """မော်ဒယ် + vocab + config ကို gpt/output/ ထဲ ရေးသည်။

    မြန်မာ: train.py အဆုံးတွင် ခေါ်သည်။ final_loss ကို config ထဲ မှတ်သည်။
    """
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


def try_resume_weights(
    output_dir: Path,
    model: GPT,
    vocab_size: int,
    device: torch.device,
) -> tuple[bool, str]:
    """Load existing model.pt into `model` when architecture/vocab match.

    Returns (resumed, message). If vocab grew or config differs, skips resume
    so training starts fresh instead of crashing on shape mismatch.
    """
    ckpt = output_dir / "model.pt"
    config_path = output_dir / "config.json"
    if not ckpt.exists():
        return False, "no checkpoint (training from scratch)"
    if not config_path.exists():
        return False, "model.pt found but config.json missing (training from scratch)"

    config = json.loads(config_path.read_text(encoding="utf-8"))
    expected = {
        "vocab_size": vocab_size,
        "N": N,
        "d_model": D_MODEL,
        "d_ff": D_FF,
        "h": H,
    }
    for key, want in expected.items():
        got = config.get(key)
        if got != want:
            return (
                False,
                f"checkpoint {key}={got} != current {want} (training from scratch)",
            )

    state = torch.load(ckpt, map_location=device, weights_only=True)
    if "pe.pe" in state and state["pe.pe"].shape != model.pe.pe.shape:
        del state["pe.pe"]
    model.load_state_dict(state, strict=False)
    model.to(device)
    prev_loss = config.get("final_loss")
    loss_note = f", previous loss={prev_loss:.4f}" if isinstance(prev_loss, (int, float)) else ""
    return True, f"resumed weights from {ckpt.name}{loss_note}"


def load_checkpoint(
    output_dir: str | Path,
    device: torch.device | None = None,
) -> tuple[GPT, Vocab, dict]:
    """checkpoint မှ မော်ဒယ် ပြန်တည်ဆောက် (chat အတွက်)။

    မြန်မာ အဆင့်များ
    --------------
    1) config.json / vocab.json ဖတ်
    2) GPT(...) ဖန်တီး — max_len ကို အနည်းဆုံး ၂၅၆ ထား (ထုတ်လုပ် ပိုရှည်နိုင်)
    3) model.pt အလေးချိန် တင်
    4) pe.pe ပုံစံ မတူရင် ကျော် (sinusoidal PE ပြန်တွက်နိုင်)
    5) eval() — dropout ပိတ်၊ ခန့်မှန်းမှု တည်ငြိမ်
    """
    output_dir = Path(output_dir)
    if device is None:
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    config = json.loads((output_dir / "config.json").read_text(encoding="utf-8"))
    word_to_idx = json.loads((output_dir / "vocab.json").read_text(encoding="utf-8"))
    vocab = Vocab(word_to_idx)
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
