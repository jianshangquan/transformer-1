"""Word-level chat corpus for next-token LM training.

မြန်မာ — အသေးစိတ်
-----------------
ဤဖိုင်၏ တာဝန်: စာသားချတ် → ကိန်းဂဏန်း id → သင်ကြားရန် (x, y)။

အဆင့်များ:
  1) chat-train.txt ဖတ်
  2) vocab တည်ဆောက် (စကားလုံး ↔ id)
  3) တစ်လိုင်းချင်း [BOS] … [EOS] + pad
  4) collate ဖြင့် နောက်-token ပစ်မှတ် y ဖန်တီး

မော်ဒယ်က စာသား တိုက်ရိုက် မစား — id tensor သာ စားသည်။
"""

from __future__ import annotations

import re
from pathlib import Path

import torch

from config import BOS_IDX, EOS_IDX, PAD_IDX, UNK_IDX

# Latin words stay whole.
# Chinese: one CJK character per token.
# Burmese: contiguous Myanmar-script run = one token (keeps stacked vowels intact).
_TOKEN_RE = re.compile(
    r"[\u1000-\u109F\uAA60-\uAA7F\uA9E0-\uA9FF]+"
    r"|[\u4e00-\u9fff]"
    r"|[A-Za-z0-9_]+"
    r"|[^\s\u1000-\u109F\uAA60-\uAA7F\uA9E0-\uA9FF\u4e00-\u9fffA-Za-z0-9_]"
)


def is_cjk(ch: str) -> bool:
    return bool(ch) and "\u4e00" <= ch <= "\u9fff"


def is_myanmar(ch: str) -> bool:
    if not ch:
        return False
    o = ord(ch)
    return (
        0x1000 <= o <= 0x109F
        or 0xAA60 <= o <= 0xAA7F
        or 0xA9E0 <= o <= 0xA9FF
    )


def tokenize(text: str) -> list[str]:
    """Split text for English, Chinese characters, and Burmese words.

    English: word pieces (hello, cpu)
    Chinese: one character per token (你, 好)
    Burmese: one Myanmar-script word run per token (မင်္ဂလာပါ)
    """
    return _TOKEN_RE.findall(text)


def detokenize(tokens: list[str]) -> str:
    """Join tokens; no space between consecutive Chinese characters."""
    if not tokens:
        return ""
    out = tokens[0]
    for t in tokens[1:]:
        # Chinese chars glue; Burmese words keep a space (modern orthography).
        if is_cjk(out[-1]) and is_cjk(t[0]):
            out += t
        else:
            out += " " + t
    return out


class Vocab:
    """စကားလုံး ↔ ကိန်းဂဏန်း id အဘိဓာန်။

    မြန်မာ
    -----
    word_to_idx : "hello" → ၃၅
    idx_to_word : ၃၅ → "hello"
    encode: မရှိသော စကားလုံး → UNK_IDX (chat တွင် အမှိုက် ဖြစ်တတ်)
    """

    def __init__(self, word_to_idx: dict[str, int]) -> None:
        self.word_to_idx = word_to_idx
        self.idx_to_word = {i: w for w, i in word_to_idx.items()}

    def __len__(self) -> int:
        return len(self.word_to_idx)

    def encode(self, tokens: list[str]) -> list[int]:
        """စကားလုံးစာရင်း → id စာရင်း (မရှိရင် UNK)။"""
        return [self.word_to_idx.get(t, UNK_IDX) for t in tokens]

    def decode(self, ids: list[int], skip_special: bool = True) -> list[str]:
        """id စာရင်း → စကားလုံးစာရင်း (ပုံမှန်အားဖြင့် pad/bos/eos ချန်)။"""
        special = {PAD_IDX, BOS_IDX, EOS_IDX} if skip_special else set()
        return [self.idx_to_word[i] for i in ids if i not in special and i in self.idx_to_word]


def build_vocab(lines: list[str]) -> Vocab:
    """လေ့ကျင့်စာကြောင်းများမှ vocab တည်ဆောက်သည်။

    မြန်မာ: အရင် special ၄ ခု ပုံသေ id၊ ပြီးမှ ကျန်စကားလုံးများကို စဉ်လိုက် ထည့်။
    """
    words = sorted({w for line in lines for w in tokenize(line)})
    word_to_idx = {
        "<pad>": PAD_IDX,
        "<bos>": BOS_IDX,
        "<eos>": EOS_IDX,
        "<unk>": UNK_IDX,
    }
    for w in words:
        if w not in word_to_idx:
            word_to_idx[w] = len(word_to_idx)
    return Vocab(word_to_idx)


def load_lines(path: Path) -> list[str]:
    """ဖိုင်မှ ဗလာမဟုတ်သော စာကြောင်းများ ဖတ်သည်။"""
    return [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


class ChatLMDataset:
    """ဥပမာတစ်ခုချင်း: [BOS] + tokens + [EOS]၊ max_len အထိ ဖြတ်/pad။

    မြန်မာ
    -----
    ဥပမာလိုင်း: "user : hello bot : hi there"
    → ids = [BOS, user, :, hello, bot, :, hi, there, EOS, PAD, PAD, ...]
    အရှည်အားလုံး MAX_LEN တူအောင် pad — batch တင်ရန် လိုသည်။
    """

    def __init__(self, lines: list[str], vocab: Vocab, max_len: int) -> None:
        self.vocab = vocab
        self.max_len = max_len
        self.examples: list[list[int]] = []
        for line in lines:
            ids = [BOS_IDX] + vocab.encode(tokenize(line)) + [EOS_IDX]
            ids = ids[:max_len]
            if len(ids) < 3:
                continue
            ids = ids + [PAD_IDX] * (max_len - len(ids))
            self.examples.append(ids)

    def __len__(self) -> int:
        return len(self.examples)

    def __getitem__(self, idx: int) -> list[int]:
        return self.examples[idx]


def load_chat_dataset(path: Path, max_len: int) -> tuple[ChatLMDataset, Vocab]:
    """chat-train.txt ဖတ် → (dataset, vocab)။ train.py က ဤကို ခေါ်သည်။"""
    lines = load_lines(path)
    vocab = build_vocab(lines)
    return ChatLMDataset(lines, vocab, max_len), vocab


def collate(batch: list[list[int]], device: torch.device) -> tuple[torch.Tensor, torch.Tensor]:
    """input x နှင့် နောက် token ပစ်မှတ် y (တစ်ခု ရွှေ့ထား)။

    မြန်မာ — ဘာကြောင့် shift လုပ်သလဲ
    --------------------------------
    Language model = နေရာ t တွင် နောက်စကားလုံး ခန့်မှန်းရန်။
    ထို့ကြောင့် မော်ဒယ်က ဘယ်ဘက် prefix မြင်ရပြီး ညာဘက် နောက်တစ်လုံးကို မှန်းသည်။

    ဥပမာ: tokens = [A B C D]
      x = [A B C]   ← မော်ဒယ် မြင်ရသည်
      y = [B C D]   ← ခန့်မှန်းရမည်
    """
    data = torch.tensor(batch, dtype=torch.long, device=device)
    x = data[:, :-1]
    y = data[:, 1:]
    return x, y
