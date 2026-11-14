# Mini GPT — အဆင့်ဆင့် အပြည့်အစုံ ရှင်းလင်းချက်

ဤစာရွက်သည် ဤ repo ထဲရှိ mini GPT လုပ်ပုံကို **တိတိကျကျ** လိုက်ရှင်းသည်။  
ဒေတာ → token → causal Transformer → နောက်စကားလုံး loss → စကားပြော ထုတ်လုပ်ခြင်း။

ChatGPT-**ပုံစံ** (decoder-only၊ နောက် token ခန့်မှန်း LM) ဖြစ်သည်။ ChatGPT **အရွယ်အစား** မဟုတ်။

အင်္ဂလိပ်မူ: [`EXPLAIN.md`](EXPLAIN.md)

---

## ၀။ ပုံကြီး: paper demo နှင့် ဘာကွာသလဲ?

အရင် demo (`transformer/src/model/` + `transformer/src/training/`) သည် *Attention Is All You Need* မှ **encoder–decoder** Transformer ဖြစ်ပြီး၊ ရင်းမြစ်စာကြောင်းကို ပစ်မှတ်သို့ **ကူးယူ (copy)** အောင် သင်ထားသည်။

ဤ package (`gpt/`) သည် encoder နှင့် cross-attention ကို ဖယ်သည်။  
**causal decoder block** အလွှာအစုသာ ချန်ပြီး **နောက်စကားလုံး** ခန့်မှန်းအောင် သင်သည်။ ဒါက GPT / ChatGPT မိသားစု architecture ဖြစ်သည်။

![Paper Transformer vs Mini GPT](assets/01-big-picture.svg)

| | Paper demo (`transformer/`) | Mini GPT (`gpt/`) |
|---|---|---|
| အလွှာများ | Encoder + Decoder | Decoder သာ |
| ကြည့်သောအရာ | `src` နှင့် တစ်စိတ်တစ်ပိုင်း `tgt` | အရင် token များသာ |
| Cross-attention | ရှိ | မရှိ |
| သင်ကြားရည်ရွယ်ချက် | ပစ်မှတ် sequence ကို ကိုက် (copy) | နောက် token ခန့်မှန်း |
| အသုံးပြုမှု | `make predict` (ကူးယူ) | `make chat` (အဖြေထုတ်) |

**နားလည်ရန်:** ChatGPT သည် သင့်စာကို encoder ခွဲပြီး “ဘာသာပြန်” မလုပ်။  
စာသားစီးကြောင်းကို ဆက်ရေးသည် — *အခုထိရှိသမျှကို ကြည့်ပြီး နောက် token ဘာဖြစ်မလဲ?*

---

## ၁။ ဒေတာ: စာသားချတ် လိုင်းများ

လေ့ကျင့်စာသားသည် `gpt/sample-dataset/chat-train.txt`  
(`gpt/sample-dataset/generate_chat.py` က ထုတ်သည်)။

တစ်လိုင်း ဥပမာ:

```text
user : hello bot : hi there
```

မော်ဒယ်သည် “chat UI” မမြင်ရ။  
`user`, `bot`, `:` အမှတ်အသားပါသော **ပြန့်နေသော စကားလုံးစာကြောင်း** သာ မြင်ရသည်။

သင်ချိန်တွင် တစ်လိုင်းကို ဤသို့ ထုပ်သည်:

```text
<bos> user : hello bot : hi there <eos>
```

အထူး id များ (`gpt/src/config.py`):

| Token | Index | အခန်းကဏ္ဍ |
|-------|------:|-----------|
| `<pad>` | 0 | ဖြည့်စွက် (loss တွင် လျစ်လျူရှု) |
| `<bos>` | 1 | sequence အစ |
| `<eos>` | 2 | sequence အဆုံး |
| `<unk>` | 3 | မသိသော စကားလုံး |

ကျန်သည် chat ဖိုင်မှ တည်ဆောက်သော **ပိတ်ထားသော word vocabulary**  
(`gpt/src/dataset.py` → `build_vocab`)။

---

## ၂။ အဆင့်: စာသား → ကိန်းဂဏန်း ID

```text
"user : hello bot : hi there"
   ↓ နေရာလွတ်ဖြင့် ခွဲ
["user", ":", "hello", "bot", ":", "hi", "there"]
   ↓ vocab.encode
[12, 5, 18, 8, 5, 19, 27]   # ဥပမာ id များ
   ↓ BOS / EOS / pad ထည့် (MAX_LEN=32)
[1, 12, 5, 18, 8, 5, 19, 27, 2, 0, 0, ...]
```

ကွန်ရက်က တကယ် စားသုံးသည်မှာ ဤ integer tensor ဖြစ်သည်။

---

## ၃။ အဆင့်: နောက်-token လေ့ကျင့်တွဲ (အဓိက အတွေး)

ဤနေရာတွင် language modeling ဆိုသည်မှာ —  
**နေရာတိုင်းတွင် နောက် token ကို ခန့်မှန်းရန်**။

`gpt/src/dataset.py` ထဲ `collate()` က sequence ကို ရွှေ့သည်:

- input `x` = နောက်ဆုံး မပါသော tokens
- target `y` = ပထမဆုံး မပါသော tokens

![Next-token training](assets/02-next-token.svg)

အပြည့်အစုံ sequence က:

```text
<bos> user : hello bot : hi there <eos>
```

ဆိုရင် အကြမ်းအားဖြင့်:

| နေရာ | မော်ဒယ် မြင်ရသည် (prefix) | ခန့်မှန်းရမည် |
|-----:|---------------------------|--------------|
| 0 | `<bos>` | `user` |
| 1 | `<bos> user` | `:` |
| 2 | `… user :` | `hello` |
| … | … | … |
| နောက်ဆုံး | `… hi there` | `<eos>` |

Loss သည် ခန့်မှန်း ဖြန့်ဝေမှုနှင့် တကယ့် နောက် id အကြား **cross-entropy**  
(`gpt/src/train.py`)၊ `<pad>` ကို လျစ်လျူရှုသည်။

epoch များစွာ ပြီးရင် ပုံစံများ သင်ယူသည်။ ဥပမာ:

> `user : hello bot :` ပြီးရင် ဆက်ဖြစ်နိုင်သည်မှာ `hi there <eos>`

သင်ချိန်တွင် “chat” ဆိုတာ ဒီအတိုင်းပဲ။

---

## ၄။ အဆင့်: embedding + နေရာ (position)

`GPT.forward` (`gpt/src/gpt_model.py`) တွင်:

1. **Token embedding** — id တစ်ခုချင်း → `d_model=128` vector
2. **Positional encoding** — sine/cosine နေရာ vector ပေါင်း (အစဉ်အရေးပါစေရန်)
3. ရလဒ် ပုံစံ: `(batch, seq, 128)`

နေရာ မပါရင် `"hi there"` နှင့် `"there hi"` သည် self-attention အတွက် တူနေမည်။

---

## ၅။ အဆင့်: causal mask (ဘာကြောင့် လှည့်စား မရသလဲ)

Self-attention ပုံမှန်အားဖြင့် နေရာတိုင်းက အခြားနေရာအားလုံးကို ကြည့်နိုင်သည်။  
နောက်-token LM တွင် ဒါက အဖြေ ပေါက်ကြားစေနိုင်သည် (ခန့်မှန်းရမည့် အနာဂတ်စကားလုံးကို ကြည့်မိခြင်း)။

ထို့ကြောင့် `transformer/src/model/masks.py` မှ **lower-triangular causal mask**  
`subsequent_mask` ကို သုံးသည်:

```python
mask = subsequent_mask(tokens.size(1), device=tokens.device)
```

![Causal mask](assets/03-causal-mask.svg)

- စိမ်းနု ✓ = အာရုံစိုက်ခွင့်ရှိ
- မီးခိုး ✗ = ပိတ် (softmax မတိုင်မီ score ကို `-inf`)

နေရာ `i` သည် `0 … i` သာ သုံးနိုင်သည်။  
ဘယ်မှညာ ခန့်မှန်းခိုင်းခြင်း — GPT ၏ အဓိက ဂုဏ်သတ္တိ။

---

## ၆။ အဆင့်: mini GPT တစ်ကြိမ် forward

![Forward pass](assets/04-forward-pass.svg)

`gpt/src/gpt_model.py` လမ်းကြောင်း:

```text
tokens
  → embed + PE
  → GPTBlock × N=4
  → LayerNorm
  → lm_head  → logits (batch, seq, vocab_size)
```

### `GPTBlock` တစ်လွှာအတွင်း

sublayer နှစ်ခု (`SublayerConnection` ဖြင့် residual + dropout + LayerNorm):

1. **Causal multi-head self-attention** — `Q=K=V=x`, mask = causal  
2. **Position-wise FFN** — `d_ff=512` သို့ ချဲ့၊ ReLU၊ 128 သို့ ပြန်သွင်း

**encoder မရှိ**၊ **cross-attention မရှိ**။

### ပုံသေ အရွယ် (toy)

| Hyperparam | တန်ဖိုး | အဓိပ္ပာယ် |
|------------|------:|-----------|
| `N` | 4 | GPT block အရေအတွက် |
| `d_model` | 128 | token တစ်ခု၏ vector အရွယ် |
| `h` | 4 | attention head အရေအတွက် |
| `d_ff` | 512 | FFN အတွင်းပိုင်း အရွယ် |
| `dropout` | 0.1 | regularization |
| `MAX_LEN` | 32 | လေ့ကျင့် sequence အရှည် |
| `EPOCHS` | 80 | သင်ကြား အကြိမ် |

တကယ့် GPT အဆင့် မော်ဒယ်များသည် `N`, `d_model`, ဒေတာ၊ ကွန်ပျူတာ အလွန်ကြီးသည်။

### Weight tying

`lm_head.weight` သည် embedding matrix (`self.embed.lut.weight`) နှင့် မျှဝေသည်။  
စာတမ်း / LM များစွာကဲ့သို့ ထည့်သွင်း–ထုတ်ပေး token နေရာကို ဆက်စပ်ထားသည်။

---

## ၇။ အဆင့်: attention က ဘာတွက်သလဲ (head တစ်ခု)

![Attention steps](assets/06-attention-step.svg)

head တစ်ခုစီ (`transformer/src/model/attention.py`):

1. input များကို **Q**, **K**, **V** သို့ ပရောဂျက်
2. `scores = (Q Kᵀ) / √d_k`
3. **causal mask** တပ် (အနာဂတ် → `-inf`)
4. `softmax` → attention အလေး
5. **V** ၏ အလေးချိန်ပေါင်း → head ထွက်ရလဒ်

**Multi-head (`h=4`):** 128-dim ကို ခွဲ (`d_k = 32`) ပြီး head ၄ ခု တွဲလုပ်၊ concat၊ linear နောက်ဆုံး။

နားလည်ရန်: head များ အထူးပြုနိုင်သည်  
(ဥပမာ တစ်ခုက `user`/`bot`၊ တစ်ခုက အနီးစကားလုံး)။

---

## ၈။ အဆင့်: သင်ကြားမှု loop

`python -m train` / `make gpt-train` က `gpt/src/train.py` ကို ပြေးသည်:

1. `chat-train.txt` ဖတ်၊ vocab တည်ဆောက်၊ pad
2. CPU/CUDA ပေါ် `GPT(...)` ဖန်တီး
3. Optimizer: Adam + **Noam** LR (warmup ပြီး ကျ)
4. batch တိုင်း:
   - `logits = model(x)`
   - `loss = cross_entropy(logits, y, ignore_index=PAD)`
   - `backward` → `optimizer.step` → `scheduler.step`
5. `gpt/output/` သို့ သိမ်း:
   - `model.pt`
   - `vocab.json`
   - `config.json`

မှော်မရှိ — gradient descent က နောက်-token ခန့်မှန်းမှုကို ဒိုင်ယာလော့ စာသားဘက်သို့ တွန်းသည်။

---

## ၉။ အဆင့်: စကားပြော / ထုတ်လုပ်ခြင်း (အဖြေ ဘယ်လိုပေါ်သလဲ)

Inference အချိန် (`gpt/src/chat.py` + `GPT.generate`):

![Chat generation](assets/05-chat-generate.svg)

### ဥပမာ: သင်က `hello` ရိုက်သည်

**အဆင့် က — လေ့ကျင့်ပုံစံအတိုင်း ထုပ်**

```text
<bos> user : hello bot :
```

(`encode_prompt` က `user : … bot :` ထည့်၍ bot ဘက် ဆက်ရေးရန် ပြင်သည်။)

**အဆင့် ခ — autoregressive loop** (`generate`)

`MAX_NEW_TOKENS=20` အထိ ထပ်လုပ်:

1. လက်ရှိ token စာရင်းကို forward အပြည့်
2. **နောက်ဆုံး** နေရာ၏ logits ယူ
3. `temperature` (ပုံသေ `0.8`) ဖြင့် စား၊ softmax → ဖြစ်နိုင်ခြေ
4. နောက် id တစ်ခု **နမူနာ** (`multinomial`)
5. တွဲထည့်
6. id က `<eos>` ဆိုရင် ရပ်

ကြီးထွားပုံ ဥပမာ:

```text
… bot :
… bot : hi
… bot : hi there
… bot : hi there <eos>   ← ရပ်
```

**အဆင့် ဂ — အသစ်ထုတ် token များသာ decode**

prompt ရှေ့ပိုင်း ဖြတ်၊ id → စကားလုံး → `"hi there"`။

ဒါက စကားပြော စနစ် အားလုံးပဲ။

---

## ၁၀။ အစမှအဆုံး မြေပုံ (ဖိုင် ↔ အဆင့်)

```text
gpt/sample-dataset/generate_chat.py
        │
        ▼
gpt/sample-dataset/chat-train.txt
        │
        ▼
gpt/src/dataset.py     tokenize, BOS/EOS/pad, x/y ရွှေ့
        │
        ▼
gpt/src/train.py       နောက်-token CE loss, Noam LR
        │
        ▼
gpt/output/model.pt (+ vocab.json, config.json)
        │
        ▼
gpt/src/chat.py        user စာ ထုပ် → generate() → အဖြေ ပုံနှိပ်
```

paper package မှ ပြန်သုံးသော အစိတ်အပိုင်းများ:

| အစိတ်အပိုင်း | ဖိုင် |
|-------------|------|
| Attention | `transformer/src/model/attention.py` |
| Causal mask | `transformer/src/model/masks.py` |
| Embeddings / PE | `transformer/src/model/embeddings.py` |
| FFN + residual/LN | `transformer/src/model/layers.py` |

GPT အတွက် **ချိတ်ဆက်ပုံ** က `gpt/src/gpt_model.py` တွင်သာ သီးသန့်ဖြစ်သည်။

---

## ၁၁။ ဘာကြောင့် `hello` မှာ အလုပ်လုပ်ပြီး ကျပန်း အင်္ဂလိပ်မှာ ပျက်သလဲ

မော်ဒယ်သည် **သေးငယ်သော ပိတ် vocab** နှင့် ဒိုင်ယာလော့ နမူနာ အနည်းငယ် (ထပ်ခါထပ်ခါ) သာ မြင်ဖူးသည်။  
ထိုပုံစံများကို မှတ်သား / အနည်းငယ် ယေဘုယျပြုသည်။

| ထည့်သွင်း | ဖြစ်နိုင်ခြေ ရလဒ် |
|---------|-------------------|
| `hello` / `how are you` / `what is a cat` | လေ့ကျင့်နှင့် ကိုက် → အဖြေ သင့်တင့် |
| `who am i` / ရှည်လျား ဝတ္ထုစာ | `<unk>` များ / မမြင်ဖူးပုံစံ → အမှိုက် |

ChatGPT က ပွင့်လင်းဘာသာစကားတွင် အလုပ်လုပ်သည်မှာ **ကြီးမားသော** ဒေတာ၊ tokenizer (BPE/sentencepiece)၊ မော်ဒယ်အရွယ်ကြောင့် —  
*algorithm မိသားစု* တူ၊ အရွယ် မတူ။

---

## ၁၂။ စိတ်ထဲ စစ်ဆေးစာရင်း (တစ်ခါ ထပ်ဖတ်)

1. **ဒေတာ** သည် ပြန့်စာသား: `user : … bot : …`
2. **သင်** = နေရာတိုင်း နောက်စကားလုံး ခန့်မှန်း (causal mask ဖြင့်)
3. **မော်ဒယ်** = embed → causal block × N → LM head
4. **စကားပြော** = `user : YOUR_TEXT bot :` မှ စပြီး `<eos>` အထိ နမူနာယူ
5. **အရည်အသွေး** ကို toy ဒေတာ + toy အရွယ်က ကန့်သတ်သည် — architecture ကြီးနိုင်သော်လည်း ဤ demo က တမင် သေးထားသည်

---

## အမိန့်များ

```bash
make gpt-train          # chat ဒေတာ ပြန်ထုတ် + သင်
make chat MSG="hello"   # တစ်ကြိမ်တည်း အဖြေ
make chat-i             # interactive
```

အသုံးပြုမှု အတိုချုပ်: [`README.md`](README.md)  
အင်္ဂလိပ် အပြည့်: [`EXPLAIN.md`](EXPLAIN.md)
