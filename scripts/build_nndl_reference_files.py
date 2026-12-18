#!/usr/bin/env python3
"""
Builds starter academic reference files for all 8 modules of SEML4212
(Neural Networks and Deep Learning) directly inside:
  - output/SEML4212_Neural_Networks_and_Deep_Learning/slides/    (8 PPTX files)
  - output/SEML4212_Neural_Networks_and_Deep_Learning/pdf/       (8 A4 Notes PDFs)

Enforces:
  - Exclusive Cambria font across all PPTX slides, masters & notes.
  - Exclusive watermark.png subtle watermark in both PPTX and A4 PDFs.
  - School of Engineering header (soelogo.png), "Presented by: Mr. Rajkumar Sharma",
    RKS footer, clickable links, and interactive Thank You closing slide.
"""

import html
import json
import os
import re
import subprocess
import pymupdf
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

NAVY = RGBColor(15, 41, 74)
TEAL = RGBColor(13, 115, 119)
LIGHT_BLUE_BG = RGBColor(224, 242, 254)
LIGHT_TEAL_BG = RGBColor(204, 251, 241)
LIGHT_GREEN_BG = RGBColor(220, 252, 231)
LIGHT_GREY_BG = RGBColor(248, 250, 252)
WHITE = RGBColor(255, 255, 255)
CHARCOAL = RGBColor(30, 41, 59)
MUTED = RGBColor(71, 85, 105)
ACCENT_BLUE = RGBColor(2, 132, 199)
GREEN_NODE = RGBColor(21, 128, 61)
BORDER_GREY = RGBColor(203, 213, 225)
FONT = "Cambria"

CHROME_CANDIDATES = [
    r"C:\Users\HP\.cache\puppeteer\chrome-headless-shell\win64-156.0.8078.47\chrome-headless-shell-win64\chrome-headless-shell.exe",
    r"C:\Users\HP\.cache\puppeteer\chrome\win64-156.0.8078.47\chrome-win64\chrome.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if os.path.exists(c):
            return c
    raise FileNotFoundError("Chrome headless binary not found.")


def prepare_faint_watermark(src_png: str, dst_png: str, opacity: float = 0.09) -> str:
    os.makedirs(os.path.dirname(dst_png), exist_ok=True)
    im = Image.open(src_png).convert("RGBA")
    r, g, b, a = im.split()
    a = a.point(lambda p: int(p * opacity))
    out = Image.merge("RGBA", (r, g, b, a))
    out.save(dst_png)
    return dst_png


def enforce_theme_cambria(prs: Presentation):
    from pptx.oxml import parse_xml
    from lxml import etree

    master = prs.slide_masters[0]
    for rel in master.part.rels.values():
        if "theme" in rel.reltype:
            theme_part = rel.target_part
            theme_el = parse_xml(theme_part.blob)
            ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
            for tag in ("a:majorFont", "a:minorFont"):
                for grp in theme_el.findall(f".//{tag}", ns):
                    for ch in ("a:latin", "a:ea", "a:cs"):
                        el = grp.find(ch, ns)
                        if el is not None:
                            el.set("typeface", FONT)
            theme_part._blob = etree.tostring(theme_el, xml_declaration=True, encoding="UTF-8", standalone="yes")
            break
    for el in master._element.iter():
        if el.attrib.get("typeface") == "Arial":
            el.set("typeface", FONT)


def set_run(run, text: str, size_pt: float, bold: bool = False, color: RGBColor = CHARCOAL):
    run.text = text
    run.font.name = FONT
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = color


def no_border(sh):
    sh.line.fill.background()


def add_card(slide, l, t, w, h, fill=WHITE, border=BORDER_GREY, border_pt=1.2, radius=0.04):
    st = MSO_SHAPE.RECTANGLE if radius == 0 else MSO_SHAPE.ROUNDED_RECTANGLE
    sh = slide.shapes.add_shape(st, Inches(l), Inches(t), Inches(w), Inches(h))
    if radius != 0 and sh.adjustments:
        sh.adjustments[0] = radius
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if border is None:
        no_border(sh)
    else:
        sh.line.color.rgb = border
        sh.line.width = Pt(border_pt)
    sh.shadow.inherit = False
    return sh


def add_text_box(slide, l, t, w, h, paragraphs, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, margin_in=0.06):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = valign
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(margin_in)
    for idx, item in enumerate(paragraphs):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        if isinstance(item, tuple):
            txt, sz, bld, col, sp = item
            p.space_after = Pt(sp)
            set_run(p.add_run(), txt, sz, bold=bld, color=col)
        elif isinstance(item, dict):
            p.space_after = Pt(item.get("space_after", 4))
            for seg in item["runs"]:
                set_run(p.add_run(), seg[0], seg[1], bold=seg[2], color=seg[3])
    return tb


def add_notes(slide, text: str):
    tf = slide.notes_slide.notes_text_frame
    tf.text = text
    for p in tf.paragraphs:
        for r in p.runs:
            r.font.name = FONT
            r.font.size = Pt(12)


def decorate_slide(sl, title, badge, snum, total, soelogo, wm_png):
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb = WHITE
    sl.shapes.add_picture(wm_png, Inches(4.55), Inches(1.75), width=Inches(4.20), height=Inches(3.86))

    bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, Inches(0.09))
    bar.fill.solid(); bar.fill.fore_color.rgb = NAVY; no_border(bar)

    pw = min(4.6, max(2.2, len(badge) * 0.11 + 0.5))
    pill = add_card(sl, 0.55, 0.18, pw, 0.28, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=0.8, radius=0.45)
    ptf = pill.text_frame; ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
    set_run(pp.add_run(), badge.upper(), 11.5, bold=True, color=NAVY)

    t_sz = 23.0 if len(title) > 46 else (25.5 if len(title) > 36 else 29.0)
    add_text_box(sl, 0.55, 0.48, 9.5, 0.62, [(title, t_sz, True, NAVY, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)
    sl.shapes.add_picture(soelogo, Inches(10.20), Inches(0.16), width=Inches(2.58))

    d1 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.13), Inches(8.80), Inches(0.03))
    d1.fill.solid(); d1.fill.fore_color.rgb = NAVY; no_border(d1)
    d2 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.35), Inches(1.13), Inches(3.43), Inches(0.03))
    d2.fill.solid(); d2.fill.fore_color.rgb = TEAL; no_border(d2)

    fl = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(7.04), Inches(12.23), Inches(0.015))
    fl.fill.solid(); fl.fill.fore_color.rgb = BORDER_GREY; no_border(fl)
    add_text_box(
        sl, 0.55, 7.09, 9.6, 0.30,
        [("School of Engineering, P P Savani University  |  SEML4212 – Neural Networks & Deep Learning  |  RKS", 11.5, False, MUTED, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.01,
    )
    add_text_box(
        sl, 10.8, 7.09, 1.98, 0.30,
        [(f"Slide {snum} of {total}", 11.5, True, NAVY, 0)],
        align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01,
    )


def build_module_pptx(meta: dict, out_pptx: str, soelogo: str, wm_png: str):
    prs = Presentation()
    prs.slide_width = SLIDE_W; prs.slide_height = SLIDE_H
    enforce_theme_cambria(prs)
    blank = prs.slide_layouts[6]
    ref = meta["module_ref"]
    title = meta["module_title"]

    # SLIDE 1: TITLE SLIDE
    s0 = prs.slides.add_slide(blank)
    s0.background.fill.solid(); s0.background.fill.fore_color.rgb = WHITE
    s0.shapes.add_picture(wm_png, Inches(4.36), Inches(1.65), width=Inches(4.60), height=Inches(4.22))
    b1 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.42), SLIDE_H)
    b1.fill.solid(); b1.fill.fore_color.rgb = NAVY; no_border(b1)
    b2 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.42), Inches(0), Inches(0.14), SLIDE_H)
    b2.fill.solid(); b2.fill.fore_color.rgb = TEAL; no_border(b2)
    s0.shapes.add_picture(soelogo, Inches(8.85), Inches(0.35), width=Inches(3.95))

    pill = add_card(s0, 0.95, 1.35, 5.4, 0.44, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.2, radius=0.45)
    ptf = pill.text_frame; ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
    set_run(pp.add_run(), "SEML4212  •  NEURAL NETWORKS & DEEP LEARNING", 14.5, bold=True, color=NAVY)

    add_text_box(s0, 0.95, 2.05, 11.6, 1.75, [
        (f"{ref}: {title}", 34, True, NAVY, 12),
        (f"{meta['section']}  •  Department of CSE (ML & AI)", 21, False, TEAL, 6),
    ])

    info_cards = [
        ("Course", "SEML4212 (NNDL)  •  4 Credits"),
        ("Hours & Weightage", f"{meta['hours']:02d} Hours  •  {meta['weightage_pct']}% Weightage"),
        ("RBT & Outcomes", f"Level {meta['bloom_taxonomy_level'].split('(')[0].strip()}  •  {meta['course_outcome']}"),
    ]
    for ci, (k, v) in enumerate(info_cards):
        cx = 0.95 + ci * 3.95
        add_card(s0, cx, 4.45, 3.70, 1.20, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0)
        bar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(4.45), Inches(3.70), Inches(0.08))
        bar.fill.solid(); bar.fill.fore_color.rgb = TEAL if ci == 1 else NAVY; no_border(bar)
        add_text_box(s0, cx + 0.14, 4.62, 3.42, 0.95, [(k, 16, True, TEAL, 4), (v, 17.5, True, NAVY, 0)])

    add_card(s0, 0.95, 5.84, 5.55, 0.54, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0, radius=0.04)
    pbar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(5.84), Inches(0.09), Inches(0.54))
    pbar.fill.solid(); pbar.fill.fore_color.rgb = TEAL; no_border(pbar)
    add_text_box(s0, 1.16, 5.86, 5.25, 0.50, [{"space_after": 0, "runs": [
        ("Presented by:  ", 16.5, True, TEAL), ("Mr. Rajkumar Sharma", 18.5, True, NAVY),
    ]}], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)
    add_text_box(s0, 0.95, 6.60, 11.5, 0.45, [("School of Engineering  |  P P Savani University", 14, True, MUTED, 0)])
    add_notes(s0, f"Welcome students to {ref}: {title} in SEML4212 Neural Networks and Deep Learning.")

    # SLIDE 2: SYLLABUS OVERVIEW & TOPICS
    s1 = prs.slides.add_slide(blank)
    decorate_slide(s1, f"{ref}: {title}", f"{ref} OVERVIEW", 2, 3, soelogo, wm_png)
    add_card(s1, 0.55, 1.38, 7.60, 5.42, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(s1, 0.75, 1.48, 7.20, 0.42, [("Core Syllabus Topics to Cover:", 21, True, NAVY, 0)])
    add_text_box(
        s1, 0.75, 2.02, 7.20, 4.65,
        [(f"•  {t}", 19.0, False, CHARCOAL, 10) for t in meta["topics"]],
    )

    add_card(s1, 8.38, 1.38, 4.40, 5.42, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(s1, 8.58, 1.48, 4.00, 0.42, [("Module Specifications:", 20, True, TEAL, 0)])
    add_text_box(s1, 8.58, 2.02, 4.00, 4.65, [
        (f"Course: SEML4212 (NNDL)", 17.5, True, NAVY, 10),
        (f"Section: {meta['section']}", 17.5, False, CHARCOAL, 10),
        (f"Allocated Hours: {meta['hours']:02d} Hours", 17.5, False, CHARCOAL, 10),
        (f"Exam Weightage: {meta['weightage_pct']}%", 17.5, True, TEAL, 10),
        (f"RBT Level: {meta['bloom_taxonomy_level']}", 16.5, False, CHARCOAL, 10),
        (f"Course Outcomes: {meta['course_outcome']}", 17.5, True, NAVY, 14),
        ("Reference Deck Ready for Detailed Lecture Content.", 15.5, False, MUTED, 0),
    ])
    add_notes(s1, f"Introduce the syllabus scope, {meta['hours']} lecture hours, and {meta['weightage_pct']}% exam weightage for {title}.")

    # SLIDE 3: SHORT INTERACTIVE THANK YOU SLIDE
    s2 = prs.slides.add_slide(blank)
    decorate_slide(s2, "Thank You", f"{ref} REFERENCE", 3, 3, soelogo, wm_png)
    add_card(s2, 1.15, 1.55, 11.03, 3.45, fill=NAVY, border=RGBColor(56, 189, 248), border_pt=1.8, radius=0.05)
    hbar = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.15), Inches(4.90), Inches(11.03), Inches(0.10))
    hbar.fill.solid(); hbar.fill.fore_color.rgb = TEAL; no_border(hbar)

    add_text_box(s2, 1.45, 1.78, 10.43, 2.95, [
        (f"{ref} COMPLETE  •  SEML4212", 14.0, True, RGBColor(94, 234, 212), 10),
        ("Thank You!", 54.0, True, WHITE, 10),
        ("Any Questions?", 22.0, False, RGBColor(186, 230, 253), 10),
        ("Presented by: Mr. Rajkumar Sharma", 16.0, True, RGBColor(204, 251, 241), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    for pi, (plbl, pfill, pcol, ptarget) in enumerate([
        ("↺   Module Overview", LIGHT_BLUE_BG, NAVY, s1),
        ("↑   Back to Slide 1", LIGHT_GREEN_BG, GREEN_NODE, s0),
    ]):
        px = 2.95 + pi * 3.85
        btn = add_card(s2, px, 5.45, 3.55, 0.72, fill=pfill, border=pcol, border_pt=1.6, radius=0.45)
        btn.click_action.target_slide = ptarget
        add_text_box(s2, px + 0.10, 5.49, 3.35, 0.64, [(plbl, 17.5, True, pcol, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)

    add_notes(s2, f"Closing reference slide for {ref}: {title}.")
    prs.save(out_pptx)


def build_module_notes_pdf(meta: dict, subj_meta: dict, out_pdf: str, temp_dir: str, wm_png: str, chrome_bin: str):
    ref = meta["module_ref"]
    title = meta["module_title"]
    topics_html = "".join(f"<li><strong>{html.escape(t)}</strong> &mdash; Reference topic to be expanded with theory, derivations, and PyTorch/TensorFlow code examples.</li>" for t in meta["topics"])
    cos = "".join(f"<li><strong>{k}:</strong> {html.escape(v)}</li>" for k, v in subj_meta["course_outcomes"].items())

    doc_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>SEML4212 {ref} – {html.escape(title)} Notes</title>
  <style>
    @page {{ size: A4 portrait; margin: 14mm 14mm 16mm 14mm; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font-family: 'Segoe UI', Roboto, sans-serif; color: #0f172a; font-size: 9.6pt; line-height: 1.5; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
    .hero {{ background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 45%, #0284c7 80%, #06b6d4 100%); color: #fff; border-radius: 14px; padding: 18px 22px; margin-bottom: 12px; }}
    .hero-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }}
    .uni-tag {{ background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.28); padding: 3px 11px; border-radius: 999px; font-size: 8pt; font-weight: 700; }}
    .mod-tag {{ background: #06b6d4; color: #0f172a; padding: 3px 11px; border-radius: 999px; font-size: 8pt; font-weight: 800; }}
    .hero h1 {{ margin: 0 0 4px; font-size: 18pt; font-weight: 800; }}
    .hero p {{ margin: 0 0 10px; font-size: 9.2pt; color: #e0f2fe; }}
    .stats-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
    .stat-box {{ background: rgba(255,255,255,0.14); border: 1px solid rgba(255,255,255,0.24); border-radius: 8px; padding: 5px 8px; text-align: center; }}
    .stat-box b {{ display: block; font-size: 10.8pt; }}
    .stat-box span {{ font-size: 7.2pt; color: #bae6fd; }}
    .sec-banner {{ background: linear-gradient(90deg, #0f172a, #1e40af, #0284c7); color: #fff; padding: 7px 13px; border-radius: 9px; font-size: 10.6pt; font-weight: 800; margin: 11px 0 8px; }}
    .sec-banner.teal {{ background: linear-gradient(90deg, #115e59, #0d9488, #06b6d4); }}
    .card {{ background: rgba(255,255,255,0.82); border: 1px solid #cbd5e1; border-left: 4px solid #0284c7; border-radius: 9px; padding: 10px 13px; margin-bottom: 9px; }}
    .card.sky {{ border-left-color: #0284c7; background: rgba(240,249,255,0.86); border-color: #bae6fd; }}
    .card.emerald {{ border-left-color: #059669; background: rgba(236,253,245,0.84); border-color: #a7f3d0; }}
    ul {{ margin: 4px 0; padding-left: 18px; }}
    li {{ margin-bottom: 4px; }}
  </style>
</head>
<body>
  <div class="hero">
    <div class="hero-top">
      <span class="uni-tag">School of Engineering &bull; P.P. Savani University &bull; Presented by: Mr. Rajkumar Sharma</span>
      <span class="mod-tag">{ref} STUDY NOTES</span>
    </div>
    <h1>{html.escape(title)}</h1>
    <p>SEML4212 &ndash; Neural Networks and Deep Learning &bull; {html.escape(meta['section'])} Reference Notes</p>
    <div class="stats-grid">
      <div class="stat-box"><b>SEML4212</b><span>Course Code (4 Cr.)</span></div>
      <div class="stat-box"><b>{meta['hours']:02d} Hours</b><span>Lecture Hours</span></div>
      <div class="stat-box"><b>{meta['weightage_pct']}%</b><span>Exam Weightage</span></div>
      <div class="stat-box"><b>{html.escape(meta['course_outcome'])}</b><span>Mapped COs</span></div>
    </div>
  </div>

  <div class="sec-banner">1. Syllabus Scope &amp; Core Learning Topics</div>
  <div class="card sky">
    <ul>{topics_html}</ul>
  </div>

  <div class="sec-banner teal">2. Reference Curriculum Alignment &amp; Books</div>
  <div class="card emerald">
    <ul>
      <li><strong>RBT Assessment Level:</strong> {html.escape(meta['bloom_taxonomy_level'])}</li>
      <li><strong>Primary Textbook:</strong> <em>Deep Learning</em> &mdash; Ian Goodfellow, Yoshua Bengio, Aaron Courville (MIT Press)</li>
      <li><strong>Reference Book:</strong> <em>Deep Learning with Python</em> &mdash; Fran&ccedil;ois Chollet</li>
      <li><strong>NPTEL Reference:</strong> https://onlinecourses.nptel.ac.in/noc20_cs62/preview</li>
    </ul>
  </div>

  <div class="card">
    <strong>Course Outcomes (SEML4212 / SECE4212):</strong>
    <ul>{cos}</ul>
  </div>
</body>
</html>"""

    html_p = os.path.join(temp_dir, f"_nndl_{ref}.html")
    raw_p = os.path.join(temp_dir, f"_nndl_{ref}_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(doc_html)

    file_url = "file:///" + html_p.replace("\\", "/").lstrip("/")
    subprocess.run(
        [chrome_bin, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={raw_p}", file_url],
        check=True,
    )

    doc = pymupdf.open(raw_p)
    total_p = len(doc)
    with Image.open(wm_png) as wim:
        iw, ih = wim.size

    for idx, page in enumerate(doc):
        rect = page.rect
        wm_w = 340.0
        wm_h = wm_w * (ih / iw)
        wm_rect = fitz_rect = pymupdf.Rect(
            (rect.width - wm_w) / 2.0, (rect.height - wm_h) / 2.0,
            (rect.width + wm_w) / 2.0, (rect.height + wm_h) / 2.0,
        )
        page.insert_image(wm_rect, filename=wm_png, overlay=False)

        y = rect.height - 17
        page.insert_text(
            pymupdf.Point(37, y),
            f"School of Engineering, P.P. Savani University  |  SEML4212: Neural Networks & Deep Learning ({ref})  |  RKS",
            fontname="helv", fontsize=8.0, color=(0.01, 0.41, 0.63),
        )
        lbl = f"Page {idx + 1} of {total_p}"
        lbl_w = pymupdf.get_text_length(lbl, fontname="hebo", fontsize=8.4)
        page.insert_text(
            pymupdf.Point(rect.width - 37 - lbl_w, y),
            lbl, fontname="hebo", fontsize=8.4, color=(0.31, 0.27, 0.90),
        )

    doc.set_toc([[1, f"{ref}: {title}", 1]])
    doc.save(out_pdf, garbage=4, deflate=True)
    doc.close()

    for tmp in (html_p, raw_p):
        if os.path.exists(tmp):
            os.remove(tmp)


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    subj_content = os.path.join(root, "content", "subjects", "SEML4212_Neural_Networks_and_Deep_Learning")
    subj_out = os.path.join(root, "output", "SEML4212_Neural_Networks_and_Deep_Learning")
    temp_dir = os.path.join(root, "temp")

    with open(os.path.join(subj_content, "subject_meta.json"), "r", encoding="utf-8") as f:
        subj_meta = json.load(f)

    wm_png = prepare_faint_watermark(os.path.join(root, "watermark.png"), os.path.join(temp_dir, "watermark_faint.png"), 0.09)
    soelogo = os.path.join(root, "soelogo.png")
    chrome_bin = find_chrome()

    slides_dir = os.path.join(subj_out, "slides")
    pdf_dir = os.path.join(subj_out, "pdf")
    os.makedirs(slides_dir, exist_ok=True)
    os.makedirs(pdf_dir, exist_ok=True)

    mod_root = os.path.join(subj_content, "modules")
    for m_folder in sorted(os.listdir(mod_root)):
        m_path = os.path.join(mod_root, m_folder)
        meta_p = os.path.join(m_path, "meta.json")
        if not os.path.exists(meta_p):
            continue
        with open(meta_p, "r", encoding="utf-8") as f:
            meta = json.load(f)
        base_name = f"{meta['module_ref']} - {meta['module_title']}"
        out_pptx = os.path.join(slides_dir, f"{base_name} - Slides.pptx")
        out_pdf = os.path.join(pdf_dir, f"{base_name} Notes.pdf")
        build_module_pptx(meta, out_pptx, soelogo, wm_png)
        build_module_notes_pdf(meta, subj_meta, out_pdf, temp_dir, wm_png, chrome_bin)
        print(f"Built {meta['module_ref']}: PPTX + A4 Notes PDF")


if __name__ == "__main__":
    main()
