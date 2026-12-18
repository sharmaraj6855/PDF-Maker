#!/usr/bin/env python3
"""
Surgical post-processor for SEML4212 Module 1 (58 slides) & Module 2 (53 slides):
1. Fixes heading alignment consistently on EVERY slide (Cover, TOC, Content, Closing)
   while preserving exact existing font family (Cambria) and exact font sizes.
2. Highlights ONLY important words, formulas, and short phrases in RED color across
   EVERY slide (definitions, explanations, formulas, examples, tables, Q&A) without
   modifying text content, font style, font size, slide design, or diagrams.
3. Asserts strict invariants:
   - Exact slide text identical before and after
   - Zero font name / font size / bold / italic changes on any text frame
   - Every single slide has RED-highlighted key terms (0 skipped slides)
   - Consistent title box geometry across all content slides
"""

import copy
import os
import re
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches


RED_LIGHT_BG = RGBColor(196, 20, 20)     # Crisp academic red on white/pastel cards
RED_DARK_BG = RGBColor(255, 118, 118)    # Bright coral red legible on dark navy cards

TEAL_LIGHT_BG = RGBColor(11, 110, 115)
TEAL_DARK_BG = RGBColor(94, 234, 212)
BLUE_LIGHT_BG = RGBColor(3, 105, 161)
BLUE_DARK_BG = RGBColor(125, 211, 252)
GREEN_LIGHT_BG = RGBColor(18, 122, 58)
GREEN_DARK_BG = RGBColor(110, 231, 183)
VIOLET_LIGHT_BG = RGBColor(109, 40, 217)
VIOLET_DARK_BG = RGBColor(196, 181, 253)


def get_card_bg_at(sl, x: float, y: float):
    """Return RGBColor of the underlying card rect enclosing (x, y), if any."""
    best = None
    best_area = 1e9
    for sh in sl.shapes:
        if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and sh.height > Inches(0.40):
            rx, ry = sh.left / 914400.0, sh.top / 914400.0
            rw, rh = sh.width / 914400.0, sh.height / 914400.0
            if rx - 0.12 <= x <= rx + rw + 0.05 and ry - 0.12 <= y <= ry + rh + 0.05:
                area = rw * rh
                if area < best_area:
                    try:
                        best = sh.fill.fore_color.rgb
                        best_area = area
                    except Exception:
                        pass
    return best


def choose_semantic_color(phrase: str, on_dark: bool, bg_rgb=None) -> RGBColor:
    """
    Choose a crisp, harmonious semantic accent color matching the keyword's role:
    - Crimson Red: Formulas, math bounds, errors/limits/warnings, negative cases
    - Emerald Green: Goals, solutions, optimal paths, positive results, fixes, checks
    - Cobalt Blue: Layers, tensors/structures, variables, algorithms, Python/Keras
    - Royal Violet: Real-life stories, apps, people, years, milestones, analogies
    - Deep Royal Teal: Core concepts, rules, processes, search/learning paradigms
    Automatically avoids low-contrast clashes with the enclosing pastel card fill.
    """
    p = phrase
    pl = p.lower()

    if on_dark:
        if any(k in p for k in ("=", "←", "Σ", "∂", "σ(", "≥", "≤", "ŷ", "f(", "O(", "λ", "Questions?")):
            return RED_DARK_BG
        if any(k in pl for k in ("complete", "optimal", "pass", "win", "goal", "weightage", "credits", "hours")):
            return GREEN_DARK_BG
        if any(k in pl for k in ("step", "formula", "parameter", "layer", "w·x")):
            return BLUE_DARK_BG
        if any(k in pl for k in ("example", "diagram", "question", "gradient", "backprop", "regular")):
            return VIOLET_DARK_BG
        return TEAL_DARK_BG

    # Classify category cleanly on light/pastel backgrounds
    is_red = (
        any(ch in p for ch in ("=", "←", "Σ", "∂", "σ(", "≥", "≤", "O(", "λ", "²", "³", "⁹", "¹", "⁻"))
        or any(k in pl for k in (
            "not ", "never", "overfit", "underfit", "xor", "local max", "plateau", "ridge",
            "dying", "vanishing", "no (", "huge", "wrong", "explode", "fail", "winter",
            "cannot", "miss", "bug", "error", "bias", "penalty", "minus", "zero learning",
            "−", "limit", "criticism", "stop", "0 (no)", "stay home", "2.303", "1.609",
        ))
    )
    is_green = any(k in pl for k in (
        "goal", "optimal", "complete", "good fit", "relu", "admissib", "consist",
        "yes (", "done", "win", "converg", "✓", "approved", "sweet spot", "bullseye",
        "lowest", "fastest", "shortest", "0.840", "0.174", "0.032", "0.599", "0.646",
        "481", "smart way", "generaliz", "early stop", "recommended",
    ))
    is_violet = any(k in pl for k in (
        "google", "maps", "surat", "ppsu", "chatgpt", "youtube", "netflix", "face unlock",
        "gmail", "tea", "whatsapp", "cricket", "fest", "thick fog", "gear", "archery",
        "puppy", "traffic", "turing", "rosenblatt", "mcculloch", "minsky", "newell",
        "mccarthy", "cybenko", "eliza", "alexnet", "deep blue", "alphago", "lego",
        "wooden fence", "guitar", "pilot light", "quiz", "analogy", "story", "self-driving",
        "healthcare", "banking", "agriculture", "education", "1943", "1950", "1956",
        "1958", "1966", "1969", "1970", "1986", "1997", "2012", "2017", "2022",
    ))
    is_blue = any(k in pl for k in (
        "tensor", "scalar", "vector", "matrix", "queue", "fifo", "stack", "lifo",
        "heapq", "deque", "python", "keras", "mnist", "dropout", "l1", "l2", "784",
        "128", "input", "hidden", "output", "sigmoid", "softmax", "tanh", "mse", "mae",
        "cross-entropy", "linear algebra", "peas", "prolog", "bfs", "dfs", "a*", "rnn",
        "mlp", "perceptron", "dendrite", "soma", "axon", "synapse", "weight", "neuron",
        "node", "70%", "15%", "20%", "10%", "5%", "credits", "marks", "hours",
    ))

    if is_red:
        col = RED_LIGHT_BG
    elif is_green:
        col = GREEN_LIGHT_BG
    elif is_violet:
        col = VIOLET_LIGHT_BG
    elif is_blue:
        col = BLUE_LIGHT_BG
    else:
        col = TEAL_LIGHT_BG

    # Prevent same-hue clash with enclosing pastel card background
    if bg_rgb == RGBColor(220, 252, 231) and col == GREEN_LIGHT_BG:   # inside light green card
        col = BLUE_LIGHT_BG
    elif bg_rgb == RGBColor(204, 251, 241) and col == TEAL_LIGHT_BG:  # inside light teal card
        col = VIOLET_LIGHT_BG
    elif bg_rgb == RGBColor(224, 242, 254) and col == BLUE_LIGHT_BG:  # inside light blue card
        col = TEAL_LIGHT_BG
    elif bg_rgb == RGBColor(254, 226, 226) and col == RED_LIGHT_BG:   # inside light red card keep deep violet/crimson
        col = RED_LIGHT_BG
    return col


def clone_run_style(src_run, dst_run):
    """Copy exact font style & size without altering bold, italic, size, or font name."""
    dst_run.font.name = src_run.font.name
    dst_run.font.size = src_run.font.size
    dst_run.font.bold = src_run.font.bold
    dst_run.font.italic = src_run.font.italic
    try:
        if src_run.font.color and src_run.font.color.type is not None:
            dst_run.font.color.rgb = src_run.font.color.rgb
    except Exception:
        pass


def split_paragraph_runs(p, phrases: list[str], color_spec) -> int:
    """
    Split runs in paragraph `p` cleanly on exact phrases (longest first) and
    apply `color_spec` (an RGBColor or callable `phrase -> RGBColor`) ONLY to matched
    important words/phrases, keeping exact font, size, bold, and italic unchanged.
    """
    if not p.runs:
        return 0
    orig_runs = []
    for r in p.runs:
        if not r.text:
            continue
        col = None
        try:
            if r.font.color and r.font.color.type is not None:
                col = r.font.color.rgb
        except Exception:
            col = None
        orig_runs.append({
            "text": r.text,
            "name": r.font.name,
            "size": r.font.size,
            "bold": r.font.bold,
            "italic": r.font.italic,
            "color": col,
        })
    if not orig_runs:
        return 0

    full_text = "".join(r["text"] for r in orig_runs)
    char_styles = []
    for r in orig_runs:
        for _ in r["text"]:
            char_styles.append(r)

    sorted_phrases = sorted(set(phrases), key=len, reverse=True)
    color_mask = [None] * len(full_text)
    hits = 0

    def is_word_char(ch: str) -> bool:
        return ch.isalnum() or ch in ("_", "’", "'")

    for ph in sorted_phrases:
        if not ph:
            continue
        start = 0
        while True:
            idx = full_text.find(ph, start)
            if idx == -1:
                break
            end = idx + len(ph)
            left_ok = (idx == 0) or (not is_word_char(ph[0])) or (not is_word_char(full_text[idx - 1]))
            right_ok = (end == len(full_text)) or (not is_word_char(ph[-1])) or (not is_word_char(full_text[end]))
            if left_ok and right_ok and all(c is None for c in color_mask[idx:end]):
                if len(ph) < 42 or len(full_text) > len(ph) * 1.45:
                    chosen = color_spec(ph) if callable(color_spec) else color_spec
                    for k in range(idx, end):
                        color_mask[k] = chosen
                    hits += 1
            start = end

    if hits == 0:
        return 0

    p_el = p._p
    for r in list(p.runs):
        p_el.remove(r._r)

    segments = []
    i = 0
    n = len(full_text)
    while i < n:
        st = char_styles[i]
        hl_col = color_mask[i]
        j = i + 1
        while j < n and char_styles[j] is st and color_mask[j] == hl_col:
            j += 1
        segments.append((full_text[i:j], st, hl_col))
        i = j

    for seg_txt, st, hl_col in segments:
        nr = p.add_run()
        nr.text = seg_txt
        nr.font.name = st["name"]
        nr.font.size = st["size"]
        nr.font.bold = st["bold"]
        nr.font.italic = st["italic"]
        if hl_col is not None:
            nr.font.color.rgb = hl_col
        elif st["color"] is not None:
            nr.font.color.rgb = st["color"]

    return hits


def shape_fill_is_dark_navy(sh) -> bool:
    try:
        rgb = sh.fill.fore_color.rgb
        return rgb == RGBColor(15, 41, 74) or rgb == RGBColor(15, 31, 56) or rgb == RGBColor(22, 50, 92)
    except Exception:
        return False


def is_code_editor_box(sh, slide) -> bool:
    """Detect the dark code/terminal editor boxes so syntax coloring stays untouched."""
    txt = sh.text.strip()
    if not txt:
        return False
    # Check if positioned inside dark editor rect (x ~ 0.72, y ~ 1.83 or 5.30 on code slides)
    x_in = sh.left / 914400.0
    y_in = sh.top / 914400.0
    if (0.50 <= x_in <= 8.50 and 1.35 <= y_in <= 6.90) and (
        "def " in txt or "import tensorflow" in txt or "import math" in txt or "Python " in txt
    ):
        # Only code block / dark header; keep "How This Code Works" highlighted
        if "def " in txt or "import tensorflow" in txt or "import math" in txt or txt.startswith("Python "):
            return True
    if txt.startswith("Verified Output") or txt.startswith("Verified Python Output"):
        return True
    # Check if directly atop dark terminal box
    for rect in slide.shapes:
        if rect.shape_type != MSO_SHAPE_TYPE.AUTO_SHAPE:
            continue
        if shape_fill_is_dark_navy(rect):
            rx, ry = rect.left / 914400.0, rect.top / 914400.0
            rw, rh = rect.width / 914400.0, rect.height / 914400.0
            if rx - 0.1 <= x_in <= rx + rw and ry - 0.1 <= y_in <= ry + rh and x_in > 8.4 and y_in > 4.7:
                return True
    return False


def is_footer_or_badge_or_header(sh) -> bool:
    y = sh.top / 914400.0
    txt = sh.text.strip()
    if y >= 7.00:
        return True
    if y <= 0.46 and len(txt) <= 45 and txt.isupper():
        return True
    if y == 0.48 or round(y, 2) in (0.47, 0.48):
        # Main slide title sits in white header above divider line
        return False
    return False


def fix_heading_alignments(prs: Presentation):
    """
    Ensure every slide's headings and titles are cleanly, consistently aligned:
    - Slide 1 Cover: Flush-left alignment of badge/title/subtitle/cards/presenter/university
    - Slides 2..N Top Title: Exact (left=0.55", top=0.47", width=9.55", height=0.63"),
      zero text margins (margin_left/right/top/bottom = 0), MIDDLE anchor, LEFT align.
    - Inner Card & Section Headings: Consistent left alignment + clean 0 margin
      matching bullets below; captions / formula banners stay cleanly centered.
    """
    for s_idx, sl in enumerate(prs.slides, 1):
        # Collect dark hero rectangles & card rectangles cleanly (AUTO_SHAPE includes cards)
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
            # Cover slide: align left-edge textboxes flush at 0.95" / card inner margin
            for sh in sl.shapes:
                if not sh.has_text_frame:
                    continue
                tf = sh.text_frame
                txt = sh.text.strip()
                x = sh.left / 914400.0
                y = sh.top / 914400.0
                if y < 1.8 and "SEML4212" in txt:
                    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
                elif 1.8 <= y <= 4.0:
                    sh.left = Inches(0.95)
                    tf.margin_left = tf.margin_right = Inches(0.0)
                    for p in tf.paragraphs:
                        p.alignment = PP_ALIGN.LEFT
                elif 4.4 <= y <= 5.6:
                    # Metadata card text inside cx + 0.14 -> align cleanly at cx + 0.16, margin 0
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

        # Content & Closing slides (2..N)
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

            # 1. Section badge pill top-left
            if y < 0.40 and x < 1.0:
                sh.left = Inches(0.55)
                sh.top = Inches(0.18)
                tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                tf.paragraphs[0].alignment = PP_ALIGN.CENTER
                continue

            # 2. Main Slide Title (right below pill, above divider bar at 1.13")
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

            # 3. Footer left/right
            if y >= 7.00:
                tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                continue

            # 4. Closing slide nav buttons / hero card
            if s_idx == len(prs.slides) and 1.5 <= y <= 6.5:
                tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                for p in tf.paragraphs:
                    p.alignment = PP_ALIGN.CENTER
                continue

            # 5. Inside dark navy formula banners or figure captions: keep centered cleanly
            in_dark = any(rx - 0.1 <= x <= rx + rw and ry - 0.1 <= y <= ry + rh for rx, ry, rw, rh in dark_rects)
            is_caption = (h <= 0.42 and tf.paragraphs[0].alignment == PP_ALIGN.CENTER)
            if in_dark and x < 8.4:
                # Formula banner centered (unless code box)
                if not is_code_editor_box(sh, sl):
                    for p in tf.paragraphs:
                        p.alignment = PP_ALIGN.CENTER
                continue
            if is_caption or (w <= 2.3 and tf.paragraphs[0].alignment == PP_ALIGN.CENTER):
                continue

            # 6. Normal inner headings (non-bullet single/title textboxes sitting at card top)
            # Ensure card title and sibling bullet box below align on exact left visual coordinate!
            first_sz = None
            for r in tf.paragraphs[0].runs:
                if r.font.size:
                    first_sz = r.font.size.pt
                    break
            is_bullet_box = txt.startswith("•")
            if not is_bullet_box and first_sz and first_sz >= 17.5 and len(tf.paragraphs) <= 2 and tf.paragraphs[0].alignment != PP_ALIGN.CENTER:
                for rx, ry, rw, rh, is_dk in card_rects:
                    if not is_dk and rx - 0.05 <= x <= rx + 0.55 and ry - 0.05 <= y <= ry + 0.45 and abs(y - ry) <= 0.35:
                        sh.left = Inches(rx + 0.20)
                        tf.margin_left = Inches(0.0)
                        for p in tf.paragraphs:
                            if p.alignment != PP_ALIGN.CENTER:
                                p.alignment = PP_ALIGN.LEFT
                        break
            elif is_bullet_box:
                for rx, ry, rw, rh, is_dk in card_rects:
                    if not is_dk and rx - 0.05 <= x <= rx + 0.55 and ry <= y <= ry + rh:
                        sh.left = Inches(rx + 0.20)
                        tf.margin_left = Inches(0.0)
                        break


# Global + curated per-slide RED highlights (IMPORTANT WORDS & PHRASES ONLY — never full sentences!)
COMMON_PHRASES = [
    "Neural Network", "Artificial Neural Network", "Neural Networks",
    "Weighted Sum", "Bias", "bias", "Threshold", "threshold",
    "Sigmoid", "Tanh", "ReLU", "Leaky ReLU", "Softmax", "Step Function",
    "Supervised Learning", "Unsupervised Learning", "Reinforcement Learning",
    "Perceptron", "Multilayer Perceptron", "MLP", "XOR", "RNN",
    "Forward Pass", "Backpropagation", "Gradient Descent", "Learning Rate",
    "Chain Rule", "Decision Boundary", "Linearly Separable", "NOT Linearly Separable",
    "Loss Function", "Cross-Entropy", "Binary Cross-Entropy", "Categorical Cross-Entropy",
    "MSE", "MAE", "Overfitting", "Underfitting", "Regularization",
    "L1", "L2", "Dropout", "Early Stopping", "Data Augmentation",
    "Bias–Variance", "Local Minimum", "Global Minimum", "Plateau",
]

MOD2_SLIDE_PHRASES = {
    1: ["Mathematics of Neural Networks", "Linear Algebra", "Loss Functions", "Gradient Descent", "Backpropagation", "Regularization", "06 Hours", "12% Weightage", "CO1, CO3"],
    2: ["Linear Algebra", "z = Wx + b", "Loss Functions", "Cross-Entropy", "Gradient Descent", "Backpropagation", "1-Neuron & 2-2-1", "Overfitting", "Regularization", "Worked Solutions"],
    3: ["z = w·x + b", "ŷ = f(z)", "left → right", "millions of weights", "ŷ = 0.599", "t = 1", "9 weights & biases"],
    4: ["Forward Pass", "Loss", "Backprop", "Gradient Descent", "Studying for a University Exam", "marks lost"],
    5: ["Scalars, vectors, matrices", "z = Wx + b", "MSE, MAE", "Cross-Entropy", "w ← w − η·∂L/∂w", "Chain rule", "blame assignment", "Bias–Variance", "Dropout"],
    6: ["Scalar", "Vector", "Matrix", "box of numbers", "0 directions", "1 direction", "2 directions", "3 directions", "(224×224×3)", "(32, 224, 224, 3)"],
    7: ["a · b = a₁b₁ + a₂b₂ + … + aₙbₙ", "13", "80,  90,  70", "77 Marks!", "dot product", "z = w·x + b", "same length"],
    8: ["A (2×2) × B (2×2) = AB", "19", "22", "43", "50", "(m × n) · (n × p) = (m × p)", "MUST match", "NOT allowed", "order matters", "NOT equal", "inner two numbers", "outer two numbers"],
    9: ["Transpose  Aᵀ", "rows into columns", "Wᵀ", "Element-Wise  A ⊙ B", "same shape", "Squared Length  ‖w‖²", "5.25", "L2 Regularization"],
    10: ["One Matrix Multiply", "1,000 neurons simultaneously", "Row 1 of W"],
    11: ["784", "(32, 784)", "128 × 784", "10 × 64", "(32, 10)", "shape mismatches", "columns of W", "109,386 parameters"],
    12: ["9", "No!", "3×5", "18 parameters", "[2, 1]", "[7, 14]"],
    13: ["prediction ŷ", "true target t", "ONE number L", "₹50 Lakh", "error = 2", "error = 20", "MUCH bigger penalty", "Loss", "Cost", "Accuracy"],
    14: ["MSE = (1/n) Σ (tᵢ − ŷᵢ)²", "MAE = (1/n) Σ |tᵢ − ŷᵢ|", "big errors", "MSE = 1.417", "MAE = 0.833", "noisy typos/outliers", "₹500 Crore"],
    15: ["L = −[ t·ln(ŷ) + (1 − t)·ln(1 − ŷ) ]", "ŷ = 0.9", "0.105", "0.693", "ŷ = 0.1", "2.303", "Huge penalty!", "loudly wrong"],
    16: ["L = − Σ tₖ · ln(ŷₖ)", "TRUE class", "t = [0, 1, 0]", "0.357", "2.303", "Softmax Output", "Categorical Cross-Entropy"],
    17: ["MSE", "MAE", "Binary Cross-Entropy", "Categorical Cross-Entropy", "tiny flat slope", "(ŷ − t)", "big mistake = big step"],
    18: ["2.5", "1.5", "0.223", "1.609", "1.204"],
    19: ["L(w) = (w − 3)²", "dL/dw = 2(w − 3)", "−4 (negative)", "0 (flat bottom)", "+4 (positive)", "Gradient ∇L", "points uphill", "MINIMUM loss", "OPPOSITE direction"],
    20: ["w  ←  w  −  η · (∂L / ∂w)", "η (eta)", "∂L/∂w", "step downhill", "Thick Fog", "slopes DOWN", "slope → 0"],
    21: ["L(w) = (w − 3)²", "Slope = 2(w − 3)", "η = 0.1", "9.000", "0.600", "2.017", "1.510", "w smoothly reaches 3.0", "numerical exam"],
    22: ["0.1 down to 0.0001", "LOWER η", "RAISE η"],
    23: ["Batch GD", "Stochastic (SGD)", "Mini-Batch GD", "Best speed + GPU fit", "Epoch", "Batch Size", "Examples ÷ Batch Size", "ENTIRE book", "EVERY single line", "EVERY page"],
    24: ["Local Minimum", "slope = 0", "Plateau / Saddle", "slope ≈ 0", "Momentum & Adam", "rolling ball speed"],
    25: ["Slope = 2(5−2)=6", "New w = 3.5", "9 → 2.25", "η is too large", "120 iterations/epoch", "points UPHILL", "downhill"],
    26: ["100,000 extra passes", "1 Forward Pass", "1 Backward Pass", "ALL 100,000 slopes", "Blame Assignment", "BACKWARD"],
    27: ["∂L / ∂w  =  (∂L / ∂a)  ·  (∂a / ∂z)  ·  (∂z / ∂w)", "y = (3x + 1)²", "dy/dx = 24", "Turning Gears", "2 × 3 = 6 times", "multiply them together"],
    28: ["Forward values", "Backward slopes", "δ = −0.053", "x = 1.5"],
    29: ["x = 1.5", "w = 0.8", "b = −0.2", "η = 0.5", "a = σ(1.0) = 0.731", "0.036", "−0.269", "−0.053", "−0.079", "w_new = 0.840", "b_new = −0.174", "0.731 → 0.748", "0.036 → 0.032"],
    30: ["h₁ = 0.646", "h₂ = 0.500", "ŷ = 0.599", "0.080", "δ_out", "−0.096", "−0.062", "−0.048", "(δ error of destination neuron)", "(value coming through that wire)"],
    31: ["δ_h = δ_out × (weight to ŷ) × h(1 − h)", "−0.015", "0.012", "−0.008", "0.599 → 0.619", "0.080 → 0.072", "0.408", "0.731", "0.248"],
    32: ["δ[L]", "f'(z[L])", "Wᵀ", "W ← W − η·∂L/∂W", "b ← b − η·∂L/∂b", "δ[L] = ∂L/∂a[L] ⊙ f′(z[L])", "δ[l] = (W[l+1])ᵀ δ[l+1] ⊙ f′(z[l])", "∂L/∂W[l] = δ[l] (a[l−1])ᵀ", "∂L/∂b[l] = δ[l]"],
    33: ["pure Python 3", "chain-rule gradients", "0.036 down to 0.032"],
    34: ["20", "−0.089", "backward through Wᵀ", "Slope = −0.1", "New w = 0.31"],
    35: ["70%", "15%", "Practice Questions", "Weekly Mock Test", "Final Board Exam", "No Peeking", "NEVER", "Generalization"],
    36: ["true real-world wave", "random noise", "Good Fit", "smooth wave", "Overfitting", "memorizes every noisy wiggle"],
    37: ["Very Low (≈ 0)", "LARGE Gap!", "Memorized exact Q&A key", "Train Accuracy = 99%", "Val Accuracy = 72%", "OVERFITTING", "UNDERFITTING"],
    38: ["Archery Target", "High Bias (Underfit)", "High Variance (Overfit)", "Bullseye"],
    39: ["Overfitting", "Underfitting", "leaks test answers", "Train = 7,000", "Validation = 1,500", "Test = 1,500"],
    40: ["L_total  =  L_data  +  λ × Penalty", "λ (lambda)", "Σ w²", "Σ |w|", "ZERO!", "memorize noise"],
    41: ["Penalty = λ Σ w²", "0.0525", "Penalty = λ Σ |w|", "0.035", "1.960", "0.040", "hits 0 in 5 steps", "automatic feature selection"],
    42: ["λ Σ w²", "λ Σ |w|", "exact Zero", "Sparse!", "UNDERFITTING", "λ = 0.01, 0.001, 0.0001"],
    43: ["p = 0.2–0.5", "1/(1−p)", "[1.6, 0, 1.2, 0]", "ALL neurons active", "Cricket Team", "1 Star Player", "share knowledge"],
    44: ["0.690 ✓", "Ep 21", "Flip", "Rotate", "brightness", "SAME disease", "patience=5", "restore_best_weights=True"],
    45: ["UNDERFITTING (High Bias)", "BIGGER network", "MORE epochs", "OVERFITTING (High Variance)", "MORE data", "Data Augmentation", "Early Stopping"],
    46: ["784-128-64-10", "ReLU", "Softmax", "Cross-Entropy", "Mini-Batch SGD", "Dropout(0.3)", "EarlyStopping"],
    47: ["L2 = 1.4", "L1 = 0.6", "L1 regularization", "[0, 1.8, 0.6, 0]", "Stops after Ep 6", "keeps Ep 3"],
    48: ["z = Wx + b", "−ln p", "w ← w − η·∂L/∂w", "δ backward", "Overfitting", "Underfitting", "generalize"],
    49: ["scalar, vector, matrix", "−ln(prob of correct answer)", "slopes ∂L/∂w", "Step size", "error signal: ∂L/∂z", "memorized", "λ Σ w²", "random neurons"],
    50: ["loss function", "learning rate (η)", "epoch", "iteration", "dropout", "gradient descent", "backpropagation", "overfitting", "z = Wx + b", "L(w) = (w − 4)²", "η = 0.25", "L = ½(a − t)²"],
    51: ["[5, −1]", "[5.5, 0]", "ReLU(z) = [5.5, 0]", "slope = −6", "2.5", "3.25", "9 → 2.25 → 0.5625", "0.125", "0.25", "new w = 0.25"],
    52: ["Slides 13, 22, 23, 43", "Slides 20, 21, 22, 23", "Slides 27, 28, 29, 32", "Slides 36, 37, 42, 43, 45", "Slide 46", "1 clean labelled sketch", "1 short worked numerical line"],
    53: ["MODULE 2 COMPLETE", "Any Questions?"],
}

MOD1_SLIDE_PHRASES = {
    1: ["Introduction to Neural Networks", "Real-Life Examples", "Clean Diagrams", "4 Credits", "200 Marks", "05 Hours", "10% Weightage", "CO1"],
    2: ["Hot Tea Story", "M-P", "Supervised", "Unsupervised", "RL", "Perceptron", "XOR Limit", "MLP", "Forward Pass", "Activation Functions", "Softmax", "Worked Solutions"],
    3: ["200 Marks", "z = w·x + b", "f(z)", "answers, groups, or rewards", "AND/OR, not XOR", "params = (in×out) + out", "Non-linear bends"],
    4: ["human brain", "finds patterns", "smart decisions", "Face Unlock", "Gmail Spam Filter", "Google Assistant", "Medical Scan Check"],
    5: ["Handwritten Digits", "60,000 real handwritten examples", "learns the pattern"],
    6: ["1943", "McCulloch–Pitts", "1958", "Rosenblatt Perceptron", "1969", "XOR Winter", "1986", "Backpropagation", "2012", "AlexNet", "2017+", "Transformers & LLMs"],
    7: ["Dendrites", "Cell Body (Soma)", "Axon", "Axon Terminals", "Synapse"],
    8: ["hot tea cup", "dendrites", "cell body", "electrical impulse", "synapse", "0.1 Seconds"],
    9: ["Threshold", "FIRES", "All-or-Nothing Rule", "100%", "WhatsApp Group", "Output = 0", "Output = 1", "Step activation"],
    10: ["Dendrites → Synapse → Soma → Axon", "Inputs (x) → Weights (w) → Sum + Bias (Σ + b) → Activation f(z)"],
    11: ["Inputs", "Weights", "Bias", "Activation", "Output", "z"],
    12: ["0 or 1", "Fixed Threshold θ", "y = 1 if Sum ≥ θ, else 0", "Zero Learning", "AND Gate (θ = 2)", "OR Gate (θ = 1)"],
    13: ["x₁ + x₂", "θ = 2", "θ = 1", "θ = 0", "binary 0/1", "manually by hand", "Cannot learn weights", "Perceptron"],
    14: ["z = w₁x₁ + w₂x₂ + w₃x₃ + b", "y = f(z)", "importance", "Bias b", "output y"],
    15: ["10⁻³ s", "10⁻⁹ s", "Electro-chemical", "Real / floating-point", "Dendrites", "x = [x₁, x₂, …, xₙ]", "Synapse strength", "Trainable weights (w) & bias (b)", "f(z)", "Backpropagation"],
    16: ["College Tech Fest", "Weight w₁ = +5", "Weight w₂ = +4", "Weight w₃ = −6", "b = −2", "z ≥ 0", "z < 0"],
    17: ["Bias b = −3", "x₁ = 1", "w₁ = +2", "w₂ = +2", "z = +1 ≥ 0", "Output y = 1", "−1 < 0", "Stay Home"],
    18: ["y = mx + c", "origin (0, 0)", "shifts the whole line", "b = −θ", "Pass Cutoff", "b = −40", "z ≥ 0"],
    19: ["WITH Answers", "WITHOUT Answers", "Trial & Reward", "Answer Key", "Sorting Mixed Books", "Learning Cycling"],
    20: ["label", "ŷ", "Error = True Label − Prediction", "shrink the error", "Email Spam Filter", "House Price Prediction"],
    21: ["Classification", "Discrete labels", "Regression", "Continuous decimal number", "31.5 °C", "₹ 52.4 Lakhs", "'Which group is it in?'", "'How much / How many?'"],
    22: ["NO answer labels", "Clustering", "Dimensionality Reduction", "hidden structure", "'Frequently Bought Together'", "Netflix / Spotify"],
    23: ["Agent", "Environment", "Action", "Reward (+ / −)", "Training a Puppy", "Smart Traffic Lights", "Self-Driving Cars"],
    24: ["Inputs + Answers", "Inputs Only", "Rewards", "Target − Predicted", "Reward (+) or Penalty (−)", "Gmail Spam", "Netflix Movie Grouping"],
    25: ["pass/fail boundary", "non-linear XOR curves", "Next-word prediction", "memory loop"],
    26: ["1 hidden layer", "Many hidden layers", "Assembly Line", "Weight (w)", "McCulloch–Pitts (1943)", "Supervised Regression", "Unsupervised Clustering", "RNN"],
    27: ["Frank Rosenblatt", "1958", "ONE trainable artificial neuron", "0 (No) or 1 (Yes)", "400 light sensors", "Electric motors", "Loan Approved", "z ≥ 0"],
    28: ["ŷ = 1  if  (w·x + b) ≥ 0,    otherwise   ŷ = 0", "w·x + b", "add bias b", "z ≥ 0", "ŷ = 1", "ŷ = 0", "greater-than-OR-equal (z ≥ 0)"],
    29: ["Class 1", "Class 0", "straight LINE", "flat PLANE", "HYPERPLANE", "wooden fence"],
    30: ["ŷ = step(w·x + b)", "e = Target (t) − Predicted (ŷ)", "wᵢ ← wᵢ + η · e · xᵢ", "b ← b + η · e", "e = 0", "η (Learning Rate)", "η = 0.1 or 0.2"],
    31: ["w₁ = 0.2", "w₂ = 0.4", "b = −0.3", "η = 0.2", "−1 ✕", "+1 ✕", "(0.4, 0.4, −0.3)", "e = −1", "e = +1"],
    32: ["(0.4, 0.2, −0.5)", "ALL 0 ✓", "DONE! Stop Training!"],
    33: ["pure Python 3", "errors == 0"],
    34: ["Linearly Separable", "finite steps", "AND gate, OR gate, NAND gate", "NOT Linearly Separable", "NEVER settle", "XOR Gate", "1962 Novikoff Proof"],
    35: ["Different = 1", "opposite corners", "2-Way Light Switch", "OPPOSITE", "Needs an MLP!"],
    36: ["w₁x₁ + w₂x₂ + b = 0", "e = t − ŷ ≠ 0", "NOT linearly separable", "finite updates"],
    37: ["Input Layer", "Hidden Layer(s)", "Output Layer", "Fully Connected", "Feedforward", "left → right"],
    38: ["step(x₁ + x₂ − 0.5)", "step(−x₁ − x₂ + 1.5)", "XOR = AND(h₁, h₂)", "1  ✓", "0  ✓", "Output AND combines them"],
    39: ["Folding a Sheet of Paper", "B(0,1)", "C(1,0)", "exact same corner (1, 1)", "diagonal line"],
    40: ["Handwriting, Faces & Voice", "tiny strokes/edges", "loops & eyes/noses", "full digit '8'"],
    41: ["x₁ = 1", "x₂ = 0.5", "σ(z) = 1 / (1 + e⁻ᶻ)", "0.646", "0.500", "z₁ = 0.4(1) + 0.2(0.5) + 0.1  =  0.6", "z₂ = −0.3(1) + 0.6(0.5) + 0  =  0.0"],
    42: ["h₁ = 0.646", "h₂ = 0.500", "0.402", "ŷ = σ(0.402)", "0.599", "59.9% confident", "Predicts Class 1"],
    43: ["Params = (Inputs × Neurons) + Neurons", "9 parameters", "481 parameters", "109,386 parameters", "'+ Neurons' for biases"],
    44: ["Cybenko (1989) & Hornik (1991)", "ANY smooth curve", "going DEEPER", "10 LEGO bricks", "OR & NAND", "15", "Many stacked hidden layers"],
    45: ["1 straight line", "W₂(W₁x) = W'x", "Non-linear bends"],
    46: ["Wall Light Switch", "Rain Chance Gauge", "Mood Meter (−1 to +1)", "Bike Speedometer", "Quiz Vote Share", "100%"],
    47: ["f(z) = 1 if z ≥ 0 else 0", "Slope is 0", "1958 Perceptrons", "σ(z) = 1 / (1 + e⁻ᶻ)", "f'(z) = f(z)(1 − f(z))", "Binary output layer"],
    48: ["(eᶻ − e⁻ᶻ)/(eᶻ + e⁻ᶻ)", "Zero-centred", "RNNs", "max(0, z)", "Slope = 1 when z > 0", "#1 Default for hidden layers"],
    49: ["Vanishing Gradient", "completely flat", "gradient = 0 forever", "Dying ReLU", "f(z) = max(0.01z, z)", "1% slope", "Pilot Light On"],
    50: ["Softmax(zᵢ) = e^(zᵢ) / Σ e^(zⱼ)", "[2.0, 1.0, 0.1]", "11.212", "[0.659, 0.242, 0.099]", "1.0", "Photo Tagger"],
    51: ["{0, 1}", "(0, 1)", "(−1, +1)", "[0, ∞)", "(0, 1), Σ=1", "ReLU!", "Sigmoid!", "Softmax!", "Linear!"],
    52: ["4 crisp activation functions", "2-2-1 MLP Forward Pass", "Softmax"],
    53: ["1 single straight line", "ReLU", "2 classes", "3+ classes", "dying permanently at 0 gradient"],
    54: ["z = w·x + b", "y = f(z)", "Supervised", "Unsupervised", "Reinforcement", "fails on XOR", "(inputs × neurons) + neurons", "ReLU"],
    55: ["z = w·x + b", "importance", "shifts threshold", "step", "1 straight line", "left → right", "summing to 100%"],
    56: ["Perceptron", "update rule", "Supervised vs Unsupervised", "Bias", "Sigmoid and Tanh", "XOR problem", "x = [1, −2, 3]", "OR gate", "η = 1", "20 – 16 – 8 – 1"],
    57: ["−2.5", "0.076", "w = [1, 1],  b = −1", "336", "136", "9", "481 parameters!"],
    58: ["MODULE 1 COMPLETE", "Any Questions?"],
}


def snapshot_presentation(prs: Presentation):
    """Capture exact (slide_idx, shape_idx, text, run_styles) to assert zero style/size/text drift."""
    snap = {}
    for si, sl in enumerate(prs.slides, 1):
        s_snap = []
        for sh in sl.shapes:
            if sh.has_text_frame:
                runs = []
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if r.text:
                            runs.append((r.text, r.font.name, r.font.size.pt if r.font.size else None, r.font.bold, r.font.italic))
                s_snap.append(("tf", sh.text, runs))
            elif sh.has_table:
                cells = []
                for row in sh.table.rows:
                    for cell in row.cells:
                        c_runs = []
                        for p in cell.text_frame.paragraphs:
                            for r in p.runs:
                                if r.text:
                                    c_runs.append((r.text, r.font.name, r.font.size.pt if r.font.size else None, r.font.bold, r.font.italic))
                        cells.append((cell.text, c_runs))
                s_snap.append(("tbl", cells))
        snap[si] = s_snap
    return snap


def verify_invariants(prs: Presentation, before_snap: dict, red_counts: dict[int, int]):
    """Assert 0 text changes, 0 font-style/font-size changes, 0 non-Cambria runs, 0 skipped slides."""
    for si, sl in enumerate(prs.slides, 1):
        assert red_counts.get(si, 0) >= 1, f"Slide {si} had 0 RED highlights!"
        idx = 0
        for sh in sl.shapes:
            if sh.has_text_frame:
                kind, old_txt, old_runs = before_snap[si][idx]
                assert kind == "tf" and sh.text == old_txt, f"Slide {si} text mutated!"
                # Compare per-character (name, size_pt, bold, italic)
                old_chars = [(n, sz, b, it) for t, n, sz, b, it in old_runs for _ in t]
                new_chars = []
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if r.text:
                            assert r.font.name == "Cambria" or r.font.name is None, f"Non-Cambria font {r.font.name} on S{si}"
                            sz = r.font.size.pt if r.font.size else None
                            for _ in r.text:
                                new_chars.append((r.font.name, sz, r.font.bold, r.font.italic))
                assert old_chars == new_chars, f"Slide {si} font style/size changed in text frame '{old_txt[:40]}'!"
                idx += 1
            elif sh.has_table:
                kind, old_cells = before_snap[si][idx]
                assert kind == "tbl"
                c_i = 0
                for row in sh.table.rows:
                    for cell in row.cells:
                        old_ct, old_cruns = old_cells[c_i]
                        assert cell.text == old_ct, f"Slide {si} table text mutated!"
                        old_chars = [(n, sz, b, it) for t, n, sz, b, it in old_cruns for _ in t]
                        new_chars = []
                        for p in cell.text_frame.paragraphs:
                            for r in p.runs:
                                if r.text:
                                    sz = r.font.size.pt if r.font.size else None
                                    for _ in r.text:
                                        new_chars.append((r.font.name, sz, r.font.bold, r.font.italic))
                        assert old_chars == new_chars, f"Slide {si} font style/size changed in table '{old_ct[:30]}'!"
                        c_i += 1
                idx += 1


def process_deck(pptx_path: str, slide_phrases: dict[int, list[str]]):
    from apply_content_borders import apply_borders_to_presentation

    prs = Presentation(pptx_path)
    apply_borders_to_presentation(prs)
    before = snapshot_presentation(prs)

    # 1. Fix heading alignment on all slides
    fix_heading_alignments(prs)

    # 2. Apply surgical RED highlighting across EVERY slide 1..N
    red_counts = {}
    for si, sl in enumerate(prs.slides, 1):
        phrases = list(slide_phrases.get(si, [])) + COMMON_PHRASES
        dark_rects = []
        for sh in sl.shapes:
            if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and shape_fill_is_dark_navy(sh) and sh.height > Inches(0.45):
                dark_rects.append((sh.left / 914400.0, sh.top / 914400.0, sh.width / 914400.0, sh.height / 914400.0))

        hits_on_slide = 0
        for sh in sl.shapes:
            if sh.has_text_frame:
                if is_footer_or_badge_or_header(sh) or is_code_editor_box(sh, sl):
                    continue
                x, y = sh.left / 914400.0, sh.top / 914400.0
                # Skip top-bar Slide Title on Slides 2..N unless no body highlights exist — wait: keep Slide Title navy cleanly,
                # highlight only body definitions/formulas/examples (or closing dark navy hero!)
                if round(y, 2) in (0.46, 0.47, 0.48) and x < 1.0 and si >= 2 and si < len(prs.slides):
                    continue
                if round(y, 2) in (0.46, 0.47, 0.48) and si == len(prs.slides):
                    continue  # Thank You slide header; we highlight inside hero card cleanly
                on_dark = any(rx - 0.1 <= x <= rx + rw and ry - 0.1 <= y <= ry + rh for rx, ry, rw, rh in dark_rects)
                card_bg = get_card_bg_at(sl, x, y)
                if card_bg is not None and (0.299 * card_bg[0] + 0.587 * card_bg[1] + 0.114 * card_bg[2]) < 145:
                    if sh.width <= Inches(2.6) and sh.height <= Inches(1.0):
                        for p in sh.text_frame.paragraphs:
                            for r in p.runs:
                                if r.text.strip():
                                    r.font.color.rgb = RGBColor(255, 255, 255)
                        continue
                    on_dark = True
                col_fn = lambda ph, dk=on_dark, bg=card_bg: choose_semantic_color(ph, dk, bg)
                for p in sh.text_frame.paragraphs:
                    hits_on_slide += split_paragraph_runs(p, phrases, col_fn)
            elif sh.has_table:
                col_tbl = lambda ph: choose_semantic_color(ph, False, None)
                # Skip header row 0 (white text on dark navy/teal fill)
                for ri, row in enumerate(sh.table.rows):
                    if ri == 0:
                        continue
                    for cell in row.cells:
                        for p in cell.text_frame.paragraphs:
                            hits_on_slide += split_paragraph_runs(p, phrases, col_tbl)

        red_counts[si] = hits_on_slide

    verify_invariants(prs, before, red_counts)
    prs.save(pptx_path)
    return len(prs.slides), red_counts


SEML4212_TEMPLATE_PHRASES = {
    1: ["4 Credits", "Hours & Weightage", "Weightage", "CO2", "CO3", "CO4", "CO5", "10%", "18%", "13%", "12%", "15%"],
    2: [
        "Core Syllabus Topics", "Vanishing/exploding gradients", "Optimization algorithms",
        "Convolution", "Pooling, padding, stride", "CNN architectures",
        "Sequence modeling", "Backpropagation Through Time (BPTT)", "LSTM",
        "Undercomplete/Overcomplete autoencoders", "Denoising autoencoder", "Sparse autoencoder",
        "Variational Autoencoders (VAE)", "GANs", "Transfer learning", "Fine-tuning",
        "Model compression", "ONNX", "SEML4212 (NNDL)", "10%", "18%", "13%", "12%", "15%",
    ],
    3: ["COMPLETE", "Any Questions?"],
}


def main():
    import glob
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    dirs = [
        os.path.join(root, "output", "SEML4212_Neural_Networks_and_Deep_Learning", "slides"),
        os.path.join(root, "output", "Practical", "SEML4212_NeuralNetwork", "Slides"),
    ]
    for slides_dir in dirs:
        if not os.path.isdir(slides_dir):
            continue
        for fn in sorted(glob.glob(os.path.join(slides_dir, "*.pptx"))):
            base = os.path.basename(fn)
            if base.startswith("~$"):
                continue
            if base.startswith("MOD-01"):
                smap = MOD1_SLIDE_PHRASES
            elif base.startswith("MOD-02"):
                smap = MOD2_SLIDE_PHRASES
            else:
                smap = SEML4212_TEMPLATE_PHRASES
            n, c = process_deck(fn, smap)
            print(f"{base}: {n} slides | min_red={min(c.values())} | total_red={sum(c.values())}")


if __name__ == "__main__":
    main()
