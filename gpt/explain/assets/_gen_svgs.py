"""Generate educational SVG diagrams for EXPLAIN.md."""

from pathlib import Path

ASSETS = Path(__file__).resolve().parent


def write(name: str, svg: str) -> None:
    (ASSETS / name).write_text(svg.strip() + "\n", encoding="utf-8")
    print("wrote", name)


write(
    "01-big-picture.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" width="960" height="420" viewBox="0 0 960 420" font-family="Helvetica, Arial, sans-serif">
  <rect width="960" height="420" fill="#fafafa"/>
  <text x="480" y="36" text-anchor="middle" font-size="22" font-weight="700" fill="#0f2744">Paper Transformer vs Mini GPT</text>
  <rect x="40" y="60" width="420" height="300" rx="12" fill="#fff" stroke="#0f2744" stroke-width="2"/>
  <text x="250" y="90" text-anchor="middle" font-size="16" font-weight="700" fill="#0f2744">Encoder–Decoder (model/)</text>
  <rect x="70" y="120" width="140" height="180" rx="8" fill="#d9e8f5" stroke="#2a5f8f"/>
  <text x="140" y="155" text-anchor="middle" font-size="13" fill="#0f2744">Encoder</text>
  <text x="140" y="180" text-anchor="middle" font-size="12" fill="#345">stack × N</text>
  <text x="140" y="210" text-anchor="middle" font-size="11" fill="#456">self-attn</text>
  <text x="140" y="230" text-anchor="middle" font-size="11" fill="#456">+ FFN</text>
  <rect x="290" y="120" width="140" height="180" rx="8" fill="#dcefe4" stroke="#2f6b4f"/>
  <text x="360" y="155" text-anchor="middle" font-size="13" fill="#0f2744">Decoder</text>
  <text x="360" y="180" text-anchor="middle" font-size="12" fill="#345">masked self</text>
  <text x="360" y="200" text-anchor="middle" font-size="12" fill="#345">cross-attn</text>
  <text x="360" y="220" text-anchor="middle" font-size="12" fill="#345">+ FFN</text>
  <path d="M210 210 H290" stroke="#0f2744" stroke-width="2"/>
  <text x="250" y="330" text-anchor="middle" font-size="13" fill="#b45309">Task: copy / translate src→tgt</text>
  <rect x="500" y="60" width="420" height="300" rx="12" fill="#fff" stroke="#0f2744" stroke-width="2"/>
  <text x="710" y="90" text-anchor="middle" font-size="16" font-weight="700" fill="#0f2744">Decoder-only GPT (gpt/)</text>
  <rect x="610" y="115" width="200" height="50" rx="8" fill="#dcefe4" stroke="#2f6b4f"/>
  <text x="710" y="145" text-anchor="middle" font-size="13" fill="#0f2744">GPTBlock 1</text>
  <rect x="610" y="175" width="200" height="50" rx="8" fill="#dcefe4" stroke="#2f6b4f"/>
  <text x="710" y="205" text-anchor="middle" font-size="13" fill="#0f2744">GPTBlock 2…N</text>
  <rect x="610" y="235" width="200" height="40" rx="8" fill="#fde7c7" stroke="#b45309"/>
  <text x="710" y="260" text-anchor="middle" font-size="13" fill="#0f2744">LM Head → next token</text>
  <text x="710" y="330" text-anchor="middle" font-size="13" fill="#b45309">Task: predict next word / chat</text>
  <text x="480" y="395" text-anchor="middle" font-size="14" fill="#345">Same attention math — different wiring (no encoder, no cross-attn)</text>
</svg>
""",
)

# next-token diagram
boxes = [
    ("&lt;bos&gt;", "#e8eef5"),
    ("user", "#d9e8f5"),
    (":", "#d9e8f5"),
    ("hello", "#d9e8f5"),
    ("bot", "#dcefe4"),
    (":", "#dcefe4"),
    ("hi", "#fde7c7"),
    ("there", "#fde7c7"),
    ("&lt;eos&gt;", "#e8eef5"),
]
token_rects = ""
for i, (t, c) in enumerate(boxes):
    token_rects += f'<rect x="{70+i*100}" y="95" width="90" height="40" rx="8" fill="{c}" stroke="#0f2744"/>\n'
    token_rects += f'<text x="{115+i*100}" y="120" text-anchor="middle" font-size="13" fill="#0f2744">{t}</text>\n'

x_tokens = ["&lt;bos&gt;", "user", ":", "hello", "bot", ":", "hi", "there"]
y_tokens = ["user", ":", "hello", "bot", ":", "hi", "there", "&lt;eos&gt;"]
x_rects = ""
for i, t in enumerate(x_tokens):
    x_rects += f'<rect x="{70+i*100}" y="195" width="90" height="36" rx="6" fill="#fff" stroke="#2a5f8f"/>\n'
    x_rects += f'<text x="{115+i*100}" y="218" text-anchor="middle" font-size="12" fill="#0f2744">{t}</text>\n'
y_rects = ""
for i, t in enumerate(y_tokens):
    y_rects += f'<rect x="{70+i*100}" y="285" width="90" height="36" rx="6" fill="#fff" stroke="#b45309"/>\n'
    y_rects += f'<text x="{115+i*100}" y="308" text-anchor="middle" font-size="12" fill="#0f2744">{t}</text>\n'
arrows = "".join(
    f'<path d="M{115+i*100} 231 L{115+i*100} 285" stroke="#b45309" stroke-width="1.5"/>\n'
    for i in range(8)
)

write(
    "02-next-token.svg",
    f"""
<svg xmlns="http://www.w3.org/2000/svg" width="980" height="360" viewBox="0 0 980 360" font-family="Helvetica, Arial, sans-serif">
  <rect width="980" height="360" fill="#fafafa"/>
  <text x="490" y="34" text-anchor="middle" font-size="22" font-weight="700" fill="#0f2744">Training = Predict the Next Word</text>
  <text x="40" y="70" font-size="14" fill="#345">Example line: user : hello bot : hi there</text>
  <text x="40" y="88" font-size="13" font-weight="700" fill="#0f2744">tokens</text>
  {token_rects}
  <text x="40" y="180" font-size="13" font-weight="700" fill="#0f2744">input x  (prefix)</text>
  {x_rects}
  <text x="40" y="270" font-size="13" font-weight="700" fill="#0f2744">target y (next)</text>
  {y_rects}
  {arrows}
  <text x="490" y="350" text-anchor="middle" font-size="13" fill="#345">At each position: given left context, predict the following token (cross-entropy loss)</text>
</svg>
""",
)

# causal mask
cells = ""
for i in range(5):
    cells += f'<text x="95" y="{160+i*60}" text-anchor="middle" font-size="12" fill="#0f2744">{i}</text>\n'
    for j in range(5):
        fill = "#7eb8a2" if j <= i else "#e5e5e5"
        mark = "✓" if j <= i else "✗"
        color = "#0f2744" if j <= i else "#888"
        cells += f'<rect x="{110+j*60}" y="{135+i*60}" width="50" height="50" rx="4" fill="{fill}" stroke="#0f2744"/>\n'
        cells += f'<text x="{135+j*60}" y="{165+i*60}" text-anchor="middle" font-size="11" fill="{color}">{mark}</text>\n'
headers = "".join(
    f'<text x="{140+j*60}" y="125" text-anchor="middle" font-size="12" fill="#0f2744">{j}</text>\n'
    for j in range(5)
)

write(
    "03-causal-mask.svg",
    f"""
<svg xmlns="http://www.w3.org/2000/svg" width="520" height="560" viewBox="0 0 520 560" font-family="Helvetica, Arial, sans-serif">
  <rect width="520" height="560" fill="#fafafa"/>
  <text x="260" y="36" text-anchor="middle" font-size="20" font-weight="700" fill="#0f2744">Causal Mask (subsequent_mask)</text>
  <text x="260" y="60" text-anchor="middle" font-size="13" fill="#345">Position i may attend only to j ≤ i (no peeking at the future)</text>
  <text x="260" y="100" text-anchor="middle" font-size="12" fill="#0f2744">Key position j →</text>
  {headers}
  <text x="40" y="280" text-anchor="middle" font-size="12" fill="#0f2744" transform="rotate(-90 40 280)">Query i ↓</text>
  {cells}
  <rect x="110" y="460" width="20" height="20" fill="#7eb8a2" stroke="#0f2744"/><text x="140" y="475" font-size="13" fill="#0f2744">Allow (True)</text>
  <rect x="280" y="460" width="20" height="20" fill="#e5e5e5" stroke="#0f2744"/><text x="310" y="475" font-size="13" fill="#0f2744">Block future (False → -inf)</text>
  <text x="260" y="520" text-anchor="middle" font-size="13" fill="#345">This is what makes GPT left-to-right / autoregressive</text>
  <text x="260" y="545" text-anchor="middle" font-size="12" fill="#666">torch.tril(ones) in model/masks.py</text>
</svg>
""",
)

write(
    "04-forward-pass.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" width="520" height="720" viewBox="0 0 520 720" font-family="Helvetica, Arial, sans-serif">
  <rect width="520" height="720" fill="#fafafa"/>
  <text x="260" y="36" text-anchor="middle" font-size="20" font-weight="700" fill="#0f2744">One Forward Pass (gpt/model.py)</text>
  <rect x="110" y="55" width="300" height="44" rx="10" fill="#e8eef5" stroke="#0f2744"/><text x="260" y="82" text-anchor="middle" font-size="14" font-weight="600" fill="#0f2744">1. Token IDs  (batch, seq)</text>
  <line x1="260" y1="99" x2="260" y2="115" stroke="#0f2744" stroke-width="2"/>
  <rect x="110" y="118" width="300" height="44" rx="10" fill="#d9e8f5" stroke="#0f2744"/><text x="260" y="145" text-anchor="middle" font-size="14" font-weight="600" fill="#0f2744">2. Token Embedding → d_model=128</text>
  <line x1="260" y1="162" x2="260" y2="178" stroke="#0f2744" stroke-width="2"/>
  <rect x="110" y="181" width="300" height="44" rx="10" fill="#d9e8f5" stroke="#0f2744"/><text x="260" y="208" text-anchor="middle" font-size="14" font-weight="600" fill="#0f2744">3. + Positional Encoding</text>
  <line x1="260" y1="225" x2="260" y2="241" stroke="#0f2744" stroke-width="2"/>
  <rect x="110" y="244" width="300" height="52" rx="10" fill="#dcefe4" stroke="#0f2744"/><text x="260" y="275" text-anchor="middle" font-size="14" font-weight="600" fill="#0f2744">4. GPTBlock × N=4 (causal attn + FFN)</text>
  <line x1="260" y1="296" x2="260" y2="312" stroke="#0f2744" stroke-width="2"/>
  <rect x="110" y="315" width="300" height="44" rx="10" fill="#e8eef5" stroke="#0f2744"/><text x="260" y="342" text-anchor="middle" font-size="14" font-weight="600" fill="#0f2744">5. Final LayerNorm</text>
  <line x1="260" y1="359" x2="260" y2="375" stroke="#0f2744" stroke-width="2"/>
  <rect x="110" y="378" width="300" height="52" rx="10" fill="#fde7c7" stroke="#0f2744"/><text x="260" y="409" text-anchor="middle" font-size="14" font-weight="600" fill="#0f2744">6. LM Head → logits (…, vocab)</text>
  <line x1="260" y1="430" x2="260" y2="446" stroke="#0f2744" stroke-width="2"/>
  <rect x="110" y="449" width="300" height="44" rx="10" fill="#fff" stroke="#0f2744"/><text x="260" y="476" text-anchor="middle" font-size="14" font-weight="600" fill="#0f2744">Softmax → next-token probabilities</text>
  <rect x="70" y="520" width="380" height="170" rx="12" fill="#fff" stroke="#2f6b4f" stroke-dasharray="4 3"/>
  <text x="260" y="550" text-anchor="middle" font-size="14" font-weight="700" fill="#2f6b4f">Inside each GPTBlock</text>
  <text x="260" y="580" text-anchor="middle" font-size="13" fill="#0f2744">x → Causal Multi-Head Self-Attention</text>
  <text x="260" y="605" text-anchor="middle" font-size="12" fill="#345">(+ residual + LayerNorm)</text>
  <text x="260" y="640" text-anchor="middle" font-size="13" fill="#0f2744">→ Position-wise FFN (d_ff=512)</text>
  <text x="260" y="665" text-anchor="middle" font-size="12" fill="#345">(+ residual + LayerNorm)</text>
</svg>
""",
)

strip = ""
for i, (t, c) in enumerate(
    [
        ("user : hello", "#d9e8f5"),
        ("bot :", "#dcefe4"),
        ("+ hi", "#fde7c7"),
        ("+ there", "#fde7c7"),
        ("+ &lt;eos&gt;", "#e8eef5"),
    ]
):
    strip += f'<rect x="{40+i*105}" y="250" width="95" height="40" rx="8" fill="{c}" stroke="#0f2744"/>\n'
    strip += f'<text x="{87+i*105}" y="275" text-anchor="middle" font-size="12" fill="#0f2744">{t}</text>\n'

write(
    "05-chat-generate.svg",
    f"""
<svg xmlns="http://www.w3.org/2000/svg" width="980" height="400" viewBox="0 0 980 400" font-family="Helvetica, Arial, sans-serif">
  <rect width="980" height="400" fill="#fafafa"/>
  <text x="490" y="34" text-anchor="middle" font-size="22" font-weight="700" fill="#0f2744">Chat = Autoregressive Generation</text>
  <rect x="30" y="70" width="160" height="90" rx="10" fill="#d9e8f5" stroke="#0f2744"/>
  <text x="110" y="105" text-anchor="middle" font-size="13" font-weight="700" fill="#0f2744">1. You type</text>
  <text x="110" y="130" text-anchor="middle" font-size="16" fill="#0f2744">"hello"</text>
  <line x1="190" y1="115" x2="230" y2="115" stroke="#0f2744" stroke-width="2"/>
  <rect x="230" y="60" width="280" height="110" rx="10" fill="#e8eef5" stroke="#0f2744"/>
  <text x="370" y="90" text-anchor="middle" font-size="13" font-weight="700" fill="#0f2744">2. Wrap like training</text>
  <text x="370" y="118" text-anchor="middle" font-size="12" fill="#0f2744">&lt;bos&gt; user : hello bot :</text>
  <text x="370" y="145" text-anchor="middle" font-size="11" fill="#666">encode_prompt() in chat.py</text>
  <line x1="510" y1="115" x2="550" y2="115" stroke="#0f2744" stroke-width="2"/>
  <rect x="550" y="50" width="220" height="130" rx="10" fill="#dcefe4" stroke="#0f2744"/>
  <text x="660" y="80" text-anchor="middle" font-size="13" font-weight="700" fill="#0f2744">3. Loop generate()</text>
  <text x="660" y="105" text-anchor="middle" font-size="12" fill="#0f2744">predict last position</text>
  <text x="660" y="125" text-anchor="middle" font-size="12" fill="#0f2744">sample next token</text>
  <text x="660" y="145" text-anchor="middle" font-size="12" fill="#0f2744">append · stop at &lt;eos&gt;</text>
  <line x1="770" y1="115" x2="810" y2="115" stroke="#0f2744" stroke-width="2"/>
  <rect x="810" y="70" width="140" height="90" rx="10" fill="#fde7c7" stroke="#0f2744"/>
  <text x="880" y="105" text-anchor="middle" font-size="13" font-weight="700" fill="#0f2744">4. Reply</text>
  <text x="880" y="130" text-anchor="middle" font-size="16" fill="#0f2744">"hi there"</text>
  <text x="40" y="230" font-size="14" font-weight="700" fill="#0f2744">Token strip grows one word at a time:</text>
  {strip}
  <text x="490" y="340" text-anchor="middle" font-size="13" fill="#345">Only newly generated tokens after the prompt become the bot reply</text>
  <text x="490" y="370" text-anchor="middle" font-size="13" fill="#666">Same loop as ChatGPT — tiny model &amp; tiny vocab in this repo</text>
</svg>
""",
)

write(
    "06-attention-step.svg",
    """
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="300" viewBox="0 0 900 300" font-family="Helvetica, Arial, sans-serif">
  <rect width="900" height="300" fill="#fafafa"/>
  <text x="450" y="34" text-anchor="middle" font-size="20" font-weight="700" fill="#0f2744">Scaled Dot-Product Attention (one head)</text>
  <rect x="40" y="70" width="100" height="50" rx="8" fill="#d9e8f5" stroke="#0f2744"/><text x="90" y="100" text-anchor="middle" font-size="14" fill="#0f2744">Q</text>
  <rect x="40" y="140" width="100" height="50" rx="8" fill="#dcefe4" stroke="#0f2744"/><text x="90" y="170" text-anchor="middle" font-size="14" fill="#0f2744">K</text>
  <rect x="40" y="210" width="100" height="50" rx="8" fill="#fde7c7" stroke="#0f2744"/><text x="90" y="240" text-anchor="middle" font-size="14" fill="#0f2744">V</text>
  <line x1="140" y1="95" x2="190" y2="95" stroke="#0f2744" stroke-width="2"/>
  <line x1="140" y1="165" x2="190" y2="165" stroke="#0f2744" stroke-width="2"/>
  <rect x="190" y="80" width="160" height="100" rx="8" fill="#fff" stroke="#0f2744"/>
  <text x="270" y="120" text-anchor="middle" font-size="13" fill="#0f2744">scores = QKᵀ / √d_k</text>
  <text x="270" y="150" text-anchor="middle" font-size="12" fill="#666">+ causal mask</text>
  <line x1="350" y1="130" x2="400" y2="130" stroke="#0f2744" stroke-width="2"/>
  <rect x="400" y="95" width="140" height="70" rx="8" fill="#fff" stroke="#0f2744"/>
  <text x="470" y="135" text-anchor="middle" font-size="14" fill="#0f2744">softmax</text>
  <line x1="540" y1="130" x2="590" y2="130" stroke="#0f2744" stroke-width="2"/>
  <path d="M140 235 H590 V165" fill="none" stroke="#b45309" stroke-width="2"/>
  <rect x="590" y="95" width="160" height="70" rx="8" fill="#fde7c7" stroke="#0f2744"/>
  <text x="670" y="135" text-anchor="middle" font-size="14" fill="#0f2744">weights × V</text>
  <line x1="750" y1="130" x2="800" y2="130" stroke="#0f2744" stroke-width="2"/>
  <rect x="800" y="95" width="70" height="70" rx="8" fill="#dcefe4" stroke="#0f2744"/>
  <text x="835" y="135" text-anchor="middle" font-size="14" fill="#0f2744">out</text>
  <text x="450" y="280" text-anchor="middle" font-size="13" fill="#345">Multi-head: do this h=4 times in parallel, concat, linear project</text>
</svg>
""",
)

print("all done")
