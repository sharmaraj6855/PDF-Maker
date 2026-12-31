"""
BPSC TRE 4.0 — Programming (C, C++, Java, Python) & OOP Study Material Engine.
Target Output Directory: f:/PDF Maker/BPSC TRE 4.0/1.Programming_and_OOP/
Consolidated Deliverables:
  - Prog_OOP_Notes.pdf
  - Prog_OOP_Cheat.pdf

Standards Enforced:
  - Exclusively Cambria typography, centered tables, glowing MIMP/IMP/PYQ badges & MIMP IMP PYQ clusters
  - Clean transparent underlined CH XX • MIMP / IMP / PYQ top-right headers on EVERY page
  - Compact syntax-highlighted C/C++/Java/Python code blocks with exact outputs (code font kept crisp 7.2pt)
  - Rajkumar Sharma footer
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
PROG_DIR = os.path.join(ROOT, "BPSC TRE 4.0", "1.Programming_and_OOP")
TEMP_DIR = os.path.join(ROOT, "temp", "prog_notes_build")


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


def pbadge(level: str) -> str:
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
    if "GATE" in u or "NET" in u or "COMP" in u:
        return f"<span class='pb tag-comp'>[{html.escape(src)}]</span>"
    return f"<span class='pb tag-prac'>[{html.escape(src)}]</span>"


def syn_badge(is_syllabus: bool = True) -> str:
    if is_syllabus:
        return "<span class='pb tag-syl'>[SYLLABUS]</span>"
    return "<span class='pb tag-sup'>[SUPPLEMENTARY]</span>"


_CODE_KW = {
    "auto", "break", "case", "char", "const", "continue", "default", "do", "double", "else",
    "enum", "extern", "float", "for", "goto", "if", "int", "long", "register", "return",
    "short", "signed", "sizeof", "static", "struct", "switch", "typedef", "union", "unsigned",
    "void", "volatile", "while", "class", "public", "private", "protected", "virtual",
    "override", "final", "friend", "inline", "template", "typename", "try", "catch", "throw",
    "throws", "finally", "new", "delete", "this", "super", "extends", "implements", "interface",
    "abstract", "package", "import", "using", "namespace", "std", "def", "lambda", "global",
    "nonlocal", "elif", "except", "raise", "pass", "yield", "with", "as", "from", "True",
    "False", "None", "null", "nullptr", "boolean", "bool", "String", "is", "in", "and", "or", "not",
}
_TOK_RE = re.compile(
    r"(?P<cmt>//[^\n]*|#(?![ \t]*include\b|[ \t]*define\b|[ \t]*ifdef\b|[ \t]*endif\b|[ \t]*undef\b)[^\n]*)"
    r"|(?P<pp>#(?:include|define|ifdef|ifndef|endif|undef)\b[^\n]*)"
    r"|(?P<str>\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
    r"|(?P<num>\b\d+(?:\.\d+)?\b)"
    r"|(?P<id>\b[A-Za-z_][A-Za-z0-9_]*\b)"
)


def codeblk(src: str, out: str = "", lang: str = "") -> str:
    """Syntax-highlighted indented Cambria code block + optional Output bar."""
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
    lang_tag = f"<span class='clng'>{html.escape(lang)}</span>" if lang else ""
    out_h = f"<div class='code-out'><b>Output:</b> {html.escape(out)}</div>" if out else ""
    return f"<div class='code-wrap'>{lang_tag}<pre class='code-blk'>{''.join(parts)}</pre></div>{out_h}"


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


PROG_CSS = """
  @page { size: A4; margin: 12.2mm 10.2mm 12.2mm 10.2mm; }
  * { box-sizing: border-box; }
  body {
    font-family: 'Cambria', Georgia, serif;
    font-size: 8.75pt; line-height: 1.25; color: #1E293B; margin: 0; padding: 0;
  }
  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #0369A1 58%, #0D7377 100%);
    color: #FFFFFF; border-radius: 9px; padding: 7.5px 13px; margin-bottom: 5.0px;
    border-bottom: 3.5px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.3pt; letter-spacing: 0.4px; color: #BAE6FD; font-weight: 700; margin-bottom: 2px;
  }
  .banner h1 { margin: 0; font-size: 14.3pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .banner p { margin: 2px 0 0; font-size: 7.95pt; color: #E0F2FE; }
  .pill {
    background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.40);
    padding: 1.5px 8px; border-radius: 999px; font-size: 6.95pt; color: #FFFFFF; font-weight: 700;
    white-space: nowrap; flex-shrink: 0;
  }

  .pb {
    display: inline-block; padding: 1.1px 6px; border-radius: 99px;
    font-size: 6.4pt; font-weight: 800; letter-spacing: 0.25px; vertical-align: middle;
    white-space: nowrap; flex-shrink: 0;
  }
  .pb-mimp { background: #059669; color: #FFFFFF; box-shadow: 0 0 4px rgba(16,185,129,0.55); }
  .pb-imp  { background: #2563EB; color: #FFFFFF; box-shadow: 0 0 4px rgba(59,130,246,0.55); }
  .pb-pyq  { background: #7C3AED; color: #FFFFFF; box-shadow: 0 0 4px rgba(139,92,246,0.55); }
  .tag-bpsc { background: #7C3AED; color: #FFFFFF; box-shadow: 0 0 3px rgba(139,92,246,0.45); }
  .tag-comp { background: #0369A1; color: #FFFFFF; }
  .tag-prac { background: #F1F5F9; color: #334155; border: 1px solid #CBD5E1; font-weight: 700; }
  .tag-syl  { background: #E0F2FE; color: #075985; border: 1px solid #7DD3FC; font-weight: 700; }
  .tag-sup  { background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; font-weight: 700; }

  .pb3-wrap { display: inline-flex; gap: 3px; justify-content: center; align-items: center; }
  .pb3 { color: #FFFFFF; font-weight: 800; font-size: 5.5pt; padding: 1.0px 4.0px; border-radius: 3px; display: inline-block; letter-spacing: 0.2px; }
  .pb3-m { background: #059669; box-shadow: 0 0 3px rgba(16,185,129,0.55); }
  .pb3-i { background: #2563EB; box-shadow: 0 0 3px rgba(59,130,246,0.55); }
  .pb3-p { background: #7C3AED; box-shadow: 0 0 3px rgba(139,92,246,0.55); }

  .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 5.2px; margin-bottom: 4.0px; }
  .box { border-radius: 7px; padding: 4.2px 7.5px; break-inside: avoid; margin-bottom: 3.8px; }
  .box-navy  { background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0F294A; }
  .box-teal  { background: #F0FDFA; border: 1px solid #99F6E4; border-top: 3px solid #0D7377; }
  .box-amber { background: #FFFBEB; border: 1px solid #FDE68A; border-top: 3px solid #D97706; }
  .box-blue  { background: #EFF6FF; border: 1px solid #BFDBFE; border-top: 3px solid #0369A1; }
  .box-green { background: #F0FDF4; border: 1px solid #BBF7D0; border-top: 3px solid #15803D; }
  .box h3 { margin: 0 0 2px; font-size: 8.65pt; color: #0F294A; border-bottom: 1px solid #CBD5E1; padding-bottom: 1.4px; }

  .sec-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0369A1;
    border-radius: 7px; padding: 4.4px 8.0px; margin-bottom: 4.5px; break-inside: avoid;
  }
  .sec-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    border-bottom: 1.5px solid #E2E8F0; padding-bottom: 1.7px; margin-bottom: 2.3px;
  }
  .sec-hdr h2 { margin: 0; font-size: 9.45pt; color: #0F294A; font-weight: 700; line-height: 1.15; }
  .hdr-badges { display: inline-flex; gap: 4px; align-items: center; flex-shrink: 0; }

  .def-box  { background: #EFF6FF; border-left: 4px solid #1D4ED8; border-radius: 5px; padding: 2.8px 7px; margin: 1.8px 0 2.4px; font-size: 8.05pt; }
  .fml-box  { background: #F5F3FF; border: 1px solid #DDD6FE; border-left: 4px solid #6D28D9; border-radius: 5px; padding: 2.8px 7px; margin: 1.8px 0; font-size: 8.0pt; font-weight: 700; color: #3B0764; }
  .ex-box   { background: #F0FDFA; border: 1px solid #99F6E4; border-left: 4px solid #0D7377; border-radius: 5px; padding: 2.8px 7px; margin: 1.8px 0; font-size: 7.9pt; }
  .tip-box  { background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C; border-radius: 5px; padding: 2.8px 7px; margin: 1.8px 0; font-size: 7.85pt; break-inside: avoid; }

  ul.pts, ol.pts { margin: 1.5px 0 2.0px 14px; padding: 0; }
  ul.pts li, ol.pts li { margin-bottom: 1.0px; }

  table { width: 100%; border-collapse: collapse; margin: 2.3px 0; font-size: 7.35pt; break-inside: avoid; }
  tr { break-inside: avoid; }
  th {
    background: #0F294A; color: #FFFFFF; padding: 2.1px 3.6px;
    text-align: center !important; vertical-align: middle !important;
    border: 1px solid #0F294A; font-weight: 700;
  }
  td {
    padding: 1.9px 3.6px; border: 1px solid #CBD5E1;
    text-align: center !important; vertical-align: middle !important;
  }
  tr:nth-child(even) td { background: #F8FAFC; }

  .expr, code {
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2.3px; border-radius: 3px; font-size: 7.55pt;
  }
  .code-wrap { position: relative; margin: 1.8px 0; }
  .clng {
    position: absolute; top: 2px; right: 5px; font-size: 6.0pt; font-weight: 800;
    color: #0369A1; background: #E0F2FE; padding: 0.5px 4px; border-radius: 3px;
  }
  pre.code-blk {
    font-family: 'Cambria', Georgia, serif !important; font-size: 7.15pt; line-height: 1.18;
    background: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1; border-left: 3.5px solid #0369A1;
    border-radius: 5px; padding: 3.0px 6.5px; margin: 0; white-space: pre-wrap; break-inside: avoid;
  }
  .sk { color: #1D4ED8; font-weight: 700; }
  .sc { color: #64748B; font-style: italic; }
  .ss { color: #047857; }
  .sn { color: #B45309; font-weight: 700; }
  .sp { color: #6D28D9; font-weight: 700; }
  .code-out {
    background: #F0FDF4; border: 1px solid #BBF7D0; border-left: 3.5px solid #15803D;
    color: #14532D; font-size: 7.15pt; padding: 1.5px 6.0px; border-radius: 4px; margin: 1.2px 0 2.0px;
  }

  .svg-box {
    text-align: center; margin: 2.0px 0; padding: 1.5px; background: transparent;
    border-radius: 6px; break-inside: avoid;
  }
  .svg-box svg { max-width: 100%; height: auto; font-family: 'Cambria', Georgia, serif; }

  .mcq-2col { column-count: 2; column-gap: 8.5px; }
  .mcq-card {
    border: 1px solid #CBD5E1; border-left: 3px solid #0F294A; border-radius: 5px;
    padding: 3.0px 5.8px; margin-bottom: 2.8px; break-inside: avoid; background: #FFF;
    font-size: 7.35pt; line-height: 1.18;
  }
  .mcq-ans { color: #15803D; font-weight: 700; font-size: 7.1pt; margin-top: 1px; }
  .num-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 4.0px; margin-bottom: 3.2px; }
  .num-card {
    border: 1px solid #CBD5E1; border-left: 3px solid #6D28D9; border-radius: 5px;
    padding: 3.3px 6.0px; break-inside: avoid; background: #FFF;
    font-size: 7.2pt; line-height: 1.17;
  }
  .grp-bar {
    background: #EFF6FF; border-left: 4px solid #0F294A; color: #0F294A;
    font-weight: 700; font-size: 8.45pt; padding: 2.4px 8px; margin: 3.0px 0; border-radius: 4px;
    break-after: avoid;
  }
  .ans-grid {
    display: grid; grid-template-columns: repeat(5, 1fr); gap: 3.0px;
    margin-top: 4.0px; font-size: 7.0pt; break-inside: avoid;
  }
  .ans-cell {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-radius: 4px; padding: 2.0px 3.5px;
    text-align: center; font-weight: 700; color: #0F294A;
  }
"""


def _stamp_top_right(pg: pymupdf.Page, f_bld: pymupdf.Font, ch_str: str, prio_str: str) -> None:
    """Clean transparent underlined CH XX • MIMP / IMP / PYQ top-right label."""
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


def _render_single_job(job: dict) -> tuple[str, int]:
    body_html = job["body_html"]
    out_pdf = job["out_pdf"]
    module_label = job["module_label"]
    doc_title = job["doc_title"]
    subtitle = job["subtitle"]
    pill = job["pill"]
    ch_tag = job.get("ch_tag", "CH 01")
    ch_prio = job.get("ch_prio", "MIMP")
    hdr_short = job.get("header_short") or f"BPSC TRE 4.0  |  Programming & OOP  |  {doc_title}"

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{PROG_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT COMPUTER SCIENCE)  •  {html.escape(module_label)}</span>
      <span class="pill">{html.escape(pill)}</span>
    </div>
    <h1>{html.escape(doc_title)}</h1>
    <p>{html.escape(subtitle)}</p>
  </div>
  {_fmt_inline_md(body_html)}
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
        reg_p = r"C:\Windows\Fonts\cambria.ttc"
        bld_p = r"C:\Windows\Fonts\cambriab.ttf"
        f_reg = pymupdf.Font(fontfile=reg_p) if os.path.exists(reg_p) else None
        f_bld = pymupdf.Font(fontfile=bld_p) if os.path.exists(bld_p) else None
        for pi, pg in enumerate(doc, 1):
            r = pg.rect
            if f_reg and f_bld:
                if pi > 1:
                    pg.draw_line((32, 26), (r.width - 32, 26), color=(0.82, 0.86, 0.92), width=0.6)
                    tw_h = pymupdf.TextWriter(r)
                    tw_h.append((32, 19.5), hdr_short[:85], font=f_reg, fontsize=7.6)
                    tw_h.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)
                _stamp_top_right(pg, f_bld, ch_tag, ch_prio)
            pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
            if f_reg and f_bld:
                tw_f = pymupdf.TextWriter(r)
                tw_f.append((32, r.height - 14), "BPSC TRE 4.0 Computer Science  |  Programming (C, C++, Java, Python) & OOP  |  Rajkumar Sharma", font=f_reg, fontsize=7.8)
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
        return out_pdf, tot
    finally:
        for p in (hp, rp):
            if os.path.exists(p):
                try:
                    os.remove(p)
                except OSError:
                    pass
        shutil.rmtree(ud, ignore_errors=True)


def render_batch(jobs: list[dict], max_workers: int = 4) -> list[tuple[str, int]]:
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        return list(pool.map(_render_single_job, jobs))
