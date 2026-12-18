#!/usr/bin/env python3
"""
Builds an interactive, modern academic PowerPoint presentation for Module 1 of
SECE4221 - Artificial Intelligence:
  "Introduction to Artificial Intelligence"

Preserves all syllabus content, examples, tables, speaker notes, and key visuals
from Module-1.pptx while upgrading the deck to match the Module 2 standard:
  - Cambria is the ONLY font used throughout (theme, masters, layouts, slides,
    tables, diagrams, Python code, footers, speaker notes).
  - Subtle background watermark from watermark.png + School of Engineering header.
  - Slide 1: "Presented by: Mr. Rajkumar Sharma" + PPSU School of Engineering.
  - Slide 2: Interactive Table of Contents with clickable section jump cards.
  - Cool Navy-Teal syntax-highlighted Python code slide (Magic Square solver).
  - Crisp editable PowerPoint diagrams + proportionally framed authentic images.
  - Interactive quiz/checkpoint slides & conversational faculty speaker notes.
  - Saves ONLY into output/SECE4221_Artificial_Intelligence/slides/.
"""

import os
import re
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Inches, Pt


SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

# Modern Academic Color Palette (matching Module 2)
NAVY = RGBColor(15, 41, 74)               # #0F294A - Primary / Headings
TEAL = RGBColor(13, 115, 119)             # #0D7377 - Secondary
LIGHT_BLUE_BG = RGBColor(224, 242, 254)   # #E0F2FE - Accent fill
LIGHT_TEAL_BG = RGBColor(204, 251, 241)   # #CCFBF1
LIGHT_AMBER_BG = RGBColor(254, 243, 199)  # #FEF3C7
LIGHT_GREEN_BG = RGBColor(220, 252, 231)  # #DCFCE7
LIGHT_RED_BG = RGBColor(254, 226, 226)    # #FEE2E2
LIGHT_GREY_BG = RGBColor(248, 250, 252)   # #F8FAFC
WHITE = RGBColor(255, 255, 255)
CHARCOAL = RGBColor(30, 41, 59)           # #1E293B - Body text
MUTED = RGBColor(71, 85, 105)
ACCENT_BLUE = RGBColor(2, 132, 199)
GREEN_NODE = RGBColor(21, 128, 61)
AMBER_NODE = RGBColor(180, 83, 9)
RED_ACCENT = RGBColor(185, 28, 28)
BORDER_GREY = RGBColor(203, 213, 225)

FONT = "Cambria"


def set_theme_and_masters_cambria(prs: Presentation):
    """Sets PowerPoint theme majorFont, minorFont, and master buFont strictly to Cambria."""
    master = prs.slide_masters[0]
    theme_part = None
    for rel in master.part.rels.values():
        if "theme" in rel.reltype:
            theme_part = rel.target_part
            break
    if theme_part is not None:
        theme_el = parse_xml(theme_part.blob)
        ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
        for tag in ("a:majorFont", "a:minorFont"):
            for font_grp in theme_el.findall(f".//{tag}", ns):
                for child_tag in ("a:latin", "a:ea", "a:cs"):
                    el = font_grp.find(child_tag, ns)
                    if el is not None:
                        el.set("typeface", FONT)
        from lxml import etree
        theme_part._blob = etree.tostring(theme_el, xml_declaration=True, encoding="UTF-8", standalone="yes")

    for el in master._element.iter():
        if el.attrib.get("typeface") == "Arial":
            el.set("typeface", FONT)


def prepare_faint_watermark(src_png: str, dst_png: str, opacity: float = 0.08):
    os.makedirs(os.path.dirname(dst_png), exist_ok=True)
    im = Image.open(src_png).convert("RGBA")
    r, g, b, a = im.split()
    a = a.point(lambda p: int(p * opacity))
    out = Image.merge("RGBA", (r, g, b, a))
    out.save(dst_png)
    return dst_png


def set_run(run, text: str, size_pt: float, bold: bool = False, color: RGBColor = CHARCOAL, italic: bool = False):
    run.text = text
    run.font.name = FONT
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color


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
    shape_type = MSO_SHAPE.RECTANGLE if radius == 0 else MSO_SHAPE.ROUNDED_RECTANGLE
    sh = slide.shapes.add_shape(shape_type, Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    if radius != 0 and sh.adjustments:
        sh.adjustments[0] = radius
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if border is None:
        no_border(sh)
    else:
        set_border(sh, border, border_pt)
    sh.shadow.inherit = False
    return sh


def add_framed_picture(
    slide,
    img_path: str,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    fill: RGBColor = WHITE,
    border: RGBColor = TEAL,
    pad_in: float = 0.08,
    caption: str | None = None,
):
    """Places a clean bordered card and embeds the image preserving exact aspect ratio."""
    add_card(slide, left_in, top_in, width_in, height_in, fill=fill, border=border, border_pt=1.3, radius=0.03)
    cap_h = 0.34 if caption else 0.0
    avail_w = max(0.2, width_in - 2 * pad_in)
    avail_h = max(0.2, height_in - 2 * pad_in - cap_h)
    with Image.open(img_path) as im:
        iw, ih = im.size
    scale = min(avail_w / iw, avail_h / ih)
    pw, ph = iw * scale, ih * scale
    px = left_in + (width_in - pw) / 2.0
    py = top_in + pad_in + (avail_h - ph) / 2.0
    slide.shapes.add_picture(img_path, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))
    if caption:
        add_text_box(
            slide, left_in + 0.08, top_in + height_in - cap_h - 0.02, width_in - 0.16, cap_h,
            [(caption, 13.5, True, NAVY, 0)],
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01,
        )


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
    size_pt: float = 20.0,
    space_after: float = 7.0,
):
    tb = slide.shapes.add_textbox(Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)

    for idx, item in enumerate(bullets):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        if isinstance(item, str):
            set_run(p.add_run(), "•  " + item, size_pt, bold=False, color=CHARCOAL)
        elif isinstance(item, tuple):
            lead, rest = item
            set_run(p.add_run(), "•  " + lead, size_pt, bold=True, color=NAVY)
            if rest:
                set_run(p.add_run(), rest, size_pt, bold=False, color=CHARCOAL)
        elif isinstance(item, dict):
            indent = item.get("indent", 0)
            bullet_sym = "    ◦  " if indent else "•  "
            set_run(p.add_run(), bullet_sym, size_pt - (1 if indent else 0), bold=True, color=TEAL if indent else NAVY)
            for seg in item["runs"]:
                set_run(
                    p.add_run(),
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
    code_size_pt: float = 15.0,
):
    """Cool Academic Navy-Teal IDE Code Panel (Cambria-only) + Explanation & Output."""
    CODE_BG = RGBColor(15, 31, 56)         # #0F1F38 Deep Academic Navy
    CODE_HDR = RGBColor(22, 50, 92)        # #16325C Steel Navy
    CODE_BORDER = RGBColor(13, 115, 119)   # #0D7377 Teal Border
    CODE_ACCENT = RGBColor(56, 189, 248)   # #38BDF8 Sky Cyan
    SYN_PLAIN = RGBColor(248, 250, 252)    # #F8FAFC Porcelain White
    SYN_KW = RGBColor(165, 180, 252)       # #A5B4FC Cool Periwinkle
    SYN_FUNC = RGBColor(56, 189, 248)      # #38BDF8 Sky Cyan
    SYN_STR = RGBColor(253, 230, 138)      # #FDE68A Soft Champagne
    SYN_NUM = RGBColor(103, 232, 249)      # #67E8F9 Glacier Aqua
    SYN_CMT = RGBColor(110, 231, 183)      # #6EE7B7 Soft Mint
    SYN_PUNCT = RGBColor(125, 211, 252)    # #7DD3FC Ice Blue
    TERM_HDR = RGBColor(19, 78, 74)        # #134E4A Deep Teal
    TERM_BORDER = RGBColor(13, 148, 136)   # #0D9488 Cool Teal
    TERM_TITLE = RGBColor(153, 246, 228)   # #99F6E4 Soft Aqua
    TERM_TEXT = RGBColor(204, 251, 241)    # #CCFBF1 Ice Teal Output

    add_card(slide, 0.55, 1.38, 7.80, 5.42, fill=CODE_BG, border=CODE_BORDER, border_pt=1.6, radius=0.0)
    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(7.80), Inches(0.38))
    hdr.fill.solid(); hdr.fill.fore_color.rgb = CODE_HDR; no_border(hdr)
    div = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.75), Inches(7.80), Inches(0.025))
    div.fill.solid(); div.fill.fore_color.rgb = CODE_ACCENT; no_border(div)
    tab = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(0.10), Inches(0.38))
    tab.fill.solid(); tab.fill.fore_color.rgb = CODE_ACCENT; no_border(tab)

    add_text_box(
        slide, 0.76, 1.39, 7.42, 0.35,
        [("Python 3  •  Magic Square AI Logic (Cambria)", 14.5, True, RGBColor(186, 230, 253), 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.02,
    )

    tb = slide.shapes.add_textbox(Inches(0.72), Inches(1.88), Inches(7.48), Inches(4.80))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.02)

    keywords = {"from", "import", "def", "while", "for", "in", "if", "return", "is", "None", "not", "and", "or", "range", "len"}
    token_re = re.compile(r'(#.*$|"(?:\\.|[^"])*"|\'(?:\\.|[^\'])*\'|\b[A-Za-z_][A-Za-z0-9_]*\b|\b\d+\b)')

    def add_gap_runs(p, chunk: str):
        for part in re.findall(r'\s+|\S+', chunk):
            set_run(p.add_run(), part, code_size_pt, color=SYN_PLAIN if part.isspace() else SYN_PUNCT)

    for idx, line in enumerate(code_lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        if not line.strip():
            p.space_after = Pt(1.0)
            set_run(p.add_run(), " ", 7.0, color=SYN_PLAIN)
            continue
        p.space_after = Pt(2.0)
        pos = 0
        for m in token_re.finditer(line):
            if m.start() > pos:
                add_gap_runs(p, line[pos:m.start()])
            tok = m.group(0)
            if tok.startswith("#"):
                set_run(p.add_run(), tok, code_size_pt, italic=True, color=SYN_CMT)
            elif tok.startswith(("'", '"')):
                set_run(p.add_run(), tok, code_size_pt, color=SYN_STR)
            elif tok.isdigit():
                set_run(p.add_run(), tok, code_size_pt, bold=True, color=SYN_NUM)
            elif tok in keywords:
                set_run(p.add_run(), tok, code_size_pt, bold=True, color=SYN_KW)
            elif m.end() < len(line) and line[m.end()] == "(":
                set_run(p.add_run(), tok, code_size_pt, bold=True, color=SYN_FUNC)
            else:
                set_run(p.add_run(), tok, code_size_pt, color=SYN_PLAIN)
            pos = m.end()
        if pos < len(line):
            add_gap_runs(p, line[pos:])

    add_card(slide, 8.52, 1.38, 4.26, 3.32, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
    add_text_box(slide, 8.68, 1.48, 3.94, 0.42, [("How This Code Works", 20, True, NAVY, 0)])
    add_bullet_list(slide, 8.65, 1.95, 4.00, 2.65, explain_points, size_pt=17.0, space_after=7)

    add_card(slide, 8.52, 4.86, 4.26, 1.94, fill=CODE_BG, border=TERM_BORDER, border_pt=1.6, radius=0.0)
    ohdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.52), Inches(4.86), Inches(4.26), Inches(0.38))
    ohdr.fill.solid(); ohdr.fill.fore_color.rgb = TERM_HDR; no_border(ohdr)
    add_text_box(
        slide, 8.68, 4.88, 3.94, 0.34,
        [("Verified Python Output", 16.5, True, TERM_TITLE, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.02,
    )
    add_text_box(slide, 8.68, 5.30, 3.94, 1.42, [(output_text, 17.0, True, TERM_TEXT, 0)], valign=MSO_ANCHOR.MIDDLE)


def add_styled_table(
    slide,
    rows_data: list[list[str]],
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    col_widths_in: list[float] | None = None,
    font_size: float = 17.5,
    header_fill: RGBColor = NAVY,
    center_cols: set[int] | None = None,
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

    center_cols = center_cols or set()
    for r_i, row_vals in enumerate(rows_data):
        for c_i, val in enumerate(row_vals):
            cell = tbl.cell(r_i, c_i)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.10)
            cell.margin_right = Inches(0.10)
            cell.margin_top = Inches(0.05)
            cell.margin_bottom = Inches(0.05)

            cell.fill.solid()
            if r_i == 0:
                cell.fill.fore_color.rgb = header_fill
            elif r_i % 2 == 1:
                cell.fill.fore_color.rgb = WHITE
            else:
                cell.fill.fore_color.rgb = RGBColor(241, 245, 249)

            tcPr = cell._tc.get_or_add_tcPr()
            for side in ("lnL", "lnR", "lnT", "lnB"):
                for existing in tcPr.findall(f"{{http://schemas.openxmlformats.org/drawingml/2006/main}}{side}"):
                    tcPr.remove(existing)
                ln = parse_xml(
                    f'<a:{side} {nsdecls("a")} w="12700" cap="flat" cmpd="sng" algn="ctr">'
                    f'<a:solidFill><a:srgbClr val="CBD5E1"/></a:solidFill>'
                    f'</a:{side}>'
                )
                tcPr.append(ln)

            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if (r_i == 0 or c_i in center_cols) else PP_ALIGN.LEFT
            r = p.add_run()
            is_bold = (r_i == 0) or (c_i == 0)
            col = WHITE if r_i == 0 else (NAVY if c_i == 0 else CHARCOAL)
            set_run(r, val, font_size, bold=is_bold, color=col)
    return shape


def add_circle_node(
    slide,
    cx_in: float,
    cy_in: float,
    r_in: float,
    label: str,
    fill: RGBColor = WHITE,
    border: RGBColor = NAVY,
    text_col: RGBColor = NAVY,
    font_pt: float = 17.5,
    sub_label: str | None = None,
):
    sh = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(cx_in - r_in), Inches(cy_in - r_in),
        Inches(2 * r_in), Inches(2 * r_in),
    )
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    set_border(sh, border, 2.0)
    sh.shadow.inherit = False
    tf = sh.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    set_run(p.add_run(), label, font_pt, bold=True, color=text_col)
    if sub_label:
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        set_run(p2.add_run(), sub_label, max(12.0, font_pt - 3.5), bold=True, color=text_col)
    return sh


def add_connector_line(
    slide,
    x1_in: float,
    y1_in: float,
    x2_in: float,
    y2_in: float,
    color: RGBColor = NAVY,
    width_pt: float = 1.8,
    arrow_end: bool = True,
):
    conn = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT,
        Inches(x1_in), Inches(y1_in),
        Inches(x2_in), Inches(y2_in),
    )
    conn.line.color.rgb = color
    conn.line.width = Pt(width_pt)
    if arrow_end:
        ln = conn.line._get_or_add_ln()
        ln.append(parse_xml(f'<a:tailEnd {nsdecls("a")} type="triangle" w="med" len="med"/>'))
    return conn


def add_arrow_box(slide, x_in: float, y_in: float, w_in: float = 0.42, h_in: float = 0.28, color: RGBColor = TEAL, direction: str = "right"):
    shape_map = {
        "right": MSO_SHAPE.RIGHT_ARROW,
        "left": MSO_SHAPE.LEFT_ARROW,
        "down": MSO_SHAPE.DOWN_ARROW,
        "up": MSO_SHAPE.UP_ARROW,
    }
    arr = slide.shapes.add_shape(shape_map[direction], Inches(x_in), Inches(y_in), Inches(w_in), Inches(h_in))
    arr.fill.solid(); arr.fill.fore_color.rgb = color; no_border(arr)
    return arr


def add_notes(slide, text: str):
    notes = slide.notes_slide
    tf = notes.notes_text_frame
    tf.text = text
    for p in tf.paragraphs:
        for r in p.runs:
            r.font.name = FONT
            r.font.size = Pt(12)


def decorate_content_slide(
    slide,
    title: str,
    section_label: str,
    slide_num: int,
    total_slides: int,
    soelogo_path: str,
    watermark_faint_path: str,
    title_size: float = 30.0,
):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = WHITE

    # Subtle centered watermark (preserved from watermark.png)
    slide.shapes.add_picture(watermark_faint_path, Inches(4.55), Inches(1.75), width=Inches(4.20), height=Inches(3.86))

    # Top accent ribbon
    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, Inches(0.09))
    top_bar.fill.solid(); top_bar.fill.fore_color.rgb = NAVY; no_border(top_bar)

    # Section pill
    pill_w = min(4.6, max(2.2, len(section_label) * 0.105 + 0.5))
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(0.18), Inches(pill_w), Inches(0.28))
    if pill.adjustments:
        pill.adjustments[0] = 0.45
    pill.fill.solid(); pill.fill.fore_color.rgb = LIGHT_BLUE_BG
    set_border(pill, ACCENT_BLUE, 0.8)
    ptf = pill.text_frame
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    ptf.margin_left = ptf.margin_right = ptf.margin_top = ptf.margin_bottom = Inches(0.01)
    pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
    set_run(pp.add_run(), section_label.upper(), 11.5, bold=True, color=NAVY)

    # Slide Title
    add_text_box(
        slide, 0.55, 0.48, 9.6, 0.62,
        [(title, title_size, True, NAVY, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.02,
    )

    # SOE Header Logo
    slide.shapes.add_picture(soelogo_path, Inches(10.20), Inches(0.16), width=Inches(2.58))

    # Divider line under header
    d1 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.13), Inches(8.80), Inches(0.03))
    d1.fill.solid(); d1.fill.fore_color.rgb = NAVY; no_border(d1)
    d2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.35), Inches(1.13), Inches(3.43), Inches(0.03))
    d2.fill.solid(); d2.fill.fore_color.rgb = TEAL; no_border(d2)

    # Footer separator & text
    fline = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(7.04), Inches(12.23), Inches(0.015))
    fline.fill.solid(); fline.fill.fore_color.rgb = BORDER_GREY; no_border(fline)

    add_text_box(
        slide, 0.55, 7.09, 9.5, 0.30,
        [("School of Engineering, P P Savani University  |  SECE4221 – Artificial Intelligence (Module 1)  |  RKS", 11.5, False, MUTED, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.01,
    )
    add_text_box(
        slide, 10.8, 7.09, 1.98, 0.30,
        [(f"Slide {slide_num} of {total_slides}", 11.5, True, NAVY, 0)],
        align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01,
    )


def build_presentation():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    media_dir = os.path.join(root, "temp", "mod1_media")
    watermark_src = os.path.join(root, "watermark.png")
    soelogo_path = os.path.join(root, "soelogo.png")
    watermark_faint_path = prepare_faint_watermark(watermark_src, os.path.join(root, "temp", "watermark_faint.png"), 0.08)

    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    set_theme_and_masters_cambria(prs)
    blank_layout = prs.slide_layouts[6]

    TOTAL_SLIDES = 37
    slide_idx = 0
    section_starts: dict[str, tuple[int, object]] = {}

    def next_slide(title=None, section=None, tsize=30.0, mark_section=None):
        nonlocal slide_idx
        sl = prs.slides.add_slide(blank_layout)
        slide_idx += 1
        if title is not None:
            decorate_content_slide(sl, title, section, slide_idx, TOTAL_SLIDES, soelogo_path, watermark_faint_path, title_size=tsize)
        if mark_section is not None:
            section_starts[mark_section] = (slide_idx - 1, sl)
        return sl

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s0 = next_slide()
    s0.background.fill.solid(); s0.background.fill.fore_color.rgb = WHITE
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
            ("Module 1: Introduction to Artificial Intelligence", 36, True, NAVY, 12),
            ("Foundations, Intelligent Agents, AI Problems, Techniques & Applications", 22, False, TEAL, 6),
        ],
    )

    info_cards = [
        ("Course", "Artificial Intelligence (SECE4221)"),
        ("Department", "Computer Science & Engineering"),
        ("Teaching & Credits", "3L + 2P Hours/Week  •  4 Credits (200 Marks)"),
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

    add_card(s0, 0.95, 5.84, 5.55, 0.54, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0, radius=0.04)
    pbar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(5.84), Inches(0.09), Inches(0.54))
    pbar.fill.solid(); pbar.fill.fore_color.rgb = TEAL; no_border(pbar)
    add_text_box(
        s0, 1.16, 5.86, 5.25, 0.50,
        [{"space_after": 0, "runs": [
            ("Presented by:  ", 16.5, True, TEAL),
            ("Mr. Rajkumar Sharma", 18.5, True, NAVY),
        ]}],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.02,
    )

    add_text_box(
        s0, 0.95, 6.60, 11.5, 0.45,
        [("School of Engineering  |  P P Savani University", 14, True, MUTED, 0)]
    )
    add_notes(s0, "Welcome students to SECE4221 Artificial Intelligence. Today we begin Module 1, covering how AI works, what intelligent agents do, how AI techniques solve problems, and where AI applies in real life.")

    # =========================================================================
    # SLIDE 2: TABLE OF CONTENTS (populated at end)
    # =========================================================================
    toc_slide = next_slide("Table of Contents", "MODULE 1 ROADMAP")

    # =========================================================================
    # PART A: COURSE OVERVIEW & FOUNDATIONS OF AI
    # =========================================================================
    sl = next_slide("Course Overview & Examination Scheme", "PART A: COURSE & AI FOUNDATIONS", mark_section="PartA")
    add_text_box(sl, 0.55, 1.30, 12.2, 0.36, [
        ("Teaching & Examination Scheme  (SECE4221 – Artificial Intelligence):", 18.5, True, NAVY, 0)
    ])
    add_styled_table(
        sl,
        [
            ["Theory Hrs", "Practical Hrs", "Tutorial", "Credits", "Theory (CE / ESE)", "Practical (CE / ESE)", "Total Marks"],
            ["3 Hours/Wk", "2 Hours/Wk", "0", "4", "40  +  60  =  100", "40  +  60  =  100", "200 Marks"],
        ],
        0.55, 1.70, 12.23, 1.05,
        col_widths_in=[1.45, 1.55, 1.10, 1.05, 2.35, 2.53, 2.20],
        font_size=16.5, center_cols={0, 1, 2, 3, 4, 5, 6},
    )
    add_text_box(sl, 0.55, 2.88, 12.2, 0.36, [("Core Course Content Roadmap (Modules 1 – 4):", 18.5, True, TEAL, 0)])
    add_styled_table(
        sl,
        [
            ["Module", "Core Topics Covered"],
            ["1. Introduction to AI", "The AI Problems, Underlying Assumption, AI Techniques, Applications, Major Areas & History of AI."],
            ["2. Search Techniques", "State Space Search, Production Systems, BFS, DFS, Hill Climbing, Best-First Search & A* Algorithm."],
            ["3. Knowledge Rep.", "Propositional & Predicate Logic, Resolution, Semantic Networks, Frames, Forward/Backward & Uncertain Reasoning."],
            ["4. Intro to Prolog", "Converting English to Prolog Facts & Rules, Goals, Variables, Control Structures & Arithmetic Operators."],
        ],
        0.55, 3.26, 12.23, 3.55,
        col_widths_in=[2.65, 9.58], font_size=15.8, header_fill=TEAL,
    )
    add_notes(sl, "Briefly introduce the 4-credit evaluation scheme: 100 marks for theory and 100 for practicals. Show how Module 1 builds the conceptual base for Search (Module 2), Logic (Module 3), and Prolog coding (Module 4).")

    sl = next_slide("What is Artificial Intelligence?", "PART A: COURSE & AI FOUNDATIONS")
    add_card(sl, 0.55, 1.38, 5.95, 1.55, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 5.60, 1.35, [
        ("Artificial", 22, True, NAVY, 4),
        ("Something created or designed by humans rather than occurring naturally.", 18.5, False, CHARCOAL, 0),
    ])
    add_card(sl, 6.83, 1.38, 5.95, 1.55, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.00, 1.48, 5.60, 1.35, [
        ("Intelligence", 22, True, TEAL, 4),
        ("The ability to learn, understand, think, solve problems and make smart decisions.", 18.5, False, CHARCOAL, 0),
    ])

    add_card(sl, 0.55, 3.12, 12.23, 1.35, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.75, 3.22, 11.83, 1.15, [
        ("Formal Definition of Artificial Intelligence:", 21, True, NAVY, 4),
        ("AI is a branch of Computer Science focused on developing machines and computer programs that perform tasks which normally require human intelligence.", 19, False, CHARCOAL, 0),
    ])

    caps = [
        ("Learn", "Learn from data"),
        ("Understand", "Understand text & info"),
        ("Solve", "Solve complex problems"),
        ("Decide", "Make smart decisions"),
        ("Perceive", "Recognise images & speech"),
    ]
    for idx, (head, desc) in enumerate(caps):
        cx = 0.55 + idx * 2.48
        add_card(sl, cx, 4.70, 2.30, 1.95, fill=WHITE, border=TEAL if idx % 2 else NAVY, border_pt=1.4)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(4.70), Inches(2.30), Inches(0.10))
        bar.fill.solid(); bar.fill.fore_color.rgb = TEAL if idx % 2 else NAVY; no_border(bar)
        add_text_box(sl, cx + 0.12, 4.92, 2.06, 1.55, [
            (head, 20, True, NAVY, 8),
            (desc, 17, False, CHARCOAL, 0),
        ], align=PP_ALIGN.CENTER)
    add_notes(sl, "Start by breaking AI into its two simple words: Artificial + Intelligence. Explain that AI does not just store data; it enables computers to learn patterns, understand language, and make decisions.")

    sl = next_slide("Real-Life Example: Google Maps & Daily AI", "PART A: COURSE & AI FOUNDATIONS")
    # Left interactive Google Maps scenario
    add_card(sl, 0.55, 1.38, 6.45, 5.42, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.4)
    add_text_box(sl, 0.72, 1.48, 6.10, 0.42, [("Real-Life Decision: Surat → PPSU", 21, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.95, 6.10, 1.95, [
        "Collects live data about roads, speed and traffic.",
        "Analyses multiple available routes automatically.",
        "Detects traffic jams or road closures early.",
    ], size_pt=17.5, space_after=6)

    # Interactive editable Road A vs Road B choice cards
    add_card(sl, 0.78, 3.92, 2.85, 1.55, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.8)
    add_text_box(sl, 0.88, 4.02, 2.65, 1.35, [
        ("Road A  ✓ Recommended", 17.5, True, GREEN_NODE, 6),
        ("10 Minutes  •  Less Traffic", 17, True, CHARCOAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(sl, 3.88, 3.92, 2.85, 1.55, fill=LIGHT_RED_BG, border=RED_ACCENT, border_pt=1.4)
    add_text_box(sl, 3.98, 4.02, 2.65, 1.35, [
        ("Road B  ✕ Avoided", 17.5, True, RED_ACCENT, 6),
        ("30 Minutes  •  Heavy Traffic", 17, False, CHARCOAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(sl, 0.78, 5.62, 5.95, 0.98, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.2)
    add_text_box(sl, 0.92, 5.68, 5.65, 0.85, [
        ("How AI Helps: Analyses info, spots patterns & picks Road A automatically!", 16.8, True, NAVY, 0)
    ], valign=MSO_ANCHOR.MIDDLE)

    # Right Daily AI Examples
    add_card(sl, 7.20, 1.38, 5.58, 5.42, fill=WHITE, border=TEAL, border_pt=1.4)
    add_text_box(sl, 7.38, 1.48, 5.20, 0.42, [("Everyday AI You Already Use", 20, True, TEAL, 0)])
    daily_examples = [
        ("ChatGPT: ", "Understands questions & generates clear answers."),
        ("YouTube: ", "Recommends videos matching your interests."),
        ("Face Unlock: ", "Recognises facial features to unlock phones."),
        ("Voice Assistants: ", "Respond to spoken commands (Siri / Alexa)."),
        ("Self-Driving Cars: ", "Detect roads, traffic signals & obstacles."),
    ]
    add_bullet_list(sl, 7.35, 2.00, 5.25, 4.65, daily_examples, size_pt=18.0, space_after=11)
    add_notes(sl, "Ask students how they check traffic before coming to PPSU. Point out Road A vs Road B: Google Maps turns real-time traffic data into an automated decision, just like YouTube and Face Unlock.")

    sl = next_slide("Four Approaches to AI (Russell & Norvig)", "PART A: COURSE & AI FOUNDATIONS")
    add_text_box(sl, 0.55, 1.28, 12.23, 0.50, [
        ("Classified along two key dimensions:  Think vs. Act   ×   Human-like vs. Rational", 19.5, True, TEAL, 0)
    ])
    quads = [
        (0.55, 1.85, "1. Thinking Humanly", "Cognitive Modelling", "Models how humans think & learn.", "Example: Simulating human learning.", NAVY, LIGHT_BLUE_BG),
        (6.83, 1.85, "2. Thinking Rationally", "Laws of Thought", "Uses strict formal logical rules.", "Example: Solving mathematical proofs.", TEAL, LIGHT_TEAL_BG),
        (0.55, 4.40, "3. Acting Humanly", "Turing Test Approach", "Behaves like a human in actions.", "Example: Conversational chatbot.", TEAL, LIGHT_GREY_BG),
        (6.83, 4.40, "4. Acting Rationally", "Rational Agent Approach", "Chooses the best action for the goal.", "Example: Self-driving car picking safe route.", GREEN_NODE, LIGHT_GREEN_BG),
    ]
    for qx, qy, qt, qsub, qdesc, qex, qcol, qfill in quads:
        add_card(sl, qx, qy, 5.95, 2.35, fill=qfill, border=qcol, border_pt=1.6)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(qx), Inches(qy), Inches(0.14), Inches(2.35))
        bar.fill.solid(); bar.fill.fore_color.rgb = qcol; no_border(bar)
        add_text_box(sl, qx + 0.26, qy + 0.14, 5.55, 2.08, [
            (qt, 21, True, qcol, 3),
            (qsub, 15.5, True, MUTED, 6),
            (qdesc, 18.0, False, CHARCOAL, 6),
            (qex, 17.0, True, NAVY, 0),
        ])
    add_notes(sl, "Use a math problem example: Thinking Humanly studies how a student thinks step by step; Thinking Rationally checks logical rules; Acting Humanly explains it like a student; Acting Rationally picks the fastest valid method.")

    sl = next_slide("The Turing Test (Alan Turing, 1950)", "PART A: COURSE & AI FOUNDATIONS")
    # Top Interactive Chat Diagram
    add_card(sl, 0.55, 1.38, 3.00, 3.15, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.6)
    add_text_box(sl, 0.70, 1.50, 2.70, 2.90, [
        ("Human Evaluator (C)", 19, True, NAVY, 10),
        ("Asks text questions without seeing either participant.", 16.5, False, CHARCOAL, 12),
        ("Q: \"What would you do if you feel sad?\"", 15.5, True, TEAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_connector_line(sl, 3.58, 2.35, 4.45, 2.05, NAVY, 2.0, True)
    add_connector_line(sl, 3.58, 3.55, 4.45, 3.85, TEAL, 2.0, True)

    add_card(sl, 4.50, 1.38, 4.05, 1.45, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.4)
    add_text_box(sl, 4.65, 1.46, 3.75, 1.30, [
        ("Hidden Participant A  (Human)", 17.5, True, NAVY, 4),
        ("\"I would talk to a friend or listen to music.\"", 16.0, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)

    add_card(sl, 4.50, 3.08, 4.05, 1.45, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.4)
    add_text_box(sl, 4.65, 3.16, 3.75, 1.30, [
        ("Hidden Participant B  (AI Machine)", 17.5, True, TEAL, 4),
        ("\"I might listen to music, walk, or talk to someone.\"", 16.0, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)

    # Right Decision & Capabilities
    add_card(sl, 8.75, 1.38, 4.03, 3.15, fill=WHITE, border=ACCENT_BLUE, border_pt=1.5)
    add_text_box(sl, 8.92, 1.48, 3.70, 0.42, [("4 Capabilities to Pass Test:", 19, True, NAVY, 0)])
    add_bullet_list(sl, 8.90, 1.98, 3.72, 2.40, [
        ("NLP: ", "Communicate in natural language."),
        ("Knowledge Rep.: ", "Store facts & context."),
        ("Auto Reasoning: ", "Answer & draw conclusions."),
        ("Machine Learning: ", "Adapt & spot patterns."),
    ], size_pt=16.5, space_after=8)

    add_card(sl, 0.55, 4.76, 12.23, 2.00, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.5)
    add_text_box(sl, 0.75, 4.86, 11.83, 1.80, [
        ("How Does Passing Work?", 19.5, True, GREEN_NODE, 6),
        ("• Purpose: Evaluates whether a machine exhibits human-like conversational behaviour.", 17.5, False, CHARCOAL, 4),
        ("• Pass Condition: If the human evaluator cannot reliably tell which participant is the machine, the machine passes!", 17.5, True, NAVY, 0),
    ])
    add_notes(sl, "Walk through the live dialogue example: if a user asks Person A and AI B what they do when sad and cannot distinguish their answers, the AI passes the Turing Test.")

    sl = next_slide("Criticism of the Turing Test", "PART A: COURSE & AI FOUNDATIONS")
    add_card(sl, 0.55, 1.38, 5.95, 3.65, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 5.60, 0.44, [("1. Chinese Room Argument (Searle, 1980)", 19.5, True, AMBER_NODE, 0)])
    add_bullet_list(sl, 0.72, 2.00, 5.60, 2.90, [
        "A person who knows no Chinese sits inside a closed room.",
        "Receives Chinese notes and uses an English rulebook to craft Chinese replies.",
        "Outsiders think the person understands Chinese.",
        ("Reality: ", "Only following rules without true understanding!"),
    ], size_pt=17.5, space_after=8)

    add_card(sl, 6.83, 1.38, 5.95, 3.65, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.5)
    add_text_box(sl, 7.00, 1.48, 5.60, 0.44, [("2. CAPTCHA — Reverse Turing Test", 19.5, True, NAVY, 0)])
    add_bullet_list(sl, 7.00, 2.00, 5.60, 2.90, [
        "Machine tests whether a website visitor is a human or an automated bot.",
        "Protects login, forms, and ticket sites from spam bots.",
        ("Real Example: ", "\"Select all squares with traffic lights.\""),
        "Automated visual reasoning challenges differentiate humans.",
    ], size_pt=17.5, space_after=8)

    add_card(sl, 0.55, 5.25, 12.23, 1.50, fill=LIGHT_RED_BG, border=RED_ACCENT, border_pt=1.5)
    add_text_box(sl, 0.75, 5.34, 11.83, 1.32, [
        ("Key Limitations of the Turing Test:", 19.5, True, RED_ACCENT, 4),
        ("• Mainly measures surface conversational imitation — NOT true comprehension or consciousness.", 17.5, False, CHARCOAL, 4),
        ("• A system can produce convincing answers using pattern matching without knowing meaning.", 17.5, False, CHARCOAL, 0),
    ])
    add_notes(sl, "Emphasise John Searle's key question: does giving a right answer automatically mean understanding it? Connect CAPTCHA to everyday logins as the exact opposite—a Reverse Turing Test.")

    # =========================================================================
    # PART B: TYPES OF AI, INTELLIGENCE & DEEP LEARNING
    # =========================================================================
    sl = next_slide("Types of AI Based on Capability: Narrow vs General", "PART B: TYPES OF AI & LEARNING", tsize=28.0, mark_section="PartB")
    # Narrow AI Card + Voice Assistant Photo
    add_card(sl, 0.55, 1.38, 5.95, 5.42, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 5.60, 0.42, [("1. Narrow AI (Weak AI)  [Available Today]", 19.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.96, 5.60, 1.80, [
        "Designed & trained to perform one specific task.",
        "Cannot act across all human intellectual tasks.",
        ("Examples: ", "Face Unlock, Spam Filters, Chess, Siri/Alexa."),
    ], size_pt=16.8, space_after=6)
    add_framed_picture(sl, os.path.join(media_dir, "slide09_shape4.png"), 1.65, 3.84, 3.75, 2.80, border=NAVY, caption="Narrow AI: Voice Assistant")

    # General AI Card + Brain Circuit Photo
    add_card(sl, 6.83, 1.38, 5.95, 5.42, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.00, 1.48, 5.60, 0.42, [("2. General AI (Strong AI)  [Under Research]", 19.5, True, TEAL, 0)])
    add_bullet_list(sl, 7.00, 1.96, 5.60, 1.80, [
        "Aims to perform varied tasks at full human level.",
        "Can learn & transfer skills across different domains.",
        ("Status: ", "Not yet achieved in real-world AI systems."),
    ], size_pt=16.8, space_after=6)
    add_framed_picture(sl, os.path.join(media_dir, "slide10_shape4.png"), 7.48, 3.84, 4.65, 2.80, border=TEAL, caption="General AI: Human-Level Reasoning")
    add_notes(sl, "Compare Narrow AI to a student who excels only at mathematics, versus General AI which can teach DBMS, write programs, and solve logic across any domain—something not yet achieved.")

    sl = next_slide("Super AI & Capability Comparison Spectrum", "PART B: TYPES OF AI & LEARNING")
    add_card(sl, 0.55, 1.38, 6.40, 3.45, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 6.05, 0.42, [("3. Super AI  [Hypothetical Future]", 20.5, True, AMBER_NODE, 0)])
    add_bullet_list(sl, 0.72, 2.00, 6.05, 2.70, [
        "Hypothetical AI that surpasses human intelligence in almost every field.",
        "Could outperform humans in scientific research, medical breakthroughs, creativity & complex decisions.",
        ("Current Reality: ", "Does not exist yet; purely theoretical."),
    ], size_pt=17.8, space_after=9)

    add_framed_picture(sl, os.path.join(media_dir, "slide11_shape4.png"), 7.15, 1.38, 5.63, 3.45, border=AMBER_NODE, caption="Super AI: Surpassing Human Capability")

    # Progression spectrum strip
    add_text_box(sl, 0.55, 4.98, 12.23, 0.36, [("AI Evolution Spectrum:", 18.5, True, NAVY, 0)])
    stages = [
        ("Stage 1: Narrow AI", "Single-Task • Exists Now", GREEN_NODE, LIGHT_GREEN_BG),
        ("Stage 2: General AI", "Human-Level • Future Goal", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("Stage 3: Super AI", "Beyond Human • Hypothetical", AMBER_NODE, LIGHT_AMBER_BG),
    ]
    for idx, (st, sd, col, fill) in enumerate(stages):
        sx = 0.55 + idx * 4.22
        add_card(sl, sx, 5.38, 3.78, 1.40, fill=fill, border=col, border_pt=1.5)
        add_text_box(sl, sx + 0.12, 5.48, 3.54, 1.20, [
            (st, 19, True, col, 6),
            (sd, 16.5, False, CHARCOAL, 0),
        ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        if idx < 2:
            add_arrow_box(sl, sx + 3.82, 5.94, 0.36, 0.28, TEAL, "right")
    add_notes(sl, "Walk students through the 3-stage capability ladder: every AI tool we use today—from ChatGPT to Face Unlock—falls under Narrow AI.")

    sl = next_slide("What is Intelligence? (5 Core Components)", "PART B: TYPES OF AI & LEARNING")
    add_card(sl, 0.55, 1.38, 12.23, 1.05, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.5)
    add_text_box(sl, 0.75, 1.46, 11.83, 0.88, [
        ("Intelligence is the ability to acquire knowledge, understand information, solve problems and adapt to new situations.", 19.5, True, NAVY, 0)
    ], valign=MSO_ANCHOR.MIDDLE)

    add_styled_table(
        sl,
        [
            ["Component", "Meaning", "Real-Life Example"],
            ["Reasoning", "Drawing logical conclusions from facts & evidence.", "Solving a logic puzzle or proving a theorem."],
            ["Learning", "Improving performance through past experience.", "Learning from mistakes in exams or spam feedback."],
            ["Problem Solving", "Searching & selecting steps toward a solution.", "Finding the shortest traffic route on Google Maps."],
            ["Perception", "Interpreting signals from surroundings (vision/audio).", "Recognising a face or traffic sign via camera."],
            ["Language", "Understanding & generating human communication.", "Speaking, reading and replying clearly in English."],
        ],
        0.55, 2.62, 12.23, 4.18,
        col_widths_in=[2.45, 5.05, 4.73], font_size=17.0, header_fill=NAVY,
    )
    add_notes(sl, "Highlight that intelligence is not mere memorisation; all five components work together whenever a human or an AI adapts to a new problem.")

    sl = next_slide("Human Intelligence vs Artificial Intelligence", "PART B: TYPES OF AI & LEARNING")
    add_styled_table(
        sl,
        [
            ["Aspect", "Human Intelligence", "Artificial Intelligence"],
            ["Learning", "Learns from very few examples & life experiences.", "Often needs large training datasets."],
            ["Speed", "Slower at massive numerical calculations.", "Extremely fast in computational tasks."],
            ["Common Sense", "Naturally developed through everyday life.", "Often limited and fragile outside training."],
            ["Emotions", "Experiences genuine feelings & empathy.", "Can only imitate emotional expressions."],
            ["Fatigue", "Gets tired and needs rest.", "Can run 24×7 continuously (given power)."],
            ["Creativity", "Generates truly original ideas & intuition.", "Recombines learned patterns into new outputs."],
            ["Consistency", "Performance varies with mood & stress.", "Gives consistent results under identical inputs."],
        ],
        0.55, 1.38, 12.23, 5.42,
        col_widths_in=[2.15, 5.04, 5.04], font_size=16.5, header_fill=TEAL,
    )
    add_notes(sl, "Discuss how humans and AI complement each other: AI brings raw speed, memory and zero fatigue, while humans bring common sense, empathy and broad adaptability.")

    sl = next_slide("AI, Machine Learning & Deep Learning", "PART B: TYPES OF AI & LEARNING")
    # Left: Editable concentric Cambria nested diagram (AI -> ML -> DL)
    add_card(sl, 0.55, 1.38, 5.45, 5.42, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.4)
    add_text_box(sl, 0.72, 1.46, 5.10, 0.38, [("Nested Relationship (Cambria Diagram)", 18.5, True, NAVY, 0)], align=PP_ALIGN.CENTER)

    # Outer Circle: AI
    ai_c = sl.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.84), Inches(1.88), Inches(4.88), Inches(4.82))
    ai_c.fill.solid(); ai_c.fill.fore_color.rgb = LIGHT_BLUE_BG; set_border(ai_c, NAVY, 2.0)
    add_text_box(sl, 1.38, 2.15, 3.80, 0.65, [
        ("Artificial Intelligence (AI)", 14.8, True, NAVY, 1),
        ("Rules, Logic, Search & Learning", 13.0, False, CHARCOAL, 0),
    ], align=PP_ALIGN.CENTER, margin_in=0.01)

    # Middle Circle: ML
    ml_c = sl.shapes.add_shape(MSO_SHAPE.OVAL, Inches(1.24), Inches(2.96), Inches(4.08), Inches(3.62))
    ml_c.fill.solid(); ml_c.fill.fore_color.rgb = RGBColor(147, 197, 253); set_border(ml_c, ACCENT_BLUE, 2.0)
    add_text_box(sl, 1.65, 3.22, 3.26, 0.62, [
        ("Machine Learning (ML)", 14.8, True, NAVY, 1),
        ("Learns Patterns from Data", 13.0, False, CHARCOAL, 0),
    ], align=PP_ALIGN.CENTER, margin_in=0.01)

    # Inner Circle: DL
    dl_c = sl.shapes.add_shape(MSO_SHAPE.OVAL, Inches(1.82), Inches(4.14), Inches(2.92), Inches(2.30))
    dl_c.fill.solid(); dl_c.fill.fore_color.rgb = NAVY; set_border(dl_c, TEAL, 2.0)
    add_text_box(sl, 1.98, 4.66, 2.60, 1.15, [("Deep Learning (DL)\nMulti-Layer Neural\nNetworks", 15.8, True, WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # Right: Definitions + Remember Rule Card
    defs = [
        ("1. Artificial Intelligence (AI)", "Enables machines to mimic human intelligence (e.g. rule-based chess).", NAVY, LIGHT_BLUE_BG),
        ("2. Machine Learning (ML)  — Subset of AI", "Learns patterns from data to make predictions (e.g. spam filters).", TEAL, LIGHT_TEAL_BG),
        ("3. Deep Learning (DL)  — Subset of ML", "Uses multi-layer neural networks for complex patterns (e.g. face/digit recognition).", ACCENT_BLUE, LIGHT_GREY_BG),
    ]
    for idx, (h, d, col, fl) in enumerate(defs):
        dy = 1.38 + idx * 1.30
        add_card(sl, 6.20, dy, 6.58, 1.16, fill=fl, border=col, border_pt=1.4)
        add_text_box(sl, 6.36, dy + 0.08, 6.26, 1.00, [
            (h, 18.0, True, col, 3),
            (d, 16.2, False, CHARCOAL, 0),
        ])

    add_card(sl, 6.20, 5.28, 6.58, 1.52, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 6.36, 5.34, 6.26, 1.40, [
        ("Key Exam Rule — Remember:", 17.5, True, AMBER_NODE, 3),
        ("✓ Every DL system is ML, and every ML system is AI.", 16.0, True, NAVY, 2),
        ("✕ NOT every AI system uses ML (symbolic/rule systems are AI too!).", 16.0, False, CHARCOAL, 0),
    ])
    add_notes(sl, "Use handwritten digit recognition (0-9): AI recognises the digit overall, ML learns from labelled examples, and Deep Learning uses multi-layer neural networks.")

    # =========================================================================
    # PART C: INTELLIGENT AGENTS & PEAS
    # =========================================================================
    sl = next_slide("What is an Intelligent Agent?", "PART C: INTELLIGENT AGENTS", mark_section="PartC")
    # Left Definitions + Formula
    add_card(sl, 0.55, 1.38, 5.75, 2.25, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.4)
    add_text_box(sl, 0.72, 1.48, 5.40, 2.05, [
        ("Agent vs Intelligent Agent", 19.5, True, NAVY, 6),
        ("• Agent: Observes surroundings and acts on inputs.", 17.0, False, CHARCOAL, 5),
        ("• Intelligent Agent: Observes environment & chooses suitable actions to achieve a Goal.", 17.0, False, CHARCOAL, 5),
        ("• Rational Agent: Picks action expected to give best outcome.", 17.0, True, TEAL, 0),
    ])

    add_card(sl, 0.55, 3.80, 5.75, 1.55, fill=WHITE, border=NAVY, border_pt=1.4)
    add_text_box(sl, 0.72, 3.88, 5.40, 1.40, [
        ("3 Core Components:", 18.5, True, NAVY, 4),
        ("• Sensors: Collect percepts from the environment.", 16.2, False, CHARCOAL, 3),
        ("• Logic: Processes info & selects action.", 16.2, False, CHARCOAL, 3),
        ("• Actuators: Execute physical/digital actions.", 16.2, False, CHARCOAL, 0),
    ])

    add_card(sl, 0.55, 5.52, 5.75, 1.28, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.6)
    add_text_box(sl, 0.72, 5.60, 5.40, 1.12, [
        ("Agent  =  Architecture  +  Agent Program", 18.5, True, GREEN_NODE, 4),
        ("Architecture: Physical/computing platform   |   Program: Decision logic", 15.2, False, CHARCOAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # Right Editable Agent-Environment Diagram (replaces static slide18 diagram in crisp Cambria)
    add_card(sl, 6.50, 1.38, 6.28, 5.42, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 6.65, 1.48, 5.98, 0.36, [("Agent – Environment Interaction Loop", 19, True, NAVY, 0)], align=PP_ALIGN.CENTER)

    # Agent Outer Box
    add_card(sl, 6.80, 2.02, 2.75, 4.45, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.8, radius=0.06)
    add_text_box(sl, 6.90, 2.08, 2.55, 0.36, [("AGENT", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER)
    for bi, (lbl, bcol) in enumerate([("Sensors", TEAL), ("AI Logic", NAVY), ("Actuators", ACCENT_BLUE)]):
        by = 2.60 + bi * 1.25
        add_card(sl, 7.12, by, 2.10, 0.78, fill=bcol, border=None, radius=0.08)
        add_text_box(sl, 7.15, by + 0.08, 2.04, 0.62, [(lbl, 18, True, WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        if bi < 2:
            add_connector_line(sl, 8.17, by + 0.80, 8.17, by + 1.22, NAVY, 2.0, True)

    # Environment Box
    add_card(sl, 10.65, 2.35, 1.85, 3.85, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.8, radius=0.06)
    add_text_box(sl, 10.72, 3.85, 1.71, 0.85, [("Environment", 18.5, True, AMBER_NODE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # Percepts arrow (Env -> Sensors) & Actions arrow (Actuators -> Env)
    add_connector_line(sl, 10.62, 2.98, 9.25, 2.98, TEAL, 2.2, True)
    add_text_box(sl, 9.38, 2.58, 1.20, 0.36, [("Percepts", 15.5, True, TEAL, 0)], align=PP_ALIGN.CENTER)
    add_connector_line(sl, 9.25, 5.48, 10.62, 5.48, NAVY, 2.2, True)
    add_text_box(sl, 9.38, 5.08, 1.20, 0.36, [("Actions", 15.5, True, NAVY, 0)], align=PP_ALIGN.CENTER)
    add_notes(sl, "Give everyday examples: an automatic mall door (sensor detects person -> actuator opens door) and a robot vacuum cleaner (dirt/obstacle sensors -> wheels and brushes).")

    sl = next_slide("Examples of Intelligent Agents & Self-Driving Walk-Through", "PART C: INTELLIGENT AGENTS", tsize=27.0)
    add_styled_table(
        sl,
        [
            ["Agent", "Sensors (Input)", "Actuators (Output)"],
            ["Human", "Eyes, ears, skin, nose", "Hands, legs, voice"],
            ["Robot Vacuum", "Cameras, bump sensors, dirt sensors", "Wheels, brushes, suction fan"],
            ["Self-Driving Car", "Cameras, Radar, LiDAR, GPS", "Steering, brakes, accelerator"],
            ["AI Chatbot", "User text / voice input", "Generated text / voice replies"],
        ],
        0.55, 1.38, 12.23, 3.25,
        col_widths_in=[2.50, 4.90, 4.83], font_size=17.0, header_fill=NAVY,
    )
    add_text_box(sl, 0.55, 4.78, 12.23, 0.36, [("Live Action Flow — Consider a Self-Driving Car:", 18.5, True, TEAL, 0)])
    car_flow = [
        ("1. Sensors", "Cameras & radar scan road, pedestrians & signals.", TEAL, LIGHT_TEAL_BG),
        ("2. AI Logic", "Analyses traffic & predicts safe path.", NAVY, LIGHT_BLUE_BG),
        ("3. Actuators", "Controls steering, brakes & speed.", GREEN_NODE, LIGHT_GREEN_BG),
        ("4. Goal", "Reaches destination safely on time.", AMBER_NODE, LIGHT_AMBER_BG),
    ]
    for ci, (ct, cd, col, fl) in enumerate(car_flow):
        cx = 0.55 + ci * 3.16
        add_card(sl, cx, 5.20, 2.78, 1.55, fill=fl, border=col, border_pt=1.4)
        add_text_box(sl, cx + 0.10, 5.28, 2.58, 1.38, [
            (ct, 17.5, True, col, 4),
            (cd, 15.2, False, CHARCOAL, 0),
        ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        if ci < 3:
            add_arrow_box(sl, cx + 2.82, 5.84, 0.30, 0.25, NAVY, "right")
    add_notes(sl, "Clarify sensors vs actuators cleanly: sensors always bring input INTO the system, while actuators perform output actions ON the environment.")

    sl = next_slide("PEAS Framework: Automated Taxi", "PART C: INTELLIGENT AGENTS")
    add_text_box(sl, 0.55, 1.30, 6.95, 0.40, [
        ("PEAS describes an agent's complete task environment:", 17.5, True, TEAL, 0)
    ])
    add_styled_table(
        sl,
        [
            ["PEAS", "Meaning", "Automated Taxi Example"],
            ["P", "Performance Measure", "Safety, comfort, legal driving, minimum time & cost."],
            ["E", "Environment", "Roads, traffic, pedestrians, passengers & weather."],
            ["A", "Actuators", "Steering wheel, brakes, accelerator, horn & display."],
            ["S", "Sensors", "Cameras, GPS, LiDAR, radar, speedometer & sonar."],
        ],
        0.55, 1.76, 6.95, 5.00,
        col_widths_in=[0.80, 2.15, 4.00], font_size=16.0, header_fill=NAVY, center_cols={0},
    )
    add_framed_picture(
        sl, os.path.join(media_dir, "slide06_shape3.png"),
        7.70, 1.38, 5.08, 5.38,
        border=TEAL, caption="Autonomous Vehicle Sensors & Actuators Architecture",
    )
    add_notes(sl, "Explain PEAS using an Uber/auto ride: passengers judge safety and travel time (P), roads and traffic form (E), steering/brakes are (A), and cameras/GPS/radar act as (S).")

    # =========================================================================
    # PART D: AI PROBLEMS, ASSUMPTIONS & TECHNIQUES
    # =========================================================================
    sl = next_slide("The AI Problems: Mundane, Formal & Expert Tasks", "PART D: AI PROBLEMS & TECHNIQUES", mark_section="PartD")
    add_text_box(sl, 0.55, 1.28, 12.23, 0.42, [
        ("AI problems require reasoning, learning, perception & decision-making across three classic categories:", 18.0, True, CHARCOAL, 0)
    ])
    cats = [
        ("1. Mundane Tasks", "Everyday human skills", [
            "Understanding human speech.",
            "Recognising faces & objects.",
            "Natural language understanding.",
            "Controlling physical robots.",
        ], TEAL, LIGHT_TEAL_BG),
        ("2. Formal Tasks", "Clear mathematical/game rules", [
            "Chess, Checkers & board games.",
            "Solving mathematics problems.",
            "Formal logical reasoning.",
            "Proving mathematical theorems.",
        ], NAVY, LIGHT_BLUE_BG),
        ("3. Expert Tasks", "Deep specialist knowledge", [
            "Medical diagnosis & MRI checks.",
            "Complex engineering design.",
            "Financial fraud & risk analysis.",
            "Machine fault detection.",
        ], GREEN_NODE, LIGHT_GREEN_BG),
    ]
    for idx, (ct, cs, cbul, col, fl) in enumerate(cats):
        cx = 0.55 + idx * 4.18
        add_card(sl, cx, 1.82, 3.88, 4.92, fill=fl, border=col, border_pt=1.6)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(1.82), Inches(3.88), Inches(0.12))
        bar.fill.solid(); bar.fill.fore_color.rgb = col; no_border(bar)
        add_text_box(sl, cx + 0.16, 2.02, 3.56, 0.72, [
            (ct, 20.5, True, col, 2),
            (cs, 15.5, True, MUTED, 0),
        ])
        add_bullet_list(sl, cx + 0.14, 2.85, 3.60, 3.75, cbul, size_pt=17.5, space_after=12)
    add_notes(sl, "Note the historical surprise: early AI focused on Formal Tasks like chess first, yet later researchers discovered Everyday Mundane tasks like vision and walking are far harder!")

    sl = next_slide("Moravec's Paradox: Easy Tasks Difficult for Computers?", "PART D: AI PROBLEMS & TECHNIQUES", tsize=28.0)
    add_card(sl, 0.55, 1.38, 12.23, 0.92, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 0.75, 1.44, 11.83, 0.80, [
        ("Moravec's Paradox: Tasks effortless for humans (walking, seeing, humour) are hard for AI, while hard math/chess can be easier for AI.", 18.0, True, NAVY, 0)
    ], valign=MSO_ANCHOR.MIDDLE)

    add_styled_table(
        sl,
        [
            ["Task", "Difficulty for Humans", "Difficulty for Computers / AI"],
            ["Playing Chess", "Hard — needs study & years of practice", "Easy for specialised chess programs (rules-driven)"],
            ["Recognising Faces", "Effortless for humans in milliseconds", "Needs deep vision algorithms & massive data"],
            ["Walking on Uneven Ground", "Natural skill learned in childhood", "Difficult sensor-motor control for robots"],
            ["Understanding Jokes", "Usually easy through social context", "Hard due to sarcasm & common-sense context"],
        ],
        0.55, 2.45, 12.23, 2.95,
        col_widths_in=[2.85, 4.45, 4.93], font_size=16.0, header_fill=NAVY,
    )
    add_card(sl, 0.55, 5.55, 12.23, 1.25, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.4)
    add_text_box(sl, 0.75, 5.62, 11.83, 1.12, [
        ("Why Does This Happen?", 18.0, True, TEAL, 3),
        ("• Humans evolve everyday skills unconsciously over years, while computers need explicit algorithms, training data, and find common-sense knowledge very hard to encode.", 16.5, False, CHARCOAL, 0),
    ])
    add_notes(sl, "Ask students: why can a computer beat a Grandmaster at chess yet struggle to fold laundry or walk cleanly on rocky stairs? That captures Moravec's Paradox.")

    sl = next_slide("Underlying Assumption: Physical Symbol System Hypothesis", "PART D: AI PROBLEMS & TECHNIQUES", tsize=27.0)
    add_card(sl, 0.55, 1.38, 12.23, 1.10, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.6)
    add_text_box(sl, 0.75, 1.46, 11.83, 0.94, [
        ("Physical Symbol System Hypothesis (Newell & Simon):", 18.5, True, NAVY, 3),
        ("\"A physical symbol system has the necessary and sufficient means for general intelligent action.\"", 18.0, True, TEAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)

    add_card(sl, 0.55, 2.66, 6.25, 4.14, fill=WHITE, border=TEAL, border_pt=1.4)
    add_text_box(sl, 0.72, 2.76, 5.90, 0.40, [("4 Important Terms:", 19.5, True, TEAL, 0)])
    add_bullet_list(sl, 0.72, 3.24, 5.90, 3.45, [
        ("Physical Symbol System: ", "Physical machine that stores & processes symbols."),
        ("Symbols: ", "Tokens representing objects, facts or ideas."),
        ("Symbol Structures: ", "Meaningful groups/expressions of symbols."),
        ("Processes: ", "Operations (copy, modify, combine) on symbols."),
    ], size_pt=17.5, space_after=11)

    add_card(sl, 7.05, 2.66, 5.73, 1.98, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.5)
    add_text_box(sl, 7.22, 2.76, 5.40, 1.78, [
        ("1. Necessary Condition", 19.5, True, GREEN_NODE, 6),
        ("Any system capable of general intelligence MUST be able to manipulate symbols.", 17.5, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)

    add_card(sl, 7.05, 4.82, 5.73, 1.98, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 7.22, 4.92, 5.40, 1.78, [
        ("2. Sufficient Condition", 19.5, True, AMBER_NODE, 6),
        ("A sufficiently powerful symbol-processing system CAN achieve general intelligent action.", 17.5, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)
    add_notes(sl, "Explain that computers treat words, numbers and logic facts as symbols and manipulate them by rules—forming the backbone of classical symbolic AI (note: this is an influential hypothesis, not an absolute law).")

    sl = next_slide("AI Techniques: Need & 5 Core Characteristics", "PART D: AI PROBLEMS & TECHNIQUES")
    add_card(sl, 0.55, 1.38, 5.35, 5.42, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 5.00, 1.30, [
        ("What is an AI Technique?", 20, True, NAVY, 5),
        ("A method to capture, organise and apply knowledge efficiently to solve complex problems.", 17.5, False, CHARCOAL, 0),
    ])
    add_text_box(sl, 0.72, 2.88, 5.00, 0.40, [("Why Are AI Techniques Required?", 19.5, True, TEAL, 0)])
    add_bullet_list(sl, 0.72, 3.34, 5.00, 3.30, [
        "Real problems involve huge amounts of knowledge.",
        "Available knowledge may be incomplete or noisy.",
        "Facts and situations continuously change over time.",
        "Brute-force search over every state is too expensive.",
    ], size_pt=17.5, space_after=11)

    add_card(sl, 6.12, 1.38, 6.66, 5.42, fill=WHITE, border=TEAL, border_pt=1.5)
    add_text_box(sl, 6.30, 1.48, 6.30, 0.42, [("5 Key Characteristics of Good AI Techniques:", 19.5, True, TEAL, 0)])
    chars = [
        ("1. Generalisation: ", "Stores general rules instead of listing every single case."),
        ("2. Understandability: ", "Knowledge stays readable for people providing & checking it."),
        ("3. Modifiability: ", "Easy to update or correct as new facts arrive."),
        ("4. Handling Uncertainty: ", "Works reliably despite incomplete or noisy inputs."),
        ("5. Efficiency: ", "Guides search away from useless paths, saving time & memory."),
    ]
    add_bullet_list(sl, 6.28, 2.02, 6.34, 4.60, chars, size_pt=17.5, space_after=13)
    add_notes(sl, "Emphasise that instead of hard-coding a million separate situations, an AI technique stores compact general rules that handle unseen situations.")

    sl = next_slide("Case Study: Tic-Tac-Toe (3 AI Approaches)", "PART D: AI PROBLEMS & TECHNIQUES")
    add_card(sl, 0.55, 1.38, 7.25, 5.42, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.75, 1.48, 6.85, 0.42, [("Why Teach Tic-Tac-Toe in AI?", 21, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.98, 6.90, 2.10, [
        ("Game Objective: ", "Two players (X and O); align 3 marks in any row, column or diagonal to win."),
        ("AI Challenge: ", "Compare how different techniques pick the best move cleanly!"),
    ], size_pt=18.0, space_after=8)

    approaches = [
        ("Program 1: Lookup Table", "Pre-stored board answers (high memory, zero thinking).", TEAL),
        ("Program 2: Rule-Based & Magic Square", "Applies smart scoring/math rules to choose moves.", ACCENT_BLUE),
        ("Program 3: Search & Evaluation", "Looks ahead at future moves using Minimax.", GREEN_NODE),
    ]
    for ai_i, (at, ad, acol) in enumerate(approaches):
        ay = 4.10 + ai_i * 0.88
        add_card(sl, 0.75, ay, 6.85, 0.76, fill=WHITE, border=acol, border_pt=1.3)
        add_text_box(sl, 0.90, ay + 0.05, 6.55, 0.66, [
            {"space_after": 0, "runs": [(at + ": ", 16.5, True, acol), (ad, 16.0, False, CHARCOAL)]}
        ], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)

    add_framed_picture(
        sl, os.path.join(media_dir, "slide30_shape3.png"),
        8.00, 1.38, 4.78, 5.42,
        border=TEAL, caption="3×3 Game Board: Comparing Intelligence vs Table Lookup",
    )
    add_notes(sl, "Introduce Tic-Tac-Toe as our classic laboratory example showing progression from pure memorisation (Program 1) to rule logic (Program 2) to intelligent look-ahead search (Program 3).")

    sl = next_slide("Program 1: Lookup Table Approach", "PART D: AI PROBLEMS & TECHNIQUES")
    add_card(sl, 0.55, 1.38, 6.35, 3.60, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 6.00, 0.42, [("How Lookup Table Works:", 20, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.98, 6.00, 2.85, [
        "Encode the 9-cell board as a single 9-element vector.",
        ("Values: ", "0 = Blank,   1 = X,   2 = O."),
        "Use the board configuration directly as a table index.",
        ("Total Possible States: ", "3⁹ = 19,683 entries!"),
        "Retrieves the pre-saved move instantly.",
    ], size_pt=17.5, space_after=8)

    add_card(sl, 7.12, 1.38, 5.66, 3.60, fill=LIGHT_RED_BG, border=RED_ACCENT, border_pt=1.5)
    add_text_box(sl, 7.30, 1.48, 5.30, 0.42, [("Pros & Limitations:", 20, True, RED_ACCENT, 0)])
    add_bullet_list(sl, 7.28, 1.98, 5.34, 2.85, [
        ("Advantage: ", "Super fast runtime — just one table lookup."),
        ("Huge Memory: ", "Must store thousands of board states."),
        ("Pre-Built Cost: ", "Human must prepare moves in advance."),
        ("Zero Generalisation: ", "Cannot scale to Chess (~10¹²⁰ states)!"),
    ], size_pt=17.5, space_after=9)

    add_card(sl, 0.55, 5.18, 12.23, 1.62, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.4)
    add_text_box(sl, 0.75, 5.26, 11.83, 0.36, [("Sample 9-Element Board Vector Mapping  (Index 0 .. 8):", 17.5, True, TEAL, 0)])
    vec_vals = [("0 (Blank)", WHITE), ("1 (X)", LIGHT_BLUE_BG), ("2 (O)", LIGHT_TEAL_BG), ("1 (X)", LIGHT_BLUE_BG), ("0 (Blank)", WHITE), ("2 (O)", LIGHT_TEAL_BG), ("0 (Blank)", WHITE), ("0 (Blank)", WHITE), ("1 (X)", LIGHT_BLUE_BG)]
    for vi, (vt, vf) in enumerate(vec_vals):
        vx = 0.78 + vi * 1.32
        add_card(sl, vx, 5.74, 1.22, 0.84, fill=vf, border=NAVY, border_pt=1.2)
        add_text_box(sl, vx + 0.04, 5.78, 1.14, 0.76, [(vt, 14.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)
    add_notes(sl, "Point out that Program 1 does not think at all—it just looks up pre-written answers. With 3^9 = 19,683 states it barely fits Tic-Tac-Toe, but completely fails for larger games.")

    sl = next_slide("Program 2: Rule-Based Strategy (Product Method)", "PART D: AI PROBLEMS & TECHNIQUES", tsize=28.0)
    add_card(sl, 0.55, 1.38, 6.25, 2.25, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 5.90, 0.40, [("Prime Cell Encoding Trick:", 19.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.94, 5.90, 1.60, [
        {"runs": [("Blank = 2   |   Player X = 3   |   Player O = 5", 17.8, True, TEAL)]},
        "Multiply the 3 numbers in each row, column & diagonal.",
    ], size_pt=17.2, space_after=8)

    add_styled_table(
        sl,
        [
            ["Line Product", "Mathematical Meaning", "Action"],
            ["3 × 3 × 2 = 18", "Two X values + One Blank", "X Can Win Now!"],
            ["5 × 5 × 2 = 50", "Two O values + One Blank", "Block O Immediately!"],
        ],
        0.55, 3.80, 6.25, 2.95,
        col_widths_in=[1.75, 2.35, 2.15], font_size=15.8, header_fill=TEAL, center_cols={0},
    )

    add_card(sl, 7.05, 1.38, 5.73, 5.38, fill=LIGHT_GREY_BG, border=ACCENT_BLUE, border_pt=1.5)
    add_text_box(sl, 7.22, 1.48, 5.40, 0.42, [("4-Step Move Priority Strategy:", 20, True, NAVY, 0)])
    steps_p2 = [
        ("Step 1: Win Check", "If product == 18 (or AI win product), play the blank square to win immediately!", LIGHT_GREEN_BG, GREEN_NODE),
        ("Step 2: Block Check", "Else if opponent line product == 50, block their winning square!", LIGHT_RED_BG, RED_ACCENT),
        ("Step 3: Take Centre", "Else if the centre square is free, claim it for max lines.", LIGHT_BLUE_BG, NAVY),
        ("Step 4: Corner / Any", "Otherwise choose a free corner or any available square.", LIGHT_AMBER_BG, AMBER_NODE),
    ]
    for si, (st, sd, sf, sc) in enumerate(steps_p2):
        sy = 2.02 + si * 1.15
        add_card(sl, 7.25, sy, 5.33, 1.00, fill=sf, border=sc, border_pt=1.3)
        add_text_box(sl, 7.38, sy + 0.06, 5.08, 0.88, [
            (st, 16.5, True, sc, 2),
            (sd, 15.2, False, CHARCOAL, 0),
        ])
    add_notes(sl, "Show students why prime factors 2, 3, and 5 work cleanly: 3*3*2=18 uniquely signals two X marks and one empty cell, letting simple multiplication replace 19,683 table entries!")

    sl = next_slide("Program 2B: Magic Square Approach", "PART D: AI PROBLEMS & TECHNIQUES")
    add_card(sl, 0.55, 1.38, 6.65, 2.55, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 6.30, 0.40, [("Magic Square Property (Constant Sum = 15):", 19.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.94, 6.30, 1.90, [
        "Each cell of the 3×3 board holds numbers 1 to 9.",
        "Every row, column & diagonal adds up to exactly 15.",
        ("Win Check Formula: ", "Required Cell = 15 − (Cell₁ + Cell₂)"),
    ], size_pt=17.2, space_after=8)

    add_card(sl, 0.55, 4.12, 6.65, 2.68, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.6)
    add_text_box(sl, 0.72, 4.22, 6.30, 0.40, [("Worked Win Calculation Example:", 19.5, True, GREEN_NODE, 0)])
    add_bullet_list(sl, 0.72, 4.68, 6.30, 2.00, [
        ("Current X Positions: ", "Top-Left (8) and Centre (5)."),
        ("Calculate Needed Cell: ", "15 − (8 + 5) = 15 − 13 = 2."),
        ("Result: ", "Since cell 2 (Bottom-Right) is empty, X wins cleanly!"),
    ], size_pt=17.2, space_after=8)

    # Right Editable 3x3 Magic Square Interactive Grid
    add_card(sl, 7.45, 1.38, 5.33, 5.42, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.60, 1.48, 5.03, 0.40, [("3×3 Magic Square Grid", 19.5, True, TEAL, 0)], align=PP_ALIGN.CENTER)

    ms_nums = [[8, 1, 6], [3, 5, 7], [4, 9, 2]]
    for r_i in range(3):
        for c_i in range(3):
            val = ms_nums[r_i][c_i]
            bx = 8.12 + c_i * 1.34
            by = 2.02 + r_i * 1.34
            if val in (8, 5):
                fill, bcol, tcol, tag = LIGHT_BLUE_BG, NAVY, NAVY, f"{val}  (X)"
            elif val == 2:
                fill, bcol, tcol, tag = LIGHT_GREEN_BG, GREEN_NODE, GREEN_NODE, "2  (WIN!)"
            else:
                fill, bcol, tcol, tag = WHITE, BORDER_GREY, CHARCOAL, str(val)
            add_card(sl, bx, by, 1.24, 1.24, fill=fill, border=bcol, border_pt=2.0 if val in (8, 5, 2) else 1.2)
            add_text_box(sl, bx + 0.05, by + 0.08, 1.14, 1.08, [(tag, 20 if val not in (8, 5, 2) else 18, True, tcol, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_text_box(sl, 7.60, 6.18, 5.03, 0.50, [("8 + 5 + 2 = 15   |   All Rows, Cols & Diags = 15", 16.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_notes(sl, "Point to the highlighted diagonal 8 -> 5 -> 2 on the grid. Students see instantly how turning a geometric board check into 15 - (8 + 5) makes win detection a one-line arithmetic check.")

    # EASY PYTHON CODE SLIDE FOR MODULE 1
    sl = next_slide("Magic Square Move Finder: Easy Python Code", "PART D: AI PROBLEMS & TECHNIQUES")
    add_python_code_panel(
        sl,
        [
            "magic = [8, 1, 6, 3, 5, 7, 4, 9, 2]",
            "",
            "def find_winning_move(player_cells, empty_cells):",
            "    for i in range(len(player_cells)):",
            "        for j in range(i + 1, len(player_cells)):",
            "            need = 15 - (player_cells[i] + player_cells[j])",
            "            if need in empty_cells:",
            "                return need",
            "    return None",
            "",
            "x_pos = [8, 5]   # X holds top-left & centre",
            "empty = [1, 6, 3, 7, 4, 9, 2]",
            "print('Winning move for X:', find_winning_move(x_pos, empty))",
        ],
        [
            ("Magic Values: ", "Every 3-in-a-row sums to 15."),
            ("Pair Check: ", "Tests each pair (i, j) already held by X."),
            ("15 - Sum: ", "Directly computes the exact winning cell."),
            ("Matches Slide 24: ", "8 + 5 = 13 → returns cell 2!"),
        ],
        "Winning move for X: 2",
        code_size_pt=14.8,
    )
    add_notes(sl, "Just like Module 2's Python slides, run through these 11 lines of Python. Students immediately see how the Magic Square equation 15 - (a + b) translates straight into clean code.")

    sl = next_slide("Program 3: Minimax Search & Comparison of All Approaches", "PART D: AI PROBLEMS & TECHNIQUES", tsize=26.5)
    add_card(sl, 0.55, 1.38, 12.23, 2.15, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.46, 11.88, 0.38, [("Program 3 — Search & Evaluation (Minimax Algorithm):", 19.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.88, 11.88, 1.58, [
        ("Look-Ahead Search: ", "Generates possible next moves and evaluates resulting future boards."),
        ("Minimax Players: ", "AI tries to MAXIMISE score while assuming the opponent plays smartly to MINIMISE score."),
        ("Best Move Selection: ", "Picks the move leading to the strongest guaranteed outcome."),
    ], size_pt=16.8, space_after=6)

    add_text_box(sl, 0.55, 3.64, 12.23, 0.34, [("Comparison of Three Tic-Tac-Toe AI Programs:", 18.0, True, TEAL, 0)])
    add_styled_table(
        sl,
        [
            ["Feature", "Program 1 (Lookup)", "Program 2 (Rule-Based)", "Program 3 (Search / Minimax)"],
            ["Approach", "Pre-computed Lookup Table", "Product / Magic Square Rules", "Search Tree & Evaluation"],
            ["Working", "Retrieves stored move directly", "Applies arithmetic & priority rules", "Explores future opponent replies"],
            ["Memory", "Very High (3⁹ = 19,683)", "Very Low (few variables)", "Depends on search depth"],
            ["Intelligence", "Fixed / Predefined", "Rule-driven intelligence", "Adaptive look-ahead planning"],
            ["Limitation", "Huge table; zero scaling", "Rigid rules for harder games", "Higher computation per move"],
        ],
        0.55, 4.02, 12.23, 2.82,
        col_widths_in=[1.85, 3.30, 3.55, 3.53], font_size=15.0, header_fill=NAVY,
    )
    add_notes(sl, "Summarise the core lesson: Program 1 uses stored memory, Program 2 uses smart rules/heuristics, and Program 3 introduces look-ahead AI Search—the exact bridge into Module 2!")

    # =========================================================================
    # PART E: GOALS, AREAS, APPLICATIONS, ETHICS & HISTORY
    # =========================================================================
    sl = next_slide("Goals of AI & Major Areas of AI (Part 1)", "PART E: GOALS, AREAS & APPLICATIONS", mark_section="PartE")
    add_card(sl, 0.55, 1.38, 5.95, 1.98, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.46, 5.60, 1.82, [
        ("1. Scientific Goal of AI", 19.0, True, NAVY, 4),
        ("• Understand how human intelligence works.\n• Study learning, reasoning & build computational cognitive models.", 15.8, False, CHARCOAL, 0),
    ])
    add_card(sl, 6.83, 1.38, 5.95, 1.98, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.00, 1.46, 5.60, 1.82, [
        ("2. Engineering Goal of AI", 19.0, True, TEAL, 4),
        ("• Build smart systems solving real-world tasks.\n• Improve speed, accuracy, automation & decision quality.", 15.8, False, CHARCOAL, 0),
    ])

    add_text_box(sl, 0.55, 3.48, 12.23, 0.36, [("Major Areas of Artificial Intelligence (1 – 5):", 18.0, True, NAVY, 0)])
    add_styled_table(
        sl,
        [
            ["AI Area", "Core Focus / Description", "Real Example"],
            ["Machine Learning", "Learning predictive patterns directly from data.", "Email Spam Detection"],
            ["Natural Language Processing", "Understanding, translating & generating human text.", "ChatGPT / Translators"],
            ["Computer Vision", "Extracting meaning from digital images & videos.", "Face Recognition / X-Rays"],
            ["Robotics", "Intelligent physical machines sensing & acting.", "Industrial Assembly Robots"],
            ["Expert Systems", "Solving specialist problems via expert rule bases.", "Medical Diagnosis Aid"],
        ],
        0.55, 3.86, 12.23, 2.98,
        col_widths_in=[3.25, 5.85, 3.13], font_size=15.8, header_fill=TEAL,
    )
    add_notes(sl, "Contrast the Scientific Goal (explaining the mind) with the Engineering Goal (building useful systems). Notice how real AI products blend multiple areas together.")

    sl = next_slide("Major Areas of Artificial Intelligence (Part 2)", "PART E: GOALS, AREAS & APPLICATIONS")
    add_styled_table(
        sl,
        [
            ["AI Area", "Core Focus / Description", "Real-Life Example"],
            ["Speech Recognition", "Converting spoken audio accurately into text/commands.", "Siri, Alexa, Google Voice"],
            ["Knowledge Representation", "Structuring real-world facts, logic & relationships.", "Knowledge Graphs / Semantic Nets"],
            ["Planning", "Choosing a sequence of actions to reach a goal.", "Autonomous Robot Navigation"],
            ["Game Playing", "Evaluating adversarial moves & strategies.", "Chess AI & AlphaGo"],
            ["Neural Networks", "Learning complex patterns via interconnected units.", "Handwriting & Image Classification"],
        ],
        0.55, 1.38, 12.23, 3.92,
        col_widths_in=[3.25, 5.85, 3.13], font_size=16.5, header_fill=NAVY,
    )
    add_card(sl, 0.55, 5.48, 12.23, 1.32, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.5)
    add_text_box(sl, 0.75, 5.56, 11.83, 1.16, [
        ("How These Areas Connect in Real Systems:", 18.5, True, GREEN_NODE, 4),
        ("A single Self-Driving Car combines Computer Vision (lanes), Speech/NLP (passenger voice), Machine Learning (traffic), Planning (route), and Robotics (steering actuators)!", 17.0, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)
    add_notes(sl, "Show students that no modern AI application lives in a single silo—complex systems like autonomous vehicles combine 5 or more AI subfields simultaneously.")

    # Application Slides 29, 30, 31 with authentic images from Module-1.pptx
    sl = next_slide("Applications of AI: Healthcare & Banking", "PART E: GOALS, AREAS & APPLICATIONS")
    add_card(sl, 0.55, 1.38, 5.95, 5.42, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 5.60, 0.42, [("1. Healthcare", 20.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.94, 5.60, 1.50, [
        "Early disease prediction from clinical data.",
        "X-ray, CT & Brain MRI scan analysis.",
        "Faster AI-assisted drug discovery.",
    ], size_pt=16.8, space_after=5)
    add_framed_picture(sl, os.path.join(media_dir, "slide40_shape3.png"), 0.82, 3.55, 5.40, 3.10, border=NAVY, caption="AI Medical Imaging & Diagnostics")

    add_card(sl, 6.83, 1.38, 5.95, 5.42, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.00, 1.48, 5.60, 0.42, [("2. Banking & Finance", 20.5, True, TEAL, 0)])
    add_bullet_list(sl, 7.00, 1.94, 5.60, 1.50, [
        "Real-time suspicious transaction & fraud alerts.",
        "Automated credit scoring & loan checks.",
        "Portfolio & market risk analysis.",
    ], size_pt=16.8, space_after=5)
    add_framed_picture(sl, os.path.join(media_dir, "slide40_shape4.png"), 7.10, 3.55, 5.40, 3.10, border=TEAL, caption="AI Fraud Detection Network")
    add_notes(sl, "Walk through both visual cases: AI flags strokes quickly on Brain MRI scans in healthcare, and catches unusual high-value transfers immediately in online banking.")

    sl = next_slide("Applications of AI: Transportation & Agriculture", "PART E: GOALS, AREAS & APPLICATIONS")
    add_card(sl, 0.55, 1.38, 5.95, 5.42, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 5.60, 0.42, [("3. Transportation", 20.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.94, 5.60, 1.50, [
        "Self-driving vehicles & driver assistance.",
        "Live traffic congestion prediction.",
        "Dynamic route optimisation (e.g. Maps).",
    ], size_pt=16.8, space_after=5)
    add_framed_picture(sl, os.path.join(media_dir, "slide41_shape3.png"), 0.82, 3.55, 5.40, 3.10, border=NAVY, caption="Autonomous Vehicle Vision & Detection")

    add_card(sl, 6.83, 1.38, 5.95, 5.42, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.5)
    add_text_box(sl, 7.00, 1.48, 5.60, 0.42, [("4. Agriculture", 20.5, True, GREEN_NODE, 0)])
    add_bullet_list(sl, 7.00, 1.94, 5.60, 1.50, [
        "Drone-based crop disease detection.",
        "Satellite & weather crop yield prediction.",
        "Smart soil-moisture irrigation control.",
    ], size_pt=16.8, space_after=5)
    add_framed_picture(sl, os.path.join(media_dir, "slide41_shape4.png"), 7.10, 3.55, 5.40, 3.10, border=GREEN_NODE, caption="Precision Agri-Drone Field Monitoring")
    add_notes(sl, "Highlight local relevance: smart agriculture drones identify crop stress early, saving water and fertiliser, while transportation AI cuts commute times and accidents.")

    sl = next_slide("Applications of AI: Education & Industry", "PART E: GOALS, AREAS & APPLICATIONS")
    add_card(sl, 0.55, 1.38, 5.95, 5.42, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 5.60, 0.42, [("5. Education", 20.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.94, 5.60, 1.50, [
        "Intelligent 24×7 tutoring systems.",
        "Automated quiz grading & instant feedback.",
        "Personalised learning paths per student.",
    ], size_pt=16.8, space_after=5)
    add_framed_picture(sl, os.path.join(media_dir, "slide42_shape3.png"), 0.82, 3.55, 5.40, 3.10, border=ACCENT_BLUE, caption="Smart Adaptive Learning Classrooms")

    add_card(sl, 6.83, 1.38, 5.95, 5.42, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 7.00, 1.48, 5.60, 0.42, [("6. Manufacturing & Industry", 20.5, True, AMBER_NODE, 0)])
    add_bullet_list(sl, 7.00, 1.94, 5.60, 1.50, [
        "Precision robotic assembly automation.",
        "Predictive machine maintenance alerts.",
        "Automated vision quality inspection.",
    ], size_pt=16.8, space_after=5)
    add_framed_picture(sl, os.path.join(media_dir, "slide42_shape4.png"), 7.10, 3.55, 5.40, 3.10, border=AMBER_NODE, caption="Industrial Robotic Automation")
    add_notes(sl, "Explain how adaptive education platforms adjust difficulty to each learner's pace, while predictive factory sensors catch motor failures days before breakdown.")

    sl = next_slide("Advantages, Limitations & Ethical Issues in AI", "PART E: GOALS, AREAS & APPLICATIONS", tsize=28.0)
    add_styled_table(
        sl,
        [
            ["Advantages of AI", "Limitations of AI"],
            ["Operates 24×7 without fatigue", "Needs large, clean training data"],
            ["Processes huge info rapidly", "Can inherit & amplify data bias"],
            ["Automates repetitive work", "High development & compute cost"],
            ["Performs hazardous tasks safely", "Lacks natural human common sense"],
            ["Spots subtle hidden patterns", "Black-box decisions hard to explain"],
            ["Delivers consistent outputs", "May reshape or replace certain jobs"],
        ],
        0.55, 1.38, 6.45, 5.42,
        col_widths_in=[3.20, 3.25], font_size=15.0, header_fill=NAVY,
    )

    add_card(sl, 7.20, 1.38, 5.58, 3.65, fill=LIGHT_RED_BG, border=RED_ACCENT, border_pt=1.5)
    add_text_box(sl, 7.36, 1.48, 5.25, 0.40, [("Major Ethical Concerns in AI:", 19.0, True, RED_ACCENT, 0)])
    add_bullet_list(sl, 7.34, 1.94, 5.28, 3.00, [
        ("Bias & Fairness: ", "Biased data causes unfair outcomes."),
        ("Privacy: ", "Heavy tracking of personal user data."),
        ("Misinformation: ", "Deepfakes, fake news & cloned voices."),
        ("Employment: ", "Workforce disruption requiring reskilling."),
        ("Accountability: ", "Who is liable when an AI errs?"),
    ], size_pt=15.8, space_after=7)

    add_card(sl, 7.20, 5.20, 5.58, 1.60, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.5)
    add_text_box(sl, 7.36, 5.28, 5.25, 0.36, [("5 Pillars of Responsible & Ethical AI:", 18.0, True, GREEN_NODE, 0)])
    for pi, pill_lbl in enumerate(["Fairness", "Transparency", "Privacy", "Safety", "Accountability"]):
        px = 7.34 + (pi % 3) * 1.78
        py = 5.72 + (pi // 3) * 0.50
        pw = 1.66 if pi < 3 else 2.55
        if pi >= 3:
            px = 7.34 + (pi - 3) * 2.68
        pcard = add_card(sl, px, py, pw, 0.40, fill=WHITE, border=GREEN_NODE, border_pt=1.1, radius=0.35)
        add_text_box(sl, px + 0.04, py + 0.02, pw - 0.08, 0.36, [(pill_lbl, 14.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)
    add_notes(sl, "Emphasise responsible engineering: technical accuracy alone is never enough—AI must satisfy fairness, transparency, privacy, safety and clear accountability.")

    sl = next_slide("History of AI: Early Foundations (1943 – 1970s)", "PART E: GOALS, AREAS & APPLICATIONS")
    early = [
        ("1943", "Artificial Neuron Model", "McCulloch & Pitts proposed the first mathematical neuron model."),
        ("1950", "The Turing Test", "Alan Turing published \"Computing Machinery and Intelligence\"."),
        ("1956", "Birth of AI (Dartmouth)", "John McCarthy coined the term Artificial Intelligence at Dartmouth."),
        ("1958", "LISP Language Created", "John McCarthy developed LISP, the classic AI programming language."),
        ("1966", "ELIZA Chatbot", "One of the earliest pattern-matching conversational programs."),
        ("1970s", "Expert Systems & 1st AI Winter", "DENDRAL & MYCIN grew, followed by reduced funding due to limits."),
    ]
    for idx, (yr, title_e, desc_e) in enumerate(early):
        row = idx // 2
        col_i = idx % 2
        lx = 0.55 + col_i * 6.25
        ty = 1.42 + row * 1.82
        col = NAVY if col_i == 0 else TEAL
        add_card(sl, lx, ty, 5.95, 1.62, fill=LIGHT_GREY_BG, border=col, border_pt=1.5)
        badge = add_card(sl, lx + 0.14, ty + 0.16, 1.15, 0.44, fill=col, border=None, radius=0.25)
        add_text_box(sl, lx + 0.16, ty + 0.18, 1.11, 0.40, [(yr, 16.5, True, WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)
        add_text_box(sl, lx + 1.42, ty + 0.16, 4.38, 0.44, [(title_e, 18.5, True, col, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)
        add_text_box(sl, lx + 0.16, ty + 0.70, 5.65, 0.84, [(desc_e, 16.5, False, CHARCOAL, 0)])
    add_notes(sl, "Highlight 1956 Dartmouth Workshop as the formal birthday of AI, and note that early over-promises led to the First AI Winter in the 1970s.")

    sl = next_slide("History of AI: Modern Breakthroughs & Current Trends", "PART E: GOALS, AREAS & APPLICATIONS", tsize=28.0)
    add_styled_table(
        sl,
        [
            ["Era / Year", "Landmark AI Development"],
            ["1980s", "Commercial expert systems expanded across industry."],
            ["1986", "Backpropagation popularised multi-layer neural network training."],
            ["Late 1980s", "Second AI Winter as expert-system limits surfaced."],
            ["1997 / 2011", "IBM Deep Blue defeated Garry Kasparov (1997); IBM Watson won Jeopardy! (2011)."],
            ["2012 / 2016", "AlexNet sparked Deep Learning (2012); AlphaGo defeated Lee Sedol (2016)."],
            ["2017 / 2022+", "Transformer architecture (2017) & Generative AI tools like ChatGPT (2022+)."],
        ],
        0.55, 1.38, 7.20, 5.42,
        col_widths_in=[1.65, 5.55], font_size=15.0, header_fill=NAVY, center_cols={0},
    )

    add_card(sl, 7.95, 1.38, 4.83, 5.42, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 8.12, 1.48, 4.50, 0.42, [("5 Current Trends in AI:", 19.5, True, TEAL, 0)])
    add_bullet_list(sl, 8.10, 1.98, 4.52, 4.65, [
        ("Generative AI: ", "Creates new text, images, audio & video (ChatGPT, image tools)."),
        ("Multimodal AI: ", "Processes text, images & speech together seamlessly."),
        ("AI Agents: ", "Autonomous multi-step planning systems."),
        ("Edge AI: ", "Runs compact AI directly on phones & IoT sensors."),
        ("AI for Science: ", "Accelerates drug discovery & climate modelling."),
    ], size_pt=16.5, space_after=11)
    add_notes(sl, "Connect the three drivers behind today's boom since 2012: huge datasets, fast GPU hardware, and Transformers powering modern Multimodal and Agentic AI.")

    # =========================================================================
    # REVISION, INTERACTIVE CHECKPOINT & CLOSING
    # =========================================================================
    quiz_sl = next_slide("Interactive Classroom Quiz: Is It AI?", "REVISION & INTERACTIVE QUIZ", mark_section="Revision")
    sl = quiz_sl
    add_card(sl, 0.55, 1.34, 12.23, 0.72, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.4)
    add_text_box(sl, 0.75, 1.38, 11.83, 0.64, [
        ("Class Challenge: Decide whether each system uses AI (Learning / Prediction) or fixed traditional rules!", 18.0, True, NAVY, 0)
    ], valign=MSO_ANCHOR.MIDDLE)

    add_styled_table(
        sl,
        [
            ["System", "How It Works", "Is It AI?"],
            ["Basic Calculator", "Executes fixed arithmetic formulas with zero learning.", "NO (Fixed Logic)"],
            ["Spam Email Filter", "Learns evolving spam patterns from millions of emails.", "YES (ML Classifier)"],
            ["Smartphone Face Unlock", "Recognises facial geometry using deep vision models.", "YES (Computer Vision)"],
            ["Basic Thermostat", "Switches heater ON/OFF at one fixed temperature rule.", "NO (Simple Rule)"],
            ["Google Maps Traffic", "Predicts road delays from live sensor & historical trends.", "YES (AI Prediction)"],
            ["Netflix Recommendations", "Personalises movie suggestions from user behaviour.", "YES (Recommender AI)"],
        ],
        0.55, 2.20, 12.23, 3.92,
        col_widths_in=[3.05, 6.45, 2.73], font_size=16.0, header_fill=NAVY, center_cols={2},
    )
    add_card(sl, 0.55, 6.26, 12.23, 0.62, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
    add_text_box(sl, 0.75, 6.30, 11.83, 0.54, [
        ("Interactive Prompt: Name 2 more daily apps you use and justify whether they are AI or fixed-rule software!", 16.8, True, TEAL, 0)
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    add_notes(sl, "Pause before revealing the right column in class! Ask students for each row first—Answer key: Calculator=No, Spam=Yes, Face Unlock=Yes, Basic Thermostat=No, Google Maps=Yes, Netflix=Yes.")

    sl = next_slide("Module 1 Summary & Practice Questions", "REVISION & INTERACTIVE QUIZ")
    add_card(sl, 0.55, 1.38, 6.10, 5.42, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 5.75, 0.42, [("7 Key Takeaways from Module 1", 20, True, NAVY, 0)])
    add_bullet_list(sl, 0.70, 1.98, 5.80, 4.68, [
        "AI builds systems performing human-like intelligent tasks.",
        "4 Approaches: Think/Act × Humanly/Rationally.",
        "Intelligent Agents map Sensors + Logic → Actuators (PEAS).",
        "AI Problems span Mundane, Formal & Expert tasks.",
        "AI Techniques trade brute search for compact rules/search.",
        "Applications span healthcare, finance, transit, agri, edu & industry.",
        "Ethical AI demands fairness, privacy, safety & accountability.",
    ], size_pt=16.5, space_after=8)

    add_card(sl, 6.85, 1.38, 5.93, 5.42, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.02, 1.48, 5.60, 0.42, [("Exam & Viva Practice Questions", 20, True, TEAL, 0)])
    add_bullet_list(sl, 7.00, 1.98, 5.62, 4.68, [
        ("Q1: ", "Compare Narrow, General and Super AI with examples."),
        ("Q2: ", "Explain the Turing Test & Chinese Room criticism."),
        ("Q3: ", "Define Intelligent Agent & write PEAS for Automated Taxi."),
        ("Q4: ", "Compare Lookup Table, Rule-Based (Magic Square) & Minimax in Tic-Tac-Toe."),
        ("Q5: ", "Explain Moravec's Paradox & Physical Symbol System Hypothesis."),
    ], size_pt=16.8, space_after=13)
    add_notes(sl, "Review these 7 key points and assign the 5 practice questions for self-study before moving on to Module 2: State Space Search and Heuristic Search Techniques.")

    # SLIDE 37: SHORT, CLEAN & INTERACTIVE THANK YOU SLIDE
    sl = next_slide("Thank You", "MODULE 1 COMPLETE")
    add_card(sl, 1.15, 1.55, 11.03, 3.45, fill=NAVY, border=RGBColor(56, 189, 248), border_pt=1.8, radius=0.05)
    hbar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.15), Inches(4.90), Inches(11.03), Inches(0.10))
    hbar.fill.solid(); hbar.fill.fore_color.rgb = TEAL; no_border(hbar)

    add_text_box(sl, 1.45, 1.78, 10.43, 2.95, [
        ("MODULE 1 COMPLETE  •  SECE4221", 14.0, True, RGBColor(94, 234, 212), 10),
        ("Thank You!", 54.0, True, WHITE, 10),
        ("Any Questions?", 22.0, False, RGBColor(186, 230, 253), 10),
        ("Presented by: Mr. Rajkumar Sharma", 16.0, True, RGBColor(204, 251, 241), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    # 3 Compact Clickable Action Pills
    nav_pills = [
        ("↺   Table of Contents", LIGHT_BLUE_BG, NAVY, toc_slide),
        ("★   Is It AI? Quiz", LIGHT_TEAL_BG, TEAL, quiz_sl),
        ("↑   Back to Slide 1", LIGHT_GREEN_BG, GREEN_NODE, s0),
    ]
    for pi, (plbl, pfill, pcol, ptarget) in enumerate(nav_pills):
        px = 1.65 + pi * 3.45
        btn = add_card(sl, px, 5.45, 3.13, 0.72, fill=pfill, border=pcol, border_pt=1.6, radius=0.45)
        btn.click_action.target_slide = ptarget
        add_text_box(sl, px + 0.10, 5.49, 2.93, 0.64, [(plbl, 17.0, True, pcol, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)

    add_notes(sl, "Thank students for attending Module 1 and invite any final questions. Use the interactive pills below to jump back to the Table of Contents or Quiz.")

    # =========================================================================
    # POPULATE SLIDE 2: TABLE OF CONTENTS WITH CLICKABLE JUMP LINKS
    # =========================================================================
    assert slide_idx == TOTAL_SLIDES, f"Expected {TOTAL_SLIDES} slides, got {slide_idx}"
    pa_i, pa_s = section_starts["PartA"]
    pb_i, pb_s = section_starts["PartB"]
    pc_i, pc_s = section_starts["PartC"]
    pd_i, pd_s = section_starts["PartD"]
    pe_i, pe_s = section_starts["PartE"]
    rv_i, rv_s = section_starts["Revision"]

    toc_blocks = [
        ("Part A: Course & AI Foundations", f"Slides {pa_i+1} – {pb_i}", "Scheme, Definition, Google Maps, 4 Approaches & Turing Test", pa_s, NAVY),
        ("Part B: Types of AI & Learning", f"Slides {pb_i+1} – {pc_i}", "Narrow/General/Super AI, Intelligence, Human vs AI, AI-ML-DL", pb_s, TEAL),
        ("Part C: Intelligent Agents & PEAS", f"Slides {pc_i+1} – {pd_i}", "Agent-Environment Loop, Real Examples & Automated Taxi PEAS", pc_s, NAVY),
        ("Part D: AI Problems & Techniques", f"Slides {pd_i+1} – {pe_i}", "Tasks, Moravec's Paradox, PSSH & Tic-Tac-Toe (+ Python Code)", pd_s, TEAL),
        ("Part E: Goals, Areas, Ethics & History", f"Slides {pe_i+1} – {rv_i}", "Goals, 10 Areas, 6 Real Applications, Ethics, History & Trends", pe_s, NAVY),
        ("Revision: Interactive Quiz & Closing", f"Slides {rv_i+1} – {TOTAL_SLIDES}", "'Is It AI?' Challenge, Summary, Practice Questions & Closing", rv_s, ACCENT_BLUE),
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
    add_notes(toc_slide, "Use this interactive roadmap to jump directly to any Module 1 section during lectures or revision.")

    # Save ONLY into output/SECE4221_Artificial_Intelligence/slides/
    out_pptx = os.path.join(
        root, "output", "SECE4221_Artificial_Intelligence", "slides",
        "MOD-01 - Introduction to Artificial Intelligence - Slides.pptx",
    )
    os.makedirs(os.path.dirname(out_pptx), exist_ok=True)
    prs.save(out_pptx)
    return out_pptx, len(prs.slides)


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
    out_path, nslides = build_presentation()
    issues = audit_cambria_only(out_path)
    print(f"Built: {out_path} ({nslides} slides) | Non-Cambria slide/master fonts: {len(issues)}")
