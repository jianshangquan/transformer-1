"""Padding and causal attention masks.

မြန်မာ — mask ဆိုတာ ဘာလဲ
------------------------
Attention score တချို့ကို မသုံးစေရန် ပိတ်သည်။
  True  = ကြည့်ခွင့်ရှိ (keep)
  False = ပိတ် (softmax မတိုင်မီ -inf → အလေး ≈ 0)

အမျိုးအစား:
  1) pad mask      — <pad> token ကို မကြည့်
  2) causal mask   — အနာဂတ် token ကို မကြည့် (ဘယ်→ညာ သာ)
  3) tgt mask      — pad ∧ causal (decoder self-attn)
"""

from __future__ import annotations

from typing import Optional

import torch


def subsequent_mask(size: int, device: Optional[torch.device] = None) -> torch.Tensor:
    """Causal (subsequent) mask — အနာဂတ် ပိတ်။

    မြန်မာ
    -----
    torch.tril = အောက်တြိဂံ (lower triangle) ၁၊ အပေါ် ၀။
    နေရာ i က key j ကို ကြည့်နိုင်သည်မှာ j <= i သာ။

    ဥပမာ size=4:
          k0 k1 k2 k3
      q0  T  F  F  F
      q1  T  T  F  F
      q2  T  T  T  F
      q3  T  T  T  T

    ပုံစံ: (1, size, size) — batch ဘက် broadcast
    GPT / decoder self-attn တွင် မရှိမဖြစ်။
    """
    return torch.tril(torch.ones(size, size, dtype=torch.bool, device=device)).unsqueeze(0)


def make_pad_mask(tokens: torch.Tensor, pad_idx: int = 0) -> torch.Tensor:
    """Pad မဟုတ်သော နေရာ True။

    မြန်မာ: tokens != pad → True
    ပုံစံ: (batch, 1, seq) — attention ၏ key ဘက် mask လုပ်ရန် အဆင်ပြေ
    """
    return (tokens != pad_idx).unsqueeze(1)


def make_src_mask(src: torch.Tensor, pad_idx: int = 0) -> torch.Tensor:
    """Source (encoder) mask = pad mask သာ။

    မြန်မာ
    -----
    Encoder self-attn နှင့် decoder cross-attn ၏ key ဘက်တွင် သုံး။
    src ထဲ <pad> ကို အာရုံမစိုက်စေရန်။
    ပုံစံ: (batch, 1, src_len)
    """
    return make_pad_mask(src, pad_idx)


def make_tgt_mask(tgt: torch.Tensor, pad_idx: int = 0) -> torch.Tensor:
    """Target (decoder self-attn) mask = pad ∧ causal။

    မြန်မာ
    -----
    Decoder က:
      - နောက်မှလာမည့် tgt စကားလုံး မကြည့်ရ (causal)
      - <pad> မကြည့်ရ
    နှစ်ခုလုံး True ဖြစ်မှသာ ကြည့်ခွင့်ရှိ (AND)။

    ပုံစံ: (batch, tgt_len, tgt_len)
    """
    pad = make_pad_mask(tgt, pad_idx)  # (batch, 1, tgt_len)
    causal = subsequent_mask(tgt.size(1), device=tgt.device)  # (1, tgt_len, tgt_len)
    return pad & causal
