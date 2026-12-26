#!/usr/bin/env python3
"""
Builds the interactive academic PowerPoint presentation for Practical 1 of
SECE4221 - Artificial Intelligence:
  "PRAC-01: Overview of AI Systems"

Follows all GEMINI.md PowerPoint Presentation Standards:
  - Cambria is the ONLY font used throughout (theme, masters, slides, tables,
    diagrams, Python code panels, footers, speaker notes).
  - Semantic keyword highlighting (Crimson Red, Deep Teal, Cobalt Blue, Emerald
    Green, Royal Violet/Amber) on important words/short phrases on every slide.
  - Consistent header placement: pill at (0.55", 0.18"), single-line title at
    (0.55", 0.46", w=10.50", h=0.63"), soelogo.png at (11.00", 0.18", w=1.95").
  - Clean content borders (1.25-1.50 pt RoundedRectangle) & OOXML-ordered table
    gridlines (0.75 pt #CBD5E1; 1.25 pt #0F294A on grid puzzles), no clutter.
  - Saves ONLY into:
      output/Practical/SECE4221_AI/Slides/PRAC-01 - Overview of AI Systems - Slides.pptx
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
FONT = "Cambria"

# Academic Theme & Semantic Palette
NAVY = RGBColor(15, 41, 74)               # #0F294A
TEAL = RGBColor(13, 115, 119)             # #0D7377
LIGHT_BLUE_BG = RGBColor(224, 242, 254)   # #E0F2FE
LIGHT_TEAL_BG = RGBColor(204, 251, 241)   # #CCFBF1
LIGHT_AMBER_BG = RGBColor(254, 243, 199)  # #FEF3C7
LIGHT_GREEN_BG = RGBColor(220, 252, 231)  # #DCFCE7
LIGHT_RED_BG = RGBColor(254, 226, 226)    # #FEE2E2
LIGHT_GREY_BG = RGBColor(248, 250, 252)   # #F8FAFC
WHITE = RGBColor(255, 255, 255)
CHARCOAL = RGBColor(30, 41, 59)           # #1E293B
MUTED = RGBColor(71, 85, 105)
ACCENT_BLUE = RGBColor(2, 132, 199)       # #0284C7
GREEN_NODE = RGBColor(21, 128, 61)        # #15803D
AMBER_NODE = RGBColor(180, 83, 9)         # #B45309
BORDER_GREY = RGBColor(203, 213, 225)     # #CBD5E1

# Semantic Highlight Colors
HL_RED = RGBColor(196, 20, 20)            # #C41414
HL_TEAL = RGBColor(11, 110, 115)          # #0B6E73
HL_BLUE = RGBColor(3, 105, 161)           # #0369A1
HL_GREEN = RGBColor(21, 128, 61)          # #15803D
HL_VIOLET = RGBColor(109, 40, 217)        # #6D28D9
HL_AMBER = RGBColor(180, 83, 9)           # #B45309

# Dark-background semantic highlights
HL_DARK_RED = RGBColor(255, 118, 118)     # #FF7676
HL_DARK_TEAL = RGBColor(94, 234, 212)     # #5EEAD4
HL_DARK_BLUE = RGBColor(125, 211, 252)    # #7DD3FC
HL_DARK_GREEN = RGBColor(110, 231, 183)   # #6EE7B7
HL_DARK_AMBER = RGBColor(252, 211, 77)    # #FCD34D


def set_theme_and_masters_cambria(prs: Presentation):
    """Force PowerPoint theme and master fonts strictly to Cambria."""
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
    Image.merge("RGBA", (r, g, b, a)).save(dst_png)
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


def set_border(shape, color: RGBColor, width_pt: float = 1.35):
    shape.line.color.rgb = color
    shape.line.width = Pt(width_pt)


def add_card(
    slide,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    fill: RGBColor = LIGHT_GREY_BG,
    border: RGBColor | None = NAVY,
    border_pt: float = 1.35,
    radius: float = 0.035,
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


def add_text_box(
    slide,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    paragraphs: list,
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    margin_in: float = 0.04,
):
    tb = slide.shapes.add_textbox(Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = tf.margin_right = Inches(margin_in)
    tf.margin_top = tf.margin_bottom = Inches(margin_in)

    for idx, item in enumerate(paragraphs):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        if isinstance(item, tuple):
            txt, sz, bld, col, sp = item
            p.space_after = Pt(sp)
            set_run(p.add_run(), txt, sz, bold=bld, color=col)
        elif isinstance(item, dict):
            p.space_after = Pt(item.get("space_after", 5))
            p.alignment = item.get("align", align)
            for seg in item["runs"]:
                set_run(
                    p.add_run(),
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
    size_pt: float = 18.0,
    space_after: float = 6.0,
):
    tb = slide.shapes.add_textbox(Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.02)
    tf.margin_top = tf.margin_bottom = Inches(0.02)

    for idx, item in enumerate(bullets):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        if isinstance(item, str):
            set_run(p.add_run(), "•  " + item, size_pt, color=CHARCOAL)
        elif isinstance(item, tuple):
            lead, rest = item
            set_run(p.add_run(), "•  " + lead, size_pt, bold=True, color=NAVY)
            if rest:
                set_run(p.add_run(), rest, size_pt, bold=False, color=CHARCOAL)
        elif isinstance(item, dict):
            bullet_sym = item.get("bullet", "•  ")
            set_run(p.add_run(), bullet_sym, size_pt, bold=True, color=item.get("bcol", NAVY))
            for seg in item["runs"]:
                set_run(
                    p.add_run(),
                    seg[0],
                    seg[1] if len(seg) > 1 else size_pt,
                    bold=seg[2] if len(seg) > 2 else False,
                    color=seg[3] if len(seg) > 3 else CHARCOAL,
                    italic=seg[4] if len(seg) > 4 else False,
                )
    return tb


def render_syntax_code(tb, code_lines: list[str], code_size_pt: float = 14.0):
    """Apply cool academic syntax highlighting (Cambria-only) to any dark IDE textbox."""
    SYN_PLAIN = RGBColor(248, 250, 252)
    SYN_KW = RGBColor(165, 180, 252)
    SYN_FUNC = RGBColor(56, 189, 248)
    SYN_STR = RGBColor(253, 230, 138)
    SYN_NUM = RGBColor(103, 232, 249)
    SYN_CMT = RGBColor(110, 231, 183)
    SYN_PUNCT = RGBColor(125, 211, 252)

    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.02)

    keywords = {
        "from", "import", "def", "class", "while", "for", "in", "if", "elif", "else",
        "return", "is", "None", "not", "and", "or", "range", "len", "print", "sum",
        "break", "True", "False", "self", "list", "input", "int", "float", "str",
        "try", "except", "raise", "ValueError", "abs", "round", "continue",
    }
    token_re = re.compile(r'(#.*$|"(?:\\.|[^"])*"|\'(?:\\.|[^\'])*\'|\b[A-Za-z_][A-Za-z0-9_]*\b|\b\d+\b)')

    def add_gap(p, chunk: str):
        for part in re.findall(r'\s+|\S+', chunk):
            set_run(p.add_run(), part, code_size_pt, color=SYN_PLAIN if part.isspace() else SYN_PUNCT)

    for idx, line in enumerate(code_lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        if not line.strip():
            p.space_after = Pt(0.5)
            p.line_spacing = 0.45
            set_run(p.add_run(), " ", code_size_pt, color=SYN_PLAIN)
            continue
        p.space_after = Pt(1.5)
        pos = 0
        for m in token_re.finditer(line):
            if m.start() > pos:
                add_gap(p, line[pos:m.start()])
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
            add_gap(p, line[pos:])


def add_python_panel(
    slide,
    code_title: str,
    code_lines: list[str],
    explain_title: str,
    explain_bullets: list,
    output_text: str,
    code_size_pt: float = 14.5,
    output_title: str = "Verified Python Output",
):
    """Cool Academic Navy-Teal IDE Code Panel (Cambria-only) + How It Works + Verified Output."""
    CODE_BG = RGBColor(15, 31, 56)
    CODE_HDR = RGBColor(22, 50, 92)
    CODE_ACCENT = RGBColor(56, 189, 248)
    TERM_HDR = RGBColor(19, 78, 74)
    TERM_BORDER = RGBColor(13, 148, 136)
    TERM_TITLE = RGBColor(153, 246, 228)
    TERM_TEXT = RGBColor(204, 251, 241)

    add_card(slide, 0.55, 1.38, 7.50, 5.42, fill=CODE_BG, border=TEAL, border_pt=1.5, radius=0.0)
    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(7.50), Inches(0.38))
    hdr.fill.solid(); hdr.fill.fore_color.rgb = CODE_HDR; no_border(hdr)
    div = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.75), Inches(7.50), Inches(0.025))
    div.fill.solid(); div.fill.fore_color.rgb = CODE_ACCENT; no_border(div)
    tab = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(0.10), Inches(0.38))
    tab.fill.solid(); tab.fill.fore_color.rgb = CODE_ACCENT; no_border(tab)

    add_text_box(
        slide, 0.75, 1.38, 7.18, 0.36,
        [(code_title, 16.5, True, RGBColor(186, 230, 253), 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )

    tb = slide.shapes.add_textbox(Inches(0.70), Inches(1.86), Inches(7.24), Inches(4.84))
    render_syntax_code(tb, code_lines, code_size_pt=code_size_pt)

    add_card(slide, 8.21, 1.38, 4.57, 3.02, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(slide, 8.33, 1.46, 4.35, 0.40, [(explain_title, 19.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(slide, 8.35, 1.90, 4.31, 2.40, explain_bullets, size_pt=16.5, space_after=5)

    add_card(slide, 8.21, 4.56, 4.57, 2.24, fill=CODE_BG, border=TERM_BORDER, border_pt=1.5, radius=0.0)
    ohdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.21), Inches(4.56), Inches(4.57), Inches(0.38))
    ohdr.fill.solid(); ohdr.fill.fore_color.rgb = TERM_HDR; no_border(ohdr)
    add_text_box(
        slide, 8.33, 4.58, 4.35, 0.34,
        [(output_title, 16.5, True, TERM_TITLE, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )
    add_text_box(slide, 8.35, 5.00, 4.31, 1.72, [(output_text, 14.5, True, TERM_TEXT, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)


def add_styled_table(
    slide,
    rows_data: list,
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    col_widths_in: list[float] | None = None,
    font_size: float = 16.5,
    header_fill: RGBColor = NAVY,
    center_cols: set[int] | None = None,
    is_grid_puzzle: bool = False,
):
    """Add styled table with crisp OOXML-ordered cell borders (tcPr lnL..lnB BEFORE solidFill)."""
    nrows = len(rows_data)
    ncols = len(rows_data[0])
    shape = slide.shapes.add_table(nrows, ncols, Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
    tbl = shape.table
    if col_widths_in:
        for i, w in enumerate(col_widths_in):
            tbl.columns[i].width = Inches(w)

    center_cols = center_cols or set()
    border_hex = "0F294A" if is_grid_puzzle else "CBD5E1"
    border_w = 17780 if is_grid_puzzle else 9525  # 1.4pt vs 0.75pt

    for r_i, row_vals in enumerate(rows_data):
        for c_i, val in enumerate(row_vals):
            cell = tbl.cell(r_i, c_i)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.05 if is_grid_puzzle else 0.09)
            cell.margin_right = Inches(0.05 if is_grid_puzzle else 0.09)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)

            tcPr = cell._tc.get_or_add_tcPr()
            for side in ("lnL", "lnR", "lnT", "lnB"):
                for existing in tcPr.findall(f"{{http://schemas.openxmlformats.org/drawingml/2006/main}}{side}"):
                    tcPr.remove(existing)

            c_hex = "FFFFFF" if (r_i == 0 and not is_grid_puzzle) else border_hex
            bdr_els = [
                parse_xml(
                    f'<a:{side} {nsdecls("a")} w="{border_w}" cap="flat" cmpd="sng" algn="ctr">'
                    f'<a:solidFill><a:srgbClr val="{c_hex}"/></a:solidFill>'
                    f'<a:prstDash val="solid"/>'
                    f'</a:{side}>'
                )
                for side in ("lnL", "lnR", "lnT", "lnB")
            ]
            for idx, el in enumerate(bdr_els):
                tcPr.insert(idx, el)

            cell.fill.solid()
            if r_i == 0:
                cell.fill.fore_color.rgb = header_fill
            elif r_i % 2 == 1:
                cell.fill.fore_color.rgb = WHITE
            else:
                cell.fill.fore_color.rgb = RGBColor(241, 245, 249)

            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if (r_i == 0 or is_grid_puzzle or c_i in center_cols) else PP_ALIGN.LEFT

            if isinstance(val, list):
                for seg in val:
                    set_run(
                        p.add_run(),
                        seg[0],
                        seg[1] if len(seg) > 1 else font_size,
                        bold=seg[2] if len(seg) > 2 else False,
                        color=seg[3] if len(seg) > 3 else CHARCOAL,
                    )
            else:
                is_bold = (r_i == 0) or (c_i == 0 and not is_grid_puzzle)
                col = WHITE if r_i == 0 else (NAVY if (c_i == 0 and not is_grid_puzzle) else CHARCOAL)
                set_run(p.add_run(), str(val), font_size, bold=is_bold, color=col)
    return shape


def add_connector_line(slide, x1_in: float, y1_in: float, x2_in: float, y2_in: float, color: RGBColor = NAVY, width_pt: float = 2.0, arrow_end: bool = True):
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1_in), Inches(y1_in), Inches(x2_in), Inches(y2_in))
    conn.line.color.rgb = color
    conn.line.width = Pt(width_pt)
    if arrow_end:
        ln = conn.line._get_or_add_ln()
        ln.append(parse_xml(f'<a:tailEnd {nsdecls("a")} type="triangle" w="med" len="med"/>'))
    return conn


def add_arrow_box(slide, x_in: float, y_in: float, w_in: float = 0.34, h_in: float = 0.24, color: RGBColor = TEAL, direction: str = "right"):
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
    title_size: float = 28.0,
    footer_tag: str = "Practical 1",
    course_label: str = "SECE4221 – Artificial Intelligence",
):
    """Apply standardized header, single-line title, top-right SOE logo, subtle watermark, and footer."""
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = WHITE

    slide.shapes.add_picture(watermark_faint_path, Inches(4.55), Inches(1.75), width=Inches(4.20), height=Inches(3.86))

    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, Inches(0.09))
    top_bar.fill.solid(); top_bar.fill.fore_color.rgb = NAVY; no_border(top_bar)

    pill_w = min(4.6, max(2.3, len(section_label) * 0.105 + 0.5))
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(0.18), Inches(pill_w), Inches(0.28))
    if pill.adjustments:
        pill.adjustments[0] = 0.45
    pill.fill.solid(); pill.fill.fore_color.rgb = LIGHT_BLUE_BG
    set_border(pill, ACCENT_BLUE, 0.8)
    ptf = pill.text_frame
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    ptf.margin_left = ptf.margin_right = ptf.margin_top = ptf.margin_bottom = Inches(0.0)
    pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
    set_run(pp.add_run(), section_label.upper(), 11.5, bold=True, color=NAVY)

    # Single-line standardized heading box matching GEMINI.md Rule 3
    add_text_box(
        slide, 0.55, 0.46, 10.50, 0.63,
        [(title, title_size, True, NAVY, 0)],
        align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )
    # Guard: verify rendered width at Cambria Bold stays comfortably on 1 line (< 10.40")
    cambria_b = r"C:\Windows\Fonts\cambriab.ttf"
    if os.path.exists(cambria_b):
        from PIL import ImageFont
        fnt = ImageFont.truetype(cambria_b, int(round(title_size * 4)))
        est = (fnt.getlength(title) / 4.0) / 72.0
        assert est <= 10.40, f"Header title wraps at {title_size}pt ({est:.2f}\" > 10.40\"): {title!r}"

    # SOE logo top-right preserving 607:197 aspect ratio
    slide.shapes.add_picture(soelogo_path, Inches(11.00), Inches(0.18), width=Inches(1.95), height=Inches(1.95 * 197.0 / 607.0))

    d1 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.13), Inches(8.80), Inches(0.03))
    d1.fill.solid(); d1.fill.fore_color.rgb = NAVY; no_border(d1)
    d2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.35), Inches(1.13), Inches(3.43), Inches(0.03))
    d2.fill.solid(); d2.fill.fore_color.rgb = TEAL; no_border(d2)

    fline = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(7.04), Inches(12.23), Inches(0.015))
    fline.fill.solid(); fline.fill.fore_color.rgb = BORDER_GREY; no_border(fline)

    add_text_box(
        slide, 0.55, 7.09, 9.5, 0.30,
        [(f"School of Engineering, P P Savani University  |  {course_label} ({footer_tag})  |  RKS", 11.5, False, MUTED, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )
    add_text_box(
        slide, 10.8, 7.09, 1.98, 0.30,
        [(f"Slide {slide_num} of {total_slides}", 11.5, True, NAVY, 0)],
        align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )


def build_presentation():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    soelogo_path = os.path.join(root, "soelogo.png")
    watermark_src = os.path.join(root, "watermark.png")
    watermark_faint = prepare_faint_watermark(watermark_src, os.path.join(root, "temp", "watermark_faint.png"), 0.08)

    out_dir = os.path.join(root, "output", "SECE4221_Artificial_Intelligence", "Practical", "Slides")
    os.makedirs(out_dir, exist_ok=True)
    out_pptx = os.path.join(out_dir, "PRAC-01 - Overview of AI Systems - Slides.pptx")

    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    set_theme_and_masters_cambria(prs)
    blank_layout = prs.slide_layouts[6]

    TOTAL_SLIDES = 19
    slide_idx = 0
    section_starts: dict[str, tuple[int, object]] = {}

    def next_slide(title=None, section=None, tsize=28.0, mark_section=None):
        nonlocal slide_idx
        sl = prs.slides.add_slide(blank_layout)
        slide_idx += 1
        if title is not None:
            decorate_content_slide(sl, title, section, slide_idx, TOTAL_SLIDES, soelogo_path, watermark_faint, title_size=tsize)
        if mark_section is not None:
            section_starts[mark_section] = (slide_idx - 1, sl)
        return sl

    # =========================================================================
    # SLIDE 1: COVER SLIDE
    # =========================================================================
    s0 = next_slide()
    s0.background.fill.solid(); s0.background.fill.fore_color.rgb = WHITE
    s0.shapes.add_picture(watermark_faint, Inches(4.36), Inches(1.65), width=Inches(4.60), height=Inches(4.22))

    band1 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.42), SLIDE_H)
    band1.fill.solid(); band1.fill.fore_color.rgb = NAVY; no_border(band1)
    band2 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.42), Inches(0), Inches(0.14), SLIDE_H)
    band2.fill.solid(); band2.fill.fore_color.rgb = TEAL; no_border(band2)

    s0.shapes.add_picture(soelogo_path, Inches(8.85), Inches(0.35), width=Inches(3.95))

    pill = add_card(s0, 0.95, 1.35, 5.2, 0.44, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.2, radius=0.45)
    ptf = pill.text_frame; ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
    set_run(pp.add_run(), "SECE4221  •  ARTIFICIAL INTELLIGENCE LAB", 15, bold=True, color=NAVY)

    add_text_box(
        s0, 0.95, 2.05, 11.6, 1.75,
        [
            {"space_after": 12, "runs": [
                ("Practical 1: Overview of AI Systems", 36, True, NAVY),
            ]},
            {"space_after": 6, "runs": [
                ("Intelligent Agents, ", 22, False, TEAL),
                ("PEAS Framework", 22, True, HL_TEAL),
                (", Task Environments & ", 22, False, TEAL),
                ("Python Implementations", 22, True, HL_BLUE),
            ]},
        ],
        margin_in=0.0,
    )

    info_cards = [
        ("Subject & Lab", "SECE4221  •  Practical 01 (10 Tasks)"),
        ("Core Focus", "PEAS, Vacuum Agents & Rule Systems"),
        ("Deliverables", "Single Python Script + Lab Record"),
    ]
    for ci, (k, v) in enumerate(info_cards):
        cx = 0.95 + ci * 3.95
        add_card(s0, cx, 4.45, 3.70, 1.20, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0)
        bar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(4.45), Inches(3.70), Inches(0.08))
        bar.fill.solid(); bar.fill.fore_color.rgb = TEAL if ci == 1 else NAVY; no_border(bar)
        add_text_box(s0, cx + 0.14, 4.62, 3.42, 0.95, [
            (k, 16, True, HL_TEAL, 4),
            (v, 17.5, True, HL_BLUE if ci == 0 else (HL_GREEN if ci == 2 else NAVY), 0),
        ], margin_in=0.0)

    add_card(s0, 0.95, 5.84, 5.55, 0.54, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0, radius=0.04)
    pbar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(5.84), Inches(0.09), Inches(0.54))
    pbar.fill.solid(); pbar.fill.fore_color.rgb = TEAL; no_border(pbar)
    add_text_box(
        s0, 1.16, 5.86, 5.25, 0.50,
        [{"space_after": 0, "runs": [
            ("Presented by:  ", 16.5, True, TEAL),
            ("Mr. Rajkumar Sharma", 18.5, True, NAVY),
        ]}],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )

    add_text_box(s0, 0.95, 6.60, 11.5, 0.45, [("School of Engineering  |  P P Savani University", 14, True, MUTED, 0)], margin_in=0.0)
    add_notes(s0, "Welcome to SECE4221 Artificial Intelligence Practical 1. Today students connect Module 1 agent theory to hands-on PEAS analysis and Python implementations across 10 lab tasks.")

    # =========================================================================
    # SLIDE 2: TABLE OF CONTENTS
    # =========================================================================
    toc_slide = next_slide("Practical 1 Lab Roadmap & Tasks", "PRACTICAL 1 ROADMAP")

    # =========================================================================
    # SLIDE 3: GENERAL INSTRUCTIONS
    # =========================================================================
    sl = next_slide("Lab Guidelines & Submission Instructions", "LAB INSTRUCTIONS", mark_section="PartA")
    add_card(sl, 0.55, 1.38, 6.00, 5.38, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.50, 5.60, 0.42, [("General Practical Rules:", 21, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.02, 5.60, 4.55, [
        {"runs": [("Work Individually: ", 18.5, True, NAVY), ("Complete and test every task on your own system.", 18.5, False, CHARCOAL)]},
        {"runs": [("Python Environment: ", 18.5, True, NAVY), ("Use ", 18.5, False, CHARCOAL), ("Google Colab", 18.5, True, HL_BLUE), (", ", 18.5, False, CHARCOAL), ("Jupyter Notebook", 18.5, True, HL_BLUE), (", or ", 18.5, False, CHARCOAL), ("VS Code", 18.5, True, HL_BLUE), (".", 18.5, False, CHARCOAL)]},
        {"runs": [("Analysis Tasks (01–03): ", 18.5, True, NAVY), ("Write answers cleanly in your practical record (you may ", 18.5, False, CHARCOAL), ("print tables from Python", 18.5, True, HL_TEAL), (").", 18.5, False, CHARCOAL)]},
        {"runs": [("Code Quality: ", 18.5, True, NAVY), ("Add ", 18.5, False, CHARCOAL), ("proper comments", 18.5, True, HL_GREEN), (" explaining logic and ", 18.5, False, CHARCOAL), ("test with different inputs", 18.5, True, HL_TEAL), (".", 18.5, False, CHARCOAL)]},
    ], size_pt=18.5, space_after=12)

    add_card(sl, 6.78, 1.38, 6.00, 2.94, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 6.98, 1.48, 5.60, 0.42, [("Required File & Record Format:", 21, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 6.98, 1.98, 5.60, 2.22, [
        {"runs": [("Save all code in ", 18, False, CHARCOAL), ("ONE single Python file", 18, True, HL_RED), (" named cleanly with your Roll Number.", 18, False, CHARCOAL)]},
        {"runs": [("Include ", 18, False, CHARCOAL), ("output screenshots", 18, True, HL_GREEN), (" and ", 18, False, CHARCOAL), ("brief explanations", 18, True, HL_TEAL), (" for every task inside the practical record.", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=10)

    add_card(sl, 6.78, 4.48, 6.00, 2.28, fill=NAVY, border=TEAL, border_pt=1.5)
    add_text_box(sl, 6.90, 4.62, 5.76, 0.36, [("Mandatory Python Filename Convention:", 17.0, True, HL_DARK_TEAL, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 6.84, 5.10, 5.88, 0.56, [
        ("SECE4221_PRACTICAL_ARTIFICIAL_INTELLIGENCE_<RollNo>.py", 13.5, True, HL_DARK_AMBER, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_text_box(sl, 6.84, 5.80, 5.88, 0.52, [
        ("Example: SECE4221_PRACTICAL_ARTIFICIAL_INTELLIGENCE_2026CS045.py", 13.0, True, HL_DARK_GREEN, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Emphasize that Tasks 01 to 03 are structured analysis tables, Tasks 04 to 08 require well-commented Python code tested on multiple inputs, and everything goes into one cleanly named .py file.")

    # =========================================================================
    # SLIDE 4: AGENT MODEL, PEAS & PRACTICAL OBJECTIVE
    # =========================================================================
    sl = next_slide("Core AI Agent Concept, PEAS & Lab Objective", "FOUNDATIONS")
    add_card(sl, 0.55, 1.38, 6.45, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.50, 6.05, 0.42, [("How We View Any AI System:", 21, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.02, 6.05, 4.60, [
        {"runs": [("Agent View: ", 18.5, True, NAVY), ("An AI system perceives its world via ", 18.5, False, CHARCOAL), ("Sensors", 18.5, True, HL_TEAL), (" and responds via ", 18.5, False, CHARCOAL), ("Actuators", 18.5, True, HL_BLUE), (".", 18.5, False, CHARCOAL)]},
        {"runs": [("PEAS Framework: ", 18.5, True, NAVY), ("Describes the task via ", 18.5, False, CHARCOAL), ("Performance measure", 18.5, True, HL_GREEN), (", ", 18.5, False, CHARCOAL), ("Environment", 18.5, True, HL_TEAL), (", ", 18.5, False, CHARCOAL), ("Actuators", 18.5, True, HL_BLUE), (", and ", 18.5, False, CHARCOAL), ("Sensors", 18.5, True, HL_VIOLET), (".", 18.5, False, CHARCOAL)]},
        {"runs": [("Environment Difficulty: ", 18.5, True, NAVY), ("Properties like ", 18.5, False, CHARCOAL), ("observable", 18.5, True, HL_RED), (", ", 18.5, False, CHARCOAL), ("deterministic", 18.5, True, HL_RED), (", and ", 18.5, False, CHARCOAL), ("dynamic", 18.5, True, HL_RED), (" decide problem complexity.", 18.5, False, CHARCOAL)]},
        {"runs": [("Lab Objective: ", 18.5, True, NAVY), ("Explore real AI systems, model them using ", 18.5, False, CHARCOAL), ("PEAS + Task Environments", 18.5, True, HL_TEAL), (", and build ", 18.5, False, CHARCOAL), ("Python agents & rule-based AI", 18.5, True, HL_GREEN), (".", 18.5, False, CHARCOAL)]},
    ], size_pt=18.5, space_after=10)

    # Right side: Editable PEAS & Agent Architecture diagram
    add_card(sl, 7.22, 1.38, 5.56, 5.40, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 7.40, 1.48, 5.20, 0.40, [("Agent + PEAS Architecture", 20, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    add_card(sl, 7.55, 2.02, 2.25, 0.85, fill=NAVY, border=NAVY, border_pt=1.3)
    add_text_box(sl, 7.60, 2.08, 2.15, 0.72, [("P — Performance", 16.5, True, HL_DARK_GREEN, 2), ("How success is measured", 13.0, False, WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_card(sl, 10.20, 2.02, 2.25, 0.85, fill=TEAL, border=TEAL, border_pt=1.3)
    add_text_box(sl, 10.25, 2.08, 2.15, 0.72, [("E — Environment", 16.5, True, HL_DARK_TEAL, 2), ("World around the agent", 13.0, False, WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_card(sl, 7.55, 3.30, 4.90, 1.28, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.70, 3.38, 4.60, 0.36, [("Agent Brain (Python Program Logic)", 17.0, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 7.70, 3.80, 4.60, 0.66, [("Reads state / percepts → fires reflex or IF–THEN rules → picks optimal action", 15.0, False, CHARCOAL, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    add_card(sl, 7.55, 5.02, 2.25, 0.85, fill=ACCENT_BLUE, border=NAVY, border_pt=1.3)
    add_text_box(sl, 7.60, 5.08, 2.15, 0.72, [("S — Sensors", 16.5, True, WHITE, 2), ("Inputs from environment", 13.0, False, WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_card(sl, 10.20, 5.02, 2.25, 0.85, fill=GREEN_NODE, border=GREEN_NODE, border_pt=1.3)
    add_text_box(sl, 10.25, 5.08, 2.15, 0.72, [("A — Actuators", 16.5, True, WHITE, 2), ("Actions on environment", 13.0, False, WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_connector_line(sl, 8.67, 5.02, 8.67, 4.58, color=TEAL, width_pt=2.2)
    add_connector_line(sl, 11.32, 4.58, 11.32, 5.02, color=GREEN_NODE, width_pt=2.2)
    add_text_box(sl, 7.45, 6.08, 5.10, 0.50, [("Every task in Practical 1 maps straight to P, E, A, or S!", 15.0, True, HL_RED, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Remind students of the four letters of PEAS and show how sensors feed inputs into the Python decision logic while actuators execute actions back into the world.")

    # =========================================================================
    # SLIDE 5: TASK ENVIRONMENT PROPERTIES TABLE (Page 4)
    # =========================================================================
    sl = next_slide("Task Environment Properties (6 Core Dimensions)", "FOUNDATIONS")
    rows_env = [
        ["Property", "Possible Options", "Standard AI Examples"],
        ["Observable", [("Fully", 16.5, True, HL_GREEN), ("  /  ", 16.5, False, CHARCOAL), ("Partially", 16.5, True, HL_RED)], [("Chess (fully)", 16.5, True, HL_BLUE), (" vs ", 16.5, False, CHARCOAL), ("Poker (partially)", 16.5, True, HL_VIOLET)]],
        ["Agents", [("Single", 16.5, True, HL_TEAL), ("  /  ", 16.5, False, CHARCOAL), ("Multi", 16.5, True, HL_BLUE)], [("Crossword (single)", 16.5, True, HL_TEAL), (" vs ", 16.5, False, CHARCOAL), ("Chess (multi)", 16.5, True, HL_VIOLET)]],
        ["Deterministic", [("Deterministic", 16.5, True, HL_GREEN), ("  /  ", 16.5, False, CHARCOAL), ("Stochastic", 16.5, True, HL_RED)], [("Chess", 16.5, True, HL_BLUE), (" vs ", 16.5, False, CHARCOAL), ("Taxi driving", 16.5, True, HL_VIOLET)]],
        ["Episodic", [("Episodic", 16.5, True, HL_TEAL), ("  /  ", 16.5, False, CHARCOAL), ("Sequential", 16.5, True, HL_BLUE)], [("Image classification", 16.5, True, HL_BLUE), (" vs ", 16.5, False, CHARCOAL), ("Chess", 16.5, True, HL_VIOLET)]],
        ["Static", [("Static", 16.5, True, HL_GREEN), ("  /  ", 16.5, False, CHARCOAL), ("Dynamic", 16.5, True, HL_RED)], [("Crossword", 16.5, True, HL_TEAL), (" vs ", 16.5, False, CHARCOAL), ("Taxi driving", 16.5, True, HL_VIOLET)]],
        ["Discrete", [("Discrete", 16.5, True, HL_BLUE), ("  /  ", 16.5, False, CHARCOAL), ("Continuous", 16.5, True, HL_RED)], [("Chess", 16.5, True, HL_BLUE), (" vs ", 16.5, False, CHARCOAL), ("Taxi driving", 16.5, True, HL_VIOLET)]],
    ]
    add_styled_table(sl, rows_env, 0.55, 1.38, 12.23, 4.35, col_widths_in=[2.40, 4.25, 5.58], font_size=16.5)

    add_card(sl, 0.55, 5.92, 12.23, 0.88, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.35)
    add_text_box(sl, 0.75, 5.98, 11.83, 0.76, [{
        "space_after": 0,
        "runs": [
            ("Key Rule for Tasks 03 & Exam: ", 17.5, True, AMBER_NODE),
            ("Real-world systems like ", 17.5, False, CHARCOAL),
            ("Taxi Driving", 17.5, True, HL_VIOLET),
            (" are the hardest (", 17.5, False, CHARCOAL),
            ("Partially Observable, Multi-Agent, Stochastic, Sequential, Dynamic, Continuous", 17.5, True, HL_RED),
            ("), whereas ", 17.5, False, CHARCOAL),
            ("Crossword", 17.5, True, HL_GREEN),
            (" is the simplest.", 17.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Walk through all 6 Russell & Norvig task environment dimensions from the manual. Students will apply this exact 6-column taxonomy to 5 systems in Task 03.")

    # =========================================================================
    # SLIDE 6: REFERENCE CODE — SIMPLE REFLEX VACUUM AGENT (Page 5)
    # =========================================================================
    sl = next_slide("Reference Code: Simple Reflex Vacuum Agent", "STARTER CODE")
    add_python_panel(
        sl,
        "Python 3  •  Interactive Reflex Vacuum Agent (Starter Code)",
        [
            "def reflex_vacuum_agent(location, status):",
            '    """Return condition-action move without internal memory."""',
            '    if status.lower() == "dirty":',
            '        return "Suck"            # Clean dirty square first',
            '    return "Right" if location.upper() == "A" else "Left"',
            "",
            "# Interactive user prompt for room location & cleanliness",
            'loc = input("Current Room (A or B): ").strip().upper() or "A"',
            'st  = input("Status (Dirty or Clean): ").strip().title() or "Dirty"',
            'action = reflex_vacuum_agent(loc, st)',
            'print(f"Percept=({loc}, {st}) -> Selected Action: {action}")',
        ],
        "How This Agent Works:",
        [
            {"runs": [("Interactive Input: ", 16, True, HL_RED), ("Reads Room ", 16, False, CHARCOAL), ("(A/B)", 16, True, HL_BLUE), (" & Status ", 16, False, CHARCOAL), ("(Dirty/Clean)", 16, True, HL_TEAL), (" cleanly.", 16, False, CHARCOAL)]},
            {"runs": [("Rule 1: ", 16, True, NAVY), ("If dirty → emits ", 16, False, CHARCOAL), ('"Suck"', 16, True, HL_GREEN), (" immediately.", 16, False, CHARCOAL)]},
            {"runs": [("Rule 2: ", 16, True, NAVY), ("If clean at A → ", 16, False, CHARCOAL), ('"Right"', 16, True, HL_BLUE), ("; at B → ", 16, False, CHARCOAL), ('"Left"', 16, True, HL_BLUE), (".", 16, False, CHARCOAL)]},
            {"runs": [("Catch: ", 16, True, HL_RED), ("Once both squares are clean, it keeps pacing ", 16, False, CHARCOAL), ("A ↔ B forever", 16, True, HL_RED), ("!", 16, False, CHARCOAL)]},
        ],
        "Current Room (A or B): A\nStatus (Dirty or Clean): Dirty\nPercept=(A, Dirty) -> Selected Action: Suck",
        code_size_pt=14.0,
    )
    add_notes(sl, "Show students how clean and short a condition-action reflex agent is in Python, then highlight its limitation: even after cleaning both squares, it moves Left forever because it lacks memory.")

    # =========================================================================
    # SLIDE 7: 6-STEP PRACTICAL WORKFLOW (Page 6)
    # =========================================================================
    sl = next_slide("Six-Step Workflow for Completing This Practical", "PRACTICAL WORKFLOW")
    steps_data = [
        ("1", "Pick an AI\nSystem", TEAL, LIGHT_TEAL_BG),
        ("2", "Identify Sensors\n& Actuators", NAVY, LIGHT_BLUE_BG),
        ("3", "Write\nPEAS", TEAL, LIGHT_TEAL_BG),
        ("4", "Classify\nEnvironment", NAVY, LIGHT_BLUE_BG),
        ("5", "Implement\nAgent", TEAL, LIGHT_TEAL_BG),
        ("6", "Test &\nObserve", NAVY, LIGHT_BLUE_BG),
    ]
    start_x = 0.55
    card_w = 1.76
    gap_w = 0.33
    for idx, (num, label, col, bg) in enumerate(steps_data):
        cx = start_x + idx * (card_w + gap_w)
        # Step number badge
        badge = add_card(sl, cx + 0.58, 1.50, 0.60, 0.44, fill=AMBER_NODE, border=AMBER_NODE, border_pt=1.0, radius=0.45)
        btf = badge.text_frame; btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]; bp.alignment = PP_ALIGN.CENTER
        set_run(bp.add_run(), num, 18.0, bold=True, color=WHITE)

        add_card(sl, cx, 2.08, card_w, 1.90, fill=col, border=NAVY if col == TEAL else TEAL, border_pt=1.5, radius=0.10)
        add_text_box(sl, cx + 0.08, 2.22, card_w - 0.16, 1.62, [(label, 17.5, True, WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        if idx < 5:
            add_arrow_box(sl, cx + card_w + 0.03, 2.91, w_in=0.27, h_in=0.24, color=AMBER_NODE, direction="right")

    add_card(sl, 0.55, 4.32, 12.23, 2.42, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 4.44, 11.83, 0.40, [("How This 6-Step Workflow Maps Across Tasks 01–10:", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 4.90, 11.83, 1.75, [
        {"runs": [("Steps 1–4 (Analysis, Tasks 01–03): ", 18, True, HL_TEAL), ("Select real AI applications, document ", 18, False, CHARCOAL), ("PEAS dictionaries", 18, True, HL_BLUE), (", and classify all ", 18, False, CHARCOAL), ("6 environment properties", 18, True, HL_RED), (".", 18, False, CHARCOAL)]},
        {"runs": [("Steps 5–6 (Implementation, Tasks 04–10): ", 18, True, HL_GREEN), ("Build ", 18, False, CHARCOAL), ("Reflex, Model-Based, Expert, Chatbot & Magic-Square agents", 18, True, HL_BLUE), (", run multi-case tests, and record ", 18, False, CHARCOAL), ("Turing Test & comparison observations", 18, True, HL_VIOLET), (".", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=8)
    add_notes(sl, "Use this 6-step map to orient students before they begin coding: first analyze systems cleanly with PEAS and task environment properties, then implement and benchmark agents.")

    # =========================================================================
    # SLIDE 8: TASK 01 — EXPLORE AI SYSTEMS AROUND YOU (Page 7)
    # =========================================================================
    sl = next_slide("Task 01: Explore AI Systems Around You", "TASK 01 • ANALYSIS", mark_section="Analysis")
    add_card(sl, 0.55, 1.34, 12.23, 1.24, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 0.75, 1.42, 11.83, 1.08, [
        {"space_after": 4, "runs": [("Task Requirement: ", 18.5, True, NAVY), ("List ", 18.5, False, CHARCOAL), ("5 AI systems you use in daily life", 18.5, True, HL_RED), (" (e.g., face unlock, maps, voice assistant, recommendations, spam filter).", 18.5, False, CHARCOAL)]},
        {"space_after": 0, "runs": [("Present as a Table: ", 18.5, True, HL_TEAL), ("State the ", 18.5, False, CHARCOAL), ("Task Performed", 18.5, True, HL_BLUE), (", ", 18.5, False, CHARCOAL), ("Major Area of AI", 18.5, True, HL_GREEN), (" (NLP, Vision, ML, Robotics), and ", 18.5, False, CHARCOAL), ("Task Category", 18.5, True, HL_VIOLET), (" (Mundane / Formal / Expert).", 18.5, False, CHARCOAL)]},
    ], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    t1_rows = [
        ["#", "AI System", "Task Performed", "Major AI Area", "Task Category"],
        ["1", "Phone Face Unlock", "Verifies user face to unlock screen", [("Computer Vision + Deep Learning", 15.5, True, HL_BLUE)], [("Mundane", 15.5, True, HL_TEAL)]],
        ["2", "Google Maps Routing", "Finds fastest route using live traffic", [("Heuristic Search (A*) + ML", 15.5, True, HL_TEAL)], [("Formal / Expert", 15.5, True, HL_VIOLET)]],
        ["3", "Voice Assistant (Siri/Alexa)", "Understands voice & performs actions", [("NLP + Speech Recognition", 15.5, True, HL_BLUE)], [("Mundane", 15.5, True, HL_TEAL)]],
        ["4", "YouTube / Netflix Feed", "Suggests next videos from watch history", [("Machine Learning (Recommender)", 15.5, True, HL_GREEN)], [("Mundane / Expert", 15.5, True, HL_VIOLET)]],
        ["5", "Gmail Spam Filter", "Flags unwanted / phishing emails", [("NLP + Classification ML", 15.5, True, HL_RED)], [("Expert / Formal", 15.5, True, HL_VIOLET)]],
    ]
    add_styled_table(sl, t1_rows, 0.55, 2.74, 12.23, 4.02, col_widths_in=[0.55, 2.65, 3.85, 3.18, 2.00], font_size=15.5, center_cols={0, 4})
    add_notes(sl, "Students may substitute their own 5 daily apps cleanly while keeping the 4 columns: System, Task, AI Area, and Module 1 Category (Mundane, Formal, or Expert).")

    # =========================================================================
    # SLIDE 9: TASK 02 — PEAS DESCRIPTION (Page 8)
    # =========================================================================
    sl = next_slide("Task 02: Complete PEAS Description in Python", "TASK 02 • PEAS")
    add_card(sl, 0.55, 1.38, 6.25, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.85, 0.40, [("4 Required Systems (Store as Python Dicts):", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.98, 5.85, 4.65, [
        {"runs": [("(a) Medical Diagnosis System: ", 17.5, True, HL_RED), ("P: ", 17.5, True, NAVY), ("accurate diagnosis, low cost  |  ", 17.5, False, CHARCOAL), ("E: ", 17.5, True, NAVY), ("patient, hospital  |  ", 17.5, False, CHARCOAL), ("A: ", 17.5, True, NAVY), ("display tests/treatment  |  ", 17.5, False, CHARCOAL), ("S: ", 17.5, True, NAVY), ("symptoms, lab reports.", 17.5, False, CHARCOAL)]},
        {"runs": [("(b) Part-Picking Robot (Factory): ", 17.5, True, HL_TEAL), ("P: ", 17.5, True, NAVY), ("% parts sorted correctly  |  ", 17.5, False, CHARCOAL), ("E: ", 17.5, True, NAVY), ("conveyor belt, bins  |  ", 17.5, False, CHARCOAL), ("A: ", 17.5, True, NAVY), ("jointed arm & gripper  |  ", 17.5, False, CHARCOAL), ("S: ", 17.5, True, NAVY), ("camera, joint encoders.", 17.5, False, CHARCOAL)]},
        {"runs": [("(c) Interactive English Tutor: ", 17.5, True, HL_BLUE), ("P: ", 17.5, True, NAVY), ("student test score gain  |  ", 17.5, False, CHARCOAL), ("E: ", 17.5, True, NAVY), ("students, testing app  |  ", 17.5, False, CHARCOAL), ("A: ", 17.5, True, NAVY), ("exercises, hints, feedback  |  ", 17.5, False, CHARCOAL), ("S: ", 17.5, True, NAVY), ("typed/spoken answers.", 17.5, False, CHARCOAL)]},
        {"runs": [("(d) Your Own Choice: ", 17.5, True, HL_VIOLET), ("Pick any real AI tool (e.g., ", 17.5, False, CHARCOAL), ("Autonomous Drone", 17.5, True, HL_GREEN), (" or ", 17.5, False, CHARCOAL), ("Spam Filter", 17.5, True, HL_GREEN), (") and print all 4 dicts neatly.", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=10)

    # Right side: Sample Python dictionary formatting card
    add_card(sl, 7.00, 1.38, 5.78, 5.40, fill=RGBColor(15, 31, 56), border=TEAL, border_pt=1.5, radius=0.0)
    hdr = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.00), Inches(1.38), Inches(5.78), Inches(0.38))
    hdr.fill.solid(); hdr.fill.fore_color.rgb = RGBColor(22, 50, 92); no_border(hdr)
    add_text_box(sl, 7.16, 1.40, 5.46, 0.34, [("Python 3  •  PEAS Dictionary Template", 14.5, True, RGBColor(186, 230, 253), 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    tb_peas = sl.shapes.add_textbox(Inches(7.16), Inches(1.88), Inches(5.46), Inches(4.78))
    render_syntax_code(tb_peas, [
        "peas_systems = {",
        '    "Medical Diagnosis": {',
        '        "P": "Healthy patient, accuracy, low cost",',
        '        "E": "Patient, hospital database, doctors",',
        '        "A": "Display diagnosis, tests, treatments",',
        '        "S": "Keyboard symptoms, lab & scan results"',
        "    },",
        '    "Part-Picking Robot": {',
        '        "P": "Correctly sorted parts per minute",',
        '        "E": "Conveyor belt with parts & bins",',
        '        "A": "Robot arm joints and gripper hand",',
        '        "S": "Overhead camera, angle & force sensors"',
        "    }",
        "}",
        "for name, d in peas_systems.items():",
        '    print(f"=== {name} ===")',
        '    for k, v in d.items(): print(f"  {k}: {v}")',
    ], code_size_pt=13.5)
    add_notes(sl, "Students must store all four PEAS descriptions in a clean Python dictionary and print them nicely formatted for their practical record screenshots.")

    # =========================================================================
    # SLIDE 10: TASK 03 — CLASSIFY TASK ENVIRONMENTS (Page 9)
    # =========================================================================
    sl = next_slide("Task 03: Classify 5 Task Environments & Justify", "TASK 03 • ENVIRONMENTS")
    t3_rows = [
        ["Task / Domain", "Observable", "Agents", "Deterministic", "Episodic", "Static", "Discrete"],
        ["Crossword Puzzle", [("Fully", 14.5, True, HL_GREEN)], "Single", "Deterministic", "Sequential", "Static", "Discrete"],
        ["Chess with a Clock", "Fully", "Multi", "Deterministic*", "Sequential", [("Semi-Dynamic", 14.5, True, HL_AMBER)], "Discrete"],
        ["Taxi Driving", [("Partially", 14.5, True, HL_RED)], "Multi", [("Stochastic", 14.5, True, HL_RED)], "Sequential", [("Dynamic", 14.5, True, HL_RED)], [("Continuous", 14.5, True, HL_RED)]],
        ["Medical Diagnosis", [("Partially", 14.5, True, HL_RED)], "Single", [("Stochastic", 14.5, True, HL_RED)], "Sequential", [("Dynamic", 14.5, True, HL_RED)], [("Continuous", 14.5, True, HL_RED)]],
        ["Image Analysis", "Fully", "Single", "Deterministic", [("Episodic", 14.5, True, HL_TEAL)], [("Semi-Dynamic", 14.5, True, HL_AMBER)], [("Continuous", 14.5, True, HL_RED)]],
    ]
    add_styled_table(sl, t3_rows, 0.55, 1.36, 12.23, 3.60, col_widths_in=[2.63, 1.55, 1.25, 1.80, 1.65, 1.75, 1.60], font_size=14.5, center_cols={1, 2, 3, 4, 5, 6})

    add_card(sl, 0.55, 5.14, 12.23, 1.66, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 0.75, 5.22, 11.83, 0.38, [("Task 03 Coding & Justification Instructions:", 19, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 5.64, 11.83, 1.08, [
        {"runs": [("Python Format: ", 17, True, NAVY), ("Store all 5 rows in a ", 17, False, CHARCOAL), ("dictionary or Pandas DataFrame", 17, True, HL_BLUE), (" and print cleanly as a table.", 17, False, CHARCOAL)]},
        {"runs": [("Justification: ", 17, True, NAVY), ("Explain ", 17, False, CHARCOAL), ("any two tricky cases", 17, True, HL_RED), (" — e.g., why ", 17, False, CHARCOAL), ("Chess with a Clock is Semi-Dynamic", 17, True, HL_AMBER), (" (clock ticks while thinking) & ", 17, False, CHARCOAL), ("Chess is Deterministic* vs opponent strategy", 17, True, HL_VIOLET), (".", 17, False, CHARCOAL)]},
    ], size_pt=17, space_after=4)
    add_notes(sl, "Point out that students often debate whether Chess with a Clock is deterministic or strategic, and why Medical Diagnosis or Image Analysis can vary depending on whether pixel intensity or object labels are inspected.")

    # =========================================================================
    # SLIDE 11: TASK 04 — SIMPLE REFLEX AGENT REQUIREMENTS (Page 10)
    # =========================================================================
    sl = next_slide("Task 04: Simple Reflex Agent Specification & Cases", "TASK 04 • REFLEX AGENT", mark_section="Coding")
    add_card(sl, 0.55, 1.38, 6.20, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.80, 0.42, [("What You Must Implement (Task 04):", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 5.80, 4.65, [
        {"runs": [("Environment: ", 18, True, NAVY), ("Two squares ", 18, False, CHARCOAL), ("(A, B)", 18, True, HL_BLUE), (" starting at location ", 18, False, CHARCOAL), ('"A"', 18, True, HL_TEAL), (" (also test starting at ", 18, False, CHARCOAL), ('"B"', 18, True, HL_TEAL), (").", 18, False, CHARCOAL)]},
        {"runs": [("All 4 Configurations: ", 18, True, NAVY), ("Test ", 18, False, CHARCOAL), ("(Dirty, Dirty)", 18, True, HL_RED), (", ", 18, False, CHARCOAL), ("(Dirty, Clean)", 18, True, HL_BLUE), (", ", 18, False, CHARCOAL), ("(Clean, Dirty)", 18, True, HL_TEAL), (", and ", 18, False, CHARCOAL), ("(Clean, Clean)", 18, True, HL_GREEN), (".", 18, False, CHARCOAL)]},
        {"runs": [("Time Horizon: ", 18, True, NAVY), ("Simulate ", 18, False, CHARCOAL), ("6 steps", 18, True, HL_RED), (" per initial configuration and print the ", 18, False, CHARCOAL), ("full action sequence", 18, True, HL_TEAL), (".", 18, False, CHARCOAL)]},
        {"runs": [("Performance Score: ", 18, True, NAVY), ("Award ", 18, False, CHARCOAL), ("+1 point for every clean square", 18, True, HL_GREEN), (" after each step (", 18, False, CHARCOAL), ("max = 12 points", 18, True, HL_GREEN), (" over 6 steps).", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=10)

    t4_rows = [
        ["Initial State (A, B)", "Action Trace (6 Steps, Start A)", "Score / 12"],
        ['("Dirty", "Dirty")', "Suck → Right → Suck → Left → Right → Left", [("10", 16.5, True, HL_TEAL)]],
        ['("Dirty", "Clean")', "Suck → Right → Left → Right → Left → Right", [("12", 16.5, True, HL_GREEN)]],
        ['("Clean", "Dirty")', "Right → Suck → Left → Right → Left → Right", [("11", 16.5, True, HL_BLUE)]],
        ['("Clean", "Clean")', "Right → Left → Right → Left → Right → Left", [("12", 16.5, True, HL_GREEN)]],
    ]
    add_card(sl, 6.95, 1.38, 5.83, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.12, 1.48, 5.50, 0.42, [("Expected Results Starting at Square A:", 19.5, True, NAVY, 0)], margin_in=0.0)
    add_styled_table(sl, t4_rows, 7.12, 2.04, 5.49, 3.05, col_widths_in=[1.62, 2.97, 0.90], font_size=14.5, center_cols={2})
    add_text_box(sl, 7.12, 5.30, 5.49, 1.30, [
        {"space_after": 4, "runs": [("Notice the Waste: ", 17.5, True, HL_RED), ("All 4 configs make ", 17.5, False, CHARCOAL), ("6 moves", 17.5, True, HL_RED), (" even when both rooms are already Clean!", 17.5, False, CHARCOAL)]},
        {"space_after": 0, "runs": [("Next Step (Task 05): ", 17.5, True, HL_GREEN), ("Adding internal memory eliminates pointless back-and-forth moves.", 17.5, False, CHARCOAL)]},
    ], margin_in=0.0)
    add_notes(sl, "Verify this trace with students on the board: in (Dirty, Dirty) starting at A, step 0 cleans A (+1), step 1 moves Right (+1), step 2 cleans B (+2), and steps 3 to 5 stay Clean (+6), giving 10/12 total score while still pacing 6 moves.")

    # =========================================================================
    # SLIDE 12: TASK 04 PYTHON HARNESS & VERIFIED SCORE
    # =========================================================================
    sl = next_slide("Task 04: Python Simulation Across All 4 Configurations", "TASK 04 • CODE")

    add_python_panel(
        sl,
        "Python 3  •  Task 04 Multi-Config Simulator (With Input)",
        [
            "def run_reflex(init_a, init_b, steps=6):",
            '    """Simulate reflex vacuum agent and score cleanliness."""',
            '    world = {"A": init_a, "B": init_b}',
            '    loc, actions, score = "A", [], 0',
            "    for _ in range(steps):",
            "        act = reflex_vacuum_agent(loc, world[loc])",
            "        actions.append(act)",
            '        if act == "Suck": world[loc] = "Clean"',
            '        else: loc = "B" if act == "Right" else "A"',
            '        score += list(world.values()).count("Clean")',
            "    return actions, score",
            "",
            "# Prompt student for custom initial room states",
            'a0 = input("Room A initial (Dirty/Clean): ").strip().title() or "Dirty"',
            'b0 = input("Room B initial (Dirty/Clean): ").strip().title() or "Dirty"',
            "acts, sc = run_reflex(a0, b0)",
            'print(f"Config ({a0}, {b0}) -> Score={sc}/12 | Moves={acts}")',
        ],
        "How Scoring Works:",
        [
            {"runs": [("Interactive Config: ", 16, True, HL_RED), ("Test any of the 4 setups live via ", 16, False, CHARCOAL), ("input()", 16, True, HL_BLUE), (".", 16, False, CHARCOAL)]},
            {"runs": [("Count After Action: ", 16, True, NAVY), ("Add ", 16, False, CHARCOAL), ("+1 per Clean room", 16, True, HL_GREEN), (" at each step (max 12).", 16, False, CHARCOAL)]},
            {"runs": [("Always 6 Moves: ", 16, True, HL_RED), ("Cannot emit ", 16, False, CHARCOAL), ('"NoOp"', 16, True, HL_RED), (" without state memory!", 16, False, CHARCOAL)]},
        ],
        "Room A initial (Dirty/Clean): Dirty  |  Room B: Dirty\nConfig (Dirty, Dirty) -> Score=10/12 | Moves=['Suck','Right','Suck',...]",
        code_size_pt=13.5,
    )
    add_notes(sl, "Walk students through the exact 6-step loop and point out why Dirty/Dirty scores 10 (1 + 1 + 2 + 2 + 2 + 2 = 10) while still executing 6 physical moves.")

    # =========================================================================
    # SLIDE 13: TASK 05 — MODEL-BASED REFLEX AGENT (Page 11)
    # =========================================================================
    sl = next_slide("Task 05: Model-Based Reflex Agent (State Memory)", "TASK 05 • MEMORY AGENT")
    add_card(sl, 0.55, 1.38, 6.20, 5.40, fill=RGBColor(15, 31, 56), border=TEAL, border_pt=1.5, radius=0.0)
    hdr13 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(6.20), Inches(0.38))
    hdr13.fill.solid(); hdr13.fill.fore_color.rgb = RGBColor(22, 50, 92); no_border(hdr13)
    add_text_box(sl, 0.72, 1.40, 5.86, 0.34, [("Python 3  •  Model-Based Agent With Memory", 14.5, True, RGBColor(186, 230, 253), 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    tb_model = sl.shapes.add_textbox(Inches(0.72), Inches(1.88), Inches(5.86), Inches(4.78))
    render_syntax_code(tb_model, [
        "class ModelVacuumAgent:",
        "    def __init__(self):",
        '        self.model = {"A": "Unknown", "B": "Unknown"}',
        "",
        "    def act(self, loc, status):",
        "        self.model[loc] = status     # update memory",
        '        if self.model["A"] == "Clean" and \\',
        '           self.model["B"] == "Clean":',
        '            return "NoOp"            # STOP! Save power',
        '        if status == "Dirty":',
        '            self.model[loc] = "Clean"',
        '            return "Suck"',
        '        return "Right" if loc == "A" else "Left"',
    ], code_size_pt=14.0)

    add_card(sl, 6.95, 1.38, 5.83, 2.74, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.35)
    add_text_box(sl, 7.12, 1.46, 5.49, 0.36, [("Task 04 vs Task 05 Comparison:", 19.0, True, NAVY, 0)], margin_in=0.0)
    cmp_45 = [
        ["Metric", "Simple Reflex", "Model-Based"],
        ["(Dirty, Dirty) Moves", "6 moves", [("3 moves + NoOp", 14.0, True, HL_GREEN)]],
        ["(Clean, Clean) Moves", "6 moves", [("1 check + NoOp", 14.0, True, HL_GREEN)]],
        ["Cleanliness Score", "10 – 12 / 12", [("Same + Zero Waste", 14.0, True, HL_TEAL)]],
    ]
    add_styled_table(sl, cmp_45, 7.12, 1.90, 5.49, 2.02, col_widths_in=[1.85, 1.65, 1.99], font_size=14.0, center_cols={1, 2})

    add_card(sl, 6.95, 4.26, 5.83, 2.52, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.35)
    add_text_box(sl, 7.12, 4.35, 5.49, 0.36, [("Why Internal Memory Helps:", 19.0, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 7.12, 4.76, 5.49, 1.94, [
        {"runs": [("Tracks History: ", 16.5, True, NAVY), ("Remembers which square it already cleaned.", 16.5, False, CHARCOAL)]},
        {"runs": [("Halts Cleanly: ", 16.5, True, HL_GREEN), ('Emits "NoOp"', 16.5, True, HL_GREEN), (" once both squares are verified Clean.", 16.5, False, CHARCOAL)]},
        {"runs": [("Energy & Wear Savings: ", 16.5, True, HL_TEAL), ("Cuts unnecessary movement by ", 16.5, False, CHARCOAL), ("50–80%", 16.5, True, HL_RED), ("!", 16.5, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=5)
    add_notes(sl, "Highlight that internal state converts blind movement into deliberate termination via NoOp while maintaining identical or better cleanliness scores.")

    # =========================================================================
    # SLIDE 14: TASK 06 — RULE-BASED EXPERT SYSTEM (Page 12)
    # =========================================================================
    sl = next_slide("Task 06: Rule-Based PC Troubleshooter (>= 6 Rules)", "TASK 06 • EXPERT SYSTEM", mark_section="RuleSystems")
    add_card(sl, 0.55, 1.38, 6.20, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.80, 0.40, [("Sample Knowledge Base (6 IF–THEN Rules):", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.96, 5.80, 4.70, [
        {"runs": [("R1: ", 16.5, True, HL_RED), ("IF no power AND fan silent → ", 16.5, True, NAVY), ("Check power cable / PSU.", 16.5, False, CHARCOAL)]},
        {"runs": [("R2: ", 16.5, True, HL_RED), ("IF power ON AND blank screen → ", 16.5, True, NAVY), ("Check HDMI / monitor.", 16.5, False, CHARCOAL)]},
        {"runs": [("R3: ", 16.5, True, HL_TEAL), ("IF beeps at boot AND no display → ", 16.5, True, NAVY), ("Reseat RAM modules.", 16.5, False, CHARCOAL)]},
        {"runs": [("R4: ", 16.5, True, HL_TEAL), ("IF loud fan AND shuts down → ", 16.5, True, NAVY), ("Clean dust / thermal paste.", 16.5, False, CHARCOAL)]},
        {"runs": [("R5: ", 16.5, True, HL_BLUE), ("IF PC works AND no internet → ", 16.5, True, NAVY), ("Restart Wi-Fi / router.", 16.5, False, CHARCOAL)]},
        {"runs": [("R6: ", 16.5, True, HL_GREEN), ("IF slow disk 100% AND freeze → ", 16.5, True, NAVY), ("Close startup apps / SSD check.", 16.5, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=8)

    add_card(sl, 6.95, 1.38, 5.83, 2.30, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.12, 1.46, 5.49, 0.38, [("Expert System Architecture & Explanation:", 19, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 7.12, 1.90, 5.49, 1.65, [
        {"runs": [("Interactive Input: ", 16.5, True, NAVY), ("Ask user ", 16.5, False, CHARCOAL), ("yes/no symptoms", 16.5, True, HL_BLUE), (" cleanly.", 16.5, False, CHARCOAL)]},
        {"runs": [("Inference Engine: ", 16.5, True, NAVY), ("Match facts against ", 16.5, False, CHARCOAL), ("at least 6 rules", 16.5, True, HL_TEAL), (".", 16.5, False, CHARCOAL)]},
        {"runs": [("Explanation Facility: ", 16.5, True, HL_GREEN), ("Print ", 16.5, False, CHARCOAL), ("BOTH the advice AND which Rule ID fired", 16.5, True, HL_RED), ("!", 16.5, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=6)

    add_card(sl, 6.95, 3.84, 5.83, 2.94, fill=RGBColor(15, 31, 56), border=TEAL, border_pt=1.5, radius=0.0)
    add_text_box(sl, 7.12, 3.92, 5.49, 0.34, [("Python Pattern  •  Forward Rule Matcher + Explanation", 14.0, True, RGBColor(186, 230, 253), 0)], margin_in=0.0)
    tb_es = sl.shapes.add_textbox(Inches(7.12), Inches(4.30), Inches(5.49), Inches(2.40))
    render_syntax_code(tb_es, [
        'rules = [("R1", {"no_power", "fan_silent"}, "Check cable / PSU"),',
        '         ("R2", {"power_on", "blank_screen"}, "Check HDMI / monitor")]',
        'raw = input("Enter symptoms (comma-separated): ").lower().split(",")',
        "facts = {s.strip() for s in raw if s.strip()}",
        "fired = False",
        "for rid, conds, advice in rules:",
        "    if conds.issubset(facts):",
        '        print(f"Fired {rid}: {conds} -> {advice}")',
        "        fired = True",
        'if not fired: print("No matching rule — escalate to lab tech!")',
    ], code_size_pt=13.2)
    add_notes(sl, "Emphasize that a true Expert System never just prints an answer—it includes an explanation facility citing exact rule IDs and matched conditions.")

    # =========================================================================
    # SLIDE 15: TASK 07 — RULE-BASED CHATBOT (ELIZA-STYLE) (Page 13)
    # =========================================================================
    sl = next_slide("Task 07: Rule-Based College Chatbot (ELIZA-Style)", "TASK 07 • CHATBOT")
    add_card(sl, 0.55, 1.38, 6.00, 3.02, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.72, 1.46, 5.66, 0.38, [("Required Chatbot Behaviour:", 19.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.72, 1.90, 5.66, 2.40, [
        {"runs": [("4 College Topics: ", 16.5, True, NAVY), ("Answer queries on ", 16.5, False, CHARCOAL), ("admission", 16.5, True, HL_TEAL), (", ", 16.5, False, CHARCOAL), ("timetable", 16.5, True, HL_TEAL), (", ", 16.5, False, CHARCOAL), ("library", 16.5, True, HL_TEAL), (", and ", 16.5, False, CHARCOAL), ("exams", 16.5, True, HL_TEAL), (".", 16.5, False, CHARCOAL)]},
        {"runs": [("Keyword Matching: ", 16.5, True, NAVY), ("Scan lowercased user text for trigger words.", 16.5, False, CHARCOAL)]},
        {"runs": [("Fallback & Exit Loop: ", 16.5, True, NAVY), ("Return polite fallback for unknown queries; stop cleanly when user types ", 16.5, False, CHARCOAL), ('"bye"', 16.5, True, HL_RED), (".", 16.5, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=6)

    add_card(sl, 0.55, 4.56, 6.00, 2.22, fill=LIGHT_RED_BG, border=HL_RED, border_pt=1.35)
    add_text_box(sl, 0.72, 4.64, 5.66, 0.36, [("Record Task: 3 Failure Examples + Turing Analysis", 18.0, True, HL_RED, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.72, 5.04, 5.66, 1.66, [
        {"runs": [("Fail 1 — Synonyms/Typos: ", 15.5, True, NAVY), ('"When is finals week?" misses "exam".', 15.5, False, CHARCOAL)]},
        {"runs": [("Fail 2 — Context Loss: ", 15.5, True, NAVY), ('"What about its timings?" fails without memory.', 15.5, False, CHARCOAL)]},
        {"runs": [("Fail 3 — Negation/Sarcasm: ", 15.5, True, NAVY), ('"I don\'t want exams" triggers exam reply!', 15.5, False, CHARCOAL)]},
    ], size_pt=15.5, space_after=4)

    add_card(sl, 6.75, 1.38, 6.03, 5.40, fill=RGBColor(15, 31, 56), border=TEAL, border_pt=1.5, radius=0.0)
    hdr15 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.75), Inches(1.38), Inches(6.03), Inches(0.38))
    hdr15.fill.solid(); hdr15.fill.fore_color.rgb = RGBColor(22, 50, 92); no_border(hdr15)
    add_text_box(sl, 6.92, 1.40, 5.70, 0.34, [("Python 3  •  Keyword Chatbot Starter", 14.5, True, RGBColor(186, 230, 253), 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    tb_bot = sl.shapes.add_textbox(Inches(6.92), Inches(1.88), Inches(5.70), Inches(4.78))
    render_syntax_code(tb_bot, [
        "responses = {",
        '    "admission": "Admissions open May 15 via PPSU.",',
        '    "timetable": "Posted on the CSE notice board.",',
        '    "library":   "Central Library: 8 AM - 8 PM.",',
        '    "exam":      "End-sem exams begin in November."',
        "}",
        "def reply(msg):",
        "    m = msg.lower().strip()",
        "    for kw, ans in responses.items():",
        "        if kw in m: return ans",
        '    return "Ask about admission, timetable, library, exam."',
        "",
        "while True:",
        '    u = input("You: ")',
        '    if u.lower().strip() == "bye": break',
        '    print("Bot:", reply(u))',
    ], code_size_pt=13.5)
    add_notes(sl, "Students implement this ELIZA-style chatbot first, then deliberately break it with 3 tricky inputs to prepare for the Task 09 Mini Turing Test.")

    # =========================================================================
    # SLIDE 16: TASK 08 — TIC-TAC-TOE MAGIC SQUARE (Page 14)
    # =========================================================================
    sl = next_slide("Task 08: Tic-Tac-Toe Move Using Magic Square", "TASK 08 • GAME AI")
    add_card(sl, 0.55, 1.38, 4.05, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.72, 1.46, 3.71, 0.38, [("Magic Square (Sum = 15):", 19.0, True, NAVY, 0)], margin_in=0.0)
    ms_rows = [["8", "1", "6"], ["3", "5", "7"], ["4", "9", "2"]]
    add_styled_table(sl, ms_rows, 1.00, 1.94, 3.15, 2.15, col_widths_in=[1.05, 1.05, 1.05], font_size=21.0, header_fill=LIGHT_BLUE_BG, center_cols={0, 1, 2}, is_grid_puzzle=True)
    # Color row 0 dark navy on grid puzzle
    ms_tbl = [sh for sh in sl.shapes if sh.has_table][-1].table
    for ci in range(3):
        ms_tbl.cell(0, ci).text_frame.paragraphs[0].runs[0].font.color.rgb = NAVY

    add_bullet_list(sl, 0.72, 4.26, 3.71, 2.40, [
        {"runs": [("Win Move First: ", 15.5, True, HL_GREEN), ("Compute ", 15.5, False, CHARCOAL), ("m = 15 − (a + b)", 15.5, True, HL_RED), (" for two owned squares; if ", 15.5, False, CHARCOAL), ("free", 15.5, True, HL_GREEN), (", win!", 15.5, False, CHARCOAL)]},
        {"runs": [("Block Move Second: ", 15.5, True, HL_AMBER), ("Run same check on ", 15.5, False, CHARCOAL), ("opponent's pairs", 15.5, True, HL_BLUE), (" to block.", 15.5, False, CHARCOAL)]},
        {"runs": [("Test Requirement: ", 15.5, True, NAVY), ("Print suggested moves on ", 15.5, False, CHARCOAL), ("3 board positions", 15.5, True, HL_TEAL), (".", 15.5, False, CHARCOAL)]},
    ], size_pt=15.5, space_after=6)

    add_card(sl, 4.78, 1.38, 8.00, 4.00, fill=RGBColor(15, 31, 56), border=TEAL, border_pt=1.5, radius=0.0)
    hdr16 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.78), Inches(1.38), Inches(8.00), Inches(0.36))
    hdr16.fill.solid(); hdr16.fill.fore_color.rgb = RGBColor(22, 50, 92); no_border(hdr16)
    add_text_box(sl, 4.94, 1.39, 7.68, 0.34, [("Python 3  •  Magic Square Win / Block Function", 14.0, True, RGBColor(186, 230, 253), 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    tb16 = sl.shapes.add_textbox(Inches(4.94), Inches(1.80), Inches(7.68), Inches(3.52))
    render_syntax_code(tb16, [
        "MAGIC = [8, 1, 6, 3, 5, 7, 4, 9, 2]       # Magic square sums to 15",
        "def find_line_move(owned, free):",
        "    for i in range(len(owned)):",
        "        for j in range(i + 1, len(owned)):",
        "            need = 15 - (owned[i] + owned[j])",
        "            if need in free: return need   # Completes line of 15!",
        "    return None",
        "def suggest_move(me, opp):",
        "    free = [m for m in MAGIC if m not in me + opp]",
        "    if (w := find_line_move(me, free)):  return f'WIN at {w}'",
        "    if (b := find_line_move(opp, free)): return f'BLOCK at {b}'",
        "    return f'PLAY {5 if 5 in free else free[0]}'",
        'me  = [int(x) for x in input("Your squares (e.g. 8 1): ").split()]',
        'opp = [int(x) for x in input("Opp squares  (e.g. 3 5): ").split()]',
        'print("AI Move ->", suggest_move(me, opp))',
    ], code_size_pt=12.6)

    add_card(sl, 4.78, 5.52, 8.00, 1.26, fill=RGBColor(15, 31, 56), border=RGBColor(13, 148, 136), border_pt=1.5, radius=0.0)
    oh16 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.78), Inches(5.52), Inches(8.00), Inches(0.32))
    oh16.fill.solid(); oh16.fill.fore_color.rgb = RGBColor(19, 78, 74); no_border(oh16)
    add_text_box(sl, 4.94, 5.53, 7.68, 0.30, [("Verified Test Output (3 Board Positions)", 13.5, True, RGBColor(153, 246, 228), 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_text_box(sl, 4.94, 5.88, 7.68, 0.84, [
        ("Board 1 (me=[8,1], opp=[3,5]) -> WIN at 6   |   Board 2 (me=[4,7], opp=[8,5]) -> BLOCK at 2\nBoard 3 (me=[8], opp=[1]) -> PLAY 5 (Center Priority)", 13.0, True, RGBColor(204, 251, 241), 0),
    ], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Remind students of Module 1 Program 2B: any 3 collinear squares on the 3x3 magic square always sum cleanly to 15.")

    # =========================================================================
    # SLIDE 17: TASK 09 — MINI TURING TEST (Page 15)
    # =========================================================================
    sl = next_slide("Task 09: Classroom Mini Turing Test Activity", "TASK 09 • EVALUATION", mark_section="WrapUp")
    # Diagram top half (y=1.38..4.15)
    add_card(sl, 0.55, 1.38, 12.23, 2.75, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 0.75, 1.46, 11.83, 0.36, [("Live Classroom Experiment Setup (3 Participants):", 19.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    add_card(sl, 0.85, 1.98, 3.10, 1.90, fill=NAVY, border=NAVY, border_pt=1.3)
    add_text_box(sl, 0.95, 2.08, 2.90, 1.70, [
        ("Judge (Classmate)", 18.0, True, HL_DARK_AMBER, 4),
        ("Asks the SAME 5 questions blindly to both A & B.", 15.0, False, WHITE, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_arrow_box(sl, 4.10, 2.38, 0.45, 0.24, color=TEAL, direction="right")
    add_arrow_box(sl, 4.10, 3.22, 0.45, 0.24, color=ACCENT_BLUE, direction="right")

    add_card(sl, 4.72, 1.96, 3.55, 0.88, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.3)
    add_text_box(sl, 4.82, 2.02, 3.35, 0.76, [("Partner A — Human", 16.5, True, HL_GREEN, 2), ("Types natural answers by hand", 14.5, False, CHARCOAL, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_card(sl, 4.72, 3.00, 3.55, 0.88, fill=LIGHT_RED_BG, border=HL_RED, border_pt=1.3)
    add_text_box(sl, 4.82, 3.06, 3.35, 0.76, [("Partner B — Task 07 Bot", 16.5, True, HL_RED, 2), ("Runs ELIZA keyword chatbot", 14.5, False, CHARCOAL, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_arrow_box(sl, 8.42, 2.80, 0.45, 0.26, color=NAVY, direction="right")
    add_card(sl, 9.02, 1.98, 3.45, 1.90, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
    add_text_box(sl, 9.12, 2.08, 3.25, 1.70, [
        ("Blind Verdict", 18.0, True, NAVY, 4),
        ("Can Judge tell which one is the Machine?", 15.5, True, HL_BLUE, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_card(sl, 0.55, 4.30, 12.23, 2.48, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.35)
    add_text_box(sl, 0.75, 4.40, 11.83, 0.38, [("What to Record in Your Practical File:", 19.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 4.82, 11.83, 1.85, [
        {"runs": [("Identification Result: ", 17.5, True, NAVY), ("Record all 5 Q&A pairs and whether the ", 17.5, False, CHARCOAL), ("judge spotted the machine", 17.5, True, HL_RED), (".", 17.5, False, CHARCOAL)]},
        {"runs": [("Giveaway Questions: ", 17.5, True, NAVY), ("Highlight which questions exposed ", 17.5, False, CHARCOAL), ("canned replies / zero reasoning", 17.5, True, HL_VIOLET), (".", 17.5, False, CHARCOAL)]},
        {"runs": [("Improvement Plan: ", 17.5, True, NAVY), ("Explain how ", 17.5, False, CHARCOAL), ("synonym matching, conversation memory & LLM semantics", 17.5, True, HL_GREEN), (" make it convincing.", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=6)
    add_notes(sl, "Pair students in groups of three in the lab for 10 minutes so they experience first-hand why simple pattern matching fails Turing-style questioning.")

    # =========================================================================
    # SLIDE 18: TASK 10 — COMPARISON & FINAL OBSERVATION (Page 16)
    # =========================================================================
    sl = next_slide("Task 10: Comparison & Final Observation Table", "TASK 10 • COMPARISON")
    t10_rows = [
        ["Agent / System Built", "Knowledge Used", "Memory?", "Handles New Cases?", "Key Limitation"],
        ["Simple Reflex (Task 04)", "Current percept rule", [("None", 14.5, True, HL_RED)], [("No (Fixed table)", 14.5, True, HL_RED)], "Loops forever after cleaning"],
        ["Model-Based (Task 05)", "Rules + tracked world", [("Yes (Internal)", 14.5, True, HL_GREEN)], "Limited to 2 squares", "Needs known model updates"],
        ["Expert System (Task 06)", "6+ domain IF–THEN rules", "Session facts dict", "Only covered faults", "Cannot learn new PC faults"],
        ["ELIZA Chatbot (Task 07)", "Keyword dictionary", [("None (unless added)", 14.5, True, HL_AMBER)], [("Fails on rephrasing", 14.5, True, HL_RED)], "No true understanding"],
    ]
    add_styled_table(sl, t10_rows, 0.55, 1.38, 12.23, 3.60, col_widths_in=[2.35, 2.35, 2.00, 2.35, 3.18], font_size=14.5, center_cols={2})

    add_card(sl, 0.55, 5.16, 12.23, 1.62, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.35)
    add_text_box(sl, 0.75, 5.24, 11.83, 0.38, [("Final Observation Question (Required for Record):", 19.0, True, NAVY, 0)], margin_in=0.0)
    add_text_box(sl, 0.75, 5.66, 11.83, 1.02, [{
        "space_after": 0,
        "runs": [
            ("Question: ", 17.5, True, HL_GREEN),
            ("According to ", 17.5, False, CHARCOAL),
            ("Module 1 definitions", 17.5, True, HL_TEAL),
            (' (Rational Agent, Reasoning, Learning), which system would you call ', 17.5, False, CHARCOAL),
            ('"intelligent" — and why?', 17.5, True, HL_RED),
            ("  (Hint: Compare ", 17.5, False, MUTED),
            ("Rational Model-Based Agent + Rule Inference", 17.5, True, HL_BLUE),
            (" vs blind pattern matching!)", 17.5, False, MUTED),
        ],
    }], margin_in=0.0)
    add_notes(sl, "Encourage thoughtful writing in the final observation: students should justify rationality (acting well on percepts & memory) while noting none of these four systems yet possess genuine Machine Learning.")

    # =========================================================================
    # SLIDE 19: CLOSING SLIDE (Interactive Thank You)
    # =========================================================================
    s_end = next_slide("Thank You", "PRACTICAL 1 COMPLETE")
    add_card(s_end, 1.45, 1.78, 10.43, 2.95, fill=NAVY, border=TEAL, border_pt=1.8, radius=0.06)
    add_text_box(
        s_end, 1.70, 2.00, 9.93, 2.50,
        [
            {"align": PP_ALIGN.CENTER, "space_after": 8, "runs": [("PRACTICAL 1 COMPLETE  •  SECE4221", 15.5, True, HL_DARK_TEAL)]},
            {"align": PP_ALIGN.CENTER, "space_after": 10, "runs": [("Thank You!", 40.0, True, WHITE)]},
            {"align": PP_ALIGN.CENTER, "space_after": 8, "runs": [("Save all 10 tasks in SECE4221_PRACTICAL_ARTIFICIAL_INTELLIGENCE_<RollNo>.py", 17.0, True, HL_DARK_AMBER)]},
            {"align": PP_ALIGN.CENTER, "space_after": 0, "runs": [("Presented by: Mr. Rajkumar Sharma", 15.5, True, RGBColor(203, 213, 225))]},
        ],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )

    btn1 = add_card(s_end, 3.05, 5.49, 3.35, 0.64, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35, radius=0.25)
    btf1 = btn1.text_frame; btf1.vertical_anchor = MSO_ANCHOR.MIDDLE
    bp1 = btf1.paragraphs[0]; bp1.alignment = PP_ALIGN.CENTER
    set_run(bp1.add_run(), "↺   Lab Roadmap (Slide 2)", 16.5, bold=True, color=NAVY)
    btn1.click_action.target_slide = toc_slide

    btn2 = add_card(s_end, 6.90, 5.49, 3.35, 0.64, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.35, radius=0.25)
    btf2 = btn2.text_frame; btf2.vertical_anchor = MSO_ANCHOR.MIDDLE
    bp2 = btf2.paragraphs[0]; bp2.alignment = PP_ALIGN.CENTER
    set_run(bp2.add_run(), "↑   Back to Cover (Slide 1)", 16.5, bold=True, color=NAVY)
    btn2.click_action.target_slide = s0
    add_notes(s_end, "Remind students of the single-file Python naming rule and check that Tasks 01–03 tables plus Tasks 04–10 screenshots are ready for lab evaluation.")

    # =========================================================================
    # POPULATE INTERACTIVE TABLE OF CONTENTS (Slide 2)
    # =========================================================================
    toc_cards = [
        ("Part A", "Foundations & Lab Workflow (Slides 3–7)", "General instructions, filename rule, PEAS diagram, 6 environment properties, reflex starter code & workflow", "PartA", NAVY, LIGHT_BLUE_BG),
        ("Analysis", "Analysis Tasks 01–03 (Slides 8–10)", "Explore 5 daily AI apps, build 4 PEAS Python dicts, classify & justify 5 task environments", "Analysis", TEAL, LIGHT_TEAL_BG),
        ("Coding", "Python Agents: Tasks 04–05 (Slides 11–13)", "Simple reflex 4-config 6-step scorer vs Model-based reflex agent returning NoOp cleanly", "Coding", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("RuleSystems", "Rules & Game AI: Tasks 06–08 (Slides 14–16)", "6-rule PC troubleshooter + explanation, ELIZA college chatbot & failures, Magic Square Tic-Tac-Toe", "RuleSystems", GREEN_NODE, LIGHT_GREEN_BG),
        ("WrapUp", "Evaluation & Comparison: Tasks 09–10 (Slides 17–19)", "Live classroom Mini Turing Test activity, 4-system comparison matrix & intelligence observation", "WrapUp", AMBER_NODE, LIGHT_AMBER_BG),
    ]
    for ci, (code, heading, desc, sec_key, col, bg) in enumerate(toc_cards):
        col_i = ci % 2
        row_i = ci // 2
        if ci == 4:
            cx, cy, cw, ch = 0.55, 5.02, 12.23, 1.72
        else:
            cx = 0.55 + col_i * 6.22
            cy = 1.38 + row_i * 1.82
            cw, ch = 6.00, 1.66
        card = add_card(toc_slide, cx, cy, cw, ch, fill=bg, border=col, border_pt=1.35)
        card.click_action.target_slide = section_starts[sec_key][1]
        add_text_box(toc_slide, cx + 0.18, cy + 0.12, cw - 0.36, 0.42, [(heading, 18.5, True, col if col != AMBER_NODE else NAVY, 0)], margin_in=0.0)
        add_text_box(toc_slide, cx + 0.18, cy + 0.58, cw - 0.36, ch - 0.68, [(desc, 15.5, False, CHARCOAL, 0)], margin_in=0.0)

    add_notes(toc_slide, "Each module card on Slide 2 is an interactive jump link to that section of Practical 1. Remind students that Tasks 01–03 go into tables first, followed by Tasks 04–10 in code and record.")

    prs.save(out_pptx)
    print(f"Saved Practical 1 PPTX ({TOTAL_SLIDES} slides) -> {out_pptx}")


if __name__ == "__main__":
    build_presentation()
