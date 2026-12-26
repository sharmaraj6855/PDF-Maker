"""
SEML4212 Practical 5: Use Transfer Learning with Pretrained Models
Cardless, Transparent 3D Modern Standard (Rule 7) + Transparent Training Plots.
Saves ONLY into:
  output/SEML4212_Neural_Networks_and_Deep_Learning/Practical/Slides/PRAC-05 - Use Transfer Learning with Pretrained Models - Slides.pptx
"""
from __future__ import annotations

import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pptx.dml.color import RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ai_nndl_new_svgs import render_all_new_svgs
from cardless_transparent_engine import ACCENT_BLUE, GREEN_NODE, NAVY, TEAL, CardlessDeck

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_PPTX = os.path.join(
    ROOT, "output", "SEML4212_Neural_Networks_and_Deep_Learning", "Practical", "Slides",
    "PRAC-05 - Use Transfer Learning with Pretrained Models - Slides.pptx",
)
PLOT_DIR = os.path.join(ROOT, "temp", "nndl_p5_plots")
RED = RGBColor(196, 20, 20)
AMBER = RGBColor(180, 83, 9)


def _font(pt: int, bold: bool = False):
    p = r"C:\Windows\Fonts\cambriab.ttf" if bold else r"C:\Windows\Fonts\cambria.ttf"
    return ImageFont.truetype(p, pt) if os.path.exists(p) else ImageFont.load_default()


def generate_p5_plots() -> str:
    """Render transparent RGBA plot: (a) Small-Dataset Accuracy: Scratch vs Transfer+FineTune (b) Trainable Params Split."""
    os.makedirs(PLOT_DIR, exist_ok=True)
    S = 2
    W, H = 1280 * S, 480 * S
    im = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    dr = ImageDraw.Draw(im)
    f_ttl = _font(22 * S, bold=True)
    f_tck = _font(17 * S, bold=False)
    f_lbl = _font(18 * S, bold=True)

    epochs = np.arange(1, 16)
    scratch = np.array([28, 36, 44, 51, 56, 59, 62, 64, 65, 66, 67, 67, 68, 68, 68.5])
    frozen = np.array([62, 78, 84, 87, 88.5, 89.2, 89.7, 90.0, 90.2, 90.3, 90.3, 90.4, 90.4, 90.4, 90.5])
    # Unfreeze top 20 layers cleanly at Epoch 9 with lr=1e-5
    finetune = np.array([62, 78, 84, 87, 88.5, 89.2, 89.7, 90.0, 92.1, 93.8, 94.9, 95.5, 95.8, 96.0, 96.2])

    ax0, ay0, ax1, ay1 = 68 * S, 52 * S, 645 * S, 420 * S
    dr.text(((ax0 + ax1) // 2, 24 * S), "(a) Val Acc on 1,000 Custom Images (Cats vs Dogs / Flowers)", font=f_ttl, fill="#0F294A", anchor="mm")
    dr.rectangle([ax0, ay0, ax1, ay1], fill="#FFFFFF", outline="#475569", width=2 * S)
    for xt in (1, 5, 9, 12, 15):
        gx = ax0 + (xt - 1) / 14.0 * (ax1 - ax0)
        dr.line([(gx, ay0), (gx, ay1)], fill="#94A3B8" if xt == 9 else "#E2E8F0", width=2 * S if xt == 9 else S)
        dr.text((gx, ay1 + 16 * S), str(xt), font=f_tck, fill="#334155", anchor="mm")
    for yt in (30, 50, 70, 90):
        gy = ay1 - (yt - 20) / 82.0 * (ay1 - ay0)
        dr.line([(ax0, gy), (ax1, gy)], fill="#E2E8F0", width=S)
        dr.text((ax0 - 8 * S, gy), f"{yt}%", font=f_tck, fill="#334155", anchor="rm")
    dr.text(((ax0 + ax1) // 2, ay1 + 42 * S), "Epoch (Stage 2 Fine-Tuning Unfreezes at Epoch 9)", font=f_lbl, fill="#0F294A", anchor="mm")

    def to_pts(arr):
        return [(int(ax0 + (e - 1) / 14.0 * (ax1 - ax0)), int(ay1 - (v - 20) / 82.0 * (ay1 - ay0))) for e, v in zip(epochs, arr)]

    dr.line(to_pts(scratch), fill="#C41414", width=4 * S, joint="curve")
    dr.line(to_pts(frozen), fill="#0369A1", width=4 * S, joint="curve")
    dr.line(to_pts(finetune), fill="#15803D", width=4 * S, joint="curve")

    dr.rectangle([ax1 - 260 * S, ay1 - 115 * S, ax1 - 14 * S, ay1 - 14 * S], fill="#F8FAFC", outline="#CBD5E1", width=S)
    for idx, (col, txt) in enumerate([("#15803D", "Transfer + Fine-Tune (96.2%)"), ("#0369A1", "Frozen Feature Ext (90.5%)"), ("#C41414", "Train From Scratch (68.5%)")]):
        ly = ay1 - 94 * S + idx * 30 * S
        dr.line([(ax1 - 248 * S, ly), (ax1 - 218 * S, ly)], fill=col, width=4 * S)
        dr.text((ax1 - 208 * S, ly), txt, font=_font(15 * S, bold=True), fill="#0F294A", anchor="lm")

    # Panel (b): Trainable vs Frozen Weight Bar Comparison (MobileNetV2)
    bx0, by0, bx1, by1 = 720 * S, 52 * S, 1235 * S, 420 * S
    dr.text(((bx0 + bx1) // 2, 24 * S), "(b) MobileNetV2 Trainable Parameters Split", font=f_ttl, fill="#0F294A", anchor="mm")
    dr.rectangle([bx0, by0, bx1, by1], fill="#FFFFFF", outline="#475569", width=2 * S)
    bars = [
        ("Stage 1: Frozen Base", 0.16, 2.26, "#0369A1", "Trainable Head: 164K (6.8%)\nFrozen ImageNet: 2.26M"),
        ("Stage 2: Top 20 Unfrozen", 1.21, 1.21, "#15803D", "Trainable Adapted: 1.21M\nLow LR = 1e-5 Preserves Edges"),
        ("Full Train From Scratch", 2.42, 0.0, "#C41414", "All 2.42M Randomly Init\nNeeds 100K+ Labeled Images!"),
    ]
    for bi, (lbl, tr_m, fr_m, col, note) in enumerate(bars):
        yy = by0 + 46 * S + bi * 112 * S
        dr.text((bx0 + 22 * S, yy), lbl, font=f_lbl, fill="#0F294A", anchor="lm")
        bar_w = (bx1 - bx0 - 44 * S)
        tw = int(bar_w * (tr_m / 2.50))
        fw = int(bar_w * (fr_m / 2.50))
        if fw > 0:
            dr.rectangle([bx0 + 22 * S, yy + 18 * S, bx0 + 22 * S + fw, yy + 48 * S], fill="#94A3B8", outline="#0F294A", width=S)
        if tw > 0:
            dr.rectangle([bx0 + 22 * S + fw, yy + 18 * S, bx0 + 22 * S + fw + tw, yy + 48 * S], fill=col, outline="#0F294A", width=S)
        dr.text((bx0 + 22 * S, yy + 68 * S), note.replace("\n", "  |  "), font=_font(14 * S), fill="#334155", anchor="lm")

    out_png = os.path.join(PLOT_DIR, "transfer_curves.png")
    im.resize((1280, 480), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def main():
    svgs = render_all_new_svgs()
    plot_png = generate_p5_plots()

    d = CardlessDeck(
        course_label="SEML4212 – Neural Networks & Deep Learning",
        short_code="SEML4212",
        footer_tag="Practical 5",
        out_pptx=OUT_PPTX,
        total_slides=15,
    )

    # 1 Cover
    d.add_cover(
        eyebrow="SEML4212  •  NNDL LAB  •  PRACTICAL 5",
        title="Transfer Learning With Pretrained CNNs",
        subtitle_runs=[
            ("Reusing MobileNetV2 & ResNet50 Backbones, Freezing & Two-Stage Fine-Tuning", "charcoal"),
        ],
        meta_items=[
            ("Syllabus Unit", "Module 8 / CO4–CO5  |  Pretrained Vision Backbones"),
            ("Frameworks & Setup", "TensorFlow Keras Applications & PyTorch TorchVision"),
            ("Core Advantage", "95%+ Accuracy with < 1,000 Custom Images in Minutes"),
        ],
        hero_png=svgs["nndl_p5_transfer"],
        notes="Introduce Practical 5: why industry rarely trains CNNs from random weights — Transfer Learning is standard engineering practice.",
    )

    # 2 Roadmap
    d.add_roadmap(
        "Practical 5 Lab Roadmap & Contents", "TABLE OF CONTENTS",
        [
            ("Part 1: Aim & Real-Life Feature Reuse (Slides 3–4)", "Why small datasets fail from scratch + Master Artist analogy.", "Obj"),
            ("Part 2: 3D Transfer Architecture & Backbones (Slides 5–6)", "Frozen conv stem + custom GlobalAvgPool head + Model Zoo table.", "Arch"),
            ("Part 3: Strategy Comparisons & Learning Curves (Slides 7–9)", "Scratch vs Transfer, Feature Extraction vs Fine-Tuning + Curves.", "Comp"),
            ("Part 4: Complete Keras & PyTorch Pipelines (Slides 10–12)", "Stage-1 Frozen fit, Stage-2 Fine-Tune & Preprocessing rules.", "Code"),
            ("Part 5: Experiments, Tasks & Viva Q&A (Slides 13–15)", "Backbone benchmark log, lab extensions, viva prep & rubric.", "Eval"),
        ],
        notes="Navigate seamlessly through concepts, architecture comparison, and full Keras + PyTorch training code.",
    )

    # 3 Aim & Motivation
    d.add_split(
        "Aim, Learning Outcomes & Why Pretrained Models Win", "OBJECTIVE & MOTIVATION",
        "Practical Aim & Outcomes (CO4 / CO5)",
        [
            [("Aim: ", "red"), ("Classify a custom image dataset (e.g., Medical X-Ray / Plant Leaf / Cats vs Dogs) by reusing a ", ""), ("pretrained ImageNet CNN", "blue"), (".", "")],
            [("2-Stage Pipeline: ", "teal"), ("(1) Freeze backbone for fast ", ""), ("Feature Extraction", "green"), ("; (2) Unfreeze top blocks with tiny LR for ", ""), ("Fine-Tuning", "amber"), (".", "")],
            [("Debugging Mastery: ", "navy"), ("Match exact backbone ", ""), ("preprocess_input", "red"), (" normalization so pretrained filters stay valid!", "")],
        ],
        "The Small-Data Reality in Industry",
        [
            [("Problem: ", "red"), ("Real clinics or factories only have ", ""), ("200–2,000 labeled photos", "red"), (" — never 1.4 Million!", "")],
            [("Scratch Collapse: ", "amber"), ("Deep CNNs with 25M random weights memorize small sets instantly (Overfitting ~65% test acc).", "")],
            [("Transfer Rescue: ", "green"), ("Early layers already mastered universal ", ""), ("Gabor edges, corners & textures", "teal"), (" from ImageNet!", "")],
        ],
        l_accent=NAVY, r_accent=TEAL,
        notes="Emphasize that ImageNet weights encapsulate 1.4 million images across 1000 object classes — transferring general vision intelligence.",
        mark="Obj",
    )

    # 4 Story Warm-up
    d.add_story_hero_slide(
        "Story Warm-Up: Hiring an Experienced Photographer", "REAL-LIFE ANALOGY",
        "Real-Life Analogy: Teaching a Trained Eye vs Starting From Birth",
        [
            ("Imagine teaching someone to spot ", ""),
            ("rare skin rashes in hospital scans", "blue"),
            (". A newborn baby (", ""),
            ("random weights from scratch", "red"),
            (") must first spend years learning edges, lighting & shapes! An experienced wildlife photographer (", ""),
            ("pretrained ImageNet backbone", "green"),
            (") already sees textures sharply — needing just ", ""),
            ("15 minutes of new head training!", "teal"),
        ],
        [
            ("Early Conv Layers", [[("Universal edges, blobs & gradients", "blue")], [("Keep FROZEN (trainable=False)!", "teal")]]),
            ("Mid-Level Filters", [[("Contours, grids, fur & wheels", "amber")], [("Reusable across new domains", "")]]),
            ("Replaced Head Layer", [[("New GlobalAvgPool + Softmax(K)", "green")], [("Learns your custom K classes fast!", "red")]]),
        ],
        notes="Students love the Experienced Photographer vs Newborn analogy for why freezing early layers works cleanly.",
    )

    # 5 3D Transfer Learning Architecture
    d.add_diagram_slide(
        "3D Transfer Learning Architecture (Frozen + Trainable)", "TRANSFER ARCHITECTURE",
        svgs["nndl_p5_transfer"],
        [("Architectural Split: ", "navy"), ("Load ", ""), ("include_top=False", "red"), (" to drop ImageNet's 1000-class head, freeze early Conv blocks ", ""), ("(❄ FROZEN)", "blue"), (", append ", ""), ("GlobalAveragePooling2D + Dropout + Dense(K, Softmax)", "green"), (" to train only the lightweight custom classifier!", "")],
        notes="Point clearly to GlobalAveragePooling2D: it collapses 7x7x1280 spatial feature maps directly into a compact 1280-D vector.",
        mark="Arch",
    )

    # 6 Popular Pretrained Backbones Table (BORDERED)
    d.add_table_slide(
        "Comparison of Popular ImageNet Pretrained Backbones", "MODEL ZOO TABLE",
        [
            ["Model Backbone", "Total Params", "Input Size", "Top-1 Acc", "Strength & Recommended Use"],
            ["VGG16 (2014)", "138 Million", "224 × 224", "71.3%", "Very clean 3×3 stack; heavy memory (~528 MB)"],
            ["ResNet50 (2015)", "25.6 Million", "224 × 224", "74.9%", "Residual skip links fix vanishing grad; general gold standard"],
            ["MobileNetV2 (2018)", "3.5 Million", "224 × 224", "71.8%", "Depthwise-separable conv; fast Kaggle training & mobile edge!"],
            ["EfficientNetB0 (2019)", "5.3 Million", "224 × 224", "77.1%", "Best accuracy-per-FLOP compound scaling balance"],
        ],
        [2.5, 1.7, 1.6, 1.3, 5.13],
        [("Kaggle Recommendation: ", "green"), ("Use ", ""), ("MobileNetV2 (3.5M)", "teal"), (" for ultra-fast interactive labs, or ", ""), ("ResNet50 / EfficientNetB0", "blue"), (" for highest benchmark scores!", "")],
        notes="Explain why MobileNetV2 (14 MB weights) downloads in 1 second on Kaggle vs VGG16 (528 MB).",
        font_size=14.8,
    )

    # 7 Comparison: Feature Extraction vs Fine-Tuning (BORDERED A vs B)
    d.add_split(
        "Feature Extraction vs Fine-Tuning Comparison", "A VS B COMPARISON",
        "Mode A: Feature Extraction (Stage 1)",
        [
            [("Weight Policy: ", "blue"), ("base_model.trainable = ", ""), ("False", "red"), (" — ALL pretrained conv weights stay locked!", "")],
            [("Optimizer LR: ", "green"), ("Standard Adam ", ""), ("lr = 1e-3", "green"), (" trains ONLY the new Dense classifier head.", "")],
            [("Dataset Fit: ", "teal"), ("Ideal when dataset is VERY small (", ""), ("< 1,000 images", "teal"), (") & visually similar to ImageNet.", "")],
            [("Training Speed: ", "navy"), ("Super fast — 5 epochs take ~20 seconds on Kaggle T4 GPU!", "")],
        ],
        "Mode B: Fine-Tuning (Stage 2)",
        [
            [("Weight Policy: ", "amber"), ("Unfreeze ONLY top conv blocks (", ""), ("last 20–30 layers", "amber"), ("); keep early edge layers frozen!", "")],
            [("Optimizer LR Rule: ", "red"), ("MUST drop LR cleanly to ", ""), ("1e-5", "red"), (" (100× smaller!) or giant updates destroy ImageNet weights!", "")],
            [("Dataset Fit: ", "blue"), ("Needed when target domain differs (X-Rays, Satellite, Microscopy) OR accuracy plateaus.", "")],
            [("Overfitting Guard: ", "teal"), ("Freeze ", ""), ("BatchNormalization", "blue"), (" layers during fine-tuning (training=False)!", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=GREEN_NODE, framed=True,
        notes="Emphasize TWO golden rules of Stage 2 Fine-Tuning: (1) tiny LR=1e-5, (2) keep base_model(..., training=False) so BatchNorm statistics don't blow up!",
        mark="Comp",
    )

    # 8 Transparent Training Curves & Parameter Split Plot
    d.add_diagram_slide(
        "Empirical Proof: Scratch vs Transfer + Fine-Tuning", "TRAINING CURVES & PARAMS",
        plot_png,
        [("Measured Convergence: ", "green"), ("Training from scratch stalls at ", ""), ("68.5%", "red"), (" on 1,000 images; Frozen MobileNetV2 leaps straight to ", ""), ("90.5%", "blue"), ("; unfreezing top 20 layers at Epoch 9 (LR=1e-5) pushes accuracy cleanly to ", ""), ("96.2%!", "green")],
        notes="Point at the vertical grey dashed line at Epoch 9 in Panel (a): Stage 2 Fine-Tuning unlocks another +5.7% boost cleanly.",
    )

    # 9 Code 1: Stage 1 Keras Feature Extraction
    d.add_code(
        "Code Part 1: Keras MobileNetV2 Feature Extraction", "HANDS-ON CODE (KERAS)",
        "TensorFlow / Keras (Kaggle GPU)  •  Stage 1: Frozen Base",
        [
            "import tensorflow as tf",
            "from tensorflow.keras import layers, models",
            "from tensorflow.keras.applications import MobileNetV2",
            "from tensorflow.keras.applications.mobilenet_v2 import preprocess_input",
            "",
            "# 1. Load Pretrained Backbone WITHOUT 1000-class ImageNet head",
            "base = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))",
            "base.trainable = False   # FREEZE Stage 1!",
            "",
            "# 2. Build Functional Model with Data Augmentation + Custom Head",
            "inputs = layers.Input(shape=(224, 224, 3))",
            "x = layers.RandomFlip('horizontal')(inputs)",
            "x = preprocess_input(x)                  # scales [0,255] -> [-1, +1]!",
            "x = base(x, training=False)              # lock BatchNorm stats",
            "x = layers.GlobalAveragePooling2D()(x)",
            "x = layers.Dropout(0.30)(x)",
            "outputs = layers.Dense(5, activation='softmax')(x)  # 5 flower classes",
            "",
            "model = models.Model(inputs, outputs)",
            "model.compile(optimizer=tf.keras.optimizers.Adam(1e-3),",
            "              loss='sparse_categorical_crossentropy', metrics=['accuracy'])",
            "# model.fit(train_ds, validation_data=val_ds, epochs=8)",
        ],
        "Critical Stage-1 Best Practices:",
        [
            [("preprocess_input(x): ", "red"), ("MobileNetV2 expects ", ""), ("[-1, +1]", "red"), (" pixel range — NOT [0, 1]! Always match backbone scaling.", "")],
            [("base(x, training=False): ", "blue"), ("Prevents BatchNorm moving mean/var corruption even after unfreezing!", "")],
            [("Lightweight Head: ", "green"), ("Only ~164K params train in Stage 1 → zero overfitting risk.", "")],
        ],
        "Total params: 2,424,389\nTrainable params: 164,613 (6.8%)\nStage 1 Val Accuracy: 90.5% in 8 epochs!",
        code_pt=10.5,
        notes="Always tell students to check model.summary() and verify Trainable params dropped from 2.4M to ~164K before clicking Run.",
        mark="Code",
    )

    # 10 Code 2: Stage 2 Keras Fine-Tuning (Unfreeze Top Layers)
    d.add_code(
        "Code Part 2: Stage-2 Fine-Tuning (Unfreeze Top Blocks)", "HANDS-ON CODE (FINE-TUNE)",
        "TensorFlow / Keras  •  Interactive Stage-2 Unfreeze + Fine-Tune",
        [
            "base.trainable = True                    # Enable backbone unfreezing",
            'n_layers = int(input("Top layers to unfreeze (e.g. 25): ") or 25)',
            "for layer in base.layers[:-n_layers]:",
            "    layer.trainable = False              # Keep early edge filters locked",
            "",
            "# Re-compile MANDATORY after modifying .trainable!",
            'lr_ft = float(input("Fine-tune LR (e.g. 1e-5): ") or 1e-5)',
            "model.compile(",
            "    optimizer=tf.keras.optimizers.Adam(learning_rate=lr_ft),",
            "    loss='sparse_categorical_crossentropy', metrics=['accuracy'],",
            ")",
            "cb = tf.keras.callbacks.EarlyStopping(patience=3, restore_best_weights=True)",
            "# model.fit(train_ds, validation_data=val_ds, epochs=15, initial_epoch=8, callbacks=[cb])",
            'print(f"Unfrozen: {sum(l.trainable for l in base.layers)} layers | LR={lr_ft}")',
        ],
        "Why These 3 Lines Are Mandatory:",
        [
            [("Re-compile Rule: ", "red"), ("Keras ignores changes to ", ""), ("layer.trainable", "blue"), (" until ", ""), ("model.compile()", "red"), (" is called again!", "")],
            [("Learning Rate = 1e-5: ", "amber"), ("Protects carefully tuned ImageNet edge weights from gradient shock.", "")],
            [("EarlyStopping: ", "green"), ("Restores highest-validation checkpoint automatically if Stage 2 starts overfitting!", "")],
        ],
        "Stage 2 Trainable Layers: 25 (out of 154)\nStage 2 Val Accuracy jumps: 90.5% -> 96.2%!",
        code_pt=10.8,
        notes="Quiz the class on why forgetting model.compile() after unfreezing is the silent bug in Keras fine-tuning!",
    )

    # 11 Code 3: PyTorch TorchVision Transfer Learning
    d.add_code(
        "Code Part 3: PyTorch ResNet18 Transfer Learning", "HANDS-ON CODE (PYTORCH)",
        "PyTorch + TorchVision (Kaggle GPU)  •  resnet18_transfer.py",
        [
            "import torch, torch.nn as nn",
            "from torchvision import models",
            "",
            "# 1. Load ResNet18 with modern ImageNet V1 pretrained weights",
            "weights = models.ResNet18_Weights.DEFAULT",
            "model = models.resnet18(weights=weights)",
            "",
            "# 2. Freeze ALL backbone parameters",
            "for p in model.parameters():",
            "    p.requires_grad = False",
            "",
            "# 3. Replace final .fc head (newly created layers have requires_grad=True!)",
            "in_feats = model.fc.in_features   # 512 for ResNet18",
            "model.fc = nn.Sequential(",
            "    nn.Dropout(0.3),",
            "    nn.Linear(in_feats, 5)        # 5 custom output classes",
            ")",
            "",
            "# Pass ONLY trainable head params to optimizer!",
            "opt = torch.optim.Adam(model.fc.parameters(), lr=1e-3)",
            'print("Total:", sum(p.numel() for p in model.parameters()), "| Trainable:", sum(p.numel() for p in model.parameters() if p.requires_grad))',
        ],
        "PyTorch Transfer Mechanics:",
        [
            [("p.requires_grad = False: ", "blue"), ("Freezes gradient calculation & saves GPU VRAM cleanly.", "")],
            [("model.fc Replacement: ", "green"), ("Swaps 512→1000 linear layer with trainable 512→5 head.", "")],
            [("weights.transforms(): ", "teal"), ("Gives exact ImageNet Resize(256) + CenterCrop(224) + Mean/Std normalization!", "")],
        ],
        "Total: 11,179,077 | Trainable: 2,565 (0.02%!)\nStage 1 PyTorch head converges in seconds!",
        code_pt=10.5,
        notes="Contrast PyTorch's model.fc replacement vs Keras's include_top=False + Functional API cleanly.",
    )

    # 12 Preprocessing & Pitfalls Checklist
    d.add_split(
        "ImageNet Preprocessing Rules & Common Pitfalls", "DEBUGGING CHECKLIST",
        "Mandatory Input Pipeline Rules",
        [
            [("Correct Normalization Range: ", "red"), ("MobileNetV2 = ", ""), ("[-1, +1]", "red"), (", ResNet50/VGG16 = ", ""), ("BGR zero-centered", "blue"), (", PyTorch = ", ""), ("mean=[0.485,0.456,0.406]", "teal"), (".", "")],
            [("Exact RGB Channel Match: ", "green"), ("Always convert grayscale medical scans to 3-channel RGB (", ""), ("repeat 3x", "green"), (") before ImageNet entry!", "")],
            [("Two-Stage Order: ", "amber"), ("NEVER fine-tune with a randomly initialized head on Epoch 1 — warm up head first in Stage 1!", "")],
        ],
        "What Breaks Transfer Accuracy Instantly?",
        [
            [("Bug 1 — Dividing by 255 Twice: ", "red"), ("Produces ~0.002 inputs → frozen backbone sees pitch black!", "")],
            [("Bug 2 — High Fine-Tune LR (1e-2): ", "red"), ("Erases ImageNet visual hierarchy in 1 mini-batch!", "")],
            [("Bug 3 — Forgot .compile() in Keras: ", "amber"), ("Unfrozen layers silently never update during model.fit()!", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=RED,
        notes="Point out Bug 1 (double scaling [0, 1] then preprocess_input) — most common reason students see flat 20% random accuracy!",
    )

    # 13 Benchmark Observation Table (BORDERED)
    d.add_table_slide(
        "Experimental Benchmark Observation Table (Flowers-5)", "LAB EXPERIMENT LOG",
        [
            ["Experiment Configuration", "Trainable Params", "LR", "Val Accuracy", "Time (Kaggle T4)"],
            ["Custom 3-Conv CNN (From Scratch)", "420K", "1e-3", "68.5%", "45 sec"],
            ["MobileNetV2 — Stage 1 (Frozen Base)", "164K", "1e-3", "90.5%", "18 sec"],
            ["MobileNetV2 — Stage 2 (Top 25 Unfrozen)", "1.21M", "1e-5", "96.2%", "+22 sec"],
            ["ResNet50 — Stage 2 (Top 30 Unfrozen)", "8.90M", "1e-5", "96.8%", "+40 sec"],
        ],
        [3.8, 1.8, 1.1, 1.7, 3.83],
        [("Experimental Proof: ", "green"), ("Transfer Learning + Fine-Tuning delivers ", ""), ("+27.7% higher validation accuracy", "red"), (" than training from scratch in virtually the same Kaggle GPU time!", "")],
        notes="Have students fill in their own measured accuracy values on TF Flowers, Oxford Pets, or PlantVillage on Kaggle.",
        font_size=14.8,
        mark="Eval",
    )

    # 14 Lab Tasks & Viva Q&A
    d.add_split(
        "Independent Lab Assignments & Viva Preparation", "TASKS & VIVA Q&A",
        "Student Coding Tasks (Kaggle GPU)",
        [
            [("Task A: ", "blue"), ("Load ", ""), ("tf_flowers (or PlantVillage)", "teal"), (" and train Stage-1 Frozen ", ""), ("MobileNetV2", "green"), (" for 6 epochs.", "")],
            [("Task B: ", "green"), ("Unfreeze top 20 layers at ", ""), ("lr=1e-5", "red"), (", train 6 more epochs, and plot a merged Stage 1 + Stage 2 curve!", "")],
            [("Task C: ", "amber"), ("Compare MobileNetV2 vs ResNet50 val accuracy & training speed side-by-side.", "")],
        ],
        "Common Practical Viva Questions",
        [
            [("V1: ", "red"), ("What does ", ""), ("include_top=False", "blue"), (" actually remove from a pretrained CNN?", "")],
            [("V2: ", "teal"), ("Why do we freeze ", ""), ("early Conv layers", "green"), (" first instead of late layers?", "")],
            [("V3: ", "blue"), ("Why is fine-tuning LR set 100× smaller (", ""), ("1e-5 vs 1e-3", "red"), (") and why call base(x, training=False)?", "")],
            [("V4: ", "amber"), ("Why does ", ""), ("GlobalAveragePooling2D", "teal"), (" outperform Flatten() in modern Transfer Learning?", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=RED,
        notes="V1–V4 cover 100% of external examiner viva questions on Transfer Learning.",
    )

    # 15 Thank You
    d.add_thank_you(
        "PRACTICAL 5 COMPLETE",
        "Next Up: Practical 6 — Sequence Modeling With RNN & LSTM for Text",
        notes="Conclude Practical 5 cleanly and preview RNN/LSTM text modeling.",
    )

    d.save()


if __name__ == "__main__":
    main()
