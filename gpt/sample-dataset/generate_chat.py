"""Generate a tiny chat corpus for the mini GPT demo."""

from __future__ import annotations

import random
from pathlib import Path

random.seed(7)

# (name, article, description, habitat, sound or "")
ANIMALS = [
    ("cat", "a", "small soft animal", "in a house", "meow"),
    ("dog", "a", "friendly loyal animal", "in a house", "woof"),
    ("bird", "a", "animal that can fly", "in trees and sky", ""),
    ("fish", "a", "animal that lives in water", "in the water", ""),
    ("horse", "a", "big strong animal", "on a farm", ""),
    ("cow", "a", "farm animal", "on a farm", "moo"),
    ("pig", "a", "farm animal", "on a farm", "oink"),
    ("duck", "a", "bird that can swim", "near water", "quack"),
    ("frog", "a", "animal that can jump", "near water", ""),
    ("rabbit", "a", "soft small animal", "in a field", ""),
    ("mouse", "a", "tiny animal", "in a house", ""),
    ("bear", "a", "big strong animal", "in the wild", ""),
    ("lion", "a", "big wild cat", "in the wild", "roar"),
    ("tiger", "a", "big striped cat", "in the wild", "roar"),
    ("elephant", "an", "very big animal", "in the wild", ""),
    ("monkey", "a", "animal that can climb trees", "in trees", ""),
    ("snake", "a", "long thin animal", "in the wild", ""),
    ("turtle", "a", "animal with a hard shell", "near water", ""),
    ("chicken", "a", "farm bird", "on a farm", ""),
    ("sheep", "a", "soft farm animal", "on a farm", "baa"),
    ("fox", "a", "clever wild animal", "in the wild", ""),
    ("wolf", "a", "wild dog", "in the wild", "howl"),
    ("bee", "a", "tiny insect that makes honey", "in flowers", ""),
    ("ant", "an", "tiny insect", "on the ground", ""),
    ("whale", "a", "very big ocean animal", "in the ocean", ""),
    ("dolphin", "a", "smart ocean animal", "in the ocean", ""),
    ("shark", "a", "big ocean animal", "in the ocean", ""),
    ("penguin", "a", "bird that can swim", "in the cold", ""),
    ("owl", "an", "bird that flies at night", "in trees", ""),
    ("eagle", "an", "big bird that can fly high", "in the sky", ""),
    ("deer", "a", "fast wild animal", "in the forest", ""),
    ("goat", "a", "farm animal", "on a farm", ""),
    ("zebra", "a", "wild animal with stripes", "in the wild", ""),
    ("giraffe", "a", "tall wild animal", "in the wild", ""),
    ("panda", "a", "soft black and white bear", "in the forest", ""),
    ("koala", "a", "soft animal that climbs trees", "in trees", ""),
    ("kangaroo", "a", "animal that can jump far", "in the wild", ""),
    ("crocodile", "a", "big animal that can swim", "near water", ""),
    ("spider", "a", "tiny animal that makes a web", "on the ground", ""),
    ("butterfly", "a", "insect with pretty wings", "in flowers", ""),
]

FLY = {"bird", "eagle", "owl", "duck", "butterfly", "bee"}
NO_FLY = {"cat", "dog", "cow", "pig", "sheep", "horse", "goat", "rabbit", "mouse"}
SWIM = {"fish", "duck", "frog", "whale", "dolphin", "shark", "penguin", "turtle", "crocodile"}
JUMP = {"frog", "rabbit", "kangaroo"}
CLIMB = {"monkey", "koala", "panda", "cat"}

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
    ("i like books", "books are fun to read"),
    ("tell me a joke", "why did the bird sing because it liked the song"),
    ("are you a robot", "i am a tiny transformer model"),
    ("help me", "sure tell me what you need"),
    ("what time is it", "i do not know the time"),
    ("where are you", "i live in this computer"),
    ("what animal can fly", "a bird can fly"),
    ("what animal can swim", "a fish can swim"),
    ("what animal is soft", "a cat is soft and cute"),
    ("what animal is big", "an elephant is very big"),
    ("name a farm animal", "a cow is a farm animal"),
    ("name a wild animal", "a lion is a wild animal"),
    ("name a pet animal", "a dog is a pet animal"),
    ("name an ocean animal", "a whale is an ocean animal"),
]


def pluralize(name: str) -> str:
    if name.endswith("y") and name not in {"monkey", "donkey"}:
        return name[:-1] + "ies"
    if name in {"sheep", "deer", "fish"}:
        return name
    if name.endswith(("s", "x", "ch", "sh")):
        return name + "es"
    return name + "s"


def animal_templates() -> list[tuple[str, str]]:
    pairs: list[tuple[str, str]] = []
    for name, art, desc, place, sound in ANIMALS:
        plural = pluralize(name)
        pairs.append((f"what is {art} {name}", f"{art} {name} is a {desc}"))
        pairs.append((f"tell me about {plural}", f"{plural} are {desc}"))
        pairs.append((f"i like {plural}", f"{plural} are cute animals"))
        pairs.append((f"where do {plural} live", f"{plural} live {place}"))
        pairs.append((f"is {art} {name} an animal", f"yes {art} {name} is an animal"))
        if sound:
            pairs.append((f"what does {art} {name} say", f"{art} {name} says {sound}"))
        if name in FLY:
            pairs.append((f"do {plural} fly", f"yes {plural} can fly"))
        if name in NO_FLY:
            pairs.append((f"do {plural} fly", f"no {plural} do not fly"))
        if name in SWIM:
            pairs.append((f"do {plural} swim", f"yes {plural} can swim"))
        if name in JUMP:
            pairs.append((f"do {plural} jump", f"yes {plural} can jump"))
        if name in CLIMB:
            pairs.append((f"do {plural} climb", f"yes {plural} can climb"))
        if name == "snake":
            pairs.append(("do snakes have legs", "no snakes do not have legs"))
    return pairs


def format_turn(user: str, bot: str) -> str:
    return f"user : {user} bot : {bot}"


def main() -> None:
    out = Path(__file__).resolve().parent / "chat-train.txt"
    lines: list[str] = []

    all_templates = TEMPLATES + animal_templates()

    for _ in range(50):
        for user, bot in all_templates:
            lines.append(format_turn(user, bot))

    animal_only = animal_templates()
    for _ in range(40):
        random.shuffle(animal_only)
        for user, bot in animal_only:
            lines.append(format_turn(user, bot))

    multi = [
        "user : hello bot : hi there user : how are you bot : i am fine thanks",
        "user : hi bot : hello how can i help user : what is your name bot : i am a mini gpt bot",
        "user : hey bot : hey what do you need user : tell me a joke bot : why did the bird sing because it liked the song",
        "user : good morning bot : good morning how are you user : i like cats bot : cats are cute animals",
        "user : who are you bot : i am a small language model user : thank you bot : you are welcome",
        "user : what can you do bot : i can chat with simple words user : bye bot : goodbye see you later",
        "user : what is a cat bot : a cat is a small soft animal user : i like cats bot : cats are cute animals",
        "user : what is a dog bot : a dog is a friendly loyal animal user : do dogs fly bot : no dogs do not fly",
        "user : what is a bird bot : a bird is a animal that can fly user : do birds fly bot : yes birds can fly",
        "user : what is a fish bot : a fish is a animal that lives in water user : do fish swim bot : yes fish can swim",
        "user : name a farm animal bot : a cow is a farm animal user : what does a cow say bot : a cow says moo",
        "user : name a wild animal bot : a lion is a wild animal user : what is a lion bot : a lion is a big wild cat",
        "user : what animal can fly bot : a bird can fly user : what animal can swim bot : a fish can swim",
        "user : tell me about dogs bot : dogs are friendly loyal animal user : i like dogs bot : dogs are cute animals",
        "user : what is an elephant bot : an elephant is a very big animal user : i like elephants bot : elephants are cute animals",
        "user : where do birds live bot : birds live in trees and sky user : where do fish live bot : fish live in the water",
        "user : what is a whale bot : a whale is a very big ocean animal user : where do whales live bot : whales live in the ocean",
        "user : what is a penguin bot : a penguin is a bird that can swim user : do penguins swim bot : yes penguins can swim",
        "user : what is a panda bot : a panda is a soft black and white bear user : i like pandas bot : pandas are cute animals",
        "user : what is a giraffe bot : a giraffe is a tall wild animal user : name a wild animal bot : a lion is a wild animal",
        "user : what does a duck say bot : a duck says quack user : what does a sheep say bot : a sheep says baa",
        "user : what is a dolphin bot : a dolphin is a smart ocean animal user : do dolphins swim bot : yes dolphins can swim",
        "user : what is a kangaroo bot : a kangaroo is a animal that can jump far user : do kangaroos jump bot : yes kangaroos can jump",
        "user : tell me about cats bot : cats are small soft animal user : what does a cat say bot : a cat says meow",
        "user : what is a shark bot : a shark is a big ocean animal user : name an ocean animal bot : a whale is an ocean animal",
        "user : what is a zebra bot : a zebra is a wild animal with stripes user : what is a tiger bot : a tiger is a big striped cat",
        "user : what is an owl bot : an owl is a bird that flies at night user : do owls fly bot : yes owls can fly",
        "user : i like rabbits bot : rabbits are cute animals user : do rabbits jump bot : yes rabbits can jump",
    ]
    for _ in range(120):
        lines.extend(multi)

    random.shuffle(lines)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Templates: {len(all_templates)} | Wrote {len(lines)} chat lines to {out}")


if __name__ == "__main__":
    main()
