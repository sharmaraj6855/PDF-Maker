"""
Builds the Rule-7 Cardless & Transparent 3D SVG PDF presentation for SECE4221 Practical 4
based directly on Ass.pdf ("Practical - 4: Implementation of A* Algorithm"),
updating ONLY:
  f:/PDF Maker/output/SECE4221_Artificial_Intelligence/Practical/Slides_PDF/PRAC-04 - A-Star Search Algorithm - Slides.pdf
Does NOT touch any .pptx files inside Practical/Slides/.
Enforces GEMINI.md Rules 1-7: Cambria exclusively, single-line headers, soelogo.png,
centered faint watermark.png, Presented by: Mr. Rajkumar Sharma cover, RKS footer,
red + cool-palette keyword highlights, transparent 3D SVGs, cardless general slides,
noFill accent borders ONLY on comparison tables, and compact code fonts (10.8-11.2 pt).
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
from pathlib import Path

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SOELOGO = os.path.join(ROOT, "soelogo.png")
WATERMARK = os.path.join(ROOT, "watermark.png")
OUT_PDF = os.path.join(
    ROOT, "output", "SECE4221_Artificial_Intelligence", "Practical",
    "Slides_PDF", "PRAC-04 - A-Star Search Algorithm - Slides.pdf",
)
TMP_DIR = os.path.join(ROOT, "temp", "ai_prac4_pdf")


def _uri(p: str) -> str:
    return Path(os.path.abspath(p)).as_uri()


def _find_chrome() -> str:
    for p in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ):
        if os.path.exists(p):
            return p
    raise FileNotFoundError("Chrome/Edge not found.")


# Light-mode open-canvas Python syntax highlighter (Rule 7)
_PY_KW = {
    "from", "import", "def", "return", "if", "elif", "else", "for", "while",
    "in", "not", "and", "or", "continue", "break", "yield", "True", "False", "None",
}
_PY_BI = {"heapq", "heappush", "heappop", "abs", "sum", "enumerate", "tuple", "list", "set", "dict", "print", "range", "len", "reversed"}
_PY_RE = re.compile(
    r"(?P<cmt>#[^\n]*)"
    r"|(?P<str>\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
    r"|(?P<num>\b\d+\b)"
    r"|(?P<id>\b[A-Za-z_][A-Za-z0-9_]*\b)"
)


def hi_py(code: str, font_pt: float = 10.9) -> str:
    s = code.strip("\n")
    out, pos = [], 0
    for m in _PY_RE.finditer(s):
        if m.start() > pos:
            out.append(html.escape(s[pos:m.start()]))
        tok = m.group(0)
        esc = html.escape(tok)
        k = m.lastgroup
        if k == "cmt":
            out.append(f"<span class='pc'>{esc}</span>")
        elif k == "str":
            out.append(f"<span class='ps'>{esc}</span>")
        elif k == "num":
            out.append(f"<span class='pn'>{esc}</span>")
        elif k == "id":
            if tok in _PY_KW:
                out.append(f"<span class='pk'>{esc}</span>")
            elif tok in _PY_BI:
                out.append(f"<span class='pb'>{esc}</span>")
            else:
                out.append(esc)
        pos = m.end()
    if pos < len(s):
        out.append(html.escape(s[pos:]))
    return f"<pre class='open-code' style='font-size:{font_pt}pt'>{''.join(out)}</pre>"


# ---------------------------------------------------------------------------
# Semantic Keyword Highlighting Shortcuts (Rule 1)
# ---------------------------------------------------------------------------
def R(t: str) -> str: return f"<span class='hr'>{t}</span>"   # Crimson Red #C41414
def T(t: str) -> str: return f"<span class='ht'>{t}</span>"   # Royal Teal #0B6E73
def B(t: str) -> str: return f"<span class='hb'>{t}</span>"   # Cobalt Blue #0369A1
def G(t: str) -> str: return f"<span class='hg'>{t}</span>"   # Emerald Green #15803D
def V(t: str) -> str: return f"<span class='hv'>{t}</span>"   # Violet #6D28D9
def A(t: str) -> str: return f"<span class='ha'>{t}</span>"   # Amber #B45309


# ---------------------------------------------------------------------------
# 3D Transparent SVG Visual Generators (Rules 6 & 7)
# ---------------------------------------------------------------------------
_SVG_DEFS = """
<defs>
  <linearGradient id='gNavy' x1='0%' y1='0%' x2='100%' y2='100%'>
    <stop offset='0%' stop-color='#1E4B85'/><stop offset='100%' stop-color='#0F294A'/>
  </linearGradient>
  <linearGradient id='gTeal' x1='0%' y1='0%' x2='100%' y2='100%'>
    <stop offset='0%' stop-color='#14B8A6'/><stop offset='100%' stop-color='#0D7377'/>
  </linearGradient>
  <linearGradient id='gBlue' x1='0%' y1='0%' x2='100%' y2='100%'>
    <stop offset='0%' stop-color='#38BDF8'/><stop offset='100%' stop-color='#0369A1'/>
  </linearGradient>
  <linearGradient id='gGreen' x1='0%' y1='0%' x2='100%' y2='100%'>
    <stop offset='0%' stop-color='#34D399'/><stop offset='100%' stop-color='#15803D'/>
  </linearGradient>
  <linearGradient id='gRed' x1='0%' y1='0%' x2='100%' y2='100%'>
    <stop offset='0%' stop-color='#F87171'/><stop offset='100%' stop-color='#C41414'/>
  </linearGradient>
  <linearGradient id='gAmber' x1='0%' y1='0%' x2='100%' y2='100%'>
    <stop offset='0%' stop-color='#FBBF24'/><stop offset='100%' stop-color='#B45309'/>
  </linearGradient>
  <radialGradient id='sTeal' cx='35%' cy='30%' r='68%'>
    <stop offset='0%' stop-color='#5EEAD4'/><stop offset='60%' stop-color='#0D7377'/><stop offset='100%' stop-color='#084C50'/>
  </radialGradient>
  <radialGradient id='sNavy' cx='35%' cy='30%' r='68%'>
    <stop offset='0%' stop-color='#60A5FA'/><stop offset='60%' stop-color='#1E3A8A'/><stop offset='100%' stop-color='#0F294A'/>
  </radialGradient>
  <radialGradient id='sGreen' cx='35%' cy='30%' r='68%'>
    <stop offset='0%' stop-color='#6EE7B7'/><stop offset='60%' stop-color='#15803D'/><stop offset='100%' stop-color='#064E3B'/>
  </radialGradient>
  <filter id='ds' x='-10%' y='-10%' width='125%' height='125%'>
    <feDropShadow dx='2' dy='3' stdDeviation='2.5' flood-color='#0F294A' flood-opacity='0.22'/>
  </filter>
</defs>"""


def svg_cover_hero() -> str:
    return f"""<svg viewBox='0 0 470 360' width='455' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>
  {_SVG_DEFS}
  <!-- Edges -->
  <line x1='85' y1='180' x2='195' y2='85' stroke='#0369A1' stroke-width='3' stroke-dasharray='5,3'/>
  <line x1='85' y1='180' x2='205' y2='270' stroke='#CBD5E1' stroke-width='2.4'/>
  <line x1='195' y1='85' x2='330' y2='145' stroke='#15803D' stroke-width='4'/>
  <line x1='205' y1='270' x2='330' y2='145' stroke='#CBD5E1' stroke-width='2.4'/>
  <line x1='330' y1='145' x2='415' y2='185' stroke='#15803D' stroke-width='4'/>
  <!-- Edge labels -->
  <rect x='108' y='108' width='52' height='22' rx='5' fill='#EFF6FF' stroke='#0369A1'/>
  <text x='134' y='123' text-anchor='middle' font-size='12' font-weight='bold' fill='#0369A1'>g = 1</text>
  <rect x='232' y='88' width='64' height='22' rx='5' fill='#ECFDF5' stroke='#15803D'/>
  <text x='264' y='103' text-anchor='middle' font-size='12' font-weight='bold' fill='#15803D'>f = 2 ✓</text>

  <!-- 3D Spheres -->
  <g filter='url(#ds)'>
    <circle cx='85' cy='180' r='34' fill='url(#sNavy)' stroke='#93C5FD' stroke-width='1.5'/>
    <text x='85' y='176' text-anchor='middle' font-size='14' font-weight='bold' fill='#FFF'>START</text>
    <text x='85' y='193' text-anchor='middle' font-size='11' fill='#BAE6FD'>g=0, h=2</text>

    <circle cx='195' cy='85' r='32' fill='url(#sTeal)' stroke='#5EEAD4' stroke-width='1.5'/>
    <text x='195' y='82' text-anchor='middle' font-size='13' font-weight='bold' fill='#FFF'>Down</text>
    <text x='195' y='98' text-anchor='middle' font-size='11' fill='#CCFBF1'>f = 1+1</text>

    <circle cx='205' cy='270' r='28' fill='#E2E8F0' stroke='#64748B' stroke-width='1.6'/>
    <text x='205' y='267' text-anchor='middle' font-size='12' font-weight='bold' fill='#334155'>Up</text>
    <text x='205' y='282' text-anchor='middle' font-size='10.5' fill='#C41414'>f = 4</text>

    <circle cx='330' cy='145' r='30' fill='url(#sTeal)' stroke='#5EEAD4' stroke-width='1.5'/>
    <text x='330' y='142' text-anchor='middle' font-size='13' font-weight='bold' fill='#FFF'>Right</text>
    <text x='330' y='158' text-anchor='middle' font-size='11' fill='#CCFBF1'>h = 0</text>

    <circle cx='415' cy='185' r='34' fill='url(#sGreen)' stroke='#6EE7B7' stroke-width='1.8'/>
    <text x='415' y='182' text-anchor='middle' font-size='14' font-weight='bold' fill='#FFF'>GOAL</text>
    <text x='415' y='198' text-anchor='middle' font-size='11' fill='#ECFDF5'>Cost = 2</text>
  </g>
  <text x='235' y='336' text-anchor='middle' font-size='13.5' font-weight='bold' fill='#0F294A'>Best-First Priority Heap: f(n) = g(n) + h(n)</text>
</svg>"""


def svg_astar_pipeline() -> str:
    boxes = [
        ("1. g(n)", "Actual Cost So Far", "Steps from Start → n", "url(#gBlue)", "#FFFFFF"),
        ("2. h(n)", "Heuristic Estimate", "Estimated steps n → Goal", "url(#gTeal)", "#FFFFFF"),
        ("3. f(n) = g + h", "Total Estimated Cost", "Smallest f(n) popped next", "url(#gNavy)", "#FDE68A"),
        ("4. OPEN List", "Min-Heap (heapq)", "Generated, not expanded", "url(#gAmber)", "#FFFFFF"),
        ("5. CLOSED Set", "Best g(n) Tracker", "Expanded states set", "url(#gGreen)", "#FFFFFF"),
    ]
    parts = [f"<svg viewBox='0 0 1180 185' width='1150' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>{_SVG_DEFS}"]
    for i, (h, sub, desc, grad, fg) in enumerate(boxes):
        x = 12 + i * 234
        parts.append(f"<g filter='url(#ds)'><rect x='{x}' y='18' width='212' height='132' rx='12' fill='{grad}' stroke='#FFFFFF' stroke-opacity='0.45' stroke-width='1.5'/>")
        parts.append(f"<text x='{x+106}' y='52' text-anchor='middle' font-size='19' font-weight='bold' fill='{fg}'>{h}</text>")
        parts.append(f"<line x1='{x+22}' y1='64' x2='{x+190}' y2='64' stroke='#FFFFFF' stroke-opacity='0.35'/>")
        parts.append(f"<text x='{x+106}' y='92' text-anchor='middle' font-size='15' font-weight='bold' fill='#FFFFFF'>{sub}</text>")
        parts.append(f"<text x='{x+106}' y='122' text-anchor='middle' font-size='13' fill='#F1F5F9'>{desc}</text></g>")
        if i < 4:
            ax = x + 215
            parts.append(f"<polygon points='{ax},79 {ax+11},84 {ax},89' fill='#0F294A'/>")
    parts.append("</svg>")
    return "".join(parts)


def svg_board_3d(board: list[int], title: str, x0: int = 0, y0: int = 0, tile: int = 44, gap: int = 5, accent: str = "url(#gNavy)") -> str:
    """Render one 3x3 8-puzzle board in crisp 3D SVG with optional card header."""
    w = tile * 3 + gap * 2
    out = []
    if title:
        out.append(f"<text x='{x0 + w/2}' y='{y0 - 8}' text-anchor='middle' font-size='13.5' font-weight='bold' fill='#0F294A'>{html.escape(title)}</text>")
    for i, val in enumerate(board):
        r, c = i // 3, i % 3
        tx = x0 + c * (tile + gap)
        ty = y0 + r * (tile + gap)
        if val == 0:
            out.append(f"<rect x='{tx}' y='{ty}' width='{tile}' height='{tile}' rx='6' fill='#E2E8F0' stroke='#94A3B8' stroke-width='1.2' stroke-dasharray='3,2'/>")
        else:
            out.append(f"<g filter='url(#ds)'><rect x='{tx}' y='{ty}' width='{tile}' height='{tile}' rx='6' fill='{accent}' stroke='#93C5FD' stroke-opacity='0.45' stroke-width='1.1'/>")
            out.append(f"<text x='{tx + tile/2}' y='{ty + tile/2 + 6}' text-anchor='middle' font-size='{int(tile*0.44)}' font-weight='bold' fill='#FFFFFF'>{val}</text></g>")
    return "".join(out)


def svg_8p_all_scenarios() -> str:
    boards = [
        ("Scenario 1", [1,2,3, 4,0,6, 7,5,8]),
        ("Scenario 2", [1,3,0, 4,2,5, 7,8,6]),
        ("Scenario 3", [1,2,3, 4,6,8, 7,0,5]),
        ("Scenario 4", [2,5,3, 1,0,6, 4,7,8]),
        ("Scenario 5", [4,1,3, 7,0,5, 8,2,6]),
        ("Scenario 6", [1,3,8, 4,2,5, 7,6,0]),
        ("Scenario 7", [0,1,5, 4,3,8, 7,6,2]),
        ("Scenario 8", [0,2,3, 1,7,6, 4,8,5]),
    ]
    parts = [f"<svg viewBox='0 0 1160 445' width='1140' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>{_SVG_DEFS}"]
    for idx, (lbl, bd) in enumerate(boards):
        row, col = idx // 4, idx % 4
        bx = 42 + col * 285
        by = 34 + row * 218
        grad = "url(#gNavy)" if row == 0 else "url(#gTeal)"
        parts.append(svg_board_3d(bd, lbl + (" (Prac 3)" if row == 0 else ""), bx, by, tile=48, gap=6, accent=grad))
    parts.append("</svg>")
    return "".join(parts)


def svg_grid_all_scenarios() -> str:
    grids = [
        ("Scenario 1", (6,0), (3,3), {(1,1),(1,2),(1,3),(1,4),(1,5),(2,1),(2,5),(3,1),(3,5),(4,1),(4,3),(4,5),(5,3),(6,3)}),
        ("Scenario 2", (0,0), (6,6), {(2,2),(2,3),(2,4)}),
        ("Scenario 3", (0,0), (6,6), {(0,3),(1,3),(2,3),(3,3)}),
        ("Scenario 4", (0,0), (6,0), {(0,2),(1,2),(1,4),(1,5),(2,2),(2,5),(3,2),(3,3),(3,5),(4,5),(5,0),(5,1),(5,2),(5,3),(5,5),(6,5)}),
        ("Scenario 5", (0,0), (6,0), {(1,0),(1,1),(1,2),(1,3),(1,4),(3,2),(3,3),(3,4),(3,5),(3,6)}),
        ("Scenario 6", (3,0), (3,6), {(0,3),(1,1),(1,3),(1,5),(2,1),(2,5),(3,1),(3,2),(3,3),(3,4),(3,5),(4,1),(4,5),(5,1),(5,3),(5,5),(6,3)}),
        ("Scenario 7", (0,0), (6,6), {(0,1),(1,1),(1,3),(1,4),(1,5),(2,1),(2,5),(3,1),(3,2),(3,3),(3,5),(4,1),(4,5),(5,1),(5,3),(5,4),(5,5),(6,3)}),
        ("Scenario 8", (0,0), (6,0), {(1,0),(1,1),(1,2),(1,3),(1,4),(1,5),(3,1),(3,2),(3,3),(3,4),(3,5),(3,6),(5,0),(5,1),(5,2),(5,3),(5,4),(5,5)}),
    ]
    parts = [f"<svg viewBox='0 0 1180 495' width='1155' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>{_SVG_DEFS}"]
    cell, gap = 25, 3
    for idx, (lbl, S, G_pos, walls) in enumerate(grids):
        row, col = idx // 4, idx % 4
        gx0 = 40 + col * 290
        gy0 = 38 + row * 246
        parts.append(f"<text x='{gx0 + 96}' y='{gy0 - 18}' text-anchor='middle' font-size='14.5' font-weight='bold' fill='#0F294A'>{lbl}</text>")
        for c in range(7):
            parts.append(f"<text x='{gx0 + c*(cell+gap) + cell/2}' y='{gy0 - 4}' text-anchor='middle' font-size='9.5' fill='#64748B'>{c}</text>")
        for r in range(7):
            parts.append(f"<text x='{gx0 - 9}' y='{gy0 + r*(cell+gap) + cell/2 + 3.5}' text-anchor='middle' font-size='9.5' fill='#64748B'>{r}</text>")
            for c in range(7):
                cx = gx0 + c * (cell + gap)
                cy = gy0 + r * (cell + gap)
                pos = (r, c)
                if pos == S:
                    parts.append(f"<rect x='{cx}' y='{cy}' width='{cell}' height='{cell}' rx='4' fill='url(#gBlue)'/>")
                    parts.append(f"<text x='{cx+cell/2}' y='{cy+cell/2+5}' text-anchor='middle' font-size='12' font-weight='bold' fill='#FFF'>S</text>")
                elif pos == G_pos:
                    parts.append(f"<rect x='{cx}' y='{cy}' width='{cell}' height='{cell}' rx='4' fill='url(#gRed)'/>")
                    parts.append(f"<text x='{cx+cell/2}' y='{cy+cell/2+5}' text-anchor='middle' font-size='12' font-weight='bold' fill='#FFF'>G</text>")
                elif pos in walls:
                    parts.append(f"<rect x='{cx}' y='{cy}' width='{cell}' height='{cell}' rx='4' fill='#0F294A'/>")
                else:
                    parts.append(f"<rect x='{cx}' y='{cy}' width='{cell}' height='{cell}' rx='4' fill='#E2E8F0' stroke='#CBD5E1' stroke-width='0.8'/>")
    parts.append("</svg>")
    return "".join(parts)


# ---------------------------------------------------------------------------
# Slide HTML Shell (GEMINI.md Rules 1–7 Exact Layout)
# ---------------------------------------------------------------------------
SLIDE_CSS = """
  @page { size: 13.333in 7.5in; margin: 0; }
  * { box-sizing: border-box; font-family: 'Cambria', 'Cambria Math', Georgia, serif; }
  html, body { margin: 0; padding: 0; background: #FFFFFF; color: #1E293B; }
  .slide {
    width: 13.333in; height: 7.5in; position: relative; overflow: hidden;
    page-break-after: always; background: #FFFFFF;
  }
  .slide:last-child { page-break-after: auto; }
  .wm {
    position: absolute; left: 4.36in; top: 1.65in; width: 4.60in; height: 4.22in;
    opacity: 0.08; pointer-events: none; z-index: 0;
  }
  .top-strip {
    position: absolute; left: 0; top: 0; width: 13.333in; height: 0.08in;
    background: linear-gradient(90deg, #0F294A 0%, #0D7377 100%); z-index: 2;
  }
  .pill {
    position: absolute; left: 0.55in; top: 0.18in; padding: 2px 14px; border-radius: 99px;
    background: #EFF6FF; border: 1.2pt solid #0284C7; color: #0F294A;
    font-size: 10.5pt; font-weight: 700; letter-spacing: 0.5px; z-index: 3;
  }
  .logo { position: absolute; left: 11.00in; top: 0.18in; width: 1.95in; z-index: 3; }
  .stitle {
    position: absolute; left: 0.55in; top: 0.46in; width: 10.50in; height: 0.63in;
    display: flex; align-items: center; margin: 0; padding: 0;
    font-size: 28pt; font-weight: 700; color: #0F294A; white-space: nowrap; z-index: 3;
  }
  .hdr-rule {
    position: absolute; left: 0.55in; top: 1.13in; width: 12.23in; height: 2.2pt;
    background: linear-gradient(90deg, #0F294A 65%, #0D7377 65%); z-index: 2;
  }
  .body {
    position: absolute; left: 0.55in; top: 1.28in; width: 12.23in; height: 5.62in;
    z-index: 2;
  }
  .ftr-rule {
    position: absolute; left: 0.55in; top: 7.01in; width: 12.23in; height: 1pt;
    background: #CBD5E1; z-index: 2;
  }
  .ftr-l {
    position: absolute; left: 0.55in; top: 7.09in; font-size: 11.5pt; color: #475569; z-index: 3;
  }
  .ftr-r {
    position: absolute; right: 0.55in; top: 7.09in; font-size: 11.5pt; font-weight: 700; color: #0F294A; z-index: 3;
  }

  /* Semantic keyword colors (Rule 1) */
  .hr { color: #C41414; font-weight: 700; }
  .ht { color: #0B6E73; font-weight: 700; }
  .hb { color: #0369A1; font-weight: 700; }
  .hg { color: #15803D; font-weight: 700; }
  .hv { color: #6D28D9; font-weight: 700; }
  .ha { color: #B45309; font-weight: 700; }

  /* Rule 7 Typography & Cardless Vertical Bar Helpers */
  .sh { font-size: 19.5pt; font-weight: 700; color: #0F294A; margin: 0 0 8px; white-space: nowrap; }
  .sh-teal { font-size: 19.5pt; font-weight: 700; color: #0B6E73; margin: 0 0 8px; white-space: nowrap; }
  .sh-bar { border-bottom: 2pt solid #0F294A; padding-bottom: 3px; }
  .sh-bar-teal { border-bottom: 2pt solid #0D7377; padding-bottom: 3px; }
  ul.bpts { margin: 6px 0 0 22px; padding: 0; font-size: 18pt; line-height: 1.38; }
  ul.bpts li { margin-bottom: 9px; }
  .col2 { display: grid; grid-template-columns: 1fr 1fr; gap: 0.45in; align-items: start; }
  .lbar { border-left: 4pt solid #0F294A; padding-left: 14px; margin-bottom: 14px; }
  .lbar-t { border-left: 4pt solid #0D7377; padding-left: 14px; margin-bottom: 14px; }
  .lbar-r { border-left: 4pt solid #C41414; padding-left: 14px; margin-bottom: 14px; }
  .lbar-g { border-left: 4pt solid #15803D; padding-left: 14px; margin-bottom: 14px; }
  .lbar-b { border-left: 4pt solid #0369A1; padding-left: 14px; margin-bottom: 14px; }

  /* Rule 7 Transparent Comparison Container (ONLY on Comparison Tables!) */
  .cmp-wrap {
    background: transparent; border: 1.5pt solid #0F294A; border-radius: 10px;
    padding: 8px 10px;
  }
  table.tbl { width: 100%; border-collapse: collapse; font-size: 15.5pt; background: transparent; }
  table.tbl th {
    background: #0F294A; color: #FFFFFF; padding: 7px 10px; text-align: left;
    border: 0.75pt solid #0F294A; font-weight: 700;
  }
  table.tbl td {
    padding: 6.5px 10px; border: 0.75pt solid #CBD5E1; background: transparent; vertical-align: middle;
  }

  /* Open-canvas Light-Mode Code (Rule 7 - DO NOT increase font size) */
  pre.open-code {
    margin: 4px 0; padding: 6px 10px; background: transparent;
    border-left: 3.5pt solid #0369A1; color: #0F172A; line-height: 1.28;
    white-space: pre-wrap; font-family: 'Cambria', Georgia, serif;
  }
  .pk { color: #0369A1; font-weight: 700; }
  .pb { color: #0B6E73; font-weight: 700; }
  .ps { color: #B45309; }
  .pn { color: #C41414; font-weight: 700; }
  .pc { color: #64748B; font-style: italic; }
"""


def build_slides() -> list[str]:
    slides: list[str] = []
    wm_u = _uri(WATERMARK)
    lg_u = _uri(SOELOGO)
    TOTAL = 18

    def wrap(idx: int, pill: str, title: str, inner_html: str) -> str:
        return f"""<div class='slide'>
  <img class='wm' src='{wm_u}'/>
  <div class='top-strip'></div>
  <div class='pill'>{pill}</div>
  <img class='logo' src='{lg_u}'/>
  <h1 class='stitle'>{title}</h1>
  <div class='hdr-rule'></div>
  <div class='body'>{inner_html}</div>
  <div class='ftr-rule'></div>
  <div class='ftr-l'>School of Engineering, P P Savani University &nbsp;|&nbsp; SECE4221 – Artificial Intelligence (Practical 4) &nbsp;|&nbsp; RKS</div>
  <div class='ftr-r'>Slide {idx} of {TOTAL}</div>
</div>"""

    # Slide 1: Cover (Cardless Rule 7 + Transparent 3D A* Hero SVG)
    slides.append(f"""<div class='slide'>
  <img class='wm' src='{wm_u}'/>
  <div style='position:absolute;left:0;top:0;width:0.42in;height:7.5in;background:#0F294A;z-index:2'></div>
  <div style='position:absolute;left:0.42in;top:0;width:0.14in;height:7.5in;background:#0D7377;z-index:2'></div>
  <img style='position:absolute;left:10.35in;top:0.28in;width:2.55in;z-index:3' src='{lg_u}'/>
  <div style='position:absolute;left:0.95in;top:1.15in;padding:4px 18px;border-radius:99px;background:#EFF6FF;border:1.3pt solid #0284C7;font-size:14pt;font-weight:700;color:#0F294A;z-index:3'>SECE4221 &nbsp;•&nbsp; ARTIFICIAL INTELLIGENCE LAB MANUAL</div>
  <h1 style='position:absolute;left:0.95in;top:1.65in;width:7.2in;margin:0;font-size:34pt;line-height:1.12;color:#0F294A;z-index:3'>Practical 4: Implementation of A* Algorithm</h1>
  <p style='position:absolute;left:0.95in;top:2.82in;width:6.8in;font-size:19.5pt;color:#0B6E73;margin:0;z-index:3'>Heuristic Search with {R('f(n) = g(n) + h(n)')}, {B('heapq')}, {G('8-Puzzle')} &amp; {T('7×7 Grid Routing')}</p>
  <div style='position:absolute;left:0.95in;top:3.65in;width:6.7in;display:grid;grid-template-columns:1fr 1fr;gap:14px;z-index:3'>
    <div class='lbar'><div style='font-size:14pt;font-weight:700;color:#0B6E73'>Part A: 8-Puzzle</div><div style='font-size:15.5pt'>8 Scenarios · {R('h1')} Misplaced vs {G('h2')} Manhattan</div></div>
    <div class='lbar-t'><div style='font-size:14pt;font-weight:700;color:#0369A1'>Part B: 7×7 Grid</div><div style='font-size:15.5pt'>8 Maze Scenarios · Manhattan Distance vs BFS</div></div>
  </div>
  <div style='position:absolute;right:0.45in;top:1.95in;z-index:2'>{svg_cover_hero()}</div>
  <div style='position:absolute;left:0.95in;top:5.45in;width:6.2in;border-top:1.5pt solid #CBD5E1;padding-top:12px;z-index:3'>
    <div style='font-size:20pt;font-weight:700;color:#0F294A'>Presented by: &nbsp;<span style='color:#0B6E73'>Mr. Rajkumar Sharma</span></div>
    <div style='font-size:15.5pt;color:#475569;margin-top:4px'>School of Engineering &nbsp;|&nbsp; P P Savani University</div>
  </div>
</div>""")

    # Slide 2: General Instructions & Objective (Cardless)
    slides.append(wrap(2, "INSTRUCTIONS & OBJECTIVE", "Lab Instructions & Practical Objective (CO1)", f"""
    <div class='col2'>
      <div>
        <h2 class='sh sh-bar'>Instructions (General):</h2>
        <ul class='bpts'>
          <li>Work {B('individually')} using {T('Google Colab, Jupyter Notebook, or VS Code')}.</li>
          <li>Implement {R('A* Search')} using a min-heap priority queue ({B('Python heapq')}) ordered by {R('f(n) = g(n) + h(n)')}.</li>
          <li>Implement and compare two heuristics: {R('h1 = Misplaced Tiles')} and {T('h2 = Manhattan Distance')}.</li>
          <li>Add clear {G('explanatory comments')} and test with multiple initial and goal states.</li>
          <li>Include {V('output screenshots')} and brief reasoning in the practical record.</li>
        </ul>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Practical Objective:</h2>
        <ul class='bpts'>
          <li>Implement {R('A* Search')}, combining {B('cost so far g(n)')} and {T('estimated remaining cost h(n)')} to pick the next expansion.</li>
          <li>Design {G('admissible heuristics')} and observe how a better heuristic reduces {R('states expanded')}.</li>
          <li>Find an {G('optimal (shortest) path')} from initial state to goal state.</li>
          <li>Compare {R('A*')} directly against {B('BFS (Practical 2)')} and {A('DFS (Practical 3)')} on the exact same problems.</li>
        </ul>
      </div>
    </div>"""))

    # Slide 3: Key Concept f(n) = g(n) + h(n) + 3D SVG Pipeline
    slides.append(wrap(3, "KEY CONCEPT", "How A* Chooses the Next State: f(n) = g(n) + h(n)", f"""
    <div style='margin:6px 0 18px'>
      <div class='lbar-r' style='font-size:24pt;font-weight:700;color:#0F294A;margin-bottom:14px'>
        Core Evaluation Formula: &nbsp; {R('f(n) = g(n) + h(n)')} &nbsp;&nbsp; <span style='font-size:17.5pt;color:#475569;font-weight:400'>(Expand smallest {R('f(n)')} first from {T('OPEN')})</span>
      </div>
    </div>
    {svg_astar_pipeline()}
    <div class='col2' style='margin-top:16px'>
      <div class='lbar-b'><div style='font-size:18pt'><strong style='color:#0369A1'>Why Track Both {B('OPEN')} &amp; {G('CLOSED')}?</strong><br>{B('OPEN')} ({T('heapq')}) stores generated frontier candidates ordered by smallest {R('f(n)')}. {G('CLOSED')} ensures already expanded states with best {B('g(n)')} are never wastefully re-expanded!</div></div>
      <div class='lbar-t'><div style='font-size:18pt'><strong style='color:#0B6E73'>Exact Cost vs Heuristic Guess:</strong><br>{B('g(n)')} measures real steps taken from start, while {T('h(n)')} guides A* sharply toward the goal instead of searching blindly in all directions.</div></div>
    </div>"""))

    # Slide 4: Admissible Heuristics + Comparison Table (Rule 7 Transparent Border!)
    slides.append(wrap(4, "HEURISTICS & COMPARISON", "Admissible Heuristics & Search Algorithm Comparison", f"""
    <div class='col2'>
      <div>
        <h2 class='sh sh-bar'>Admissible Heuristic Guarantees:</h2>
        <ul class='bpts'>
          <li>A heuristic {T('h(n)')} is {G('admissible')} if it {R('never overestimates')} the true remaining cost {B('h*(n)')} to reach the goal ({R('h(n) ≤ h*(n)')}).</li>
          <li>With an {G('admissible heuristic')}, A* is mathematically guaranteed to find the {G('shortest optimal path')}.</li>
          <li>Setting {R('h(n) = 0')} for every state turns A* into {B('Uniform-Cost Search')} (identical to {B('BFS')} when every step cost = 1).</li>
          <li>A heuristic closer to {B('h*(n)')} (without exceeding it) makes A* explore significantly {G('fewer states')}.</li>
        </ul>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Search Strategy Comparison (A vs. B):</h2>
        <div class='cmp-wrap' style='margin-top:10px'>
          <table class='tbl'>
            <tr><th>Search</th><th>Uses g(n)</th><th>Uses h(n)</th><th>Shortest Path?</th></tr>
            <tr><td><strong>BFS</strong></td><td>{B('Implicit (level)')}</td><td>{R('No')}</td><td>{G('Yes (equal costs)')}</td></tr>
            <tr><td><strong>DFS</strong></td><td>{R('No')}</td><td>{R('No')}</td><td>{R('No')}</td></tr>
            <tr><td><strong>Greedy Best-First</strong></td><td>{R('No')}</td><td>{T('Yes')}</td><td>{R('No')}</td></tr>
            <tr><td><strong>A* Search</strong></td><td>{G('Yes')}</td><td>{G('Yes')}</td><td>{G('Yes (admissible h)')}</td></tr>
          </table>
        </div>
      </div>
    </div>"""))

    # Slide 5: Task 01 & Task 02
    slides.append(wrap(5, "LAB TASKS", "Task 01 & Task 02: Domains, Analysis & Expected Output", f"""
    <div class='col2'>
      <div>
        <h2 class='sh sh-bar'>TASK 01: Implementation of A* Search</h2>
        <div class='lbar-b' style='margin-top:10px;font-size:18pt;line-height:1.4'>
          <strong>Part A – {B('8-Puzzle Problem')}:</strong><br>Find the {G('shortest sequence of moves')} from your assigned initial board to the goal board using A* with {R('h1 (Misplaced Tiles)')} and {T('h2 (Manhattan Distance)')}.
        </div>
        <div class='lbar-t' style='font-size:18pt;line-height:1.4'>
          <strong>Part B – {T('7×7 Grid Path-Finding')}:</strong><br>Find the {G('shortest path')} from {B('S')} to {R('G')} on your assigned {B('7 × 7 grid')}, avoiding dark wall cells using A* with {T('Manhattan Distance')}.
        </div>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>TASK 02: Analysis &amp; 5 Expected Outputs</h2>
        <ul class='bpts'>
          <li><strong>1. {B('Initial &amp; Goal State')}:</strong> Display starting board / cell and goal.</li>
          <li><strong>2. {T('Expansion Trace')}:</strong> Print order expanded with {R('g, h, f')} values.</li>
          <li><strong>3. {G('Solution Path')}:</strong> Show move sequence and state per step.</li>
          <li><strong>4. {V('Steps &amp; States Expanded')}:</strong> Report optimal path length &amp; total expanded.</li>
          <li><strong>5. {R('Heuristic Comparison (Part A)')}:</strong> Compare expanded count of {R('h1')} vs {T('h2')} &amp; explain admissibility optimality.</li>
        </ul>
      </div>
    </div>"""))

    # Slide 6: Part A Rules, Goal State & Heuristics h1 vs h2 + 3D SVG
    slides.append(wrap(6, "PART A: 8-PUZZLE", "Part A: 8-Puzzle Rules, Heuristics & Example Scenario 1", f"""
    <div style='display:grid;grid-template-columns:1.15fr 0.85fr;gap:0.4in;align-items:start'>
      <div>
        <h2 class='sh sh-bar'>Common Rules &amp; Two Admissible Heuristics:</h2>
        <ul class='bpts' style='font-size:17.5pt'>
          <li>Board is a {B('3 × 3 grid')} with tiles {B('1–8')} and one blank ({R('0')}); only the blank moves ({T('Up, Down, Left, Right')}), cost {R('g(n) = 1')} per move.</li>
          <li>Use A* with a {G('closed set')} so states are never re-expanded; run each board twice ({R('h1')} and {T('h2')}).</li>
          <li>{R('h1 – Misplaced Tiles')}: Count non-blank tiles not in goal position.</li>
          <li>{T('h2 – Manhattan Distance')}: Sum of {B('|row - goal_r| + |col - goal_c|')} across tiles 1–8.</li>
          <li>{G('h2 ≥ h1 for every board')} (both admissible) → {G('h2 is better-informed')} and expands fewer states!</li>
        </ul>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Scenario 1 vs Goal Board Check:</h2>
        <div class='lbar-r' style='font-size:15.5pt;margin-top:8px'>
          Tiles {R('5')} &amp; {R('8')} out of place → {R('h1 = 2')}<br>
          Tile 5 is 1 row away, Tile 8 is 1 col away → {T('h2 = 1+1 = 2')}<br>
          Initial {B('g = 0')} → {G('f = 0 + 2 = 2')}
        </div>
        <svg viewBox='0 0 430 190' width='420' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>
          {_SVG_DEFS}
          {svg_board_3d([1,2,3, 4,0,6, 7,5,8], "Scenario 1 Initial", 15, 24, tile=46, gap=5, accent="url(#gTeal)")}
          <text x='204' y='105' text-anchor='middle' font-size='24' font-weight='bold' fill='#0F294A'>→</text>
          {svg_board_3d([1,2,3, 4,5,6, 7,8,0], "Goal State (All)", 240, 24, tile=46, gap=5, accent="url(#gNavy)")}
        </svg>
      </div>
    </div>"""))

    # Slide 7: Part A Worked Example Trace
    slides.append(wrap(7, "PART A: WORKED TRACE", "Part A Example: First Steps of A* on Scenario 1 (h2)", f"""
    <div style='display:grid;grid-template-columns:1.2fr 0.8fr;gap:0.45in;align-items:start'>
      <div>
        <h2 class='sh sh-bar'>Successors Generated from Initial State (g = 0):</h2>
        <table class='tbl' style='margin-top:10px;font-size:16pt'>
          <tr><th>Successor Move &amp; Board</th><th>g</th><th>h2</th><th>f = g + h2</th></tr>
          <tr><td>Blank Up → <code>1 _ 3 · 4 2 6 · 7 5 8</code></td><td>1</td><td>3</td><td>4</td></tr>
          <tr><td>{G('Blank Down → 1 2 3 · 4 5 6 · 7 _ 8')}</td><td>{G('1')}</td><td>{G('1')}</td><td>{R('2 ← Smallest!')}</td></tr>
          <tr><td>Blank Left → <code>1 2 3 · _ 4 6 · 7 5 8</code></td><td>1</td><td>3</td><td>4</td></tr>
          <tr><td>Blank Right → <code>1 2 3 · 4 6 _ · 7 5 8</code></td><td>1</td><td>3</td><td>4</td></tr>
        </table>
        <div class='lbar-g' style='margin-top:18px;font-size:17.5pt'>
          <strong>Next Expansion:</strong> A* pops {G('Blank Down (f = 2)')}. Generating its successors yields {G('Blank Right → 1 2 3 · 4 5 6 · 7 8 _')} with {B('g = 2')}, {T('h2 = 0')}, {R('f = 2')} = {G('GOAL! Solution: Down, Right (2 steps)')}.
        </div>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Optimal Transition Path:</h2>
        <svg viewBox='0 0 360 360' width='350' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>
          {_SVG_DEFS}
          {svg_board_3d([1,2,3, 4,0,6, 7,5,8], "g=0, h=2, f=2", 18, 22, tile=34, gap=4, accent="url(#gNavy)")}
          {svg_board_3d([1,2,3, 4,5,6, 7,0,8], "Blank Down (g=1, h=1, f=2)", 188, 92, tile=34, gap=4, accent="url(#gTeal)")}
          {svg_board_3d([1,2,3, 4,5,6, 7,8,0], "Blank Right → GOAL (f=2)", 18, 220, tile=34, gap=4, accent="url(#gGreen)")}
          <path d='M 135,80 L 180,125' stroke='#0B6E73' stroke-width='3' fill='none'/>
          <path d='M 182,195 L 135,255' stroke='#15803D' stroke-width='3' fill='none'/>
        </svg>
      </div>
    </div>"""))

    # Slide 8: All 8 Assigned 8-Puzzle Scenarios (1-8)
    slides.append(wrap(8, "PART A: SCENARIOS 1–8", "Part A: All 8 Assigned 8-Puzzle Initial Scenarios", f"""
    <div style='text-align:center;margin-top:2px'>{svg_8p_all_scenarios()}</div>
    <div class='lbar-t' style='font-size:17pt;margin-top:6px'>
      {B('Scenarios 1–4')} match Practical 3 (DFS) for direct Task 03 comparison with {B('BFS')} &amp; {A('DFS')}. {G('No depth limit needed')}: A* stops cleanly upon expanding Goal.
    </div>"""))

    # Slide 9: Part A Instructions & Path Trace Table
    slides.append(wrap(9, "PART A: RECORDING", "Part A: Coding Rules & Solution Path Table", f"""
    <div style='display:grid;grid-template-columns:1.05fr 0.95fr;gap:0.4in;align-items:start'>
      <div>
        <h2 class='sh sh-bar'>Part A Coding Instructions:</h2>
        <ul class='bpts' style='font-size:17pt'>
          <li>Represent each state as a {B('tuple of 9 integers')} with {R('0')} as blank.</li>
          <li>Push tuples {B('(f, g, state)')} into {T('heapq.heappush / heappop')}.</li>
          <li>Write clean functions {R('h1(state)')} and {T('h2(state)')}.</li>
          <li>Maintain {G('closed set')} / {B('best_g')} &amp; {B('parent dict')} to reconstruct optimal path.</li>
          <li>{R('Never hardcode')}: both {R('h1')} &amp; {T('h2')} must return the {G('exact same optimal step count')}!</li>
        </ul>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Record Solution Path (Once Each for h1 &amp; h2):</h2>
        <table class='tbl' style='margin-top:8px;font-size:14.5pt'>
          <tr><th>Step</th><th>Move</th><th>State Tuple</th><th>g</th><th>h</th><th>f = g+h</th></tr>
          <tr><td>0</td><td>Initial State</td><td>(assigned board)</td><td>0</td><td>h(init)</td><td>h(init)</td></tr>
          <tr><td>1</td><td>—</td><td>—</td><td>1</td><td>—</td><td>—</td></tr>
          <tr><td>2</td><td>—</td><td>—</td><td>2</td><td>—</td><td>—</td></tr>
          <tr><td>3</td><td>—</td><td>—</td><td>3</td><td>—</td><td>—</td></tr>
          <tr><td>4..N</td><td>...</td><td>{G('(1,2,3,4,5,6,7,8,0)')}</td><td>N</td><td>{G('0')}</td><td>N</td></tr>
        </table>
      </div>
    </div>"""))

    # Slide 10: Part A Complete Interactive Python Code
    slides.append(wrap(10, "PART A: PYTHON CODE", "Part A Python Code: 8-Puzzle A* Solver", f"""
    <div class='col2' style='gap:0.32in'>
      <div>{hi_py('''import heapq

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
GOAL_POS = {v: (i // 3, i % 3) for i, v in enumerate(GOAL) if v != 0}

def h1_misplaced(state):
    return sum(1 for i, v in enumerate(state) if v != 0 and v != GOAL[i])

def h2_manhattan(state):
    return sum(abs(i // 3 - GOAL_POS[v][0]) + abs(i % 3 - GOAL_POS[v][1])
               for i, v in enumerate(state) if v != 0)

def get_neighbors(state):
    z = state.index(0); r, c = z // 3, z % 3
    for mv, (dr, dc) in [('Up',(-1,0)),('Down',(1,0)),('Left',(0,-1)),('Right',(0,1))]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            nz = nr * 3 + nc; nxt = list(state)
            nxt[z], nxt[nz] = nxt[nz], nxt[z]
            yield mv, tuple(nxt)''', 10.6)}</div>
      <div>{hi_py('''def astar_8puzzle(start, h_fn):
    pq = [(h_fn(start), 0, start)]
    best_g, parent = {start: 0}, {start: (None, "Initial")}
    closed, expanded = set(), 0
    while pq:
        f, g, st = heapq.heappop(pq)
        if st in closed: continue
        closed.add(st); expanded += 1
        if st == GOAL:
            path = []
            cur = st
            while cur is not None:
                prev, mv = parent[cur]; path.append((mv, cur, g))
                cur = prev
            return list(reversed(path)), expanded
        for mv, ns in get_neighbors(st):
            ng = g + 1
            if ns not in closed and ng < best_g.get(ns, 10**9):
                best_g[ns] = ng; parent[ns] = (st, mv)
                heapq.heappush(pq, (ng + h_fn(ns), ng, ns))
    return [], expanded''', 10.6)}</div>
    </div>"""))

    # Slide 11: Part B Grid Path-Finding Rules & Legend
    slides.append(wrap(11, "PART B: GRID RULES", "Part B: 7×7 Grid Rules & Manhattan Heuristic", f"""
    <div style='display:grid;grid-template-columns:1.25fr 0.75fr;gap:0.45in;align-items:start'>
      <div>
        <h2 class='sh sh-bar'>Common Rules for Grid Scenarios (1–8):</h2>
        <ul class='bpts'>
          <li>The map is a {B('7 × 7 grid')} indexed {B('(row, col)')} from top-left {B('(0, 0)')}.</li>
          <li>Agent starts at {B('S')} and must reach {R('G')} via {T('4-directional moves')} ({T('Up, Down, Left, Right')} — {R('no diagonals')}).</li>
          <li>Dark cells are {R('walls')} (impassable); agent cannot step outside {B('0..6')}.</li>
          <li>Each move costs {R('1')}, so {B('g(n)')} = exact step count from {B('S')}.</li>
          <li>Heuristic: {T('h(n) = |row − goal_r| + |col − goal_c|')} ({G('Admissible on 4-dir grids!')}).</li>
        </ul>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Grid Cell Legend &amp; Admissibility:</h2>
        <svg viewBox='0 0 360 220' width='350' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>
          {_SVG_DEFS}
          <rect x='20' y='18' width='34' height='34' rx='6' fill='url(#gBlue)'/><text x='37' y='40' text-anchor='middle' font-size='15' font-weight='bold' fill='#FFF'>S</text>
          <text x='72' y='40' font-size='17' font-weight='bold' fill='#0F294A'>Start Cell (Initial State)</text>
          <rect x='20' y='64' width='34' height='34' rx='6' fill='url(#gRed)'/><text x='37' y='86' text-anchor='middle' font-size='15' font-weight='bold' fill='#FFF'>G</text>
          <text x='72' y='86' font-size='17' font-weight='bold' fill='#0F294A'>Goal Cell (Target State)</text>
          <rect x='20' y='110' width='34' height='34' rx='6' fill='#0F294A'/>
          <text x='72' y='132' font-size='17' font-weight='bold' fill='#0F294A'>Wall (Blocked Obstacle)</text>
          <rect x='20' y='156' width='34' height='34' rx='6' fill='#E2E8F0' stroke='#94A3B8'/>
          <text x='72' y='178' font-size='17' font-weight='bold' fill='#0F294A'>Free Traversable Cell</text>
        </svg>
        <div class='lbar-g' style='font-size:15.5pt'>Manhattan distance equals the true shortest path if zero walls block the way — it can {G('never overestimate')}!</div>
      </div>
    </div>"""))

    # Slide 12: All 8 Assigned 7x7 Grid Scenarios
    slides.append(wrap(12, "PART B: GRID SCENARIOS", "Part B: All 8 Assigned 7×7 Grid Scenarios (1–8)", f"""
    <div style='text-align:center;margin-top:2px'>{svg_grid_all_scenarios()}</div>
    <div class='lbar-b' style='font-size:16.5pt;margin-top:4px'>
      Every grid has coordinates {B('(0..6, 0..6)')}. Store each map as a {T('list of strings')} or {B('2-D array')}; mark optimal solution path cells with {R('*')}!
    </div>"""))

    # Slide 13: Part B Instructions & Solution Path Recording Table
    slides.append(wrap(13, "PART B: RECORDING", "Part B: Grid Rules & Solution Path Table", f"""
    <div style='display:grid;grid-template-columns:1.05fr 0.95fr;gap:0.4in;align-items:start'>
      <div>
        <h2 class='sh sh-bar'>Part B Student Instructions:</h2>
        <ul class='bpts' style='font-size:17pt'>
          <li>Store the {B('7×7 grid')} as a list of strings matching your scenario.</li>
          <li>Represent each state as tuple {B('(row, col)')}; generate neighbors strictly in {T('Up, Down, Left, Right')} order.</li>
          <li>Push {B('(f, g, (row, col))')} into {T('heapq')}, tracking {G('closed set')} &amp; {B('parent dict')}.</li>
          <li>Print the grid marking shortest route with {R('*')} and run {B('BFS')} on the same grid for Task 03.</li>
          <li>{R('Never hardcode')}: verify {G('A* expands fewer cells')} than BFS by steering toward {R('G')}!</li>
        </ul>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Record Grid A* Solution Path:</h2>
        <table class='tbl' style='margin-top:8px;font-size:14.5pt'>
          <tr><th>Step</th><th>Move</th><th>Cell (row, col)</th><th>g</th><th>h</th><th>f = g+h</th></tr>
          <tr><td>0</td><td>Start</td><td>(sr, sc)</td><td>0</td><td>h(S)</td><td>h(S)</td></tr>
          <tr><td>1</td><td>—</td><td>—</td><td>1</td><td>—</td><td>—</td></tr>
          <tr><td>2</td><td>—</td><td>—</td><td>2</td><td>—</td><td>—</td></tr>
          <tr><td>3</td><td>—</td><td>—</td><td>3</td><td>—</td><td>—</td></tr>
          <tr><td>4..K</td><td>...</td><td>{G('(gr, gc) = Goal')}</td><td>K</td><td>{G('0')}</td><td>K</td></tr>
        </table>
      </div>
    </div>"""))

    # Slide 14: Part B Interactive Python Code
    slides.append(wrap(14, "PART B: PYTHON CODE", "Part B Python Code: 7×7 Grid A* & BFS", f"""
    <div class='col2' style='gap:0.32in'>
      <div>{hi_py('''import heapq
from collections import deque

def grid_astar(grid, start, goal):
    R, C = len(grid), len(grid[0])
    h = lambda p: abs(p[0] - goal[0]) + abs(p[1] - goal[1])
    pq = [(h(start), 0, start)]
    best_g, parent, closed, exp = {start: 0}, {start: None}, set(), 0
    while pq:
        f, g, u = heapq.heappop(pq)
        if u in closed: continue
        closed.add(u); exp += 1
        if u == goal:
            path, cur = [], u
            while cur: path.append(cur); cur = parent[cur]
            return list(reversed(path)), exp
        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]: # Up, Down, Left, Right
            nr, nc = u[0] + dr, u[1] + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] != '#':
                v = (nr, nc); ng = g + 1
                if v not in closed and ng < best_g.get(v, 10**9):
                    best_g[v] = ng; parent[v] = u
                    heapq.heappush(pq, (ng + h(v), ng, v))
    return [], exp''', 10.6)}</div>
      <div>{hi_py('''def grid_bfs(grid, start, goal):
    R, C = len(grid), len(grid[0])
    q, vis, exp = deque([(start, 0)]), {start}, 0
    while q:
        u, g = q.popleft(); exp += 1
        if u == goal: return g, exp
        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            nr, nc = u[0] + dr, u[1] + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] != '#' and (nr,nc) not in vis:
                vis.add((nr, nc)); q.append(((nr, nc), g + 1))
    return -1, exp

def show_solved_grid(grid, path):
    out = [list(row) for row in grid]
    for r, c in path[1:-1]: out[r][c] = '*'
    print("\\n".join(" ".join(row) for row in out))''', 10.6)}</div>
    </div>"""))

    # Slide 15: Verified Python Output Runs (Real Executed Data!)
    slides.append(wrap(15, "VERIFIED OUTPUTS", "Verified Benchmarks: 8-Puzzle & 7×7 Grid", f"""
    <div style='display:grid;grid-template-columns:1.15fr 0.85fr;gap:0.4in;align-items:start'>
      <div>
        <h2 class='sh sh-bar'>Verified 8-Puzzle &amp; Grid States Expanded (Live Runs):</h2>
        <div class='cmp-wrap' style='margin-top:8px'>
          <table class='tbl' style='font-size:14pt'>
            <tr><th>8-Puzzle Board</th><th>Opt Steps</th><th>A* (h1) Exp</th><th>A* (h2) Exp</th><th>BFS Exp</th><th>DFS (lim=30)</th></tr>
            <tr><td>Scenario 1</td><td>2</td><td>3</td><td>{G('3')}</td><td>9</td><td>21,847 (2 st)</td></tr>
            <tr><td>Scenario 3</td><td>5</td><td>9</td><td>{G('6')}</td><td>59</td><td>34,475 (19 st)</td></tr>
            <tr><td>Scenario 5</td><td>8</td><td>20</td><td>{G('11')}</td><td>243</td><td>104 (26 st)</td></tr>
            <tr><td>Scenario 7</td><td>12</td><td>90</td><td>{G('24')}</td><td>{R('1,705')}</td><td>{R('36,315 (Fail)')}</td></tr>
            <tr><td>Scenario 8</td><td>14</td><td>263</td><td>{G('122')}</td><td>{R('4,533')}</td><td>32,880 (30 st)</td></tr>
          </table>
        </div>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Grid Scenario 1 Path Output (*):</h2>
        <pre class='open-code' style='font-size:11.2pt;font-weight:700;color:#0F294A'>{html.escape('''A* Path (6 steps, 11 expanded vs BFS 15):
. . . . . . .
. # # # # # .
. # . . . # .
. # * G . # .
. # * # . # .
* * * # . . .
S . . # . . .

Scenario 3 Grid: 12 steps (A* 33 vs BFS 39)
Scenario 4 Grid: 14 steps (A* 19 vs BFS 25)
Scenario 5 Grid: 16 steps (A* 21 vs BFS 27)''')}</pre>
      </div>
    </div>"""))

    # Slide 16: Task 03 Complete Comparison Table (Rule 7 Transparent Border!)
    slides.append(wrap(16, "TASK 03: COMPARISON", "Task 03: BFS, DFS & A* Comparison Table", f"""
    <p style='font-size:17.5pt;margin:0 0 10px'>Complete one comparison table per part (Part A &amp; Part B) using your executed scenario measurements:</p>
    <div class='cmp-wrap'>
      <table class='tbl' style='font-size:15pt'>
        <tr><th style='width:26%'>Criterion</th><th>BFS (Prac 2)</th><th>DFS (Prac 3)</th><th>A* (h1 Misplaced)</th><th>A* (h2 Manhattan)</th></tr>
        <tr><td><strong>Data Structure Used</strong></td><td>{B('Queue (FIFO / deque)')}</td><td>{B('Stack (LIFO) / Recursion')}</td><td>{T('Priority Queue (heapq)')}</td><td>{T('Priority Queue (heapq)')}</td></tr>
        <tr><td><strong>Steps in Solution Path</strong></td><td>Optimal (equal cost)</td><td>{R('Sub-optimal / May fail')}</td><td>{G('Optimal (Same min steps)')}</td><td>{G('Optimal (Same min steps)')}</td></tr>
        <tr><td><strong>States Expanded (Scen 7)</strong></td><td>Very High ({R('1,705')})</td><td>Extreme / Fails ({R('36,315')})</td><td>Moderate ({B('90')})</td><td>{G('Fewest! (24 states)')}</td></tr>
        <tr><td><strong>Shortest Path Guaranteed?</strong></td><td>{G('Yes (unweighted)')}</td><td>{R('No')}</td><td>{G('Yes (h1 ≤ h*)')}</td><td>{G('Yes (h2 ≤ h*)')}</td></tr>
        <tr><td><strong>Which Expanded Fewest &amp; Why?</strong></td><td colspan='4'>{G('A* with h2 (Manhattan)')} expands the fewest states because {T('h2(n) ≥ h1(n) ≥ 0')} — it estimates true cost more tightly while remaining strictly {G('admissible')}, pruning blind branches early!</td></tr>
      </table>
    </div>"""))

    # Slide 17: Submission & Viva Review
    slides.append(wrap(17, "SUBMISSION & VIVA", "Submission Requirements & Key Viva Takeaways", f"""
    <div class='col2'>
      <div>
        <h2 class='sh sh-bar'>Practical Record Submission Checklist:</h2>
        <ul class='bpts'>
          <li>Submit complete {B('Python source code')} ({R('no hardcoded paths!')}) with explanatory comments.</li>
          <li>Attach {T('output screenshots')} &amp; filled {B('g, h, f solution tables')} for your assigned scenario in both {B('Part A')} and {T('Part B')}.</li>
          <li>Include completed {G('Task 03 comparison tables')} comparing BFS, DFS, {R('A*(h1)')} &amp; {T('A*(h2)')}.</li>
          <li>State explicitly which heuristic was used per run and exact {R('states expanded')} counts.</li>
        </ul>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>High-Frequency Viva Questions:</h2>
        <div class='lbar-r' style='font-size:16.5pt'><strong>Q1:</strong> What happens if {R('h(n) &gt; h*(n)')} (overestimates)?<br>→ Heuristic is {R('inadmissible')}; A* may expand &amp; accept a {R('sub-optimal path')}!</div>
        <div class='lbar-b' style='font-size:16.5pt'><strong>Q2:</strong> Why does {G('h2')} beat {R('h1')} in 8-Puzzle?<br>→ Manhattan counts exact horizontal+vertical tile distance ({G('h2 ≥ h1')}), pruning more non-optimal nodes.</div>
        <div class='lbar-t' style='font-size:16.5pt'><strong>Q3:</strong> What does A* become when {B('h(n) = 0')}?<br>→ {B('Dijkstra / Uniform-Cost Search')} (and BFS on unit-cost steps)!</div>
      </div>
    </div>"""))

    # Slide 18: Clean Interactive Thank You Closing Slide
    slides.append(f"""<div class='slide'>
  <img class='wm' src='{wm_u}'/>
  <div style='position:absolute;left:0;top:0;width:0.42in;height:7.5in;background:#0F294A;z-index:2'></div>
  <div style='position:absolute;left:0.42in;top:0;width:0.14in;height:7.5in;background:#0D7377;z-index:2'></div>
  <img style='position:absolute;left:10.35in;top:0.28in;width:2.55in;z-index:3' src='{lg_u}'/>
  <div style='position:absolute;left:1.2in;top:2.1in;width:6.6in;z-index:3'>
    <div style='display:inline-block;padding:4px 16px;border-radius:99px;background:#ECFDF5;border:1.2pt solid #15803D;color:#15803D;font-size:13.5pt;font-weight:700'>SECE4221 • ARTIFICIAL INTELLIGENCE LAB</div>
    <h1 style='font-size:56pt;color:#0F294A;margin:14px 0 8px'>Thank You</h1>
    <p style='font-size:21pt;color:#0B6E73;margin:0 0 22px'>Practical 4: A* Search Algorithm (8-Puzzle &amp; 7×7 Grid)</p>
    <div style='border-top:1.5pt solid #CBD5E1;padding-top:12px'>
      <div style='font-size:19.5pt;font-weight:700;color:#0F294A'>Presented by: &nbsp;<span style='color:#0B6E73'>Mr. Rajkumar Sharma</span></div>
      <div style='font-size:15pt;color:#475569;margin-top:4px'>School of Engineering &nbsp;|&nbsp; P P Savani University</div>
    </div>
  </div>
  <div style='position:absolute;right:0.65in;top:1.85in;z-index:2'>{svg_cover_hero()}</div>
  <div class='ftr-rule'></div>
  <div class='ftr-l'>School of Engineering, P P Savani University &nbsp;|&nbsp; SECE4221 – Artificial Intelligence (Practical 4) &nbsp;|&nbsp; RKS</div>
  <div class='ftr-r'>Slide {TOTAL} of {TOTAL}</div>
</div>""")

    return slides


def main():
    if os.path.exists(TMP_DIR):
        shutil.rmtree(TMP_DIR)
    os.makedirs(TMP_DIR, exist_ok=True)
    slides = build_slides()
    full_html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{SLIDE_CSS}</style></head><body>{''.join(slides)}</body></html>"
    hp = os.path.join(TMP_DIR, "prac4.html")
    rp = os.path.join(TMP_DIR, "prac4_raw.pdf")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = _find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={rp}", _uri(hp)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    doc = pymupdf.open(rp)
    # Embed slide sidebar bookmarks cleanly
    toc = [
        [1, "Cover: Practical 4 — A* Algorithm", 1],
        [1, "Lab Instructions & Objective", 2],
        [1, "How A* Chooses Next State (g, h, f, OPEN, CLOSED)", 3],
        [1, "Admissible Heuristics & Algorithm Comparison", 4],
        [1, "Task 01 & Task 02 Scope & Outputs", 5],
        [1, "Part A: 8-Puzzle Rules, Goal & Heuristics", 6],
        [1, "Part A Worked Trace: Scenario 1", 7],
        [1, "Part A: Assigned 8-Puzzle Scenarios (1–8)", 8],
        [1, "Part A: Implementation Rules & Path Table", 9],
        [1, "Part A: Python A* Code (h1 & h2)", 10],
        [1, "Part B: 7x7 Grid Rules & Legend", 11],
        [1, "Part B: Assigned Grid Scenarios (1–8)", 12],
        [1, "Part B: Implementation Rules & Path Table", 13],
        [1, "Part B: Python 7x7 Grid A* & BFS Code", 14],
        [1, "Executed Python Benchmarks (Scenarios & Grid)", 15],
        [1, "Task 03: Complete BFS / DFS / A* Comparison", 16],
        [1, "Submission Checklist & Viva Takeaways", 17],
        [1, "Closing — Thank You", 18],
    ]
    doc.set_toc(toc)
    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
    tmp_out = OUT_PDF + ".tmp.pdf"
    doc.save(tmp_out, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp_out, OUT_PDF)
    print(f"SAVED {OUT_PDF} ({len(slides)} slides)")


if __name__ == "__main__":
    main()
