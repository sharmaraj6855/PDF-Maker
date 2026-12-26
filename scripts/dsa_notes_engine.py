"""
BPSC TRE 4.0 — Comprehensive DSA Notes Engine (Scoped strictly to BPSC TRE 4.0/2.Data_Structures_and_Algorithms/Notes/).
Exclusive Cambria Typography, C/C++ Syntax Highlighter, Inline Cambria SVGs, Priority Badges (IMP/HIGH/MEDIUM/LOW),
PYQ vs Practice Separation, and Clickable PDF Generation.
"""
from __future__ import annotations

import html
import os
import re
import subprocess
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
NOTES_ROOT = os.path.join(ROOT, "BPSC TRE 4.0", "2.Data_Structures_and_Algorithms", "Notes")
TEMP_DIR = os.path.join(ROOT, "temp", "dsa_notes")


def _find_chrome() -> str:
    for p in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ):
        if os.path.exists(p):
            return p
    raise FileNotFoundError("Chrome/Edge not found for headless PDF generation.")


def _uri(path: str) -> str:
    return Path(os.path.abspath(path)).as_uri()


def _pil_cambria(pt: int, bold: bool = False):
    if bold and os.path.exists(r"C:\Windows\Fonts\cambriab.ttf"):
        return ImageFont.truetype(r"C:\Windows\Fonts\cambriab.ttf", pt)
    if os.path.exists(r"C:\Windows\Fonts\cambria.ttc"):
        return ImageFont.truetype(r"C:\Windows\Fonts\cambria.ttc", pt, index=0)
    return ImageFont.load_default()


# ---------------------------------------------------------------------------
# C / C++ Syntax Highlighter (Cambria-Only Dark Navy Panel)
# ---------------------------------------------------------------------------
_CPP_KW = {
    "auto", "break", "case", "catch", "class", "const", "constexpr", "continue",
    "default", "delete", "do", "else", "enum", "explicit", "extern", "false",
    "for", "friend", "goto", "if", "inline", "namespace", "new", "nullptr",
    "operator", "private", "protected", "public", "register", "return", "sizeof",
    "static", "struct", "switch", "template", "this", "throw", "true", "try",
    "typedef", "typename", "union", "using", "virtual", "while", "override", "final",
}
_CPP_TYPES = {
    "void", "bool", "char", "short", "int", "long", "float", "double", "signed",
    "unsigned", "size_t", "FILE", "string", "vector", "list", "stack", "queue",
    "deque", "set", "map", "unordered_map", "pair", "Node", "TreeNode",
}
_TOKEN_RE = re.compile(
    r"(?P<cmt>//[^\n]*|/\*[\s\S]*?\*/)"
    r"|(?P<prep>^\s*#[^\n]*)"
    r"|(?P<str>\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
    r"|(?P<num>\b0[xX][0-9a-fA-F]+\b|\b\d+(?:\.\d+)?[uUlLfF]*\b)"
    r"|(?P<id>\b[A-Za-z_][A-Za-z0-9_]*\b)",
    re.MULTILINE,
)


def highlight_cpp(code: str) -> str:
    """Syntax-highlight C/C++ code cleanly inside a Cambria <pre class='code'> container."""
    out = []
    pos = 0
    for m in _TOKEN_RE.finditer(code.strip("\n")):
        if m.start() > pos:
            out.append(html.escape(code[pos:m.start()]))
        tok = m.group(0)
        esc = html.escape(tok)
        kind = m.lastgroup
        if kind == "cmt":
            out.append(f"<span class='sc'>{esc}</span>")
        elif kind == "prep":
            out.append(f"<span class='sp'>{esc}</span>")
        elif kind == "str":
            out.append(f"<span class='ss'>{esc}</span>")
        elif kind == "num":
            out.append(f"<span class='sn'>{esc}</span>")
        elif kind == "id":
            if tok in _CPP_KW:
                out.append(f"<span class='sk'>{esc}</span>")
            elif tok in _CPP_TYPES:
                out.append(f"<span class='st'>{esc}</span>")
            else:
                out.append(esc)
        pos = m.end()
    if pos < len(code.strip("\n")):
        out.append(html.escape(code.strip("\n")[pos:]))
    return f"<pre class='code'>{''.join(out)}</pre>"


# ---------------------------------------------------------------------------
# Priority Badges & Formatting Helpers
# ---------------------------------------------------------------------------
def pbadge(level: str) -> str:
    lvl = level.upper().strip()
    if lvl == "IMP":
        return "<span class='pb pb-imp'>★ IMP</span>"
    if lvl == "HIGH":
        return "<span class='pb pb-high'>HIGH</span>"
    if lvl == "MEDIUM":
        return "<span class='pb pb-med'>MEDIUM</span>"
    return "<span class='pb pb-low'>LOW</span>"


def _fmt_inline_md(text: str) -> str:
    """Convert inline `code` and **bold** markers safely outside <pre>/<style>/<svg>."""
    parts = re.split(r"(<pre\b[^>]*>.*?</pre>|<style\b[^>]*>.*?</style>|<svg\b[^>]*>.*?</svg>)", text, flags=re.DOTALL | re.I)
    for i in range(0, len(parts), 2):
        seg = parts[i]
        seg = re.sub(r"`([^`\n]+?)`", r"<code>\1</code>", seg)
        seg = re.sub(
            r"(?<![0-9A-Za-z_])\*\*([^\s*\n][^*\n]*?[^\s*\n]|[^\s*\n])\*\*(?![0-9A-Za-z_])",
            r"<strong>\1</strong>",
            seg,
        )
        parts[i] = seg
    return "".join(parts)


# ---------------------------------------------------------------------------
# Exclusive Cambria CSS Design System for DSA Notes Suite
# ---------------------------------------------------------------------------
DSA_CSS = """
  @page { size: A4; margin: 14mm 12mm 14mm 12mm; }
  * { box-sizing: border-box; font-family: 'Cambria', 'Cambria Math', Georgia, serif; }
  body {
    font-family: 'Cambria', 'Cambria Math', Georgia, serif;
    color: #0F172A; font-size: 9.2pt; line-height: 1.43; margin: 0; padding: 0;
  }
  a { color: #1D4ED8; text-decoration: none; font-weight: 700; }
  .banner {
    background: linear-gradient(125deg, #0F172A 0%, #1E3A8A 56%, #0F766E 128%);
    color: #FFFFFF; border-radius: 10px; padding: 12px 16px; margin-bottom: 10px;
    border-bottom: 3.5px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center; gap: 8px;
    font-size: 7.7pt; font-weight: 700; letter-spacing: 0.5px; text-transform: uppercase;
    color: #FDE68A; margin-bottom: 4px;
  }
  .pill {
    background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.3);
    padding: 2px 9px; border-radius: 99px; color: #FFFFFF; white-space: nowrap; flex-shrink: 0;
  }
  .banner h1 { margin: 0 0 3px; font-size: 16.0pt; line-height: 1.18; color: #FFFFFF; }
  .banner p { margin: 0; font-size: 8.9pt; color: #E0F2FE; }

  .pb { font-weight: 800; padding: 1.5px 7px; border-radius: 4px; font-size: 7.3pt; display: inline-block; letter-spacing: 0.3px; }
  .pb-imp { background: #DC2626; color: #FFFFFF; border: 1px solid #991B1B; }
  .pb-high { background: #1D4ED8; color: #FFFFFF; border: 1px solid #1E3A8A; }
  .pb-med { background: #FEF3C7; color: #B45309; border: 1px solid #F59E0B; }
  .pb-low { background: #CCFBF1; color: #0F766E; border: 1px solid #14B8A6; }

  .tag-pyq { background: #1E3A8A; color: #FFFFFF; font-weight: 700; padding: 1px 6px; border-radius: 4px; font-size: 7.2pt; display: inline-block; }
  .tag-prac { background: #0F766E; color: #FFFFFF; font-weight: 700; padding: 1px 6px; border-radius: 4px; font-size: 7.2pt; display: inline-block; }

  .sec-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-top: 3px solid #1E3A8A;
    border-radius: 8px; padding: 8px 11px; margin-bottom: 9px;
  }
  .sec-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 8px;
    border-bottom: 1.5px solid #DBEAFE; padding-bottom: 4px; margin-bottom: 6px;
  }
  .sec-hdr h2 { margin: 0; font-size: 11.4pt; color: #0F172A; }
  .def-box {
    background: #EFF6FF; border-left: 4px solid #1D4ED8; border-radius: 5px;
    padding: 5px 9px; margin: 4px 0 6px; font-size: 8.9pt;
  }
  .tip-box {
    background: #FFFBEB; border: 1px solid #FDE68A; border-left: 4px solid #D97706;
    border-radius: 5px; padding: 5px 9px; margin: 5px 0; font-size: 8.6pt; page-break-inside: avoid;
  }
  .trap-box {
    background: #FFF1F2; border: 1px solid #FECDD3; border-left: 4px solid #E11D48;
    border-radius: 5px; padding: 5px 9px; margin: 5px 0; font-size: 8.6pt; page-break-inside: avoid;
  }
  .ok-box {
    background: #ECFDF5; border: 1px solid #A7F3D0; border-left: 4px solid #059669;
    border-radius: 5px; padding: 5px 9px; margin: 5px 0; font-size: 8.6pt; page-break-inside: avoid;
  }
  .cx-strip {
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin: 5px 0; page-break-inside: avoid;
  }
  .cx-pill {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-radius: 5px; padding: 3px 6px;
    text-align: center; font-size: 8.0pt;
  }
  .cx-pill b { color: #1E3A8A; display: block; font-size: 7.2pt; text-transform: uppercase; }

  .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; align-items: start; }
  ul.pts { margin: 3px 0 4px 16px; padding: 0; }
  ul.pts li { margin-bottom: 2.5px; }
  ol.pts { margin: 3px 0 4px 18px; padding: 0; }
  ol.pts li { margin-bottom: 2.5px; }

  table { width: 100%; border-collapse: collapse; margin: 5px 0; font-size: 8.4pt; page-break-inside: avoid; }
  th { background: #1E3A8A; color: #FFFFFF; padding: 4.5px 6px; text-align: left; border: 1px solid #1E3A8A; font-weight: 700; }
  td { padding: 4px 6px; border: 1px solid #CBD5E1; vertical-align: top; }
  tr:nth-child(even) td { background: #F8FAFC; }

  pre.code {
    background: #0F172A; color: #F1F5F9; border-left: 4px solid #38BDF8; border-radius: 6px;
    padding: 6px 9px; font-family: 'Cambria', 'Cambria Math', Georgia, serif;
    font-size: 8.2pt; line-height: 1.35; margin: 5px 0; white-space: pre-wrap; page-break-inside: avoid;
  }
  .sk { color: #7DD3FC; font-weight: 700; }
  .st { color: #34D399; font-weight: 700; }
  .sp { color: #F472B6; font-weight: 700; }
  .ss { color: #FDE68A; }
  .sn { color: #FCA5A5; }
  .sc { color: #94A3B8; font-style: italic; }

  code {
    font-family: 'Cambria', 'Cambria Math', Georgia, serif;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 3.5px;
    border-radius: 3px; color: #9F1239; font-size: 8.4pt; font-weight: 700;
  }
  .svg-box {
    text-align: center; margin: 5px 0; padding: 4px; background: #F8FAFC;
    border: 1px solid #CBD5E1; border-radius: 6px; page-break-inside: avoid;
  }
  .svg-box svg { max-width: 100%; height: auto; font-family: 'Cambria', Georgia, serif; }
  .io-box {
    background: #F1F5F9; border: 1px solid #CBD5E1; border-left: 3.5px solid #0F766E;
    border-radius: 5px; padding: 4px 8px; font-size: 8.2pt; margin: 4px 0; page-break-inside: avoid;
  }
  .mcq {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 3.5px solid #1E3A8A;
    border-radius: 6px; padding: 5px 8px; margin-bottom: 5px; font-size: 8.3pt; page-break-inside: avoid;
  }
  .mcq-ans { color: #065F46; font-weight: 700; margin-top: 2px; font-size: 8.0pt; }
  .ref-strip {
    margin-top: 8px; padding: 5px 9px; background: #F8FAFC; border: 1px dashed #94A3B8;
    border-radius: 5px; font-size: 7.8pt; color: #334155; page-break-inside: avoid;
  }
"""


def render_dsa_pdf(body_html: str, out_pdf: str, module_label: str, doc_title: str, subtitle: str,
                   pill: str, tmp_tag: str, header_short: str | None = None) -> int:
    """Compile HTML into Cambria A4 PDF inside Notes/ with running header & page-numbered footer."""
    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{DSA_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT CS)  •  {module_label}</span>
      <span class="pill">{pill}</span>
    </div>
    <h1>{doc_title}</h1>
    <p>{subtitle}</p>
  </div>
  {_fmt_inline_md(body_html)}
</body></html>"""

    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)
    html_p = os.path.join(TEMP_DIR, f"_{tmp_tag}.html")
    raw_p = os.path.join(TEMP_DIR, f"_{tmp_tag}_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = _find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={raw_p}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    doc = pymupdf.open(raw_p)
    tot = len(doc)
    reg_p = r"C:\Windows\Fonts\cambria.ttc"
    bld_p = r"C:\Windows\Fonts\cambriab.ttf"
    hdr_txt = header_short or f"BPSC TRE 4.0 DSA Notes  |  {doc_title}"
    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        if os.path.exists(reg_p):
            pg.insert_font(fontname="CambriaReg", fontfile=reg_p)
        if os.path.exists(bld_p):
            pg.insert_font(fontname="CambriaBold", fontfile=bld_p)
        fr = "CambriaReg" if os.path.exists(reg_p) else "helv"
        fb = "CambriaBold" if os.path.exists(bld_p) else "helv"
        if pi > 1:
            pg.draw_line((32, 26), (r.width - 32, 26), color=(0.82, 0.86, 0.92), width=0.6)
            pg.insert_text((32, 20), hdr_txt, fontname=fr, fontsize=7.6, color=(0.35, 0.42, 0.52))
            pg.insert_text((r.width - 115, 20), module_label[:24], fontname=fb, fontsize=7.6, color=(0.12, 0.23, 0.54))
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        pg.insert_text((32, r.height - 14), f"BPSC TRE 4.0 Computer Science  |  {doc_title}", fontname=fr, fontsize=7.8, color=(0.30, 0.36, 0.46))
        pg.insert_text((r.width - 78, r.height - 14), f"Page {pi} of {tot}", fontname=fb, fontsize=7.8, color=(0.06, 0.14, 0.36))
    doc.save(out_pdf)
    doc.close()
    for f in (html_p, raw_p):
        if os.path.exists(f):
            os.remove(f)
    return tot


def make_pyq_priority_chart(out_png: str) -> str:
    """Crisp 2x Cambria chart of BPSC TRE DSA Sub-Topic Priority & Expected Marks."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    items = [
        ("C/C++ OOP, Pointers & Output", 13, "#DC2626", "IMP"),
        ("Trees (Binary, BST, AVL, Heap)", 4, "#DC2626", "IMP"),
        ("Arrays, Stacks, Queues, LLs", 3, "#DC2626", "IMP"),
        ("Sorting, Searching & Hashing", 3, "#1D4ED8", "HIGH"),
        ("Asymptotics, Recurrences & DP", 2, "#1D4ED8", "HIGH"),
        ("Graphs (BFS, DFS, MST, SP)", 2, "#D97706", "MED"),
        ("C Files, Macros, STL & P/NP", 2, "#0F766E", "MED"),
    ]
    W, H = 980 * S, (78 + len(items) * 38) * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_t = _pil_cambria(15 * S, bold=True)
    f_l = _pil_cambria(11 * S, bold=True)
    f_k = _pil_cambria(10 * S, bold=False)

    dr.text((W // 2, 22 * S), "BPSC TRE Combined C/C++ + DSA Sub-Topic Priority (~24 Core Questions)", font=f_t, fill="#0F172A", anchor="mm")
    x0, y0, x1, y1 = 290 * S, 48 * S, W - 70 * S, H - 28 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)
    mx = 15
    for g in range(0, mx + 1, 3):
        gx = x0 + int((g / mx) * (x1 - x0))
        dr.line([(gx, y0), (gx, y1)], fill="#E2E8F0", width=S)
        dr.text((gx, y1 + 12 * S), f"{g} Q", font=f_k, fill="#475569", anchor="mm")
    rh = (y1 - y0) / len(items)
    for i, (nm, val, col, tag) in enumerate(items):
        ry = y0 + i * rh
        if i > 0:
            dr.line([(x0, ry), (x1, ry)], fill="#E2E8F0", width=S)
        dr.text((x0 - 10 * S, ry + rh / 2), nm, font=f_l, fill="#0F172A", anchor="rm")
        bh = int(rh * 0.56)
        by = ry + (rh - bh) / 2
        bw = int((val / mx) * (x1 - x0))
        dr.rectangle([x0, by, x0 + bw, by + bh], fill=col)
        dr.text((x0 + bw + 8 * S, ry + rh / 2), f"~{val} Q [{tag}]", font=f_l, fill=col, anchor="lm")
    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png
