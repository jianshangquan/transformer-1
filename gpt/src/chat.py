"""Interactive mini-GPT chat (decoder-only next-token generation).

မြန်မာရှင်းလင်းချက်
-----------------
သင်ပြီးသား မော်ဒယ်ဖြင့် စကားပြောသည်။
အသုံးပြုသူ စာသားကို လေ့ကျင့်ပုံစံအတိုင်း
  "user : ... bot :"
ဟု ထုပ်ပြီး မော်ဒယ်က bot ဘက်ကို ဆက်ရေးသည်။
"""

from __future__ import annotations

import argparse

import torch

from checkpoint import load_checkpoint
from config import BOS_IDX, EOS_IDX, MAX_NEW_TOKENS, OUTPUT_DIR
from dataset import Vocab


def encode_prompt(text: str, vocab: Vocab, device: torch.device) -> torch.Tensor:
    """အသုံးပြုသူ စာသားကို လေ့ကျင့်ပုံစံ prompt id များအဖြစ် ပြောင်းသည်။"""
    # လေ့ကျင့်ဒေတာနှင့် တူအောင်: "user : ... bot :"
    tokens = f"user : {text.strip()} bot :".split()
    ids = [BOS_IDX] + vocab.encode(tokens)
    return torch.tensor([ids], dtype=torch.long, device=device)


@torch.no_grad()
def reply(text: str, output_dir: str | None = None, max_new_tokens: int = MAX_NEW_TOKENS) -> str:
    """စာတစ်ကြောင်းပေး → bot ၏ အဖြေ စာသား ပြန်ပေးသည်။"""
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model, vocab, _ = load_checkpoint(output_dir or OUTPUT_DIR, device=device)
    prompt = encode_prompt(text, vocab, device)
    out = model.generate(prompt, max_new_tokens=max_new_tokens, eos_idx=EOS_IDX)
    # prompt အပြီးမှ ဖန်တီးထားသော token များသာ ယူ
    new_ids = out[0, prompt.size(1) :].tolist()
    words = vocab.decode(new_ids, skip_special=True)
    if "user" in words:
        words = words[: words.index("user")]
    return " ".join(words).strip() or "(no reply)"


def main() -> None:
    """တစ်ကြိမ်တည်း မေးခွန်း သို့မဟုတ် interactive စကားပြော မုဒ်။"""
    parser = argparse.ArgumentParser(description="Chat with the mini GPT")
    parser.add_argument("--output-dir", default=str(OUTPUT_DIR))
    parser.add_argument(
        "message",
        nargs="?",
        default=None,
        help="Single-shot message (omit for interactive mode)",
    )
    args = parser.parse_args()

    if not (OUTPUT_DIR if args.output_dir == str(OUTPUT_DIR) else args.output_dir):
        pass
    ckpt_dir = args.output_dir
    from pathlib import Path

    if not (Path(ckpt_dir) / "model.pt").exists():
        raise SystemExit(
            f"No checkpoint at {ckpt_dir}. Train first: make gpt-train"
        )

    if args.message is not None:
        print(f"you: {args.message}")
        print(f"bot: {reply(args.message, output_dir=ckpt_dir)}")
        return

    print("Mini GPT chat (type 'quit' to exit)")
    print("Tip: use simple words from training, e.g. hello / how are you / what is a cat")
    while True:
        try:
            text = input("you: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not text:
            continue
        if text.lower() in {"quit", "exit", "q"}:
            break
        print(f"bot: {reply(text, output_dir=ckpt_dir)}")


if __name__ == "__main__":
    main()
