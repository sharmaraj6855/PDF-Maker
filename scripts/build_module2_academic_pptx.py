#!/usr/bin/env python3
"""
Builds a professional, modern academic PowerPoint presentation for Module 2 of
SECE4221 - Artificial Intelligence:
  "Problems, State Space Search and Heuristic Search Techniques"

Strict rules enforced:
  - Cambria is the ONLY font used throughout (theme, titles, headings, body,
    tables, diagrams, Python code, pseudocode, footers, speaker notes).
  - Subtle background watermark from watermark.png on slides.
  - Header logo from soelogo.png on every slide.
  - Clean, editable PowerPoint shapes for all diagrams.
  - Short, student-friendly sentences, real-life examples, verified formulas,
    numerical examples, and tested easy Python code slides.
  - Short faculty speaker notes (2-4 conversational sentences) on every slide.
"""

import os
import re
import subprocess
import sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svg_3d_styler import stylize_svg_3d
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Inches, Pt


# 16:9 Widescreen
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

# Modern Academic Color Palette
NAVY = RGBColor(15, 41, 74)        # #0F294A - Primary / Headings
TEAL = RGBColor(13, 115, 119)      # #0D7377 - Secondary
LIGHT_BLUE_BG = RGBColor(224, 242, 254)   # #E0F2FE - Accent fill
LIGHT_TEAL_BG = RGBColor(204, 251, 241)   # #CCFBF1
LIGHT_AMBER_BG = RGBColor(254, 243, 199)  # #FEF3C7
LIGHT_GREEN_BG = RGBColor(220, 252, 231)  # #DCFCE7
LIGHT_GREY_BG = RGBColor(248, 250, 252)   # #F8FAFC
WHITE = RGBColor(255, 255, 255)
CHARCOAL = RGBColor(30, 41, 59)    # #1E293B - Body text
MUTED = RGBColor(71, 85, 105)
ACCENT_BLUE = RGBColor(2, 132, 199)
GREEN_NODE = RGBColor(21, 128, 61)
AMBER_NODE = RGBColor(180, 83, 9)
RED_ACCENT = RGBColor(185, 28, 28)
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


def enforce_theme_cambria(prs: Presentation):
    """Sets PowerPoint theme majorFont, minorFont, and master buFont strictly to Cambria."""
    master = prs.slide_masters[0]
    theme_part = None
    for rel in master.part.rels.values():
        if "theme" in rel.reltype:
            theme_part = rel.target_part
            break
    if theme_part is not None:
        theme_el = parse_xml(theme_part.blob)
        for tag in ("a:majorFont", "a:minorFont"):
            for font_grp in theme_el.findall(f".//{tag}", {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}):
                for child_tag in ("a:latin", "a:ea", "a:cs"):
                    el = font_grp.find(child_tag, {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"})
                    if el is not None:
                        el.set("typeface", FONT)
        from lxml import etree
        theme_part._blob = etree.tostring(theme_el, xml_declaration=True, encoding="UTF-8", standalone="yes")

    master_el = master._element
    for el in master_el.iter():
        if el.attrib.get("typeface") == "Arial":
            el.set("typeface", FONT)


def set_run(run, text: str, size_pt: float, bold: bool = False, italic: bool = False, color: RGBColor = CHARCOAL):
    run.text = text
    run.font.name = FONT
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color


def add_notes(slide, text: str):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.clear()
    p = tf.paragraphs[0]
    r = p.add_run()
    set_run(r, text, 12.0, color=CHARCOAL)


def no_border(shape):
    shape.line.fill.background()


def set_border(shape, color: RGBColor, width_pt: float = 1.25):
    shape.line.color.rgb = color
    shape.line.width = Pt(width_pt)


def add_card(
    slide,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    fill: RGBColor = WHITE,
    border: RGBColor | None = BORDER_GREY,
    border_pt: float = 1.2,
    radius: float = 0.04,
):
    sh = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in)
    )
    if sh.adjustments:
        sh.adjustments[0] = radius
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if border is None:
        no_border(sh)
    else:
        set_border(sh, border, border_pt)
    sh.shadow.inherit = False
    return sh


def add_text_box(
    slide,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    paragraphs: list,
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    margin_in: float = 0.06,
):
    tb = slide.shapes.add_textbox(Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(margin_in)
    tf.margin_right = Inches(margin_in)
    tf.margin_top = Inches(margin_in)
    tf.margin_bottom = Inches(margin_in)

    for idx, item in enumerate(paragraphs):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        if isinstance(item, tuple):
            txt, sz, bld, col, sp = item
            p.space_after = Pt(sp)
            r = p.add_run()
            set_run(r, txt, sz, bold=bld, color=col)
        elif isinstance(item, dict):
            p.space_after = Pt(item.get("space_after", 6))
            p.alignment = item.get("align", align)
            for seg in item["runs"]:
                r = p.add_run()
                set_run(
                    r,
                    seg[0],
                    seg[1],
                    bold=seg[2] if len(seg) > 2 else False,
                    color=seg[3] if len(seg) > 3 else CHARCOAL,
                    italic=seg[4] if len(seg) > 4 else False,
                )
    return tb


def add_bullet_list(
    slide,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    bullets: list,
    size_pt: float = 21.0,
    space_after: float = 8.0,
):
    tb = slide.shapes.add_textbox(Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)

    for idx, item in enumerate(bullets):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        if isinstance(item, str):
            r = p.add_run()
            set_run(r, "•  " + item, size_pt, bold=False, color=CHARCOAL)
        elif isinstance(item, tuple):
            lead, rest = item
            r1 = p.add_run()
            set_run(r1, "•  " + lead, size_pt, bold=True, color=NAVY)
            if rest:
                r2 = p.add_run()
                set_run(r2, rest, size_pt, bold=False, color=CHARCOAL)
        elif isinstance(item, dict):
            indent = item.get("indent", 0)
            bullet_sym = "    ◦  " if indent else "•  "
            r0 = p.add_run()
            set_run(r0, bullet_sym, size_pt - (1 if indent else 0), bold=True, color=TEAL if indent else NAVY)
            for seg in item["runs"]:
                r = p.add_run()
                set_run(
                    r,
                    seg[0],
                    seg[1] if len(seg) > 1 else size_pt,
                    bold=seg[2] if len(seg) > 2 else False,
                    color=seg[3] if len(seg) > 3 else CHARCOAL,
                )
    return tb


def add_python_code_panel(
    slide,
    code_lines: list[str],
    explain_points: list,
    output_text: str,
    code_size_pt: float = 15.5,
):
    """
    Renders a refined cool navy-teal Python code card (Cambria only, cohesive
    academic syntax highlighting) and a right Explanation + Output card.
    """
    CODE_BG = RGBColor(15, 31, 56)         # #0F1F38 Deep Academic Navy
    CODE_HDR = RGBColor(22, 50, 92)        # #16325C Steel Navy Header
    CODE_BORDER = RGBColor(13, 115, 119)   # #0D7377 Academic Teal Border
    CODE_ACCENT = RGBColor(56, 189, 248)   # #38BDF8 Cool Cyan Accent Line
    SYN_PLAIN = RGBColor(248, 250, 252)    # #F8FAFC Porcelain White
    SYN_KW = RGBColor(165, 180, 252)       # #A5B4FC Cool Periwinkle (Keywords)
    SYN_FUNC = RGBColor(56, 189, 248)      # #38BDF8 Sky Cyan (Functions/Methods)
    SYN_MOD = RGBColor(94, 234, 212)       # #5EEAD4 Seafoam Teal (Modules)
    SYN_STR = RGBColor(253, 230, 138)      # #FDE68A Soft Champagne (Strings)
    SYN_NUM = RGBColor(103, 232, 249)      # #67E8F9 Glacier Aqua (Numbers)
    SYN_CMT = RGBColor(110, 231, 183)      # #6EE7B7 Soft Mint (Comments)
    SYN_PUNCT = RGBColor(125, 211, 252)    # #7DD3FC Ice Blue (Operators/Brackets)
    TERM_HDR = RGBColor(19, 78, 74)        # #134E4A Deep Teal
    TERM_BORDER = RGBColor(13, 148, 136)   # #0D9488 Cool Teal
    TERM_TITLE = RGBColor(153, 246, 228)   # #99F6E4 Soft Aqua
    TERM_TEXT = RGBColor(204, 251, 241)    # #CCFBF1 Ice Teal Output

    # Left Cool Navy-Teal Code Card (radius=0.0 so top header aligns flush)
    add_card(slide, 0.55, 1.38, 7.80, 5.42, fill=CODE_BG, border=CODE_BORDER, border_pt=1.6, radius=0.0)
    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(7.80), Inches(0.38))
    hdr.fill.solid(); hdr.fill.fore_color.rgb = CODE_HDR; no_border(hdr)
    div = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.75), Inches(7.80), Inches(0.025))
    div.fill.solid(); div.fill.fore_color.rgb = CODE_ACCENT; no_border(div)
    tab = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(0.10), Inches(0.38))
    tab.fill.solid(); tab.fill.fore_color.rgb = CODE_ACCENT; no_border(tab)

    add_text_box(
        slide, 0.76, 1.39, 7.42, 0.35,
        [("Python 3  •  Algorithm Implementation (Cambria)", 14.5, True, RGBColor(186, 230, 253), 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.02,
    )

    # Auto-fit code font slightly if needed so all lines stay well inside the dark panel
    effective_pt = min(code_size_pt, 13.5) if len(code_lines) >= 18 else min(code_size_pt, 14.2)

    tb = slide.shapes.add_textbox(Inches(0.72), Inches(1.83), Inches(7.48), Inches(4.90))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.02)

    keywords = {"from", "import", "def", "while", "for", "in", "if", "return", "is", "None", "not", "and", "or"}
    modules = {"collections", "heapq"}
    token_re = re.compile(r'(#.*$|"(?:\\.|[^"])*"|\'(?:\\.|[^\'])*\'|\b[A-Za-z_][A-Za-z0-9_]*\b|\b\d+\b)')

    def add_gap_runs(p, chunk: str):
        for part in re.findall(r'\s+|\S+', chunk):
            col = SYN_PLAIN if part.isspace() else SYN_PUNCT
            set_run(p.add_run(), part, effective_pt, color=col)

    for idx, line in enumerate(code_lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        if not line.strip():
            p.space_after = Pt(0.5)
            set_run(p.add_run(), " ", 6.0, color=SYN_PLAIN)
            continue
        p.space_after = Pt(1.0)
        pos = 0
        for m in token_re.finditer(line):
            if m.start() > pos:
                add_gap_runs(p, line[pos:m.start()])
            tok = m.group(0)
            if tok.startswith("#"):
                set_run(p.add_run(), tok, effective_pt, italic=True, color=SYN_CMT)
            elif tok.startswith(("'", '"')):
                set_run(p.add_run(), tok, effective_pt, color=SYN_STR)
            elif tok.isdigit():
                set_run(p.add_run(), tok, effective_pt, bold=True, color=SYN_NUM)
            elif tok in keywords:
                set_run(p.add_run(), tok, effective_pt, bold=True, color=SYN_KW)
            elif tok in modules:
                set_run(p.add_run(), tok, effective_pt, bold=True, color=SYN_MOD)
            elif m.end() < len(line) and line[m.end()] == "(":
                set_run(p.add_run(), tok, effective_pt, bold=True, color=SYN_FUNC)
            else:
                set_run(p.add_run(), tok, effective_pt, color=SYN_PLAIN)
            pos = m.end()
        if pos < len(line):
            add_gap_runs(p, line[pos:])

    # Right Top: Easy Explanation Card
    add_card(slide, 8.52, 1.38, 4.26, 3.32, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
    add_text_box(slide, 8.68, 1.48, 3.94, 0.42, [("How This Code Works", 20, True, NAVY, 0)])
    add_bullet_list(slide, 8.65, 1.95, 4.00, 2.65, explain_points, size_pt=17.5, space_after=7)

    # Right Bottom: Cool Teal Terminal Output Card
    add_card(slide, 8.52, 4.86, 4.26, 1.94, fill=CODE_BG, border=TERM_BORDER, border_pt=1.6, radius=0.0)
    ohdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.52), Inches(4.86), Inches(4.26), Inches(0.38))
    ohdr.fill.solid(); ohdr.fill.fore_color.rgb = TERM_HDR; no_border(ohdr)
    add_text_box(
        slide, 8.68, 4.88, 3.94, 0.34,
        [("Verified Python Output", 16.5, True, TERM_TITLE, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.02,
    )
    add_text_box(slide, 8.68, 5.30, 3.94, 1.42, [(output_text, 16.5, True, TERM_TEXT, 0)], valign=MSO_ANCHOR.MIDDLE)


def add_styled_table(
    slide,
    rows_data: list[list[str]],
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    col_widths_in: list[float] | None = None,
    font_size: float = 18.0,
    header_fill: RGBColor = NAVY,
):
    nrows = len(rows_data)
    ncols = len(rows_data[0])
    shape = slide.shapes.add_table(
        nrows, ncols, Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in)
    )
    tbl = shape.table
    if col_widths_in:
        for i, w in enumerate(col_widths_in):
            tbl.columns[i].width = Inches(w)

    for r_i, row_vals in enumerate(rows_data):
        for c_i, val in enumerate(row_vals):
            cell = tbl.cell(r_i, c_i)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r_i == 0:
                cell.fill.fore_color.rgb = header_fill
            else:
                cell.fill.fore_color.rgb = LIGHT_GREY_BG if (r_i % 2 == 1) else WHITE

            tf = cell.text_frame
            tf.word_wrap = True
            tf.margin_left = Inches(0.10)
            tf.margin_right = Inches(0.10)
            tf.margin_top = Inches(0.05)
            tf.margin_bottom = Inches(0.05)
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            r = p.add_run()
            set_run(
                r,
                val,
                size_pt=font_size + (1 if r_i == 0 else 0),
                bold=(r_i == 0 or c_i == 0),
                color=WHITE if r_i == 0 else CHARCOAL,
            )
    return shape


def add_node_circle(
    slide,
    cx_in: float,
    cy_in: float,
    diam_in: float,
    label: str,
    fill: RGBColor = NAVY,
    border: RGBColor = NAVY,
    text_color: RGBColor = WHITE,
    font_size: float = 18.0,
):
    sh = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(cx_in - diam_in / 2),
        Inches(cy_in - diam_in / 2),
        Inches(diam_in),
        Inches(diam_in),
    )
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    set_border(sh, border, 1.8)
    sh.shadow.inherit = False
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    set_run(r, label, font_size, bold=True, color=text_color)
    return sh


def add_line(slide, x1_in: float, y1_in: float, x2_in: float, y2_in: float, color: RGBColor = MUTED, width_pt: float = 2.0, arrow_end: bool = False):
    conn = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT,
        Inches(x1_in), Inches(y1_in), Inches(x2_in), Inches(y2_in)
    )
    conn.line.color.rgb = color
    conn.line.width = Pt(width_pt)
    if arrow_end:
        ln = conn.line._get_or_add_ln()
        ln.append(parse_xml(f'<a:tailEnd {nsdecls("a")} type="triangle" w="med" len="med"/>'))
    return conn


def apply_slide_chrome(
    slide,
    slide_num: int,
    total_slides: int,
    title_text: str,
    section_badge: str,
    soelogo_path: str,
    watermark_faint_path: str,
    title_size: float = 31.0,
):
    """Applies white background, faint watermark.png, header soelogo.png, title, accent bars & Cambria footer."""
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE

    # Subtle centered watermark behind content
    slide.shapes.add_picture(
        watermark_faint_path,
        Inches(4.36), Inches(1.78), width=Inches(4.60), height=Inches(4.22)
    )

    # Top thin navy stripe
    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, Inches(0.08))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = NAVY
    no_border(top_bar)

    # Top-right School of Engineering / PPSU Logo
    slide.shapes.add_picture(soelogo_path, Inches(10.05), Inches(0.14), width=Inches(2.95))

    # Section Pill above Title
    pill = add_card(slide, 0.55, 0.16, 4.20, 0.28, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=0.8, radius=0.45)
    ptf = pill.text_frame
    ptf.margin_left = ptf.margin_right = ptf.margin_top = ptf.margin_bottom = 0
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pr = pp.add_run()
    set_run(pr, section_badge, 12.0, bold=True, color=NAVY)

    # Slide Title (30-34 pt Cambria)
    add_text_box(
        slide, 0.50, 0.45, 9.45, 0.65,
        [(title_text, title_size, True, NAVY, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.04
    )

    # Header Divider Line (Navy + Teal)
    div1 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.13), Inches(8.80), Inches(0.035))
    div1.fill.solid()
    div1.fill.fore_color.rgb = NAVY
    no_border(div1)
    div2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.35), Inches(1.13), Inches(3.43), Inches(0.035))
    div2.fill.solid()
    div2.fill.fore_color.rgb = TEAL
    no_border(div2)

    # Footer Divider + Footer Text (11-12 pt Cambria)
    fline = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(7.04), Inches(12.23), Inches(0.018))
    fline.fill.solid()
    fline.fill.fore_color.rgb = BORDER_GREY
    no_border(fline)

    add_text_box(
        slide, 0.55, 7.08, 10.1, 0.32,
        [("School of Engineering, P P Savani University  |  SECE4221 – Artificial Intelligence (Module 2)  |  RKS", 11.5, False, MUTED, 0)],
        margin_in=0.02
    )
    add_text_box(
        slide, 10.7, 7.08, 2.08, 0.32,
        [(f"Slide {slide_num} of {total_slides}", 11.5, True, NAVY, 0)],
        align=PP_ALIGN.RIGHT, margin_in=0.02
    )


def build_hill_climbing_svg_and_png(root: str, temp_dir: str) -> str:
    """Generates clean Cambria-font SVG for Hill Climbing curve & renders crisp high-DPI PNG."""
    svg_dir = os.path.join(root, "assets", "diagrams", "module_02")
    os.makedirs(svg_dir, exist_ok=True)
    svg_path = os.path.join(svg_dir, "hill_climbing_landscape.svg")
    png_path = os.path.join(temp_dir, "hc_curve_cambria.png")

    svg_markup = """<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="620" viewBox="0 0 1400 620" font-family="Cambria, serif">
  <rect width="1400" height="620" fill="#FFFFFF"/>
  <g stroke="#E2E8F0" stroke-width="1.5">
    <line x1="110" y1="120" x2="1320" y2="120"/>
    <line x1="110" y1="220" x2="1320" y2="220"/>
    <line x1="110" y1="320" x2="1320" y2="320"/>
    <line x1="110" y1="420" x2="1320" y2="420"/>
  </g>
  <path d="M 120 500 C 200 490, 270 280, 360 280 C 440 280, 480 410, 560 410 C 630 410, 670 270, 730 270 L 820 270 C 865 270, 910 95, 975 95 C 1045 95, 1085 370, 1150 370 L 1300 370 L 1300 520 L 120 520 Z"
        fill="#E0F2FE" opacity="0.65"/>
  <path d="M 120 500 C 200 490, 270 280, 360 280 C 440 280, 480 410, 560 410 C 630 410, 670 270, 730 270 L 820 270 C 865 270, 910 95, 975 95 C 1045 95, 1085 370, 1150 370 L 1300 370"
        fill="none" stroke="#0F294A" stroke-width="6" stroke-linecap="round"/>
  <defs>
    <marker id="ax" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F294A"/>
    </marker>
  </defs>
  <line x1="110" y1="520" x2="1340" y2="520" stroke="#0F294A" stroke-width="4" marker-end="url(#ax)"/>
  <line x1="110" y1="520" x2="110" y2="45" stroke="#0F294A" stroke-width="4" marker-end="url(#ax)"/>
  <text x="720" y="575" text-anchor="middle" fill="#0F294A" font-size="28" font-weight="bold">State Space (Possible Solutions)</text>
  <text x="48" y="290" text-anchor="middle" fill="#0F294A" font-size="28" font-weight="bold" transform="rotate(-90 48 290)">Objective Value h(n)</text>

  <circle cx="242" cy="390" r="12" fill="#0284C7" stroke="#FFFFFF" stroke-width="3"/>
  <line x1="255" y1="365" x2="288" y2="320" stroke="#0284C7" stroke-width="4" marker-end="url(#ax)"/>
  <circle cx="360" cy="280" r="11" fill="#B91C1C" stroke="#FFFFFF" stroke-width="3"/>
  <line x1="360" y1="266" x2="360" y2="215" stroke="#B91C1C" stroke-width="3"/>
  <circle cx="775" cy="270" r="11" fill="#B45309" stroke="#FFFFFF" stroke-width="3"/>
  <line x1="775" y1="256" x2="775" y2="215" stroke="#B45309" stroke-width="3"/>
  <circle cx="975" cy="95" r="13" fill="#15803D" stroke="#FFFFFF" stroke-width="3"/>
  <line x1="975" y1="80" x2="975" y2="48" stroke="#15803D" stroke-width="3"/>
  <circle cx="1225" cy="370" r="11" fill="#0D7377" stroke="#FFFFFF" stroke-width="3"/>
  <line x1="1225" y1="356" x2="1225" y2="305" stroke="#0D7377" stroke-width="3"/>
</svg>"""

    svg_markup = stylize_svg_3d(svg_markup)
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_markup)

    html_tmp = os.path.join(temp_dir, "_hc_svg.html")
    raw_png = os.path.join(temp_dir, "_hc_raw.png")
    with open(html_tmp, "w", encoding="utf-8") as f:
        f.write(f"<!DOCTYPE html><html><body style='margin:0;padding:0;overflow:hidden;'>{svg_markup}</body></html>")

    chrome_bin = find_chrome()
    file_url = "file:///" + html_tmp.replace("\\", "/").lstrip("/")
    subprocess.run(
        [
            chrome_bin,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--window-size=1400,620",
            f"--screenshot={raw_png}",
            file_url,
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    img = Image.open(raw_png).crop((0, 0, 1400, 620))
    img.save(png_path)
    return png_path


def build_presentation():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    temp_dir = os.path.join(root, "temp")
    os.makedirs(temp_dir, exist_ok=True)

    soelogo_path = os.path.join(root, "soelogo.png")
    watermark_faint_path = os.path.join(temp_dir, "watermark_faint.png")
    hc_png = build_hill_climbing_svg_and_png(root, temp_dir)

    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    enforce_theme_cambria(prs)

    blank = prs.slide_layouts[6]
    TOTAL_SLIDES = 44
    slides = [prs.slides.add_slide(blank) for _ in range(TOTAL_SLIDES)]

    cursor = [0]
    section_starts = {}

    def next_slide(title: str | None = None, badge: str | None = None, tsize: float = 31.0, mark_section: str | None = None):
        idx = cursor[0]
        cursor[0] += 1
        sl = slides[idx]
        if mark_section:
            section_starts[mark_section] = (idx, sl)
        if title and badge:
            apply_slide_chrome(
                sl, idx + 1, TOTAL_SLIDES, title, badge,
                soelogo_path, watermark_faint_path, title_size=tsize
            )
        return sl

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s0 = next_slide()
    s0.background.fill.solid()
    s0.background.fill.fore_color.rgb = WHITE
    s0.shapes.add_picture(watermark_faint_path, Inches(4.36), Inches(1.65), width=Inches(4.60), height=Inches(4.22))

    band1 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.42), SLIDE_H)
    band1.fill.solid(); band1.fill.fore_color.rgb = NAVY; no_border(band1)
    band2 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.42), Inches(0), Inches(0.14), SLIDE_H)
    band2.fill.solid(); band2.fill.fore_color.rgb = TEAL; no_border(band2)

    s0.shapes.add_picture(soelogo_path, Inches(8.85), Inches(0.35), width=Inches(3.95))

    pill = add_card(s0, 0.95, 1.35, 4.7, 0.44, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.2, radius=0.45)
    ptf = pill.text_frame; ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
    set_run(pp.add_run(), "SECE4221  •  ARTIFICIAL INTELLIGENCE", 15, bold=True, color=NAVY)

    add_text_box(
        s0, 0.95, 2.05, 11.6, 1.75,
        [
            ("Module 2: Problems, State Space Search and Heuristic Search Techniques", 34, True, NAVY, 12),
            ("8th Semester / 4th Year Computer Science & Engineering", 22, False, TEAL, 6),
        ],
    )

    info_cards = [
        ("Course", "Artificial Intelligence (SECE4221)"),
        ("Department", "Computer Science & Engineering"),
        ("Duration & Weightage", "07 Hours  •  15% Syllabus Weightage"),
    ]
    for ci, (k, v) in enumerate(info_cards):
        cx = 0.95 + ci * 3.95
        add_card(s0, cx, 4.45, 3.70, 1.20, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0)
        bar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(4.45), Inches(3.70), Inches(0.08))
        bar.fill.solid(); bar.fill.fore_color.rgb = TEAL if ci == 1 else NAVY; no_border(bar)
        add_text_box(s0, cx + 0.14, 4.62, 3.42, 0.95, [
            (k, 16, True, TEAL, 4),
            (v, 18, True, NAVY, 0),
        ])

    # Presenter Block (Professional single-label attribution on front page)
    add_card(s0, 0.95, 5.84, 5.55, 0.54, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0, radius=0.04)
    pbar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(5.84), Inches(0.09), Inches(0.54))
    pbar.fill.solid(); pbar.fill.fore_color.rgb = TEAL; no_border(pbar)
    add_text_box(
        s0, 1.16, 5.86, 5.25, 0.50,
        [{"space_after": 0, "runs": [
            ("Presented by:  ", 16.5, True, TEAL),
            ("Mr. Rajkumar Sharma", 18.5, True, NAVY),
        ]}],
        valign=MSO_ANCHOR.MIDDLE,
        margin_in=0.02,
    )

    add_text_box(
        s0, 0.95, 6.60, 11.5, 0.45,
        [("School of Engineering  |  P P Savani University", 14, True, MUTED, 0)]
    )
    add_notes(s0, "Welcome students to Module 2 of Artificial Intelligence. In Module 1 we learned what AI is; today we learn how AI solves problems using search techniques and Python code.")

    # =========================================================================
    # SLIDE 2: TABLE OF CONTENTS (populated at end once section indices are known)
    # =========================================================================
    toc_slide = next_slide("Table of Contents", "MODULE 2 ROADMAP")

    # =========================================================================
    # PART A: INTRODUCTION TO PROBLEM SOLVING IN AI
    # =========================================================================
    sl = next_slide("What is Problem Solving in AI?", "PART A: PROBLEM SOLVING IN AI", mark_section="PartA")
    add_card(sl, 0.55, 1.38, 12.23, 1.25, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE)
    add_text_box(sl, 0.75, 1.50, 11.8, 1.00, [
        ("Definition: Problem solving in AI means finding a valid sequence of actions that takes an intelligent agent from a starting state to a desired goal state.", 22, True, NAVY, 0)
    ], valign=MSO_ANCHOR.MIDDLE)
    add_bullet_list(sl, 0.55, 2.88, 12.23, 3.85, [
        ("How humans solve problems: ", "We think about our current situation, list possible moves, and choose steps toward our goal."),
        ("How AI solves problems: ", "An AI agent checks states and actions systematically using clear rules."),
        ("Goal-Based Agent: ", "Instead of reacting blindly, the agent plans ahead before acting."),
        ("Real-Life Example: ", "Planning a road trip from Surat to PPSU Campus using Google Maps."),
    ], size_pt=21.5, space_after=12)
    add_notes(sl, "Ask students how they decide a route when going to a new place. Explain that AI does the exact same thing: it starts from a current state, tests possible moves, and finds a path to the goal.")

    sl = next_slide("What is Search in AI?", "PART A: PROBLEM SOLVING IN AI")
    add_card(sl, 0.55, 1.38, 12.23, 1.20, fill=LIGHT_TEAL_BG, border=TEAL)
    add_text_box(sl, 0.75, 1.48, 11.8, 1.00, [
        ("Search is the step-by-step process of exploring possible states and actions to discover a path from the Initial State to the Goal State.", 22, True, NAVY, 0)
    ], valign=MSO_ANCHOR.MIDDLE)
    add_bullet_list(sl, 0.55, 2.82, 12.23, 3.95, [
        ("Why is Search needed? ", "Most AI problems do not have a direct one-line formula; the machine must try options."),
        ("Search Space: ", "The collection of all possible moves and intermediate situations."),
        ("Solution: ", "A path (sequence of actions) that successfully reaches a Goal State."),
        ("Optimal Solution: ", "The best solution that has the lowest total path cost (shortest time or distance)."),
        ("Real-Life Examples: ", "GPS route finding, Chess move planning, and solving a Rubik's Cube."),
    ], size_pt=21.0, space_after=11)
    add_notes(sl, "Clarify the difference between any valid solution and an optimal solution. Reaching PPSU in 2 hours works, but reaching in 45 minutes via the shortest highway is the optimal solution.")

    sl = next_slide("What is State Space Search?", "PART A: PROBLEM SOLVING IN AI")
    add_bullet_list(sl, 0.55, 1.42, 7.15, 5.20, [
        ("State: ", "A complete snapshot of the problem at one specific moment."),
        ("State Space: ", "The set of ALL possible states reachable from the initial state by applying valid actions."),
        ("State Space Search: ", "Exploring the state space graph to find a path from Start to Goal."),
        ("Graph Representation: ", "Each Node is a state, and each Edge (arrow) is a valid action."),
        ("Real-Life Analogy: ", "Think of a metro rail map: stations are States, and railway tracks are Actions."),
    ], size_pt=21.0, space_after=12)
    add_card(sl, 8.00, 1.55, 4.78, 4.85, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 8.15, 1.70, 4.48, 0.50, [("Simple State Transition", 22, True, NAVY, 0)], align=PP_ALIGN.CENTER)
    add_node_circle(sl, 10.39, 2.75, 1.05, "Start\nState", fill=NAVY, border=NAVY, font_size=17)
    add_line(sl, 10.39, 3.28, 10.39, 3.92, color=TEAL, width_pt=3.0, arrow_end=True)
    add_text_box(sl, 10.55, 3.38, 1.8, 0.45, [("Action", 17, True, TEAL, 0)])
    add_node_circle(sl, 10.39, 4.45, 1.05, "Next\nState", fill=TEAL, border=TEAL, font_size=17)
    add_line(sl, 10.39, 4.98, 10.39, 5.48, color=GREEN_NODE, width_pt=3.0, arrow_end=True)
    add_node_circle(sl, 10.39, 5.95, 0.90, "Goal", fill=GREEN_NODE, border=GREEN_NODE, font_size=18)
    add_notes(sl, "Use the metro map analogy so students visualize states as locations and actions as transitions. State space search is simply walking through this graph until we hit the goal node.")

    sl = next_slide("Components of a State Space Problem", "PART A: PROBLEM SOLVING IN AI")
    add_text_box(sl, 0.55, 1.28, 12.23, 0.55, [
        ("Every state space problem is formally defined using 5 standard components:", 21, False, CHARCOAL, 0)
    ])
    add_styled_table(
        sl,
        [
            ["Component", "Meaning in Simple Words", "GPS Navigation Example"],
            ["1. Initial State", "Where the agent starts before taking any action.", "Car is at Surat Railway Station."],
            ["2. Actions (Operators)", "Set of all legal moves available from a state.", "Turn Left, Go Straight, Take NH-48."],
            ["3. Transition Model", "Describes the new state after taking an action.", "Taking NH-48 moves car to Kamrej."],
            ["4. Goal Test", "Condition that checks if the goal is reached.", "Is current location == PPSU Campus?"],
            ["5. Path Cost", "Numerical cost assigned to a path of actions.", "Distance = 47 km  (or Time = 50 mins)."],
        ],
        left_in=0.55, top_in=1.90, width_in=12.23, height_in=4.85,
        col_widths_in=[2.9, 4.83, 4.50], font_size=18.0
    )
    add_notes(sl, "Tell students these five components appear in exams very frequently. Walk through each row using the familiar Surat to PPSU campus travel example.")

    sl = next_slide("Water Jug Problem", "PART A: PROBLEM SOLVING IN AI")
    add_bullet_list(sl, 0.55, 1.40, 7.25, 5.35, [
        ("Problem Statement: ", "We have two unmarked jugs of capacities 4 litres and 3 litres, plus an unlimited water supply."),
        ("Goal: ", "Measure exactly 2 litres of water in the 4-litre jug."),
        ("State Representation: ", "(x, y), where x = water in 4L jug (0 to 4) and y = water in 3L jug (0 to 3)."),
        ("Initial State: ", "(0, 0) — both jugs are initially empty."),
        ("Goal State: ", "(2, y) — 4L jug has 2 litres (y can be any value)."),
        ("Allowed Rules: ", "Fill a jug completely, Empty a jug, or Pour water from one jug into the other."),
    ], size_pt=20.0, space_after=10)
    add_card(sl, 8.05, 1.45, 4.73, 5.20, fill=LIGHT_GREY_BG, border=BORDER_GREY)
    add_text_box(sl, 8.20, 1.58, 4.43, 0.45, [("Unmarked Water Jugs", 21, True, NAVY, 0)], align=PP_ALIGN.CENTER)
    j4_outer = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.65), Inches(2.35), Inches(1.35), Inches(2.70))
    j4_outer.fill.solid(); j4_outer.fill.fore_color.rgb = WHITE; set_border(j4_outer, NAVY, 2.5)
    j4_water = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.67), Inches(3.70), Inches(1.31), Inches(1.33))
    j4_water.fill.solid(); j4_water.fill.fore_color.rgb = LIGHT_BLUE_BG; no_border(j4_water)
    add_text_box(sl, 8.65, 3.95, 1.35, 0.70, [("2 Litres\n(Goal)", 17, True, NAVY, 0)], align=PP_ALIGN.CENTER)
    add_text_box(sl, 8.50, 5.15, 1.65, 0.50, [("4-Litre Jug (x)", 18, True, NAVY, 0)], align=PP_ALIGN.CENTER)
    j3_outer = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.75), Inches(3.00), Inches(1.20), Inches(2.05))
    j3_outer.fill.solid(); j3_outer.fill.fore_color.rgb = WHITE; set_border(j3_outer, TEAL, 2.5)
    j3_water = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.77), Inches(3.02), Inches(1.16), Inches(2.01))
    j3_water.fill.solid(); j3_water.fill.fore_color.rgb = LIGHT_TEAL_BG; no_border(j3_water)
    add_text_box(sl, 10.75, 3.65, 1.20, 0.65, [("Max 3L", 17, True, TEAL, 0)], align=PP_ALIGN.CENTER)
    add_text_box(sl, 10.50, 5.15, 1.70, 0.50, [("3-Litre Jug (y)", 18, True, TEAL, 0)], align=PP_ALIGN.CENTER)
    add_text_box(sl, 8.20, 5.80, 4.43, 0.65, [("State = (x, y)  |  Target = (2, 0)", 18, True, GREEN_NODE, 0)], align=PP_ALIGN.CENTER)
    add_notes(sl, "Explain why there are no measuring lines on the jugs: we can only fill a jug to the brim, empty it completely, or pour until the other jug is full. Ask students to guess how to reach 2 litres.")

    sl = next_slide("Water Jug Problem Solution", "PART A: PROBLEM SOLVING IN AI")
    add_text_box(sl, 0.55, 1.25, 12.23, 0.45, [
        ("Valid sequence of states from (0, 0) to reach exactly 2 litres in the 4-litre jug:", 20, False, CHARCOAL, 0)
    ])
    jug_steps = [
        ("(0, 0)", "Start\nBoth empty", LIGHT_GREY_BG, NAVY),
        ("(0, 3)", "Fill 3L jug\nfrom tap", LIGHT_BLUE_BG, NAVY),
        ("(3, 0)", "Pour 3L\ninto 4L jug", LIGHT_BLUE_BG, NAVY),
        ("(3, 3)", "Fill 3L jug\nagain", LIGHT_BLUE_BG, NAVY),
        ("(4, 2)", "Pour 3L->4L\n(1L fits, 2L left)", LIGHT_AMBER_BG, AMBER_NODE),
        ("(0, 2)", "Empty 4L jug\ncompletely", LIGHT_AMBER_BG, AMBER_NODE),
        ("(2, 0)", "GOAL! Pour\n2L into 4L jug", LIGHT_GREEN_BG, GREEN_NODE),
    ]
    for idx in range(4):
        st, desc, bgc, bdc = jug_steps[idx]
        lx = 0.60 + idx * 3.15
        add_card(sl, lx, 1.85, 2.55, 1.45, fill=bgc, border=bdc, border_pt=1.6)
        add_text_box(sl, lx + 0.1, 1.93, 2.35, 1.30, [(f"Step {idx}: {st}", 21, True, bdc, 4), (desc, 17, False, CHARCOAL, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        if idx < 3:
            add_line(sl, lx + 2.58, 2.57, lx + 3.12, 2.57, color=TEAL, width_pt=2.5, arrow_end=True)
    add_line(sl, 11.32, 3.32, 11.32, 3.72, color=TEAL, width_pt=2.5)
    add_line(sl, 11.32, 3.72, 2.20, 3.72, color=TEAL, width_pt=2.5)
    add_line(sl, 2.20, 3.72, 2.20, 4.05, color=TEAL, width_pt=2.5, arrow_end=True)
    for j, idx in enumerate(range(4, 7)):
        st, desc, bgc, bdc = jug_steps[idx]
        lx = 0.90 + j * 4.05
        add_card(sl, lx, 4.08, 3.25, 1.50, fill=bgc, border=bdc, border_pt=1.8)
        add_text_box(sl, lx + 0.1, 4.16, 3.05, 1.34, [(f"Step {idx}: {st}", 21, True, bdc, 4), (desc, 17, False, CHARCOAL, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        if j < 2:
            add_line(sl, lx + 3.28, 4.83, lx + 4.02, 4.83, color=GREEN_NODE, width_pt=2.5, arrow_end=True)
    add_card(sl, 0.55, 5.88, 12.23, 0.90, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_text_box(sl, 0.75, 5.95, 11.8, 0.75, [
        ("Final Path:  (0, 0) → (0, 3) → (3, 0) → (3, 3) → (4, 2) → (0, 2) → (2, 0)   [Total: 6 steps]", 21, True, GREEN_NODE, 0)
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_notes(sl, "Walk slowly through Step 4: the 4-litre jug already holds 3 litres, so only 1 more litre fits from the 3-litre jug, leaving exactly 2 litres behind. After emptying the 4-litre jug, we pour those 2 litres in.")

    # NEW PYTHON CODE SLIDE: Water Jug Problem
    sl = next_slide("Water Jug Problem: Easy Python Code", "PART A: PROBLEM SOLVING IN AI")
    add_python_code_panel(
        sl,
        [
            "from collections import deque",
            "",
            "def water_jug(cap1=4, cap2=3, goal=2):",
            "    q = deque([((0, 0), [(0, 0)])])  # (state, path)",
            "    visited = {(0, 0)}",
            "    while q:",
            "        (x, y), path = q.popleft()",
            "        if x == goal: return path",
            "        moves = [",
            "            (x, cap2), (cap1, y), (0, y), (x, 0),",
            "            (x + min(y, cap1 - x), y - min(y, cap1 - x)),",
            "            (x - min(x, cap2 - y), y + min(x, cap2 - y)),",
            "        ]",
            "        for nxt in moves:",
            "            if nxt not in visited:",
            "                visited.add(nxt)",
            "                q.append((nxt, path + [nxt]))",
            "",
            "print(water_jug())",
        ],
        [
            ("Queue (deque): ", "Explores shortest steps first using BFS."),
            ("visited set: ", "Prevents repeating old (x, y) states."),
            ("6 moves list: ", "Fill, empty, and pour between both jugs."),
            ("Goal check: ", "Stops as soon as x == 2 litres!"),
        ],
        "[(0, 0), (0, 3), (3, 0), (3, 3),\n (4, 2), (0, 2), (2, 0)]",
        code_size_pt=14.5,
    )
    add_notes(sl, "Show students how easy it is to code the Water Jug problem in 16 lines of Python. Each tuple (x, y) is a state, moves generates all 6 transitions, and deque finds the shortest 6-step path.")

    sl = next_slide("State Space Search Tree", "PART A: PROBLEM SOLVING IN AI")
    add_text_box(sl, 0.55, 1.25, 5.30, 5.45, [
        ("Key Tree Terminology:", 24, True, NAVY, 10),
        ("• Root Node: The starting Initial State (Top node).", 20, False, CHARCOAL, 8),
        ("• Parent Node: A node that generates new states.", 20, False, CHARCOAL, 8),
        ("• Child Node: A state produced by applying an action to a parent.", 20, False, CHARCOAL, 8),
        ("• Leaf Node: A node with no children (dead end or goal).", 20, False, CHARCOAL, 8),
        ("• Goal Node: The target state we want to find.", 20, True, GREEN_NODE, 0),
    ])
    add_card(sl, 6.00, 1.35, 6.78, 5.45, fill=LIGHT_GREY_BG, border=BORDER_GREY)
    add_line(sl, 9.35, 2.20, 7.80, 3.50, color=NAVY, width_pt=2.2)
    add_line(sl, 9.35, 2.20, 10.90, 3.50, color=NAVY, width_pt=2.2)
    add_line(sl, 7.80, 3.50, 6.95, 5.05, color=TEAL, width_pt=2.2)
    add_line(sl, 7.80, 3.50, 8.65, 5.05, color=TEAL, width_pt=2.2)
    add_line(sl, 10.90, 3.50, 10.15, 5.05, color=TEAL, width_pt=2.2)
    add_line(sl, 10.90, 3.50, 11.75, 5.05, color=GREEN_NODE, width_pt=3.0)
    add_node_circle(sl, 9.35, 2.20, 0.85, "S", fill=NAVY, border=NAVY, font_size=20)
    add_node_circle(sl, 7.80, 3.50, 0.85, "A", fill=TEAL, border=TEAL, font_size=20)
    add_node_circle(sl, 10.90, 3.50, 0.85, "B", fill=TEAL, border=TEAL, font_size=20)
    add_node_circle(sl, 6.95, 5.05, 0.80, "C", fill=ACCENT_BLUE, border=NAVY, font_size=19)
    add_node_circle(sl, 8.65, 5.05, 0.80, "D", fill=ACCENT_BLUE, border=NAVY, font_size=19)
    add_node_circle(sl, 10.15, 5.05, 0.80, "E", fill=ACCENT_BLUE, border=NAVY, font_size=19)
    add_node_circle(sl, 11.75, 5.05, 0.85, "G", fill=GREEN_NODE, border=GREEN_NODE, font_size=20)
    add_text_box(sl, 9.85, 1.95, 2.3, 0.45, [("← Root Node", 18, True, NAVY, 0)])
    add_text_box(sl, 6.10, 3.25, 1.35, 0.55, [("Parent →", 18, True, TEAL, 0)])
    add_text_box(sl, 11.40, 3.25, 1.30, 0.55, [("← Child", 18, True, TEAL, 0)])
    add_text_box(sl, 6.20, 5.55, 2.6, 0.45, [("Leaf Nodes (C, D, E)", 17, True, NAVY, 0)])
    add_text_box(sl, 10.75, 5.55, 1.95, 0.45, [("Goal Node (G)", 18, True, GREEN_NODE, 0)])
    add_notes(sl, "Point to each label on the tree: S is the Root, A and B are children of S and parents of the bottom row, C/D/E are leaf nodes, and G is our Goal node.")

    sl = next_slide("Problem Formulation in AI", "PART A: PROBLEM SOLVING IN AI")
    add_text_box(sl, 0.55, 1.25, 12.23, 0.50, [
        ("Problem formulation means converting a real-world task into a clean state space model before running search.", 20, False, CHARCOAL, 0)
    ])
    add_bullet_list(sl, 0.55, 1.88, 6.75, 4.90, [
        ("Example: The 8-Puzzle Problem", ""),
        ("States: ", "Positions of tiles 1–8 and the empty blank space on a 3×3 grid."),
        ("Initial State: ", "Any shuffled board configuration."),
        ("Actions: ", "Slide blank tile Up, Down, Left, or Right."),
        ("Goal Test: ", "Check if tiles match 1 to 8 in order."),
        ("Path Cost: ", "1 unit for each tile movement."),
    ], size_pt=20.0, space_after=10)
    add_styled_table(sl, [["Start", "State", ""], ["7", "2", "4"], ["5", " ", "6"], ["8", "3", "1"]], 7.65, 2.15, 2.25, 2.35, font_size=19, header_fill=AMBER_NODE)
    add_styled_table(sl, [["Goal", "State", ""], ["1", "2", "3"], ["4", "5", "6"], ["7", "8", " "]], 10.35, 2.15, 2.25, 2.35, font_size=19, header_fill=GREEN_NODE)
    add_line(sl, 9.95, 3.30, 10.30, 3.30, color=NAVY, width_pt=3.0, arrow_end=True)
    add_text_box(sl, 7.65, 4.80, 4.95, 0.90, [("Good formulation removes unnecessary details so search runs faster.", 19, True, TEAL, 0)], align=PP_ALIGN.CENTER)
    add_notes(sl, "Explain that we ignore tile color or material in the 8-puzzle and only keep the 3x3 positions. That simplification is called abstraction and makes problem formulation clean.")

    # =========================================================================
    # PART B: PRODUCTION SYSTEMS
    # =========================================================================
    sl = next_slide("What is a Production System?", "PART B: PRODUCTION SYSTEMS", mark_section="PartB")
    add_card(sl, 0.55, 1.38, 12.23, 1.25, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE)
    add_text_box(sl, 0.75, 1.48, 11.8, 1.05, [
        ("A Production System is a rule-based AI architecture that solves problems using a set of IF–THEN rules, a working memory, and a control strategy.", 22, True, NAVY, 0)
    ], valign=MSO_ANCHOR.MIDDLE)
    add_bullet_list(sl, 0.55, 2.85, 12.23, 3.90, [
        ("Why use Production Systems? ", "They separate domain knowledge (rules) from the decision logic (control)."),
        ("Easy to Read & Update: ", "We can add, edit, or delete rules without rewriting the entire program."),
        ("Real-Life Example 1 (AC Controller): ", "IF Room Temperature > 26°C  THEN  Turn ON Cooling."),
        ("Real-Life Example 2 (Traffic Light): ", "IF Emergency Vehicle Detected  THEN  Turn Signal Green."),
    ], size_pt=21.5, space_after=12)
    add_notes(sl, "Introduce production systems as simple IF-THEN rule engines. Give the classroom AC example: the rule only fires when the temperature condition becomes true.")

    sl = next_slide("Components of a Production System", "PART B: PRODUCTION SYSTEMS")
    comps = [
        ("1. Production Rules (Rule Base)", "Knowledge rules written as:\nIF <condition> THEN <action>\nActs as state operators.\nExample: IF jug1 has 4L THEN empty jug1.", NAVY, LIGHT_BLUE_BG),
        ("2. Global Database (Working Memory)", "Central store holding the current state, facts, and data. Updates whenever a rule fires.", TEAL, LIGHT_TEAL_BG),
        ("3. Control Strategy (Inference Engine)", "Decides WHICH matching rule executes next (Conflict Resolution) to guide the search.", ACCENT_BLUE, LIGHT_GREY_BG),
    ]
    for ci, (ct, cd, col, bgc) in enumerate(comps):
        lx = 0.55 + ci * 4.18
        add_card(sl, lx, 1.55, 3.90, 4.95, fill=bgc, border=col, border_pt=1.8)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(lx), Inches(1.55), Inches(3.90), Inches(0.14))
        bar.fill.solid(); bar.fill.fore_color.rgb = col; no_border(bar)
        add_text_box(sl, lx + 0.16, 1.85, 3.58, 4.40, [(ct, 22, True, col, 14), (cd, 20, False, CHARCOAL, 0)])
    add_notes(sl, "Highlight the three pillars clearly: Rules store what to do, Global Database stores current facts, and Control Strategy picks the next step.")

    sl = next_slide("Working of a Production System", "PART B: PRODUCTION SYSTEMS")
    add_text_box(sl, 0.55, 1.28, 12.23, 0.50, [
        ("A Production System works in a continuous loop called the Recognise–Act Cycle:", 21, True, NAVY, 0)
    ])
    cycle_steps = [
        ("1. MATCH", "Compare rule IF-conditions with current Global Database.", 1.35, 2.05, NAVY, LIGHT_BLUE_BG),
        ("2. SELECT", "Control strategy resolves conflicts and picks one best rule.", 7.45, 2.05, TEAL, LIGHT_TEAL_BG),
        ("3. EXECUTE", "Run the THEN action of the chosen rule.", 7.45, 4.35, GREEN_NODE, LIGHT_GREEN_BG),
        ("4. UPDATE", "Update Global Database with the new state. Repeat until Goal!", 1.35, 4.35, AMBER_NODE, LIGHT_AMBER_BG),
    ]
    for title, desc, lx, ty, col, bgc in cycle_steps:
        add_card(sl, lx, ty, 4.55, 1.65, fill=bgc, border=col, border_pt=2.0)
        add_text_box(sl, lx + 0.16, ty + 0.12, 4.23, 1.40, [(title, 22, True, col, 6), (desc, 18.5, False, CHARCOAL, 0)], valign=MSO_ANCHOR.MIDDLE)
    add_line(sl, 5.95, 2.88, 7.40, 2.88, color=NAVY, width_pt=3.2, arrow_end=True)
    add_line(sl, 9.72, 3.74, 9.72, 4.31, color=TEAL, width_pt=3.2, arrow_end=True)
    add_line(sl, 7.40, 5.18, 5.95, 5.18, color=GREEN_NODE, width_pt=3.2, arrow_end=True)
    add_line(sl, 3.62, 4.31, 3.62, 3.74, color=AMBER_NODE, width_pt=3.2, arrow_end=True)
    add_text_box(sl, 0.55, 6.22, 12.23, 0.55, [
        ("The loop stops immediately when the Goal Test succeeds or no more rules match.", 20, True, TEAL, 0)
    ], align=PP_ALIGN.CENTER)
    add_notes(sl, "Trace the four clockwise boxes with the class: Match rules, Select one rule, Execute its action, and Update memory. Repeat until the goal is reached.")

    sl = next_slide("Control Strategy in Production Systems", "PART B: PRODUCTION SYSTEMS")
    add_bullet_list(sl, 0.55, 1.40, 12.23, 5.40, [
        ("Role of Control Strategy: ", "Resolves conflicts when multiple rules match and decides execution order."),
        ("Requirement 1 — Causes Motion: ", "Must change the state forward and avoid getting stuck in infinite loops."),
        ("Requirement 2 — Systematic: ", "Must explore paths in an organized order so no valid solution is missed."),
        ("Search Direction in Production Systems:", ""),
        {"indent": 1, "runs": [("Forward Chaining (Data-Driven): ", 19.5, True, TEAL), ("Starts from initial facts and moves toward the goal.", 19.5, False, CHARCOAL)]},
        {"indent": 1, "runs": [("Backward Chaining (Goal-Driven): ", 19.5, True, TEAL), ("Starts from the goal and works backward to check facts.", 19.5, False, CHARCOAL)]},
        ("Conflict Resolution: ", "Uses Rule Order, Specificity (most detailed rule), or Recency (newest facts)."),
    ], size_pt=20.0, space_after=9)
    add_notes(sl, "Give the Water Jug warning: if you keep filling and emptying the 4-litre jug without a systematic control strategy, the program loops forever without motion toward the goal.")

    sl = next_slide("Search Strategies: Uninformed and Informed Search", "PART B: PRODUCTION SYSTEMS", tsize=29.0)
    add_card(sl, 4.55, 1.40, 4.23, 0.78, fill=NAVY, border=NAVY)
    add_text_box(sl, 4.65, 1.44, 4.03, 0.70, [("Search Strategies in AI", 22, True, WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_line(sl, 5.60, 2.20, 3.30, 2.75, color=NAVY, width_pt=2.5, arrow_end=True)
    add_line(sl, 7.70, 2.20, 10.00, 2.75, color=TEAL, width_pt=2.5, arrow_end=True)
    add_card(sl, 0.65, 2.80, 5.65, 3.90, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.8)
    add_text_box(sl, 0.85, 2.95, 5.25, 3.60, [
        ("Uninformed (Blind) Search", 23, True, NAVY, 8),
        ("• Uses NO extra clue about goal distance.", 19.5, False, CHARCOAL, 6),
        ("• Searches systematically in a fixed order.", 19.5, False, CHARCOAL, 6),
        ("• Analogy: Finding a house without a map.", 19.5, True, TEAL, 10),
        ("• Examples: BFS, DFS", 20, True, NAVY, 0),
    ])
    add_card(sl, 7.00, 2.80, 5.65, 3.90, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.8)
    add_text_box(sl, 7.20, 2.95, 5.25, 3.60, [
        ("Informed (Heuristic) Search", 23, True, TEAL, 8),
        ("• Uses heuristic estimate h(n) toward goal.", 19.5, False, CHARCOAL, 6),
        ("• Explores promising paths first (faster).", 19.5, False, CHARCOAL, 6),
        ("• Analogy: Using GPS & distance signs.", 19.5, True, NAVY, 10),
        ("• Examples: Hill Climbing, Best First, A*", 20, True, TEAL, 0),
    ])
    add_notes(sl, "Show students the big picture dividing all module algorithms into two families: blind search with no clues versus informed search guided by heuristic estimates.")

    # =========================================================================
    # PART C: UNINFORMED SEARCH TECHNIQUES
    # =========================================================================
    def draw_shared_ab_tree(slide, order_map: dict, highlight_color: RGBColor):
        add_card(slide, 7.25, 1.40, 5.53, 5.35, fill=LIGHT_GREY_BG, border=BORDER_GREY)
        coords = {
            "A": (10.00, 2.15), "B": (8.60, 3.45), "C": (11.40, 3.45),
            "D": (7.90, 4.95), "E": (9.30, 4.95), "F": (10.70, 4.95), "G": (12.10, 4.95),
        }
        for u, v in [("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"), ("C", "F"), ("C", "G")]:
            add_line(slide, coords[u][0], coords[u][1], coords[v][0], coords[v][1], color=MUTED, width_pt=2.2)
        for name, (nx, ny) in coords.items():
            fill_c = GREEN_NODE if name == "G" else (NAVY if name == "A" else highlight_color)
            add_node_circle(slide, nx, ny, 0.72, name, fill=fill_c, border=fill_c, font_size=19)
            add_node_circle(slide, nx + 0.34, ny - 0.30, 0.34, str(order_map[name]), fill=AMBER_NODE, border=WHITE, font_size=13)

    sl = next_slide("Breadth First Search (BFS)", "PART C: UNINFORMED SEARCH TECHNIQUES", mark_section="PartC")
    add_bullet_list(sl, 0.55, 1.45, 6.45, 5.25, [
        ("Idea: ", "Explores the search tree level by level from top to bottom."),
        ("Data Structure: ", "Uses a Queue (FIFO — First In, First Out)."),
        ("How it Moves: ", "Visits Root (A), then all Level 1 nodes (B, C), then Level 2 (D, E, F, G)."),
        ("Real-Life Example: ", "Checking every room on the ground floor before climbing to the first floor."),
        ("Traversal Order: ", "A → B → C → D → E → F → G"),
    ], size_pt=20.0, space_after=11)
    draw_shared_ab_tree(sl, {"A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7}, ACCENT_BLUE)
    add_text_box(sl, 7.45, 5.80, 5.15, 0.70, [("BFS Order: A → B → C → D → E → F → G\n(Orange numbers = visit order)", 18, True, NAVY, 0)], align=PP_ALIGN.CENTER)
    add_notes(sl, "Walk through the numbered orange badges 1 to 7 on the tree. Emphasize that BFS finishes an entire horizontal level before moving one step deeper.")

    sl = next_slide("BFS Algorithm", "PART C: UNINFORMED SEARCH TECHNIQUES")
    add_card(sl, 0.55, 1.42, 12.23, 5.35, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.85, 1.58, 11.65, 5.05, [
        ("Pseudocode: Breadth First Search (Using Queue and Visited Set)", 22, True, NAVY, 10),
        ("1. Create an empty Queue Q and an empty Visited set.", 20, False, CHARCOAL, 6),
        ("2. Add Start_Node to Q and mark Start_Node as Visited.", 20, False, CHARCOAL, 6),
        ("3. WHILE Q is not empty:", 20, True, TEAL, 6),
        ("      a. Remove the front node Current from Q.", 20, False, CHARCOAL, 5),
        ("      b. IF Current == Goal_Node, RETURN Success (Path Found).", 20, True, GREEN_NODE, 5),
        ("      c. FOR each Neighbor of Current:", 20, False, CHARCOAL, 5),
        ("            IF Neighbor is not in Visited:", 20, False, CHARCOAL, 5),
        ("                  Mark Neighbor as Visited and insert it at the back of Q.", 20, False, CHARCOAL, 5),
        ("4. RETURN Failure (Goal not reachable).", 20, True, RED_ACCENT, 0),
    ])
    add_notes(sl, "Point out the two key structures: the Queue ensures FIFO level-by-level order, and the Visited set stops BFS from checking the same node twice.")

    # NEW PYTHON CODE SLIDE: BFS
    sl = next_slide("BFS Algorithm: Easy Python Code", "PART C: UNINFORMED SEARCH TECHNIQUES")
    add_python_code_panel(
        sl,
        [
            "from collections import deque",
            "",
            "tree = {'A': ['B', 'C'], 'B': ['D', 'E'], 'C': ['F', 'G'],",
            "        'D': [], 'E': [], 'F': [], 'G': []}",
            "",
            "def bfs(start, goal):",
            "    q = deque([start])      # FIFO Queue",
            "    visited = {start}",
            "    order = []",
            "    while q:",
            "        node = q.popleft()  # Remove front node",
            "        order.append(node)",
            "        if node == goal:",
            "            return order",
            "        for nxt in tree[node]:",
            "            if nxt not in visited:",
            "                visited.add(nxt)",
            "                q.append(nxt)",
            "",
            "print('BFS Order:', bfs('A', 'G'))",
        ],
        [
            ("deque([start]): ", "Fast FIFO queue with popleft()."),
            ("order list: ", "Records nodes in exact visit order."),
            ("visited set: ", "Stops cycles on general graphs."),
            ("Matches Tree: ", "Visits A, then B, C, then D, E, F, G."),
        ],
        "BFS Order:\n['A', 'B', 'C', 'D', 'E', 'F', 'G']",
        code_size_pt=14.5,
    )
    add_notes(sl, "Run through this simple Python BFS function on our exact A-to-G tree. Students can test this in 10 seconds in Google Colab or VS Code.")

    sl = next_slide("Advantages, Disadvantages & Complexity of BFS", "PART C: UNINFORMED SEARCH TECHNIQUES", tsize=29.5)
    add_card(sl, 0.55, 1.40, 5.95, 2.85, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_text_box(sl, 0.72, 1.50, 5.60, 0.42, [("Advantages of BFS", 22, True, GREEN_NODE, 0)])
    add_bullet_list(sl, 0.70, 1.98, 5.65, 2.15, [
        "Complete: Always finds a solution if one exists.",
        "Optimal: Finds shortest path when step costs are equal.",
        "Never gets trapped in a deep infinite loop.",
    ], size_pt=19.0, space_after=6)
    add_card(sl, 6.83, 1.40, 5.95, 2.85, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_text_box(sl, 7.00, 1.50, 5.60, 0.42, [("Disadvantages of BFS", 22, True, AMBER_NODE, 0)])
    add_bullet_list(sl, 6.98, 1.98, 5.65, 2.15, [
        "Requires huge memory (stores entire level).",
        "Slow when the goal lies very deep in the tree.",
        "Not practical for large search spaces.",
    ], size_pt=19.0, space_after=6)
    add_card(sl, 0.55, 4.48, 12.23, 2.25, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.78, 4.62, 11.80, 2.00, [
        ("BFS Complexity Formulas:", 22, True, NAVY, 8),
        ("• Time Complexity:  O(b^(d+1))      |      Space Complexity:  O(b^(d+1))", 22, True, TEAL, 8),
        ("• Variables:  b = branching factor (max children per node),   d = depth of the shallowest goal node.", 20, False, CHARCOAL, 0),
    ])
    add_notes(sl, "Explain why memory is BFS's biggest weakness: if branching factor b is 10 and depth d is 6, storing b^(d+1) nodes consumes gigabytes of RAM.")

    sl = next_slide("Depth First Search (DFS)", "PART C: UNINFORMED SEARCH TECHNIQUES")
    add_bullet_list(sl, 0.55, 1.45, 6.45, 5.25, [
        ("Idea: ", "Explores as deep as possible down one branch before turning back."),
        ("Data Structure: ", "Uses a Stack (LIFO — Last In, First Out) or recursion."),
        ("Backtracking: ", "When a dead end is reached, DFS steps back to try the next unvisited branch."),
        ("Real-Life Example: ", "Walking straight through one maze corridor until a wall, then stepping back."),
        ("Traversal Order: ", "A → B → D → E → C → F → G"),
    ], size_pt=20.0, space_after=11)
    draw_shared_ab_tree(sl, {"A": 1, "B": 2, "D": 3, "E": 4, "C": 5, "F": 6, "G": 7}, TEAL)
    add_text_box(sl, 7.45, 5.80, 5.15, 0.70, [("DFS Order: A → B → D → E → C → F → G\n(Same tree — notice deep-first order!)", 18, True, TEAL, 0)], align=PP_ALIGN.CENTER)
    add_notes(sl, "Compare this directly to BFS using the exact same tree. Point out how DFS dives down A -> B -> D before ever looking at C.")

    sl = next_slide("DFS Algorithm", "PART C: UNINFORMED SEARCH TECHNIQUES")
    add_card(sl, 0.55, 1.42, 12.23, 5.35, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 0.85, 1.58, 11.65, 5.05, [
        ("Pseudocode: Depth First Search (Using Stack and Visited Set)", 22, True, TEAL, 10),
        ("1. Create an empty Stack S and an empty Visited set.", 20, False, CHARCOAL, 6),
        ("2. Push Start_Node onto S.", 20, False, CHARCOAL, 6),
        ("3. WHILE S is not empty:", 20, True, NAVY, 6),
        ("      a. Pop the top node Current from S.", 20, False, CHARCOAL, 5),
        ("      b. IF Current == Goal_Node, RETURN Success (Path Found).", 20, True, GREEN_NODE, 5),
        ("      c. IF Current is not in Visited:", 20, False, CHARCOAL, 5),
        ("            Mark Current as Visited.", 20, False, CHARCOAL, 5),
        ("            Push all unvisited Neighbors of Current onto S.", 20, False, CHARCOAL, 5),
        ("4. RETURN Failure (Goal not found).", 20, True, RED_ACCENT, 0),
    ])
    add_notes(sl, "Note that the only structural difference between BFS and DFS is replacing the Queue with a Stack. Recursion also uses the system call stack automatically.")

    # NEW PYTHON CODE SLIDE: DFS
    sl = next_slide("DFS Algorithm: Easy Python Code", "PART C: UNINFORMED SEARCH TECHNIQUES")
    add_python_code_panel(
        sl,
        [
            "tree = {'A': ['B', 'C'], 'B': ['D', 'E'], 'C': ['F', 'G'],",
            "        'D': [], 'E': [], 'F': [], 'G': []}",
            "",
            "def dfs(node, goal, visited=None, order=None):",
            "    if visited is None:",
            "        visited, order = set(), []",
            "    visited.add(node)",
            "    order.append(node)",
            "    if node == goal:",
            "        return order",
            "    for nxt in tree[node]:",
            "        if nxt not in visited:",
            "            res = dfs(nxt, goal, visited, order)",
            "            if res:",
            "                return res",
            "",
            "print('DFS Order:', dfs('A', 'G'))",
        ],
        [
            ("Recursion Stack: ", "Automatically acts as LIFO stack."),
            ("Go Deep First: ", "Explores A → B → D before backtracking."),
            ("visited set: ", "Prevents infinite loops in cycles."),
            ("Low Memory: ", "Only stores active recursive path."),
        ],
        "DFS Order:\n['A', 'B', 'D', 'E', 'C', 'F', 'G']",
        code_size_pt=15.0,
    )
    add_notes(sl, "Show students how clean recursive DFS is in Python. Notice how calling dfs(nxt) immediately explores all descendants of B before moving to C.")

    sl = next_slide("Advantages, Disadvantages & Complexity of DFS", "PART C: UNINFORMED SEARCH TECHNIQUES", tsize=29.5)
    add_card(sl, 0.55, 1.40, 5.95, 2.85, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_text_box(sl, 0.72, 1.50, 5.60, 0.42, [("Advantages of DFS", 22, True, GREEN_NODE, 0)])
    add_bullet_list(sl, 0.70, 1.98, 5.65, 2.15, [
        "Very low memory usage — stores only current path.",
        "Fast if the goal happens to sit on a deep left branch.",
        "Simple to implement using recursion.",
    ], size_pt=19.0, space_after=6)
    add_card(sl, 6.83, 1.40, 5.95, 2.85, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_text_box(sl, 7.00, 1.50, 5.60, 0.42, [("Disadvantages of DFS", 22, True, AMBER_NODE, 0)])
    add_bullet_list(sl, 6.98, 1.98, 5.65, 2.15, [
        "Not Complete: Can get stuck in infinite branches.",
        "Not Optimal: May return a longer path than needed.",
        "Needs a Visited set to prevent cycles in graphs.",
    ], size_pt=19.0, space_after=6)
    add_card(sl, 0.55, 4.48, 12.23, 2.25, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 0.78, 4.62, 11.80, 2.00, [
        ("DFS Complexity Formulas:", 22, True, TEAL, 8),
        ("• Time Complexity:  O(b^m)      |      Space Complexity:  O(b × m)", 22, True, NAVY, 8),
        ("• Variables:  b = branching factor (max children per node),   m = maximum depth of the search tree.", 20, False, CHARCOAL, 0),
    ])
    add_notes(sl, "Contrast Space O(bm) with BFS's O(b^(d+1)). Because DFS only keeps one active branch plus siblings in memory, it uses dramatically less RAM.")

    sl = next_slide("Comparison Between BFS and DFS", "PART C: UNINFORMED SEARCH TECHNIQUES")
    add_styled_table(
        sl,
        [
            ["Feature", "Breadth First Search (BFS)", "Depth First Search (DFS)"],
            ["Data Structure", "Queue (FIFO)", "Stack (LIFO) / Recursion"],
            ["Traversal Order", "Level by level (Wide first)", "Branch by branch (Deep first)"],
            ["Completeness", "Complete (if b is finite)", "Not Complete (can loop infinitely)"],
            ["Optimality", "Optimal for equal step costs", "Not Optimal"],
            ["Time Complexity", "O(b^(d+1))", "O(b^m)"],
            ["Space Complexity", "O(b^(d+1)) — High Memory", "O(b × m) — Low Memory"],
            ["Best Used When", "Goal is close to the root", "Memory is limited or goal is deep"],
        ],
        left_in=0.55, top_in=1.40, width_in=12.23, height_in=5.35,
        col_widths_in=[2.9, 4.66, 4.67], font_size=17.5
    )
    add_notes(sl, "Summarize Part C with this side-by-side table. Ask students: if memory is tight, which one do we pick? DFS. If we need the shortest number of steps? BFS.")

    # =========================================================================
    # PART D: INFORMED AND HEURISTIC SEARCH
    # =========================================================================
    sl = next_slide("What is Heuristic Search?", "PART D: INFORMED & HEURISTIC SEARCH", mark_section="PartD")
    add_card(sl, 0.55, 1.38, 12.23, 1.25, fill=LIGHT_BLUE_BG, border=NAVY)
    add_text_box(sl, 0.75, 1.48, 11.8, 1.05, [
        ("Heuristic Function:  h(n) = Estimated cost from current node n to the goal.", 24, True, NAVY, 4),
        ("A heuristic is a smart 'rule of thumb' or educated guess that guides search toward the goal faster.", 20, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)
    add_bullet_list(sl, 0.55, 2.85, 12.23, 3.85, [
        ("Why Heuristic Search? ", "Uninformed search wastes time exploring wrong paths blindly."),
        ("Smart Priority: ", "Heuristic search looks at h(n) and expands the most promising nodes first."),
        ("Real-Life Example: ", "Looking at distance signboards on a highway instead of trying every village road."),
        ("Important Note: ", "h(n) is an estimate (not guaranteed exact), and at any Goal node, h(Goal) = 0."),
    ], size_pt=21.0, space_after=11)
    add_notes(sl, "Introduce h(n) simply as an educated guess of remaining cost. Make sure students remember that h(Goal) is always 0 because zero distance remains once you arrive.")

    sl = next_slide("Examples of Heuristic Functions", "PART D: INFORMED & HEURISTIC SEARCH")
    add_styled_table(
        sl,
        [
            ["Problem Domain", "Heuristic Function h(n)", "How It Estimates Distance"],
            ["1. Road / Map Navigation", "Straight-Line (Euclidean) Distance", "Direct air distance from current city to destination city."],
            ["2. Grid / Robot Maze", "Manhattan Distance: |x1 - x2| + |y1 - y2|", "Number of horizontal + vertical grid blocks to target."],
            ["3. 8-Puzzle Game", "Number of Misplaced Tiles (h1)", "Counts how many tiles are NOT in their goal position."],
            ["4. 8-Puzzle (Better)", "Sum of Tile Manhattan Distances (h2)", "Total moves each tile needs to reach its goal slot."],
        ],
        left_in=0.55, top_in=1.55, width_in=12.23, height_in=4.70,
        col_widths_in=[3.0, 4.2, 5.03], font_size=18.0, header_fill=TEAL
    )
    add_text_box(sl, 0.55, 6.40, 12.23, 0.48, [
        ("Rule of Thumb: A good heuristic is fast to compute and close to the real remaining cost.", 20, True, NAVY, 0)
    ], align=PP_ALIGN.CENTER)
    add_notes(sl, "Give concrete examples of h(n). For 8-puzzle, counting misplaced tiles is easy, while summing each tile's grid distance gives an even smarter estimate.")

    sl = next_slide("Hill Climbing Algorithm", "PART D: INFORMED & HEURISTIC SEARCH")
    add_bullet_list(sl, 0.55, 1.35, 12.23, 2.35, [
        ("Definition: ", "Hill Climbing is a greedy local search algorithm that always moves to a better neighbouring state."),
        ("Real-Life Analogy: ", "Climbing a mountain in thick fog — you only check ground near your feet and step upward."),
        ("Key Property: ", "Uses almost zero memory O(1) because it does not store a search tree."),
    ], size_pt=20.0, space_after=8)
    add_card(sl, 0.55, 3.82, 12.23, 2.95, fill=LIGHT_GREY_BG, border=NAVY)
    add_text_box(sl, 0.80, 3.92, 11.75, 2.75, [
        ("Algorithm Steps (Maximizing Objective Value):", 21, True, NAVY, 6),
        ("1. Set Current = Initial State.", 19, False, CHARCOAL, 4),
        ("2. LOOP: Find a neighbouring state Next that has a better value than Current.", 19, False, CHARCOAL, 4),
        ("3. IF a better neighbour exists: Set Current = Next and continue climbing.", 19, False, CHARCOAL, 4),
        ("4. ELSE (no neighbour is better): STOP and return Current as the solution.", 19, True, TEAL, 0),
    ])
    add_notes(sl, "Emphasize why Hill Climbing is called 'greedy' and 'local': it never looks far ahead and never saves backup paths; it simply moves to a better immediate neighbour.")

    sl = next_slide("Types of Hill Climbing", "PART D: INFORMED & HEURISTIC SEARCH")
    add_styled_table(
        sl,
        [
            ["Type", "How Next Neighbour is Selected", "Advantage / Limitation"],
            ["1. Simple Hill Climbing", "Checks neighbours one by one and moves to the FIRST better state found.", "Fast per step, but may miss a steeper upward path."],
            ["2. Steepest-Ascent Hill Climbing", "Evaluates ALL neighbours first, then picks the BEST improvement.", "Better path quality, but slower when many neighbours exist."],
            ["3. Stochastic Hill Climbing", "Selects randomly among uphill neighbours (preferring steeper ones).", "Less predictable; can sometimes avoid bad early paths."],
        ],
        left_in=0.55, top_in=1.65, width_in=12.23, height_in=4.45,
        col_widths_in=[3.1, 4.93, 4.20], font_size=18.5
    )
    add_text_box(sl, 0.55, 6.28, 12.23, 0.50, [
        ("Note: Steepest-Ascent is also called Gradient Search because it climbs the steepest slope.", 20, True, TEAL, 0)
    ], align=PP_ALIGN.CENTER)
    add_notes(sl, "Compare Simple vs Steepest-Ascent: Simple takes the first upward step it sees, while Steepest-Ascent checks every direction around it before taking the best step.")

    sl = next_slide("Problems in Hill Climbing", "PART D: INFORMED & HEURISTIC SEARCH")
    sl.shapes.add_picture(hc_png, Inches(0.55), Inches(1.70), width=Inches(7.70))
    add_text_box(sl, 4.85, 1.48, 2.12, 0.42, [("Global Maximum", 17.5, True, GREEN_NODE, 0)], align=PP_ALIGN.CENTER)
    add_text_box(sl, 1.55, 2.40, 1.96, 0.42, [("Local Maximum", 17.5, True, RED_ACCENT, 0)], align=PP_ALIGN.CENTER)
    add_text_box(sl, 3.83, 2.40, 1.96, 0.42, [("Ridge", 17.5, True, AMBER_NODE, 0)], align=PP_ALIGN.CENTER)
    add_text_box(sl, 6.45, 2.88, 1.68, 0.42, [("Plateau", 17.5, True, TEAL, 0)], align=PP_ALIGN.CENTER)
    add_text_box(sl, 0.92, 3.12, 1.45, 0.55, [("Current\nState", 16.5, True, ACCENT_BLUE, 0)], align=PP_ALIGN.CENTER)
    add_card(sl, 0.55, 5.28, 7.70, 1.52, fill=LIGHT_BLUE_BG, border=NAVY)
    add_text_box(sl, 0.72, 5.36, 7.36, 1.36, [
        ("How to Overcome Hill Climbing Problems:", 19, True, NAVY, 4),
        ("• Random-Restart Hill Climbing: Restart from different random initial states.", 17.5, False, CHARCOAL, 2),
        ("• Simulated Annealing: Allow occasional downhill moves early to escape local peaks.", 17.5, False, CHARCOAL, 0),
    ])
    add_card(sl, 8.40, 1.40, 4.38, 5.30, fill=LIGHT_GREY_BG, border=NAVY)
    add_text_box(sl, 8.55, 1.52, 4.08, 0.45, [("Why Hill Climbing Gets Stuck:", 21, True, NAVY, 0)])
    add_bullet_list(sl, 8.52, 2.02, 4.15, 4.55, [
        ("Local Maximum: ", "A smaller peak higher than neighbours, but lower than Global Maximum."),
        ("Plateau: ", "A flat region where all neighbours have the exact same value."),
        ("Ridge: ", "A narrow rising slope where single-step axis moves go downhill."),
        ("Fixes: ", "Random-Restart Hill Climbing or Simulated Annealing."),
    ], size_pt=18.0, space_after=8)
    add_notes(sl, "Point to the three traps on the mountain curve. Explain that Random-Restart Hill Climbing fixes local maxima by starting again from different random spots.")

    sl = next_slide("Best First Search", "PART D: INFORMED & HEURISTIC SEARCH")
    add_card(sl, 0.55, 1.38, 12.23, 1.18, fill=LIGHT_TEAL_BG, border=TEAL)
    add_text_box(sl, 0.75, 1.46, 11.8, 1.00, [
        ("Greedy Best-First Evaluation Function:   f(n) = h(n)", 25, True, NAVY, 2),
        ("Always expands the node from the Priority Queue with the lowest heuristic value h(n).", 20, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)
    add_bullet_list(sl, 0.55, 2.75, 12.23, 4.00, [
        ("Two Lists Used: ", "OPEN list (Priority Queue of unvisited nodes sorted by h(n)) and CLOSED list (visited nodes)."),
        ("Working Steps: ", "Pick node with smallest h(n) from OPEN, move it to CLOSED, and add its children to OPEN."),
        ("Advantage: ", "Much faster than BFS/DFS because it moves directly toward promising states."),
        ("Limitation: ", "Ignores past cost g(n), so it is NOT optimal and can get trapped in dead ends or loops."),
    ], size_pt=20.5, space_after=11)
    add_notes(sl, "Explain why it is called Greedy Best-First Search: it greedily picks whichever node looks closest to the goal right now without checking how far it already walked.")

    sl = next_slide("Example of Best First Search", "PART D: INFORMED & HEURISTIC SEARCH")
    add_bullet_list(sl, 0.55, 1.40, 5.45, 5.30, [
        ("Step 1: ", "Start at S (h=10). Children: A (h=8), B (h=5), C (h=9)."),
        ("Step 2: ", "Priority queue picks lowest h(n): B (h=5)."),
        ("Step 3: ", "Expand B → Children: D (h=4), E (h=2). Queue: [E(2), D(4), A(8), C(9)]."),
        ("Step 4: ", "Pick lowest h(n): E (h=2) → reaches Goal G (h=0)!"),
        ("Chosen Path: ", "S → B → E → G"),
    ], size_pt=19.5, space_after=10)
    add_card(sl, 6.15, 1.40, 6.63, 5.35, fill=LIGHT_GREY_BG, border=BORDER_GREY)
    bcoords = {
        "S\nh=10": (9.45, 2.05, NAVY), "A\nh=8": (7.35, 3.45, ACCENT_BLUE),
        "B\nh=5": (9.45, 3.45, GREEN_NODE), "C\nh=9": (11.55, 3.45, ACCENT_BLUE),
        "D\nh=4": (8.30, 4.95, ACCENT_BLUE), "E\nh=2": (10.55, 4.95, GREEN_NODE), "G\nh=0": (10.55, 6.15, GREEN_NODE),
    }
    bedges = [
        ("S\nh=10", "A\nh=8", MUTED, 2.0), ("S\nh=10", "B\nh=5", GREEN_NODE, 3.5), ("S\nh=10", "C\nh=9", MUTED, 2.0),
        ("B\nh=5", "D\nh=4", MUTED, 2.0), ("B\nh=5", "E\nh=2", GREEN_NODE, 3.5), ("E\nh=2", "G\nh=0", GREEN_NODE, 3.5),
    ]
    for u, v, ec, ew in bedges:
        add_line(sl, bcoords[u][0], bcoords[u][1], bcoords[v][0], bcoords[v][1], color=ec, width_pt=ew)
    for lbl, (nx, ny, nc) in bcoords.items():
        add_node_circle(sl, nx, ny, 0.84, lbl, fill=nc, border=nc, font_size=16)
    add_notes(sl, "Trace the priority queue selection on the tree. Notice how A(h=8) and C(h=9) remain unexplored because B(5) and E(2) have lower heuristic values.")

    # =========================================================================
    # PART E: A* SEARCH ALGORITHM
    # =========================================================================
    sl = next_slide("What is A* Algorithm?", "PART E: A* SEARCH ALGORITHM", mark_section="PartE")
    add_card(sl, 0.55, 1.38, 12.23, 1.22, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.8)
    add_text_box(sl, 0.75, 1.46, 11.8, 1.05, [
        ("A* Evaluation Function:   f(n) = g(n) + h(n)", 26, True, NAVY, 2),
        ("Combines Uniform-Cost Search g(n) with Greedy Heuristic Search h(n) for optimal pathfinding.", 20, False, CHARCOAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_bullet_list(sl, 0.55, 2.78, 12.23, 4.00, [
        ("g(n): ", "Exact path cost travelled from Start node to current node n."),
        ("h(n): ", "Heuristic estimated cost from current node n to the Goal node."),
        ("f(n): ", "Estimated total cost of the cheapest path passing through n (uses OPEN Priority Queue & CLOSED list)."),
        ("Admissibility: ", "h(n) ≤ h*(n) — heuristic must never overestimate the real remaining cost."),
        ("Consistency: ", "h(n) ≤ cost(n → n') + h(n') — guarantees A* is both Complete and Optimal!"),
    ], size_pt=20.0, space_after=10)
    add_notes(sl, "Stress the formula f(n) = g(n) + h(n). Explain that A* balances past reality g(n) and future guess h(n), which makes it far smarter than Greedy Best-First.")

    sl = next_slide("A* Numerical Example: Graph & Costs", "PART E: A* SEARCH ALGORITHM")
    add_text_box(sl, 0.55, 1.25, 12.23, 0.48, [
        ("Find the shortest path from Start (S) to Goal (G) using A*  [ f(n) = g(n) + h(n) ]:", 20.5, True, NAVY, 0)
    ])
    add_card(sl, 0.55, 1.80, 7.65, 4.95, fill=LIGHT_GREY_BG, border=BORDER_GREY)
    acoords = {
        "S": (1.45, 4.25, NAVY, "h=6"), "A": (3.45, 2.75, TEAL, "h=6"), "B": (3.45, 5.65, GREEN_NODE, "h=3"),
        "C": (5.65, 2.75, TEAL, "h=5"), "D": (5.65, 5.65, GREEN_NODE, "h=2"), "G": (7.35, 4.25, GREEN_NODE, "h=0"),
    }
    aedges = [
        ("S", "A", "2", MUTED, 2.2, 2.25, 3.22), ("S", "B", "4", GREEN_NODE, 3.8, 2.25, 5.10),
        ("A", "C", "3", MUTED, 2.2, 4.55, 2.42), ("A", "D", "7", MUTED, 2.0, 4.65, 4.05),
        ("B", "D", "1", GREEN_NODE, 3.8, 4.55, 5.32), ("C", "G", "6", MUTED, 2.2, 6.60, 3.22),
        ("D", "G", "2", GREEN_NODE, 3.8, 6.60, 5.10),
    ]
    for u, v, w_txt, ec, ew, lx, ly in aedges:
        add_line(sl, acoords[u][0], acoords[u][1], acoords[v][0], acoords[v][1], color=ec, width_pt=ew)
        add_text_box(sl, lx - 0.25, ly - 0.18, 0.55, 0.35, [(w_txt, 18, True, ec if ec == GREEN_NODE else NAVY, 0)], align=PP_ALIGN.CENTER)
    for n, (nx, ny, nc, h_lbl) in acoords.items():
        add_node_circle(sl, nx, ny, 0.78, n, fill=nc, border=nc, font_size=20)
        add_text_box(sl, nx - 0.50, ny + 0.38, 1.00, 0.36, [(h_lbl, 17, True, NAVY, 0)], align=PP_ALIGN.CENTER)
    add_card(sl, 8.40, 1.80, 4.38, 4.95, fill=LIGHT_BLUE_BG, border=NAVY)
    add_text_box(sl, 8.58, 1.95, 4.05, 4.65, [
        ("Given Heuristic Values:", 21, True, NAVY, 8),
        ("h(S) = 6,   h(A) = 6,   h(B) = 3", 19, False, CHARCOAL, 6),
        ("h(C) = 5,   h(D) = 2,   h(G) = 0", 19, False, CHARCOAL, 14),
        ("Possible Paths to G:", 21, True, TEAL, 8),
        ("• S → A → C → G = 2+3+6 = 11", 18.5, False, CHARCOAL, 6),
        ("• S → A → D → G = 2+7+2 = 11", 18.5, False, CHARCOAL, 6),
        ("• S → B → D → G = 4+1+2 = 7", 19.5, True, GREEN_NODE, 12),
        ("Let's trace A* on the next slide!", 19, True, NAVY, 0),
    ])
    add_notes(sl, "Show students the edge costs and heuristic values first. Notice that S->A looks cheaper (cost 2) than S->B (cost 4), so let's see how A* decides on the next slide.")

    sl = next_slide("A* Numerical Example: Step-by-Step Calculation", "PART E: A* SEARCH ALGORITHM", tsize=29.0)
    add_styled_table(
        sl,
        [
            ["Step", "Expanded Node", "Generated Neighbours & Calculation:  f(n) = g(n) + h(n)", "Priority Queue (Open List)", "Selected Next"],
            ["1", "S (g=0)", "A: g=2, h=6 → f = 2+6 = 8\nB: g=4, h=3 → f = 4+3 = 7", "[ B(7), A(8) ]", "B (f = 7)"],
            ["2", "B (g=4)", "D: g=4+1=5, h=2 → f = 5+2 = 7", "[ D(7), A(8) ]", "D (f = 7)"],
            ["3", "D (g=5)", "G: g=5+2=7, h=0 → f = 7+0 = 7", "[ G(7), A(8) ]", "G (f = 7)"],
            ["4", "G (g=7)", "Goal Reached! Stop Search.", "[ A(8) ]", "DONE"],
        ],
        left_in=0.55, top_in=1.42, width_in=12.23, height_in=4.30,
        col_widths_in=[0.85, 1.75, 4.88, 2.75, 2.00], font_size=17.0
    )
    add_card(sl, 0.55, 5.90, 12.23, 0.88, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.8)
    add_text_box(sl, 0.75, 5.96, 11.83, 0.76, [
        ("Verified Optimal Path:  S → B → D → G   |   Minimum Total Cost = 4 + 1 + 2 = 7", 22, True, GREEN_NODE, 0)
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_notes(sl, "Walk line by line through the table. Even though S->A had edge cost 2, its f(A)=8 is larger than f(B)=7, so A* picks B, reaches D(7), and reaches Goal G with optimal cost 7.")

    # NEW PYTHON CODE SLIDE: A* Algorithm
    sl = next_slide("A* Algorithm: Easy Python Code", "PART E: A* SEARCH ALGORITHM")
    add_python_code_panel(
        sl,
        [
            "import heapq",
            "",
            "graph = {'S': [('A', 2), ('B', 4)], 'A': [('C', 3), ('D', 7)],",
            "         'B': [('D', 1)], 'C': [('G', 6)], 'D': [('G', 2)], 'G': []}",
            "h = {'S': 6, 'A': 6, 'B': 3, 'C': 5, 'D': 2, 'G': 0}",
            "",
            "def a_star(start, goal):",
            "    pq = [(h[start], 0, start, [start])]  # (f, g, node, path)",
            "    best_g = {start: 0}",
            "    while pq:",
            "        f, g, node, path = heapq.heappop(pq)",
            "        if node == goal:",
            "            return path, g",
            "        for nxt, cost in graph[node]:",
            "            new_g = g + cost",
            "            if new_g < best_g.get(nxt, float('inf')):",
            "                best_g[nxt] = new_g",
            "                heapq.heappush(pq, (new_g + h[nxt], new_g, nxt, path + [nxt]))",
            "",
            "print(a_star('S', 'G'))",
        ],
        [
            ("heapq Priority Queue: ", "Always pops smallest f = g + h."),
            ("best_g dict: ", "Tracks lowest exact cost g(n) per node."),
            ("Same Graph: ", "Matches our Slide 34–35 S → G example."),
            ("Optimal Result: ", "Finds S → B → D → G with cost 7."),
        ],
        "Optimal Path & Cost:\n(['S', 'B', 'D', 'G'], 7)",
        code_size_pt=14.0,
    )
    add_notes(sl, "Show how Python's heapq turns our priority queue formula f(n) = g(n) + h(n) into 15 readable lines. It reproduces the exact same path S -> B -> D -> G with total cost 7.")

    sl = next_slide("Advantages and Limitations of A*", "PART E: A* SEARCH ALGORITHM")
    add_card(sl, 0.55, 1.45, 5.95, 5.15, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.6)
    add_text_box(sl, 0.75, 1.60, 5.55, 0.45, [("Advantages of A*", 24, True, GREEN_NODE, 0)])
    add_bullet_list(sl, 0.72, 2.15, 5.60, 4.25, [
        ("Complete: ", "Always finds a solution if one exists."),
        ("Optimal: ", "Guaranteed to find the lowest-cost path when h(n) is admissible."),
        ("Optimally Efficient: ", "Expands fewer nodes than uninformed algorithms like BFS."),
        ("Widely Used: ", "Powers GPS navigation, robotics, and video game pathfinding."),
    ], size_pt=20.0, space_after=11)
    add_card(sl, 6.83, 1.45, 5.95, 5.15, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.6)
    add_text_box(sl, 7.03, 1.60, 5.55, 0.45, [("Limitations of A*", 24, True, AMBER_NODE, 0)])
    add_bullet_list(sl, 7.00, 2.15, 5.60, 4.25, [
        ("High Memory Usage: ", "Must keep all generated nodes in RAM (Space: O(b^d))."),
        ("Heuristic Dependency: ", "Speed depends heavily on designing a good admissible heuristic h(n)."),
        ("Overestimation Risk: ", "If h(n) > true cost, A* may miss the optimal path."),
        ("Slower on Massive Graphs: ", "May run out of memory on huge state spaces."),
    ], size_pt=20.0, space_after=11)
    add_notes(sl, "Explain the main trade-off of A*: it gives us the guaranteed best path, but storing all open and closed nodes can consume large amounts of memory on gigantic maps.")

    sl = next_slide("Difference Between Best First Search and A*", "PART E: A* SEARCH ALGORITHM", tsize=30.0)
    add_styled_table(
        sl,
        [
            ["Feature", "Best First Search (Greedy)", "A* Search Algorithm"],
            ["Evaluation Function", "f(n) = h(n)", "f(n) = g(n) + h(n)"],
            ["Considers Past Cost g(n)?", "No — ignores distance travelled so far.", "Yes — tracks exact path cost g(n)."],
            ["Optimality", "Not Optimal (can choose longer detours).", "Optimal (if h(n) is admissible)."],
            ["Completeness", "Not Complete (can get stuck in loops).", "Complete (for finite branching & positive costs)."],
            ["Speed vs Accuracy", "Very fast, but sacrifices accuracy.", "Balanced speed with guaranteed accuracy."],
        ],
        left_in=0.55, top_in=1.55, width_in=12.23, height_in=5.00,
        col_widths_in=[3.0, 4.61, 4.62], font_size=18.0
    )
    add_notes(sl, "Highlight the single biggest exam difference: Greedy Best-First only uses h(n), whereas A* adds g(n) + h(n) so past distance is never ignored.")

    sl = next_slide("Comparison of All Search Algorithms", "PART E: A* SEARCH ALGORITHM")
    add_styled_table(
        sl,
        [
            ["Algorithm", "Category", "Evaluation / Structure", "Complete?", "Optimal?", "Space Complexity"],
            ["BFS", "Uninformed", "FIFO Queue (Level-wise)", "Yes", "Yes (unit cost)", "O(b^(d+1))"],
            ["DFS", "Uninformed", "LIFO Stack (Deep-first)", "No", "No", "O(bm)"],
            ["Hill Climbing", "Informed (Local)", "Best immediate neighbour", "No", "No (Local max)", "O(1)"],
            ["Best First Search", "Informed", "Priority Queue: f(n) = h(n)", "No", "No", "O(b^m)"],
            ["A* Search", "Informed", "Priority Queue: f(n) = g(n)+h(n)", "Yes", "Yes (admissible)", "O(b^d)"],
        ],
        left_in=0.55, top_in=1.55, width_in=12.23, height_in=5.00,
        col_widths_in=[2.1, 1.85, 3.05, 1.35, 1.98, 1.90], font_size=17.0
    )
    add_notes(sl, "Review this master table with students before moving to applications. Point out how A* is the only informed method here that is both complete and optimal.")

    sl = next_slide("Applications of Search Algorithms", "PART E: A* SEARCH ALGORITHM")
    add_bullet_list(sl, 0.55, 1.48, 12.23, 5.25, [
        ("GPS & Map Navigation (A*): ", "Google Maps and delivery apps compute the fastest route avoiding traffic."),
        ("Robotics & Autonomous Cars (A*, BFS): ", "Path planning around obstacles in warehouses and city streets."),
        ("Video Games (A*, Best First): ", "Game characters navigate maps and chase players intelligently."),
        ("Network Packet Routing (BFS, Heuristic Search): ", "Finds shortest data paths across internet routers."),
        ("Web Crawlers & Social Networks (BFS): ", "Finds degrees of connection and indexes linked pages."),
        ("Puzzle & Game Solving (DFS, A*): ", "Solves 8-Puzzle, Sudoku, Maze problems, and Chess search trees."),
    ], size_pt=20.5, space_after=11)
    add_notes(sl, "Connect every algorithm to software students already use daily: Google Maps uses A*, social media friend suggestions use BFS, and maze/puzzle solvers use DFS.")

    # =========================================================================
    # REVISION SLIDES
    # =========================================================================
    sl = next_slide("Module 2 Summary", "REVISION & WRAP-UP", mark_section="Revision")
    add_bullet_list(sl, 0.55, 1.45, 12.23, 5.25, [
        ("State Space Problem: ", "Defined by Initial State, Actions, Transition Model, Goal Test, and Path Cost."),
        ("Production Systems: ", "Use IF–THEN rules, Global Database, and Control Strategy in a Recognise–Act cycle."),
        ("BFS vs DFS: ", "BFS uses a Queue (level-by-level, high memory); DFS uses a Stack (deep-first, low memory O(bm))."),
        ("Hill Climbing: ", "Moves toward better neighbours; can get trapped in Local Maxima, Plateaus, or Ridges."),
        ("Best First vs A*: ", "Best First uses f(n) = h(n); A* uses f(n) = g(n) + h(n) and guarantees the optimal path when h(n) is admissible."),
    ], size_pt=20.5, space_after=12)
    add_notes(sl, "Wrap up all five parts of Module 2 concisely. Ask students which topic felt easiest and check if anyone needs a quick recap of A* or Hill Climbing.")

    formulas_sl = next_slide("Important Formulas", "REVISION & WRAP-UP")
    sl = formulas_sl
    add_styled_table(
        sl,
        [
            ["Concept / Algorithm", "Formula", "Variable Meaning"],
            ["Heuristic Function", "h(n)", "Estimated cost from current node n to the goal node (h(Goal) = 0)."],
            ["Greedy Best-First Search", "f(n) = h(n)", "Selects node with lowest estimated remaining cost."],
            ["A* Search Evaluation", "f(n) = g(n) + h(n)", "g(n) = exact cost from start to n; h(n) = estimated cost to goal."],
            ["BFS Complexity", "Time: O(b^(d+1))\nSpace: O(b^(d+1))", "b = branching factor;  d = depth of shallowest goal node."],
            ["DFS Complexity", "Time: O(b^m)\nSpace: O(bm)", "b = branching factor;  m = maximum depth of the tree."],
        ],
        left_in=0.55, top_in=1.50, width_in=12.23, height_in=5.10,
        col_widths_in=[3.2, 3.1, 5.93], font_size=18.0, header_fill=TEAL
    )
    add_notes(sl, "Tell students to memorize these five formulas for university exams. Always explain what b, d, m, g(n), and h(n) represent when writing answers.")

    sl = next_slide("Practice Questions", "REVISION & WRAP-UP")
    add_bullet_list(sl, 0.55, 1.45, 12.23, 5.30, [
        ("Q1. ", "Define State Space Search and explain all five components using a real-life example."),
        ("Q2. ", "Show the complete state space transition steps to get 2 litres using a 4-litre and a 3-litre jug."),
        ("Q3. ", "Explain the Recognise–Act cycle of a Production System with a neat diagram."),
        ("Q4. ", "Compare Breadth First Search (BFS) and Depth First Search (DFS) on time, space, and optimality."),
        ("Q5. ", "What are Local Maximum, Plateau, and Ridge in Hill Climbing? How can they be solved?"),
        ("Q6. ", "Explain the A* algorithm and solve a weighted graph step-by-step using f(n) = g(n) + h(n)."),
    ], size_pt=20.5, space_after=12)
    add_notes(sl, "Assign these 6 questions as Module 2 homework / tutorial practice. Remind students to draw neat labelled diagrams in their exam answers.")

    # SLIDE 44: SHORT, CLEAN & INTERACTIVE THANK YOU SLIDE
    sl = next_slide("Thank You", "MODULE 2 COMPLETE")
    add_card(sl, 1.15, 1.55, 11.03, 3.45, fill=NAVY, border=RGBColor(56, 189, 248), border_pt=1.8, radius=0.05)
    hbar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.15), Inches(4.90), Inches(11.03), Inches(0.10))
    hbar.fill.solid(); hbar.fill.fore_color.rgb = TEAL; no_border(hbar)

    add_text_box(sl, 1.45, 1.78, 10.43, 2.95, [
        ("MODULE 2 COMPLETE  •  SECE4221", 14.0, True, RGBColor(94, 234, 212), 10),
        ("Thank You!", 54.0, True, WHITE, 10),
        ("Any Questions?", 22.0, False, RGBColor(186, 230, 253), 10),
        ("Presented by: Mr. Rajkumar Sharma", 16.0, True, RGBColor(204, 251, 241), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    nav_pills = [
        ("↺   Table of Contents", LIGHT_BLUE_BG, NAVY, toc_slide),
        ("★   Important Formulas", LIGHT_TEAL_BG, TEAL, formulas_sl),
        ("↑   Back to Slide 1", LIGHT_GREEN_BG, GREEN_NODE, s0),
    ]
    for pi, (plbl, pfill, pcol, ptarget) in enumerate(nav_pills):
        px = 1.65 + pi * 3.45
        btn = add_card(sl, px, 5.45, 3.13, 0.72, fill=pfill, border=pcol, border_pt=1.6, radius=0.45)
        btn.click_action.target_slide = ptarget
        add_text_box(sl, px + 0.10, 5.49, 2.93, 0.64, [(plbl, 17.0, True, pcol, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)

    add_notes(sl, "Thank students for completing Module 2 and invite any questions. Use the interactive pills below to jump back to the Table of Contents or Important Formulas.")

    assert cursor[0] == TOTAL_SLIDES, f"Expected {TOTAL_SLIDES} slides, built {cursor[0]}"

    # Populate Slide 2 TOC with exact computed slide ranges & click links
    pa_i, pa_s = section_starts["PartA"]
    pb_i, pb_s = section_starts["PartB"]
    pc_i, pc_s = section_starts["PartC"]
    pd_i, pd_s = section_starts["PartD"]
    pe_i, pe_s = section_starts["PartE"]
    rv_i, rv_s = section_starts["Revision"]

    toc_blocks = [
        ("Part A: Introduction to Problem Solving in AI", f"Slides {pa_i+1} – {pb_i}", "Problem Solving, Search, State Space, Water Jug (+ Python Code), Search Tree", pa_s, NAVY),
        ("Part B: Production Systems", f"Slides {pb_i+1} – {pc_i}", "Definition, 3 Components, Recognise-Act Cycle, Control & Search Strategies", pb_s, TEAL),
        ("Part C: Uninformed Search Techniques", f"Slides {pc_i+1} – {pd_i}", "BFS & DFS Algorithms (+ Python Code), Complexities, Comparison", pc_s, NAVY),
        ("Part D: Informed & Heuristic Search", f"Slides {pd_i+1} – {pe_i}", "Heuristics, Hill Climbing Types & Pitfalls, Best First Search", pd_s, TEAL),
        ("Part E: A* Search Algorithm", f"Slides {pe_i+1} – {rv_i}", "A* Algorithm, Numerical Example (+ Python Code), Comparisons & Applications", pe_s, NAVY),
        ("Revision: Summary, Formulas & Practice", f"Slides {rv_i+1} – {TOTAL_SLIDES}", "Module 2 Summary, Important Formulas & Practice Questions", rv_s, ACCENT_BLUE),
    ]
    for ti, (ptitle, srange, pdesc, target_sl, col) in enumerate(toc_blocks):
        col_i = ti % 2
        row_i = ti // 2
        lx = 0.55 + col_i * 6.25
        ty = 1.40 + row_i * 1.78
        c = add_card(toc_slide, lx, ty, 5.95, 1.56, fill=LIGHT_GREY_BG, border=col, border_pt=1.4)
        c.click_action.target_slide = target_sl
        strip = toc_slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(lx), Inches(ty), Inches(0.14), Inches(1.56))
        strip.fill.solid(); strip.fill.fore_color.rgb = col; no_border(strip)
        add_text_box(toc_slide, lx + 0.24, ty + 0.12, 5.55, 1.32, [
            (f"{ptitle}   ({srange})", 19.0, True, col, 5),
            (pdesc, 16.5, False, CHARCOAL, 0),
        ])
    add_notes(toc_slide, "Here is our updated Module 2 roadmap with easy Python implementations included for Water Jug, BFS, DFS, and A* Search.")

    # Save ONLY into SECE4221_Artificial_Intelligence/slides (no extra root copy)
    slides_mod2_pptx = os.path.join(
        root, "output", "SECE4221_Artificial_Intelligence", "slides",
        "MOD-02 - State Space Search  Heuristic Search Techniques - Slides.pptx",
    )
    os.makedirs(os.path.dirname(slides_mod2_pptx), exist_ok=True)
    prs.save(slides_mod2_pptx)
    return [slides_mod2_pptx], len(prs.slides)


def audit_cambria_only(pptx_path: str):
    import zipfile
    import xml.etree.ElementTree as ET

    z = zipfile.ZipFile(pptx_path)
    non_cambria = []
    for name in z.namelist():
        if not name.endswith(".xml") or "theme" in name:
            continue
        root = ET.fromstring(z.read(name))
        for el in root.iter():
            tf = el.attrib.get("typeface")
            if tf and tf not in ("Cambria", "+mj-lt", "+mn-lt", "+mj-ea", "+mn-ea", "+mj-cs", "+mn-cs"):
                non_cambria.append((name, el.tag.split("}")[-1], tf))
    return non_cambria


if __name__ == "__main__":
    saved_list, nslides = build_presentation()
    for p in saved_list:
        issues = audit_cambria_only(p)
        print(f"Updated: {p} ({nslides} slides) | Non-Cambria slide/master fonts: {len(issues)}")
