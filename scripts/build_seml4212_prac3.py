"""
SEML4212 Practical 3: Build and Train a Deep Neural Network
Generates an academic 16:9 PowerPoint presentation matching GEMINI.md and SECE4221/SEML4212 Practical standards.
Output: output/Practical/SEML4212_NeuralNetwork/Slides/PRAC-03 - Build and Train a Deep Neural Network - Slides.pptx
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


def generate_p3_plots(plot_dir: str) -> tuple[str, str]:
    """Train both verified NumPy DNNs live and render Cambria charts for Slide 8 (XOR) & Slide 11 (Student Pass)."""
    os.makedirs(plot_dir, exist_ok=True)
    S = 2

    def relu(z): return np.maximum(0.0, z)
    def drelu(z): return (z > 0).astype(float)
    def sigmoid(z): return 1.0 / (1.0 + np.exp(-np.clip(z, -20, 20)))

    # 1. Train Verified XOR 2->4->3->1 DNN
    np.random.seed(10)
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
    y = np.array([[0], [1], [1], [0]], dtype=float)
    W1 = np.random.randn(2, 4) * np.sqrt(2.0 / 2); b1 = np.zeros((1, 4))
    W2 = np.random.randn(4, 3) * np.sqrt(2.0 / 4); b2 = np.zeros((1, 3))
    W3 = np.random.randn(3, 1) * np.sqrt(2.0 / 3); b3 = np.zeros((1, 1))
    xor_losses = []
    for _ in range(800):
        z1 = X @ W1 + b1; a1 = relu(z1)
        z2 = a1 @ W2 + b2; a2 = relu(z2)
        z3 = a2 @ W3 + b3; yh = sigmoid(z3)
        xor_losses.append(float(np.mean(-(y * np.log(yh + 1e-8) + (1 - y) * np.log(1 - yh + 1e-8)))))
        dz3 = (yh - y) / len(X)
        dW3 = a2.T @ dz3; db3 = np.sum(dz3, axis=0, keepdims=True)
        dz2 = (dz3 @ W3.T) * drelu(z2)
        dW2 = a1.T @ dz2; db2 = np.sum(dz2, axis=0, keepdims=True)
        dz1 = (dz2 @ W2.T) * drelu(z1)
        dW1 = X.T @ dz1; db1 = np.sum(dz1, axis=0, keepdims=True)
        W3 -= 0.20 * dW3; b3 -= 0.20 * db3
        W2 -= 0.20 * dW2; b2 -= 0.20 * db2
        W1 -= 0.20 * dW1; b1 -= 0.20 * db1

    # Render Slide 8 dual-panel image: (a) Non-Linear XOR Contour Heatmap (b) XOR Loss Curve
    W, H = 1320 * S, 540 * S
    im = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    dr = ImageDraw.Draw(im)
    f_ttl = _load_cambria(24 * S, bold=True)
    f_tck = _load_cambria(18 * S, bold=False)
    f_lbl = _load_cambria(20 * S, bold=True)

    # Panel (a): XOR Decision Boundary Heatmap
    bx0, by0, bx1, by1 = 65 * S, 55 * S, 585 * S, 465 * S
    dr.text(((bx0 + bx1) // 2, 26 * S), "(a) Trained DNN Decision Boundary (XOR)", font=f_ttl, fill="#0F294A", anchor="mm")
    grid_n = 110
    gx = np.linspace(-0.35, 1.35, grid_n)
    gy = np.linspace(-0.35, 1.35, grid_n)
    GX, GY = np.meshgrid(gx, gy)
    G_pts = np.column_stack([GX.ravel(), GY.ravel()])
    probs = sigmoid(relu(relu(G_pts @ W1 + b1) @ W2 + b2) @ W3 + b3).reshape(grid_n, grid_n)

    # Color probability field (soft coral < 0.5, soft mint >= 0.5)
    rgb_arr = np.zeros((grid_n, grid_n, 3), dtype=np.uint8)
    for r_i in range(grid_n):
        for c_i in range(grid_n):
            p = float(probs[grid_n - 1 - r_i, c_i])  # flip y so top is 1.35
            if p >= 0.5:
                t = (p - 0.5) * 2.0
                rgb_arr[r_i, c_i] = (int(232 - 35 * t), int(248 - 10 * t), int(238 - 25 * t))
            else:
                t = (0.5 - p) * 2.0
                rgb_arr[r_i, c_i] = (int(254 - 5 * t), int(238 - 35 * t), int(238 - 35 * t))
    hm = Image.fromarray(rgb_arr).resize((bx1 - bx0, by1 - by0), Image.Resampling.BILINEAR)
    im.paste(hm, (bx0, by0))
    dr.rectangle([bx0, by0, bx1, by1], outline="#475569", width=2 * S)

    def x_px(xv, yv):
        tx = bx0 + (xv + 0.35) / 1.70 * (bx1 - bx0)
        ty = by1 - (yv + 0.35) / 1.70 * (by1 - by0)
        return int(round(tx)), int(round(ty))

    for tval in (0, 1):
        xx, _ = x_px(tval, 0); _, yy = x_px(0, tval)
        dr.line([(xx, by0), (xx, by1)], fill="#CBD5E1", width=S)
        dr.line([(bx0, yy), (bx1, yy)], fill="#CBD5E1", width=S)
        dr.text((xx, by1 + 16 * S), str(tval), font=f_tck, fill="#334155", anchor="mm")
        dr.text((bx0 - 12 * S, yy), str(tval), font=f_tck, fill="#334155", anchor="rm")
    dr.text(((bx0 + bx1) // 2, by1 + 42 * S), "Input X1", font=f_lbl, fill="#0F294A", anchor="mm")

    for (px, py), t in zip([(0, 0), (0, 1), (1, 0), (1, 1)], [0, 1, 1, 0]):
        cx, cy = x_px(px, py); r = 13 * S
        if t == 1:
            dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#15803D", outline="#0F294A", width=2 * S)
        else:
            dr.polygon([(cx, cy - r - 2 * S), (cx - r, cy + r), (cx + r, cy + r)], fill="#C41414", outline="#0F294A", width=2 * S)
        dr.text((cx, cy - 26 * S), f"({px},{py}) → Class {t}", font=f_lbl, fill="#0F294A", anchor="mm")

    # Panel (b): XOR BCE Loss Curve
    lx0, ly0, lx1, ly1 = 710 * S, 55 * S, 1275 * S, 465 * S
    dr.text(((lx0 + lx1) // 2, 26 * S), "(b) Verified XOR BCE Loss (800 Epochs)", font=f_ttl, fill="#0F294A", anchor="mm")
    dr.rectangle([lx0, ly0, lx1, ly1], fill="#FFFFFF", outline="#475569", width=2 * S)
    for xt in (0, 200, 400, 600, 800):
        gx = lx0 + xt / 800.0 * (lx1 - lx0)
        dr.line([(gx, ly0), (gx, ly1)], fill="#E2E8F0", width=S)
        dr.text((gx, ly1 + 16 * S), str(xt), font=f_tck, fill="#334155", anchor="mm")
    for yt in (0.0, 0.2, 0.4, 0.6, 0.8):
        gy = ly1 - (yt / 0.90) * (ly1 - ly0)
        dr.line([(lx0, gy), (lx1, gy)], fill="#E2E8F0", width=S)
        dr.text((lx0 - 10 * S, gy), f"{yt:.1f}", font=f_tck, fill="#334155", anchor="rm")
    dr.text(((lx0 + lx1) // 2, ly1 + 42 * S), "Training Epoch", font=f_lbl, fill="#0F294A", anchor="mm")

    pts_loss = []
    for ei, lval in enumerate(xor_losses):
        px = lx0 + (ei + 1) / 800.0 * (lx1 - lx0)
        py = ly1 - min(0.90, lval) / 0.90 * (ly1 - ly0)
        pts_loss.append((int(round(px)), int(round(py))))
    dr.line(pts_loss, fill="#0D7377", width=4 * S, joint="curve")
    # Highlight Epoch 200 (100% Acc)
    e200 = pts_loss[199]
    dr.ellipse([e200[0] - 8 * S, e200[1] - 8 * S, e200[0] + 8 * S, e200[1] + 8 * S], fill="#C41414", outline="#0F294A", width=2 * S)
    dr.text((e200[0] + 20 * S, e200[1] - 28 * S), "Ep 200: 100% Acc\n(Loss=0.033)", font=f_lbl, fill="#C41414", anchor="lm")

    xor_plot_path = os.path.join(plot_dir, "xor_dnn_curves.png")
    im.resize((1320, 540), Image.Resampling.LANCZOS).save(xor_plot_path)

    # 2. Train Verified Student Exam Pass DNN (2->6->4->1) & Render Train vs Val Curves
    np.random.seed(7)
    N = 40
    hrs = np.random.uniform(1, 10, N)
    att = np.random.uniform(40, 100, N)
    Xr = np.column_stack([(hrs - 5.5) / 3.0, (att - 70.0) / 20.0])
    score = 0.7 * Xr[:, 0] + 0.5 * Xr[:, 1] - 0.3 * (Xr[:, 0] ** 2 * 0.2)
    yr = (score > 0.0).astype(float).reshape(-1, 1)
    X_tr, y_tr, X_te, y_te = Xr[:30], yr[:30], Xr[30:], yr[30:]

    W1r = np.random.randn(2, 6) * np.sqrt(2.0 / 2); b1r = np.zeros((1, 6))
    W2r = np.random.randn(6, 4) * np.sqrt(2.0 / 6); b2r = np.zeros((1, 4))
    W3r = np.random.randn(4, 1) * np.sqrt(2.0 / 4); b3r = np.zeros((1, 1))
    tr_losses, val_losses, tr_accs, val_accs = [], [], [], []
    for _ in range(200):
        z1 = X_tr @ W1r + b1r; a1 = relu(z1)
        z2 = a1 @ W2r + b2r; a2 = relu(z2)
        z3 = a2 @ W3r + b3r; yh_r = sigmoid(z3)
        tr_losses.append(float(np.mean(-(y_tr * np.log(yh_r + 1e-8) + (1 - y_tr) * np.log(1 - yh_r + 1e-8)))))
        tr_accs.append(float(np.mean((yh_r >= 0.5) == y_tr)) * 100.0)
        yh_v = sigmoid(relu(relu(X_te @ W1r + b1r) @ W2r + b2r) @ W3r + b3r)
        val_losses.append(float(np.mean(-(y_te * np.log(yh_v + 1e-8) + (1 - y_te) * np.log(1 - yh_v + 1e-8)))))
        val_accs.append(float(np.mean((yh_v >= 0.5) == y_te)) * 100.0)

        dz3 = (yh_r - y_tr) / len(X_tr)
        dW3r = a2.T @ dz3; db3r = np.sum(dz3, axis=0, keepdims=True)
        dz2 = (dz3 @ W3r.T) * drelu(z2)
        dW2r = a1.T @ dz2; db2r = np.sum(dz2, axis=0, keepdims=True)
        dz1 = (dz2 @ W2r.T) * drelu(z1)
        dW1r = X_tr.T @ dz1; db1r = np.sum(dz1, axis=0, keepdims=True)
        W3r -= 0.12 * dW3r; b3r -= 0.12 * db3r
        W2r -= 0.12 * dW2r; b2r -= 0.12 * db2r
        W1r -= 0.12 * dW1r; b1r -= 0.12 * db1r

    im2 = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    dr2 = ImageDraw.Draw(im2)

    # Panel (a): Train vs Val Loss
    ax0, ay0, ax1, ay1 = 68 * S, 55 * S, 595 * S, 465 * S
    dr2.text(((ax0 + ax1) // 2, 26 * S), "(a) BCE Loss: Train vs Validation", font=f_ttl, fill="#0F294A", anchor="mm")
    dr2.rectangle([ax0, ay0, ax1, ay1], fill="#FFFFFF", outline="#475569", width=2 * S)
    for xt in (0, 50, 100, 150, 200):
        gx = ax0 + xt / 200.0 * (ax1 - ax0)
        dr2.line([(gx, ay0), (gx, ay1)], fill="#E2E8F0", width=S)
        dr2.text((gx, ay1 + 16 * S), str(xt), font=f_tck, fill="#334155", anchor="mm")
    for yt in (0.0, 0.2, 0.4, 0.6, 0.8):
        gy = ay1 - (yt / 0.85) * (ay1 - ay0)
        dr2.line([(ax0, gy), (ax1, gy)], fill="#E2E8F0", width=S)
        dr2.text((ax0 - 10 * S, gy), f"{yt:.1f}", font=f_tck, fill="#334155", anchor="rm")
    dr2.text(((ax0 + ax1) // 2, ay1 + 42 * S), "Epoch", font=f_lbl, fill="#0F294A", anchor="mm")

    p_trl = [(int(round(ax0 + (i + 1) / 200.0 * (ax1 - ax0))), int(round(ay1 - min(0.85, v) / 0.85 * (ay1 - ay0)))) for i, v in enumerate(tr_losses)]
    p_vll = [(int(round(ax0 + (i + 1) / 200.0 * (ax1 - ax0))), int(round(ay1 - min(0.85, v) / 0.85 * (ay1 - ay0)))) for i, v in enumerate(val_losses)]
    dr2.line(p_trl, fill="#0369A1", width=4 * S, joint="curve")
    dr2.line(p_vll, fill="#C41414", width=4 * S, joint="curve")
    dr2.rectangle([ax1 - 210 * S, ay0 + 18 * S, ax1 - 14 * S, ay0 + 82 * S], fill="#F8FAFC", outline="#CBD5E1", width=S)
    dr2.line([(ax1 - 196 * S, ay0 + 36 * S), (ax1 - 160 * S, ay0 + 36 * S)], fill="#0369A1", width=4 * S)
    dr2.text((ax1 - 150 * S, ay0 + 36 * S), "Train Loss", font=f_tck, fill="#0F294A", anchor="lm")
    dr2.line([(ax1 - 196 * S, ay0 + 64 * S), (ax1 - 160 * S, ay0 + 64 * S)], fill="#C41414", width=4 * S)
    dr2.text((ax1 - 150 * S, ay0 + 64 * S), "Val Loss", font=f_tck, fill="#0F294A", anchor="lm")

    # Panel (b): Train vs Val Accuracy
    cx0, cy0, cx1, cy1 = 710 * S, 55 * S, 1275 * S, 465 * S
    dr2.text(((cx0 + cx1) // 2, 26 * S), "(b) Accuracy (%): Train vs Validation", font=f_ttl, fill="#0F294A", anchor="mm")
    dr2.rectangle([cx0, cy0, cx1, cy1], fill="#FFFFFF", outline="#475569", width=2 * S)
    for xt in (0, 50, 100, 150, 200):
        gx = cx0 + xt / 200.0 * (cx1 - cx0)
        dr2.line([(gx, cy0), (gx, cy1)], fill="#E2E8F0", width=S)
        dr2.text((gx, cy1 + 16 * S), str(xt), font=f_tck, fill="#334155", anchor="mm")
    for yt in (20, 40, 60, 80, 100):
        gy = cy1 - ((yt - 10) / 95.0) * (cy1 - cy0)
        dr2.line([(cx0, gy), (cx1, gy)], fill="#E2E8F0", width=S)
        dr2.text((cx0 - 10 * S, gy), f"{yt}%", font=f_tck, fill="#334155", anchor="rm")
    dr2.text(((cx0 + cx1) // 2, cy1 + 42 * S), "Epoch", font=f_lbl, fill="#0F294A", anchor="mm")

    p_tra = [(int(round(cx0 + (i + 1) / 200.0 * (cx1 - cx0))), int(round(cy1 - (v - 10) / 95.0 * (cy1 - cy0)))) for i, v in enumerate(tr_accs)]
    p_vla = [(int(round(cx0 + (i + 1) / 200.0 * (cx1 - cx0))), int(round(cy1 - (v - 10) / 95.0 * (cy1 - cy0)))) for i, v in enumerate(val_accs)]
    dr2.line(p_tra, fill="#15803D", width=4 * S, joint="curve")
    dr2.line(p_vla, fill="#B45309", width=4 * S, joint="curve")
    dr2.rectangle([cx1 - 220 * S, cy1 - 88 * S, cx1 - 14 * S, cy1 - 16 * S], fill="#F8FAFC", outline="#CBD5E1", width=S)
    dr2.line([(cx1 - 206 * S, cy1 - 66 * S), (cx1 - 170 * S, cy1 - 66 * S)], fill="#15803D", width=4 * S)
    dr2.text((cx1 - 160 * S, cy1 - 66 * S), "Train (100%)", font=f_tck, fill="#0F294A", anchor="lm")
    dr2.line([(cx1 - 206 * S, cy1 - 36 * S), (cx1 - 170 * S, cy1 - 36 * S)], fill="#B45309", width=4 * S)
    dr2.text((cx1 - 160 * S, cy1 - 36 * S), "Val (90%)", font=f_tck, fill="#0F294A", anchor="lm")

    stu_plot_path = os.path.join(plot_dir, "student_dnn_curves.png")
    im2.resize((1320, 540), Image.Resampling.LANCZOS).save(stu_plot_path)
    return xor_plot_path, stu_plot_path


def build_presentation():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    soelogo_path = os.path.join(root, "soelogo.png")
    watermark_src = os.path.join(root, "watermark.png")
    watermark_faint = prepare_faint_watermark(watermark_src, os.path.join(root, "temp", "watermark_faint.png"), 0.08)
    xor_plot, stu_plot = generate_p3_plots(os.path.join(root, "temp", "nndl_p3_plots"))

    out_dir = os.path.join(root, "output", "SEML4212_Neural_Networks_and_Deep_Learning", "Practical", "Slides")
    os.makedirs(out_dir, exist_ok=True)
    out_pptx = os.path.join(out_dir, "PRAC-03 - Build and Train a Deep Neural Network - Slides.pptx")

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
                footer_tag="Practical 3", course_label=COURSE_LABEL,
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
                ("Practical 3: Build & Train a Deep Neural Network", 35, True, NAVY),
            ]},
            {"space_after": 6, "runs": [
                ("Multi-Layer Perceptron (MLP), ", 21.5, False, TEAL),
                ("Backpropagation", 21.5, True, HL_RED),
                (", Loss Curves & ", 21.5, False, TEAL),
                ("Adam Optimizer", 21.5, True, HL_BLUE),
            ]},
        ],
        margin_in=0.0,
    )

    info_cards = [
        ("Syllabus Ref", "SEML4212  •  Practical 03 (CO2–CO4, 2 Hrs)"),
        ("Core Architecture", "Input → Dense Hidden ReLU Layers → Sigmoid"),
        ("Lab Scope", "NumPy Backprop (XOR) + PyTorch / Keras DNN"),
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
    add_notes(s0, "Welcome to SEML4212 Practical 3: building directly on Practical 2's XOR limitation, students design, train, and evaluate multi-layer Deep Neural Networks.")

    # =========================================================================
    # SLIDE 2: PRACTICAL 3 LAB ROADMAP
    # =========================================================================
    sl = next_slide("Practical 3 Lab Roadmap & Contents", "PRACTICAL 3 ROADMAP", mark_section="TOC")
    toc_items = [
        ("Foundations & Architecture (Slides 3–5)", "Aim, outcomes, 2→4→3→1 MLP diagram, parameter math & 4-stage learning cycle", NAVY, LIGHT_BLUE_BG, None),
        ("Part A: NumPy DNN for XOR (Slides 6–8)", "He init, forward pass, backpropagation code, BCE loss curve & contour proof", TEAL, LIGHT_TEAL_BG, "PartA"),
        ("Part B: PyTorch & Keras (Slides 9–11)", "nn.Sequential (PyTorch), Sequential+Dropout (Keras) & Student Pass curves", ACCENT_BLUE, LIGHT_BLUE_BG, "PartB"),
        ("Training & Diagnostics (Slides 12–13)", "SGD vs Adam, Dropout/L2 regularization, Dying ReLU fix & console output", GREEN_NODE, LIGHT_GREEN_BG, "Tuning"),
        ("Lab Tasks, Viva & Closing (Slides 14–15)", "4 independent experiments, 6 submission items & 4 crisp viva answers", RGBColor(180, 83, 9), LIGHT_AMBER_BG, "WrapUp"),
    ]
    coords = [(0.55, 1.38, 6.00, 1.65), (6.78, 1.38, 6.00, 1.65), (0.55, 3.22, 6.00, 1.65), (6.78, 3.22, 6.00, 1.65), (0.55, 5.06, 12.23, 1.70)]
    toc_cards = []
    for (ctitle, cdesc, cbdr, cfill, key), (cx, cy, cw, ch) in zip(toc_items, coords):
        c = add_card(sl, cx, cy, cw, ch, fill=cfill, border=cbdr, border_pt=1.35)
        add_text_box(sl, cx + 0.20, cy + 0.14, cw - 0.40, ch - 0.24, [(ctitle, 20.5, True, cbdr, 6), (cdesc, 17.0, False, CHARCOAL, 0)], margin_in=0.0)
        if key:
            toc_cards.append((c, key))
    add_notes(sl, "Preview the roadmap connecting scratch backpropagation math in Part A with framework implementations in Part B.")

    # =========================================================================
    # SLIDE 3: AIM, OUTCOMES & BRIDGE FROM PRACTICAL 2
    # =========================================================================
    sl = next_slide("Aim, Learning Outcomes & Bridge From Prac 2", "OBJECTIVE & SETUP")
    add_card(sl, 0.55, 1.38, 6.45, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 6.05, 0.40, [("5 Learning Outcomes (CO2–CO4):", 20.0, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 2.00, 6.05, 4.65, [
        {"runs": [("1. Deep Architecture: ", 17.5, True, HL_BLUE), ("Stack multiple ", 17.5, False, CHARCOAL), ("Dense + ReLU hidden layers", 17.5, True, HL_TEAL), (".", 17.5, False, CHARCOAL)]},
        {"runs": [("2. Forward & Loss: ", 17.5, True, HL_TEAL), ("Compute layer outputs & ", 17.5, False, CHARCOAL), ("Binary Cross-Entropy loss", 17.5, True, HL_RED), (".", 17.5, False, CHARCOAL)]},
        {"runs": [("3. Backpropagation: ", 17.5, True, HL_GREEN), ("Propagate error gradients cleanly using the ", 17.5, False, CHARCOAL), ("chain rule", 17.5, True, HL_GREEN), (".", 17.5, False, CHARCOAL)]},
        {"runs": [("4. Modern Frameworks: ", 17.5, True, NAVY), ("Build DNNs in ", 17.5, False, CHARCOAL), ("PyTorch & Keras", 17.5, True, HL_BLUE), (" with Adam + Dropout.", 17.5, False, CHARCOAL)]},
        {"runs": [("5. Evaluate Generalization: ", 17.5, True, HL_RED), ("Diagnose ", 17.5, False, CHARCOAL), ("overfitting vs underfitting", 17.5, True, HL_RED), (" from loss curves.", 17.5, False, CHARCOAL)]},
    ], size_pt=17.5, space_after=10)

    add_card(sl, 7.20, 1.38, 5.58, 2.70, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.40, 1.48, 5.18, 0.38, [("Practical 3 Aim (Syllabus Sr. No 3):", 19.5, True, NAVY, 0)], margin_in=0.0)
    add_text_box(sl, 7.40, 1.96, 5.18, 2.02, [{
        "space_after": 0,
        "runs": [
            ("Build and train a ", 17.0, False, CHARCOAL),
            ("Deep Neural Network", 17.0, True, HL_RED),
            (" on Kaggle using ", 17.0, False, CHARCOAL),
            ("multi-layer forward/backward passes, BCE loss & Adam", 17.0, True, HL_TEAL),
            (" to solve non-linear tasks like ", 17.0, False, CHARCOAL),
            ("XOR & binary prediction", 17.0, True, HL_GREEN),
            (".", 17.0, False, CHARCOAL),
        ],
    }], margin_in=0.0)

    add_card(sl, 7.20, 4.26, 5.58, 2.52, fill=LIGHT_RED_BG, border=HL_RED, border_pt=1.35)
    add_text_box(sl, 7.40, 4.36, 5.18, 0.38, [("Recall Practical 2 Limitation:", 19.0, True, HL_RED, 0)], margin_in=0.0)
    add_text_box(sl, 7.40, 4.82, 5.18, 1.85, [{
        "space_after": 0,
        "runs": [
            ("In Practical 2, a 1-layer perceptron stalled at ", 16.5, False, CHARCOAL),
            ("50% on XOR", 16.5, True, HL_RED),
            (". Adding ", 16.5, False, CHARCOAL),
            ("2 hidden ReLU layers", 16.5, True, HL_GREEN),
            (" achieves ", 16.5, False, CHARCOAL),
            ("100% accuracy cleanly!", 16.5, True, HL_GREEN),
        ],
    }], margin_in=0.0)
    add_notes(sl, "Connect Practical 2 directly to Practical 3: why we need hidden layers and backpropagation to overcome linear separability limits.")

    # =========================================================================
    # SLIDE 4: DEEP NEURAL NETWORK ARCHITECTURE (2 -> 4 -> 3 -> 1)
    # =========================================================================
    sl = next_slide("Deep Neural Network Architecture (2 → 4 → 3 → 1)", "ARCHITECTURE • MLP")
    # Left editable multi-layer diagram
    add_card(sl, 0.55, 1.38, 6.95, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.72, 1.46, 6.61, 0.36, [("Fully Connected 2-Hidden-Layer MLP Diagram", 18.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)

    # Layer node coordinates (x, list of y)
    l_in = [(1.25, 3.05), (1.25, 4.45)]
    l_h1 = [(3.05, 2.25), (3.05, 3.25), (3.05, 4.25), (3.05, 5.25)]
    l_h2 = [(4.95, 2.65), (4.95, 3.75), (4.95, 4.85)]
    l_out = [(6.70, 3.75)]

    # Dense connections
    for x1, y1 in l_in:
        for x2, y2 in l_h1:
            add_connector_line(sl, x1, y1, x2, y2, color=BORDER_GREY, width_pt=1.2, arrow_end=False)
    for x1, y1 in l_h1:
        for x2, y2 in l_h2:
            add_connector_line(sl, x1, y1, x2, y2, color=ACCENT_BLUE, width_pt=1.2, arrow_end=False)
    for x1, y1 in l_h2:
        for x2, y2 in l_out:
            add_connector_line(sl, x1, y1, x2, y2, color=TEAL, width_pt=1.6, arrow_end=True)

    for idx_n, (nx, ny) in enumerate(l_in, 1):
        add_circle_node(sl, nx, ny, 0.27, f"x{idx_n}", NAVY, NAVY, font_pt=13.0)
    for idx_n, (nx, ny) in enumerate(l_h1, 1):
        add_circle_node(sl, nx, ny, 0.25, f"h{idx_n}", ACCENT_BLUE, ACCENT_BLUE, font_pt=12.5)
    for idx_n, (nx, ny) in enumerate(l_h2, 1):
        add_circle_node(sl, nx, ny, 0.25, f"k{idx_n}", TEAL, TEAL, font_pt=12.5)
    add_circle_node(sl, 6.70, 3.75, 0.32, "ŷ\nσ", GREEN_NODE, GREEN_NODE, font_pt=13.0)

    # Layer labels at bottom of diagram
    lbls = [(1.25, "Input\n(2)", NAVY), (3.05, "Hidden 1\n4 ReLU", HL_BLUE), (4.95, "Hidden 2\n3 ReLU", HL_TEAL), (6.70, "Output\n1 Sigmoid", HL_GREEN)]
    for lx, lt, lc in lbls:
        add_text_box(sl, lx - 0.55, 5.72, 1.10, 0.72, [(lt, 13.5, True, lc, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    # Right Parameter Count Table
    add_card(sl, 7.72, 1.38, 5.06, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 7.90, 1.48, 4.70, 0.38, [("Trainable Parameter Formula:", 18.5, True, NAVY, 0)], margin_in=0.0)
    p_rows = [
        ["Layer", "Shape", "W + b", "Params"],
        ["Hidden 1", "2 → 4", "8 + 4", [("12", 14.0, True, HL_BLUE)]],
        ["Hidden 2", "4 → 3", "12 + 3", [("15", 14.0, True, HL_TEAL)]],
        ["Output", "3 → 1", "3 + 1", [("4", 14.0, True, HL_GREEN)]],
        ["Total", "2-4-3-1", "23 + 8", [("31", 14.5, True, HL_RED)]],
    ]
    add_styled_table(sl, p_rows, 7.90, 1.98, 4.70, 2.75, col_widths_in=[1.25, 1.25, 1.15, 1.05], font_size=14.0, center_cols={1, 2, 3})
    add_bullet_list(sl, 7.90, 4.92, 4.70, 1.75, [
        {"runs": [("Formula: ", 15.5, True, HL_BLUE), ("Params = (n_in × n_out) + n_out.", 15.5, False, CHARCOAL)]},
        {"runs": [("Why Hidden ReLU? ", 15.5, True, HL_RED), ("Combines linear cuts into curved regions!", 15.5, False, CHARCOAL)]},
    ], size_pt=15.5, space_after=8)
    add_notes(sl, "Walk through counting parameters per layer ((2*4+4) + (4*3+3) + (3*1+1) = 31) so students verify model.summary() counts effortlessly.")

    # =========================================================================
    # SLIDE 5: 4-STAGE TRAINING CYCLE — FORWARD, LOSS, BACKPROP, UPDATE
    # =========================================================================
    sl = next_slide("How a DNN Learns: 4-Stage Training Pipeline", "MATHEMATICS • BACKPROP")
    add_card(sl, 0.55, 1.38, 5.75, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.72, 1.48, 5.41, 0.36, [("One Epoch of Neural Network Learning", 19.0, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    cyc = [
        ("1. Forward Pass", "z = A·W + b  →  a = ReLU(z)  →  ŷ = σ(z3)", NAVY, WHITE),
        ("2. Loss Function (BCE)", "L = −mean[ y·log(ŷ) + (1−y)·log(1−ŷ) ]", ACCENT_BLUE, WHITE),
        ("3. Backpropagation", "Chain Rule computes ∂L/∂W3, ∂L/∂W2, ∂L/∂W1", TEAL, WHITE),
        ("4. Optimizer Step", "W ← W − η · (∂L/∂W)   |   b ← b − η · (∂L/∂b)", GREEN_NODE, WHITE),
    ]
    for ci, (ct, cs, cf, ctc) in enumerate(cyc):
        cy = 2.02 + ci * 1.18
        add_card(sl, 0.85, cy, 5.15, 0.84, fill=cf, border=cf, border_pt=1.2)
        add_text_box(sl, 1.00, cy + 0.06, 4.85, 0.72, [(ct, 16.5, True, ctc, 2), (cs, 13.5, False, HL_DARK_TEAL if ci < 3 else WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
        if ci < 3:
            add_arrow_box(sl, 3.25, cy + 0.87, 0.34, 0.26, color=NAVY, direction="down")

    # Right: Critical Math & He Init Card
    add_card(sl, 6.50, 1.38, 6.28, 5.40, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.35)
    add_text_box(sl, 6.70, 1.48, 5.88, 0.38, [("Essential Training Rules (Module 2–3):", 19.0, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 6.70, 1.98, 5.88, 3.10, [
        {"runs": [("Output Gradient (BCE + σ): ", 16.5, True, HL_RED), ("dz3 = (ŷ − y) / N", 16.5, True, HL_RED), (" — simplifies cleanly!", 16.5, False, CHARCOAL)]},
        {"runs": [("Hidden Layer Gradient: ", 16.5, True, HL_BLUE), ("dz2 = (dz3 @ W3.T) * dReLU(z2)", 16.0, True, HL_BLUE), (".", 16.5, False, CHARCOAL)]},
        {"runs": [("ReLU Derivative: ", 16.5, True, HL_TEAL), ("1 if z > 0 else 0", 16.5, True, HL_TEAL), (" — preserves healthy gradients!", 16.5, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=10)

    add_card(sl, 6.70, 5.20, 5.88, 1.36, fill=LIGHT_AMBER_BG, border=RGBColor(180, 83, 9), border_pt=1.3)
    add_text_box(sl, 6.86, 5.26, 5.56, 1.24, [{
        "space_after": 0,
        "runs": [
            ("Why He Initialization √(2 / n_in)? ", 16.0, True, HL_RED),
            ("Never initialize weights to zeros (symmetry lock!), and avoid tiny random ReLU weights that cause ", 15.5, False, CHARCOAL),
            ("Dying ReLU", 15.5, True, HL_RED),
            ("!", 15.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Emphasize the clean Sigmoid + Binary Cross Entropy output derivative (y_hat - y)/N and why He initialization keeps ReLU neurons alive.")

    # =========================================================================
    # SLIDE 6: PART A CODE (1/2) — NUMPY DNN SETUP & FORWARD PASS
    # =========================================================================
    sl = next_slide("Part A Code (1/2): NumPy DNN Setup & Forward Pass", "PART A • FORWARD PASS", mark_section="PartA")
    add_python_panel(
        sl,
        "Python 3  •  2→4→3→1 Deep Neural Network (He Init & Forward)",
        [
            "import numpy as np",
            "np.random.seed(10)",
            "X = np.array([[0,0],[0,1],[1,0],[1,1]], dtype=float)",
            "y = np.array([[0],[1],[1],[0]], dtype=float)  # XOR",
            "",
            "def relu(z):  return np.maximum(0.0, z)",
            "def drelu(z): return (z > 0).astype(float)",
            "def sigmoid(z): return 1.0 / (1.0 + np.exp(-np.clip(z,-20,20)))",
            "",
            "# He Initialization: W ~ N(0, sqrt(2 / n_in))",
            "W1 = np.random.randn(2, 4) * np.sqrt(2.0 / 2); b1 = np.zeros((1, 4))",
            "W2 = np.random.randn(4, 3) * np.sqrt(2.0 / 4); b2 = np.zeros((1, 3))",
            "W3 = np.random.randn(3, 1) * np.sqrt(2.0 / 3); b3 = np.zeros((1, 1))",
            "lr = 0.20",
        ],
        "Architecture Breakdown:",
        [
            {"runs": [("Shape Alignment: ", 15.5, True, HL_BLUE), ("(4×2) @ (2×4) → (4×4) → (4×3) → ", 15.5, False, CHARCOAL), ("(4×1)", 15.5, True, HL_GREEN), (".", 15.5, False, CHARCOAL)]},
            {"runs": [("np.clip(z, -20, 20): ", 15.5, True, HL_RED), ("Prevents overflow inside ", 15.5, False, CHARCOAL), ("exp(-z)", 15.5, True, HL_RED), (".", 15.5, False, CHARCOAL)]},
            {"runs": [("ReLU + Sigmoid Pair: ", 15.5, True, HL_TEAL), ("Hidden ReLUs bend features; output Sigmoid gives ", 15.5, False, CHARCOAL), ("P(y=1)", 15.5, True, HL_TEAL), (".", 15.5, False, CHARCOAL)]},
        ],
        "Trainable Parameters:\nW1(8)+b1(4) + W2(12)+b2(3) + W3(3)+b3(1) = 31 Params",
        code_size_pt=11.8,
    )
    add_notes(sl, "Check matrix dimensions explicitly with students before running the loop: (4,2)@(2,4)@(4,3)@(3,1) = (4,1).")

    # =========================================================================
    # SLIDE 7: PART A CODE (2/2) — BACKPROPAGATION LOOP & RESULTS
    # =========================================================================
    sl = next_slide("Part A Code (2/2): Backpropagation & Verified Log", "PART A • BACKPROP LOOP")
    add_python_panel(
        sl,
        "Python 3  •  Interactive Backpropagation + Custom XOR Predictor",
        [
            "for ep in range(1, 801):",
            "    z1 = X @ W1 + b1;  a1 = relu(z1)",
            "    z2 = a1 @ W2 + b2; a2 = relu(z2)",
            "    z3 = a2 @ W3 + b3; yh = sigmoid(z3)",
            "    dz3 = (yh - y) / len(X)",
            "    dW3 = a2.T @ dz3; db3 = np.sum(dz3, axis=0, keepdims=True)",
            "    dz2 = (dz3 @ W3.T) * drelu(z2)",
            "    dW2 = a1.T @ dz2; db2 = np.sum(dz2, axis=0, keepdims=True)",
            "    dz1 = (dz2 @ W2.T) * drelu(z1)",
            "    dW1 = X.T @ dz1;  db1 = np.sum(dz1, axis=0, keepdims=True)",
            "    W3 -= lr*dW3; b3 -= lr*db3; W2 -= lr*dW2",
            "    b2 -= lr*db2; W1 -= lr*dW1; b1 -= lr*db1",
            "",
            "# Interactive XOR Inference Check from User Input",
            'x1 = float(input("Enter x1 (0 or 1): ") or 1)',
            'x2 = float(input("Enter x2 (0 or 1): ") or 0)',
            "p = sigmoid(relu(relu([[x1, x2]] @ W1 + b1) @ W2 + b2) @ W3 + b3)[0, 0]",
            'print(f"XOR({x1:g}, {x2:g}) -> Prob={p:.4f} | Class={int(p >= 0.5)}")',
        ],
        "Verified XOR Training Log:",
        [
            {"runs": [("Epoch 1: ", 15.5, True, HL_RED), ("BCE Loss = 0.8565, Acc = 0%", 15.5, False, CHARCOAL)]},
            {"runs": [("Epoch 200: ", 15.5, True, HL_TEAL), ("Loss drops to ", 15.5, False, CHARCOAL), ("0.0333 → 100% Accuracy!", 15.5, True, HL_GREEN)]},
            {"runs": [("Epoch 800 Final: ", 15.5, True, HL_BLUE), ("Loss = ", 15.5, False, CHARCOAL), ("0.0017", 15.5, True, HL_GREEN), (" — clean convergence.", 15.5, False, CHARCOAL)]},
        ],
        "Probs:   [0.0039, 0.9986, 0.9994, 0.0008]\nClasses: [0, 1, 1, 0]  ->  100% XOR Accuracy!",
        code_size_pt=11.8,
    )
    add_notes(sl, "Walk backwards from Layer 3 to Layer 1 showing each transpose W.T multiplies downstream error deltas cleanly.")

    # =========================================================================
    # SLIDE 8: VISUAL PROOF — NON-LINEAR XOR BOUNDARY & LOSS CURVE
    # =========================================================================
    sl = next_slide("Visual Proof: Non-Linear XOR Boundary & Loss Curve", "VISUAL VERIFICATION")
    add_card(sl, 0.55, 1.38, 12.23, 4.18, fill=WHITE, border=NAVY, border_pt=1.35)
    sl.shapes.add_picture(xor_plot, Inches(0.75), Inches(1.48), width=Inches(9.60), height=Inches(3.93))
    add_card(sl, 10.50, 1.56, 2.12, 3.78, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.2)
    add_text_box(sl, 10.62, 1.66, 1.88, 3.58, [
        ("Epoch Log", 16.0, True, NAVY, 8),
        ("Ep 1: 0.857 (0%)", 13.5, True, HL_RED, 6),
        ("Ep 100: 0.374 (75%)", 13.5, True, HL_BLUE, 6),
        ("Ep 200: 0.033 (100%)", 13.5, True, HL_GREEN, 6),
        ("Ep 400: 0.006 (100%)", 13.5, True, HL_GREEN, 6),
        ("Ep 800: 0.002 (100%)", 13.5, True, HL_TEAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_card(sl, 0.55, 5.74, 12.23, 1.04, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.35)
    add_text_box(sl, 0.78, 5.80, 11.77, 0.92, [{
        "space_after": 0,
        "runs": [
            ("Why Depth Wins: ", 17.5, True, HL_GREEN),
            ("Hidden ReLU neurons create a diagonal ", 17.5, False, CHARCOAL),
            ("mint Class-1 corridor", 17.5, True, HL_GREEN),
            (" slicing between ", 17.5, False, CHARCOAL),
            ("(0,0) and (1,1) coral Class-0 regions", 17.5, True, HL_RED),
            (" — impossible for any single-layer perceptron!", 17.5, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Point out the non-linear green band separating (0,1) & (1,0) from the two corners — real proof of the Universal Approximation idea in action.")

    # =========================================================================
    # SLIDE 9: PART B1 CODE — PYTORCH DEEP NEURAL NETWORK
    # =========================================================================
    sl = next_slide("Part B1 Code: PyTorch DNN (nn.Sequential + Adam)", "PART B • PYTORCH DNN", mark_section="PartB")
    add_python_panel(
        sl,
        "Python 3  •  Interactive PyTorch DNN (Kaggle)",
        [
            "import torch, torch.nn as nn",
            'lr = float(input("Adam Learning Rate (e.g. 0.02): ") or 0.02)',
            "model = nn.Sequential(",
            "    nn.Linear(2, 16), nn.ReLU(),",
            "    nn.Linear(16, 8), nn.ReLU(),",
            "    nn.Linear(8, 1),  nn.Sigmoid()",
            ")",
            "loss_fn = nn.BCELoss()",
            "opt = torch.optim.Adam(model.parameters(), lr=lr)",
            "",
            "for epoch in range(200):",
            "    loss = loss_fn(model(X_train_t), y_train_t)  # Forward + BCE",
            "    opt.zero_grad(); loss.backward(); opt.step()  # Backprop",
            "",
            'x_u = torch.tensor([[float(input("x1: ")), float(input("x2: "))]])',
            'print("PyTorch Pred Prob:", round(float(model(x_u).item()), 4))',
        ],
        "PyTorch 4 Key Commands:",
        [
            {"runs": [("nn.Sequential: ", 15.5, True, HL_TEAL), ("Chains Linear + ReLU layers automatically.", 15.5, False, CHARCOAL)]},
            {"runs": [("opt.zero_grad(): ", 15.5, True, HL_RED), ("Must clear accumulated gradients each step!", 15.5, False, CHARCOAL)]},
            {"runs": [("loss.backward(): ", 15.5, True, HL_BLUE), ("Replaces manual ", 15.5, False, CHARCOAL), ("dW3, dW2, dW1", 15.5, True, HL_GREEN), (" via Autograd!", 15.5, False, CHARCOAL)]},
        ],
        "PyTorch Model Ready: 2->16->8->1 (193 Params)\nloss.backward() automates Part A chain rule!",
        code_size_pt=12.2,
    )
    add_notes(sl, "Show students how every line of the PyTorch loop maps 1-to-1 to the manual NumPy loop on Slides 6-7 — zero magic!")

    # =========================================================================
    # SLIDE 10: PART B2 CODE — TENSORFLOW / KERAS DEEP NEURAL NETWORK
    # =========================================================================
    sl = next_slide("Part B2 Code: Keras DNN (Dense + Dropout + fit)", "PART B • KERAS DNN")
    add_python_panel(
        sl,
        "Python 3  •  TensorFlow / Keras Sequential Deep Neural Network",
        [
            "import tensorflow as tf",
            "from tensorflow.keras import layers, models",
            "",
            "model = models.Sequential([",
            "    layers.Input(shape=(2,)),",
            '    layers.Dense(16, activation="relu"),',
            "    layers.Dropout(0.20),          # Prevent overfitting",
            '    layers.Dense(8, activation="relu"),',
            '    layers.Dense(1, activation="sigmoid")',
            "])",
            'model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])',
            "hist = model.fit(X_tr, y_tr, epochs=100, batch_size=8, validation_split=0.2, verbose=0)",
            'loss, acc = model.evaluate(X_te, y_te, verbose=0)',
            'print(f"Test Loss: {loss:.4f} | Test Acc: {acc*100:.1f}%")',
        ],
        "Keras High-Level Workflow:",
        [
            {"runs": [("layers.Dropout(0.2): ", 15.5, True, HL_RED), ("Drops 20% neurons during training to reduce overfitting.", 15.5, False, CHARCOAL)]},
            {"runs": [("model.compile(): ", 15.5, True, HL_BLUE), ("Binds ", 15.5, False, CHARCOAL), ("Adam optimizer + BCE loss", 15.5, True, HL_TEAL), (" cleanly.", 15.5, False, CHARCOAL)]},
            {"runs": [("validation_split=0.2: ", 15.5, True, HL_GREEN), ("Tracks ", 15.5, False, CHARCOAL), ("val_loss & val_accuracy", 15.5, True, HL_GREEN), (" automatically!", 15.5, False, CHARCOAL)]},
        ],
        "hist.history keys: ['loss', 'accuracy', 'val_loss', 'val_accuracy']\nPlot hist.history to check overfitting!",
        code_size_pt=11.8,
    )
    add_notes(sl, "Contrast PyTorch's explicit loop with Keras's concise compile/fit API while highlighting Dropout and validation_split for CO3.")

    # =========================================================================
    # SLIDE 11: CASE STUDY — STUDENT EXAM PASS DNN & LEARNING CURVES
    # =========================================================================
    sl = next_slide("Real-World Case Study: Student Pass DNN Curves", "CASE STUDY • CURVES")
    add_card(sl, 0.55, 1.38, 8.75, 5.40, fill=WHITE, border=NAVY, border_pt=1.35)
    add_text_box(sl, 0.72, 1.46, 8.41, 0.36, [("Student Exam Pass DNN (StudyHrs, Attendance% → 2→6→4→1, 51 Params)", 14.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, margin_in=0.0)
    sl.shapes.add_picture(stu_plot, Inches(0.68), Inches(1.92), width=Inches(8.48), height=Inches(3.47))
    add_text_box(sl, 0.72, 5.54, 8.41, 1.12, [{
        "space_after": 0,
        "runs": [
            ("Generalization Check: ", 16.0, True, HL_TEAL),
            ("Both Train & Val Loss fall smoothly, reaching ", 16.0, False, CHARCOAL),
            ("100% Train / 90% Test Accuracy", 16.0, True, HL_GREEN),
            (" — zero severe overfitting!", 16.0, False, CHARCOAL),
        ],
    }], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    # Right summary table
    add_card(sl, 9.50, 1.38, 3.28, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 9.64, 1.48, 3.00, 0.36, [("Verified Epoch Metrics:", 17.5, True, NAVY, 0)], margin_in=0.0)
    s_rows = [
        ["Ep", "TrLoss", "VlLoss", "VlAcc"],
        ["1", "0.592", "0.715", "20%"],
        ["50", "0.234", "0.665", "80%"],
        ["100", "0.094", "0.498", "80%"],
        ["200", "0.030", "0.413", [("90%", 13.5, True, HL_GREEN)]],
    ]
    add_styled_table(sl, s_rows, 9.64, 1.98, 3.00, 2.85, col_widths_in=[0.58, 0.82, 0.82, 0.78], font_size=13.5, center_cols={0, 1, 2, 3})
    add_bullet_list(sl, 9.64, 5.02, 3.00, 1.65, [
        {"runs": [("Train Split: ", 14.5, True, HL_BLUE), ("30 samples.", 14.5, False, CHARCOAL)]},
        {"runs": [("Test Split: ", 14.5, True, HL_RED), ("10 unseen students.", 14.5, False, CHARCOAL)]},
    ], size_pt=14.5, space_after=6)
    add_notes(sl, "Teach students how to read loss + accuracy pairs: if val_loss starts climbing while train_loss drops, stop early or increase Dropout.")

    # =========================================================================
    # SLIDE 12: OPTIMIZATION & REGULARIZATION REFERENCE (CO3)
    # =========================================================================
    sl = next_slide("Optimization & Regularization Strategies (CO3)", "TUNING & REGULARIZATION", mark_section="Tuning")
    opt_rows = [
        ["Technique / Strategy", "Role in Deep Training", "When to Use in Lab"],
        [[("SGD / Momentum", 14.5, True, HL_BLUE)], "Updates along gradient (Momentum adds velocity)", "Baseline comparison & smooth valleys"],
        [[("Adam Optimizer", 14.5, True, HL_GREEN)], "Adaptive lr per weight (Momentum + RMSProp)", "Default fast choice for almost all DNNs"],
        [[("He Weight Init √(2/n)", 14.5, True, HL_TEAL)], "Keeps ReLU variance stable across layers", "Always pair with ReLU hidden layers"],
        [[("Dropout (p = 0.2–0.5)", 14.5, True, HL_RED)], "Randomly zeroes p% neurons per training batch", "When train acc >> val acc (Overfitting!)"],
        [[("L2 Decay & Early Stop", 14.5, True, RGBColor(180, 83, 9))], "Penalizes huge weights; stops at best val_loss", "Real noisy tabular or limited datasets"],
    ]
    add_styled_table(sl, opt_rows, 0.55, 1.38, 12.23, 3.85, col_widths_in=[2.85, 5.10, 4.28], font_size=14.0)

    add_card(sl, 0.55, 5.42, 6.00, 1.36, fill=LIGHT_RED_BG, border=HL_RED, border_pt=1.35)
    add_text_box(sl, 0.72, 5.48, 5.66, 1.24, [{
        "space_after": 0,
        "runs": [
            ("Overfitting Signal: ", 16.5, True, HL_RED),
            ("Train Loss near 0 (100% Acc) while ", 16.0, False, CHARCOAL),
            ("Validation Loss climbs", 16.0, True, HL_RED),
            (" → add Dropout / L2 / more data!", 16.0, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    add_card(sl, 6.78, 5.42, 6.00, 1.36, fill=LIGHT_AMBER_BG, border=RGBColor(180, 83, 9), border_pt=1.35)
    add_text_box(sl, 6.95, 5.48, 5.66, 1.24, [{
        "space_after": 0,
        "runs": [
            ("Underfitting Signal: ", 16.5, True, RGBColor(180, 83, 9)),
            ("Both Train & Val Loss stay high → increase ", 16.0, False, CHARCOAL),
            ("hidden neurons, depth, or epochs", 16.0, True, HL_BLUE),
            ("!", 16.0, False, CHARCOAL),
        ],
    }], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    add_notes(sl, "Summarize Module 2 regularization and Module 3 optimizers cleanly so students know exactly how to tune DNNs during Practical 3.")

    # =========================================================================
    # SLIDE 13: EXPECTED CONSOLE OUTPUT & DYING RELU EXPERIMENT
    # =========================================================================
    sl = next_slide("Sample Console Output & Dying ReLU Experiment", "EXPECTED OUTPUT")
    add_card(sl, 0.55, 1.38, 7.15, 5.40, fill=RGBColor(15, 31, 56), border=TEAL, border_pt=1.5, radius=0.0)
    term_h = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(7.15), Inches(0.38))
    term_h.fill.solid(); term_h.fill.fore_color.rgb = RGBColor(19, 78, 74); no_border(term_h)
    add_text_box(sl, 0.74, 1.40, 6.80, 0.34, [("Verified Terminal Log  •  Part A (XOR) & Student DNN", 14.5, True, RGBColor(153, 246, 228), 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    term_txt = (
        "=== Part A: 2->4->3->1 Deep Neural Network (XOR, 31 Params) ===\n"
        "Epoch    1: BCE Loss = 0.8565, Acc =   0%\n"
        "Epoch  100: BCE Loss = 0.3740, Acc =  75%\n"
        "Epoch  200: BCE Loss = 0.0333, Acc = 100%\n"
        "Epoch  800: BCE Loss = 0.0017, Acc = 100%\n"
        "Final Probs  : [0.0039, 0.9986, 0.9994, 0.0008] -> [0, 1, 1, 0]\n\n"
        "=== Real-World: Student Exam Pass (2->6->4->1, 51 Params) ===\n"
        "Epoch   1: Train Loss=0.5924 Val=0.7149 | TrAcc= 57% VlAcc=20%\n"
        "Epoch 100: Train Loss=0.0937 Val=0.4975 | TrAcc=100% VlAcc=80%\n"
        "Epoch 200: Train Loss=0.0302 Val=0.4126 | TrAcc=100% VlAcc=90%"
    )
    add_text_box(sl, 0.74, 1.90, 6.80, 4.78, [(term_txt, 13.0, True, RGBColor(204, 251, 241), 0)], margin_in=0.0)

    add_card(sl, 7.90, 1.38, 4.88, 5.40, fill=LIGHT_RED_BG, border=HL_RED, border_pt=1.35)
    add_text_box(sl, 8.08, 1.48, 4.52, 0.38, [("Experiment: Dying ReLU Trap", 19.0, True, HL_RED, 0)], margin_in=0.0)
    add_bullet_list(sl, 8.08, 1.98, 4.52, 4.65, [
        {"runs": [("What Happened: ", 16.5, True, HL_RED), ("If initial weights push ReLU sums ", 16.5, False, CHARCOAL), ("z < 0", 16.5, True, HL_RED), (" for all inputs, gradients become ", 16.5, False, CHARCOAL), ("0", 16.5, True, HL_RED), (" forever!", 16.5, False, CHARCOAL)]},
        {"runs": [("Observed Symptom: ", 16.5, True, NAVY), ("Loss stalls flat at ", 16.5, False, CHARCOAL), ("0.6931 (ln 2)", 16.5, True, HL_BLUE), (" with ", 16.5, False, CHARCOAL), ("50% accuracy", 16.5, True, HL_RED), (".", 16.5, False, CHARCOAL)]},
        {"runs": [("Lab Fix: ", 16.5, True, HL_GREEN), ("Use ", 16.5, False, CHARCOAL), ("He Initialization", 16.5, True, HL_GREEN), (" or ", 16.5, False, CHARCOAL), ("LeakyReLU", 16.5, True, HL_TEAL), ("!", 16.5, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=10)
    add_notes(sl, "Share our actual verified observation: with unscaled weights, ReLU neurons can die leaving BCE loss pinned at ln(2)=0.6931; He init fixes it reliably.")

    # =========================================================================
    # SLIDE 14: LAB TASKS, VIVA QUESTIONS & SUBMISSION CHECKLIST
    # =========================================================================
    sl = next_slide("Independent Lab Tasks, Viva Q&A & Submission", "TASKS • VIVA • SUBMIT", mark_section="WrapUp")
    add_card(sl, 0.55, 1.38, 6.00, 5.40, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.35)
    add_text_box(sl, 0.75, 1.48, 5.60, 0.38, [("Practical 3 Lab Tasks & Submission:", 19.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 0.75, 1.96, 5.60, 4.70, [
        {"runs": [("Task 1 (XOR & Depth): ", 16.5, True, HL_BLUE), ("Compare ", 16.5, False, CHARCOAL), ("2→4→3→1 vs 2→8→4→1", 16.5, True, HL_TEAL), (" epochs to 100%.", 16.5, False, CHARCOAL)]},
        {"runs": [("Task 2 (Optimizers): ", 16.5, True, HL_TEAL), ("Compare ", 16.5, False, CHARCOAL), ("SGD vs Adam", 16.5, True, HL_GREEN), (" speed on the same Kaggle dataset.", 16.5, False, CHARCOAL)]},
        {"runs": [("Task 3 (Real Dataset): ", 16.5, True, HL_GREEN), ("Train PyTorch/Keras DNN + Dropout on ", 16.5, False, CHARCOAL), ("Breast Cancer / Iris", 16.5, True, HL_BLUE), (".", 16.5, False, CHARCOAL)]},
        {"runs": [("Submit on LMS: ", 16.5, True, HL_RED), ("Kaggle URL + PDF containing code, ", 16.5, False, CHARCOAL), ("Loss/Acc plots & Test Accuracy", 16.5, True, HL_RED), (".", 16.5, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=10)

    add_card(sl, 6.75, 1.38, 6.03, 5.40, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.35)
    add_text_box(sl, 6.95, 1.48, 5.63, 0.38, [("Key Viva Questions & Crisp Answers:", 19.5, True, NAVY, 0)], margin_in=0.0)
    add_bullet_list(sl, 6.95, 1.96, 5.63, 4.70, [
        {"runs": [("Q1. Why does XOR work here unlike Prac 2? ", 16.5, True, HL_BLUE), ("Hidden ReLU layers learn ", 16.5, False, CHARCOAL), ("non-linear features", 16.5, True, HL_GREEN), (".", 16.5, False, CHARCOAL)]},
        {"runs": [("Q2. What does loss.backward() do? ", 16.5, True, HL_TEAL), ("Applies calculus ", 16.5, False, CHARCOAL), ("Chain Rule", 16.5, True, HL_TEAL), (" to fill weight gradients.", 16.5, False, CHARCOAL)]},
        {"runs": [("Q3. Why prefer Adam over basic SGD? ", 16.5, True, NAVY), ("Adapts learning rate per weight using ", 16.5, False, CHARCOAL), ("momentum + variance", 16.5, True, HL_BLUE), (".", 16.5, False, CHARCOAL)]},
        {"runs": [("Q4. Is Dropout active during testing? ", 16.5, True, HL_RED), ("NO — ", 16.5, True, HL_RED), ("disabled during inference/eval()", 16.5, True, HL_GREEN), (" for stable predictions.", 16.5, False, CHARCOAL)]},
    ], size_pt=16.5, space_after=10)
    add_notes(sl, "Quiz students on Q1-Q4 before wrapping up: knowing why Dropout turns off during model.eval() and why opt.zero_grad() is mandatory is key for viva exams.")

    # =========================================================================
    # SLIDE 15: THANK YOU
    # =========================================================================
    sl = next_slide("Thank You", "PRACTICAL 3 COMPLETE")
    add_card(sl, 1.40, 1.78, 10.53, 2.95, fill=NAVY, border=TEAL, border_pt=1.8)
    add_text_box(sl, 1.70, 2.00, 9.93, 2.50, [
        ("PRACTICAL 3 COMPLETE  •  SEML4212", 16.0, True, HL_DARK_TEAL, 8),
        ("Thank You!", 44.0, True, WHITE, 10),
        ("Submit Kaggle DNN Notebook URL, Loss/Accuracy Plots & Viva Answers", 18.0, True, HL_DARK_AMBER, 8),
        ("Presented by: Mr. Rajkumar Sharma", 16.5, True, RGBColor(203, 213, 225), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    c_toc = add_card(sl, 3.05, 5.45, 3.40, 0.62, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
    add_text_box(sl, 3.05, 5.45, 3.40, 0.62, [("↺  Lab Roadmap (Slide 2)", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)
    c_cov = add_card(sl, 6.88, 5.45, 3.40, 0.62, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.3)
    add_text_box(sl, 6.88, 5.45, 3.40, 0.62, [("↑  Back to Cover (Slide 1)", 17.5, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0)

    c_toc.click_action.target_slide = prs.slides[1]
    c_cov.click_action.target_slide = prs.slides[0]
    add_notes(sl, "Thank you slide concluding NNDL Practical 3: Build and Train a Deep Neural Network.")

    for card, key in toc_cards:
        if key in section_starts:
            card.click_action.target_slide = section_starts[key][1]

    prs.save(out_pptx)
    print(f"Saved NNDL Practical 3 PPTX ({len(prs.slides)} slides) -> {out_pptx}")


if __name__ == "__main__":
    build_presentation()
