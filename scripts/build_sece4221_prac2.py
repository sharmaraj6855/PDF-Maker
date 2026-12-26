#!/usr/bin/env python3
"""
Builds the interactive academic PowerPoint presentation for Practical 2 of
SECE4221 - Artificial Intelligence:
  "PRAC-02: Implementation of Breadth-First Search (BFS)"

Reuses all styling, Cambria font enforcement, semantic highlighting, single-line
headers, OOXML-ordered table borders, and code syntax rendering helpers from
build_sece4221_prac1.py, following GEMINI.md Rules 1-5 strictly.

Saves ONLY into:
  output/Practical/SECE4221_AI/Slides/PRAC-02 - Breadth-First Search (BFS) - Slides.pptx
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
    render_syntax_code,
    set_border,
    set_run,
    set_theme_and_masters_cambria,
)


def add_circle_node(slide, cx_in: float, cy_in: float, r_in: float, label: str, fill: RGBColor, border: RGBColor, text_col: RGBColor = WHITE, font_pt: float = 16.5):
    sh = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx_in - r_in), Inches(cy_in - r_in), Inches(2 * r_in), Inches(2 * r_in))
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    set_border(sh, border, 1.8)
    sh.shadow.inherit = False
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.0)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    set_run(p.add_run(), label, font_pt, bold=True, color=text_col)
    return sh


def build_presentation():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    soelogo_path = os.path.join(root, "soelogo.png")
    watermark_src = os.path.join(root, "watermark.png")
    watermark_faint = prepare_faint_watermark(watermark_src, os.path.join(root, "temp", "watermark_faint.png"), 0.08)

    out_dir = os.path.join(root, "output", "SECE4221_Artificial_Intelligence", "Practical", "Slides")
    os.makedirs(out_dir, exist_ok=True)
    out_pptx = os.path.join(out_dir, "PRAC-02 - Breadth-First Search (BFS) - Slides.pptx")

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
                soelogo_path, watermark_faint, title_size=tsize, footer_tag="Practical 2",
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
                ("Practical 2: Breadth-First Search (BFS)", 36, True, NAVY),
            ]},
            {"space_after": 6, "runs": [
                ("State-Space Search via ", 22, False, TEAL),
                ("FIFO Queue", 22, True, HL_TEAL),
                (", ", 22, False, TEAL),
                ("8-Puzzle & Water Jug Problems", 22, True, HL_BLUE),
                (" in Python", 22, False, TEAL),
            ]},
        ],
        margin_in=0.0,
    )

    info_cards = [
        ("Subject & Lab", "SECE4221  •  Practical 02 (BFS Lab)"),
        ("Core Data Structure", "collections.deque (FIFO Queue) + Set"),
        ("Lab Scope", "2 Tasks + 8 Water Jug Scenarios"),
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
    add_notes(s0, "Welcome students to Practical 2 of SECE4221. Today we implement Breadth-First Search using a FIFO queue to solve state-space search problems including all 8 Water Jug scenarios.")

    # =========================================================================
    # SLIDE 2: TABLE OF CONTENTS
    # =========================================================================
    toc_slide = next_slide("Practical 2 Lab Roadmap & Contents", "PRACTICAL 2 ROADMAP")

    # =========================================================================
    # SLIDE 3: GENERAL INSTRUCTIONS & PRACTICAL OBJECTIVE (Pages 2-3)
    # =========================================================================
    sl = next_slide("Lab Guidelines & Practical Objective", "INSTRUCTIONS", mark_section="PartA")
    add_card(sl, 0.55, 1.38, 6.40, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 6.00, 0.42, [("General Lab Instructions:", 21, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 6.00, 4.65, [
        {"runs": [("Work Individually: ", 18.0, True, NAVY), ("Use ", 18.0, False, CHARCOAL), ("Google Colab, Jupyter Notebook, or VS Code", 18.0, True, HL_BLUE), (".", 18.0, False, CHARCOAL)]},
        {"runs": [("Core Requirement: ", 18.0, True, NAVY), ("Implement BFS strictly using a ", 18.0, False, CHARCOAL), ("FIFO Queue data structure", 18.0, True, HL_TEAL), (".", 18.0, False, CHARCOAL)]},
        {"runs": [("Code Clarity: ", 18.0, True, NAVY), ("Add ", 18.0, False, CHARCOAL), ("proper comments", 18.0, True, HL_GREEN), (" explaining successor generation & visited checks.", 18.0, False, CHARCOAL)]},
        {"runs": [("Multi-Case Testing: ", 18.0, True, NAVY), ("Test across ", 18.0, False, CHARCOAL), ("different initial and goal states", 18.0, True, HL_RED), (".", 18.0, False, CHARCOAL)]},
        {"runs": [("Practical Record: ", 18.0, True, NAVY), ("Include ", 18.0, False, CHARCOAL), ("output screenshots and brief explanations", 18.0, True, HL_VIOLET), (".", 18.0, False, CHARCOAL)]},
    ], size_pt=18.0, space_after=10)

    add_card(sl, 7.15, 1.38, 5.63, 2.75, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.35, 1.48, 5.23, 0.40, [("Practical Objective:", 21, True, NAVY, 0)], margin_in=0.0)
    add_text_box(sl, 7.35, 1.98, 5.23, 2.00, [{
        "space_after": 6,
        "runs": [
            ("Understand and implement ", 18.0, False, CHARCOAL),
            ("Breadth-First Search (BFS)", 18.0, True, HL_TEAL),
            (" to explore a state space level-by-level and discover a ", 18.0, False, CHARCOAL),
            ("path from an initial state to a goal state", 18.0, True, HL_GREEN),
            (".", 18.0, False, CHARCOAL),
        ],
    }], margin_in=0.0)

    add_card(sl, 7.15, 4.30, 5.63, 2.48, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.35)
    add_text_box(sl, 7.35, 4.40, 5.23, 0.38, [("Strict Rules in This Lab:", 19.5, True, AMBER_NODE, 0)], margin_in=0.0)
    add_bullet_list(sl, 7.35, 4.86, 5.23, 1.80, [
        {"runs": [("No Hardcoding: ", 17.5, True, HL_RED), ("BFS must ", 17.5, False, CHARCOAL), ("discover the path dynamically", 17.5, True, HL_RED), (" — never print static steps!", 17.5, False, CHARCOAL)]},
        {"runs": [("Track Everything: ", 17.5, True, NAVY), ("Always print ", 17.5, False, CHARCOAL), ("explored states, solution path & step count", 17.5, True, HL_BLUE), (".", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=8)
    add_notes(sl, "Highlight that BFS explores level by level via a FIFO queue and emphasize the strict rule from Page 14: solutions must never be hardcoded.")

    # =========================================================================
    # SLIDE 4: BFS LEVEL-BY-LEVEL MECHANISM & QUEUE DIAGRAM
    # =========================================================================
    sl = next_slide("How BFS Works: FIFO Queue & Level-by-Level Search", "CONCEPT REVIEW")
    add_card(sl, 0.55, 1.38, 6.20, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.80, 0.40, [("Core Components of BFS Algorithm:", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.98, 5.80, 4.65, [
        {"runs": [("FIFO Queue (deque): ", 18, True, HL_TEAL), ("First state added is expanded first via ", 18, False, CHARCOAL), ("popleft()", 18, True, HL_BLUE), (".", 18, False, CHARCOAL)]},
        {"runs": [("Visited Set: ", 18, True, HL_GREEN), ("Prevents revisiting states and stops ", 18, False, CHARCOAL), ("infinite loops", 18, True, HL_RED), (".", 18, False, CHARCOAL)]},
        {"runs": [("Parent Pointer Map: ", 18, True, HL_BLUE), ("Saves ", 18, False, CHARCOAL), ("parent[child] = (state, op)", 18, True, HL_TEAL), (" to reconstruct path.", 18, False, CHARCOAL)]},
        {"runs": [("Time & Space: ", 18, True, NAVY), ("Both scale as ", 18, False, CHARCOAL), ("O(b^(d+1))", 18, True, HL_RED), (" (branching factor b, goal depth d).", 18, False, CHARCOAL)]},
        {"runs": [("Optimality: ", 18, True, HL_GREEN), ("Always finds the ", 18, False, CHARCOAL), ("fewest-step path", 18, True, HL_GREEN), (" when every action costs 1.", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=10)

    # Right diagram card: Level-by-Level BFS Tree + FIFO Queue
    add_card(sl, 6.95, 1.38, 5.83, 5.40, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 7.12, 1.48, 5.49, 0.36, [("Level-by-Level BFS Search Order", 19.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    # Tree edges first (below circle nodes)
    add_connector_line(sl, 10.22, 2.28, 8.92, 3.25, color=NAVY, width_pt=2.0, arrow_end=False)
    add_connector_line(sl, 10.22, 2.28, 11.52, 3.25, color=NAVY, width_pt=2.0, arrow_end=False)
    add_connector_line(sl, 8.92, 3.25, 8.26, 4.45, color=TEAL, width_pt=2.0, arrow_end=False)
    add_connector_line(sl, 8.92, 3.25, 9.56, 4.45, color=TEAL, width_pt=2.0, arrow_end=False)
    add_connector_line(sl, 11.52, 3.25, 10.88, 4.45, color=TEAL, width_pt=2.0, arrow_end=False)
    add_connector_line(sl, 11.52, 3.25, 12.18, 4.45, color=GREEN_NODE, width_pt=2.5, arrow_end=False)

    add_circle_node(sl, 10.22, 2.28, 0.33, "A", NAVY, NAVY)
    add_circle_node(sl, 8.92, 3.25, 0.33, "B", ACCENT_BLUE, ACCENT_BLUE)
    add_circle_node(sl, 11.52, 3.25, 0.33, "C", ACCENT_BLUE, ACCENT_BLUE)
    add_circle_node(sl, 8.26, 4.45, 0.31, "D", TEAL, TEAL)
    add_circle_node(sl, 9.56, 4.45, 0.31, "E", TEAL, TEAL)
    add_circle_node(sl, 10.88, 4.45, 0.31, "F", TEAL, TEAL)
    add_circle_node(sl, 12.18, 4.45, 0.33, "G", GREEN_NODE, GREEN_NODE)

    add_text_box(sl, 7.08, 2.08, 0.85, 0.36, [("Level 0", 14.0, True, NAVY, 0)], margin_in=0.0)
    add_text_box(sl, 7.08, 3.05, 0.85, 0.36, [("Level 1", 14.0, True, HL_BLUE, 0)], margin_in=0.0)
    add_text_box(sl, 7.08, 4.25, 0.85, 0.36, [("Level 2", 14.0, True, HL_TEAL, 0)], margin_in=0.0)

    add_card(sl, 7.20, 5.15, 5.33, 1.42, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
    add_text_box(sl, 7.34, 5.24, 5.05, 1.24, [
        {"space_after": 4, "runs": [("BFS Order: ", 16.5, True, NAVY), ("A → B → C → D → E → F → G", 16.5, True, HL_GREEN)]},
        {"space_after": 0, "runs": [("FIFO Queue: ", 16.0, True, HL_TEAL), ("Always expands all nodes at depth d before depth d+1!", 16.0, False, CHARCOAL)]},
    ], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Use this level-0, level-1, level-2 tree to explain visually why BFS never misses a shallow goal like DFS can.")

    # =========================================================================
    # SLIDE 5: TASK 01 — CHOOSE BFS PROBLEM (Page 4)
    # =========================================================================
    sl = next_slide("Task 01: Implement BFS for an AI Search Problem", "TASK 01 • PROBLEM CHOICE", mark_section="Task1")
    add_card(sl, 0.55, 1.34, 12.23, 0.88, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 0.75, 1.40, 11.83, 0.76, [{
        "space_after": 0,
        "runs": [
            ("Task 01 Prompt: ", 18.5, True, NAVY),
            ("Write a Python program implementing ", 18.5, False, CHARCOAL),
            ("Breadth-First Search (BFS)", 18.5, True, HL_TEAL),
            (" for ", 18.5, False, CHARCOAL),
            ("ANY ONE", 18.5, True, HL_RED),
            (" of the three state-space problems below (Task 02 explores ", 18.5, False, CHARCOAL),
            ("Water Jug Scenarios 1–8", 18.5, True, HL_GREEN),
            (" in depth).", 18.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    opts = [
        ("Option 1: 8-Puzzle Problem", "3×3 sliding tile grid (tuples)",
         ["State: 9-tuple (1,2,3,4,5,6,7,8,0)", "Moves: Slide blank 0 Up/Down/Left/Right", "Goal: Reach target tile layout in min moves"],
         NAVY, LIGHT_GREY_BG),
        ("Option 2: Water Jug (Main Lab)", "Two unmarked jugs + 6 ops",
         ["State: (Jug_A, Jug_B) integer tuple", "Ops: Fill, Empty, or Pour without waste", "Goal: Jug_A == Target or Jug_B == Target"],
         TEAL, LIGHT_TEAL_BG),
        ("Option 3: Maze / Route Search", "Custom graph or 2D grid",
         ["State: Node name or (row, col) position", "Edges: Valid neighbor transitions", "Goal: Shortest path from Start to Exit"],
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
    add_notes(sl, "Students pick any one state-space problem for Task 01. Because Task 02 walks through Water Jug Scenarios 1 to 8 in detail, choosing Water Jug covers both Task 01 and Task 02 cleanly.")

    # =========================================================================
    # SLIDE 6: TASK 02 — ANALYSIS, OBSERVATION & EXPECTED OUTPUT (Pages 5-6)
    # =========================================================================
    sl = next_slide("Task 02: Analysis, Observation & Expected Output", "TASK 02 • OBSERVATION", mark_section="Task2")
    add_card(sl, 0.55, 1.38, 6.00, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.60, 0.40, [("5 Mandatory Program Outputs:", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 5.60, 4.65, [
        {"runs": [("1. Initial State: ", 18, True, HL_BLUE), ("Starting state before search begins.", 18, False, CHARCOAL)]},
        {"runs": [("2. Goal State: ", 18, True, HL_GREEN), ("Target condition / state discovered.", 18, False, CHARCOAL)]},
        {"runs": [("3. States Explored Sequence: ", 18, True, HL_TEAL), ("Exact order nodes were popped from FIFO queue.", 18, False, CHARCOAL)]},
        {"runs": [("4. Final Solution Path: ", 18, True, NAVY), ("Ordered states + actions from Start → Goal.", 18, False, CHARCOAL)]},
        {"runs": [("5. Number of Steps: ", 18, True, HL_RED), ("Exact minimum step count (edges traversed).", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=12)

    add_card(sl, 6.75, 1.38, 6.03, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 6.95, 1.48, 5.63, 0.40, [("Why BFS Guarantees the Shortest Path?", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 6.95, 2.00, 5.63, 2.95, [
        {"runs": [("Unit Step Cost: ", 18, True, HL_TEAL), ("Every operation (fill, empty, pour, tile slide) has ", 18, False, CHARCOAL), ("equal cost = 1", 18, True, HL_RED), (".", 18, False, CHARCOAL)]},
        {"runs": [("Depth-First Invariant: ", 18, True, NAVY), ("The FIFO queue finishes ", 18, False, CHARCOAL), ("every state at depth k", 18, True, HL_BLUE), (" before visiting any state at depth k+1.", 18, False, CHARCOAL)]},
        {"runs": [("First Goal = Shallowest: ", 18, True, HL_GREEN), ("Therefore the ", 18, False, CHARCOAL), ("very first goal state found", 18, True, HL_GREEN), (" must have the minimum steps!", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=10)

    add_card(sl, 6.95, 5.20, 5.63, 1.36, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.3)
    add_text_box(sl, 7.10, 5.28, 5.33, 1.20, [{
        "space_after": 0,
        "runs": [
            ("Warning (Exam Trap): ", 17.0, True, HL_RED),
            ("If step weights differ (e.g., road distances 2 km vs 8 km), BFS is ", 17.0, False, CHARCOAL),
            ("NOT optimal", 17.0, True, HL_RED),
            (" — use Uniform-Cost Search or A*!", 17.0, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Make sure every student understands how to answer the final question of Task 02 cleanly in their record: uniform step cost plus FIFO level ordering guarantees minimum steps.")

    # =========================================================================
    # SLIDE 7: WATER JUG PROBLEM — COMMON RULES & JUG DIAGRAM (Page 7)
    # =========================================================================
    sl = next_slide("Water Jug Problem: Common Rules & Allowed Operations", "WATER JUG RULES")
    add_card(sl, 0.55, 1.38, 6.75, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 6.35, 0.40, [("Common Rules Across All 8 Scenarios:", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.98, 6.35, 4.65, [
        {"runs": [("Two Unmarked Jugs: ", 18, True, NAVY), ("Capacities A & B litres with ", 18, False, CHARCOAL), ("NO measurement markings", 18, True, HL_RED), (".", 18, False, CHARCOAL)]},
        {"runs": [("Operation 1 — Fill: ", 18, True, HL_TEAL), ("Fill Jug A or Jug B completely to capacity.", 18, False, CHARCOAL)]},
        {"runs": [("Operation 2 — Empty: ", 18, True, HL_RED), ("Empty Jug A or Jug B completely onto ground.", 18, False, CHARCOAL)]},
        {"runs": [("Operation 3 — Pour: ", 18, True, HL_BLUE), ("Pour one jug into another until ", 18, False, CHARCOAL), ("source is empty OR destination is full", 18, True, HL_BLUE), (".", 18, False, CHARCOAL)]},
        {"runs": [("Zero Waste Constraint: ", 18, True, HL_GREEN), ("Water ", 18, False, CHARCOAL), ("cannot overflow or be wasted", 18, True, HL_RED), (" while pouring.", 18, False, CHARCOAL)]},
        {"runs": [("Output Goal: ", 18, True, NAVY), ("Display operations, final state, and ", 18, False, CHARCOAL), ("number of steps", 18, True, HL_GREEN), (".", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=8)

    # Right diagram: Two jugs visual + Pour Formula
    add_card(sl, 7.50, 1.38, 5.28, 5.40, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 7.66, 1.48, 4.96, 0.36, [("Unmarked Jugs & Pour Formula", 19.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    # Jug A
    add_card(sl, 8.15, 2.05, 1.45, 2.55, fill=WHITE, border=NAVY, border_pt=2.0, radius=0.02)
    fill_a = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.17), Inches(3.25), Inches(1.41), Inches(1.33))
    fill_a.fill.solid(); fill_a.fill.fore_color.rgb = LIGHT_BLUE_BG; no_border(fill_a)
    add_text_box(sl, 8.15, 3.60, 1.45, 0.60, [("a litres", 16.0, True, HL_BLUE, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 7.95, 4.68, 1.85, 0.36, [("Jug A (Cap A)", 15.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    add_arrow_box(sl, 9.95, 3.15, 0.42, 0.28, color=TEAL, direction="right")

    # Jug B
    add_card(sl, 10.65, 2.55, 1.35, 2.05, fill=WHITE, border=TEAL, border_pt=2.0, radius=0.02)
    fill_b = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.67), Inches(3.35), Inches(1.31), Inches(1.23))
    fill_b.fill.solid(); fill_b.fill.fore_color.rgb = LIGHT_TEAL_BG; no_border(fill_b)
    add_text_box(sl, 10.65, 3.70, 1.35, 0.60, [("b litres", 16.0, True, HL_TEAL, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 10.45, 4.68, 1.75, 0.36, [("Jug B (Cap B)", 15.5, True, TEAL, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    add_card(sl, 7.72, 5.20, 4.84, 1.38, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
    add_text_box(sl, 7.86, 5.28, 4.56, 1.22, [
        {"space_after": 4, "runs": [("Pour A → B Amount: ", 16.5, True, NAVY), ("d = min(a, Cap_B − b)", 16.5, True, HL_RED)]},
        {"space_after": 0, "runs": [("New State: ", 16.5, True, NAVY), ("(a − d,  b + d)   [never overflows!]", 16.5, True, HL_GREEN)]},
    ], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Students often ask how to code pouring cleanly without overflow. Show them min(a, cap_b - b) once so their transition function handles every scenario cleanly.")

    # =========================================================================
    # SLIDE 8: ALL 8 WATER JUG SCENARIOS (Pages 8-11)
    # =========================================================================
    sl = next_slide("All 8 Water Jug Scenarios & Verified BFS Benchmarks", "SCENARIOS 1 – 8")
    scen_rows = [
        ["Scenario", "Jug A Cap", "Jug B Cap", "Target", "Verified BFS Min Steps", "Sample Goal State (A, B)"],
        ["Scenario 1", "4 litres", "3 litres", [("2 litres", 15.0, True, HL_GREEN)], [("4 steps", 15.0, True, HL_TEAL)], "(4, 2)"],
        ["Scenario 2", "5 litres", "3 litres", [("4 litres", 15.0, True, HL_GREEN)], [("6 steps", 15.0, True, HL_TEAL)], "(4, 3)"],
        ["Scenario 3", "7 litres", "4 litres", [("5 litres", 15.0, True, HL_BLUE)], [("8 steps", 15.0, True, HL_BLUE)], "(5, 0)"],
        ["Scenario 4", "8 litres", "5 litres", [("3 litres", 15.0, True, HL_GREEN)], [("2 steps", 15.0, True, HL_GREEN)], "(3, 5)"],
        ["Scenario 5", "6 litres", "4 litres", [("2 litres", 15.0, True, HL_GREEN)], [("2 steps", 15.0, True, HL_GREEN)], "(2, 4)"],
        ["Scenario 6", "9 litres", "4 litres", [("7 litres", 15.0, True, HL_RED)], [("10 steps", 15.0, True, HL_RED)], "(7, 0)"],
        ["Scenario 7", "10 litres", "6 litres", [("8 litres", 15.0, True, HL_BLUE)], [("6 steps", 15.0, True, HL_TEAL)], "(8, 6)"],
        ["Scenario 8", "11 litres", "7 litres", [("6 litres", 15.0, True, HL_RED)], [("10 steps", 15.0, True, HL_RED)], "(11, 6)"],
    ]
    add_styled_table(sl, scen_rows, 0.55, 1.36, 12.23, 4.70, col_widths_in=[1.85, 1.65, 1.65, 1.75, 2.75, 2.58], font_size=15.0, center_cols={1, 2, 3, 4, 5})

    add_card(sl, 0.55, 6.18, 12.23, 0.64, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.3)
    add_text_box(sl, 0.75, 6.22, 11.83, 0.56, [{
        "space_after": 0,
        "runs": [
            ("Lab Tip: ", 16.5, True, AMBER_NODE),
            ("Write ONE reusable function ", 16.5, False, CHARCOAL),
            ("bfs_water_jug(cap_a, cap_b, target)", 16.5, True, HL_BLUE),
            (" — test your assigned scenario first, then verify against ", 16.5, False, CHARCOAL),
            ("all 8 benchmark step counts", 16.5, True, HL_GREEN),
            (" above!", 16.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Every step count on this slide is verified by running exact Python BFS from (0,0) with the standard 6 operators. Students can use it to self-check their BFS code.")

    # =========================================================================
    # SLIDE 9: SCENARIO 1 WORKED REPRESENTATION & TRACE (Pages 12-13)
    # =========================================================================
    sl = next_slide("Worked Example: Representing & Solving Scenario 1", "WORKED EXAMPLE")
    add_card(sl, 0.55, 1.38, 5.75, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.35, 0.40, [("Problem Representation (Scenario 1):", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.98, 5.35, 4.65, [
        {"runs": [("Capacities: ", 18, True, NAVY), ("Jug A = ", 18, False, CHARCOAL), ("4 litres", 18, True, HL_BLUE), (",  Jug B = ", 18, False, CHARCOAL), ("3 litres", 18, True, HL_TEAL), (".", 18, False, CHARCOAL)]},
        {"runs": [("Target Quantity: ", 18, True, NAVY), ("Measure ", 18, False, CHARCOAL), ("2 litres", 18, True, HL_GREEN), (" of water.", 18, False, CHARCOAL)]},
        {"runs": [("State Tuple: ", 18, True, NAVY), ("Represent every node as ", 18, False, CHARCOAL), ("(Jug_A, Jug_B)", 18, True, HL_TEAL), (".", 18, False, CHARCOAL)]},
        {"runs": [("Initial State: ", 18, True, NAVY), ("Both jugs start empty at ", 18, False, CHARCOAL), ("(0, 0)", 18, True, HL_RED), (".", 18, False, CHARCOAL)]},
        {"runs": [("Goal Condition: ", 18, True, NAVY), ("Reach any state where ", 18, False, CHARCOAL), ("a == 2 or b == 2", 18, True, HL_GREEN), (" — e.g., ", 18, False, CHARCOAL), ("(4, 2)", 18, True, HL_GREEN), ("!", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=10)

    s1_rows = [
        ["Step", "Operation Applied", "State (A, B)"],
        ["0", "Initial state (both jugs empty)", [(" (0, 0) ", 16.5, True, NAVY)]],
        ["1", "Fill Jug B (3 litres)", [(" (0, 3) ", 16.5, True, HL_TEAL)]],
        ["2", "Pour Jug B into Jug A", [(" (3, 0) ", 16.5, True, HL_BLUE)]],
        ["3", "Fill Jug B (3 litres)", [(" (3, 3) ", 16.5, True, HL_TEAL)]],
        ["4", "Pour Jug B into Jug A (stops when A is full)", [(" (4, 2)  GOAL!", 16.5, True, HL_GREEN)]],
    ]
    add_card(sl, 6.50, 1.38, 6.28, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 6.68, 1.48, 5.92, 0.40, [("Shortest BFS Solution Path (4 Steps):", 20, True, NAVY, 0)], margin_in=0.0)
    add_styled_table(sl, s1_rows, 6.68, 2.02, 5.92, 3.60, col_widths_in=[0.85, 3.42, 1.65], font_size=15.5, center_cols={0, 2})
    add_text_box(sl, 6.68, 5.76, 5.92, 0.85, [{
        "space_after": 0,
        "runs": [
            ("Final Answer: ", 17.0, True, HL_GREEN),
            ("Jug B holds ", 17.0, False, CHARCOAL),
            ("2 litres", 17.0, True, HL_RED),
            (" in just ", 17.0, False, CHARCOAL),
            ("4 steps", 17.0, True, HL_GREEN),
            ("!", 17.0, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Walk through Page 13's exact Scenario 1 table line by line: notice that filling Jug B first reaches (4,2) in 4 steps cleanly.")

    # =========================================================================
    # SLIDE 10: IMPLEMENTATION REQUIREMENTS & PIPELINE (Page 14)
    # =========================================================================
    sl = next_slide("Mandatory Coding Requirements & BFS Pipeline", "PROGRAM DESIGN")
    add_card(sl, 0.55, 1.38, 6.45, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 6.05, 0.40, [("Your Python Program MUST Do All 7 Items:", 20, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.98, 6.05, 4.65, [
        {"runs": [("1. State Tuple: ", 17.5, True, HL_BLUE), ("Represent each state as ", 17.5, False, CHARCOAL), ("(Jug_A, Jug_B)", 17.5, True, HL_TEAL), (".", 17.5, False, CHARCOAL)]},
        {"runs": [("2. FIFO Queue: ", 17.5, True, HL_TEAL), ("Use ", 17.5, False, CHARCOAL), ("collections.deque()", 17.5, True, HL_BLUE), (" with append & popleft.", 17.5, False, CHARCOAL)]},
        {"runs": [("3. All 6 Successors: ", 17.5, True, NAVY), ("Generate all Fill, Empty & Pour states cleanly.", 17.5, False, CHARCOAL)]},
        {"runs": [("4. Visited Set: ", 17.5, True, HL_GREEN), ("Maintain ", 17.5, False, CHARCOAL), ("visited = set()", 17.5, True, HL_GREEN), (" to block duplicate states.", 17.5, False, CHARCOAL)]},
        {"runs": [("5. Parent Map: ", 17.5, True, HL_BLUE), ("Record ", 17.5, False, CHARCOAL), ("(parent_state, operation)", 17.5, True, HL_TEAL), (" to rebuild path.", 17.5, False, CHARCOAL)]},
        {"runs": [("6. Complete Printout: ", 17.5, True, NAVY), ("Display full operation list + ", 17.5, False, CHARCOAL), ("total steps required", 17.5, True, HL_RED), (".", 17.5, False, CHARCOAL)]},
        {"runs": [("7. True Search: ", 17.5, True, HL_RED), ("Never hardcode — BFS must discover path itself!", 17.5, True, HL_RED)]},
    ], size_pt=17.5, space_after=6)

    # Right vertical flowchart of BFS loop
    add_card(sl, 7.20, 1.38, 5.58, 5.40, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 7.36, 1.46, 5.26, 0.36, [("5-Stage Python BFS Flowchart", 19.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    flow_nodes = [
        ("1. Initialize", "queue = deque([(0,0)]),  visited = {(0,0)}", NAVY, WHITE),
        ("2. Dequeue Front", "state = queue.popleft()  [record explored]", ACCENT_BLUE, WHITE),
        ("3. Goal Check", "if a == target or b == target -> Backtrack Path!", GREEN_NODE, WHITE),
        ("4. Expand 6 Ops", "if nxt not in visited: mark, save parent, enqueue", TEAL, WHITE),
        ("5. Reconstruct Path", "Walk parent map Goal -> (0,0), reverse & print", AMBER_NODE, WHITE),
    ]
    for fi, (ftitle, fsub, fcol, tcol) in enumerate(flow_nodes):
        fy = 1.94 + fi * 0.96
        add_card(sl, 7.45, fy, 5.08, 0.72, fill=fcol, border=fcol, border_pt=1.0, radius=0.08)
        add_text_box(sl, 7.58, fy + 0.04, 4.82, 0.64, [
            (ftitle, 15.0, True, HL_DARK_AMBER if fcol == NAVY else WHITE, 1),
            (fsub, 13.5, False, WHITE, 0),
        ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        if fi < 4:
            add_arrow_box(sl, 9.86, fy + 0.73, 0.26, 0.21, color=NAVY, direction="down")
    add_notes(sl, "Walk through the 5-stage BFS flowchart so students see exact variable names matching the code on Slides 11 and 12.")

    # =========================================================================
    # SLIDE 11: PYTHON BFS SOLUTION — CORE QUEUE & TRANSITIONS
    # =========================================================================
    sl = next_slide("Python Solution (Part 1): FIFO Queue & Transitions", "PYTHON CODE • PART 1", mark_section="Python")
    add_python_panel(
        sl,
        "Python 3  •  Generic BFS Water Jug Solver (All Scenarios)",
        [
            "from collections import deque",
            "def bfs_water_jug(cap_a, cap_b, target):",
            "    start = (0, 0)",
            "    queue, visited = deque([start]), {start}",
            '    parent, explored = {start: (None, "Initial")}, []',
            "    while queue:",
            "        a, b = cur = queue.popleft()",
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
            "                queue.append(nxt)",
        ],
        "Why This Solves All 8:",
        [
            {"runs": [("Parameterized Caps: ", 16, True, NAVY), ("Works for ", 16, False, CHARCOAL), ("any (cap_a, cap_b, target)", 16, True, HL_TEAL), (" without changing logic!", 16, False, CHARCOAL)]},
            {"runs": [("O(1) Pop & Set: ", 16, True, HL_BLUE), ("deque.popleft()", 16, True, HL_BLUE), (" + ", 16, False, CHARCOAL), ("visited set", 16, True, HL_GREEN), (" keep search instant.", 16, False, CHARCOAL)]},
            {"runs": [("Zero Hardcoding: ", 16, True, HL_RED), ("Discovers shortest path automatically.", 16, False, CHARCOAL)]},
        ],
        "Scenario 1: Goal (4, 2) found\nExplored: 10 states | Min Steps: 4",
        code_size_pt=12.0,
    )
    add_notes(sl, "Walk through every line of Part 1 cleanly, pointing out that p_ab and p_ba prevent any invalid overflow states.")

    # =========================================================================
    # SLIDE 12: PYTHON BFS SOLUTION — PATH RECONSTRUCTION & MULTI-CASE RUN
    # =========================================================================
    sl = next_slide("Python Solution (Part 2): Path Backtrack & Testing", "PYTHON CODE • PART 2")
    add_python_panel(
        sl,
        "Python 3  •  Interactive Path Backtrack & User Scenario Runner",
        [
            "def show_solution(cap_a, cap_b, target):",
            '    """Reconstruct and print shortest Water Jug path cleanly."""',
            "    res = bfs_water_jug(cap_a, cap_b, target)",
            '    if not res: return print("No solution reachable!")',
            "    goal, parent, explored = res",
            "    path, node = [], goal",
            "    while node is not None:",
            "        prev, op = parent[node]",
            "        path.append((node, op)); node = prev",
            "    path.reverse()",
            '    print(f"Goal {goal} in {len(path)-1} steps (Explored {len(explored)})")',
            '    print("Path:", " -> ".join(f"{op}{st}" for st, op in path))',
            "",
            "try:                                     # Interactive user input!",
            '    ca  = int(input("Jug A capacity (L, e.g. 4): "))',
            '    cb  = int(input("Jug B capacity (L, e.g. 3): "))',
            '    tgt = int(input("Target volume  (L, e.g. 2): "))',
            "    show_solution(ca, cb, tgt)",
            'except ValueError: print("Please enter valid positive integers!")',
        ],
        "Option 1 (8-Puzzle) Adaptation:",
        [
            {"runs": [("Same BFS Loop: ", 16, True, NAVY), ("Keep ", 16, False, CHARCOAL), ("deque, visited, parent", 16, True, HL_TEAL), (" 100% identical!", 16, False, CHARCOAL)]},
            {"runs": [("Only Change Moves: ", 16, True, HL_BLUE), ("Use 9-tuple ", 16, False, CHARCOAL), ("(7,2,4,5,0,6,8,3,1)", 16, True, HL_BLUE), (" & swap blank 0.", 16, False, CHARCOAL)]},
            {"runs": [("Remember Tuple: ", 16, True, HL_GREEN), ("Use ", 16, False, CHARCOAL), ("tuple(board)", 16, True, HL_GREEN), (" so ", 16, False, CHARCOAL), ("visited", 16, True, HL_GREEN), (" can hash states!", 16, False, CHARCOAL)]},
        ],
        "(4,3->2): 4 steps | (0,0)->(0,3)->(3,0)->(3,3)->(4,2)\n(5,3->4): 6 steps | (0,0)->(5,0)->(2,3)->...->(4,3)\n(8,5->3): 2 steps | (0,0)->(8,0)->(3,5)",
        code_size_pt=13.0,
    )
    add_notes(sl, "Show students how easy path reconstruction is via parent[node], and explain how Option 1 (8-Puzzle) uses the exact same BFS skeleton with tuple states.")

    # =========================================================================
    # SLIDE 13: EXPECTED CONSOLE OUTPUT & RECORD OBSERVATIONS
    # =========================================================================
    sl = next_slide("Sample Console Output & Record Observation Format", "EXPECTED OUTPUT")
    add_card(sl, 0.55, 1.38, 7.15, 5.40, fill=RGBColor(15, 31, 56), border=TEAL, border_pt=1.5, radius=0.0)
    hdr13 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(7.15), Inches(0.38))
    hdr13.fill.solid(); hdr13.fill.fore_color.rgb = RGBColor(19, 78, 74); no_border(hdr13)
    add_text_box(sl, 0.72, 1.40, 6.80, 0.34, [("Verified Terminal Printout  •  Scenario 1 (4L, 3L -> 2L)", 14.5, True, RGBColor(153, 246, 228), 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    term_txt = (
        "Initial State : (0, 0)\n"
        "Goal State    : (4, 2)\n"
        "States Explored Order (10 states):\n"
        "  (0,0) -> (4,0) -> (0,3) -> (4,3) -> (1,3)\n"
        "  -> (3,0) -> (1,0) -> (3,3) -> (0,1) -> (4,2)\n\n"
        "Final Solution Path:\n"
        "  Step 0: Initial     -> (0, 0)\n"
        "  Step 1: Fill Jug B  -> (0, 3)\n"
        "  Step 2: Pour B -> A -> (3, 0)\n"
        "  Step 3: Fill Jug B  -> (3, 3)\n"
        "  Step 4: Pour B -> A -> (4, 2)  [GOAL!]\n"
        "Total Steps Required: 4"
    )
    add_text_box(sl, 0.74, 1.90, 6.80, 4.78, [(term_txt, 14.0, True, RGBColor(204, 251, 241), 0)], margin_in=0.0)

    add_card(sl, 7.90, 1.38, 4.88, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 8.08, 1.48, 4.52, 0.40, [("What to Write in Your Record:", 19.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 8.08, 1.98, 4.52, 4.65, [
        {"runs": [("Queue Growth: ", 16.5, True, HL_BLUE), ("Notice BFS explored ", 16.5, False, CHARCOAL), ("10 states", 16.5, True, HL_TEAL), (" across levels 0–4 before reaching ", 16.5, False, CHARCOAL), ("(4, 2)", 16.5, True, HL_GREEN), (".", 16.5, False, CHARCOAL)]},
        {"runs": [("Optimality Proof: ", 16.5, True, HL_GREEN), ("No shorter path (< 4 steps) exists for (4L, 3L -> 2L) because every depth 0–3 node was checked first!", 16.5, False, CHARCOAL)]},
        {"runs": [("Cycle Guard: ", 16.5, True, HL_RED), ("Without ", 16.5, False, CHARCOAL), ("visited", 16.5, True, HL_RED), (", Fill/Empty would ping-pong (0,0) ↔ (4,0) infinitely.", 16.5, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=10)
    add_notes(sl, "Show students this exact terminal layout so their output screenshots clearly satisfy all 5 bullet points of Task 02.")

    # =========================================================================
    # SLIDE 14: SUBMISSION CHECKLIST & VIVA PREP (Page 15)
    # =========================================================================
    sl = next_slide("Submission Requirements & Viva Preparation", "SUBMISSION & VIVA", mark_section="WrapUp")
    add_card(sl, 0.55, 1.38, 6.00, 5.40, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.60, 0.40, [("Practical Submission Checklist:", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 5.60, 4.60, [
        {"runs": [("Source Code: ", 18, True, NAVY), ("Clean, ", 18, False, CHARCOAL), ("well-commented Python code", 18, True, HL_GREEN), (" using a FIFO queue.", 18, False, CHARCOAL)]},
        {"runs": [("Test Coverage: ", 18, True, NAVY), ("Include screenshots of ", 18, False, CHARCOAL), ("2+ Initial/Goal or Scenarios", 18, True, HL_BLUE), (".", 18, False, CHARCOAL)]},
        {"runs": [("5 Output Fields: ", 18, True, NAVY), ("Ensure screenshots show ", 18, False, CHARCOAL), ("Explored Order, Path & Steps", 18, True, HL_TEAL), (".", 18, False, CHARCOAL)]},
        {"runs": [("Written Explanation: ", 18, True, NAVY), ("Explain queue operation & ", 18, False, CHARCOAL), ("shortest-path guarantee", 18, True, HL_RED), (".", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=12)

    add_card(sl, 6.75, 1.38, 6.03, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 6.95, 1.48, 5.63, 0.40, [("Key Viva Questions & Crisp Answers:", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 6.95, 2.00, 5.63, 4.60, [
        {"runs": [("Q1. Why collections.deque vs list? ", 17.5, True, HL_BLUE), ("deque.popleft() is ", 17.5, False, CHARCOAL), ("O(1)", 17.5, True, HL_GREEN), ("; Python list pop(0) is O(N).", 17.5, False, CHARCOAL)]},
        {"runs": [("Q2. Why does visited store tuples not lists? ", 17.5, True, HL_TEAL), ("Tuples are ", 17.5, False, CHARCOAL), ("immutable & hashable", 17.5, True, HL_GREEN), (" for fast set lookup.", 17.5, False, CHARCOAL)]},
        {"runs": [("Q3. What if target = 5L with (4L, 2L)? ", 17.5, True, HL_RED), ("BFS finishes exploring all states cleanly and returns ", 17.5, False, CHARCOAL), ("No Solution (Impossible)", 17.5, True, HL_RED), (".", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=12)
    add_notes(sl, "Briefly quiz students on O(1) deque.popleft(), tuple hashability for sets, and how BFS gracefully reports failure when capacities cannot measure the target.")

    # =========================================================================
    # SLIDE 15: CLOSING SLIDE
    # =========================================================================
    s_end = next_slide("Thank You", "PRACTICAL 2 COMPLETE")
    add_card(s_end, 1.45, 1.78, 10.43, 2.95, fill=NAVY, border=TEAL, border_pt=1.8, radius=0.06)
    add_text_box(
        s_end, 1.70, 2.00, 9.93, 2.50,
        [
            {"align": PP_ALIGN.CENTER, "space_after": 8, "runs": [("PRACTICAL 2 COMPLETE  •  SECE4221", 15.5, True, HL_DARK_TEAL)]},
            {"align": PP_ALIGN.CENTER, "space_after": 10, "runs": [("Thank You!", 40.0, True, WHITE)]},
            {"align": PP_ALIGN.CENTER, "space_after": 8, "runs": [("Submit FIFO-Queue Python Code, Exploration Logs & Record Explanation", 17.0, True, HL_DARK_AMBER)]},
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
    add_notes(s_end, "Remind students to attach screenshots of their BFS exploration trace and step counts for their assigned scenario in the practical record.")

    # =========================================================================
    # POPULATE INTERACTIVE TABLE OF CONTENTS (Slide 2)
    # =========================================================================
    toc_cards = [
        ("Foundations & Objective (Slides 3–4)", "General lab instructions, strict non-hardcoding rule, FIFO Queue mechanics & BFS tree order diagram", "PartA", NAVY, LIGHT_BLUE_BG),
        ("Task 01: BFS Problems (Slide 5)", "State representations & moves for 8-Puzzle, Water Jug Problem & custom Grid/Graph search", "Task1", TEAL, LIGHT_TEAL_BG),
        ("Task 02 & All 8 Scenarios (Slides 6–10)", "5 mandatory outputs, optimality proof, common rules, all 8 Jug scenarios & Worked Scenario 1 trace", "Task2", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("Python BFS Code & Output (Slides 11–13)", "Complete deque BFS solver, parent path backtrack, 8-Puzzle tip & verified Scenario 1 console output", "Python", GREEN_NODE, LIGHT_GREEN_BG),
        ("Checklist, Viva & Closing (Slides 14–15)", "Submission checklist, viva answers (deque O(1), hashable tuples) & interactive navigation", "WrapUp", AMBER_NODE, LIGHT_AMBER_BG),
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

    add_notes(toc_slide, "Use these clickable cards on Slide 2 to jump directly to Task 01, the 8 Water Jug scenarios, or the Python BFS solution slides.")

    prs.save(out_pptx)
    print(f"Saved Practical 2 PPTX ({TOTAL_SLIDES} slides) -> {out_pptx}")


if __name__ == "__main__":
    build_presentation()
