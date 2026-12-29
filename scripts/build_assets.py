#!/usr/bin/env python3
"""
Generates every custom SVG used by the profile README (banner, section headers,
tech-stack panel, project cards, social buttons, footer).

Edit the CONTENT section below, then run:

    python scripts/build_assets.py

Output goes to ./assets. Only the Python standard library is needed.
Brand icons come from Simple Icons (CC0) and are stored in scripts/icons.json.
"""
import json
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
ICONS = json.load(open(os.path.join(ROOT, "scripts", "icons.json")))

# --------------------------------------------------------------------------- #
# Design tokens
# --------------------------------------------------------------------------- #
BG0 = "#07070C"
BG1 = "#0E0F1A"
CARD = "#0D1117"
CHIP = "#151A24"
LINE = "#232838"
TEXT = "#E6EDF3"
MUTED = "#8B949E"
PURPLE = "#8B5CF6"
LAVENDER = "#A78BFA"
BLUE = "#3B82F6"
CYAN = "#22D3EE"

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', 'Liberation Mono', monospace"

# Brand colours that are too dark on a charcoal background get a lighter tint.
ICON_COLOR_OVERRIDES = {
    "numpy": "4DABCF", "pandas": "E70488", "github": "F0F6FC", "openai": "F0F6FC",
    "modelcontextprotocol": "F0F6FC", "amazonaws": "FF9900", "mysql": "5B9BD5",
    "nginx": "2FBF71",
}

# Simple line glyphs (24x24, stroked) for concepts that have no brand logo.
GLYPHS = {
    "llm": "M4 5h16v11H10l-5 4v-4H4z M9 10.5h.01 M12 10.5h.01 M15 10.5h.01",
    "spark": "M12 3v4 M12 17v4 M3 12h4 M17 12h4 M6 6l2.5 2.5 M15.5 15.5L18 18 M18 6l-2.5 2.5 M8.5 15.5L6 18",
    "rag": "M6 3h7l4 4v4 M6 3v18h6 M13 3v4h4 M16.5 17.5m-3 0a3 3 0 1 0 6 0a3 3 0 1 0 -6 0 M18.7 19.7L21 22",
    "vector": "M5 6m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0 M19 6m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0 M12 18m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0 M7 6h10 M6 8l5 8 M18 8l-5 8",
    "prompt": "M4 7l5 5-5 5 M12 17h8",
    "finetune": "M4 6h9 M17 6h3 M4 12h3 M11 12h9 M4 18h11 M19 18h1 M15 6m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0 M9 12m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0 M17 18m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0",
    "lora": "M12 3l9 5-9 5-9-5z M3 13l9 5 9-5 M3 17.5l9 5 9-5",
    "eval": "M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0 M8 12.5l2.5 2.5L16 9.5",
    "agent": "M12 12m-3 0a3 3 0 1 0 6 0a3 3 0 1 0 -6 0 M5 5m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0 M19 5m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0 M12 21m-2 0a2 2 0 1 0 4 0a2 2 0 1 0 -4 0 M6.5 6.5l3.3 3.3 M17.5 6.5l-3.3 3.3 M12 15v4",
    "transformer": "M4 4h4v4H4z M10 4h4v4h-4z M16 4h4v4h-4z M4 16h4v4H4z M10 16h4v4h-4z M16 16h4v4h-4z M6 8l6 8 M12 8l-6 8 M12 8l6 8 M18 8l-6 8",
    "chart": "M4 4v16h16 M7 15l4-4 3 3 5-6",
    "database": "M12 3c4.4 0 8 1.3 8 3s-3.6 3-8 3-8-1.3-8-3 3.6-3 8-3z M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6 M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3",
}

# --------------------------------------------------------------------------- #
# CONTENT (edit here)
# --------------------------------------------------------------------------- #
NAME = "Abhishek Khale"
ROLE = "AI Engineer  ·  Generative AI  ·  LLM Engineering"
HANDLE = "~/abhilitcode"
BANNER_TAGS = ["LLMs", "RAG", "AI Agents", "LoRA / QLoRA", "LLM Evaluation"]

SECTIONS = [
    ("about", "01", "About Me", "// whoami"),
    ("stack", "02", "Tech Stack", "// tools I build with"),
    ("projects", "03", "Featured Projects", "// problem → solution → impact"),
    ("analytics", "04", "GitHub Analytics", "// live stats"),
    ("contributions", "05", "Contribution Activity", "// commit history"),
]

# (label, icon-key, kind) kind: "brand" uses Simple Icons, "glyph" uses GLYPHS
STACK = [
    ("Languages", [("Python", "python"), ("C", "c"), ("SQL", "database")]),
    ("Generative AI", [("Large Language Models", "llm"), ("OpenAI", "openai"),
                       ("Hugging Face", "huggingface"), ("Transformers", "transformer"),
                       ("LangChain", "langchain"), ("RAG", "rag"), ("FAISS", "vector"),
                       ("Prompt Engineering", "prompt")]),
    ("LLM Engineering", [("Model Fine-tuning", "finetune"), ("LoRA / QLoRA", "lora"),
                         ("LLM Evaluation", "eval"), ("AI Agents", "agent"),
                         ("MCP", "modelcontextprotocol")]),
    ("ML & Vision", [("PyTorch", "pytorch"), ("TensorFlow", "tensorflow"), ("Keras", "keras"),
                     ("scikit-learn", "scikitlearn"), ("OpenCV", "opencv"), ("NumPy", "numpy"),
                     ("Pandas", "pandas"), ("Matplotlib", "chart"), ("Plotly", "plotly")]),
    ("Apps & Data", [("Streamlit", "streamlit"), ("FastAPI", "fastapi"), ("Supabase", "supabase"),
                     ("PostgreSQL", "postgresql")]),
    ("Cloud & MLOps", [("Docker", "docker"), ("AWS", "amazonaws"), ("Amazon EC2", "amazonec2"),
                       ("Amazon S3", "amazons3"), ("CloudWatch", "amazoncloudwatch"), ("Nginx", "nginx"),
                       ("GitHub Actions", "githubactions")]),
    ("Tools", [("Git", "git"), ("GitHub", "github"), ("VS Code", "visualstudiocode")]),
]

# Full-width case studies: business problem -> solution -> impact, with proof points.
CASE_STUDIES = [
    dict(slug="financial-ai-assistant", accent=(PURPLE, BLUE),
         kicker="CASE STUDY 01  ·  AGENTIC AI  ·  LIVE ON AWS",
         title="Smart Finance Hub",
         subtitle="Agentic financial planning in 7 languages  ·  Abhilitcode/amazon-financial-agent",
         problem=("Big money decisions such as a new EMI, a large purchase or a rent increase "
                  "are usually made without seeing their effect on future savings. Spreadsheets "
                  "are tedious, and a plain chatbot can't be trusted to do the math."),
         solution=("Users type or speak in 7 languages, from English and Hindi to Hinglish and "
                   "Kannada, with Sarvam AI voice. An OpenAI agent picks from 10 MCP tools while a "
                   "deterministic Python engine does every calculation, and Supabase Row Level "
                   "Security keeps each user's data private."),
         impact=("Answers \u201cCan I afford this?\u201d with a month-by-month cash-flow projection, "
                 "compares scenarios side by side, and finds the largest monthly commitment that "
                 "still protects the savings goal and emergency buffer, in the user's own language."),
         metrics=[("999", "tests passing"), ("7", "voice languages"), ("10", "MCP tools"),
                  ("16", "RLS policies"), ("28/30", "agent eval cases")],
         stack=["Python", "OpenAI", "MCP", "FastAPI", "React", "Sarvam AI", "Supabase",
                "Docker", "AWS EC2", "Nginx"]),
    dict(slug="kyc-verification", accent=(CYAN, BLUE),
         kicker="CASE STUDY 02  ·  COMPUTER VISION  ·  RAG",
         title="AI KYC Verification",
         subtitle="AI-assisted identity verification  ·  Abhilitcode/video-kyc-ai-verification",
         problem=("Manual KYC review is slow and inconsistent: an officer must read the ID, "
                  "compare the face with the document, judge a video for liveness and then "
                  "apply policy, one application at a time."),
         solution=("OCR, dlib face matching and blink / lip-movement liveness checks turn each "
                   "application into evidence. Hybrid RAG retrieves the relevant KYC policy, and "
                   "a guardrailed GPT-5-mini makes the call."),
         impact=("Every application gets the same checks and a PASS, REVIEW or FAIL decision "
                 "with an evidence-based reason. Only uncertain cases go to a human, and "
                 "per-stage latency is tracked in CloudWatch."),
         metrics=[("3", "automated checks"), ("80:20", "semantic : keyword RAG"),
                  ("3-way", "PASS · REVIEW · FAIL"), ("Per stage", "CloudWatch latency")],
         stack=["Python", "OpenCV", "dlib", "EasyOCR", "OpenAI", "RAG", "Streamlit",
                "Amazon S3", "CloudWatch"]),
]

# Compact cards (two per row): one line each for problem, solution, impact.
PROJECTS = [
    dict(slug="tikertalk", idx="03", accent=(BLUE, CYAN),
         kicker="LLM FUNCTION CALLING",
         title="TikerTalk", repo="TikerTalk-Real-Time-Stock-Insights",
         problem="Stock data is scattered across APIs and dashboards.",
         solution="GPT picks one of 5 market-data functions and calls Yahoo Finance APIs.",
         impact="Plain-English answers built on live data, not model memory.",
         stack=["Python", "OpenAI", "Yahoo Finance", "Streamlit"]),
    dict(slug="voice-pdf-chatbot", idx="04", accent=(LAVENDER, CYAN),
         kicker="RAG  ·  VOICE",
         title="Voice-Powered PDF Chatbot", repo="Voice_Powered_PDF_Chatbot",
         problem="Finding answers in long PDFs means manual searching.",
         solution="Voice in, FAISS retrieval, LangChain answers with memory.",
         impact="Hands-free answers grounded in the user's own documents.",
         stack=["Python", "LangChain", "FAISS", "OpenAI", "Streamlit"]),
]

ACHIEVEMENT = dict(
    kicker="GITHUB ACHIEVEMENT",
    title="Pull Shark",
    text=("Earned by merging pull request #1 into amazon-financial-agent: Supabase "
          "authentication with per-user data isolation."),
    cta="View on GitHub",
)

SOCIALS = [
    ("linkedin", "LinkedIn", "linkedin"),
    ("email", "Email", "gmail"),
    ("github", "Repositories", "github"),
    ("leetcode", "LeetCode", "leetcode"),
]

# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
# Approximate advance widths (em) for the sans stack; deliberately generous.
_NARROW = set("iljtfrI.,:;'!|() ")
_WIDE = set("mwMW@%")


def sans_w(text, size, bold=False):
    w = 0.0
    for ch in text:
        if ch in _NARROW:
            w += 0.32
        elif ch in _WIDE:
            w += 0.86
        elif ch.isupper() or ch.isdigit():
            w += 0.66
        else:
            w += 0.54
    return w * size * (1.06 if bold else 1.0)


def mono_w(text, size):
    return len(text) * size * 0.62


def wrap(text, size, max_w):
    words, lines, cur = text.split(" "), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if sans_w(trial, size) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def svg_open(w, h, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
            f'<title>{escape(title)}</title>')


def icon(key, x, y, size, color=None):
    """Brand icon from Simple Icons, or a stroked glyph."""
    s = size / 24.0
    if key in GLYPHS:
        c = color or CYAN
        return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})" fill="none" '
                f'stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
                f'<path d="{GLYPHS[key]}"/></g>')
    data = ICONS[key]
    c = color or "#" + ICON_COLOR_OVERRIDES.get(key, data["hex"])
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">'
            f'<path fill="{c}" d="{data["path"]}"/></g>')


def write(name, content):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


ACCENT_DEFS = (f'<linearGradient id="acc" x1="0" y1="0" x2="1" y2="0">'
               f'<stop offset="0" stop-color="{PURPLE}"/><stop offset=".5" stop-color="{BLUE}"/>'
               f'<stop offset="1" stop-color="{CYAN}"/></linearGradient>')


# --------------------------------------------------------------------------- #
# Banner
# --------------------------------------------------------------------------- #
def banner():
    W, H = 1280, 320
    o = [svg_open(W, H, f"{NAME} — {ROLE}")]
    o.append(f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG0}"/><stop offset="1" stop-color="{BG1}"/></linearGradient>
{ACCENT_DEFS}
<radialGradient id="gp"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".42"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>
<radialGradient id="gc"><stop offset="0" stop-color="{CYAN}" stop-opacity=".28"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#FFFFFF" fill-opacity=".07"/></pattern>
<clipPath id="clip"><rect width="{W}" height="{H}" rx="20"/></clipPath>
<style>
.pulse{{animation:pulse 3.2s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
.flow{{stroke-dasharray:10 150;animation:flow 4.5s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:-160}}}}
.glow{{animation:glow 9s ease-in-out infinite}}
@keyframes glow{{0%,100%{{opacity:.7}}50%{{opacity:1}}}}
.cur{{animation:blink 1.1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
@media (prefers-reduced-motion: reduce){{.pulse,.flow,.glow,.cur{{animation:none}}}}
</style>
</defs>''')
    o.append('<g clip-path="url(#clip)">')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#dots)"/>')
    o.append(f'<ellipse class="glow" cx="170" cy="30" rx="460" ry="250" fill="url(#gp)"/>')
    o.append(f'<ellipse class="glow" style="animation-delay:-4.5s" cx="1120" cy="300" rx="420" ry="230" fill="url(#gc)"/>')

    # Neural network motif (right side)
    layers = [(880, [70, 130, 190, 250]), (1000, [55, 110, 160, 210, 265]), (1120, [100, 160, 220])]
    edges = []
    for (x1, ys1), (x2, ys2) in zip(layers, layers[1:]):
        for a in ys1:
            for b in ys2:
                edges.append((x1, a, x2, b))
    for (x1, y1, x2, y2) in edges:
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#7C8BFF" stroke-opacity=".12" stroke-width="1"/>')
    for i, (x1, y1, x2, y2) in enumerate(edges):
        if i % 3:
            continue
        o.append(f'<line class="flow" style="animation-delay:-{(i * 0.37) % 4.5:.2f}s" x1="{x1}" y1="{y1}" '
                 f'x2="{x2}" y2="{y2}" stroke="url(#acc)" stroke-width="1.6" stroke-linecap="round"/>')
    cols = [PURPLE, BLUE, CYAN]
    for li, (x, ys) in enumerate(layers):
        for ni, y in enumerate(ys):
            o.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{BG1}" stroke="{cols[li]}" stroke-opacity=".7" stroke-width="1.5"/>')
            o.append(f'<circle class="pulse" style="animation-delay:-{(li * 0.6 + ni * 0.45):.2f}s" '
                     f'cx="{x}" cy="{y}" r="3" fill="{cols[li]}"/>')

    # Text block
    x0 = 72
    prompt = f"{HANDLE} ❯ whoami"
    o.append(f'<text x="{x0}" y="88" font-family="{MONO}" font-size="19" fill="{CYAN}" fill-opacity=".9">{escape(prompt)}</text>')
    cx = x0 + mono_w(prompt, 19) * 0.97 + 6
    o.append(f'<rect class="cur" x="{cx:.0f}" y="72" width="10" height="21" fill="{CYAN}" fill-opacity=".85"/>')
    o.append(f'<text x="{x0 - 3}" y="164" font-family="{SANS}" font-size="66" font-weight="700" '
             f'letter-spacing="-1" fill="#F5F7FB">{escape(NAME)}</text>')
    o.append(f'<text x="{x0}" y="210" font-family="{SANS}" font-size="27" font-weight="600" '
             f'fill="url(#acc)">{escape(ROLE)}</text>')
    # tags
    tx = x0
    for t in BANNER_TAGS:
        w = mono_w(t, 15.5) + 30
        o.append(f'<rect x="{tx:.0f}" y="236" width="{w:.0f}" height="36" rx="18" fill="#FFFFFF" fill-opacity=".03" '
                 f'stroke="{LAVENDER}" stroke-opacity=".35"/>')
        o.append(f'<text x="{tx + w / 2:.0f}" y="259" text-anchor="middle" font-family="{MONO}" font-size="15.5" '
                 f'fill="#C9D1D9">{escape(t)}</text>')
        tx += w + 12
    o.append(f'<rect y="{H - 3}" width="{W}" height="3" fill="url(#acc)" opacity=".9"/>')
    o.append('</g>')
    o.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="#FFFFFF" stroke-opacity=".08"/>')
    o.append('</svg>')
    write("banner.svg", "\n".join(o))


# --------------------------------------------------------------------------- #
# Section headers
# --------------------------------------------------------------------------- #
def headers():
    W, H = 1280, 88
    for slug, idx, title, note in SECTIONS:
        o = [svg_open(W, H, title)]
        tw = sans_w(title, 34, bold=True)
        nw = mono_w(note, 18)
        lx1 = 92 + tw + 30
        lx2 = W - 28 - nw - 26
        o.append(f'<defs>{ACCENT_DEFS}<linearGradient id="ln" gradientUnits="userSpaceOnUse" x1="{lx1:.0f}" y1="0" x2="{lx2:.0f}" y2="0">'
                 f'<stop offset="0" stop-color="{PURPLE}" stop-opacity=".9"/><stop offset=".6" stop-color="{BLUE}" stop-opacity=".45"/>'
                 f'<stop offset="1" stop-color="{CYAN}" stop-opacity=".05"/></linearGradient>'
                 f'<style>.dot{{animation:run 6s ease-in-out infinite}}'
                 f'@keyframes run{{0%{{transform:translateX(0);opacity:0}}10%{{opacity:1}}85%{{opacity:1}}100%{{transform:translateX(var(--d));opacity:0}}}}'
                 f'@media (prefers-reduced-motion: reduce){{.dot{{animation:none;opacity:0}}}}</style></defs>')
        o.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="{CARD}" stroke="{LINE}"/>')
        o.append(f'<rect x="20" y="18" width="52" height="52" rx="13" fill="{CHIP}" stroke="url(#acc)" stroke-width="1.6"/>')
        o.append(f'<text x="46" y="50.5" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="700" fill="{CYAN}">{idx}</text>')
        o.append(f'<text x="92" y="56" font-family="{SANS}" font-size="34" font-weight="700" fill="#F0F6FC">{escape(title)}</text>')
        o.append(f'<line x1="{lx1:.0f}" y1="44" x2="{lx2:.0f}" y2="44" stroke="url(#ln)" stroke-width="1.6"/>')
        d = lx2 - lx1
        o.append(f'<circle class="dot" style="--d:{d:.0f}px" cx="{lx1:.0f}" cy="44" r="3.5" fill="{CYAN}"/>')
        o.append(f'<text x="{W - 28}" y="50" text-anchor="end" font-family="{MONO}" font-size="18" fill="{MUTED}">{escape(note)}</text>')
        o.append('</svg>')
        write(f"header-{slug}.svg", "".join(o))


# --------------------------------------------------------------------------- #
# Divider & footer
# --------------------------------------------------------------------------- #
def footer():
    W, H = 1280, 150
    o = [svg_open(W, H, "Thanks for visiting")]
    o.append(f'<defs>{ACCENT_DEFS}<style>.w1{{animation:sl 14s linear infinite}}.w2{{animation:sl 20s linear infinite reverse}}'
             f'@keyframes sl{{to{{transform:translateX(-640px)}}}}'
             f'@media (prefers-reduced-motion: reduce){{.w1,.w2{{animation:none}}}}</style>'
             f'<clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath></defs>')
    o.append('<g clip-path="url(#c)">')
    o.append(f'<rect width="{W}" height="{H}" fill="{BG0}"/>')

    def wave(amp, base, period=640):
        d = f"M0 {base}"
        for k in range(0, 2 * W + period, period):
            d += f" q{period / 4} {-amp} {period / 2} 0 t{period / 2} 0"
        return d + f" V{H} H0 Z"
    o.append(f'<path class="w2" d="{wave(14, 112)}" fill="{BLUE}" fill-opacity=".10"/>')
    o.append(f'<path class="w1" d="{wave(18, 120)}" fill="url(#acc)" fill-opacity=".22"/>')
    o.append(f'<text x="{W / 2}" y="62" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="600" fill="#F0F6FC">'
             f'Building reliable, evaluated and production-ready AI systems.</text>')
    o.append(f'<text x="{W / 2}" y="92" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{MUTED}">'
             f'thanks for stopping by  ·  let\'s connect</text>')
    o.append('</g></svg>')
    write("footer.svg", "".join(o))


# --------------------------------------------------------------------------- #
# Tech stack panel
# --------------------------------------------------------------------------- #
def stack():
    W = 960
    pad = 30
    chip_h, gap = 40, 10
    x_end = W - pad
    rows, y = [], 30
    for cat, items in STACK:
        label_y = y + 14
        chips, cx, cy = [], pad, y + 30
        for label, key in items:
            w = 12 + 20 + 10 + mono_w(label, 15) + 14
            if cx + w > x_end:
                cx, cy = pad, cy + chip_h + gap
            chips.append((label, key, cx, cy, w))
            cx += w + gap
        rows.append((cat, label_y, cy + chip_h, chips))
        y = cy + chip_h + 34
    H = y - 6
    o = [svg_open(W, H, "Tech stack: " + ", ".join(l for _, it in STACK for l, _ in it))]
    o.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{CARD}" stroke="{LINE}"/>')
    accents = [PURPLE, LAVENDER, "#818CF8", BLUE, "#38BDF8", CYAN]
    for i, (cat, ly, bottom, chips) in enumerate(rows):
        a = accents[i % len(accents)]
        o.append(f'<rect x="{pad}" y="{ly - 11}" width="3" height="14" rx="1.5" fill="{a}"/>')
        o.append(f'<text x="{pad + 12}" y="{ly}" font-family="{MONO}" font-size="14" font-weight="700" '
                 f'letter-spacing="1.6" fill="{a}">{escape(cat.upper())}</text>')
        for label, key, cx, cy, w in chips:
            o.append(f'<rect x="{cx:.0f}" y="{cy:.0f}" width="{w:.0f}" height="{chip_h}" rx="10" fill="{CHIP}" stroke="{LINE}"/>')
            o.append(icon(key, cx + 12, cy + 10, 20, a if key in GLYPHS else None))
            o.append(f'<text x="{cx + 42:.0f}" y="{cy + 25.5:.0f}" font-family="{MONO}" font-size="15" fill="{TEXT}">{escape(label)}</text>')
        if i < len(rows) - 1:
            sy = bottom + 17
            o.append(f'<line x1="{pad}" y1="{sy:.0f}" x2="{W - pad}" y2="{sy:.0f}" stroke="{LINE}" stroke-dasharray="2 6"/>')
    o.append('</svg>')
    write("tech-stack.svg", "\n".join(o))


# --------------------------------------------------------------------------- #
# Project cards
# --------------------------------------------------------------------------- #
def _panel_text(lines, x, y, size, color, lh):
    return "".join(f'<text x="{x}" y="{y + i * lh:.0f}" font-family="{SANS}" font-size="{size}" '
                   f'fill="{color}">{escape(ln)}</text>' for i, ln in enumerate(lines))


def case_studies():
    W = 960
    pad, gap = 32, 16
    col_w = (W - 2 * pad - 2 * gap) / 3
    for c in CASE_STUDIES:
        a1, a2 = c["accent"]
        cols = [("PROBLEM", c["problem"], "#F472B6"), ("SOLUTION", c["solution"], a1),
                ("IMPACT", c["impact"], CYAN)]
        wrapped = [wrap(t, 15, col_w - 50) for _, t, _ in cols]
        n = max(len(w) for w in wrapped)
        panel_top, panel_h = 134, 64 + n * 22 + 10
        m_top = panel_top + panel_h + 22
        m_h = 76
        H = m_top + m_h + 70
        o = [svg_open(W, H, f'{c["title"]}. Problem: {c["problem"]} Solution: {c["solution"]} '
                            f'Impact: {c["impact"]}')]
        o.append(f'''<defs>{ACCENT_DEFS}
<linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a1}" stop-opacity=".9"/><stop offset=".5" stop-color="{LINE}"/><stop offset="1" stop-color="{a2}" stop-opacity=".7"/></linearGradient>
<radialGradient id="gl"><stop offset="0" stop-color="{a1}" stop-opacity=".20"/><stop offset="1" stop-color="{a1}" stop-opacity="0"/></radialGradient>
<clipPath id="cl"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>''')
        o.append(f'<g clip-path="url(#cl)"><rect width="{W}" height="{H}" fill="{CARD}"/>'
                 f'<ellipse cx="{W - 60}" cy="0" rx="380" ry="200" fill="url(#gl)"/></g>')
        o.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="17" fill="none" stroke="url(#bd)" stroke-width="1.6"/>')
        o.append(f'<text x="{pad}" y="46" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="1.4" fill="{a1}">{escape(c["kicker"])}</text>')
        o.append(f'<circle cx="{W - 48}" cy="46" r="17" fill="{CHIP}" stroke="{LINE}"/>')
        o.append(f'<path d="M{W - 54} 52 L{W - 42} 40 M{W - 51} 40 H{W - 42} V49" fill="none" stroke="{TEXT}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(f'<text x="{pad}" y="88" font-family="{SANS}" font-size="31" font-weight="700" fill="#F5F7FB">{escape(c["title"])}</text>')
        o.append(f'<text x="{pad}" y="114" font-family="{MONO}" font-size="13" fill="{MUTED}">{escape(c["subtitle"])}</text>')
        for i, ((label, _, col), lines) in enumerate(zip(cols, wrapped)):
            x = pad + i * (col_w + gap)
            o.append(f'<rect x="{x:.0f}" y="{panel_top}" width="{col_w:.0f}" height="{panel_h}" rx="12" fill="{CHIP}" stroke="{LINE}"/>')
            o.append(f'<rect x="{x:.0f}" y="{panel_top}" width="{col_w:.0f}" height="3" rx="1.5" fill="{col}" opacity=".85"/>')
            o.append(f'<text x="{x + 18:.0f}" y="{panel_top + 34}" font-family="{MONO}" font-size="12.5" font-weight="700" letter-spacing="1.6" fill="{col}">0{i + 1}  {label}</text>')
            o.append(_panel_text(lines, round(x + 18), panel_top + 62, 15, "#C9D1D9", 22))
        # metric tiles
        k = len(c["metrics"])
        tw = (W - 2 * pad - (k - 1) * 12) / k
        for i, (val, lab) in enumerate(c["metrics"]):
            x = pad + i * (tw + 12)
            o.append(f'<rect x="{x:.0f}" y="{m_top}" width="{tw:.0f}" height="{m_h}" rx="12" fill="{a1}" fill-opacity=".07" stroke="{a1}" stroke-opacity=".35"/>')
            o.append(f'<text x="{x + tw / 2:.0f}" y="{m_top + 36}" text-anchor="middle" font-family="{SANS}" font-size="25" font-weight="700" fill="url(#acc)">{escape(val)}</text>')
            o.append(f'<text x="{x + tw / 2:.0f}" y="{m_top + 59}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}">{escape(lab)}</text>')
        sy = m_top + m_h + 22
        o.append(f'<line x1="{pad}" y1="{sy}" x2="{W - pad}" y2="{sy}" stroke="{LINE}"/>')
        parts = []
        for i, st in enumerate(c["stack"]):
            if i:
                parts.append(f'<tspan fill="{a2}"> · </tspan>')
            parts.append(f'<tspan>{escape(st)}</tspan>')
        o.append(f'<text x="{pad}" y="{sy + 30}" font-family="{MONO}" font-size="13" fill="#9BA5B1" xml:space="preserve">{"".join(parts)}</text>')
        assert mono_w(" · ".join(c["stack"]), 13) < W - 2 * pad, c["slug"]
        o.append('</svg>')
        write(f'case-{c["slug"]}.svg', "\n".join(o))


def _card_body_end(p, W):
    y = 162
    for text in (p["problem"], p["solution"], p["impact"]):
        y += 23 + len(wrap(text, 15.5, W - 64)) * 22 + 12
    return y


def cards():
    W = 520
    body_end = max(_card_body_end(p, W) for p in PROJECTS)
    H = body_end + 66
    for p in PROJECTS:
        a1, a2 = p["accent"]
        o = [svg_open(W, H, f'{p["title"]}. Problem: {p["problem"]} Solution: {p["solution"]} Impact: {p["impact"]}')]
        o.append(f'''<defs>
<linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a1}" stop-opacity=".85"/><stop offset=".45" stop-color="{LINE}"/><stop offset="1" stop-color="{a2}" stop-opacity=".6"/></linearGradient>
<linearGradient id="tl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a1}"/><stop offset="1" stop-color="{a2}"/></linearGradient>
<radialGradient id="gl"><stop offset="0" stop-color="{a1}" stop-opacity=".22"/><stop offset="1" stop-color="{a1}" stop-opacity="0"/></radialGradient>
<clipPath id="cl"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>''')
        o.append(f'<g clip-path="url(#cl)"><rect width="{W}" height="{H}" fill="{CARD}"/><ellipse cx="{W - 40}" cy="10" rx="260" ry="170" fill="url(#gl)"/></g>')
        o.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="17" fill="none" stroke="url(#bd)" stroke-width="1.5"/>')
        o.append(f'<text x="32" y="46" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="1.4" fill="{a1}">{p["idx"]} · {escape(p["kicker"])}</text>')
        o.append(f'<circle cx="{W - 44}" cy="44" r="17" fill="{CHIP}" stroke="{LINE}"/>')
        o.append(f'<path d="M{W - 50} 50 L{W - 38} 38 M{W - 47} 38 H{W - 38} V47" fill="none" stroke="{TEXT}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(f'<text x="32" y="89" font-family="{SANS}" font-size="28" font-weight="700" fill="#F5F7FB">{escape(p["title"])}</text>')
        o.append(f'<text x="32" y="114" font-family="{MONO}" font-size="13" fill="{MUTED}">Abhilitcode/{escape(p["repo"])}</text>')
        o.append(f'<rect x="32" y="129" width="56" height="3" rx="1.5" fill="url(#tl)"/>')
        y = 162
        for label, text, col in (("PROBLEM", p["problem"], "#F472B6"), ("SOLUTION", p["solution"], a1), ("IMPACT", p["impact"], CYAN)):
            o.append(f'<text x="32" y="{y}" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.5" fill="{col}">{label}</text>')
            lines = wrap(text, 15.5, W - 64)
            assert len(lines) <= 2, (p["slug"], label, lines)
            o.append(_panel_text(lines, 32, y + 23, 15.5, "#C9D1D9", 22))
            y += 23 + len(lines) * 22 + 12
        ly = body_end + 2
        o.append(f'<line x1="32" y1="{ly}" x2="{W - 32}" y2="{ly}" stroke="{LINE}"/>')
        parts = []
        for i, st in enumerate(p["stack"]):
            if i:
                parts.append(f'<tspan fill="{a2}"> · </tspan>')
            parts.append(f'<tspan>{escape(st)}</tspan>')
        o.append(f'<text x="32" y="{ly + 32}" font-family="{MONO}" font-size="13" fill="#9BA5B1" xml:space="preserve">{"".join(parts)}</text>')
        o.append('</svg>')
        write(f'project-{p["slug"]}.svg', "\n".join(o))


def achievement():
    W = 960
    a = ACHIEVEMENT
    cw = mono_w(a["cta"], 13) + 44
    cx = W - 28 - cw
    lines = wrap(a["text"], 15, cx - 24 - 140)
    H = 100 + len(lines) * 21
    cy = H / 2
    o = [svg_open(W, H, f'{a["kicker"]}: {a["title"]}. {a["text"]}')]
    o.append(f'<defs>{ACCENT_DEFS}<radialGradient id="g"><stop offset="0" stop-color="{BLUE}" stop-opacity=".25"/>'
             f'<stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>'
             f'<style>.sw{{animation:sw 3.6s ease-in-out infinite}}@keyframes sw{{0%,100%{{transform:translateX(0)}}50%{{transform:translateX(6px)}}}}'
             f'@media (prefers-reduced-motion: reduce){{.sw{{animation:none}}}}</style></defs>')
    o.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="{CARD}" stroke="{LINE}"/>')
    o.append(f'<g transform="translate(0,{cy - 62:.0f})">'
             f'<circle cx="80" cy="62" r="60" fill="url(#g)"/>'
             f'<circle cx="80" cy="62" r="36" fill="{CHIP}" stroke="url(#acc)" stroke-width="2"/>'
             f'<g class="sw"><path d="M62 66 C70 64 76 52 78 40 C84 50 90 60 98 66 Z" fill="url(#acc)"/></g>'
             f'<path d="M56 74 q6 -5 12 0 t12 0 t12 0 t12 0" fill="none" stroke="{CYAN}" stroke-width="2.2" stroke-linecap="round"/></g>')
    o.append(f'<text x="140" y="38" font-family="{MONO}" font-size="12.5" font-weight="700" letter-spacing="1.6" fill="{LAVENDER}">{escape(a["kicker"])}</text>')
    o.append(f'<text x="140" y="68" font-family="{SANS}" font-size="26" font-weight="700" fill="#F5F7FB">{escape(a["title"])}</text>')
    o.append(_panel_text(lines, 140, 96, 15, "#C9D1D9", 21))
    o.append(f'<rect x="{cx:.0f}" y="{cy - 18:.0f}" width="{cw:.0f}" height="36" rx="10" fill="{CHIP}" stroke="url(#acc)" stroke-opacity=".8"/>')
    o.append(f'<text x="{cx + 16:.0f}" y="{cy + 5:.0f}" font-family="{MONO}" font-size="13" fill="{TEXT}">{escape(a["cta"])}</text>')
    ax = cx + cw - 20
    o.append(f'<path d="M{ax - 4} {cy + 4:.0f} L{ax + 4} {cy - 4:.0f} M{ax - 2} {cy - 4:.0f} H{ax + 4} V{cy + 2:.0f}" fill="none" stroke="{MUTED}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append('</svg>')
    write("achievement-pull-shark.svg", "".join(o))


# --------------------------------------------------------------------------- #
# Social buttons
# --------------------------------------------------------------------------- #
def socials():
    H = 52
    for slug, label, key in SOCIALS:
        W = int(16 + 22 + 12 + sans_w(label, 16, bold=True) + 18 + 16 + 16)
        o = [svg_open(W, H, label)]
        o.append(f'<defs>{ACCENT_DEFS}</defs>')
        o.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="{CARD}" stroke="url(#acc)" stroke-opacity=".7" stroke-width="1.3"/>')
        o.append(icon(key, 16, 15, 22))
        o.append(f'<text x="50" y="32" font-family="{SANS}" font-size="16" font-weight="600" fill="{TEXT}">{escape(label)}</text>')
        ax = W - 28
        o.append(f'<path d="M{ax - 4} 31 L{ax + 4} 23 M{ax - 2} 23 H{ax + 4} V29" fill="none" stroke="{MUTED}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append('</svg>')
        write(f"social-{slug}.svg", "".join(o))


if __name__ == "__main__":
    banner()
    headers()
    footer()
    stack()
    case_studies()
    cards()
    achievement()
    socials()
    print("assets written to", OUT)
