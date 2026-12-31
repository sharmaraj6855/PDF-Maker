"""
Unified 5-8 Page Comprehensive Revision Cheat Book Engine for BPSC TRE 4.0.
Strictly scoped to `f:/PDF Maker/BPSC TRE 4.0/` subject cheat sheets ONLY.

Standards Enforced:
  - Target length: 5 to 8 full crisp A4 pages per subject cheat book (zero 2-page over-compression!)
  - Simple words, clear sentences, short definitions (.def-box), formulas (.fml-box),
    real-life examples (.ex-box), crisp SVGs (.svg-box), syntax-highlighted snippets,
    centered tables, and glowing MIMP (#059669) / IMP (#2563EB) / PYQ (#7C3AED) badges
  - Clickable Page-1 Chapter Quick-Jump bar (LINK_GOTO) + nested PDF Bookmarks (set_toc)
  - Exclusively Cambria typography + transparent top-right CH XX • MIMP/IMP/PYQ + Rajkumar Sharma footer
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BPSC_ROOT = os.path.join(ROOT, "BPSC TRE 4.0")
TEMP_DIR = os.path.join(ROOT, "temp", "bpsc_cheats_build")
CAMBRIA_REG = r"C:\Windows\Fonts\cambria.ttc"
CAMBRIA_BLD = r"C:\Windows\Fonts\cambriab.ttf"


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


def _uri(path: str) -> str:
    return Path(os.path.abspath(path)).as_uri()


def pb(level: str) -> str:
    u = level.upper().strip()
    if u in ("MIMP", "IMPORTANT", "VERY IMPORTANT", "HIGHEST", "CRITICAL", "MOST IMPORTANT"):
        return "<span class='pb pb-mimp'>MIMP</span>"
    if u in ("PYQ", "BPSC PYQ", "GATE PYQ", "NET PYQ", "STET PYQ"):
        return "<span class='pb pb-pyq'>PYQ</span>"
    return "<span class='pb pb-imp'>IMP</span>"


def pcluster() -> str:
    return (
        "<div class='pb3-wrap'>"
        "<span class='pb3 pb3-m'>MIMP</span>"
        "<span class='pb3 pb3-i'>IMP</span>"
        "<span class='pb3 pb3-p'>PYQ</span>"
        "</div>"
    )


def srcbadge(src: str) -> str:
    u = src.upper().strip()
    if "BPSC" in u or "STET" in u:
        return f"<span class='pb tag-bpsc'>[{html.escape(src)}]</span>"
    if "GATE" in u or "NET" in u or "RBI" in u or "NPCI" in u or "COMP" in u:
        return f"<span class='pb tag-comp'>[{html.escape(src)}]</span>"
    return f"<span class='pb tag-prac'>[{html.escape(src)}]</span>"


_CODE_KW = {
    "SELECT", "FROM", "WHERE", "GROUP", "BY", "HAVING", "ORDER", "JOIN", "INNER", "LEFT",
    "RIGHT", "FULL", "OUTER", "ON", "AS", "INSERT", "INTO", "VALUES", "UPDATE", "SET",
    "DELETE", "CREATE", "TABLE", "ALTER", "DROP", "VIEW", "INDEX", "UNION", "ALL", "EXISTS",
    "OVER", "PARTITION", "RANK", "DENSE_RANK", "ROW_NUMBER", "WITH", "COMMIT", "ROLLBACK",
    "auto", "break", "case", "char", "const", "continue", "default", "do", "double", "else",
    "enum", "extern", "float", "for", "goto", "if", "int", "long", "register", "return",
    "short", "signed", "sizeof", "static", "struct", "switch", "typedef", "union", "void",
    "while", "class", "public", "private", "protected", "virtual", "override", "friend",
    "inline", "template", "typename", "try", "catch", "throw", "throws", "finally", "new",
    "delete", "extends", "implements", "interface", "abstract", "import", "using", "namespace",
    "def", "lambda", "global", "nonlocal", "elif", "except", "raise", "with", "as", "from",
    "True", "False", "None", "null", "NULL", "is", "in", "and", "or", "not",
}
_TOK_RE = re.compile(
    r"(?P<cmt>//[^\n]*|--[^\n]*|#(?![ \t]*include\b|[ \t]*define\b|[ \t]*ifdef\b|[ \t]*endif\b)[^\n]*)"
    r"|(?P<pp>#(?:include|define|ifdef|ifndef|endif|undef)\b[^\n]*)"
    r"|(?P<str>\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
    r"|(?P<num>\b\d+(?:\.\d+)?\b)"
    r"|(?P<id>\b[A-Za-z_][A-Za-z0-9_]*\b)"
)


def codeblk(src: str, out: str = "", lang: str = "") -> str:
    s = src.strip("\n")
    parts, pos = [], 0
    for m in _TOK_RE.finditer(s):
        if m.start() > pos:
            parts.append(html.escape(s[pos:m.start()]))
        tok = m.group(0)
        esc = html.escape(tok)
        k = m.lastgroup
        if k == "cmt":
            parts.append(f"<span class='sc'>{esc}</span>")
        elif k == "pp":
            parts.append(f"<span class='sp'>{esc}</span>")
        elif k == "str":
            parts.append(f"<span class='ss'>{esc}</span>")
        elif k == "num":
            parts.append(f"<span class='sn'>{esc}</span>")
        elif k == "id" and tok in _CODE_KW:
            parts.append(f"<span class='sk'>{esc}</span>")
        else:
            parts.append(esc)
        pos = m.end()
    if pos < len(s):
        parts.append(html.escape(s[pos:]))
    lng = f"<span class='clng'>{html.escape(lang)}</span>" if lang else ""
    out_h = f"<div class='code-out'><b>Out:</b> {html.escape(out)}</div>" if out else ""
    return f"<div class='code-wrap'>{lng}<pre class='code-blk'>{''.join(parts)}</pre></div>{out_h}"


def _fmt_inline_md(s: str) -> str:
    parts = re.split(r"(<svg[\s\S]*?</svg>|<pre[\s\S]*?</pre>)", s)

    def _repl(m: re.Match) -> str:
        inner = m.group(1)
        if re.search(r"</?(?:div|span|table|tr|td|th|ul|ol|li|pre|svg|p|b|style)\b", inner, re.I):
            return m.group(0)
        if "<" in inner or ">" in inner:
            inner = inner.replace("<", "&lt;").replace(">", "&gt;")
        return f"<span class='expr'>{inner}</span>"

    return "".join(
        p if (p.startswith("<svg") or p.startswith("<pre"))
        else re.sub(r"`([^`\n]{1,450})`", _repl, p)
        for p in parts
    )


def card(title: str, prio: str, body: str, sub: str = "", anchor_id: str = "") -> str:
    aid = f" id='{html.escape(anchor_id)}'" if anchor_id else ""
    sub_h = f"<span class='subtag'>{html.escape(sub)}</span>" if sub else ""
    return (
        f"<div class='ch-card'{aid}>"
        f"<div class='ch-hdr'><div><h2>{title}</h2>{sub_h}</div>"
        f"<div class='hdr-badges'>{pb(prio)}</div></div>"
        f"{body}</div>"
    )


def mcq_block(items: list[tuple[str, str, str, str, str]]) -> str:
    """Compact 2-column Top Exam MCQs: (prio, src, stem, opts_line, ok_expl)."""
    cards = []
    for idx, (prio, src, stem, opts_line, ok_expl) in enumerate(items, 1):
        cards.append(
            f"<div class='mcq-card'>"
            f"<div><strong>Q{idx}.</strong> {pb(prio)} {srcbadge(src)} {stem}</div>"
            f"<div style='color:#1E293B;margin-top:1px'>{opts_line}</div>"
            f"<div class='mcq-ans'>[OK] {ok_expl}</div></div>"
        )
    return f"<div class='mcq-2col'>{''.join(cards)}</div>"


CHEAT_CSS = """
  @page { size: A4; margin: 11.8mm 10.2mm 12.2mm 10.2mm; }
  * { box-sizing: border-box; }
  body {
    font-family: 'Cambria', Georgia, serif;
    font-size: 9.45pt; line-height: 1.36; color: #1E293B; margin: 0; padding: 0;
  }
  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #0369A1 58%, #0D7377 100%);
    color: #FFFFFF; border-radius: 9px; padding: 7.5px 13px; margin-bottom: 5px;
    border-bottom: 3.5px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.2pt; letter-spacing: 0.4px; color: #BAE6FD; font-weight: 700; margin-bottom: 2px;
  }
  .banner h1 { margin: 0; font-size: 14.0pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .banner p { margin: 2px 0 0; font-size: 7.8pt; color: #E0F2FE; }
  .pill {
    background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.40);
    padding: 1.4px 8px; border-radius: 999px; font-size: 6.9pt; color: #FFFFFF; font-weight: 700;
    white-space: nowrap; flex-shrink: 0;
  }

  .nav-bar {
    background: #EFF6FF; border: 1px solid #BFDBFE; border-left: 4px solid #0F294A;
    border-radius: 6px; padding: 4px 8px; margin-bottom: 5.5px;
    display: flex; flex-wrap: wrap; gap: 4px 7px; align-items: center; font-size: 7.3pt;
  }
  .nav-bar b { color: #0F294A; }
  .nav-bar a {
    color: #1D4ED8; text-decoration: none; font-weight: 700; background: #FFFFFF;
    border: 1px solid #CBD5E1; border-radius: 4px; padding: 1px 5.5px;
  }

  .pb {
    display: inline-block; padding: 1.0px 5.5px; border-radius: 99px;
    font-size: 6.35pt; font-weight: 800; letter-spacing: 0.25px; vertical-align: middle;
    white-space: nowrap; flex-shrink: 0;
  }
  .pb-mimp { background: #059669; color: #FFFFFF; box-shadow: 0 0 4px rgba(16,185,129,0.55); }
  .pb-imp  { background: #2563EB; color: #FFFFFF; box-shadow: 0 0 4px rgba(59,130,246,0.55); }
  .pb-pyq  { background: #7C3AED; color: #FFFFFF; box-shadow: 0 0 4px rgba(139,92,246,0.55); }
  .tag-bpsc { background: #7C3AED; color: #FFFFFF; }
  .tag-comp { background: #0369A1; color: #FFFFFF; }
  .tag-prac { background: #F1F5F9; color: #334155; border: 1px solid #CBD5E1; font-weight: 700; }

  .pb3-wrap { display: inline-flex; gap: 3px; justify-content: center; align-items: center; }
  .pb3 { color: #FFFFFF; font-weight: 800; font-size: 5.45pt; padding: 1.0px 3.8px; border-radius: 3px; display: inline-block; }
  .pb3-m { background: #059669; }
  .pb3-i { background: #2563EB; }
  .pb3-p { background: #7C3AED; }

  .ch-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0369A1;
    border-radius: 7px; padding: 7.5px 11.0px; margin-bottom: 8.2px; break-inside: avoid;
  }
  .ch-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    border-bottom: 1.4px solid #E2E8F0; padding-bottom: 2.8px; margin-bottom: 4.5px;
  }
  .ch-hdr h2 { margin: 0; font-size: 10.6pt; color: #0F294A; font-weight: 700; line-height: 1.15; }
  .subtag { display: block; font-size: 7.65pt; color: #0D7377; font-weight: 700; margin-top: 1.2px; }
  .hdr-badges { display: inline-flex; gap: 4px; align-items: center; flex-shrink: 0; }

  .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 5.0px; margin: 2.5px 0; }
  .box { border-radius: 6px; padding: 4.0px 7.0px; break-inside: avoid; }
  .box-navy  { background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 2.8px solid #0F294A; }
  .box-teal  { background: #F0FDFA; border: 1px solid #99F6E4; border-top: 2.8px solid #0D7377; }
  .box-amber { background: #FFFBEB; border: 1px solid #FDE68A; border-top: 2.8px solid #D97706; }
  .box-blue  { background: #EFF6FF; border: 1px solid #BFDBFE; border-top: 2.8px solid #0369A1; }
  .box h3 { margin: 0 0 1.8px; font-size: 8.3pt; color: #0F294A; border-bottom: 1px solid #CBD5E1; padding-bottom: 1.2px; }

  .def-box  { background: #EFF6FF; border-left: 4px solid #1D4ED8; border-radius: 5px; padding: 4.2px 8.5px; margin: 3.2px 0; font-size: 8.75pt; }
  .fml-box  { background: #F5F3FF; border: 1px solid #DDD6FE; border-left: 4px solid #6D28D9; border-radius: 5px; padding: 4.2px 8.5px; margin: 3.2px 0; font-size: 8.65pt; font-weight: 700; color: #3B0764; }
  .ex-box   { background: #F0FDFA; border: 1px solid #99F6E4; border-left: 4px solid #0D7377; border-radius: 5px; padding: 4.2px 8.5px; margin: 3.2px 0; font-size: 8.65pt; }
  .tip-box  { background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C; border-radius: 5px; padding: 4.2px 8.5px; margin: 3.2px 0; font-size: 8.6pt; }

  ul.pts, ol.pts { margin: 2.5px 0 2.8px 15px; padding: 0; }
  ul.pts li, ol.pts li { margin-bottom: 2.0px; }

  table { width: 100%; border-collapse: collapse; margin: 3.8px 0; font-size: 8.15pt; break-inside: avoid; }
  tr { break-inside: avoid; }
  th {
    background: #0F294A; color: #FFFFFF; padding: 3.0px 4.5px;
    text-align: center !important; vertical-align: middle !important;
    border: 1px solid #0F294A; font-weight: 700;
  }
  td {
    padding: 2.8px 4.5px; border: 1px solid #CBD5E1;
    text-align: center !important; vertical-align: middle !important;
  }
  tr:nth-child(even) td { background: #F8FAFC; }

  .expr, code {
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2.2px; border-radius: 3px; font-size: 7.45pt;
  }
  .code-wrap { position: relative; margin: 1.8px 0; }
  .clng {
    position: absolute; top: 2px; right: 5px; font-size: 5.9pt; font-weight: 800;
    color: #0369A1; background: #E0F2FE; padding: 0.4px 4px; border-radius: 3px;
  }
  pre.code-blk {
    font-family: 'Cambria', Georgia, serif !important; font-size: 7.1pt; line-height: 1.16;
    background: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1; border-left: 3.5px solid #0369A1;
    border-radius: 5px; padding: 2.8px 6.0px; margin: 0; white-space: pre-wrap; break-inside: avoid;
  }
  .sk { color: #1D4ED8; font-weight: 700; }
  .sc { color: #64748B; font-style: italic; }
  .ss { color: #047857; }
  .sn { color: #B45309; font-weight: 700; }
  .sp { color: #6D28D9; font-weight: 700; }
  .code-out {
    background: #F0FDF4; border: 1px solid #BBF7D0; border-left: 3.5px solid #15803D;
    color: #14532D; font-size: 7.1pt; padding: 1.4px 5.8px; border-radius: 4px; margin: 1.0px 0 1.8px;
  }

  .svg-box {
    text-align: center; margin: 2.2px 0; padding: 1px; background: transparent; break-inside: avoid;
  }
  .svg-box svg { max-width: 98%; max-height: 175px; width: auto; height: auto; font-family: 'Cambria', Georgia, serif; }

  .mcq-2col { column-count: 2; column-gap: 8.5px; }
  .mcq-card {
    border: 1px solid #CBD5E1; border-left: 3px solid #0F294A; border-radius: 5px;
    padding: 4.0px 6.5px; margin-bottom: 4.0px; break-inside: avoid; background: #FFF;
    font-size: 7.85pt; line-height: 1.24;
  }
  .mcq-ans { color: #15803D; font-weight: 700; font-size: 7.55pt; margin-top: 1.5px; }
  .pb-break { page-break-before: always; break-before: page; }
"""


def _stamp_top_right(pg: pymupdf.Page, f_bld: pymupdf.Font, ch_str: str, prio_str: str) -> None:
    sh_c = pg.new_shape()
    sh_c.draw_rect(pymupdf.Rect(425.0, 2.0, 578.0, 25.0))
    sh_c.finish(fill=(1.0, 1.0, 1.0), color=None)
    sh_c.commit(overlay=True)

    fs = 8.4
    dot_str = " • "
    w_ch = f_bld.text_length(ch_str, fontsize=fs)
    w_dot = f_bld.text_length(dot_str, fontsize=fs)
    w_pr = f_bld.text_length(prio_str, fontsize=fs)
    x1 = 562.0
    x0 = x1 - (w_ch + w_dot + w_pr)
    cy = 18.8

    t1 = pymupdf.TextWriter(pg.rect); t1.append((x0, cy), ch_str, font=f_bld, fontsize=fs)
    t1.write_text(pg, color=(15/255, 41/255, 74/255), overlay=True)
    t2 = pymupdf.TextWriter(pg.rect); t2.append((x0 + w_ch, cy), dot_str, font=f_bld, fontsize=fs)
    t2.write_text(pg, color=(13/255, 148/255, 136/255), overlay=True)
    if prio_str == "MIMP":
        pcol = (5/255, 150/255, 105/255)
    elif prio_str == "PYQ":
        pcol = (124/255, 58/255, 237/255)
    else:
        pcol = (37/255, 99/255, 235/255)
    t3 = pymupdf.TextWriter(pg.rect); t3.append((x0 + w_ch + w_dot, cy), prio_str, font=f_bld, fontsize=fs)
    t3.write_text(pg, color=pcol, overlay=True)

    spx = x0 + w_ch + w_dot * 0.5
    pg.draw_line((x0, 21.8), (spx - 0.5, 21.8), color=(3/255, 105/255, 161/255), width=0.8)
    pg.draw_line((spx + 0.5, 21.8), (x1, 21.8), color=pcol, width=0.8)


def render_cheat_book(spec: dict) -> dict:
    """
    Render a multi-page (5-8 pages) BPSC TRE 4.0 Cheat Book:
    spec keys:
      out_pdf, subject, priority_label, title, subtitle,
      sections: list of (bookmark_title, nav_short, prio, html_cards_str)
    """
    out_pdf = spec["out_pdf"]
    subj = spec["subject"]
    prio_lbl = spec["priority_label"]
    title = spec["title"]
    subtitle = spec["subtitle"]
    sections = spec["sections"]  # (bm_title, nav_short, prio, html_str)

    nav_links_html = " ".join(
        f"<a href='#sec{idx}'>{html.escape(s[1])}</a>"
        for idx, s in enumerate(sections, 1)
    )
    body_blocks = []
    for idx, (bm_title, _, _, shtml) in enumerate(sections, 1):
        body_blocks.append(f"<div id='sec{idx}'>{shtml}</div>")

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CHEAT_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT COMPUTER SCIENCE)  •  COMPREHENSIVE REVISION CHEAT BOOK</span>
      <span class="pill">{html.escape(prio_lbl)}</span>
    </div>
    <h1>{html.escape(title)}</h1>
    <p>{html.escape(subtitle)}</p>
  </div>
  <div class="nav-bar">
    <b>Quick Jump:</b> {nav_links_html}
  </div>
  {_fmt_inline_md("".join(body_blocks))}
</body></html>"""

    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)
    uid = uuid.uuid4().hex[:10]
    hp = os.path.join(TEMP_DIR, f"_{uid}.html")
    rp = os.path.join(TEMP_DIR, f"_{uid}_raw.pdf")
    ud = os.path.join(TEMP_DIR, f"_prof_{uid}")
    os.makedirs(ud, exist_ok=True)
    with open(hp, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = _find_chrome()
    try:
        subprocess.run(
            [
                chrome, "--headless", "--disable-gpu", "--no-sandbox",
                "--no-pdf-header-footer", f"--user-data-dir={ud}",
                f"--print-to-pdf={rp}", _uri(hp),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        doc = pymupdf.open(rp)
        tot = len(doc)
        f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
        f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
        hdr = f"BPSC TRE 4.0  |  {subj} — Quick Revision Cheat Book"

        # Find landing page + exact Y coordinate for each section anchor
        sec_pages = []
        named_dests = doc.resolve_names()
        for idx, (bm_title, nav_short, ch_prio, _) in enumerate(sections, 1):
            key = f"sec{idx}"
            pg1 = min(tot, idx)
            if key in named_dests:
                pg1 = int(named_dests[key].get("page", 0)) + 1
            sec_pages.append((bm_title, ch_prio, pg1))

        # Build bookmarks (cover + each section)
        toc = [[1, f"{subj} — Quick Revision Cheat Book", 1]]
        for bm_title, _, pg1 in sec_pages:
            toc.append([2, bm_title, pg1])
        doc.set_toc(toc)

        # Stamp header + transparent top-right badge + Rajkumar Sharma footer
        for pi, pg in enumerate(doc, 1):
            r = pg.rect
            if pi > 1:
                pg.draw_line((32, 26), (r.width - 32, 26), color=(0.82, 0.86, 0.92), width=0.6)
                tw_h = pymupdf.TextWriter(r)
                hfs = 7.2 if len(hdr) > 78 else 7.6
                tw_h.append((32, 19.5), hdr[:115], font=f_reg, fontsize=hfs)
                tw_h.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)
            # Determine section priority for this page
            p_prio = "MIMP"
            for _, spr, spg in sec_pages:
                if spg == pi:
                    p_prio = spr
                    break
            _stamp_top_right(pg, f_bld, f"CH {pi:02d}", p_prio)
            pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
            tw_f = pymupdf.TextWriter(r)
            tw_f.append((32, r.height - 14), f"BPSC TRE 4.0 Computer Science  |  {subj} — Revision Cheat Book  |  Rajkumar Sharma", font=f_reg, fontsize=7.8)
            tw_f.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)
            p_str = f"Page {pi} of {tot}"
            pw = f_bld.text_length(p_str, fontsize=7.8)
            tw_p = pymupdf.TextWriter(r)
            tw_p.append((r.width - 32 - pw, r.height - 14), p_str, font=f_bld, fontsize=7.8)
            tw_p.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)

        tmp_out = out_pdf + f".{uid}.tmp.pdf"
        doc.save(tmp_out, garbage=4, deflate=True)
        doc.close()
        os.replace(tmp_out, out_pdf)

        dchk = pymupdf.open(out_pdf)
        ch_counts = [len(pg.get_text().strip()) for pg in dchk]
        sparse = [(i + 1, c) for i, c in enumerate(ch_counts) if c < 950]
        bt = sum(chr(96) in pg.get_text() for pg in dchk)
        sz = round(os.path.getsize(out_pdf) / (1024 * 1024), 2)
        res = {"file": os.path.basename(out_pdf), "pages": len(dchk), "minC": min(ch_counts), "toc": len(dchk.get_toc()), "sizeMB": sz, "sparse": sparse, "bt": bt}
        dchk.close()
        return res
    finally:
        for p in (hp, rp):
            if os.path.exists(p):
                try:
                    os.remove(p)
                except OSError:
                    pass
        shutil.rmtree(ud, ignore_errors=True)


def render_cheat_batch(specs: list[dict], max_workers: int = 3) -> list[dict]:
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        return list(pool.map(render_cheat_book, specs))
