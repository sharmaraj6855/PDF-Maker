"""
BPSC TRE 4.0 — Complete SQL Study Material Engine.
Target Folder (strict flat layout, ZERO subfolders inside):
  f:/PDF Maker/BPSC TRE 4.0/6.SQL/SQLNotes and Cheat/
Typography:
  - Cambria exclusively for notes, headings, tables, SVGs, headers & footers
  - Consolas exclusively for SQL code blocks (<pre.sql>, <code>, monospace snippets)
Features:
  - Thread-safe 4-worker Chrome headless A4 PDF renderer + PyMuPDF subset_fonts()
  - Live SQLite 3.49.1 query verifier
  - Pure-stdlib OOXML (.docx) generator with Cambria body/headings + Consolas SQL code blocks
"""
from __future__ import annotations

import html
import os
import re
import shutil
import sqlite3
import subprocess
import uuid
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SQL_DIR = os.path.join(ROOT, "BPSC TRE 4.0", "6.SQL")
OUT_DIR = os.path.join(SQL_DIR, "SQLNotes and Cheat")
TEMP_DIR = os.path.join(ROOT, "temp", "sql_notes_build")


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
    if u in ("IMP", "VERY IMPORTANT", "HIGHEST"):
        return f"<span class='pb pb-imp'>{html.escape(u)}</span>"
    if u in ("HIGH", "BPSC FOCUS", "EXAM TRICK"):
        return f"<span class='pb pb-high'>{html.escape(u)}</span>"
    if u in ("MEDIUM", "MED", "FORMULA", "NUMERICAL", "PYQ"):
        return f"<span class='pb pb-med'>{html.escape(u)}</span>"
    if u in ("COMMON MISTAKE", "TRAP"):
        return f"<span class='pb pb-trap'>{html.escape(u)}</span>"
    return f"<span class='pb pb-low'>{html.escape(u)}</span>"


def srcbadge(kind: str) -> str:
    u = kind.upper()
    if "BPSC" in u:
        return f"<span class='tag-bpsc'>[{html.escape(kind)}]</span>"
    if "GATE" in u or "NET" in u or "COMP" in u:
        return f"<span class='tag-comp'>[{html.escape(kind)}]</span>"
    return "<span class='tag-prac'>[PRACTICE]</span>"


def _fmt_inline_md(text: str) -> str:
    parts = re.split(
        r"(<pre\b[^>]*>.*?</pre>|<style\b[^>]*>.*?</style>|<svg\b[^>]*>.*?</svg>)",
        text,
        flags=re.DOTALL | re.I,
    )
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


SQL_CSS = """
  @page { size: A4; margin: 13mm 11mm 13mm 11mm; }
  * { box-sizing: border-box; font-family: 'Cambria', Georgia, serif; }
  body {
    margin: 0; font-family: 'Cambria', Georgia, serif;
    font-size: 9.8pt; line-height: 1.24; color: #1E293B; background: #FFFFFF;
  }
  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #1E3A8A 58%, #0369A1 100%);
    color: #FFFFFF; padding: 10px 14px; border-radius: 8px;
    border-bottom: 3.5px solid #F59E0B; margin-bottom: 8px;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.8pt; letter-spacing: 0.4px; opacity: 0.96; margin-bottom: 3px;
  }
  .pill {
    background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.34);
    padding: 1.5px 7px; border-radius: 10px; font-weight: 700; font-size: 7.4pt;
  }
  .banner h1 { margin: 0 0 2px; font-size: 16pt; font-weight: 700; line-height: 1.15; }
  .banner p { margin: 0; font-size: 8.8pt; color: #E2E8F0; }

  .pb { display: inline-block; padding: 1px 6px; border-radius: 4px; font-size: 7.0pt; font-weight: 700; letter-spacing: 0.3px; vertical-align: middle; }
  .pb-imp  { background: #FEF08A; color: #991B1B; border: 1px solid #DC2626; }
  .pb-high { background: #FFEDD5; color: #9A3412; border: 1px solid #EA580C; }
  .pb-med  { background: #DBEAFE; color: #1E40AF; border: 1px solid #2563EB; }
  .pb-trap { background: #FEE2E2; color: #991B1B; border: 1px solid #B91C1C; }
  .pb-low  { background: #F1F5F9; color: #475569; border: 1px solid #94A3B8; }

  .tag-bpsc { background: #991B1B; color: #FFFFFF; padding: 1px 5px; border-radius: 3px; font-size: 6.8pt; font-weight: 700; }
  .tag-comp { background: #1E3A8A; color: #FFFFFF; padding: 1px 5px; border-radius: 3px; font-size: 6.8pt; font-weight: 700; }
  .tag-prac { background: #0B6E73; color: #FFFFFF; padding: 1px 5px; border-radius: 3px; font-size: 6.8pt; font-weight: 700; }

  .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 7px; }
  .box { border-radius: 7px; padding: 6px 9px; margin-bottom: 6px; break-inside: avoid; }
  .box-navy  { background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0F294A; }
  .box-green { background: #F0FDF4; border: 1px solid #BBF7D0; border-top: 3px solid #15803D; }
  .box-amber { background: #FFFBEB; border: 1px solid #FDE68A; border-top: 3px solid #B45309; }
  .box-red   { background: #FEF2F2; border: 1px solid #FECACA; border-top: 3px solid #B91C1C; }
  .box h3 { margin: 0 0 3px; font-size: 9.8pt; color: #0F294A; border-bottom: 1px solid #CBD5E1; padding-bottom: 2px; }

  .sec-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0369A1;
    border-radius: 7px; padding: 7px 10px; margin-bottom: 7px; break-inside: avoid;
  }
  .sec-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    border-bottom: 1.5px solid #E2E8F0; padding-bottom: 3px; margin-bottom: 5px;
  }
  .sec-hdr h2 { margin: 0; font-size: 11.4pt; color: #0F294A; font-weight: 700; }

  .def-box { background: #EFF6FF; border-left: 4px solid #1D4ED8; border-radius: 5px; padding: 5px 9px; margin: 4px 0 6px; font-size: 9.2pt; }
  .ex-box  { background: #F0FDFA; border: 1px solid #99F6E4; border-left: 4px solid #0D7377; border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 8.9pt; }
  .tip-box { background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C; border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 8.8pt; break-inside: avoid; }
  .trap-box{ background: #FFF1F2; border: 1px solid #FECDD3; border-left: 4px solid #DC2626; border-radius: 5px; padding: 5px 9px; margin: 4px 0; font-size: 8.8pt; break-inside: avoid; }

  ul.pts, ol.pts { margin: 3px 0 4px 16px; padding: 0; }
  ul.pts li, ol.pts li { margin-bottom: 2.5px; }

  table { width: 100%; border-collapse: collapse; margin: 4.5px 0; font-size: 8.4pt; break-inside: avoid; }
  tr { break-inside: avoid; }
  th { background: #0F294A; color: #FFFFFF; padding: 4px 6px; text-align: left; border: 1px solid #0F294A; font-weight: 700; }
  td { padding: 3.6px 6px; border: 1px solid #CBD5E1; vertical-align: top; }
  tr:nth-child(even) td { background: #F8FAFC; }

  /* STRICTLY CONSOLAS FOR ALL SQL CODE BLOCKS & INLINE CODE */
  pre, pre.sql {
    background: #0F172A; color: #F1F5F9; border-left: 4px solid #38BDF8; border-radius: 6px;
    padding: 6px 9px; font-family: 'Consolas', monospace !important;
    font-size: 8.0pt; line-height: 1.32; margin: 4px 0; white-space: pre-wrap; break-inside: avoid;
  }
  code {
    font-family: 'Consolas', monospace !important;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 3.5px;
    border-radius: 3px; color: #9F1239; font-size: 8.2pt; font-weight: 700;
  }
  .svg-box {
    text-align: center; margin: 5px 0; padding: 4px; background: #F8FAFC;
    border: 1px solid #CBD5E1; border-radius: 6px; break-inside: avoid;
  }
  .svg-box svg { max-width: 100%; height: auto; font-family: 'Cambria', Georgia, serif; }
  .mcq-2col { column-count: 2; column-gap: 9px; }
  .mcq-card {
    border: 1px solid #CBD5E1; border-left: 3px solid #0F294A; border-radius: 5px;
    padding: 4px 6.5px; margin-bottom: 4.5px; break-inside: avoid; background: #FFF;
    font-size: 7.6pt; line-height: 1.22;
  }
  .mcq-ans { color: #15803D; font-weight: 700; font-size: 7.35pt; margin-top: 1.5px; }
  .ref-strip {
    margin-top: 7px; padding: 5px 9px; background: #F8FAFC; border: 1px dashed #94A3B8;
    border-radius: 5px; font-size: 7.8pt; color: #334155; break-inside: avoid;
  }
"""


def _render_single_job(job: dict) -> tuple[str, int]:
    body_html = job["body_html"]
    out_pdf = job["out_pdf"]
    module_label = job["module_label"]
    doc_title = job["doc_title"]
    subtitle = job["subtitle"]
    pill = job["pill"]
    hdr_short = job.get("header_short") or f"BPSC TRE 4.0  |  SQL  |  {doc_title}"

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{SQL_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (COMPUTER SCIENCE)  •  {html.escape(module_label)}</span>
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
                pg.insert_text((32, 20), hdr_short[:95], fontname=fr, fontsize=7.6, color=(0.35, 0.42, 0.52))
                pg.insert_text((r.width - 145, 20), module_label[:28], fontname=fb, fontsize=7.6, color=(0.06, 0.16, 0.29))
            pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
            pg.insert_text(
                (32, r.height - 14),
                "BPSC TRE 4.0 Computer Science  |  SQL Preparation  |  Rajkumar Sharma",
                fontname=fr, fontsize=7.8, color=(0.30, 0.36, 0.46),
            )
            pg.insert_text((r.width - 80, r.height - 14), f"Page {pi} of {tot}", fontname=fb, fontsize=7.8, color=(0.06, 0.16, 0.29))

        try:
            doc.subset_fonts()
        except Exception:
            pass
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


def write_docx_from_sections(out_docx: str, title: str, sections: list[tuple[str, str, list[str], str]]) -> None:
    """
    Generate a clean, Word-valid OOXML .docx using Cambria (headings & body) and Consolas (SQL code blocks).
    sections: list of (heading, summary_text, bullet_points, sql_block_or_empty)
    """
    os.makedirs(os.path.dirname(out_docx), exist_ok=True)
    paras = []

    def _p(text: str, sz_halfpt: int = 24, bold: bool = False, font: str = "Cambria", color: str = "1E293B", bg: str | None = None, sp_after: int = 100) -> str:
        shd = f'<w:shd w:val="clear" w:color="auto" w:fill="{bg}"/>' if bg else ""
        b_tag = "<w:b/>" if bold else ""
        lines = text.splitlines() or [""]
        runs = []
        for li, ln in enumerate(lines):
            if li > 0:
                runs.append("<w:r><w:br/></w:r>")
            runs.append(
                f'<w:r><w:rPr><w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}"/>'
                f'{b_tag}<w:color w:val="{color}"/><w:sz w:val="{sz_halfpt}"/><w:szCs w:val="{sz_halfpt}"/></w:rPr>'
                f'<w:t xml:space="preserve">{xml_escape(ln)}</w:t></w:r>'
            )
        return f'<w:p><w:pPr>{shd}<w:spacing w:after="{sp_after}" w:line="276" w:lineRule="auto"/></w:pPr>{"".join(runs)}</w:p>'

    paras.append(_p(title, sz_halfpt=36, bold=True, color="0F294A", bg="EFF6FF", sp_after=140))
    paras.append(_p("BPSC TRE 4.0 Computer Science | SQL Study Resource (Cambria Prose + Consolas SQL Code) | Author: Rajkumar Sharma", sz_halfpt=20, bold=True, color="0369A1", sp_after=160))

    for hdr, desc, bullets, sql_code in sections:
        paras.append(_p(hdr, sz_halfpt=28, bold=True, color="0F294A", sp_after=80))
        if desc:
            paras.append(_p(desc, sz_halfpt=24, bold=False, color="1E293B", sp_after=80))
        for b in bullets:
            paras.append(_p(f"• {b}", sz_halfpt=22, bold=False, color="1E293B", sp_after=50))
        if sql_code.strip():
            paras.append(_p(sql_code.strip(), sz_halfpt=20, bold=False, font="Consolas", color="0F172A", bg="F1F5F9", sp_after=120))

    doc_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:body>' + "".join(paras) +
        '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134"/></w:sectPr>'
        '</w:body></w:document>'
    )
    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-officedocument.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.styles+xml"/>'
        '</Types>'
    )
    rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        '</Relationships>'
    )
    styles_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Cambria" w:hAnsi="Cambria" w:cs="Cambria"/>'
        '<w:sz w:val="24"/></w:rPr></w:rPrDefault></w:docDefaults></w:styles>'
    )
    with zipfile.ZipFile(out_docx, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("_rels/.rels", rels)
        zf.writestr("word/document.xml", doc_xml)
        zf.writestr("word/styles.xml", styles_xml)
