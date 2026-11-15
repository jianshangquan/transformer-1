"""Interactive mini-GPT chat (decoder-only next-token generation).

မြန်မာ — အသေးစိတ်
-----------------
သင်ပြီးသား မော်ဒယ်ဖြင့် စကားပြောသည်။

အရေးကြီး အတွေး:
  မော်ဒယ်သည် "chat UI" မသိ — လေ့ကျင့်ခဲ့သော ပုံစံစာသားကို ဆက်ရေးသည်။
  ထို့ကြောင့် အသုံးပြုသူ စာကို ဤပုံစံ ထုပ်ရသည်:

      <bos> user : hello bot :

  ပြီးမှ generate() က "hi there <eos>" စသည်ဖြင့် ဆက်ထုတ်သည်။

စီးဆင်းမှု:
  စာသား → encode_prompt → load_checkpoint → generate → decode အသစ် tokens
"""

from __future__ import annotations

import argparse

import torch

from checkpoint import load_checkpoint
from config import BOS_IDX, EOS_IDX, MAX_NEW_TOKENS, OUTPUT_DIR
from dataset import Vocab, detokenize, tokenize


def encode_prompt(text: str, vocab: Vocab, device: torch.device) -> torch.Tensor:
    """အသုံးပြုသူ စာသား → လေ့ကျင့်ပုံစံ prompt ids။

    မြန်မာ: "hello" → ["user", ":", "hello", "bot", ":"] + ရှေ့တွင် BOS
    Chinese: "你好" → ["user", ":", "你", "好", "bot", ":"]
    """
    tokens = tokenize(f"user : {text.strip()} bot :")
    ids = [BOS_IDX] + vocab.encode(tokens)
    return torch.tensor([ids], dtype=torch.long, device=device)


@torch.no_grad()
def reply(text: str, output_dir: str | None = None, max_new_tokens: int = MAX_NEW_TOKENS) -> str:
    """စာတစ်ကြောင်း → bot အဖြေ စာသား။

    မြန်မာ အဆင့်များ
    --------------
    1) checkpoint ဖွင့် (model.eval — dropout ပိတ်)
    2) prompt encode
    3) generate — တစ်လုံးချင်း နမူနာ၊ <eos> ရရင် ရပ်
    4) prompt အရှည် ကျော်သော id များသာ decode
    5) "user" ထပ်ပေါ်ရင် ဖြတ် (multi-turn အမှိုက် ကာကွယ်)
    """
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model, vocab, _ = load_checkpoint(output_dir or OUTPUT_DIR, device=device)
    prompt = encode_prompt(text, vocab, device)
    out = model.generate(prompt, max_new_tokens=max_new_tokens, eos_idx=EOS_IDX)
    new_ids = out[0, prompt.size(1) :].tolist()
    words = vocab.decode(new_ids, skip_special=True)
    if "user" in words:
        words = words[: words.index("user")]
    return detokenize(words).strip() or "(no reply)"


def main() -> None:
    """တစ်ကြိမ်တည်း မေးခွန်း သို့မဟုတ် interactive မုဒ်။

    မြန်မာ
    -----
    make chat MSG="hello"  → message ပါရင် တစ်ခါထုတ်
    make chat-i            → message မပါ → loop ဖြင့် စကားပြော
    """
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
    print("Tip: english / chinese / burmese, e.g. hello / 你好 / မင်္ဂလာပါ")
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
