"""
SEML4212 Practical 2: Implementation of Perceptron and Activation Functions
Generates an academic 16:9 PowerPoint presentation matching GEMINI.md and SECE4221 Practical standards.
Output: output/Practical/SEML4212_NeuralNetwork/Slides/PRAC-02 - Implementation of Perceptron and Activation Functions - Slides.pptx
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
from PIL import Image, ImageDraw, ImageFont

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

COURSE_LABEL = "SEML4212 – Neural Networks & Deep Learning"


def _load_cambria(pt: int, bold: bool = False):
    p = r"C:\Windows\Fonts\cambriab.ttf" if bold else r"C:\Windows\Fonts\cambria.ttf"
    return ImageFont.truetype(p, pt) if os.path.exists(p) else ImageFont.load_default()


def generate_plots(plot_dir: str) -> tuple[str, str]:
    """Generate crisp 2x supersampled Cambria plots for Task A3 (5 activations) and AND/OR/XOR linear separability."""
    os.makedirs(plot_dir, exist_ok=True)
    S = 2  # supersample scale for razor-sharp curves and Cambria text

    # 1. Task A3: 5 Activation Functions (2x3 subplot)
    W, H = 1320 * S, 780 * S
    im = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    dr = ImageDraw.Draw(im)
    f_title = _load_cambria(27 * S, bold=True)
    f_tick = _load_cambria(22 * S, bold=False)
    f_sum_t = _load_cambria(30 * S, bold=True)
    f_sum_b = _load_cambria(27 * S, bold=True)

    xs = np.linspace(-5.0, 5.0, 400)
    specs = [
        ("1. Step Function {0, 1}", np.where(xs >= 0, 1.0, 0.0), -0.25, 1.25, "#0F294A", False),
        ("2. Sigmoid (0, 1)", 1.0 / (1.0 + np.exp(-xs)), -0.15, 1.15, "#C41414", False),
        ("3. Tanh (-1, 1)", np.tanh(xs), -1.25, 1.25, "#0D7377", False),
        ("4. ReLU [0, ∞)", np.maximum(0.0, xs), -0.8, 5.5, "#15803D", False),
        ("5. Linear (-∞, ∞)", xs, -5.5, 5.5, "#0369A1", False),
        ("Task A3 Summary", None, 0.0, 1.0, "#0369A1", True),
    ]
    cw, ch = 395 * S, 330 * S
    gx0, gy0, gdx, gdy = 36 * S, 30 * S, 428 * S, 375 * S

    for idx, (ttl, ys, ymin, ymax, col, is_box) in enumerate(specs):
        r, c = divmod(idx, 3)
        px0, py0 = gx0 + c * gdx, gy0 + r * gdy
        if is_box:
            dr.rectangle([px0 + 18*S, py0 + 42*S, px0 + cw - 10*S, py0 + ch - 14*S], fill="#EFF6FF", outline="#0369A1", width=2*S)
            dr.text((px0 + cw//2, py0 + 100*S), "Task A3 Summary", font=f_sum_t, fill="#0F294A", anchor="mm")
            dr.multiline_text((px0 + cw//2, py0 + 205*S), "Sigmoid: Range (0, 1)\nTanh: Range (-1, 1)\nReLU: Zeros x < 0",
                              font=f_sum_b, fill="#1E293B", anchor="mm", align="center", spacing=14*S)
            continue

        # Plot title & white inner frame
        dr.text((px0 + cw//2 + 12*S, py0 + 18*S), ttl, font=f_title, fill="#0F294A", anchor="mm")
        bx0, by0, bx1, by1 = px0 + 44*S, py0 + 42*S, px0 + cw - 10*S, py0 + ch - 28*S
        dr.rectangle([bx0, by0, bx1, by1], fill="#FFFFFF", outline="#64748B", width=S)

        def to_px(xv, yv):
            tx = bx0 + (xv + 5.0) / 10.0 * (bx1 - bx0)
            ty = by1 - (yv - ymin) / (ymax - ymin) * (by1 - by0)
            return int(round(tx)), int(round(ty))

        # Light gridlines & axis lines
        for xt in (-4, -2, 0, 2, 4):
            gx, _ = to_px(xt, ymin)
            dr.line([(gx, by0), (gx, by1)], fill="#E2E8F0" if xt != 0 else "#94A3B8", width=S if xt != 0 else 2*S)
            dr.text((gx, by1 + 14*S), str(xt), font=f_tick, fill="#475569", anchor="mm")
        for yt in np.linspace(ymin + 0.1*(ymax-ymin), ymax - 0.1*(ymax-ymin), 4):
            _, gy = to_px(0, yt)
            dr.line([(bx0, gy), (bx1, gy)], fill="#E2E8F0", width=S)
        _, y0_px = to_px(0, 0.0)
        if by0 <= y0_px <= by1:
            dr.line([(bx0, y0_px), (bx1, y0_px)], fill="#94A3B8", width=2*S)
        for ylbl in (round(ymin, 1), 0 if ymin < 0 < ymax else round((ymin+ymax)/2, 1), round(ymax, 1)):
            _, ly = to_px(0, ylbl)
            if by0 <= ly <= by1:
                dr.text((bx0 - 6*S, ly), f"{ylbl:g}", font=f_tick, fill="#475569", anchor="rm")

        # Draw curve (break vertical jump cleanly on Step at x=0)
        pts = [to_px(float(xv), float(yv)) for xv, yv in zip(xs, ys)]
        if ttl.startswith("1. Step"):
            neg_pts = [to_px(float(xv), 0.0) for xv in xs if xv < 0]
            pos_pts = [to_px(float(xv), 1.0) for xv in xs if xv >= 0]
            dr.line(neg_pts, fill=col, width=4*S)
            dr.line(pos_pts, fill=col, width=4*S)
        else:
            dr.line(pts, fill=col, width=4*S, joint="curve")

    act_path = os.path.join(plot_dir, "activations_2x3.png")
    im.resize((1320, 780), Image.Resampling.LANCZOS).save(act_path)

    # 2. AND vs OR vs XOR Linear Separability
    SW, SH = 1230 * S, 480 * S
    sim = Image.new("RGBA", (SW, SH), (255, 255, 255, 0))
    sdr = ImageDraw.Draw(sim)
    f_lbl = _load_cambria(16 * S, bold=True)
    f_warn = _load_cambria(19 * S, bold=True)

    pts = [(0, 0), (0, 1), (1, 0), (1, 1)]
    cases = [
        ("AND Logic (Separable)", [0, 0, 0, 1], "and", "#15803D"),
        ("OR Logic (Separable)", [0, 1, 1, 1], "or", "#0369A1"),
        ("XOR Logic (Impossible!)", [0, 1, 1, 0], None, "#C41414"),
    ]
    for ci, (ttl, targets, mode, col) in enumerate(cases):
        px0, py0 = 28 * S + ci * 400 * S, 24 * S
        bx0, by0, bx1, by1 = px0 + 48 * S, py0 + 48 * S, px0 + 372 * S, py0 + 402 * S
        sdr.text(((bx0 + bx1)//2, py0 + 20 * S), ttl, font=f_title, fill="#0F294A", anchor="mm")
        sdr.rectangle([bx0, by0, bx1, by1], fill="#FFFFFF", outline="#64748B", width=2*S)

        def s_px(xv, yv):
            tx = bx0 + (xv + 0.35) / 1.75 * (bx1 - bx0)
            ty = by1 - (yv + 0.35) / 1.75 * (by1 - by0)
            return int(round(tx)), int(round(ty))

        for tval in (0, 1):
            gx, _ = s_px(tval, 0); _, gy = s_px(0, tval)
            sdr.line([(gx, by0), (gx, by1)], fill="#E2E8F0", width=S)
            sdr.line([(bx0, gy), (bx1, gy)], fill="#E2E8F0", width=S)
            sdr.text((gx, by1 + 14*S), str(tval), font=f_tick, fill="#334155", anchor="mm")
            sdr.text((bx0 - 10*S, gy), str(tval), font=f_tick, fill="#334155", anchor="rm")
        sdr.text(((bx0 + bx1)//2, by1 + 36*S), "X1", font=f_lbl, fill="#0F294A", anchor="mm")

        if mode == "and":
            pA, pB = s_px(0.15, 1.35), s_px(1.35, 0.15)
            sdr.line([pA, pB], fill=col, width=4*S)
        elif mode == "or":
            pA, pB = s_px(-0.25, 0.75), s_px(0.75, -0.25)
            sdr.line([pA, pB], fill=col, width=4*S)
        else:
            cx, cy = s_px(0.5, 0.5)
            sdr.rounded_rectangle([cx - 105*S, cy - 34*S, cx + 105*S, cy + 34*S], radius=10*S, fill="#FEE2E2", outline="#C41414", width=2*S)
            sdr.multiline_text((cx, cy), "No Single\nStraight Line!", font=f_warn, fill="#C41414", anchor="mm", align="center", spacing=4*S)

        for (px, py), t in zip(pts, targets):
            cx, cy = s_px(px, py)
            r_pt = 11 * S
            if t == 1:
                sdr.ellipse([cx - r_pt, cy - r_pt, cx + r_pt, cy + r_pt], fill="#15803D", outline="#0F294A", width=2*S)
            else:
                sdr.polygon([(cx, cy - r_pt - 2*S), (cx - r_pt, cy + r_pt), (cx + r_pt, cy + r_pt)], fill="#C41414", outline="#0F294A", width=2*S)
            sdr.text((cx, cy - 22*S), f"({px},{py})→{t}", font=f_lbl, fill="#0F294A", anchor="mm")

    sep_path = os.path.join(plot_dir, "linear_separability.png")
    sim.resize((1230, 480), Image.Resampling.LANCZOS).save(sep_path)
    return act_path, sep_path


def build_presentation():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    soelogo_path = os.path.join(root, "soelogo.png")
    watermark_src = os.path.join(root, "watermark.png")
    watermark_faint = prepare_faint_watermark(watermark_src, os.path.join(root, "temp", "watermark_faint.png"), 0.08)
    act_plot, sep_plot = generate_plots(os.path.join(root, "temp", "nndl_p2_plots"))

    out_dir = os.path.join(root, "output", "SEML4212_Neural_Networks_and_Deep_Learning", "Practical", "Slides")
    os.makedirs(out_dir, exist_ok=True)
    out_pptx = os.path.join(out_dir, "PRAC-02 - Implementation of Perceptron and Activation Functions - Slides.pptx")

    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    set_theme_and_masters_cambria(prs)
    blank_layout = prs.slide_layouts[6]

    TOTAL_SLIDES = 15
    slide_idx = 0
    section_starts: dict[str, tuple[int, object]] = {}

    def next_slide(title=None, section=None, tsize=27.5, mark_section=None):
        nonlocal slide_idx
        sl = prs.slides.add_slide(blank_layout)
        slide_idx += 1
        if title is not None:
            decorate_content_slide(
                sl, title, section, slide_idx, TOTAL_SLIDES,
                soelogo_path, watermark_faint, title_size=tsize,
                footer_tag="Practical 2", course_label=COURSE_LABEL,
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

    pill = add_card(s0, 0.95, 1.35, 6.25, 0.44, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.2, radius=0.45)
    ptf = pill.text_frame; ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
    set_run(pp.add_run(), "SEML4212  •  NEURAL NETWORKS & DEEP LEARNING LAB", 14.5, bold=True, color=NAVY)

    add_text_box(
        s0, 0.95, 2.02, 11.65, 1.85,
        [
            {"space_after": 12, "runs": [
                ("Practical 2: Perceptron & Activation Functions", 35, True, NAVY),
            ]},
            {"space_after": 6, "runs": [
                ("NumPy Activations, ", 21.5, False, TEAL),
                ("Smart Irrigation Neuron", 21.5, True, HL_RED),
                (" & ", 21.5, False, TEAL),
                ("Perceptron Learning Rule", 21.5, True, HL_BLUE),
            ]},
        ],
        margin_in=0.0,
    )

    info_cards = [
        ("Syllabus Ref", "SEML4212  •  Practical 02 (CO1, 2 Hrs)"),
        ("Core Components", "Weighted Sum z + Step / Sigmoid / ReLU"),
        ("Lab Scope", "5 Activations, Irrigation, AND, OR & XOR"),
    ]
    for ci, (k, v) in enumerate(info_cards):
        cx = 0.95 + ci * 3.95
        add_card(s0, cx, 4.45, 3.70, 1.20, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0)
        bar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(4.45), Inches(3.70), Inches(0.08))
        bar.fill.solid(); bar.fill.fore_color.rgb = TEAL if ci == 1 else NAVY; no_border(bar)
        add_text_box(
            s0, cx + 0.16, 4.62, 3.38, 0.95,
            [
                (k, 14.5, True, TEAL, 4),
                (v, 16.5, True, HL_BLUE if ci == 0 else (HL_GREEN if ci == 2 else NAVY), 0),
            ],
            margin_in=0.0,
        )

    add_card(s0, 0.95, 5.88, 5.55, 0.56, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0, radius=0.03)
    pbar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(5.88), Inches(0.09), Inches(0.56))
    pbar.fill.solid(); pbar.fill.fore_color.rgb = TEAL; no_border(pbar)
    add_text_box(
        s0, 1.15, 5.91, 5.20, 0.50,
        [{"runs": [("Presented by:  ", 16.5, True, TEAL), ("Mr. Rajkumar Sharma", 18.0, True, NAVY)]}],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )

    add_text_box(
        s0, 0.95, 6.62, 11.5, 0.35,
        [("School of Engineering  |  P P Savani University", 15, True, MUTED, 0)],
        margin_in=0.0,
    )
    add_notes(s0, "Welcome to NNDL Practical 2 on Kaggle: implementing activation functions, guided Smart Irrigation neuron, automatic Perceptron training, and XOR limits.")

    # =========================================================================
    # SLIDE 2: PRACTICAL 2 LAB ROADMAP
    # =========================================================================
    sl = next_slide("Practical 2 Lab Roadmap (Parts A–D)", "PRACTICAL 2 ROADMAP", mark_section="TOC")
    toc_items = [
        ("Foundations & Theory (Slides 3–4)", "Aim, 5 outcomes, Kaggle setup, artificial neuron diagram & formula", NAVY, LIGHT_BLUE_BG, None),
        ("Part A: Activation Functions (Slides 5–7)", "Step, Sigmoid, Tanh, ReLU & Linear formulas, NumPy code & 2×3 plots", TEAL, LIGHT_TEAL_BG, "PartA"),
        ("Part B: Smart Irrigation (Slides 8–9)", "Real-world Water Pump ON/OFF AND logic, manual weights & bias code", ACCENT_BLUE, LIGHT_BLUE_BG, "PartB"),
        ("Part C: Learning Rule (Slides 10–12)", "Weight/bias updates, numerical trace, AND/OR convergence & XOR limit", GREEN_NODE, LIGHT_GREEN_BG, "PartC"),
        ("Part D: Assignments & Viva (Slides 13–15)", "Streetlight, Rain Alert, LR tests, conceptual notes, 10 viva Qs & submission", RGBColor(180, 83, 9), LIGHT_AMBER_BG, "PartD"),
    ]
    coords = [(0.55, 1.38, 6.00, 1.65), (6.78, 1.38, 6.00, 1.65), (0.55, 3.22, 6.00, 1.65), (6.78, 3.22, 6.00, 1.65), (0.55, 5.06, 12.23, 1.70)]
    toc_cards = []
    for (ctitle, cdesc, cbdr, cfill, key), (cx, cy, cw, ch) in zip(toc_items, coords):
        c = add_card(sl, cx, cy, cw, ch, fill=cfill, border=cbdr, border_pt=1.35)
        add_text_box(sl, cx + 0.20, cy + 0.14, cw - 0.40, ch - 0.24, [(ctitle, 20.5, True, cbdr, 6), (cdesc, 17.0, False, CHARCOAL, 0)], margin_in=0.0)
        if key:
            toc_cards.append((c, key))
    add_notes(sl, "Preview the four parts of Practical Assignment 2 so students understand how Part A builds blocks used in Parts B, C, and D.")

    # =========================================================================
    # SLIDE 3: AIM, LEARNING OUTCOMES & SOFTWARE SETUP
    # =========================================================================
    sl = next_slide("Aim, Learning Outcomes & Software Setup", "AIM & REQUIREMENTS")
    add_card(sl, 0.55, 1.38, 6.45, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 6.05, 0.40, [("5 Learning Outcomes (CO1):", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 6.05, 4.65, [
        {"runs": [("1. Activations in NumPy: ", 17.5, True, HL_TEAL), ("Implement Step, Sigmoid, Tanh, ReLU & Linear.", 17.5, False, CHARCOAL)]},
        {"runs": [("2. Forward Pass: ", 17.5, True, HL_BLUE), ("Compute weighted sum ", 17.5, False, CHARCOAL), ("z", 17.5, True, HL_RED), (" & apply activation.", 17.5, False, CHARCOAL)]},
        {"runs": [("3. Real-World Neuron: ", 17.5, True, HL_GREEN), ("Build a binary ", 17.5, False, CHARCOAL), ("Smart Irrigation", 17.5, True, HL_GREEN), (" perceptron.", 17.5, False, CHARCOAL)]},
        {"runs": [("4. Training Loop: ", 17.5, True, NAVY), ("Automatically update ", 17.5, False, CHARCOAL), ("weights & bias", 17.5, True, HL_RED), (" via error rule.", 17.5, False, CHARCOAL)]},
        {"runs": [("5. Single-Layer Limit: ", 17.5, True, HL_RED), ("Diagnose why one perceptron fails on ", 17.5, False, CHARCOAL), ("XOR", 17.5, True, HL_RED), (".", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=10)

    add_card(sl, 7.20, 1.38, 5.58, 2.70, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.40, 1.48, 5.18, 0.38, [("Practical Aim:", 20.0, True, NAVY, 0)], margin_in=0.0)
    add_text_box(sl, 7.40, 1.96, 5.18, 2.02, [{
        "space_after": 0,
        "runs": [
            ("Implement ", 17.0, False, CHARCOAL),
            ("activation functions", 17.0, True, HL_TEAL),
            (", develop a ", 17.0, False, CHARCOAL),
            ("single-layer perceptron", 17.0, True, HL_BLUE),
            (" for real-world binary decisions, and learn automatic parameter updates via the ", 17.0, False, CHARCOAL),
            ("Perceptron Learning Algorithm", 17.0, True, HL_RED),
            (".", 17.0, False, CHARCOAL),
        ],
    }], margin_in=0.0)

    add_card(sl, 7.20, 4.26, 5.58, 2.52, fill=LIGHT_AMBER_BG, border=RGBColor(180, 83, 9), border_pt=1.35)
    add_text_box(sl, 7.40, 4.36, 5.18, 0.38, [("Software Stack (Kaggle Notebook):", 19.5, True, RGBColor(180, 83, 9), 0)], margin_in=0.0)
    add_bullet_list(sl, 7.40, 4.82, 5.18, 1.85, [
        {"runs": [("Tools: ", 17.0, True, NAVY), ("Kaggle Python 3 Notebook, ", 17.0, False, CHARCOAL), ("NumPy & Matplotlib", 17.0, True, HL_BLUE), (".", 17.0, False, CHARCOAL)]},
        {"runs": [("Fallback Install: ", 17.0, True, HL_RED), ("!pip install numpy matplotlib", 16.0, True, HL_RED), (" if needed.", 17.0, False, CHARCOAL)]},
    ], size_pt=17.0, space_after=8)
    add_notes(sl, "State the Aim and 5 Outcomes from Practical Assignment 2 cleanly, noting only NumPy and Matplotlib are required inside Kaggle.")

    # =========================================================================
    # SLIDE 4: THEORY — ARTIFICIAL PERCEPTRON ARCHITECTURE & MATH
    # =========================================================================
    sl = next_slide("Theory: Artificial Perceptron Model & Formulas", "SECTION 4 • THEORY")
    # Left editable diagram
    add_card(sl, 0.55, 1.38, 6.75, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.72, 1.48, 6.41, 0.38, [("Single-Layer Artificial Perceptron Architecture", 19.0, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    # Arrows connecting inputs -> Summation -> Activation -> Output
    add_connector_line(sl, 1.45, 2.55, 3.25, 3.65, color=NAVY, width_pt=2.0, arrow_end=True)
    add_connector_line(sl, 1.45, 3.65, 3.25, 3.65, color=NAVY, width_pt=2.0, arrow_end=True)
    add_connector_line(sl, 1.45, 4.75, 3.25, 3.65, color=NAVY, width_pt=2.0, arrow_end=True)
    add_connector_line(sl, 3.25, 2.35, 3.25, 3.15, color=HL_RED, width_pt=2.0, arrow_end=True)  # Bias b
    add_connector_line(sl, 3.70, 3.65, 4.95, 3.65, color=TEAL, width_pt=2.5, arrow_end=True)
    add_connector_line(sl, 5.65, 3.65, 6.60, 3.65, color=GREEN_NODE, width_pt=2.5, arrow_end=True)

    add_circle_node(sl, 1.25, 2.55, 0.32, "x1", ACCENT_BLUE, ACCENT_BLUE, font_pt=14.0)
    add_circle_node(sl, 1.25, 3.65, 0.32, "x2", ACCENT_BLUE, ACCENT_BLUE, font_pt=14.0)
    add_circle_node(sl, 1.25, 4.75, 0.32, "xn", ACCENT_BLUE, ACCENT_BLUE, font_pt=14.0)
    add_circle_node(sl, 3.25, 2.18, 0.30, "b", HL_RED, HL_RED, font_pt=14.0)
    add_circle_node(sl, 3.25, 3.65, 0.48, "Σ\nz", NAVY, NAVY, font_pt=14.5)
    add_circle_node(sl, 5.20, 3.65, 0.44, "f(z)\nStep", TEAL, TEAL, font_pt=13.5)
    add_circle_node(sl, 6.72, 3.65, 0.36, "ŷ\n0/1", GREEN_NODE, GREEN_NODE, font_pt=13.5)

    add_text_box(sl, 2.00, 2.68, 0.48, 0.30, [("w1", 13.5, True, HL_BLUE, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 2.05, 3.35, 0.48, 0.30, [("w2", 13.5, True, HL_BLUE, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 2.12, 4.38, 0.48, 0.30, [("wn", 13.5, True, HL_BLUE, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    add_text_box(sl, 3.38, 2.52, 0.72, 0.30, [("Bias", 13.0, True, HL_RED, 0)], margin_in=0.0)
    add_text_box(sl, 4.00, 3.30, 0.55, 0.30, [("z", 14.5, True, HL_TEAL, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    add_card(sl, 0.80, 5.55, 6.25, 1.00, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.2)
    add_text_box(sl, 0.95, 5.62, 5.95, 0.86, [
        ("Weighted Sum:  z = x₁w₁ + x₂w₂ + ... + xₙwₙ + b", 16.0, True, NAVY, 2),
        ("Neuron Output:  ŷ = f(z)   →   1 if z >= 0 else 0", 15.5, True, HL_RED, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    # Right explanation card
    add_card(sl, 7.50, 1.38, 5.28, 5.40, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 7.70, 1.48, 4.88, 0.40, [("Role of Each Component:", 20.0, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 7.70, 1.98, 4.88, 4.65, [
        {"runs": [("Inputs (x): ", 17.5, True, HL_BLUE), ("Numerical features like soil dryness or darkness.", 17.5, False, CHARCOAL)]},
        {"runs": [("Weights (w): ", 17.5, True, HL_TEAL), ("Control ", 17.5, False, CHARCOAL), ("importance", 17.5, True, HL_TEAL), (" of each feature.", 17.5, False, CHARCOAL)]},
        {"runs": [("Bias (b): ", 17.5, True, HL_RED), ("Shifts the activation ", 17.5, False, CHARCOAL), ("threshold", 17.5, True, HL_RED), (" cleanly left/right.", 17.5, False, CHARCOAL)]},
        {"runs": [("Step Activation f(z): ", 17.5, True, HL_GREEN), ("Converts continuous sum z into a binary decision (", 17.5, False, CHARCOAL), ("1 or 0", 17.5, True, HL_GREEN), (").", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=10)
    add_notes(sl, "Walk through the editable perceptron diagram step by step: multiply inputs by weights, add bias, pass z into f(z), emit binary prediction y_hat.")

    # =========================================================================
    # SLIDE 5: PART A — 5 ACTIVATION FUNCTIONS TABLE & TEST OUTPUT
    # =========================================================================
    sl = next_slide("Part A: Activation Functions & Verified Outputs", "PART A • ACTIVATIONS", mark_section="PartA")
    act_rows = [
        ["Activation", "Formula", "Output Range", "Lab Task"],
        [[("Step", 14.5, True, NAVY)], "1 if x >= 0 else 0", "{0, 1}", "Provided"],
        [[("Sigmoid", 14.5, True, HL_RED)], "1 / (1 + e^(-x))", "(0, 1)", [("Implement", 14.5, True, HL_RED)]],
        [[("Tanh", 14.5, True, HL_TEAL)], "tanh(x)", "(-1, 1)", [("Implement", 14.5, True, HL_TEAL)]],
        [[("ReLU", 14.5, True, HL_GREEN)], "max(0, x)", "[0, ∞)", [("Implement", 14.5, True, HL_GREEN)]],
        [[("Linear", 14.5, True, HL_BLUE)], "f(x) = x", "(-∞, ∞)", "Provided"],
    ]
    add_styled_table(sl, act_rows, 0.55, 1.38, 6.75, 3.60, col_widths_in=[1.40, 2.25, 1.55, 1.55], font_size=14.5, center_cols={2, 3})

    add_card(sl, 0.55, 5.18, 6.75, 1.60, fill=LIGHT_AMBER_BG, border=RGBColor(180, 83, 9), border_pt=1.35)
    add_text_box(sl, 0.74, 5.26, 6.37, 1.44, [{
        "space_after": 0,
        "runs": [
            ("Why Nonlinearity Matters (Q13): ", 16.5, True, HL_RED),
            ("Without nonlinear activations (", 16.5, False, CHARCOAL),
            ("Sigmoid, Tanh, ReLU", 16.5, True, HL_TEAL),
            ("), stacking 100 linear layers collapses into just ", 16.5, False, CHARCOAL),
            ("one linear transformation", 16.5, True, HL_BLUE),
            ("!", 16.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    # Right card: Verified numeric output for x = [-4, -2, 0, 2, 4]
    add_card(sl, 7.52, 1.38, 5.26, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.72, 1.48, 4.86, 0.40, [("Test Results: x = [-4, -2, 0, 2, 4]", 19.0, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 7.72, 2.00, 4.86, 4.65, [
        {"runs": [("Step: ", 16.5, True, NAVY), ("[0, 0, 1, 1, 1]", 16.5, True, HL_BLUE), (" — sharp threshold at 0.", 16.0, False, CHARCOAL)]},
        {"runs": [("Sigmoid: ", 16.5, True, HL_RED), ("[0.018, 0.119, 0.500, 0.881, 0.982]", 15.5, True, HL_RED), (" — strictly in (0, 1).", 16.0, False, CHARCOAL)]},
        {"runs": [("Tanh: ", 16.5, True, HL_TEAL), ("[-0.999, -0.964, 0.0, 0.964, 0.999]", 15.5, True, HL_TEAL), (" — zero-centered!", 16.0, False, CHARCOAL)]},
        {"runs": [("ReLU: ", 16.5, True, HL_GREEN), ("[0, 0, 0, 2, 4]", 16.5, True, HL_GREEN), (" — e.g. ReLU(-5) = 0.", 16.0, False, CHARCOAL)]},
        {"runs": [("Linear: ", 16.5, True, HL_BLUE), ("[-4, -2, 0, 2, 4]", 16.5, True, HL_BLUE), (" — passes x unchanged.", 16.0, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=9)
    add_notes(sl, "Walk through Task A2 answers directly on this slide: range of Sigmoid (0,1), Tanh (-1,1) positive & negative, ReLU(-5)=0, and importance of nonlinearity.")

    # =========================================================================
    # SLIDE 6: PART A CODE — IMPLEMENT & TEST ACTIVATIONS
    # =========================================================================
    sl = next_slide("Part A Code: Implement & Test 5 Activations", "PART A • NUMPY CODE")
    add_python_panel(
        sl,
        "Python 3  •  Interactive NumPy Activation Tester (Tasks A1–A2)",
        [
            "import numpy as np",
            "",
            "def step(x):    return np.where(x >= 0, 1, 0)       # Binary threshold",
            "def sigmoid(x): return 1 / (1 + np.exp(-x))        # S-curve (0, 1)",
            "def tanh(x):    return np.tanh(x)                  # Zero-centered",
            "def relu(x):    return np.maximum(0, x)            # Linear for x > 0",
            "",
            "# Interactive scalar/list evaluation with safe default",
            'raw = input("Enter values (e.g. -4 -2 0 2 4): ").split()',
            "x = np.array([float(v) for v in raw]) if raw else np.array([-4,-2,0,2,4])",
            'print("Step   :", step(x))',
            'print("Sigmoid:", np.round(sigmoid(x), 4))',
            'print("Tanh   :", np.round(tanh(x), 4))',
            'print("ReLU   :", relu(x))',
        ],
        "NumPy Vectorization Notes:",
        [
            {"runs": [("np.exp(-x): ", 15.5, True, HL_RED), ("Computes element-wise exponential across all 5 elements without loops.", 15.5, False, CHARCOAL)]},
            {"runs": [("np.maximum(0, x): ", 15.5, True, HL_GREEN), ("Correct vectorized form of ", 15.5, False, CHARCOAL), ("max(0, x)", 15.5, True, HL_GREEN), (" for arrays!", 15.5, False, CHARCOAL)]},
            {"runs": [("Output Shapes: ", 15.5, True, HL_BLUE), ("Every output array preserves input shape ", 15.5, False, CHARCOAL), ("(5,)", 15.5, True, HL_BLUE), (".", 15.5, False, CHARCOAL)]},
        ],
        "Step:    [0 0 1 1 1]\nSigmoid: [0.018  0.1192 0.5    0.8808 0.982 ]\nTanh:    [-0.9993 -0.964   0.      0.964   0.9993]\nReLU:    [0 0 0 2 4]",
        code_size_pt=12.4,
    )
    add_notes(sl, "Warn students against using Python's built-in max(0, x) on NumPy arrays — np.maximum(0, x) is required for element-wise ReLU.")

    # =========================================================================
    # SLIDE 7: TASK A3 — VISUALIZE ALL 5 ACTIVATION FUNCTIONS
    # =========================================================================
    sl = next_slide("Task A3: Plot All Five Activation Functions", "PART A • MATPLOTLIB PLOTS")
    # Left plot card
    add_card(sl, 0.55, 1.38, 7.25, 5.40, fill=WHITE, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.72, 1.46, 6.91, 0.34, [("Generated Output: 2×3 Matplotlib Activation Grid", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    sl.shapes.add_picture(act_plot, Inches(0.68), Inches(1.88), width=Inches(6.98), height=Inches(4.12))
    add_text_box(sl, 0.72, 6.12, 6.91, 0.56, [
        ("Range Snapshot: Sigmoid stays above 0; Tanh crosses 0 cleanly; ReLU zeros x < 0", 14.5, True, HL_TEAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    # Right TODO code card
    add_card(sl, 8.00, 1.38, 4.78, 5.40, fill=RGBColor(15, 31, 56), border=TEAL, border_pt=1.45, radius=0.0)
    hdr_p = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.00), Inches(1.38), Inches(4.78), Inches(0.38))
    hdr_p.fill.solid(); hdr_p.fill.fore_color.rgb = RGBColor(22, 50, 92); no_border(hdr_p)
    add_text_box(sl, 8.16, 1.40, 4.46, 0.34, [("Task A3  •  Subplot Skeleton Code", 14.5, True, HL_DARK_TEAL, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    plot_code = (
        "x = np.linspace(-5, 5, 100)\n"
        "plt.figure(figsize=(12, 8))\n\n"
        "plt.subplot(2, 3, 1)\n"
        'plt.plot(x, step(x)); plt.title("Step")\n\n'
        "# TODO 1: subplot(2,3,2) -> sigmoid(x)\n"
        "# TODO 2: subplot(2,3,3) -> tanh(x)\n"
        "# TODO 3: subplot(2,3,4) -> relu(x)\n\n"
        "plt.subplot(2, 3, 5)\n"
        'plt.plot(x, linear(x)); plt.title("Linear")\n'
        "plt.tight_layout(); plt.show()"
    )
    add_text_box(sl, 8.16, 1.90, 4.46, 4.72, [(plot_code, 12.8, True, RGBColor(226, 232, 240), 0)], margin_in=0.0)
    add_notes(sl, "Show students how completing TODO 1-3 in Task A3 produces this crisp 2x3 activation chart for their practical submission record.")

    # =========================================================================
    # SLIDE 8: PART B — SMART IRRIGATION SYSTEM (GUIDED AND)
    # =========================================================================
    sl = next_slide("Part B: Smart Irrigation Water Pump Perceptron", "PART B • REAL-WORLD MODEL", mark_section="PartB")
    # Left: Problem statement + Truth table
    add_card(sl, 0.55, 1.38, 6.15, 5.40, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.75, 0.40, [("Water Pump ON/OFF Problem (AND Logic):", 19.0, True, NAVY, 0)], margin_in=0.0)
    add_text_box(sl, 0.75, 1.94, 5.75, 0.90, [{
        "space_after": 0,
        "runs": [
            ("Rule: ", 16.5, True, HL_RED),
            ("Switch pump ", 16.5, False, CHARCOAL),
            ("ON (1)", 16.5, True, HL_GREEN),
            (" ONLY when ", 16.5, False, CHARCOAL),
            ("Soil is dry (X1=1)", 16.5, True, HL_BLUE),
            (" AND ", 16.5, False, CHARCOAL),
            ("No rain detected (X2=1)", 16.5, True, HL_TEAL),
            (".", 16.5, False, CHARCOAL),
        ],
    }], margin_in=0.0)

    irr_rows = [
        ["Soil Dry (X1)", "No Rain (X2)", "Weighted Sum z", "Pump Output"],
        ["0 (Wet)", "0 (Raining)", "-1.5  (< 0)", [("0 — PUMP OFF", 14.5, True, HL_RED)]],
        ["0 (Wet)", "1 (Clear)", "-0.5  (< 0)", [("0 — PUMP OFF", 14.5, True, HL_RED)]],
        ["1 (Dry)", "0 (Raining)", "-0.5  (< 0)", [("0 — PUMP OFF", 14.5, True, HL_RED)]],
        ["1 (Dry)", "1 (Clear)", "+0.5  (>= 0)", [("1 — PUMP ON", 14.5, True, HL_GREEN)]],
    ]
    add_styled_table(sl, irr_rows, 0.75, 2.98, 5.75, 3.05, col_widths_in=[1.35, 1.40, 1.50, 1.50], font_size=14.0, center_cols={0, 1, 2, 3})
    add_text_box(sl, 0.75, 6.14, 5.75, 0.50, [
        ("Manual Parameters: weights = [1.0, 1.0], bias = -1.5", 15.0, True, NAVY, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    # Right: Decision boundary / step-by-step math card
    add_card(sl, 6.92, 1.38, 5.86, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 7.12, 1.48, 5.46, 0.40, [("How Manual Weights & Bias Separate AND:", 19.0, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 7.12, 2.02, 5.46, 3.30, [
        {"runs": [("Equation: ", 17.0, True, HL_BLUE), ("z = 1.0·X1 + 1.0·X2 - 1.5", 17.0, True, HL_TEAL), (".", 17.0, False, CHARCOAL)]},
        {"runs": [("Only (1, 1) Passes: ", 17.0, True, HL_GREEN), ("z = 1 + 1 - 1.5 = +0.5 >= 0 → ON!", 17.0, True, HL_GREEN)]},
        {"runs": [("Dry + Rain (1, 0): ", 17.0, True, HL_RED), ("z = 1 + 0 - 1.5 = -0.5 < 0 → OFF (saves water).", 17.0, False, CHARCOAL)]},
    ], size_pt=17.0, space_after=12)

    add_card(sl, 7.12, 5.42, 5.46, 1.15, fill=LIGHT_AMBER_BG, border=RGBColor(180, 83, 9), border_pt=1.25)
    add_text_box(sl, 7.28, 5.48, 5.14, 1.03, [{
        "space_after": 0,
        "runs": [
            ("Classroom Observation: ", 15.5, True, HL_RED),
            ("Shows binary thresholding with manual weights — simplified educational model, not a production IoT controller.", 15.0, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Explain why bias = -1.5 sits strictly between sum=1 (one sensor true) and sum=2 (both sensors true), implementing AND logic cleanly.")

    # =========================================================================
    # SLIDE 9: PART B CODE — SMART IRRIGATION PERCEPTRON
    # =========================================================================
    sl = next_slide("Part B Code: Smart Irrigation Water Pump Model", "PART B • PYTHON CODE")
    add_python_panel(
        sl,
        "Python 3  •  Interactive Irrigation Sensor Perceptron (AND)",
        [
            "import numpy as np",
            "weights, bias = np.array([1.0, 1.0]), -1.5   # AND threshold boundary",
            "",
            "def predict_pump(dry_soil, no_rain):",
            '    """Compute net sum z and switch pump ON when z >= 0."""',
            "    z = np.dot([dry_soil, no_rain], weights) + bias",
            "    return z, (1 if z >= 0 else 0)",
            "",
            "# Interactive sensor test prompt (0 or 1)",
            'dry  = int(input("Is soil dry? (1=Yes, 0=No): ") or 1)',
            'nor  = int(input("No rain forecast? (1=Yes, 0=No): ") or 1)',
            "z, out = predict_pump(dry, nor)",
            'state = "PUMP ON" if out == 1 else "PUMP OFF"',
            'print(f"Dry={dry}, NoRain={nor} | z={z:.1f} -> {state}")',
        ],
        "Code Breakdown (Part B):",
        [
            {"runs": [("np.dot(inputs, weights): ", 15.5, True, HL_BLUE), ("Fast dot product ", 15.5, False, CHARCOAL), ("x1*w1 + x2*w2", 15.5, True, HL_TEAL), (".", 15.5, False, CHARCOAL)]},
            {"runs": [("Return Both z & out: ", 15.5, True, NAVY), ("Prints intermediate sum z alongside PUMP ON/OFF.", 15.5, False, CHARCOAL)]},
            {"runs": [("Limitation Here: ", 15.5, True, HL_RED), ("Weights were guessed by hand — next, ", 15.5, False, CHARCOAL), ("Part C learns them automatically!", 15.5, True, HL_GREEN)]},
        ],
        "Dry=0 NoRain=0 z=-1.5 -> PUMP OFF\nDry=0 NoRain=1 z=-0.5 -> PUMP OFF\nDry=1 NoRain=0 z=-0.5 -> PUMP OFF\nDry=1 NoRain=1 z=0.5  -> PUMP ON",
        code_size_pt=12.6,
    )
    add_notes(sl, "Use this slide to transition directly from fixed weights to Part C: instead of manually picking bias=-1.5, let the algorithm discover weights from errors.")

    # =========================================================================
    # SLIDE 10: PART C — PERCEPTRON LEARNING ALGORITHM & NUMERICAL TRACE
    # =========================================================================
    sl = next_slide("Part C: Perceptron Learning Rule & Numerical Example", "PART C • LEARNING RULE", mark_section="PartC")
    # Left card: Update formulas + Symbol table
    add_card(sl, 0.55, 1.38, 6.15, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.75, 0.38, [("Automatic Weight & Bias Update Rules:", 19.0, True, NAVY, 0)], margin_in=0.0)
    add_card(sl, 0.75, 1.96, 5.75, 1.15, fill=NAVY, border=TEAL, border_pt=1.4)
    add_text_box(sl, 0.90, 2.02, 5.45, 1.03, [
        ("wᵢ(new) = wᵢ(old) + η (y − ŷ) xᵢ", 17.5, True, HL_DARK_AMBER, 4),
        ("b(new)  = b(old)  + η (y − ŷ)", 17.5, True, HL_DARK_TEAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    sym_rows = [
        ["Symbol", "Meaning in Learning Rule"],
        [[("η", 14.5, True, HL_RED)], "Learning rate (step size, e.g. 0.1 or 0.5)"],
        [[("y  vs  ŷ", 14.5, True, HL_BLUE)], "Actual target output vs Predicted output"],
        [[("xᵢ,  wᵢ,  b", 14.5, True, HL_TEAL)], "Input feature i, its weight, and bias"],
    ]
    add_styled_table(sl, sym_rows, 0.75, 3.28, 5.75, 2.35, col_widths_in=[1.55, 4.20], font_size=14.0, center_cols={0})
    add_text_box(sl, 0.75, 5.80, 5.75, 0.80, [
        ("Error = 0  →  Zero change! Updates happen ONLY on mistakes.", 15.5, True, HL_GREEN, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    # Right card: Section 11 Numerical Illustration
    add_card(sl, 6.92, 1.38, 5.86, 5.40, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.35)
    add_text_box(sl, 7.12, 1.48, 5.46, 0.38, [("Worked Numerical Illustration (Sec 11):", 19.0, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 7.12, 2.00, 5.46, 4.65, [
        {"runs": [("Given: ", 17.0, True, NAVY), ("input = [1, 1], w = [0.2, 0.3], b = 0.1, η = 0.1, y = 0.", 17.0, False, CHARCOAL)]},
        {"runs": [("1. Weighted Sum: ", 17.0, True, HL_BLUE), ("z = (1×0.2) + (1×0.3) + 0.1 = ", 17.0, False, CHARCOAL), ("0.6", 17.0, True, HL_BLUE), (".", 17.0, False, CHARCOAL)]},
        {"runs": [("2. Step Prediction: ", 17.0, True, HL_TEAL), ("z >= 0 → ŷ = 1, so error = 0 − 1 = ", 17.0, False, CHARCOAL), ("−1", 17.0, True, HL_RED), (".", 17.0, False, CHARCOAL)]},
        {"runs": [("3. New Weights: ", 17.0, True, HL_GREEN), ("[0.2 − 0.1, 0.3 − 0.1] = ", 17.0, False, CHARCOAL), ("[0.1, 0.2]", 17.0, True, HL_GREEN), (".", 17.0, False, CHARCOAL)]},
        {"runs": [("4. New Bias: ", 17.0, True, HL_RED), ("0.1 + 0.1×(−1) = ", 17.0, False, CHARCOAL), ("0.0", 17.0, True, HL_RED), (".", 17.0, False, CHARCOAL)]},
    ], size_pt=17.0, space_after=10)
    add_notes(sl, "Walk students through the exact Section 11 numerical example by hand before writing the training loop in Section 12.")

    # =========================================================================
    # SLIDE 11: PART C CODE — TRAIN PERCEPTRON FOR AND LOGIC
    # =========================================================================
    sl = next_slide("Part C Code: Automatic Perceptron Training (AND)", "PART C • TRAINING CODE")
    add_python_panel(
        sl,
        "Python 3  •  Interactive Perceptron Trainer (AND / OR Gate)",
        [
            "import numpy as np",
            "X = np.array([[0,0], [0,1], [1,0], [1,1]])",
            'gate = input("Choose gate (AND / OR): ").strip().upper() or "AND"',
            'y = np.array([0,0,0,1] if gate == "AND" else [0,1,1,1])',
            'lr = float(input("Learning rate eta (e.g. 0.1): ") or 0.1)',
            "w, b = np.zeros(2), 0.0",
            "",
            "for epoch in range(1, 21):",
            "    errs = 0",
            "    for xi, yi in zip(X, y):",
            "        pred = 1 if (np.dot(xi, w) + b) >= 0 else 0",
            "        if (err := yi - pred) != 0:",
            "            w += lr * err * xi; b += lr * err; errs += 1",
            "    if errs == 0: break                    # Stop when 100% fit!",
            'print(f"{gate} converged in {epoch} epochs | w={w} | b={b:.1f}")',
        ],
        "AND Convergence Trace:",
        [
            {"runs": [("Epoch 1: ", 15.5, True, NAVY), ("w=[0.1, 0.1], b=0.0, errors=2", 15.5, False, CHARCOAL)]},
            {"runs": [("Epoch 2–3: ", 15.5, True, HL_BLUE), ("Refines bias down to ", 15.5, False, CHARCOAL), ("b=-0.2", 15.5, True, HL_RED), (" (3 errors each).", 15.5, False, CHARCOAL)]},
            {"runs": [("Epoch 4 Converged: ", 15.5, True, HL_GREEN), ("total_errors = 0! Final ", 15.5, False, CHARCOAL), ("w=[0.2, 0.1], b=-0.2", 15.5, True, HL_GREEN), (".", 15.5, False, CHARCOAL)]},
        ],
        "Epoch 4 -> Weights: [0.2 0.1], Bias: -0.2, Errors: 0\nFinal Evaluation Predictions: [0, 0, 0, 1] (100% Match)",
        code_size_pt=12.4,
    )
    add_notes(sl, "Point out that starting from zeros, the perceptron finds a completely valid AND boundary in just 4 epochs!")

    # =========================================================================
    # SLIDE 12: OR CONVERGENCE & WHY SINGLE PERCEPTRON FAILS XOR
    # =========================================================================
    sl = next_slide("Sec 13 & XOR Limit: OR Convergence vs Non-Linearity", "CONVERGENCE & XOR LIMIT")
    # Left plot card
    add_card(sl, 0.55, 1.38, 7.05, 5.40, fill=WHITE, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.72, 1.48, 6.71, 0.36, [("Linear Separability: AND & OR (Yes) vs XOR (Impossible!)", 17.0, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    sl.shapes.add_picture(sep_plot, Inches(0.68), Inches(2.05), width=Inches(6.78), height=Inches(2.65))
    add_card(sl, 0.78, 4.92, 6.58, 1.65, fill=LIGHT_RED_BG, border=HL_RED, border_pt=1.25)
    add_text_box(sl, 0.94, 4.98, 6.26, 1.53, [{
        "space_after": 0,
        "runs": [
            ("Why Single-Layer Perceptron Fails XOR (Q27 & Q37): ", 15.5, True, HL_RED),
            ("A single perceptron computes one straight boundary line ", 15.5, False, CHARCOAL),
            ("w1·x1 + w2·x2 + b = 0", 15.5, True, HL_BLUE),
            (". Because XOR puts (0,0), (1,1) vs (0,1), (1,0) on opposite diagonals, Python stalls at ", 15.5, False, CHARCOAL),
            ("4 errors every epoch ([1, 1, 0, 0])", 15.5, True, HL_RED),
            ("!", 15.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    # Right card: Verified OR & LR comparison table
    add_card(sl, 7.80, 1.38, 4.98, 5.40, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 7.98, 1.48, 4.62, 0.38, [("Verified AND / OR / XOR Runs:", 18.5, True, NAVY, 0)], margin_in=0.0)
    run_rows = [
        ["Gate (lr)", "Epochs", "Learned w, b", "Acc"],
        ["AND (0.1)", "4", "[0.2, 0.1], -0.2", [("100%", 14.0, True, HL_GREEN)]],
        ["OR (0.1)", "4", "[0.1, 0.1], -0.1", [("100%", 14.0, True, HL_GREEN)]],
        ["OR (0.5)", "4", "[0.5, 0.5], -0.5", [("100%", 14.0, True, HL_GREEN)]],
        ["XOR (0.1)", "∞", "Oscillates", [("50%", 14.0, True, HL_RED)]],
    ]
    add_styled_table(sl, run_rows, 7.96, 1.98, 4.66, 2.70, col_widths_in=[1.15, 0.85, 1.80, 0.86], font_size=13.5, center_cols={1, 3})
    add_bullet_list(sl, 7.98, 4.86, 4.62, 1.80, [
        {"runs": [("LR Observation: ", 15.5, True, HL_BLUE), ("lr=0.5 scales parameters 5× vs lr=0.1 along the same OR boundary!", 15.5, False, CHARCOAL)]},
        {"runs": [("Solution for XOR: ", 15.5, True, HL_GREEN), ("Add 1 hidden layer (", 15.5, False, CHARCOAL), ("MLP", 15.5, True, HL_GREEN), (")!", 15.5, False, CHARCOAL)]},
    ], size_pt=15.5, space_after=8)
    add_notes(sl, "Highlight that comparing lr=0.1 and lr=0.5 in Task Q24 proves both converge in 4 epochs with proportional weights ([0.1, 0.1] vs [0.5, 0.5]).")

    # =========================================================================
    # SLIDE 13: PART D — FOUR INDEPENDENT ASSIGNMENT TASKS
    # =========================================================================
    sl = next_slide("Part D: Four Independent Lab Assignments (Q7–Q27)", "PART D • ASSIGNMENTS", mark_section="PartD")
    quads = [
        ("Assignment 1: Activations (Q7–13)", LIGHT_BLUE_BG, ACCENT_BLUE, [
            "Code Sigmoid, Tanh & ReLU from scratch in NumPy & test [-4,-2,0,2,4].",
            "Note outputs: Sigmoid in (0,1); Tanh in (-1,1); ReLU(-5) = 0; why nonlinearity breaks linear limits.",
        ]),
        ("Assignment 2: Smart Streetlight (Q14–18)", LIGHT_GREEN_BG, GREEN_NODE, [
            "Light turns ON (1) only when Darkness=1 AND Movement=1 (AND truth table).",
            "Use weights=[1,1], bias=-1.5; verify Darkness=1, Movement=0 gives OFF (-0.5 < 0).",
        ]),
        ("Assignment 3: Rain Alert System (Q19–22)", LIGHT_TEAL_BG, TEAL, [
            "Trigger Alert (1) if Rain=1 OR Weather Warning=1 (OR gate: (0,0)→0; others →1).",
            "Use weights=[1,1], bias=-0.5 and verify all 4 combinations.",
        ]),
        ("Assignment 4: Weights & XOR (Q23–27)", LIGHT_AMBER_BG, RGBColor(180, 83, 9), [
            "Train OR with lr=0.1 vs 0.5; test random initial weights & inspect effect of extra epochs.",
            "Run single-layer perceptron on XOR ([0,1,1,0]) and explain failure mathematically.",
        ]),
    ]
    qpos = [(0.55, 1.38, 6.00, 2.58), (6.78, 1.38, 6.00, 2.58), (0.55, 4.18, 6.00, 2.60), (6.78, 4.18, 6.00, 2.60)]
    for (qt, qbg, qbdr, qbullets), (qx, qy, qw, qh) in zip(quads, qpos):
        add_card(sl, qx, qy, qw, qh, fill=qbg, border=qbdr, border_pt=1.35)
        add_text_box(sl, qx + 0.18, qy + 0.10, qw - 0.36, 0.38, [(qt, 18.0, True, qbdr, 0)], margin_in=0.0)
        add_bullet_list(sl, qx + 0.18, qy + 0.54, qw - 0.36, qh - 0.64, qbullets, size_pt=15.0, space_after=6)
    add_notes(sl, "Summarize every question Q7 through Q27 across Assignments 1 to 4 so students leave zero tasks unanswered in their practical report.")

    # =========================================================================
    # SLIDE 14: CONCEPTUAL NOTES, VIVA QUESTIONS & SUBMISSION
    # =========================================================================
    sl = next_slide("Conceptual Notes, Viva Q&A & Submission", "NOTES • VIVA • SUBMIT")
    # Left Top: Conceptual table (Section 18)
    con_rows = [
        ["Model Type", "How Weights & Bias Are Managed"],
        ["Basic Perceptron (Irrigation)", "Assigned manually; no training loop"],
        ["Trained Single-Layer", [("Auto-updated via error (NOT backprop!)", 13.5, True, HL_RED)]],
        ["Multilayer NN (MLP)", [("Hidden layers + Backpropagation & gradient opt", 13.5, True, HL_GREEN)]],
    ]
    add_styled_table(sl, con_rows, 0.55, 1.38, 6.10, 2.25, col_widths_in=[2.35, 3.75], font_size=13.5)

    # Left Bottom: Submission Requirements (Section 20)
    add_card(sl, 0.55, 3.82, 6.10, 2.96, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.35)
    add_text_box(sl, 0.72, 3.90, 5.76, 0.36, [("8 Submission Deliverables (Sec 20):", 17.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.72, 4.30, 5.76, 2.38, [
        {"runs": [("1. Notebook URL + Code: ", 14.5, True, HL_BLUE), ("Kaggle link + completed activation functions.", 14.5, False, CHARCOAL)]},
        {"runs": [("2. Plots & Part B: ", 14.5, True, HL_TEAL), ("5-activation 2×3 figure + Smart Irrigation outputs.", 14.5, False, CHARCOAL)]},
        {"runs": [("3. Training & Tasks: ", 14.5, True, HL_GREEN), ("AND/OR logs + Streetlight, Rain Alert solutions.", 14.5, False, CHARCOAL)]},
        {"runs": [("4. Analysis & Viva: ", 14.5, True, HL_RED), ("XOR failure log + answers to all viva questions.", 14.5, False, CHARCOAL)]},
    ], size_pt=14.5, space_after=5)

    # Right: Viva Q28-Q37 crisp summary
    add_card(sl, 6.85, 1.38, 5.93, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.04, 1.48, 5.55, 0.38, [("Key Viva Questions & Answers (Q28–37):", 18.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 7.04, 1.94, 5.55, 4.72, [
        {"runs": [("Neuron & z vs f(z) (Q28–31): ", 15.5, True, HL_BLUE), ("Weighted sum z aggregates evidence; activation f(z) adds nonlinearity/decision.", 15.5, False, CHARCOAL)]},
        {"runs": [("Sigmoid vs ReLU (Q32–33): ", 15.5, True, HL_TEAL), ("Sigmoid maps to (0,1); ReLU outputs max(0,x) — avoids vanishing gradients.", 15.5, False, CHARCOAL)]},
        {"runs": [("LR & Weight Update (Q34–35): ", 15.5, True, NAVY), ("η scales step size in Δw = η(y−ŷ)x when misclassified.", 15.5, False, CHARCOAL)]},
        {"runs": [("Linear Separability & XOR (Q36–37): ", 15.5, True, HL_RED), ("One line can split AND/OR, never XOR!", 15.5, True, HL_RED)]},
    ], size_pt=15.5, space_after=10)
    add_notes(sl, "Clarify the Section 18 distinction carefully: our Practical 2 rule updates a single-layer binary classifier without calculus/backpropagation.")

    # =========================================================================
    # SLIDE 15: THANK YOU
    # =========================================================================
    sl = next_slide("Thank You", "PRACTICAL 2 COMPLETE")
    add_card(sl, 1.40, 1.78, 10.53, 2.95, fill=NAVY, border=TEAL, border_pt=1.8)
    add_text_box(sl, 1.70, 2.00, 9.93, 2.50, [
        ("PRACTICAL 2 COMPLETE  •  SEML4212", 16.0, True, HL_DARK_TEAL, 8),
        ("Thank You!", 44.0, True, WHITE, 10),
        ("Submit Kaggle URL, 5-Activation Plots, AND/OR Logs & XOR Analysis", 18.0, True, HL_DARK_AMBER, 8),
        ("Presented by: Mr. Rajkumar Sharma", 16.5, True, RGBColor(203, 213, 225), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    c_toc = add_card(sl, 3.05, 5.45, 3.40, 0.62, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
    add_text_box(sl, 3.05, 5.45, 3.40, 0.62, [("↺  Lab Roadmap (Slide 2)", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    c_cov = add_card(sl, 6.88, 5.45, 3.40, 0.62, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.3)
    add_text_box(sl, 6.88, 5.45, 3.40, 0.62, [("↑  Back to Cover (Slide 1)", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    c_toc.click_action.target_slide = prs.slides[1]
    c_cov.click_action.target_slide = prs.slides[0]
    add_notes(sl, "Thank you slide concluding NNDL Practical 2 on Perceptron and Activation Functions.")

    for card, key in toc_cards:
        if key in section_starts:
            card.click_action.target_slide = section_starts[key][1]

    prs.save(out_pptx)
    print(f"Saved NNDL Practical 2 PPTX ({len(prs.slides)} slides) -> {out_pptx}")


if __name__ == "__main__":
    build_presentation()
