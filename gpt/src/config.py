"""Hyperparameters for the mini GPT (decoder-only) chat demo.

မြန်မာ — ဤဖိုင်က ဘာလဲ
----------------------
သင်ကြားမှု / မော်ဒယ် / chat အားလုံးက ဤကိန်းဂဏန်းများကို ဖတ်သည်။
တန်ဖိုး ပြောင်းလျှင် ပြန် train ရမည် (checkpoint နှင့် မကိုက်နိုင်)။

အုပ်စုများ:
  1) အထူး token ids
  2) ဖိုင်လမ်းကြောင်း (data / output)
  3) သင်ကြားမှု (batch, epoch, warmup)
  4) မော်ဒယ်အရွယ် (d_model, N, d_ff, h, dropout)
  5) chat ထုတ်လုပ်မှု (MAX_NEW_TOKENS)

အသေးစိတ် မြေပုံ: README.mm.md
"""

from pathlib import Path

# အထူး token များ၏ id (pad = ဖြည့်စွက်၊ bos = စတင်၊ eos = အဆုံး၊ unk = မသိသောစာလုံး)
PAD_IDX = 0
BOS_IDX = 1
EOS_IDX = 2
UNK_IDX = 3

# gpt/src/config.py → package root သည် gpt/ ဖိုလ်ဒါ
_GPT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = _GPT_ROOT / "sample-dataset"  # စကားပြောလေ့ကျင့်ဒေတာ ဖိုလ်ဒါ
OUTPUT_DIR = _GPT_ROOT / "output"  # သင်ပြီးသား မော်ဒယ် သိမ်းရာ
TRAIN_FILE = DATA_DIR / "chat-train.txt"  # လေ့ကျင့်စာသား ဖိုင်
MAX_LEN = 48  # တစ်ကြိမ်လျှင် အများဆုံး token (Chinese chars need more room)

# Batch vs Epoch
# --------------
# Batch  = တစ်ကြိမ်တည်း အတူသင်သည့် ဥပမာ အရေအတွက် (သေးငယ်သော အုပ်စု)
# Epoch  = ဒေတာတစ်ခုလုံးကို တစ်ခါ ပြည့်အောင် ဖြတ်သန်းခြင်း (batch များစွာ ပေါင်း)
#
# ဥပမာ ဒေတာ ၂၆၄၅၀ ကြောင်း, BATCH_SIZE=32, EPOCHS=80:
#   - batch/step တစ်ခု = စာကြောင်း ၃၂ ကြောင်း → အလေးချိန် တစ်ကြိမ် ပြင်
#   - epoch တစ်ခု     ≈ ၂၆၄၅၀/၃၂ ≈ ၈၂၇ batch
#   - သင်ကြားမှု စုစုပေါင်း ≈ ၈၀ epoch × ၈၂၇ batch ≈ ၆၆၀၀၀ step
BATCH_SIZE = 32

# Epoch — ဒေတာအစုတစ်ခုလုံးကို တစ်ခါ ပြည့်အောင် ဖြတ်သန်းသင်ခြင်း
EPOCHS = 5
WARMUP = 200  # Noam LR အစပိုင်း တဖြည်းဖြည်း တက်သည့် အဆင့်

D_MODEL = 128  # token တစ်ခုချင်းစီ၏ vector အရွယ်
N = 4  # GPTBlock အလွှာ အရေအတွက်
D_FF = 512  # Feed-Forward အတွင်းပိုင်း အရွယ်
H = 4  # Multi-head attention ၏ head အရေအတွက်
# Dropout — သင်ချိန်တွင် neuron / connection အချို့ကို ကျပန်း ပိတ်ခြင်း
# ------------------------------------------------------------------
# DROPOUT = 0.1 ဆိုသည်မှာ တန်ဖိုး ၁၀% ခန့်ကို တစ်ကြိမ်ချင်း ၀ လုပ် (ပိတ်)
# ရည်ရွယ်ချက်: overfitting လျှော့ — ဒေတာကို အလွန်အကျွံ မှတ်မနေစေရန်
# သုံးရာနေရာများ: attention, FFN, residual/PE (gpt_model ထဲ)
# အရေးကြီး:
#   model.train()  → dropout အလုပ်လုပ် (သင်ချိန်)
#   model.eval()   → dropout ပိတ်၊ အားလုံး သုံး (chat / predict)
DROPOUT = 0.1


LOG_EVERY = 10  # loss ကို ပြသည့် အကြိမ်ခြား
MAX_NEW_TOKENS = 20  # စကားပြောချိန် ဖန်တီးမည့် စကားလုံး အများဆုံး
