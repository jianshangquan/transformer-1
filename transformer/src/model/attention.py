"""Scaled dot-product and multi-head attention (paper §3.2.1–3.2.2).

မြန်မာ — ဤဖိုင်က ဘာလဲ
------------------------
Attention = “ဘယ် token ကို ဘယ်လောက် အာရုံစိုက်မလဲ” တွက်သည့် အူတိုင်။

အဆင့် နှစ်လွှာ:
  1) attention()           — head တစ်ခုအတွင်း scaled dot-product
  2) MultiHeadAttention    — Q/K/V project → h head ခွဲ → attention → ပြန်ပေါင်း

သုံးရာ:
  - Encoder self-attn:  Q=K=V = src ကိုယ်စားပြု
  - Decoder masked self-attn: Q=K=V = tgt (အနာဂတ် mask)
  - Decoder cross-attn: Q = tgt, K=V = encoder memory
  - GPT (gpt_model): causal self-attn သာ

ပုံသေပုံသဏ္ဌာန် (ဤ code):
  query/key/value ထဲ attention() သို့ မရောက်မီ: (batch, h, seq, d_k)
"""

from __future__ import annotations

import math
from typing import Optional

import torch
import torch.nn as nn
import torch.nn.functional as F


def attention(
    query: torch.Tensor,
    key: torch.Tensor,
    value: torch.Tensor,
    mask: Optional[torch.Tensor] = None,
    dropout: Optional[nn.Dropout] = None,
) -> tuple[torch.Tensor, torch.Tensor]:
    """Scaled dot-product attention (စာတမ်း §3.2.1).

    မြန်မာ — ဖော်မြူလာ
    -----------------
        Attention(Q, K, V) = softmax( (Q K^T) / √d_k ) V

    အဆင့်အလိုက်:
      1) scores = Q @ K^T
         - token တိုင်းက အခြား token တိုင်းနှင့် “တူညီမှု/ဆက်စပ်မှု” အမှတ်
         - ပုံစံ: (batch, h, q_len, k_len)

      2) scores / √d_k
         - d_k ကြီးရင် dot-product ကြီးလာပြီး softmax မာကျော (တစ်ခုပဲ ၁) ဖြစ်တတ်
         - √d_k ဖြင့် စား → တည်ငြိမ်စေ (scaling)

      3) mask (ရှိလျှင်)
         - False နေရာကို -inf ထည့် → softmax ပြီး ၀ နီးပါး
         - pad မကြည့်ရန် / အနာဂတ် မကြည့်ရန် (causal)

      4) softmax(dim=-1)
         - key ဘက်အတိုင်း ဖြစ်နိုင်ခြေ (ပေါင်းလဒ် ≈ ၁)

      5) dropout (သင်ချိန်)
         - attention အလေးအချို့ ကျပန်း ပိတ် → overfitting လျှော့

      6) p_attn @ V
         - အလေးချိန်ပေါင်း value → head ထွက်ရလဒ်

    Args:
      query/key/value: (batch, h, seq, d_k)
      mask: True = ထား, False = ပိတ်; (batch, 1, ...) broadcast လုပ်နိုင်

    Returns:
      (output, p_attn) — output ပုံစံ (batch, h, q_len, d_k)
    """
    d_k = query.size(-1)

    # (..., q_len, d_k) @ (..., d_k, k_len) → (..., q_len, k_len)
    scores = torch.matmul(query, key.transpose(-2, -1)) / math.sqrt(d_k)

    if mask is not None:
        # ~mask = ပိတ်ရမည့် နေရာ → -inf
        scores = scores.masked_fill(~mask, float("-inf"))

    # key အတိုင်း ဖြစ်နိုင်ခြေ
    p_attn = F.softmax(scores, dim=-1)

    if dropout is not None:
        p_attn = dropout(p_attn)

    # အလေး × value → context vector တစ်ခုချင်း
    return torch.matmul(p_attn, value), p_attn


class MultiHeadAttention(nn.Module):
    """Multi-head attention (စာတမ်း §3.2.2).

    မြန်မာ — ဘာကြောင့် head များစွာ
    --------------------------------
    head တစ်ခုတည်းက ဆက်စပ်မှု တစ်မျိုးသာ ဖမ်းလွယ်သည်။
    h head = ချန်နယ် ခွဲပြီး မျဉ်းပြိုင် “အမြင်” များ (ဥပမာ သဒ္ဒါ / နီးစပ်စကားလုံး)။

    အရေးကြီး — parameter
    --------------------
    ဤ implementation တွင် Q/K/V/O တစ်ခုချင်းသည် Linear(d_model → d_model)။
    ပြီးမှ reshape ဖြင့် h head ခွဲသည် (d_k = d_model / h)။
    ထို့ကြောင့် h တိုးရုံဖြင့် QKV weight အရေအတွက် မတိုး
    (d_model ပုံသေထားလျှင်) — head က channel ခွဲခြင်းသာ။

    parameter တစ်ခု MHA (bias အပါ):
      4 × (d_model × d_model + d_model)

    ဥပမာ d_model=128:
      4 × (128*128 + 128) = 4 × 16,512 = 66,048
    """

    def __init__(self, d_model: int, h: int, dropout: float = 0.1) -> None:
        super().__init__()
        assert d_model % h == 0, "d_model ကို h ဖြင့် စားလို့ရရမည် (head ခွဲရန်)"

        # head တစ်ခု၏ အတိမ်အနက်
        self.d_k = d_model // h
        self.h = h

        # linears[0]=Q, [1]=K, [2]=V, [3]=output (W^O)
        # အားလုံး d_model→d_model — ခွဲခြင်းက view/transpose တွင်
        self.linears = nn.ModuleList([nn.Linear(d_model, d_model) for _ in range(4)])

        # နောက်ဆုံး attention အလေး (debug / စစ်ဆေးရန် သိမ်းနိုင်)
        self.attn: Optional[torch.Tensor] = None
        self.dropout = nn.Dropout(dropout)

    def forward(
        self,
        query: torch.Tensor,
        key: torch.Tensor,
        value: torch.Tensor,
        mask: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """ထည့်: query/key/value ပုံစံ (batch, seq, d_model)
        ထွက်: (batch, seq, d_model)

        မြန်မာ အဆင့်များ
        --------------
        1) mask ရှိလျှင် head ဘက် broadcast ရအောင် unsqueeze
        2) Q,K,V အသီးသီး linear project
        3) (batch, seq, d_model) → (batch, h, seq, d_k)
        4) attention() ခေါ်
        5) head များ concat ပြန် → (batch, seq, d_model)
        6) နောက်ဆုံး linear W^O
        """
        # mask: (batch, ..., seq) → (batch, 1, ..., seq) သို့မဟုတ် (batch, 1, q, k)
        # unsqueeze(1) က head အတိုင်း ထပ်တူသုံးနိုင်အောင်
        if mask is not None:
            mask = mask.unsqueeze(1)

        nbatches = query.size(0)

        # Project ပြီး head ခွဲ:
        # view: (batch, seq, h, d_k) → transpose: (batch, h, seq, d_k)
        query, key, value = [
            lin(x).view(nbatches, -1, self.h, self.d_k).transpose(1, 2)
            for lin, x in zip(self.linears, (query, key, value))
        ]

        # head တိုင်း scaled dot-product
        x, self.attn = attention(query, key, value, mask=mask, dropout=self.dropout)

        # (batch, h, seq, d_k) → (batch, seq, h, d_k) → (batch, seq, d_model)
        x = x.transpose(1, 2).contiguous().view(nbatches, -1, self.h * self.d_k)

        # ထွက်ပေါက် linear (heads ပေါင်းပြီး ရောစပ်)
        return self.linears[-1](x)
