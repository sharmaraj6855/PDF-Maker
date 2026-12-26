"""
SEML4212 Practical 1: Python & Deep Learning Frameworks Setup Using Kaggle
Generates an academic 16:9 PowerPoint presentation matching GEMINI.md and SECE4221 Practical standards.
Output: output/Practical/SEML4212_NeuralNetwork/Slides/PRAC-01 - Python & Deep Learning Frameworks Setup Using Kaggle - Slides.pptx
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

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
    HL_DARK_BLUE,
    HL_DARK_GREEN,
    HL_DARK_RED,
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

COURSE_LABEL = "SEML4212 – Neural Networks & Deep Learning"


def build_presentation():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    soelogo_path = os.path.join(root, "soelogo.png")
    watermark_src = os.path.join(root, "watermark.png")
    watermark_faint = prepare_faint_watermark(watermark_src, os.path.join(root, "temp", "watermark_faint.png"), 0.08)

    out_dir = os.path.join(root, "output", "SEML4212_Neural_Networks_and_Deep_Learning", "Practical", "Slides")
    os.makedirs(out_dir, exist_ok=True)
    out_pptx = os.path.join(out_dir, "PRAC-01 - Python & Deep Learning Frameworks Setup Using Kaggle - Slides.pptx")

    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    set_theme_and_masters_cambria(prs)
    blank_layout = prs.slide_layouts[6]

    TOTAL_SLIDES = 14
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
                footer_tag="Practical 1", course_label=COURSE_LABEL,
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
                ("Practical 1: Python & DL Frameworks Setup Using Kaggle", 33, True, NAVY),
            ]},
            {"space_after": 6, "runs": [
                ("Cloud Jupyter Setup, ", 21.5, False, TEAL),
                ("TensorFlow & PyTorch Tensors", 21.5, True, HL_RED),
                (" + ", 21.5, False, TEAL),
                ("GPU Accelerator Check", 21.5, True, HL_BLUE),
            ]},
        ],
        margin_in=0.0,
    )

    info_cards = [
        ("Syllabus Ref", "SEML4212  •  Practical 01 (CO4, 2 Hrs)"),
        ("Core Frameworks", "Python 3, TensorFlow & PyTorch"),
        ("Lab Platform", "Kaggle Notebooks (No Local Install)"),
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
    add_notes(s0, "Welcome to SEML4212 Practical 1: students set up a zero-install Deep Learning workflow on Kaggle using TensorFlow, PyTorch, and optional GPUs.")

    # =========================================================================
    # SLIDE 2: LAB ROADMAP & CONTENTS
    # =========================================================================
    sl = next_slide("Practical 1 Lab Roadmap & Contents", "PRACTICAL 1 ROADMAP", mark_section="TOC")
    toc_items = [
        ("Kaggle Setup & Notebook UI (Slides 3–5)", "Objective, Steps 1–2 account/notebook creation & Step 3 UI controls", NAVY, LIGHT_BLUE_BG, None),
        ("Environment & GPU Check (Slides 6–7)", "Steps 4–5 Python & DL imports, !pip tip & Step 6 CUDA/GPU detection", TEAL, LIGHT_TEAL_BG, "EnvCheck"),
        ("Tensors & TensorFlow (Slides 8–9)", "Tensor ranks, Step 7 1D constants & Step 8 element-wise TF arithmetic", ACCENT_BLUE, LIGHT_BLUE_BG, "TensorFlow"),
        ("PyTorch, Matrices & Contrast (Slides 10–12)", "Steps 10–11 PyTorch ops, Steps 9 & 12 2D matrices & TF vs PyTorch table", GREEN_NODE, LIGHT_GREEN_BG, "PyTorch"),
        ("Save, Submit & Closing (Slides 13–14)", "Steps 14–15 Save Version, Notebook URL, LMS PDF submission & viva Q&A", RGBColor(180, 83, 9), LIGHT_AMBER_BG, "Submission"),
    ]
    coords = [(0.55, 1.38, 6.00, 1.65), (6.78, 1.38, 6.00, 1.65), (0.55, 3.22, 6.00, 1.65), (6.78, 3.22, 6.00, 1.65), (0.55, 5.06, 12.23, 1.70)]
    toc_cards = []
    for (ctitle, cdesc, cbdr, cfill, key), (cx, cy, cw, ch) in zip(toc_items, coords):
        c = add_card(sl, cx, cy, cw, ch, fill=cfill, border=cbdr, border_pt=1.35)
        add_text_box(sl, cx + 0.20, cy + 0.14, cw - 0.40, ch - 0.24, [(ctitle, 20.5, True, cbdr, 6), (cdesc, 17.0, False, CHARCOAL, 0)], margin_in=0.0)
        if key:
            toc_cards.append((c, key))
    add_notes(sl, "Outline how Practical 1 flows from creating a Kaggle cloud notebook to verifying GPUs, running tensors in both TensorFlow and PyTorch, and exporting for LMS submission.")

    # =========================================================================
    # SLIDE 3: PRACTICAL OBJECTIVE & KAGGLE LAB GUIDELINES
    # =========================================================================
    sl = next_slide("Practical Objective & Kaggle Lab Guidelines", "OBJECTIVE & SETUP")
    add_card(sl, 0.55, 1.38, 6.35, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.95, 0.40, [("Why Kaggle for Deep Learning Lab:", 20.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 5.95, 4.65, [
        {"runs": [("Zero Local Setup: ", 18, True, HL_RED), ("No local ", 18, False, CHARCOAL), ("Python, Anaconda, VS Code, or GPU", 18, True, HL_BLUE), (" needed.", 18, False, CHARCOAL)]},
        {"runs": [("Pre-Installed Stack: ", 18, True, HL_TEAL), ("Cloud Jupyter with ", 18, False, CHARCOAL), ("NumPy, TensorFlow & PyTorch", 18, True, HL_TEAL), (" ready out of the box.", 18, False, CHARCOAL)]},
        {"runs": [("Dual Cell Format: ", 18, True, HL_GREEN), ("Supports ", 18, False, CHARCOAL), ("Python code cells", 18, True, HL_GREEN), (" and clean ", 18, False, CHARCOAL), ("Markdown cells", 18, True, HL_VIOLET), (".", 18, False, CHARCOAL)]},
        {"runs": [("Free GPU Quota: ", 18, True, NAVY), ("Optional cloud GPU acceleration via Settings → Accelerator.", 18, False, CHARCOAL)]},
    ], size_pt=18, space_after=12)

    add_card(sl, 7.15, 1.38, 5.63, 2.75, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.35, 1.48, 5.23, 0.38, [("Practical Objective (CO4):", 20.0, True, NAVY, 0)], margin_in=0.0)
    add_text_box(sl, 7.35, 1.98, 5.23, 2.05, [{
        "space_after": 0,
        "runs": [
            ("Set up Python on ", 17.5, False, CHARCOAL),
            ("Kaggle", 17.5, True, HL_BLUE),
            (", configure ", 17.5, False, CHARCOAL),
            ("TensorFlow & PyTorch", 17.5, True, HL_TEAL),
            (", execute basic ", 17.5, False, CHARCOAL),
            ("tensor operations", 17.5, True, HL_GREEN),
            (", and verify ", 17.5, False, CHARCOAL),
            ("GPU availability", 17.5, True, HL_RED),
            (" without local software.", 17.5, False, CHARCOAL),
        ],
    }], margin_in=0.0)

    add_card(sl, 7.15, 4.30, 5.63, 2.48, fill=LIGHT_AMBER_BG, border=RGBColor(180, 83, 9), border_pt=1.35)
    add_text_box(sl, 7.35, 4.40, 5.23, 0.38, [("Official Portal & Syllabus Mapping:", 19.5, True, RGBColor(180, 83, 9), 0)], margin_in=0.0)
    add_bullet_list(sl, 7.35, 4.86, 5.23, 1.80, [
        {"runs": [("Website: ", 17.5, True, NAVY), ("https://www.kaggle.com/", 17.5, True, HL_BLUE)]},
        {"runs": [("Syllabus Link: ", 17.5, True, HL_TEAL), ("SEML4212 Practical 01 (2 Hrs) → CO4", 17.5, True, HL_GREEN), (".", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=8)
    add_notes(sl, "Reassure students who only have lightweight laptops: Kaggle runs everything inside a browser with Python, TensorFlow, PyTorch, and GPU quota included.")

    # =========================================================================
    # SLIDE 4: STEPS 1-2 — KAGGLE ACCOUNT & NEW NOTEBOOK SETUP
    # =========================================================================
    sl = next_slide("Steps 1–2: Kaggle Account & New Notebook Setup", "STEPS 1 & 2 • KAGGLE")
    add_card(sl, 0.55, 1.38, 6.05, 5.40, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.65, 0.40, [("Step 1: Create Your Kaggle Account", 19.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.96, 5.65, 1.80, [
        {"runs": [("1. Open URL: ", 17.0, True, HL_BLUE), ("Visit https://www.kaggle.com/ & click ", 17.0, False, CHARCOAL), ("Register", 17.0, True, HL_RED), (".", 17.0, False, CHARCOAL)]},
        {"runs": [("2. Sign Up & Verify: ", 17.0, True, HL_TEAL), ("Use Google account or email & log in.", 17.0, False, CHARCOAL)]},
    ], size_pt=17.0, space_after=6)

    div_m = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.75), Inches(3.88), Inches(5.65), Inches(0.02))
    div_m.fill.solid(); div_m.fill.fore_color.rgb = TEAL; no_border(div_m)

    add_text_box(sl, 0.75, 4.02, 5.65, 0.40, [("Step 2: Launch a Python Notebook", 19.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 4.50, 5.65, 2.15, [
        {"runs": [("1. Navigate: ", 17.0, True, HL_BLUE), ("Click ", 17.0, False, CHARCOAL), ("Code / Notebooks", 17.0, True, HL_BLUE), (" on the left panel.", 17.0, False, CHARCOAL)]},
        {"runs": [("2. Create: ", 17.0, True, HL_GREEN), ("Click ", 17.0, False, CHARCOAL), ("New Notebook", 17.0, True, HL_GREEN), (" → select ", 17.0, False, CHARCOAL), ("Python", 17.0, True, HL_TEAL), (".", 17.0, False, CHARCOAL)]},
        {"runs": [("3. Initialize: ", 17.0, True, NAVY), ("Wait a few seconds for the cloud code cell.", 17.0, False, CHARCOAL)]},
    ], size_pt=17.0, space_after=6)

    # Right workflow diagram
    add_card(sl, 6.82, 1.38, 5.96, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 7.00, 1.48, 5.60, 0.36, [("Kaggle Notebook Initialization Pipeline", 19.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    wf_steps = [
        ("1. kaggle.com → Register", "Sign in with Google or Email", NAVY, WHITE),
        ("2. Menu → Code / Notebooks", "Open notebook workspace dashboard", ACCENT_BLUE, WHITE),
        ("3. + New Notebook → Python", "Choose Python 3 kernel (not R)", TEAL, WHITE),
        ("4. Kernel Ready: Code Cell [ ]", "Cloud Jupyter environment ready to run!", GREEN_NODE, WHITE),
    ]
    for wi, (wt, ws, wfill, wtcol) in enumerate(wf_steps):
        wy = 2.02 + wi * 1.18
        add_card(sl, 7.35, wy, 4.90, 0.84, fill=wfill, border=wfill, border_pt=1.2)
        add_text_box(sl, 7.50, wy + 0.06, 4.60, 0.72, [(wt, 16.5, True, wtcol, 2), (ws, 13.5, False, HL_DARK_TEAL if wi < 3 else WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        if wi < 3:
            add_arrow_box(sl, 9.63, wy + 0.87, 0.34, 0.26, color=NAVY, direction="down")
    add_notes(sl, "Walk first-time students through creating a Kaggle account and making sure they pick the Python kernel rather than R.")

    # =========================================================================
    # SLIDE 5: STEP 3 — UNDERSTANDING THE KAGGLE INTERFACE
    # =========================================================================
    sl = next_slide("Step 3: Understanding the Kaggle Interface", "STEP 3 • NOTEBOOK UI")
    ui_rows = [
        ["Component", "Purpose in Kaggle Notebook", "How You Use It in Practicals"],
        [[("Code Cell", 15.0, True, HL_BLUE)], "Write executable Python programs", "Type TensorFlow / PyTorch / NumPy scripts"],
        [[("Run Button (▶)", 15.0, True, HL_GREEN)], "Execute code in the active cell", "Click ▶ or press Shift + Enter"],
        [[("Output Area", 15.0, True, HL_TEAL)], "Display print outputs, tensors & plots", "Capture screenshots for practical record"],
        [[("+ Code Button", 15.0, True, NAVY)], "Insert another Python code cell", "Separate setup, TF, and PyTorch steps"],
        [[("+ Markdown Button", 15.0, True, HL_VIOLET)], "Write formatted headings & notes", "Add Aim, Step titles & observations"],
        [[("Session Panel", 15.0, True, HL_RED)], "Manage running kernel & CPU/RAM quota", "Monitor memory usage & restart kernel"],
        [[("Settings Panel", 15.0, True, RGBColor(180, 83, 9))], "Configure Accelerator (GPU), Internet & theme", "Enable GPU before training DL models"],
    ]
    add_styled_table(sl, ui_rows, 0.55, 1.38, 12.23, 4.30, col_widths_in=[2.60, 4.55, 5.08], font_size=14.5)

    add_card(sl, 0.55, 5.84, 12.23, 0.94, fill=LIGHT_AMBER_BG, border=RGBColor(180, 83, 9), border_pt=1.35)
    add_text_box(sl, 0.75, 5.90, 11.83, 0.82, [{
        "space_after": 0,
        "runs": [
            ("Important Tip: ", 17.5, True, HL_RED),
            ("Kaggle supports both ", 17.5, False, CHARCOAL),
            ("Python Code Cells", 17.5, True, HL_BLUE),
            (" and ", 17.5, False, CHARCOAL),
            ("Markdown Cells", 17.5, True, HL_VIOLET),
            (" — add clean Markdown titles before each practical section!", 17.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Point out every UI control from Step 3 of the lab manual and advise students to use + Markdown headings for clean LMS PDF exports.")

    # =========================================================================
    # SLIDE 6: STEPS 4-5 — PYTHON ENV & PRE-INSTALLED LIBRARIES
    # =========================================================================
    sl = next_slide("Steps 4–5: Verify Python & Pre-Installed Libraries", "STEPS 4 & 5 • LIBRARIES", tsize=27.0, mark_section="EnvCheck")
    add_python_panel(
        sl,
        "Python 3  •  Kaggle Steps 4 & 5: Version & Library Verification",
        [
            "# Step 4: Check Python environment",
            "import sys",
            'print("Python Version:", sys.version)',
            'print("Python Executable:", sys.executable)',
            "",
            "# Step 5: Check pre-installed DL libraries",
            "import numpy as np",
            "import pandas as pd",
            "import matplotlib.pyplot as plt",
            "import tensorflow as tf",
            "import torch",
            "",
            'print("NumPy Version:", np.__version__)',
            'print("Pandas Version:", pd.__version__)',
            'print("TensorFlow Version:", tf.__version__)',
            'print("PyTorch Version:", torch.__version__)',
            'print("\\nAll libraries imported successfully!")',
        ],
        "Fallback Install & Notes:",
        [
            {"runs": [("All 5 Pre-Installed: ", 15.5, True, HL_GREEN), ("NumPy, Pandas, Matplotlib, TF & PyTorch load with ", 15.5, False, CHARCOAL), ("zero errors", 15.5, True, HL_GREEN), (".", 15.5, False, CHARCOAL)]},
            {"runs": [("If Library Missing: ", 15.5, True, HL_RED), ("Run ", 15.5, False, CHARCOAL), ("!pip install tensorflow torch torchvision", 14.5, True, HL_BLUE), (" & restart session.", 15.5, False, CHARCOAL)]},
            {"runs": [("Click ▶ Run: ", 15.5, True, NAVY), ("Execute cell and record exact library versions.", 15.5, False, CHARCOAL)]},
        ],
        "Python Version: 3.10.x | .../bin/python\nTensorFlow Version: 2.x | PyTorch Version: 2.x\nAll libraries imported successfully!",
        code_size_pt=12.4,
    )
    add_notes(sl, "Remind students that Kaggle comes with NumPy, Pandas, Matplotlib, TensorFlow, and PyTorch pre-installed; !pip install is only needed if testing custom local environments.")

    # =========================================================================
    # SLIDE 7: STEP 6 — CONFIGURE & VERIFY GPU ACCELERATION
    # =========================================================================
    sl = next_slide("Step 6: Configure GPU Acceleration (Optional)", "STEP 6 • GPU CHECK")
    add_python_panel(
        sl,
        "Python 3  •  Step 6: PyTorch CUDA & TensorFlow GPU Check",
        [
            "import torch",
            "import tensorflow as tf",
            "",
            "# Check GPU availability in PyTorch & TensorFlow",
            'print("PyTorch GPU Available:", torch.cuda.is_available())',
            'print("TF GPU Devices:", tf.config.list_physical_devices("GPU"))',
            "",
            "# Display exact GPU hardware name in PyTorch",
            "if torch.cuda.is_available():",
            '    print("GPU Name:", torch.cuda.get_device_name(0))',
            "else:",
            '    print("Running on CPU")',
            "",
            "# List all physical compute devices in TensorFlow",
            "print(tf.config.list_physical_devices())",
        ],
        "How to Enable GPU in Settings:",
        [
            {"runs": [("1. Settings → Accelerator: ", 15.5, True, HL_BLUE), ("Select ", 15.5, False, CHARCOAL), ("GPU T4 x2 / P100", 15.5, True, HL_TEAL), (" and wait for kernel restart.", 15.5, False, CHARCOAL)]},
            {"runs": [("2. Quota Notice: ", 15.5, True, HL_RED), ("Availability depends on Kaggle's weekly ", 15.5, False, CHARCOAL), ("GPU quota", 15.5, True, HL_RED), (".", 15.5, False, CHARCOAL)]},
            {"runs": [("3. Observation: ", 15.5, True, HL_GREEN), ("If no GPU appears, Practical 1 runs cleanly on ", 15.5, False, CHARCOAL), ("CPU", 15.5, True, HL_GREEN), ("!", 15.5, False, CHARCOAL)]},
        ],
        "GPU ON  -> PyTorch GPU Available: True (Tesla P100 / T4)\nGPU OFF -> PyTorch GPU Available: False | Running on CPU",
        code_size_pt=12.6,
    )
    add_notes(sl, "Explain why GPUs accelerate matrix multiplications in deep neural networks, while reassuring students that Practical 1 completes smoothly even on CPU fallback.")

    # =========================================================================
    # SLIDE 8: CONCEPT FOCUS — WHAT IS A TENSOR?
    # =========================================================================
    sl = next_slide("Concept Focus: What Is a Deep Learning Tensor?", "TENSOR FUNDAMENTALS", mark_section="TensorFlow")
    add_card(sl, 0.55, 1.38, 12.23, 1.15, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 0.78, 1.46, 11.77, 0.98, [{
        "space_after": 0,
        "runs": [
            ("Definition: ", 18.5, True, NAVY),
            ("A ", 18.5, False, CHARCOAL),
            ("Tensor", 18.5, True, HL_RED),
            (" is a general ", 18.5, False, CHARCOAL),
            ("multidimensional array", 18.5, True, HL_TEAL),
            (" used to store inputs, weights, biases, and outputs in Deep Learning (with hardware ", 18.5, False, CHARCOAL),
            ("GPU/TPU support", 18.5, True, HL_GREEN),
            (" and automatic differentiation).", 18.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    ranks = [
        ("0D Tensor (Scalar)", "Single number", "e.g., 42 or loss = 0.23\nShape: ()", NAVY, LIGHT_GREY_BG),
        ("1D Tensor (Vector)", "1D list of values", "e.g., [10, 20, 30]\nShape: (3,)", TEAL, LIGHT_TEAL_BG),
        ("2D Tensor (Matrix)", "Rows × Columns table", "e.g., [[1, 2], [3, 4]]\nShape: (2, 2)", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("3D / nD Tensor", "Stacked matrices", "e.g., RGB Image Batch\nShape: (N, H, W, C)", GREEN_NODE, LIGHT_GREEN_BG),
    ]
    for ri, (rt, rs, rx, rbdr, rbg) in enumerate(ranks):
        rx_pos = 0.55 + ri * 3.12
        add_card(sl, rx_pos, 2.74, 2.90, 2.90, fill=rbg, border=rbdr, border_pt=1.4)
        top_strip = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(rx_pos), Inches(2.74), Inches(2.90), Inches(0.10))
        top_strip.fill.solid(); top_strip.fill.fore_color.rgb = rbdr; no_border(top_strip)
        add_text_box(sl, rx_pos + 0.14, 2.96, 2.62, 2.52, [
            (rt, 18.0, True, rbdr, 6),
            (rs, 15.5, True, NAVY, 8),
            (rx, 15.5, False, CHARCOAL, 0),
        ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_card(sl, 0.55, 5.82, 12.23, 0.96, fill=LIGHT_AMBER_BG, border=RGBColor(180, 83, 9), border_pt=1.35)
    add_text_box(sl, 0.78, 5.88, 11.77, 0.84, [{
        "space_after": 0,
        "runs": [
            ("Two Essential Attributes Checked in Lab: ", 17.5, True, RGBColor(180, 83, 9)),
            (".shape", 17.5, True, HL_RED),
            (" (dimensions of data) and ", 17.5, False, CHARCOAL),
            (".dtype", 17.5, True, HL_BLUE),
            (" (numeric type such as int32, int64, or float32).", 17.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Bridge Steps 6 and 7 by visualizing why neural networks represent every scalar loss, feature vector, weight matrix, and image batch as tensors.")

    # =========================================================================
    # SLIDE 9: STEPS 7-8 — TENSORFLOW 1D TENSORS & MATH OPERATIONS
    # =========================================================================
    sl = next_slide("Steps 7–8: TensorFlow Tensors & Math Operations", "TENSORFLOW • 1D OPS")
    add_python_panel(
        sl,
        "Python 3  •  Interactive TensorFlow 1D Tensor Operations",
        [
            "import tensorflow as tf",
            "",
            "# Prompt user for 3 comma-separated integers cleanly",
            'nums = [int(x) for x in input("3 ints (e.g. 10 20 30): ").split()]',
            "a = tf.constant(nums or [10, 20, 30])   # Immutable TF tensor",
            "b = tf.constant([1, 2, 3])",
            'print("Tensor A:", a.numpy(), "| Shape:", a.shape)',
            "",
            "# Element-wise TensorFlow arithmetic",
            'print("Add :", tf.add(a, b).numpy())',
            'print("Sub :", tf.subtract(a, b).numpy())',
            'print("Mul :", tf.multiply(a, b).numpy())',
            'print("Div :", tf.divide(a, b).numpy())   # Float output!',
        ],
        "TensorFlow Ops Key Points:",
        [
            {"runs": [("tf.constant(): ", 15.5, True, HL_BLUE), ("Creates an ", 15.5, False, CHARCOAL), ("immutable tensor", 15.5, True, HL_RED), (" holding shape (3,) & dtype int32.", 15.5, False, CHARCOAL)]},
            {"runs": [("Element-Wise Ops: ", 15.5, True, HL_TEAL), ("Matches pair by pair: ", 15.5, False, CHARCOAL), ("10+1, 20+2, 30+3", 15.5, True, HL_GREEN), (".", 15.5, False, CHARCOAL)]},
            {"runs": [("True Division: ", 15.5, True, NAVY), ("tf.divide returns floating values ", 15.5, False, CHARCOAL), ("[10. 10. 10.]", 15.5, True, HL_RED), (".", 15.5, False, CHARCOAL)]},
        ],
        "Addition:       [11 22 33]\nSubtraction:    [ 9 18 27]\nMultiplication: [10 40 90]\nDivision:       [10. 10. 10.]",
        code_size_pt=13.0,
    )
    add_notes(sl, "Run Steps 7 and 8 in class and highlight that tf.divide promotes integers to float outputs automatically.")

    # =========================================================================
    # SLIDE 10: STEPS 10-11 — PYTORCH 1D TENSORS & MATH OPERATIONS
    # =========================================================================
    sl = next_slide("Steps 10–11: PyTorch Tensors & Math Operations", "PYTORCH • 1D OPS", mark_section="PyTorch")
    add_python_panel(
        sl,
        "Python 3  •  Interactive PyTorch 1D Tensor Operations",
        [
            "import torch",
            "",
            "# Interactive PyTorch tensor entry with default fallback",
            'vals = [float(x) for x in input("3 numbers (e.g. 10 20 30): ").split()]',
            "a = torch.tensor(vals or [10.0, 20.0, 30.0])",
            "b = torch.tensor([1.0, 2.0, 3.0])",
            'print("Tensor A:", a, "| Dtype:", a.dtype)',
            "",
            "# Element-wise PyTorch math operations",
            'print("Add :", torch.add(a, b))',
            'print("Sub :", torch.sub(a, b))',
            'print("Mul :", torch.mul(a, b))',
            'print("Div :", torch.div(a, b))',
        ],
        "PyTorch Naming & Output:",
        [
            {"runs": [("torch.tensor(): ", 15.5, True, HL_TEAL), ("Uses shorter names ", 15.5, False, CHARCOAL), ("sub, mul, div", 15.5, True, HL_RED), (" instead of subtract/multiply.", 15.5, False, CHARCOAL)]},
            {"runs": [("NumPy-Like Syntax: ", 15.5, True, HL_BLUE), ("PyTorch tensors support ", 15.5, False, CHARCOAL), ("a + b, a * b", 15.5, True, HL_GREEN), (" & GPU .to('cuda').", 15.5, False, CHARCOAL)]},
            {"runs": [("Same Results: ", 15.5, True, NAVY), ("Matches TensorFlow outputs wrapped in ", 15.5, False, CHARCOAL), ("tensor(...)", 15.5, True, HL_BLUE), (".", 15.5, False, CHARCOAL)]},
        ],
        "Addition:       tensor([11, 22, 33])\nSubtraction:    tensor([ 9, 18, 27])\nMultiplication: tensor([10, 40, 90])\nDivision:       tensor([10., 10., 10.])",
        code_size_pt=13.0,
    )
    add_notes(sl, "Contrast PyTorch's torch.sub / torch.mul / torch.div shorthand with TensorFlow's full function names.")

    # =========================================================================
    # SLIDE 11: STEPS 9 & 12 — 2D MATRICES IN TENSORFLOW & PYTORCH
    # =========================================================================
    sl = next_slide("Steps 9 & 12: 2D Matrices in TensorFlow & PyTorch", "STEPS 9 & 12 • 2D MATRICES", tsize=27.0)
    # Left panel: TensorFlow Step 9
    add_card(sl, 0.55, 1.38, 6.00, 3.85, fill=RGBColor(15, 31, 56), border=ACCENT_BLUE, border_pt=1.4, radius=0.0)
    hdr_tf = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(6.00), Inches(0.38))
    hdr_tf.fill.solid(); hdr_tf.fill.fore_color.rgb = RGBColor(22, 50, 92); no_border(hdr_tf)
    add_text_box(sl, 0.72, 1.40, 5.66, 0.34, [("Step 9  •  TensorFlow 2×2 Matrix", 14.5, True, HL_DARK_BLUE, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    tf_code = (
        "matrix = tf.constant([\n"
        "    [1, 2],\n"
        "    [3, 4]\n"
        "])\n"
        'print("Matrix:")\n'
        "print(matrix)\n"
        'print("Shape:", matrix.shape)   # (2, 2)\n'
        'print("DType:", matrix.dtype)   # tf.int32'
    )
    add_text_box(sl, 0.74, 1.88, 5.62, 3.20, [(tf_code, 13.8, True, RGBColor(226, 232, 240), 0)], margin_in=0.0)

    # Right panel: PyTorch Step 12
    add_card(sl, 6.78, 1.38, 6.00, 3.85, fill=RGBColor(15, 31, 56), border=TEAL, border_pt=1.4, radius=0.0)
    hdr_pt = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.78), Inches(1.38), Inches(6.00), Inches(0.38))
    hdr_pt.fill.solid(); hdr_pt.fill.fore_color.rgb = RGBColor(19, 78, 74); no_border(hdr_pt)
    add_text_box(sl, 6.95, 1.40, 5.66, 0.34, [("Step 12  •  PyTorch 2×2 Matrix", 14.5, True, HL_DARK_TEAL, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    pt_code = (
        "matrix = torch.tensor([\n"
        "    [1, 2],\n"
        "    [3, 4]\n"
        "])\n"
        'print("Matrix:")\n'
        "print(matrix)\n"
        'print("Shape:", matrix.shape)   # torch.Size([2, 2])\n'
        'print("DType:", matrix.dtype)   # torch.int64'
    )
    add_text_box(sl, 6.97, 1.88, 5.62, 3.20, [(pt_code, 13.8, True, RGBColor(226, 232, 240), 0)], margin_in=0.0)

    # Bottom takeaway + mini 2x2 matrix grid
    add_card(sl, 0.55, 5.42, 12.23, 1.36, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.35)
    add_text_box(sl, 0.75, 5.50, 11.83, 1.20, [{
        "space_after": 0,
        "runs": [
            ("2×2 Matrix Inspection Takeaway: ", 17.5, True, HL_GREEN),
            ("Both create identical 2-row × 2-column arrays, while TensorFlow defaults integers to ", 17.5, False, CHARCOAL),
            ("tf.int32", 17.5, True, HL_BLUE),
            (" and PyTorch defaults to ", 17.5, False, CHARCOAL),
            ("torch.int64", 17.5, True, HL_TEAL),
            ("!", 17.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Ask students to compare the printed .shape and .dtype lines from Steps 9 and 12 — noticing TF int32 vs PyTorch int64 makes a classic viva question.")

    # =========================================================================
    # SLIDE 12: TENSORFLOW VS PYTORCH SUMMARY TABLE
    # =========================================================================
    sl = next_slide("Framework Comparison: TensorFlow vs PyTorch", "FRAMEWORK COMPARISON")
    cmp_rows = [
        ["Feature / Operation", "TensorFlow 2.x", "PyTorch", "Key Lab Observation"],
        ["Developer", "Google Brain", "Meta AI (FAIR)", "Both are industry DL standards"],
        ["Create Constant / Tensor", [("tf.constant([1, 2])", 14.5, True, HL_BLUE)], [("torch.tensor([1, 2])", 14.5, True, HL_TEAL)], "Same nested Python list input"],
        ["Arithmetic Methods", "tf.add, tf.subtract, tf.multiply, tf.divide", "torch.add, torch.sub, torch.mul, torch.div", "PyTorch uses shorter names"],
        ["Default Integer dtype", [("tf.int32", 14.5, True, HL_BLUE)], [("torch.int64", 14.5, True, HL_TEAL)], "Checked via matrix.dtype"],
        ["Check GPU Availability", "tf.config.list_physical_devices('GPU')", "torch.cuda.is_available()", "Verified in Kaggle Step 6"],
        ["Matrix Shape Syntax", "(2, 2)", "torch.Size([2, 2])", "2 rows × 2 columns"],
    ]
    add_styled_table(sl, cmp_rows, 0.55, 1.38, 12.23, 4.15, col_widths_in=[2.45, 3.60, 3.25, 2.93], font_size=14.0)

    add_card(sl, 0.55, 5.72, 12.23, 1.06, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 0.75, 5.78, 11.83, 0.94, [{
        "space_after": 0,
        "runs": [
            ("Course Outcome CO4 Insight: ", 17.5, True, NAVY),
            ("Mastering both ", 17.5, False, CHARCOAL),
            ("TensorFlow & PyTorch tensor APIs", 17.5, True, HL_RED),
            (" prepares you to build ", 17.5, False, CHARCOAL),
            ("MLPs, CNNs, RNNs & GANs", 17.5, True, HL_GREEN),
            (" cleanly across later NNDL practicals!", 17.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Review this comparison slide before students wrap up their Kaggle notebooks so they can answer viva comparisons confidently.")

    # =========================================================================
    # SLIDE 13: STEPS 14-15 — SAVE NOTEBOOK, SUBMISSION & VIVA PREP
    # =========================================================================
    sl = next_slide("Steps 14–15: Save Notebook, URL & LMS Submission", "STEPS 14–15 • SUBMISSION", mark_section="Submission")
    add_card(sl, 0.55, 1.38, 6.00, 5.40, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.60, 0.40, [("Save & Submit Checklist (Steps 14–15):", 19.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 5.60, 4.65, [
        {"runs": [("1. Meaningful Name: ", 17.5, True, HL_BLUE), ("Python_Deep_Learning_Framework_Setup", 16.5, True, HL_TEAL), (".", 17.5, False, CHARCOAL)]},
        {"runs": [("2. Save Version: ", 17.5, True, HL_GREEN), ("Kaggle auto-saves edits, but click ", 17.5, False, CHARCOAL), ("Save Version", 17.5, True, HL_GREEN), (" to commit a snapshot.", 17.5, False, CHARCOAL)]},
        {"runs": [("3. Copy Notebook URL: ", 17.5, True, NAVY), ("Keep URL handy to share with the faculty coordinator.", 17.5, False, CHARCOAL)]},
        {"runs": [("4. Export & Upload PDF: ", 17.5, True, HL_RED), ("Download PDF of executed code & outputs and upload on ", 17.5, False, CHARCOAL), ("LMS", 17.5, True, HL_RED), (".", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=11)

    add_card(sl, 6.75, 1.38, 6.03, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 6.95, 1.48, 5.63, 0.40, [("Practical 1 Viva Questions:", 20.0, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 6.95, 2.00, 5.63, 4.65, [
        {"runs": [("Q1. Why use Kaggle here? ", 17.5, True, HL_BLUE), ("Zero local installation + pre-configured Python, TF, PyTorch & cloud GPUs.", 17.5, False, CHARCOAL)]},
        {"runs": [("Q2. How to check GPU in PyTorch vs TF? ", 17.5, True, HL_TEAL), ("torch.cuda.is_available()", 16.5, True, HL_GREEN), (" vs ", 17.5, False, CHARCOAL), ("list_physical_devices('GPU')", 16.5, True, HL_BLUE), (".", 17.5, False, CHARCOAL)]},
        {"runs": [("Q3. What happens on int tensor division? ", 17.5, True, HL_RED), ("Returns floating-point values ", 17.5, False, CHARCOAL), ("[10. 10. 10.]", 17.5, True, HL_RED), (".", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=12)
    add_notes(sl, "Remind students to verify every cell output appears in the exported PDF before uploading to LMS.")

    # =========================================================================
    # SLIDE 14: THANK YOU
    # =========================================================================
    sl = next_slide("Thank You", "PRACTICAL 1 COMPLETE")
    add_card(sl, 1.40, 1.78, 10.53, 2.95, fill=NAVY, border=TEAL, border_pt=1.8)
    add_text_box(sl, 1.70, 2.00, 9.93, 2.50, [
        ("PRACTICAL 1 COMPLETE  •  SEML4212", 16.0, True, HL_DARK_TEAL, 8),
        ("Thank You!", 44.0, True, WHITE, 10),
        ("Save Version on Kaggle, Copy URL & Upload PDF to LMS", 18.0, True, HL_DARK_AMBER, 8),
        ("Presented by: Mr. Rajkumar Sharma", 16.5, True, RGBColor(203, 213, 225), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    c_toc = add_card(sl, 3.05, 5.45, 3.40, 0.62, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
    add_text_box(sl, 3.05, 5.45, 3.40, 0.62, [("↺  Lab Roadmap (Slide 2)", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    c_cov = add_card(sl, 6.88, 5.45, 3.40, 0.62, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.3)
    add_text_box(sl, 6.88, 5.45, 3.40, 0.62, [("↑  Back to Cover (Slide 1)", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    c_toc.click_action.target_slide = prs.slides[1]
    c_cov.click_action.target_slide = prs.slides[0]
    add_notes(sl, "Thank you slide concluding NNDL Practical 1 on Kaggle Python & Deep Learning frameworks setup.")

    for card, key in toc_cards:
        if key in section_starts:
            card.click_action.target_slide = section_starts[key][1]

    prs.save(out_pptx)
    print(f"Saved NNDL Practical 1 PPTX ({len(prs.slides)} slides) -> {out_pptx}")


if __name__ == "__main__":
    build_presentation()
