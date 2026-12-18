#!/usr/bin/env python3
"""
Generates starter Cambria-only reference PPTX decks (3 slides each with
watermark.png, soelogo.png, Presented by: Mr. Rajkumar Sharma, RKS footer,
and interactive Thank You slide) for SECE4221 MOD-03 through MOD-08 inside:
  output/SECE4221_Artificial_Intelligence/slides/
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from build_nndl_reference_files import (
    ACCENT_BLUE,
    BORDER_GREY,
    CHARCOAL,
    GREEN_NODE,
    LIGHT_BLUE_BG,
    LIGHT_GREEN_BG,
    LIGHT_GREY_BG,
    LIGHT_TEAL_BG,
    MUTED,
    NAVY,
    SLIDE_H,
    SLIDE_W,
    TEAL,
    WHITE,
    add_card,
    add_notes,
    add_text_box,
    enforce_theme_cambria,
    no_border,
    prepare_faint_watermark,
    set_run,
)


def decorate_ai_slide(sl, title: str, badge: str, sn: int, tot: int, soelogo: str, wm: str):
    sl.background.fill.solid()
    sl.background.fill.fore_color.rgb = WHITE
    sl.shapes.add_picture(wm, Inches(4.55), Inches(1.75), width=Inches(4.20), height=Inches(3.86))

    bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, Inches(0.09))
    bar.fill.solid(); bar.fill.fore_color.rgb = NAVY; no_border(bar)

    pw = min(4.6, max(2.2, len(badge) * 0.11 + 0.5))
    pill = add_card(sl, 0.55, 0.18, pw, 0.28, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=0.8, radius=0.45)
    ptf = pill.text_frame; ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
    set_run(pp.add_run(), badge.upper(), 11.5, bold=True, color=NAVY)

    tsz = 23.0 if len(title) > 46 else (25.5 if len(title) > 36 else 29.0)
    add_text_box(sl, 0.55, 0.48, 9.5, 0.62, [(title, tsz, True, NAVY, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)
    sl.shapes.add_picture(soelogo, Inches(10.20), Inches(0.16), width=Inches(2.58))

    d1 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.13), Inches(8.80), Inches(0.03))
    d1.fill.solid(); d1.fill.fore_color.rgb = NAVY; no_border(d1)
    d2 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.35), Inches(1.13), Inches(3.43), Inches(0.03))
    d2.fill.solid(); d2.fill.fore_color.rgb = TEAL; no_border(d2)

    fl = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(7.04), Inches(12.23), Inches(0.015))
    fl.fill.solid(); fl.fill.fore_color.rgb = BORDER_GREY; no_border(fl)
    add_text_box(
        sl, 0.55, 7.09, 9.6, 0.30,
        [("School of Engineering, P P Savani University  |  SECE4221 – Artificial Intelligence  |  RKS", 11.5, False, MUTED, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.01,
    )
    add_text_box(
        sl, 10.8, 7.09, 1.98, 0.30,
        [(f"Slide {sn} of {tot}", 11.5, True, NAVY, 0)],
        align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01,
    )


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    mroot = os.path.join(root, "content", "subjects", "SECE4221_Artificial_Intelligence", "modules")
    sdir = os.path.join(root, "output", "SECE4221_Artificial_Intelligence", "slides")
    os.makedirs(sdir, exist_ok=True)
    wm = prepare_faint_watermark(os.path.join(root, "watermark.png"), os.path.join(root, "temp", "watermark_faint.png"), 0.09)
    slogo = os.path.join(root, "soelogo.png")

    for mf in sorted(os.listdir(mroot)):
        mp = os.path.join(mroot, mf, "meta.json")
        if not os.path.exists(mp):
            continue
        with open(mp, "r", encoding="utf-8") as f:
            meta = json.load(f)
        ref = meta["module_ref"]
        if ref in ("MOD-01", "MOD-02"):
            continue
        title = meta["module_title"]

        prs = Presentation()
        prs.slide_width = SLIDE_W; prs.slide_height = SLIDE_H
        enforce_theme_cambria(prs)
        blank = prs.slide_layouts[6]

        # Slide 1: Cover
        s0 = prs.slides.add_slide(blank)
        s0.background.fill.solid(); s0.background.fill.fore_color.rgb = WHITE
        s0.shapes.add_picture(wm, Inches(4.36), Inches(1.65), width=Inches(4.60), height=Inches(4.22))
        b1 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.42), SLIDE_H); b1.fill.solid(); b1.fill.fore_color.rgb = NAVY; no_border(b1)
        b2 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.42), Inches(0), Inches(0.14), SLIDE_H); b2.fill.solid(); b2.fill.fore_color.rgb = TEAL; no_border(b2)
        s0.shapes.add_picture(slogo, Inches(8.85), Inches(0.35), width=Inches(3.95))

        pill = add_card(s0, 0.95, 1.35, 4.7, 0.44, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.2, radius=0.45)
        ptf = pill.text_frame; ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
        pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
        set_run(pp.add_run(), "SECE4221  •  ARTIFICIAL INTELLIGENCE", 15, bold=True, color=NAVY)

        add_text_box(s0, 0.95, 2.05, 11.6, 1.75, [
            (f"{ref}: {title}", 34, True, NAVY, 12),
            (f"{meta['section']}  •  Department of Computer Engineering", 21, False, TEAL, 6),
        ])
        for ci, (k, v) in enumerate([
            ("Course", "SECE4221 (AI)  •  4 Credits"),
            ("Hours & Weightage", f"{meta['hours']:02d} Hours  •  {meta['weightage_pct']}% Weightage"),
            ("RBT & Outcomes", f"Level {meta['bloom_taxonomy_level'].split('(')[0].strip()}  •  {meta['course_outcome']}"),
        ]):
            cx = 0.95 + ci * 3.95
            add_card(s0, cx, 4.45, 3.70, 1.20, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0)
            bar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(4.45), Inches(3.70), Inches(0.08)); bar.fill.solid(); bar.fill.fore_color.rgb = TEAL if ci == 1 else NAVY; no_border(bar)
            add_text_box(s0, cx + 0.14, 4.62, 3.42, 0.95, [(k, 16, True, TEAL, 4), (v, 17.5, True, NAVY, 0)])

        add_card(s0, 0.95, 5.84, 5.55, 0.54, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0, radius=0.04)
        pbar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(5.84), Inches(0.09), Inches(0.54)); pbar.fill.solid(); pbar.fill.fore_color.rgb = TEAL; no_border(pbar)
        add_text_box(s0, 1.16, 5.86, 5.25, 0.50, [{"space_after": 0, "runs": [("Presented by:  ", 16.5, True, TEAL), ("Mr. Rajkumar Sharma", 18.5, True, NAVY)]}], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)
        add_text_box(s0, 0.95, 6.60, 11.5, 0.45, [("School of Engineering  |  P P Savani University", 14, True, MUTED, 0)])
        add_notes(s0, f"Welcome to {ref}: {title} in SECE4221 Artificial Intelligence.")

        # Slide 2: Syllabus Roadmap
        s1 = prs.slides.add_slide(blank)
        decorate_ai_slide(s1, f"{ref}: {title}", f"{ref} OVERVIEW", 2, 3, slogo, wm)
        add_card(s1, 0.55, 1.38, 7.60, 5.42, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
        add_text_box(s1, 0.75, 1.48, 7.20, 0.42, [("Core Syllabus Topics to Cover:", 21, True, NAVY, 0)])
        add_text_box(s1, 0.75, 2.02, 7.20, 4.65, [(f"•  {t}", 18.0, False, CHARCOAL, 8) for t in meta["topics"]])

        add_card(s1, 8.38, 1.38, 4.40, 5.42, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
        add_text_box(s1, 8.58, 1.48, 4.00, 0.42, [("Module Specifications:", 20, True, TEAL, 0)])
        add_text_box(s1, 8.58, 2.02, 4.00, 4.65, [
            ("Course: SECE4221 (AI)", 17.5, True, NAVY, 10),
            (f"Section: {meta['section']}", 17.5, False, CHARCOAL, 10),
            (f"Allocated Hours: {meta['hours']:02d} Hours", 17.5, False, CHARCOAL, 10),
            (f"Exam Weightage: {meta['weightage_pct']}%", 17.5, True, TEAL, 10),
            (f"RBT Level: {meta['bloom_taxonomy_level']}", 16.5, False, CHARCOAL, 10),
            (f"Course Outcomes: {meta['course_outcome']}", 17.5, True, NAVY, 14),
            ("Reference Deck Ready for Detailed Lecture Content.", 15.5, False, MUTED, 0),
        ])
        add_notes(s1, f"Syllabus overview for {ref}: {title}.")

        # Slide 3: Interactive Short Thank You
        s2 = prs.slides.add_slide(blank)
        decorate_ai_slide(s2, "Thank You", f"{ref} REFERENCE", 3, 3, slogo, wm)
        add_card(s2, 1.15, 1.55, 11.03, 3.45, fill=NAVY, border=RGBColor(56, 189, 248), border_pt=1.8, radius=0.05)
        hbar = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.15), Inches(4.90), Inches(11.03), Inches(0.10)); hbar.fill.solid(); hbar.fill.fore_color.rgb = TEAL; no_border(hbar)
        add_text_box(s2, 1.45, 1.78, 10.43, 2.95, [
            (f"{ref} COMPLETE  •  SECE4221", 14.0, True, RGBColor(94, 234, 212), 10),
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

        out_p = os.path.join(sdir, f"{ref} - {title} - Slides.pptx")
        prs.save(out_p)
        print("Built PPTX:", out_p)


if __name__ == "__main__":
    main()
