"""Hyperparameters for the mini GPT (decoder-only) chat demo.

မြန်မာရှင်းလင်းချက်
-----------------
ဤဖိုင်သည် mini GPT သင်ကြားမှုအတွက် သတ်မှတ်ချက်များ (hyperparameters) ဖြစ်သည်။
- အထူး token id များ၊ ဒေတာလမ်းကြောင်း၊ batch / epoch အရေအတွက်
- မော်ဒယ်အရွယ်အစား (d_model, အလွှာအရေအတွက် N, attention head အရေအတွက် h)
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
MAX_LEN = 32  # တစ်ကြိမ်လျှင် အများဆုံး token အရေအတွက်
BATCH_SIZE = 32  # တစ်ကြိမ်တည်း သင်သည့် ဥပမာအရေအတွက်
EPOCHS = 80  # ဒေတာတစ်ခုလုံးကို ပြန်လည်သင်သည့် အကြိမ်
WARMUP = 200  # Noam LR အစပိုင်း တဖြည်းဖြည်း တက်သည့် အဆင့်

D_MODEL = 128  # token တစ်ခုချင်းစီ၏ vector အရွယ်
N = 4  # GPTBlock အလွှာ အရေအတွက်
D_FF = 512  # Feed-Forward အတွင်းပိုင်း အရွယ်
H = 4  # Multi-head attention ၏ head အရေအတွက်
DROPOUT = 0.1  # overfitting လျှော့ရန် ကျပန်း ပိတ်နှုန်း

LOG_EVERY = 50  # loss ကို ပြသည့် အကြိမ်ခြား
MAX_NEW_TOKENS = 20  # စကားပြောချိန် ဖန်တီးမည့် စကားလုံး အများဆုံး
