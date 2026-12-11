#!/usr/bin/env python3
"""
Generates an interactive, colorful 16:9 PowerPoint presentation (.pptx)
for 303105356 - High Performance Computing Laboratory, complete with:
  - Vibrant multi-stop gradient banners & color-coded cards
  - 60 pt translucent diagonal watermark on every slide
  - Interactive slide-to-slide navigation buttons & top section tabs
  - Cleanly formatted syllabus, 30 practical tasks, 30 viva Q&As, and Top 15 topics
"""

import html as html_lib
import os
import re
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_THEME_COLOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from scripts.build_viva_kit import (
    PRACTICAL_QUESTIONS,
    PRACTICALS,
    TOP_15_VIVA,
    VIVA_QUESTIONS,
)


SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

# Palette
NAVY_DARK = RGBColor(15, 23, 42)
SLATE_CARD = RGBColor(255, 255, 255)
SLATE_TEXT = RGBColor(30, 41, 59)
MUTED_TEXT = RGBColor(71, 85, 105)
LIGHT_BG = RGBColor(244, 247, 252)
WHITE = RGBColor(255, 255, 255)
CODE_BLUE = RGBColor(3, 105, 161)

INDIGO = RGBColor(79, 70, 229)
VIOLET = RGBColor(124, 58, 237)
PINK = RGBColor(219, 39, 119)
CYAN = RGBColor(8, 145, 178)
EMERALD = RGBColor(5, 150, 105)
AMBER = RGBColor(217, 119, 6)
ROSE = RGBColor(225, 29, 72)


def _rgb_hex(rgb: RGBColor) -> str:
    return f"{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}"


def _set_shape_alpha_text(run, rgb: RGBColor, alpha_pct: int = 14):
    """Sets sRGB color with explicit alpha (0-100%) on a text run via OOXML."""
    run.font.color.rgb = rgb
    rPr = run._r.get_or_add_rPr()
    solidFill = rPr.find(qn("a:solidFill"))
    if solidFill is not None:
        srgb = solidFill.find(qn("a:srgbClr"))
        if srgb is not None:
            for existing in srgb.findall(qn("a:alpha")):
                srgb.remove(existing)
            alpha_el = parse_xml(f'<a:alpha {nsdecls("a")} val="{alpha_pct * 1000}"/>')
            srgb.append(alpha_el)


def _apply_gradient(fill_obj, hex_stops: list[str], angle_deg: int = 135):
    """Applies a smooth multi-stop linear gradient in valid OOXML schema position."""
    fill_obj.solid()  # ensure solidFill exists in the valid schema slot
    parent = fill_obj._fill._xPr if hasattr(fill_obj._fill, "_xPr") else fill_obj._xPr

    insert_idx = len(parent)
    solid_el = parent.find(qn("a:solidFill"))
    if solid_el is not None:
        insert_idx = list(parent).index(solid_el)
        parent.remove(solid_el)
    for tag in ("a:gradFill", "a:noFill"):
        el = parent.find(qn(tag))
        if el is not None:
            insert_idx = min(insert_idx, list(parent).index(el))
            parent.remove(el)

    stops_xml = []
    n = len(hex_stops)
    for idx, hx in enumerate(hex_stops):
        pos = int((idx / max(1, n - 1)) * 100000)
        stops_xml.append(
            f'<a:gs pos="{pos}"><a:srgbClr val="{hx.lstrip("#").upper()}"/></a:gs>'
        )
    ang_val = int(angle_deg * 60000)
    grad_xml = (
        f'<a:gradFill {nsdecls("a")} flip="none" rotWithShape="1">'
        f'<a:gsLst>{"".join(stops_xml)}</a:gsLst>'
        f'<a:lin ang="{ang_val}" scaled="1"/>'
        f'</a:gradFill>'
    )
    parent.insert(insert_idx, parse_xml(grad_xml))


def _set_fill_alpha(shape, alpha_pct: int):
    """Applies alpha transparency (0-100%) to a shape's solid fill."""
    spPr = shape._element.spPr
    solid = spPr.find(qn("a:solidFill"))
    if solid is not None:
        srgb = solid.find(qn("a:srgbClr"))
        if srgb is not None:
            for existing in srgb.findall(qn("a:alpha")):
                srgb.remove(existing)
            srgb.append(parse_xml(f'<a:alpha {nsdecls("a")} val="{alpha_pct * 1000}"/>'))


def _set_shape_border(shape, rgb: RGBColor | None, width_pt: float = 1.0):
    if rgb is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = rgb
        shape.line.width = Pt(width_pt)


def _add_rounded_card(
    slide,
    left,
    top,
    width,
    height,
    fill_rgb: RGBColor = WHITE,
    border_rgb: RGBColor | None = RGBColor(226, 232, 240),
    border_pt: float = 1.0,
    radius: float = 0.06,
    fill_alpha_pct: int | None = None,
):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    if shape.adjustments:
        shape.adjustments[0] = radius
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    if fill_alpha_pct is not None:
        _set_fill_alpha(shape, fill_alpha_pct)
    _set_shape_border(shape, border_rgb, border_pt)
    shape.shadow.inherit = False
    return shape


def _parse_html_to_paragraph(
    para,
    raw_html: str,
    font_size: float = 10.5,
    base_color: RGBColor = SLATE_TEXT,
    code_color: RGBColor = CODE_BLUE,
    base_bold: bool = False,
):
    """Converts basic HTML markup (<code>, <strong>, <br>, <ul><li>) into styled pptx runs."""
    text = raw_html.replace("<ul>", " ").replace("</ul>", "")
    text = re.sub(r"<li>\s*", "\n• ", text)
    text = text.replace("</li>", "")
    text = re.sub(r"<br\s*/?>", "\n", text)

    tokens = re.split(r"(<code>.*?</code>|<strong>.*?</strong>)", text, flags=re.DOTALL)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("<code>") and tok.endswith("</code>"):
            inner = html_lib.unescape(tok[6:-7])
            run = para.add_run()
            run.text = inner
            run.font.name = "Consolas"
            run.font.size = Pt(max(8.5, font_size - 0.5))
            run.font.bold = True
            run.font.color.rgb = code_color
        elif tok.startswith("<strong>") and tok.endswith("</strong>"):
            inner = html_lib.unescape(tok[8:-9])
            run = para.add_run()
            run.text = inner
            run.font.name = "Segoe UI"
            run.font.size = Pt(font_size)
            run.font.bold = True
            run.font.color.rgb = base_color
        else:
            inner = html_lib.unescape(re.sub(r"<[^>]+>", "", tok))
            if not inner:
                continue
            run = para.add_run()
            run.text = inner
            run.font.name = "Segoe UI"
            run.font.size = Pt(font_size)
            run.font.bold = base_bold
            run.font.color.rgb = base_color


def _add_60pt_diagonal_watermark(slide):
    """Adds a centered 60 pt translucent two-tone diagonal watermark behind slide content."""
    wm = slide.shapes.add_textbox(
        Inches(1.65), Inches(1.75), Inches(10.0), Inches(4.0)
    )
    wm.rotation = 315.0  # -45 degrees (bottom-left to top-right)
    tf = wm.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE

    p1 = tf.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    r1 = p1.add_run()
    r1.text = "School of Engineering,"
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(60)
    r1.font.bold = True
    _set_shape_alpha_text(r1, INDIGO, alpha_pct=12)

    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    r2 = p2.add_run()
    r2.text = "P.P. Savani University"
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(60)
    r2.font.bold = True
    _set_shape_alpha_text(r2, CYAN, alpha_pct=12)


def _add_slide_chrome(
    slide,
    slide_idx: int,
    total_slides: int,
    title_text: str,
    subtitle_text: str,
    grad_colors: list[str],
    nav_targets: dict,
    active_tab_key: str,
    all_slides: list,
):
    """Applies background, colorful header bar, clickable section tabs, prev/next/home buttons, and footer."""
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = LIGHT_BG

    # Top Gradient Header Banner
    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, Inches(1.02))
    _apply_gradient(hdr.fill, grad_colors, angle_deg=0)
    _set_shape_border(hdr, None)

    # Title & Subtitle inside Header
    tb = slide.shapes.add_textbox(Inches(0.45), Inches(0.10), Inches(8.6), Inches(0.82))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = title_text
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(20)
    r1.font.bold = True
    r1.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    r2 = p2.add_run()
    r2.text = subtitle_text
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = RGBColor(224, 231, 255)

    # Right-side Interactive Nav Buttons: Home, Prev, Next
    btn_specs = [
        ("🏠 Menu", all_slides[0], Inches(9.55), Inches(1.12)),
        ("◀ Prev", all_slides[max(0, slide_idx - 1)], Inches(10.80), Inches(1.05)),
        ("Next ▶", all_slides[min(total_slides - 1, slide_idx + 1)], Inches(11.95), Inches(1.05)),
    ]
    for label, target, bx, bw in btn_specs:
        btn = _add_rounded_card(
            slide, bx, Inches(0.28), bw, Inches(0.42),
            fill_rgb=RGBColor(15, 23, 42), border_rgb=RGBColor(255, 255, 255), border_pt=0.75, radius=0.35
        )
        btn.click_action.target_slide = target
        btf = btn.text_frame
        btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = 0
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        br = bp.add_run()
        br.text = label
        br.font.name = "Segoe UI"
        br.font.size = Pt(10)
        br.font.bold = True
        br.font.color.rgb = WHITE

    # Interactive Top Section Tab Strip (y = 1.10")
    tabs = [
        ("syl", "Syllabus"),
        ("pb", "Basic Pract"),
        ("pm", "Mod Pract"),
        ("pt", "Tough Pract"),
        ("vb", "Basic Viva"),
        ("vm", "Mod Viva"),
        ("vt", "Tough Viva"),
        ("t15", "Top 15"),
    ]
    tab_w = Inches(1.48)
    gap = Inches(0.08)
    start_x = Inches(0.45)
    for idx, (key, label) in enumerate(tabs):
        tx = start_x + idx * (tab_w + gap)
        is_active = key == active_tab_key
        t_fill = INDIGO if is_active else WHITE
        t_border = INDIGO if is_active else RGBColor(203, 213, 225)
        t_fg = WHITE if is_active else SLATE_TEXT
        tab = _add_rounded_card(
            slide, tx, Inches(1.10), tab_w, Inches(0.32),
            fill_rgb=t_fill, border_rgb=t_border, border_pt=1.0, radius=0.45
        )
        tab.click_action.target_slide = nav_targets[key]
        ttf = tab.text_frame
        ttf.margin_left = ttf.margin_right = ttf.margin_top = ttf.margin_bottom = 0
        ttf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tp = ttf.paragraphs[0]
        tp.alignment = PP_ALIGN.CENTER
        tr = tp.add_run()
        tr.text = label
        tr.font.name = "Segoe UI"
        tr.font.size = Pt(9.5)
        tr.font.bold = True
        tr.font.color.rgb = t_fg

    # Footer Bar
    ft = slide.shapes.add_textbox(Inches(0.45), Inches(7.14), Inches(9.0), Inches(0.28))
    fp = ft.text_frame.paragraphs[0]
    fr = fp.add_run()
    fr.text = "School of Engineering, P.P. Savani University  |  303105356 – High Performance Computing Laboratory"
    fr.font.name = "Segoe UI"
    fr.font.size = Pt(9)
    fr.font.bold = True
    fr.font.color.rgb = INDIGO

    pg = slide.shapes.add_textbox(Inches(11.3), Inches(7.14), Inches(1.58), Inches(0.28))
    pp = pg.text_frame.paragraphs[0]
    pp.alignment = PP_ALIGN.RIGHT
    pr = pp.add_run()
    pr.text = f"Slide {slide_idx + 1} of {total_slides}"
    pr.font.name = "Segoe UI"
    pr.font.size = Pt(9.5)
    pr.font.bold = True
    pr.font.color.rgb = PINK


def build_hero_slide(slide, nav_targets: dict, total_slides: int):
    """Slide 1: Colorful Hero Cover + 8 Interactive Navigation Buttons."""
    bg = slide.background
    _apply_gradient(bg.fill, ["#1E1B4B", "#4338CA", "#7C3AED", "#DB2777"], angle_deg=135)
    _add_60pt_diagonal_watermark(slide)

    # University Pill
    pill = _add_rounded_card(
        slide, Inches(0.75), Inches(0.55), Inches(4.5), Inches(0.42),
        fill_rgb=RGBColor(49, 46, 129), border_rgb=RGBColor(165, 180, 252), border_pt=1.0, radius=0.45
    )
    ptf = pill.text_frame
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pr = pp.add_run()
    pr.text = "SCHOOL OF ENGINEERING  •  P.P. SAVANI UNIVERSITY"
    pr.font.name = "Segoe UI"
    pr.font.size = Pt(10.5)
    pr.font.bold = True
    pr.font.color.rgb = RGBColor(224, 231, 255)

    # Hero Title
    tb = slide.shapes.add_textbox(Inches(0.75), Inches(1.18), Inches(11.8), Inches(1.45))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    r1 = p1.add_run()
    r1.text = "303105356 – High Performance Computing Laboratory"
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(34)
    r1.font.bold = True
    r1.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(6)
    r2 = p2.add_run()
    r2.text = "Interactive & Colorful Practical + Viva Examination Kit  |  1-Credit, 2-Hour Lab"
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(15)
    r2.font.color.rgb = RGBColor(224, 231, 255)

    # 4 Colorful Stat Cards
    stats = [
        ("10", "Lab Manual Practicals", "#0284C7"),
        ("30", "Practical Coding Tasks", "#059669"),
        ("30", "Viva Q&As with Answers", "#D97706"),
        ("15", "Priority Viva Topics", "#E11D48"),
    ]
    sw = Inches(2.78)
    sgap = Inches(0.24)
    for idx, (num, lbl, hx) in enumerate(stats):
        sx = Inches(0.75) + idx * (sw + sgap)
        sc = _add_rounded_card(
            slide, sx, Inches(2.75), sw, Inches(1.15),
            fill_rgb=RGBColor(30, 27, 75), border_rgb=RGBColor(199, 210, 254), border_pt=1.0, radius=0.12
        )
        # Top accent stripe inside card
        stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, sx + Inches(0.15), Inches(2.85), sw - Inches(0.30), Inches(0.08))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = RGBColor.from_string(hx.lstrip("#"))
        _set_shape_border(stripe, None)

        stf = sc.text_frame
        stf.margin_top = Inches(0.22)
        sp1 = stf.paragraphs[0]
        sp1.alignment = PP_ALIGN.CENTER
        sr1 = sp1.add_run()
        sr1.text = num
        sr1.font.name = "Segoe UI"
        sr1.font.size = Pt(28)
        sr1.font.bold = True
        sr1.font.color.rgb = WHITE

        sp2 = stf.add_paragraph()
        sp2.alignment = PP_ALIGN.CENTER
        sr2 = sp2.add_run()
        sr2.text = lbl
        sr2.font.name = "Segoe UI"
        sr2.font.size = Pt(11)
        sr2.font.color.rgb = RGBColor(203, 213, 225)

    # Interactive Quick-Jump Hub Banner
    hub_lbl = slide.shapes.add_textbox(Inches(0.75), Inches(4.15), Inches(11.8), Inches(0.38))
    hp = hub_lbl.text_frame.paragraphs[0]
    hr = hp.add_run()
    hr.text = "🔗 INTERACTIVE NAVIGATION HUB — Click any module button below in Slideshow Mode:"
    hr.font.name = "Segoe UI"
    hr.font.size = Pt(12.5)
    hr.font.bold = True
    hr.font.color.rgb = RGBColor(253, 224, 71)

    nav_buttons = [
        ("1. Lab Syllabus (1–10)", "syl", ["#0284C7", "#06B6D4"]),
        ("2. Basic Practicals (10)", "pb", ["#059669", "#10B981"]),
        ("3. Moderate Practicals (10)", "pm", ["#D97706", "#F59E0B"]),
        ("4. Tough Practicals (10)", "pt", ["#E11D48", "#9333EA"]),
        ("5. Basic Viva Q&A (10)", "vb", ["#0D9488", "#10B981"]),
        ("6. Moderate Viva Q&A (10)", "vm", ["#EA580C", "#F59E0B"]),
        ("7. Tough Viva Q&A (10)", "vt", ["#DB2777", "#7C3AED"]),
        ("8. Top 15 Viva Topics", "t15", ["#4F46E5", "#EC4899"]),
    ]
    bw = Inches(2.78)
    bh = Inches(0.82)
    for idx, (label, key, grad) in enumerate(nav_buttons):
        col = idx % 4
        row = idx // 4
        bx = Inches(0.75) + col * (bw + Inches(0.24))
        by = Inches(4.62) + row * (bh + Inches(0.22))
        btn = _add_rounded_card(slide, bx, by, bw, bh, fill_rgb=INDIGO, border_rgb=WHITE, border_pt=1.2, radius=0.18)
        _apply_gradient(btn.fill, grad, angle_deg=135)
        btn.click_action.target_slide = nav_targets[key]
        btf = btn.text_frame
        btf.word_wrap = True
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        br = bp.add_run()
        br.text = label
        br.font.name = "Segoe UI"
        br.font.size = Pt(12.5)
        br.font.bold = True
        br.font.color.rgb = WHITE

    # Slide 1 Footer
    ft = slide.shapes.add_textbox(Inches(0.75), Inches(6.95), Inches(11.8), Inches(0.35))
    fp = ft.text_frame.paragraphs[0]
    fp.alignment = PP_ALIGN.CENTER
    fr = fp.add_run()
    fr.text = f"60 pt Diagonal Watermark Included  •  {total_slides} Interactive Slides  •  Press F5 to Launch Slideshow"
    fr.font.name = "Segoe UI"
    fr.font.size = Pt(10)
    fr.font.color.rgb = RGBColor(203, 213, 225)


def build_syllabus_slide(slide, items: list, show_theory_note: bool = False):
    """Renders 5 Practical syllabus cards in a clean 3+2 widescreen layout."""
    _add_60pt_diagonal_watermark(slide)
    positions = [
        (Inches(0.45), Inches(1.58), Inches(4.02), Inches(2.50)),
        (Inches(4.65), Inches(1.58), Inches(4.02), Inches(2.50)),
        (Inches(8.85), Inches(1.58), Inches(4.02), Inches(2.50)),
        (Inches(0.45), Inches(4.26), Inches(6.12), Inches(2.22 if show_theory_note else 2.65)),
        (Inches(6.75), Inches(4.26), Inches(6.12), Inches(2.22 if show_theory_note else 2.65)),
    ]
    for idx, p in enumerate(items):
        lx, ty, w, h = positions[idx]
        accent = RGBColor.from_string(p["color"].lstrip("#"))
        card = _add_rounded_card(slide, lx, ty, w, h, fill_rgb=WHITE, border_rgb=RGBColor(226, 232, 240), border_pt=1.0, fill_alpha_pct=84)

        # Top color bar
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, lx, ty, w, Inches(0.08))
        bar.fill.solid()
        bar.fill.fore_color.rgb = accent
        _set_shape_border(bar, None)

        # Badge
        badge = _add_rounded_card(slide, lx + Inches(0.16), ty + Inches(0.18), Inches(1.25), Inches(0.28), fill_rgb=accent, border_rgb=None, radius=0.45)
        btf = badge.text_frame
        btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = 0
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        br = bp.add_run()
        br.text = f"Practical {p['num']:02d}"
        br.font.name = "Segoe UI"
        br.font.size = Pt(9.5)
        br.font.bold = True
        br.font.color.rgb = WHITE

        # Tag
        tag_tb = slide.shapes.add_textbox(lx + Inches(1.55), ty + Inches(0.18), w - Inches(1.75), Inches(0.28))
        tp = tag_tb.text_frame.paragraphs[0]
        tp.alignment = PP_ALIGN.RIGHT
        tr = tp.add_run()
        tr.text = p["tag"]
        tr.font.name = "Segoe UI"
        tr.font.size = Pt(9.5)
        tr.font.bold = True
        tr.font.color.rgb = accent

        # Card content
        tb = slide.shapes.add_textbox(lx + Inches(0.16), ty + Inches(0.50), w - Inches(0.32), h - Inches(0.58))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        title_p = tf.paragraphs[0]
        title_p.space_after = Pt(4)
        tr_t = title_p.add_run()
        tr_t.text = p["title"]
        tr_t.font.name = "Segoe UI"
        tr_t.font.size = Pt(12)
        tr_t.font.bold = True
        tr_t.font.color.rgb = NAVY_DARK

        for bullet in p["topics"]:
            bp_item = tf.add_paragraph()
            bp_item.space_after = Pt(1.5)
            _parse_html_to_paragraph(bp_item, "• " + bullet, font_size=9.8, base_color=MUTED_TEXT)

    if show_theory_note:
        note = _add_rounded_card(
            slide, Inches(0.45), Inches(6.58), Inches(12.42), Inches(0.46),
            fill_rgb=RGBColor(236, 254, 255), border_rgb=CYAN, border_pt=1.2, radius=0.25
        )
        ntf = note.text_frame
        ntf.vertical_anchor = MSO_ANCHOR.MIDDLE
        np = ntf.paragraphs[0]
        _parse_html_to_paragraph(
            np,
            "<strong>Broader HPC Theory Alignment:</strong> MPI, synchronization, Pthreads, OpenMP, GPGPU/CUDA, speedup, efficiency, scalability, and Amdahl's Law.",
            font_size=10,
            base_color=NAVY_DARK,
        )

def build_practical_questions_slide(slide, items: list, prefix: str, accent: RGBColor):
    """Renders 10 Practical Questions in a spacious 2-column x 5-row colorful card grid."""
    _add_60pt_diagonal_watermark(slide)
    col_w = Inches(6.10)
    row_h = Inches(0.98)
    for idx, (topic, q_html) in enumerate(items):
        col = idx % 2
        row = idx // 2
        lx = Inches(0.45) + col * (col_w + Inches(0.22))
        ty = Inches(1.58) + row * (row_h + Inches(0.11))

        _add_rounded_card(slide, lx, ty, col_w, row_h, fill_rgb=WHITE, border_rgb=RGBColor(226, 232, 240), border_pt=1.0, fill_alpha_pct=84)

        # Left accent strip
        strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, lx, ty + Inches(0.06), Inches(0.08), row_h - Inches(0.12))
        strip.fill.solid()
        strip.fill.fore_color.rgb = accent
        _set_shape_border(strip, None)

        # Badge
        badge = _add_rounded_card(slide, lx + Inches(0.18), ty + Inches(0.12), Inches(0.75), Inches(0.26), fill_rgb=accent, border_rgb=None, radius=0.35)
        btf = badge.text_frame
        btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = 0
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        br = bp.add_run()
        br.text = f"{prefix}{idx + 1:02d}"
        br.font.name = "Segoe UI"
        br.font.size = Pt(9)
        br.font.bold = True
        br.font.color.rgb = WHITE

        # Topic
        ttb = slide.shapes.add_textbox(lx + Inches(1.02), ty + Inches(0.11), col_w - Inches(1.15), Inches(0.26))
        tp = ttb.text_frame.paragraphs[0]
        tr = tp.add_run()
        tr.text = topic
        tr.font.name = "Segoe UI"
        tr.font.size = Pt(10)
        tr.font.bold = True
        tr.font.color.rgb = accent

        # Question body
        qtb = slide.shapes.add_textbox(lx + Inches(0.18), ty + Inches(0.40), col_w - Inches(0.32), row_h - Inches(0.44))
        qtf = qtb.text_frame
        qtf.word_wrap = True
        qtf.margin_left = qtf.margin_right = qtf.margin_top = qtf.margin_bottom = 0
        qp = qtf.paragraphs[0]
        _parse_html_to_paragraph(qp, q_html, font_size=10, base_color=SLATE_TEXT)

def build_viva_slide(slide, items: list, start_num: int, prefix: str, accent: RGBColor):
    """Renders 5 Viva Q&A cards stacked cleanly with Question + Expected Answer box."""
    _add_60pt_diagonal_watermark(slide)
    card_w = Inches(12.42)
    card_h = Inches(1.00)
    for idx, (q_html, a_html) in enumerate(items):
        q_num = start_num + idx
        ty = Inches(1.56) + idx * (card_h + Inches(0.10))
        _add_rounded_card(slide, Inches(0.45), ty, card_w, card_h, fill_rgb=WHITE, border_rgb=RGBColor(226, 232, 240), border_pt=1.0, fill_alpha_pct=84)

        strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.45), ty + Inches(0.06), Inches(0.08), card_h - Inches(0.12))
        strip.fill.solid()
        strip.fill.fore_color.rgb = accent
        _set_shape_border(strip, None)

        # Badge
        badge = _add_rounded_card(slide, Inches(0.62), ty + Inches(0.10), Inches(0.75), Inches(0.26), fill_rgb=accent, border_rgb=None, radius=0.35)
        btf = badge.text_frame
        btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = 0
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        br = bp.add_run()
        br.text = f"{prefix}{q_num:02d}"
        br.font.name = "Segoe UI"
        br.font.size = Pt(9)
        br.font.bold = True
        br.font.color.rgb = WHITE

        # Question
        qtb = slide.shapes.add_textbox(Inches(1.46), ty + Inches(0.08), Inches(11.25), Inches(0.30))
        qtf = qtb.text_frame
        qtf.word_wrap = True
        qtf.margin_left = qtf.margin_right = qtf.margin_top = qtf.margin_bottom = 0
        qp = qtf.paragraphs[0]
        _parse_html_to_paragraph(qp, q_html, font_size=11, base_color=NAVY_DARK, base_bold=True)

        # Answer box
        ans_box = _add_rounded_card(
            slide, Inches(1.46), ty + Inches(0.39), Inches(11.25), card_h - Inches(0.46),
            fill_rgb=RGBColor(248, 250, 252), border_rgb=RGBColor(226, 232, 240), border_pt=0.75, radius=0.10
        )
        atf = ans_box.text_frame
        atf.word_wrap = True
        atf.margin_left = Inches(0.10)
        atf.margin_right = Inches(0.10)
        atf.margin_top = Inches(0.04)
        atf.margin_bottom = Inches(0.04)
        atf.vertical_anchor = MSO_ANCHOR.MIDDLE
        ap = atf.paragraphs[0]
        # Flatten bullet lists cleanly into inline separators for spacious slide readability
        flat_a = re.sub(r"<ul>\s*", "", a_html)
        flat_a = flat_a.replace("</ul>", "")
        flat_a = re.sub(r"<li>\s*", " • ", flat_a)
        flat_a = flat_a.replace("</li>", "")
        flat_a = re.sub(r"<br\s*/?>", "  |  ", flat_a)
        _parse_html_to_paragraph(ap, f"<strong>Answer:</strong> {flat_a}", font_size=9.8, base_color=SLATE_TEXT)

def build_top15_slide(slide):
    """Final Slide: 3x5 Colorful Priority Viva Topics Grid."""
    _add_60pt_diagonal_watermark(slide)
    colors = [INDIGO, PINK, CYAN, EMERALD, AMBER]
    cw = Inches(3.98)
    ch = Inches(0.92)
    for idx, topic in enumerate(TOP_15_VIVA):
        col = idx % 3
        row = idx // 3
        lx = Inches(0.45) + col * (cw + Inches(0.24))
        ty = Inches(1.62) + row * (ch + Inches(0.14))
        accent = colors[idx % len(colors)]

        _add_rounded_card(slide, lx, ty, cw, ch, fill_rgb=WHITE, border_rgb=RGBColor(226, 232, 240), border_pt=1.0, fill_alpha_pct=84)
        strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, lx, ty + Inches(0.08), Inches(0.09), ch - Inches(0.16))
        strip.fill.solid()
        strip.fill.fore_color.rgb = accent
        _set_shape_border(strip, None)

        badge = _add_rounded_card(slide, lx + Inches(0.22), ty + Inches(0.26), Inches(0.62), Inches(0.40), fill_rgb=accent, border_rgb=None, radius=0.35)
        btf = badge.text_frame
        btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = 0
        btf.vertical_anchor = MSO_ANCHOR.MIDDLE
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        br = bp.add_run()
        br.text = f"T{idx + 1:02d}"
        br.font.name = "Segoe UI"
        br.font.size = Pt(11.5)
        br.font.bold = True
        br.font.color.rgb = WHITE

        ttb = slide.shapes.add_textbox(lx + Inches(0.96), ty + Inches(0.14), cw - Inches(1.10), ch - Inches(0.28))
        ttf = ttb.text_frame
        ttf.word_wrap = True
        ttf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tp = ttf.paragraphs[0]
        tr = tp.add_run()
        tr.text = topic
        tr.font.name = "Segoe UI"
        tr.font.size = Pt(13)
        tr.font.bold = True
        tr.font.color.rgb = NAVY_DARK


def build_pptx(output_path: str):
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    blank_layout = prs.slide_layouts[6]

    # Pre-create all 13 slides so cross-slide click_action targets can be bound cleanly
    # 0: Hero Menu
    # 1: Syllabus 1-5
    # 2: Syllabus 6-10
    # 3: Basic Practicals (1-10)
    # 4: Moderate Practicals (1-10)
    # 5: Tough Practicals (1-10)
    # 6: Basic Viva (1-5)
    # 7: Basic Viva (6-10)
    # 8: Moderate Viva (1-5)
    # 9: Moderate Viva (6-10)
    # 10: Tough Viva (1-5)
    # 11: Tough Viva (6-10)
    # 12: Top 15 Viva Topics
    total_slides = 13
    slides = [prs.slides.add_slide(blank_layout) for _ in range(total_slides)]

    nav_targets = {
        "syl": slides[1],
        "pb": slides[3],
        "pm": slides[4],
        "pt": slides[5],
        "vb": slides[6],
        "vm": slides[8],
        "vt": slides[10],
        "t15": slides[12],
    }

    build_hero_slide(slides[0], nav_targets, total_slides)

    configs = [
        (1, "Lab Manual Syllabus (Practicals 01–05)", "303105356 – High Performance Computing Laboratory", ["#0F172A", "#1E3A8A", "#0284C7"], "syl"),
        (2, "Lab Manual Syllabus (Practicals 06–10)", "GPU / CUDA, NVIDIA Profiler, OpenMP & Pthreads", ["#0F172A", "#1E3A8A", "#0891B2"], "syl"),
        (3, "A. 10 Basic Practical Questions", "Foundational Google Colab, Linux, C/C++, MPI, Gprof, CUDA & OpenMP", ["#065F46", "#059669", "#0D9488"], "pb"),
        (4, "A. 10 Moderate Practical Questions", "Multi-Process MPI, Pthreads, CUDA Grids & Speedup Analysis", ["#92400E", "#D97706", "#EA580C"], "pm"),
        (5, "A. 10 Tough Practical Questions", "Matrix Multiplication, Non-Blocking MPI, Hybrid MPI+OpenMP & Profiling", ["#9F1239", "#E11D48", "#9333EA"], "pt"),
        (6, "B. Basic Viva Questions & Answers (01–05)", "Core Definitions: HPC, Parallel Computing, Colab, MPI & CUDA", ["#065F46", "#059669", "#0D9488"], "vb"),
        (7, "B. Basic Viva Questions & Answers (06–10)", "Core Definitions: Threads, OpenMP, Pthreads, GPU & Speedup", ["#065F46", "#059669", "#0D9488"], "vb"),
        (8, "B. Moderate Viva Questions & Answers (01–05)", "Comparisons & APIs: Process vs Thread, MPI vs OpenMP, CUDA Kernel, CPU vs GPU", ["#92400E", "#D97706", "#EA580C"], "vm"),
        (9, "B. Moderate Viva Questions & Answers (06–10)", "MPI Send/Recv, Divide & Conquer, Parallel Quick Sort, Gprof & Blocks", ["#92400E", "#D97706", "#EA580C"], "vm"),
        (10, "B. Tough Viva Questions & Answers (01–05)", "Shared vs Distributed Memory, Thread Overhead, Amdahl's Law & Race Conditions", ["#9F1239", "#E11D48", "#9333EA"], "vt"),
        (11, "B. Tough Viva Questions & Answers (06–10)", "Synchronization, Blocking vs Non-Blocking MPI, CUDA Grids & Transfer Bottlenecks", ["#9F1239", "#E11D48", "#9333EA"], "vt"),
        (12, "⭐ Top 15 Most Important Topics for External Viva", "High-Yield Last-Minute External Examiner Revision Checklist", ["#4C1D95", "#DB2777", "#F59E0B"], "t15"),
    ]

    for s_idx, title, sub, grad, tab_key in configs:
        _add_slide_chrome(slides[s_idx], s_idx, total_slides, title, sub, grad, nav_targets, tab_key, slides)

    build_syllabus_slide(slides[1], PRACTICALS[:5], show_theory_note=False)
    build_syllabus_slide(slides[2], PRACTICALS[5:], show_theory_note=True)

    build_practical_questions_slide(slides[3], PRACTICAL_QUESTIONS["basic"], "P-B", EMERALD)
    build_practical_questions_slide(slides[4], PRACTICAL_QUESTIONS["moderate"], "P-M", AMBER)
    build_practical_questions_slide(slides[5], PRACTICAL_QUESTIONS["tough"], "P-T", ROSE)

    build_viva_slide(slides[6], VIVA_QUESTIONS["basic"][:5], 1, "V-B", EMERALD)
    build_viva_slide(slides[7], VIVA_QUESTIONS["basic"][5:], 6, "V-B", EMERALD)
    build_viva_slide(slides[8], VIVA_QUESTIONS["moderate"][:5], 1, "V-M", AMBER)
    build_viva_slide(slides[9], VIVA_QUESTIONS["moderate"][5:], 6, "V-M", AMBER)
    build_viva_slide(slides[10], VIVA_QUESTIONS["tough"][:5], 1, "V-T", ROSE)
    build_viva_slide(slides[11], VIVA_QUESTIONS["tough"][5:], 6, "V-T", ROSE)

    build_top15_slide(slides[12])

    prs.save(output_path)
    return output_path, total_slides


if __name__ == "__main__":
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    out_pptx = os.path.join(project_root, "303105356_Viva_Pract_Colorful.pptx")
    path, count = build_pptx(out_pptx)
    print(f"PowerPoint saved: {path} ({count} slides)")
