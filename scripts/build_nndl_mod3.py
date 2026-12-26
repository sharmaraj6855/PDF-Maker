#!/usr/bin/env python3
"""
Builds complete SEML4212 Neural Networks & Deep Learning Module 3 (Deep Learning Basics):
  1. 32-slide Cardless, Open-Canvas, Transparent-3D-SVG PPTX adhering strictly to Rule 7 ->
       output/SEML4212_Neural_Networks_and_Deep_Learning/Lecture/Slides/MOD-03 - Deep Learning Basics - Slides.pptx
  2. Complete colorful A4 Study Notes PDF booklet with watermark, soelogo, TOC, transparent
     diagrams, tables, verified NumPy code, and Exam Q&A ->
       output/SEML4212_Neural_Networks_and_Deep_Learning/Lecture/PDFs/MOD-03 - Deep Learning Basics Notes.pdf
"""
from __future__ import annotations

import html as _html
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS = os.path.join(ROOT, "scripts")
sys.path.insert(0, SCRIPTS)

import pymupdf as fitz
from cardless_transparent_engine import CardlessDeck
from ds_engine_pptx import ACCENT_BLUE, GREEN_NODE, NAVY, TEAL
from ds_engine_notes import _find_chrome, _uri
from nndl_m3_svg_diagrams import generate_all as generate_nndl_m3_svgs
from pptx.dml.color import RGBColor

AMBER = RGBColor(180, 83, 9)
RED = RGBColor(196, 20, 20)

OUT_DIR = os.path.join(ROOT, "output", "SEML4212_Neural_Networks_and_Deep_Learning", "Lecture")
OUT_PPTX = os.path.join(OUT_DIR, "Slides", "MOD-03 - Deep Learning Basics - Slides.pptx")
OUT_NOTES = os.path.join(OUT_DIR, "PDFs", "MOD-03 - Deep Learning Basics Notes.pdf")
TEMP_DIR = os.path.join(ROOT, "temp")

NNDL_COURSE = "SEML4212 – Neural Networks & Deep Learning"


def build_slides(svgs: dict[str, str]):
    d = CardlessDeck(NNDL_COURSE, "SEML4212", "Module 3", OUT_PPTX, 32)

    # 1. Cover
    d.add_cover(
        "SEML4212  •  NEURAL NETWORKS & DEEP LEARNING",
        "Module 3: Deep Learning Basics",
        [("Deep Architecture, ", "teal"), ("Vanishing/Exploding Gradients ", "red"), ("& Optimizers (Adam/RMSProp)", "blue")],
        [
            ("Course & Level", "SEML4212 (NNDL)  |  B.Tech CSE (ML & AI)"),
            ("Duration & Weightage", "05 Theory Hours  •  10% Weightage  •  CO2, CO3"),
            ("Core Mastery", "Xavier/He Init, Residuals, Clipping, SGD, Momentum & Adam"),
        ],
        svgs["cover_nndl_m3_hero"],
        "Welcome to Module 3 of Neural Networks and Deep Learning! In Modules 1 and 2 we built single perceptrons and backprop on tiny networks; today we unlock why going DEEP works and how modern optimizers train 100+ layer networks cleanly.",
    )

    # 2. Roadmap
    d.add_roadmap(
        "Module 3 Roadmap: Deep Learning Basics", "MODULE 3 ROADMAP",
        [
            ("Part A: Deep Architecture (S3–S9)", "Shallow vs Deep Hierarchy, Depth vs Width, Xavier & He Initialization", "PartA"),
            ("Part B: Gradient Failures (S10–S16)", "Vanishing (0.25^L) vs Exploding Gradients, Clipping, Residuals & NumPy Demo", "PartB"),
            ("Part C: Modern Optimizers (S17–S27)", "SGD, Momentum, RMSProp, Adam Bias Fix, Schedules & Race Demo", "PartC"),
            ("Capstone: Apps & Exam Prep (S28–S32)", "Industry Uses, Master Formula Sheet, Viva Q&A & PyTorch Lab Bridge", "Cap"),
        ],
        "Walk students through all four stages of Module 3. Notice every slide flows cleanly on open canvas with transparent 3D diagrams.",
    )

    # =========================================================================
    # PART A: DEEP NEURAL NETWORK ARCHITECTURE (Slides 3-9)
    # =========================================================================
    # 3
    d.add_story_hero_slide(
        "Story Warm-Up: Car Factory vs One Worker", "PART A: DEEP ARCHITECTURE",
        "Real-Life Analogy: Specialization Across Sequential Layers",
        [
            ("Suppose you need to assemble 1,000 smartphones daily. Giving ONE super-genius every part in one room fails! Instead, an ", ""),
            ("assembly line splits the work into stages", "teal"),
            (": Stage 1 joins chips -> Stage 2 mounts screens -> Stage 3 tests software. A ", ""),
            ("Deep Neural Network works identically", "blue"),
            (" — early layers spot edges, middle layers spot eyes/wheels, and top layers recognize faces!", "green"),
        ],
        [
            ("Shallow (1–2 Layers)", [[("Must memorize raw pixel combos directly", "red")], [("Needs millions of hidden units!", "amber")]]),
            ("Deep (Many Layers)", [[("Composes simple features step-by-step", "teal")], [("Shares reusable concepts exponentially!", "green")]]),
            ("Key Engineering Win", [[("Higher accuracy with fewer total parameters", "blue")], [("Generalizes cleanly to unseen data", "violet")]]),
        ],
        notes="Start with the smartphone factory assembly line — students immediately grasp compositional feature reuse across hidden layers.",
        mark="PartA",
    )

    # 4
    d.add_split(
        "What Makes a Neural Network Deep?", "PART A: DEEP ARCHITECTURE",
        "Shallow vs Deep Structural View",
        [
            [("Deep Neural Network (DNN): ", "blue"), ("Any artificial neural network containing ", ""), ("2 or more hidden layers", "blue"), (" between Input x and Output y_hat.", "")],
            [("Hierarchical Representation: ", "teal"), ("Each layer applies an affine transform ", ""), ("z = W·a + b", "red"), (" followed by non-linear activation ", ""), ("a = g(z)", "green"), (".", "")],
            [("Why Non-Linearity Is Mandatory: ", "amber"), ("Stacking 50 linear layers collapses algebraically into ", ""), ("ONE single linear matrix!", "red")],
        ],
        "Universal Approximation vs Real Depth",
        [
            [("Shallow Theorem (Cybenko, 1989): ", "violet"), ("A single hidden layer CAN approximate any continuous function — ", ""), ("IF given exponentially wide neurons!", "red")],
            [("Depth Advantage: ", "green"), ("For parity, vision & language, a deep net of depth L uses O(L) neurons where shallow nets need O(2^L)!", "")],
            [("Modern Scale: ", "blue"), ("ResNet-152 uses 152 layers; GPT-style Transformers stack 96+ decoder blocks.", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL,
        notes="Clarify why stacking purely linear layers adds zero representational power and why real depth beats exponential width.",
    )

    # 5
    d.add_diagram_slide(
        "Hierarchical Feature Extraction in Deep Nets", "PART A: DEEP ARCHITECTURE",
        svgs["nndl_m3_shallow_vs_deep"],
        [("Layer-by-Layer Learning: ", "navy"), ("Raw pixels transform cleanly into ", ""), ("Edges (Layer 1)", "blue"), (" -> ", ""), ("Object Parts (Layer 2)", "teal"), (" -> ", ""), ("Semantic Objects (Layer 3)", "violet"), (" -> ", ""), ("Final Class Prediction", "green"), (".", "")],
        notes="Trace how mid-level features like circular arcs or wheels are reused across cars, bicycles, and clocks automatically.",
    )

    # 6
    d.add_split(
        "Depth vs Width: Capacity & Trade-Offs", "PART A: DEEP ARCHITECTURE",
        "Choosing Network Depth (L Layers)",
        [
            [("More Depth (Larger L): ", "blue"), ("Learns ", ""), ("abstract compositional rules", "teal"), (" (speech phonemes -> words -> intent).", "")],
            [("Parameter Efficiency: ", "green"), ("Needs far fewer weights per accuracy point than brute-force wide layers.", "")],
            [("Risk When Too Deep: ", "red"), ("Harder optimization — suffers ", ""), ("Vanishing / Exploding Gradients", "red"), (" without skips & good init!", "")],
        ],
        "Choosing Layer Width (n_l Neurons)",
        [
            [("More Width (More Neurons/Layer): ", "amber"), ("Captures ", ""), ("more distinct patterns simultaneously", "blue"), (" at the same level.", "")],
            [("Too Narrow Bottleneck: ", "red"), ("Crushes information early ('information bottleneck' loses subtle details).", "")],
            [("Best Practice: ", "green"), ("Start moderate width (128–512) + ReLU + BatchNorm, then scale depth carefully!", "")],
        ],
        l_accent=NAVY, r_accent=AMBER,
        notes="Students often ask 'should I add layers or neurons?'. Give them this exact practical rule of thumb.",
    )

    # 7
    d.add_quad_slide(
        "Four Core Components Inside a Deep Layer", "PART A: DEEP ARCHITECTURE",
        [
            ("1. Linear Transformation (W·x + b)", [
                [("Multiplies incoming tensor by ", ""), ("learnable weight matrix W", "blue"), (" and shifts by bias b.", "")],
                [("Params = ", "red"), ("(n_in × n_out) + n_out", "red"), (" per Dense layer.", "")],
            ]),
            ("2. Non-Linear Activation g(z)", [
                [("Applies ", ""), ("ReLU max(0, z)", "green"), (", GELU, or LeakyReLU element-wise.", "")],
                [("Breaks linearity so stacked layers curve decision boundaries!", "")],
            ]),
            ("3. Normalization (BatchNorm / LayerNorm)", [
                [("Re-centers activations to ", ""), ("mean 0, variance 1", "teal"), (" mid-network.", "")],
                [("Stabilizes training & lets you safely use ", ""), ("higher learning rates!", "green")],
            ]),
            ("4. Residual Shortcut (y = F(x) + x)", [
                [("Adds input x directly to layer output — ", ""), ("identity skip connection", "amber"), (".", "")],
                [("Prevents accuracy degradation even at ", ""), ("100+ hidden layers!", "blue")],
            ]),
        ],
        notes="Summarize the 4 modern building blocks students will implement inside PyTorch/Keras in Labs 4–10.",
    )

    # 8
    d.add_diagram_slide(
        "Weight Initialization: Xavier & He Rules", "PART A: WEIGHT INITIALIZATION",
        svgs["nndl_m3_init_norm"],
        [("Initialization Rule: ", "navy"), ("Never initialize all weights to 0 (symmetry trap!). Use ", ""), ("Xavier: Var(W) = 1 / n_in", "blue"), (" for Sigmoid/Tanh, and ", ""), ("He Init: Var(W) = 2 / n_in", "green"), (" for ReLU (compensates half-zero clipping!).", "")],
        notes="Explain WHY He initialization multiplies Xavier variance by 2: ReLU zeroes out half of negative activations, halving signal energy.",
    )

    # 9
    d.add_split(
        "Check Yourself: Architecture & Initialization", "PART A: QUICK CHECK",
        "Classroom Rapid-Fire Questions",
        [
            [("Q1: ", "red"), ("What happens if ALL weights W are initialized identically to 0.0?", "")],
            [("Q2: ", "blue"), ("Why does a 10-layer purely linear network behave identically to 1 layer?", "")],
            [("Q3: ", "teal"), ("Which initializer suits ReLU layers: Xavier or He? Give its formula.", "")],
        ],
        "Answers & Takeaways",
        [
            [("A1: ", "green"), ("Symmetry Problem! Every neuron computes the exact same gradient & learns identical features forever.", "")],
            [("A2: ", "blue"), ("Product of linear matrices W_10 ··· W_1·x = W_eff·x stays strictly linear!", "")],
            [("A3: ", "teal"), ("He (Kaiming) Init! ", ""), ("Var(W) = 2 / n_in", "red"), (" keeps variance stable across deep ReLU layers.", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=GREEN_NODE,
        notes="Pause 30 seconds for students to answer Q1–Q3 before revealing the right column.",
    )

    # =========================================================================
    # PART B: VANISHING & EXPLODING GRADIENTS (Slides 10-16)
    # =========================================================================
    # 10
    d.add_story_hero_slide(
        "Story Warm-Up: The Telephone Whisper Game", "PART B: GRADIENT INSTABILITY",
        "Real-Life Analogy: Signal Shrinking or Amplifying Along a Chain",
        [
            ("Imagine 12 students standing in a line. Student 12 whispers a message backward, and EVERY student multiplies the volume by ", ""),
            ("0.25 (quiet whisper)", "red"),
            (" — by Student 1, the message is ", ""),
            ("0.000006x softer (total silence = Vanishing Gradient)!", "red"),
            (" Or if everyone shouts ", ""),
            ("2x louder (Exploding Gradient)", "amber"),
            (", Student 1 hears a ", ""),
            ("4096x deafening roar (NaN crash)!", "blue"),
        ],
        [
            ("Backprop Chain Rule", [[("Multiplies local derivatives layer-by-layer", "blue")], [("L layers = product of L numbers!", "teal")]]),
            ("Ratio < 1 (e.g. 0.25)", [[("Shrinks exponentially → ", "red"), ("Vanishing", "red")], [("Early layers stop learning completely!", "")]]),
            ("Ratio > 1 (e.g. 2.0)", [[("Grows exponentially → ", "amber"), ("Exploding", "amber")], [("Weights jump to Infinity / NaN!", "red")]]),
        ],
        notes="Use the 12-person Telephone Whisper game — every student immediately sees why exponential multiplication makes deep training unstable.",
        mark="PartB",
    )

    # 11
    d.add_diagram_slide(
        "Vanishing Gradients in Sigmoid Deep Nets", "PART B: VANISHING GRADIENTS",
        svgs["nndl_m3_vanishing_grad"],
        [("Mathematical Root Cause: ", "red"), ("Sigmoid derivative σ'(z) = σ(z)(1−σ(z)) has a ", ""), ("maximum value of ONLY 0.25", "red"), (" (and near 0 when saturated!). Across 4+ layers, gradients shrink as ", ""), ("0.25^4 = 0.0039", "blue"), (" — fixed cleanly by ", ""), ("ReLU (derivative = 1.0)!", "green")],
        notes="Walk backwards from Loss L to Layer 1 showing why Sigmoid freezes early edge-detecting layers.",
    )

    # 12
    d.add_split(
        "Worked Numerical: Why Early Layers Freeze", "PART B: VANISHING GRADIENTS",
        "Chain Rule Trace (6-Layer Sigmoid)",
        [
            [("Chain Formula: ", "blue"), ("∂L/∂w1 = ∂L/∂a6 · σ'(z6)·w6 ··· σ'(z2)·w2 · ∂z1/∂w1", "")],
            [("Assume best-case z = 0: ", "teal"), ("σ'(0) = 0.25 at every layer, and initial weights ≈ 1.0.", "")],
            [("Layer 6 Gradient: ", "green"), ("~ 0.25 × grad_L (Learns normally!)", "")],
            [("Layer 1 Gradient: ", "red"), ("0.25^5 × grad_L = ", ""), ("0.00097 × grad_L!", "red")],
        ],
        "Symptoms Observed During Training",
        [
            [("1. Stalled Loss Early: ", "red"), ("Training accuracy plateaus quickly while early weights barely move.", "")],
            [("2. Dead Sigmoid Saturation: ", "amber"), ("If |z| > 4, σ'(z) ≈ 0.01 → gradient dies even faster (0.01^5 = 10^-10)!", "")],
            [("3. Classic RNN Failure: ", "blue"), ("Network forgets words spoken 15 steps earlier (motivating LSTM in Mod 5!).", "")],
        ],
        l_accent=RED, r_accent=NAVY,
        notes="Work through 0.25^5 = 0.00097 numerically on board so students see exact scale differences between Layer 6 and Layer 1.",
    )

    # 13
    d.add_split(
        "Exploding Gradients: Cliff Overshoot & NaN", "PART B: EXPLODING GRADIENTS",
        "How Gradients Explode Exponentially",
        [
            [("Large Weight Condition: ", "red"), ("When weights |w| > 1.5 and derivative isn't small (e.g., ReLU/Linear), backprop multiplies ", ""), ("(1.5)^10 = 57.6x", "red"), (" or ", ""), ("(3.0)^10 = 59,049x!", "red")],
            [("Loss Cliff Bounce: ", "amber"), ("Giant gradient step Δw = −η·g shoots weights straight off the loss valley into garbage regions!", "")],
            [("Classic Symptom: ", "blue"), ("Loss prints smoothly: 0.42 → 1.85 → 482.1 → ", ""), ("NaN (Not a Number)!", "red")],
        ],
        "Diagnostic Checks in Lab Logs",
        [
            [("Monitor Gradient Norm ||g||: ", "teal"), ("Sudden spikes > 100 signal impending instability.", "")],
            [("Check Weight Magnitudes: ", "blue"), ("Floating-point overflow (> 1e38 in float32) turns gradients to Inf / NaN.", "")],
            [("Especially Common In: ", "amber"), ("Deep MLPs without BatchNorm, poorly scaled inputs, & long RNNs!", "")],
        ],
        l_accent=AMBER, r_accent=RED,
        notes="Contrast Vanishing (frozen near zero) with Exploding (NaN crash) cleanly so students know how to diagnose both in TensorFlow/PyTorch.",
    )

    # 14
    d.add_diagram_slide(
        "Solutions: Gradient Clipping & Skip Connections", "PART B: FIXING GRADIENTS",
        svgs["nndl_m3_exploding_grad"],
        [("Two Powerful Fixes: ", "navy"), ("(1) ", ""), ("Gradient Clipping", "red"), (" shrinks oversized vectors g when ||g|| > threshold without changing direction; (2) ", ""), ("Residual Skip Connections (y = F(x) + x)", "blue"), (" add a direct ", ""), ("+1 identity highway", "green"), (" during backprop!", "")],
        notes="Emphasize that Gradient Clipping preserves gradient direction while capping step size, and ResNet +x guarantees ∂y/∂x never vanishes.",
    )

    # 15
    d.add_table_slide(
        "Complete Toolkit to Prevent Unstable Gradients", "PART B: BEST PRACTICES",
        [
            ["Solution Technique", "Targets Which Issue?", "How It Stabilizes Backprop"],
            ["ReLU / LeakyReLU / GELU", "Vanishing Gradients", "Constant derivative = 1.0 for z > 0 (no 0.25 decay!)"],
            ["He / Xavier Weight Init", "Both Vanishing & Exploding", "Balances layer input/output variance at start (Var = 2/n or 1/n)"],
            ["BatchNorm / LayerNorm", "Both Vanishing & Exploding", "Keeps activations centered near mean 0, std 1 before activation"],
            ["Residual Skip (y = F(x) + x)", "Vanishing in 50–100+ Layers", "Direct +1 identity derivative bypasses vanishing paths cleanly"],
            ["Gradient Norm Clipping", "Exploding Gradients (RNNs)", "Caps ||g|| <= max_norm (typically 1.0 or 5.0) before weight update"],
        ],
        [3.1, 2.7, 6.43],
        [("Practical Checklist: ", "green"), ("Using ", ""), ("He Init + ReLU + BatchNorm + Adam + Residual Skips", "teal"), (" solves 95% of gradient problems automatically in modern deep learning!", "")],
        notes="Keep this 5-row comparison handy — students should cite at least 3 of these 5 fixes in exam questions on vanishing gradients.",
        font_size=13.8,
    )

    # 16
    d.add_code(
        "Live Python: Sigmoid Decay vs ReLU+He Stability", "PART B: LIVE PYTHON DEMO",
        "grad_stability_demo.py  —  Interactive Layer Depth Backprop Test",
        [
            "import numpy as np",
            "",
            "rng = np.random.default_rng(7)",
            'L = int(input("Network depth L (e.g. 8): ") or 8)  # User depth!',
            "g_sig, g_relu = np.ones((1, 8)), np.ones((1, 8))",
            "",
            "for layer in range(L):",
            "    w_sig  = rng.normal(0, 0.4, (8, 8))",
            "    w_relu = rng.normal(0, np.sqrt(2 / 8), (8, 8))  # He Init!",
            "    g_sig  = (g_sig @ w_sig) * 0.25   # Sigmoid max deriv = 0.25",
            "    g_relu = (g_relu @ w_relu) * 1.0  # ReLU active deriv = 1.0",
            "",
            'print(f"Depth {L} | Sigmoid L1 norm: {np.linalg.norm(g_sig):.6f}")',
            'print(f"Depth {L} | ReLU+He L1 norm: {np.linalg.norm(g_relu):.4f}")',
        ],
        "Observed Behavior",
        [
            [("Interactive Depth: ", "blue"), ("Let students test L = 4, 8, 16 layers live and watch Sigmoid vanish!", "")],
            [("He + ReLU Stability: ", "green"), ("Variance ", ""), ("sqrt(2/n)", "green"), (" keeps Layer 1 gradient alive cleanly!", "")],
            [("Zero Freezing: ", "teal"), ("Clean signal flow across deep stacks.", "")],
        ],
        "Network depth L (e.g. 8): 8\nDepth 8 | Sigmoid L1 norm: 0.000094\nDepth 8 | ReLU+He L1 norm: 32.4323",
        code_pt=12.0,
        notes="Show real numbers comparing 0.000094 (Sigmoid L1 dead signal) vs active gradient propagation under He + ReLU.",
    )

    # =========================================================================
    # PART C: OPTIMIZATION ALGORITHMS (SGD, MOMENTUM, RMSPROP, ADAM) (S17-27)
    # =========================================================================
    # 17
    d.add_story_hero_slide(
        "Story Warm-Up: Rolling Ball in a Narrow Ravine", "PART C: OPTIMIZATION ALGORITHMS",
        "Real-Life Analogy: Blindfolded Steps vs Heavy Rolling Bowling Ball",
        [
            ("Imagine descending a steep, narrow canyon at night. A hiker taking tiny memoryless steps (", ""),
            ("Plain SGD", "red"),
            (") bounces left-wall to right-wall slowly. Now roll a ", ""),
            ("heavy bowling ball (Momentum)", "green"),
            (" — sideways wall bounces cancel out while forward downhill speed builds! Add smart ", ""),
            ("adaptive brakes per slope (RMSProp + Adam)", "blue"),
            (" and you reach the valley floor smoothly in record time!", ""),
        ],
        [
            ("Plain SGD", [[("Uses ONLY current gradient g_t", "red")], [("Oscillates in steep ravines!", "")]]),
            ("Momentum", [[("Remembers past velocity v_{t-1}", "amber")], [("Smooths zig-zags, speeds up!", "green")]]),
            ("RMSProp & Adam", [[("Scales learning rate PER weight", "blue")], [("Fast, automatic default optimizer!", "teal")]]),
        ],
        notes="This ravine analogy turns Momentum and Adam formulas from dry calculus into clear physical intuition.",
        mark="PartC",
    )

    # 18
    d.add_three_col_slide(
        "Gradient Descent Flavors: Batch, SGD, Mini-Batch", "PART C: SGD VARIANTS",
        [
            ("Batch GD (Full Dataset)", [
                [("Computes exact gradient over ", ""), ("ALL N samples", "blue"), (" before 1 step.", "")],
                [("Pros: ", "green"), ("Smooth exact descent.", "")],
                [("Cons: ", "red"), ("Too slow & blows GPU RAM when N = 1,000,000!", "")],
            ]),
            ("Stochastic GD (1 Sample)", [
                [("Updates weights after ", ""), ("EVERY single example", "amber"), (" (m = 1).", "")],
                [("Pros: ", "green"), ("Instant updates & noise escapes shallow local minima!", "")],
                [("Cons: ", "red"), ("Very noisy loss curve; wastes parallel GPU cores!", "")],
            ]),
            ("Mini-Batch SGD (Standard!)", [
                [("Updates on ", ""), ("small batches (B = 32, 64, 128)", "teal"), (" per step.", "")],
                [("Pros: ", "green"), ("Fast vectorized GPU math + smooth enough gradients!", "")],
                [("Default Choice: ", "blue"), ("Used in virtually ALL modern DL training!", "")],
            ]),
        ],
        notes="Clarify that in deep learning libraries, `torch.optim.SGD` actually performs Mini-Batch SGD whenever fed batched DataLoaders.",
    )

    # 19
    d.add_diagram_split_slide(
        "SGD with Momentum: Canceling Oscillations", "PART C: MOMENTUM",
        svgs["nndl_m3_sgd_vs_momentum"],
        "Velocity Accumulation Equations",
        [
            [("Velocity Update: ", "blue"), ("v_t = β · v_{t−1} + g_t", "red"), ("  (typical β = 0.9 remembers last ~10 steps!).", "")],
            [("Weight Update: ", "green"), ("θ_new = θ − η · v_t", "green")],
            [("Why Zig-Zags Disappear: ", "teal"), ("Alternating +y and −y slopes cancel inside v_t, while consistent downhill x-slopes add up!", "")],
            [("Bonus — Nesterov (NAG): ", "amber"), ("Looks ahead at θ − η·β·v_{t−1} before computing gradient for sharper braking!", "")],
        ],
        r_accent=GREEN_NODE,
        notes="Walk through v_t = beta * v_{t-1} + g_t step-by-step; point out β = 0.9 means 90% old velocity + new gradient.",
    )

    # 20
    d.add_split(
        "Adaptive Learning Rates & Why AdaGrad Stalls", "PART C: ADAPTIVE OPTIMIZERS",
        "Why One Global η Is Suboptimal",
        [
            [("Sparse vs Frequent Weights: ", "blue"), ("In NLP/Ads, rare words appear 5 times while common words appear 50,000 times!", "")],
            [("Fixed η Problem: ", "red"), ("A large η overshoots common features; a tiny η barely moves rare weights!", "")],
            [("Adaptive Idea: ", "teal"), ("Give ", ""), ("each parameter θ_i its own scaled step η / √G_{t,i}!", "green")],
        ],
        "AdaGrad (2011) & Its Fatal Flaw",
        [
            [("AdaGrad Rule: ", "amber"), ("G_t = G_{t−1} + g_t²  (accumulates ALL squared gradients since Epoch 0!).", "")],
            [("Parameter Update: ", "blue"), ("θ ← θ − (η / √(G_t + ε)) · g_t", "")],
            [("Fatal Flaw: ", "red"), ("G_t grows monotonically FOREVER → effective learning rate shrinks toward ", ""), ("ZERO too early!", "red")],
        ],
        l_accent=ACCENT_BLUE, r_accent=RED, framed=True,
        notes="Explain why AdaGrad works nicely for convex sparse tasks yet fails deep neural networks cleanly motivating RMSProp.",
    )

    # 21
    d.add_split(
        "RMSProp: Fixing AdaGrad with Moving Average", "PART C: RMSPROP",
        "Hinton's Exponential Decay Fix",
        [
            [("Core Change: ", "teal"), ("Instead of summing ALL past g² infinitely, keep a ", ""), ("moving window (EMA) of recent g²!", "green")],
            [("Squared Grad Avg: ", "blue"), ("s_t = ρ · s_{t−1} + (1 − ρ) · g_t²", "red"), ("   (default decay rate ρ = 0.9).", "")],
            [("Weight Update: ", "navy"), ("θ ← θ − (η / √(s_t + ε)) · g_t", "blue"), ("   (tiny ε = 10^-8 avoids divide-by-zero!).", "")],
        ],
        "Why RMSProp Excels in Deep Learning",
        [
            [("Never Dies Prematurely: ", "green"), ("Old large gradients fade away exponentially (0.9^k), keeping step sizes healthy even at Epoch 200!", "")],
            [("Tames Steep Directions: ", "amber"), ("Weights with huge recent gradients get smaller steps; flat directions get larger steps!", "")],
            [("Classic Strength: ", "teal"), ("Standard favorite for Recurrent Networks (RNNs / LSTMs) & Reinforcement Learning!", "")],
        ],
        l_accent=TEAL, r_accent=ACCENT_BLUE,
        notes="Highlight that changing full sum (AdaGrad) -> weighted moving average (RMSProp) prevents the learning rate from decaying to 0.",
    )

    # 22
    d.add_diagram_slide(
        "Adam Optimizer: Best of Both Worlds", "PART C: ADAM OPTIMIZER",
        svgs["nndl_m3_rmsprop_adam"],
        [("Adaptive Moment Estimation (Kingma & Ba, 2015): ", "navy"), ("Adam tracks BOTH ", ""), ("m_t (Momentum direction, β1=0.9)", "blue"), (" AND ", ""), ("v_t (RMSProp adaptive scale, β2=0.999)", "teal"), (", applies ", ""), ("Bias Correction m̂_t, v̂_t", "amber"), (" at early steps, and updates smoothly!", "")],
        notes="Walk left-to-right across the Adam flowchart: gradient g_t splits into 1st moment (velocity) and 2nd moment (variance), merges after bias correction.",
    )

    # 23
    d.add_split(
        "Worked Numerical: 1 Step of Momentum & Adam", "PART C: NUMERICAL TRACE",
        "Minimize L(θ) from θ_0 = 5.0, g_1 = 2.0",
        [
            [("Given: ", "navy"), ("θ_0 = 5.0,  g_1 = 2.0,  η = 0.1,  m_0 = 0,  v_0 = 0.", "")],
            [("1. SGD Step: ", "red"), ("θ_1 = 5.0 − 0.1(2.0) = ", ""), ("4.80", "red")],
            [("2. Momentum (β=0.9): ", "amber"), ("v_1 = 0.9(0) + 2.0 = 2.0 → θ_1 = 5.0 − 0.1(2.0) = 4.80 (next steps accelerate!).", "")],
            [("Why Bias Correction Matters at Step 1:", "teal"), (" Notice m_1 = 0.1(2.0) = 0.2 looks 10x too small without /(1−0.9)!", "")],
        ],
        "Adam Step 1 Trace (β1=0.9, β2=0.999)",
        [
            [("1st Moment: ", "blue"), ("m_1 = 0.9(0) + 0.1(2.0) = 0.2  →  ", ""), ("m̂_1 = 0.2 / (1 − 0.9) = 2.0", "blue")],
            [("2nd Moment: ", "teal"), ("v_1 = 0.999(0) + 0.001(4.0) = 0.004  →  ", ""), ("v̂_1 = 0.004 / (1 − 0.999) = 4.0", "teal")],
            [("Adam Step (ε≈0): ", "green"), ("θ_1 = 5.0 − 0.1 × (2.0 / √4.0) = 5.0 − 0.1(1.0) = ", ""), ("4.90!", "green")],
            [("Notice! ", "violet"), ("Regardless of raw gradient scale 2 vs 200, Adam starts with controlled step ~ ±η!", "")],
        ],
        l_accent=RED, r_accent=GREEN_NODE, size_pt=15.0,
        notes="This worked Step-1 calculation is gold for university exams — it explicitly demonstrates WHY m̂_1 = m_1 / (1 − β1^1) recovers 2.0 instead of 0.2!",
    )

    # 24
    d.add_diagram_slide(
        "Optimizer Convergence Race Over Training Epochs", "PART C: CONVERGENCE",
        svgs["nndl_m3_opt_compare"],
        [("Convergence Takeaway: ", "navy"), ("Plain SGD descends slowly with oscillations; ", ""), ("Momentum", "amber"), (" & ", ""), ("RMSProp", "blue"), (" accelerate sharply; ", ""), ("Adam", "green"), (" combines both advantages to hit low loss fastest with minimal tuning!", "")],
        notes="Point out that while Adam converges fastest at the start, tuned SGD+Momentum sometimes matches or slightly edges Adam on vision ResNets.",
    )

    # 25
    d.add_table_slide(
        "Master Optimizer Comparison Sheet", "PART C: OPTIMIZER SUMMARY",
        [
            ["Optimizer", "Memory / Moments", "Core Strengths", "When Preferred in Practice"],
            ["Mini-Batch SGD", "None (stateless)", "Simple, low RAM, strong test generalization", "Clean CNNs (ResNet) + LR Cosine Schedule"],
            ["SGD + Momentum", "v_t (1st moment)", "Damps valley zig-zags, fast downhill momentum", "Computer Vision & large supervised classification"],
            ["RMSProp", "s_t (2nd moment)", "Fixes AdaGrad shrinkage; handles noisy non-stationary slopes", "RNNs / LSTMs & Deep Q-Networks (RL)"],
            ["Adam (W)", "m_t + v_t + bias fix", "Fast convergence, works out-of-the-box on sparse/noisy grads", "Default choice for MLPs, Transformers & NLP/GANs"],
        ],
        [2.2, 2.3, 4.0, 3.73],
        [("Industry Rule of Thumb: ", "teal"), ("Always prototype first with ", ""), ("Adam (η = 3e−4 or 1e−3)", "green"), ("; switch to ", ""), ("AdamW", "blue"), (" (decoupled weight decay) for Transformers or ", ""), ("SGD+Momentum", "amber"), (" for large ImageNet CNNs!", "")],
        notes="Also mention AdamW briefly as the modern standard variant that decouples L2 weight decay cleanly from adaptive step scaling.",
        font_size=13.5,
    )

    # 26
    d.add_split(
        "Learning Rate Schedules & Warmup Tricks", "PART C: TRAINING STABILITY",
        "Why Learning Rate Should Decay Over Time",
        [
            [("Start Big, Finish Fine: ", "blue"), ("A large early η hops across flat plateaus quickly; near the minimum, a large η ", ""), ("bounces around the bowl!", "red")],
            [("1. Step Decay: ", "teal"), ("Multiply η by 0.1 every 30 epochs (classic ResNet schedule).", "")],
            [("2. Cosine Annealing: ", "green"), ("Smoothly follows cosine curve from η_max down to ~0 — avoids sudden jumps!", "")],
        ],
        "Learning Rate Warmup (Transformers)",
        [
            [("Cold-Start Danger: ", "red"), ("At Epoch 1, random weights give chaotic gradients — high η crashes attention layers!", "")],
            [("Warmup Solution: ", "green"), ("Start η near 0 and ", ""), ("ramp linearly up to η_max", "green"), (" over first 5% of training steps!", "")],
            [("Result: ", "amber"), ("Stable early variance + rapid mid-training descent + ultra-precise convergence!", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=AMBER,
        notes="Connecting Learning Rate Warmup + Cosine Decay explains how modern BERT/GPT and Vision models train smoothly.",
    )

    # 27
    d.add_code(
        "Live Python: SGD vs Adam on Elongated Valley", "PART C: LIVE PYTHON DEMO",
        "optimizer_race.py  —  Interactive Steps & LR Comparison",
        [
            "import numpy as np",
            "def grad(p): return np.array([p[0], 20.0 * p[1]])  # Steep y-valley",
            "",
            'steps = int(input("Iterations (e.g. 20): ") or 20)',
            'lr_a  = float(input("Adam LR (e.g. 0.25): ") or 0.25)',
            "p_sgd, p_adam = np.array([4.0, 1.0]), np.array([4.0, 1.0])",
            "m, v = np.zeros(2), np.zeros(2)",
            "",
            "for t in range(1, steps + 1):",
            "    p_sgd -= 0.05 * grad(p_sgd)             # Slow along flat x!",
            "    g = grad(p_adam)",
            "    m = 0.9 * m + 0.1 * g                   # Momentum term",
            "    v = 0.999 * v + 0.001 * (g ** 2)        # Adaptive RMSProp",
            "    mh, vh = m / (1 - 0.9**t), v / (1 - 0.999**t)",
            "    p_adam -= lr_a * mh / (np.sqrt(vh) + 1e-8)",
            "",
            'print(f"After {steps} steps | SGD={np.round(p_sgd, 3)} | Adam={np.round(p_adam, 3)}")',
        ],
        "Trace Insights",
        [
            [("Interactive Experiment: ", "blue"), ("Change ", ""), ("steps & lr_a", "teal"), (" to watch SGD vs Adam speed live!", "")],
            [("SGD Lag: ", "amber"), ("x stalls way back at 1.434 after 20 iterations!", "")],
            [("Adam Victory: ", "green"), ("Adaptive scaling shoots x all the way near 0 (−0.188) quickly!", "")],
        ],
        "Iterations: 20 | Adam LR: 0.25\nAfter 20 steps | SGD=[1.434 0.   ] | Adam=[-0.188  0.243]",
        code_pt=11.8,
        notes="Walk students through how adaptive division by sqrt(v_hat) speeds up the flat x-direction by 20x!",
    )

    # =========================================================================
    # CAPSTONE & EXAM REVISION (Slides 28-32)
    # =========================================================================
    # 28
    d.add_quad_slide(
        "Real-World Impact of Deep Learning Foundations", "CAPSTONE: INDUSTRY IMPACT",
        [
            ("1. Deep Vision (ResNets — 152+ Layers)", [
                [("Skip Connections + He Init + BatchNorm", "blue"), (" cracked the degradation barrier in ImageNet medical X-ray & autonomous perception!", "")],
            ]),
            ("2. Large Language Models (Transformers)", [
                [("LayerNorm + GELU + AdamW + Warmup Cosine", "teal"), (" stably optimize billions of parameters without vanishing/exploding loss!", "")],
            ]),
            ("3. Speech & Sequential AI", [
                [("Gradient Norm Clipping + RMSProp/Adam", "amber"), (" tame exploding gradients across 500-word audio/text sequences!", "")],
            ]),
            ("4. Financial & Fraud Scoring Pipelines", [
                [("Mini-Batch SGD/Adam trains compact tabular DNNs on ", ""), ("millions of UPI transactions", "green"), (" in minutes on GPU!", "")],
            ]),
        ],
        notes="Tie every Module 3 concept to a concrete real-world system graduates actually build in industry.",
        mark="Cap",
    )

    # 29
    d.add_table_slide(
        "Module 3 Master Formula Cheat Sheet", "CAPSTONE: FORMULA SHEET",
        [
            ["Concept", "Exact Mathematical Formula", "Critical Detail / Default"],
            ["Xavier Init (Tanh/Sig)", "Var(W) = 1 / n_in  (or 2 / (n_in + n_out))", "Prevents signal collapse in symmetric activations"],
            ["He Init (ReLU)", "Var(W) = 2 / n_in", "Doubles variance because ReLU zeroes half of inputs"],
            ["Residual Block", "y = F(x, W) + x  ⇒  ∂y/∂x = ∂F/∂x + I", "+1 identity term guarantees healthy backward flow"],
            ["SGD + Momentum", "v_t = β·v_{t−1} + g_t ;  θ ← θ − η·v_t", "Standard β = 0.9; damps narrow canyon oscillations"],
            ["RMSProp", "s_t = ρ·s_{t−1} + (1−ρ)·g_t² ;  θ ← θ − η·g_t/√(s_t+ε)", "Standard ρ = 0.9; fixes AdaGrad premature stall"],
            ["Adam (Bias-Corrected)", "m̂_t = m_t/(1−β₁^t), v̂_t = v_t/(1−β₂^t); θ ← θ − η·m̂_t/(√v̂_t+ε)", "β₁=0.9, β₂=0.999, ε=1e−8; default DL optimizer"],
        ],
        [2.6, 5.4, 4.23],
        [("Exam Must-Knows: ", "red"), ("Memorize ", ""), ("He (2/n) vs Xavier (1/n)", "green"), (", ", ""), ("0.25 Sigmoid decay", "red"), (", and ", ""), ("Adam bias-correction equations", "blue"), (" for full marks!", "")],
        notes="Quick-reference master table before practice questions and final closing.",
        font_size=13.2,
    )

    # 30
    d.add_split(
        "Exam & Viva Practice Questions (CO2 / CO3)", "CAPSTONE: EXAM PREP",
        "University Exam Questions",
        [
            [("Q1: ", "red"), ("Why do vanishing gradients happen with Sigmoid in a 10-layer network? How does ReLU fix it?", "")],
            [("Q2: ", "blue"), ("Differentiate Xavier and He initialization formulas and explain why He uses factor 2.", "")],
            [("Q3: ", "teal"), ("Compare Plain SGD, Momentum, RMSProp, and Adam on sparse vs noisy loss surfaces.", "")],
            [("Q4: ", "amber"), ("What is Gradient Clipping, and when do Residual Connections help most?", "")],
        ],
        "Concise Answer Keys",
        [
            [("A1: ", "green"), ("Max Sigmoid deriv is 0.25 → 0.25^10 ≈ 10^-6 freezes early layers. ReLU has deriv = 1.0 for z > 0!", "")],
            [("A2: ", "blue"), ("Xavier = 1/n_in; He = 2/n_in (doubles variance to offset ReLU zeroing negative half of activations).", "")],
            [("A3: ", "teal"), ("Momentum builds velocity across zig-zags; RMSProp adapts per-weight scale via EMA(g²); Adam combines both + bias fix!", "")],
            [("A4: ", "violet"), ("Clipping caps ||g|| to stop NaN spikes; Residuals y=F(x)+x provide +1 highway for 50–150+ layer nets.", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=GREEN_NODE, size_pt=14.8,
        notes="Test students orally with Q1–Q4 — these cover the exact 3–7 mark theory questions in ESE.",
    )

    # 31
    d.add_split(
        "Bridge to Lab Practicals (PyTorch & Keras)", "CAPSTONE: LAB BRIDGE",
        "Writing Module 3 in PyTorch",
        [
            [("He Init Built-In: ", "blue"), ("nn.init.kaiming_normal_(layer.weight, nonlinearity='relu')", "")],
            [("Clip Exploding Grads: ", "red"), ("torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)", "")],
            [("Pick Optimizer in 1 Line: ", "green"), ("opt = torch.optim.Adam(model.parameters(), lr=1e-3)", "")],
        ],
        "Writing Module 3 in TensorFlow / Keras",
        [
            [("He Init Layer Param: ", "teal"), ("Dense(128, activation='relu', kernel_initializer='he_normal')", "")],
            [("Gradient Clipping: ", "amber"), ("tf.keras.optimizers.Adam(learning_rate=1e-3, clipnorm=1.0)", "")],
            [("Next Module Preview: ", "violet"), ("Module 4 scales these exact layers & Adam into Spatial CNNs!", "")],
        ],
        l_accent=NAVY, r_accent=TEAL, size_pt=15.0,
        notes="Show students how 1-line hyperparameters in PyTorch and TensorFlow correspond directly to every equation learned in Module 3.",
    )

    # 32
    d.add_thank_you(
        "MODULE 3 COMPLETE",
        "Next Module: Convolutional Neural Networks — CNNs (Module 4)",
        notes="Thank students and preview Module 4 (Convolutional Neural Networks for image vision).",
    )

    d.save()


def build_notes_pdf(svgs: dict[str, str]):
    os.makedirs(os.path.dirname(OUT_NOTES), exist_ok=True)
    soelogo = _uri(os.path.join(ROOT, "soelogo.png"))
    wm_uri = _uri(os.path.join(ROOT, "watermark.png"))

    sections = [
        {
            "badge": "Part A", "title": "Deep Neural Network Architecture & Initialization",
            "bullets": [
                '<span class="kb">Deep Neural Network (DNN):</span> Stacks 2 or more hidden layers with non-linear activations (ReLU, GELU) to learn hierarchical features: Edges -> Object Parts -> Concepts.',
                '<span class="kw">Why Non-Linearity Matters:</span> Stacking purely linear layers collapses into a single linear matrix multiplication without extra expressive power.',
                '<span class="kg">Depth vs Width:</span> Deep networks reuse compositional features exponentially, achieving higher accuracy with far fewer parameters than giant shallow networks.',
                '<span class="kw">Weight Initialization:</span> Never initialize weights to 0 (symmetry failure). Use <span class="kb">Xavier: Var(W) = 1/n_in</span> (Tanh/Sigmoid) and <span class="kg">He Init: Var(W) = 2/n_in</span> (ReLU).',
            ],
            "analogy": "Smartphone assembly line vs one solo worker: breaking complex perception into specialized sequential stages accelerates learning and boosts accuracy.",
            "diagram": svgs["nndl_m3_shallow_vs_deep"],
        },
        {
            "badge": "Part B", "title": "Vanishing & Exploding Gradients + Remedies",
            "bullets": [
                '<span class="kw">Vanishing Gradients:</span> Sigmoid derivative peaks at <span class="kw">0.25</span>; multiplying across L hidden layers yields <span class="kb">0.25^L -> 0</span>, freezing early edge-detecting layers.',
                '<span class="kw">Exploding Gradients:</span> Weights |w| > 1 multiply exponentially during backprop, shooting updates off steep cliffs into <span class="kw">NaN</span>.',
                '<span class="kg">Fixes:</span> Use <span class="kb">ReLU</span> (derivative = 1.0), <span class="kb">He Init</span>, <span class="kb">BatchNorm/LayerNorm</span>, <span class="kg">Residual Skip Connections (y = F(x) + x)</span>, and <span class="kw">Gradient Norm Clipping</span>.',
            ],
            "diagram": svgs["nndl_m3_vanishing_grad"],
            "code": {
                "title": "Verified NumPy: Sigmoid Gradient Collapse vs ReLU+He",
                "body": (
                    "import numpy as np\n"
                    "rng = np.random.default_rng(7)\n"
                    "g_sig, g_relu = np.ones((1, 8)), np.ones((1, 8))\n"
                    "for _ in range(8):\n"
                    "    g_sig = (g_sig @ rng.normal(0, 0.4, (8, 8))) * 0.25\n"
                    "    g_relu = (g_relu @ rng.normal(0, np.sqrt(2/8), (8, 8))) * 1.0\n"
                    "print('Sigmoid L1 norm:', round(float(np.linalg.norm(g_sig)), 6))\n"
                    "print('ReLU+He L1 norm:', round(float(np.linalg.norm(g_relu)), 4))"
                ),
                "output": "Sigmoid L1 grad norm: 9.4e-05  |  ReLU+He L1 grad norm: 32.4323",
            },
        },
        {
            "badge": "Part C", "title": "Optimization Algorithms: SGD, Momentum, RMSProp & Adam",
            "bullets": [
                '<span class="kb">Mini-Batch SGD:</span> Updates weights on batches B = 32..128 for GPU efficiency, though plain SGD still zig-zags across narrow ravines.',
                '<span class="kg">SGD + Momentum:</span> Accumulates velocity <span class="kw">v_t = beta * v_{t-1} + g_t</span> (beta = 0.9), canceling vertical oscillations and racing smoothly downhill.',
                '<span class="kb">RMSProp:</span> Fixes AdaGrad premature stopping using moving average of squared gradients <span class="kw">s_t = rho * s_{t-1} + (1 - rho) * g_t^2</span>.',
                '<span class="kg">Adam:</span> Combines First Moment (Momentum) + Second Moment (RMSProp) + Bias Correction (<span class="kb">m_hat, v_hat</span>) for rapid default convergence.',
            ],
            "formula": "Adam: m_t = 0.9 m + 0.1 g | v_t = 0.999 v + 0.001 g^2 | theta_new = theta - eta * m_hat / (sqrt(v_hat) + 1e-8)",
            "diagram": svgs["nndl_m3_rmsprop_adam"],
            "table": {
                "headers": ["Optimizer", "Moments", "Key Hyperparams", "Best Use Case"],
                "rows": [
                    ["Mini-Batch SGD", "None", "eta, batch size", "Clean baseline & ResNets + Cosine LR"],
                    ["SGD + Momentum", "v_t (1st)", "beta = 0.9", "Large CNN vision tasks"],
                    ["RMSProp", "s_t (2nd)", "rho = 0.9, eps = 1e-8", "RNNs / LSTMs & Reinforcement Learning"],
                    ["Adam / AdamW", "m_t + v_t", "beta1=0.9, beta2=0.999", "Default for MLPs, NLP & Transformers"],
                ],
            },
        },
    ]

    quiz = [
        ("Why does Sigmoid suffer from vanishing gradients in deep nets?", "Because its maximum derivative is only 0.25, causing 0.25^L exponential shrinkage across L backprop layers."),
        ("Why is He initialization Var(W) = 2 / n_in double Xavier initialization?", "ReLU zeroes out negative pre-activations (roughly half the distribution), so doubling variance maintains unit signal energy."),
        ("How does Momentum improve plain SGD on steep ravine contours?", "Moving-average velocity cancels alternating positive/negative wall gradients while accumulating consistent downhill progress."),
        ("Why does Adam compute m_hat and v_hat bias-corrected moments?", "Because m_0 and v_0 start at 0, early updates are heavily biased toward zero unless divided by (1 - beta^t)."),
    ]

    toc_html = "".join(
        f'<a href="#sec{i+1}" class="toc-item"><span class="toc-n">{i+1}</span> {_html.escape(s["title"])}</a>'
        for i, s in enumerate(sections)
    ) + '<a href="#quiz" class="toc-item"><span class="toc-n">Q</span> Exam &amp; Viva Questions</a>'

    sec_blocks = []
    for i, s in enumerate(sections, 1):
        b_items = "".join(f"<li>{item}</li>" for item in s.get("bullets", []))
        analogy_html = f'<div class="analogy"><strong>Real-Life Analogy:</strong> {_html.escape(s["analogy"])}</div>' if s.get("analogy") else ""
        formula_html = f'<div class="formula-box"><strong>Key Formulas:</strong> {_html.escape(s["formula"])}</div>' if s.get("formula") else ""
        tbl_html = ""
        if s.get("table"):
            t = s["table"]
            ths = "".join(f"<th>{_html.escape(str(h))}</th>" for h in t["headers"])
            trs = "".join("<tr>" + "".join(f"<td>{_html.escape(str(c))}</td>" for c in row) + "</tr>" for row in t["rows"])
            tbl_html = f'<table class="tbl"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>'
        diag_html = f'<div class="diag-box"><img src="{_uri(s["diagram"])}" alt="Diagram"/></div>' if s.get("diagram") else ""
        code_html = ""
        if s.get("code"):
            cd = s["code"]
            code_html = f'''
            <div class="code-card">
              <div class="code-hdr">{_html.escape(cd["title"])}</div>
              <pre>{_html.escape(cd["body"])}</pre>
              <div class="code-out"><strong>Verified Output:</strong> {_html.escape(cd["output"])}</div>
            </div>'''
        sec_blocks.append(f'''
        <section id="sec{i}" class="sec-card">
          <div class="sec-hdr">
            <span class="sec-badge">{_html.escape(s["badge"])}</span>
            <h2>{i}. {_html.escape(s["title"])}</h2>
          </div>
          <ul class="bul">{b_items}</ul>
          {formula_html}{analogy_html}{diag_html}{tbl_html}{code_html}
        </section>''')

    quiz_items = "".join(
        f'<div class="q-item"><div class="q-q">Q{qi}. {_html.escape(q)}</div><div class="q-a"><strong>Ans:</strong> {_html.escape(a)}</div></div>'
        for qi, (q, a) in enumerate(quiz, 1)
    )

    doc_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<title>SEML4212 Module 3 - Deep Learning Basics Notes</title>
<style>
  @page {{ size: A4 portrait; margin: 13mm 13mm 16mm 13mm; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: 'Cambria', Georgia, serif; color: #0f172a; font-size: 9.7pt; line-height: 1.45; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
  .wm-bg {{ position: fixed; top: 32%; left: 20%; width: 60%; opacity: 0.06; z-index: -1; pointer-events: none; }}
  .hero {{ background: linear-gradient(135deg, #0f294a 0%, #0369a1 58%, #0d7377 100%); color: #fff; border-radius: 12px; padding: 14px 18px; margin-bottom: 11px; }}
  .hero-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }}
  .uni-pill {{ background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.35); padding: 2px 10px; border-radius: 999px; font-size: 8.2pt; font-weight: 700; }}
  .wt-pill {{ background: #fde68a; color: #0f294a; padding: 2px 10px; border-radius: 999px; font-size: 8.2pt; font-weight: 800; }}
  .hero h1 {{ margin: 0 0 3px; font-size: 17.5pt; line-height: 1.18; }}
  .hero p {{ margin: 0; font-size: 9.6pt; color: #e0f2fe; }}
  .meta-bar {{ display: flex; justify-content: space-between; align-items: center; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 6px 12px; margin-bottom: 10px; font-size: 8.8pt; }}
  .meta-bar img {{ height: 24px; }}
  .toc-box {{ background: #eff6ff; border: 1.2px solid #0284c7; border-radius: 10px; padding: 9px 13px; margin-bottom: 12px; }}
  .toc-title {{ font-weight: 800; color: #0f294a; font-size: 10.5pt; margin-bottom: 5px; }}
  .toc-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 4px 14px; }}
  .toc-item {{ text-decoration: none; color: #0f294a; font-size: 9pt; display: flex; align-items: center; gap: 6px; }}
  .toc-n {{ background: #0f294a; color: #fff; font-weight: 700; font-size: 7.5pt; padding: 1px 6px; border-radius: 99px; }}
  .sec-card {{ background: #ffffff; border: 1.2px solid #cbd5e1; border-top: 3.5px solid #0d7377; border-radius: 10px; padding: 10px 13px; margin-bottom: 10px; }}
  .sec-hdr {{ display: flex; align-items: center; gap: 8px; margin-bottom: 5px; page-break-after: avoid; }}
  .sec-badge {{ background: #e0f2fe; color: #0369a1; border: 1px solid #7dd3fc; border-radius: 99px; padding: 1px 8px; font-size: 7.8pt; font-weight: 700; text-transform: uppercase; }}
  .sec-hdr h2 {{ margin: 0; font-size: 12pt; color: #0f294a; }}
  ul.bul {{ margin: 4px 0 6px 18px; padding: 0; }}
  ul.bul li {{ margin-bottom: 3.5px; }}
  .kw {{ color: #c41414; font-weight: 700; }}
  .kb {{ color: #0369a1; font-weight: 700; }}
  .kg {{ color: #15803d; font-weight: 700; }}
  .analogy {{ background: #fef3c7; border-left: 4px solid #b45309; padding: 6px 10px; border-radius: 6px; font-size: 9.2pt; margin: 6px 0; page-break-inside: avoid; }}
  .formula-box {{ background: #eff6ff; border-left: 4px solid #0369a1; padding: 6px 10px; border-radius: 6px; font-size: 9.2pt; margin: 6px 0; page-break-inside: avoid; }}
  .diag-box {{ text-align: center; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 6px; margin: 6px 0; page-break-inside: avoid; }}
  .diag-box img {{ max-width: 100%; max-height: 225px; }}
  .tbl {{ width: 100%; border-collapse: collapse; margin: 6px 0; font-size: 8.8pt; page-break-inside: avoid; }}
  .tbl th {{ background: #0f294a; color: #fff; padding: 5px 7px; text-align: left; border: 1px solid #0f294a; }}
  .tbl td {{ padding: 4px 7px; border: 1px solid #cbd5e1; }}
  .tbl tr:nth-child(even) td {{ background: #f8fafc; }}
  .code-card {{ background: #0f1f38; color: #e2e8f0; border: 1.5px solid #0d9488; border-radius: 8px; margin: 6px 0; overflow: hidden; page-break-inside: avoid; }}
  .code-hdr {{ background: #16325c; color: #7dd3fc; padding: 4px 10px; font-size: 8.4pt; font-weight: 700; border-bottom: 1px solid #38bdf8; }}
  .code-card pre {{ margin: 0; padding: 7px 10px; font-family: 'Cambria', monospace; font-size: 8.4pt; line-height: 1.35; white-space: pre-wrap; }}
  .code-out {{ background: #134e4a; color: #ccfbf1; padding: 4px 10px; font-size: 8.3pt; border-top: 1px solid #0d9488; }}
  .quiz-card {{ background: #f0fdf4; border: 1.3px solid #15803d; border-radius: 10px; padding: 10px 13px; page-break-inside: avoid; }}
  .quiz-card h2 {{ margin: 0 0 6px; color: #15803d; font-size: 12pt; }}
  .q-item {{ background: #ffffff; border: 1px solid #bbf7d0; border-radius: 6px; padding: 5px 9px; margin-bottom: 5px; font-size: 9pt; }}
  .q-q {{ font-weight: 700; color: #0f294a; }}
</style></head><body>
  <img src="{wm_uri}" class="wm-bg" alt=""/>
  <div class="hero">
    <div class="hero-top">
      <span class="uni-pill">P. P. SAVANI UNIVERSITY • SEML4212 NEURAL NETWORKS &amp; DEEP LEARNING</span>
      <span class="wt-pill">Module 3 • 05 Hrs | 10% Weightage | CO2, CO3</span>
    </div>
    <h1>Module 3: Deep Learning Basics</h1>
    <p>Deep Architectures, Xavier/He Init, Vanishing &amp; Exploding Gradients, Clipping, Residuals &amp; Optimizers (SGD, Momentum, RMSProp, Adam)</p>
  </div>
  <div class="meta-bar">
    <span><strong>Presented by:</strong> Mr. Rajkumar Sharma (RKS) &nbsp;|&nbsp; <strong>CSE (ML &amp; AI)</strong> &nbsp;|&nbsp; Goodfellow et al., Chollet</span>
    <img src="{soelogo}" alt="PPSU SOE"/>
  </div>
  <div class="toc-box">
    <div class="toc-title">Table of Contents (Quick Navigation)</div>
    <div class="toc-grid">{toc_html}</div>
  </div>
  {''.join(sec_blocks)}
  <section id="quiz" class="quiz-card">
    <h2>Quick Revision &amp; Exam Viva Questions</h2>
    {quiz_items}
  </section>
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

    doc = fitz.open(raw_pdf)
    tot = len(doc)
    for pi, page in enumerate(doc, 1):
        rect = page.rect
        page.draw_line((36, rect.height - 28), (rect.width - 36, rect.height - 28), color=(0.8, 0.84, 0.88), width=0.7)
        page.insert_text((36, rect.height - 15),
                         "School of Engineering, P P Savani University  |  SEML4212 – Neural Networks & Deep Learning (Module 3)  |  RKS",
                         fontsize=8.2, color=(0.28, 0.33, 0.41))
        page.insert_text((rect.width - 92, rect.height - 15), f"Page {pi} of {tot}", fontsize=8.2, color=(0.06, 0.16, 0.29))
    doc.save(OUT_NOTES)
    doc.close()
    for p in (html_p, raw_pdf):
        if os.path.exists(p):
            os.remove(p)
    print(f"Saved NNDL MOD-03 Notes PDF ({tot} A4 pages) -> {OUT_NOTES}")


def main():
    svgs = generate_nndl_m3_svgs(ROOT)
    build_slides(svgs)
    build_notes_pdf(svgs)


if __name__ == "__main__":
    main()
