"""
Shared HTML + Chrome + PyMuPDF PDF Engine for BPSC TRE 4.0/NCERT/:
  - Notes PDFs: NCERT_11th.pdf, NCERT_12th.pdf (Cambria, Page-1 Clickable TOC,
    MIMP/IMP/PYQ glowing badges, highlighted key terms, daily-life examples,
    syntax-highlighted Python/SQL code, SVG diagrams, nested bookmarks,
    top-right CH XX • MIMP/IMP stamp, and Rajkumar Sharma footer)
  - MCQ PDFs: NCERT11thMCQ.pdf (250 Qs), NCERT12thMCQ.pdf (260 Qs) matching
    the exact format of BPSC_ALL_PYQs_With_Answers.pdf.
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import sys
import uuid
from pathlib import Path

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
NCERT_DIR = os.path.join(ROOT, "BPSC TRE 4.0", "NCERT")
TEMP_DIR = os.path.join(ROOT, "temp", "ncert_build")
CAMBRIA_REG = r"C:\Windows\Fonts\cambria.ttc"
CAMBRIA_BLD = r"C:\Windows\Fonts\cambriab.ttf"

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_cheat_engine import _find_chrome, _stamp_top_right, _uri


def pb(level: str) -> str:
    u = level.upper().strip()
    if u in ("MIMP", "HIGHEST", "MOST IMPORTANT", "CRITICAL"):
        return "<span class='pb pb-mimp'>MIMP</span>"
    if u == "PYQ":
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


def kw(text: str) -> str:
    """Highlight an important NCERT key term inline cleanly."""
    return f"<span class='kw'>{html.escape(text)}</span>"


_CODE_KW = {
    "False", "None", "True", "and", "as", "assert", "break", "class", "continue",
    "def", "del", "elif", "else", "except", "finally", "for", "from", "global",
    "if", "import", "in", "is", "lambda", "nonlocal", "not", "or", "pass",
    "raise", "return", "try", "while", "with", "yield",
    "int", "float", "double", "char", "void", "bool", "const", "struct", "union",
    "enum", "typedef", "sizeof", "public", "private", "protected", "virtual",
    "friend", "static", "inline", "new", "delete", "this", "switch", "case",
    "default", "do", "goto", "using", "namespace", "std", "cin", "cout", "endl",
    "ifstream", "ofstream", "fstream", "ios",
    "SELECT", "FROM", "WHERE", "INSERT", "INTO", "VALUES", "UPDATE", "SET",
    "DELETE", "CREATE", "TABLE", "DATABASE", "DROP", "ALTER", "ADD", "MODIFY",
    "PRIMARY", "KEY", "FOREIGN", "REFERENCES", "NOT", "NULL", "UNIQUE", "CHECK",
    "DEFAULT", "ORDER", "BY", "ASC", "DESC", "GROUP", "HAVING", "DISTINCT",
    "BETWEEN", "LIKE", "JOIN", "ON", "NATURAL", "UNION", "AND", "OR", "COUNT",
    "SUM", "AVG", "MAX", "MIN", "SHOW", "USE",
}
_TOK_RE = re.compile(
    r"(?P<cmt>//[^\n]*|--[^\n]*|#(?![ \t]*(?:include|define|ifdef|ifndef|endif)\b)[^\n]*)"
    r"|(?P<pp>#(?:include|define|ifdef|ifndef|endif)\b[^\n]*)"
    r"|(?P<str>\"\"\"[\s\S]*?\"\"\"|'''[\s\S]*?'''|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
    r"|(?P<num>\b\d+(?:\.\d+)?\b)"
    r"|(?P<id>\b[A-Za-z_][A-Za-z0-9_]*\b)"
)


def codeblk(src: str, out: str = "", lang: str = "Python") -> str:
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
            parts.append(f"<span class='sn'>{esc}</span>")
        elif k == "str":
            parts.append(f"<span class='ss'>{esc}</span>")
        elif k == "num":
            parts.append(f"<span class='sn'>{esc}</span>")
        elif k == "id" and (tok in _CODE_KW or tok.upper() in _CODE_KW):
            parts.append(f"<span class='sk'>{esc}</span>")
        else:
            parts.append(esc)
        pos = m.end()
    if pos < len(s):
        parts.append(html.escape(s[pos:]))
    lang_tag = f"<span class='clng'>{html.escape(lang)}</span>" if lang else ""
    out_h = f"<div class='code-out'><b>Output:</b> {html.escape(out)}</div>" if out else ""
    return f"<div class='code-wrap'>{lang_tag}<pre class='code-blk'>{''.join(parts)}</pre></div>{out_h}"


def _format_md_inline(txt: str) -> str:
    parts = re.split(r"(<svg[\s\S]*?</svg>|<pre[\s\S]*?</pre>)", txt)
    out = []
    for p in parts:
        if p.startswith("<svg") or p.startswith("<pre"):
            out.append(p)
        else:
            # Replace `code` when not containing HTML tags
            p2 = re.sub(
                r"`([^`\n]{1,300})`",
                lambda m: m.group(0)
                if re.search(r"</?(?:div|span|table|tr|td|th|ul|ol|li|pre|svg|p|b)\b", m.group(1), re.I)
                else f"<code>{html.escape(m.group(1))}</code>",
                p,
            )
            out.append(p2)
    return "".join(out)


COMMON_CSS = """
  @page { size: A4; margin: 12.2mm 10.5mm 12.5mm 10.5mm; }
  * { box-sizing: border-box; }
  body {
    font-family: 'Cambria', 'Nirmala UI', Georgia, serif;
    font-size: 9.0pt; line-height: 1.32; color: #1E293B; margin: 0; padding: 0;
  }
  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #0369A1 56%, #0D7377 100%);
    color: #FFFFFF; border-radius: 9px; padding: 9px 14px; margin-bottom: 6px;
    border-bottom: 3.5px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center; gap: 8px;
    font-size: 7.4pt; letter-spacing: 0.4px; color: #BAE6FD; font-weight: 700; margin-bottom: 3px;
  }
  .banner h1 { margin: 0; font-size: 14.8pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .banner p { margin: 3px 0 0; font-size: 8.1pt; color: #E0F2FE; }
  .pill {
    background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.42);
    padding: 1.5px 9px; border-radius: 999px; font-size: 7.0pt; color: #FFFFFF; font-weight: 700; white-space: nowrap;
  }

  .kpi-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin-bottom: 6px; }
  .kpi {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0369A1;
    border-radius: 6px; padding: 5px 8px; text-align: center;
  }
  .kpi.em { border-top-color: #059669; background: #ECFDF5; }
  .kpi.vi { border-top-color: #7C3AED; background: #F5F3FF; }
  .kpi-lbl { font-size: 7.1pt; font-weight: 700; color: #475569; text-transform: uppercase; }
  .kpi-val { font-size: 11.2pt; font-weight: 700; color: #0F294A; margin-top: 1px; }

  .pb {
    display: inline-block; padding: 1.0px 6px; border-radius: 99px;
    font-size: 6.45pt; font-weight: 800; letter-spacing: 0.25px; vertical-align: middle; white-space: nowrap;
  }
  .pb-mimp { background: #059669; color: #FFFFFF; box-shadow: 0 0 4px rgba(16,185,129,0.55); }
  .pb-imp  { background: #2563EB; color: #FFFFFF; box-shadow: 0 0 4px rgba(59,130,246,0.55); }
  .pb-pyq  { background: #7C3AED; color: #FFFFFF; box-shadow: 0 0 4px rgba(139,92,246,0.55); }
  .pb3-wrap { display: inline-flex; gap: 3px; justify-content: center; align-items: center; }
  .pb3 { color: #FFFFFF; font-weight: 800; font-size: 5.5pt; padding: 1.0px 3.8px; border-radius: 3px; display: inline-block; }
  .pb3-m { background: #059669; }
  .pb3-i { background: #2563EB; }
  .pb3-p { background: #7C3AED; }

  .kw {
    color: #B91C1C; font-weight: 700; background: #FEF2F2;
    padding: 0 2.5px; border-radius: 3px; border-bottom: 1px solid #FECACA;
  }
  code {
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2.5px; border-radius: 3px; font-size: 7.9pt;
  }

  .toc-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0F294A;
    border-radius: 7px; padding: 7px 10px; margin-bottom: 6px;
  }
  .toc-card h2 { margin: 0 0 4px; font-size: 10.5pt; color: #0F294A; }
  table { width: 100%; border-collapse: collapse; margin: 3px 0; font-size: 7.8pt; break-inside: avoid; }
  tr { break-inside: avoid; }
  th {
    background: #0F294A; color: #FFFFFF; padding: 3.0px 5px;
    text-align: center !important; vertical-align: middle !important; border: 1px solid #0F294A; font-weight: 700;
  }
  td {
    padding: 2.5px 5px; border: 1px solid #CBD5E1;
    text-align: center !important; vertical-align: middle !important;
  }
  tr:nth-child(even) td { background: #F8FAFC; }
  a.toc-lnk { color: #1D4ED8; text-decoration: none; font-weight: 700; }

  .note-box {
    background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C;
    border-radius: 6px; padding: 5.5px 9px; margin-top: 5px; font-size: 8.1pt; line-height: 1.3;
  }

  .sec-banner {
    background: linear-gradient(90deg, #0F294A 0%, #0369A1 75%, #0D7377 100%);
    color: #FFFFFF; border-radius: 7px; padding: 5.5px 11px; margin: 6px 0 5.5px;
    display: flex; justify-content: space-between; align-items: center;
    page-break-after: avoid; break-after: avoid;
  }
  .sec-banner h2 { margin: 0; font-size: 11.0pt; color: #FFFFFF; }
  .sec-sub { font-size: 7.4pt; color: #BAE6FD; font-weight: 700; }

  /* Notes Layout Styles */
  .topic-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0369A1;
    border-radius: 6.5px; padding: 5.5px 9px; margin-bottom: 5.5px; break-inside: avoid;
  }
  .topic-card.is-mimp { border-left-color: #059669; }
  .topic-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    border-bottom: 1.3px solid #E2E8F0; padding-bottom: 2px; margin-bottom: 3.5px;
  }
  .topic-hdr h3 { margin: 0; font-size: 9.6pt; color: #0F294A; font-weight: 700; }
  .def-box { background: #EFF6FF; border-left: 3.5px solid #1D4ED8; border-radius: 4.5px; padding: 3.2px 7.5px; margin: 2.5px 0; font-size: 8.3pt; }
  .ex-box  { background: #F0FDFA; border: 1px solid #99F6E4; border-left: 3.5px solid #0D7377; border-radius: 4.5px; padding: 3.2px 7.5px; margin: 2.5px 0; font-size: 8.15pt; }
  .tip-box { background: #FFFBEB; border: 1px solid #FDE68A; border-left: 3.5px solid #D97706; border-radius: 4.5px; padding: 3.0px 7.5px; margin: 2.5px 0; font-size: 8.05pt; }
  .grid2   { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin: 3px 0; }
  ul.pts { margin: 2px 0 3px 16px; padding: 0; }
  ul.pts li { margin-bottom: 1.5px; }

  .code-wrap { position: relative; margin: 2.5px 0; }
  .clng {
    position: absolute; top: 2px; right: 5px; font-size: 6.0pt; font-weight: 800;
    color: #0369A1; background: #E0F2FE; padding: 0.5px 4px; border-radius: 3px;
  }
  pre.code-blk {
    font-family: 'Cambria', Georgia, serif !important; font-size: 7.75pt; line-height: 1.22;
    background: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1; border-left: 3.5px solid #0369A1;
    border-radius: 4px; padding: 3.5px 7px; margin: 2px 0; white-space: pre-wrap; font-weight: 400;
  }
  .sk { color: #1D4ED8; font-weight: 700; }
  .sc { color: #64748B; font-style: italic; }
  .ss { color: #047857; }
  .sn { color: #B45309; font-weight: 700; }
  .code-out {
    background: #F0FDF4; border: 1px solid #BBF7D0; border-left: 3.5px solid #15803D;
    color: #14532D; font-size: 7.45pt; padding: 2px 6.5px; border-radius: 4px; margin: 1.5px 0 2.5px;
  }
  .svg-wrap { text-align: center; margin: 3px 0; }
  .svg-wrap svg { max-width: 100%; height: auto; font-family: 'Cambria', Georgia, serif; }

  /* MCQ Layout Styles (exact match to BPSC_ALL_PYQs_With_Answers.pdf) */
  .tag-exam  { background: #0F294A; color: #FFFFFF; padding: 1.0px 6.5px; border-radius: 4px; font-size: 6.8pt; font-weight: 700; }
  .tag-topic { background: #E0F2FE; color: #0369A1; border: 1px solid #BAE6FD; padding: 0.8px 6px; border-radius: 4px; font-size: 6.8pt; font-weight: 700; }
  .tag-diff  { background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; padding: 0.8px 6px; border-radius: 4px; font-size: 6.7pt; font-weight: 700; }

  .q-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0369A1;
    border-radius: 6.5px; padding: 5.5px 9px; margin-bottom: 5.0px; break-inside: avoid;
  }
  .q-card.is-mimp { border-left-color: #059669; }
  .q-meta {
    display: flex; flex-wrap: wrap; gap: 4px; align-items: center;
    border-bottom: 1px solid #E2E8F0; padding-bottom: 2.8px; margin-bottom: 3.2px;
  }
  .q-stem { font-size: 9.05pt; font-weight: 700; color: #0F172A; margin-bottom: 3.2px; }
  .opts-row {
    display: flex; flex-wrap: wrap; gap: 4px 10px; font-size: 8.3pt; color: #1E293B; margin-bottom: 3.2px;
  }
  .opt-item { padding: 1px 4px; border-radius: 3.5px; }
  .opt-ok { background: #ECFDF5; border: 1px solid #6EE7B7; color: #065F46; font-weight: 700; }
  .ans-bar {
    background: #F0FDF4; border-left: 3.5px solid #059669; border-radius: 4px;
    padding: 3.0px 7px; font-size: 8.15pt; color: #1E293B;
  }
  .ans-lbl { color: #047857; font-weight: 700; }
"""


def _render_to_ncert_pdf(
    out_filename: str,
    full_html: str,
    chapters_meta: list[tuple[int, str, str]],
    header_label: str,
    footer_label: str,
    toc_root_title: str,
    skip_inline: bool = False,
    out_dir: str | None = None,
) -> tuple[str, int, int]:
    """Render HTML via headless Chrome, build nested bookmarks, stamp CH XX + Rajkumar Sharma."""
    target_dir = out_dir or NCERT_DIR
    os.makedirs(target_dir, exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)
    uid = uuid.uuid4().hex[:8]
    html_p = os.path.join(TEMP_DIR, f"_{uid}.html")
    raw_p = os.path.join(TEMP_DIR, f"_{uid}_raw.pdf")
    ud = os.path.join(TEMP_DIR, f"_prof_{uid}")
    os.makedirs(ud, exist_ok=True)
    out_pdf = os.path.join(target_dir, out_filename)

    rendered_html = full_html if skip_inline else _format_md_inline(full_html)
    Path(html_p).write_text(rendered_html, encoding="utf-8")
    chrome = _find_chrome()
    try:
        subprocess.run(
            [
                chrome,
                "--headless",
                "--disable-gpu",
                "--no-sandbox",
                "--no-pdf-header-footer",
                f"--user-data-dir={ud}",
                f"--print-to-pdf={raw_p}",
                _uri(html_p),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        doc = pymupdf.open(raw_p)
        tot = len(doc)
        f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
        f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)

        # Map chapter anchors from Page-1 clickable links first, fallback to text search
        anchor_pages: dict[int, int] = {}
        for lnk in doc[0].get_links():
            if "page" in lnk and "rect" in lnk:
                txt = doc[0].get_textbox(lnk["rect"]).strip()
                for cid, cname, _ in chapters_meta:
                    if txt and (txt in cname or cname.startswith(txt[:14])):
                        anchor_pages[cid] = lnk["page"] + 1
                        break

        sec_starts: list[tuple[int, int, str, str]] = []
        for cid, cname, cprio in chapters_meta:
            pg = anchor_pages.get(cid)
            if pg is None:
                needle = f"CH {cid:02d}."
                for pi, page in enumerate(doc, 1):
                    if needle in page.get_text("text"):
                        pg = pi
                        break
            sec_starts.append((pg or 2, cid, cname, cprio))

        toc = [[1, toc_root_title, 1]]
        for pg, cid, cname, _ in sec_starts:
            toc.append([2, f"CH {cid:02d}. {cname}", pg])

        for pi, pg in enumerate(doc, 1):
            r = pg.rect
            ch_id, ch_prio = 0, "MIMP"
            for spg, cid, _, cprio in sec_starts:
                if spg <= pi:
                    ch_id, ch_prio = cid, cprio
            ch_label = f"CH {ch_id:02d}" if ch_id > 0 else "TOC"

            sh = pg.new_shape()
            sh.draw_line((28, 22), (r.width - 28, 22))
            sh.finish(color=(0.82, 0.86, 0.92), width=0.6)
            sh.commit(overlay=True)

            tw = pymupdf.TextWriter(r)
            tw.append((28, 17), header_label, font=f_reg, fontsize=7.6)
            tw.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)

            _stamp_top_right(pg, f_bld, ch_label, ch_prio)

            sh2 = pg.new_shape()
            sh2.draw_line((28, r.height - 24), (r.width - 28, r.height - 24))
            sh2.finish(color=(0.78, 0.83, 0.90), width=0.7)
            sh2.commit(overlay=True)

            tw_f = pymupdf.TextWriter(r)
            tw_f.append((28, r.height - 13), footer_label, font=f_reg, fontsize=7.7)
            tw_f.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)

            tw_p = pymupdf.TextWriter(r)
            pstr = f"Page {pi} of {tot}"
            pw = f_bld.text_length(pstr, fontsize=7.7)
            tw_p.append((r.width - 28 - pw, r.height - 13), pstr, font=f_bld, fontsize=7.7)
            tw_p.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)

        doc.set_toc(toc)
        tmp_out = out_pdf + f".{uid}.tmp.pdf"
        doc.save(tmp_out, garbage=4, deflate=True)
        doc.close()
        os.replace(tmp_out, out_pdf)
        return out_pdf, tot, len(toc)
    finally:
        for p in (html_p, raw_p):
            if os.path.exists(p):
                try:
                    os.remove(p)
                except OSError:
                    pass
        shutil.rmtree(ud, ignore_errors=True)


def render_notes_pdf(spec: dict) -> tuple[str, int, int]:
    """Build NCERT_11th.pdf or NCERT_12th.pdf from chapter-and-topic spec."""
    chapters = spec["chapters"]
    toc_rows = []
    chapters_meta = []
    total_topics = 0
    for ch in chapters:
        cid = ch["cid"]
        aid = f"ch_{cid}"
        prio = ch["priority"]
        topics = ch["topics"]
        total_topics += len(topics)
        chapters_meta.append((cid, ch["title"], prio))
        badge_cell = pcluster() if prio == "MIMP" else f"{pb('IMP')} {pb('PYQ')}"
        toc_rows.append(
            f"<tr><td><b>{cid}</b></td>"
            f"<td><a class='toc-lnk' href='#{aid}'>{html.escape(ch['title'])}</a></td>"
            f"<td>{html.escape(ch['summary_topics'])}</td>"
            f"<td><b>{len(topics)}</b></td>"
            f"<td>{html.escape(ch['ncert_code'])}</td>"
            f"<td>{badge_cell}</td></tr>"
        )
    series = spec.get("book_series", "NCERT")
    toc_rows.append(
        f"<tr style='background:#EFF6FF;font-weight:700'><td colspan='3'><b>TOTAL {html.escape(spec['class_label'])} {html.escape(series)} SYLLABUS COVERAGE</b></td>"
        f"<td><b>{total_topics} Topics</b></td><td><b>{len(chapters)} Chs</b></td><td>{pcluster()}</td></tr>"
    )

    cover_html = f"""
    <div class="banner">
      <div class="banner-top">
        <span>{html.escape(spec['banner_top_left'])}</span>
        <span class="pill">{html.escape(spec['banner_pill'])}</span>
      </div>
      <h1>{html.escape(spec['title'])}</h1>
      <p>{html.escape(spec['subtitle'])}</p>
    </div>

    <div class="kpi-row">
      <div class="kpi"><div class="kpi-lbl">Textbook Base</div><div class="kpi-val">{html.escape(spec['kpi1'])}</div></div>
      <div class="kpi em"><div class="kpi-lbl">Core Concepts</div><div class="kpi-val">{total_topics} Topic Cards</div></div>
      <div class="kpi vi"><div class="kpi-lbl">Priority Marking</div><div class="kpi-val">MIMP &amp; IMP Badges</div></div>
      <div class="kpi"><div class="kpi-lbl">Exam Relevance</div><div class="kpi-val">{html.escape(spec['kpi4'])}</div></div>
    </div>

    <div class="toc-card">
      <h2>Chapter-Wise {html.escape(series)} Notes Index &amp; Clickable Quick Navigation</h2>
      <table>
        <tr><th>#</th><th>Chapter Title (Clickable TOC)</th><th>Key {html.escape(series)} Concepts Covered</th><th>Topics</th><th>Code</th><th>Priority</th></tr>
        {''.join(toc_rows)}
      </table>
      <div class="note-box">
        <b>How to Use These Notes ({html.escape(spec['class_label'])} — BSEB / {html.escape(series)} Aligned):</b>
        Important concepts are labeled {pb('IMP')} and the highest-yield BPSC TRE &amp; BSEB exam concepts are labeled {pb('MIMP')}.
        Key {html.escape(series)} terms are highlighted in crimson, accompanied by simple daily-life examples, clean code/SQL snippets, and vector diagrams for crystal-clear revision.
      </div>
    </div>
    """

    sec_blocks = []
    for ch in chapters:
        cid = ch["cid"]
        aid = f"ch_{cid}"
        prio = ch["priority"]
        badge = pb(prio)
        sec_head = (
            f"<div class='sec-banner' id='{aid}' style='page-break-before:always;break-before:page'>"
            f"<div><h2>CH {cid:02d}. {html.escape(ch['title'])}</h2>"
            f"<div class='sec-sub'>{html.escape(ch['ncert_code'])} &bull; {html.escape(ch['subtitle'])}</div></div>"
            f"<div>{badge}</div></div>"
        )
        t_cards = []
        for t in ch["topics"]:
            t_prio = t.get("priority", prio)
            cls = " is-mimp" if t_prio == "MIMP" else ""
            svg_h = f"<div class='svg-wrap'>{t['svg']}</div>" if t.get("svg") else ""
            t_cards.append(
                f"<div class='topic-card{cls}'>"
                f"<div class='topic-hdr'><h3>{html.escape(t['name'])}</h3>"
                f"<div>{pb(t_prio)}</div></div>"
                f"{t['body_html']}{svg_h}</div>"
            )
        sec_blocks.append(sec_head + "".join(t_cards))

    full_html = (
        f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{COMMON_CSS}</style></head><body>"
        + cover_html
        + "".join(sec_blocks)
        + "</body></html>"
    )
    return _render_to_ncert_pdf(
        spec["pdf_filename"],
        full_html,
        chapters_meta,
        spec["header_label"],
        spec["footer_label"],
        spec["toc_root_title"],
        out_dir=spec.get("out_dir"),
    )


def _mcq_inline(txt: str) -> str:
    """Escape plain MCQ text once and convert backtick spans cleanly into <code> pills."""
    parts = re.split(r"(`[^`\n]{1,300}`)", txt)
    out = []
    for p in parts:
        if len(p) >= 2 and p.startswith("`") and p.endswith("`"):
            out.append(f"<code>{html.escape(p[1:-1])}</code>")
        else:
            out.append(html.escape(p))
    return "".join(out)


def _format_q_stem(idx: int, q_text: str) -> str:
    lines = q_text.strip().splitlines()
    code_markers = ("def ", "for ", "while ", "if ", "import ", "print(", "try:", "except", "SELECT ", "CREATE ", "INSERT ", "UPDATE ", "DELETE ", "ALTER ", "class ", "stack.", "queue.", "arr =", "L =", "d =", "s =", "t =", "with open", "#include", "cout", "cin", "int ", "void ", "struct ", "switch(")
    if len(lines) >= 2 and any(m in q_text for m in code_markers):
        lead, code_lines = [], []
        in_code = False
        for ln in lines:
            if not in_code and any(m in ln for m in code_markers):
                in_code = True
            if in_code:
                code_lines.append(ln)
            else:
                lead.append(ln)
        tail = []
        if code_lines and any(code_lines[-1].strip().endswith(x) for x in ("?", ":", "output:", "be:")) and not code_lines[-1].strip().startswith(("if ", "for ", "while ", "def ", "else", "try", "except")):
            tail.append(code_lines.pop())
        out = f"<span><b>{idx}.</b> {_mcq_inline(' '.join(lead))}</span>" if lead else f"<span><b>{idx}.</b></span>"
        if code_lines:
            out += f"<pre class='code-blk'>{html.escape(chr(10).join(code_lines))}</pre>"
        if tail:
            out += f"<div style='margin-top:2px'>{_mcq_inline(' '.join(tail))}</div>"
        return out
    return f"<span><b>{idx}.</b> {_mcq_inline(' '.join(ln.strip() for ln in lines))}</span>"


def render_mcq_pdf(spec: dict) -> tuple[str, int, int]:
    """Build NCERT11thMCQ.pdf or NCERT12thMCQ.pdf matching BPSC_ALL_PYQs_With_Answers.pdf."""
    chapters = spec["chapters"]
    questions = spec["questions"]
    assert 200 <= len(questions) <= 280, f"MCQ count {len(questions)} must be in 200..280"

    seen_stems = set()
    for q in questions:
        st = q["q"].strip().lower()
        assert st not in seen_stems, f"Duplicate stem found: {q['q'][:70]}"
        seen_stems.add(st)
        assert len(q["opts"]) == 4, f"Expected 4 options for: {q['q'][:60]}"
        assert 0 <= q["ans"] < 4

    by_ch: dict[int, list[dict]] = {c["cid"]: [] for c in chapters}
    for q in questions:
        by_ch[q["cid"]].append(q)

    toc_rows = []
    chapters_meta = []
    for ch in chapters:
        cid = ch["cid"]
        aid = f"ch_{cid}"
        prio = ch["priority"]
        sub = by_ch[cid]
        mimp_n = sum(1 for x in sub if x["prio"] == "MIMP")
        imp_n = sum(1 for x in sub if x["prio"] == "IMP")
        chapters_meta.append((cid, ch["title"], prio))
        badge_cell = pcluster() if prio == "MIMP" else f"{pb('IMP')} {pb('PYQ')}"
        toc_rows.append(
            f"<tr><td><b>{cid}</b></td>"
            f"<td><a class='toc-lnk' href='#{aid}'>{html.escape(ch['title'])}</a></td>"
            f"<td>{html.escape(ch['topics_short'])}</td>"
            f"<td><b>{len(sub)}</b></td>"
            f"<td>MIMP:{mimp_n} / IMP:{imp_n}</td>"
            f"<td>{badge_cell}</td></tr>"
        )
    series = spec.get("book_series", "NCERT")
    toc_rows.append(
        f"<tr style='background:#EFF6FF;font-weight:700'><td colspan='3'><b>TOTAL VERIFIED {html.escape(series)} {html.escape(spec['class_short'])} PRACTICE MCQs</b></td>"
        f"<td><b>{len(questions)}</b></td><td><b>All {len(chapters)} Chs</b></td><td>{pcluster()}</td></tr>"
    )

    cover_html = f"""
    <div class="banner">
      <div class="banner-top">
        <span>{html.escape(spec['banner_top_left'])}</span>
        <span class="pill">{html.escape(spec['banner_pill'])}</span>
      </div>
      <h1>{html.escape(spec['title'])}</h1>
      <p>{html.escape(spec['subtitle'])}</p>
    </div>

    <div class="kpi-row">
      <div class="kpi"><div class="kpi-lbl">Total MCQs</div><div class="kpi-val">{len(questions)} Questions</div></div>
      <div class="kpi em"><div class="kpi-lbl">{html.escape(series)} Alignment</div><div class="kpi-val">{len(chapters)} Full Chapters</div></div>
      <div class="kpi vi"><div class="kpi-lbl">Organization</div><div class="kpi-val">Chapter &amp; Topic-Wise</div></div>
      <div class="kpi"><div class="kpi-lbl">Answer Standard</div><div class="kpi-val">Key + Short Reason</div></div>
    </div>

    <div class="toc-card">
      <h2>Chapter-Wise MCQ Distribution &amp; Clickable Quick Navigation (Click Chapter to Jump)</h2>
      <table>
        <tr><th>#</th><th>Chapter Name (Clickable TOC)</th><th>Topics Covered</th><th>MCQs</th><th>Split</th><th>Priority</th></tr>
        {''.join(toc_rows)}
      </table>
      <div class="note-box">
        <b>Format &amp; Exam Practice Guide:</b> Designed directly in the layout of <b>BPSC_ALL_PYQs_With_Answers.pdf</b>.
        Each card presents the {html.escape(series)} concept question and four options first, followed immediately by the verified answer and concise explanation.
        <b>MIMP</b> marks must-know BPSC TRE &amp; BSEB board concepts; <b>IMP</b> marks high-utility conceptual and code-trace questions.
      </div>
    </div>
    """

    letters = ["A", "B", "C", "D"]
    sec_blocks = []
    for ch in chapters:
        cid = ch["cid"]
        aid = f"ch_{cid}"
        prio = ch["priority"]
        sub = by_ch[cid]
        pb_style = "page-break-before:always;break-before:page"
        sec_head = (
            f"<div class='sec-banner' id='{aid}' style='{pb_style}'>"
            f"<div><h2>CH {cid:02d}. {html.escape(ch['title'])}</h2>"
            f"<div class='sec-sub'>{len(sub)} Topic-Wise Solved MCQs &bull; {html.escape(ch['ncert_code'])}</div></div>"
            f"<div>{pb(prio)}</div></div>"
        )
        cards = []
        for idx, q in enumerate(sub, 1):
            is_m = q["prio"] == "MIMP"
            cls_card = " is-mimp" if is_m else ""
            p_b = pb(q["prio"])
            ch_tag = f"<span class='tag-exam'>{html.escape(series)} {html.escape(spec['class_short'])} &bull; CH {cid:02d} &bull; Q{idx}</span>"
            t_tag = f"<span class='tag-topic'>{html.escape(q['topic'])}</span>"
            d_tag = f"<span class='tag-diff'>{html.escape(q.get('diff', 'Moderate'))}</span>"
            q_body = _format_q_stem(idx, q["q"])
            svg_h = f"<div class='svg-wrap'>{q['svg']}</div>" if q.get("svg") else ""
            opts_html = []
            for oi, opt_txt in enumerate(q["opts"]):
                lt = letters[oi]
                cls_o = "opt-item opt-ok" if oi == q["ans"] else "opt-item"
                opts_html.append(f"<span class='{cls_o}'><b>({lt})</b> {_mcq_inline(opt_txt)}</span>")
            ans_lt = letters[q["ans"]]
            ans_txt = _mcq_inline(q["opts"][q["ans"]])
            exp_txt = _mcq_inline(q["exp"])
            cards.append(
                f"<div class='q-card{cls_card}'>"
                f"<div class='q-meta'>{p_b} {ch_tag} {t_tag} {d_tag}</div>"
                f"<div class='q-stem'>{q_body}</div>"
                f"{svg_h}"
                f"<div class='opts-row'>{''.join(opts_html)}</div>"
                f"<div class='ans-bar'><span class='ans-lbl'>Ans: ({ans_lt}) {ans_txt}</span> &mdash; {exp_txt}</div>"
                f"</div>"
            )
        sec_blocks.append(sec_head + "".join(cards))

    full_html = (
        f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{COMMON_CSS}</style></head><body>"
        + cover_html
        + "".join(sec_blocks)
        + "</body></html>"
    )
    return _render_to_ncert_pdf(
        spec["pdf_filename"],
        full_html,
        chapters_meta,
        spec["header_label"],
        spec["footer_label"],
        spec["toc_root_title"],
        skip_inline=True,
        out_dir=spec.get("out_dir"),
    )
