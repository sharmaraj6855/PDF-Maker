#!/usr/bin/env python3
"""
Builds Module-2.pptx matching the exact template, Slide Master, fonts (Cambria),
PPSU School of Engineering logo header, easy-to-understand sentences, real-life
examples, tables, and diagrams of Module-1.pptx.
"""

import copy
import os
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.util import Inches, Pt


NAVY = RGBColor(30, 58, 138)
DARK_TEXT = RGBColor(15, 23, 42)
RED_HL = RGBColor(255, 0, 0)
GREEN_HL = RGBColor(0, 176, 80)
BLUE_HL = RGBColor(2, 132, 199)
AMBER_HL = RGBColor(180, 83, 9)
WHITE = RGBColor(255, 255, 255)
ROW_ALT = RGBColor(239, 246, 255)
ROW_WHITE = RGBColor(255, 255, 255)


def delete_slide(prs: Presentation, slide_index: int):
    """Cleanly removes a slide by index from a Presentation."""
    slide_id_list = prs.slides._sldIdLst
    sldId = slide_id_list[slide_index]
    rId = sldId.rId
    prs.part.drop_rel(rId)
    slide_id_list.remove(sldId)


def clone_ppsu_logo(source_slide, target_slide):
    """Clones the top-right PPSU + School of Engineering Group 3 shape onto target_slide."""
    src_grp = None
    for sh in source_slide.shapes:
        if sh.shape_type == 6:  # GROUP
            src_grp = sh
            break
    if src_grp is None:
        return

    # Copy any image relationships referenced inside the group
    rId_map = {}
    for rel in source_slide.part.rels.values():
        if rel.reltype == RT.IMAGE:
            new_rId = target_slide.part.relate_to(rel.target_part, RT.IMAGE)
            rId_map[rel.rId] = new_rId

    grp_copy = copy.deepcopy(src_grp._element)
    for el in grp_copy.iter():
        embed = el.get(qn("r:embed"))
        if embed and embed in rId_map:
            el.set(qn("r:embed"), rId_map[embed])

    target_slide.shapes._spTree.append(grp_copy)


def set_title(slide, text: str, size_pt: float = 36.0):
    title_sh = slide.shapes.title
    if title_sh is None:
        return
    tf = title_sh.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text
    run.font.name = "Cambria"
    run.font.size = Pt(size_pt)
    run.font.bold = True
    run.font.color.rgb = DARK_TEXT


def get_body_shape(slide):
    for sh in slide.placeholders:
        if sh.placeholder_format.idx == 1:
            return sh
    return None


def add_bullets(
    body_shape,
    items: list,
    base_size: float = 24.0,
    left_in: float | None = None,
    top_in: float | None = None,
    width_in: float | None = None,
    height_in: float | None = None,
):
    """
    Populates a text placeholder with clean Cambria paragraphs.
    Each item is a tuple: (level, text, bold, color_rgb, custom_size_pt)
    """
    if left_in is not None:
        body_shape.left = Inches(left_in)
    if top_in is not None:
        body_shape.top = Inches(top_in)
    if width_in is not None:
        body_shape.width = Inches(width_in)
    if height_in is not None:
        body_shape.height = Inches(height_in)

    tf = body_shape.text_frame
    tf.clear()
    tf.word_wrap = True

    for idx, entry in enumerate(items):
        lvl, text, bold, color, sz = entry
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.level = lvl
        p.space_after = Pt(6 if lvl == 0 else 4)
        run = p.add_run()
        run.text = text
        run.font.name = "Cambria"
        run.font.size = Pt(sz if sz else (base_size if lvl == 0 else base_size - 2))
        run.font.bold = bold
        run.font.color.rgb = color if color else DARK_TEXT


def add_styled_table(
    slide,
    rows_data: list[list[str]],
    left_in: float,
    top_in: float,
    width_in: float,
    height_in: float,
    col_widths_in: list[float] | None = None,
    font_size: float = 17.0,
    header_color: RGBColor = NAVY,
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
            cell.fill.solid()
            if r_i == 0:
                cell.fill.fore_color.rgb = header_color
            else:
                cell.fill.fore_color.rgb = ROW_ALT if (r_i % 2 == 1) else ROW_WHITE

            tf = cell.text_frame
            tf.word_wrap = True
            tf.margin_left = Inches(0.10)
            tf.margin_right = Inches(0.10)
            tf.margin_top = Inches(0.06)
            tf.margin_bottom = Inches(0.06)
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            run = p.add_run()
            run.text = val
            run.font.name = "Cambria"
            run.font.size = Pt(font_size if r_i > 0 else font_size + 1)
            run.font.bold = (r_i == 0 or c_i == 0)
            run.font.color.rgb = WHITE if r_i == 0 else DARK_TEXT
    return tbl


def update_cover_slide(slide, banner_path: str):
    """Updates Slide 1 cover text and cover image for Module 02."""
    for idx, sh in enumerate(slide.shapes):
        if sh.shape_type == 13 and sh.top.inches > 0.8 and sh.width.inches > 10:
            # Replace cover banner image cleanly at exact position/size
            l, t, w, h = sh.left, sh.top, sh.width, sh.height
            sp = sh._element
            sp.getparent().remove(sp)
            slide.shapes.add_picture(banner_path, l, t, w, h)
            break

    # Update text shapes
    for sh in slide.shapes:
        if not sh.has_text_frame:
            continue
        txt = sh.text_frame.text
        if "INTRODUCTION TO AI" in txt or "M:I" in txt:
            tf = sh.text_frame
            tf.clear()
            p = tf.paragraphs[0]
            r1 = p.add_run()
            r1.text = "M:II STATE SPACE & HEURISTIC SEARCH\n"
            r1.font.size = Pt(40)
            r1.font.bold = True
            r1.font.color.rgb = RGBColor(235, 221, 195)
            r2 = p.add_run()
            r2.text = "SECE4221 - Artificial Intelligence"
            r2.font.size = Pt(34)
            r2.font.color.rgb = RGBColor(235, 221, 195)
        elif "Module - 01" in txt:
            tf = sh.text_frame
            tf.clear()
            p = tf.paragraphs[0]
            r = p.add_run()
            r.text = "Module - 02"
            r.font.bold = True
            r.font.size = Pt(28)


def highlight_module2_on_syllabus_slide(slide):
    """Highlights Row 2 (Module 2) on Slide 3 Course Content table."""
    for sh in slide.shapes:
        if sh.has_table:
            tbl = sh.table
            if len(tbl.rows) >= 3:
                for c_i in range(len(tbl.columns)):
                    cell = tbl.cell(2, c_i)
                    cell.fill.solid()
                    cell.fill.fore_color.rgb = RGBColor(254, 243, 199)
                    for p in cell.text_frame.paragraphs:
                        for r in p.runs:
                            r.font.bold = True
                            r.font.color.rgb = NAVY


def build_module2_deck(template_pptx: str, output_pptx: str, assets_dir: str):
    prs = Presentation(template_pptx)
    title_content_layout = prs.slide_layouts[1]

    # Save reference to Slide 4 (index 3) to clone its Group 3 PPSU logo before deleting slides
    logo_ref_slide = prs.slides[3]

    # Update Slide 1 & Slide 3
    update_cover_slide(prs.slides[0], os.path.join(assets_dir, "cover_banner.png"))
    highlight_module2_on_syllabus_slide(prs.slides[2])

    # Remove Module-1 content slides (indices 3..50 -> keep Slides 1, 2, 3)
    # Wait: keep Slide 4 temporarily as index 3 until we finish cloning logos!
    for i in range(len(prs.slides) - 1, 3, -1):
        delete_slide(prs, i)

    def new_slide(title_text: str, title_size: float = 36.0):
        sl = prs.slides.add_slide(title_content_layout)
        clone_ppsu_logo(logo_ref_slide, sl)
        set_title(sl, title_text, size_pt=title_size)
        return sl

    # ================= SLIDE 4: Module 2 Overview =================
    sl = new_slide("Module 02: Topics Overview")
    add_bullets(get_body_shape(sl), [
        (0, "Course: SECE4221 – Artificial Intelligence  |  Hours: 07  |  Weightage: 15%", True, BLUE_HL, 24),
        (0, "What we will learn in this module:", True, DARK_TEXT, 25),
        (1, "Defining Problems as a State Space Search (8-Puzzle, Water Jug)", False, DARK_TEXT, 23),
        (1, "Production Systems: Architecture, Control & Search Strategies", False, DARK_TEXT, 23),
        (1, "Uninformed (Blind) Search: Breadth-First Search (BFS) & Depth-First Search (DFS)", False, DARK_TEXT, 23),
        (1, "Heuristic Search: Hill Climbing (Simple, Steepest Ascent & Pitfalls)", False, DARK_TEXT, 23),
        (1, "Best-First Search (Greedy) & A* Search Algorithm", False, DARK_TEXT, 23),
    ])

    # ================= SLIDE 5: Problem Solving in AI =================
    sl = new_slide("What is Problem Solving in AI?")
    add_bullets(get_body_shape(sl), [
        (0, "In daily life, solving a problem means going from where we are now to where we want to be.", False, DARK_TEXT, 25),
        (0, "An AI agent solves a problem in 3 simple steps:", True, NAVY, 25),
        (1, "Start State: Where the problem begins.", False, DARK_TEXT, 23),
        (1, "Actions (Moves): Steps the agent can take.", False, DARK_TEXT, 23),
        (1, "Goal State: The final solution we want to reach.", False, DARK_TEXT, 23),
        (0, "Real-Life Example: Travelling from Surat to PPSU Campus", True, GREEN_HL, 25),
        (1, "Start = Surat  |  Actions = Driving via different roads  |  Goal = Reaching PPSU", False, DARK_TEXT, 23),
        (0, "Finding the right sequence of steps from Start to Goal is called Search.", True, RED_HL, 24),
    ])

    # ================= SLIDE 6: Defining Problems as State Space Search =================
    sl = new_slide("Defining a Problem as State Space Search")
    add_bullets(get_body_shape(sl), [
        (0, "To let a computer solve a problem, we define it using 5 formal components:", False, DARK_TEXT, 24),
    ], height_in=0.75)
    add_styled_table(
        sl,
        [
            ["Component", "Easy Meaning", "Real-Life Example (GPS Route)"],
            ["1. Initial State", "Starting situation of the agent.", "Your car is at Surat Railway Station."],
            ["2. Actions", "Legal moves allowed from a state.", "Turn left, go straight, take NH-48."],
            ["3. Transition Model", "What happens after taking an action.", "Going via NH-48 takes you to Kamrej."],
            ["4. Goal Test", "Checks if we reached the goal.", "Are we at PPSU Main Gate? (Yes/No)"],
            ["5. Path Cost", "Total cost (distance, time, or steps).", "Total distance = 47 km (or 55 minutes)."],
        ],
        left_in=0.57, top_in=2.45, width_in=12.18, height_in=4.35,
        col_widths_in=[2.7, 4.5, 4.98], font_size=17.0
    )

    # ================= SLIDE 7: What is State Space? =================
    sl = new_slide("What is a State Space?")
    add_bullets(get_body_shape(sl), [
        (0, "State: A snapshot of the problem at any given moment.", True, BLUE_HL, 26),
        (0, "State Space: The collection of ALL possible states reachable from the start state.", True, RED_HL, 26),
        (0, "State Space Graph / Tree:", True, DARK_TEXT, 25),
        (1, "Nodes (circles) represent states.", False, DARK_TEXT, 23),
        (1, "Edges (arrows) represent valid actions or moves.", False, DARK_TEXT, 23),
        (1, "A path is a sequence of actions leading from Start State to Goal State.", False, DARK_TEXT, 23),
        (0, "Real-Life Analogy: A metro map where stations are States and train lines are Actions.", True, GREEN_HL, 24),
    ])

    # ================= SLIDE 8: Example 1 - 8-Puzzle =================
    sl = new_slide("Example 1: The 8-Puzzle Problem")
    add_bullets(get_body_shape(sl), [
        (0, "A 3×3 board has 8 numbered tiles (1–8) and 1 empty blank space.", False, DARK_TEXT, 24),
        (0, "State Space Formulation:", True, NAVY, 24),
        (1, "States: Any arrangement of the 8 tiles and blank space.", False, DARK_TEXT, 22),
        (1, "Initial State: Shuffled starting board.", False, DARK_TEXT, 22),
        (1, "Actions: Move the blank space Up, Down, Left, or Right.", False, DARK_TEXT, 22),
        (1, "Goal Test: Are tiles arranged in order (1 to 8)?", False, DARK_TEXT, 22),
        (1, "Path Cost: Each tile move costs 1 step.", False, DARK_TEXT, 22),
    ], width_in=7.6)
    add_styled_table(
        sl,
        [
            ["Start", "State", ""],
            ["7", "2", "4"],
            ["5", " ", "6"],
            ["8", "3", "1"],
        ],
        left_in=8.55, top_in=1.95, width_in=1.95, height_in=2.1, font_size=18.0, header_color=AMBER_HL
    )
    add_styled_table(
        sl,
        [
            ["Goal", "State", ""],
            ["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", " "],
        ],
        left_in=10.85, top_in=1.95, width_in=1.95, height_in=2.1, font_size=18.0, header_color=GREEN_HL
    )

    # ================= SLIDE 9: Example 2 - Water Jug Problem =================
    sl = new_slide("Example 2: The Water Jug Problem")
    add_bullets(get_body_shape(sl), [
        (0, "Problem: You have two unmarked jugs: a 4-Litre jug and a 3-Litre jug.", True, BLUE_HL, 25),
        (0, "Goal: Measure exactly 2 Litres of water in the 4-Litre jug.", True, GREEN_HL, 25),
        (0, "State Representation: (x, y)", True, DARK_TEXT, 25),
        (1, "x = water currently in the 4-Litre jug  (0 ≤ x ≤ 4)", False, DARK_TEXT, 23),
        (1, "y = water currently in the 3-Litre jug  (0 ≤ y ≤ 3)", False, DARK_TEXT, 23),
        (0, "Allowed Operations (Rules):", True, NAVY, 25),
        (1, "Fill any jug completely from a tap.", False, DARK_TEXT, 22),
        (1, "Empty any jug onto the ground.", False, DARK_TEXT, 22),
        (1, "Pour water from one jug into the other until it is full or empty.", False, DARK_TEXT, 22),
    ])

    # ================= SLIDE 10: Water Jug Diagram =================
    sl = new_slide("Water Jug Problem: Step-by-Step Solution")
    get_body_shape(sl).text_frame.clear()
    sl.shapes.add_picture(
        os.path.join(assets_dir, "water_jug_diagram.png"),
        Inches(0.75), Inches(1.75), width=Inches(11.83)
    )

    # ================= SLIDE 11: Production Systems =================
    sl = new_slide("Production Systems in AI")
    add_bullets(get_body_shape(sl), [
        (0, "A Production System is a simple rule-based framework used by AI to solve problems step by step.", False, DARK_TEXT, 24),
        (0, "It has 3 main components:", True, NAVY, 25),
        (1, "1. Production Rules: Knowledge written as IF <condition> THEN <action>.", True, DARK_TEXT, 23),
        (1, "2. Global Database (Working Memory): Stores current facts and problem state.", True, DARK_TEXT, 23),
        (1, "3. Control Strategy: Decides WHICH rule to run next when multiple rules match.", True, DARK_TEXT, 23),
        (0, "Real-Life Example (AC Thermostat):", True, GREEN_HL, 24),
        (1, "IF Room Temp > 26°C  THEN  Turn ON Cooling Compressor.", False, DARK_TEXT, 22),
    ])

    # ================= SLIDE 12: Production System Architecture Diagram =================
    sl = new_slide("Architecture of a Production System")
    get_body_shape(sl).text_frame.clear()
    sl.shapes.add_picture(
        os.path.join(assets_dir, "production_system_diagram.png"),
        Inches(0.95), Inches(1.75), width=Inches(11.4)
    )

    # ================= SLIDE 13: Control & Search Strategies =================
    sl = new_slide("Control & Search Strategies")
    add_bullets(get_body_shape(sl), [
        (0, "Often, more than one production rule can match the current state.", False, DARK_TEXT, 25),
        (0, "A good Control Strategy must have two key qualities:", True, NAVY, 26),
        (1, "1. It should cause motion: Each step must move the state forward — never get stuck in an infinite loop (e.g., filling and emptying the same jug forever!).", False, DARK_TEXT, 23),
        (1, "2. It should be systematic: It must explore paths in an organized order so the goal is not missed.", False, DARK_TEXT, 23),
        (0, "Conflict Resolution Rules (when 2+ rules match):", True, BLUE_HL, 24),
        (1, "Rule Order (top-most rule first), Specificity (most detailed rule first), or Recency.", False, DARK_TEXT, 22),
    ])

    # ================= SLIDE 14: Characteristics of AI Problems =================
    sl = new_slide("Characteristics of AI Problems")
    add_bullets(get_body_shape(sl), [
        (0, "Before choosing a search strategy, we check the nature of the problem:", False, DARK_TEXT, 23),
    ], height_in=0.65)
    add_styled_table(
        sl,
        [
            ["Characteristic", "Simple Question", "Real-Life Example"],
            ["Decomposability", "Can we break it into smaller independent parts?", "Cleaning a house room by room."],
            ["Recoverability", "Can we undo a wrong step easily?", "Undo in 8-Puzzle vs Chess (cannot undo)."],
            ["Predictability", "Do we know the exact outcome of an action?", "8-Puzzle (Yes) vs Weather / Dice (No)."],
            ["Good vs Best Solution", "Do we need ANY solution or the BEST one?", "Find any path vs Shortest Google Maps path."],
            ["Role of Knowledge", "How much domain knowledge is needed?", "Scanning barcodes vs Medical diagnosis."],
        ],
        left_in=0.57, top_in=2.38, width_in=12.18, height_in=4.55,
        col_widths_in=[2.8, 4.7, 4.68], font_size=16.5
    )

    # ================= SLIDE 15: Uninformed vs Informed Search =================
    sl = new_slide("Two Categories of Search Strategies")
    add_styled_table(
        sl,
        [
            ["Feature", "Uninformed (Blind) Search", "Informed (Heuristic) Search"],
            ["Domain Knowledge", "No extra clue about where the goal is.", "Uses a heuristic guess h(n) toward goal."],
            ["How it Searches", "Checks states blindly in a fixed order.", "Prioritizes promising states first."],
            ["Speed & Efficiency", "Slower; explores many unwanted nodes.", "Much faster; skips unpromising paths."],
            ["Real-Life Analogy", "Looking for a friend's house without a map.", "Using street signboards & GPS distance."],
            ["Algorithms", "BFS, DFS", "Hill Climbing, Best-First Search, A*"],
        ],
        left_in=0.57, top_in=2.00, width_in=12.18, height_in=4.70,
        col_widths_in=[2.6, 4.79, 4.79], font_size=18.0
    )

    # ================= SLIDE 16: Breadth-First Search (BFS) =================
    sl = new_slide("Breadth-First Search (BFS)")
    add_bullets(get_body_shape(sl), [
        (0, "BFS explores the search tree level by level from top to bottom.", True, BLUE_HL, 25),
        (0, "How BFS Works:", True, NAVY, 25),
        (1, "Uses a Queue (FIFO — First In, First Out).", False, DARK_TEXT, 23),
        (1, "Visits the Start node first, then ALL its direct neighbors (Level 1), then Level 2, and so on.", False, DARK_TEXT, 23),
        (0, "Real-Life Example: Finding a Lost Phone at Home", True, GREEN_HL, 24),
        (1, "First check every room on the ground floor completely before climbing up to the first floor.", False, DARK_TEXT, 22),
        (0, "Also used in: LinkedIn / Facebook mutual friend suggestions (1st degree, then 2nd degree!).", True, DARK_TEXT, 22),
    ])

    # ================= SLIDE 17: BFS Properties =================
    sl = new_slide("BFS: Properties & Performance")
    add_bullets(get_body_shape(sl), [
        (0, "Let b = branching factor (choices per node), d = depth of goal.", False, DARK_TEXT, 23),
    ], height_in=0.65)
    add_styled_table(
        sl,
        [
            ["Property", "BFS Result", "Easy Explanation"],
            ["Completeness", "YES (Complete)", "Always finds a solution if one exists (when b is finite)."],
            ["Optimality", "YES (for equal costs)", "Finds the shallowest path with fewest steps."],
            ["Time Complexity", "O(b^d)", "Checks all nodes up to depth d."],
            ["Space Complexity", "O(b^d)", "Must store an entire level in memory (High Memory!)."],
            ["Main Drawback", "High Memory Usage", "Runs out of RAM quickly on very large trees."],
        ],
        left_in=0.57, top_in=2.38, width_in=12.18, height_in=4.45,
        col_widths_in=[2.7, 3.2, 6.28], font_size=17.5
    )

    # ================= SLIDE 18: Depth-First Search (DFS) =================
    sl = new_slide("Depth-First Search (DFS)")
    add_bullets(get_body_shape(sl), [
        (0, "DFS explores as deep as possible down one branch before turning back.", True, GREEN_HL, 25),
        (0, "How DFS Works:", True, NAVY, 25),
        (1, "Uses a Stack (LIFO — Last In, First Out) or recursion.", False, DARK_TEXT, 23),
        (1, "Picks one path and follows it to a dead end; if goal is not found, it backtracks to try the next branch.", False, DARK_TEXT, 23),
        (0, "Real-Life Example: Walking Inside a Maze", True, BLUE_HL, 24),
        (1, "Walk straight down one corridor until you hit a wall, then step back to the last junction and try another turn.", False, DARK_TEXT, 22),
    ])

    # ================= SLIDE 19: DFS Properties =================
    sl = new_slide("DFS: Properties & Performance")
    add_bullets(get_body_shape(sl), [
        (0, "Let b = branching factor, m = maximum depth of the tree.", False, DARK_TEXT, 23),
    ], height_in=0.65)
    add_styled_table(
        sl,
        [
            ["Property", "DFS Result", "Easy Explanation"],
            ["Completeness", "NO (Not Complete)", "Can get trapped forever in an infinite branch or loop."],
            ["Optimality", "NO (Not Optimal)", "May find a long deep path even if a short path exists."],
            ["Time Complexity", "O(b^m)", "Worst case explores the whole deep tree."],
            ["Space Complexity", "O(b × m)", "Very LOW memory! Only stores current path + siblings."],
            ["Main Advantage", "Memory Efficient", "Great when memory is small and goals sit deep."],
        ],
        left_in=0.57, top_in=2.38, width_in=12.18, height_in=4.45,
        col_widths_in=[2.7, 3.2, 6.28], font_size=17.5
    )

    # ================= SLIDE 20: BFS vs DFS Diagram =================
    sl = new_slide("BFS vs DFS: Traversal Order Diagram")
    get_body_shape(sl).text_frame.clear()
    sl.shapes.add_picture(
        os.path.join(assets_dir, "bfs_dfs_diagram.png"),
        Inches(0.65), Inches(1.75), width=Inches(12.0)
    )

    # ================= SLIDE 21: BFS vs DFS Comparison Table =================
    sl = new_slide("BFS vs DFS: Quick Comparison")
    add_styled_table(
        sl,
        [
            ["Feature", "Breadth-First Search (BFS)", "Depth-First Search (DFS)"],
            ["Data Structure", "Queue (FIFO)", "Stack (LIFO) / Recursion"],
            ["Search Pattern", "Level by level (Wide first)", "Branch by branch (Deep first)"],
            ["Memory Required", "High — O(b^d)", "Low — O(b × m)"],
            ["Finds Shortest Path?", "Yes (for equal step cost)", "No guarantee"],
            ["Risk of Infinite Loop?", "No (if graph is finite)", "Yes (without depth limit / visited set)"],
            ["Best Used When", "Goal is near the start state.", "Memory is limited or goal is deep."],
        ],
        left_in=0.57, top_in=1.88, width_in=12.18, height_in=5.00,
        col_widths_in=[2.8, 4.69, 4.69], font_size=17.0
    )

    # ================= SLIDE 22: Heuristic Function h(n) =================
    sl = new_slide("What is a Heuristic Function h(n)?")
    add_bullets(get_body_shape(sl), [
        (0, "Heuristic = A smart guess or 'rule of thumb' that estimates how close a state is to the goal.", True, RED_HL, 25),
        (0, "Notation: h(n) = Estimated cost from current node n to the Goal.", True, BLUE_HL, 24),
        (0, "Why do we need heuristics?", True, NAVY, 24),
        (1, "Blind search (BFS/DFS) wastes time checking useless paths.", False, DARK_TEXT, 22),
        (1, "Heuristics guide the search directly toward the most promising direction.", False, DARK_TEXT, 22),
        (0, "Real-Life Example (Surat to PPSU):", True, GREEN_HL, 24),
        (1, "Straight-line (air) distance on a map is a heuristic h(n) — it tells you which city is closer to PPSU even before checking traffic!", False, DARK_TEXT, 22),
    ])

    # ================= SLIDE 23: Hill Climbing =================
    sl = new_slide("Hill Climbing Search")
    add_bullets(get_body_shape(sl), [
        (0, "Hill Climbing is a greedy local search algorithm that always moves 'uphill' toward a better state.", True, BLUE_HL, 25),
        (0, "Simple Rule: Look at neighbor states. Move to one that improves the heuristic value. Stop when no neighbor is better.", False, DARK_TEXT, 23),
        (0, "Real-Life Analogy: Climbing a Mountain in Thick Fog", True, GREEN_HL, 24),
        (1, "You cannot see the full mountain peak. You only look at the ground near your feet and always take a step upward until every direction goes down.", False, DARK_TEXT, 22),
        (0, "Key Feature: Uses almost zero memory (only remembers current state — no search tree!).", True, RED_HL, 23),
    ])

    # ================= SLIDE 24: Types of Hill Climbing =================
    sl = new_slide("Types of Hill Climbing")
    add_styled_table(
        sl,
        [
            ["Type", "How It Chooses Next Move", "Advantage / Tradeoff"],
            ["1. Simple Hill Climbing", "Checks neighbors one by one and picks the FIRST better state.", "Very fast, but may miss a much steeper path."],
            ["2. Steepest-Ascent Hill Climbing", "Checks ALL neighbors first, then picks the BEST improvement.", "Better path quality, slightly more work per step."],
            ["3. Stochastic Hill Climbing", "Picks randomly among uphill neighbors (weighted by steepness).", "Helps avoid getting trapped in the same bad path."],
        ],
        left_in=0.57, top_in=2.10, width_in=12.18, height_in=4.30,
        col_widths_in=[3.3, 4.9, 3.98], font_size=18.0
    )

    # ================= SLIDE 25: Hill Climbing Landscape Diagram =================
    sl = new_slide("Problems / Pitfalls in Hill Climbing")
    get_body_shape(sl).text_frame.clear()
    sl.shapes.add_picture(
        os.path.join(assets_dir, "hill_climbing_diagram.jpg"),
        Inches(0.55), Inches(1.75), width=Inches(7.7)
    )
    tb = sl.shapes.add_textbox(Inches(8.45), Inches(1.80), Inches(4.5), Inches(5.1))
    add_bullets(tb, [
        (0, "3 Classic Traps:", True, RED_HL, 22),
        (1, "Local Maximum: A small peak higher than neighbors, but lower than the true Global Maximum.", False, DARK_TEXT, 18),
        (1, "Plateau: A flat area where all neighbors have the same value — climber doesn't know which way to go.", False, DARK_TEXT, 18),
        (1, "Ridge / Shoulder: A narrow slope where single-step moves go downhill.", False, DARK_TEXT, 18),
    ], base_size=20)

    # ================= SLIDE 26: Solutions to Hill Climbing Pitfalls =================
    sl = new_slide("Fixing Hill Climbing Problems")
    add_bullets(get_body_shape(sl), [
        (0, "How can we help the climber escape a Local Maximum or Plateau?", True, NAVY, 25),
        (1, "1. Random-Restart Hill Climbing: Restart climbing from different random starting points and keep the best peak found ('If at first you don't succeed, try elsewhere!').", False, DARK_TEXT, 22),
        (1, "2. Backtracking: Remember earlier paths and step back to try another direction.", False, DARK_TEXT, 22),
        (1, "3. Big Jumps / Random Walk: Take a larger random step to cross a flat plateau.", False, DARK_TEXT, 22),
        (1, "4. Simulated Annealing: Occasionally allow a small 'downhill' move early on to escape local traps.", True, GREEN_HL, 22),
    ])

    # ================= SLIDE 27: Best-First Search (Greedy) =================
    sl = new_slide("Best-First Search (Greedy Search)")
    add_bullets(get_body_shape(sl), [
        (0, "Best-First Search keeps a list (Priority Queue) of open states and always expands the most promising node first.", True, BLUE_HL, 24),
        (0, "Greedy Best-First Evaluation Function:  f(n) = h(n)", True, RED_HL, 25),
        (1, "It looks ONLY at the estimated distance to the goal h(n), ignoring how far we already walked!", False, DARK_TEXT, 22),
        (0, "Real-Life Example:", True, GREEN_HL, 24),
        (1, "Choosing a road only because it points straight toward PPSU — even if that road later hits a long detour or traffic jam.", False, DARK_TEXT, 22),
        (0, "Pros & Cons: Very fast, but NOT always optimal (can get tricked by greedy shortcuts).", True, DARK_TEXT, 22),
    ])

    # ================= SLIDE 28: A* Search Algorithm =================
    sl = new_slide("The A* Search Algorithm")
    add_bullets(get_body_shape(sl), [
        (0, "A* (pronounced 'A-Star') is the most popular pathfinding algorithm in AI and GPS apps.", True, GREEN_HL, 24),
        (0, "A* combines BOTH past cost and future estimate:", True, NAVY, 24),
        (0, "Evaluation Formula:    f(n) = g(n) + h(n)", True, RED_HL, 28),
        (1, "g(n) = Exact distance already travelled from Start to node n.", False, DARK_TEXT, 23),
        (1, "h(n) = Heuristic (estimated) distance from node n to the Goal.", False, DARK_TEXT, 23),
        (1, "f(n) = Estimated total cost of the cheapest path passing through node n.", False, DARK_TEXT, 23),
        (0, "At every step, A* picks the node with the SMALLEST f(n) value!", True, BLUE_HL, 24),
    ])

    # ================= SLIDE 29: A* Real-Life Map Diagram =================
    sl = new_slide("A* Real-Life Example: Surat to PPSU")
    get_body_shape(sl).text_frame.clear()
    sl.shapes.add_picture(
        os.path.join(assets_dir, "astar_map_diagram.png"),
        Inches(0.65), Inches(1.70), width=Inches(12.0)
    )

    # ================= SLIDE 30: Optimality of A* =================
    sl = new_slide("When is A* Guaranteed Optimal?")
    add_bullets(get_body_shape(sl), [
        (0, "A* always finds the shortest optimal path when its heuristic satisfies two rules:", False, DARK_TEXT, 24),
        (0, "1. Admissibility (Never Overestimate):", True, GREEN_HL, 25),
        (1, "h(n) ≤ h*(n) — The guessed distance must never be larger than the true remaining distance.", False, DARK_TEXT, 22),
        (1, "Real-Life Proof: Straight-line air distance between two cities can NEVER be longer than the real road!", False, BLUE_HL, 22),
        (0, "2. Consistency (Monotonicity):", True, GREEN_HL, 25),
        (1, "h(n) ≤ cost(n → n') + h(n') — Estimates stay smooth along every road step (triangle inequality).", False, DARK_TEXT, 22),
        (0, "If h(n) is admissible and consistent, A* is BOTH Complete and Optimal!", True, RED_HL, 24),
    ])

    # ================= SLIDE 31: Comparison of All Search Algorithms =================
    sl = new_slide("Summary Table: Search Algorithms")
    add_styled_table(
        sl,
        [
            ["Algorithm", "Formula / Idea", "Complete?", "Optimal?", "Memory"],
            ["BFS", "Level by level (Queue)", "Yes", "Yes (unit cost)", "High O(b^d)"],
            ["DFS", "Deep first (Stack)", "No", "No", "Low O(bm)"],
            ["Hill Climbing", "Best local neighbor", "No", "No (Local max)", "Very Low O(1)"],
            ["Greedy Best-First", "f(n) = h(n)", "No", "No", "High O(b^m)"],
            ["A* Search", "f(n) = g(n) + h(n)", "Yes", "Yes (if admissible)", "High O(b^d)"],
        ],
        left_in=0.57, top_in=1.95, width_in=12.18, height_in=4.70,
        col_widths_in=[2.5, 3.0, 1.8, 2.5, 2.38], font_size=17.0
    )

    # ================= SLIDE 32: Summary & Practice Quiz =================
    sl = new_slide("Module 02 Summary & Quick Quiz")
    add_bullets(get_body_shape(sl), [
        (0, "Key Takeaways:", True, NAVY, 23),
        (1, "State Space defines Initial State, Actions, Transition Model, Goal Test & Path Cost.", False, DARK_TEXT, 20),
        (1, "Production Systems run a Recognize–Act cycle using Rules, Working Memory & Control Strategy.", False, DARK_TEXT, 20),
        (1, "BFS (Queue) finds shortest unit paths; DFS (Stack) saves memory; Hill Climbing gets stuck at Local Maxima.", False, DARK_TEXT, 20),
        (1, "A* uses f(n) = g(n) + h(n) and guarantees the optimal path when h(n) is admissible.", True, GREEN_HL, 20),
        (0, "Quick Class Quiz:", True, RED_HL, 22),
        (1, "Q1. Which data structure does BFS use?   |   Q2. Why can Hill Climbing fail to find the best peak?", False, DARK_TEXT, 19),
        (1, "Q3. In A*, if g(n)=20 and h(n)=15, what is f(n)?   |   Q4. Name 3 rules in the Water Jug problem.", False, DARK_TEXT, 19),
    ])

    # Finally remove the temporary Slide 4 placeholder from Module-1 (index 3)
    delete_slide(prs, 3)

    prs.save(output_pptx)
    return output_pptx, len(prs.slides)


if __name__ == "__main__":
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    template = os.path.join(root, "Module-1.pptx")
    out_file = os.path.join(root, "Module-2.pptx")
    assets = os.path.join(root, "assets", "images", "module_02")
    saved, count = build_module2_deck(template, out_file, assets)
    print(f"Created {saved} with {count} slides!")
