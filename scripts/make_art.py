#!/usr/bin/env python3
"""Draws the profile card (light and dark) and the animated terminal. Edit the text, then run from the repo root."""
from html import escape

FONT = "Fira Code, Consolas, Menlo, monospace"
THEMES = {
    "dark": {"bg": "#0d1117", "text": "#c9d1d9", "muted": "#8b949e", "accent": "#58a6ff"},
    "light": {"bg": "#f6f8fa", "text": "#24292f", "muted": "#57606a", "accent": "#0a66c2"},
}

# A small feed-forward network.
ART = r"""
  (o)           (o)
     \ `.     .' / \
      \  `. .'  /   \
  (o)--\---(o)-/-----(o)
    \ `.\ .' \/     .' \
     \ .'\`. /\   .'    \
  (o)-\---(o)--\-(o)-----(@)
     \ \.' `./  \ `.    /
      \/\   /\   \  `. /
  (o)-/--\-(o)\---\--(o)
         .'  `.\   \ /
  (o)--''      `(o)-'
""".strip("\n").split("\n")

INFO = [
    ("title", "kanan@github"),
    ("Role", "Mobile Developer Intern, PanScience AI"),
    ("Next", "Application Engineer Intern, Google"),
    ("Study", "B.Tech AI and ML, BIT Mesra"),
    ("Languages", "Java, Python, C, JavaScript, SQL"),
    ("", ""),
    ("title", "Focus"),
    ("Backend", "Spring Boot, FastAPI, event-driven"),
    ("Cloud", "AWS, Docker, Terraform"),
    ("AI", "RAG, LLMs, knowledge graphs"),
    ("", ""),
    ("title", "Find me"),
    ("GitHub", "github.com/kanankotwani28"),
    ("LinkedIn", "linkedin.com/in/kanan-kotwani"),
    ("LeetCode", "leetcode.com/u/kanankotwani28"),
]


def svg(width, height, bg, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'font-family="{FONT}" font-size="14">{style}<rect width="100%" height="100%" rx="10" fill="{bg}"/>{body}</svg>\n')


def card(c):
    out = []
    for i, line in enumerate(ART):
        out.append(f'<text x="28" y="{58 + i * 20}" fill="{c["accent"]}" xml:space="preserve">{escape(line)}</text>')
    for i, (key, value) in enumerate(INFO):
        y = 34 + i * 20
        if key == "title":
            rule = "-" * (40 - len(value))
            out.append(f'<text x="330" y="{y}" fill="{c["accent"]}" font-weight="bold">{value} {rule}</text>')
        elif key:
            out.append(f'<text x="330" y="{y}" fill="{c["muted"]}">{key}: <tspan fill="{c["text"]}">{escape(value)}</tspan></text>')
    return svg(720, 340, c["bg"], "".join(out))


def terminal():
    c = THEMES["dark"]
    lines = [
        ("$ whoami", "accent"), ("kanan: software engineer, AI/ML", "text"),
        ("$ ls projects/", "accent"), ("concord/  event-booking/", "text"), ("sentinel/  extraction/", "text"),
        ("$ cat now.txt", "accent"), ("backends that survive retries", "text"),
    ]
    out = [f'<circle cx="{18 + i * 18}" cy="18" r="5" fill="{f}"/>' for i, f in enumerate(("#ff5f56", "#ffbd2e", "#27c93f"))]
    for i, (line, colour) in enumerate(lines):
        out.append(f'<text class="l" style="animation-delay:{i * 0.6:.1f}s" x="18" y="{56 + i * 24}" fill="{c[colour]}">{escape(line)}</text>')
    out.append(f'<rect class="cur" x="18" y="{42 + len(lines) * 24}" width="9" height="17" fill="{c["text"]}"/>')
    style = ("<style>.l{opacity:0;animation:show .01s forwards}@keyframes show{to{opacity:1}}"
             ".cur{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
             "@media (prefers-reduced-motion:reduce){.l{opacity:1;animation:none}.cur{animation:none}}</style>")
    return svg(340, 250, c["bg"], "".join(out), style)


for name, colours in THEMES.items():
    open(f"profile_card_{name}.svg", "w").write(card(colours))
open("terminal.svg", "w").write(terminal())
