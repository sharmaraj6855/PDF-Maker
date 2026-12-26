"""
Shared Cardless, Open-Canvas & Transparent-3D-SVG Presentation Engine
for SECE4221 (Artificial Intelligence) & SEML4212 (Neural Networks & Deep Learning)
Module 3 onwards (Rule 7 in output/GEMINI.md):
  - Transparent open canvas everywhere EXCEPT crisp transparent-fill borders on
    Comparison Tables, Differences, and "A vs. B" comparative slides.
  - Last-bench readable Cambria typography across textual slides without inflating
    code block font sizes.
"""
from __future__ import annotations

import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS = os.path.join(ROOT, "scripts")
sys.path.insert(0, SCRIPTS)

from PIL import Image, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Inches, Pt

from build_sece4221_prac1 import (
    ACCENT_BLUE,
    CHARCOAL,
    GREEN_NODE,
    HL_RED,
    HL_VIOLET,
    MUTED,
    NAVY,
    SLIDE_H,
    SLIDE_W,
    TEAL,
    WHITE,
    add_bullet_list,
    add_notes,
    add_text_box,
    no_border,
    prepare_faint_watermark,
    set_run,
    set_theme_and_masters_cambria,
)
from ds_engine_pptx import make_runs

AMBER = RGBColor(180, 83, 9)
SLATE_LINE = RGBColor(203, 213, 225)
PYTHON_KW = {"def", "return", "if", "elif", "else", "for", "while", "in", "is", "not", "and", "or",
             "import", "from", "as", "class", "True", "False", "None", "lambda", "with", "yield", "any", "all",
             "try", "except", "raise", "break", "continue"}
PYTHON_BUILTINS = {"len", "range", "zip", "set", "frozenset", "list", "dict", "tuple", "sorted",
                   "print", "input", "isinstance", "str", "int", "float", "abs", "round", "ValueError",
                   "sum", "max", "min", "enumerate", "np", "torch", "nn", "tf", "layers", "models"}


def _fit_code_pt(code_lines: list[str], w_in: float = 7.26, h_in: float = 5.04, base_pt: float = 11.2) -> float:
    """Pick largest readable Cambria size up to 13.4 pt that fits all code lines cleanly without wrapping or clipping."""
    font_p = r"C:\Windows\Fonts\cambria.ttf"
    if not os.path.exists(font_p):
        return max(12.0, base_pt)
    max_w_px = w_in * 72.0 - 8.0
    max_h_pt = h_in * 72.0 - 6.0
    for cand in (13.4, 13.0, 12.6, 12.2, 11.8, 11.4, 11.0):
        f = ImageFont.truetype(font_p, int(round(cand)), index=0)
        widest = max((f.getlength(ln) for ln in code_lines if ln.strip()), default=0.0)
        est_h = sum((cand * 0.65 if not ln.strip() else cand * 1.18 + 2.0) for ln in code_lines)
        if widest <= max_w_px and est_h <= max_h_pt:
            return max(base_pt, cand)
    return base_pt


def _line(slide, x: float, y: float, w: float, h: float, color: RGBColor):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    no_border(sh)
    return sh


def _transparent_border_box(slide, x: float, y: float, w: float, h: float, border_color: RGBColor,
                            border_pt: float = 1.45, radius: float = 0.035):
    """Add a purely transparent (noFill) rounded border frame for A vs B / Difference columns."""
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = radius
    sh.fill.background()  # Completely transparent interior!
    sh.line.color.rgb = border_color
    sh.line.width = Pt(border_pt)
    return sh


def _is_comparison_slide(title: str, sub_a: str = "", sub_b: str = "") -> bool:
    blob = f" {title} {sub_a} {sub_b} ".lower()
    keys = (" vs ", " vs.", "versus", "compare", "comparison", "difference", "differentiate",
            "trade-off", "flavors", "choosing forward vs", "pitfall", "is not enough")
    return any(k in blob for k in keys)


def decorate_cardless_slide(
    slide,
    title: str,
    badge: str,
    slide_num: int,
    total_slides: int,
    soelogo_path: str,
    watermark_path: str,
    course_label: str,
    footer_tag: str,
    title_size: float = 28.5,
):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = WHITE

    slide.shapes.add_picture(watermark_path, Inches(4.55), Inches(1.75), width=Inches(4.20), height=Inches(3.86))

    _line(slide, 0.0, 0.0, 9.20, 0.06, NAVY)
    _line(slide, 9.20, 0.0, 4.133, 0.06, TEAL)
    slide.shapes.add_picture(soelogo_path, Inches(11.00), Inches(0.18), width=Inches(1.95))

    _line(slide, 0.55, 0.21, 0.05, 0.20, TEAL)
    add_text_box(
        slide, 0.68, 0.17, 9.60, 0.28,
        [(badge.upper(), 12.0, True, TEAL, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )

    add_text_box(
        slide, 0.55, 0.45, 10.42, 0.60,
        [(title, title_size, True, NAVY, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )

    _line(slide, 0.55, 1.09, 8.80, 0.025, NAVY)
    _line(slide, 9.35, 1.09, 3.43, 0.025, TEAL)

    _line(slide, 0.55, 7.06, 12.23, 0.014, SLATE_LINE)
    add_text_box(
        slide, 0.55, 7.10, 10.0, 0.30,
        [(f"School of Engineering, P P Savani University  |  {course_label} ({footer_tag})  |  RKS", 11.5, False, MUTED, 0)],
        margin_in=0.0,
    )
    add_text_box(
        slide, 10.80, 7.10, 1.98, 0.30,
        [(f"Slide {slide_num} of {total_slides}", 11.5, True, NAVY, 0)],
        align=PP_ALIGN.RIGHT, margin_in=0.0,
    )


def render_light_syntax_code(tb, code_lines: list[str], code_size_pt: float = 11.2):
    """High-contrast Cambria Python/Prolog syntax highlighting directly on the open white canvas (size kept crisp, not inflated)."""
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.02)

    PROLOG_KW = {"is", "not", "fail", "true", "false", "write", "writeln", "nl", "read", "mod", "div", "findall", "member", "assertz", "retract", "repeat", "cut"}
    token_re = re.compile(
        r"((?:#|%).*$|\"(?:\\.|[^\"])*\"|'(?:\\.|[^'])*'|\b[A-Za-z_][A-Za-z0-9_]*\b|\b\d+(?:\.\d+)?\b)"
    )

    def add_gap(p, chunk: str):
        for part in re.findall(r"\s+|\S+", chunk):
            set_run(p.add_run(), part, code_size_pt, color=CHARCOAL if part.isspace() else MUTED)

    for idx, line in enumerate(code_lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        if not line.strip():
            p.space_after = Pt(0.5)
            p.line_spacing = 0.45
            set_run(p.add_run(), " ", code_size_pt, color=CHARCOAL)
            continue
        p.space_after = Pt(2.0)
        pos = 0
        for m in token_re.finditer(line):
            if m.start() > pos:
                add_gap(p, line[pos:m.start()])
            tok = m.group(0)
            if tok.startswith(("#", "%")):
                set_run(p.add_run(), tok, code_size_pt, italic=True, color=GREEN_NODE)
            elif tok.startswith(('"', "'")):
                set_run(p.add_run(), tok, code_size_pt, bold=True, color=HL_RED)
            elif tok[0].isdigit():
                set_run(p.add_run(), tok, code_size_pt, bold=True, color=ACCENT_BLUE)
            elif tok in PYTHON_KW or tok in PROLOG_KW:
                set_run(p.add_run(), tok, code_size_pt, bold=True, color=NAVY)
            elif tok in PYTHON_BUILTINS:
                set_run(p.add_run(), tok, code_size_pt, bold=True, color=TEAL)
            elif m.end() < len(line) and line[m.end()] == "(":
                set_run(p.add_run(), tok, code_size_pt, bold=True, color=HL_VIOLET)
            else:
                set_run(p.add_run(), tok, code_size_pt, color=CHARCOAL)
            pos = m.end()
        if pos < len(line):
            add_gap(p, line[pos:])


def add_bordered_comparison_table(slide, rows: list[list[str]], left_in: float, top_in: float, width_in: float,
                                  col_widths_in: list[float], font_size: float = 15.5):
    """Crisp bordered comparison table with last-bench readable Cambria font and clean transparent body cells."""
    n_rows = len(rows)
    n_cols = len(rows[0])
    row_h = min(0.66, max(0.45, 4.15 / max(n_rows, 1)))
    tbl_shape = slide.shapes.add_table(
        n_rows, n_cols, Inches(left_in), Inches(top_in), Inches(width_in), Inches(row_h * n_rows)
    )
    tbl = tbl_shape.table
    for ci, cw in enumerate(col_widths_in):
        tbl.columns[ci].width = Inches(cw)

    for ri, row in enumerate(rows):
        for ci, cell_val in enumerate(row):
            cell = tbl.cell(ri, ci)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.10)
            cell.margin_right = Inches(0.10)
            cell.margin_top = Inches(0.05)
            cell.margin_bottom = Inches(0.05)

            tcPr = cell._tc.get_or_add_tcPr()
            for side in ("lnL", "lnR", "lnT", "lnB"):
                for old in tcPr.findall(f"{{http://schemas.openxmlformats.org/drawingml/2006/main}}{side}"):
                    tcPr.remove(old)
            bcol = "0F294A" if ri == 0 else "64748B"
            bw = "15875" if ri == 0 else "12700"  # crisp 1.0–1.25 pt comparison gridlines BEFORE fill!
            bdr_els = [
                parse_xml(
                    f'<a:{side} {nsdecls("a")} w="{bw}" cap="flat" cmpd="sng" algn="ctr">'
                    f'<a:solidFill><a:srgbClr val="{bcol}"/></a:solidFill>'
                    f'<a:prstDash val="solid"/>'
                    f'</a:{side}>'
                )
                for side in ("lnL", "lnR", "lnT", "lnB")
            ]
            for b_idx, b_el in enumerate(bdr_els):
                tcPr.insert(b_idx, b_el)

            if ri == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = NAVY
            else:
                cell.fill.background()  # Transparent rows keep watermark clean

            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            txt = str(cell_val)
            col = WHITE if ri == 0 else (NAVY if ci == 0 else CHARCOAL)
            if ri > 0 and any(k in txt for k in ("ONLY FALSE", "PROVED", "NO", "FAIL", "Empty Clause")):
                col = HL_RED
            elif ri > 0 and any(k in txt for k in ("TRUE", "Exact", "Best", "Native", "Forward", "Backward", "Default")):
                col = TEAL
            set_run(p.add_run(), txt, font_size, bold=(ri == 0 or ci == 0), color=col)


class CardlessDeck:
    """Cardless, transparent-3D presentation builder for AI & NNDL Module 3+ with targeted borders only for comparison/vs content."""

    def __init__(self, course_label: str, short_code: str, footer_tag: str, out_pptx: str, total_slides: int):
        self.root = ROOT
        self.course_label = course_label
        self.short_code = short_code
        self.footer_tag = footer_tag
        self.out_pptx = out_pptx
        self.total_slides = total_slides
        self.soelogo = os.path.join(ROOT, "soelogo.png")
        self.watermark = prepare_faint_watermark(
            os.path.join(ROOT, "watermark.png"),
            os.path.join(ROOT, "temp", "watermark_faint.png"),
            0.08,
        )
        self.prs = Presentation()
        self.prs.slide_width = SLIDE_W
        self.prs.slide_height = SLIDE_H
        set_theme_and_masters_cambria(self.prs)
        self.blank = self.prs.slide_layouts[6]
        self.idx = 0
        self.section_starts = {}
        self.toc_links = []

    def _new_slide(self, title: str | None = None, badge: str | None = None, tsize: float = 28.5, mark: str | None = None):
        sl = self.prs.slides.add_slide(self.blank)
        self.idx += 1
        if title is not None:
            ts = min(tsize, 26.0) if len(title) > 50 else (min(tsize, 27.2) if len(title) > 44 else tsize)
            decorate_cardless_slide(
                sl, title, badge or self.footer_tag, self.idx, self.total_slides,
                self.soelogo, self.watermark, course_label=self.course_label,
                footer_tag=self.footer_tag, title_size=ts,
            )
        if mark:
            self.section_starts[mark] = sl
        return sl

    def add_cover(self, eyebrow: str, title: str, subtitle_runs: list,
                  meta_items: list[tuple[str, str]], hero_png: str | None, notes: str):
        s0 = self._new_slide()
        s0.background.fill.solid()
        s0.background.fill.fore_color.rgb = WHITE

        s0.shapes.add_picture(self.watermark, Inches(4.36), Inches(1.65), width=Inches(4.60), height=Inches(4.22))
        _line(s0, 0.0, 0.0, 0.22, 7.5, NAVY)
        _line(s0, 0.22, 0.0, 0.07, 7.5, TEAL)
        s0.shapes.add_picture(self.soelogo, Inches(9.20), Inches(0.30), width=Inches(3.60))

        _line(s0, 0.85, 1.32, 0.06, 0.24, TEAL)
        add_text_box(s0, 1.00, 1.28, 7.80, 0.32, [(eyebrow, 14.5, True, TEAL, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

        tsz = 34.0 if len(title) > 42 else 37.0
        add_text_box(
            s0, 0.85, 1.76, 11.80, 1.32,
            [{"space_after": 10, "runs": [(title, tsz, True, NAVY)]},
             {"space_after": 0, "runs": make_runs(subtitle_runs, 21.5)}],
            margin_in=0.0,
        )
        _line(s0, 0.85, 3.16, 6.40, 0.03, NAVY)

        cols = [ACCENT_BLUE, TEAL, GREEN_NODE]
        for ci, (k, v) in enumerate(meta_items[:3]):
            cy = 3.42 + ci * 0.78
            _line(s0, 0.85, cy + 0.06, 0.05, 0.50, cols[ci % 3])
            add_text_box(
                s0, 1.04, cy, 6.35, 0.62,
                [(k, 14.5, True, TEAL, 2), (v, 17.0, True, NAVY, 0)],
                valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
            )

        if hero_png and os.path.exists(hero_png):
            with Image.open(hero_png) as im:
                iw, ih = im.size
            max_w, max_h = 5.30, 3.60
            sc = min(max_w / iw, max_h / ih)
            pw, ph = iw * sc, ih * sc
            px = 7.55 + (max_w - pw) / 2.0
            py = 3.18 + (max_h - ph) / 2.0
            s0.shapes.add_picture(hero_png, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))

        _line(s0, 0.85, 5.98, 0.06, 0.36, HL_RED)
        add_text_box(
            s0, 1.02, 5.96, 6.20, 0.40,
            [{"runs": [("Presented by:  ", 17.5, True, TEAL), ("Mr. Rajkumar Sharma", 19.0, True, NAVY)]}],
            valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
        )
        add_text_box(
            s0, 0.85, 6.55, 6.50, 0.35,
            [("School of Engineering  |  P P Savani University", 15.0, True, MUTED, 0)],
            margin_in=0.0,
        )
        add_notes(s0, notes)

    def add_roadmap(self, title: str, badge: str, items: list[tuple], notes: str):
        sl = self._new_slide(title, badge, mark="TOC")
        if len(items) == 6:
            coords = [
                (0.55, 1.40, 5.85, 1.62), (6.92, 1.40, 5.85, 1.62),
                (0.55, 3.22, 5.85, 1.62), (6.92, 3.22, 5.85, 1.62),
                (0.55, 5.04, 5.85, 1.68), (6.92, 5.04, 5.85, 1.68),
            ]
            _line(sl, 6.66, 1.40, 0.015, 5.30, SLATE_LINE)
        elif len(items) == 5:
            coords = [(0.55, 1.32 + i * 1.11, 12.20, 1.02) for i in range(5)]
        else:
            coords = [(0.55, 1.40 + i * 1.32, 12.20, 1.18) for i in range(len(items))]
        pal = [NAVY, TEAL, ACCENT_BLUE, GREEN_NODE, AMBER, HL_VIOLET]
        for i, ((ct, cd, mark_key), (cx, cy, cw, ch)) in enumerate(zip(items, coords)):
            col = pal[i % len(pal)]
            _line(sl, cx, cy, min(2.40, cw), 0.04, col)
            tb = add_text_box(
                sl, cx, cy + 0.12, cw, ch - 0.14,
                [(ct, 19.5, True, col, 6), (cd, 17.0, False, CHARCOAL, 0)],
                margin_in=0.0,
            )
            if mark_key:
                self.toc_links.append((tb, mark_key))
        add_notes(sl, notes)

    def add_story_hero_slide(self, title: str, badge: str, story_head: str, story_runs: list,
                             pillars: list[tuple[str, list]], notes: str = "", mark: str | None = None):
        sl = self._new_slide(title, badge, mark=mark)
        _line(sl, 0.55, 1.38, 0.07, 1.96, AMBER)
        add_text_box(sl, 0.78, 1.34, 12.00, 0.38, [(story_head, 20.0, True, AMBER, 0)], margin_in=0.0)
        add_text_box(sl, 0.78, 1.80, 12.00, 1.58, [{"space_after": 4, "runs": make_runs(story_runs, 18.2)}], margin_in=0.0)

        _line(sl, 0.55, 3.55, 12.23, 0.015, SLATE_LINE)

        xs = [0.55, 4.72, 8.89]
        cw = 3.88
        cols = [ACCENT_BLUE, TEAL, GREEN_NODE]
        _line(sl, 4.56, 3.76, 0.015, 3.05, SLATE_LINE)
        _line(sl, 8.73, 3.76, 0.015, 3.05, SLATE_LINE)
        for i, (ctitle, cruns) in enumerate(pillars[:3]):
            col = cols[i]
            _line(sl, xs[i], 3.76, 1.60, 0.035, col)
            add_text_box(sl, xs[i], 3.86, cw, 0.38, [(ctitle, 18.5, True, col, 0)], margin_in=0.0)
            cb = [{"runs": make_runs(b, 17.0)} if isinstance(b, list) else b for b in cruns]
            add_bullet_list(sl, xs[i], 4.32, cw, 2.52, cb, size_pt=17.0, space_after=7)
        add_notes(sl, notes or f"Start {title} with the real-life story before formal concepts.")

    def add_split(self, title: str, badge: str, l_head: str, l_bullets: list, r_head: str, r_bullets: list,
                  l_accent=NAVY, r_accent=TEAL, l_bg=None, l_bdr=None, r_bg=None, r_bdr=None,
                  framed: bool | None = None, notes: str = "", mark: str | None = None, size_pt: float = 18.5):
        l_accent = l_bdr if l_bdr is not None else l_accent
        r_accent = r_bdr if r_bdr is not None else r_accent
        use_border = framed if framed is not None else _is_comparison_slide(title, l_head, r_head)

        # Bump base bullet size gently for last-bench legibility while preventing overflow
        eff_pt = max(17.5, min(19.0, size_pt + 2.2)) if size_pt < 17.0 else max(18.0, size_pt)
        sl = self._new_slide(title, badge, mark=mark)

        if use_border:
            # Transparent-fill rounded comparison frames ("A vs. B" / Differences)
            _transparent_border_box(sl, 0.50, 1.32, 6.02, 5.52, l_accent, border_pt=1.50, radius=0.035)
            _transparent_border_box(sl, 6.81, 1.32, 6.02, 5.52, r_accent, border_pt=1.50, radius=0.035)
            _line(sl, 0.70, 1.88, 5.62, 0.025, l_accent)
            add_text_box(sl, 0.70, 1.42, 5.62, 0.42, [(l_head, 19.5, True, l_accent, 0)], margin_in=0.0)
            lb = [{"runs": make_runs(b, eff_pt)} if isinstance(b, list) else b for b in l_bullets]
            add_bullet_list(sl, 0.70, 2.02, 5.62, 4.68, lb, size_pt=eff_pt, space_after=8)

            _line(sl, 7.01, 1.88, 5.62, 0.025, r_accent)
            add_text_box(sl, 7.01, 1.42, 5.62, 0.42, [(r_head, 19.5, True, r_accent, 0)], margin_in=0.0)
            rb = [{"runs": make_runs(b, eff_pt)} if isinstance(b, list) else b for b in r_bullets]
            add_bullet_list(sl, 7.01, 2.02, 5.62, 4.68, rb, size_pt=eff_pt, space_after=8)
        else:
            # Cardless editorial split with center hairline directly on slide canvas
            _line(sl, 6.66, 1.36, 0.015, 5.42, SLATE_LINE)
            _line(sl, 0.55, 1.84, 5.80, 0.03, l_accent)
            add_text_box(sl, 0.55, 1.36, 5.85, 0.42, [(l_head, 19.5, True, l_accent, 0)], margin_in=0.0)
            lb = [{"runs": make_runs(b, eff_pt)} if isinstance(b, list) else b for b in l_bullets]
            add_bullet_list(sl, 0.55, 1.96, 5.85, 4.86, lb, size_pt=eff_pt, space_after=9)

            _line(sl, 6.92, 1.84, 5.80, 0.03, r_accent)
            add_text_box(sl, 6.92, 1.36, 5.85, 0.42, [(r_head, 19.5, True, r_accent, 0)], margin_in=0.0)
            rb = [{"runs": make_runs(b, eff_pt)} if isinstance(b, list) else b for b in r_bullets]
            add_bullet_list(sl, 6.92, 1.96, 5.85, 4.86, rb, size_pt=eff_pt, space_after=9)

        add_notes(sl, notes or f"Compare and explain {title} directly on the slide.")

    def add_quad_slide(self, title: str, badge: str, quads: list[tuple], notes: str = "", mark: str | None = None, size_pt: float = 17.8):
        sl = self._new_slide(title, badge, mark=mark)
        _line(sl, 6.66, 1.34, 0.015, 5.48, SLATE_LINE)
        _line(sl, 0.55, 4.10, 12.23, 0.015, SLATE_LINE)

        pos = [(0.55, 1.32, 5.90, 2.66), (6.90, 1.32, 5.88, 2.66), (0.55, 4.22, 5.90, 2.66), (6.90, 4.22, 5.88, 2.66)]
        cols = [ACCENT_BLUE, TEAL, GREEN_NODE, AMBER]
        eff_pt = max(17.5, size_pt)
        for i, ((qt, qbullets), (qx, qy, qw, qh)) in enumerate(zip(quads, pos)):
            col = cols[i % 4]
            _line(sl, qx, qy + 0.05, 0.05, 0.30, col)
            add_text_box(sl, qx + 0.14, qy, qw - 0.14, 0.38, [(qt, 19.0, True, col, 0)], margin_in=0.0)
            qb = [{"runs": make_runs(b, eff_pt)} if isinstance(b, list) else b for b in qbullets]
            add_bullet_list(sl, qx, qy + 0.44, qw, qh - 0.46, qb, size_pt=eff_pt, space_after=6)
        add_notes(sl, notes or f"Cover all four quadrants of {title}.")

    def add_three_col_slide(self, title: str, badge: str, cols: list[tuple], framed: bool | None = None,
                            notes: str = "", mark: str | None = None, size_pt: float = 17.2):
        sl = self._new_slide(title, badge, mark=mark)
        use_border = framed if framed is not None else _is_comparison_slide(title)
        xs = [0.52, 4.71, 8.90]
        cw = 3.92
        styles = [ACCENT_BLUE, TEAL, AMBER]
        eff_pt = max(17.0, size_pt)
        if use_border:
            for i, (ctitle, cbullets) in enumerate(cols[:3]):
                col = styles[i]
                _transparent_border_box(sl, xs[i], 1.32, cw, 5.52, col, border_pt=1.45, radius=0.035)
                _line(sl, xs[i] + 0.16, 1.88, cw - 0.32, 0.025, col)
                add_text_box(sl, xs[i] + 0.16, 1.42, cw - 0.32, 0.40, [(ctitle, 18.5, True, col, 0)], margin_in=0.0)
                cb = [{"runs": make_runs(b, eff_pt)} if isinstance(b, list) else b for b in cbullets]
                add_bullet_list(sl, xs[i] + 0.16, 2.02, cw - 0.32, 4.68, cb, size_pt=eff_pt, space_after=8)
        else:
            _line(sl, 4.56, 1.36, 0.015, 5.42, SLATE_LINE)
            _line(sl, 8.73, 1.36, 0.015, 5.42, SLATE_LINE)
            for i, (ctitle, cbullets) in enumerate(cols[:3]):
                col = styles[i]
                _line(sl, xs[i], 1.84, cw, 0.03, col)
                add_text_box(sl, xs[i], 1.36, cw, 0.40, [(ctitle, 18.5, True, col, 0)], margin_in=0.0)
                cb = [{"runs": make_runs(b, eff_pt)} if isinstance(b, list) else b for b in cbullets]
                add_bullet_list(sl, xs[i], 1.96, cw, 4.86, cb, size_pt=eff_pt, space_after=8)
        add_notes(sl, notes or f"Walk through all three columns of {title}.")

    def add_diagram_slide(self, title: str, badge: str, img_path: str, caption_runs: list, notes: str = "", mark: str | None = None):
        sl = self._new_slide(title, badge, mark=mark)
        with Image.open(img_path) as im:
            iw, ih = im.size
        max_w, max_h = 12.10, 4.30
        sc = min(max_w / iw, max_h / ih)
        pw, ph = iw * sc, ih * sc
        px = (13.333 - pw) / 2.0
        py = 1.30 + (4.32 - ph) / 2.0
        sl.shapes.add_picture(img_path, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))

        _line(sl, 0.55, 5.82, 0.06, 0.96, TEAL)
        add_text_box(sl, 0.74, 5.76, 12.00, 1.12, [{"space_after": 0, "runs": make_runs(caption_runs, 18.0)}], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        add_notes(sl, notes or f"Walk through the transparent visual diagram on {title}.")

    def add_diagram_split_slide(self, title: str, badge: str, img_path: str, r_head: str, r_bullets: list,
                                r_accent=TEAL, framed: bool | None = None, notes: str = "", mark: str | None = None, size_pt: float = 17.8):
        sl = self._new_slide(title, badge, mark=mark)
        with Image.open(img_path) as im:
            iw, ih = im.size
        max_w, max_h = 6.25, 5.20
        sc = min(max_w / iw, max_h / ih)
        pw, ph = iw * sc, ih * sc
        px = 0.55 + (max_w - pw) / 2.0
        py = 1.36 + (5.40 - ph) / 2.0
        sl.shapes.add_picture(img_path, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))

        eff_pt = max(17.5, size_pt)
        use_border = framed if framed is not None else _is_comparison_slide(title, r_head)
        if use_border:
            _transparent_border_box(sl, 7.05, 1.32, 5.78, 5.52, r_accent, border_pt=1.45, radius=0.035)
            _line(sl, 7.25, 1.88, 5.38, 0.025, r_accent)
            add_text_box(sl, 7.25, 1.42, 5.38, 0.40, [(r_head, 19.5, True, r_accent, 0)], margin_in=0.0)
            rb = [{"runs": make_runs(b, eff_pt)} if isinstance(b, list) else b for b in r_bullets]
            add_bullet_list(sl, 7.25, 2.02, 5.38, 4.68, rb, size_pt=eff_pt, space_after=8)
        else:
            _line(sl, 7.00, 1.36, 0.015, 5.42, SLATE_LINE)
            _line(sl, 7.22, 1.84, 5.50, 0.03, r_accent)
            add_text_box(sl, 7.22, 1.36, 5.52, 0.40, [(r_head, 19.5, True, r_accent, 0)], margin_in=0.0)
            rb = [{"runs": make_runs(b, eff_pt)} if isinstance(b, list) else b for b in r_bullets]
            add_bullet_list(sl, 7.22, 1.96, 5.52, 4.86, rb, size_pt=eff_pt, space_after=8)
        add_notes(sl, notes or f"Explain the diagram on the left alongside key points on the right.")

    def add_table_slide(self, title: str, badge: str, rows: list, col_widths: list[float], takeaway_runs: list,
                        notes: str = "", mark: str | None = None, font_size: float = 15.8):
        sl = self._new_slide(title, badge, mark=mark)
        eff_fs = max(15.0, font_size + 1.5) if font_size < 15.0 else font_size
        add_bordered_comparison_table(sl, rows, 0.55, 1.36, 12.23, col_widths, font_size=eff_fs)
        _line(sl, 0.55, 5.74, 0.06, 1.00, AMBER)
        add_text_box(sl, 0.74, 5.70, 12.00, 1.12, [{"space_after": 0, "runs": make_runs(takeaway_runs, 18.0)}], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        add_notes(sl, notes or f"Compare all entries in {title}.")

    def add_code(self, title: str, badge: str, code_title: str, code_lines: list[str],
                 exp_title: str, exp_bullets: list, out_txt: str, code_pt: float = 11.8, notes: str = "", mark: str | None = None):
        sl = self._new_slide(title, badge, mark=mark)
        eff_code_pt = _fit_code_pt(code_lines, w_in=7.26, h_in=5.04, base_pt=max(11.6, code_pt))
        _line(sl, 0.55, 1.34, 0.06, 5.50, TEAL)
        ct_sz = 15.8 if len(code_title) > 54 else 17.0
        add_text_box(sl, 0.72, 1.31, 7.26, 0.36, [(code_title, ct_sz, True, NAVY, 0)], margin_in=0.0)
        _line(sl, 0.72, 1.70, 7.20, 0.02, SLATE_LINE)
        tb = sl.shapes.add_textbox(Inches(0.72), Inches(1.78), Inches(7.26), Inches(5.06))
        render_light_syntax_code(tb, code_lines, code_size_pt=eff_code_pt)

        _line(sl, 8.10, 1.34, 0.015, 5.50, SLATE_LINE)

        _line(sl, 8.28, 1.78, 4.48, 0.03, ACCENT_BLUE)
        add_text_box(sl, 8.28, 1.32, 4.50, 0.38, [(exp_title, 19.2, True, ACCENT_BLUE, 0)], margin_in=0.0)
        eb = [{"runs": make_runs(b, 17.0)} if isinstance(b, list) else b for b in exp_bullets]
        add_bullet_list(sl, 8.28, 1.88, 4.50, 2.84, eb, size_pt=17.0, space_after=8)

        _line(sl, 8.28, 4.80, 4.48, 0.015, SLATE_LINE)
        _line(sl, 8.28, 4.96, 0.05, 1.82, GREEN_NODE)
        add_text_box(sl, 8.44, 4.92, 4.34, 0.34, [("Verified Output", 16.5, True, GREEN_NODE, 0)], margin_in=0.0)
        out_pt = 14.0 if len(out_txt.splitlines()) >= 4 else 14.8
        add_text_box(sl, 8.44, 5.30, 4.34, 1.54, [(out_txt, out_pt, True, NAVY, 2)], margin_in=0.0)
        add_notes(sl, notes or f"Walk through each line of the interactive code in {title}.")

    def add_thank_you(self, label: str, sub: str, notes: str = ""):
        sl = self._new_slide("Thank You", label)
        _line(sl, 3.60, 2.08, 6.13, 0.04, NAVY)
        add_text_box(
            sl, 1.40, 2.25, 10.53, 2.65,
            [
                (f"{label}  •  {self.short_code}", 16.5, True, TEAL, 8),
                ("Thank You!", 48.0, True, NAVY, 10),
                (sub, 19.5, True, AMBER, 10),
                ("Presented by: Mr. Rajkumar Sharma", 17.5, True, CHARCOAL, 0),
            ],
            align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
        )
        _line(sl, 3.60, 5.02, 6.13, 0.04, TEAL)

        b_toc = add_text_box(sl, 3.15, 5.48, 3.30, 0.45, [("↺  Module Roadmap (Slide 2)", 17.5, True, ACCENT_BLUE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        _line(sl, 6.66, 5.54, 0.015, 0.34, SLATE_LINE)
        b_cov = add_text_box(sl, 6.88, 5.48, 3.30, 0.45, [("↑  Back to Cover (Slide 1)", 17.5, True, TEAL, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        b_toc.click_action.target_slide = self.prs.slides[1]
        b_cov.click_action.target_slide = self.prs.slides[0]
        add_notes(sl, notes or "Concluding thank you slide with navigation back to roadmap and cover.")

    def save(self):
        actual_tot = len(self.prs.slides)
        for tb, key in self.toc_links:
            if key in self.section_starts:
                tb.click_action.target_slide = self.section_starts[key]
        for sl in self.prs.slides:
            for sh in sl.shapes:
                if sh.has_text_frame:
                    for p in sh.text_frame.paragraphs:
                        for r in p.runs:
                            if r.text.startswith("Slide ") and " of " in r.text:
                                r.text = re.sub(r"^(Slide \d+ of )\d+$", rf"\g<1>{actual_tot}", r.text)
        os.makedirs(os.path.dirname(self.out_pptx), exist_ok=True)
        self.prs.save(self.out_pptx)
        print(f"Saved Cardless PPTX ({actual_tot} slides) -> {self.out_pptx}")
