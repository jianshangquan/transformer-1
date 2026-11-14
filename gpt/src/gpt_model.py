"""Mini GPT: decoder-only Transformer language model (ChatGPT-style architecture).

မြန်မာရှင်းလင်းချက်
-----------------
ဤမော်ဒယ်သည် encoder မပါ၊ decoder-only GPT ပုံစံဖြစ်သည်။
လုပ်ငန်း: အရင်က စကားလုံးများကို ကြည့်ပြီး နောက်စကားလုံးကို ခန့်မှန်းသည်။
ChatGPT နှင့် တူသော *architecture မိသားစု* ဖြစ်သော်လည်း အရွယ်အစားက အလွန်သေးသည်။
"""

from __future__ import annotations

from typing import Optional

import torch
import torch.nn as nn

# Paper Transformer building blocks (transformer/src/model/) — not this file
from model.attention import MultiHeadAttention
from model.embeddings import Embeddings, PositionalEncoding
from model.layers import PositionwiseFeedForward, SublayerConnection
from model.masks import subsequent_mask


class GPTBlock(nn.Module):
    """One decoder-only block: causal self-attention + FFN.

    တစ်လွှာလုပ်ငန်း:
    1) Causal self-attention — အနာဂတ် token ကို မကြည့်ရ (mask)
    2) Feed-Forward Network — တစ်နေရာချင်းစီ တွက်ချက်
    (တစ်ခုစီတွင် residual + LayerNorm ပါသည်)
    """

    def __init__(self, d_model: int, h: int, d_ff: int, dropout: float) -> None:
        super().__init__()
        self.self_attn = MultiHeadAttention(d_model, h, dropout)
        self.ff = PositionwiseFeedForward(d_model, d_ff, dropout)
        self.sublayer = nn.ModuleList(
            [SublayerConnection(d_model, dropout) for _ in range(2)]
        )

    def forward(self, x: torch.Tensor, mask: Optional[torch.Tensor]) -> torch.Tensor:
        # Q=K=V=x → မိမိ sequence အတွင်းသာ အာရုံစိုက်
        x = self.sublayer[0](x, lambda x: self.self_attn(x, x, x, mask))
        return self.sublayer[1](x, self.ff)


class GPT(nn.Module):
    """Decoder-only LM: embed → N causal blocks → tied lm head.

    စီးဆင်းမှု: token id → embedding + နေရာ encoding → GPTBlock × N → LM head → logits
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
        self.embed = Embeddings(d_model, vocab_size)  # id → vector
        self.pe = PositionalEncoding(d_model, dropout, max_len=max_len)  # အစဉ်အလိုက် သတင်း
        self.blocks = nn.ModuleList(
            [GPTBlock(d_model, h, d_ff, dropout) for _ in range(N)]
        )
        self.norm = nn.LayerNorm(d_model)
        self.lm_head = nn.Linear(d_model, vocab_size, bias=False)
        # Weight tying — ထည့်သွင်း embedding နှင့် ထုတ်ပေး lm_head အလေးချိန် တူညီစေ
        self.lm_head.weight = self.embed.lut.weight

        for p in self.parameters():
            if p.dim() > 1:
                nn.init.xavier_uniform_(p)

    def forward(self, tokens: torch.Tensor) -> torch.Tensor:
        """tokens: (batch, seq) → logits (batch, seq, vocab).

        တစ်ကြိမ် forward: causal mask တပ်ပြီး နေရာတိုင်းအတွက် နောက် token အဆင့်များ ထုတ်ပေးသည်။
        """
        mask = subsequent_mask(tokens.size(1), device=tokens.device)  # အနာဂတ် ပိတ်
        x = self.pe(self.embed(tokens))
        for block in self.blocks:
            x = block(x, mask)
        x = self.norm(x)
        return self.lm_head(x)

    @torch.no_grad()
    def generate(
        self,
        prompt: torch.Tensor,
        max_new_tokens: int,
        eos_idx: int,
        temperature: float = 0.8,
    ) -> torch.Tensor:
        """Autoregressive sample. prompt: (1, prompt_len) → (1, prompt_len+...).

        စကားပြောချိန်: နောက် token တစ်လုံးချင်း နမူနာယူပြီး တွဲထည့်သည်။
        temperature နိမ့် → ပိုတည်ငြိမ် / မြင့် → ပိုကျပန်း။
        """
        self.eval()
        ys = prompt
        for _ in range(max_new_tokens):
            logits = self(ys)[:, -1, :] / max(temperature, 1e-5)
            probs = torch.softmax(logits, dim=-1)
            next_tok = torch.multinomial(probs, num_samples=1)
            ys = torch.cat([ys, next_tok], dim=1)
            if int(next_tok.item()) == eos_idx:
                break  # <eos> ရရင် ရပ်
        return ys
