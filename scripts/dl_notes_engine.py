"""
BPSC TRE 4.0 — Digital Logic & Number Systems Study Material Engine.
Target Output Directory: f:/PDF Maker/BPSC TRE 4.0/7.Digital_Logic/
Files built directly inside 7.Digital_Logic/:
  - DL_Notes.pdf
  - DL_Cheat.pdf
  - DL_Complete_Notes.docx
Typography:
  - Exclusively Cambria (headings 18pt, subheadings 14pt, body 12pt Word / compact print A4 PDF,
    headers, footers, truth tables, formulas & SVG diagrams).
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import uuid
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DL_DIR = os.path.join(ROOT, "BPSC TRE 4.0", "7.Digital_Logic")
TEMP_DIR = os.path.join(ROOT, "temp", "dl_notes_build")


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
    if u in ("IMPORTANT", "IMP", "VERY IMPORTANT", "HIGHEST"):
        return f"<span class='pb pb-imp'>{html.escape(u)}</span>"
    if u in ("BPSC FOCUS", "EXAM TRICK", "HIGH"):
        return f"<span class='pb pb-high'>{html.escape(u)}</span>"
    if u in ("FORMULA", "PYQ", "MEDIUM"):
        return f"<span class='pb pb-med'>{html.escape(u)}</span>"
    if u in ("COMMON MISTAKE", "TRAP"):
        return f"<span class='pb pb-trap'>{html.escape(u)}</span>"
    return f"<span class='pb pb-low'>{html.escape(u)}</span>"


def srcbadge(src: str) -> str:
    u = src.upper().strip()
    if "BPSC" in u:
        return f"<span class='pb tag-bpsc'>[{html.escape(src)}]</span>"
    if "GATE" in u or "NET" in u or "COMP" in u:
        return f"<span class='pb tag-comp'>[{html.escape(src)}]</span>"
    return f"<span class='pb tag-prac'>[{html.escape(src)}]</span>"


def _fmt_inline_md(s: str) -> str:
    return re.sub(r"`([^`]+)`", lambda m: f"<span class='expr'>{m.group(1)}</span>", s)


DL_CSS = """
  @page { size: A4; margin: 13mm 10.5mm 13mm 10.5mm; }
  * { box-sizing: border-box; }
  body {
    font-family: 'Cambria', Georgia, serif;
    font-size: 9.2pt; line-height: 1.32; color: #1E293B; margin: 0; padding: 0;
  }
  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #0369A1 60%, #0D7377 100%);
    color: #FFFFFF; border-radius: 9px; padding: 10px 14px; margin-bottom: 8px;
    border-bottom: 3.5px solid #D97706;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.8pt; letter-spacing: 0.4px; color: #BAE6FD; font-weight: 700; margin-bottom: 3px;
  }
  .banner h1 { margin: 0; font-size: 16.2pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .banner p { margin: 2.5px 0 0; font-size: 8.6pt; color: #E0F2FE; }
  .pill {
    background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.35);
    padding: 1.5px 7px; border-radius: 999px; font-size: 7.3pt; color: #FFF; font-weight: 700;
  }

  .pb { display: inline-block; padding: 1px 5px; border-radius: 4px; font-size: 6.7pt; font-weight: 700; letter-spacing: 0.2px; }
  .pb-imp  { background: #FEF2F2; color: #B91C1C; border: 1px solid #FCA5A5; }
  .pb-high { background: #FFF7ED; color: #C2410C; border: 1px solid #FDBA74; }
  .pb-med  { background: #EFF6FF; color: #1D4ED8; border: 1px solid #93C5FD; }
  .pb-trap { background: #FDF2F8; color: #9D174D; border: 1px solid #F9A8D4; }
  .pb-low  { background: #F1F5F9; color: #475569; border: 1px solid #CBD5E1; }
  .tag-bpsc { background: #FEE2E2; color: #991B1B; border: 1px solid #FCA5A5; }
  .tag-comp { background: #EDE9FE; color: #5B21B6; border: 1px solid #C4B5FD; }
  .tag-prac { background: #F0FDF4; color: #166534; border: 1px solid #86EFAC; }

  .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; margin-bottom: 6px; }
  .grid3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 6px; margin-bottom: 6px; }
  .box { border-radius: 7px; padding: 6.5px 9px; break-inside: avoid; margin-bottom: 6px; }
  .box-navy  { background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0F294A; }
  .box-teal  { background: #F0FDFA; border: 1px solid #99F6E4; border-top: 3px solid #0D7377; }
  .box-amber { background: #FFFBEB; border: 1px solid #FDE68A; border-top: 3px solid #D97706; }
  .box-blue  { background: #EFF6FF; border: 1px solid #BFDBFE; border-top: 3px solid #0369A1; }
  .box-green { background: #F0FDF4; border: 1px solid #BBF7D0; border-top: 3px solid #15803D; }
  .box h3 { margin: 0 0 3px; font-size: 9.8pt; color: #0F294A; border-bottom: 1px solid #CBD5E1; padding-bottom: 2px; }

  .sec-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0369A1;
    border-radius: 7px; padding: 6.5px 9.5px; margin-bottom: 6.5px; break-inside: avoid;
  }
  .sec-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    border-bottom: 1.5px solid #E2E8F0; padding-bottom: 3px; margin-bottom: 4.5px;
  }
  .sec-hdr h2 { margin: 0; font-size: 11.2pt; color: #0F294A; font-weight: 700; }

  .def-box { background: #EFF6FF; border-left: 4px solid #1D4ED8; border-radius: 5px; padding: 4.5px 8.5px; margin: 3.5px 0 5px; font-size: 9.0pt; }
  .fml-box { background: #F5F3FF; border: 1px solid #DDD6FE; border-left: 4px solid #6D28D9; border-radius: 5px; padding: 4.5px 8.5px; margin: 3.5px 0; font-size: 8.9pt; font-weight: 700; color: #3B0764; }
  .ex-box  { background: #F0FDFA; border: 1px solid #99F6E4; border-left: 4px solid #0D7377; border-radius: 5px; padding: 4.5px 8.5px; margin: 3.5px 0; font-size: 8.8pt; }
  .tip-box { background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C; border-radius: 5px; padding: 4.5px 8.5px; margin: 3.5px 0; font-size: 8.7pt; break-inside: avoid; }
  .trap-box{ background: #FFF1F2; border: 1px solid #FECDD3; border-left: 4px solid #DC2626; border-radius: 5px; padding: 4.5px 8.5px; margin: 3.5px 0; font-size: 8.7pt; break-inside: avoid; }

  ul.pts, ol.pts { margin: 3px 0 4px 16px; padding: 0; }
  ul.pts li, ol.pts li { margin-bottom: 2.2px; }

  table { width: 100%; border-collapse: collapse; margin: 4px 0; font-size: 8.2pt; break-inside: avoid; }
  tr { break-inside: avoid; }
  th { background: #0F294A; color: #FFFFFF; padding: 3.6px 5.5px; text-align: left; border: 1px solid #0F294A; font-weight: 700; }
  td { padding: 3.2px 5.5px; border: 1px solid #CBD5E1; vertical-align: top; }
  tr:nth-child(even) td { background: #F8FAFC; }

  .expr, code {
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 3.5px; border-radius: 3px; font-size: 8.5pt;
  }
  .kmap-tbl { width: auto; margin: 4px auto; text-align: center; font-size: 8.1pt; }
  .kmap-tbl th { background: #0369A1; padding: 3px 7px; text-align: center; }
  .kmap-tbl td { min-width: 28px; text-align: center; font-weight: 700; padding: 3px 7px; }
  .k1 { background: #DCFCE7 !important; color: #166534; }
  .kx { background: #FEF9C3 !important; color: #854D0E; }

  .svg-box {
    text-align: center; margin: 4.5px 0; padding: 4px; background: #F8FAFC;
    border: 1px solid #CBD5E1; border-radius: 6px; break-inside: avoid;
  }
  .svg-box svg { max-width: 100%; height: auto; font-family: 'Cambria', Georgia, serif; }

  .mcq-2col { column-count: 2; column-gap: 9px; }
  .mcq-card {
    border: 1px solid #CBD5E1; border-left: 3px solid #0F294A; border-radius: 5px;
    padding: 4px 6.5px; margin-bottom: 4.2px; break-inside: avoid; background: #FFF;
    font-size: 7.55pt; line-height: 1.22;
  }
  .mcq-ans { color: #15803D; font-weight: 700; font-size: 7.3pt; margin-top: 1.5px; }
"""


def _render_single_job(job: dict) -> tuple[str, int]:
    body_html = job["body_html"]
    out_pdf = job["out_pdf"]
    module_label = job["module_label"]
    doc_title = job["doc_title"]
    subtitle = job["subtitle"]
    pill = job["pill"]
    hdr_short = job.get("header_short") or f"BPSC TRE 4.0  |  Digital Logic  |  {doc_title}"

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{DL_CSS}</style></head><body>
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
                pg.insert_text((r.width - 155, 20), module_label[:30], fontname=fb, fontsize=7.6, color=(0.06, 0.16, 0.29))
            pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
            pg.insert_text(
                (32, r.height - 14),
                "BPSC TRE 4.0 Computer Science  |  Digital Logic Preparation  |  Rajkumar Sharma",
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


def write_dl_docx(out_docx: str, title: str, toc_items: list[str], modules: list[dict]) -> None:
    """
    Generate valid Word OOXML (.docx) cleanly using Cambria ONLY:
      - Main headings: 18pt (36 half-pt), Subheadings: 14pt (28 half-pt), Body: 12pt (24 half-pt),
      - Line spacing: 1.15 (276 auto), A4 page size, Cover block, TOC, formatted tables, callouts & footer page numbers!
    """
    os.makedirs(os.path.dirname(out_docx), exist_ok=True)
    paras: list[str] = []

    def _p(text: str, sz_halfpt: int = 24, bold: bool = False, color: str = "1E293B", bg: str | None = None, sp_after: int = 90, align: str | None = None, pb_before: bool = False) -> str:
        shd = f'<w:shd w:val="clear" w:color="auto" w:fill="{bg}"/>' if bg else ""
        jc = f'<w:jc w:val="{align}"/>' if align else ""
        pbb = "<w:pageBreakBefore/>" if pb_before else ""
        b_tag = "<w:b/>" if bold else ""
        lines = text.splitlines() or [""]
        runs = []
        for li, ln in enumerate(lines):
            if li > 0:
                runs.append("<w:r><w:br/></w:r>")
            runs.append(
                f'<w:r><w:rPr><w:rFonts w:ascii="Cambria" w:hAnsi="Cambria" w:cs="Cambria"/>'
                f'{b_tag}<w:color w:val="{color}"/><w:sz w:val="{sz_halfpt}"/><w:szCs w:val="{sz_halfpt}"/></w:rPr>'
                f'<w:t xml:space="preserve">{xml_escape(ln)}</w:t></w:r>'
            )
        return f'<w:p><w:pPr>{pbb}{jc}{shd}<w:spacing w:after="{sp_after}" w:line="276" w:lineRule="auto"/></w:pPr>{"".join(runs)}</w:p>'

    def _tbl(headers: list[str], rows: list[list[str]]) -> str:
        col_w = max(1600, 9600 // max(1, len(headers)))
        trows = []
        hcells = "".join(
            f'<w:tc><w:tcPr><w:tcW w:w="{col_w}" w:type="dxa"/><w:shd w:val="clear" w:color="auto" w:fill="0F294A"/></w:tcPr>'
            f'<w:p><w:pPr><w:spacing w:after="40" w:line="276" w:lineRule="auto"/></w:pPr>'
            f'<w:r><w:rPr><w:rFonts w:ascii="Cambria" w:hAnsi="Cambria" w:cs="Cambria"/><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="20"/></w:rPr>'
            f'<w:t xml:space="preserve">{xml_escape(h)}</w:t></w:r></w:p></w:tc>'
            for h in headers
        )
        trows.append(f"<w:tr>{hcells}</w:tr>")
        for ri, row in enumerate(rows):
            fill = "F8FAFC" if ri % 2 == 1 else "FFFFFF"
            rcells = "".join(
                f'<w:tc><w:tcPr><w:tcW w:w="{col_w}" w:type="dxa"/><w:shd w:val="clear" w:color="auto" w:fill="{fill}"/></w:tcPr>'
                f'<w:p><w:pPr><w:spacing w:after="40" w:line="276" w:lineRule="auto"/></w:pPr>'
                f'<w:r><w:rPr><w:rFonts w:ascii="Cambria" w:hAnsi="Cambria" w:cs="Cambria"/><w:color w:val="1E293B"/><w:sz w:val="20"/></w:rPr>'
                f'<w:t xml:space="preserve">{xml_escape(str(c))}</w:t></w:r></w:p></w:tc>'
                for c in row
            )
            trows.append(f"<w:tr>{rcells}</w:tr>")
        return (
            '<w:tbl><w:tblPr><w:tblW w:w="9600" w:type="dxa"/>'
            '<w:tblBorders>'
            '<w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
            '<w:left w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
            '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
            '<w:right w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>'
            '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
            '</w:tblBorders></w:tblPr>' + "".join(trows) + "</w:tbl>"
        )

    # Cover Page
    paras.append(_p("BPSC TRE 4.0 & BIHAR STET PAPER-II COMPUTER SCIENCE", sz_halfpt=24, bold=True, color="0369A1", align="center", sp_after=120))
    paras.append(_p(title, sz_halfpt=36, bold=True, color="0F294A", bg="EFF6FF", align="center", sp_after=180))
    paras.append(_p("Beginner to Advanced Complete Syllabus Study Book: All 12 Modules, Formulas, Truth Tables, Solved Numericals, K-Maps, FSMs, Verified PYQs, Practice MCQs & References", sz_halfpt=24, bold=False, color="334155", align="center", sp_after=240))
    paras.append(_p("Prepared By: Rajkumar Sharma  |  Page Format: A4  |  Font: Cambria (18pt / 14pt / 12pt)", sz_halfpt=22, bold=True, color="0D7377", align="center", sp_after=240))

    # Table of Contents
    paras.append(_p("Table of Contents", sz_halfpt=36, bold=True, color="0F294A", bg="F1F5F9", sp_after=120, pb_before=True))
    for i, item in enumerate(toc_items, 1):
        paras.append(_p(f"{i:02d}. {item}", sz_halfpt=24, bold=False, color="1E293B", sp_after=50))

    # Module Contents
    for mod in modules:
        paras.append(_p(mod["title"], sz_halfpt=36, bold=True, color="0F294A", bg="EFF6FF", sp_after=100, pb_before=True))
        if mod.get("tag"):
            paras.append(_p(f"[{mod['tag']}]", sz_halfpt=20, bold=True, color="B91C1C", sp_after=60))
        if mod.get("intro"):
            paras.append(_p(mod["intro"], sz_halfpt=24, bold=False, color="1E293B", sp_after=90))
        for sub_h, bullets in mod.get("subsections", []):
            paras.append(_p(sub_h, sz_halfpt=28, bold=True, color="0369A1", sp_after=60))
            for b in bullets:
                paras.append(_p(f"• {b}", sz_halfpt=24, bold=False, color="1E293B", sp_after=45))
        for hdrs, rows in mod.get("tables", []):
            paras.append(_tbl(hdrs, rows))
            paras.append(_p("", sz_halfpt=12, sp_after=40))
        if mod.get("formula_callout"):
            paras.append(_p(f"[FORMULA & EXAM TRICK] {mod['formula_callout']}", sz_halfpt=22, bold=True, color="5B21B6", bg="F5F3FF", sp_after=90))
        if mod.get("summary"):
            paras.append(_p(f"[CHAPTER SUMMARY] {mod['summary']}", sz_halfpt=22, bold=False, color="065F46", bg="ECFDF5", sp_after=100))

    doc_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:body>' + "".join(paras) +
        '<w:sectPr><w:footerReference w:type="default" r:id="rIdFtr" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/>'
        '<w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134"/></w:sectPr>'
        '</w:body></w:document>'
    )
    footer_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:p><w:pPr><w:jc w:val="both"/></w:pPr>'
        '<w:r><w:rPr><w:rFonts w:ascii="Cambria" w:hAnsi="Cambria" w:cs="Cambria"/><w:sz w:val="18"/><w:color w:val="475569"/></w:rPr>'
        '<w:t xml:space="preserve">BPSC TRE 4.0 Digital Logic  |  Rajkumar Sharma          Page </w:t></w:r>'
        '<w:fldSimple w:instr="PAGE"/>'
        '<w:r><w:rPr><w:rFonts w:ascii="Cambria" w:hAnsi="Cambria" w:cs="Cambria"/><w:sz w:val="18"/><w:color w:val="475569"/></w:rPr>'
        '<w:t xml:space="preserve"> of </w:t></w:r>'
        '<w:fldSimple w:instr="NUMPAGES"/>'
        '</w:p></w:ftr>'
    )
    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-officedocument.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.styles+xml"/>'
        '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
        '</Types>'
    )
    rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        '</Relationships>'
    )
    doc_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rIdFtr" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>'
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
        zf.writestr("word/_rels/document.xml.rels", doc_rels)
        zf.writestr("word/document.xml", doc_xml)
        zf.writestr("word/styles.xml", styles_xml)
        zf.writestr("word/footer1.xml", footer_xml)
