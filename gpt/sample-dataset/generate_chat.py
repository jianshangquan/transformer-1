"""Generate a tiny chat corpus for the mini GPT demo."""

from __future__ import annotations

import random
from pathlib import Path

random.seed(7)

TEMPLATES = [
    ("hello", "hi there"),
    ("hi", "hello how can i help"),
    ("hey", "hey what do you need"),
    ("how are you", "i am fine thanks"),
    ("how are you today", "i am doing well"),
    ("what is your name", "i am a mini gpt bot"),
    ("who are you", "i am a small language model"),
    ("what can you do", "i can chat with simple words"),
    ("thank you", "you are welcome"),
    ("thanks", "no problem"),
    ("bye", "goodbye see you later"),
    ("goodbye", "bye take care"),
    ("good morning", "good morning how are you"),
    ("good night", "good night sleep well"),
    ("what is a cat", "a cat is a small animal"),
    ("what is a dog", "a dog is a friendly animal"),
    ("what is a bird", "a bird can fly in the sky"),
    ("i like cats", "cats are cute and soft"),
    ("i like dogs", "dogs are loyal friends"),
    ("i like books", "books are fun to read"),
    ("tell me a joke", "why did the bird sing because it liked the song"),
    ("are you a robot", "i am a tiny transformer model"),
    ("help me", "sure tell me what you need"),
    ("what time is it", "i do not know the time"),
    ("where are you", "i live in this computer"),
]


def format_turn(user: str, bot: str) -> str:
    return f"user : {user} bot : {bot}"


def main() -> None:
    out = Path(__file__).resolve().parent / "chat-train.txt"
    lines: list[str] = []

    # Base templates many times with light paraphrasing noise via shuffle order
    for _ in range(40):
        for user, bot in TEMPLATES:
            lines.append(format_turn(user, bot))

    # Multi-turn snippets
    multi = [
        "user : hello bot : hi there user : how are you bot : i am fine thanks",
        "user : hi bot : hello how can i help user : what is your name bot : i am a mini gpt bot",
        "user : hey bot : hey what do you need user : tell me a joke bot : why did the bird sing because it liked the song",
        "user : good morning bot : good morning how are you user : i like cats bot : cats are cute and soft",
        "user : who are you bot : i am a small language model user : thank you bot : you are welcome",
        "user : what can you do bot : i can chat with simple words user : bye bot : goodbye see you later",
    ]
    for _ in range(80):
        lines.extend(multi)

    random.shuffle(lines)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(lines)} chat lines to {out}")


if __name__ == "__main__":
    main()
