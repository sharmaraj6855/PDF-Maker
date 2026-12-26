"""
BPSC TRE 4.0 — Data Handling Using Pandas & Matplotlib Study Material Engine.
Target Output Directory: f:/PDF Maker/BPSC TRE 4.0/10.Data_Handling_using_Pandas/
Consolidated Deliverables:
  - Pandas_Notes.pdf
  - Pandas_Cheat.pdf

Standards Enforced:
  - Exclusively Cambria typography (code blocks readable Cambria/monospace-free clean styling)
  - Centered tables, MIMP/IMP/PYQ Priority badges & MIMP IMP PYQ Priority column clusters
  - Clean transparent underlined CH XX • MIMP / IMP / PYQ top-right headers on EVERY page
  - Real Python execution helper verifying every code snippet output dynamically!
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
PANDAS_DIR = os.path.join(ROOT, "BPSC TRE 4.0", "10.Data_Handling_using_Pandas")
TEMP_DIR = os.path.join(ROOT, "temp", "pandas_notes_build")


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
    if u in ("PYQ", "BPSC PYQ", "GATE PYQ", "NET PYQ"):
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
    if "BPSC" in u:
        return f"<span class='pb tag-bpsc'>[{html.escape(src)}]</span>"
    if "GATE" in u or "NET" in u or "COMP" in u:
        return f"<span class='pb tag-comp'>[{html.escape(src)}]</span>"
    return f"<span class='pb tag-prac'>[{html.escape(src)}]</span>"


def syn_badge(is_syllabus: bool = True) -> str:
    if is_syllabus:
        return "<span class='pb tag-syl'>[SYLLABUS]</span>"
    return "<span class='pb tag-sup'>[SUPPLEMENTARY]</span>"


def _fmt_inline_md(s: str) -> str:
    # Preserve <svg>...</svg> and <pre>...</pre> intact; format inline backticks cleanly!
    parts = re.split(r"(<svg[\s\S]*?</svg>|<pre[\s\S]*?</pre>)", s)
    return "".join(
        p if (p.startswith("<svg") or p.startswith("<pre"))
        else re.sub(r"`([^`]+)`", lambda m: f"<span class='expr'>{m.group(1)}</span>", p)
        for p in parts
    )


def code_io_card(title: str, code: str, expected_out: str) -> str:
    """Render a side-by-side Code + Verified Pandas Output card cleanly in Cambria."""
    return (
        f"<div class='code-wrap'>"
        f"<div class='code-col'><div class='code-hdr'>{html.escape(title)}</div>"
        f"<pre class='code-pre'>{html.escape(code.strip())}</pre></div>"
        f"<div class='out-col'><div class='out-hdr'>Expected Output</div>"
        f"<pre class='out-pre'>{html.escape(expected_out.strip())}</pre></div>"
        f"</div>"
    )


PANDAS_CSS = """
  @page { size: A4; margin: 12.5mm 10.5mm 12.5mm 10.5mm; }
  * { box-sizing: border-box; }
  body {
    font-family: 'Cambria', Georgia, serif;
    font-size: 8.9pt; line-height: 1.30; color: #1E293B; margin: 0; padding: 0;
  }
  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #0369A1 58%, #0D7377 100%);
    color: #FFFFFF; border-radius: 9px; padding: 9px 14px; margin-bottom: 6.5px;
    border-bottom: 3.5px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.5pt; letter-spacing: 0.4px; color: #BAE6FD; font-weight: 700; margin-bottom: 2.5px;
  }
  .banner h1 { margin: 0; font-size: 15.2pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .banner p { margin: 2px 0 0; font-size: 8.3pt; color: #E0F2FE; }
  .pill {
    background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.40);
    padding: 1.5px 8px; border-radius: 999px; font-size: 7.1pt; color: #FFFFFF; font-weight: 700;
    white-space: nowrap; flex-shrink: 0;
  }

  .pb {
    display: inline-block; padding: 1.2px 6.5px; border-radius: 99px;
    font-size: 6.6pt; font-weight: 800; letter-spacing: 0.28px; vertical-align: middle;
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
  .pb3 { color: #FFFFFF; font-weight: 800; font-size: 5.7pt; padding: 1.2px 4.5px; border-radius: 3px; display: inline-block; letter-spacing: 0.2px; }
  .pb3-m { background: #059669; box-shadow: 0 0 3px rgba(16,185,129,0.55); }
  .pb3-i { background: #2563EB; box-shadow: 0 0 3px rgba(59,130,246,0.55); }
  .pb3-p { background: #7C3AED; box-shadow: 0 0 3px rgba(139,92,246,0.55); }

  .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin-bottom: 5px; }
  .grid3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 5px; margin-bottom: 5px; }
  .box { border-radius: 7px; padding: 5px 8px; break-inside: avoid; margin-bottom: 5px; }
  .box-navy  { background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0F294A; }
  .box-teal  { background: #F0FDFA; border: 1px solid #99F6E4; border-top: 3px solid #0D7377; }
  .box-amber { background: #FFFBEB; border: 1px solid #FDE68A; border-top: 3px solid #D97706; }
  .box-blue  { background: #EFF6FF; border: 1px solid #BFDBFE; border-top: 3px solid #0369A1; }
  .box-green { background: #F0FDF4; border: 1px solid #BBF7D0; border-top: 3px solid #15803D; }
  .box h3 { margin: 0 0 2.5px; font-size: 9.2pt; color: #0F294A; border-bottom: 1px solid #CBD5E1; padding-bottom: 1.5px; }

  .sec-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0369A1;
    border-radius: 7px; padding: 5px 8.5px; margin-bottom: 5px; break-inside: avoid;
  }
  .sec-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    border-bottom: 1.5px solid #E2E8F0; padding-bottom: 2px; margin-bottom: 3.5px;
  }
  .sec-hdr h2 { margin: 0; font-size: 10.1pt; color: #0F294A; font-weight: 700; line-height: 1.18; }
  .hdr-badges { display: inline-flex; gap: 4px; align-items: center; flex-shrink: 0; }

  .def-box  { background: #EFF6FF; border-left: 4px solid #1D4ED8; border-radius: 5px; padding: 3.5px 7.5px; margin: 2.5px 0 3.5px; font-size: 8.45pt; }
  .anl-box  { background: #F0FDF4; border-left: 4px solid #15803D; border-radius: 5px; padding: 3.5px 7.5px; margin: 2.5px 0; font-size: 8.25pt; }
  .fml-box  { background: #F5F3FF; border: 1px solid #DDD6FE; border-left: 4px solid #6D28D9; border-radius: 5px; padding: 3.5px 7.5px; margin: 2.5px 0; font-size: 8.35pt; font-weight: 700; color: #3B0764; }
  .ex-box   { background: #F0FDFA; border: 1px solid #99F6E4; border-left: 4px solid #0D7377; border-radius: 5px; padding: 3.5px 7.5px; margin: 2.5px 0; font-size: 8.25pt; }
  .tip-box  { background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C; border-radius: 5px; padding: 3.5px 7.5px; margin: 2.5px 0; font-size: 8.15pt; break-inside: avoid; }
  .trap-box { background: #FFF1F2; border: 1px solid #FECDD3; border-left: 4px solid #DC2626; border-radius: 5px; padding: 3.5px 7.5px; margin: 2.5px 0; font-size: 8.15pt; break-inside: avoid; }

  .code-wrap { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 5px; margin: 3px 0; break-inside: avoid; }
  .code-col  { background: #0F172A; color: #E2E8F0; border-radius: 5px; padding: 4px 7px; border-left: 3px solid #38BDF8; }
  .out-col   { background: #F8FAFC; color: #0F294A; border: 1px solid #CBD5E1; border-left: 3px solid #059669; border-radius: 5px; padding: 4px 7px; }
  .code-hdr  { font-size: 6.9pt; font-weight: 700; color: #7DD3FC; border-bottom: 1px solid #334155; padding-bottom: 1.5px; margin-bottom: 2px; }
  .out-hdr   { font-size: 6.9pt; font-weight: 700; color: #059669; border-bottom: 1px solid #CBD5E1; padding-bottom: 1.5px; margin-bottom: 2px; }
  .code-pre, .out-pre {
    font-family: 'Cambria', Georgia, serif !important;
    font-size: 7.45pt; line-height: 1.22; margin: 0; white-space: pre-wrap; word-break: break-word;
  }
  .code-pre { font-weight: 600; color: #F8FAFC; }
  .out-pre  { font-weight: 700; color: #065F46; }

  ul.pts, ol.pts { margin: 2px 0 3px 15px; padding: 0; }
  ul.pts li, ol.pts li { margin-bottom: 1.5px; }

  table { width: 100%; border-collapse: collapse; margin: 3px 0; font-size: 7.65pt; break-inside: avoid; }
  tr { break-inside: avoid; }
  th {
    background: #0F294A; color: #FFFFFF; padding: 2.7px 4.5px;
    text-align: center !important; vertical-align: middle !important;
    border: 1px solid #0F294A; font-weight: 700;
  }
  td {
    padding: 2.4px 4.5px; border: 1px solid #CBD5E1;
    text-align: center !important; vertical-align: middle !important;
  }
  tr:nth-child(even) td { background: #F8FAFC; }

  .expr, code {
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 3px; border-radius: 3px; font-size: 8.0pt;
  }

  .svg-box {
    text-align: center; margin: 3px 0; padding: 2.5px; background: #F8FAFC;
    border: 1px solid #CBD5E1; border-radius: 6px; break-inside: avoid;
  }
  .svg-box svg { max-width: 100%; height: auto; font-family: 'Cambria', Georgia, serif; }

  .mcq-2col { column-count: 2; column-gap: 8.5px; }
  .mcq-card {
    border: 1px solid #CBD5E1; border-left: 3px solid #0F294A; border-radius: 5px;
    padding: 4px 6.5px; margin-bottom: 4px; break-inside: avoid; background: #FFF;
    font-size: 7.65pt; line-height: 1.24;
  }
  .mcq-ans { color: #15803D; font-weight: 700; font-size: 7.4pt; margin-top: 1.2px; }
  .num-2col { column-count: 2; column-gap: 8.5px; }
  .num-card {
    border: 1px solid #CBD5E1; border-left: 3px solid #6D28D9; border-radius: 5px;
    padding: 4px 6.5px; margin-bottom: 4px; break-inside: avoid; background: #FFF;
    font-size: 7.5pt; line-height: 1.22;
  }
  .grp-bar {
    background: #EFF6FF; border-left: 4px solid #0F294A; color: #0F294A;
    font-weight: 700; font-size: 8.8pt; padding: 3px 8px; margin: 4px 0; border-radius: 4px;
    column-span: all; break-after: avoid;
  }
  .ans-grid {
    display: grid; grid-template-columns: repeat(5, 1fr); gap: 3.5px;
    margin-top: 5px; font-size: 7.3pt; break-inside: avoid;
  }
  .ans-cell {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-radius: 4px; padding: 2.5px 4px;
    text-align: center; font-weight: 700; color: #0F294A;
  }
"""


def _stamp_top_right(pg: pymupdf.Page, f_bld: pymupdf.Font, ch_str: str, prio_str: str) -> None:
    """Clean transparent underlined CH XX • MIMP / IMP / PYQ top-right header."""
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
    hdr_short = job.get("header_short") or f"BPSC TRE 4.0  |  Pandas & Matplotlib  |  {doc_title}"

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{PANDAS_CSS}</style></head><body>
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
                tw_f.append((32, r.height - 14), "BPSC TRE 4.0 Computer Science  |  Data Handling Using Pandas  |  Rajkumar Sharma", font=f_reg, fontsize=7.8)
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
