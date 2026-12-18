#!/usr/bin/env python3
"""
Applies consistent heading alignment and targeted RED keyword/phrase highlights
to EVERY slide across ALL 8 PowerPoint decks in SECE4221_Artificial_Intelligence:
  - MOD-01 (37 slides)
  - MOD-02 (44 slides)
  - MOD-03 .. MOD-08 (3 slides each)

Strictly enforces:
  - Existing text content identical (0 added/removed chars)
  - Existing font style (Cambria), font size, bold, and italic 100% unchanged
  - Minimum 2 RED highlights on EVERY slide (0 skipped slides)
  - Consistent title positioning (x=0.55", y=0.46", w=9.55", h=0.63", 0 margin)
    and aligned card headings
"""

import glob
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from apply_content_borders import apply_borders_to_presentation
from apply_red_highlights_and_align import (
    choose_semantic_color,
    get_card_bg_at,
    is_code_editor_box,
    shape_fill_is_dark_navy,
    snapshot_presentation,
    split_paragraph_runs,
    verify_invariants,
)


SECE_COMMON = [
    "Artificial Intelligence", "Intelligent Agent", "Rational Agent",
    "Turing Test", "Chinese Room", "CAPTCHA",
    "Narrow AI", "General AI", "Super AI",
    "Machine Learning", "Deep Learning", "Natural Language Processing",
    "Computer Vision", "PEAS", "Minimax", "Lookup Table", "Magic Square",
    "State Space", "Initial State", "Goal State", "Goal Test", "Path Cost",
    "Water Jug Problem", "Production System", "Recognise–Act Cycle",
    "Breadth First Search", "BFS", "Depth First Search", "DFS",
    "Queue", "FIFO", "Stack", "LIFO",
    "Heuristic Search", "Heuristic Function", "h(n)", "g(n)", "f(n)",
    "f(n) = h(n)", "f(n) = g(n) + h(n)", "O(b^(d+1))", "O(b^m)", "O(b × m)", "O(bm)", "O(b^d)",
    "Hill Climbing", "Global Maximum", "Local Maximum", "Plateau", "Ridge",
    "Best First Search", "A*", "Admissibility", "Consistency",
    "Complete", "Optimal", "Not Complete", "Not Optimal",
    "Uninformed", "Informed", "Prolog", "Backtracking", "Cut (!)",
]

SECE_MOD1 = {
    1: ["Artificial Intelligence", "Foundations", "Intelligent Agents", "AI Problems", "Applications", "4 Credits", "200 Marks"],
    2: ["Google Maps", "Turing Test", "Narrow/General/Super AI", "Agent-Environment Loop", "PEAS", "Moravec's Paradox", "Tic-Tac-Toe", "Quiz & Closing"],
    3: ["200 Marks", "SECE4221", "4", "Search Techniques", "Knowledge Rep.", "Intro to Prolog"],
    4: ["created or designed by humans", "learn, understand, think", "smart decisions", "normally require human intelligence", "Learn from data", "complex problems", "images & speech"],
    5: ["Surat → PPSU", "10 Minutes", "Less Traffic", "30 Minutes", "picks Road A", "ChatGPT", "YouTube", "Face Unlock", "Voice Assistants", "Self-Driving Cars"],
    6: ["Think vs. Act", "Human-like vs. Rational", "Cognitive Modelling", "Laws of Thought", "Turing Test Approach", "Rational Agent Approach"],
    7: ["Human Evaluator (C)", "Hidden Participant A  (Human)", "Hidden Participant B  (AI Machine)", "NLP", "Knowledge Rep.", "Auto Reasoning", "cannot reliably tell", "machine passes"],
    8: ["Chinese Room Argument", "rulebook", "without true understanding", "Reverse Turing Test", "human or an automated bot", "surface conversational imitation", "NOT true comprehension"],
    9: ["one specific task", "Voice Assistant", "Spam Filters", "full human level", "transfer skills", "Not yet achieved"],
    10: ["surpasses human intelligence", "Does not exist yet", "Single-Task", "Human-Level", "Beyond Human"],
    11: ["acquire knowledge", "solve problems", "adapt to new situations", "facts & evidence", "past experience", "Google Maps", "recognising a face"],
    12: ["few examples", "large training datasets", "Extremely fast", "Naturally developed", "limited and fragile", "genuine feelings", "24×7 continuously", "original ideas", "consistent results"],
    13: ["Rules, Logic, Search & Learning", "Learns Patterns from Data", "Multi-Layer Neural", "Subset of AI", "Subset of ML", "NOT every AI system uses ML"],
    14: ["choose", "Goal", "best outcome", "Sensors", "Logic", "Actuators", "Agent  =  Architecture  +  Agent Program", "Percepts", "Actions"],
    15: ["Cameras, Radar, LiDAR, GPS", "Steering, brakes, accelerator", "AI Chatbot", "Robot Vacuum", "Reaches destination safely"],
    16: ["Performance Measure", "Environment", "Actuators", "Sensors", "Safety, comfort, legal driving"],
    17: ["Mundane Tasks", "Formal Tasks", "Expert Tasks", "human speech", "Chess, Checkers", "Medical diagnosis", "fraud & risk"],
    18: ["effortless for humans", "easier for AI", "common-sense knowledge", "Mills", "easy for specialised chess programs", "Hard due to sarcasm"],
    19: ["Newell & Simon", "necessary and sufficient means", "Physical Symbol System", "Symbols", "Necessary Condition", "Sufficient Condition"],
    20: ["capture, organise and apply knowledge", "incomplete or noisy", "brute-force search", "too expensive", "Generalisation", "Understandability", "Modifiability", "Handling Uncertainty", "Efficiency"],
    21: ["3 marks in any row, column or diagonal", "high memory, zero thinking", "smart scoring/math rules", "Looks ahead", "Magic Square"],
    22: ["0 = Blank,   1 = X,   2 = O", "3⁹ = 19,683 entries", "one table lookup", "Cannot scale to Chess (~10¹²⁰ states)"],
    23: ["Blank = 2", "Player X = 3", "Player O = 5", "18", "X Can Win Now!", "50", "Block O Immediately!", "centre square"],
    24: ["Constant Sum = 15", "exactly 15", "Required Cell = 15 − (Cell₁ + Cell₂)", "15 − (8 + 5) = 15 − 13 = 2", "2  (WIN!)", "8 + 5 + 2 = 15"],
    25: ["Sums to 15", "every 3-in-a-row sums to 15", "exact winning cell", "returns cell 2"],
    26: ["Look-Ahead Search", "MAXIMISE score", "MINIMISE score", "19,683", "Rule-driven", "Adaptive look-ahead"],
    27: ["Scientific Goal", "how human intelligence works", "Engineering Goal", "solving real-world tasks", "Email Spam Detection", "ChatGPT / Translators", "Face Recognition"],
    28: ["Siri, Alexa, Google Voice", "Knowledge Graphs", "Autonomous Robot Navigation", "Chess AI & AlphaGo", "Handwriting & Image Classification", "Robotics"],
    29: ["Healthcare", "Early disease prediction", "Brain MRI scan", "Banking & Finance", "fraud alerts", "credit scoring"],
    30: ["Transportation", "Self-driving vehicles", "traffic congestion", "Agriculture", "crop disease detection", "soil-moisture irrigation"],
    31: ["Education", "24×7 tutoring systems", "Personalised learning", "Manufacturing & Industry", "Predictive machine maintenance", "quality inspection"],
    32: ["24×7 without fatigue", "data bias", "common sense", "Bias & Fairness", "Deepfakes", "Fairness", "Transparency", "Privacy", "Safety", "Accountability"],
    33: ["1943", "McCulloch & Pitts", "1950", "Alan Turing", "1956", "John McCarthy", "1958", "LISP", "1966", "ELIZA", "1970s", "1st AI Winter"],
    34: ["1986", "Backpropagation", "1997 / 2011", "IBM Deep Blue", "2012 / 2016", "AlexNet", "AlphaGo", "2017 / 2022+", "ChatGPT", "Generative AI", "Multimodal AI", "Edge AI"],
    35: ["NO (Fixed Logic)", "YES (ML Classifier)", "YES (Computer Vision)", "NO (Simple Rule)", "YES (AI Prediction)", "YES (Recommender AI)", "Learning / Prediction", "fixed-rule software"],
    36: ["Think/Act × Humanly/Rationally", "Sensors + Logic → Actuators", "Mundane, Formal & Expert", "fairness, privacy, safety & accountability", "Q1", "Q2", "Q3", "Q4", "Q5"],
    37: ["MODULE 1 COMPLETE", "Any Questions?"],
}

SECE_MOD2 = {
    1: ["Problems, State Space Search and Heuristic Search Techniques", "8th Semester", "4th Year", "07 Hours", "15% Syllabus Weightage"],
    2: ["Problem Solving", "State Space", "Water Jug", "Production Systems", "Recognise-Act Cycle", "BFS & DFS", "Hill Climbing", "Best First Search", "A* Algorithm", "Important Formulas"],
    3: ["valid sequence of actions", "starting state", "desired goal state", "Goal-Based Agent", "Surat to PPSU Campus"],
    4: ["step-by-step process", "Search Space", "Solution", "Optimal Solution", "lowest total path cost", "GPS route finding"],
    5: ["snapshot of the problem", "ALL possible states", "Node is a state", "Edge (arrow) is a valid action", "metro rail map"],
    6: ["5 standard components", "1. Initial State", "2. Actions (Operators)", "3. Transition Model", "4. Goal Test", "5. Path Cost", "47 km"],
    7: ["4 litres and 3 litres", "Measure exactly 2 litres", "(x, y)", "(0, 0)", "(2, y)", "2 Litres", "(2, 0)"],
    8: ["(0, 0)", "(0, 3)", "(3, 0)", "(3, 3)", "(4, 2)", "(0, 2)", "(2, 0)", "GOAL!", "Total: 6 steps"],
    9: ["shortest steps first", "repeating old (x, y) states", "x == 2 litres"],
    10: ["Root Node", "Parent Node", "Child Node", "Leaf Node", "Goal Node", "← Root Node", "Leaf Nodes (C, D, E)", "Goal Node (G)"],
    11: ["clean state space model", "The 8-Puzzle Problem", "3×3 grid", "tiles match 1 to 8 in order", "1 unit", "removes unnecessary details"],
    12: ["IF–THEN rules", "working memory", "control strategy", "separate domain knowledge", "IF Room Temperature > 26°C  THEN  Turn ON Cooling", "Turn Signal Green"],
    13: ["1. Production Rules", "IF <condition> THEN <action>", "2. Global Database", "Working Memory", "3. Control Strategy", "Conflict Resolution"],
    14: ["1. MATCH", "2. SELECT", "3. EXECUTE", "4. UPDATE", "Goal Test succeeds"],
    15: ["Causes Motion", "infinite loops", "Systematic", "Forward Chaining", "Data-Driven", "Backward Chaining", "Goal-Driven", "Rule Order", "Specificity", "Recency"],
    16: ["NO extra clue", "Finding a house without a map", "h(n)", "Using GPS & distance signs"],
    17: ["level by level", "Queue", "FIFO", "Ground floor", "A → B → C → D → E → F → G"],
    18: ["Queue Q", "Visited set", "Front node Current", "Goal_Node", "RETURN Success", "RETURN Failure"],
    19: ["Fast FIFO queue", "popleft()", "Stops cycles"],
    20: ["shortest path", "never gets trapped", "huge memory", "Time Complexity", "Space Complexity", "branching factor", "depth"],
    21: ["deep as possible", "Stack", "LIFO", "dead end", "maze corridor", "A → B → D → E → C → F → G"],
    22: ["Stack S", "Visited set", "top node Current", "Goal_Node", "RETURN Success", "RETURN Failure"],
    23: ["Recursion Stack", "Go Deep First", "Prevents infinite loops", "Low Memory"],
    24: ["very low memory usage", "infinite branches", "longer path", "Visited set", "maximum depth"],
    25: ["Level by level", "Branch by branch", "High Memory", "Low Memory"],
    26: ["smart 'rule of thumb'", "h(Goal) = 0", "distance signboards", "most promising nodes first", "not guaranteed exact"],
    27: ["Straight-Line (Euclidean) Distance", "Manhattan Distance: |x1 - x2| + |y1 - y2|", "Number of Misplaced Tiles (h1)", "Sum of Tile Manhattan Distances (h2)", "fast to compute"],
    28: ["greedy local search", "better neighbouring state", "mountain in thick fog", "O(1)", "Set Current = Next", "STOP and return Current"],
    29: ["FIRST better state found", "evaluates ALL neighbours", "BEST improvement", "randomly among uphill neighbours", "Gradient Search"],
    30: ["smaller peak higher than neighbours", "flat region", "narrow rising slope", "Random-Restart Hill Climbing", "Simulated Annealing"],
    31: ["lowest heuristic value h(n)", "OPEN list", "CLOSED list", "Much faster than BFS/DFS", "ignores past cost g(n)"],
    32: ["S (h=10)", "B (h=5)", "[E(2), D(4), A(8), C(9)]", "E (h=2)", "Goal G (h=0)", "S → B → E → G"],
    33: ["Uniform-Cost Search g(n)", "Greedy Heuristic Search h(n)", "exact path cost travelled", "cheapest path", "h(n) ≤ h*(n)", "never overestimate", "Complete and Optimal"],
    34: ["Start (S) to Goal (G)", "2+3+6 = 11", "4+1+2 = 7", "h(G) = 0"],
    35: ["[ B(7), A(8) ]", "B (f = 7)", "[ D(7), A(8) ]", "D (f = 7)", "[ G(7), A(8) ]", "G (f = 7)", "S → B → D → G", "Minimum Total Cost = 4 + 1 + 2 = 7"],
    36: ["heapq Priority Queue", "smallest f = g + h", "best_g dict", "S → B → D → G with cost 7"],
    37: ["guaranteed to find the lowest-cost path", "Optimally Efficient", "GPS navigation, robotics", "High Memory Usage", "Overestimation Risk", "h(n) > true cost"],
    38: ["No — ignores distance travelled", "Yes — tracks exact path cost", "if h(n) is admissible", "Balanced speed with guaranteed accuracy"],
    39: ["Level-wise", "Deep-first", "Best immediate neighbour", "O(1)", "admissible"],
    40: ["GPS & Map Navigation", "Autonomous Cars", "Video Games", "Network Packet Routing", "Web Crawlers", "8-Puzzle, Sudoku, Maze"],
    41: ["Initial State, Actions, Transition Model, Goal Test, and Path Cost", "IF–THEN rules", "low memory O(bm)", "Local Maxima, Plateaus, or Ridges", "guarantees the optimal path"],
    42: ["Estimated cost", "lowest estimated remaining cost", "h(Goal) = 0", "exact cost from start", "branching factor", "maximum depth"],
    43: ["Q1.", "Q2.", "Q3.", "Q4.", "Q5.", "Q6.", "2 litres", "4-litre and a 3-litre jug"],
    44: ["MODULE 2 COMPLETE", "Any Questions?"],
}

SECE_TEMPLATE_PHRASES = {
    1: ["4 Credits", "Hours & Weightage", "Weightage", "outcomes", "CO2", "CO3", "CO4", "CO5"],
    2: ["Core Syllabus Topics", "Propositional Logic", "Predicate Logic", "Resolution Principle", "Semantic Networks", "Bayes' Theorem", "Bayesian Networks", "Fuzzy Logic", "Hidden Markov Models", "Alpha-Beta Pruning", "Minimax", "Context-Free Grammars", "Perceptron", "Backpropagation", "Hopfield Networks", "Recurrent Neural Networks", "20%", "5%", "10%", "15%"],
    3: ["COMPLETE", "Any Questions?"],
}


def fix_sece_heading_alignments(prs: Presentation):
    """Consistent heading alignment across all SECE4221 slides without touching font sizes/styles."""
    for s_idx, sl in enumerate(prs.slides, 1):
        dark_rects = []
        card_rects = []
        for sh in sl.shapes:
            if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and sh.width > Inches(1.5):
                rx, ry, rw, rh = sh.left / 914400.0, sh.top / 914400.0, sh.width / 914400.0, sh.height / 914400.0
                if rh > 0.35:
                    card_rects.append((rx, ry, rw, rh, shape_fill_is_dark_navy(sh)))
                if shape_fill_is_dark_navy(sh) and rh > 0.45:
                    dark_rects.append((rx, ry, rw, rh))

        if s_idx == 1:
            for sh in sl.shapes:
                if not sh.has_text_frame:
                    continue
                tf = sh.text_frame
                txt = sh.text.strip()
                y = sh.top / 914400.0
                if y < 1.8 and "SECE4221" in txt:
                    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
                elif 1.8 <= y <= 4.0:
                    sh.left = Inches(0.95)
                    tf.margin_left = tf.margin_right = Inches(0.0)
                    for p in tf.paragraphs:
                        p.alignment = PP_ALIGN.LEFT
                elif 4.4 <= y <= 5.6:
                    tf.margin_left = tf.margin_right = Inches(0.0)
                    for p in tf.paragraphs:
                        p.alignment = PP_ALIGN.LEFT
                elif 5.7 <= y <= 6.35:
                    tf.margin_left = Inches(0.0)
                    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                    for p in tf.paragraphs:
                        p.alignment = PP_ALIGN.LEFT
                elif y >= 6.4:
                    sh.left = Inches(0.95)
                    tf.margin_left = Inches(0.0)
                    for p in tf.paragraphs:
                        p.alignment = PP_ALIGN.LEFT
            continue

        for sh in sl.shapes:
            if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
                px = sh.left / 914400.0
                py = sh.top / 914400.0
                if py < 1.0 and px > 7.5:
                    sh.left = Inches(11.00)
                    sh.top = Inches(0.18)
                    sh.width = Inches(1.95)
                    sh.height = Inches(1.95 * 197.0 / 607.0)
                continue
            if not sh.has_text_frame:
                continue
            tf = sh.text_frame
            txt = sh.text.strip()
            if not txt:
                continue
            x = sh.left / 914400.0
            y = sh.top / 914400.0
            w = sh.width / 914400.0
            h = sh.height / 914400.0

            # Badge pill top-left
            if y < 0.38 and x < 1.0:
                sh.left = Inches(0.55)
                sh.top = Inches(0.18)
                tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                tf.paragraphs[0].alignment = PP_ALIGN.CENTER
                continue

            # Main Slide Title (handles MOD-01 y=0.48 x=0.55 AND MOD-02 y=0.45 x=0.50!)
            if 0.39 <= y <= 0.62 and x < 1.0 and h <= 0.78:
                sh.left = Inches(0.55)
                sh.top = Inches(0.46)
                sh.width = Inches(10.50)
                sh.height = Inches(0.63)
                tf.margin_left = tf.margin_right = Inches(0.0)
                tf.margin_top = tf.margin_bottom = Inches(0.0)
                tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                for p in tf.paragraphs:
                    p.alignment = PP_ALIGN.LEFT
                continue

            # Footer
            if y >= 6.98:
                tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                continue

            # Closing slide hero & buttons
            if s_idx == len(prs.slides) and 1.5 <= y <= 6.5:
                tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                for p in tf.paragraphs:
                    p.alignment = PP_ALIGN.CENTER
                continue

            # Skip explicitly centered captions, diagram labels & formula banners
            if tf.paragraphs[0].alignment == PP_ALIGN.CENTER:
                continue

            # Align stand-alone left card headings cleanly with card bullets
            first_sz = None
            for r in tf.paragraphs[0].runs:
                if r.font.size:
                    first_sz = r.font.size.pt
                    break
            is_bullet_box = txt.startswith("•")
            if not is_bullet_box and first_sz and first_sz >= 17.5 and len(tf.paragraphs) <= 2:
                for rx, ry, rw, rh, is_dk in card_rects:
                    if not is_dk and rx - 0.05 <= x <= rx + 0.55 and ry - 0.05 <= y <= ry + 0.45 and abs(y - ry) <= 0.35:
                        sh.left = Inches(rx + 0.20)
                        tf.margin_left = Inches(0.0)
                        for p in tf.paragraphs:
                            p.alignment = PP_ALIGN.LEFT
                        break
            elif is_bullet_box:
                for rx, ry, rw, rh, is_dk in card_rects:
                    if not is_dk and rx - 0.05 <= x <= rx + 0.55 and ry <= y <= ry + rh:
                        sh.left = Inches(rx + 0.20)
                        tf.margin_left = Inches(0.0)
                        break


def process_sece_deck(pptx_path: str, slide_map: dict[int, list[str]]):
    prs = Presentation(pptx_path)
    apply_borders_to_presentation(prs)
    before = snapshot_presentation(prs)
    fix_sece_heading_alignments(prs)

    red_counts = {}
    for si, sl in enumerate(prs.slides, 1):
        phrases = list(slide_map.get(si, [])) + SECE_COMMON
        dark_rects = []
        for sh in sl.shapes:
            if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and shape_fill_is_dark_navy(sh) and sh.height > Inches(0.45):
                dark_rects.append((sh.left / 914400.0, sh.top / 914400.0, sh.width / 914400.0, sh.height / 914400.0))

        hits = 0
        for sh in sl.shapes:
            if sh.has_text_frame:
                x, y = sh.left / 914400.0, sh.top / 914400.0
                txt = sh.text.strip()
                if y >= 6.98 or (y < 0.38 and len(txt) <= 45 and txt.isupper()) or is_code_editor_box(sh, sl):
                    continue
                if 0.39 <= y <= 0.62 and x < 1.0 and 2 <= si < len(prs.slides):
                    continue
                if 0.39 <= y <= 0.62 and si == len(prs.slides):
                    continue
                on_dark = any(rx - 0.1 <= x <= rx + rw and ry - 0.1 <= y <= ry + rh for rx, ry, rw, rh in dark_rects)
                card_bg = get_card_bg_at(sl, x, y)
                if card_bg is not None and (0.299 * card_bg[0] + 0.587 * card_bg[1] + 0.114 * card_bg[2]) < 145:
                    if not on_dark and sh.width <= Inches(2.5) and sh.height <= Inches(0.9):
                        for p in sh.text_frame.paragraphs:
                            for r in p.runs:
                                if r.text.strip():
                                    r.font.color.rgb = RGBColor(255, 255, 255)
                        continue
                    on_dark = True
                col_fn = lambda ph, dk=on_dark, bg=card_bg: choose_semantic_color(ph, dk, bg)
                for p in sh.text_frame.paragraphs:
                    hits += split_paragraph_runs(p, phrases, col_fn)
            elif sh.has_table:
                col_tbl = lambda ph: choose_semantic_color(ph, False, None)
                for ri, row in enumerate(sh.table.rows):
                    # Skip 8-puzzle number-only tables (S11 in MOD-02), and skip header row 0
                    if ri == 0:
                        continue
                    for cell in row.cells:
                        ct = cell.text.strip()
                        if ct.isdigit() and len(ct) == 1:
                            continue
                        for p in cell.text_frame.paragraphs:
                            hits += split_paragraph_runs(p, phrases, col_tbl)
        red_counts[si] = hits

    verify_invariants(prs, before, red_counts)
    prs.save(pptx_path)
    return len(prs.slides), red_counts


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    dirs = [
        os.path.join(root, "output", "SECE4221_Artificial_Intelligence", "slides"),
        os.path.join(root, "output", "Practical", "SECE4221_AI", "Slides"),
    ]
    for sdir in dirs:
        if not os.path.isdir(sdir):
            continue
        for fn in sorted(glob.glob(os.path.join(sdir, "*.pptx"))):
            base = os.path.basename(fn)
            if base.startswith("~$"):
                continue
            if base.startswith("MOD-01"):
                smap = SECE_MOD1
            elif base.startswith("MOD-02"):
                smap = SECE_MOD2
            else:
                smap = SECE_TEMPLATE_PHRASES
            n, rc = process_sece_deck(fn, smap)
            print(f"{base}: {n} slides | min_red={min(rc.values())} | total_red={sum(rc.values())}")


if __name__ == "__main__":
    main()
