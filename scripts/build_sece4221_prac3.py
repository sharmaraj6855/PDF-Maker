#!/usr/bin/env python3
"""
Builds the interactive academic PowerPoint presentation for Practical 3 of
SECE4221 - Artificial Intelligence (from AI_SYLLABUS.pdf, Practical Sr. No 3):
  "PRAC-03: Implementation of Depth-First Search (DFS)"

Follows the exact format and visual standard of Practical 2 & GEMINI.md Rules 1-5,
reusing shared styling helpers from build_sece4221_prac1.py and build_sece4221_prac2.py.

Saves ONLY into:
  output/Practical/SECE4221_AI/Slides/PRAC-03 - Depth-First Search (DFS) - Slides.pptx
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
    out_pptx = os.path.join(out_dir, "PRAC-03 - Depth-First Search (DFS) - Slides.pptx")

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
                soelogo_path, watermark_faint, title_size=tsize, footer_tag="Practical 3",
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
                ("Practical 3: Depth-First Search (DFS)", 36, True, NAVY),
            ]},
            {"space_after": 6, "runs": [
                ("State-Space Search via ", 22, False, TEAL),
                ("LIFO Stack & Backtracking", 22, True, HL_TEAL),
                (", ", 22, False, TEAL),
                ("8-Puzzle & Water Jug Problems", 22, True, HL_BLUE),
                (" in Python", 22, False, TEAL),
            ]},
        ],
        margin_in=0.0,
    )

    info_cards = [
        ("Syllabus Ref", "SECE4221  •  Practical 03 (CO1, 2 Hrs)"),
        ("Core Data Structure", "LIFO Stack (list.pop) + Visited Set"),
        ("Lab Scope", "DFS Implementation + BFS Comparison"),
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
    add_notes(s0, "Welcome students to Practical 3 of SECE4221 (Syllabus Practical #3, CO1). Today we implement Depth-First Search using a LIFO stack and compare its path length and memory against Practical 2 BFS.")

    # =========================================================================
    # SLIDE 2: TABLE OF CONTENTS
    # =========================================================================
    toc_slide = next_slide("Practical 3 Lab Roadmap & Contents", "PRACTICAL 3 ROADMAP")

    # =========================================================================
    # SLIDE 3: GENERAL INSTRUCTIONS & PRACTICAL OBJECTIVE
    # =========================================================================
    sl = next_slide("Lab Guidelines & Practical Objective", "INSTRUCTIONS", mark_section="PartA")
    add_card(sl, 0.55, 1.38, 6.40, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 6.00, 0.42, [("General Lab Instructions:", 21, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 6.00, 4.65, [
        {"runs": [("Work Individually: ", 18.0, True, NAVY), ("Use ", 18.0, False, CHARCOAL), ("Google Colab, Jupyter Notebook, or VS Code", 18.0, True, HL_BLUE), (".", 18.0, False, CHARCOAL)]},
        {"runs": [("Core Requirement: ", 18.0, True, NAVY), ("Implement DFS using a ", 18.0, False, CHARCOAL), ("LIFO Stack (or Recursion)", 18.0, True, HL_TEAL), (" + ", 18.0, False, CHARCOAL), ("visited set", 18.0, True, HL_GREEN), (".", 18.0, False, CHARCOAL)]},
        {"runs": [("Code Clarity: ", 18.0, True, NAVY), ("Add ", 18.0, False, CHARCOAL), ("clear comments", 18.0, True, HL_GREEN), (" showing push, pop, and backtracking steps.", 18.0, False, CHARCOAL)]},
        {"runs": [("Multi-Case Testing: ", 18.0, True, NAVY), ("Run with ", 18.0, False, CHARCOAL), ("different initial states & jug scenarios", 18.0, True, HL_RED), (".", 18.0, False, CHARCOAL)]},
        {"runs": [("Practical Record: ", 18.0, True, NAVY), ("Attach ", 18.0, False, CHARCOAL), ("output screenshots and DFS vs BFS comparison", 18.0, True, HL_VIOLET), (".", 18.0, False, CHARCOAL)]},
    ], size_pt=18.0, space_after=10)

    add_card(sl, 7.15, 1.38, 5.63, 2.75, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.35, 1.48, 5.23, 0.40, [("Practical Objective (CO1):", 21, True, NAVY, 0)], margin_in=0.0)
    add_text_box(sl, 7.35, 1.98, 5.23, 2.00, [{
        "space_after": 6,
        "runs": [
            ("Understand and implement ", 18.0, False, CHARCOAL),
            ("Depth-First Search (DFS)", 18.0, True, HL_TEAL),
            (" to explore a state space deeply along branches with ", 18.0, False, CHARCOAL),
            ("backtracking & low memory", 18.0, True, HL_GREEN),
            (".", 18.0, False, CHARCOAL),
        ],
    }], margin_in=0.0)

    add_card(sl, 7.15, 4.30, 5.63, 2.48, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.35)
    add_text_box(sl, 7.35, 4.40, 5.23, 0.38, [("Strict Rules in This Lab:", 19.5, True, AMBER_NODE, 0)], margin_in=0.0)
    add_bullet_list(sl, 7.35, 4.86, 5.23, 1.80, [
        {"runs": [("No Hardcoding: ", 17.5, True, HL_RED), ("DFS must ", 17.5, False, CHARCOAL), ("discover states dynamically", 17.5, True, HL_RED), (" — never hardcode moves!", 17.5, False, CHARCOAL)]},
        {"runs": [("Prevent Loops: ", 17.5, True, NAVY), ("Always maintain a ", 17.5, False, CHARCOAL), ("visited set", 17.5, True, HL_GREEN), (" so cycles terminate safely.", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=8)
    add_notes(sl, "Connect this directly to Syllabus Practical #3 (CO1). Emphasize using a visited set so DFS does not cycle endlessly between Fill A and Empty A.")

    # =========================================================================
    # SLIDE 4: HOW DFS WORKS — LIFO STACK & DEEP-FIRST TREE
    # =========================================================================
    sl = next_slide("How DFS Works: LIFO Stack & Deep-First Backtracking", "CONCEPT REVIEW")
    add_card(sl, 0.55, 1.38, 6.20, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.80, 0.40, [("Core Components of DFS Algorithm:", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.98, 5.80, 4.65, [
        {"runs": [("LIFO Stack (list): ", 18, True, HL_TEAL), ("Most recently added state is popped first via ", 18, False, CHARCOAL), ("stack.pop()", 18, True, HL_BLUE), (".", 18, False, CHARCOAL)]},
        {"runs": [("Backtracking: ", 18, True, HL_BLUE), ("When a branch hits a dead end, pop back to try the next sibling.", 18, False, CHARCOAL)]},
        {"runs": [("Visited Set: ", 18, True, HL_GREEN), ("Essential to block repeated states & ", 18, False, CHARCOAL), ("infinite loops", 18, True, HL_RED), (".", 18, False, CHARCOAL)]},
        {"runs": [("Low Memory Advantage: ", 18, True, HL_GREEN), ("Space is only ", 18, False, CHARCOAL), ("O(b × m)", 18, True, HL_GREEN), (" (max depth m), vs BFS O(b^(d+1)).", 18, False, CHARCOAL)]},
        {"runs": [("Optimality Warning: ", 18, True, HL_RED), ("DFS is ", 18, False, CHARCOAL), ("NOT optimal", 18, True, HL_RED), (" — deep branches can find longer paths!", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=10)

    # Right diagram card: Deep-First DFS Tree (same clean tree as Module 2!)
    add_card(sl, 6.95, 1.38, 5.83, 5.40, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 7.12, 1.48, 5.49, 0.36, [("Deep-First DFS Search & Backtracking", 19.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    add_connector_line(sl, 10.22, 2.28, 8.92, 3.25, color=NAVY, width_pt=2.5, arrow_end=False)
    add_connector_line(sl, 10.22, 2.28, 11.52, 3.25, color=TEAL, width_pt=2.0, arrow_end=False)
    add_connector_line(sl, 8.92, 3.25, 8.26, 4.45, color=NAVY, width_pt=2.5, arrow_end=False)
    add_connector_line(sl, 8.92, 3.25, 9.56, 4.45, color=ACCENT_BLUE, width_pt=2.0, arrow_end=False)
    add_connector_line(sl, 11.52, 3.25, 10.88, 4.45, color=TEAL, width_pt=2.0, arrow_end=False)
    add_connector_line(sl, 11.52, 3.25, 12.18, 4.45, color=GREEN_NODE, width_pt=2.5, arrow_end=False)

    add_circle_node(sl, 10.22, 2.28, 0.33, "A", NAVY, NAVY)
    add_circle_node(sl, 8.92, 3.25, 0.33, "B", ACCENT_BLUE, ACCENT_BLUE)
    add_circle_node(sl, 11.52, 3.25, 0.33, "C", TEAL, TEAL)
    add_circle_node(sl, 8.26, 4.45, 0.31, "D", ACCENT_BLUE, ACCENT_BLUE)
    add_circle_node(sl, 9.56, 4.45, 0.31, "E", ACCENT_BLUE, ACCENT_BLUE)
    add_circle_node(sl, 10.88, 4.45, 0.31, "F", TEAL, TEAL)
    add_circle_node(sl, 12.18, 4.45, 0.33, "G", GREEN_NODE, GREEN_NODE)

    add_text_box(sl, 7.06, 2.08, 0.90, 0.36, [("Start (1)", 13.0, True, NAVY, 0)], margin_in=0.0)
    add_text_box(sl, 7.06, 3.05, 0.95, 0.36, [("Branch 1", 13.0, True, HL_BLUE, 0)], margin_in=0.0)
    add_text_box(sl, 7.06, 4.25, 0.90, 0.36, [("Leaf (D)", 13.0, True, HL_RED, 0)], margin_in=0.0)

    add_card(sl, 7.20, 5.15, 5.33, 1.42, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.3)
    add_text_box(sl, 7.34, 5.24, 5.05, 1.24, [
        {"space_after": 4, "runs": [("DFS Order: ", 16.5, True, NAVY), ("A → B → D → E → C → F → G", 16.5, True, HL_RED)]},
        {"space_after": 0, "runs": [("Backtrack: ", 16.0, True, AMBER_NODE), ("Dives to D first, backtracks to E, then C → F → G!", 16.0, False, CHARCOAL)]},
    ], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Contrast this tree directly with Practical 2 Slide 4: BFS visited B then C horizontally, whereas DFS plunges deep down A -> B -> D before backtracking.")

    # =========================================================================
    # SLIDE 5: TASK 01 — IMPLEMENT DFS FOR AN AI SEARCH PROBLEM
    # =========================================================================
    sl = next_slide("Task 01: Implement DFS for an AI Search Problem", "TASK 01 • PROBLEM CHOICE", mark_section="Task1")
    add_card(sl, 0.55, 1.34, 12.23, 0.88, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 0.75, 1.40, 11.83, 0.76, [{
        "space_after": 0,
        "runs": [
            ("Syllabus Practical 3: ", 18.5, True, NAVY),
            ("Write a Python program implementing ", 18.5, False, CHARCOAL),
            ("Depth-First Search (DFS)", 18.5, True, HL_TEAL),
            (" for ", 18.5, False, CHARCOAL),
            ("ANY ONE", 18.5, True, HL_RED),
            (" AI search problem below (", 18.5, False, CHARCOAL),
            ("Water Jug Scenarios 1–8", 18.5, True, HL_GREEN),
            (" & BFS comparison tested in Task 02).", 18.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    opts = [
        ("Option 1: 8-Puzzle Problem", "3×3 sliding tile grid (DFS + depth)",
         ["State: 9-tuple (7,2,4,5,0,6,8,3,1)", "Important: Track visited + max depth limit", "Goal: Reach target board without endless cycles"],
         NAVY, LIGHT_GREY_BG),
        ("Option 2: Water Jug (Main Lab)", "Two unmarked jugs + LIFO Stack",
         ["State: (Jug_A, Jug_B) integer tuple", "Ops: Same 6 Fill / Empty / Pour transitions", "Compare: DFS steps vs BFS optimal steps"],
         TEAL, LIGHT_TEAL_BG),
        ("Option 3: Maze / Graph Path", "Deep branch & backtracking demo",
         ["State: Node ID or (row, col) cell tuple", "Stack: Backtracks cleanly out of dead ends", "Ideal: Show path found vs unvisited nodes"],
         GREEN_NODE, LIGHT_GREEN_BG),
    ]
    for oi, (otitle, osub, obullets, obdr, obg) in enumerate(opts):
        ox = 0.55 + oi * 4.18
        add_card(sl, ox, 2.42, 3.88, 4.36, fill=obg, border=obdr, border_pt=1.45)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(ox), Inches(2.42), Inches(3.88), Inches(0.10))
        bar.fill.solid(); bar.fill.fore_color.rgb = obdr; no_border(bar)
        add_text_box(sl, ox + 0.16, 2.62, 3.56, 0.80, [
            (otitle, 19.0, True, NAVY, 4),
            (osub, 15.0, True, HL_TEAL if oi != 1 else HL_RED, 0),
        ], margin_in=0.0)
        add_bullet_list(sl, ox + 0.16, 3.55, 3.56, 3.05, obullets, size_pt=16.5, space_after=10)
    add_notes(sl, "Point out that raw DFS on 8-Puzzle can explore over 100,000 states deep along one branch, so setting visited + a reasonable depth limit is good practice.")

    # =========================================================================
    # SLIDE 6: TASK 02 — ANALYSIS, OBSERVATION & OPTIMALITY CONTRAST
    # =========================================================================
    sl = next_slide("Task 02: Analysis, Observation & DFS Non-Optimality", "TASK 02 • OBSERVATION", mark_section="Task2")
    add_card(sl, 0.55, 1.38, 6.00, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.60, 0.40, [("5 Mandatory Program Outputs:", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 5.60, 4.65, [
        {"runs": [("1. Initial State: ", 18, True, HL_BLUE), ("Starting configuration ", 18, False, CHARCOAL), ("(0, 0)", 18, True, NAVY), (".", 18, False, CHARCOAL)]},
        {"runs": [("2. Goal State: ", 18, True, HL_GREEN), ("First goal state encountered by stack.", 18, False, CHARCOAL)]},
        {"runs": [("3. States Explored Sequence: ", 18, True, HL_TEAL), ("Exact LIFO ", 18, False, CHARCOAL), ("pop()", 18, True, HL_BLUE), (" visitation order.", 18, False, CHARCOAL)]},
        {"runs": [("4. Final Solution Path: ", 18, True, NAVY), ("Action trace reconstructed via parent map.", 18, False, CHARCOAL)]},
        {"runs": [("5. Number of Steps vs BFS: ", 18, True, HL_RED), ("Compare DFS steps against BFS min steps.", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=12)

    add_card(sl, 6.75, 1.38, 6.03, 5.40, fill=LIGHT_RED_BG, border=HL_RED, border_pt=1.35)
    add_text_box(sl, 6.95, 1.48, 5.63, 0.40, [("Why DFS Does NOT Guarantee Shortest Path?", 19.5, True, HL_RED, 0)], margin_in=0.0)
    add_bullet_list(sl, 6.95, 2.00, 5.63, 2.95, [
        {"runs": [("Deep Commitment: ", 18, True, NAVY), ("LIFO stack dives deep down ", 18, False, CHARCOAL), ("one single branch first", 18, True, HL_RED), (", ignoring shallow neighbors.", 18, False, CHARCOAL)]},
        {"runs": [("Rule Order Sensitive: ", 18, True, HL_TEAL), ("Changing the push order changes ", 18, False, CHARCOAL), ("which goal & step count", 18, True, HL_BLUE), (" DFS finds first.", 18, False, CHARCOAL)]},
        {"runs": [("Proof in Lab: ", 18, True, HL_GREEN), ("In ", 18, False, CHARCOAL), ("Scenario 4 (8L, 5L → 3L)", 18, True, HL_VIOLET), (", BFS needs ", 18, False, CHARCOAL), ("2 steps", 18, True, HL_GREEN), (" while DFS can take ", 18, False, CHARCOAL), ("20 steps", 18, True, HL_RED), ("!", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=10)

    add_card(sl, 6.95, 5.20, 5.63, 1.36, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.3)
    add_text_box(sl, 7.10, 5.28, 5.33, 1.20, [{
        "space_after": 0,
        "runs": [
            ("Why Use DFS Then? ", 17.0, True, HL_GREEN),
            ("DFS needs only ", 17.0, False, CHARCOAL),
            ("O(bm) memory", 17.0, True, HL_GREEN),
            (" (tiny stack along current path) whereas BFS stores ", 17.0, False, CHARCOAL),
            ("O(b^(d+1))", 17.0, True, HL_RED), (" nodes!", 17.0, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "This slide captures the central takeaway comparing Practical 2 and Practical 3: BFS optimizes path length, while DFS optimizes memory usage.")

    # =========================================================================
    # SLIDE 7: WATER JUG RULES & CYCLE GUARD DIAGRAM
    # =========================================================================
    sl = next_slide("Water Jug Rules & Why DFS Needs a Visited Set", "WATER JUG RULES")
    add_card(sl, 0.55, 1.38, 6.75, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 6.35, 0.40, [("Common Water Jug Rules (With DFS):", 20.0, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.98, 6.35, 4.65, [
        {"runs": [("Two Unmarked Jugs: ", 18, True, NAVY), ("Capacities A & B litres, initial state ", 18, False, CHARCOAL), ("(0, 0)", 18, True, HL_TEAL), (".", 18, False, CHARCOAL)]},
        {"runs": [("Allowed Operations: ", 18, True, HL_BLUE), ("Fill A/B completely, Empty A/B completely, or Pour until empty/full.", 18, False, CHARCOAL)]},
        {"runs": [("Zero Waste Rule: ", 18, True, HL_GREEN), ("Pouring stops immediately when target jug hits capacity.", 18, False, CHARCOAL)]},
        {"runs": [("Cycle Trap Without Visited: ", 18, True, HL_RED), ("(0,0) → Fill A → (4,0) → Empty A → (0,0) loops ", 18, False, CHARCOAL), ("forever in DFS!", 18, True, HL_RED)]},
        {"runs": [("Order Effect: ", 18, True, NAVY), ("The ", 18, False, CHARCOAL), ("last rule pushed", 18, True, HL_AMBER), (" onto LIFO stack is popped ", 18, False, CHARCOAL), ("first!", 18, True, HL_TEAL), (".", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=9)

    add_card(sl, 7.50, 1.38, 5.28, 5.40, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 7.66, 1.48, 4.96, 0.36, [("LIFO Stack Order vs Infinite Cycle", 19.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    add_card(sl, 8.05, 2.04, 4.18, 0.78, fill=NAVY, border=NAVY, border_pt=1.2)
    add_text_box(sl, 8.15, 2.10, 3.98, 0.66, [("Push in Loop: Fill A, Fill B, ..., B->A", 15.0, True, WHITE, 2), ("Top of LIFO Stack = LAST pushed move!", 14.0, True, HL_DARK_AMBER, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_arrow_box(sl, 9.98, 2.90, 0.30, 0.28, color=TEAL, direction="down")

    add_card(sl, 8.05, 3.26, 4.18, 0.78, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.3)
    add_text_box(sl, 8.15, 3.32, 3.98, 0.66, [("Visited Set Check: if nxt not in visited:", 15.0, True, NAVY, 2), ("Blocks repeating (0,0) or (4,0)", 14.5, True, HL_GREEN, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_arrow_box(sl, 9.98, 4.12, 0.30, 0.28, color=GREEN_NODE, direction="down")

    add_card(sl, 7.72, 4.52, 4.84, 2.02, fill=LIGHT_RED_BG, border=HL_RED, border_pt=1.3)
    add_text_box(sl, 7.86, 4.60, 4.56, 1.86, [
        {"space_after": 4, "runs": [("Critical DFS Lesson:", 17.5, True, HL_RED)]},
        {"space_after": 0, "runs": [("BFS ignores duplicates gradually; DFS ", 16.0, False, CHARCOAL), ("crashes immediately or loops infinitely", 16.0, True, HL_RED), (" if visited tracking is forgotten!", 16.0, False, CHARCOAL)]},
    ], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Explain why LIFO pops the last item pushed and why forgetting visited in recursive or iterative DFS causes immediate infinite loops.")

    # =========================================================================
    # SLIDE 8: BFS VS DFS BENCHMARKS ACROSS ALL 8 SCENARIOS
    # =========================================================================
    sl = next_slide("All 8 Water Jug Scenarios: BFS vs DFS Comparison", "SCENARIOS 1 – 8")
    scen3_rows = [
        ["Scenario", "Jugs (A, B) → Target", "BFS Optimal Steps", "DFS Steps (Stack)", "DFS States Explored", "DFS Goal Reached"],
        ["Scenario 1", "4L, 3L → 2L", [("4 steps", 14.5, True, HL_GREEN)], [("4 steps", 14.5, True, HL_GREEN)], "5 states", "(4, 2)"],
        ["Scenario 2", "5L, 3L → 4L", [("6 steps", 14.5, True, HL_GREEN)], [("8 steps", 14.5, True, HL_AMBER)], "9 states", "(4, 0)"],
        ["Scenario 3", "7L, 4L → 5L", [("8 steps", 14.5, True, HL_BLUE)], [("8 steps", 14.5, True, HL_BLUE)], "9 states", "(5, 0)"],
        ["Scenario 4", "8L, 5L → 3L", [("2 steps", 14.5, True, HL_GREEN)], [("20 steps!", 14.5, True, HL_RED)], [("21 states", 14.5, True, HL_RED)], "(8, 3)"],
        ["Scenario 5", "6L, 4L → 2L", [("2 steps", 14.5, True, HL_GREEN)], [("4 steps", 14.5, True, HL_AMBER)], "5 states", "(6, 2)"],
        ["Scenario 6", "9L, 4L → 7L", "10 steps", "10 steps", "11 states", "(7, 0)"],
        ["Scenario 7", "10L, 6L → 8L", [("6 steps", 14.5, True, HL_GREEN)], [("8 steps", 14.5, True, HL_AMBER)], "9 states", "(8, 0)"],
        ["Scenario 8", "11L, 7L → 6L", "10 steps", "10 steps", "11 states", "(11, 6)"],
    ]
    add_styled_table(sl, scen3_rows, 0.55, 1.36, 12.23, 4.70, col_widths_in=[1.65, 2.25, 2.05, 2.05, 2.23, 2.00], font_size=14.5, center_cols={2, 3, 4, 5})

    add_card(sl, 0.55, 6.18, 12.23, 0.64, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.3)
    add_text_box(sl, 0.75, 6.22, 11.83, 0.56, [{
        "space_after": 0,
        "runs": [
            ("Key Empirical Insight: ", 16.5, True, AMBER_NODE),
            ("DFS explores fewer states in Scenarios 1/3/6/8, yet takes ", 16.5, False, CHARCOAL),
            ("20 steps vs 2 steps on Scenario 4", 16.5, True, HL_RED),
            (" because DFS follows one long branch before checking siblings!", 16.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Students will love Scenario 4: running both Practical 2 BFS and Practical 3 DFS on (8L, 5L -> 3L) proves visually in seconds that DFS is not optimal.")

    # =========================================================================
    # SLIDE 9: WORKED EXAMPLE — SCENARIO 1 DFS REPRESENTATION & TRACE
    # =========================================================================
    sl = next_slide("Worked Example: Representing & Solving Scenario 1", "WORKED EXAMPLE")
    add_card(sl, 0.55, 1.38, 5.75, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.35, 0.40, [("Problem Representation (Scenario 1):", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.98, 5.35, 4.65, [
        {"runs": [("Capacities: ", 18, True, NAVY), ("Jug A = ", 18, False, CHARCOAL), ("4 litres", 18, True, HL_BLUE), (",  Jug B = ", 18, False, CHARCOAL), ("3 litres", 18, True, HL_TEAL), (".", 18, False, CHARCOAL)]},
        {"runs": [("Target: ", 18, True, NAVY), ("Measure ", 18, False, CHARCOAL), ("2 litres", 18, True, HL_GREEN), (".", 18, False, CHARCOAL)]},
        {"runs": [("State & Start: ", 18, True, NAVY), ("Tuple ", 18, False, CHARCOAL), ("(Jug_A, Jug_B)", 18, True, HL_TEAL), (" starting at ", 18, False, CHARCOAL), ("(0, 0)", 18, True, HL_RED), (".", 18, False, CHARCOAL)]},
        {"runs": [("Why B->A Fires First: ", 18, True, NAVY), ("With moves pushed [Fill A, Fill B, ...], ", 18, False, CHARCOAL), ("Fill B (3L)", 18, True, HL_BLUE), (" sits on top of the LIFO stack!", 18, False, CHARCOAL)]},
        {"runs": [("Explored Count: ", 18, True, HL_GREEN), ("Popped only ", 18, False, CHARCOAL), ("5 states", 18, True, HL_GREEN), (" (BFS explored 10).", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=10)

    s1_dfs_rows = [
        ["Step", "Stack Pop & Operation", "State (A, B)"],
        ["0", "Initial state (push successors)", [(" (0, 0) ", 16.5, True, NAVY)]],
        ["1", "Fill Jug B (popped from stack top)", [(" (0, 3) ", 16.5, True, HL_TEAL)]],
        ["2", "Pour B → A", [(" (3, 0) ", 16.5, True, HL_BLUE)]],
        ["3", "Fill Jug B", [(" (3, 3) ", 16.5, True, HL_TEAL)]],
        ["4", "Pour B → A (A hits cap 4L)", [(" (4, 2)  GOAL!", 16.5, True, HL_GREEN)]],
    ]
    add_card(sl, 6.50, 1.38, 6.28, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 6.68, 1.48, 5.92, 0.40, [("DFS Trace for Scenario 1 (4 Steps):", 20, True, NAVY, 0)], margin_in=0.0)
    add_styled_table(sl, s1_dfs_rows, 6.68, 2.02, 5.92, 3.60, col_widths_in=[0.85, 3.42, 1.65], font_size=15.5, center_cols={0, 2})
    add_text_box(sl, 6.68, 5.76, 5.92, 0.85, [{
        "space_after": 0,
        "runs": [
            ("Scenario 1 Result: ", 17.0, True, HL_GREEN),
            ("DFS happens to hit ", 17.0, False, CHARCOAL),
            ("(4, 2)", 17.0, True, HL_GREEN),
            (" cleanly in ", 17.0, False, CHARCOAL),
            ("4 steps", 17.0, True, HL_RED),
            (" along the Fill-B branch!", 17.0, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Walk through why Scenario 1 finishes in just 5 explored nodes when Fill B is near the top of the LIFO stack.")

    # =========================================================================
    # SLIDE 10: MANDATORY REQUIREMENTS & 5-STAGE DFS PIPELINE
    # =========================================================================
    sl = next_slide("Mandatory Coding Requirements & DFS Pipeline", "PROGRAM DESIGN")
    add_card(sl, 0.55, 1.38, 6.45, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 6.05, 0.40, [("Your Python Program MUST Do All 7 Items:", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.98, 6.05, 4.65, [
        {"runs": [("1. State Tuple: ", 17.5, True, HL_BLUE), ("Represent each state as ", 17.5, False, CHARCOAL), ("(Jug_A, Jug_B)", 17.5, True, HL_TEAL), (".", 17.5, False, CHARCOAL)]},
        {"runs": [("2. LIFO Stack: ", 17.5, True, HL_TEAL), ("Use Python list with ", 17.5, False, CHARCOAL), ("append() & pop()", 17.5, True, HL_BLUE), (" (or recursion).", 17.5, False, CHARCOAL)]},
        {"runs": [("3. All 6 Successors: ", 17.5, True, NAVY), ("Generate all Fill, Empty & Pour states cleanly.", 17.5, False, CHARCOAL)]},
        {"runs": [("4. Visited Set: ", 17.5, True, HL_GREEN), ("Maintain ", 17.5, False, CHARCOAL), ("visited = set()", 17.5, True, HL_GREEN), (" to prevent cycle loops.", 17.5, False, CHARCOAL)]},
        {"runs": [("5. Parent Map: ", 17.5, True, HL_BLUE), ("Record ", 17.5, False, CHARCOAL), ("(parent_state, operation)", 17.5, True, HL_TEAL), (" to backtrack path.", 17.5, False, CHARCOAL)]},
        {"runs": [("6. Complete Printout: ", 17.5, True, NAVY), ("Display explored order, path + ", 17.5, False, CHARCOAL), ("step count", 17.5, True, HL_RED), (".", 17.5, False, CHARCOAL)]},
        {"runs": [("7. True Search: ", 17.5, True, HL_RED), ("Never hardcode — let DFS traverse dynamically!", 17.5, True, HL_RED)]},
    ], size_pt=17.5, space_after=6)

    add_card(sl, 7.20, 1.38, 5.58, 5.40, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 7.36, 1.46, 5.26, 0.36, [("5-Stage Python DFS Flowchart", 19.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    flow3 = [
        ("1. Initialize", "stack = [(0,0)],  visited = {(0,0)}", NAVY),
        ("2. Pop Top (LIFO)", "state = stack.pop()  [last pushed first!]", ACCENT_BLUE),
        ("3. Goal Check", "if a == target or b == target -> Backtrack Path!", GREEN_NODE),
        ("4. Push Unvisited", "if nxt not in visited: mark, save parent, append", TEAL),
        ("5. Reconstruct Path", "Walk parent map Goal -> (0,0), reverse & print", AMBER_NODE),
    ]
    for fi, (ftitle, fsub, fcol) in enumerate(flow3):
        fy = 1.94 + fi * 0.96
        add_card(sl, 7.45, fy, 5.08, 0.72, fill=fcol, border=fcol, border_pt=1.0, radius=0.08)
        add_text_box(sl, 7.58, fy + 0.04, 4.82, 0.64, [
            (ftitle, 15.0, True, HL_DARK_AMBER if fcol == NAVY else WHITE, 1),
            (fsub, 13.5, False, WHITE, 0),
        ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        if fi < 4:
            add_arrow_box(sl, 9.86, fy + 0.73, 0.26, 0.21, color=NAVY, direction="down")
    add_notes(sl, "Compare this flowchart side-by-side with Practical 2 Slide 10: the ONLY structural change in code is deque.popleft() -> stack.pop()!")

    # =========================================================================
    # SLIDE 11: PYTHON DFS SOLUTION — CORE LIFO STACK ENGINE
    # =========================================================================
    sl = next_slide("Python Solution (Part 1): Iterative LIFO Stack DFS", "PYTHON CODE • PART 1", mark_section="Python")
    add_python_panel(
        sl,
        "Python 3  •  Iterative LIFO Stack DFS Water Jug Solver",
        [
            "def dfs_water_jug(cap_a, cap_b, target):",
            "    start = (0, 0)",
            "    stack, visited = [start], {start}   # LIFO stack",
            '    parent, explored = {start: (None, "Initial")}, []',
            "    while stack:",
            "        a, b = cur = stack.pop()        # pop LAST pushed",
            "        explored.append(cur)",
            "        if a == target or b == target:",
            "            return cur, parent, explored",
            "        p_ab, p_ba = min(a, cap_b - b), min(b, cap_a - a)",
            "        moves = [",
            '            ((cap_a, b), "Fill A"), ((a, cap_b), "Fill B"),',
            '            ((0, b), "Empty A"),    ((a, 0), "Empty B"),',
            '            ((a-p_ab, b+p_ab), "A->B"), ((a+p_ba, b-p_ba), "B->A"),',
            "        ]",
            "        for nxt, op in moves:",
            "            if nxt not in visited:",
            "                visited.add(nxt)",
            "                parent[nxt] = (cur, op)",
            "                stack.append(nxt)       # push onto stack top",
        ],
        "Iterative Stack vs Recursion:",
        [
            {"runs": [("1-Line Change vs BFS: ", 16, True, HL_TEAL), ("Swap ", 16, False, CHARCOAL), ("deque.popleft()", 16, True, HL_BLUE), (" for ", 16, False, CHARCOAL), ("stack.pop()", 16, True, HL_RED), (".", 16, False, CHARCOAL)]},
            {"runs": [("Zero Overflow Risk: ", 16, True, HL_GREEN), ("Iterative list avoids Python's ", 16, False, CHARCOAL), ("1000-frame RecursionError", 16, True, HL_RED), (".", 16, False, CHARCOAL)]},
            {"runs": [("True Depth Search: ", 16, True, NAVY), ("Follows deepest child immediately.", 16, False, CHARCOAL)]},
        ],
        "Scenario 1: Goal (4,2) | 5 explored | 4 steps\nScenario 4: Goal (8,3) | 21 explored | 20 steps",
        code_size_pt=12.0,
    )
    add_notes(sl, "Students are often surprised that converting Practical 2's BFS engine into Iterative DFS requires changing deque.popleft() cleanly to stack.pop().")

    # =========================================================================
    # SLIDE 12: PYTHON DFS SOLUTION — PATH BACKTRACK & 8-PUZZLE DEPTH LIMIT
    # =========================================================================
    sl = next_slide("Python Solution (Part 2): Backtrack & Depth Limit", "PYTHON CODE • PART 2")
    add_python_panel(
        sl,
        "Python 3  •  Interactive DFS Path Backtrack & User Prompt",
        [
            "def show_dfs(cap_a, cap_b, target):",
            '    """Trace LIFO DFS steps and compare count against BFS."""',
            "    res = dfs_water_jug(cap_a, cap_b, target)",
            '    if not res: return print("Goal unreachable with these jugs!")',
            "    goal, parent, explored = res",
            "    path, node = [], goal",
            "    while node is not None:",
            "        prev, op = parent[node]",
            "        path.append((node, op)); node = prev",
            "    path.reverse()",
            '    print(f"Goal {goal} | Explored={len(explored)} | Steps={len(path)-1}")',
            '    print("Path:", " -> ".join(f"{op}{st}" for st, op in path))',
            "",
            "try:                                     # Interactive user inputs",
            '    ca  = int(input("Jug A capacity (L, e.g. 8): "))',
            '    cb  = int(input("Jug B capacity (L, e.g. 5): "))',
            '    tgt = int(input("Target volume  (L, e.g. 3): "))',
            "    show_dfs(ca, cb, tgt)",
            'except ValueError: print("Enter valid positive integer values!")',
        ],
        "Option 1 (8-Puzzle) Depth Tip:",
        [
            {"runs": [("Track (state, depth): ", 16, True, NAVY), ("Push ", 16, False, CHARCOAL), ("(next_board, d + 1)", 16, True, HL_BLUE), (" on stack.", 16, False, CHARCOAL)]},
            {"runs": [("Depth-Limited DFS: ", 16, True, HL_TEAL), ("Skip pushing if ", 16, False, CHARCOAL), ("depth > max_limit", 16, True, HL_RED), (" (e.g., 15)!", 16, False, CHARCOAL)]},
            {"runs": [("Visited Guard: ", 16, True, HL_GREEN), ("Store ", 16, False, CHARCOAL), ("tuple(board)", 16, True, HL_GREEN), (" inside ", 16, False, CHARCOAL), ("visited set", 16, True, HL_GREEN), (".", 16, False, CHARCOAL)]},
        ],
        "(4,3->2): Explored 5  | Steps: 4  [same as BFS]\n(5,3->4): Explored 9  | Steps: 8  [BFS took 6]\n(8,5->3): Explored 21 | Steps: 20 [BFS took 2!]",
        code_size_pt=13.0,
    )
    add_notes(sl, "Show students how adding (board, depth) turns pure DFS into Depth-Limited DFS so 8-Puzzle students never hang waiting for deep dead branches.")

    # =========================================================================
    # SLIDE 13: EXPECTED CONSOLE OUTPUT & DFS VS BFS OBSERVATION
    # =========================================================================
    sl = next_slide("Sample Console Output & BFS vs DFS Record Analysis", "EXPECTED OUTPUT")
    add_card(sl, 0.55, 1.38, 7.15, 5.40, fill=RGBColor(15, 31, 56), border=TEAL, border_pt=1.5, radius=0.0)
    hdr13 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(7.15), Inches(0.38))
    hdr13.fill.solid(); hdr13.fill.fore_color.rgb = RGBColor(19, 78, 74); no_border(hdr13)
    add_text_box(sl, 0.72, 1.40, 6.80, 0.34, [("Verified Terminal Printout  •  Scenario 1 vs Scenario 4", 14.5, True, RGBColor(153, 246, 228), 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    term_dfs = (
        "--- Scenario 1: (4L, 3L -> 2L) ---\n"
        "Initial: (0, 0)  |  Goal Reached: (4, 2)\n"
        "States Explored (5): (0,0)->(0,3)->(3,0)->(3,3)->(4,2)\n"
        "Path: Initial->(0,0), Fill B->(0,3), B->A->(3,0),\n"
        "      Fill B->(3,3), B->A->(4,2)   [Steps: 4]\n\n"
        "--- Scenario 4: (8L, 5L -> 3L) ---\n"
        "Initial: (0, 0)  |  Goal Reached: (8, 3)\n"
        "States Explored: 21  |  Steps Taken: 20 (Non-Optimal!)\n"
        "BFS Comparison: BFS solved Scenario 4 in just 2 steps!"
    )
    add_text_box(sl, 0.74, 1.90, 6.80, 4.78, [(term_dfs, 13.8, True, RGBColor(204, 251, 241), 0)], margin_in=0.0)

    add_card(sl, 7.90, 1.38, 4.88, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 8.08, 1.48, 4.52, 0.40, [("What to Write in Your Record:", 19.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 8.08, 1.98, 4.52, 4.65, [
        {"runs": [("DFS Strength: ", 16.5, True, HL_GREEN), ("Needed only ", 16.5, False, CHARCOAL), ("5 stack pops", 16.5, True, HL_GREEN), (" on Scenario 1 and minimal RAM ", 16.5, False, CHARCOAL), ("O(bm)", 16.5, True, HL_TEAL), (".", 16.5, False, CHARCOAL)]},
        {"runs": [("DFS Weakness: ", 16.5, True, HL_RED), ("Scenario 4 wandered through ", 16.5, False, CHARCOAL), ("20 moves", 16.5, True, HL_RED), (" when a 2-move goal existed right at depth 2!", 16.5, False, CHARCOAL)]},
        {"runs": [("Final Conclusion: ", 16.5, True, HL_BLUE), ("Use BFS for shortest path; use DFS / IDDFS when ", 16.5, False, CHARCOAL), ("memory is tight", 16.5, True, HL_BLUE), (".", 16.5, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=10)
    add_notes(sl, "Encourage students to paste both Scenario 1 and Scenario 4 terminal runs side by side in their Practical 3 record to make their analysis stand out.")

    # =========================================================================
    # SLIDE 14: SUBMISSION CHECKLIST & VIVA PREPARATION
    # =========================================================================
    sl = next_slide("Submission Requirements & Viva Preparation", "SUBMISSION & VIVA", mark_section="WrapUp")
    add_card(sl, 0.55, 1.38, 6.00, 5.40, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.60, 0.40, [("Practical 3 Submission Checklist:", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 5.60, 4.60, [
        {"runs": [("Source Code: ", 18, True, NAVY), ("Commented Python code using ", 18, False, CHARCOAL), ("LIFO Stack / Recursion", 18, True, HL_GREEN), (".", 18, False, CHARCOAL)]},
        {"runs": [("Test Coverage: ", 18, True, NAVY), ("Screenshots of ", 18, False, CHARCOAL), ("2+ scenarios / initial-goal pairs", 18, True, HL_BLUE), (".", 18, False, CHARCOAL)]},
        {"runs": [("Complete Logs: ", 18, True, NAVY), ("Print ", 18, False, CHARCOAL), ("Initial, Goal, Explored Order, Path & Steps", 18, True, HL_TEAL), (".", 18, False, CHARCOAL)]},
        {"runs": [("Record Analysis: ", 18, True, NAVY), ("Compare DFS vs BFS steps and explain ", 18, False, CHARCOAL), ("non-optimality + O(bm) space", 18, True, HL_RED), (".", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=12)

    add_card(sl, 6.75, 1.38, 6.03, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 6.95, 1.48, 5.63, 0.40, [("Key Viva Questions & Crisp Answers:", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 6.95, 2.00, 5.63, 4.60, [
        {"runs": [("Q1. Iterative stack vs recursion? ", 17.5, True, HL_BLUE), ("Explicit stack avoids ", 17.5, False, CHARCOAL), ("stack overflow (RecursionError)", 17.5, True, HL_RED), (" on deep graphs.", 17.5, False, CHARCOAL)]},
        {"runs": [("Q2. How can DFS find shortest path too? ", 17.5, True, HL_TEAL), ("Use ", 17.5, False, CHARCOAL), ("Iterative Deepening DFS (IDDFS)", 17.5, True, HL_GREEN), (" — keeps O(bd) space + shortest path!", 17.5, False, CHARCOAL)]},
        {"runs": [("Q3. Is DFS complete on infinite graphs? ", 17.5, True, HL_RED), ("NO — DFS can fall down an infinite branch without depth limits.", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=12)
    add_notes(sl, "Prepare students for viva question #2: Iterative Deepening DFS (IDDFS) connects Practical 2's optimality with Practical 3's low memory.")

    # =========================================================================
    # SLIDE 15: CLOSING SLIDE
    # =========================================================================
    s_end = next_slide("Thank You", "PRACTICAL 3 COMPLETE")
    add_card(s_end, 1.45, 1.78, 10.43, 2.95, fill=NAVY, border=TEAL, border_pt=1.8, radius=0.06)
    add_text_box(
        s_end, 1.70, 2.00, 9.93, 2.50,
        [
            {"align": PP_ALIGN.CENTER, "space_after": 8, "runs": [("PRACTICAL 3 COMPLETE  •  SECE4221", 15.5, True, HL_DARK_TEAL)]},
            {"align": PP_ALIGN.CENTER, "space_after": 10, "runs": [("Thank You!", 40.0, True, WHITE)]},
            {"align": PP_ALIGN.CENTER, "space_after": 8, "runs": [("Submit LIFO-Stack Python Code, DFS Traces & BFS Comparison in Record", 17.0, True, HL_DARK_AMBER)]},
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
    add_notes(s_end, "Remind students to contrast their Practical 2 BFS and Practical 3 DFS screenshots side by side in their lab record.")

    # =========================================================================
    # POPULATE INTERACTIVE TABLE OF CONTENTS (Slide 2)
    # =========================================================================
    toc_cards = [
        ("Foundations & Objective (Slides 3–4)", "Lab instructions, CO1 syllabus goal, LIFO Stack mechanics, backtracking & deep-first tree", "PartA", NAVY, LIGHT_BLUE_BG),
        ("Task 01: DFS Problems (Slide 5)", "State tuples, moves & cycle-safe depth limits for 8-Puzzle, Water Jug & Maze/Graph", "Task1", TEAL, LIGHT_TEAL_BG),
        ("Task 02 & All 8 Scenarios (Slides 6–10)", "5 outputs, non-optimality proof, DFS vs BFS benchmark table, Scenario 1 trace & flowchart", "Task2", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("Python DFS Code & Output (Slides 11–13)", "Iterative LIFO stack solver, path backtrack, 8-Puzzle depth tip & Scenario 1 vs 4 logs", "Python", GREEN_NODE, LIGHT_GREEN_BG),
        ("Checklist, Viva & Closing (Slides 14–15)", "Submission checklist, viva answers (recursion limit, IDDFS, completeness) & navigation", "WrapUp", AMBER_NODE, LIGHT_AMBER_BG),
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

    add_notes(toc_slide, "Use these interactive section jump cards on Slide 2 to navigate smoothly between theory, the 8 Water Jug scenarios, and the Python DFS code.")

    prs.save(out_pptx)
    print(f"Saved Practical 3 PPTX ({TOTAL_SLIDES} slides) -> {out_pptx}")


if __name__ == "__main__":
    build_presentation()
