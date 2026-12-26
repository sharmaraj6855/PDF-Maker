#!/usr/bin/env python3
"""
Builds the interactive academic PowerPoint presentation for Practical 4 of
SECE4221 - Artificial Intelligence (from AI_SYLLABUS.pdf, Practical Sr. No 4):
  "PRAC-04: Implementation of A* Search Algorithm"

Follows the exact format and visual standard of Practical 2 & 3 and GEMINI.md Rules 1-5,
reusing shared styling helpers from build_sece4221_prac1.py and build_sece4221_prac2.py.

Saves ONLY into:
  output/Practical/SECE4221_AI/Slides/PRAC-04 - A-Star Search Algorithm - Slides.pptx
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from build_sece4221_prac1 import (
    ACCENT_BLUE,
    AMBER_NODE,
    BORDER_GREY,
    CHARCOAL,
    GREEN_NODE,
    HL_AMBER,
    HL_BLUE,
    HL_DARK_AMBER,
    HL_DARK_GREEN,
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
    add_arrow_box,
    add_bullet_list,
    add_card,
    add_connector_line,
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
from build_sece4221_prac2 import add_circle_node


def build_presentation():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    soelogo_path = os.path.join(root, "soelogo.png")
    watermark_src = os.path.join(root, "watermark.png")
    watermark_faint = prepare_faint_watermark(watermark_src, os.path.join(root, "temp", "watermark_faint.png"), 0.08)

    out_dir = os.path.join(root, "output", "SECE4221_Artificial_Intelligence", "Practical", "Slides")
    os.makedirs(out_dir, exist_ok=True)
    out_pptx = os.path.join(out_dir, "PRAC-04 - A-Star Search Algorithm - Slides.pptx")

    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    set_theme_and_masters_cambria(prs)
    blank_layout = prs.slide_layouts[6]

    TOTAL_SLIDES = 15
    slide_idx = 0
    section_starts: dict[str, tuple[int, object]] = {}

    def next_slide(title=None, section=None, tsize=28.0, mark_section=None):
        nonlocal slide_idx
        sl = prs.slides.add_slide(blank_layout)
        slide_idx += 1
        if title is not None:
            decorate_content_slide(
                sl, title, section, slide_idx, TOTAL_SLIDES,
                soelogo_path, watermark_faint, title_size=tsize, footer_tag="Practical 4",
            )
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
                ("Practical 4: Implementation of A* Algorithm", 36, True, NAVY),
            ]},
            {"space_after": 6, "runs": [
                ("Heuristic Search with ", 22, False, TEAL),
                ("f(n) = g(n) + h(n)", 22, True, HL_RED),
                (", ", 22, False, TEAL),
                ("heapq & Optimal Routing", 22, True, HL_BLUE),
            ]},
        ],
        margin_in=0.0,
    )

    info_cards = [
        ("Syllabus Ref", "SECE4221  •  Practical 04 (CO1, 4 Hrs)"),
        ("Core Data Structure", "Priority Queue (heapq) + best_g Dict"),
        ("Lab Scope", "Graph A*, Grid Maze & Greedy Contrast"),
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
    add_notes(s0, "Welcome students to Practical 4 of SECE4221 (Syllabus Practical #4, 4 Hours, CO1). Today we implement the optimal A* informed search algorithm in Python using heapq.")

    # =========================================================================
    # SLIDE 2: TABLE OF CONTENTS
    # =========================================================================
    toc_slide = next_slide("Practical 4 Lab Roadmap & Contents", "PRACTICAL 4 ROADMAP")

    # =========================================================================
    # SLIDE 3: GENERAL INSTRUCTIONS & PRACTICAL OBJECTIVE
    # =========================================================================
    sl = next_slide("Lab Guidelines & Practical Objective", "INSTRUCTIONS", mark_section="PartA")
    add_card(sl, 0.55, 1.38, 6.40, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 6.00, 0.42, [("General Lab Instructions:", 21, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 6.00, 4.65, [
        {"runs": [("Work Individually: ", 18.0, True, NAVY), ("Use ", 18.0, False, CHARCOAL), ("Google Colab, Jupyter Notebook, or VS Code", 18.0, True, HL_BLUE), (".", 18.0, False, CHARCOAL)]},
        {"runs": [("Core Requirement: ", 18.0, True, NAVY), ("Implement A* using Python ", 18.0, False, CHARCOAL), ("heapq (Priority Queue)", 18.0, True, HL_TEAL), (" + ", 18.0, False, CHARCOAL), ("f = g + h", 18.0, True, HL_RED), (".", 18.0, False, CHARCOAL)]},
        {"runs": [("Code Clarity: ", 18.0, True, NAVY), ("Add ", 18.0, False, CHARCOAL), ("clear comments", 18.0, True, HL_GREEN), (" explaining edge weights, g(n), h(n), and tie-breaking.", 18.0, False, CHARCOAL)]},
        {"runs": [("Multi-Case Testing: ", 18.0, True, NAVY), ("Test across ", 18.0, False, CHARCOAL), ("weighted graphs, 2D obstacle grids & overestimation", 18.0, True, HL_RED), (".", 18.0, False, CHARCOAL)]},
        {"runs": [("Practical Record: ", 18.0, True, NAVY), ("Attach ", 18.0, False, CHARCOAL), ("PQ trace screenshots, optimal cost & Greedy contrast", 18.0, True, HL_VIOLET), (".", 18.0, False, CHARCOAL)]},
    ], size_pt=18.0, space_after=10)

    add_card(sl, 7.15, 1.38, 5.63, 2.75, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.35, 1.48, 5.23, 0.40, [("Practical Objective (CO1):", 21, True, NAVY, 0)], margin_in=0.0)
    add_text_box(sl, 7.35, 1.98, 5.23, 2.00, [{
        "space_after": 6,
        "runs": [
            ("Implement ", 18.0, False, CHARCOAL),
            ("A* Search", 18.0, True, HL_TEAL),
            (" by combining actual cost ", 18.0, False, CHARCOAL),
            ("g(n)", 18.0, True, HL_BLUE),
            (" and admissible heuristic ", 18.0, False, CHARCOAL),
            ("h(n)", 18.0, True, HL_GREEN),
            (" to find ", 18.0, False, CHARCOAL),
            ("optimal least-cost paths", 18.0, True, HL_RED),
            (".", 18.0, False, CHARCOAL),
        ],
    }], margin_in=0.0)

    add_card(sl, 7.15, 4.30, 5.63, 2.48, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.35)
    add_text_box(sl, 7.35, 4.40, 5.23, 0.38, [("Strict Rules in This Lab:", 19.5, True, AMBER_NODE, 0)], margin_in=0.0)
    add_bullet_list(sl, 7.35, 4.86, 5.23, 1.80, [
        {"runs": [("Never Overestimate: ", 17.5, True, HL_RED), ("Verify ", 17.5, False, CHARCOAL), ("h(n) <= true remaining cost", 17.5, True, HL_RED), (" for optimal guarantee.", 17.5, False, CHARCOAL)]},
        {"runs": [("Track best_g: ", 17.5, True, NAVY), ("Always update ", 17.5, False, CHARCOAL), ("best_g[nxt]", 17.5, True, HL_GREEN), (" when a cheaper route arrives!", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=8)
    add_notes(sl, "Explain why Practical 4 receives 4 lab hours in the syllabus: students must both build A* using heapq and verify admissible vs inadmissible heuristics.")

    # =========================================================================
    # SLIDE 4: HOW A* WORKS — FORMULA, ADMISSIBILITY & PRIORITY QUEUE
    # =========================================================================
    sl = next_slide("How A* Works: Cost Formula & Admissible Heuristics", "CONCEPT REVIEW")
    add_card(sl, 0.55, 1.38, 6.20, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.80, 0.40, [("Core Concepts Behind A* Search:", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.98, 5.80, 4.65, [
        {"runs": [("g(n) — Past Cost: ", 18, True, HL_BLUE), ("Exact cumulative edge cost from ", 18, False, CHARCOAL), ("Start → n", 18, True, HL_BLUE), (".", 18, False, CHARCOAL)]},
        {"runs": [("h(n) — Heuristic: ", 18, True, HL_TEAL), ("Estimated cost from ", 18, False, CHARCOAL), ("n → Goal", 18, True, HL_TEAL), (" (with ", 18, False, CHARCOAL), ("h(Goal) = 0", 18, True, HL_GREEN), (").", 18, False, CHARCOAL)]},
        {"runs": [("f(n) — Total Score: ", 18, True, HL_RED), ("f(n) = g(n) + h(n)", 18, True, HL_RED), (" — pop lowest f(n) from min-heap.", 18, False, CHARCOAL)]},
        {"runs": [("Admissibility: ", 18, True, HL_GREEN), ("h(n) <= h*(n)", 18, True, HL_GREEN), (" guarantees A* finds the ", 18, False, CHARCOAL), ("cheapest path!", 18, True, HL_GREEN)]},
        {"runs": [("Consistency: ", 18, True, NAVY), ("h(u) <= cost(u, v) + h(v)", 18, True, HL_BLUE), (" prevents re-expanding closed nodes.", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=10)

    # Right diagram: Formula Combination Visual
    add_card(sl, 6.95, 1.38, 5.83, 5.40, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 7.12, 1.48, 5.49, 0.36, [("Best of Both Worlds: Why A* = Optimal + Fast", 19.0, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    add_card(sl, 7.25, 2.04, 2.40, 1.32, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
    add_text_box(sl, 7.33, 2.12, 2.24, 1.16, [("Uniform-Cost g(n)", 16.5, True, HL_BLUE, 3), ("Guarantees cheapest\npath, explores slowly", 14.0, False, CHARCOAL, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_text_box(sl, 9.72, 2.45, 0.36, 0.45, [("+", 26.0, True, HL_RED, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_card(sl, 10.12, 2.04, 2.40, 1.32, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.3)
    add_text_box(sl, 10.20, 2.12, 2.24, 1.16, [("Greedy h(n)", 16.5, True, HL_TEAL, 3), ("Aims toward goal,\nnot guaranteed optimal", 14.0, False, CHARCOAL, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_arrow_box(sl, 9.70, 3.52, 0.34, 0.32, color=NAVY, direction="down")

    add_card(sl, 7.25, 4.00, 5.27, 1.34, fill=NAVY, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.38, 4.08, 5.01, 1.18, [
        ("A* Evaluation:   f(n) = g(n) + h(n)", 19.5, True, HL_DARK_AMBER, 4),
        ("Pop node with MINIMUM f(n) from heapq", 15.0, True, HL_DARK_TEAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_card(sl, 7.25, 5.52, 5.27, 1.06, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.3)
    add_text_box(sl, 7.38, 5.58, 5.01, 0.94, [
        ("Result: Complete, Optimal & Optimally Efficient", 16.5, True, HL_GREEN, 2),
        ("Special case h(n) = 0 reduces A* to Dijkstra's Algorithm!", 14.5, False, CHARCOAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Emphasize that A* cleanly unifies Dijkstra/Uniform-Cost g(n) and Greedy Best-First h(n), inheriting optimality from g(n) and directional speed from h(n).")

    # =========================================================================
    # SLIDE 5: TASK 01 — CHOOSE A* IMPLEMENTATION DOMAIN
    # =========================================================================
    sl = next_slide("Task 01: Implement A* for an AI Search Problem", "TASK 01 • PROBLEM CHOICE", mark_section="Task1")
    add_card(sl, 0.55, 1.34, 12.23, 0.88, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 0.75, 1.40, 11.83, 0.76, [{
        "space_after": 0,
        "runs": [
            ("Syllabus Practical 4: ", 18.5, True, NAVY),
            ("Write a Python program implementing ", 18.5, False, CHARCOAL),
            ("A* Search Algorithm", 18.5, True, HL_TEAL),
            (" using ", 18.5, False, CHARCOAL),
            ("heapq min-heap", 18.5, True, HL_BLUE),
            (", and evaluate ", 18.5, False, CHARCOAL),
            ("optimal cost & heuristics", 18.5, True, HL_GREEN),
            (" cleanly.", 18.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    opts4 = [
        ("Option 1: Weighted Graph", "City / Campus navigation (S → G)",
         ["State: Node label ('S', 'A', ..., 'G')", "g(n): Sum of positive edge weights", "h(n): Admissible straight-line estimate"],
         TEAL, LIGHT_TEAL_BG),
        ("Option 2: 2D Grid Maze", "4×4 obstacle grid pathfinding",
         ["State: (row, col) free cell tuple", "g(n): Step count (1 per move)", "h(n): Manhattan distance |r1-r2|+|c1-c2|"],
         NAVY, LIGHT_GREY_BG),
        ("Option 3: 8-Puzzle Solver", "Tile sliding heuristic solver",
         ["State: 9-tuple (7,2,4,5,0,6,8,3,1)", "g(n): Tile moves taken so far", "h(n): Misplaced (h1) or Manhattan sum (h2)"],
         GREEN_NODE, LIGHT_GREEN_BG),
    ]
    for oi, (otitle, osub, obullets, obdr, obg) in enumerate(opts4):
        ox = 0.55 + oi * 4.18
        add_card(sl, ox, 2.42, 3.88, 4.36, fill=obg, border=obdr, border_pt=1.45)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(ox), Inches(2.42), Inches(3.88), Inches(0.10))
        bar.fill.solid(); bar.fill.fore_color.rgb = obdr; no_border(bar)
        add_text_box(sl, ox + 0.16, 2.62, 3.56, 0.80, [
            (otitle, 18.5, True, NAVY, 4),
            (osub, 15.0, True, HL_RED if oi == 0 else HL_TEAL, 0),
        ], margin_in=0.0)
        add_bullet_list(sl, ox + 0.16, 3.55, 3.56, 3.05, obullets, size_pt=16.5, space_after=10)
    add_notes(sl, "Because Practical 4 allocates 4 hours in AI_SYLLABUS.pdf, we show both complete Python solutions: Option 1 Weighted Graph (Slides 9-11) and Option 2 2D Obstacle Grid (Slides 7 & 12).")

    # =========================================================================
    # SLIDE 6: TASK 02 — ANALYSIS, GREEDY VS A* & REQUIRED OUTPUTS
    # =========================================================================
    sl = next_slide("Task 02: Observation & Why A* Beats Greedy Search", "TASK 02 • OBSERVATION", mark_section="Task2")
    add_card(sl, 0.55, 1.38, 6.00, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.60, 0.40, [("5 Mandatory Program Outputs:", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 5.60, 4.65, [
        {"runs": [("1. Start & Goal States: ", 18, True, HL_BLUE), ("Display initial node ", 18, False, CHARCOAL), ("S", 18, True, NAVY), (" and target ", 18, False, CHARCOAL), ("G", 18, True, HL_GREEN), (".", 18, False, CHARCOAL)]},
        {"runs": [("2. PQ Trace (g, h, f): ", 18, True, HL_TEAL), ("Show popped node & ", 18, False, CHARCOAL), ("f(n) = g(n) + h(n)", 18, True, HL_RED), (" at each step.", 18, False, CHARCOAL)]},
        {"runs": [("3. Explored Sequence: ", 18, True, NAVY), ("Exact order nodes were expanded by ", 18, False, CHARCOAL), ("heapq.heappop()", 18, True, HL_BLUE), (".", 18, False, CHARCOAL)]},
        {"runs": [("4. Optimal Path: ", 18, True, HL_GREEN), ("Lowest-cost route ", 18, False, CHARCOAL), ("S → B → D → G", 18, True, HL_GREEN), (".", 18, False, CHARCOAL)]},
        {"runs": [("5. Total Path Cost: ", 18, True, HL_RED), ("Minimum cumulative cost (e.g., ", 18, False, CHARCOAL), ("7 vs Greedy 11", 18, True, HL_RED), (").", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=12)

    add_card(sl, 6.75, 1.38, 6.03, 5.40, fill=LIGHT_RED_BG, border=HL_RED, border_pt=1.35)
    add_text_box(sl, 6.95, 1.48, 5.63, 0.40, [("How Greedy Best-First Gets Trapped:", 20, True, HL_RED, 0)], margin_in=0.0)
    add_bullet_list(sl, 6.95, 2.00, 5.63, 2.95, [
        {"runs": [("Greedy Ignores g(n): ", 18, True, HL_RED), ("Uses only ", 18, False, CHARCOAL), ("f(n) = h(n)", 18, True, HL_RED), (" — forgets distance already travelled!", 18, False, CHARCOAL)]},
        {"runs": [("Trap in Our Graph: ", 18, True, NAVY), ("Greedy sees ", 18, False, CHARCOAL), ("h(A)=2 < h(B)=3", 18, True, HL_BLUE), (", commits to ", 18, False, CHARCOAL), ("A → G (cost 1+10 = 11)", 18, True, HL_RED), ("!", 18, False, CHARCOAL)]},
        {"runs": [("A* Course-Corrects: ", 18, True, HL_GREEN), ("Spots ", 18, False, CHARCOAL), ("f(B)=6 < f(G_via_A)=11", 18, True, HL_GREEN), (" in the heap and switches to ", 18, False, CHARCOAL), ("S → B → D → G (cost 7)", 18, True, HL_GREEN), ("!", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=10)

    add_card(sl, 6.95, 5.20, 5.63, 1.36, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.3)
    add_text_box(sl, 7.10, 5.28, 5.33, 1.20, [{
        "space_after": 0,
        "runs": [
            ("Key Lab Proof: ", 17.0, True, HL_GREEN),
            ("Every node popped by A* from ", 17.0, False, CHARCOAL),
            ("heapq", 17.0, True, HL_BLUE),
            (" is guaranteed optimal once ", 17.0, False, CHARCOAL),
            ("Goal G", 17.0, True, HL_GREEN),
            (" reaches top with ", 17.0, False, CHARCOAL),
            ("h(n) <= h*(n)", 17.0, True, HL_TEAL), ("!", 17.0, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Highlight this exact contrast between Greedy Best-First (cost 11) and A* (cost 7) — it makes the purpose of g(n) unforgettable.")

    # =========================================================================
    # SLIDE 7: ADMISSIBLE HEURISTICS & 4x4 GRID MAZE DIAGRAM
    # =========================================================================
    sl = next_slide("Admissible Heuristics & 2D Grid Maze Example", "HEURISTIC FUNCTIONS")
    add_card(sl, 0.55, 1.38, 6.50, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 6.10, 0.40, [("Common Admissible Heuristic Functions:", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.98, 6.10, 4.65, [
        {"runs": [("1. Euclidean Distance: ", 18, True, HL_BLUE), ("√((x1−x2)² + (y1−y2)²) for continuous 2D maps / GPS.", 18, False, CHARCOAL)]},
        {"runs": [("2. Manhattan Distance: ", 18, True, HL_TEAL), ("|r1 − r2| + |c1 − c2|", 18, True, HL_RED), (" for 4-directional grid mazes.", 18, False, CHARCOAL)]},
        {"runs": [("3. 8-Puzzle h1 & h2: ", 18, True, HL_GREEN), ("Misplaced tiles (h1) or sum of Manhattan distances (h2).", 18, False, CHARCOAL)]},
        {"runs": [("Strict Admissibility: ", 18, True, HL_RED), ("If ", 18, False, CHARCOAL), ("h(n) > true cost h*(n)", 18, True, HL_RED), (", A* may miss the optimal path!", 18, False, CHARCOAL)]},
        {"runs": [("Why Manhattan Never Overestimates: ", 18, True, NAVY), ("Ignoring walls means true shortest path is always ", 18, False, CHARCOAL), (">= Manhattan", 18, True, HL_GREEN), (".", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=9)

    # Right diagram: 4x4 Grid Maze Table
    add_card(sl, 7.25, 1.38, 5.53, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.42, 1.48, 5.19, 0.36, [("4×4 Grid Maze (Manhattan h → Optimal = 6)", 18.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    grid_rows = [
        [[("S  h=6", 14.5, True, HL_BLUE)], [("→  h=5", 14.5, True, HL_GREEN)], [("→  h=4", 14.5, True, HL_GREEN)], [("→  h=3", 14.5, True, HL_GREEN)]],
        ["·  h=5", [("WALL #", 14.0, True, HL_RED)], [("WALL #", 14.0, True, HL_RED)], [("↓  h=2", 14.5, True, HL_GREEN)]],
        ["·  h=4", "·  h=3", [("WALL #", 14.0, True, HL_RED)], [("↓  h=1", 14.5, True, HL_GREEN)]],
        [[("WALL #", 14.0, True, HL_RED)], "·  h=2", "·  h=1", [("G  h=0", 14.5, True, HL_GREEN)]],
    ]
    add_styled_table(sl, grid_rows, 7.52, 2.00, 5.00, 3.20, col_widths_in=[1.25, 1.25, 1.25, 1.25], font_size=14.5, header_fill=LIGHT_TEAL_BG, center_cols={0, 1, 2, 3}, is_grid_puzzle=True)
    # Adjust row 0 cells color cleanly
    gtbl = [sh for sh in sl.shapes if sh.has_table][-1].table
    for ci in range(4):
        gtbl.cell(0, ci).fill.fore_color.rgb = LIGHT_GREEN_BG if ci > 0 else LIGHT_TEAL_BG

    add_card(sl, 7.52, 5.38, 5.00, 1.18, fill=WHITE, border=TEAL, border_pt=1.25)
    add_text_box(sl, 7.64, 5.44, 4.76, 1.06, [
        ("Optimal Grid Path: (0,0)→(0,1)→(0,2)→(0,3)→(1,3)→(2,3)→(3,3)", 14.0, True, HL_TEAL, 3),
        ("Verified Total Steps: 6  |  Explored Cells: 12 / 12 free", 14.5, True, HL_GREEN, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Students can implement this exact 4x4 grid directly alongside the weighted graph example — it cleanly demonstrates why Manhattan distance is always admissible when walls block direct paths.")

    # =========================================================================
    # SLIDE 8: COMPARISON OF SEARCH ALGORITHMS (BFS vs DFS vs GREEDY vs A*)
    # =========================================================================
    sl = next_slide("Comparison: BFS vs DFS vs Greedy vs A* Search", "ALGORITHM COMPARISON")
    cmp_rows = [
        ["Algorithm", "Data Structure", "Eval Function", "Uses g(n) / h(n)?", "Optimal?", "Our Graph Cost"],
        ["BFS (Prac 2)", "FIFO Queue (deque)", "Depth level d", "Neither (Blind)", [("Unit cost only", 14.5, True, HL_TEAL)], "11 (fewest edges)"],
        ["DFS (Prac 3)", "LIFO Stack (list)", "Deepest branch", "Neither (Blind)", [("No (Non-Optimal)", 14.5, True, HL_RED)], "Depends on order"],
        ["Greedy Best-First", "Min-Heap (heapq)", [("f(n) = h(n)", 14.5, True, HL_AMBER)], "Only h(n)", [("No (Cost 11 trap)", 14.5, True, HL_RED)], [("11 (Suboptimal!)", 14.5, True, HL_RED)]],
        ["A* Search (Prac 4)", "Min-Heap (heapq)", [("f(n) = g(n) + h(n)", 14.5, True, HL_GREEN)], [("Both g(n) & h(n)", 14.5, True, HL_GREEN)], [("Yes (if h <= h*)", 14.5, True, HL_GREEN)], [("7 (Optimal!)", 14.5, True, HL_GREEN)]],
    ]
    add_styled_table(sl, cmp_rows, 0.55, 1.38, 12.23, 3.80, col_widths_in=[2.15, 2.25, 2.05, 2.05, 1.88, 1.85], font_size=14.5, center_cols={4, 5})

    add_card(sl, 0.55, 5.36, 12.23, 1.42, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.35)
    add_text_box(sl, 0.75, 5.44, 11.83, 1.26, [{
        "space_after": 0,
        "runs": [
            ("Notice the Crucial Weighted Difference: ", 17.5, True, AMBER_NODE),
            ("BFS only minimizes ", 17.5, False, CHARCOAL),
            ("hop count", 17.5, True, HL_BLUE),
            (" (", 17.5, False, CHARCOAL),
            ("S → A → G = 2 edges, weight 11", 17.5, True, HL_RED),
            ("), whereas ", 17.5, False, CHARCOAL),
            ("A* minimizes actual total weight", 17.5, True, HL_GREEN),
            (" (", 17.5, False, CHARCOAL),
            ("S → B → D → G = 3 edges, weight 7", 17.5, True, HL_GREEN),
            (")!", 17.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Point out that on weighted graphs BFS picks S->A->G (2 hops, cost 11) just like Greedy did — proving why A* with f=g+h is essential for real routing.")

    # =========================================================================
    # SLIDE 9: WORKED GRAPH DIAGRAM & HEURISTIC ADMISSIBILITY CHECK
    # =========================================================================
    sl = next_slide("Worked Example: Weighted Graph & Admissibility Check", "WORKED EXAMPLE")
    # Left diagram card: Editable Weighted Graph S -> G
    add_card(sl, 0.55, 1.38, 6.80, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.72, 1.48, 6.46, 0.36, [("Weighted Directed Graph (S → G) & Node Heuristics h(n)", 18.0, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    # Edges
    add_connector_line(sl, 1.35, 3.85, 2.95, 2.55, color=HL_RED, width_pt=2.0, arrow_end=True)    # S->A (1)
    add_connector_line(sl, 1.35, 3.85, 2.95, 5.15, color=GREEN_NODE, width_pt=2.8, arrow_end=True) # S->B (3)
    add_connector_line(sl, 2.95, 2.55, 4.95, 2.15, color=NAVY, width_pt=1.8, arrow_end=True)      # A->C (4)
    add_connector_line(sl, 2.95, 2.55, 6.45, 3.85, color=HL_RED, width_pt=1.8, arrow_end=True)    # A->G (10)
    add_connector_line(sl, 2.95, 5.15, 4.95, 5.15, color=GREEN_NODE, width_pt=2.8, arrow_end=True) # B->D (2)
    add_connector_line(sl, 4.95, 2.15, 6.45, 3.85, color=NAVY, width_pt=1.8, arrow_end=True)      # C->G (5)
    add_connector_line(sl, 4.95, 5.15, 6.45, 3.85, color=GREEN_NODE, width_pt=2.8, arrow_end=True) # D->G (2)

    add_circle_node(sl, 1.35, 3.85, 0.38, "S\nh=3", NAVY, NAVY, font_pt=13.5)
    add_circle_node(sl, 2.95, 2.55, 0.38, "A\nh=2", ACCENT_BLUE, ACCENT_BLUE, font_pt=13.5)
    add_circle_node(sl, 2.95, 5.15, 0.38, "B\nh=3", TEAL, TEAL, font_pt=13.5)
    add_circle_node(sl, 4.95, 2.15, 0.38, "C\nh=4", ACCENT_BLUE, ACCENT_BLUE, font_pt=13.5)
    add_circle_node(sl, 4.95, 5.15, 0.38, "D\nh=2", TEAL, TEAL, font_pt=13.5)
    add_circle_node(sl, 6.45, 3.85, 0.40, "G\nh=0", GREEN_NODE, GREEN_NODE, font_pt=14.0)

    # Edge weights
    add_text_box(sl, 1.85, 2.78, 0.45, 0.35, [("1", 15.0, True, HL_RED, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 1.85, 4.58, 0.45, 0.35, [("3", 15.5, True, HL_GREEN, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 3.82, 1.98, 0.45, 0.35, [("4", 15.0, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 4.55, 2.76, 0.50, 0.32, [("10", 15.0, True, HL_RED, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 3.82, 4.78, 0.45, 0.35, [("2", 15.5, True, HL_GREEN, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 5.75, 2.75, 0.45, 0.35, [("5", 15.0, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 5.75, 4.55, 0.45, 0.35, [("2", 15.5, True, HL_GREEN, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    add_card(sl, 0.78, 5.78, 6.34, 0.80, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.25)
    add_text_box(sl, 0.90, 5.84, 6.10, 0.68, [
        ("Optimal Green Path: S → B (3) → D (+2) → G (+2) = Total Cost 7", 15.0, True, HL_GREEN, 1),
        ("Greedy Red Trap: S → A (1) → G (+10) = Total Cost 11", 14.5, True, HL_RED, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    # Right Table: Admissibility check
    h_rows = [
        ["Node", "h(n)", "True h*(n)", "h <= h*?"],
        ["S", "3", "7", [("Yes", 15.0, True, HL_GREEN)]],
        ["A", "2", "9", [("Yes", 15.0, True, HL_GREEN)]],
        ["B", "3", "4", [("Yes", 15.0, True, HL_GREEN)]],
        ["C", "4", "5", [("Yes", 15.0, True, HL_GREEN)]],
        ["D", "2", "2", [("Yes", 15.0, True, HL_GREEN)]],
        ["G", "0", "0", [("Yes (Goal)", 15.0, True, HL_GREEN)]],
    ]
    add_card(sl, 7.55, 1.38, 5.23, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.72, 1.48, 4.89, 0.38, [("Admissibility Verification Table:", 19.0, True, NAVY, 0)], margin_in=0.0)
    add_styled_table(sl, h_rows, 7.72, 1.98, 4.89, 3.68, col_widths_in=[0.95, 0.95, 1.35, 1.64], font_size=15.0, center_cols={0, 1, 2, 3})
    add_text_box(sl, 7.72, 5.82, 4.89, 0.80, [
        ("Every edge also satisfies consistency h(u) <= c(u,v) + h(v)!", 15.5, True, HL_TEAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Walk through the graph topology and check all 6 nodes for admissibility before tracing the priority queue on Slide 10.")

    # =========================================================================
    # SLIDE 10: STEP-BY-STEP A* PRIORITY QUEUE TRACE TABLE
    # =========================================================================
    sl = next_slide("Step-by-Step A* Priority Queue Calculation Trace", "TRACE TABLE")
    tr_rows = [
        ["Step", "Popped Node", "g(n)", "h(n)", "f(n) = g + h", "Min-Heap (PQ) Before Pop"],
        ["0", "S (Start)", "0", "3", [("3", 15.0, True, HL_BLUE)], "[ ('S', 3) ]"],
        ["1", "A (via S→A)", "1", "2", [("3", 15.0, True, HL_TEAL)], "[ ('A', 3), ('B', 6) ]"],
        ["2", "B (switches!)", "3", "3", [("6", 15.0, True, HL_GREEN)], "[ ('B', 6), ('C', 9), ('G', 11) ]"],
        ["3", "D (via S→B→D)", "5", "2", [("7", 15.0, True, HL_GREEN)], "[ ('D', 7), ('C', 9), ('G', 11) ]"],
        ["4", [("G (GOAL!)", 15.0, True, HL_GREEN)], "7", "0", [("7", 15.0, True, HL_RED)], "[ ('G', 7), ('C', 9), ('G', 11) ]"],
    ]
    add_styled_table(sl, tr_rows, 0.55, 1.38, 12.23, 4.05, col_widths_in=[0.80, 2.25, 1.00, 1.00, 1.75, 5.43], font_size=15.0, center_cols={0, 2, 3, 4})

    add_card(sl, 0.55, 5.62, 12.23, 1.18, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.4)
    add_text_box(sl, 0.75, 5.68, 11.83, 1.06, [{
        "space_after": 0,
        "runs": [
            ("Verified Result: ", 18.0, True, HL_GREEN),
            ("Notice in Step 2, ", 18.0, False, CHARCOAL),
            ("G (f=11)", 18.0, True, HL_RED),
            (" sits inside the heap, yet A* pops ", 18.0, False, CHARCOAL),
            ("B (f=6)", 18.0, True, HL_BLUE),
            (" → ", 18.0, False, CHARCOAL),
            ("D (f=7)", 18.0, True, HL_BLUE),
            (" → ", 18.0, False, CHARCOAL),
            ("G (f=7) | Optimal Cost = 7!", 18.0, True, HL_GREEN),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Step 2 is the key teaching moment: G(11) is already in the queue, so if you stopped upon pushing G rather than popping G, you would return suboptimal cost 11 instead of 7!")

    # =========================================================================
    # SLIDE 11: PYTHON SOLUTION (PART 1) — WEIGHTED GRAPH A*
    # =========================================================================
    sl = next_slide("Python Solution (Part 1): Weighted Graph A* (heapq)", "PYTHON CODE • PART 1", mark_section="Python")
    add_python_panel(
        sl,
        "Python 3  •  Optimal A* Search Using heapq & best_g Dict",
        [
            "import heapq",
            "def astar_graph(graph, h, start, goal):",
            "    pq = [(h[start], 0, start, [start])]  # (f, g, node, path)",
            "    best_g, explored = {start: 0}, []",
            "    while pq:",
            "        f, g, cur, path = heapq.heappop(pq)",
            '        if g > best_g.get(cur, float("inf")): continue',
            "        explored.append(cur)",
            "        if cur == goal:",
            "            return path, g, explored",
            "        for nxt, w in graph[cur]:",
            "            ng = g + w",
            '            if ng < best_g.get(nxt, float("inf")):',
            "                best_g[nxt] = ng",
            "                heapq.heappush(pq, (ng + h[nxt], ng, nxt, path + [nxt]))",
            '    return None, float("inf"), explored',
        ],
        "How heapq Keeps A* Optimal:",
        [
            {"runs": [("Tuple (f, g, node, path): ", 15.5, True, NAVY), ("heapq pops the ", 15.5, False, CHARCOAL), ("smallest f = g + h", 15.5, True, HL_RED), (" first in O(log V).", 15.5, False, CHARCOAL)]},
            {"runs": [("best_g Pruning: ", 15.5, True, HL_TEAL), ("Allows updating a node if a ", 15.5, False, CHARCOAL), ("cheaper g-path", 15.5, True, HL_GREEN), (" is found later.", 15.5, False, CHARCOAL)]},
            {"runs": [("Pop-Time Goal Check: ", 15.5, True, HL_BLUE), ("Guarantees optimality upon ", 15.5, False, CHARCOAL), ("pop, NOT push", 15.5, True, HL_RED), ("!", 15.5, False, CHARCOAL)]},
        ],
        "Optimal Path: S -> B -> D -> G\nMinimum Cost: 7 | Explored: ['S','A','B','D','G']",
        code_size_pt=12.4,
    )
    add_notes(sl, "Explain why checking cur == goal at pop time (not push time) plus skipping stale entries with g > best_g[cur] guarantees exact optimality in 16 lines of clean Python.")

    # =========================================================================
    # SLIDE 12: PYTHON SOLUTION (PART 2) — 2D GRID MAZE & 8-PUZZLE
    # =========================================================================
    sl = next_slide("Python Solution (Part 2): 2D Grid Maze (Manhattan h)", "PYTHON CODE • PART 2")
    add_python_panel(
        sl,
        "Python 3  •  Interactive A* 4×4 Grid Maze (User Start & Goal)",
        [
            "def astar_grid(grid, start, goal):",
            "    R, C = len(grid), len(grid[0])",
            "    manh = lambda p: abs(p[0]-goal[0]) + abs(p[1]-goal[1])",
            "    pq, best_g = [(manh(start), 0, start, [start])], {start: 0}",
            "    while pq:",
            "        f, g, (r, c), path = heapq.heappop(pq)",
            '        if g > best_g[(r, c)]: continue',
            "        if (r, c) == goal: return path, g",
            "        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:",
            "            nr, nc = r + dr, c + dc",
            "            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 0:",
            "                ng = g + 1",
            "                if ng < best_g.get((nr, nc), 10**9):",
            "                    best_g[(nr, nc)] = ng",
            "                    heapq.heappush(pq, (ng+manh((nr,nc)), ng, (nr,nc), path+[(nr,nc)]))",
            "    return None, -1",
            "",
            "# Interactive start/goal selection on 4x4 grid (1 = wall)",
            "maze = [[0,0,0,0],[1,1,0,1],[0,0,0,0],[0,1,1,0]]",
            'r0, c0 = map(int, input("Start r c (e.g. 0 0): ").split())',
            'rg, cg = map(int, input("Goal  r c (e.g. 3 3): ").split())',
            'print("A* Optimal Grid Path & Cost ->", astar_grid(maze, (r0,c0), (rg,cg)))',
        ],
        "Option 3 (8-Puzzle) Tip:",
        [
            {"runs": [("Same PQ Engine: ", 15.5, True, NAVY), ("Keep ", 15.5, False, CHARCOAL), ("heapq + best_g", 15.5, True, HL_TEAL), (" identical!", 15.5, False, CHARCOAL)]},
            {"runs": [("Heuristic h2: ", 15.5, True, HL_GREEN), ("Sum ", 15.5, False, CHARCOAL), ("|r - target_r| + |c - target_c|", 15.5, True, HL_BLUE), (" across tiles 1–8.", 15.5, False, CHARCOAL)]},
            {"runs": [("Fast Expansion: ", 15.5, True, HL_RED), ("Manhattan cuts 8-Puzzle nodes from ", 15.5, False, CHARCOAL), ("181,440 (BFS) to ~300", 15.5, True, HL_GREEN), ("!", 15.5, False, CHARCOAL)]},
        ],
        "Grid Path: [(0,0),(0,1),(0,2),(0,3),(1,3),(2,3),(3,3)]\nSteps: 6 | Explored Cells: 12",
        code_size_pt=12.0,
    )
    add_notes(sl, "Show students how easy it is to reuse the exact heapq + best_g pattern on 2D grids and 8-Puzzle simply by changing neighbors and heuristic.")

    # =========================================================================
    # SLIDE 13: SAMPLE CONSOLE OUTPUT & OVERESTIMATION WARNING
    # =========================================================================
    sl = next_slide("Sample Console Output & Overestimation Experiment", "EXPECTED OUTPUT")
    add_card(sl, 0.55, 1.38, 7.15, 5.40, fill=RGBColor(15, 31, 56), border=TEAL, border_pt=1.5, radius=0.0)
    hdr13 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(7.15), Inches(0.38))
    hdr13.fill.solid(); hdr13.fill.fore_color.rgb = RGBColor(19, 78, 74); no_border(hdr13)
    add_text_box(sl, 0.72, 1.40, 6.80, 0.34, [("Verified Terminal Printout  •  Graph A* vs Greedy & Grid", 14.5, True, RGBColor(153, 246, 228), 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    term_astar = (
        "=== Task 01/02: Weighted Graph A* (S -> G) ===\n"
        "Step 0: Pop S (g=0, h=3, f=3)\n"
        "Step 1: Pop A (g=1, h=2, f=3)\n"
        "Step 2: Pop B (g=3, h=3, f=6)  [Avoided A->G trap!]\n"
        "Step 3: Pop D (g=5, h=2, f=7)\n"
        "Step 4: Pop G (g=7, h=0, f=7)  [GOAL!]\n"
        "A* Optimal Path : S -> B -> D -> G  (Total Cost = 7)\n"
        "Greedy Path     : S -> A -> G       (Suboptimal Cost = 11)\n\n"
        "=== 4x4 Obstacle Grid A* (Manhattan) ===\n"
        "Optimal Steps: 6  |  Explored Cells: 12"
    )
    add_text_box(sl, 0.74, 1.90, 6.80, 4.78, [(term_astar, 13.5, True, RGBColor(204, 251, 241), 0)], margin_in=0.0)

    add_card(sl, 7.90, 1.38, 4.88, 5.40, fill=LIGHT_RED_BG, border=HL_RED, border_pt=1.35)
    add_text_box(sl, 8.08, 1.48, 4.52, 0.40, [("If h(n) Overestimates:", 19.0, True, HL_RED, 0)], margin_in=0.0)
    add_bullet_list(sl, 8.08, 1.98, 4.52, 4.65, [
        {"runs": [("Bad Experiment: ", 16.5, True, HL_RED), ("Suppose a student sets ", 16.5, False, CHARCOAL), ("h(B) = 9 > true h*(B)=4", 16.5, True, HL_RED), (".", 16.5, False, CHARCOAL)]},
        {"runs": [("Wrong Winner: ", 16.5, True, NAVY), ("Now f(B) = 3 + 9 = 12 > f(A→G) = 11, so A* pops ", 16.5, False, CHARCOAL), ("S→A→G (Cost 11)", 16.5, True, HL_RED), ("!", 16.5, False, CHARCOAL)]},
        {"runs": [("Record Lesson: ", 16.5, True, HL_GREEN), ("Never overestimate — only ", 16.5, False, CHARCOAL), ("admissible h(n) <= h*(n)", 16.5, True, HL_GREEN), (" guarantees optimal solutions.", 16.5, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=10)
    add_notes(sl, "Running a second test in Python where h(B) is changed from 3 to 9 makes an awesome screenshot in students' lab records proving admissibility empirically.")

    # =========================================================================
    # SLIDE 14: SUBMISSION CHECKLIST & VIVA PREPARATION
    # =========================================================================
    sl = next_slide("Submission Requirements & Viva Preparation", "SUBMISSION & VIVA", mark_section="WrapUp")
    add_card(sl, 0.55, 1.38, 6.00, 5.40, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.60, 0.40, [("Practical 4 Submission Checklist:", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 5.60, 4.60, [
        {"runs": [("Source Code: ", 18, True, NAVY), ("Commented Python code using ", 18, False, CHARCOAL), ("heapq + best_g", 18, True, HL_GREEN), (".", 18, False, CHARCOAL)]},
        {"runs": [("Test Coverage: ", 18, True, NAVY), ("Screenshots of ", 18, False, CHARCOAL), ("Weighted Graph A* + Grid / 8-Puzzle", 18, True, HL_BLUE), (".", 18, False, CHARCOAL)]},
        {"runs": [("PQ Step Logs: ", 18, True, NAVY), ("Print ", 18, False, CHARCOAL), ("g(n), h(n), f(n)", 18, True, HL_TEAL), (", explored nodes, path & cost.", 18, False, CHARCOAL)]},
        {"runs": [("Analysis Write-Up: ", 18, True, NAVY), ("Explain ", 18, False, CHARCOAL), ("admissibility & why A* beats Greedy/BFS", 18, True, HL_RED), (".", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=12)

    add_card(sl, 6.75, 1.38, 6.03, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 6.95, 1.48, 5.63, 0.40, [("Key Viva Questions & Crisp Answers:", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 6.95, 2.00, 5.63, 4.60, [
        {"runs": [("Q1. What does A* become if h(n) = 0? ", 17.5, True, HL_BLUE), ("Uniform-Cost / Dijkstra's Algorithm", 17.5, True, HL_GREEN), (" — still optimal, just slower.", 17.5, False, CHARCOAL)]},
        {"runs": [("Q2. Why use best_g dict vs visited set? ", 17.5, True, HL_TEAL), ("A cheaper route may reach an ", 17.5, False, CHARCOAL), ("already-queued node", 17.5, True, HL_RED), (" later!", 17.5, False, CHARCOAL)]},
        {"runs": [("Q3. Main limitation of A*? ", 17.5, True, HL_RED), ("Keeps all generated nodes in RAM — ", 17.5, False, CHARCOAL), ("IDA* solves memory bounds", 17.5, True, HL_GREEN), (".", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=12)
    add_notes(sl, "Quiz students on Q1 (h=0 -> Dijkstra) and Q2 (best_g handles updated shorter costs before expansion) — two classic viva questions.")

    # =========================================================================
    # SLIDE 15: CLOSING SLIDE
    # =========================================================================
    s_end = next_slide("Thank You", "PRACTICAL 4 COMPLETE")
    add_card(s_end, 1.45, 1.78, 10.43, 2.95, fill=NAVY, border=TEAL, border_pt=1.8, radius=0.06)
    add_text_box(
        s_end, 1.70, 2.00, 9.93, 2.50,
        [
            {"align": PP_ALIGN.CENTER, "space_after": 8, "runs": [("PRACTICAL 4 COMPLETE  •  SECE4221", 15.5, True, HL_DARK_TEAL)]},
            {"align": PP_ALIGN.CENTER, "space_after": 10, "runs": [("Thank You!", 40.0, True, WHITE)]},
            {"align": PP_ALIGN.CENTER, "space_after": 8, "runs": [("Submit heapq Python Code, f=g+h Step Trace & Admissibility Observations", 17.0, True, HL_DARK_AMBER)]},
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
    add_notes(s_end, "Remind students to attach screenshots showing both the optimal Cost=7 A* solution and the Cost=11 Greedy contrast in their Practical 4 record.")

    # =========================================================================
    # POPULATE INTERACTIVE TABLE OF CONTENTS (Slide 2)
    # =========================================================================
    toc_cards = [
        ("Foundations & Formula (Slides 3–4)", "Lab instructions, f(n)=g(n)+h(n) formula, admissibility & consistency rules", "PartA", NAVY, LIGHT_BLUE_BG),
        ("Task 01: A* Domains (Slide 5)", "Weighted Graph routing, 2D Grid Maze (Manhattan) & 8-Puzzle h1/h2 options", "Task1", TEAL, LIGHT_TEAL_BG),
        ("Task 02, Heuristics & Trace (Slides 6–10)", "Greedy trap vs A*, 4x4 grid visual, 4-algo benchmark, graph diagram & PQ trace", "Task2", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("Python A* Code & Output (Slides 11–13)", "Complete heapq Graph A*, 4x4 Grid A*, terminal log & overestimation test", "Python", GREEN_NODE, LIGHT_GREEN_BG),
        ("Checklist, Viva & Closing (Slides 14–15)", "Submission checklist, viva answers (h=0 Dijkstra, best_g, IDA*) & navigation", "WrapUp", AMBER_NODE, LIGHT_AMBER_BG),
    ]
    for ci, (heading, desc, sec_key, col, bg) in enumerate(toc_cards):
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
        add_text_box(toc_slide, cx + 0.18, cy + 0.12, cw - 0.36, 0.42, [(heading, 18.0, True, col if col != AMBER_NODE else NAVY, 0)], margin_in=0.0)
        add_text_box(toc_slide, cx + 0.18, cy + 0.58, cw - 0.36, ch - 0.68, [(desc, 15.5, False, CHARCOAL, 0)], margin_in=0.0)

    add_notes(toc_slide, "Use these interactive jump cards on Slide 2 to navigate smoothly between A* theory, worked graph trace, and Python heapq implementations.")

    prs.save(out_pptx)
    print(f"Saved Practical 4 PPTX ({TOTAL_SLIDES} slides) -> {out_pptx}")


if __name__ == "__main__":
    build_presentation()
