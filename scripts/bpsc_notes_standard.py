"""
BPSC TRE 4.0 — Unified Study Material Navigation & Formatting Standard
=====================================================================
Strictly scoped to `f:/PDF Maker/BPSC TRE 4.0/` ONLY (existing & future subjects).
Matches the reference architecture of:
  - `2.Data_Structures_and_Algorithms/DSA_Notes.pdf`
  - `1.Programming_and_OOP/Prog_OOP_Notes.pdf`

Provides:
  1. Exclusive Cambria typography + Navy/Cobalt/Teal/Amber `.banner` styling.
  2. 2-Column Boxed Syllabus Portal TOC (`build_portal_toc_page`) with:
     - Overview `.def-box` + glowing MIMP (#059669) / IMP (#2563EB) / PYQ (#7C3AED) Priority Key.
     - Grouped `.sec-card` Module cards with `.sec-hdr` (`[K Parts]` pill).
     - Clickable topic AND subtopic links (`<a href="https://goto.internal/{page0}#{y_pt}">`)
       converted into real PyMuPDF `LINK_GOTO` annotations scrolling to exact `(page0, Point(0, y_pt))`.
  3. Strict Level 1 (Module) -> Level 2 (Topic) -> Level 3 (Subtopic) PDF Bookmarks (`doc.set_toc`).
  4. Uniform `Rajkumar Sharma` footer, top-right `CH XX • MIMP` / `CH XX • IMP` badge preservation,
     and seamless banner header normalization helpers.
"""
from __future__ import annotations

import html
import os
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

import pymupdf
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEMP_DIR = os.path.join(ROOT, "temp", "bpsc_std")
CAMBRIA_REG = r"C:\Windows\Fonts\cambria.ttc"
CAMBRIA_BLD = r"C:\Windows\Fonts\cambriab.ttf"

# Standard Priority Badge Palette (BPSC TRE 4.0 only)
BADGE_MIMP_HEX = "#059669"   # Emerald Green
BADGE_IMP_HEX = "#2563EB"    # Electric Blue
BADGE_PYQ_HEX = "#7C3AED"    # Royal Violet


@dataclass
class TocLink:
    """One clickable entry inside a Module card (Topic or Subtopic)."""
    label: str
    page_1based: int          # 1-indexed target page in final document (>= 2)
    y_pt: float = 0.0         # Exact vertical scroll point on target page (0 = top of page)
    is_subtopic: bool = False # True renders slightly indented subtopic styling under its parent topic


@dataclass
class TocModule:
    """One boxed Module card in the 2-Column Page-1 Syllabus Portal."""
    title: str                # e.g. "01. Database Architecture & Data Models"
    parts_label: str          # e.g. "4 Parts"
    links: list[TocLink] = field(default_factory=list)
    column: str = "auto"      # "left", "right", or "auto" (balanced)


@dataclass
class TocSpec:
    """Complete specification for a BPSC TRE 4.0 Subject Page-1 Clickable Portal."""
    subject_tag: str          # e.g. "DBMS", "SQL", "COMPUTER NETWORKS", "OPERATING SYSTEM"
    priority_label: str       # e.g. "SUBJECT PRIORITY #5 • DBMS"
    doc_title: str            # e.g. "Database Management System — Complete Study Material"
    subtitle: str             # e.g. "Table of Contents & Self-Study Portal: ..."
    summary_title: str        # e.g. "Consolidated Complete BPSC TRE 4.0 DBMS Resource (23 Chapters • 50 Content Pages):"
    summary_body: str         # Short prose shown inside .def-box
    footer_subject: str       # e.g. "Database Management System (DBMS)"
    left_modules: list[TocModule] = field(default_factory=list)
    right_modules: list[TocModule] = field(default_factory=list)
    card_font_pt: float = 7.3
    compact: bool = False


def find_chrome() -> str:
    for p in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ):
        if os.path.exists(p):
            return p
    raise FileNotFoundError("Chrome/Edge not found for headless PDF generation.")


PORTAL_CSS = """
  @page { size: A4; margin: 12mm 11mm 13mm 11mm; }
  * { box-sizing: border-box; font-family: 'Cambria', 'Cambria Math', Georgia, serif; }
  body {
    font-family: 'Cambria', 'Cambria Math', Georgia, serif;
    color: #0F172A; font-size: 8.8pt; line-height: 1.32; margin: 0; padding: 0;
  }
  a { color: #1D4ED8; text-decoration: none; font-weight: 700; }
  a.sub { color: #0F766E; font-weight: 600; }
  .banner {
    background: linear-gradient(125deg, #0F172A 0%, #1E3A8A 56%, #0F766E 128%);
    color: #FFFFFF; border-radius: 10px; padding: 11px 15px; margin-bottom: 8px;
    border-bottom: 3.5px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center; gap: 8px;
    font-size: 7.5pt; font-weight: 700; letter-spacing: 0.45px; text-transform: uppercase;
    color: #FDE68A; margin-bottom: 3px;
  }
  .pill {
    background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.32);
    padding: 1.5px 9px; border-radius: 99px; color: #FFFFFF; white-space: nowrap; flex-shrink: 0;
    font-size: 7.3pt;
  }
  .banner h1 { margin: 0 0 2px; font-size: 15.6pt; line-height: 1.16; color: #FFFFFF; }
  .banner p { margin: 0; font-size: 8.6pt; color: #E0F2FE; }

  .def-box {
    background: #EFF6FF; border-left: 4px solid #1D4ED8; border-radius: 5px;
    padding: 5.5px 9px; margin: 0 0 7px; font-size: 8.2pt; line-height: 1.32;
  }
  .pkey-row { margin-top: 3.5px; display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
  .pb {
    font-weight: 800; padding: 1.2px 6.5px; border-radius: 4px; font-size: 6.8pt;
    display: inline-block; letter-spacing: 0.3px; color: #FFFFFF;
  }
  .pb-mimp { background: #059669; box-shadow: 0 0 4px rgba(16,185,129,0.55); }
  .pb-imp  { background: #2563EB; box-shadow: 0 0 4px rgba(59,130,246,0.55); }
  .pb-pyq  { background: #7C3AED; box-shadow: 0 0 4px rgba(139,92,246,0.55); }

  .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; align-items: start; }
  .sec-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-top: 3px solid #1E3A8A;
    border-radius: 7px; padding: 6px 9px; margin-bottom: 6px; page-break-inside: avoid;
  }
  .sec-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    border-bottom: 1.3px solid #DBEAFE; padding-bottom: 2.5px; margin-bottom: 3.5px;
  }
  .sec-hdr h2 { margin: 0; font-size: 9.2pt; color: #0F172A; line-height: 1.2; }
  .part-pill {
    font-size: 6.8pt; font-weight: 800; color: #9F1239; background: #FFF1F2;
    border: 1px solid #FECDD3; border-radius: 99px; padding: 0.5px 6px; white-space: nowrap; flex-shrink: 0;
  }
  .toc-list { font-size: 7.25pt; line-height: 1.28; }
  .toc-row {
    display: flex; justify-content: space-between; align-items: baseline; gap: 6px;
    padding: 0.8px 0;
  }
  .toc-row.sub-row {
    padding-left: 10px; font-size: 6.75pt; line-height: 1.22; color: #0F766E;
  }
  .toc-pg {
    color: #475569; font-weight: 700; white-space: nowrap; flex-shrink: 0; font-size: 6.8pt;
  }
  .compact .sec-card { padding: 4.5px 7.5px; margin-bottom: 4.5px; }
  .compact .sec-hdr { padding-bottom: 1.5px; margin-bottom: 2.5px; }
  .compact .sec-hdr h2 { font-size: 8.6pt; }
  .compact .toc-list { font-size: 6.8pt; line-height: 1.2; }
  .compact .toc-row.sub-row { font-size: 6.35pt; line-height: 1.15; padding-left: 8px; }
  .compact .banner { padding: 9px 14px; margin-bottom: 6px; }
  .compact .def-box { padding: 4.5px 8px; margin-bottom: 5.5px; font-size: 7.9pt; }
"""


def _render_module_card(mod: TocModule) -> str:
    rows = []
    for lk in mod.links:
        p0 = max(1, lk.page_1based - 1)
        href = f"https://goto.internal/{p0}#{round(float(lk.y_pt), 1)}"
        cls = "toc-row sub-row" if lk.is_subtopic else "toc-row"
        acls = "sub" if lk.is_subtopic else ""
        prefix = "↳ " if (lk.is_subtopic and not lk.label.startswith("↳")) else ""
        rows.append(
            f"<div class='{cls}'>"
            f"<a class='{acls}' href='{href}'>{prefix}{html.escape(lk.label)}</a>"
            f"<span class='toc-pg'>p. {lk.page_1based}</span>"
            f"</div>"
        )
    return (
        f"<div class='sec-card'>"
        f"<div class='sec-hdr'><h2>{html.escape(mod.title)}</h2>"
        f"<span class='part-pill'>{html.escape(mod.parts_label)}</span></div>"
        f"<div class='toc-list'>{''.join(rows)}</div>"
        f"</div>"
    )


def build_portal_toc_pdf(spec: TocSpec, total_pages: int, out_toc_pdf: str, top_right_tag: str = "CH 01 • MIMP") -> int:
    """
    Render the DSA_Notes-style 2-Column Clickable Syllabus Portal TOC into HTML -> Chrome PDF,
    overlay the standard Cambria header + Rajkumar Sharma footer, and keep Chrome's URI links
    ready for GOTO resolution after splicing.
    Returns page count of rendered TOC (target is 1 page!).
    """
    left_html = "".join(_render_module_card(m) for m in spec.left_modules)
    right_html = "".join(_render_module_card(m) for m in spec.right_modules)
    wrap_cls = "compact" if spec.compact else ""

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{PORTAL_CSS}</style></head>
<body class="{wrap_cls}">
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT COMPUTER SCIENCE)  •  CONSOLIDATED STUDY NOTES</span>
      <span class="pill">{html.escape(spec.priority_label)}</span>
    </div>
    <h1>{html.escape(spec.doc_title)}</h1>
    <p>{html.escape(spec.subtitle)}</p>
  </div>

  <div class="def-box">
    <b>{html.escape(spec.summary_title)}</b> {html.escape(spec.summary_body)}
    <div class="pkey-row">
      <b>Priority Key:</b>
      <span class="pb pb-mimp">MIMP</span><span>Core High-Frequency</span>
      <span class="pb pb-imp">IMP</span><span>Essential Concepts</span>
      <span class="pb pb-pyq">PYQ</span><span>Exam Questions</span>
      <span style="margin-left:auto; color:#1E3A8A; font-weight:700;">Click any topic / subtopic or use PDF Bookmarks →</span>
    </div>
  </div>

  <div class="two-col">
    <div>{left_html}</div>
    <div>{right_html}</div>
  </div>
</body></html>"""

    os.makedirs(TEMP_DIR, exist_ok=True)
    tag = "".join(c for c in spec.subject_tag if c.isalnum()) or "subj"
    html_p = os.path.join(TEMP_DIR, f"_toc_{tag}.html")
    raw_p = os.path.join(TEMP_DIR, f"_toc_{tag}_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = find_chrome()
    subprocess.run(
        [
            chrome, "--headless", "--disable-gpu", "--no-sandbox",
            "--no-pdf-header-footer", f"--print-to-pdf={raw_p}",
            Path(os.path.abspath(html_p)).as_uri(),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    doc = pymupdf.open(raw_p)
    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG) if os.path.exists(CAMBRIA_REG) else pymupdf.Font("helv")
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD) if os.path.exists(CAMBRIA_BLD) else pymupdf.Font("hebo")

    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        pg.clean_contents()

        # Transparent top-right chapter heading matching BPSC TRE 4.0 rule
        is_mimp = "MIMP" in top_right_tag
        col_tr = (0.0196, 0.4706, 0.3412) if is_mimp else (0.1451, 0.3882, 0.9216)
        tw_w = f_bld.text_length(top_right_tag, fontsize=8.4)
        x_tr = r.width - 33 - tw_w
        tw1 = pymupdf.TextWriter(r)
        tw1.append((x_tr, 19.2), top_right_tag, font=f_bld, fontsize=8.4)
        tw1.write_text(pg, color=col_tr, overlay=True)
        pg.draw_line((x_tr, 21.8), (r.width - 33, 21.8), color=col_tr, width=0.8)

        # Footer matching DSA_Notes + Rajkumar Sharma
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        tw2 = pymupdf.TextWriter(r)
        tw2.append(
            (32, r.height - 14),
            f"BPSC TRE 4.0 Computer Science  |  {spec.footer_subject}  |  Rajkumar Sharma",
            font=f_reg, fontsize=7.8,
        )
        tw2.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)

        ptxt = f"Page {pi} of {total_pages}"
        pw = f_bld.text_length(ptxt, fontsize=7.8)
        tw3 = pymupdf.TextWriter(r)
        tw3.append((r.width - 33 - pw, r.height - 14), ptxt, font=f_bld, fontsize=7.8)
        tw3.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)

    doc.save(out_toc_pdf)
    toc_pages = len(doc)
    doc.close()
    for p in (html_p, raw_p):
        if os.path.exists(p):
            os.remove(p)
    return toc_pages


def make_banner_bg_png(out_png: str, width_px: int = 1080, height_px: int = 132) -> str:
    """Create crisp Navy -> Cobalt -> Teal gradient banner background PNG with #F59E0B gold bottom bar."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    im = Image.new("RGB", (width_px, height_px), "#0F172A")
    dr = ImageDraw.Draw(im)
    c0 = (15, 23, 42)     # #0F172A
    c1 = (30, 58, 138)    # #1E3A8A
    c2 = (15, 118, 110)   # #0F766E
    for x in range(width_px):
        t = x / max(1, width_px - 1)
        if t < 0.56:
            k = t / 0.56
            col = tuple(int(c0[i] + (c1[i] - c0[i]) * k) for i in range(3))
        else:
            k = (t - 0.56) / 0.44
            col = tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(3))
        dr.line([(x, 0), (x, height_px - 7)], fill=col)
    dr.rectangle([0, height_px - 7, width_px, height_px], fill=(245, 158, 11))
    im.save(out_png)
    return out_png


def splice_portal_and_bookmarks(
    target_pdf: str,
    toc_pdf: str,
    bookmarks: list[list],
    out_pdf: str | None = None,
) -> dict:
    """
    Replace Page 1 of `target_pdf` with `toc_pdf` (preserving Pages 2..N intact),
    convert all `https://goto.internal/{page0}#{y_pt}` URI annotations into real
    PyMuPDF `LINK_GOTO` annotations (`Point(0, y_pt)`), attach nested `bookmarks`,
    and save atomically.
    """
    out_pdf = out_pdf or target_pdf
    src = pymupdf.open(target_pdf)
    toc_doc = pymupdf.open(toc_pdf)
    if len(toc_doc) != 1:
        raise ValueError(f"Expected 1-page TOC PDF, got {len(toc_doc)} pages for {target_pdf}")

    out = pymupdf.open()
    out.insert_pdf(toc_doc, from_page=0, to_page=0)
    out.insert_pdf(src, from_page=1, to_page=len(src) - 1)

    # Convert internal URI placeholders to real LINK_GOTO
    p1 = out[0]
    raw_links = list(p1.get_links())
    converted = 0
    for lk in raw_links:
        uri = lk.get("uri", "")
        if "goto.internal/" in uri:
            p1.delete_link(lk)
            tail = uri.split("goto.internal/", 1)[1]
            if "#" in tail:
                p_str, y_str = tail.split("#", 1)
                page0 = int(p_str)
                y_pt = max(0.0, float(y_str))
            else:
                page0 = int(tail)
                y_pt = 0.0
            if 0 <= page0 < len(out):
                p1.insert_link({
                    "kind": pymupdf.LINK_GOTO,
                    "from": lk["from"],
                    "page": page0,
                    "to": pymupdf.Point(0.0, y_pt),
                })
                converted += 1

    # Validate & sanitize bookmark levels so PyMuPDF set_toc never fails on level jumps
    clean_toc = []
    prev_lvl = 0
    for lvl, title, page1 in bookmarks:
        lvl = max(1, min(3, int(lvl)))
        if lvl > prev_lvl + 1:
            lvl = prev_lvl + 1
        page1 = max(1, min(len(out), int(page1)))
        clean_toc.append([lvl, str(title), page1])
        prev_lvl = lvl
    out.set_toc(clean_toc)

    tmp_out = out_pdf + ".tmp_save.pdf"
    out.save(tmp_out, garbage=4, deflate=True)
    n_pages = len(out)
    n_links = len(out[0].get_links())
    n_toc = len(out.get_toc())
    out.close()
    toc_doc.close()
    src.close()

    os.replace(tmp_out, out_pdf)
    return {"pages": n_pages, "p1_links": n_links, "converted": converted, "toc": n_toc}
