#!/usr/bin/env python3
"""
Builds the clean, natural, classroom-readable SEML4212 Module 3 lecture deck (40 slides)
AND matching self-contained A4 Study Notes PDF booklet for:
  SEML4212 – Neural Networks & Deep Learning (Module 3: Basics of Deep Learning)

Follows every design directive:
  - Slide 1 matches Module 2 Slide 1's clean introductory layout (without artificial labels)
  - Natural, topic-specific flow (no rigid "Clear Definition / Basic Theory / Daily-Life Example" template)
  - Every diagram is accompanied by simple, short bullet points for easy classroom comprehension
  - Large, back-bench-readable Cambria typography across all slides (17.8–19.0 pt body, 28.5 pt titles)
  - Cardless & transparent visual standard per GEMINI.md Rules 1–7
"""
from __future__ import annotations

import html as _html
import os
import subprocess
import sys

import pymupdf as fitz
from PIL import Image
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_sece4221_prac1 import (
    ACCENT_BLUE,
    CHARCOAL,
    GREEN_NODE,
    HL_RED,
    MUTED,
    NAVY,
    TEAL,
    add_bullet_list,
    add_notes,
    add_text_box,
    prepare_faint_watermark,
)
from cardless_transparent_engine import AMBER, SLATE_LINE, CardlessDeck, _line
from ds_engine_notes import _find_chrome, _uri
from ds_engine_pptx import make_runs
from nndl_m3_svg_diagrams import generate_all

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DIR = os.path.join(ROOT, "output", "SEML4212_Neural_Networks_and_Deep_Learning", "Lecture")
OUT_PPTX = os.path.join(OUT_DIR, "Slides", "MOD-03 - Deep Learning Basics - Slides.pptx")
OUT_NOTES = os.path.join(OUT_DIR, "PDFs", "MOD-03 - Deep Learning Basics Notes.pdf")
TEMP_DIR = os.path.join(ROOT, "temp")

NNDL_COURSE = "SEML4212 – Neural Networks & Deep Learning"


def add_module3_cover(d: CardlessDeck, hero_img_path: str, total_slides: int):
    """Build Slide 1 following Module 2 Slide 1's clean introductory layout (cardless transparent canvas)."""
    s0 = d._new_slide()

    # Left vertical Navy + Teal ribbons matching Module 2 cover
    _line(s0, 0.00, 0.00, 0.42, 7.50, NAVY)
    _line(s0, 0.42, 0.00, 0.14, 7.50, TEAL)

    # Subtle centered PPSU watermark
    if os.path.exists(d.watermark):
        s0.shapes.add_picture(d.watermark, Inches(4.36), Inches(1.65), width=Inches(4.60), height=Inches(4.22))

    # Top-right School of Engineering logo (aspect 607:197)
    if os.path.exists(d.soelogo):
        s0.shapes.add_picture(
            d.soelogo, Inches(8.85), Inches(0.35),
            width=Inches(3.95), height=Inches(3.95 * 197.0 / 607.0),
        )

    # Course eyebrow
    add_text_box(
        s0, 0.95, 1.30, 7.60, 0.40,
        [("SEML4212  •  NEURAL NETWORKS & DEEP LEARNING", 14.5, True, ACCENT_BLUE, 0)],
        margin_in=0.0,
    )

    # Two-tone Navy + Teal Title matching Module 2 ("Module 3: Basics of Deep Learning")
    add_text_box(
        s0, 0.95, 1.84, 11.80, 0.65,
        [{
            "space_after": 0,
            "runs": [
                ("Module 3: ", 36.0, True, NAVY),
                ("Basics of Deep Learning", 36.0, True, TEAL),
            ],
        }],
        margin_in=0.0,
    )

    # Single-line subtitle
    add_text_box(
        s0, 0.95, 2.58, 11.80, 0.45,
        [(
            "Deep Neural Network Architecture, Vanishing & Exploding Gradients, and Optimization Algorithms",
            18.0, True, TEAL, 0,
        )],
        margin_in=0.0,
    )

    # Clean horizontal divider rule
    _line(s0, 0.95, 3.16, 7.10, 0.03, TEAL)

    # Left metadata strip (clean cardless canvas, vertical accent bar matching Module 2 rows)
    _line(s0, 0.95, 3.44, 0.07, 2.75, NAVY)
    meta_rows = [
        ("Course", "SEML4212 (NNDL)  •  4 Credits (200 Marks)"),
        ("Department", "CSE (Machine Learning & AI)"),
        ("Module Metrics", "05 Hours  •  10% Weightage  •  CO2, CO3"),
        ("Core Topics", "DL Basics, DNN Architecture, Gradients & Optimizers"),
        ("Presented by", "Mr. Rajkumar Sharma"),
    ]
    y_m = 3.44
    for label, val in meta_rows:
        add_text_box(
            s0, 1.18, y_m, 6.95, 0.46,
            [{
                "space_after": 0,
                "runs": [
                    (f"{label}:  ", 15.5, True, NAVY),
                    (val, 15.5, False, CHARCOAL),
                ],
            }],
            valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
        )
        y_m += 0.56

    # Right transparent 3D cover illustration (cleanly floating, zero glow clutter)
    if os.path.exists(hero_img_path):
        with Image.open(hero_img_path) as im:
            iw, ih = im.size
        pw = 4.45
        ph = pw * (ih / iw)
        py = 3.30 + max(0.0, (3.25 - ph) / 2.0)
        s0.shapes.add_picture(hero_img_path, Inches(8.35), Inches(py), width=Inches(pw), height=Inches(ph))

    # Bottom institutional bar + Slide 1 numbering matching Module 2
    _line(s0, 0.95, 6.66, 11.83, 0.015, SLATE_LINE)
    add_text_box(
        s0, 0.95, 6.76, 8.20, 0.42,
        [("School of Engineering  |  P P Savani University  |  RKS", 13.5, True, MUTED, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )
    add_text_box(
        s0, 10.75, 6.76, 2.03, 0.42,
        [(f"Slide 1 of {total_slides}", 13.5, True, NAVY, 0)],
        align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )

    add_notes(
        s0,
        "Welcome to Module 3: Basics of Deep Learning (SEML4212). This unit covers deep neural network architectures, "
        "why vanishing and exploding gradients happen and how we fix them, and how SGD, Momentum, RMSProp, and Adam train deep models.",
    )


def add_diagram_bullets_slide(
    d: CardlessDeck,
    title: str,
    badge: str,
    img_path: str,
    bullets: list,
    notes: str = "",
    mark: str | None = None,
    bullet_pt: float = 17.8,
):
    """Display a clear, large 3D SVG diagram centered above 3 short, easy-to-read explanatory bullets."""
    sl = d._new_slide(title, badge, mark=mark)
    with Image.open(img_path) as im:
        iw, ih = im.size
    max_w, max_h = 10.65, 3.82
    sc = min(max_w / iw, max_h / ih)
    pw, ph = iw * sc, ih * sc
    px = (13.333 - pw) / 2.0
    py = 1.24 + (max_h - ph) / 2.0
    sl.shapes.add_picture(img_path, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))

    _line(sl, 0.55, 5.12, 12.23, 0.015, SLATE_LINE)
    bl = [{"runs": make_runs(b, bullet_pt)} if isinstance(b, list) else b for b in bullets]
    add_bullet_list(sl, 0.60, 5.20, 12.13, 1.66, bl, size_pt=bullet_pt, space_after=6)
    add_notes(sl, notes or f"Walk through the visual steps shown in {title} using the three summary points below.")


def build_slides(svgs: dict[str, str]):
    total_slides = 40
    d = CardlessDeck(NNDL_COURSE, "SEML4212", "Module 3", OUT_PPTX, total_slides)

    # 1. Cover Slide (Matches Module 2 Slide 1 Introductory Format)
    add_module3_cover(d, svgs["cover_nndl_m3_hero"], total_slides)

    # 2. Clickable Module 3 Roadmap (Part A–F)
    d.add_roadmap(
        "Module 3 Roadmap & Topic Navigation",
        "MODULE 3 OVERVIEW",
        [
            ("Part A: Deep Learning Basics (S4–S6)", "What deep learning means, raw-data features & post-2010 growth.", "PartA"),
            ("Part B: DNN Architecture (S7–S12)", "Hidden layers, feature hierarchy, forward pass & parameter counting.", "PartB"),
            ("Part C: Gradient Instability (S13–S18)", "Vanishing & exploding gradients, chain rule & sigmoid saturation.", "PartC"),
            ("Part D: Gradient Solutions (S19–S24)", "ReLU, Xavier/He start, BatchNorm, clipping & skip connections.", "PartD"),
            ("Part E: SGD, Momentum & RMSProp (S25–S31)", "Loss valleys, SGD variants, velocity momentum & RMSProp scaling.", "PartE"),
            ("Part F: Adam, Lab & Exam Prep (S32–S40)", "Adam updates, bias correction, Keras study, numericals & Q&A.", "PartF"),
        ],
        notes="Click any section on Slide 2 to jump directly to that topic during class.",
    )

    # 3. Syllabus Topics & Notation Guide
    d.add_split(
        "Unit 3 Syllabus Overview & Key Symbols",
        "SYLLABUS & SYMBOLS",
        "Core Unit 3 Topics (CO2, CO3 • 05 Hours)",
        [
            ["Deep Learning Basics: ", ("multi-layer representation learning", "blue"), " vs. classic ML."],
            ["DNN Architecture: ", ("depth, width, forward equations", "teal"), " & trainable parameters."],
            ["Gradient Instability: ", ("vanishing and exploding slopes", "red"), " with stabilization fixes."],
            ["Optimization Methods: ", ("SGD, Momentum, RMSProp & Adam", "green"), " with LR schedules."],
        ],
        "Symbols Used Across Equations",
        [
            [("[l]", "blue"), " marks the layer index (", ("l = 1..L", "navy"), "); ", ("n[l]", "teal"), " = neurons in layer l."],
            [("W[l], b[l]", "navy"), " = learnable weights and biases; ", ("a[l]", "green"), " = layer output."],
            [("η", "red"), " (eta) = learning rate step size; ", ("g", "blue"), " = loss gradient slope."],
            [("β, β₁, β₂", "teal"), " = smoothing rates; ", ("ε = 10⁻⁸", "amber"), " prevents zero division."],
        ],
        l_accent=NAVY, r_accent=TEAL, framed=False,
        notes="Review every symbol once up front so later backpropagation and optimizer equations stay effortless to read.",
    )

    # =========================================================================
    # PART A: DEEP LEARNING BASICS (Slides 4–6)
    # =========================================================================
    # 4. Slide 4: Clear opening explanation + natural everyday example
    d.add_split(
        "What Is Deep Learning?",
        "PART A • DEEP LEARNING BASICS",
        "Core Idea & Multi-Layer Design",
        [
            ["A subset of ", ("Machine Learning", "blue"), " built with ", ("two or more hidden layers", "green"), "."],
            ["Learns patterns directly from ", ("raw inputs", "teal"), " such as pixels, speech, or text."],
            ["Each layer refines simple signals into clearer, ", ("meaningful concepts", "navy"), "."],
            ["Weight tuning adjusts ", ("millions of connections", "red"), " automatically from data."],
        ],
        "How It Works in Practice",
        [
            ["First layers detect ", ("simple edges or sound frequencies", "blue"), " without manual rules."],
            ["Middle layers group parts into ", ("shapes, words, or facial features", "teal"), "."],
            ["Phone ", ("Face Unlock", "amber"), " learns eyes, nose, and jawline directly from photos."],
            ["Bank fraud filters read ", ("raw transaction patterns", "green"), " across thousands of signals."],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL, framed=False, mark="PartA",
        notes="Introduce Deep Learning in plain words: multiple hidden layers learn representations directly from raw data without hand-crafted rules.",
    )

    # 5. Traditional Machine Learning vs Deep Learning (Comparison with diagram + short bullets)
    add_diagram_bullets_slide(
        d,
        "Traditional Machine Learning vs. Deep Learning",
        "PART A • DEEP LEARNING BASICS",
        svgs["nndl_m3_ml_vs_dl"],
        [
            [("Traditional ML", "red"), " relies on engineers to extract manual features before training."],
            [("Deep Learning", "green"), " learns features and classification rules together end-to-end."],
            ["Deep models excel on ", ("large unstructured data", "teal"), " like images, audio, and language."],
        ],
        notes="Compare the two pipelines: manual feature extraction in classic ML vs automatic feature discovery inside deep layers.",
    )

    # 6. Why Deep Learning Grew Rapidly After 2010
    d.add_quad_slide(
        "Why Deep Learning Expanded Rapidly After 2010",
        "PART A • DEEP LEARNING BASICS",
        [
            ("1. Massive Labeled Datasets", [
                ["Internet cameras and sensors created millions of ", ("labeled examples", "blue"), "."],
                ["Benchmarks like ", ("ImageNet (1.4M images)", "teal"), " prevented overfitting."],
            ]),
            ("2. Fast GPU Computing", [
                ["Graphics cards run ", ("thousands of matrix products", "green"), " in parallel."],
                ["Training dropped from ", ("months to hours", "amber"), " on modern GPUs."],
            ]),
            ("3. Better Math & Initialization", [
                [("ReLU activations", "green"), " replaced saturating Sigmoid inside hidden layers."],
                [("He init and BatchNorm", "blue"), " kept deep gradients healthy across layers."],
            ]),
            ("4. Open-Source Frameworks", [
                [("PyTorch and TensorFlow", "violet"), " automate backpropagation accurately."],
                ["Pre-trained models and ", ("cloud GPUs", "navy"), " lowered research barriers."],
            ]),
        ],
        notes="Neural networks existed in the 1980s; explain the four breakthroughs after 2010 that unlocked deep training.",
    )

    # =========================================================================
    # PART B: DEEP NEURAL NETWORK ARCHITECTURE (Slides 7–12)
    # =========================================================================
    # 7. Understanding Deep Neural Network Architecture
    d.add_split(
        "Understanding Deep Neural Network Architecture",
        "PART B • DNN ARCHITECTURE",
        "Layers, Depth, and Width",
        [
            ["A ", ("Deep Neural Network (DNN)", "blue"), " stacks multiple hidden layers sequentially."],
            ["Input layer receives ", ("raw values", "navy"), "; output layer gives class probabilities."],
            [("Depth", "red"), " counts total hidden layers; ", ("width", "teal"), " counts neurons inside one layer."],
            ["Adding depth lets a model capture complex functions with ", ("fewer total neurons", "green"), "."],
        ],
        "Sorting Handwritten Digits (0 to 9)",
        [
            ["Input layer reads ", ("784 grayscale pixels", "blue"), " from a 28 × 28 digit image."],
            ["Early hidden layers detect ", ("short ink strokes and curves", "teal"), "."],
            ["Deeper layers recognize ", ("closed loops and corners", "amber"), " (such as '8' or '4')."],
            ["Final layer scores each digit from ", ("0 to 9 using Softmax", "green"), "."],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL, framed=False, mark="PartB",
        notes="Connect architecture vocabulary (depth, width, input/hidden/output) immediately to recognizing handwritten digits on envelopes or checks.",
    )

    # 8. Shallow vs Deep Network Topologies
    add_diagram_bullets_slide(
        d,
        "Shallow vs. Deep Network Topologies",
        "PART B • DNN ARCHITECTURE",
        svgs["nndl_m3_shallow_vs_deep_net"],
        [
            [("Shallow networks", "red"), " have only one hidden layer and often need huge layer width."],
            [("Deep networks", "green"), " stack compact hidden layers sequentially for rich feature reuse."],
            ["Layer-by-layer reuse helps deep models generalize better on ", ("complex tasks", "teal"), "."],
        ],
        notes="Point out structurally why stacking compact layers beats cramming thousands of neurons into a single wide hidden layer.",
    )

    # 9. How Deep Layers Learn Hierarchical Features
    add_diagram_bullets_slide(
        d,
        "Hierarchical Feature Learning Across Layers",
        "PART B • DNN ARCHITECTURE",
        svgs["nndl_m3_shallow_vs_deep"],
        [
            ["Early layers learn ", ("universal primitives", "blue"), " such as horizontal and curved edges."],
            ["Middle layers combine primitives into ", ("textures and object parts", "teal"), " like eyes or wheels."],
            ["Top layers assemble parts into ", ("full object classes", "green"), " before final decision."],
        ],
        notes="Walk left to right: simple edges build textures, textures build parts, and parts build whole recognized objects.",
    )

    # 10. Step-by-Step Forward Pass Across Layers
    add_diagram_bullets_slide(
        d,
        "Forward Propagation Across Hidden Layers",
        "PART B • DNN ARCHITECTURE",
        svgs["nndl_m3_layer_by_layer"],
        [
            ["Each layer applies a ", ("linear weighted sum", "blue"), ": z[l] = W[l] · a[l−1] + b[l]."],
            ["An ", ("activation function g(·)", "teal"), " adds non-linearity: a[l] = g(z[l])."],
            ["Matrix dimensions must align: ", ("W[l] shape = (n[l], n[l−1])", "red"), " cleanly passes tensors."],
        ],
        notes="Check matrix dimensions carefully on the board so students verify how shape (n[l], n[l-1]) multiplies a[l-1].",
    )

    # 11. Parameters vs Hyperparameters (A vs B comparison -> framed=True)
    d.add_split(
        "Learnable Parameters vs. Hyperparameters",
        "PART B • DNN ARCHITECTURE",
        "Trainable Parameters (Learned from Data)",
        [
            [("Weights W[l]", "blue"), ": connection strengths learned by gradient descent."],
            [("Biases b[l]", "teal"), ": threshold offsets shifted automatically per neuron."],
            [("BatchNorm γ, β", "green"), ": scale and shift scalars updated every step."],
            ["Formula per dense layer: ", ("(n_in × n_out) + n_out", "red"), "."],
        ],
        "Hyperparameters (Chosen Before Training)",
        [
            ["Network shape: ", ("number of hidden layers", "navy"), " and neurons per layer."],
            ["Activation function choices such as ", ("ReLU, GELU, or Softmax", "teal"), "."],
            ["Training settings: ", ("learning rate η", "red"), ", batch size, epochs, and optimizer."],
            ["Tuned using a ", ("validation set", "amber"), " rather than gradient updates."],
        ],
        l_accent=ACCENT_BLUE, r_accent=AMBER, framed=True, size_pt=18.0,
        notes="Bordered comparison slide: clarify which quantities gradient descent learns automatically versus which ones engineers choose beforehand.",
    )

    # 12. Counting Parameters in a 4-Layer MNIST Network
    add_diagram_bullets_slide(
        d,
        "Worked Parameter Count: 784 → 256 → 128 → 64 → 10",
        "PART B • DNN ARCHITECTURE",
        svgs["nndl_m3_param_count"],
        [
            ["Layer 1: (784×256)+256 = ", ("200,960", "blue"), "; Layer 2: (256×128)+128 = ", ("32,896", "teal"), "."],
            ["Layer 3: (128×64)+64 = ", ("8,256", "green"), "; Output: (64×10)+10 = ", ("650", "amber"), "."],
            ["Total trainable weights + biases = ", ("242,762 parameters", "red"), " across all four layers."],
        ],
        notes="Show that Layer 1 holds over 82% of all network weights because the input dimension (784) is widest.",
    )

    # =========================================================================
    # PART C: VANISHING & EXPLODING GRADIENTS (Slides 13–18)
    # =========================================================================
    # 13. Why Deep Networks Face Gradient Instability
    d.add_split(
        "Vanishing & Exploding Gradients During Training",
        "PART C • GRADIENT INSTABILITY",
        "How Backpropagation Carries Error Backward",
        [
            ["Error signals start at the ", ("output layer", "navy"), " and move backward to Layer 1."],
            ["Each hidden layer multiplies the signal by its ", ("weights and activation slope", "blue"), "."],
            ["Passing through many layers compounds small or large multipliers exponentially."],
            ["Early layers govern basic features; broken slopes stop the whole network learning."],
        ],
        "Two Opposite Failure Modes",
        [
            [("Vanishing Gradients", "red"), ": multipliers < 1 shrink slopes near zero; Layer 1 weights freeze."],
            [("Exploding Gradients", "amber"), ": multipliers > 1 grow wildly until weights become ", ("NaN", "red"), "."],
            ["Like whispering down a line of 20 students: either the message fades away or turns into chaos."],
            ["Both problems blocked reliable training of deep networks before modern fixes."],
        ],
        l_accent=ACCENT_BLUE, r_accent=HL_RED, framed=False, mark="PartC",
        notes="Explain why training shallow 2-layer nets worked in the 1990s while 10+ layer nets either stalled (vanishing) or blew up (exploding).",
    )

    # 14. Backpropagation Chain Rule Across Hidden Layers
    add_diagram_bullets_slide(
        d,
        "Chain Rule Multiplication Across Deep Layers",
        "PART C • GRADIENT INSTABILITY",
        svgs["nndl_m3_vanishing_grad"],
        [
            ["Layer-1 gradient multiplies ", ("every downstream weight W and slope g'(z)", "blue"), " together."],
            ["With 8 Sigmoid layers, max slope ", ("0.25⁸ ≈ 0.000015", "red"), " starves Layer-1 updates."],
            ["Early layers barely move while output layers adjust, stalling deep feature learning."],
        ],
        notes="Highlight the long product along the top chain: even one tiny factor repeats L times to crush the gradient.",
    )

    # 15. Why Sigmoid Activations Cause Saturation
    add_diagram_bullets_slide(
        d,
        "Why Sigmoid Flattens and Saturates Deep Gradients",
        "PART C • GRADIENT INSTABILITY",
        svgs["nndl_m3_sigmoid_slope_curve"],
        [
            ["Sigmoid σ(z) reaches its ", ("highest derivative σ'(0) = 0.25", "teal"), " only at z = 0."],
            ["For ", ("|z| ≥ 4", "red"), ", the curve becomes nearly flat and σ'(z) drops below ", ("0.018", "red"), "."],
            ["Flat saturation leaves neurons unable to tell which direction reduces error."],
        ],
        notes="Point out the bell-shaped derivative curve peaking at 0.25—four times smaller than 1.0—even under ideal centered inputs.",
    )

    # 16. Quantitative Gradient Magnitude Across Depths (Comparison Table -> Bordered)
    d.add_table_slide(
        "Gradient Decay vs. Growth Across 5, 10, and 20 Layers",
        "PART C • GRADIENT INSTABILITY",
        [
            ["Setup / Layer Multiplier", "5 Layers", "10 Layers", "20 Layers", "Training Outcome"],
            ["Sigmoid (Typical Slope ~ 0.20)", "3.2 × 10⁻⁴", "1.0 × 10⁻⁷", "1.0 × 10⁻¹⁴", "Vanishing — Layer 1 freezes"],
            ["Sigmoid Peak (0.25)", "9.8 × 10⁻⁴", "9.5 × 10⁻⁷", "9.1 × 10⁻¹³", "Vanishing even at best point"],
            ["Large Weights (Factor ~ 1.50)", "7.59", "57.7", "3,325", "Exploding — unstable NaN"],
            ["ReLU + He Initialization (~ 1.00)", "~ 1.00", "~ 1.00", "~ 1.00", "Healthy stable gradient flow"],
        ],
        [3.35, 1.85, 1.85, 1.85, 3.33],
        [
            "Key Insight: ",
            ("0.20²⁰", "red"),
            " shrinks by 14 orders of magnitude, while ",
            ("1.5²⁰ = 3,325", "amber"),
            " explodes; keeping the layer factor near ",
            ("1.0", "green"),
            " preserves signal.",
        ],
        notes="Compare the four rows numerically so students see exponential decay vs exponential explosion directly.",
    )

    # 17. Measured Gradient Norms in a 10-Layer Network
    add_diagram_bullets_slide(
        d,
        "Measured Layer Gradient Norms in a 10-Layer Network",
        "PART C • GRADIENT INSTABILITY",
        svgs["nndl_m3_measured_10layer"],
        [
            [("ReLU + He Init", "teal"), " keeps gradient strength steady from Layer 10 all the way back to Layer 1."],
            [("Sigmoid", "red"), " loses ~10⁸× magnitude across 10 layers, leaving early layers untouched."],
            ["Only healthy Layer-1 slopes let a deep network discover useful early features."],
        ],
        notes="Direct visual evidence from a 10-layer test: green ReLU bars remain flat; red Sigmoid bars drop off log-scale.",
    )

    # 18. Diagnostic Comparison: Vanishing vs Exploding Gradients (Comparison Table -> Bordered)
    d.add_table_slide(
        "Vanishing vs. Exploding Gradients: Symptoms & Fixes",
        "PART C • GRADIENT INSTABILITY",
        [
            ["Diagnostic Check", "Vanishing Gradients", "Exploding Gradients"],
            ["Layer Multiplier", "Product of factors < 1 across depth", "Product of factors > 1 across depth"],
            ["Common Causes", "Sigmoid/Tanh saturation, tiny initial weights", "Oversized weights, excessive learning rate η"],
            ["Training Symptoms", "Loss stalls early; Layer 1 weights stay static", "Loss jumps wildly and turns into NaN / Inf"],
            ["Gradient Norms", "||g[1]|| approaches zero quickly", "||g|| grows toward hundreds or infinity"],
            ["Primary Remedies", "ReLU, He Init, BatchNorm, Skip Connections", "Gradient Clipping, smaller η, BatchNorm, Xavier/He"],
        ],
        [2.75, 4.74, 4.74],
        [
            "Diagnostic Rule: ",
            ("Frozen loss → Vanishing Gradient", "red"),
            "; ",
            ("Sudden NaN loss → Exploding Gradient", "amber"),
            ".",
        ],
        notes="Give students a quick troubleshooting table to diagnose real training runs in lab assignments.",
    )

    # =========================================================================
    # PART D: SOLUTIONS TO STABILIZE DEEP TRAINING (Slides 19–24)
    # =========================================================================
    # 19. Modern Activations: Sigmoid vs ReLU & Leaky ReLU (Comparison Table -> Bordered)
    d.add_table_slide(
        "Activation Functions: Sigmoid vs. Tanh vs. ReLU & Leaky ReLU",
        "PART D • STABILIZING TRAINING",
        [
            ["Activation", "Formula f(z)", "Derivative f'(z)", "Vanishing Risk", "Practical Note"],
            ["Sigmoid", "1 / (1 + e⁻ᶻ)", "σ(z)(1 − σ(z)) ≤ 0.25", "Very High", "Output binary probability only"],
            ["Tanh", "(eᶻ − e⁻ᶻ)/(eᶻ + e⁻ᶻ)", "1 − tanh²(z) ≤ 1.0", "High for large |z|", "Zero-centered; saturates at extremes"],
            ["ReLU", "max(0, z)", "1 (z > 0),  0 (z < 0)", "Low (exact slope 1)", "Default hidden choice; watch dead z<0"],
            ["Leaky ReLU", "max(αz, z), α = 0.01", "1 (z > 0),  0.01 (z < 0)", "Very Low", "Keeps small negative gradient alive"],
        ],
        [1.80, 2.55, 2.65, 2.25, 2.98],
        [
            "Why ReLU Works: For active neurons (",
            ("z > 0", "green"),
            "), its derivative equals ",
            ("1.0", "teal"),
            " with zero shrinkage per layer.",
        ],
        notes="Walk through why switching hidden activations from Sigmoid to ReLU immediately removes the 0.25 multiplier bottleneck.",
    )

    # 20. Smart Weight Initialization: Xavier and He Rules
    d.add_split(
        "Smart Weight Initialization: Xavier and He Rules",
        "PART D • STABILIZING TRAINING",
        "Why Random Starting Scales Break Deep Nets",
        [
            ["Weights set ", ("too small", "red"), " shrink activations and slopes toward zero at every layer."],
            ["Weights set ", ("too large", "amber"), " saturate Sigmoid tails or trigger exploding gradients."],
            ["Variance must stay matched to ", ("layer width n_in", "blue"), " so signal energy neither dies nor surges."],
            ["Balanced initialization lets every hidden layer contribute from Epoch 1."],
        ],
        "Xavier (Glorot) vs. He (Kaiming) Formulas",
        [
            [("Xavier Init", "teal"), " (Sigmoid / Tanh): ", ("Var(W) = 1 / n_in", "teal"), " (or 2 / (n_in + n_out))."],
            [("He Init", "green"), " (ReLU / Leaky ReLU): ", ("Var(W) = 2 / n_in", "green"), "."],
            ["The extra factor ", ("2×", "red"), " in He init offsets ReLU zeroing half of negative pre-activations."],
            ["Example (n_in = 100): He uses std = √(2/100) ≈ ", ("0.141", "navy"), " cleanly."],
        ],
        l_accent=ACCENT_BLUE, r_accent=GREEN_NODE, framed=False, mark="PartD",
        notes="Show the exact numerical variance rules and explain intuitively why He uses factor 2 whereas Xavier uses factor 1.",
    )

    # 21. Diagram: How Proper Initialization Preserves Gradient Flow
    add_diagram_bullets_slide(
        d,
        "Effect of Weight Initialization Across 10 Layers",
        "PART D • STABILIZING TRAINING",
        svgs["nndl_m3_init_norm"],
        [
            [("Tiny initial weights", "red"), " cause hidden activations to collapse toward zero within a few layers."],
            [("Excessive weights", "amber"), " amplify activations into overflow or extreme saturation."],
            [("He initialization", "green"), " keeps activation variance steady at ", ("~1.0", "green"), " from input to output."],
        ],
        notes="Compare all three curves side-by-side: dying tiny weights, exploding huge weights, and balanced He initialization.",
    )

    # 22. Batch Normalization & Gradient Clipping
    add_diagram_bullets_slide(
        d,
        "Batch Normalization: Keeping Layer Inputs Balanced",
        "PART D • STABILIZING TRAINING",
        svgs["nndl_m3_batchnorm_clip"],
        [
            ["Mini-batch inputs are centered to ", ("mean μ = 0", "blue"), " and scaled to ", ("unit variance", "teal"), "."],
            ["Learnable scalars ", ("γ (scale) and β (shift)", "green"), " preserve full expressive power."],
            ["Preventing extreme z values keeps ReLU and Sigmoid layers inside active regions."],
        ],
        notes="Trace the mini-batch example [2, 4, 6, 8] -> mean 5 -> standardized -> rescaled by gamma and beta.",
    )

    # 23. Gradient Clipping & Skip Connections
    add_diagram_bullets_slide(
        d,
        "Gradient Clipping & Residual Skip Connections",
        "PART D • STABILIZING TRAINING",
        svgs["nndl_m3_exploding_grad"],
        [
            [("Gradient Clipping", "red"), " caps total slope length ||g|| ≤ c while keeping update direction unchanged."],
            [("Residual Skip Connections", "green"), " add input x directly: y = F(x) + x, giving ∂y/∂x = ", ("1 + ∂F/∂x", "green"), "."],
            ["That constant ", ("+ 1 highway", "teal"), " enables training 50 to 152+ layers smoothly."],
        ],
        notes="Pair the anti-explosion tool (Clipping) with the anti-vanishing architectural breakthrough (ResNet skip highway).",
    )

    # 24. Summary of All 6 Stabilization Methods (Comparison Table -> Bordered)
    d.add_table_slide(
        "Comparison of All Six Gradient Stabilization Fixes",
        "PART D • STABILIZING TRAINING",
        [
            ["Method", "Problem Addressed", "Core Mechanism", "Typical Use"],
            ["ReLU / Leaky ReLU", "Vanishing gradients", "Slope = 1 for z > 0 (no 0.25 cap)", "All hidden layers"],
            ["Xavier Initialization", "Unsuitable start scale", "Var(W) = 1 / n_in", "Sigmoid / Tanh nets"],
            ["He Initialization", "ReLU variance drop", "Var(W) = 2 / n_in", "All ReLU / Conv nets"],
            ["Batch Normalization", "Layer distribution shift", "Normalize mini-batch + learnable γ, β", "Dense & CNN blocks"],
            ["Gradient Clipping", "Exploding gradients", "Scale g ← g · (c / ||g||) when ||g|| > c", "RNNs & deep Transformers"],
            ["Skip Connections", "Deep decay (>20 layers)", "Residual highway y = F(x) + x", "ResNets & LLMs"],
        ],
        [2.35, 2.35, 4.45, 3.08],
        [
            "Modern Standard: ",
            ("ReLU + He Init + BatchNorm", "green"),
            " handles 5–20 layers; add ",
            ("Skip Connections", "teal"),
            " for 50+ layers and ",
            ("Clipping", "red"),
            " for sequences.",
        ],
        notes="Give students one clean summary reference showing which stabilization tool fits which architecture.",
    )

    # =========================================================================
    # PART E: SGD, MOMENTUM & RMSPROP (Slides 25–31)
    # =========================================================================
    # 25. Loss Landscapes & Optimization Challenges
    add_diagram_bullets_slide(
        d,
        "Loss Surface Geometry & Why Optimization Struggles",
        "PART E • OPTIMIZATION ALGORITHMS",
        svgs["nndl_m3_loss_surface"],
        [
            ["Real neural loss surfaces are ", ("not smooth bowls", "blue"), "; slopes vary sharply across directions."],
            [("Narrow valleys", "red"), " cause steep side-to-side oscillation and slow progress toward minimum."],
            [("Flat plateaus and saddle points", "amber"), " produce tiny gradients that trap basic optimizers."],
        ],
        notes="Explain why plain fixed-step gradient descent struggles on non-uniform loss terrain before introducing improved optimizers.",
    )

    # 26. Batch GD vs SGD vs Mini-Batch GD (Comparison Table -> Bordered)
    d.add_table_slide(
        "Batch GD vs. Stochastic GD vs. Mini-Batch GD",
        "PART E • OPTIMIZATION ALGORITHMS",
        [
            ["Criterion", "Batch GD (B = N)", "Stochastic GD (B = 1)", "Mini-Batch GD (B = 32–256)"],
            ["Samples per Update", "Entire dataset N", "Single sample", "Small batch (e.g., 64)"],
            ["Memory Cost", "Very high", "Minimal", "Fits comfortably on GPU"],
            ["Update Path", "Smooth and deterministic", "Highly noisy zig-zag", "Balanced & slightly regularizing"],
            ["Speed on Large Data", "Slow per step", "Fast steps, low GPU usage", "Fastest (parallel matrix ops)"],
            ["Modern Adoption", "Tiny datasets only", "Online updates", "Standard across deep learning"],
        ],
        [2.35, 3.05, 3.20, 3.63],
        [
            "In Practice: ",
            ("Mini-Batch GD (batch size 32–256)", "green"),
            " combines GPU parallelism with helpful update noise and is usually called 'SGD' in libraries.",
        ],
        notes="Clarify textbook vs framework terminology: Keras 'SGD' performs Mini-Batch GD unless batch_size=1.",
    )

    # 27. How SGD with Momentum Reduces Oscillation
    d.add_split(
        "SGD with Momentum: Building Steady Velocity",
        "PART E • OPTIMIZATION ALGORITHMS",
        "Physics Analogy: Heavy Ball vs. Tiny Marble",
        [
            ["Plain SGD looks only at the ", ("current slope", "red"), " and gets knocked back and forth in ravines."],
            ["Momentum acts like a ", ("heavy rolling ball", "teal"), " carrying speed from recent steps."],
            ["Opposite cross-valley slopes ", ("cancel out", "green"), " while gentle downhill forces accumulate."],
            ["Smooth velocity glides safely across minor flat spots and small bumps."],
        ],
        "Momentum Equations (Typical β = 0.9)",
        [
            ["Step 1 — Update velocity: ", ("v_t = β · v_{t−1} + g_t", "teal"), "."],
            ["Step 2 — Move weights: ", ("θ_t = θ_{t−1} − η · v_t", "blue"), "."],
            ["With β = 0.9, velocity keeps ", ("90% of past speed", "green"), " plus 100% of current slope."],
            ["Note: Some textbooks use (1−β)g_t; PyTorch & Keras default to ", ("v_t = β v_{t−1} + g_t", "navy"), "."],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL, framed=False, mark="PartE",
        notes="Show physically why adding a velocity term cancels left-right zig-zagging while speeding forward travel.",
    )

    # 28. Diagram: Plain SGD vs Momentum Path
    add_diagram_bullets_slide(
        d,
        "Ravine Trajectory: Plain SGD vs. Momentum",
        "PART E • OPTIMIZATION ALGORITHMS",
        svgs["nndl_m3_sgd_vs_momentum"],
        [
            [("Plain SGD", "red"), " wastes energy bouncing steeply across narrow walls with slow net progress."],
            [("SGD + Momentum (β = 0.9)", "green"), " averages away sideways slopes and travels steadily down-valley."],
            ["Momentum reaches low error in ", ("far fewer epochs", "teal"), " using the same gradient computations."],
        ],
        notes="Point at the two contour plots: vertical oscillations cancel in momentum while horizontal forward motion doubles.",
    )

    # 29. Nesterov Accelerated Gradient (NAG Lookahead)
    add_diagram_bullets_slide(
        d,
        "Nesterov Accelerated Gradient (Lookahead Momentum)",
        "PART E • OPTIMIZATION ALGORITHMS",
        svgs["nndl_m3_nesterov_lookahead"],
        [
            ["Standard Momentum computes slope ", ("before", "blue"), " jumping along previous velocity."],
            [("Nesterov Lookahead", "green"), " peeks ahead at (θ − η β v_{t−1}) and measures the slope there."],
            ["Braking before steep turns reduces ", ("overshoot", "amber"), " when approaching a minimum."],
        ],
        notes="Contrast the two vector triangles: Nesterov checks where inertia is taking the weights first so it brakes earlier.",
    )

    # 30. Worked 4-Step Momentum Trace on L(w) = w² (Comparison / Numeric Trace Table)
    d.add_table_slide(
        "Worked Trace: SGD + Momentum on L(w) = w² (η = 0.1, β = 0.9)",
        "PART E • OPTIMIZATION ALGORITHMS",
        [
            ["Step t", "Start Weight w_{t−1}", "Gradient g_t = 2w", "Velocity v_t = 0.9 v_{t−1} + g_t", "New Weight w_t = w − 0.1 v_t"],
            ["Step 1", "w₀ = 2.000", "4.000", "0.9(0) + 4.000 = 4.000", "2.000 − 0.400 = 1.600"],
            ["Step 2", "w₁ = 1.600", "3.200", "0.9(4.00) + 3.20 = 6.800", "1.600 − 0.680 = 0.920"],
            ["Step 3", "w₂ = 0.920", "1.840", "0.9(6.80) + 1.84 = 7.960", "0.920 − 0.796 = 0.124"],
            ["Step 4", "w₃ = 0.124", "0.248", "0.9(7.96) + 0.248 = 7.412", "0.124 − 0.741 = −0.617"],
        ],
        [1.35, 2.25, 2.15, 3.25, 3.23],
        [
            "Exam Check: After 4 steps with β=0.9, w reaches ",
            ("−0.617", "teal"),
            " vs. plain SGD (~0.819); Step 4's slight overshoot mirrors a rolling ball.",
        ],
        notes="Walk students carefully through all 4 steps on the board—this exact numeric pattern appears often in 4-mark exam numericals.",
    )

    # 31. RMSProp: Adaptive Per-Weight Learning Rates
    d.add_split(
        "RMSProp: Adaptive Step Sizes for Every Weight",
        "PART E • OPTIMIZATION ALGORITHMS",
        "Why Per-Weight Scaling Helps",
        [
            ["Using one global η fails when some parameters have ", ("huge gradients", "red"), " and others are tiny."],
            ["AdaGrad sums every past g² forever, causing step sizes to shrink and stall early."],
            [("RMSProp", "teal"), " keeps a ", ("fading average of recent g²", "green"), ": s_t = β s_{t−1} + (1−β) g_t²."],
            ["Weight update: θ_t = θ_{t−1} − ", ("η / √(s_t + ε)", "blue"), " · g_t (typical β = 0.9)."],
        ],
        "How RMSProp Equalizes Unequal Slopes",
        [
            ["Steep weight w₁ (|g| ≈ 10): √s ≈ 10 → effective step scales down to ", ("η × 1.0", "red"), "."],
            ["Gentle weight w₂ (|g| ≈ 0.2): √s ≈ 0.2 → effective step scales cleanly to ", ("η × 1.0", "green"), "."],
            ["Both frequent and rare features progress steadily without manual per-layer tuning."],
            ["Works particularly well for ", ("non-stationary loss curves and RNNs", "navy"), "."],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL, framed=False,
        notes="Highlight the intuition: dividing g by its recent Root Mean Square brings unequal gradient scales near equal step sizes.",
    )

    # =========================================================================
    # PART F: ADAM, EXPERIMENTAL LAB & EXAM PREP (Slides 32–40)
    # =========================================================================
    # 32. Adam Optimizer: Combining Momentum and RMSProp
    d.add_split(
        "Adam Optimizer: Adaptive Moment Estimation",
        "PART F • ADAM & PRACTICE",
        "Merging Velocity (m_t) & Curvature Scale (v_t)",
        [
            [("Adam", "green"), " combines ", ("Momentum", "blue"), " (direction smoothing) and ", ("RMSProp", "teal"), " (step scaling)."],
            ["First moment: ", ("m_t = β₁ m_{t−1} + (1−β₁) g_t", "blue"), " (default β₁ = 0.9)."],
            ["Second moment: ", ("v_t = β₂ v_{t−1} + (1−β₂) g_t²", "teal"), " (default β₂ = 0.999)."],
            ["Final weight step: θ_t = θ_{t−1} − ", ("η · m̂_t / (√v̂_t + ε)", "green"), "."],
        ],
        "Why Early Steps Need Bias Correction",
        [
            ["Both m₀ and v₀ start at ", ("zero", "red"), ", pulling early averages unrealistically close to 0."],
            ["For step t = 1, v₁ is only ", ("0.001 × g₁²", "amber"), " without correction."],
            ["Bias correction divides by ", ("(1 − β₁ᵗ) and (1 − β₂ᵗ)", "red"), " to restore exact true scale."],
            ["As t grows large, βᵗ vanishes toward 0 and correction naturally fades away."],
        ],
        l_accent=ACCENT_BLUE, r_accent=GREEN_NODE, framed=False, mark="PartF",
        notes="Emphasize Adam's two moving averages and why early bias correction stops Step 1 from exploding or under-stepping.",
    )

    # 33. Inside the Adam Update Pipeline (Diagram + 3 concise bullets)
    add_diagram_bullets_slide(
        d,
        "Inside the Adam Update Pipeline",
        "PART F • ADAM & PRACTICE",
        svgs["nndl_m3_rmsprop_adam"],
        [
            ["Incoming gradient g_t feeds both ", ("m_t (velocity memory)", "blue"), " and ", ("v_t (squared memory)", "teal"), " in parallel."],
            ["Dividing by (1 − β₁ᵗ) and (1 − β₂ᵗ) removes cold-start bias during early training iterations."],
            ["Normalized step ", ("m̂_t / (√v̂_t + ε)", "green"), " produces smooth, fast, scale-aware updates."],
        ],
        notes="Trace left-to-right through the Adam flowchart so students can sketch it cleanly in long exam answers.",
    )

    # 34. Four Optimizers Compared on One Valley
    add_diagram_bullets_slide(
        d,
        "Comparing Four Optimizers on the Same Valley",
        "PART F • ADAM & PRACTICE",
        svgs["nndl_m3_four_opt_valleys"],
        [
            ["Starting at identical loss (56) for 40 steps, ", ("Plain SGD ends higher at 0.40", "red"), "."],
            [("Momentum (0.07)", "blue"), " and ", ("Adam (0.14)", "amber"), " damp cross-slope zig-zags cleanly."],
            [("RMSProp (< 0.001)", "teal"), " scales axis step sizes tightly along this steep valley."],
        ],
        notes="Side-by-side comparison makes the strengths of SGD, Momentum, RMSProp, and Adam immediately visible.",
    )

    # 35. Optimizer Comparison & Selection Table (Bordered Table)
    d.add_table_slide(
        "Comparing Optimizers: How to Choose in Real Projects",
        "PART F • ADAM & PRACTICE",
        [
            ["Optimizer", "Key Hyperparameters", "Main Strength", "Common Use Case"],
            ["SGD + Momentum", "η = 0.01–0.1, β = 0.9", "Best final test generalization", "CNNs & vision benchmarks with schedule"],
            ["RMSProp", "η = 0.001, β = 0.9", "Handles changing gradients steadily", "RNNs, RL & non-stationary tasks"],
            ["Adam", "η = 0.001, β₁=0.9, β₂=0.999", "Fast default convergence; low tuning", "Most DNN prototypes & baselines"],
            ["AdamW", "Adam + weight decay λ", "Cleaner L2 regularization", "Transformers & Large Language Models"],
        ],
        [2.30, 3.00, 3.40, 3.53],
        [
            "Practical Habit: Start baselines with ",
            ("Adam (η = 0.001)", "green"),
            "; switch to ",
            ("SGD + Momentum + LR Decay", "teal"),
            " when squeezing maximum vision test accuracy.",
        ],
        notes="Summarize industry defaults concisely so students know which optimizer to pick for projects and exams.",
    )

    # 36. Learning Rate Decay Schedules
    add_diagram_bullets_slide(
        d,
        "Learning Rate Schedules During Training",
        "PART F • ADAM & PRACTICE",
        svgs["nndl_m3_lr_schedule"],
        [
            ["Early epochs use a ", ("larger learning rate η", "blue"), " to cross flat plateaus quickly."],
            [("Step Decay & Cosine Annealing", "teal"), " shrink η gradually so weights settle softly into minima."],
            [("Warmup + Decay", "green"), " ramps η up briefly first to avoid early gradient shocks in deep models."],
        ],
        notes="Show why shrinking η as epochs advance beats holding a single learning rate constant forever.",
    )

    # 37. Practical Case Study: Keras 4-Layer MNIST Benchmark
    d.add_code(
        "Keras Case Study: Comparing Optimizers on MNIST",
        "PART F • ADAM & PRACTICE",
        "train_optimizers_mnist.py (784 → 256 → 128 → 64 → 10)",
        [
            "import tensorflow as tf",
            "from tensorflow.keras import layers",
            "(x, y), _ = tf.keras.datasets.mnist.load_data()",
            "x = x.reshape(-1, 784).astype('float32') / 255.0",
            "opts = {",
            "  'SGD': tf.keras.optimizers.SGD(0.01),",
            "  'Momentum': tf.keras.optimizers.SGD(0.01, momentum=0.9),",
            "  'RMSProp': tf.keras.optimizers.RMSprop(0.001),",
            "  'Adam': tf.keras.optimizers.Adam(0.001),",
            "}",
            "for name, opt in opts.items():",
            "    model = tf.keras.Sequential([",
            "        layers.Input(shape=(784,)),",
            "        layers.Dense(256, activation='relu', kernel_initializer='he_normal'),",
            "        layers.BatchNormalization(),",
            "        layers.Dense(128, activation='relu', kernel_initializer='he_normal'),",
            "        layers.Dense(64, activation='relu', kernel_initializer='he_normal'),",
            "        layers.Dense(10, activation='softmax')",
            "    ])",
            "    model.compile(optimizer=opt, loss='sparse_categorical_crossentropy', metrics=['accuracy'])",
            "    h = model.fit(x, y, batch_size=64, epochs=5, validation_split=0.1, verbose=0)",
            "    print(f'{name:10s} Val Acc: {h.history[\"val_accuracy\"][-1]:.4f}')",
        ],
        "Architecture Highlights",
        [
            ["Dense weights: ", ("242,762", "blue"), "; BatchNorm adds 512 → ", ("243,274 params", "teal"), "."],
            ["Uses ", ("He init + ReLU + BatchNorm", "green"), " to prevent gradient instability."],
            ["Only the ", ("optimizer changes", "red"), " across all four runs."],
            ["Notice standard small ", ("0.001 η", "amber"), " for RMSProp and Adam."],
        ],
        "Total Trainable Params: 243,274\nAdam typically reaches ~97.9% val accuracy in 5 epochs.",
        code_pt=10.8,
        notes="Demonstrate how cleanly Module 3's theory translates into 20 lines of TensorFlow/Keras code.",
    )

    # 38. Solved Exam Numericals (Q1–Q4)
    d.add_split(
        "Solved Exam Numericals: Shapes, Clipping & Updates",
        "PART F • ADAM & PRACTICE",
        "Parameters & Gradient Stability",
        [
            [("Q1. Params in 20 → 64 → 32 → 3:", "blue"), " (20×64+64) + (64×32+32) + (32×3+3) = ", ("3,523", "red"), "."],
            [("Q2. Sigmoid 8-Layer Bound:", "teal"), " 0.25⁸ = 1/65,536 ≈ ", ("0.0000153", "red"), " (severe vanishing)."],
            [("Q3. BatchNorm [10, 20, 30] (γ=2, β=1):", "green"), " μ=20, σ=8.165 → x̂=[−1.22, 0, 1.22] → ", ("y=[−1.45, 1, 3.45]", "teal"), "."],
        ],
        "Clipping & Adaptive Steps",
        [
            [("Q4. Clip g = [6, 8] to c = 5:", "red"), " ||g|| = √(36+64) = 10 > 5 → ", ("g_clip = [3.0, 4.0]", "green"), "."],
            [("Q5. RMSProp (s₀=0, g₁=4, β=0.9, η=0.1):", "teal"), " s₁ = 0.1×16 = 1.6 → Δw = −0.1×4/√1.6 ≈ ", ("−0.316", "blue"), "."],
            [("Q6. Adam Bias Factor t=1 (β₁=0.9):", "amber"), " 1 − 0.9¹ = 0.1 → divides m₁ by 0.1 to recover full ", ("g₁", "green"), "."],
        ],
        l_accent=ACCENT_BLUE, r_accent=GREEN_NODE, framed=False, size_pt=17.8,
        notes="Work through these six short exam-ready numericals line by line so students can verify every step cleanly.",
    )

    # 39. Important University Exam Questions
    d.add_split(
        "Important University Exam Questions (2M & 5M)",
        "PART F • ADAM & PRACTICE",
        "Short Questions (2 Marks Each)",
        [
            [("1.", "blue"), " Define Deep Learning and distinguish a shallow vs. deep network."],
            [("2.", "blue"), " Explain why Sigmoid suffers from vanishing gradients in deep layers."],
            [("3.", "blue"), " State the difference between Xavier and He initialization formulas."],
            [("4.", "blue"), " Write the Adam weight update rule and purpose of bias correction."],
            [("5.", "blue"), " Define Gradient Clipping and explain when it is required."],
        ],
        "Descriptive Questions (5 Marks Each)",
        [
            [("1.", "green"), " Derive how backpropagation chain rule causes vanishing & exploding gradients."],
            [("2.", "green"), " Explain six techniques used to stabilize deep neural network training."],
            [("3.", "green"), " Compare Batch GD, SGD, and Mini-Batch GD with tradeoffs."],
            [("4.", "green"), " Explain SGD with Momentum and trace 2–3 update steps on L(w) = w²."],
            [("5.", "green"), " Compare Momentum, RMSProp, and Adam with equations and diagrams."],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL, framed=False, size_pt=18.0,
        notes="Highlight high-frequency SPPU/PPSU exam questions covering every learning objective of Module 3.",
    )

    # 40. Thank You Slide
    d.add_thank_you(
        "MODULE 3 SUMMARY & THANK YOU",
        "Module 3 Complete — Next: CNNs & Spatial Feature Extraction (Module 4)",
        notes="Thank the class, review questions briefly, and preview Convolutional Neural Networks in Module 4.",
    )

    d.save()


def build_notes_pdf(svgs: dict[str, str]):
    """Generate clean, self-contained A4 Study Notes PDF for SEML4212 Module 3."""
    sections = [
        {
            "badge": "PART A • BASICS",
            "title": "Deep Learning Basics & Post-2010 Growth",
            "body": [
                "Deep Learning is a branch of Machine Learning built on neural networks with two or more hidden layers. Unlike classical algorithms that require humans to hand-design features first, a deep model learns both useful data representations and final predictions directly from raw images, audio, or text.",
                "For instance, a phone Face Unlock system starts with raw pixel brightness, learns edges and facial landmarks automatically across hidden layers, and verifies identity without manually coded geometric rules. Four breakthroughs accelerated Deep Learning after 2010: massive labeled datasets such as ImageNet, fast parallel GPUs, stable math (ReLU + He initialization + BatchNorm), and open frameworks like PyTorch and TensorFlow.",
            ],
            "diagram": svgs["nndl_m3_ml_vs_dl"],
            "table": {
                "headers": ["Factor", "Traditional Machine Learning", "Deep Learning"],
                "rows": [
                    ["Feature Design", "Manual domain engineering required", "Learned automatically layer by layer"],
                    ["Data Need", "Works well on small tabular datasets", "Excels on large unstructured data"],
                    ["Hardware", "Standard CPU usually sufficient", "GPU / TPU parallel training preferred"],
                    ["Interpretability", "Clear feature weights", "Learned hierarchical layers"],
                ],
            },
        },
        {
            "badge": "PART B • ARCHITECTURE",
            "title": "Deep Neural Network Architecture & Parameter Counting",
            "body": [
                "A Deep Neural Network (DNN) arranges layers sequentially from input (l = 0) through hidden layers (l = 1..L−1) to the output layer (l = L). Depth refers to the number of hidden layers, while width refers to the number of neurons inside one layer. Stacking compact hidden layers allows feature reuse across depth, learning general edges first and full object parts later.",
                "Each layer carries trainable parameters (weights W[l] and biases b[l]) adjusted automatically during training, whereas hyperparameters (depth, width, learning rate η, batch size, and activation choice) are set before training begins.",
            ],
            "formula": "z[l] = W[l] · a[l−1] + b[l]    |    a[l] = g(z[l])    |    Params[l] = (n[l−1] × n[l]) + n[l]",
            "diagram": svgs["nndl_m3_shallow_vs_deep"],
            "extra_diagram": svgs["nndl_m3_param_count"],
        },
        {
            "badge": "PART C & D • GRADIENTS",
            "title": "Vanishing and Exploding Gradients & Stabilization Techniques",
            "body": [
                "During backpropagation, the error gradient at Layer 1 is formed by multiplying weights and activation derivatives from every later layer. When layer factors stay below 1 (such as Sigmoid's maximum derivative 0.25, dropping near zero when |z| ≥ 4), gradients shrink exponentially and early layers freeze (Vanishing Gradient). Conversely, weights greater than 1 cause slopes to blow up into NaN overflow (Exploding Gradient).",
                "Modern deep networks prevent both failures with six practical tools: (1) ReLU / Leaky ReLU activations keeping active derivatives at 1.0, (2) Xavier (Var = 1/n_in) or He initialization (Var = 2/n_in), (3) Batch Normalization keeping mini-batch inputs centered (μ=0, σ²=1) with learnable γ and β, (4) Gradient Clipping capping ||g|| ≤ c, and (5) Residual Skip Connections (y = F(x) + x) creating a constant +1 gradient highway.",
            ],
            "formula": "Sigmoid: σ'(z) ≤ 0.25  |  ReLU: g'(z)=1 (z>0)  |  He: Var(W)=2/n_in  |  Clip: g ← g·(c/||g||)  |  Skip: ∂y/∂x = 1 + ∂F/∂x",
            "diagram": svgs["nndl_m3_measured_10layer"],
            "extra_diagram": svgs["nndl_m3_batchnorm_clip"],
            "table": {
                "headers": ["Technique", "Problem Fixed", "Core Formula / Idea"],
                "rows": [
                    ["ReLU / Leaky ReLU", "Vanishing slopes", "Slope stays 1 for z > 0 (Leaky uses 0.01 for z < 0)"],
                    ["He Initialization", "Signal collapse or surge", "W ~ N(0, 2 / n_in) matched to ReLU"],
                    ["Batch Normalization", "Internal layer shift", "Normalize batch to μ=0, σ²=1 then y = γx̂ + β"],
                    ["Gradient Clipping", "Exploding NaN spikes", "Rescale vector g when ||g|| > threshold c"],
                    ["Skip Connections", "Deep decay (>20 layers)", "Add input directly: y = F(x) + x"],
                ],
            },
        },
        {
            "badge": "PART E & F • OPTIMIZATION",
            "title": "SGD, Momentum, RMSProp, Adam & Learning Rate Schedules",
            "body": [
                "Training adjusts weights to minimize loss across challenging valleys, flat plateaus, and saddle points. While Mini-Batch GD updates on 32–256 samples for GPU efficiency, plain SGD oscillates back and forth across steep ravine walls. SGD with Momentum tracks exponentially weighted velocity v_t so opposing sideways slopes cancel out while steady downhill travel speeds up; Nesterov Momentum peeks ahead at θ − ηβv_{t−1} to brake before sharp turns.",
                "RMSProp scales step sizes per parameter using a decaying average of squared gradients s_t so steep weights calm down and sparse features advance smoothly. Adam merges Momentum (first moment m_t, β₁=0.9) with RMSProp (second moment v_t, β₂=0.999) and applies cold-start bias correction. Pairing optimizers with Learning Rate Schedules (Step Decay, Cosine Annealing, or Warmup) delivers both fast exploration and fine convergence.",
            ],
            "formula": "Momentum: v_t = βv_{t−1} + g_t  |  RMSProp: s_t = βs_{t−1} + (1−β)g_t²  |  Adam: θ_t = θ_{t−1} − η·m̂_t/(√v̂_t + ε)",
            "diagram": svgs["nndl_m3_four_opt_valleys"],
            "extra_diagram": svgs["nndl_m3_lr_schedule"],
            "table": {
                "headers": ["Optimizer", "Update Rule Highlights", "Typical Defaults", "Primary Strength"],
                "rows": [
                    ["Mini-Batch SGD", "θ − η g_t", "η = 0.01–0.1", "Simple baseline"],
                    ["SGD + Momentum", "Velocity v_t damps zig-zag", "η = 0.01, β = 0.9", "Strong vision generalization"],
                    ["RMSProp", "Scales by √(s_t + ε)", "η = 0.001, β = 0.9", "Great on non-stationary tasks"],
                    ["Adam / AdamW", "Bias-corrected m̂_t and v̂_t", "η = 0.001, β₁=0.9, β₂=0.999", "Fast reliable default choice"],
                ],
            },
            "code": {
                "title": "Keras Case Study — 4-Layer MNIST Optimizer Comparison (243,274 Parameters)",
                "body": (
                    "import tensorflow as tf\n"
                    "from tensorflow.keras import layers\n"
                    "(x, y), _ = tf.keras.datasets.mnist.load_data()\n"
                    "x = x.reshape(-1, 784).astype('float32') / 255.0\n"
                    "opts = {'SGD': tf.keras.optimizers.SGD(0.01),\n"
                    "        'Momentum': tf.keras.optimizers.SGD(0.01, momentum=0.9),\n"
                    "        'RMSProp': tf.keras.optimizers.RMSprop(0.001),\n"
                    "        'Adam': tf.keras.optimizers.Adam(0.001)}\n"
                    "for name, opt in opts.items():\n"
                    "    m = tf.keras.Sequential([\n"
                    "        layers.Input(shape=(784,)),\n"
                    "        layers.Dense(256, activation='relu', kernel_initializer='he_normal'),\n"
                    "        layers.BatchNormalization(),\n"
                    "        layers.Dense(128, activation='relu', kernel_initializer='he_normal'),\n"
                    "        layers.Dense(64, activation='relu', kernel_initializer='he_normal'),\n"
                    "        layers.Dense(10, activation='softmax')])\n"
                    "    m.compile(optimizer=opt, loss='sparse_categorical_crossentropy', metrics=['accuracy'])\n"
                    "    h = m.fit(x, y, batch_size=64, epochs=5, validation_split=0.1, verbose=0)\n"
                    "    print(name, round(h.history['val_accuracy'][-1], 4))"
                ),
                "output": "Total Trainable Params: 243,274 (242,762 dense + 512 BatchNorm γ, β). Adam typically leads 5-epoch validation accuracy (~97.9%).",
            },
        },
    ]

    qa = [
        ("2M-1: Define Deep Learning and distinguish a shallow network from a deep network.",
         "Deep Learning uses neural networks with two or more hidden layers to learn patterns directly from raw data; a shallow network has 0 or 1 hidden layer."),
        ("2M-2: Why do gradients vanish in deep sigmoid networks?",
         "Backpropagation multiplies one slope factor per layer; Sigmoid's slope is at most 0.25 (and nearly 0 for |z| ≥ 4), shrinking Layer-1 gradients exponentially as 0.25^L."),
        ("2M-3: Distinguish Xavier and He weight initialization.",
         "Xavier sets Var(W) = 1/n_in for Sigmoid/Tanh layers, whereas He sets Var(W) = 2/n_in to offset ReLU zeroing negative inputs."),
        ("2M-4: Why does Adam apply bias correction (1 − β₁ᵗ) and (1 − β₂ᵗ)?",
         "Starting m₀ = 0 and v₀ = 0 biases early moving averages toward zero; dividing by (1 − βᵗ) restores accurate magnitudes in early iterations."),
        ("Numerical 1: Calculate trainable parameters in a 20 → 64 → 32 → 3 dense network.",
         "(20×64 + 64) + (64×32 + 32) + (32×3 + 3) = 1,344 + 2,080 + 99 = 3,523 parameters."),
        ("Numerical 2: Eight sigmoid layers multiply slope by at most 0.25 each. Bound Layer-1 scaling.",
         "0.25⁸ = 1 / 65,536 ≈ 0.0000153."),
        ("Numerical 3: Perform 2 Momentum steps on L(w)=w² with w₀=2, v₀=0, η=0.1, β=0.9.",
         "Step 1: g = 4, v₁ = 4, w₁ = 2 − 0.4 = 1.60. Step 2: g = 3.2, v₂ = 3.6 + 3.2 = 6.8, w₂ = 1.60 − 0.68 = 0.92."),
        ("Numerical 4: Normalize [10, 20, 30] using BatchNorm with γ = 2, β = 1.",
         "μ = 20, σ² = 66.7, σ = 8.165 → x̂ = [−1.22, 0, +1.22] → y = 2x̂ + 1 = [−1.45, 1.00, 3.45]."),
        ("Numerical 5: Clip gradient g = [6, 8] to maximum norm c = 5.",
         "||g|| = √(36 + 64) = 10 > 5 → g_clipped = [6, 8] × (5 / 10) = [3.0, 4.0]."),
    ]

    toc_html = "".join(
        f'<a href="#sec{i+1}" class="toc-item"><span class="toc-n">{i+1}</span> {_html.escape(s["title"])}</a>'
        for i, s in enumerate(sections)
    )
    sec_html = ""
    for i, s in enumerate(sections, start=1):
        paras = "".join(f"<p>{_html.escape(p)}</p>" for p in s["body"])
        formula_html = f'<div class="formula-box"><strong>Key Equations:</strong> {_html.escape(s["formula"])}</div>' if s.get("formula") else ""
        tbl_html = ""
        if s.get("table"):
            t = s["table"]
            ths = "".join(f"<th>{_html.escape(str(h))}</th>" for h in t["headers"])
            trs = "".join("<tr>" + "".join(f"<td>{_html.escape(str(c))}</td>" for c in row) + "</tr>" for row in t["rows"])
            tbl_html = f'<table class="tbl"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>'
        diag_html = f'<div class="diag-box"><img src="{_uri(s["diagram"])}" alt="Diagram"/></div>' if s.get("diagram") else ""
        extra_diag_html = f'<div class="diag-box"><img src="{_uri(s["extra_diagram"])}" alt="Diagram 2"/></div>' if s.get("extra_diagram") else ""
        code_html = ""
        if s.get("code"):
            cd = s["code"]
            code_html = f'''
            <div class="code-card">
              <div class="code-hdr">{_html.escape(cd["title"])}</div>
              <pre>{_html.escape(cd["body"])}</pre>
              <div class="code-out"><strong>Verified Output:</strong> {_html.escape(cd["output"])}</div>
            </div>'''
        sec_html += f'''
        <section id="sec{i}" class="sec-card">
          <div class="sec-hdr">
            <span class="sec-badge">{_html.escape(s["badge"])}</span>
            <h2>{i}. {_html.escape(s["title"])}</h2>
          </div>
          {paras}
          {formula_html}{diag_html}{extra_diag_html}{tbl_html}{code_html}
        </section>'''

    qa_html = "".join(
        f'<div class="q-item"><div class="q-q">Q{qi}. {_html.escape(q)}</div><div class="q-a"><strong>Answer:</strong> {_html.escape(a)}</div></div>'
        for qi, (q, a) in enumerate(qa, start=1)
    )

    doc_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<style>
  @page {{ size: A4; margin: 17mm 14mm 17mm 14mm; }}
  * {{ box-sizing: border-box; font-family: Cambria, Georgia, serif; }}
  body {{ margin: 0; color: #1e293b; font-size: 10.3pt; line-height: 1.44; }}
  .hero {{ background: linear-gradient(135deg, #0f294a 0%, #0d7377 100%); color: #fff; padding: 16px 20px; border-radius: 10px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }}
  .hero h1 {{ margin: 2px 0 4px 0; font-size: 18.5pt; color: #fff; }}
  .hero .sub {{ color: #ccfbf1; font-size: 10.1pt; }}
  .hero .meta {{ color: #fde68a; font-size: 9.0pt; margin-top: 6px; font-weight: bold; }}
  .hero img.logo {{ height: 46px; background: #fff; padding: 4px 8px; border-radius: 6px; }}
  .toc-box {{ border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 10px 14px; background: #f8fafc; margin-bottom: 12px; }}
  .toc-title {{ font-size: 11.8pt; font-weight: bold; color: #0f294a; margin-bottom: 6px; border-bottom: 2px solid #0d7377; padding-bottom: 3px; }}
  .toc-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 5px 14px; }}
  .toc-item {{ text-decoration: none; color: #0f294a; font-size: 9.3pt; font-weight: bold; display: block; }}
  .toc-n {{ display: inline-block; width: 17px; height: 17px; line-height: 17px; text-align: center; background: #0d7377; color: #fff; border-radius: 50%; font-size: 8pt; margin-right: 4px; }}
  .sec-card {{ border: 1.4px solid #cbd5e1; border-radius: 9px; padding: 11px 14px; margin-bottom: 12px; }}
  .sec-hdr {{ display: flex; align-items: center; gap: 8px; border-bottom: 1.5px solid #e2e8f0; padding-bottom: 5px; margin-bottom: 8px; }}
  .sec-badge {{ background: #0f294a; color: #fff; font-size: 7.7pt; font-weight: bold; padding: 2px 8px; border-radius: 999px; }}
  .sec-hdr h2 {{ margin: 0; font-size: 12.2pt; color: #0f294a; }}
  p {{ margin: 0 0 6.5px 0; text-align: justify; }}
  .formula-box {{ background: #eef2ff; border-left: 4px solid #0369a1; padding: 6px 10px; border-radius: 5px; margin: 6px 0; color: #0f294a; font-size: 9.5pt; }}
  .diag-box {{ text-align: center; margin: 7px 0; border: 1.2px solid #cbd5e1; border-radius: 8px; padding: 5px; background: transparent; page-break-inside: avoid; }}
  .diag-box img {{ max-width: 96%; max-height: 205px; object-fit: contain; }}
  .tbl {{ width: 100%; border-collapse: collapse; margin: 7px 0; font-size: 9.1pt; page-break-inside: avoid; }}
  .tbl th {{ background: #0f294a; color: #fff; padding: 5px 7px; text-align: left; border: 1px solid #cbd5e1; }}
  .tbl td {{ padding: 5px 7px; border: 1px solid #cbd5e1; vertical-align: top; }}
  .tbl tr:nth-child(even) td {{ background: #f8fafc; }}
  .code-card {{ border: 1.5px solid #0d7377; border-radius: 8px; overflow: hidden; margin-top: 7px; page-break-inside: avoid; }}
  .code-hdr {{ background: #0f294a; color: #5eead4; font-weight: bold; padding: 5px 10px; font-size: 9.1pt; }}
  pre {{ margin: 0; padding: 8px 10px; background: #f8fafc; font-size: 8.5pt; line-height: 1.3; white-space: pre-wrap; color: #0f294a; }}
  .code-out {{ background: #dcfce7; padding: 5px 10px; border-top: 1px solid #cbd5e1; font-size: 8.7pt; color: #15803d; }}
  .qa-box {{ border: 1.5px solid #0f294a; border-radius: 9px; padding: 11px 14px; page-break-inside: avoid; }}
  .qa-title {{ font-size: 12.6pt; font-weight: bold; color: #c41414; margin-bottom: 8px; border-bottom: 2px solid #c41414; padding-bottom: 4px; }}
  .q-item {{ margin-bottom: 7px; padding-bottom: 6px; border-bottom: 1px dashed #cbd5e1; }}
  .q-q {{ font-weight: bold; color: #0f294a; }}
  .q-a {{ color: #15803d; margin-top: 2px; }}
</style></head><body>
  <div class="hero">
    <div>
      <div style="font-size:8.6pt;letter-spacing:1.2px;color:#5eead4;font-weight:bold;">SEML4212 • NEURAL NETWORKS &amp; DEEP LEARNING • MODULE 3 STUDY NOTES</div>
      <h1>Basics of Deep Learning — Study Notes</h1>
      <div class="sub">Deep Learning Basics, DNN Architecture, Vanishing &amp; Exploding Gradients &amp; Optimization Algorithms</div>
      <div class="meta">Prepared by: Mr. Rajkumar Sharma &nbsp;|&nbsp; School of Engineering, P P Savani University &nbsp;|&nbsp; 05 Hrs • 10% Weightage • CO2, CO3</div>
    </div>
    <img class="logo" src="{_uri(os.path.join(ROOT, 'soelogo.png'))}" alt="SOE"/>
  </div>
  <div class="toc-box">
    <div class="toc-title">Table of Contents (Clickable Navigation)</div>
    <div class="toc-grid">{toc_html}</div>
  </div>
  {sec_html}
  <div class="qa-box">
    <div class="qa-title">Examination Practice: Short Questions &amp; Worked Numericals</div>
    {qa_html}
  </div>
</body></html>"""

    html_p = os.path.join(TEMP_DIR, "_notes_nndl_m3.html")
    raw_pdf = os.path.join(TEMP_DIR, "_notes_nndl_m3_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(doc_html)

    chrome = _find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
         f"--print-to-pdf={raw_pdf}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    wm_path = prepare_faint_watermark(
        os.path.join(ROOT, "watermark.png"),
        os.path.join(TEMP_DIR, "watermark_notes_faint.png"),
        0.07,
    )
    cambria_ttf = r"C:\Windows\Fonts\cambria.ttf"
    use_ttf = os.path.exists(cambria_ttf)
    doc = fitz.open(raw_pdf)
    tot = len(doc)
    for pi, page in enumerate(doc, start=1):
        pw, ph = page.rect.width, page.rect.height
        if os.path.exists(wm_path):
            w_rect = fitz.Rect((pw - 260) / 2, (ph - 238) / 2, (pw + 260) / 2, (ph + 238) / 2)
            page.insert_image(w_rect, filename=wm_path, overlay=False)
        fn = "CambriaCustom" if use_ttf else "Times-Roman"
        ff = cambria_ttf if use_ttf else None
        page.draw_line(fitz.Point(36, 26), fitz.Point(pw - 36, 26), color=(0.80, 0.84, 0.88), width=0.6)
        page.insert_text(fitz.Point(36, 22), "SEML4212 – Neural Networks & Deep Learning", fontsize=8.0, fontname=fn, fontfile=ff, color=(0.06, 0.16, 0.29))
        page.insert_text(fitz.Point(pw - 135, 22), "Module 3 • Study Notes", fontsize=8.0, fontname=fn, fontfile=ff, color=(0.05, 0.45, 0.47))
        page.draw_line(fitz.Point(36, ph - 28), fitz.Point(pw - 36, ph - 28), color=(0.80, 0.84, 0.88), width=0.6)
        page.insert_text(fitz.Point(36, ph - 16), "RKS | School of Engineering, PPSU", fontsize=8.0, fontname=fn, fontfile=ff, color=(0.28, 0.33, 0.41))
        page.insert_text(fitz.Point(pw - 78, ph - 16), f"Page {pi} of {tot}", fontsize=8.0, fontname=fn, fontfile=ff, color=(0.06, 0.16, 0.29))
    os.makedirs(os.path.dirname(OUT_NOTES), exist_ok=True)
    doc.save(OUT_NOTES)
    doc.close()
    for p in (html_p, raw_pdf):
        if os.path.exists(p):
            os.remove(p)
    print(f"Saved NNDL MOD-03 Notes PDF ({tot} A4 pages) -> {OUT_NOTES}")


def main():
    svgs = generate_all(ROOT)
    build_slides(svgs)
    build_notes_pdf(svgs)


if __name__ == "__main__":
    main()
