#!/usr/bin/env python3
"""
Builds the complete, simple, interactive academic PowerPoint deck (53 slides)
PLUS the matching colorful A4 study notes PDF booklet for SEML4212 Module 2:
  "Mathematics of Neural Networks"

Adapts all 6 lectures, Check Yourself Q&As, real-life stories, worked examples
and Practical 3 from SEML4212 Module 2 – Mathematics of Neural Networks.pptx
with 11 high-DPI Cambria SVG diagrams, soelogo header, subtle centered
watermark.png, Presented by: Mr. Rajkumar Sharma, RKS footer, speaker notes,
and an interactive Closing slide.

Outputs ONLY inside output/SEML4212_Neural_Networks_and_Deep_Learning/:
  - slides/MOD-02 - Mathematics of Neural Networks - Slides.pptx
  - pdf/MOD-02 - Mathematics of Neural Networks Notes.pdf
(Export slides_pdf/ via PowerPoint COM right after running this script.)
"""

import math
import os
import re
import subprocess
import sys
import pymupdf
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svg_3d_styler import stylize_svg_3d
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Inches, Pt


SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

NAVY = RGBColor(15, 41, 74)
TEAL = RGBColor(13, 115, 119)
LIGHT_BLUE_BG = RGBColor(224, 242, 254)
LIGHT_TEAL_BG = RGBColor(204, 251, 241)
LIGHT_AMBER_BG = RGBColor(254, 243, 199)
LIGHT_GREEN_BG = RGBColor(220, 252, 231)
LIGHT_RED_BG = RGBColor(254, 226, 226)
LIGHT_GREY_BG = RGBColor(248, 250, 252)
WHITE = RGBColor(255, 255, 255)
CHARCOAL = RGBColor(30, 41, 59)
MUTED = RGBColor(71, 85, 105)
ACCENT_BLUE = RGBColor(2, 132, 199)
GREEN_NODE = RGBColor(21, 128, 61)
AMBER_NODE = RGBColor(180, 83, 9)
RED_ACCENT = RGBColor(185, 28, 28)
BORDER_GREY = RGBColor(203, 213, 225)
FONT = "Cambria"

CHROME_CANDIDATES = [
    r"C:\Users\HP\.cache\puppeteer\chrome-headless-shell\win64-156.0.8078.47\chrome-headless-shell-win64\chrome-headless-shell.exe",
    r"C:\Users\HP\.cache\puppeteer\chrome\win64-156.0.8078.47\chrome-win64\chrome.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if os.path.exists(c):
            return c
    raise FileNotFoundError("Chrome headless binary not found.")


def render_svg_to_png(chrome_bin: str, svg_str: str, png_path: str, width_px: int, height_px: int, temp_dir: str):
    svg_str = stylize_svg_3d(svg_str)
    html_p = os.path.join(temp_dir, "_svg_m2.html")
    raw_p = os.path.join(temp_dir, "_svg_m2_raw.png")
    html_body = f"""<!DOCTYPE html><html><body style="margin:0;padding:0;background:#ffffff;">
{svg_str}
</body></html>"""
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(html_body)
    url = "file:///" + html_p.replace("\\", "/").lstrip("/")
    subprocess.run(
        [chrome_bin, "--headless", "--disable-gpu", "--no-sandbox",
         f"--window-size={width_px},{height_px + 20}", "--force-device-scale-factor=2",
         f"--screenshot={raw_p}", url],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    with Image.open(raw_p) as im:
        cropped = im.crop((0, 0, min(im.width, width_px * 2), min(im.height, height_px * 2)))
        cropped.save(png_path)
    for p in (html_p, raw_p):
        if os.path.exists(p):
            os.remove(p)
    return png_path


def build_m2_diagrams(chrome_bin: str, temp_dir: str) -> dict[str, str]:
    d = os.path.join(temp_dir, "nndl_m2_svgs")
    os.makedirs(d, exist_ok=True)
    paths = {}

    # 1. Training Loop Flow (1040x250)
    loop_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="250" viewBox="0 0 1040 250" font-family="Cambria, serif">
  <rect width="1040" height="250" fill="#ffffff"/>
  <rect x="14" y="24" width="212" height="148" rx="14" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <text x="120" y="58" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">1. Forward Pass</text>
  <text x="120" y="92" text-anchor="middle" font-size="16" fill="#1e293b">Predict ŷ from x</text>
  <text x="120" y="138" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0284c7">(Module 1)</text>

  <polygon points="234,90 258,90 258,80 276,98 258,116 258,106 234,106" fill="#0d7377"/>

  <rect x="282" y="24" width="212" height="148" rx="14" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="388" y="58" text-anchor="middle" font-size="19" font-weight="bold" fill="#b45309">2. Loss Function</text>
  <text x="388" y="92" text-anchor="middle" font-size="16" fill="#1e293b">Measure how wrong ŷ is</text>
  <text x="388" y="138" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#d97706">(Lecture 2)</text>

  <polygon points="502,90 526,90 526,80 544,98 526,116 526,106 502,106" fill="#0d7377"/>

  <rect x="550" y="24" width="212" height="148" rx="14" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="656" y="58" text-anchor="middle" font-size="19" font-weight="bold" fill="#0d7377">3. Backpropagation</text>
  <text x="656" y="92" text-anchor="middle" font-size="16" fill="#1e293b">Find slope for every w</text>
  <text x="656" y="138" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">(Lecture 4)</text>

  <polygon points="770,90 794,90 794,80 812,98 794,116 794,106 770,106" fill="#15803d"/>

  <rect x="818" y="24" width="208" height="148" rx="14" fill="#dcfce7" stroke="#15803d" stroke-width="2.2"/>
  <text x="922" y="58" text-anchor="middle" font-size="19" font-weight="bold" fill="#15803d">4. Gradient Descent</text>
  <text x="922" y="92" text-anchor="middle" font-size="16" fill="#1e293b">Update every w slightly</text>
  <text x="922" y="138" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">(Lecture 3)</text>

  <path d="M 922 172 L 922 214 L 120 214 L 120 184" fill="none" stroke="#0f294a" stroke-width="2.8"/>
  <polygon points="112,188 120,173 128,188" fill="#0f294a"/>
  <rect x="335" y="198" width="370" height="32" rx="12" fill="#f1f5f9" stroke="#cbd5e1"/>
  <text x="520" y="220" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Repeat epoch after epoch until Loss stops falling!</text>
</svg>"""
    paths["loop"] = render_svg_to_png(chrome_bin, loop_svg, os.path.join(d, "loop.png"), 1040, 250, temp_dir)

    # 2. Tensors Overview (1040x290)
    tens_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="290" viewBox="0 0 1040 290" font-family="Cambria, serif">
  <rect width="1040" height="290" fill="#ffffff"/>
  <rect x="10" y="10" width="236" height="270" rx="14" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <text x="128" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Scalar (0-D)</text>
  <rect x="88" y="74" width="80" height="62" rx="10" fill="#ffffff" stroke="#0284c7" stroke-width="2.2"/>
  <text x="128" y="114" text-anchor="middle" font-size="28" font-weight="bold" fill="#0284c7">0.01</text>
  <text x="128" y="166" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">Shape: ( )</text>
  <text x="128" y="198" text-anchor="middle" font-size="14.5" fill="#334155">One single number</text>
  <text x="128" y="220" text-anchor="middle" font-size="14" fill="#475569">e.g. Learning rate η</text>

  <rect x="270" y="10" width="236" height="270" rx="14" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="388" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0d7377">Vector (1-D)</text>
  <rect x="352" y="64" width="72" height="86" rx="8" fill="#ffffff" stroke="#0d7377" stroke-width="2.2"/>
  <text x="388" y="88" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">2</text>
  <text x="388" y="113" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">3</text>
  <text x="388" y="138" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">1</text>
  <text x="388" y="172" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">Shape: (3,)</text>
  <text x="388" y="200" text-anchor="middle" font-size="14.5" fill="#334155">List of numbers</text>
  <text x="388" y="222" text-anchor="middle" font-size="14" fill="#475569">e.g. 1 student's 3 marks</text>

  <rect x="530" y="10" width="236" height="270" rx="14" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="648" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#b45309">Matrix (2-D)</text>
  <rect x="582" y="70" width="132" height="72" rx="8" fill="#ffffff" stroke="#d97706" stroke-width="2.2"/>
  <text x="648" y="99" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">2    3    1</text>
  <text x="648" y="128" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">4    0    5</text>
  <text x="648" y="172" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">Shape: (2, 3)</text>
  <text x="648" y="200" text-anchor="middle" font-size="14.5" fill="#334155">Rows &amp; columns table</text>
  <text x="648" y="222" text-anchor="middle" font-size="14" fill="#475569">e.g. Layer weight table W</text>

  <rect x="790" y="10" width="240" height="270" rx="14" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="910" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#15803d">Tensor (3-D+)</text>
  <rect x="875" y="64" width="84" height="62" rx="6" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>
  <rect x="862" y="76" width="84" height="62" rx="6" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/>
  <rect x="849" y="88" width="84" height="62" rx="6" fill="#fecaca" stroke="#dc2626" stroke-width="2"/>
  <text x="891" y="124" text-anchor="middle" font-size="14" font-weight="bold" fill="#991b1b">R  G  B</text>
  <text x="910" y="172" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Shape: (224,224,3)</text>
  <text x="910" y="200" text-anchor="middle" font-size="14.5" fill="#334155">3+ stacked layers</text>
  <text x="910" y="222" text-anchor="middle" font-size="14" fill="#475569">Color photo or video batch</text>
</svg>"""
    paths["tensors"] = render_svg_to_png(chrome_bin, tens_svg, os.path.join(d, "tensors.png"), 1040, 290, temp_dir)

    # 3. Whole Layer Vector Equation z = Wx + b (960x300)
    layer_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="960" height="300" viewBox="0 0 960 300" font-family="Cambria, serif">
  <rect width="960" height="300" fill="#ffffff"/>
  <!-- Left wiring -->
  <rect x="10" y="10" width="335" height="280" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="177" y="38" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">2 Neurons Sharing 3 Inputs</text>
  <circle cx="75" cy="95" r="22" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/><text x="75" y="101" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">x₁=1</text>
  <circle cx="75" cy="160" r="22" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/><text x="75" y="166" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">x₂=2</text>
  <circle cx="75" cy="225" r="22" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/><text x="75" y="231" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">x₃=3</text>
  <circle cx="265" cy="122" r="28" fill="#ccfbf1" stroke="#0d7377" stroke-width="2.5"/><text x="265" y="128" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">z₁=1.5</text>
  <circle cx="265" cy="202" r="28" fill="#fef3c7" stroke="#d97706" stroke-width="2.5"/><text x="265" y="208" text-anchor="middle" font-size="16" font-weight="bold" fill="#b45309">z₂=-0.1</text>
  <g stroke="#64748b" stroke-width="1.8">
    <line x1="97" y1="95" x2="236" y2="116"/><line x1="97" y1="160" x2="236" y2="122"/><line x1="97" y1="225" x2="236" y2="128"/>
    <line x1="97" y1="95" x2="236" y2="196"/><line x1="97" y1="160" x2="236" y2="202"/><line x1="97" y1="225" x2="236" y2="208"/>
  </g>
  <text x="177" y="272" text-anchor="middle" font-size="14" font-weight="bold" fill="#0d7377">Row 1 = Neuron 1 weights | Row 2 = Neuron 2</text>

  <!-- Right matrix math -->
  <rect x="365" y="10" width="585" height="280" rx="14" fill="#f0fdfa" stroke="#0d7377" stroke-width="2"/>
  <text x="657" y="40" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">One Matrix Formula Computes Both:  z = W·x + b</text>
  <!-- W -->
  <rect x="385" y="72" width="166" height="86" rx="8" fill="#ffffff" stroke="#0f294a" stroke-width="2"/>
  <text x="468" y="105" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">0.1   0.2   0.3</text>
  <text x="468" y="138" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">0.4    0   −0.1</text>
  <text x="468" y="182" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">W (2×3)</text>
  <text x="568" y="122" font-size="22" font-weight="bold" fill="#0d7377">×</text>
  <!-- x -->
  <rect x="590" y="60" width="56" height="110" rx="8" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="618" y="92" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">1</text>
  <text x="618" y="122" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">2</text>
  <text x="618" y="152" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">3</text>
  <text x="618" y="192" text-anchor="middle" font-size="15" font-weight="bold" fill="#0284c7">x (3×1)</text>
  <text x="664" y="122" font-size="22" font-weight="bold" fill="#0d7377">+</text>
  <!-- b -->
  <rect x="688" y="72" width="68" height="86" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="722" y="105" text-anchor="middle" font-size="18" font-weight="bold" fill="#b45309">0.1</text>
  <text x="722" y="138" text-anchor="middle" font-size="18" font-weight="bold" fill="#b45309">−0.2</text>
  <text x="722" y="182" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">b (2×1)</text>
  <text x="776" y="122" font-size="22" font-weight="bold" fill="#15803d">=</text>
  <!-- z -->
  <rect x="800" y="72" width="84" height="86" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>
  <text x="842" y="105" text-anchor="middle" font-size="19" font-weight="bold" fill="#15803d">1.5</text>
  <text x="842" y="138" text-anchor="middle" font-size="19" font-weight="bold" fill="#b91c1c">−0.1</text>
  <text x="842" y="182" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">z (2×1)</text>
  <text x="657" y="232" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Then ReLU(z) = [ max(0, 1.5), max(0, −0.1) ]  =  [ 1.5,  0 ]</text>
  <text x="657" y="264" text-anchor="middle" font-size="14.5" fill="#475569">GPUs calculate matrix rows together in one parallel shot!</text>
</svg>"""
    paths["layer_vec"] = render_svg_to_png(chrome_bin, layer_svg, os.path.join(d, "layer_vec.png"), 960, 300, temp_dir)

    # 4. Binary Cross-Entropy Curve -ln(p) (620x320)
    pts = []
    for k in range(5, 101):
        p = k / 100.0
        val = min(3.2, -math.log(p))
        px = 80 + p * 490
        py = 250 - (val / 3.2) * 195
        pts.append(f"{px:.1f},{py:.1f}")
    bce_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="620" height="320" viewBox="0 0 620 320" font-family="Cambria, serif">
  <rect width="620" height="320" fill="#ffffff"/>
  <rect x="8" y="8" width="604" height="304" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="1.8"/>
  <text x="310" y="36" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#0f294a">Binary Cross-Entropy Loss: −ln(ŷ)  when target t = 1</text>
  <line x1="80" y1="250" x2="575" y2="250" stroke="#64748b" stroke-width="2"/>
  <line x1="80" y1="55" x2="80" y2="262" stroke="#64748b" stroke-width="2"/>
  <polyline points="{' '.join(pts)}" fill="none" stroke="#0284c7" stroke-width="4"/>
  <!-- 3 highlight dots -->
  <circle cx="{80+0.1*490:.1f}" cy="{250-(2.303/3.2)*195:.1f}" r="8" fill="#b91c1c"/>
  <text x="148" y="106" font-size="15" font-weight="bold" fill="#b91c1c">ŷ=0.1 → Loss = 2.303 (Huge penalty!)</text>
  <circle cx="{80+0.5*490:.1f}" cy="{250-(0.693/3.2)*195:.1f}" r="8" fill="#d97706"/>
  <text x="336" y="192" font-size="15" font-weight="bold" fill="#b45309">ŷ=0.5 → Loss = 0.693</text>
  <circle cx="{80+0.9*490:.1f}" cy="{250-(0.105/3.2)*195:.1f}" r="8" fill="#15803d"/>
  <text x="574" y="220" text-anchor="end" font-size="15" font-weight="bold" fill="#15803d">ŷ=0.9 → Loss = 0.105 ✓</text>
  <text x="325" y="286" text-anchor="middle" font-size="15" font-weight="bold" fill="#334155">Predicted Probability ŷ  (0.0 → 1.0)</text>
</svg>"""
    paths["bce"] = render_svg_to_png(chrome_bin, bce_svg, os.path.join(d, "bce.png"), 620, 320, temp_dir)

    # 5. Gradient Slope Parabola L(w) = (w - 3)^2 (620x320)
    gpts = []
    for k in range(101):
        w = 0.0 + 6.0 * k / 100.0
        L = (w - 3.0) ** 2
        px = 75 + (w / 6.0) * 470
        py = 252 - (L / 9.5) * 192
        gpts.append(f"{px:.1f},{py:.1f}")
    gd_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="620" height="320" viewBox="0 0 620 320" font-family="Cambria, serif">
  <rect width="620" height="320" fill="#ffffff"/>
  <rect x="8" y="8" width="604" height="304" rx="14" fill="#f8fafc" stroke="#0d7377" stroke-width="1.8"/>
  <text x="310" y="36" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#0f294a">Derivative = Slope on L(w) = (w − 3)²</text>
  <line x1="70" y1="252" x2="560" y2="252" stroke="#64748b" stroke-width="2"/>
  <line x1="75" y1="55" x2="75" y2="262" stroke="#64748b" stroke-width="2"/>
  <polyline points="{' '.join(gpts)}" fill="none" stroke="#0f294a" stroke-width="3.8"/>
  <circle cx="{75+(1/6)*470:.1f}" cy="{252-(4/9.5)*192:.1f}" r="8" fill="#0284c7"/>
  <text x="310" y="176" text-anchor="middle" font-size="15" font-weight="bold" fill="#0284c7">w=1: slope = −4 → Go Right →</text>
  <circle cx="{75+(5/6)*470:.1f}" cy="{252-(4/9.5)*192:.1f}" r="8" fill="#dc2626"/>
  <text x="310" y="132" text-anchor="middle" font-size="15" font-weight="bold" fill="#dc2626">← Go Left : w=5, slope = +4</text>
  <circle cx="{75+(3/6)*470:.1f}" cy="252" r="9" fill="#15803d"/>
  <text x="310" y="284" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">Bottom at w = 3  (Slope = 0!)</text>
</svg>"""
    paths["gd_slope"] = render_svg_to_png(chrome_bin, gd_svg, os.path.join(d, "gd_slope.png"), 620, 320, temp_dir)

    # 6. Learning Rate 3-Panel Comparison (1040x280)
    lr_svg = '<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="280" viewBox="0 0 1040 280" font-family="Cambria, serif"><rect width="1040" height="280" fill="#ffffff"/>'
    def para(ox):
        pts_p = []
        for k in range(61):
            w = -2.0 + 10.0 * k / 60.0
            px = ox + 30 + (w + 2.0) / 10.0 * 260
            py = 220 - min(1.0, ((w - 3.0) ** 2) / 26.0) * 140
            pts_p.append(f"{px:.1f},{py:.1f}")
        return f'<polyline points="{" ".join(pts_p)}" fill="none" stroke="#94a3b8" stroke-width="2.5"/>'

    # Panel 1: Too small
    lr_svg += '<rect x="8" y="8" width="320" height="264" rx="14" fill="#f8fafc" stroke="#0284c7" stroke-width="1.8"/>'
    lr_svg += '<text x="168" y="36" text-anchor="middle" font-size="18" font-weight="bold" fill="#0284c7">Too Small (η = 0.01)</text>'
    lr_svg += para(8)
    for wv in [0.0, 0.06, 0.12, 0.18, 0.24, 0.29]:
        px = 8 + 30 + (wv + 2.0) / 10.0 * 260
        py = 220 - ((wv - 3.0) ** 2) / 26.0 * 140
        lr_svg += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="#0284c7"/>'
    lr_svg += '<text x="168" y="254" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#334155">Crawls slowly: w = 0.29 after 5 steps</text>'

    # Panel 2: Just right
    lr_svg += '<rect x="360" y="8" width="320" height="264" rx="14" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>'
    lr_svg += '<text x="520" y="36" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">Just Right (η = 0.1) ✓</text>'
    lr_svg += para(360)
    for wv in [0.0, 0.6, 1.08, 1.46, 1.77, 2.02]:
        px = 360 + 30 + (wv + 2.0) / 10.0 * 260
        py = 220 - ((wv - 3.0) ** 2) / 26.0 * 140
        lr_svg += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="#15803d"/>'
    lr_svg += '<text x="520" y="254" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">Smooth landing: w = 2.02, L = 0.97 ✓</text>'

    # Panel 3: Too large
    lr_svg += '<rect x="712" y="8" width="320" height="264" rx="14" fill="#fef2f2" stroke="#b91c1c" stroke-width="2"/>'
    lr_svg += '<text x="872" y="36" text-anchor="middle" font-size="18" font-weight="bold" fill="#b91c1c">Too Large (η = 1.1) ✕</text>'
    lr_svg += para(712)
    zpts = []
    for wv in [0.0, 6.6, -1.32, 8.1]:
        px = 712 + 30 + (wv + 2.0) / 10.0 * 260
        py = 220 - min(1.0, ((wv - 3.0) ** 2) / 26.0) * 140
        zpts.append(f"{px:.1f},{py:.1f}")
        lr_svg += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="#b91c1c"/>'
    lr_svg += f'<polyline points="{" ".join(zpts)}" fill="none" stroke="#b91c1c" stroke-width="2.5" stroke-dasharray="5,4"/>'
    lr_svg += '<text x="872" y="254" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#b91c1c">Overshoots wildly &amp; explodes! L → 26.9</text>'
    lr_svg += '</svg>'
    paths["lr"] = render_svg_to_png(chrome_bin, lr_svg, os.path.join(d, "lr.png"), 1040, 280, temp_dir)

    # 7. Local Minimum vs Global Minimum vs Plateau (660x310)
    min_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="660" height="310" viewBox="0 0 660 310" font-family="Cambria, serif">
  <rect width="660" height="310" fill="#ffffff"/>
  <rect x="8" y="8" width="644" height="294" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="1.8"/>
  <text x="330" y="36" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#0f294a">Where Gradient Descent Can Get Stuck</text>
  <line x1="45" y1="262" x2="620" y2="262" stroke="#94a3b8" stroke-width="1.5"/>
  <path d="M 55 75 Q 115 215, 165 180 Q 210 148, 255 110 Q 325 268, 395 160 Q 450 135, 595 135" fill="none" stroke="#0f294a" stroke-width="4"/>
  <circle cx="152" cy="184" r="8" fill="#d97706"/>
  <text x="152" y="220" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">Local Minimum</text>
  <text x="152" y="238" text-anchor="middle" font-size="13" fill="#475569">(Shallow trap)</text>
  <circle cx="325" cy="218" r="9" fill="#15803d"/>
  <text x="325" y="250" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#15803d">Global Minimum ✓</text>
  <circle cx="520" cy="135" r="8" fill="#b91c1c"/>
  <text x="520" y="114" text-anchor="middle" font-size="15" font-weight="bold" fill="#b91c1c">Flat Plateau</text>
  <text x="520" y="160" text-anchor="middle" font-size="13" fill="#475569">(Slope ≈ 0, crawls)</text>
</svg>"""
    paths["minima"] = render_svg_to_png(chrome_bin, min_svg, os.path.join(d, "minima.png"), 660, 310, temp_dir)

    # 8. One Neuron Backprop Chain Graph (1020x285)
    chain_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1020" height="285" viewBox="0 0 1020 285" font-family="Cambria, serif">
  <rect width="1020" height="285" fill="#ffffff"/>
  <text x="510" y="30" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Blue = Forward Values (Left → Right)   |   Orange = Backward Slopes (Right → Left)</text>
  <!-- Forward boxes -->
  <rect x="20" y="56" width="145" height="90" rx="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="92" y="88" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Inputs</text>
  <text x="92" y="112" text-anchor="middle" font-size="14.5" fill="#1e293b">x=1.5, w=0.8</text>
  <text x="92" y="132" text-anchor="middle" font-size="14.5" fill="#1e293b">b = −0.2</text>

  <polygon points="172,96 202,96 202,88 218,101 202,114 202,106 172,106" fill="#0284c7"/>

  <rect x="224" y="56" width="185" height="90" rx="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="316" y="88" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Linear Score z</text>
  <text x="316" y="114" text-anchor="middle" font-size="16" font-weight="bold" fill="#0284c7">z = wx + b = 1.0</text>
  <text x="316" y="136" text-anchor="middle" font-size="13.5" fill="#475569">Remember x = 1.5</text>

  <polygon points="416,96 446,96 446,88 462,101 446,114 446,106 416,106" fill="#0284c7"/>

  <rect x="468" y="56" width="215" height="90" rx="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="575" y="88" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Sigmoid Activation</text>
  <text x="575" y="114" text-anchor="middle" font-size="16" font-weight="bold" fill="#0284c7">a = σ(1.0) = 0.731</text>
  <text x="575" y="136" text-anchor="middle" font-size="13.5" fill="#475569">∂a/∂z = a(1−a) = 0.197</text>

  <polygon points="690,96 720,96 720,88 736,101 720,114 720,106 690,106" fill="#0284c7"/>

  <rect x="742" y="56" width="258" height="90" rx="12" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="871" y="88" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">Loss (Target t = 1)</text>
  <text x="871" y="114" text-anchor="middle" font-size="16" font-weight="bold" fill="#b91c1c">L = ½(a−t)² = 0.036</text>
  <text x="871" y="136" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">∂L/∂a = a − t = −0.269</text>

  <!-- Backward row -->
  <rect x="14" y="178" width="222" height="84" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
  <text x="125" y="206" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#c2410c">Weight &amp; Bias Slopes</text>
  <text x="125" y="230" text-anchor="middle" font-size="13.8" font-weight="bold" fill="#0f294a">∂L/∂w = −0.053×1.5 = −0.079</text>
  <text x="125" y="250" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">∂L/∂b = −0.053</text>

  <polygon points="282,215 256,215 256,207 242,220 256,233 256,225 282,225" fill="#ea580c"/>

  <rect x="288" y="178" width="250" height="84" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
  <text x="413" y="206" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#c2410c">Slope at z (δ = ∂L/∂z)</text>
  <text x="413" y="232" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">−0.269 × 0.197 = −0.053</text>

  <polygon points="602,215 572,215 572,207 556,220 572,233 572,225 602,225" fill="#ea580c"/>

  <rect x="610" y="178" width="390" height="84" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
  <text x="805" y="206" text-anchor="middle" font-size="16" font-weight="bold" fill="#c2410c">Start Backprop From Loss Slope:</text>
  <text x="805" y="232" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">∂L/∂a = −0.269   (pass backward ←)</text>
</svg>"""
    paths["chain1n"] = render_svg_to_png(chrome_bin, chain_svg, os.path.join(d, "chain1n.png"), 1020, 285, temp_dir)

    # 9. Underfitting vs Good Fit vs Overfitting (1040x290)
    fit_svg = '<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="290" viewBox="0 0 1040 290" font-family="Cambria, serif"><rect width="1040" height="290" fill="#ffffff"/>'
    pts_data = [(45,190), (80,155), (120,115), (160,108), (200,122), (240,165), (275,195)]
    panels_fit = [
        (8, "#fef2f2", "#b91c1c", "1. Underfitting (Too Simple)", "Straight line misses the curve!"),
        (360, "#f0fdf4", "#15803d", "2. Good Fit (Just Right) ✓", "Follows real trend, ignores noise!"),
        (712, "#fef3c7", "#d97706", "3. Overfitting (Memorized!) ✕", "Wiggles through every noisy dot!"),
    ]
    for idx, (ox, bg, col, t1, t2) in enumerate(panels_fit):
        fit_svg += f'<rect x="{ox}" y="8" width="320" height="274" rx="14" fill="{bg}" stroke="{col}" stroke-width="2"/>'
        fit_svg += f'<text x="{ox+160}" y="38" text-anchor="middle" font-size="18.5" font-weight="bold" fill="{col}">{t1}</text>'
        fit_svg += f'<line x1="{ox+28}" y1="224" x2="{ox+292}" y2="224" stroke="#94a3b8" stroke-width="1.5"/>'
        fit_svg += f'<line x1="{ox+34}" y1="60" x2="{ox+34}" y2="230" stroke="#94a3b8" stroke-width="1.5"/>'
        for px, py in pts_data:
            fit_svg += f'<circle cx="{ox+px}" cy="{py}" r="5.5" fill="#0f294a"/>'
        if idx == 0:
            fit_svg += f'<line x1="{ox+38}" y1="158" x2="{ox+284}" y2="146" stroke="{col}" stroke-width="4"/>'
        elif idx == 1:
            fit_svg += f'<path d="M {ox+40} 195 Q {ox+160} 62, {ox+282} 200" fill="none" stroke="{col}" stroke-width="4"/>'
        else:
            pstr = " ".join(f"{ox+px},{py}" for px, py in pts_data)
            fit_svg += f'<polyline points="{pstr}" fill="none" stroke="{col}" stroke-width="3.5"/>'
        fit_svg += f'<text x="{ox+160}" y="260" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#1e293b">{t2}</text>'
    fit_svg += '</svg>'
    paths["overfit"] = render_svg_to_png(chrome_bin, fit_svg, os.path.join(d, "overfit.png"), 1040, 290, temp_dir)

    # 10. Learning Curves & Bias-Variance Trade-off Side-by-Side SVGs (640x320 each)
    lc_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="320" viewBox="0 0 640 320" font-family="Cambria, serif">
  <rect width="640" height="320" fill="#ffffff"/>
  <rect x="8" y="8" width="624" height="304" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="1.8"/>
  <text x="320" y="36" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#0f294a">Learning Curves Spot Overfitting Immediately</text>
  <line x1="70" y1="256" x2="585" y2="256" stroke="#64748b" stroke-width="2"/>
  <line x1="70" y1="60" x2="70" y2="262" stroke="#64748b" stroke-width="2"/>
  <path d="M 85 88 Q 180 185, 300 220 Q 430 238, 565 245" fill="none" stroke="#0284c7" stroke-width="3.8"/>
  <path d="M 85 95 Q 190 175, 290 180 Q 410 155, 565 100" fill="none" stroke="#dc2626" stroke-width="3.8"/>
  <line x1="290" y1="68" x2="290" y2="256" stroke="#15803d" stroke-width="2.5" stroke-dasharray="6,4"/>
  <circle cx="290" cy="180" r="8" fill="#15803d"/>
  <text x="290" y="62" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Best Epoch 21 (Stop!)</text>
  <text x="480" y="232" font-size="15" font-weight="bold" fill="#0284c7">Training Loss (falls)</text>
  <text x="455" y="96" font-size="15" font-weight="bold" fill="#dc2626">Validation Loss (rises!)</text>
  <text x="175" y="285" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">Both falling: keep going</text>
  <text x="445" y="285" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#dc2626">Gap grows: overfitting!</text>
</svg>"""
    paths["lcurves"] = render_svg_to_png(chrome_bin, lc_svg, os.path.join(d, "lcurves.png"), 640, 320, temp_dir)

    bv_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="320" viewBox="0 0 640 320" font-family="Cambria, serif">
  <rect width="640" height="320" fill="#ffffff"/>
  <rect x="8" y="8" width="624" height="304" rx="14" fill="#f8fafc" stroke="#0d7377" stroke-width="1.8"/>
  <text x="320" y="36" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#0f294a">Bias–Variance Trade-Off Curve</text>
  <line x1="70" y1="252" x2="585" y2="252" stroke="#64748b" stroke-width="2"/>
  <line x1="70" y1="60" x2="70" y2="258" stroke="#64748b" stroke-width="2"/>
  <!-- Bias^2 falling -->
  <path d="M 85 82 Q 210 208, 560 236" fill="none" stroke="#0284c7" stroke-width="3"/>
  <!-- Variance rising -->
  <path d="M 85 240 Q 420 222, 560 88" fill="none" stroke="#d97706" stroke-width="3"/>
  <!-- Total U curve -->
  <path d="M 90 74 Q 320 228, 555 78" fill="none" stroke="#0f294a" stroke-width="4.2"/>
  <line x1="322" y1="68" x2="322" y2="252" stroke="#15803d" stroke-width="2.5" stroke-dasharray="6,4"/>
  <circle cx="322" cy="148" r="8" fill="#15803d"/>
  <text x="322" y="64" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Sweet Spot Balance ✓</text>
  <text x="110" y="198" font-size="14.5" font-weight="bold" fill="#0284c7">Bias² (Underfit)</text>
  <text x="470" y="184" font-size="14.5" font-weight="bold" fill="#b45309">Variance (Overfit)</text>
  <text x="195" y="92" font-size="15" font-weight="bold" fill="#0f294a">Total Error</text>
  <text x="165" y="284" text-anchor="middle" font-size="14" font-weight="bold" fill="#334155">← Simple Model</text>
  <text x="480" y="284" text-anchor="middle" font-size="14" font-weight="bold" fill="#334155">Complex Model →</text>
</svg>"""
    paths["bv"] = render_svg_to_png(chrome_bin, bv_svg, os.path.join(d, "bv.png"), 640, 320, temp_dir)

    # 11. Dropout Visual (640x320)
    drop_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="640" height="320" viewBox="0 0 640 320" font-family="Cambria, serif">
  <rect width="640" height="320" fill="#ffffff"/>
  <rect x="8" y="8" width="298" height="304" rx="14" fill="#fef2f2" stroke="#b91c1c" stroke-width="2"/>
  <text x="157" y="38" text-anchor="middle" font-size="18" font-weight="bold" fill="#b91c1c">During Training (p = 0.5)</text>
  <circle cx="95" cy="105" r="22" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <circle cx="95" cy="165" r="22" fill="#fee2e2" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>
  <text x="95" y="172" text-anchor="middle" font-size="22" font-weight="bold" fill="#b91c1c">✕</text>
  <circle cx="95" cy="225" r="22" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <circle cx="215" cy="135" r="22" fill="#fee2e2" stroke="#b91c1c" stroke-width="2" stroke-dasharray="4,3"/>
  <text x="215" y="142" text-anchor="middle" font-size="22" font-weight="bold" fill="#b91c1c">✕</text>
  <circle cx="215" cy="200" r="22" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <line x1="117" y1="105" x2="193" y2="200" stroke="#0f294a" stroke-width="2"/>
  <line x1="117" y1="225" x2="193" y2="200" stroke="#0f294a" stroke-width="2"/>
  <text x="157" y="280" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#991b1b">Random neurons turned OFF!</text>

  <rect x="334" y="8" width="298" height="304" rx="14" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>
  <text x="483" y="38" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">During Testing (All Active ✓)</text>
  <circle cx="420" cy="105" r="22" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <circle cx="420" cy="165" r="22" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <circle cx="420" cy="225" r="22" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <circle cx="545" cy="135" r="22" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <circle cx="545" cy="200" r="22" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <g stroke="#15803d" stroke-width="1.8">
    <line x1="442" y1="105" x2="523" y2="135"/><line x1="442" y1="105" x2="523" y2="200"/>
    <line x1="442" y1="165" x2="523" y2="135"/><line x1="442" y1="165" x2="523" y2="200"/>
    <line x1="442" y1="225" x2="523" y2="135"/><line x1="442" y1="225" x2="523" y2="200"/>
  </g>
  <text x="483" y="280" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">Every neuron helps at test time!</text>
</svg>"""
    paths["dropout"] = render_svg_to_png(chrome_bin, drop_svg, os.path.join(d, "dropout.png"), 640, 320, temp_dir)
    return paths


def enforce_theme_cambria(prs: Presentation):
    from lxml import etree
    master = prs.slide_masters[0]
    for rel in master.part.rels.values():
        if "theme" in rel.reltype:
            tp = rel.target_part
            el = parse_xml(tp.blob)
            ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
            for tag in ("a:majorFont", "a:minorFont"):
                for grp in el.findall(f".//{tag}", ns):
                    for ch in ("a:latin", "a:ea", "a:cs"):
                        cel = grp.find(ch, ns)
                        if cel is not None:
                            cel.set("typeface", FONT)
            tp._blob = etree.tostring(el, xml_declaration=True, encoding="UTF-8", standalone="yes")
            break
    for el in master._element.iter():
        if el.attrib.get("typeface") == "Arial":
            el.set("typeface", FONT)


def prepare_faint_watermark(src: str, dst: str, opacity: float = 0.085) -> str:
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im = Image.open(src).convert("RGBA")
    r, g, b, a = im.split()
    a = a.point(lambda p: int(p * opacity))
    Image.merge("RGBA", (r, g, b, a)).save(dst)
    return dst


def set_run(run, text: str, size_pt: float, bold: bool = False, color: RGBColor = CHARCOAL, italic: bool = False):
    run.text = text
    run.font.name = FONT
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color


def no_border(sh):
    sh.line.fill.background()


def set_border(sh, col: RGBColor, pt: float = 1.25):
    sh.line.color.rgb = col
    sh.line.width = Pt(pt)


def add_card(sl, l, t, w, h, fill=WHITE, border=BORDER_GREY, border_pt=1.2, radius=0.04):
    st = MSO_SHAPE.RECTANGLE if radius == 0 else MSO_SHAPE.ROUNDED_RECTANGLE
    sh = sl.shapes.add_shape(st, Inches(l), Inches(t), Inches(w), Inches(h))
    if radius != 0 and sh.adjustments:
        sh.adjustments[0] = radius
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if border is None:
        no_border(sh)
    else:
        set_border(sh, border, border_pt)
    sh.shadow.inherit = False
    return sh


def add_text_box(sl, l, t, w, h, paragraphs, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, margin_in=0.06):
    tb = sl.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = valign
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(margin_in)
    for idx, item in enumerate(paragraphs):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        if isinstance(item, tuple):
            txt, sz, bld, col, sp = item
            p.space_after = Pt(sp)
            set_run(p.add_run(), txt, sz, bold=bld, color=col)
        elif isinstance(item, dict):
            p.space_after = Pt(item.get("space_after", 5))
            p.alignment = item.get("align", align)
            for seg in item["runs"]:
                set_run(p.add_run(), seg[0], seg[1], bold=seg[2] if len(seg) > 2 else False, color=seg[3] if len(seg) > 3 else CHARCOAL, italic=seg[4] if len(seg) > 4 else False)
    return tb


def add_framed_picture(sl, img_p: str, l, t, w, h, fill=WHITE, border=TEAL, pad=0.08, caption=None):
    add_card(sl, l, t, w, h, fill=fill, border=border, border_pt=1.3, radius=0.03)
    cap_h = 0.36 if caption else 0.0
    aw = max(0.2, w - 2 * pad)
    ah = max(0.2, h - 2 * pad - cap_h)
    with Image.open(img_p) as im:
        iw, ih = im.size
    sc = min(aw / iw, ah / ih)
    pw, ph = iw * sc, ih * sc
    px = l + (w - pw) / 2.0
    py = t + pad + (ah - ph) / 2.0
    sl.shapes.add_picture(img_p, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))
    if caption:
        add_text_box(sl, l + 0.06, t + h - cap_h - 0.02, w - 0.12, cap_h, [(caption, 14.0, True, NAVY, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)


def add_bullet_list(sl, l, t, w, h, bullets, size_pt=18.5, space_after=8.0):
    tb = sl.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    for idx, item in enumerate(bullets):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        if isinstance(item, str):
            set_run(p.add_run(), "•  " + item, size_pt, color=CHARCOAL)
        elif isinstance(item, tuple):
            lead, rest = item
            set_run(p.add_run(), "•  " + lead, size_pt, bold=True, color=NAVY)
            if rest:
                set_run(p.add_run(), rest, size_pt, color=CHARCOAL)
    return tb


def add_styled_table(sl, rows, l, t, w, h, col_widths=None, font_size=15.5, header_fill=NAVY, center_cols=None):
    shape = sl.shapes.add_table(len(rows), len(rows[0]), Inches(l), Inches(t), Inches(w), Inches(h))
    tbl = shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)
    center_cols = center_cols or set()
    for ri, rvals in enumerate(rows):
        for ci, val in enumerate(rvals):
            cell = tbl.cell(ri, ci)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
            cell.fill.solid()
            cell.fill.fore_color.rgb = header_fill if ri == 0 else (WHITE if ri % 2 else RGBColor(241, 245, 249))
            tcPr = cell._tc.get_or_add_tcPr()
            for side in ("lnL", "lnR", "lnT", "lnB"):
                for ex in tcPr.findall(f"{{http://schemas.openxmlformats.org/drawingml/2006/main}}{side}"):
                    tcPr.remove(ex)
                tcPr.append(parse_xml(f'<a:{side} {nsdecls("a")} w="12700" cap="flat" cmpd="sng" algn="ctr"><a:solidFill><a:srgbClr val="CBD5E1"/></a:solidFill></a:{side}>'))
            p = cell.text_frame.paragraphs[0]
            cell.text_frame.word_wrap = True
            p.alignment = PP_ALIGN.CENTER if (ri == 0 or ci in center_cols) else PP_ALIGN.LEFT
            set_run(p.add_run(), val, font_size, bold=(ri == 0 or ci == 0), color=WHITE if ri == 0 else (NAVY if ci == 0 else CHARCOAL))
    return shape


def add_python_code_panel(sl, code_lines, explain_pts, output_txt, code_pt=13.5, hdr_title="Python 3  •  Clean Implementation (Cambria)"):
    CODE_BG = RGBColor(15, 31, 56)
    CODE_HDR = RGBColor(22, 50, 92)
    CODE_BORDER = RGBColor(13, 115, 119)
    CODE_ACCENT = RGBColor(56, 189, 248)
    SYN_PLAIN = RGBColor(248, 250, 252)
    SYN_KW = RGBColor(165, 180, 252)
    SYN_FUNC = RGBColor(56, 189, 248)
    SYN_MOD = RGBColor(94, 234, 212)
    SYN_STR = RGBColor(253, 230, 138)
    SYN_NUM = RGBColor(103, 232, 249)
    SYN_CMT = RGBColor(110, 231, 183)
    SYN_PUNCT = RGBColor(125, 211, 252)
    TERM_HDR = RGBColor(19, 78, 74)
    TERM_BORDER = RGBColor(13, 148, 136)
    TERM_TITLE = RGBColor(153, 246, 228)
    TERM_TEXT = RGBColor(204, 251, 241)

    add_card(sl, 0.55, 1.38, 7.80, 5.42, fill=CODE_BG, border=CODE_BORDER, border_pt=1.6, radius=0.0)
    hdr = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(7.80), Inches(0.38))
    hdr.fill.solid(); hdr.fill.fore_color.rgb = CODE_HDR; no_border(hdr)
    div = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.75), Inches(7.80), Inches(0.025))
    div.fill.solid(); div.fill.fore_color.rgb = CODE_ACCENT; no_border(div)
    tab = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.38), Inches(0.10), Inches(0.38))
    tab.fill.solid(); tab.fill.fore_color.rgb = CODE_ACCENT; no_border(tab)
    add_text_box(sl, 0.76, 1.39, 7.42, 0.35, [(hdr_title, 14.5, True, RGBColor(186, 230, 253), 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)

    tb = sl.shapes.add_textbox(Inches(0.72), Inches(1.83), Inches(7.48), Inches(4.90))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.02)
    kws = {"import", "from", "def", "for", "in", "if", "else", "return", "break", "range", "max", "sum", "round"}
    mods = {"math", "tf", "tensorflow", "layers", "regularizers", "callbacks"}
    tok_re = re.compile(r'(#.*$|"(?:\\.|[^"])*"|\'(?:\\.|[^\'])*\'|\b[A-Za-z_][A-Za-z0-9_]*\b|\b\d+(?:\.\d+)?\b)')

    def add_gap(p, chunk):
        for part in re.findall(r'\s+|\S+', chunk):
            set_run(p.add_run(), part, code_pt, color=SYN_PLAIN if part.isspace() else SYN_PUNCT)

    for idx, line in enumerate(code_lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        if not line.strip():
            p.space_after = Pt(0.5); set_run(p.add_run(), " ", 6.0, color=SYN_PLAIN); continue
        p.space_after = Pt(1.0)
        pos = 0
        for m in tok_re.finditer(line):
            if m.start() > pos:
                add_gap(p, line[pos:m.start()])
            tok = m.group(0)
            if tok.startswith("#"):
                set_run(p.add_run(), tok, code_pt, italic=True, color=SYN_CMT)
            elif tok.startswith(("'", '"')):
                set_run(p.add_run(), tok, code_pt, color=SYN_STR)
            elif tok[0].isdigit():
                set_run(p.add_run(), tok, code_pt, bold=True, color=SYN_NUM)
            elif tok in kws:
                set_run(p.add_run(), tok, code_pt, bold=True, color=SYN_KW)
            elif tok in mods:
                set_run(p.add_run(), tok, code_pt, bold=True, color=SYN_MOD)
            elif m.end() < len(line) and line[m.end()] == "(":
                set_run(p.add_run(), tok, code_pt, bold=True, color=SYN_FUNC)
            else:
                set_run(p.add_run(), tok, code_pt, color=SYN_PLAIN)
            pos = m.end()
        if pos < len(line):
            add_gap(p, line[pos:])

    add_card(sl, 8.52, 1.38, 4.26, 3.32, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.3)
    add_text_box(sl, 8.68, 1.48, 3.94, 0.42, [("How This Code Works", 20, True, NAVY, 0)])
    add_bullet_list(sl, 8.65, 1.95, 4.00, 2.65, explain_pts, size_pt=16.5, space_after=7)

    add_card(sl, 8.52, 4.86, 4.26, 1.94, fill=CODE_BG, border=TERM_BORDER, border_pt=1.6, radius=0.0)
    ohdr = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.52), Inches(4.86), Inches(4.26), Inches(0.38))
    ohdr.fill.solid(); ohdr.fill.fore_color.rgb = TERM_HDR; no_border(ohdr)
    add_text_box(sl, 8.68, 4.88, 3.94, 0.34, [("Verified Output", 16.5, True, TERM_TITLE, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)
    add_text_box(sl, 8.68, 5.30, 3.94, 1.42, [(output_txt, 15.2, True, TERM_TEXT, 0)], valign=MSO_ANCHOR.MIDDLE)


def add_notes(sl, txt: str):
    tf = sl.notes_slide.notes_text_frame
    tf.text = txt
    for p in tf.paragraphs:
        for r in p.runs:
            r.font.name = FONT; r.font.size = Pt(12)


def decorate_slide(sl, title: str, badge: str, sn: int, tot: int, soelogo: str, wm: str, tsz: float = 29.0):
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb = WHITE
    sl.shapes.add_picture(wm, Inches(4.55), Inches(1.75), width=Inches(4.20), height=Inches(3.86))
    bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), SLIDE_W, Inches(0.09))
    bar.fill.solid(); bar.fill.fore_color.rgb = NAVY; no_border(bar)

    pw = min(4.9, max(2.3, len(badge) * 0.105 + 0.5))
    pill = add_card(sl, 0.55, 0.18, pw, 0.28, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=0.8, radius=0.45)
    ptf = pill.text_frame; ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
    set_run(pp.add_run(), badge.upper(), 11.5, bold=True, color=NAVY)

    auto_sz = min(tsz, 25.5) if len(title) > 48 else tsz
    add_text_box(sl, 0.55, 0.48, 9.55, 0.62, [(title, auto_sz, True, NAVY, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)
    sl.shapes.add_picture(soelogo, Inches(10.20), Inches(0.16), width=Inches(2.58))

    d1 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.13), Inches(8.80), Inches(0.03))
    d1.fill.solid(); d1.fill.fore_color.rgb = NAVY; no_border(d1)
    d2 = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.35), Inches(1.13), Inches(3.43), Inches(0.03))
    d2.fill.solid(); d2.fill.fore_color.rgb = TEAL; no_border(d2)

    fl = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(7.04), Inches(12.23), Inches(0.015))
    fl.fill.solid(); fl.fill.fore_color.rgb = BORDER_GREY; no_border(fl)
    add_text_box(sl, 0.55, 7.09, 9.6, 0.30, [("School of Engineering, P P Savani University  |  SEML4212 – Neural Networks & Deep Learning (Module 2)  |  RKS", 11.5, False, MUTED, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)
    add_text_box(sl, 10.8, 7.09, 1.98, 0.30, [(f"Slide {sn} of {tot}", 11.5, True, NAVY, 0)], align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)


def add_simple_banner(sl, title: str, body: str, top=5.32, h=1.45, fill=LIGHT_AMBER_BG, border=AMBER_NODE):
    add_card(sl, 0.55, top, 12.23, h, fill=fill, border=border, border_pt=1.4)
    strip = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(top), Inches(0.13), Inches(h))
    strip.fill.solid(); strip.fill.fore_color.rgb = border; no_border(strip)
    add_text_box(sl, 0.82, top + 0.12, 11.75, h - 0.22, [
        (title, 18.5, True, border, 5),
        (body, 17.5, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)


def add_qa_grid(sl, qa_list):
    for qi, (qt, qa, qc, qf) in enumerate(qa_list):
        col = qi % 2; row = qi // 2
        qx = 0.55 + col * 6.22; qy = 1.45 + row * 2.65
        add_card(sl, qx, qy, 6.00, 2.40, fill=qf, border=qc, border_pt=1.5)
        add_text_box(sl, qx + 0.20, qy + 0.18, 5.60, 2.04, [(qt, 18.5, True, qc, 10), (qa, 17.2, False, CHARCOAL, 0)])


def build_pptx(root: str, temp_dir: str, svgs: dict[str, str], out_pptx: str):
    wm = prepare_faint_watermark(os.path.join(root, "watermark.png"), os.path.join(temp_dir, "watermark_faint.png"), 0.085)
    soelogo = os.path.join(root, "soelogo.png")

    prs = Presentation()
    prs.slide_width = SLIDE_W; prs.slide_height = SLIDE_H
    enforce_theme_cambria(prs)
    blank = prs.slide_layouts[6]

    TOTAL_SLIDES = 53
    slide_idx = 0
    section_starts = {}

    def next_slide(title=None, badge=None, tsz=29.0, mark=None):
        nonlocal slide_idx
        sl = prs.slides.add_slide(blank)
        slide_idx += 1
        if title is not None:
            decorate_slide(sl, title, badge, slide_idx, TOTAL_SLIDES, soelogo, wm, tsz=tsz)
        if mark is not None:
            section_starts[mark] = (slide_idx - 1, sl)
        return sl

    # SLIDE 1: TITLE
    s0 = next_slide()
    s0.background.fill.solid(); s0.background.fill.fore_color.rgb = WHITE
    s0.shapes.add_picture(wm, Inches(4.36), Inches(1.65), width=Inches(4.60), height=Inches(4.22))
    b1 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.42), SLIDE_H); b1.fill.solid(); b1.fill.fore_color.rgb = NAVY; no_border(b1)
    b2 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.42), Inches(0), Inches(0.14), SLIDE_H); b2.fill.solid(); b2.fill.fore_color.rgb = TEAL; no_border(b2)
    s0.shapes.add_picture(soelogo, Inches(8.85), Inches(0.35), width=Inches(3.95))

    pill = add_card(s0, 0.95, 1.35, 5.4, 0.44, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE, border_pt=1.2, radius=0.45)
    ptf = pill.text_frame; ptf.vertical_anchor = MSO_ANCHOR.MIDDLE; pp = ptf.paragraphs[0]; pp.alignment = PP_ALIGN.CENTER
    set_run(pp.add_run(), "SEML4212  •  NEURAL NETWORKS & DEEP LEARNING", 14.5, bold=True, color=NAVY)
    add_text_box(s0, 0.95, 2.05, 11.6, 1.75, [
        ("Module 2: Mathematics of Neural Networks", 36, True, NAVY, 12),
        ("Linear Algebra, Loss Functions, Gradient Descent, Backpropagation & Regularization", 20.5, False, TEAL, 6),
    ])
    for ci, (k, v) in enumerate([
        ("Course", "SEML4212 (NNDL)  •  4 Credits (200 Marks)"),
        ("Department", "CSE (Machine Learning & AI)"),
        ("Module Metrics", "06 Hours  •  12% Weightage  •  CO1, CO3"),
    ]):
        cx = 0.95 + ci * 3.95
        add_card(s0, cx, 4.45, 3.70, 1.20, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0)
        bar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(4.45), Inches(3.70), Inches(0.08)); bar.fill.solid(); bar.fill.fore_color.rgb = TEAL if ci == 1 else NAVY; no_border(bar)
        add_text_box(s0, cx + 0.14, 4.62, 3.42, 0.95, [(k, 16, True, TEAL, 4), (v, 17.5, True, NAVY, 0)])

    add_card(s0, 0.95, 5.84, 5.55, 0.54, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0, radius=0.04)
    pbar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(5.84), Inches(0.09), Inches(0.54)); pbar.fill.solid(); pbar.fill.fore_color.rgb = TEAL; no_border(pbar)
    add_text_box(s0, 1.16, 5.86, 5.25, 0.50, [{"space_after": 0, "runs": [("Presented by:  ", 16.5, True, TEAL), ("Mr. Rajkumar Sharma", 18.5, True, NAVY)]}], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)
    add_text_box(s0, 0.95, 6.60, 11.5, 0.45, [("School of Engineering  |  P P Savani University", 14, True, MUTED, 0)])
    add_notes(s0, "Welcome to Module 2: Mathematics of Neural Networks. We make every formula friendly using plain-English boxes, everyday analogies and hand-checked numericals.")

    # SLIDE 2: TABLE OF CONTENTS
    toc_slide = next_slide("Table of Contents", "MODULE 2 ROADMAP")

    # =========================================================================
    # OVERVIEW & RECAP (Slides 3-5)
    # =========================================================================
    # Slide 3
    sl = next_slide("Quick Recap of Module 1 & Our Open Question", "MODULE 2 • RECAP", mark="L1")
    for ci, (ct, csub, cbody, cf, cc) in enumerate([
        ("1. One Neuron", "z = w·x + b   →   ŷ = f(z)", "Multiplies inputs by weights, adds bias, then applies activation.", LIGHT_BLUE_BG, NAVY),
        ("2. A Full Network", "Layers of Connected Neurons", "Forward pass sends data strictly left → right to make prediction ŷ.", LIGHT_TEAL_BG, TEAL),
        ("3. The Open Question", "Who Chooses the Weights?", "In Module 1 we picked weights by hand. Real models have millions of weights!", LIGHT_AMBER_BG, AMBER_NODE),
    ]):
        cx = 0.55 + ci * 4.18
        add_card(sl, cx, 1.45, 3.88, 3.60, fill=cf, border=cc, border_pt=1.5)
        add_text_box(sl, cx + 0.18, 1.65, 3.52, 3.20, [(ct, 21.0, True, cc, 10), (csub, 18.5, True, NAVY, 12), (cbody, 17.5, False, CHARCOAL, 0)])
    add_simple_banner(sl, "Module 2 Goal — Worked Out By Hand!",
        "Module 1's 2-2-1 network predicted ŷ = 0.599 for x = [1, 0.5]. If the true answer is t = 1, how should its 9 weights & biases change? By Lecture 4 you will calculate that exact step!",
        top=5.30, h=1.48, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Bridge Module 1 directly into Module 2: students already know the forward pass; now they learn how weights update automatically.")

    # Slide 4
    sl = next_slide("How a Network Learns: One Training Loop", "MODULE 2 • OVERVIEW")
    add_framed_picture(sl, svgs["loop"], 0.55, 1.40, 12.23, 3.65, fill=WHITE, border=NAVY)
    add_simple_banner(sl, "In Simple Words: Studying for a University Exam!",
        "1. Attempt a practice question (Forward Pass)  →  2. Check marks lost (Loss)  →  3. Spot which step went wrong (Backprop)  →  4. Fix your method slightly (Gradient Descent). Repeat until confident!",
        top=5.28, h=1.50, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Use the exam-preparation loop analogy so students immediately see why Forward, Loss, Backprop and Gradient Descent run in a cycle.")

    # Slide 5
    sl = next_slide("Six Lectures, One Goal: Learning the Weights", "MODULE 2 • ROADMAP")
    lecs = [
        ("Lecture 1: Linear Algebra", "Scalars, vectors, matrices, dot product & whole layer z = Wx + b.", NAVY, LIGHT_BLUE_BG),
        ("Lecture 2: Loss Functions", "MSE, MAE, Binary Cross-Entropy & Categorical Cross-Entropy.", TEAL, LIGHT_TEAL_BG),
        ("Lecture 3: Gradient Descent", "Slopes, w ← w − η·∂L/∂w, learning rate η, Batch/SGD/Mini-batch.", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("Lecture 4: Backpropagation", "Chain rule, blame assignment, worked 1-neuron & 2-2-1 network.", GREEN_NODE, LIGHT_GREEN_BG),
        ("Lecture 5: Overfitting", "Train/Val/Test split, learning curves & Bias–Variance trade-off.", AMBER_NODE, LIGHT_AMBER_BG),
        ("Lecture 6: Regularization", "L1, L2 weight decay, Dropout, Early Stopping & MNIST Lab.", RED_ACCENT, LIGHT_RED_BG),
    ]
    for li, (lt, lb, lc, lf) in enumerate(lecs):
        col = li % 3; row = li // 3
        lx = 0.55 + col * 4.18; ly = 1.45 + row * 2.68
        add_card(sl, lx, ly, 3.88, 2.42, fill=lf, border=lc, border_pt=1.5)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(lx), Inches(ly), Inches(3.88), Inches(0.11)); bar.fill.solid(); bar.fill.fore_color.rgb = lc; no_border(bar)
        add_text_box(sl, lx + 0.16, ly + 0.24, 3.56, 2.02, [(lt, 20.0, True, lc, 10), (lb, 17.2, False, CHARCOAL, 0)])
    add_notes(sl, "Module 2 carries 12% weightage (6 hours, CO1 & CO3, Bloom's levels 2–4).")

    # =========================================================================
    # LECTURE 1: LINEAR ALGEBRA BASICS (Slides 6-12)
    # =========================================================================
    # Slide 6
    sl = next_slide("Four Kinds of Number Containers (Tensors)", "LECTURE 1 • LINEAR ALGEBRA")
    add_framed_picture(sl, svgs["tensors"], 0.55, 1.40, 12.23, 3.82, fill=WHITE, border=NAVY)
    add_simple_banner(sl, "In Simple Words: Count the Directions!",
        "A tensor is just a box of numbers. Scalar = 0 directions, Vector = 1 direction (list), Matrix = 2 directions (table), Color Image = 3 directions (224×224×3). A batch of 32 images is a 4-D tensor: (32, 224, 224, 3)!",
        top=5.42, h=1.35, fill=LIGHT_TEAL_BG, border=TEAL)
    add_notes(sl, "Make 'tensor' un-scary: it's simply a clean box of numbers indexed by dimensions.")

    # Slide 7
    sl = next_slide("The Dot Product: Multiply Pairs, Then Add", "LECTURE 1 • LINEAR ALGEBRA")
    add_card(sl, 0.55, 1.42, 6.20, 3.70, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.78, 1.54, 5.74, 0.44, [("Formula:   a · b = a₁b₁ + a₂b₂ + … + aₙbₙ", 19.5, True, NAVY, 0)])
    add_styled_table(sl, [
        ["Position", "1st", "2nd", "3rd"],
        ["Vector a", "2", "3", "1"],
        ["Vector b", "4", "0", "5"],
        ["Product a × b", "8", "0", "5"],
        ["Add Together", "8 + 0 + 5  =", "13 (One Number!)", ""],
    ], 0.78, 2.08, 5.74, 2.75, [1.55, 1.15, 1.84, 1.20], 15.0, TEAL, {1,2,3})

    add_card(sl, 6.98, 1.42, 5.80, 3.70, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 7.20, 1.54, 5.36, 0.44, [("Real-Life Example: Your Final Grade!", 20.0, True, AMBER_NODE, 0)])
    add_bullet_list(sl, 7.18, 2.08, 5.42, 2.85, [
        ("Weights w: ", "[0.3 test,  0.2 assignment,  0.5 exam]"),
        ("Your Marks x: ", "[80,  90,  70]"),
        ("Dot Product: ", "0.3(80) + 0.2(90) + 0.5(70)"),
        ("Final Score: ", "24 + 18 + 35 = 77 Marks!"),
    ], size_pt=18.0, space_after=11)

    add_simple_banner(sl, "Exam Tip:",
        "A neuron's weighted sum IS a dot product (z = w·x + b). Both vectors MUST have the same length, and always write every pair product before adding!",
        top=5.35, h=1.38, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Students calculate weighted averages for grades all the time — point out that dot product is the exact same arithmetic.")

    # Slide 8
    sl = next_slide("Matrix Multiplication: Rows Meet Columns", "LECTURE 1 • LINEAR ALGEBRA")
    add_card(sl, 0.55, 1.42, 5.95, 3.75, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.78, 1.54, 5.50, 0.44, [("Example: A (2×2) × B (2×2) = AB", 19.5, True, NAVY, 0)])
    add_styled_table(sl, [
        ["Cell Position", "Row · Column Dot Product", "Result"],
        ["Row 1 · Col 1", "1×5  +  2×7", "19"],
        ["Row 1 · Col 2", "1×6  +  2×8", "22"],
        ["Row 2 · Col 1", "3×5  +  4×7", "43"],
        ["Row 2 · Col 2", "3×6  +  4×8", "50"],
    ], 0.78, 2.08, 5.50, 2.85, [1.55, 2.55, 1.40], 15.5, NAVY, {0,2})

    add_card(sl, 6.75, 1.42, 6.03, 3.75, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 6.98, 1.54, 5.58, 0.44, [("The Shape Rule: (m × n) · (n × p) = (m × p)", 19.5, True, TEAL, 0)])
    add_bullet_list(sl, 6.95, 2.12, 5.65, 2.85, [
        "Every entry in AB is one dot product: Row of A × Col of B.",
        "Middle numbers MUST match! (2×3)·(3×4) = (2×4) works.",
        "(2×3)·(2×3) is NOT allowed — middle 3 ≠ 2!",
        "Order matters: A×B is usually NOT equal to B×A.",
    ], size_pt=18.0, space_after=11)

    add_simple_banner(sl, "In Simple Words:",
        "Always write matrix shapes side-by-side first: match the inner two numbers, and keep the outer two numbers as your answer size!",
        top=5.38, h=1.35, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Inner numbers match, outer numbers give the output shape — repeat this rule out loud with students.")

    # Slide 9
    sl = next_slide("Three More Matrix Operations You Will Meet", "LECTURE 1 • LINEAR ALGEBRA")
    ops = [
        ("1. Transpose  Aᵀ", "Flip rows into columns!\n[[1, 2], [3, 4]]ᵀ = [[1, 3], [2, 4]]\n\nA 2×3 matrix becomes 3×2.\nUsed in Backprop to pass δ backward via Wᵀ!", NAVY, LIGHT_BLUE_BG),
        ("2. Element-Wise  A ⊙ B", "Multiply matching spots!\n[[1,2],[3,4]] ⊙ [[5,6],[7,8]]\n= [[5, 12], [21, 32]]\n\nNeeds same shape!\nUsed in Backprop & Dropout masks.", TEAL, LIGHT_TEAL_BG),
        ("3. Squared Length  ‖w‖²", "Square every item & add!\n‖[2, −1, 0.5]‖²\n= 4 + 1 + 0.25 = 5.25\n\nMeasures how big weights are.\nUsed in L2 Regularization (Lecture 6).", AMBER_NODE, LIGHT_AMBER_BG),
    ]
    for oi, (ot, ob, oc, of) in enumerate(ops):
        ox = 0.55 + oi * 4.18
        add_card(sl, ox, 1.45, 3.88, 5.30, fill=of, border=oc, border_pt=1.5)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(ox), Inches(1.45), Inches(3.88), Inches(0.12)); bar.fill.solid(); bar.fill.fore_color.rgb = oc; no_border(bar)
        add_text_box(sl, ox + 0.16, 1.72, 3.56, 4.85, [(ot, 20.5, True, oc, 12), (ob, 17.2, False, CHARCOAL, 0)])
    add_notes(sl, "Contrast A×B (19,22,43,50) vs A⊙B (5,12,21,32) on the exact same numbers — very clear exam distinction.")

    # Slide 10
    sl = next_slide("A Whole Layer in One Line: z = Wx + b", "LECTURE 1 • LINEAR ALGEBRA")
    add_framed_picture(sl, svgs["layer_vec"], 0.55, 1.40, 12.23, 3.92, fill=WHITE, border=NAVY)
    add_simple_banner(sl, "Why Deep Learning Runs So Fast on GPUs:",
        "Row 1 of W holds Neuron 1's weights; Row 2 holds Neuron 2's. One single matrix multiply computes 100 or 1,000 neurons simultaneously instead of looping one neuron at a time!",
        top=5.50, h=1.28, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Verify z1 = 0.1(1)+0.2(2)+0.3(3)+0.1 = 1.5 and z2 = 0.4(1)+0(2)-0.1(3)-0.2 = -0.1, giving ReLU [1.5, 0].")

    # Slide 11
    sl = next_slide("Shapes in a Real Network (784 – 128 – 64 – 10)", "LECTURE 1 • LINEAR ALGEBRA")
    add_styled_table(sl, [
        ["Layer", "Weight W Shape", "Bias b Shape", "Single Image", "Batch of 32 Images"],
        ["Input (28×28 pixels)", "–", "–", "784", "(32, 784)"],
        ["Hidden 1 (ReLU)", "128 × 784", "128", "128", "(32, 128)"],
        ["Hidden 2 (ReLU)", "64 × 128", "64", "64", "(32, 64)"],
        ["Output (10 digits)", "10 × 64", "10", "10", "(32, 10)"],
    ], 0.55, 1.45, 12.23, 3.30, [2.85, 2.30, 1.95, 2.15, 2.98], 16.0, NAVY, {1,2,3,4})
    add_simple_banner(sl, "Exam & Coding Lab Pro Tip:",
        "Most Deep Learning crashes are shape mismatches! Before coding, check: columns of W ALWAYS match the previous layer size. Total here: 784×128+128 + 128×64+64 + 64×10+10 = 109,386 parameters!",
        top=5.00, h=1.70, fill=LIGHT_TEAL_BG, border=TEAL)
    add_notes(sl, "Links directly back to Module 1's parameter counting slide and shows how mini-batches add one dimension.")

    # Slide 12
    sl = next_slide("Lecture 1 Check Yourself: Linear Algebra", "LECTURE 1 • CHECK YOURSELF")
    add_qa_grid(sl, [
        ("Q1: Find [1, −2, 3] · [4, 0.5, 2].", "A: 1(4) + (−2)(0.5) + 3(2) = 4 − 1 + 6 = 9.", NAVY, LIGHT_BLUE_BG),
        ("Q2: Can a 4×3 matrix multiply a vector of length 4?", "A: No! Shape is 4×3, so input length must match columns = 3.", RED_ACCENT, LIGHT_RED_BG),
        ("Q3: 5 inputs, 3 neurons → give W, b shapes & params.", "A: W is 3×5, b has 3 values → 15 + 3 = 18 parameters.", TEAL, LIGHT_TEAL_BG),
        ("Q4: Multiply A = [[1,0],[2,3]] by B = [[2,1],[1,4]].", "A: Row 1 = [2, 1]; Row 2 = [7, 14].", GREEN_NODE, LIGHT_GREEN_BG),
    ])
    add_notes(sl, "Quick self-check on dot products, shape matching and matrix multiplication before Loss Functions.")

    # =========================================================================
    # LECTURE 2: LOSS FUNCTIONS (Slides 13-19)
    # =========================================================================
    # Slide 13
    sl = next_slide("What Is a Loss Function?", "LECTURE 2 • LOSS FUNCTIONS", mark="L2")
    lsteps = [
        ("1. Compare", "Compare prediction ŷ against true target t.", LIGHT_BLUE_BG, NAVY),
        ("2. Penalize", "Turn every mistake into a positive penalty score.", LIGHT_TEAL_BG, TEAL),
        ("3. Average", "Combine over all examples into ONE number L!", LIGHT_GREEN_BG, GREEN_NODE),
    ]
    for li, (lt, lb, lf, lc) in enumerate(lsteps):
        lx = 0.55 + li * 4.18
        add_card(sl, lx, 1.45, 3.88, 2.25, fill=lf, border=lc, border_pt=1.5)
        add_text_box(sl, lx + 0.18, 1.65, 3.52, 1.85, [(lt, 21.0, True, lc, 10), (lb, 18.0, False, CHARCOAL, 0)])

    add_card(sl, 0.55, 3.92, 12.23, 1.25, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.4)
    add_text_box(sl, 0.80, 4.04, 11.75, 1.00, [
        ("Real-Life Example: House Price Predictor (True Price = ₹50 Lakh)", 19.0, True, AMBER_NODE, 5),
        ("Model A predicts ₹48 Lakh (error = 2). Model B predicts ₹30 Lakh (error = 20) → Model B gets a MUCH bigger penalty!", 18.0, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)

    add_simple_banner(sl, "Exam Distinction: Loss vs Cost vs Accuracy",
        "Loss = error for 1 example; Cost = average over whole dataset. Accuracy is easy for humans to read, while smooth Loss is what Gradient Descent actually shrinks!",
        top=5.38, h=1.35, fill=LIGHT_GREY_BG, border=NAVY)
    add_notes(sl, "Think of loss like marks lost in an exam: lower loss means fewer mistakes.")

    # Slide 14
    sl = next_slide("Regression Losses: Worked MSE vs MAE Example", "LECTURE 2 • LOSS FUNCTIONS")
    add_card(sl, 0.55, 1.40, 12.23, 1.15, fill=NAVY, border=TEAL, border_pt=1.8)
    add_text_box(sl, 0.78, 1.48, 11.78, 0.98, [
        ("MSE = (1/n) Σ (tᵢ − ŷᵢ)²      |      MAE = (1/n) Σ |tᵢ − ŷᵢ|", 23.0, True, WHITE, 4),
        ("Squaring punishes big errors heavily; Absolute error grows evenly.", 16.5, False, RGBColor(186, 230, 253), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_styled_table(sl, [
        ["Example", "True t", "Pred ŷ", "Error (t − ŷ)", "Squared (t − ŷ)²", "Absolute |t − ŷ|"],
        ["House 1", "3", "2.5", "0.5", "0.25", "0.5"],
        ["House 2", "5", "5.0", "0", "0", "0"],
        ["House 3", "2", "4.0", "−2.0", "4.00  (Huge!)", "2.0"],
        ["Total / Mean (n=3)", "–", "–", "–", "4.25 / 3 → MSE = 1.417", "2.5 / 3 → MAE = 0.833"],
    ], 0.55, 2.74, 12.23, 2.75, [1.95, 1.10, 1.10, 1.85, 3.25, 2.98], 15.2, TEAL, {1,2,3})

    add_simple_banner(sl, "When to Choose MSE vs MAE:",
        "Use MSE as default for normal regression. Switch to MAE if your data has crazy noisy typos/outliers (e.g., someone typed ₹500 Crore for a tiny flat!), because squaring would blow it up.",
        top=5.65, h=1.12, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Point out that Example 3 alone creates 4.00 out of 4.25 in MSE — demonstrating outlier sensitivity.")

    # Slide 15
    sl = next_slide("Binary Cross-Entropy: For Yes-or-No Tasks", "LECTURE 2 • LOSS FUNCTIONS")
    add_framed_picture(sl, svgs["bce"], 0.55, 1.40, 6.20, 3.85, fill=WHITE, border=NAVY)
    add_card(sl, 6.95, 1.40, 5.83, 3.85, fill=LIGHT_BLUE_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.18, 1.52, 5.38, 0.44, [("L = −[ t·ln(ŷ) + (1 − t)·ln(1 − ŷ) ]", 19.0, True, NAVY, 0)])
    add_bullet_list(sl, 7.15, 2.06, 5.45, 3.05, [
        "t is 0 or 1; ŷ is Sigmoid probability (0 to 1).",
        ("Confident & Right (ŷ = 0.9): ", "Loss = 0.105 (Tiny!)."),
        ("Unsure Guess (ŷ = 0.5): ", "Loss = 0.693."),
        ("Confident & WRONG (ŷ = 0.1): ", "Loss = 2.303 (Huge penalty!)."),
    ], size_pt=17.8, space_after=11)
    add_simple_banner(sl, "In Simple Words (Spam Filter Example):",
        "Binary Cross-Entropy strongly punishes being loudly wrong! That teaches the model to be honest about its confidence.",
        top=5.45, h=1.32, fill=LIGHT_TEAL_BG, border=TEAL)
    add_notes(sl, "Highlight 0.105 vs 2.303 cleanly — exponential curve makes confident mistakes hurt.")

    # Slide 16
    sl = next_slide("Categorical Cross-Entropy: Multiple Classes", "LECTURE 2 • LOSS FUNCTIONS")
    add_card(sl, 0.55, 1.40, 12.23, 1.25, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.80, 1.50, 11.75, 1.05, [
        ("Formula:   L = − Σ tₖ · ln(ŷₖ)  =  − ln( predicted probability of the TRUE class )", 20.5, True, NAVY, 6),
        ("One-Hot Target for a Dog photo among [Cat, Dog, Bird]:  t = [0, 1, 0]", 18.0, True, TEAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_styled_table(sl, [
        ["Class", "True t", "Good Pred ŷ", "Loss Contribution"],
        ["Cat", "0", "0.2", "0"],
        ["Dog ✓", "1", "0.7", "−ln(0.7) = 0.357"],
        ["Bird", "0", "0.1", "0"],
    ], 0.55, 2.85, 5.95, 2.40, [1.30, 1.00, 1.45, 2.20], 15.5, GREEN_NODE, {1,2})

    add_styled_table(sl, [
        ["Class", "True t", "Bad Pred ŷ", "Loss Contribution"],
        ["Cat", "0", "0.6", "0"],
        ["Dog ✓", "1", "0.1", "−ln(0.1) = 2.303"],
        ["Bird", "0", "0.3", "0"],
    ], 6.83, 2.85, 5.95, 2.40, [1.30, 1.00, 1.45, 2.20], 15.5, RED_ACCENT, {1,2})

    add_simple_banner(sl, "Standard Deep Learning Pair:",
        "Softmax Output + Categorical Cross-Entropy go hand-in-hand! Only the probability given to the correct class matters: push it toward 1.0 and loss drops toward 0.",
        top=5.45, h=1.32, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Only t=1 term survives, so L = -ln(probability of true class). Super easy calculation!")

    # Slide 17
    sl = next_slide("Cheat Guide: Which Loss Function Goes Where?", "LECTURE 2 • LOSS FUNCTIONS")
    add_styled_table(sl, [
        ["Task & Real-Life Example", "Output Layer", "Loss Function", "Keras Name"],
        ["Regression (House price, crop yield)", "1 neuron, Linear", "MSE (or MAE if outliers)", "'mse' or 'mae'"],
        ["Binary (Spam filter, disease yes/no)", "1 neuron, Sigmoid", "Binary Cross-Entropy", "'binary_crossentropy'"],
        ["Multi-Class (Handwritten digits 0–9)", "10 neurons, Softmax", "Categorical Cross-Entropy", "'sparse_categorical_crossentropy'"],
        ["Multi-Label (Tags on one photo)", "Sigmoid per neuron", "Binary Cross-Entropy each", "'binary_crossentropy'"],
    ], 0.55, 1.42, 12.23, 3.65, [3.65, 2.45, 2.95, 3.18], 15.2, NAVY)

    add_simple_banner(sl, "Why Not Use MSE With Sigmoid Classification?",
        "With Sigmoid, MSE gives a tiny flat slope when confidently wrong, so learning stalls! Cross-Entropy gives a clean linear error slope (ŷ − t): big mistake = big step!",
        top=5.30, h=1.48, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "5-mark exam classic: give the task-loss table and explain why Cross-Entropy beats MSE for classifiers.")

    # Slide 18
    sl = next_slide("Lecture 2 Check Yourself: Loss Functions", "LECTURE 2 • CHECK YOURSELF")
    add_qa_grid(sl, [
        ("Q1: t = [4, 1], ŷ = [3, 3]. Find MSE and MAE.", "A: Errors are 1 and −2 → MSE = (1+4)/2 = 2.5; MAE = (1+2)/2 = 1.5.", NAVY, LIGHT_BLUE_BG),
        ("Q2: Spam prediction ŷ = 0.8. Find BCE if t=1 vs t=0.", "A: If Spam (t=1): −ln(0.8) = 0.223. If Not Spam (t=0): −ln(0.2) = 1.609.", TEAL, LIGHT_TEAL_BG),
        ("Q3: Which loss for (a) crop yield, (b) 5 leaf diseases?", "A: (a) MSE (number prediction). (b) Softmax + Categorical Cross-Entropy.", GREEN_NODE, LIGHT_GREEN_BG),
        ("Q4: Softmax = [0.1, 0.6, 0.3], true class is 3rd. Find L.", "A: Only 3rd class counts: L = −ln(0.3) = 1.204.", AMBER_NODE, LIGHT_AMBER_BG),
    ])
    add_notes(sl, "Check Q1–Q4 orally with students before Gradient Descent.")

    # =========================================================================
    # LECTURE 3: GRADIENT DESCENT (Slides 19-25)
    # =========================================================================
    # Slide 19
    sl = next_slide("A Derivative Is Simply a Slope", "LECTURE 3 • GRADIENT DESCENT", mark="L3")
    add_framed_picture(sl, svgs["gd_slope"], 0.55, 1.40, 6.45, 3.85, fill=WHITE, border=TEAL)
    add_card(sl, 7.20, 1.40, 5.58, 3.85, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 7.42, 1.52, 5.14, 0.44, [("L(w) = (w − 3)²  →  dL/dw = 2(w − 3)", 19.5, True, NAVY, 0)])
    add_styled_table(sl, [
        ["Current w", "Slope 2(w − 3)", "Where to Step"],
        ["w = 1", "−4 (negative)", "Increase w (Go Right →)"],
        ["w = 3", "0 (flat bottom)", "Stay! Minimum reached ✓"],
        ["w = 5", "+4 (positive)", "Decrease w (← Go Left)"],
    ], 7.42, 2.08, 5.14, 2.30, [1.25, 1.75, 2.14], 14.5, TEAL, {0})
    add_text_box(sl, 7.42, 4.46, 5.14, 0.65, [("Many Weights? Vector of slopes = Gradient ∇L (points uphill!).", 15.5, True, CHARCOAL, 0)])

    add_simple_banner(sl, "In Simple Words:",
        "The slope tells us which way increases Loss. Since we want MINIMUM loss, we ALWAYS step in the OPPOSITE direction of the slope!",
        top=5.45, h=1.32, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Gradient always points uphill; putting a minus sign walks us downhill.")

    # Slide 20
    sl = next_slide("Gradient Descent: Walk Downhill Step by Step", "LECTURE 3 • GRADIENT DESCENT")
    add_card(sl, 0.85, 1.42, 11.63, 1.25, fill=NAVY, border=TEAL, border_pt=1.8)
    add_text_box(sl, 1.05, 1.50, 11.23, 1.08, [
        ("The Update Rule:    w  ←  w  −  η · (∂L / ∂w)", 27.0, True, WHITE, 4),
        ("η (eta) = step size (learning rate)   |   ∂L/∂w = current slope   |   Minus (−) = step downhill!", 16.5, False, RGBColor(186, 230, 253), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(sl, 0.55, 2.88, 5.95, 2.35, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 0.78, 3.00, 5.50, 2.10, [
        ("4-Step Algorithm:", 20.0, True, TEAL, 8),
        ("1. Start with small random weights.\n2. Find the slope ∂L/∂w for every weight.\n3. Update every weight using w ← w − η·∂L/∂w.\n4. Repeat until Loss stops dropping!", 17.2, False, CHARCOAL, 0),
    ])

    add_card(sl, 6.83, 2.88, 5.95, 2.35, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 7.06, 3.00, 5.50, 2.10, [
        ("Real-Life Story: Walking Down a Hill in Thick Fog!", 19.5, True, AMBER_NODE, 8),
        ("You cannot see the valley bottom! So you feel the ground under your shoes: whichever way slopes DOWN, take one careful step, feel again, and repeat!", 17.5, False, CHARCOAL, 0),
    ])

    add_simple_banner(sl, "Why Steps Shrink Near the Bottom:",
        "Near the valley minimum the ground flattens out (slope → 0), so updates automatically become gentler without overshooting!",
        top=5.42, h=1.35, fill=LIGHT_GREY_BG, border=NAVY)
    add_notes(sl, "The thick-fog hill-walking analogy is one of the best intuitive visuals for Gradient Descent.")

    # Slide 21
    sl = next_slide("Worked Example: Gradient Descent by Hand (5 Steps)", "LECTURE 3 • WORKED EXAMPLE")
    add_text_box(sl, 0.55, 1.28, 12.23, 0.38, [("Function: L(w) = (w − 3)²,   Slope = 2(w − 3),   Start w = 0,   Learning Rate η = 0.1", 18.5, True, TEAL, 0)])
    add_styled_table(sl, [
        ["Step", "Current w", "Loss L(w)", "Slope = 2(w − 3)", "New w = w − 0.1 × Slope"],
        ["0", "0", "9.000", "−6.000", "0 − 0.1(−6) = 0.600"],
        ["1", "0.600", "5.760", "−4.800", "0.6 + 0.48 = 1.080"],
        ["2", "1.080", "3.686", "−3.840", "1.08 + 0.384 = 1.464"],
        ["3", "1.464", "2.359", "−3.072", "1.464 + 0.307 = 1.771"],
        ["4", "1.771", "1.510", "−2.458", "1.771 + 0.246 = 2.017"],
    ], 0.55, 1.78, 12.23, 3.65, [1.10, 1.65, 1.75, 2.55, 5.18], 15.8, NAVY, {0,1,2,3})
    add_simple_banner(sl, "Exam Tip — Show Every Step Table:",
        "Watch Loss drop steadily: 9 → 5.76 → 3.69 → 2.36 → 1.51! After ~30 steps, w smoothly reaches 3.0. Always draw this table in numerical exam problems!",
        top=5.62, h=1.15, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Notice step sizes shrink naturally: +0.6, +0.48, +0.384, +0.307, +0.246.")

    # Slide 22
    sl = next_slide("The Learning Rate (η): Step Size Matters!", "LECTURE 3 • GRADIENT DESCENT")
    add_framed_picture(sl, svgs["lr"], 0.55, 1.40, 12.23, 3.75, fill=WHITE, border=NAVY)
    add_simple_banner(sl, "Exam & Coding Lab Troubleshooting Rule:",
        "Typical η values: 0.1 down to 0.0001.  If your loss explodes or bounces wildly → LOWER η (divide by 10).  If loss drops painfully slowly → RAISE η slightly!",
        top=5.35, h=1.40, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Show students the 3 visual behaviors directly: crawl vs smooth landing vs wild divergence.")

    # Slide 23
    sl = next_slide("Three Variants: Batch, Stochastic & Mini-Batch GD", "LECTURE 3 • GRADIENT DESCENT")
    add_styled_table(sl, [
        ["Variant", "Examples / Update", "Updates (for 1,000 rows)", "Advantage", "Drawback"],
        ["Batch GD", "All 1,000 at once", "1 update / epoch", "Smooth, exact slope", "Very slow; huge RAM"],
        ["Stochastic (SGD)", "1 example at a time", "1,000 updates / epoch", "Fast & cheap updates", "Noisy zig-zag path"],
        ["Mini-Batch GD ✓", "Small batch (e.g. 100)", "10 updates / epoch", "Best speed + GPU fit!", "Extra setting: batch size"],
    ], 0.55, 1.42, 12.23, 2.85, [2.25, 2.15, 2.55, 2.65, 2.63], 15.5, NAVY, {1,2})

    add_card(sl, 0.55, 4.45, 5.95, 2.35, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.4)
    add_text_box(sl, 0.78, 4.58, 5.50, 2.10, [
        ("3 Terms You Must Know:", 19.5, True, TEAL, 8),
        ("• Epoch: 1 full pass through ALL data.\n• Batch Size: Examples per update (32, 64, 128).\n• Iterations/Epoch = Examples ÷ Batch Size.", 17.0, False, CHARCOAL, 0),
    ])

    add_card(sl, 6.83, 4.45, 5.95, 2.35, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.4)
    add_text_box(sl, 7.06, 4.58, 5.50, 2.10, [
        ("Real-Life Analogy: Reading a Textbook", 19.5, True, AMBER_NODE, 8),
        ("Batch reads the ENTIRE book before correcting; SGD corrects after EVERY single line; Mini-batch corrects nicely after EVERY page!", 17.5, False, CHARCOAL, 0),
    ])
    add_notes(sl, "Important terminology check: Epoch vs Iteration vs Batch Size is an extremely common 2-mark exam question.")

    # Slide 24
    sl = next_slide("Where Gradient Descent Can Get Stuck", "LECTURE 3 • GRADIENT DESCENT")
    add_framed_picture(sl, svgs["minima"], 0.55, 1.40, 6.90, 3.85, fill=WHITE, border=NAVY)
    add_card(sl, 7.65, 1.40, 5.13, 3.85, fill=LIGHT_RED_BG, border=RED_ACCENT, border_pt=1.5)
    add_text_box(sl, 7.88, 1.54, 4.68, 0.44, [("3 Common Roadblocks:", 20.0, True, RED_ACCENT, 0)])
    add_bullet_list(sl, 7.85, 2.08, 4.75, 3.00, [
        ("Local Minimum: ", "Shallow valley where slope = 0, trapping small steps."),
        ("Plateau / Saddle: ", "Flat region where slope ≈ 0, so training crawls."),
        ("What Helps? ", "Mini-batch noise bounces out + smart optimizers like Momentum & Adam (Module 3)!"),
    ], size_pt=17.8, space_after=12)
    add_simple_banner(sl, "Preview of Module 3:",
        "Momentum adds 'rolling ball speed' to roll smoothly right across flat plateaus and shallow valleys!",
        top=5.45, h=1.32, fill=LIGHT_TEAL_BG, border=TEAL)
    add_notes(sl, "Keep this clean and visual: local trap vs flat plateau, plus mini-batch noise & Momentum/Adam as the cure.")

    # Slide 25
    sl = next_slide("Lecture 3 Check Yourself: Gradient Descent", "LECTURE 3 • CHECK YOURSELF")
    add_qa_grid(sl, [
        ("Q1: L(w)=(w−2)², w=5, η=0.25. Take 1 step. Did L drop?", "A: Slope = 2(5−2)=6. New w = 5 − 0.25×6 = 3.5. Loss drops 9 → 2.25 ✓.", NAVY, LIGHT_BLUE_BG),
        ("Q2: Loss bounces wildly & grows. What should you fix?", "A: Learning rate η is too large! Lower η (e.g. divide by 10).", RED_ACCENT, LIGHT_RED_BG),
        ("Q3: 6,000 images, batch size 50. How many iterations?", "A: 6,000 ÷ 50 = 120 iterations/epoch (1,200 in 10 epochs).", TEAL, LIGHT_TEAL_BG),
        ("Q4: Why is there a MINUS sign in w ← w − η·∂L/∂w?", "A: Because gradient points UPHILL; minus moves downhill toward minimum loss!", GREEN_NODE, LIGHT_GREEN_BG),
    ])
    add_notes(sl, "Verify every student can compute one gradient step and iterations/epoch before Backpropagation.")

    # =========================================================================
    # LECTURE 4: BACKPROPAGATION (Slides 26-34)
    # =========================================================================
    # Slide 26
    sl = next_slide("Why Do We Need Backpropagation?", "LECTURE 4 • BACKPROPAGATION", mark="L4")
    add_card(sl, 0.55, 1.42, 5.95, 3.65, fill=LIGHT_RED_BG, border=RED_ACCENT, border_pt=1.5)
    add_text_box(sl, 0.80, 1.56, 5.45, 0.46, [("The Slow Way (Nudge Each Weight)", 20.5, True, RED_ACCENT, 0)])
    add_bullet_list(sl, 0.78, 2.12, 5.50, 2.75, [
        "Wiggle weight #1 slightly → rerun whole network → check Loss.",
        "With 100,000 weights, that needs 100,000 extra passes for ONE tiny update!",
    ], size_pt=18.2, space_after=12)

    add_card(sl, 6.83, 1.42, 5.95, 3.65, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.5)
    add_text_box(sl, 7.08, 1.56, 5.45, 0.46, [("The Smart Way (Backpropagation ✓)", 20.5, True, GREEN_NODE, 0)])
    add_bullet_list(sl, 7.05, 2.12, 5.50, 2.75, [
        "Run just 1 Forward Pass (x → z → a → ŷ → L) & 1 Backward Pass (∂L/∂ŷ → ∂L/∂z → ∂L/∂w)!",
        "Finds ALL 100,000 slopes together in one sweep!",
    ], size_pt=18.2, space_after=12)

    add_simple_banner(sl, "In Simple Words: Blame Assignment!",
        "Think of a restaurant kitchen: if a dish tastes too salty (Loss), the head chef works BACKWARD from the plate to see how much each step was to blame!",
        top=5.32, h=1.42, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Make clear WHY backprop won AI: O(1) passes instead of O(N_weights) passes!")

    # Slide 27
    sl = next_slide("The Chain Rule: Multiply the Links", "LECTURE 4 • BACKPROPAGATION")
    add_card(sl, 0.55, 1.42, 6.45, 3.65, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.78, 1.54, 6.00, 3.40, [
        ("Chain Rule Formula:", 20.0, True, NAVY, 6),
        ("∂L / ∂w  =  (∂L / ∂a)  ·  (∂a / ∂z)  ·  (∂z / ∂w)", 20.0, True, TEAL, 14),
        ("Worked Example:  y = (3x + 1)², find dy/dx at x = 1", 18.5, True, NAVY, 8),
        ("Let u = 3x + 1 → y = u².   dy/du = 2u,   du/dx = 3\ndy/dx = 2u × 3 = 6(3x + 1).   At x = 1: dy/dx = 24 ✓", 17.5, False, CHARCOAL, 0),
    ])

    add_card(sl, 7.22, 1.42, 5.56, 3.65, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 7.45, 1.56, 5.10, 3.35, [
        ("Real-Life Analogy: Turning Gears! ⚙", 20.5, True, AMBER_NODE, 12),
        ("• Gear A spins 2 times per turn of Gear B.", 18.5, False, CHARCOAL, 10),
        ("• Gear B spins 3 times per turn of Gear C.", 18.5, False, CHARCOAL, 12),
        ("So Gear A spins 2 × 3 = 6 times per turn of Gear C! Rates along a chain multiply cleanly.", 18.5, True, NAVY, 0),
    ])

    add_simple_banner(sl, "In Simple Words:",
        "Break any big scary formula into tiny easy links, find the slope of each small link, and multiply them together!",
        top=5.32, h=1.42, fill=LIGHT_TEAL_BG, border=TEAL)
    add_notes(sl, "The turning-gears analogy makes multiplying derivatives immediately obvious.")

    # Slide 28
    sl = next_slide("One Neuron as a Chain of Simple Steps", "LECTURE 4 • BACKPROPAGATION")
    add_framed_picture(sl, svgs["chain1n"], 0.55, 1.40, 12.23, 3.92, fill=WHITE, border=NAVY)
    add_simple_banner(sl, "Exam Tip — Draw This Two-Color Chain:",
        "Write Forward values (left → right) in the top row, then multiply Backward slopes (right → left) in the bottom row. Notice ∂L/∂w simply multiplies δ = −0.053 by input x = 1.5!",
        top=5.50, h=1.28, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Every student can follow blue forward values and orange backward slopes cleanly.")

    # Slide 29
    sl = next_slide("Worked Example: One Full Training Step (1 Neuron)", "LECTURE 4 • WORKED EXAMPLE")
    add_text_box(sl, 0.55, 1.26, 12.23, 0.36, [("Given:  x = 1.5,  w = 0.8,  b = −0.2,  Target t = 1,  Sigmoid σ,  L = ½(a − t)²,  η = 0.5", 17.8, True, TEAL, 0)])
    cols3 = [
        ("1. FORWARD", ["z = 0.8(1.5) − 0.2 = 1.0", "a = σ(1.0) = 0.731", "L = ½(0.731 − 1)² = 0.036"], LIGHT_BLUE_BG, NAVY),
        ("2. BACKWARD", ["∂L/∂a = 0.731 − 1 = −0.269", "∂a/∂z = 0.731(0.269) = 0.197", "δ = ∂L/∂z = −0.053", "∂L/∂w = −0.053×1.5 = −0.079", "∂L/∂b = −0.053"], LIGHT_AMBER_BG, AMBER_NODE),
        ("3. UPDATE WEIGHTS", ["w_new = 0.8 − 0.5(−0.079)", "w_new = 0.840 ✓", "b_new = −0.2 − 0.5(−0.053)", "b_new = −0.174 ✓"], LIGHT_GREEN_BG, GREEN_NODE),
    ]
    for ci, (ct, cbul, cf, cc) in enumerate(cols3):
        cx = 0.55 + ci * 4.18
        add_card(sl, cx, 1.74, 3.88, 3.85, fill=cf, border=cc, border_pt=1.5)
        add_text_box(sl, cx + 0.16, 1.88, 3.56, 0.44, [(ct, 19.5, True, cc, 0)])
        add_bullet_list(sl, cx + 0.12, 2.38, 3.64, 3.08, cbul, size_pt=16.5, space_after=8)

    add_simple_banner(sl, "Verify! Did It Actually Improve?",
        "Run Forward Pass again with w = 0.840, b = −0.174: prediction improves 0.731 → 0.748 (closer to t=1!), and Loss drops 0.036 → 0.032 ✓!",
        top=5.75, h=1.05, fill=LIGHT_TEAL_BG, border=TEAL)
    add_notes(sl, "Students see with their own eyes that one backward pass strictly reduces the loss.")

    # Slide 30
    sl = next_slide("Backprop on 2-2-1 Network: Step 1 (Output Layer)", "LECTURE 4 • WORKED EXAMPLE")
    add_card(sl, 0.55, 1.40, 12.23, 1.25, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.80, 1.50, 11.75, 1.05, [
        ("Continuing Module 1's 2-2-1 Network:  h₁ = 0.646,  h₂ = 0.500  →  ŷ = 0.599  (Target t = 1)", 19.5, True, NAVY, 4),
        ("Initial Loss: L = ½(0.599 − 1)² = 0.080    |    Error signal δ_out = (ŷ − t) · ŷ(1 − ŷ) = (−0.401)(0.240) = −0.096", 17.5, True, TEAL, 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_styled_table(sl, [
        ["Output Slope", "Simple Rule  (δ_out × Incoming Value)", "Calculated Value"],
        ["δ_out = ∂L/∂z_out", "(ŷ − t) · ŷ(1 − ŷ)", "−0.096"],
        ["∂L / ∂w (h₁ → ŷ)", "δ_out × h₁ = −0.096 × 0.646", "−0.062"],
        ["∂L / ∂w (h₂ → ŷ)", "δ_out × h₂ = −0.096 × 0.500", "−0.048"],
        ["∂L / ∂b_out", "δ_out × 1", "−0.096"],
    ], 0.55, 2.85, 12.23, 2.65, [3.20, 5.83, 3.20], 16.0, TEAL, {2})

    add_simple_banner(sl, "Golden Memory Rule:",
        "Slope of ANY weight = (δ error of destination neuron) × (value coming through that wire)!",
        top=5.68, h=1.08, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Keep this one rule crystal clear: weight slope = delta_next * activation_prev.")

    # Slide 31
    sl = next_slide("Backprop on 2-2-1 Network: Step 2 (Hidden Layer & Update)", "LECTURE 4 • WORKED EXAMPLE")
    add_card(sl, 0.55, 1.38, 5.45, 5.42, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 0.78, 1.52, 5.00, 0.44, [("Send δ Backward to Hidden Neurons:", 19.5, True, TEAL, 0)])
    add_bullet_list(sl, 0.75, 2.04, 5.05, 4.55, [
        ("Formula: ", "δ_h = δ_out × (weight to ŷ) × h(1 − h)"),
        ("Hidden h₁: ", "δ_h₁ = −0.096 × 0.7 × 0.229 = −0.015"),
        ("Hidden h₂: ", "δ_h₂ = −0.096 × (−0.5) × 0.250 = 0.012"),
        ("Weight x₂ → h₁: ", "δ_h₁ × x₂ = −0.015 × 0.5 = −0.008"),
        ("Check After η=0.5 Update: ", "ŷ rises 0.599 → 0.619 and Loss drops 0.080 → 0.072 ✓!"),
    ], size_pt=17.0, space_after=11)

    add_styled_table(sl, [
        ["All 9 Params", "Old", "Slope", "New (η=0.5)"],
        ["w (x₁→h₁)", "0.4", "−0.015", "0.408"],
        ["w (x₂→h₁)", "0.2", "−0.008", "0.204"],
        ["w (x₁→h₂)", "−0.3", "0.012", "−0.306"],
        ["w (x₂→h₂)", "0.6", "0.006", "0.597"],
        ["b of h₁ / h₂", "0.1 / 0", "−0.015 / 0.012", "0.108 / −0.006"],
        ["w (h₁→ŷ / h₂→ŷ)", "0.7 / −0.5", "−0.062 / −0.048", "0.731 / −0.476"],
        ["b_out", "0.2", "−0.096", "0.248"],
    ], 6.20, 1.38, 6.58, 5.42, [1.85, 1.35, 1.68, 1.70], 14.2, NAVY, {1,2,3})
    add_notes(sl, "Answering the exact Open Question from Slide 3: every single one of Module 1's 9 parameters is updated cleanly.")

    # Slide 32
    sl = next_slide("Complete Backpropagation Algorithm (10-Mark Exam)", "LECTURE 4 • BACKPROPAGATION")
    add_card(sl, 0.55, 1.40, 6.65, 5.40, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.78, 1.52, 6.20, 0.44, [("8 Clean Steps to Write in Exams:", 20.0, True, NAVY, 0)])
    add_bullet_list(sl, 0.75, 2.02, 6.25, 4.60, [
        "1. Initialize all weights W and biases b randomly.",
        "2. Forward pass: compute & save z and a at every layer.",
        "3. Compute final Loss L between ŷ and target t.",
        "4. Output δ[L]: multiply loss derivative by f'(z[L]).",
        "5. Hidden layers (last → first): pass δ backward via Wᵀ.",
        "6. Gradients: ∂L/∂W = δ · (prev output)ᵀ,  ∂L/∂b = δ.",
        "7. Update: W ← W − η·∂L/∂W  and  b ← b − η·∂L/∂b.",
        "8. Repeat for every mini-batch and every epoch!",
    ], size_pt=16.8, space_after=8)

    add_card(sl, 7.42, 1.40, 5.36, 5.40, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.65, 1.54, 4.90, 0.44, [("4 Core Vector Equations:", 20.0, True, TEAL, 0)])
    add_text_box(sl, 7.65, 2.15, 4.90, 4.40, [
        ("1.  δ[L] = ∂L/∂a[L] ⊙ f′(z[L])", 18.0, True, NAVY, 16),
        ("2.  δ[l] = (W[l+1])ᵀ δ[l+1] ⊙ f′(z[l])", 18.0, True, TEAL, 16),
        ("3.  ∂L/∂W[l] = δ[l] (a[l−1])ᵀ", 18.0, True, GREEN_NODE, 16),
        ("4.  ∂L/∂b[l] = δ[l]", 18.0, True, AMBER_NODE, 18),
        ("Symbols: ⊙ element-wise product, ᵀ transpose.", 15.5, False, MUTED, 0),
    ])
    add_notes(sl, "Standard 10-mark blueprint: 8 steps + 4 matrix equations + 1-neuron example from Slide 29.")

    # Slide 33
    sl = next_slide("Easy Python Code: Verify Backprop From Scratch", "LECTURE 4 • PYTHON CODE")
    add_python_code_panel(
        sl,
        code_lines=[
            "# Verify 1-Neuron Backpropagation Step (Slide 29)",
            "import math",
            "def sig(z): return 1 / (1 + math.exp(-z))",
            "",
            "x, w, b, t, lr = 1.5, 0.8, -0.2, 1.0, 0.5",
            "# 1. Forward Pass",
            "z = w * x + b",
            "a = sig(z)",
            "L_before = 0.5 * (a - t) ** 2",
            "# 2. Backward Pass (Chain Rule)",
            "dL_da = a - t",
            "da_dz = a * (1 - a)",
            "delta = dL_da * da_dz",
            "dL_dw, dL_db = delta * x, delta",
            "# 3. Gradient Descent Update",
            "w -= lr * dL_dw",
            "b -= lr * dL_db",
            "L_after = 0.5 * (sig(w * x + b) - t) ** 2",
            "print(f'w={w:.3f}, b={b:.3f} | L: {L_before:.3f} -> {L_after:.3f}')",
        ],
        explain_pts=[
            "Zero external packages — plain Python 3!",
            "Computes forward score, chain-rule gradients & update.",
            "Confirms Loss strictly drops from 0.036 down to 0.032!",
        ],
        output_txt="w=0.840, b=-0.174 | L: 0.036 -> 0.032",
    )
    add_notes(sl, "Verified in Python 3.12: matches every single hand-computed digit on Slide 29.")

    # Slide 34
    sl = next_slide("Lecture 4 Check Yourself: Backpropagation", "LECTURE 4 • CHECK YOURSELF")
    add_qa_grid(sl, [
        ("Q1: Use chain rule for y = (2x + 3)² at x = 1.", "A: u = 2x+3 = 5. dy/dx = 2u × 2 = 4u = 20.", NAVY, LIGHT_BLUE_BG),
        ("Q2: Sigmoid z=0.5 → a=0.622, t=1, L=½(a−t)². Find δ.", "A: ∂L/∂a=−0.378, a(1−a)=0.235 → δ = −0.089.", TEAL, LIGHT_TEAL_BG),
        ("Q3: Why is it called 'back'-propagation?", "A: Error signal δ starts at output and travels backward through Wᵀ.", GREEN_NODE, LIGHT_GREEN_BG),
        ("Q4: δ=−0.2, incoming h=0.5, w=0.3, η=0.1. New w?", "A: Slope = −0.2×0.5 = −0.1. New w = 0.3 − 0.1(−0.1) = 0.31.", AMBER_NODE, LIGHT_AMBER_BG),
    ])
    add_notes(sl, "Review Lecture 4 Check Yourself before moving to Overfitting & Regularization.")

    # =========================================================================
    # LECTURE 5: OVERFITTING & UNDERFITTING (Slides 35-40)
    # =========================================================================
    # Slide 35
    sl = next_slide("Training, Validation & Test Data Split", "LECTURE 5 • GENERALIZATION", mark="L5")
    splits = [
        ("Training Set  (70%)", "Practice Questions + Answer Key", "The network adjusts weights and learns directly from these examples.", NAVY, LIGHT_BLUE_BG),
        ("Validation Set  (15%)", "Weekly Mock Test", "Checked after every epoch to pick hyperparameters (η, layers, when to stop).", TEAL, LIGHT_TEAL_BG),
        ("Test Set  (15%)", "Final Board Exam (No Peeking!)", "Used ONCE at the very end to measure honest performance on unseen data.", GREEN_NODE, LIGHT_GREEN_BG),
    ]
    for si, (st, ssub, sb, sc, sf) in enumerate(splits):
        sx = 0.55 + si * 4.18
        add_card(sl, sx, 1.45, 3.88, 3.65, fill=sf, border=sc, border_pt=1.5)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(sx), Inches(1.45), Inches(3.88), Inches(0.13)); bar.fill.solid(); bar.fill.fore_color.rgb = sc; no_border(bar)
        add_text_box(sl, sx + 0.18, 1.75, 3.52, 3.15, [(st, 20.5, True, sc, 10), (ssub, 18.0, True, NAVY, 12), (sb, 17.2, False, CHARCOAL, 0)])

    add_simple_banner(sl, "Generalization = Real Goal (No Peeking Rule!):",
        "NEVER train or tune settings on the Test Set! Generalization means scoring well on brand-new real-world inputs never seen before.",
        top=5.32, h=1.42, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Students never forget Practice Questions (Train) vs Mock Test (Val) vs Final Exam (Test).")

    # Slide 36
    sl = next_slide("Underfitting, Good Fit & Overfitting", "LECTURE 5 • GENERALIZATION")
    add_framed_picture(sl, svgs["overfit"], 0.55, 1.40, 12.23, 3.78, fill=WHITE, border=NAVY)
    add_simple_banner(sl, "In Simple Words: Pattern vs Noise",
        "Training dots contain the true real-world wave PLUS random noise. A Good Fit captures the smooth wave; Overfitting memorizes every noisy wiggle and fails on new data!",
        top=5.38, h=1.38, fill=LIGHT_TEAL_BG, border=TEAL)
    add_notes(sl, "5-mark favorite: draw these 3 curve plots clearly whenever asked to differentiate underfitting & overfitting.")

    # Slide 37
    sl = next_slide("How to Tell Overfitting vs Underfitting Apart", "LECTURE 5 • GENERALIZATION")
    add_styled_table(sl, [
        ["Clue", "Underfitting", "Good Fit ✓", "Overfitting"],
        ["Training Error", "High", "Low", "Very Low (≈ 0)"],
        ["Validation Error", "High", "Low", "High"],
        ["Train–Val Gap", "Small (both bad)", "Small (both good)", "LARGE Gap!"],
        ["Usual Cause", "Model too small / short training", "Balanced size & training", "Model too big / too little data"],
        ["Student Analogy", "Didn't study enough", "Understood core concepts ✓", "Memorized exact Q&A key!"],
    ], 0.55, 1.42, 12.23, 3.85, [2.30, 3.20, 3.35, 3.38], 15.8, NAVY)
    add_simple_banner(sl, "Quick Example:",
        "Train Accuracy = 99% & Val Accuracy = 72% → Huge gap = OVERFITTING!   |   Train = 60% & Val = 58% → Both poor = UNDERFITTING!",
        top=5.48, h=1.28, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Teaching students to diagnose 99% vs 72% saves them hours during coding projects.")

    # Slide 38
    sl = next_slide("Learning Curves & Bias–Variance Trade-Off", "LECTURE 5 • GENERALIZATION")
    add_framed_picture(sl, svgs["lcurves"], 0.55, 1.40, 6.00, 3.65, fill=WHITE, border=NAVY, caption="Stop at Lowest Validation Loss (Epoch 21)")
    add_framed_picture(sl, svgs["bv"], 6.78, 1.40, 6.00, 3.65, fill=WHITE, border=TEAL, caption="Total Error = Bias² + Variance + Noise")
    add_simple_banner(sl, "Real-Life Analogy: Archery Target 🎯",
        "High Bias (Underfit) = arrows tightly grouped far off-center.  High Variance (Overfit) = arrows scattered wildly around center.  Best Model = grouped tightly right on the Bullseye!",
        top=5.25, h=1.50, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Combine learning curves + bias-variance curve + archery target cleanly.")

    # Slide 39
    sl = next_slide("Lecture 5 Check Yourself: Generalization", "LECTURE 5 • CHECK YOURSELF")
    add_qa_grid(sl, [
        ("Q1: Train Acc = 99%, Val Acc = 70%. Name the issue.", "A: Overfitting! Great on seen examples, poor on unseen data.", RED_ACCENT, LIGHT_RED_BG),
        ("Q2: Both Train & Val losses stay high. Fix?", "A: Underfitting! Add more layers/neurons, train longer or raise LR.", NAVY, LIGHT_BLUE_BG),
        ("Q3: Why use the Test Set ONLY once at the very end?", "A: Tuning on it leaks test answers, ruining an honest final score.", TEAL, LIGHT_TEAL_BG),
        ("Q4: Split 10,000 images 70 / 15 / 15.", "A: Train = 7,000  |  Validation = 1,500  |  Test = 1,500.", GREEN_NODE, LIGHT_GREEN_BG),
    ])
    add_notes(sl, "Quick self-check on overfitting vs underfitting before Regularization.")

    # =========================================================================
    # LECTURE 6: REGULARIZATION & LAB (Slides 40-49)
    # =========================================================================
    # Slide 40
    sl = next_slide("What Is Regularization? (Learning, Not Memorizing)", "LECTURE 6 • REGULARIZATION", mark="L6")
    add_card(sl, 1.05, 1.42, 11.23, 1.15, fill=NAVY, border=TEAL, border_pt=1.8)
    add_text_box(sl, 1.25, 1.50, 10.83, 0.98, [
        ("Penalty Formula:   L_total  =  L_data  +  λ × Penalty", 24.0, True, WHITE, 2),
        ("λ (lambda) sets how strongly we punish big weights (λ = 0 means zero regularization).", 16.5, False, RGBColor(186, 230, 253), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    regs = [
        ("L2 (Weight Decay)", "Punishes Σ w². Keeps ALL weights small and smooth.", LIGHT_BLUE_BG, NAVY),
        ("L1 (Lasso)", "Punishes Σ |w|. Shrinks useless weights cleanly to ZERO!", LIGHT_TEAL_BG, TEAL),
        ("Dropout", "Randomly switches OFF neurons during training so they team up.", LIGHT_AMBER_BG, AMBER_NODE),
        ("Early Stopping", "Stops training right when Validation Loss turns upward.", LIGHT_GREEN_BG, GREEN_NODE),
    ]
    for ri, (rt, rb, rf, rc) in enumerate(regs):
        rx = 0.55 + ri * 3.12
        add_card(sl, rx, 2.80, 2.88, 2.45, fill=rf, border=rc, border_pt=1.5)
        add_text_box(sl, rx + 0.14, 2.98, 2.60, 2.15, [(rt, 19.5, True, rc, 10), (rb, 16.5, False, CHARCOAL, 0)])

    add_simple_banner(sl, "In Simple Words: Why Punish Big Weights?",
        "Huge weights allow sharp zigzag bends to memorize noise! Keeping weights small forces the network to stay smooth like our 'Good Fit' curve.",
        top=5.45, h=1.32, fill=LIGHT_GREY_BG, border=NAVY)
    add_notes(sl, "Introduce the 4 regularization tools clearly on one overview slide.")

    # Slide 41
    sl = next_slide("Worked Example: L2 & L1 Regularization", "LECTURE 6 • WORKED EXAMPLE")
    add_card(sl, 0.55, 1.40, 5.95, 2.35, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.78, 1.52, 5.50, 2.10, [
        ("L2 (Weight Decay):  Penalty = λ Σ w²", 19.5, True, NAVY, 8),
        ("For w = [2, −1, 0.5], λ = 0.01:\nPenalty = 0.01 × (4 + 1 + 0.25) = 0.0525\nUpdate: w ← w − η(∂L/∂w + 2λw)", 17.0, False, CHARCOAL, 0),
    ])

    add_card(sl, 6.83, 1.40, 5.95, 2.35, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.06, 1.52, 5.50, 2.10, [
        ("L1 (Lasso):  Penalty = λ Σ |w|", 19.5, True, TEAL, 8),
        ("For w = [2, −1, 0.5], λ = 0.01:\nPenalty = 0.01 × (2 + 1 + 0.5) = 0.035\nUpdate: w ← w − η(∂L/∂w + λ·sign(w))", 17.0, False, CHARCOAL, 0),
    ])

    add_styled_table(sl, [
        ["Starting Weight", "1 Step of L2 (w × 0.98)", "1 Step of L1 (w − 0.01)"],
        ["Big Weight: w = 2.0", "1.960  (shrinks by 0.04)", "1.990  (shrinks by 0.01)"],
        ["Small Weight: w = 0.05", "0.049  (shrinks slightly)", "0.040  (hits 0 in 5 steps!)"],
    ], 0.55, 3.92, 12.23, 1.70, [3.20, 4.50, 4.53], 15.5, NAVY, {1,2})

    add_simple_banner(sl, "In Simple Words:",
        "L2 shrinks weights proportionally (default in deep learning); L1 subtracts a flat amount so weak useless inputs drop straight to 0 (automatic feature selection)!",
        top=5.78, h=1.02, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Notice why 0.05 hits zero in 5 steps under L1 while shrinking smoothly under L2.")

    # Slide 42
    sl = next_slide("L1 vs L2 Comparison & Choosing λ", "LECTURE 6 • REGULARIZATION")
    add_styled_table(sl, [
        ["Feature", "L2 (Ridge / Weight Decay)", "L1 (Lasso)"],
        ["Penalty Formula", "λ Σ w²", "λ Σ |w|"],
        ["Effect on Weights", "All weights small, rarely exactly 0", "Many weights become exactly 0 (Sparse!)"],
        ["Large Weights", "Punished very heavily (squared)", "Punished steadily in proportion"],
        ["Best Used For", "Default choice in Deep Learning", "Removing useless features cleanly"],
        ["Keras Code", "kernel_regularizer=l2(0.01)", "kernel_regularizer=l1(0.01)"],
    ], 0.55, 1.45, 12.23, 3.65, [2.60, 4.82, 4.81], 15.5, TEAL)
    add_simple_banner(sl, "How to Choose λ (Regularization Strength):",
        "Too small → no effect. Too large → squeezes weights flat → UNDERFITTING! Test λ = 0.01, 0.001, 0.0001 on the Validation Set and pick lowest validation loss.",
        top=5.32, h=1.42, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Highlight overfitting vs underfitting balance when tuning lambda.")

    # Slide 43
    sl = next_slide("Dropout: Switch Off Random Neurons While Training", "LECTURE 6 • REGULARIZATION")
    add_framed_picture(sl, svgs["dropout"], 0.55, 1.40, 6.20, 3.78, fill=WHITE, border=NAVY)
    add_card(sl, 6.95, 1.40, 5.83, 3.78, fill=LIGHT_BLUE_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.18, 1.54, 5.38, 0.44, [("Inverted Dropout Worked Math (p = 0.5):", 19.5, True, NAVY, 0)])
    add_bullet_list(sl, 7.15, 2.06, 5.45, 2.95, [
        "Each training batch drops random neurons (p = 0.2–0.5).",
        "Example: a = [0.8, 0.2, 0.6, 0.4],  mask = [1, 0, 1, 0].",
        "Scale by 1/(1−p): [0.8, 0, 0.6, 0] ÷ 0.5 = [1.6, 0, 1.2, 0].",
        "At Test Time: ALL neurons active — zero scaling needed!",
    ], size_pt=17.5, space_after=10)
    add_simple_banner(sl, "Real-Life Story: Cricket Team Without Relying on 1 Star Player! 🏏",
        "If any star player might randomly sit out practice matches, EVERY teammate learns to bat, bowl & field well! Dropout forces neurons to share knowledge instead of memorizing together.",
        top=5.38, h=1.38, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Cricket team analogy from SEML4212 Slide 49 + inverted scaling check.")

    # Slide 44
    sl = next_slide("Early Stopping & Data Augmentation", "LECTURE 6 • REGULARIZATION")
    add_card(sl, 0.55, 1.40, 6.25, 3.78, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.78, 1.52, 5.80, 0.44, [("1. Early Stopping (Patience = 5 Example):", 19.5, True, NAVY, 0)])
    add_styled_table(sl, [
        ["Epoch", "Val Loss", "Decision"],
        ["20", "0.691", "Improving…"],
        ["21", "0.690 ✓", "BEST! Save weights"],
        ["22 – 25", "0.692 → 0.709", "No improvement (1..4)"],
        ["26", "0.719", "5th miss → STOP, restore Ep 21!"],
    ], 0.78, 2.04, 5.80, 2.90, [1.20, 1.65, 2.95], 14.5, TEAL, {0,1})

    add_card(sl, 7.05, 1.40, 5.73, 3.78, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.28, 1.52, 5.28, 0.44, [("2. Data Augmentation (Free Extra Data!):", 19.5, True, TEAL, 0)])
    add_bullet_list(sl, 7.25, 2.08, 5.35, 2.90, [
        "Flip a photo left-to-right.",
        "Rotate slightly, zoom in, or shift.",
        "Adjust brightness slightly.",
        ("Real Life: ", "A diseased plant leaf tilted 10° still shows the SAME disease!"),
    ], size_pt=17.8, space_after=11)

    add_simple_banner(sl, "1-Line Keras Early Stopping:",
        "EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)",
        top=5.40, h=1.32, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Explain how Data Augmentation creates diverse realistic variations without paying to label new data.")

    # Slide 45
    sl = next_slide("Troubleshooting Guide: Which Fix for Which Problem?", "LECTURE 6 • SUMMARY")
    add_card(sl, 0.55, 1.45, 5.95, 3.85, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.6)
    add_text_box(sl, 0.80, 1.62, 5.45, 0.46, [("If UNDERFITTING (High Bias)", 21.0, True, NAVY, 0)])
    add_bullet_list(sl, 0.78, 2.18, 5.50, 2.95, [
        "Symptom: Both Train & Val Loss stay high.",
        "Fix 1: Use a BIGGER network (more layers/neurons).",
        "Fix 2: Train for MORE epochs.",
        "Fix 3: Reduce regularization (smaller λ / lower dropout).",
    ], size_pt=18.0, space_after=11)

    add_card(sl, 6.83, 1.45, 5.95, 3.85, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.6)
    add_text_box(sl, 7.08, 1.62, 5.45, 0.46, [("If OVERFITTING (High Variance)", 21.0, True, GREEN_NODE, 0)])
    add_bullet_list(sl, 7.05, 2.18, 5.50, 2.95, [
        "Symptom: Train Loss low, Val Loss high/rising.",
        "Fix 1: Get MORE data or use Data Augmentation.",
        "Fix 2: Add L2 / L1 penalty or Dropout.",
        "Fix 3: Use Early Stopping or smaller model.",
    ], size_pt=18.0, space_after=11)

    add_simple_banner(sl, "5-Mark Exam Blueprint:",
        "'What is overfitting? Explain 3 fixes' → Sketch the learning curves, then give L2 formula, Dropout (p=0.5) & Early Stopping!",
        top=5.52, h=1.22, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Clean diagnostic troubleshooting sheet for labs and exams.")

    # Slide 46
    sl = next_slide("In the Lab (Practical 3): Full MNIST Deep Network", "LECTURE 6 • LAB PRACTICAL 3")
    add_python_code_panel(
        sl,
        code_lines=[
            "import tensorflow as tf",
            "from tensorflow.keras import layers, regularizers, callbacks",
            "(x, y), (x_test, y_test) = tf.keras.datasets.mnist.load_data()",
            "x, x_test = x.reshape(-1, 784) / 255, x_test.reshape(-1, 784) / 255",
            "l2 = regularizers.l2(1e-4)",
            "model = tf.keras.Sequential([layers.Input(shape=(784,)),",
            "    layers.Dense(128, activation='relu', kernel_regularizer=l2),",
            "    layers.Dropout(0.3),",
            "    layers.Dense(64, activation='relu', kernel_regularizer=l2),",
            "    layers.Dense(10, activation='softmax')])",
            "model.compile(optimizer=tf.keras.optimizers.SGD(learning_rate=0.1),",
            "    loss='sparse_categorical_crossentropy', metrics=['accuracy'])",
            "stop = callbacks.EarlyStopping(monitor='val_loss', patience=5,",
            "    restore_best_weights=True)",
            "hist = model.fit(x, y, batch_size=64, epochs=50,",
            "    validation_split=0.15, callbacks=[stop])",
            "print(model.evaluate(x_test, y_test))",
        ],
        explain_pts=[
            "784-128-64-10 net combining EVERYTHING from Module 2!",
            "Uses ReLU, Softmax, Cross-Entropy, Mini-Batch SGD, L2, Dropout(0.3) & EarlyStopping.",
        ],
        output_txt="Try in Colab/Lab:\n1. Plot loss vs val_loss\n2. Toggle Dropout/L2\n3. Test LR = 1.0 vs 0.001",
        code_pt=12.8,
        hdr_title="Python / Keras  •  Practical 3 (MNIST 784-128-64-10)",
    )
    add_notes(sl, "Walk through each line of Practical 3 and map it directly to Lectures 1–6.")

    # Slide 47
    sl = next_slide("Lecture 6 Check Yourself: Regularization", "LECTURE 6 • CHECK YOURSELF")
    add_qa_grid(sl, [
        ("Q1: w=[3, −2, 1], λ=0.1. Find L2 and L1 penalties.", "A: L2 = 0.1(9+4+1) = 1.4.  L1 = 0.1(3+2+1) = 0.6.", NAVY, LIGHT_BLUE_BG),
        ("Q2: Which penalty pushes useless weights strictly to 0?", "A: L1 regularization (sparse feature selection!).", TEAL, LIGHT_TEAL_BG),
        ("Q3: Inverted dropout p=0.5, a=[0.4,0.9,0.3,0.6], m=[0,1,1,0].", "A: Train passes [0, 1.8, 0.6, 0]. Test uses ALL: [0.4, 0.9, 0.3, 0.6].", GREEN_NODE, LIGHT_GREEN_BG),
        ("Q4: Patience=3. Val: 0.52, 0.47, 0.45, 0.46, 0.48, 0.49.", "A: Best Ep 3 (0.45). Misses at Ep 4,5,6 → Stops after Ep 6, keeps Ep 3!", AMBER_NODE, LIGHT_AMBER_BG),
    ])
    add_notes(sl, "Verify every student nails Q1–Q4 cleanly before final wrap-up.")

    # =========================================================================
    # REVISION, NUMERICALS & CLOSING (Slides 48-53)
    # =========================================================================
    # Slide 48
    sl = next_slide("Module 2 Summary: Six Big Takeaways", "REVISION & EXAM PREP", mark="Revision")
    sum6 = [
        ("1. Linear Algebra", "Vectors & matrices compute entire layers at once: z = Wx + b.", NAVY, LIGHT_BLUE_BG),
        ("2. Loss Functions", "MSE/MAE for numbers; Cross-Entropy (−ln p) for classification.", TEAL, LIGHT_TEAL_BG),
        ("3. Gradient Descent", "Update downhill step-by-step: w ← w − η·∂L/∂w.", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("4. Backpropagation", "Chain rule passes error signal δ backward to find ALL slopes cleanly.", GREEN_NODE, LIGHT_GREEN_BG),
        ("5. Fit Diagnostics", "High gap = Overfitting; both losses high = Underfitting.", AMBER_NODE, LIGHT_AMBER_BG),
        ("6. Regularization", "L1, L2, Dropout & Early Stopping make models generalize!", RED_ACCENT, LIGHT_RED_BG),
    ]
    for si, (st, sb, sc, sf) in enumerate(sum6):
        col = si % 3; row = si // 3
        sx = 0.55 + col * 4.18; sy = 1.45 + row * 2.68
        add_card(sl, sx, sy, 3.88, 2.42, fill=sf, border=sc, border_pt=1.5)
        add_text_box(sl, sx + 0.16, sy + 0.20, 3.56, 2.02, [(st, 20.0, True, sc, 10), (sb, 17.5, False, CHARCOAL, 0)])
    add_notes(sl, "Summarize the entire 6-lecture module cleanly in 6 clear cards.")

    # Slide 49
    sl = next_slide("12 Key Terms in Simple Words", "REVISION & EXAM PREP")
    add_styled_table(sl, [
        ["Term", "Simple Meaning"],
        ["1. Tensor", "Box of numbers: scalar, vector, matrix or 3D+."],
        ["2. Loss Function", "One number telling how wrong predictions are."],
        ["3. Cross-Entropy", "Classification loss: −ln(prob of correct answer)."],
        ["4. Gradient (∇L)", "List of slopes ∂L/∂w pointing uphill."],
        ["5. Gradient Descent", "Step downhill: w ← w − η · ∂L/∂w."],
        ["6. Learning Rate (η)", "Step size: too big explodes; too small crawls."],
    ], 0.55, 1.40, 5.95, 5.40, [2.15, 3.80], 15.0, NAVY)
    add_styled_table(sl, [
        ["Term", "Simple Meaning"],
        ["7. Mini-Batch", "Small group of examples used for 1 update."],
        ["8. Backpropagation", "Finding all slopes backward via chain rule."],
        ["9. Delta (δ)", "A neuron's error signal: ∂L/∂z."],
        ["10. Overfitting", "High train score, poor new score (memorized!)."],
        ["11. L2 Penalty", "Adds λ Σ w² so weights stay small & smooth."],
        ["12. Dropout", "Turns off random neurons during training."],
    ], 6.83, 1.40, 5.95, 5.40, [2.15, 3.80], 15.0, TEAL)
    add_notes(sl, "Clean flashcard reference sheet matching SEML4212 Slide 54 verbatim.")

    # Slide 50
    sl = next_slide("University Exam Practice Questions", "REVISION & EXAM PREP")
    add_card(sl, 0.55, 1.40, 5.95, 2.55, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 5.60, 0.38, [("Short Questions (2 Marks Each):", 18.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.92, 5.60, 1.95, [
        "Define a loss function.",
        "What is the learning rate (η)?",
        "Differentiate an epoch and an iteration.",
        "What is dropout?",
    ], size_pt=16.0, space_after=6)
    add_card(sl, 0.55, 4.12, 5.95, 2.68, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 0.72, 4.20, 5.60, 0.38, [("Long Questions (5 Marks Each):", 18.5, True, TEAL, 0)])
    add_bullet_list(sl, 0.72, 4.64, 5.60, 2.08, [
        "Explain gradient descent and its three variants.",
        "Explain backpropagation with the chain rule.",
        "What is overfitting? Explain L1, L2 and dropout.",
    ], size_pt=16.2, space_after=8)

    add_card(sl, 6.75, 1.40, 6.03, 5.40, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 6.95, 1.50, 5.65, 0.44, [("3 Exam Numericals (Answers Next Slide!):", 19.0, True, AMBER_NODE, 0)])
    add_bullet_list(sl, 6.95, 2.04, 5.65, 4.55, [
        ("Numerical 1: ", "W has rows (1, 2) and (0, −1); x = [3, 1]; b = [0.5, 1]. Find z = Wx + b and ReLU(z)."),
        ("Numerical 2: ", "L(w) = (w − 4)², start w = 1, η = 0.25. Perform two gradient descent steps."),
        ("Numerical 3: ", "Sigmoid neuron: x = 2, w = 0.5, b = −1, t = 0, L = ½(a − t)², η = 1. Find a, L, ∂L/∂w and new w."),
    ], size_pt=17.5, space_after=18)
    add_notes(sl, "Standard 2M, 5M & 3 exam numericals straight from SEML4212 Slide 55.")

    # Slide 51
    num_sl = next_slide("Worked Solutions to Exam Numericals", "REVISION & EXAM PREP")
    sl = num_sl
    sols = [
        ("Numerical 1: Layer z = Wx + b", [
            "Wx = [1(3)+2(1),  0(3)−1(1)] = [5, −1]",
            "Add b = [0.5, 1]:",
            "z = [5 + 0.5,  −1 + 1] = [5.5, 0]",
            "ReLU(z) = [5.5, 0] ✓",
        ], NAVY, LIGHT_BLUE_BG),
        ("Numerical 2: 2 Steps of GD", [
            "Step 1: slope = 2(1 − 4) = −6",
            "w₁ = 1 − 0.25(−6) = 2.5",
            "Step 2: slope = 2(2.5 − 4) = −3",
            "w₂ = 2.5 − 0.25(−3) = 3.25",
            "Loss: 9 → 2.25 → 0.5625 ✓",
        ], TEAL, LIGHT_TEAL_BG),
        ("Numerical 3: Sigmoid Backprop", [
            "z = 0.5(2) − 1 = 0  →  a = σ(0) = 0.5",
            "L = ½(0.5 − 0)² = 0.125",
            "∂L/∂a = 0.5;   ∂a/∂z = 0.5×0.5 = 0.25",
            "∂L/∂z = 0.125;  ∂L/∂w = 0.125×2 = 0.25",
            "new w = 0.5 − 1(0.25) = 0.25 ✓",
        ], GREEN_NODE, LIGHT_GREEN_BG),
    ]
    for si, (st, sbul, sc, sf) in enumerate(sols):
        sx = 0.55 + si * 4.18
        add_card(sl, sx, 1.40, 3.88, 5.40, fill=sf, border=sc, border_pt=1.5)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(sx), Inches(1.40), Inches(3.88), Inches(0.11)); bar.fill.solid(); bar.fill.fore_color.rgb = sc; no_border(bar)
        add_text_box(sl, sx + 0.14, 1.58, 3.60, 0.46, [(st, 18.0, True, sc, 0)])
        add_bullet_list(sl, sx + 0.12, 2.16, 3.64, 4.45, sbul, size_pt=16.5, space_after=11)
    add_notes(sl, "Verified in Python: [5.5, 0], w -> 3.25, and backprop w -> 0.25.")

    # Slide 52: Exam Guide Map (where to find theory answers)
    sl = next_slide("Quick Exam Reference Guide (Where to Revise)", "REVISION & EXAM PREP")
    add_styled_table(sl, [
        ["Exam Question Type", "Exact Slides to Revise"],
        ["2-Mark: Define Loss Function / η / Epoch vs Iteration / Dropout", "Slides 13, 22, 23, 43"],
        ["5-Mark: Gradient Descent & Variants (Batch, SGD, Mini-Batch)", "Slides 20, 21, 22, 23"],
        ["5/10-Mark: Backpropagation, Chain Rule & 4 Equations", "Slides 27, 28, 29, 32"],
        ["5-Mark: Overfitting vs Underfitting + L1, L2 & Dropout Fixes", "Slides 36, 37, 42, 43, 45"],
        ["Coding Lab: Practical 3 (MNIST 784-128-64-10)", "Slide 46"],
    ], 0.55, 1.45, 12.23, 3.95, [7.60, 4.63], 16.5, NAVY, {1})
    add_simple_banner(sl, "Study Tip for Full Marks:",
        "In 5-mark and 10-mark theory answers, ALWAYS include 1 clean labelled sketch (loss curve, chain graph or under/overfit diagram) + 1 short worked numerical line!",
        top=5.58, h=1.20, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Helps students jump straight to the exact exam-ready slides.")

    # SLIDE 53: SHORT INTERACTIVE THANK YOU
    sl = next_slide("Thank You", "MODULE 2 COMPLETE")
    add_card(sl, 1.15, 1.55, 11.03, 3.45, fill=NAVY, border=RGBColor(56, 189, 248), border_pt=1.8, radius=0.05)
    hbar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.15), Inches(4.90), Inches(11.03), Inches(0.10)); hbar.fill.solid(); hbar.fill.fore_color.rgb = TEAL; no_border(hbar)
    add_text_box(sl, 1.45, 1.78, 10.43, 2.95, [
        ("MODULE 2 COMPLETE  •  SEML4212", 14.0, True, RGBColor(94, 234, 212), 10),
        ("Thank You!", 54.0, True, WHITE, 10),
        ("Any Questions?", 22.0, False, RGBColor(186, 230, 253), 10),
        ("Presented by: Mr. Rajkumar Sharma", 16.0, True, RGBColor(204, 251, 241), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    for pi, (plbl, pfill, pcol, ptarget) in enumerate([
        ("↺   Table of Contents", LIGHT_BLUE_BG, NAVY, toc_slide),
        ("★   Exam Numericals", LIGHT_TEAL_BG, TEAL, num_sl),
        ("↑   Back to Slide 1", LIGHT_GREEN_BG, GREEN_NODE, s0),
    ]):
        px = 1.65 + pi * 3.45
        btn = add_card(sl, px, 5.45, 3.13, 0.72, fill=pfill, border=pcol, border_pt=1.6, radius=0.45)
        btn.click_action.target_slide = ptarget
        add_text_box(sl, px + 0.10, 5.49, 2.93, 0.64, [(plbl, 17.0, True, pcol, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)
    add_notes(sl, "Thank students cleanly and use the interactive jump buttons during class Q&A.")

    # Populate Slide 2 TOC
    assert slide_idx == TOTAL_SLIDES, f"Expected {TOTAL_SLIDES}, got {slide_idx}"
    l1_i, l1_s = section_starts["L1"]
    l2_i, l2_s = section_starts["L2"]
    l3_i, l3_s = section_starts["L3"]
    l4_i, l4_s = section_starts["L4"]
    l5_i, l5_s = section_starts["L5"]
    l6_i, l6_s = section_starts["L6"]
    rv_i, rv_s = section_starts["Revision"]
    toc_blocks = [
        ("Lecture 1: Linear Algebra", f"Slides {l1_i+1} – {l2_i}", "Recap, Tensors, Dot Product, Wx+b & Network Shapes", l1_s, NAVY),
        ("Lecture 2: Loss Functions", f"Slides {l2_i+1} – {l3_i}", "MSE, MAE, Binary & Categorical Cross-Entropy", l2_s, TEAL),
        ("Lecture 3: Gradient Descent", f"Slides {l3_i+1} – {l4_i}", "Slopes, Fog Analogy, Hand Trace, η, Mini-Batch & Local Traps", l3_s, NAVY),
        ("Lecture 4: Backpropagation", f"Slides {l4_i+1} – {l5_i}", "Chain Rule, 1-Neuron & 2-2-1 Worked Trace + Python Code", l4_s, TEAL),
        ("Lectures 5–6: Fit & Regularization", f"Slides {l5_i+1} – {rv_i}", "Train/Val/Test, L1/L2, Dropout, Early Stopping & MNIST Lab", l5_s, NAVY),
        ("Revision: Glossary & Numericals", f"Slides {rv_i+1} – {TOTAL_SLIDES}", "Takeaways, 12 Terms, Exam Questions & Worked Solutions", rv_s, ACCENT_BLUE),
    ]
    for ti, (pt, sr, pd_t, tsl, col) in enumerate(toc_blocks):
        lx = 0.55 + (ti % 2) * 6.25
        ty = 1.40 + (ti // 2) * 1.78
        c = add_card(toc_slide, lx, ty, 5.95, 1.56, fill=LIGHT_GREY_BG, border=col, border_pt=1.4)
        c.click_action.target_slide = tsl
        strip = toc_slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(lx), Inches(ty), Inches(0.14), Inches(1.56))
        strip.fill.solid(); strip.fill.fore_color.rgb = col; no_border(strip)
        add_text_box(toc_slide, lx + 0.24, ty + 0.12, 5.55, 1.32, [(f"{pt}   ({sr})", 18.0, True, col, 5), (pd_t, 15.8, False, CHARCOAL, 0)])
    add_notes(toc_slide, "Click any card in Slide Show mode to jump directly to Lectures 1–6 or Revision.")

    os.makedirs(os.path.dirname(out_pptx), exist_ok=True)
    prs.save(out_pptx)
    return len(prs.slides)


def build_notes_pdf(root: str, temp_dir: str, svgs: dict[str, str], chrome_bin: str, out_pdf: str):
    def uri(p): return "file:///" + p.replace("\\", "/").lstrip("/")

    doc_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>SEML4212 Module 02 – Mathematics of Neural Networks Notes</title>
  <style>
    @page {{ size: A4 portrait; margin: 13mm 13mm 16mm 13mm; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font-family: 'Segoe UI', Roboto, sans-serif; color: #0f172a; font-size: 9.0pt; line-height: 1.40; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
    .hero {{ background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 42%, #0284c7 78%, #0d9488 100%); color: #fff; border-radius: 14px; padding: 14px 20px; margin-bottom: 9px; }}
    .hero-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 5px; }}
    .uni-tag {{ background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.28); padding: 3px 10px; border-radius: 999px; font-size: 7.8pt; font-weight: 700; }}
    .mod-tag {{ background: #2dd4bf; color: #0f172a; padding: 3px 10px; border-radius: 999px; font-size: 7.8pt; font-weight: 800; }}
    .hero h1 {{ margin: 0 0 3px; font-size: 17pt; font-weight: 800; }}
    .hero p {{ margin: 0 0 8px; font-size: 8.6pt; color: #e0f2fe; }}
    .stats-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
    .stat-box {{ background: rgba(255,255,255,0.14); border: 1px solid rgba(255,255,255,0.24); border-radius: 8px; padding: 4px 6px; text-align: center; }}
    .stat-box b {{ display: block; font-size: 9.8pt; }}
    .stat-box span {{ font-size: 7pt; color: #bae6fd; }}
    .toc-box {{ background: rgba(240,249,255,0.86); border: 1.5px solid #bae6fd; border-radius: 10px; padding: 8px 10px; margin-bottom: 9px; }}
    .toc-title {{ font-size: 9pt; font-weight: 800; color: #0c4a6e; margin: 0 0 5px; }}
    .toc-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; }}
    .toc-btn {{ display: block; text-decoration: none; color: #fff; font-size: 7.6pt; font-weight: 700; padding: 5px; border-radius: 6px; text-align: center; }}
    .g-blue {{ background: linear-gradient(135deg, #1d4ed8, #0284c7); }}
    .g-teal {{ background: linear-gradient(135deg, #0d9488, #06b6d4); }}
    .g-indigo {{ background: linear-gradient(135deg, #4338ca, #6366f1); }}
    .g-emerald {{ background: linear-gradient(135deg, #059669, #10b981); }}
    .g-violet {{ background: linear-gradient(135deg, #6d28d9, #8b5cf6); }}
    .g-amber {{ background: linear-gradient(135deg, #d97706, #f59e0b); }}
    .sec-banner {{ background: linear-gradient(90deg, #0f172a, #1e40af, #0284c7); color: #fff; padding: 6px 12px; border-radius: 8px; font-size: 10pt; font-weight: 800; margin: 9px 0 7px; display: flex; justify-content: space-between; align-items: center; break-after: avoid; }}
    .sec-banner.teal {{ background: linear-gradient(90deg, #115e59, #0d9488, #06b6d4); }}
    .sec-banner.indigo {{ background: linear-gradient(90deg, #312e81, #4f46e5, #0ea5e9); }}
    .sec-banner.emerald {{ background: linear-gradient(90deg, #065f46, #059669, #14b8a6); }}
    .sec-banner.violet {{ background: linear-gradient(90deg, #4c1d95, #7c3aed, #2563eb); }}
    .back-link {{ color: #fff; text-decoration: none; font-size: 7.2pt; background: rgba(255,255,255,0.22); padding: 2px 7px; border-radius: 999px; }}
    .card {{ background: rgba(255,255,255,0.82); border: 1px solid #cbd5e1; border-left: 4px solid #0284c7; border-radius: 8px; padding: 7px 10px; margin-bottom: 7px; break-inside: avoid; }}
    .card.teal {{ border-left-color: #0d9488; }}
    .card.emerald {{ border-left-color: #059669; background: rgba(236,253,245,0.84); border-color: #a7f3d0; }}
    .card.sky {{ border-left-color: #0284c7; background: rgba(240,249,255,0.86); border-color: #bae6fd; }}
    .card.amber {{ border-left-color: #d97706; background: rgba(255,251,235,0.86); border-color: #fde68a; }}
    .card-title {{ font-size: 9.4pt; font-weight: 800; color: #0f172a; margin: 0 0 3px; display: flex; align-items: center; gap: 6px; }}
    .pill {{ font-size: 6.8pt; font-weight: 800; color: #fff; padding: 1.5px 6px; border-radius: 999px; text-transform: uppercase; }}
    .p-blue {{ background: #0284c7; }} .p-emerald {{ background: #059669; }} .p-amber {{ background: #d97706; }} .p-teal {{ background: #0d7377; }} .p-indigo {{ background: #4f46e5; }}
    .two-col {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }}
    ul {{ margin: 2px 0 0; padding-left: 15px; }}
    li {{ margin-bottom: 2px; }}
    .diag-box {{ background: rgba(255,255,255,0.90); border: 1.5px solid #cbd5e1; border-radius: 9px; padding: 6px; text-align: center; break-inside: avoid; }}
    .diag-box img {{ max-width: 100%; height: auto; max-height: 138px; object-fit: contain; }}
    .diag-cap {{ font-size: 7.7pt; font-weight: 700; color: #1e3a8a; margin-top: 2px; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 3px; font-size: 8.1pt; background: rgba(255,255,255,0.88); }}
    th {{ background: #0f172a; color: #fff; padding: 4px 6px; text-align: left; font-weight: 700; }}
    td {{ padding: 4px 6px; border-bottom: 1px solid #cbd5e1; vertical-align: top; }}
    tr:nth-child(even) td {{ background: rgba(241,245,249,0.72); }}
    .code-card {{ background: linear-gradient(160deg, #0f172a, #1e293b); color: #e2e8f0; border-radius: 9px; padding: 7px 10px; border: 1.5px solid #0284c7; break-inside: avoid; }}
    .code-hdr {{ font-size: 8.1pt; font-weight: 700; color: #7dd3fc; border-bottom: 1px solid rgba(255,255,255,0.14); padding-bottom: 3px; margin-bottom: 4px; }}
    pre {{ margin: 0; font-family: Consolas, monospace; font-size: 7.1pt; line-height: 1.32; white-space: pre-wrap; }}
    code {{ background: rgba(224,242,254,0.85); color: #0369a1; padding: 0.5px 4px; border-radius: 4px; font-weight: 700; font-family: Consolas, monospace; font-size: 8pt; }}
    .page-break {{ break-before: page; }}
  </style>
</head>
<body>
  <div id="top" class="hero">
    <div class="hero-top">
      <span class="uni-tag">School of Engineering, P P Savani University</span>
      <span class="mod-tag">SEML4212 • MODULE 02 NOTES</span>
    </div>
    <h1>Mathematics of Neural Networks (Simple Study Booklet)</h1>
    <p>Presented by: <b>Mr. Rajkumar Sharma</b> &nbsp;|&nbsp; Linear Algebra, Loss, Gradient Descent, Backprop, Overfitting &amp; Regularization</p>
    <div class="stats-grid">
      <div class="stat-box"><b>Lectures 1–6</b><span>06 Hours • 12%</span></div>
      <div class="stat-box"><b>z = Wx + b</b><span>Vectorized Layer</span></div>
      <div class="stat-box"><b>w ← w − η∇L</b><span>Gradient Descent</span></div>
      <div class="stat-box"><b>L1 / L2 / Drop</b><span>Generalization</span></div>
    </div>
  </div>

  <div class="toc-box">
    <div class="toc-title">Quick Study Jump</div>
    <div class="toc-grid">
      <a class="toc-btn g-blue" href="#sec-m2-l1">1. Linear Algebra</a>
      <a class="toc-btn g-teal" href="#sec-m2-l2">2. Loss Functions</a>
      <a class="toc-btn g-indigo" href="#sec-m2-l3">3. Gradient Descent</a>
      <a class="toc-btn g-emerald" href="#sec-m2-l4">4. Backpropagation</a>
      <a class="toc-btn g-violet" href="#sec-m2-l5">5. Fit &amp; Regularization</a>
      <a class="toc-btn g-amber" href="#sec-m2-labs">6. Python &amp; Exam Pack</a>
    </div>
  </div>

  <div id="sec-m2-l1" class="sec-banner"><span>Lecture 1: Linear Algebra &amp; Vectorized Layers</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="two-col">
    <div class="card sky">
      <div class="card-title"><span class="pill p-blue">Math Made Easy</span> Tensors, Dot Product &amp; Layers</div>
      <ul>
        <li><b>Containers:</b> Scalar <code>()</code>, Vector <code>(3,)</code>, Matrix <code>(2,3)</code>, Tensor e.g. color photo <code>(224,224,3)</code>.</li>
        <li><b>Dot Product:</b> <code>a·b = Σaᵢbᵢ</code> (Real life: <code>0.3(80)+0.2(90)+0.5(70) = 77</code> marks!).</li>
        <li><b>Matrix Multiply:</b> <code>(m×n)·(n×p) = (m×p)</code>. Inner dimensions MUST match!</li>
        <li><b>Transpose &amp; More:</b> <code>Aᵀ</code> flips rows/cols; <code>A⊙B</code> element-wise; <code>‖w‖² = Σwᵢ²</code>.</li>
        <li><b>Full Layer:</b> <code>z = Wx + b</code> computes all neurons in parallel on GPUs!</li>
      </ul>
    </div>
    <div class="diag-box">
      <img src="{uri(svgs['layer_vec'])}" alt="Vectorized layer z=Wx+b" />
      <div class="diag-cap">Whole Layer in One Matrix Shot: z = Wx + b → [1.5, −0.1] → ReLU [1.5, 0]</div>
    </div>
  </div>

  <div id="sec-m2-l2" class="sec-banner teal"><span>Lecture 2: Loss Functions (Measuring Mistakes)</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="two-col">
    <table>
      <thead><tr><th>Loss &amp; Formula</th><th>When to Use &amp; Meaning</th></tr></thead>
      <tbody>
        <tr><td><b>MSE:</b> <code>(1/n)Σ(t−ŷ)²</code></td><td>Default regression (punishes huge mistakes heavily).</td></tr>
        <tr><td><b>MAE:</b> <code>(1/n)Σ|t−ŷ|</code></td><td>Regression with noisy outliers (errors stay linear).</td></tr>
        <tr><td><b>Binary CE:</b> <code>−[t·ln(ŷ)+(1−t)ln(1−ŷ)]</code></td><td>Yes/No Sigmoid (<code>ŷ=0.9→0.105</code> vs <code>0.1→2.303</code>).</td></tr>
        <tr><td><b>Categorical CE:</b> <code>−ln(ŷ_true)</code></td><td>Multi-class Softmax (Cat/Dog/Bird or Digits 0–9).</td></tr>
      </tbody>
    </table>
    <div class="diag-box">
      <img src="{uri(svgs['bce'])}" alt="BCE Curve" />
      <div class="diag-cap">Confident &amp; Wrong (0.1) Pays Heavy Penalty (2.303)!</div>
    </div>
  </div>

  <div id="sec-m2-l3" class="sec-banner indigo page-break"><span>Lecture 3: Gradient Descent (Walking Downhill in Fog)</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="two-col">
    <div class="card">
      <div class="card-title"><span class="pill p-indigo">Update Rule</span> w ← w − η · ∂L/∂w</div>
      <ul>
        <li><b>Real Life:</b> Walking downhill in thick fog — feel slope under feet and take small downhill steps!</li>
        <li><b>Worked Trace <code>L(w)=(w−3)²</code>:</b> Start <code>w=0, η=0.1</code> → <code>0 → 0.6 → 1.08 → 1.464 → 1.771 → 2.017</code> (Loss <code>9 → 1.51</code>).</li>
        <li><b>Learning Rate η:</b> Too small crawls; too big explodes (<code>η=1.1</code>). Try <code>0.1 → 0.0001</code>.</li>
        <li><b>Variants:</b> Batch (whole book), SGD (1 line), <b>Mini-Batch (1 page = GPU sweet spot!)</b>.</li>
      </ul>
    </div>
    <div class="diag-box">
      <img src="{uri(svgs['gd_slope'])}" alt="Slope curve" />
      <div class="diag-cap">Slope Points Uphill → Minus Sign Moves Toward Valley Minimum w = 3</div>
    </div>
  </div>
  <div class="diag-box" style="margin-top:6px;">
    <img src="{uri(svgs['lr'])}" style="max-height:112px;" alt="Learning Rate Compare" />
    <div class="diag-cap">Learning Rate Comparison: Too Small (0.01) vs Just Right (0.1) vs Too Large (1.1)</div>
  </div>

  <div id="sec-m2-l4" class="sec-banner emerald"><span>Lecture 4: Backpropagation (Chain Rule &amp; Worked Trace)</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="two-col">
    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Chain Rule</span> Multiply Links Backward</div>
      <ul>
        <li><b>Real Life:</b> Turning Gears (<code>2×3=6</code>) &amp; Restaurant Blame Assignment — walk end → start once!</li>
        <li><b>1-Neuron Trace:</b> <code>x=1.5, w=0.8, b=−0.2, t=1, η=0.5</code> → Forward <code>a=0.731, L=0.036</code>; Backward <code>δ=−0.053, ∂L/∂w=−0.079</code> → Update <code>w=0.840, b=−0.174</code> (Next Loss = <b>0.032 ✓</b>).</li>
        <li><b>2-2-1 Net:</b> <code>δ_out=−0.096</code> → hidden <code>δ_h1=−0.015, δ_h2=0.012</code> → <code>ŷ: 0.599 → 0.619</code>!</li>
        <li><b>4 Equations:</b> <code>δ[L]=∂L/∂a⊙f'</code>, <code>δ[l]=(Wᵀδ[l+1])⊙f'</code>, <code>∂L/∂W=δ(a_prev)ᵀ</code>, <code>∂L/∂b=δ</code>.</li>
      </ul>
    </div>
    <div class="diag-box">
      <img src="{uri(svgs['chain1n'])}" alt="Chain Graph" />
      <div class="diag-cap">Blue Forward Values (Left → Right) &amp; Orange Backward Slopes (Right → Left)</div>
    </div>
  </div>

  <div id="sec-m2-l5" class="sec-banner violet page-break"><span>Lectures 5 &amp; 6: Overfitting, Curves &amp; Regularization</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="two-col">
    <div class="card">
      <div class="card-title"><span class="pill p-blue">Generalization</span> Split &amp; Diagnostics</div>
      <ul>
        <li><b>Data Split:</b> Train <code>70%</code> (Practice) / Val <code>15%</code> (Mock) / Test <code>15%</code> (Final — no peeking!).</li>
        <li><b>Underfit (High Bias):</b> Both losses high. Fix: bigger model, train longer.</li>
        <li><b>Overfit (High Variance):</b> Train <code>99%</code> vs Val <code>72%</code>! Memorized noise instead of pattern.</li>
      </ul>
    </div>
    <div class="card teal">
      <div class="card-title"><span class="pill p-teal">Regularization</span> L1, L2, Dropout &amp; Stopping</div>
      <ul>
        <li><b>L2 (<code>λΣw²</code>):</b> Keeps all weights small &amp; smooth (default weight decay).</li>
        <li><b>L1 (<code>λΣ|w|</code>):</b> Drives weak weights to exact <code>0</code> (feature selection!).</li>
        <li><b>Dropout (<code>p=0.2–0.5</code>):</b> Cricket team sharing roles; Early Stopping + Data Augmentation!</li>
      </ul>
    </div>
  </div>
  <div class="two-col" style="margin-top:6px;">
    <div class="diag-box">
      <img src="{uri(svgs['lcurves'])}" alt="Learning Curves" />
      <div class="diag-cap">Stop at Lowest Validation Loss (Epoch 21)</div>
    </div>
    <div class="diag-box">
      <img src="{uri(svgs['dropout'])}" alt="Dropout Diagram" />
      <div class="diag-cap">Train Drops Random Neurons; Test Uses All!</div>
    </div>
  </div>

  <div id="sec-m2-labs" class="sec-banner"><span>Verified Python Code, MNIST Lab 3 &amp; Exam Pack</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="two-col">
    <div class="code-card">
      <div class="code-hdr">Lab A • Pure Python 1-Neuron Backprop (L: 0.036 → 0.032)</div>
      <pre>import math
sig = lambda z: 1 / (1 + math.exp(-z))
x, w, b, t, lr = 1.5, 0.8, -0.2, 1.0, 0.5
a = sig(w * x + b); L0 = 0.5 * (a - t) ** 2
delta = (a - t) * a * (1 - a)
w -= lr * delta * x; b -= lr * delta
print(round(w,3), round(b,3), round(L0,3), round(0.5*(sig(w*x+b)-t)**2,3))</pre>
    </div>
    <div class="code-card">
      <div class="code-hdr">Lab B • Practical 3 MNIST Net (784-128-64-10 Keras)</div>
      <pre>l2 = regularizers.l2(1e-4)
model = Sequential([Input((784,)), Dense(128,'relu',kernel_regularizer=l2),
  Dropout(0.3), Dense(64,'relu',kernel_regularizer=l2), Dense(10,'softmax')])
model.compile(SGD(0.1), loss='sparse_categorical_crossentropy', metrics=['accuracy'])
stop = EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)
model.fit(x, y, batch_size=64, epochs=50, validation_split=0.15, callbacks=[stop])</pre>
    </div>
  </div>

  <div class="two-col" style="margin-top:8px;">
    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Exam Numericals</span> Worked Step-by-Step Solutions</div>
      <ul>
        <li><b>Num 1:</b> <code>W=[[1,2],[0,-1]], x=[3,1], b=[0.5,1]</code> → <code>Wx=[5,-1]</code> → <code>z=[5.5, 0]</code> → <code>ReLU=[5.5, 0]</code>.</li>
        <li><b>Num 2 (GD 2 steps):</b> <code>L=(w−4)², w=1, η=0.25</code> → St1: <code>slope=−6, w=2.5</code>; St2: <code>slope=−3, w=3.25</code> (Loss <code>9→0.5625</code>).</li>
        <li><b>Num 3 (Backprop):</b> <code>x=2, w=0.5, b=-1, t=0, η=1</code> → <code>a=0.5, L=0.125, ∂L/∂z=0.125, ∂L/∂w=0.25</code> → <code>w_new = 0.25</code>!</li>
      </ul>
    </div>
    <div class="card amber">
      <div class="card-title"><span class="pill p-amber">Practice Bank</span> University Exam Questions</div>
      <ul>
        <li><b>2-Mark Questions:</b> Define loss function; Learning rate (η); Epoch vs Iteration; What is Dropout?</li>
        <li><b>5/10-Mark Questions:</b> Gradient Descent &amp; Batch/SGD/Mini-Batch; Backpropagation with Chain Rule + 4 formulas; Overfitting + L1, L2, Dropout fixes.</li>
      </ul>
    </div>
  </div>
</body>
</html>"""

    html_p = os.path.join(temp_dir, "nndl_m2_notes.html")
    raw_p = os.path.join(temp_dir, "nndl_m2_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(doc_html)
    url = "file:///" + html_p.replace("\\", "/").lstrip("/")
    subprocess.run(
        [chrome_bin, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", "--print-to-pdf-no-header", f"--print-to-pdf={raw_p}", url],
        check=True,
    )

    wm_png = prepare_faint_watermark(os.path.join(root, "watermark.png"), os.path.join(temp_dir, "watermark_notes.png"), 0.085)
    with Image.open(wm_png) as wi:
        ww, wh = wi.size
    doc = pymupdf.open(raw_p)
    tot = len(doc)
    for pi, page in enumerate(doc, 1):
        r = page.rect
        tw = min(r.width * 0.45, 250)
        th = tw * (wh / ww)
        wx0 = (r.width - tw) / 2.0
        wy0 = (r.height - th) / 2.0
        page.insert_image(pymupdf.Rect(wx0, wy0, wx0 + tw, wy0 + th), filename=wm_png, overlay=False)
        y = r.height - 20
        page.draw_line(pymupdf.Point(36, y - 10), pymupdf.Point(r.width - 36, y - 10), color=(0.82, 0.86, 0.91), width=0.6)
        page.insert_text(pymupdf.Point(37, y), "School of Engineering, P.P. Savani University  |  SEML4212: Neural Networks & Deep Learning (MOD-02)  |  RKS", fontname="helv", fontsize=8.0, color=(0.35, 0.42, 0.50))
        lbl = f"Page {pi} of {tot}"
        lw = pymupdf.get_text_length(lbl, fontname="hebo", fontsize=8.4)
        page.insert_text(pymupdf.Point(r.width - 37 - lw, y), lbl, fontname="hebo", fontsize=8.4, color=(0.31, 0.27, 0.90))

    toc_targets = [
        (1, "MOD-02: Mathematics of Neural Networks", "Mathematics of Neural Networks"),
        (1, "Lecture 1: Linear Algebra & Vectorized Layers", "Lecture 1: Linear Algebra"),
        (1, "Lecture 2: Loss Functions", "Lecture 2: Loss Functions"),
        (1, "Lecture 3: Gradient Descent", "Lecture 3: Gradient Descent"),
        (1, "Lecture 4: Backpropagation", "Lecture 4: Backpropagation"),
        (1, "Lectures 5 & 6: Overfitting & Regularization", "Lectures 5 & 6: Overfitting"),
        (1, "Python Code, MNIST Lab 3 & Exam Numericals", "Verified Python Code"),
    ]
    toc = []
    for lvl, t, needle in toc_targets:
        fp = next((pno for pno, pg in enumerate(doc, 1) if pg.search_for(needle)), 1)
        toc.append([lvl, t, fp])
    doc.set_toc(toc)
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    doc.save(out_pdf, garbage=4, deflate=True)
    doc.close()
    for p in (html_p, raw_p):
        if os.path.exists(p):
            os.remove(p)
    return tot, len(toc)


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    temp_dir = os.path.join(root, "temp")
    subj_out = os.path.join(root, "output", "SEML4212_Neural_Networks_and_Deep_Learning")
    out_pptx = os.path.join(subj_out, "slides", "MOD-02 - Mathematics of Neural Networks - Slides.pptx")
    out_pdf = os.path.join(subj_out, "pdf", "MOD-02 - Mathematics of Neural Networks Notes.pdf")

    chrome_bin = find_chrome()
    svgs = build_m2_diagrams(chrome_bin, temp_dir)
    nslides = build_pptx(root, temp_dir, svgs, out_pptx)
    npages, ntoc = build_notes_pdf(root, temp_dir, svgs, chrome_bin, out_pdf)
    print(f"Built PPTX: {out_pptx} ({nslides} slides)")
    print(f"Built Notes PDF: {out_pdf} ({npages} A4 pages, {ntoc} TOC bookmarks)")


if __name__ == "__main__":
    main()
