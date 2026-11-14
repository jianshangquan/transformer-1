"""Word-level chat corpus for next-token LM training.

မြန်မာရှင်းလင်းချက်
-----------------
ချတ်စာသားကို စကားလုံး (word) အလိုက် ကိန်းဂဏန်း id သို့ ပြောင်းပြီး
နောက်စကားလုံး ခန့်မှန်းသင်ကြားရန် dataset ပြင်ဆင်သည်။
"""

from __future__ import annotations

from pathlib import Path

import torch

from config import BOS_IDX, EOS_IDX, PAD_IDX, UNK_IDX


class Vocab:
    """စကားလုံး ↔ ကိန်းဂဏန်း id အဘိဓာန်။"""

    def __init__(self, word_to_idx: dict[str, int]) -> None:
        self.word_to_idx = word_to_idx
        self.idx_to_word = {i: w for w, i in word_to_idx.items()}

    def __len__(self) -> int:
        return len(self.word_to_idx)

    def encode(self, tokens: list[str]) -> list[int]:
        """စကားလုံးစာရင်း → id စာရင်း (မရှိရင် UNK)။"""
        return [self.word_to_idx.get(t, UNK_IDX) for t in tokens]

    def decode(self, ids: list[int], skip_special: bool = True) -> list[str]:
        """id စာရင်း → စကားလုံးစာရင်း။"""
        special = {PAD_IDX, BOS_IDX, EOS_IDX} if skip_special else set()
        return [self.idx_to_word[i] for i in ids if i not in special and i in self.idx_to_word]


def build_vocab(lines: list[str]) -> Vocab:
    """လေ့ကျင့်စာကြောင်းများမှ vocab တည်ဆောက်သည်။"""
    words = sorted({w for line in lines for w in line.split()})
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
    """ဥပမာတစ်ခုချင်း: [BOS] + tokens + [EOS]၊ max_len အထိ ဖြတ်/pad။"""

    def __init__(self, lines: list[str], vocab: Vocab, max_len: int) -> None:
        self.vocab = vocab
        self.max_len = max_len
        self.examples: list[list[int]] = []
        for line in lines:
            ids = [BOS_IDX] + vocab.encode(line.split()) + [EOS_IDX]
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
    """chat-train.txt ဖတ်ပြီး dataset + vocab ပြန်ပေးသည်။"""
    lines = load_lines(path)
    vocab = build_vocab(lines)
    return ChatLMDataset(lines, vocab, max_len), vocab


def collate(batch: list[list[int]], device: torch.device) -> tuple[torch.Tensor, torch.Tensor]:
    """input x နှင့် နောက် token ပစ်မှတ် y (တစ်ခု ရွှေ့ထား) ပြန်ပေးသည်။

    ဥပမာ: tokens = [A B C D]
      x = [A B C]   ← မော်ဒယ် မြင်ရသည်
      y = [B C D]   ← ခန့်မှန်းရမည်
    """
    data = torch.tensor(batch, dtype=torch.long, device=device)
    # နေရာ t တွင် နောက် token ကို ခန့်မှန်းရန် ဘယ်ဘက် prefix သုံးသည်
    x = data[:, :-1]
    y = data[:, 1:]
    return x, y
