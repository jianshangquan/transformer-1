"""Mini GPT: decoder-only Transformer language model (ChatGPT-style architecture).

မြန်မာ အသေးစိတ် ရှင်းလင်းချက်
-----------------------------
ဤဖိုင်သည် mini GPT မော်ဒယ် အဓိက ဖွဲ့စည်းပုံ ဖြစ်သည်။

ဘာလုပ်သလဲ
  - အရင် စကားလုံးများ (prefix) ကို ကြည့်ပြီး နောက်စကားလုံးကို ခန့်မှန်းသည်
  - ChatGPT နှင့် တူသော မိသားစု: decoder-only + causal mask
  - ဤ demo က အလွန်သေး (toy) — အရည်အသွေး ChatGPT မဟုတ်

ဘာမပါလဲ (paper Transformer နှင့် ကွာ)
  - Encoder မရှိ
  - Cross-attention မရှိ (source သီးခြား ဖတ်ခြင်း မရှိ)
  - Self-attention + FFN အလွှာများသာ (GPTBlock × N)

အဆောက်အအုံ အတိုချုပ်
  token ids
    → Embedding (id → vector)
    → + Positional Encoding (အစဉ် သတင်း)
    → GPTBlock × N  (causal attention + FFN)
    → LayerNorm
    → LM Head (vector → vocab logits)
    → (သင်ချိန်) softmax/cross-entropy ဖြင့် နောက် token သင်
    → (chat) generate() ဖြင့် တစ်လုံးချင်း နမူနာယူ
"""

from __future__ import annotations

from typing import Optional

import torch
import torch.nn as nn

# အောက်ပါ အစိတ်အပိုင်းများကို paper Transformer package မှ ပြန်သုံးသည်
# (transformer/src/model/) — ဤဖိုင်က ချိတ်ဆက်ပုံ (wiring) သာ GPT ပုံစံ
from model.attention import MultiHeadAttention
from model.embeddings import Embeddings, PositionalEncoding
from model.layers import PositionwiseFeedForward, SublayerConnection
from model.masks import subsequent_mask


class GPTBlock(nn.Module):
    """GPT တစ်လွှာ (decoder-only block).

    မြန်မာ
    -----
    အစိတ်အပိုင်း ၂ ခု (တစ်ခုစီ residual + dropout + LayerNorm ဖြင့် ထုပ်):

      1) Causal Multi-Head Self-Attention
         - Q = K = V = x  (မိမိ sequence အတွင်းသာ ကြည့်)
         - mask = causal → နေရာ i က j > i (အနာဂတ်) မကြည့်ရ
         - ဒါကြောင့် နောက် token ခန့်မှန်းရာတွင် အဖြေ မပေါက်ကြား

      2) Position-wise FFN
         - နေရာတိုင်းကို သီးခြား MLP (ချဲ့ → ReLU → ပြန်သွင်း)
         - d_model → d_ff → d_model

    SublayerConnection = x + Dropout(sublayer(LayerNorm(x))) ပုံစံအနီး
    (post-norm residual — paper / ဤ repo ၏ layers.py အတိုင်း)
    """

    def __init__(self, d_model: int, h: int, d_ff: int, dropout: float) -> None:
        super().__init__()
        # h = attention head အရေအတွက် (ဥပမာ ၄)
        self.self_attn = MultiHeadAttention(d_model, h, dropout)
        # d_ff = FFN အတွင်းပိုင်း အရွယ် (ဥပမာ ၅၁၂)
        self.ff = PositionwiseFeedForward(d_model, d_ff, dropout)
        # sublayer[0] = attention ဝန်းကျင်, sublayer[1] = FFN ဝန်းကျင်
        self.sublayer = nn.ModuleList(
            [SublayerConnection(d_model, dropout) for _ in range(2)]
        )

    def forward(self, x: torch.Tensor, mask: Optional[torch.Tensor]) -> torch.Tensor:
        """x: (batch, seq, d_model) → တူညီသော ပုံစံဖြင့် ပြန်ထုတ်။"""
        # Self-attention: မေး/သော့/တန်ဖိုး အားလုံး x မှ; mask က အနာဂတ် ပိတ်
        x = self.sublayer[0](x, lambda x: self.self_attn(x, x, x, mask))
        # FFN: နေရာတိုင်း တွက်ချက်
        return self.sublayer[1](x, self.ff)


class GPT(nn.Module):
    """Mini GPT မော်ဒယ် အပြည့်။

    မြန်မာ — အစိတ်အပိုင်းများ
    -----------------------
    embed   : စကားလုံး id → d_model အရွယ် vector
    pe      : နေရာ (position) sine/cosine ပေါင်း — အစဉ် မပါရင် "hi there"/"there hi" တူနေမည်
    blocks  : GPTBlock N လွှာ (config တွင် N=4)
    norm    : နောက်ဆုံး LayerNorm
    lm_head : d_model → vocab_size logits (စကားလုံးတိုင်း အမှတ်)

    Weight tying:
      lm_head.weight = embed.weight
      ထည့်သွင်း/ထုတ်ပေး token နေရာကို တူညီစေ → parameter သက်သာ၊ သင်ယူမှု ပိုဆက်စပ်
    """

    def __init__(
        self,
        vocab_size: int,
        N: int = 4,
        d_model: int = 128,
        d_ff: int = 512,
        h: int = 4,
        dropout: float = 0.1,
        max_len: int = 256,
    ) -> None:
        super().__init__()
        self.d_model = d_model

        # ၁) id → vector ဇယား (vocab_size × d_model)
        self.embed = Embeddings(d_model, vocab_size)
        # ၂) အစဉ် encoding (+ dropout သင်ချိန်)
        self.pe = PositionalEncoding(d_model, dropout, max_len=max_len)
        # ၃) causal block များ ဆင့်ထား
        self.blocks = nn.ModuleList(
            [GPTBlock(d_model, h, d_ff, dropout) for _ in range(N)]
        )
        # ၄) ထွက်ပေါက် မတိုင်မီ normalize
        self.norm = nn.LayerNorm(d_model)
        # ၅) နောက်စကားလုံး အမှတ်များ (logits)
        self.lm_head = nn.Linear(d_model, vocab_size, bias=False)
        # Weight tying — embedding နှင့် lm_head တူသော weight
        self.lm_head.weight = self.embed.lut.weight

        # Xavier init — စတင် အလေးချိန်များ တည်ငြိမ်အောင်
        for p in self.parameters():
            if p.dim() > 1:
                nn.init.xavier_uniform_(p)

    def forward(self, tokens: torch.Tensor) -> torch.Tensor:
        """သင်ချိန် / တစ်ကြိမ် တွက်ချက်မှု။

        ထည့်: tokens (batch, seq) — စကားလုံး id များ
        ထွက်: logits (batch, seq, vocab) — နေရာတိုင်းအတွက် နောက် token အမှတ်များ

        မြန်မာ အဆင့်များ
        --------------
        1) subsequent_mask → အနာဂတ် မကြည့်ရအောင် တြိဂံ mask
        2) embed + PE
        3) GPTBlock တစ်လွှာချင်း ဖြတ်
        4) LayerNorm
        5) lm_head → vocab အပေါ် အမှတ်များ
           (loss တွက်ရာတွင် train.py က cross_entropy သုံးသည်)
        """
        # causal mask: ပုံစံ (1, seq, seq) — True = ကြည့်ခွင့်ရှိ
        mask = subsequent_mask(tokens.size(1), device=tokens.device)
        x = self.pe(self.embed(tokens))  # (batch, seq, d_model)
        for block in self.blocks:
            x = block(x, mask)
        x = self.norm(x)
        return self.lm_head(x)  # (batch, seq, vocab_size)

    @torch.no_grad()
    def generate(
        self,
        prompt: torch.Tensor,
        max_new_tokens: int,
        eos_idx: int,
        temperature: float = 0.8,
    ) -> torch.Tensor:
        """စကားပြောချိန် — autoregressive နမူနာယူခြင်း။

        မြန်မာ
        -----
        prompt: အစ စာသား id များ ဥပမာ <bos> user : hello bot :
        လုပ်ပုံ (တစ်လုံးချင်း):
          1) model.eval() — dropout ပိတ်
          2) လက်ရှိ ys အားလုံး forward
          3) နောက်ဆုံး နေရာ၏ logits သာ ယူ
          4) temperature ဖြင့် စား (နိမ့်=ပိုတည်ငြိမ်, မြင့်=ပိုကျပန်း)
          5) softmax → ဖြစ်နိုင်ခြေ → multinomial နမူနာ
          6) ရသော id ကို ys နောက်က တွဲ
          7) <eos> ရရင် ရပ် (သို့မဟုတ် max_new_tokens ကုန်)

        ထွက်: prompt + အသစ်ထုတ် tokens (chat.py က အသစ်ပိုင်းသာ စာသားပြန်ဖော်)
        """
        self.eval()
        ys = prompt
        for _ in range(max_new_tokens):
            # နောက်ဆုံး position ၏ vocab အမှတ်များ / temperature
            logits = self(ys)[:, -1, :] / max(temperature, 1e-5)
            probs = torch.softmax(logits, dim=-1)
            next_tok = torch.multinomial(probs, num_samples=1)
            ys = torch.cat([ys, next_tok], dim=1)
            if int(next_tok.item()) == eos_idx:
                break  # စာကြောင်း အဆုံး
        return ys
