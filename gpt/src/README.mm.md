# `gpt/src/` — အသေးစိတ် ရှင်းလင်းချက် (မြန်မာ)

ဤဖိုလ်ဒါသည် mini GPT ၏ **Python ကုဒ် အားလုံး** ဖြစ်သည်။  
`PYTHONPATH=gpt/src` ထားပြီး `python -m train` / `python -m chat` ဖြင့် ပြေးသည်။

---

## ဖိုင်မြေပုံ (ဘယ်ဖိုင်က ဘာလုပ်သလဲ)

```text
gpt/src/
  config.py      ← သတ်မှတ်ချက်များ (လမ်းကြောင်း, epoch, d_model, …)
  dataset.py     ← စာသား → id, vocab, x/y shift
  gpt_model.py   ← GPT မော်ဒယ် (embed → blocks → lm_head → generate)
  train.py       ← သင်ကြားမှု loop (Adam + Noam + loss)
  checkpoint.py  ← model.pt / vocab.json / config.json သိမ်း·ဖွင့်
  chat.py        ← စကားပြော CLI
  __init__.py    ← lazy export (train, reply, load_checkpoint)
  __main__.py    ← (အရန်) train ခေါ်ရန်
```

စီးဆင်းမှု:

```text
generate_chat.py (sample-dataset/)
        ↓
   chat-train.txt
        ↓
   dataset.py  →  train.py  →  gpt_model.py
        ↓              ↓
      vocab      checkpoint.py → gpt/output/
                         ↓
                      chat.py
```

---

## ၁။ `config.py` — သတ်မှတ်ချက်များ

| နာမည် | အဓိပ္ပာယ် |
|--------|-----------|
| `PAD/BOS/EOS/UNK_IDX` | အထူး token id များ |
| `TRAIN_FILE` | `gpt/sample-dataset/chat-train.txt` |
| `OUTPUT_DIR` | `gpt/output/` |
| `MAX_LEN` | တစ်ဥပမာ အများဆုံး အရှည် (၃၂) |
| `BATCH_SIZE` | တစ်ကြိမ်သင် ဥပမာအရေအတွက် (၃၂) |
| `EPOCHS` | ဒေတာ အစုံပြည့် ပြန်သင် အကြိမ် (၈၀) |
| `WARMUP` | Noam LR တက်သည့် အဆင့် (၂၀၀) |
| `D_MODEL` | token vector အရွယ် (၁၂၈) |
| `N` | GPTBlock အလွှာ (၄) |
| `D_FF` | FFN အတွင်းပိုင်း (၅၁၂) |
| `H` | attention head (၄) |
| `DROPOUT` | သင်ချိန် ကျပန်းပိတ်နှုန်း (၀.၁) |
| `MAX_NEW_TOKENS` | chat တွင် အသစ်ထုတ် အများဆုံး (၂၀) |

**Batch vs Epoch:** batch = အပိုင်းငယ်; epoch = ဒေတာတစ်ခုလုံး တစ်ပတ်။

---

## ၂။ `dataset.py` — ဒေတာ ပြင်ဆင်ခြင်း

### Vocab
- စကားလုံး ↔ ကိန်းဂဏန်း  
- မရှိရင် `<unk>`  
- အထူး: `<pad> <bos> <eos> <unk>`

### ChatLMDataset
တစ်လိုင်း:

```text
user : hello bot : hi there
→ [BOS] + ids + [EOS] → max_len အထိ ဖြတ်/pad
```

### collate (အရေးကြီး)
နောက်-token သင်ရန် sequence ကို ရွှေ့သည်:

```text
data = [A B C D]
x    = [A B C]   ← မော်ဒယ် မြင်ရ
y    = [B C D]   ← ခန့်မှန်းရမည်
```

---

## ၃။ `gpt_model.py` — မော်ဒယ်

Decoder-only (encoder / cross-attn မရှိ)။

```text
ids → Embedding → + PE → GPTBlock×N → LayerNorm → LM Head → logits
```

### GPTBlock
1. Causal self-attention (`Q=K=V`, အနာဂတ် mask)  
2. FFN (`d_model → d_ff → d_model`)  
+ residual / LayerNorm  

### forward
သင်ချိန်: နေရာတိုင်းအတွက် နောက် token logits။

### generate
chat: တစ်လုံးချင်း နမူနာ (`temperature`, `<eos>` ရရင် ရပ်)။

### Weight tying
`lm_head.weight = embed.weight` — ထည့်/ထုတ် မျှဝေ။

### Parameter အရေအတွက် (လက်ရှိ config)
≈ **၈၂၂,၆၅၆** (~0.82M) — toy အရွယ်။

---

## ၄။ `train.py` — သင်ကြားမှု

1. ဒေတာ + vocab ဖတ်  
2. `GPT` ဖန်တီး  
3. **Adam** = အလေးချိန် ပြင်ပုံ  
4. **Noam** = LR အချိန်ဇယား (warmup ပြီး ကျ)  
5. epoch / batch loop:
   - `logits = model(x)`
   - `cross_entropy(logits, y)` (`pad` ignore)
   - `backward` → `optimizer.step` → `scheduler.step`
6. `save_checkpoint`

**loss နိမ့်လာခြင်း** = နောက်စကားလုံး ခန့်မှန်း ပိုမှန်လာခြင်း။

---

## ၅။ `checkpoint.py` — သိမ်း / ဖွင့်

| ဖိုင် | ပါဝင်မှု |
|------|---------|
| `model.pt` | အလေးချိန် |
| `vocab.json` | စကားလုံး → id |
| `config.json` | N, d_model, … |

`load_checkpoint` က chat အတွက် မော်ဒယ် ပြန်တည်ဆောက်ပြီး `eval()` မုဒ်ထည့်သည်  
(dropout ပိတ်)။

---

## ၆။ `chat.py` — စကားပြော

1. စာသားကို လေ့ကျင့်ပုံစံ ထုပ်: `user : … bot :`  
2. `generate()` ခေါ်  
3. prompt အပြီး အသစ် tokens သာ decode → အဖြေ  

`make chat` / `make chat-i`။

---

## ၇။ `__init__.py` / `__main__.py`

- `__init__.py` — `train` / `reply` / `load_checkpoint` lazy import  
  (`python -m chat` သတိပေးချက် မထွက်အောင်)  
- `__main__.py` — အရန် entry; ပုံမှန် `python -m train` သုံးပါ  

---

## အမိန့်များ

```bash
make gpt-data     # chat-train.txt ထုတ်
make gpt-train    # သင် → gpt/output/
make chat MSG="hello"
make chat-i
```

နောက်ထပ် diagram ပါ walkthrough: [`../explain/EXPLAIN.mm.md`](../explain/EXPLAIN.mm.md)
