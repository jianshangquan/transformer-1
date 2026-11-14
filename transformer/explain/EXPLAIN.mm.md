# Paper Transformer — အဆင့်ဆင့် အပြည့်အစုံ ရှင်းလင်းချက်

ဤစာရွက်သည် `transformer/` demo လုပ်ပုံကို **တိတိကျကျ** လိုက်ရှင်းသည်။  
copy-task ဒေတာ → encoder–decoder → သင်ကြား → greedy predict။

[*Attention Is All You Need*](https://arxiv.org/abs/1706.03762) (Vaswani et al.) ကို အကောင်အထည်ဖော်သည်။  
demo လုပ်ငန်းသည် **copy** (`src == tgt`) — wiring စစ်ဆေးခြင်း၊ **ChatGPT မဟုတ်**။

အင်္ဂလိပ်မူ: [`EXPLAIN.md`](EXPLAIN.md)

---

## ၀။ ပုံကြီး

![Encoder + Decoder](assets/01-big-picture.svg)

| အစိတ်အပိုင်း | အခန်းကဏ္ဍ |
|-------------|-----------|
| **Encoder** | ရင်းမြစ် sequence ဖတ် → `memory` |
| **Decoder** | တစ်စိတ်တစ်ပိုင်း target + `memory` ဖတ် → နောက် tokens |
| **Generator** | vector → vocab logits |

mini GPT (`gpt/`) နှင့် နှိုင်းယှဉ်:

| | Paper demo (`transformer/`) | Mini GPT (`gpt/`) |
|---|---|---|
| အလွှာများ | Encoder + Decoder | Decoder သာ |
| Cross-attention | ရှိ | မရှိ |
| Demo လုပ်ငန်း | Copy `src → tgt` | နောက်စကားလုံး chat |
| အမိန့် | `make train` / `make predict` | `make gpt-train` / `make chat` |

---

## ၁။ ဒေတာ: copy အတွဲများ

ဖိုင်များ: `transformer/sample-dataset/train.tsv` နှင့် `test.tsv`  
(`transformer/sample-dataset/generate.py` က ထုတ်သည်)။

```text
src	tgt
fast big bird song want	fast big bird song want
```

![Copy task](assets/02-copy-task.svg)

- တစ်လိုင်းလျှင် content စကားလုံး **၅ လုံး**  
- `src` နှင့် `tgt` **တူညီ** (copy)  
- train မှသာ တည်ဆောက်သော ပိတ် vocabulary  

အထူး id များ (`transformer/src/training/config.py`):

| Token | Index | အခန်းကဏ္ဍ |
|-------|------:|-----------|
| `<pad>` | 0 | ဖြည့်စွက် |
| `<bos>` | 1 | sequence အစ |
| `<unk>` | 2 | မသိသော စကားလုံး |

Encoding (`MAX_LEN = 6`):

```text
seq     = [BOS] + စကားလုံး ၅ လုံး
tgt_inp = seq[:-1]     # decoder မြင်ရသည် (teacher forcing)
tgt_out = seq[1:]      # ခန့်မှန်းရမည်
```

---

## ၂။ အဆင့်: စကားလုံး → id

```text
"fast big bird song want"
   ↓ ခွဲ
["fast", "big", "bird", "song", "want"]
   ↓ vocab + BOS
[1, 14, 7, 9, 22, 28]   # ဥပမာ
```

ကွန်ရက်က တကယ် စားသုံးသည်မှာ ဤ integer tensor ဖြစ်သည်။

---

## ၃။ အဆင့်: သင်ကြားမှု တစ်ကြိမ် forward

![Encode–decode train step](assets/03-encode-decode.svg)

လမ်းကြောင်း (`EncoderDecoder` in `transformer/src/model/transformer.py`):

```text
src  → src_embed + PE → Encoder × N  → memory
tgt_inp → tgt_embed + PE → Decoder × N (memory သုံး) → hidden
hidden → Generator → logits
loss = cross-entropy(logits, tgt_out)   # pad လျစ်လျူရှု
```

**Teacher forcing:** သင်ချိန်တွင် decoder ကို မိမိ ခန့်မှန်းချက် မဟုတ်ဘဲ  
**တကယ့်** ယခင် tokens (`tgt_inp`) ပေးသည်။ သင်ယူမှု တည်ငြိမ်စေသည်။

---

## ၄။ အဆင့်: mask များ (pad + causal)

![Masks](assets/04-masks.svg)

`transformer/src/model/masks.py` မှ:

1. **`make_src_mask(src)`** — encoder / cross-attention တွင် `<pad>` ပိတ်  
2. **`make_tgt_mask(tgt)`** — pad **နှင့်** causal တြိဂံ — နေရာ `i` က အနာဂတ် `j > i` မကြည့်ရ

`True` = ထား၊ `False` = ပိတ် (softmax မတိုင်မီ `-inf`)။

---

## ၅။ အလွှာများ အတွင်း

### Encoder layer (`encoder.py`)

1. Self-attention (`Q=K=V`)  
2. Position-wise FFN  
တစ်ခုစီ residual + LayerNorm (စာတမ်းအတိုင်း post-norm)။

### Decoder layer (`decoder.py`)

1. Target ပေါ် **masked** self-attention  
2. **Cross-attention** — query က decoder၊ key/value က encoder `memory`  
3. FFN  

Cross-attention ကြောင့် target ထုတ်ချိန်တွင် source ကို “ကြည့်” နိုင်သည်။ Mini GPT တွင် ဤလမ်း မရှိ။

### Attention တွက်ချက်မှု (§3.2)

![Attention](assets/06-attention.svg)

\[
\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V
\]

Multi-head: ဤ demo တွင် `h=4` (`d_k = 32`)။

### Positional encoding (§3.5)

Sinusoidal PE ကို embedding နှင့် ပေါင်း၍ အစဉ် အရေးပါစေသည်။

### Demo အရွယ် (toy)

| Hyperparam | Demo | Paper base |
|------------|-----:|-----------:|
| `N` | 2 | 6 |
| `d_model` | 128 | 512 |
| `d_ff` | 512 | 2048 |
| `h` | 4 | 8 |
| `EPOCHS` | 150 | — |
| `WARMUP` | 400 | 4000 (စာတမ်း) |

`src_vocab == tgt_vocab` ဖြစ်လျှင် embedding နှင့် generator **အလေးချိန် မျှဝေ** (weight tying)။

---

## ၆။ အဆင့်: သင်ကြားမှု loop

`make train` → `python -m training` → `transformer/src/training/loop.py`:

1. train/test TSV ဖတ်၊ vocab တည်ဆောက်  
2. သေးငယ် config ဖြင့် `make_model(...)`  
3. Adam + **Noam** LR (§5.3)  
4. batch တိုင်း: forward → loss → backward → step  
5. test စုပေါ် greedy decode ဖြင့် တိုင်းတာ  
6. `transformer/output/` သို့ သိမ်း:
   - `model.pt`
   - `vocab.json`
   - `config.json`

copy လုပ်ငန်း လွယ်သောကြောင့် test token accuracy အနီးအနား ၁၀၀% ရနိုင်သည်။

---

## ၇။ အဆင့်: predict (greedy decode)

![Predict](assets/05-predict.svg)

`make predict TEXT="fast big bird song want"`:

1. `src` encode → `memory`  
2. `ys = [BOS]` မှ စ  
3. ထပ်ခါ: decode → နောက် token **argmax** → တွဲထည့်  
4. `MAX_LEN` ရောက်ရင် ရပ်  
5. `pred` စကားလုံးများ ပုံနှိပ်  

သင်ကြားမှု အောင်မြင်လျှင်:

```text
src:  fast big bird song want
pred: fast big bird song want
```

**လွတ်လပ်စွာ စကားပြောခြင်း မဟုတ်။** vocab အပြင် / အရှည်မှား စာသားများ မအောင်မြင်နိုင်။

---

## ၈။ အစမှအဆုံး ဖိုင်မြေပုံ

```text
transformer/sample-dataset/generate.py
        │
        ▼
transformer/sample-dataset/train.tsv (+ test.tsv)
        │
        ▼
transformer/src/training/dataset.py   BOS / batch
        │
        ▼
transformer/src/training/loop.py      သင် + တိုင်းတာ
        │ သုံး
        ▼
transformer/src/model/                EncoderDecoder
        │
        ▼
transformer/output/model.pt
        │
        ▼
transformer/src/training/predict.py   greedy decode
```

| အစိတ်အပိုင်း | ဖိုင် |
|-------------|------|
| Attention | `src/model/attention.py` |
| Embeddings / PE | `src/model/embeddings.py` |
| Encoder | `src/model/encoder.py` |
| Decoder | `src/model/decoder.py` |
| Masks | `src/model/masks.py` |
| Factory | `src/model/transformer.py` |
| Loss / Noam | `src/training/loss.py` |

---

## ၉။ စိတ်ထဲ စစ်ဆေးစာရင်း

1. **ဒေတာ** = src/tgt တူသော စကားလုံးစာရင်း (copy)  
2. **Encoder** က src ကို memory အဖြစ် ဖိသိမ်း  
3. **Decoder** က memory + causal mask ဖြင့် နောက် tgt token ခန့်မှန်း  
4. **သင်** = teacher forcing; **predict** = greedy autoregressive  
5. **အရည်အသွေး** ဤ demo တွင် ≈ “attention + mask ချိတ်ဆက်မှန်သလား?”  

ChatGPT ပုံစံ နောက်-စကားလုံး chat အတွက် [`../../gpt/explain/EXPLAIN.mm.md`](../../gpt/explain/EXPLAIN.mm.md) ကို ကြည့်ပါ။

---

## အမိန့်များ

```bash
make train
make predict TEXT="fast big bird song want"
python transformer/sample-dataset/generate.py
```

နောက်ထပ်: [`../README.md`](../README.md)။
