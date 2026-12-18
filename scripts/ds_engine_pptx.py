"""Shared Cambria-only PPTX slide builder for SECE2221 Data Structures Lectures & Practicals."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from build_sece4221_prac1 import (
    ACCENT_BLUE,
    BORDER_GREY,
    CHARCOAL,
    GREEN_NODE,
    HL_BLUE,
    HL_DARK_AMBER,
    HL_DARK_TEAL,
    HL_GREEN,
    HL_RED,
    HL_TEAL,
    HL_VIOLET,
    LIGHT_AMBER_BG,
    LIGHT_BLUE_BG,
    LIGHT_GREEN_BG,
    LIGHT_GREY_BG,
    LIGHT_RED_BG,
    LIGHT_TEAL_BG,
    MUTED,
    NAVY,
    SLIDE_H,
    SLIDE_W,
    TEAL,
    WHITE,
    add_bullet_list,
    add_card,
    add_notes,
    add_python_panel,
    add_styled_table,
    add_text_box,
    decorate_content_slide,
    no_border,
    prepare_faint_watermark,
    set_run,
    set_theme_and_masters_cambria,
)

COURSE_LABEL = "SECE2221 – Data Structures"
COLOR_MAP = {
    "red": HL_RED,
    "teal": HL_TEAL,
    "blue": HL_BLUE,
    "green": HL_GREEN,
    "violet": HL_VIOLET,
    "navy": NAVY,
    "amber": RGBColor(180, 83, 9),
    "dark_red": RGBColor(255, 118, 118),
    "dark_teal": HL_DARK_TEAL,
    "dark_amber": HL_DARK_AMBER,
}


def make_runs(spec_list, size_pt: float):
    """Convert compact [(text, style)] or literal string tuples into run specs."""
    out = []
    for item in spec_list:
        if isinstance(item, str):
            out.append((item, size_pt, False, CHARCOAL))
        else:
            txt, tone = item
            out.append((txt, size_pt, True, COLOR_MAP.get(tone, NAVY)))
    return out


class DSDeck:
    """Builds a complete SECE2221 Lecture or Practical PPTX deck adhering strictly to GEMINI.md."""

    def __init__(self, footer_tag: str, out_pptx: str, total_slides: int):
        self.root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        self.soelogo = os.path.join(self.root, "soelogo.png")
        self.watermark = prepare_faint_watermark(
            os.path.join(self.root, "watermark.png"),
            os.path.join(self.root, "temp", "watermark_faint.png"),
            0.08,
        )
        self.footer_tag = footer_tag
        self.out_pptx = out_pptx
        self.total_slides = total_slides
        self.prs = Presentation()
        self.prs.slide_width = SLIDE_W
        self.prs.slide_height = SLIDE_H
        set_theme_and_masters_cambria(self.prs)
        self.blank = self.prs.slide_layouts[6]
        self.idx = 0
        self.section_starts = {}
        self.toc_links = []

    def _new_slide(self, title: str | None = None, badge: str | None = None, tsize: float = 27.0, mark: str | None = None):
        sl = self.prs.slides.add_slide(self.blank)
        self.idx += 1
        if title is not None:
            # Auto-fit long titles neatly on 1 line by stepping down slightly if > 48 chars
            ts = min(tsize, 25.0) if len(title) > 50 else (min(tsize, 26.2) if len(title) > 44 else tsize)
            decorate_content_slide(
                sl, title, badge or "DATA STRUCTURES", self.idx, self.total_slides,
                self.soelogo, self.watermark, title_size=ts,
                footer_tag=self.footer_tag, course_label=COURSE_LABEL,
            )
        if mark:
            self.section_starts[mark] = sl
        return sl

    def _resolve_ds_cover_hero(self) -> str | None:
        cdir = os.path.join(self.root, "temp", "covers")
        bn = os.path.basename(self.out_pptx)
        tag = None
        if any(k in bn for k in ("MOD-01", "MOD-02", "PRAC-01")):
            tag = "cover_ds_foundations.png"
        elif any(k in bn for k in ("MOD-03", "PRAC-02", "PRAC-03", "PRAC-04", "PRAC-05", "PRAC-06")):
            tag = "cover_ds_search_sort.png"
        elif any(k in bn for k in ("MOD-04", "MOD-05", "MOD-06", "PRAC-07", "PRAC-08", "PRAC-09")):
            tag = "cover_ds_stacks_queues.png"
        elif any(k in bn for k in ("MOD-07", "PRAC-10", "PRAC-11")):
            tag = "cover_ds_trees_graphs.png"
        elif any(k in bn for k in ("MOD-08", "MOD-09")):
            tag = "cover_ds_hashing_balanced.png"
        if tag:
            p = os.path.join(cdir, tag)
            if os.path.exists(p):
                return p
        return None

    def add_cover(self, pill_txt: str, title: str, subtitle_runs: list, cards: list[tuple[str, str]], notes: str):
        s0 = self._new_slide()
        s0.background.fill.solid(); s0.background.fill.fore_color.rgb = WHITE
        s0.shapes.add_picture(self.watermark, Inches(4.36), Inches(1.65), width=Inches(4.60), height=Inches(4.22))
        b1 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.42), SLIDE_H)
        b1.fill.solid(); b1.fill.fore_color.rgb = NAVY; no_border(b1)
        b2 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.42), Inches(0), Inches(0.14), SLIDE_H)
        b2.fill.solid(); b2.fill.fore_color.rgb = TEAL; no_border(b2)
        s0.shapes.add_picture(self.soelogo, Inches(8.85), Inches(0.35), width=Inches(3.95))

        pill = add_card(s0, 0.95, 1.30, 5.65, 0.42, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.2, radius=0.45)
        ptf = pill.text_frame; ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
        pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
        set_run(pp.add_run(), pill_txt, 14.5, bold=True, color=NAVY)

        tsz = 33.0 if len(title) > 42 else 36.0
        add_text_box(
            s0, 0.95, 1.88, 11.95, 1.24,
            [{"space_after": 10, "runs": [(title, tsz, True, NAVY)]}, {"space_after": 0, "runs": make_runs(subtitle_runs, 21.5)}],
            margin_in=0.0,
        )

        hero = self._resolve_ds_cover_hero()
        if hero:
            from PIL import Image
            for ci, (k, v) in enumerate(cards):
                cy = 3.32 + ci * 0.78
                add_card(s0, 0.95, cy, 7.00, 0.68, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0, radius=0.04)
                bar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(cy), Inches(0.09), Inches(0.68))
                bar.fill.solid(); bar.fill.fore_color.rgb = TEAL if ci == 1 else NAVY; no_border(bar)
                col = HL_BLUE if ci == 0 else (HL_GREEN if ci == 2 else NAVY)
                add_text_box(s0, 1.16, cy + 0.04, 6.65, 0.60, [(k, 14.0, True, TEAL, 2), (v, 15.5, True, col, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

            add_card(s0, 8.22, 3.32, 4.58, 3.18, fill=WHITE, border=TEAL, border_pt=1.35, radius=0.04)
            with Image.open(hero) as im:
                iw, ih = im.size
            sc = min(4.36 / iw, 2.98 / ih)
            pw, ph = iw * sc, ih * sc
            px = 8.22 + (4.58 - pw) / 2.0
            py = 3.32 + (3.18 - ph) / 2.0
            s0.shapes.add_picture(hero, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))

            add_card(s0, 0.95, 5.76, 5.65, 0.54, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0, radius=0.03)
            pbar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(5.76), Inches(0.09), Inches(0.54))
            pbar.fill.solid(); pbar.fill.fore_color.rgb = TEAL; no_border(pbar)
            add_text_box(s0, 1.15, 5.78, 5.30, 0.50, [{"runs": [("Presented by:  ", 16.5, True, TEAL), ("Mr. Rajkumar Sharma", 18.0, True, NAVY)]}], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
            add_text_box(s0, 0.95, 6.46, 7.00, 0.35, [("School of Engineering  |  P P Savani University", 15, True, MUTED, 0)], margin_in=0.0)
        else:
            for ci, (k, v) in enumerate(cards):
                cx = 0.95 + ci * 3.95
                add_card(s0, cx, 4.45, 3.70, 1.20, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0)
                bar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(4.45), Inches(3.70), Inches(0.08))
                bar.fill.solid(); bar.fill.fore_color.rgb = TEAL if ci == 1 else NAVY; no_border(bar)
                col = HL_BLUE if ci == 0 else (HL_GREEN if ci == 2 else NAVY)
                add_text_box(s0, cx + 0.16, 4.62, 3.38, 0.95, [(k, 14.5, True, TEAL, 4), (v, 16.0, True, col, 0)], margin_in=0.0)

            add_card(s0, 0.95, 5.88, 5.55, 0.56, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0, radius=0.03)
            pbar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(5.88), Inches(0.09), Inches(0.56))
            pbar.fill.solid(); pbar.fill.fore_color.rgb = TEAL; no_border(pbar)
            add_text_box(s0, 1.15, 5.91, 5.20, 0.50, [{"runs": [("Presented by:  ", 16.5, True, TEAL), ("Mr. Rajkumar Sharma", 18.0, True, NAVY)]}], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
            add_text_box(s0, 0.95, 6.62, 11.5, 0.35, [("School of Engineering  |  P P Savani University", 15, True, MUTED, 0)], margin_in=0.0)
        add_notes(s0, notes)

    def add_roadmap(self, title: str, badge: str, items: list[tuple], notes: str):
        sl = self._new_slide(title, badge, mark="TOC")
        if len(items) == 6:
            coords = [
                (0.55, 1.38, 6.00, 1.62), (6.78, 1.38, 6.00, 1.62),
                (0.55, 3.16, 6.00, 1.62), (6.78, 3.16, 6.00, 1.62),
                (0.55, 4.94, 6.00, 1.72), (6.78, 4.94, 6.00, 1.72),
            ]
        else:
            coords = [(0.55, 1.38, 6.00, 1.65), (6.78, 1.38, 6.00, 1.65), (0.55, 3.22, 6.00, 1.65), (6.78, 3.22, 6.00, 1.65), (0.55, 5.06, 12.23, 1.70)]
        pal = [
            (NAVY, LIGHT_BLUE_BG), (TEAL, LIGHT_TEAL_BG),
            (ACCENT_BLUE, LIGHT_BLUE_BG), (GREEN_NODE, LIGHT_GREEN_BG),
            (RGBColor(180, 83, 9), LIGHT_AMBER_BG), (HL_VIOLET, LIGHT_GREY_BG),
        ]
        for i, ((ct, cd, mark_key), (cx, cy, cw, ch)) in enumerate(zip(items, coords)):
            bdr, bg = pal[i % len(pal)]
            c = add_card(sl, cx, cy, cw, ch, fill=bg, border=bdr, border_pt=1.35)
            add_text_box(sl, cx + 0.12, cy + 0.14, cw - 0.24, ch - 0.24, [(ct, 19.0, True, bdr, 6), (cd, 16.0, False, CHARCOAL, 0)], margin_in=0.0)
            if mark_key:
                self.toc_links.append((c, mark_key))
        add_notes(sl, notes)

    def add_split(self, title: str, badge: str, l_head: str, l_bullets: list, r_head: str, r_bullets: list,
                  l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL, notes: str = "", mark: str | None = None, size_pt: float = 16.5):
        sl = self._new_slide(title, badge, mark=mark)
        add_card(sl, 0.48, 1.38, 6.08, 5.40, fill=l_bg, border=l_bdr, border_pt=1.35)
        add_text_box(sl, 0.60, 1.48, 5.86, 0.38, [(l_head, 19.0, True, l_bdr if l_bdr != NAVY else NAVY, 0)], margin_in=0.0)
        lb = [{"runs": make_runs(b, size_pt)} if isinstance(b, list) else b for b in l_bullets]
        add_bullet_list(sl, 0.66, 1.96, 5.74, 4.68, lb, size_pt=size_pt, space_after=9)

        add_card(sl, 6.76, 1.38, 6.08, 5.40, fill=r_bg, border=r_bdr, border_pt=1.35)
        add_text_box(sl, 6.88, 1.48, 5.86, 0.38, [(r_head, 19.0, True, r_bdr if r_bdr != NAVY else NAVY, 0)], margin_in=0.0)
        rb = [{"runs": make_runs(b, size_pt)} if isinstance(b, list) else b for b in r_bullets]
        add_bullet_list(sl, 6.94, 1.96, 5.74, 4.68, rb, size_pt=size_pt, space_after=9)
        add_notes(sl, notes or f"Explain {title} with concrete classroom examples.")

    def add_code(self, title: str, badge: str, code_title: str, code_lines: list[str], exp_title: str, exp_bullets: list, out_txt: str, code_pt: float = 11.8, notes: str = "", mark: str | None = None):
        sl = self._new_slide(title, badge, mark=mark)
        eb = [{"runs": make_runs(b, 15.0)} if isinstance(b, list) else b for b in exp_bullets]
        add_python_panel(sl, code_title, code_lines, exp_title, eb, out_txt, code_size_pt=code_pt, output_title="Verified Console Output")
        add_notes(sl, notes or f"Walk through each line of the C implementation and trace the verified output.")

    def add_diagram_slide(self, title: str, badge: str, img_path: str, caption_runs: list, notes: str = "", mark: str | None = None):
        sl = self._new_slide(title, badge, mark=mark)
        add_card(sl, 0.55, 1.38, 12.23, 4.25, fill=WHITE, border=NAVY, border_pt=1.35)
        from PIL import Image
        with Image.open(img_path) as im:
            iw, ih = im.size
        max_w, max_h = 11.75, 3.95
        sc = min(max_w / iw, max_h / ih)
        pw, ph = iw * sc, ih * sc
        px = 0.55 + (12.23 - pw) / 2.0
        py = 1.38 + (4.25 - ph) / 2.0
        sl.shapes.add_picture(img_path, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))

        add_card(sl, 0.55, 5.80, 12.23, 0.98, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
        add_text_box(sl, 0.78, 5.86, 11.77, 0.86, [{"space_after": 0, "runs": make_runs(caption_runs, 16.5)}], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        add_notes(sl, notes or f"Discuss this visual diagram step by step with students.")

    def add_table_slide(self, title: str, badge: str, rows: list, col_widths: list[float], takeaway_runs: list, notes: str = "", mark: str | None = None, font_size: float = 14.0):
        sl = self._new_slide(title, badge, mark=mark)
        add_styled_table(sl, rows, 0.55, 1.38, 12.23, 4.05, col_widths_in=col_widths, font_size=font_size)
        add_card(sl, 0.55, 5.62, 12.23, 1.16, fill=LIGHT_AMBER_BG, border=RGBColor(180, 83, 9), border_pt=1.35)
        add_text_box(sl, 0.78, 5.68, 11.77, 1.04, [{"space_after": 0, "runs": make_runs(takeaway_runs, 16.5)}], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        add_notes(sl, notes or f"Compare all entries in {title} and highlight key complexity tradeoffs.")

    def add_quad_slide(self, title: str, badge: str, quads: list[tuple], notes: str = "", mark: str | None = None, size_pt: float = 15.0):
        sl = self._new_slide(title, badge, mark=mark)
        pos = [(0.55, 1.38, 6.00, 2.58), (6.78, 1.38, 6.00, 2.58), (0.55, 4.18, 6.00, 2.60), (6.78, 4.18, 6.00, 2.60)]
        styles = [(LIGHT_BLUE_BG, ACCENT_BLUE), (LIGHT_TEAL_BG, TEAL), (LIGHT_GREEN_BG, GREEN_NODE), (LIGHT_AMBER_BG, RGBColor(180, 83, 9))]
        for i, ((qt, qbullets), (qx, qy, qw, qh)) in enumerate(zip(quads, pos)):
            bg, bdr = styles[i % 4]
            add_card(sl, qx, qy, qw, qh, fill=bg, border=bdr, border_pt=1.35)
            add_text_box(sl, qx + 0.18, qy + 0.10, qw - 0.36, 0.36, [(qt, 17.5, True, bdr, 0)], margin_in=0.0)
            qb = [{"runs": make_runs(b, size_pt)} if isinstance(b, list) else b for b in qbullets]
            add_bullet_list(sl, qx + 0.18, qy + 0.52, qw - 0.36, qh - 0.60, qb, size_pt=size_pt, space_after=5)
        add_notes(sl, notes or f"Review all four concepts in {title}.")

    def add_diagram_split_slide(self, title: str, badge: str, img_path: str, r_head: str, r_bullets: list,
                                bg=LIGHT_TEAL_BG, bdr=TEAL, notes: str = "", mark: str | None = None, size_pt: float = 15.5):
        """Left visual SVG flowchart/diagram panel + right structured explanation bullets."""
        sl = self._new_slide(title, badge, mark=mark)
        add_card(sl, 0.55, 1.38, 6.45, 5.40, fill=WHITE, border=NAVY, border_pt=1.35)
        from PIL import Image
        with Image.open(img_path) as im:
            iw, ih = im.size
        max_w, max_h = 6.20, 5.05
        sc = min(max_w / iw, max_h / ih)
        pw, ph = iw * sc, ih * sc
        px = 0.55 + (6.45 - pw) / 2.0
        py = 1.38 + (5.40 - ph) / 2.0
        sl.shapes.add_picture(img_path, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))

        add_card(sl, 7.20, 1.38, 5.58, 5.40, fill=bg, border=bdr, border_pt=1.35)
        add_text_box(sl, 7.40, 1.50, 5.18, 0.38, [(r_head, 18.5, True, bdr if bdr != NAVY else NAVY, 0)], margin_in=0.0)
        rb = [{"runs": make_runs(b, size_pt)} if isinstance(b, list) else b for b in r_bullets]
        add_bullet_list(sl, 7.40, 1.98, 5.18, 4.65, rb, size_pt=size_pt, space_after=8)
        add_notes(sl, notes or f"Walk through the diagram in {title} alongside the step-by-step explanation.")

    def add_three_col_slide(self, title: str, badge: str, cols: list[tuple], notes: str = "", mark: str | None = None, size_pt: float = 14.5):
        """Three distinct bordered columns for beginner->advanced progressions or 3-way comparisons."""
        sl = self._new_slide(title, badge, mark=mark)
        xs = [0.48, 4.66, 8.84]
        cw = 4.01
        styles = [(LIGHT_BLUE_BG, ACCENT_BLUE), (LIGHT_TEAL_BG, TEAL), (LIGHT_AMBER_BG, RGBColor(180, 83, 9))]
        for i, (ctitle, cbullets) in enumerate(cols[:3]):
            bg, bdr = styles[i]
            add_card(sl, xs[i], 1.38, cw, 5.40, fill=bg, border=bdr, border_pt=1.35)
            add_text_box(sl, xs[i] + 0.10, 1.50, cw - 0.20, 0.42, [(ctitle, 17.5, True, bdr, 0)], margin_in=0.0)
            cb = [{"runs": make_runs(b, size_pt)} if isinstance(b, list) else b for b in cbullets]
            add_bullet_list(sl, xs[i] + 0.16, 2.00, cw - 0.32, 4.64, cb, size_pt=size_pt, space_after=7)
        add_notes(sl, notes or f"Compare all three perspectives in {title}.")

    def add_story_hero_slide(self, title: str, badge: str, story_head: str, story_runs: list,
                             cards: list[tuple[str, list]], notes: str = "", mark: str | None = None):
        """AI-lecture style Real-Life Story warm-up banner + 3 intuitive concept bridge cards."""
        sl = self._new_slide(title, badge, mark=mark)
        add_card(sl, 0.55, 1.38, 12.23, 2.15, fill=LIGHT_AMBER_BG, border=RGBColor(180, 83, 9), border_pt=1.45)
        add_text_box(sl, 0.78, 1.50, 11.77, 0.38, [(story_head, 19.0, True, RGBColor(180, 83, 9), 0)], margin_in=0.0)
        add_text_box(sl, 0.78, 1.94, 11.77, 1.45, [{"space_after": 4, "runs": make_runs(story_runs, 16.8)}], margin_in=0.0)

        xs = [0.55, 4.69, 8.83]
        cw = 3.95
        styles = [(LIGHT_BLUE_BG, ACCENT_BLUE), (LIGHT_TEAL_BG, TEAL), (LIGHT_GREEN_BG, GREEN_NODE)]
        for i, (ctitle, cruns) in enumerate(cards[:3]):
            bg, bdr = styles[i]
            add_card(sl, xs[i], 3.74, cw, 3.04, fill=bg, border=bdr, border_pt=1.35)
            add_text_box(sl, xs[i] + 0.18, 3.88, cw - 0.36, 0.38, [(ctitle, 17.5, True, bdr, 0)], margin_in=0.0)
            cb = [{"runs": make_runs(b, 15.0)} if isinstance(b, list) else b for b in cruns]
            add_bullet_list(sl, xs[i] + 0.18, 4.32, cw - 0.36, 2.34, cb, size_pt=15.0, space_after=6)
        add_notes(sl, notes or f"Start {title} with the real-life story to build intuition before formal theory.")

    def add_thank_you(self, label: str, sub: str, notes: str = ""):
        sl = self._new_slide("Thank You", label)
        add_card(sl, 1.40, 1.78, 10.53, 2.95, fill=NAVY, border=TEAL, border_pt=1.8)
        add_text_box(sl, 1.70, 2.00, 9.93, 2.50, [
            (f"{label}  •  SECE2221", 16.0, True, HL_DARK_TEAL, 8),
            ("Thank You!", 44.0, True, WHITE, 10),
            (sub, 18.0, True, HL_DARK_AMBER, 8),
            ("Presented by: Mr. Rajkumar Sharma", 16.5, True, RGBColor(203, 213, 225), 0),
        ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

        c_toc = add_card(sl, 3.05, 5.45, 3.40, 0.62, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
        add_text_box(sl, 3.05, 5.45, 3.40, 0.62, [("↺  Roadmap (Slide 2)", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        c_cov = add_card(sl, 6.88, 5.45, 3.40, 0.62, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.3)
        add_text_box(sl, 6.88, 5.45, 3.40, 0.62, [("↑  Back to Cover (Slide 1)", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        c_toc.click_action.target_slide = self.prs.slides[1]
        c_cov.click_action.target_slide = self.prs.slides[0]
        add_notes(sl, notes or "Concluding thank you slide with navigation back to roadmap and cover.")

    def save(self):
        import re
        actual_tot = len(self.prs.slides)
        for card, key in self.toc_links:
            if key in self.section_starts:
                card.click_action.target_slide = self.section_starts[key]
        for sl in self.prs.slides:
            for sh in sl.shapes:
                if sh.has_text_frame:
                    for p in sh.text_frame.paragraphs:
                        for r in p.runs:
                            if r.text.startswith("Slide ") and " of " in r.text:
                                r.text = re.sub(r"^(Slide \d+ of )\d+$", rf"\g<1>{actual_tot}", r.text)
        os.makedirs(os.path.dirname(self.out_pptx), exist_ok=True)
        self.prs.save(self.out_pptx)
        print(f"Saved PPTX ({actual_tot} slides) -> {self.out_pptx}")
