#!/usr/bin/env python3
"""
Builds the complete, simple, interactive academic PowerPoint deck (58 slides)
in the spacious, real-life-example style of SEML4221 Module_1.pptx, PLUS the
matching colorful A4 study notes PDF booklet for SEML4212 Module 1:
  "Introduction to Neural Networks"

Outputs ONLY inside output/SEML4212_Neural_Networks_and_Deep_Learning/:
  - slides/MOD-01 - Introduction to Neural Networks - Slides.pptx
  - pdf/MOD-01 - Introduction to Neural Networks Notes.pdf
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
    html_p = os.path.join(temp_dir, "_svg_render.html")
    raw_p = os.path.join(temp_dir, "_svg_raw.png")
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


def build_cambria_diagrams(chrome_bin: str, temp_dir: str) -> dict[str, str]:
    diag_dir = os.path.join(temp_dir, "nndl_m1_svgs")
    os.makedirs(diag_dir, exist_ok=True)
    paths = {}

    # 1. Traditional Programming vs Neural Networks (980x310)
    trad_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="980" height="310" viewBox="0 0 980 310" font-family="Cambria, serif">
  <rect width="980" height="310" fill="#ffffff"/>
  <rect x="12" y="10" width="956" height="135" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="34" y="42" font-size="20" font-weight="bold" fill="#0f294a">1. Traditional Programming (Fixed Rules Written by Humans)</text>
  <rect x="34" y="60" width="210" height="64" rx="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="139" y="88" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Rules (if / else)</text>
  <text x="139" y="111" text-anchor="middle" font-size="14" fill="#475569">Written manually</text>
  <text x="275" y="100" text-anchor="middle" font-size="28" font-weight="bold" fill="#0f294a">+</text>
  <rect x="306" y="60" width="190" height="64" rx="10" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="401" y="88" text-anchor="middle" font-size="18" font-weight="bold" fill="#92400e">Input Data</text>
  <text x="401" y="111" text-anchor="middle" font-size="14" fill="#475569">Numbers / Text</text>
  <polygon points="518,86 588,86 588,75 612,92 588,109 588,98 518,98" fill="#0f294a"/>
  <rect x="630" y="60" width="312" height="64" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="786" y="88" text-anchor="middle" font-size="19" font-weight="bold" fill="#15803d">Answers / Output</text>
  <text x="786" y="111" text-anchor="middle" font-size="14" fill="#334155">Fails when rules are messy (e.g. Faces)</text>

  <rect x="12" y="164" width="956" height="135" rx="14" fill="#f0fdfa" stroke="#0d7377" stroke-width="2.2"/>
  <text x="34" y="196" font-size="20" font-weight="bold" fill="#0d7377">2. Neural Network Approach (Learns Rules Automatically from Examples!)</text>
  <rect x="34" y="214" width="210" height="64" rx="10" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="139" y="242" text-anchor="middle" font-size="18" font-weight="bold" fill="#92400e">Input Data</text>
  <text x="139" y="265" text-anchor="middle" font-size="14" fill="#475569">Handwriting / Emails</text>
  <text x="275" y="254" text-anchor="middle" font-size="28" font-weight="bold" fill="#0d7377">+</text>
  <rect x="306" y="214" width="190" height="64" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="401" y="242" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">Known Answers</text>
  <text x="401" y="265" text-anchor="middle" font-size="14" fill="#475569">Labels (Cat / Spam)</text>
  <polygon points="518,240 588,240 588,229 612,246 588,263 588,252 518,252" fill="#0d7377"/>
  <rect x="630" y="214" width="312" height="64" rx="10" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.2"/>
  <text x="786" y="242" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Learned Patterns (Model)</text>
  <text x="786" y="265" text-anchor="middle" font-size="14" fill="#334155">Now predicts accurately on new data!</text>
</svg>"""
    paths["trad"] = render_svg_to_png(chrome_bin, trad_svg, os.path.join(diag_dir, "trad.png"), 980, 310, temp_dir)

    # 2. Biology to Math Visual Flow (960x300)
    b2m_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="960" height="300" viewBox="0 0 960 300" font-family="Cambria, serif">
  <rect width="960" height="300" fill="#ffffff"/>
  <text x="480" y="34" text-anchor="middle" font-size="21" font-weight="bold" fill="#0f294a">How Nature Inspired Math: Biological Part → Artificial Neuron Part</text>
  <!-- 4 Cards -->
  <rect x="16" y="56" width="208" height="222" rx="14" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="120" y="88" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Dendrites</text>
  <text x="120" y="114" text-anchor="middle" font-size="14.5" fill="#475569">Receive signals</text>
  <line x1="40" y1="136" x2="200" y2="136" stroke="#7dd3fc" stroke-width="2"/>
  <text x="120" y="176" text-anchor="middle" font-size="28" font-weight="bold" fill="#0284c7">Inputs (xᵢ)</text>
  <text x="120" y="210" text-anchor="middle" font-size="14.5" fill="#1e293b">Data features</text>
  <text x="120" y="232" text-anchor="middle" font-size="14" fill="#475569">e.g. pixels, hours</text>

  <polygon points="232,162 252,162 252,152 268,169 252,186 252,176 232,176" fill="#0d7377"/>

  <rect x="274" y="56" width="208" height="222" rx="14" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="378" y="88" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Synapse Strength</text>
  <text x="378" y="114" text-anchor="middle" font-size="14.5" fill="#475569">Connection strength</text>
  <line x1="298" y1="136" x2="458" y2="136" stroke="#5eead4" stroke-width="2"/>
  <text x="378" y="176" text-anchor="middle" font-size="28" font-weight="bold" fill="#0d7377">Weights (wᵢ)</text>
  <text x="378" y="210" text-anchor="middle" font-size="14.5" fill="#1e293b">How important xᵢ is</text>
  <text x="378" y="232" text-anchor="middle" font-size="14" fill="#475569">Adjusted during training</text>

  <polygon points="490,162 510,162 510,152 526,169 510,186 510,176 490,176" fill="#0d7377"/>

  <rect x="532" y="56" width="208" height="222" rx="14" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="636" y="88" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Cell Body (Soma)</text>
  <text x="636" y="114" text-anchor="middle" font-size="14.5" fill="#475569">Combines signals</text>
  <line x1="556" y1="136" x2="716" y2="136" stroke="#fcd34d" stroke-width="2"/>
  <text x="636" y="176" text-anchor="middle" font-size="25" font-weight="bold" fill="#b45309">Σ (wᵢ·xᵢ) + b</text>
  <text x="636" y="210" text-anchor="middle" font-size="14.5" fill="#1e293b">Weighted sum + Bias</text>
  <text x="636" y="232" text-anchor="middle" font-size="14" fill="#475569">Computes total score z</text>

  <polygon points="748,162 768,162 768,152 784,169 768,186 768,176 748,176" fill="#0d7377"/>

  <rect x="790" y="56" width="154" height="222" rx="14" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="867" y="88" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Axon Fires</text>
  <text x="867" y="114" text-anchor="middle" font-size="14.5" fill="#475569">Fires if ≥ θ</text>
  <line x1="808" y1="136" x2="926" y2="136" stroke="#86efac" stroke-width="2"/>
  <text x="867" y="176" text-anchor="middle" font-size="25" font-weight="bold" fill="#15803d">y = f(z)</text>
  <text x="867" y="210" text-anchor="middle" font-size="14.5" fill="#1e293b">Activation</text>
  <text x="867" y="232" text-anchor="middle" font-size="14" fill="#475569">Final output</text>
</svg>"""
    paths["b2m"] = render_svg_to_png(chrome_bin, b2m_svg, os.path.join(diag_dir, "b2m.png"), 960, 300, temp_dir)

    # 3. McCulloch-Pitts Diagram (620x320)
    mp_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="620" height="320" viewBox="0 0 620 320" font-family="Cambria, serif">
  <rect width="620" height="320" fill="#ffffff"/>
  <text x="310" y="30" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">McCulloch–Pitts Neuron (1943) — Binary Threshold Gate</text>
  <circle cx="80" cy="105" r="32" fill="#e0f2fe" stroke="#0f294a" stroke-width="2.5"/>
  <text x="80" y="102" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">x₁</text>
  <text x="80" y="122" text-anchor="middle" font-size="13" fill="#475569">{0 or 1}</text>

  <circle cx="80" cy="225" r="32" fill="#e0f2fe" stroke="#0f294a" stroke-width="2.5"/>
  <text x="80" y="222" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">x₂</text>
  <text x="80" y="242" text-anchor="middle" font-size="13" fill="#475569">{0 or 1}</text>

  <line x1="114" y1="115" x2="215" y2="152" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="114" y1="215" x2="215" y2="178" stroke="#0f294a" stroke-width="2.5"/>
  <text x="160" y="122" font-size="14" font-weight="bold" fill="#0d7377">w = 1</text>
  <text x="160" y="218" font-size="14" font-weight="bold" fill="#0d7377">w = 1</text>

  <circle cx="270" cy="165" r="56" fill="#fef3c7" stroke="#d97706" stroke-width="2.8"/>
  <text x="270" y="152" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Sum</text>
  <text x="270" y="176" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">S = x₁ + x₂</text>
  <text x="270" y="198" text-anchor="middle" font-size="13" fill="#475569">(No learned weights)</text>

  <line x1="328" y1="165" x2="378" y2="165" stroke="#0f294a" stroke-width="2.5"/>
  <rect x="382" y="112" width="132" height="106" rx="14" fill="#ccfbf1" stroke="#0d7377" stroke-width="2.5"/>
  <text x="448" y="142" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Threshold θ</text>
  <text x="448" y="168" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#15803d">S ≥ θ  →  1</text>
  <text x="448" y="194" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#b91c1c">S &lt; θ  →  0</text>

  <line x1="516" y1="165" x2="554" y2="165" stroke="#0f294a" stroke-width="2.5"/>
  <circle cx="578" cy="165" r="24" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>
  <text x="578" y="171" text-anchor="middle" font-size="19" font-weight="bold" fill="#15803d">y</text>

  <text x="310" y="294" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">AND Gate: Set θ = 2 (both must be 1)   |   OR Gate: Set θ = 1 (at least one 1)</text>
</svg>"""
    paths["mp"] = render_svg_to_png(chrome_bin, mp_svg, os.path.join(diag_dir, "mp.png"), 620, 320, temp_dir)

    # 4. Bias Shift Plot (540x360)
    bias_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="540" height="360" viewBox="0 0 540 360" font-family="Cambria, serif">
  <rect width="540" height="360" fill="#ffffff"/>
  <line x1="60" y1="190" x2="490" y2="190" stroke="#64748b" stroke-width="2"/>
  <line x1="250" y1="30" x2="250" y2="320" stroke="#64748b" stroke-width="2"/>
  <circle cx="250" cy="190" r="6" fill="#0f294a"/>
  <text x="258" y="210" font-size="16" font-weight="bold" fill="#0f294a">(0, 0)</text>
  <line x1="125" y1="60" x2="385" y2="320" stroke="#475569" stroke-width="3" stroke-dasharray="9,6"/>
  <line x1="195" y1="35" x2="455" y2="295" stroke="#c2410c" stroke-width="4"/>
  <text x="82" y="54" font-size="16" font-weight="bold" fill="#334155">w·x = 0 (No Bias: passes origin)</text>
  <text x="308" y="88" font-size="17" font-weight="bold" fill="#c2410c">w·x + b = 0 (With Bias: shifted!)</text>
  <circle cx="320" cy="100" r="7" fill="#0284c7"/>
  <circle cx="375" cy="135" r="7" fill="#0284c7"/>
  <circle cx="155" cy="245" r="7" fill="#ffffff" stroke="#0d7377" stroke-width="3"/>
  <circle cx="205" cy="265" r="7" fill="#ffffff" stroke="#0d7377" stroke-width="3"/>
  <text x="470" y="182" font-size="16" font-weight="bold" fill="#475569">x₁</text>
  <text x="260" y="42" font-size="16" font-weight="bold" fill="#475569">x₂</text>
</svg>"""
    paths["bias"] = render_svg_to_png(chrome_bin, bias_svg, os.path.join(diag_dir, "bias.png"), 540, 360, temp_dir)

    # 5. Architectures Comparison SVG (1040x280)
    arch_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="280" viewBox="0 0 1040 280" font-family="Cambria, serif">
  <rect width="1040" height="280" fill="#ffffff"/>
  <!-- Panel 1: Single Layer -->
  <rect x="8" y="8" width="320" height="264" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="168" y="36" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">1. Single-Layer Feedforward</text>
  <circle cx="80" cy="105" r="18" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <circle cx="80" cy="175" r="18" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <circle cx="245" cy="140" r="22" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>
  <line x1="98" y1="108" x2="222" y2="136" stroke="#0f294a" stroke-width="2.2"/>
  <line x1="98" y1="172" x2="222" y2="144" stroke="#0f294a" stroke-width="2.2"/>
  <text x="80" y="220" text-anchor="middle" font-size="13.5" fill="#475569">Inputs</text>
  <text x="245" y="220" text-anchor="middle" font-size="13.5" fill="#15803d">Output</text>
  <text x="168" y="252" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">Direct weights only (Perceptron)</text>

  <!-- Panel 2: MLP -->
  <rect x="360" y="8" width="320" height="264" rx="14" fill="#f0fdfa" stroke="#0d7377" stroke-width="2"/>
  <text x="520" y="36" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">2. Multilayer (MLP)</text>
  <circle cx="420" cy="105" r="16" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <circle cx="420" cy="175" r="16" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <circle cx="520" cy="85" r="16" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <circle cx="520" cy="140" r="16" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <circle cx="520" cy="195" r="16" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <circle cx="622" cy="140" r="19" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>
  <g stroke="#64748b" stroke-width="1.5">
    <line x1="436" y1="105" x2="504" y2="85"/><line x1="436" y1="105" x2="504" y2="140"/><line x1="436" y1="105" x2="504" y2="195"/>
    <line x1="436" y1="175" x2="504" y2="85"/><line x1="436" y1="175" x2="504" y2="140"/><line x1="436" y1="175" x2="504" y2="195"/>
    <line x1="536" y1="85" x2="603" y2="136"/><line x1="536" y1="140" x2="603" y2="140"/><line x1="536" y1="195" x2="603" y2="144"/>
  </g>
  <text x="520" y="252" text-anchor="middle" font-size="14" font-weight="bold" fill="#0d7377">1+ Hidden Layers (Tabular / XOR)</text>

  <!-- Panel 3: RNN -->
  <rect x="712" y="8" width="320" height="264" rx="14" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="872" y="36" text-anchor="middle" font-size="18" font-weight="bold" fill="#b45309">3. Recurrent (RNN)</text>
  <rect x="832" y="108" width="80" height="62" rx="12" fill="#ffffff" stroke="#b45309" stroke-width="2.5"/>
  <text x="872" y="145" text-anchor="middle" font-size="18" font-weight="bold" fill="#b45309">Cell hₜ</text>
  <path d="M 852 108 C 835 55, 909 55, 892 108" fill="none" stroke="#b45309" stroke-width="3"/>
  <polygon points="885,99 898,104 888,113" fill="#b45309"/>
  <line x1="752" y1="140" x2="830" y2="140" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="912" y1="140" x2="985" y2="140" stroke="#15803d" stroke-width="2.5"/>
  <text x="760" y="130" font-size="14" font-weight="bold" fill="#0f294a">xₜ</text>
  <text x="968" y="130" font-size="14" font-weight="bold" fill="#15803d">yₜ</text>
  <text x="872" y="206" text-anchor="middle" font-size="14" fill="#475569">Memory feedback loop!</text>
  <text x="872" y="252" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">Remembers sequence (Text/Speech)</text>
</svg>"""
    paths["arch"] = render_svg_to_png(chrome_bin, arch_svg, os.path.join(diag_dir, "arch.png"), 1040, 280, temp_dir)

    # 6. Decision Boundary Diagram (480x360)
    db_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360" viewBox="0 0 480 360" font-family="Cambria, serif">
  <rect width="480" height="360" fill="#ffffff"/>
  <polygon points="40,40 440,40 440,220 140,40" fill="#e0f2fe" opacity="0.85"/>
  <polygon points="40,40 140,40 440,220 440,320 40,320" fill="#fef3c7" opacity="0.55"/>
  <line x1="60" y1="300" x2="430" y2="300" stroke="#475569" stroke-width="2"/>
  <line x1="90" y1="320" x2="90" y2="40" stroke="#475569" stroke-width="2"/>
  <line x1="130" y1="34" x2="440" y2="220" stroke="#0f294a" stroke-width="3.5" stroke-dasharray="8,5"/>
  <text x="265" y="100" font-size="18" font-weight="bold" fill="#0f294a">ŷ = 1  (Pass / Spam)</text>
  <text x="120" y="255" font-size="18" font-weight="bold" fill="#b45309">ŷ = 0  (Fail / Safe)</text>
  <text x="200" y="175" font-size="16" font-weight="bold" fill="#0f294a" transform="rotate(31 200 175)">w₁x₁ + w₂x₂ + b = 0</text>
  <circle cx="340" cy="80" r="8" fill="#0284c7"/>
  <circle cx="385" cy="125" r="8" fill="#0284c7"/>
  <circle cx="290" cy="70" r="8" fill="#0284c7"/>
  <circle cx="155" cy="215" r="8" fill="#ffffff" stroke="#b45309" stroke-width="3"/>
  <circle cx="220" cy="255" r="8" fill="#ffffff" stroke="#b45309" stroke-width="3"/>
  <circle cx="185" cy="190" r="8" fill="#ffffff" stroke="#b45309" stroke-width="3"/>
</svg>"""
    paths["db"] = render_svg_to_png(chrome_bin, db_svg, os.path.join(diag_dir, "db.png"), 480, 360, temp_dir)

    # 7. 4-Panel Perceptron AND Boundary Evolution (1080x270)
    def mini_panel(ox, title, sub, p1x, p1y, p2x, p2y, poly_pts, ring_pts):
        pts = [(95, 195, False), (95, 95, False), (195, 195, False), (195, 95, True)]
        s = f'<g transform="translate({ox},0)">'
        s += f'<rect x="6" y="6" width="256" height="258" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        s += f'<text x="134" y="28" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">{title}</text>'
        s += f'<text x="134" y="48" text-anchor="middle" font-size="13.5" fill="#0d7377" font-weight="bold">{sub}</text>'
        s += f'<polygon points="{poly_pts}" fill="#bae6fd" opacity="0.65"/>'
        s += '<rect x="55" y="65" width="165" height="165" fill="none" stroke="#94a3b8" stroke-width="1.2"/>'
        s += f'<line x1="{p1x}" y1="{p1y}" x2="{p2x}" y2="{p2y}" stroke="#0f294a" stroke-width="2.8"/>'
        for rx, ry in ring_pts:
            s += f'<circle cx="{rx}" cy="{ry}" r="14" fill="none" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="4,3"/>'
        for px, py, pos in pts:
            if pos:
                s += f'<circle cx="{px}" cy="{py}" r="8" fill="#15803d"/>'
            else:
                s += f'<circle cx="{px}" cy="{py}" r="8" fill="#ffffff" stroke="#0f294a" stroke-width="2.5"/>'
        s += '<text x="72" y="216" font-size="12" fill="#475569">(0,0)</text>'
        s += '<text x="172" y="216" font-size="12" fill="#475569">(1,0)</text>'
        s += '<text x="68" y="86" font-size="12" fill="#475569">(0,1)</text>'
        s += '<text x="172" y="86" font-size="12" fill="#15803d" font-weight="bold">(1,1)</text>'
        s += '</g>'
        return s

    prog_svg = '<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="270" viewBox="0 0 1080 270" font-family="Cambria, serif"><rect width="1080" height="270" fill="#ffffff"/>'
    prog_svg += mini_panel(0,   "Start",          "w=(0.2,0.4), b=-0.3", 195, 220, 55, 130, "55,65 220,65 220,230 195,220 55,130", [(95, 95), (195, 95)])
    prog_svg += mini_panel(270, "After Update 1", "w=(0.2,0.2), b=-0.5", 220, 95, 95, 220, "140,65 220,65 220,230 95,220 220,95", [(195, 95)])
    prog_svg += mini_panel(540, "After Update 2", "w=(0.4,0.4), b=-0.3", 170, 220, 55, 105, "55,65 220,65 220,230 170,220 55,105", [(95, 95)])
    prog_svg += mini_panel(810, "Epoch 3: Done!", "w=(0.4,0.2), b=-0.5", 220, 155, 145, 65, "145,65 220,65 220,155", [])
    prog_svg += '</svg>'
    paths["prog"] = render_svg_to_png(chrome_bin, prog_svg, os.path.join(diag_dir, "prog.png"), 1080, 270, temp_dir)

    # 8. AND vs XOR Separability (720x320)
    xor_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="720" height="320" viewBox="0 0 720 320" font-family="Cambria, serif">
  <rect width="720" height="320" fill="#ffffff"/>
  <rect x="10" y="10" width="335" height="300" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>
  <text x="177" y="38" text-anchor="middle" font-size="19" font-weight="bold" fill="#15803d">AND Gate: 1 Line Works ✓</text>
  <line x1="65" y1="260" x2="290" y2="260" stroke="#64748b" stroke-width="2"/>
  <line x1="95" y1="280" x2="95" y2="60" stroke="#64748b" stroke-width="2"/>
  <line x1="150" y1="75" x2="285" y2="205" stroke="#15803d" stroke-width="4"/>
  <circle cx="95" cy="260" r="10" fill="#fff" stroke="#0f294a" stroke-width="3"/>
  <circle cx="95" cy="110" r="10" fill="#fff" stroke="#0f294a" stroke-width="3"/>
  <circle cx="245" cy="260" r="10" fill="#fff" stroke="#0f294a" stroke-width="3"/>
  <circle cx="245" cy="110" r="11" fill="#15803d"/>
  <text x="65" y="255" font-size="14" fill="#0f294a">0</text><text x="65" y="114" font-size="14" fill="#0f294a">0</text>
  <text x="260" y="255" font-size="14" fill="#0f294a">0</text><text x="262" y="115" font-size="15" font-weight="bold" fill="#15803d">1</text>

  <rect x="375" y="10" width="335" height="300" rx="12" fill="#fef2f2" stroke="#b91c1c" stroke-width="2"/>
  <text x="542" y="38" text-anchor="middle" font-size="19" font-weight="bold" fill="#b91c1c">XOR Gate: No Line Works ✕</text>
  <line x1="430" y1="260" x2="655" y2="260" stroke="#64748b" stroke-width="2"/>
  <line x1="460" y1="280" x2="460" y2="60" stroke="#64748b" stroke-width="2"/>
  <line x1="430" y1="90" x2="650" y2="245" stroke="#b91c1c" stroke-width="3" stroke-dasharray="7,5"/>
  <circle cx="460" cy="260" r="10" fill="#fff" stroke="#0f294a" stroke-width="3"/>
  <circle cx="460" cy="110" r="11" fill="#0284c7"/>
  <circle cx="610" cy="260" r="11" fill="#0284c7"/>
  <circle cx="610" cy="110" r="10" fill="#fff" stroke="#0f294a" stroke-width="3"/>
  <text x="430" y="255" font-size="14" fill="#0f294a">0</text><text x="430" y="114" font-size="15" font-weight="bold" fill="#0284c7">1</text>
  <text x="625" y="255" font-size="15" font-weight="bold" fill="#0284c7">1</text><text x="625" y="114" font-size="14" fill="#0f294a">0</text>
</svg>"""
    paths["xor"] = render_svg_to_png(chrome_bin, xor_svg, os.path.join(diag_dir, "xor.png"), 720, 320, temp_dir)

    # 9. Hidden Space Remapping for XOR (740x320)
    hmap_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="740" height="320" viewBox="0 0 740 320" font-family="Cambria, serif">
  <rect width="740" height="320" fill="#ffffff"/>
  <rect x="8" y="10" width="320" height="300" rx="12" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.8"/>
  <text x="168" y="38" text-anchor="middle" font-size="18" font-weight="bold" fill="#b91c1c">Input Space (x₁, x₂): Tangled</text>
  <line x1="55" y1="255" x2="275" y2="255" stroke="#64748b" stroke-width="2"/>
  <line x1="85" y1="275" x2="85" y2="65" stroke="#64748b" stroke-width="2"/>
  <circle cx="85" cy="255" r="10" fill="#fff" stroke="#0f294a" stroke-width="3"/>
  <circle cx="85" cy="105" r="11" fill="#0284c7"/>
  <circle cx="235" cy="255" r="11" fill="#0284c7"/>
  <circle cx="235" cy="105" r="10" fill="#fff" stroke="#0f294a" stroke-width="3"/>
  <text x="54" y="250" font-size="14" font-weight="bold" fill="#0f294a">A</text>
  <text x="54" y="110" font-size="14" font-weight="bold" fill="#0284c7">B</text>
  <text x="248" y="250" font-size="14" font-weight="bold" fill="#0284c7">C</text>
  <text x="248" y="110" font-size="14" font-weight="bold" fill="#0f294a">D</text>

  <polygon points="338,150 388,150 388,136 408,160 388,184 388,170 338,170" fill="#0d7377"/>

  <rect x="415" y="10" width="317" height="300" rx="12" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>
  <text x="573" y="38" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">Hidden Space (h₁, h₂): Separable!</text>
  <polygon points="560,65 715,65 715,205" fill="#bae6fd" opacity="0.55"/>
  <line x1="455" y1="255" x2="680" y2="255" stroke="#64748b" stroke-width="2"/>
  <line x1="485" y1="275" x2="485" y2="65" stroke="#64748b" stroke-width="2"/>
  <line x1="560" y1="65" x2="705" y2="205" stroke="#15803d" stroke-width="3.5"/>
  <circle cx="485" cy="105" r="10" fill="#fff" stroke="#0f294a" stroke-width="3"/>
  <circle cx="635" cy="255" r="10" fill="#fff" stroke="#0f294a" stroke-width="3"/>
  <circle cx="635" cy="105" r="12" fill="#0284c7"/>
  <text x="444" y="92" font-size="13.5" font-weight="bold" fill="#0f294a">A(0,1)</text>
  <text x="640" y="246" font-size="14" font-weight="bold" fill="#0f294a">D(1,0)</text>
  <text x="650" y="110" font-size="15" font-weight="bold" fill="#0284c7">B, C (1,1)</text>
</svg>"""
    paths["hmap"] = render_svg_to_png(chrome_bin, hmap_svg, os.path.join(diag_dir, "hmap.png"), 740, 320, temp_dir)

    # 10. What Layers Learn in Real Life: Handwritten Digit Recognition (1040x250)
    digits_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="250" viewBox="0 0 1040 250" font-family="Cambria, serif">
  <rect width="1040" height="250" fill="#ffffff"/>
  <rect x="12" y="14" width="215" height="222" rx="14" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <text x="120" y="46" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">1. Input Pixels</text>
  <rect x="65" y="64" width="110" height="106" rx="8" fill="#ffffff" stroke="#0284c7" stroke-width="2"/>
  <text x="120" y="138" text-anchor="middle" font-size="68" font-weight="bold" fill="#0f294a">8</text>
  <text x="120" y="206" text-anchor="middle" font-size="14" fill="#475569">Raw 28×28 image dots</text>

  <polygon points="236,118 260,118 260,108 278,125 260,142 260,132 236,132" fill="#0d7377"/>

  <rect x="284" y="14" width="215" height="222" rx="14" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="392" y="46" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">2. Early Layers</text>
  <line x1="335" y1="88" x2="380" y2="88" stroke="#0f294a" stroke-width="5"/>
  <line x1="410" y1="74" x2="410" y2="118" stroke="#0f294a" stroke-width="5"/>
  <line x1="342" y1="126" x2="388" y2="156" stroke="#0d7377" stroke-width="5"/>
  <line x1="414" y1="156" x2="452" y2="122" stroke="#0d7377" stroke-width="5"/>
  <text x="392" y="206" text-anchor="middle" font-size="14" fill="#334155">Simple edges &amp; lines</text>

  <polygon points="508,118 532,118 532,108 550,125 532,142 532,132 508,132" fill="#0d7377"/>

  <rect x="556" y="14" width="215" height="222" rx="14" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
  <text x="664" y="46" text-anchor="middle" font-size="18" font-weight="bold" fill="#b45309">3. Middle Layers</text>
  <circle cx="664" cy="96" r="22" fill="none" stroke="#b45309" stroke-width="5"/>
  <circle cx="664" cy="144" r="24" fill="none" stroke="#b45309" stroke-width="5"/>
  <text x="664" y="206" text-anchor="middle" font-size="14" fill="#334155">Combines into loops &amp; arcs</text>

  <polygon points="780,118 804,118 804,108 822,125 804,142 804,132 780,132" fill="#15803d"/>

  <rect x="828" y="14" width="200" height="222" rx="14" fill="#dcfce7" stroke="#15803d" stroke-width="2.2"/>
  <text x="928" y="46" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">4. Output Layer</text>
  <rect x="858" y="76" width="140" height="84" rx="12" fill="#ffffff" stroke="#15803d" stroke-width="2.2"/>
  <text x="928" y="114" text-anchor="middle" font-size="22" font-weight="bold" fill="#15803d">Digit = 8</text>
  <text x="928" y="142" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">98.7% sure!</text>
  <text x="928" y="206" text-anchor="middle" font-size="14" fill="#334155">Final prediction</text>
</svg>"""
    paths["digits"] = render_svg_to_png(chrome_bin, digits_svg, os.path.join(diag_dir, "digits.png"), 1040, 250, temp_dir)

    # 11. Why Non-Linearity Matters (780x310)
    nonlin_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="780" height="310" viewBox="0 0 780 310" font-family="Cambria, serif">
  <rect width="780" height="310" fill="#ffffff"/>
  <rect x="10" y="10" width="365" height="290" rx="14" fill="#fef2f2" stroke="#b91c1c" stroke-width="2"/>
  <text x="192" y="38" text-anchor="middle" font-size="18" font-weight="bold" fill="#b91c1c">Without Activation: Stuck Flat ✕</text>
  <line x1="45" y1="240" x2="340" y2="240" stroke="#94a3b8" stroke-width="1.5"/>
  <line x1="70" y1="60" x2="70" y2="255" stroke="#94a3b8" stroke-width="1.5"/>
  <line x1="70" y1="215" x2="330" y2="95" stroke="#b91c1c" stroke-width="4"/>
  <circle cx="150" cy="120" r="8" fill="#0284c7"/><circle cx="215" cy="95" r="8" fill="#0284c7"/>
  <circle cx="195" cy="185" r="8" fill="#0284c7"/>
  <circle cx="110" cy="200" r="8" fill="#fff" stroke="#0f294a" stroke-width="2.5"/>
  <circle cx="280" cy="180" r="8" fill="#fff" stroke="#0f294a" stroke-width="2.5"/>
  <text x="192" y="280" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#991b1b">Straight + Straight = STILL 1 Straight Line!</text>

  <rect x="405" y="10" width="365" height="290" rx="14" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>
  <text x="587" y="38" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">With Non-Linear Activation: Curves! ✓</text>
  <line x1="440" y1="240" x2="735" y2="240" stroke="#94a3b8" stroke-width="1.5"/>
  <line x1="465" y1="60" x2="465" y2="255" stroke="#94a3b8" stroke-width="1.5"/>
  <path d="M 480 210 Q 590 75 720 205" fill="none" stroke="#15803d" stroke-width="4.5"/>
  <circle cx="545" cy="125" r="8" fill="#0284c7"/><circle cx="600" cy="105" r="8" fill="#0284c7"/>
  <circle cx="650" cy="125" r="8" fill="#0284c7"/>
  <circle cx="520" cy="210" r="8" fill="#fff" stroke="#0f294a" stroke-width="2.5"/>
  <circle cx="600" cy="200" r="8" fill="#fff" stroke="#0f294a" stroke-width="2.5"/>
  <circle cx="685" cy="212" r="8" fill="#fff" stroke="#0f294a" stroke-width="2.5"/>
  <text x="587" y="280" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">Bends smoothly around complex classes!</text>
</svg>"""
    paths["nonlin"] = render_svg_to_png(chrome_bin, nonlin_svg, os.path.join(diag_dir, "nonlin.png"), 780, 310, temp_dir)

    # Helper for curve SVG panels
    def curve_pts(fn, x0, y0, pw, ph, ymin, ymax):
        pts = []
        for k in range(101):
            z = -5.0 + 10.0 * k / 100.0
            val = fn(z)
            px = x0 + (z + 5.0) / 10.0 * pw
            py = y0 + ph - (val - ymin) / (ymax - ymin) * ph
            pts.append(f"{px:.1f},{py:.1f}")
        return " ".join(pts)

    def build_act_pair(p1, p2, fname):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="240" viewBox="0 0 960 240" font-family="Cambria, serif"><rect width="960" height="240" fill="#ffffff"/>'
        for bx, pt_t, pt_s, fn, ymn, ymx, col in [p1, p2]:
            svg += f'<rect x="{bx}" y="8" width="462" height="224" rx="12" fill="#f8fafc" stroke="{col}" stroke-width="1.8"/>'
            svg += f'<text x="{bx+20}" y="38" font-size="19" font-weight="bold" fill="{col}">{pt_t}</text>'
            svg += f'<text x="{bx+20}" y="60" font-size="15" fill="#475569">{pt_s}</text>'
            gx, gy, gw, gh = bx + 45, 76, 390, 128
            zx = gx + gw / 2.0
            zy = gy + gh - (0.0 - ymn) / (ymx - ymn) * gh
            svg += f'<line x1="{gx}" y1="{zy:.1f}" x2="{gx+gw}" y2="{zy:.1f}" stroke="#94a3b8" stroke-width="1.4"/>'
            svg += f'<line x1="{zx:.1f}" y1="{gy}" x2="{zx:.1f}" y2="{gy+gh}" stroke="#94a3b8" stroke-width="1.4"/>'
            if pt_t.startswith("Step"):
                midx = gx + gw / 2.0
                y_hi = gy + gh - (1.0 - ymn) / (ymx - ymn) * gh
                svg += f'<polyline points="{gx},{zy:.1f} {midx:.1f},{zy:.1f}" fill="none" stroke="{col}" stroke-width="3.8"/>'
                svg += f'<polyline points="{midx:.1f},{y_hi:.1f} {gx+gw},{y_hi:.1f}" fill="none" stroke="{col}" stroke-width="3.8"/>'
                svg += f'<line x1="{midx:.1f}" y1="{zy:.1f}" x2="{midx:.1f}" y2="{y_hi:.1f}" stroke="{col}" stroke-width="2" stroke-dasharray="4,3"/>'
            else:
                svg += f'<polyline points="{curve_pts(fn, gx, gy, gw, gh, ymn, ymx)}" fill="none" stroke="{col}" stroke-width="3.8"/>'
            svg += f'<text x="{gx}" y="{gy+gh+16}" font-size="13" fill="#64748b">-5</text>'
            svg += f'<text x="{zx-4:.1f}" y="{gy+gh+16}" font-size="13" fill="#64748b">0</text>'
            svg += f'<text x="{gx+gw-14}" y="{gy+gh+16}" font-size="13" fill="#64748b">+5</text>'
        svg += '</svg>'
        return render_svg_to_png(chrome_bin, svg, os.path.join(diag_dir, fname), 960, 240, temp_dir)

    paths["acts_p1"] = build_act_pair(
        (10, "Step: 1 if z ≥ 0 else 0", "Range {0, 1} — Like an ON/OFF Light Switch", lambda z: 1.0 if z >= 0 else 0.0, -0.2, 1.25, "#0f294a"),
        (488, "Sigmoid: 1 / (1 + e⁻ᶻ)", "Range (0, 1) — Smooth Rain Chance Gauge", lambda z: 1.0 / (1.0 + math.exp(-z)), -0.2, 1.25, "#0284c7"),
        "acts_p1.png",
    )
    paths["acts_p2"] = build_act_pair(
        (10, "Tanh: (eᶻ − e⁻ᶻ)/(eᶻ + e⁻ᶻ)", "Range (-1, +1) — Zero-Centred S-Curve", lambda z: math.tanh(z), -1.25, 1.25, "#0d7377"),
        (488, "ReLU: max(0, z)", "Range [0, ∞) — Zero when negative, fast slope +1", lambda z: max(0.0, z), -0.8, 5.2, "#15803d"),
        "acts_p2.png",
    )

    # Combined 4-panel curve (for Notes PDF)
    act_svg = '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="420" viewBox="0 0 960 420" font-family="Cambria, serif"><rect width="960" height="420" fill="#ffffff"/>'
    panels = [
        (10,  10, "Step: 1 if z ≥ 0 else 0", "{0, 1} — Light switch", lambda z: 1.0 if z >= 0 else 0.0, -0.2, 1.25, "#0f294a"),
        (490, 10, "Sigmoid: 1 / (1 + e⁻ᶻ)", "(0, 1) — Smooth dimmer", lambda z: 1.0 / (1.0 + math.exp(-z)), -0.2, 1.25, "#0284c7"),
        (10,  218,"Tanh: (eᶻ − e⁻ᶻ)/(eᶻ + e⁻ᶻ)", "(-1, 1) — Zero-centred", lambda z: math.tanh(z), -1.25, 1.25, "#0d7377"),
        (490, 218,"ReLU: max(0, z)", "[0, ∞) — Fast default", lambda z: max(0.0, z), -0.8, 5.2, "#15803d"),
    ]
    for bx, by, pt_t, pt_s, fn, ymn, ymx, col in panels:
        act_svg += f'<rect x="{bx}" y="{by}" width="460" height="192" rx="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        act_svg += f'<text x="{bx+20}" y="{by+28}" font-size="17" font-weight="bold" fill="{col}">{pt_t}</text>'
        act_svg += f'<text x="{bx+20}" y="{by+48}" font-size="14" fill="#475569">{pt_s}</text>'
        gx, gy, gw, gh = bx + 45, by + 60, 390, 114
        zx = gx + gw / 2.0
        zy = gy + gh - (0.0 - ymn) / (ymx - ymn) * gh
        act_svg += f'<line x1="{gx}" y1="{zy:.1f}" x2="{gx+gw}" y2="{zy:.1f}" stroke="#94a3b8" stroke-width="1.4"/>'
        act_svg += f'<line x1="{zx:.1f}" y1="{gy}" x2="{zx:.1f}" y2="{gy+gh}" stroke="#94a3b8" stroke-width="1.4"/>'
        if pt_t.startswith("Step"):
            midx = gx + gw / 2.0
            y_hi = gy + gh - (1.0 - ymn) / (ymx - ymn) * gh
            act_svg += f'<polyline points="{gx},{zy:.1f} {midx:.1f},{zy:.1f}" fill="none" stroke="{col}" stroke-width="3.5"/>'
            act_svg += f'<polyline points="{midx:.1f},{y_hi:.1f} {gx+gw},{y_hi:.1f}" fill="none" stroke="{col}" stroke-width="3.5"/>'
            act_svg += f'<line x1="{midx:.1f}" y1="{zy:.1f}" x2="{midx:.1f}" y2="{y_hi:.1f}" stroke="{col}" stroke-width="2" stroke-dasharray="4,3"/>'
        else:
            act_svg += f'<polyline points="{curve_pts(fn, gx, gy, gw, gh, ymn, ymx)}" fill="none" stroke="{col}" stroke-width="3.5"/>'
        act_svg += f'<text x="{gx}" y="{gy+gh+14}" font-size="12" fill="#64748b">-5</text>'
        act_svg += f'<text x="{zx-4:.1f}" y="{gy+gh+14}" font-size="12" fill="#64748b">0</text>'
        act_svg += f'<text x="{gx+gw-14}" y="{gy+gh+14}" font-size="12" fill="#64748b">+5</text>'
    act_svg += '</svg>'
    paths["acts"] = render_svg_to_png(chrome_bin, act_svg, os.path.join(diag_dir, "acts.png"), 960, 420, temp_dir)

    # 12. Softmax Bar Chart SVG (620x320)
    sm_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="620" height="320" viewBox="0 0 620 320" font-family="Cambria, serif">
  <rect width="620" height="320" fill="#ffffff"/>
  <rect x="8" y="8" width="604" height="304" rx="14" fill="#f8fafc" stroke="#0d7377" stroke-width="2"/>
  <text x="310" y="38" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Softmax Turns Raw Scores Into Clear Probabilities</text>
  <!-- Bars -->
  <text x="36" y="102" font-size="17" font-weight="bold" fill="#0f294a">Cat (z = 2.0)</text>
  <rect x="150" y="76" width="290" height="38" rx="6" fill="#e2e8f0"/>
  <rect x="150" y="76" width="191" height="38" rx="6" fill="#0284c7"/>
  <text x="454" y="102" font-size="17" font-weight="bold" fill="#0284c7">65.9% ✓ Winner</text>

  <text x="36" y="166" font-size="17" font-weight="bold" fill="#0f294a">Dog (z = 1.0)</text>
  <rect x="150" y="140" width="290" height="38" rx="6" fill="#e2e8f0"/>
  <rect x="150" y="140" width="70" height="38" rx="6" fill="#0d7377"/>
  <text x="454" y="166" font-size="17" font-weight="bold" fill="#0d7377">24.2%</text>

  <text x="36" y="230" font-size="17" font-weight="bold" fill="#0f294a">Bird (z = 0.1)</text>
  <rect x="150" y="204" width="290" height="38" rx="6" fill="#e2e8f0"/>
  <rect x="150" y="204" width="29" height="38" rx="6" fill="#d97706"/>
  <text x="454" y="230" font-size="17" font-weight="bold" fill="#b45309">9.9%</text>

  <line x1="42" y1="264" x2="578" y2="264" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="310" y="290" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">Total Probability = 65.9% + 24.2% + 9.9% = 100.0%</text>
</svg>"""
    paths["softmax"] = render_svg_to_png(chrome_bin, sm_svg, os.path.join(diag_dir, "softmax.png"), 620, 320, temp_dir)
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


def add_bullet_list(sl, l, t, w, h, bullets, size_pt=19.0, space_after=8.0):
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
        elif isinstance(item, dict):
            set_run(p.add_run(), "•  ", size_pt, bold=True, color=NAVY)
            for seg in item["runs"]:
                set_run(p.add_run(), seg[0], seg[1] if len(seg) > 1 else size_pt, bold=seg[2] if len(seg) > 2 else False, color=seg[3] if len(seg) > 3 else CHARCOAL)
    return tb


def add_styled_table(sl, rows, l, t, w, h, col_widths=None, font_size=16.0, header_fill=NAVY, center_cols=None):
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


def add_circle_node(sl, cx, cy, r, lbl, fill=WHITE, border=NAVY, tcol=NAVY, fpt=16.0):
    sh = sl.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - r), Inches(cy - r), Inches(2 * r), Inches(2 * r))
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    set_border(sh, border, 1.8)
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.01)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    set_run(p.add_run(), lbl, fpt, bold=True, color=tcol)
    return sh


def add_conn(sl, x1, y1, x2, y2, col=NAVY, pt=1.8, arrow=True):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = col; c.line.width = Pt(pt)
    if arrow:
        c.line._get_or_add_ln().append(parse_xml(f'<a:tailEnd {nsdecls("a")} type="triangle" w="med" len="med"/>'))
    return c


def add_python_code_panel(sl, code_lines, explain_pts, output_txt, code_pt=14.0, hdr_title="Python 3  •  Clean Implementation (Cambria)"):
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
    mods = {"math"}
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
    add_text_box(sl, 8.68, 4.88, 3.94, 0.34, [("Verified Python Output", 16.5, True, TERM_TITLE, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)
    add_text_box(sl, 8.68, 5.30, 3.94, 1.42, [(output_txt, 15.8, True, TERM_TEXT, 0)], valign=MSO_ANCHOR.MIDDLE)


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

    pw = min(4.8, max(2.3, len(badge) * 0.105 + 0.5))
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
    add_text_box(sl, 0.55, 7.09, 9.6, 0.30, [("School of Engineering, P P Savani University  |  SEML4212 – Neural Networks & Deep Learning (Module 1)  |  RKS", 11.5, False, MUTED, 0)], valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)
    add_text_box(sl, 10.8, 7.09, 1.98, 0.30, [(f"Slide {sn} of {tot}", 11.5, True, NAVY, 0)], align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)


def add_real_life_banner(sl, title: str, body: str, top=5.32, h=1.50, fill=LIGHT_AMBER_BG, border=AMBER_NODE):
    add_card(sl, 0.55, top, 12.23, h, fill=fill, border=border, border_pt=1.4)
    strip = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(top), Inches(0.13), Inches(h))
    strip.fill.solid(); strip.fill.fore_color.rgb = border; no_border(strip)
    add_text_box(sl, 0.82, top + 0.12, 11.75, h - 0.22, [
        (title, 18.5, True, border, 5),
        (body, 17.5, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)


def build_pptx(root: str, temp_dir: str, media_dir: str, svgs: dict[str, str], out_pptx: str):
    wm = prepare_faint_watermark(os.path.join(root, "watermark.png"), os.path.join(temp_dir, "watermark_faint.png"), 0.085)
    soelogo = os.path.join(root, "soelogo.png")

    prs = Presentation()
    prs.slide_width = SLIDE_W; prs.slide_height = SLIDE_H
    enforce_theme_cambria(prs)
    blank = prs.slide_layouts[6]

    TOTAL_SLIDES = 58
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
        ("Module 1: Introduction to Neural Networks", 36, True, NAVY, 12),
        ("Simple Step-by-Step Guide with Real-Life Examples & Clean Diagrams", 21.0, False, TEAL, 6),
    ])
    for ci, (k, v) in enumerate([
        ("Course", "SEML4212 (NNDL)  •  4 Credits (200 Marks)"),
        ("Department", "CSE (Machine Learning & AI)"),
        ("Module Metrics", "05 Hours  •  10% Weightage  •  CO1"),
    ]):
        cx = 0.95 + ci * 3.95
        add_card(s0, cx, 4.45, 3.70, 1.20, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0)
        bar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(4.45), Inches(3.70), Inches(0.08)); bar.fill.solid(); bar.fill.fore_color.rgb = TEAL if ci == 1 else NAVY; no_border(bar)
        add_text_box(s0, cx + 0.14, 4.62, 3.42, 0.95, [(k, 16, True, TEAL, 4), (v, 17.5, True, NAVY, 0)])

    add_card(s0, 0.95, 5.84, 5.55, 0.54, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.0, radius=0.04)
    pbar = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(5.84), Inches(0.09), Inches(0.54)); pbar.fill.solid(); pbar.fill.fore_color.rgb = TEAL; no_border(pbar)
    add_text_box(s0, 1.16, 5.86, 5.25, 0.50, [{"space_after": 0, "runs": [("Presented by:  ", 16.5, True, TEAL), ("Mr. Rajkumar Sharma", 18.5, True, NAVY)]}], valign=MSO_ANCHOR.MIDDLE, margin_in=0.02)
    add_text_box(s0, 0.95, 6.60, 11.5, 0.45, [("School of Engineering  |  P P Savani University", 14, True, MUTED, 0)])
    add_notes(s0, "Welcome to Module 1 of Neural Networks and Deep Learning. Today we learn every idea slowly in plain English with everyday real-life examples and clear visual diagrams.")

    # SLIDE 2: TABLE OF CONTENTS
    toc_slide = next_slide("Table of Contents", "MODULE 1 ROADMAP")

    # =========================================================================
    # PART A: LECTURE 1 - FROM BIOLOGICAL TO ARTIFICIAL NEURONS (Slides 3-18)
    # =========================================================================
    # Slide 3
    sl = next_slide("Course Overview & Examination Scheme", "PART A: LECTURE 1 – NEURONS", mark="PartA")
    add_text_box(sl, 0.55, 1.28, 12.23, 0.36, [("Teaching & Examination Scheme  (SEML4212 – Neural Networks & Deep Learning):", 18.0, True, NAVY, 0)])
    add_styled_table(sl, [
        ["Theory Hrs", "Practical Hrs", "Tutorial", "Credits", "Theory (CE / ESE)", "Practical (CE / ESE)", "Total Marks"],
        ["3 Hours/Wk", "2 Hours/Wk", "0", "4", "40  +  60  =  100", "40  +  60  =  100", "200 Marks"],
    ], 0.55, 1.68, 12.23, 1.02, [1.45, 1.55, 1.10, 1.05, 2.35, 2.53, 2.20], 16.0, NAVY, {0,1,2,3,4,5,6})
    add_text_box(sl, 0.55, 2.84, 12.23, 0.36, [("Five Simple Lectures Inside Module 1  (CO1  •  05 Hours):", 18.0, True, TEAL, 0)])
    add_styled_table(sl, [
        ["Lecture", "Topics Covered", "Core Idea in One Line"],
        ["Lecture 1", "Biological Neuron, McCulloch–Pitts, Artificial Neuron & Bias", "Neurons compute z = w·x + b and fire via f(z)."],
        ["Lecture 2", "Supervised, Unsupervised & Reinforcement Learning; Architectures", "Machines learn from answers, groups, or rewards."],
        ["Lecture 3", "Rosenblatt's Perceptron, Decision Boundary & XOR Limit", "A single straight line splits AND/OR, not XOR."],
        ["Lecture 4", "MLP Hidden Layers, XOR Solved, Forward Pass & Parameters", "Hidden layers solve XOR; params = (in×out) + out."],
        ["Lecture 5", "Step, Sigmoid, Tanh, ReLU, Leaky ReLU & Softmax", "Non-linear bends unlock deep networks."],
    ], 0.55, 3.24, 12.23, 3.56, [1.55, 5.55, 5.13], 15.5, TEAL, {0})
    add_notes(sl, "Walk students through marks distribution (200 total marks) and the 5 friendly lectures inside Module 1.")

    # Slide 4
    sl = next_slide("What Is a Neural Network?", "PART A: LECTURE 1 – NEURONS")
    add_card(sl, 0.55, 1.40, 12.23, 1.75, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.80, 1.52, 11.75, 1.50, [
        ("Simple Definition (Just Like Our Brain!):", 21.0, True, NAVY, 8),
        ("An Artificial Neural Network (ANN) is a computer system inspired by the human brain.", 20.0, False, CHARCOAL, 6),
        ("Instead of following fixed rules, it looks at many examples, finds patterns, and makes smart decisions.", 20.0, True, TEAL, 0),
    ])
    add_text_box(sl, 0.55, 3.38, 12.23, 0.42, [("4 Real-Life Neural Network Examples You Use Every Day:", 20.0, True, NAVY, 0)])
    ex_cards = [
        ("Phone Face Unlock", "Recognizes your face even with glasses or different lighting.", LIGHT_BLUE_BG, NAVY),
        ("Gmail Spam Filter", "Reads word clues and blocks junk emails automatically.", LIGHT_TEAL_BG, TEAL),
        ("Google Assistant / Siri", "Turns your spoken voice waves into exact text commands.", LIGHT_GREEN_BG, GREEN_NODE),
        ("Medical Scan Check", "Helps doctors spot diseases early in X-ray and MRI images.", LIGHT_AMBER_BG, AMBER_NODE),
    ]
    for ei, (et, eb, ef, ec) in enumerate(ex_cards):
        ex = 0.55 + ei * 3.12
        add_card(sl, ex, 3.92, 2.88, 2.80, fill=ef, border=ec, border_pt=1.4)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(ex), Inches(3.92), Inches(2.88), Inches(0.11)); bar.fill.solid(); bar.fill.fore_color.rgb = ec; no_border(bar)
        add_text_box(sl, ex + 0.14, 4.18, 2.60, 2.40, [(et, 19.5, True, ec, 10), (eb, 17.0, False, CHARCOAL, 0)])
    add_notes(sl, "Keep it relatable: students already use neural networks daily in Face ID, Gmail, Voice Assistant and medical screening.")

    # Slide 5
    sl = next_slide("Why Do We Need Neural Networks?", "PART A: LECTURE 1 – NEURONS")
    add_framed_picture(sl, svgs["trad"], 0.55, 1.38, 12.23, 3.70, fill=WHITE, border=NAVY, caption="Traditional Code Needs Written Rules  vs  Neural Networks Learn Rules From Data!")
    add_real_life_banner(sl, "Real-Life Example: Reading Handwritten Digits on a Bank Cheque",
        "Every person writes the number '7' slightly differently — tilted, curved, or straight. Writing 10,000 'if-else' rules by hand is impossible! Instead, we show a neural network 60,000 real handwritten examples and it learns the pattern itself.",
        top=5.25, h=1.55, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Explain why hand-coded if-else rules fail on messy real-world inputs like handwriting, photos and speech, while neural networks learn rules straight from labelled examples.")

    # Slide 6
    sl = next_slide("Brief History: Six Big Milestones (1943–2017)", "PART A: LECTURE 1 – NEURONS")
    milestones = [
        ("1943", "McCulloch–Pitts", "First math neuron using binary 0/1 & threshold.", NAVY, LIGHT_BLUE_BG),
        ("1958", "Rosenblatt Perceptron", "First neuron that actually learned from mistakes.", TEAL, LIGHT_TEAL_BG),
        ("1969", "XOR Winter", "Minsky showed 1 line fails XOR → slow years.", RED_ACCENT, LIGHT_RED_BG),
        ("1986", "Backpropagation", "Rumelhart trained hidden layers cleanly.", GREEN_NODE, LIGHT_GREEN_BG),
        ("2012", "AlexNet (Deep CNN)", "GPUs + ReLU crushed image error rates.", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("2017+", "Transformers & LLMs", "Attention powers modern ChatGPT & Gemini.", AMBER_NODE, LIGHT_AMBER_BG),
    ]
    for mi, (yr, mt, md, mc, mf) in enumerate(milestones):
        col = mi % 3; row = mi // 3
        mx = 0.55 + col * 4.18; my = 1.42 + row * 2.75
        add_card(sl, mx, my, 3.88, 2.48, fill=mf, border=mc, border_pt=1.5)
        badge = add_card(sl, mx + 0.16, my + 0.18, 1.15, 0.42, fill=mc, border=None, radius=0.45)
        add_text_box(sl, mx + 0.16, my + 0.18, 1.15, 0.42, [(yr, 16.5, True, WHITE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE, margin_in=0.01)
        add_text_box(sl, mx + 0.16, my + 0.72, 3.56, 1.62, [(mt, 19.5, True, mc, 8), (md, 17.0, False, CHARCOAL, 0)])
    add_notes(sl, "Give students the big 1943-to-2017 storyline so they see why Perceptrons, XOR, MLP hidden layers and ReLU fit together.")

    # Slide 7
    sl = next_slide("Biological Neuron Model: Main Parts", "PART A: LECTURE 1 – NEURONS")
    add_framed_picture(sl, os.path.join(media_dir, "s08_3.png"), 0.55, 1.38, 6.20, 5.42, fill=WHITE, border=TEAL, caption="Anatomy of a Human Nerve Cell (Biological Neuron)")
    add_card(sl, 6.95, 1.38, 5.83, 5.42, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.4)
    add_text_box(sl, 7.18, 1.50, 5.38, 0.44, [("Five Essential Parts to Remember:", 20.5, True, NAVY, 0)])
    add_bullet_list(sl, 7.15, 2.04, 5.45, 4.65, [
        ("Dendrites: ", "Tiny branches that receive signals from other neurons."),
        ("Cell Body (Soma): ", "Collects and adds up all incoming signals."),
        ("Axon: ", "Long cable carrying the electrical pulse outward."),
        ("Axon Terminals: ", "End branches ready to pass the message onward."),
        ("Synapse: ", "Tiny gap between neurons where strength adjusts!"),
    ], size_pt=18.2, space_after=14)
    add_notes(sl, "Point out each part on the anatomy picture. Students need these 5 names clearly for 5-mark exam diagrams.")

    # Slide 8
    sl = next_slide("Real-Life Story: Touching a Hot Cup of Tea", "PART A: LECTURE 1 – NEURONS")
    add_text_box(sl, 0.55, 1.30, 12.23, 0.42, [("How Millions of Biological Neurons Protect Your Hand in 0.1 Seconds:", 19.5, True, TEAL, 0)])
    tea_steps = [
        ("Step 1 • Skin Sensors", "You accidentally touch a super hot tea cup.", NAVY, LIGHT_BLUE_BG),
        ("Step 2 • Dendrites", "Nerve dendrites immediately pick up the heat warning.", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("Step 3 • Soma Adds Up", "The cell body checks: 'Is the heat above my safety limit?'", AMBER_NODE, LIGHT_AMBER_BG),
        ("Step 4 • Axon Sends Pulse", "A fast electrical impulse races down the axon cable.", TEAL, LIGHT_TEAL_BG),
        ("Step 5 • Synapse Passes", "Signal crosses the synapse into muscle neurons.", GREEN_NODE, LIGHT_GREEN_BG),
        ("Step 6 • Quick Action!", "Your muscles contract and pull your hand back safely!", GREEN_NODE, LIGHT_GREEN_BG),
    ]
    for si, (st, sb, sc, sf) in enumerate(tea_steps):
        col = si % 3; row = si // 3
        sx = 0.55 + col * 4.18; sy = 1.85 + row * 2.55
        add_card(sl, sx, sy, 3.88, 2.30, fill=sf, border=sc, border_pt=1.5)
        add_text_box(sl, sx + 0.16, sy + 0.18, 3.56, 1.96, [(st, 19.0, True, sc, 10), (sb, 17.5, False, CHARCOAL, 0)])
    add_notes(sl, "Walk through the hot tea cup reflex example from SEML4221. Every student instantly remembers what dendrites, soma, axon and synapse do.")

    # Slide 9
    sl = next_slide("How Does a Biological Neuron Fire? (All-or-Nothing)", "PART A: LECTURE 1 – NEURONS")
    add_card(sl, 0.55, 1.40, 5.95, 3.70, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.78, 1.54, 5.50, 0.42, [("How Firing Works Step-by-Step:", 20.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.75, 2.05, 5.55, 2.95, [
        "Neuron collects positive (excite) and negative (inhibit) inputs.",
        "If total score crosses the Threshold → Neuron FIRES!",
        "If score stays below threshold → Stays silent.",
        "All-or-Nothing Rule: It either fires 100% or stays quiet — never 'half-fires'!",
    ], size_pt=18.2, space_after=11)

    add_card(sl, 6.75, 1.40, 6.03, 3.70, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 6.98, 1.54, 5.58, 0.42, [("Real-Life Example: Class WhatsApp Group", 20.5, True, TEAL, 0)])
    add_text_box(sl, 6.98, 2.08, 5.58, 2.90, [
        ("Think of your class WhatsApp group!", 19.0, True, NAVY, 10),
        ("Casual memes or 'good morning' messages don't cross your importance threshold → You stay quiet (Output = 0).", 18.0, False, CHARCOAL, 12),
        ("Suddenly someone posts: 'Tomorrow's exam is postponed!' → Crosses threshold → You reply right away! (Output = 1)", 18.0, True, GREEN_NODE, 0),
    ])

    add_real_life_banner(sl, "Exam Key Point: All-or-Nothing Principle",
        "Just like a light bulb (ON / OFF) or a WhatsApp reply, a biological neuron gives a full spike once threshold is reached — inspiring the Step activation function!",
        top=5.32, h=1.45, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Highlight the 'All-or-Nothing' note from SEML4221 Slide 9 using the relatable WhatsApp group analogy.")

    # Slide 10
    sl = next_slide("From Biology to Mathematics: Visual Bridge", "PART A: LECTURE 1 – NEURONS")
    add_framed_picture(sl, svgs["b2m"], 0.55, 1.40, 12.23, 3.82, fill=WHITE, border=NAVY)
    add_card(sl, 0.55, 5.42, 12.23, 1.35, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.4)
    add_text_box(sl, 0.80, 5.54, 11.75, 1.12, [
        ("Why This Mapping Is Easy to Remember:", 19.0, True, TEAL, 6),
        ("Nature wires Dendrites → Synapse → Soma → Axon. Engineers simply write them as Numbers: Inputs (x) → Weights (w) → Sum + Bias (Σ + b) → Activation f(z)!", 18.0, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)
    add_notes(sl, "Let students look calmly at the 4-box flow: every biological structure directly matches one math variable.")

    # Slide 11
    sl = next_slide("Remember These 5 Key Symbols", "PART A: LECTURE 1 – NEURONS")
    syms = [
        ("x", "Inputs", "The numbers / clues coming into the neuron.", "Example: Study hours, Exam marks", NAVY, LIGHT_BLUE_BG),
        ("w", "Weights", "How important each input is.", "Big weight = strong influence", TEAL, LIGHT_TEAL_BG),
        ("b", "Bias", "Extra nudge added to shift threshold.", "Controls how easily neuron fires", AMBER_NODE, LIGHT_AMBER_BG),
        ("f", "Activation", "Rule that turns total score z into output.", "Step, Sigmoid, ReLU, etc.", GREEN_NODE, LIGHT_GREEN_BG),
        ("y", "Output", "Final prediction produced by the neuron.", "Example: 1 (Pass) or 0 (Fail)", ACCENT_BLUE, LIGHT_BLUE_BG),
    ]
    for si, (sym, sname, sdesc, sex, sc, sf) in enumerate(syms):
        sx = 0.55 + si * 2.48
        add_card(sl, sx, 1.45, 2.30, 5.30, fill=sf, border=sc, border_pt=1.5)
        add_circle_node(sl, sx + 1.15, 2.22, 0.52, sym, fill=sc, border=WHITE, tcol=WHITE, fpt=28.0)
        add_text_box(sl, sx + 0.12, 2.95, 2.06, 2.45, [
            (sname, 20.5, True, sc, 10),
            (sdesc, 16.5, False, CHARCOAL, 12),
            (sex, 14.5, True, MUTED, 0),
        ], align=PP_ALIGN.CENTER)
    add_notes(sl, "Pause here for 30 seconds so every student memorizes x, w, b, f and y before seeing equations.")

    # Slide 12
    sl = next_slide("McCulloch–Pitts Neuron (1943): The Very First Model", "PART A: LECTURE 1 – NEURONS")
    add_framed_picture(sl, svgs["mp"], 0.55, 1.40, 7.10, 4.15, fill=WHITE, border=NAVY)
    add_card(sl, 7.85, 1.40, 4.93, 4.15, fill=LIGHT_BLUE_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 8.05, 1.54, 4.53, 0.44, [("Simple Rules (1943):", 20.5, True, NAVY, 0)])
    add_bullet_list(sl, 8.02, 2.06, 4.60, 3.35, [
        ("Binary Only: ", "Accepts only 0 or 1."),
        ("Fixed Threshold θ: ", "You must choose θ yourself."),
        ("Firing Rule: ", "y = 1 if Sum ≥ θ, else 0."),
        ("Zero Learning: ", "Weights are fixed; cannot learn from data!"),
    ], size_pt=18.0, space_after=12)
    add_real_life_banner(sl, "Real-Life Analogy: Entering a Locked Room With 2 Keys",
        "AND Gate (θ = 2): Needs BOTH Manager Key (x₁=1) AND Guard Key (x₂=1) to open the bank vault!   |   OR Gate (θ = 1): Needs EITHER door bell (x₁=1) OR phone ring (x₂=1) to wake you up!",
        top=5.72, h=1.12, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Explain McCulloch-Pitts simply: it acts like a fixed hardware logic switch with threshold θ.")

    # Slide 13
    sl = next_slide("McCulloch–Pitts: Logic Gates & Limitations", "PART A: LECTURE 1 – NEURONS")
    add_styled_table(sl, [
        ["Logic Gate", "Formula S", "Threshold θ", "Real-Life Meaning"],
        ["AND", "x₁ + x₂", "θ = 2", "Fires (1) only when BOTH inputs are 1"],
        ["OR", "x₁ + x₂", "θ = 1", "Fires (1) when AT LEAST ONE input is 1"],
        ["NOT", "−x₁", "θ = 0", "Flips the input: 0 becomes 1, 1 becomes 0"],
    ], 0.55, 1.42, 6.25, 3.65, [1.20, 1.15, 1.25, 2.65], 15.5, NAVY, {0, 2})

    add_card(sl, 7.05, 1.42, 5.73, 3.65, fill=LIGHT_RED_BG, border=RED_ACCENT, border_pt=1.5)
    add_text_box(sl, 7.25, 1.54, 5.33, 0.42, [("4 Limitations of 1943 M–P Model:", 20.0, True, RED_ACCENT, 0)])
    add_bullet_list(sl, 7.22, 2.05, 5.40, 2.90, [
        "Only handles binary 0/1 (no decimals like 0.7).",
        "Treats all inputs equally in its basic form.",
        "Threshold θ has to be set manually by hand.",
        "Cannot learn weights automatically from examples.",
    ], size_pt=17.5, space_after=10)

    add_real_life_banner(sl, "Why We Moved Forward:",
        "Real life has grey areas (like 78% marks or ₹45,000 salary) and needs different importances (weights) learned automatically — leading directly to the Artificial Neuron & Perceptron!",
        top=5.28, h=1.45, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Contrast how simple M-P logic gates work with why real ML problems needed trainable weights and decimal numbers.")

    # Slide 14
    sl = next_slide("The Artificial Neuron Model (Building Block of AI)", "PART A: LECTURE 1 – NEURONS")
    add_framed_picture(sl, os.path.join(media_dir, "s15_2.jpg"), 0.55, 1.40, 6.50, 5.40, fill=WHITE, border=NAVY, caption="Artificial Neuron: Inputs × Weights + Bias → Activation")
    add_card(sl, 7.28, 1.40, 5.50, 2.25, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.50, 1.52, 5.06, 2.00, [
        ("Two Easy Equations:", 20.5, True, NAVY, 8),
        ("1. Weighted Sum:   z = w₁x₁ + w₂x₂ + w₃x₃ + b", 19.0, True, TEAL, 10),
        ("2. Activation Output:   y = f(z)", 19.0, True, GREEN_NODE, 0),
    ])
    add_card(sl, 7.28, 3.82, 5.50, 2.98, fill=LIGHT_GREY_BG, border=BORDER_GREY, border_pt=1.2)
    add_text_box(sl, 7.50, 3.94, 5.06, 0.40, [("How It Works in 3 Steps:", 19.5, True, NAVY, 0)])
    add_bullet_list(sl, 7.45, 4.42, 5.15, 2.25, [
        "Multiply each input by its weight (importance).",
        "Add them all together and add the Bias b.",
        "Pass z into activation f(z) to decide output y!",
    ], size_pt=17.5, space_after=10)
    add_notes(sl, "Point clearly to the 3 steps: multiply, add bias, activate. Every modern neural network layer uses this exact unit thousands of times.")

    # Slide 15
    sl = next_slide("Biological Neuron vs Artificial Neuron", "PART A: LECTURE 1 – NEURONS")
    add_styled_table(sl, [
        ["Aspect", "Biological Neuron (Human Brain)", "Artificial Neuron (Computer Model)"],
        ["Speed", "Slower (milliseconds ~ 10⁻³ s)", "Super fast (nanoseconds ~ 10⁻⁹ s)"],
        ["Signal Type", "Electro-chemical nerve impulses", "Real / floating-point numbers"],
        ["Input Receiver", "Dendrites receive neighbor signals", "Input vector x = [x₁, x₂, …, xₙ]"],
        ["Memory / Importance", "Synapse strength changes slowly", "Trainable weights (w) & bias (b)"],
        ["Decision Trigger", "Cell body crosses firing threshold", "z = w·x + b passed through f(z)"],
        ["Learning Mechanism", "Hebbian / biological plasticity", "Error updates & Backpropagation"],
    ], 0.55, 1.42, 12.23, 5.38, [2.45, 4.89, 4.89], 16.5, NAVY)
    add_notes(sl, "Great 5-mark exam comparison table! Notice computers are faster per operation, while the brain wins on massive parallel energy efficiency.")

    # Slide 16
    sl = next_slide("Real-Life Analogy: Attending a College Fest?", "PART A: LECTURE 1 – NEURONS")
    add_card(sl, 0.55, 1.40, 12.23, 1.38, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.4)
    add_text_box(sl, 0.80, 1.52, 11.75, 1.15, [
        ("How Your Brain Acts Like a Neuron Every Day:", 20.5, True, NAVY, 6),
        ("Suppose you are deciding whether to attend today's College Tech Fest. You don't weigh every factor equally!", 18.5, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)
    factors = [
        ("x₁ = Your Interest", "Weight w₁ = +5", "You love coding & robotics!", GREEN_NODE, LIGHT_GREEN_BG),
        ("x₂ = Best Friends Going", "Weight w₂ = +4", "Fun is much better with friends!", TEAL, LIGHT_TEAL_BG),
        ("x₃ = Upcoming Exam", "Weight w₃ = −6", "Negative weight pulls you back!", RED_ACCENT, LIGHT_RED_BG),
        ("b = Your Mood Bias", "b = −2", "Lazy day needs extra excitement!", AMBER_NODE, LIGHT_AMBER_BG),
    ]
    for fi, (ft, fw, fd, fc, ff) in enumerate(factors):
        fx = 0.55 + fi * 3.12
        add_card(sl, fx, 3.00, 2.88, 2.35, fill=ff, border=fc, border_pt=1.4)
        add_text_box(sl, fx + 0.14, 3.16, 2.60, 2.05, [(ft, 18.0, True, fc, 8), (fw, 20.0, True, NAVY, 8), (fd, 16.0, False, CHARCOAL, 0)])
    add_real_life_banner(sl, "The Final Neuron Decision:",
        "Add them up: z = w₁x₁ + w₂x₂ + w₃x₃ + b.  If z ≥ 0 → Grab your bag and go to the fest!  If z < 0 → Stay home and study!",
        top=5.55, h=1.22, fill=LIGHT_GREY_BG, border=NAVY)
    add_notes(sl, "Students love the College Fest example from SEML4221 Slide 17 — it makes positive weights, negative weights and bias instantly click.")

    # Slide 17
    sl = next_slide("Worked Example: Should I Go to a Cricket Match?", "PART A: LECTURE 1 – NEURONS")
    add_card(sl, 0.55, 1.40, 5.55, 2.40, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.78, 1.52, 5.10, 0.42, [("Your Question & Factors (Bias b = −3):", 19.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.75, 2.00, 5.15, 1.70, [
        ("Weather Good (x₁ = 1): ", "Weight w₁ = +2"),
        ("Friends Going (x₂ = 1): ", "Weight w₂ = +2"),
        ("Exam Tomorrow? (x₃ = 0): ", "Weight w₃ = +1  (0 = No!)"),
    ], size_pt=17.5, space_after=8)

    add_card(sl, 0.55, 3.98, 5.55, 2.82, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.5)
    add_text_box(sl, 0.78, 4.10, 5.10, 2.55, [
        ("Step-by-Step Math:", 19.5, True, GREEN_NODE, 8),
        ("z = (2 × 1) + (2 × 1) + (1 × 0) + (−3)", 18.5, True, NAVY, 8),
        ("z = 2 + 2 + 0 − 3  =  +1", 21.0, True, TEAL, 8),
        ("Since z = +1 ≥ 0  →  Output y = 1  (Go Watch! 🏏)", 18.5, True, GREEN_NODE, 0),
    ])

    add_card(sl, 6.35, 1.40, 6.43, 5.40, fill=LIGHT_GREY_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 6.58, 1.52, 6.00, 0.44, [("What If Conditions Change? Try 3 Cases!", 19.5, True, TEAL, 0)])
    add_styled_table(sl, [
        ["Weather x₁", "Friends x₂", "Exam Clear x₃", "Score z", "Decision y"],
        ["1 (Sunny)", "1 (Yes)", "0 (Busy)", "2+2+0−3 = +1", "1 (GO!)"],
        ["0 (Rainy)", "1 (Yes)", "0 (Busy)", "0+2+0−3 = −1", "0 (Stay Home)"],
        ["1 (Sunny)", "0 (Alone)", "1 (Free)", "2+0+1−3 = 0", "1 (GO!)"],
    ], 6.58, 2.10, 5.98, 2.75, [1.22, 1.15, 1.25, 1.30, 1.06], 14.5, NAVY, {0,1,2,3,4})
    add_text_box(sl, 6.58, 5.05, 5.98, 1.55, [
        ("Notice How Weights Decide Priority:", 18.0, True, NAVY, 6),
        ("If it rains (x₁ = 0) and you have an exam, only friends aren't enough (+2 − 3 = −1 < 0), so the neuron says Stay Home!", 17.0, False, CHARCOAL, 0),
    ])
    add_notes(sl, "Walk slowly through Case 1 (+1 >= 0 -> Go) vs Case 2 (-1 < 0 -> Stay Home). Every student can do this math by hand.")

    # Slide 18
    sl = next_slide("Why Do We Need a Bias (b)?", "PART A: LECTURE 1 – NEURONS")
    add_framed_picture(sl, svgs["bias"], 0.55, 1.40, 6.10, 3.85, fill=WHITE, border=NAVY, caption="Without Bias: Stuck at (0,0)  |  With Bias: Shifts Freely!")
    add_card(sl, 6.85, 1.40, 5.93, 3.85, fill=LIGHT_BLUE_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.08, 1.52, 5.48, 0.44, [("Think of Bias Like 'c' in y = mx + c :", 20.0, True, NAVY, 0)])
    add_bullet_list(sl, 7.05, 2.06, 5.55, 3.05, [
        "If b = 0, the line is forced through origin (0, 0).",
        "Changing b shifts the whole line left, right, up or down!",
        "Note: Bias = −Threshold  (b = −θ).",
        "Even if all inputs x = 0, bias lets output start at f(b).",
    ], size_pt=18.2, space_after=11)
    add_real_life_banner(sl, "Real-Life Example: Pass Cutoff in Exams",
        "Imagine Quiz Weight = 1. A lenient teacher sets high bias (low cutoff: even 20 marks passes!). A strict professor sets negative bias b = −40 (need 40+ marks to cross z ≥ 0 and pass!).",
        top=5.42, h=1.35, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Use the y = mx + c analogy from SEML4221 Slide 20 plus the lenient vs strict passing cutoff story.")

    # =========================================================================
    # PART B: LECTURE 2 - LEARNING PARADIGMS & ARCHITECTURES (Slides 19-26)
    # =========================================================================
    # Slide 19
    sl = next_slide("Three Ways a Machine Can Learn", "PART B: LECTURE 2 – LEARNING", mark="PartB")
    p_cards = [
        ("1. Supervised Learning", "Learning WITH Answers", "Teacher gives examples + correct labels (e.g., Cat / Dog, Marks → Grade).", LIGHT_BLUE_BG, NAVY),
        ("2. Unsupervised Learning", "Learning WITHOUT Answers", "No labels given! Model discovers hidden groups or similar clusters itself.", LIGHT_TEAL_BG, TEAL),
        ("3. Reinforcement Learning", "Learning by Trial & Reward", "An Agent tries actions, earns rewards (+) or penalties (−), and improves!", LIGHT_AMBER_BG, AMBER_NODE),
    ]
    for pi, (pt, psub, pdesc, pf, pc) in enumerate(p_cards):
        px = 0.55 + pi * 4.18
        add_card(sl, px, 1.45, 3.88, 3.90, fill=pf, border=pc, border_pt=1.6)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(px), Inches(1.45), Inches(3.88), Inches(0.14)); bar.fill.solid(); bar.fill.fore_color.rgb = pc; no_border(bar)
        add_text_box(sl, px + 0.20, 1.78, 3.48, 3.30, [
            (pt, 22.0, True, pc, 8),
            (psub, 18.0, True, NAVY, 16),
            (pdesc, 18.0, False, CHARCOAL, 0),
        ])
    add_real_life_banner(sl, "Easy School Memory Trick:",
        "Supervised = Studying with an Answer Key   |   Unsupervised = Sorting Mixed Books by Topic Yourself   |   Reinforcement = Learning Cycling (Stay up = Fun, Fall = Pain!)",
        top=5.58, h=1.20, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Keep this slide clean and visual: all 3 learning paradigms side by side with an unforgettable school analogy.")

    # Slide 20
    sl = next_slide("Supervised Learning (Learning With Answers)", "PART B: LECTURE 2 – LEARNING")
    add_framed_picture(sl, os.path.join(media_dir, "s23_3.jpg"), 0.55, 1.40, 6.20, 3.90, fill=WHITE, border=NAVY, caption="Compare Prediction With True Label → Reduce Error!")
    add_card(sl, 6.95, 1.40, 5.83, 3.90, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 7.18, 1.54, 5.38, 0.44, [("How Training Works:", 20.5, True, NAVY, 0)])
    add_bullet_list(sl, 7.15, 2.08, 5.45, 3.10, [
        "Input + true answer (label) are both given.",
        "Network guesses an output prediction ŷ.",
        "Error = True Label − Prediction.",
        "Weights adjust to shrink the error next time!",
    ], size_pt=18.5, space_after=12)
    add_real_life_banner(sl, "2 Classic Real-Life Examples:",
        "1. Email Spam Filter: Trained on millions of emails already marked 'Spam' or 'Not Spam'.   |   2. House Price Prediction: Trained on past houses' size, area & actual sale price.",
        top=5.50, h=1.28, fill=LIGHT_TEAL_BG, border=TEAL)
    add_notes(sl, "Use SEML4221 Slide 23 diagram and real-life Gmail + House Price examples.")

    # Slide 21
    sl = next_slide("Two Supervised Tasks: Classification vs Regression", "PART B: LECTURE 2 – LEARNING")
    add_card(sl, 0.55, 1.45, 5.95, 4.05, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.6)
    add_text_box(sl, 0.80, 1.62, 5.45, 0.50, [("1. Classification  (Pick a Category!)", 22.0, True, NAVY, 0)])
    add_bullet_list(sl, 0.78, 2.22, 5.50, 3.15, [
        ("Output Type: ", "Discrete labels / classes."),
        ("Real Life 1: ", "Spam vs Genuine Email (2 classes)."),
        ("Real Life 2: ", "Cat vs Dog vs Bird photo (3 classes)."),
        ("Real Life 3: ", "Disease Present vs Healthy X-ray."),
    ], size_pt=18.5, space_after=13)

    add_card(sl, 6.83, 1.45, 5.95, 4.05, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.6)
    add_text_box(sl, 7.08, 1.62, 5.45, 0.50, [("2. Regression  (Predict a Number!)", 22.0, True, TEAL, 0)])
    add_bullet_list(sl, 7.05, 2.22, 5.50, 3.15, [
        ("Output Type: ", "Continuous decimal number."),
        ("Real Life 1: ", "Tomorrow's temperature (31.5 °C)."),
        ("Real Life 2: ", "House sale price (₹ 52.4 Lakhs)."),
        ("Real Life 3: ", "Predicting student's exact exam score."),
    ], size_pt=18.5, space_after=13)

    add_real_life_banner(sl, "Quick Rule of Thumb:",
        "Asking 'Which group is it in?' → Classification!   |   Asking 'How much / How many?' → Regression!",
        top=5.68, h=1.10, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Make the classification vs regression difference crystal clear in 15 seconds.")

    # Slide 22
    sl = next_slide("Unsupervised Learning (Learning Without Answers)", "PART B: LECTURE 2 – LEARNING")
    add_framed_picture(sl, os.path.join(media_dir, "s24_3.jpg"), 0.55, 1.40, 6.20, 3.90, fill=WHITE, border=TEAL, caption="Groups Similar Inputs Automatically (Clustering)")
    add_card(sl, 6.95, 1.40, 5.83, 3.90, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.18, 1.54, 5.38, 0.44, [("How It Works Without Labels:", 20.5, True, TEAL, 0)])
    add_bullet_list(sl, 7.15, 2.08, 5.45, 3.10, [
        "Only raw data is given — NO answer labels!",
        "Clustering: Finds natural groups of similar items.",
        "Dimensionality Reduction: Shrinks noisy features.",
        "Goal: Discover hidden structure in data.",
    ], size_pt=18.5, space_after=12)
    add_real_life_banner(sl, "Real-Life Examples:",
        "1. Amazon 'Frequently Bought Together' (Bread + Butter + Jam).   |   2. Netflix / Spotify grouping viewers with similar movie tastes.   |   3. Grouping bank shoppers by spending habits.",
        top=5.50, h=1.28, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Highlight Amazon basket grouping and Netflix recommendations so students immediately understand clustering.")

    # Slide 23
    sl = next_slide("Reinforcement Learning (Learning From Rewards)", "PART B: LECTURE 2 – LEARNING")
    add_framed_picture(sl, os.path.join(media_dir, "s25_3.jpg"), 0.55, 1.40, 6.20, 3.90, fill=WHITE, border=AMBER_NODE, caption="Agent → Action → Environment → Reward / Penalty Loop")
    add_card(sl, 6.95, 1.40, 5.83, 3.90, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 7.18, 1.54, 5.38, 0.44, [("5 Words Inside Every RL System:", 20.5, True, AMBER_NODE, 0)])
    add_bullet_list(sl, 7.15, 2.08, 5.45, 3.10, [
        ("Agent: ", "The learner making choices (Robot / AI)."),
        ("Environment: ", "The world it acts inside (Game / Road)."),
        ("Action: ", "Move made right now (Turn left / Brake)."),
        ("Reward (+ / −): ", "Feedback score guiding better long-term play!"),
    ], size_pt=18.0, space_after=12)
    add_real_life_banner(sl, "Real-Life Examples:",
        "1. Training a Puppy (Sit → Treat +1, Bite shoe → No! −1).   |   2. Smart Traffic Lights reducing road jams.   |   3. Self-Driving Cars & Chess/Go Game AI.",
        top=5.50, h=1.28, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Explain Agent, Environment, Action and Reward using training a pet or playing Mario.")

    # Slide 24
    sl = next_slide("Comparison of All Three Learning Paradigms", "PART B: LECTURE 2 – LEARNING")
    add_styled_table(sl, [
        ["Feature", "Supervised Learning", "Unsupervised Learning", "Reinforcement Learning"],
        ["Labels Needed?", "Yes (Inputs + Answers)", "No (Inputs Only)", "No static labels (Rewards)"],
        ["Main Goal", "Predict exact output", "Discover hidden groups", "Maximize total reward"],
        ["Error / Feedback", "Target − Predicted Error", "Similarity / Distance", "Reward (+) or Penalty (−)"],
        ["Common Tasks", "Classification & Regression", "Clustering & Compression", "Control & Game Playing"],
        ["Real-Life Example", "Gmail Spam, House Price", "Netflix Movie Grouping", "Self-Driving Car, Traffic AI"],
    ], 0.55, 1.45, 12.23, 4.15, [2.35, 3.30, 3.29, 3.29], 15.8, NAVY)
    add_real_life_banner(sl, "5-Mark Exam Golden Tip:",
        "Supervised = Teacher gives answers  |  Unsupervised = Find patterns alone  |  Reinforcement = Learn from trial, reward & penalty!",
        top=5.80, h=1.00, fill=LIGHT_BLUE_BG, border=ACCENT_BLUE)
    add_notes(sl, "Standard 5-mark comparison table covering every angle cleanly.")

    # Slide 25
    sl = next_slide("Neural Network Architectures: How Neurons Wire", "PART B: LECTURE 2 – LEARNING")
    add_framed_picture(sl, svgs["arch"], 0.55, 1.40, 12.23, 3.65, fill=WHITE, border=NAVY)
    arch_notes = [
        ("Single-Layer Use", "Fast linear yes/no filter (e.g., pass/fail boundary).", NAVY, LIGHT_BLUE_BG),
        ("Multilayer (MLP) Use", "Tabular data, disease risk, non-linear XOR curves.", TEAL, LIGHT_TEAL_BG),
        ("Recurrent (RNN) Use", "Next-word prediction, stock series, speech translation.", AMBER_NODE, LIGHT_AMBER_BG),
    ]
    for ai, (at, ab, ac, af) in enumerate(arch_notes):
        ax = 0.55 + ai * 4.18
        add_card(sl, ax, 5.25, 3.88, 1.55, fill=af, border=ac, border_pt=1.4)
        add_text_box(sl, ax + 0.14, 5.38, 3.60, 1.30, [(at, 18.0, True, ac, 6), (ab, 16.5, False, CHARCOAL, 0)])
    add_notes(sl, "Explain wiring direction: Feedforward goes strictly left-to-right; Recurrent loops past memory back into itself.")

    # Slide 26
    sl = next_slide("Deep vs Shallow Networks & Quick Check", "PART B: LECTURE 2 – LEARNING")
    add_card(sl, 0.55, 1.42, 5.95, 2.55, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.78, 1.54, 5.50, 2.30, [
        ("Shallow vs Deep Networks:", 20.0, True, NAVY, 8),
        ("• Shallow NN: 1 hidden layer — good for simple tables.", 17.5, False, CHARCOAL, 8),
        ("• Deep NN (Deep Learning): Many hidden layers — learns images, voice & text step-by-step!", 17.5, False, CHARCOAL, 0),
    ])
    add_card(sl, 0.55, 4.15, 5.95, 2.62, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 0.78, 4.26, 5.50, 2.40, [
        ("Real-Life Analogy: Factory Assembly Line", 19.5, True, AMBER_NODE, 8),
        ("Building a car needs stages: Sheet metal → Doors → Painting → Assembly! Deep networks work the same way on pixels & words.", 17.5, False, CHARCOAL, 0),
    ])
    add_card(sl, 6.75, 1.42, 6.03, 5.35, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 6.98, 1.54, 5.58, 0.44, [("Quick Check (Lectures 1 & 2):", 20.5, True, TEAL, 0)])
    add_bullet_list(sl, 6.95, 2.08, 5.65, 4.55, [
        ("Q1: ", "What does Synapse match in math? → Weight (w)!"),
        ("Q2: ", "Which model couldn't learn weights? → McCulloch–Pitts (1943)."),
        ("Q3: ", "Predicting House Price = ? → Supervised Regression."),
        ("Q4: ", "Grouping mall shoppers without labels = ? → Unsupervised Clustering."),
        ("Q5: ", "Which network has a memory loop? → Recurrent Neural Network (RNN)."),
    ], size_pt=17.5, space_after=12)
    add_notes(sl, "Pause for quick oral Q&A before moving to Rosenblatt's Perceptron.")

    # =========================================================================
    # PART C: LECTURE 3 - ROSENBLATT'S PERCEPTRON & XOR (Slides 27-36)
    # =========================================================================
    # Slide 27
    sl = next_slide("What Is Rosenblatt's Perceptron (1958)?", "PART C: LECTURE 3 – PERCEPTRON", mark="PartC")
    add_card(sl, 0.55, 1.42, 6.35, 3.65, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.78, 1.56, 5.90, 0.44, [("The Simplest Learning Neural Network:", 20.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.75, 2.10, 5.95, 2.85, [
        "Invented by Frank Rosenblatt in 1958.",
        "Consists of just ONE trainable artificial neuron.",
        "Takes real numbers and learns weights from data!",
        "Binary Classifier: Splits everything into 0 (No) or 1 (Yes).",
    ], size_pt=18.2, space_after=11)

    add_card(sl, 7.15, 1.42, 5.63, 3.65, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 7.38, 1.56, 5.18, 0.44, [("Fun Fact: It Started as Hardware!", 20.5, True, TEAL, 0)])
    add_bullet_list(sl, 7.35, 2.10, 5.25, 2.85, [
        "Mark I Perceptron (1958) was a real physical machine.",
        "Used a 20×20 grid of 400 light sensors as input.",
        "Electric motors turned dial knobs to adjust weights!",
        "Could learn to tell simple shapes apart on its own.",
    ], size_pt=18.2, space_after=11)

    add_real_life_banner(sl, "Real-Life Example: Bank Loan Yes/No Check",
        "Inputs: Monthly Salary (x₁) & Credit Score (x₂). If weighted score crosses threshold (z ≥ 0) → Output ŷ = 1 (Loan Approved!). Else → ŷ = 0 (Rejected).",
        top=5.30, h=1.42, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Students enjoy hearing that the 1958 Perceptron used literal electric motors to twist weight potentiometers.")

    # Slide 28
    sl = next_slide("Perceptron Prediction Rule (Just 3 Easy Steps)", "PART C: LECTURE 3 – PERCEPTRON")
    add_card(sl, 1.05, 1.45, 11.23, 1.35, fill=NAVY, border=TEAL, border_pt=1.8)
    add_text_box(sl, 1.25, 1.55, 10.83, 1.15, [
        ("Prediction Formula:    ŷ = 1  if  (w·x + b) ≥ 0,    otherwise   ŷ = 0", 24.5, True, WHITE, 4),
        ("Where w·x + b = w₁x₁ + w₂x₂ + … + wₙxₙ + b", 18.0, False, RGBColor(186, 230, 253), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    step3 = [
        ("Step 1: Multiply & Add", "Multiply each input by its weight, add together + add bias b to get z.", LIGHT_BLUE_BG, NAVY),
        ("Step 2: Check Sign of z", "Ask one simple question: Is score z positive/zero (≥ 0) or negative (< 0)?", LIGHT_TEAL_BG, TEAL),
        ("Step 3: Output 0 or 1", "If z ≥ 0 → Predict ŷ = 1 (Yes). If z < 0 → Predict ŷ = 0 (No).", LIGHT_GREEN_BG, GREEN_NODE),
    ]
    for si, (st, sb, sf, sc) in enumerate(step3):
        sx = 0.55 + si * 4.18
        add_card(sl, sx, 3.12, 3.88, 2.35, fill=sf, border=sc, border_pt=1.5)
        add_text_box(sl, sx + 0.18, 3.30, 3.52, 2.00, [(st, 20.5, True, sc, 10), (sb, 18.0, False, CHARCOAL, 0)])

    add_real_life_banner(sl, "Quick Mental Check:",
        "Suppose z = 0.0 → Does it output 0 or 1?   Answer: 1! Because the rule uses greater-than-OR-equal (z ≥ 0).",
        top=5.68, h=1.08, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Keep the math super gentle: 3 clear steps and remind students that exact z = 0 outputs 1.")

    # Slide 29
    sl = next_slide("What Is a Decision Boundary?", "PART C: LECTURE 3 – PERCEPTRON")
    add_framed_picture(sl, svgs["db"], 0.55, 1.40, 5.90, 4.00, fill=WHITE, border=NAVY, caption="Straight Line: w₁x₁ + w₂x₂ + b = 0")
    add_card(sl, 6.65, 1.40, 6.13, 4.00, fill=LIGHT_BLUE_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 6.88, 1.54, 5.68, 0.44, [("Geometry Made Simple:", 20.5, True, NAVY, 0)])
    add_bullet_list(sl, 6.85, 2.08, 5.75, 3.20, [
        "A decision boundary splits Class 1 points from Class 0 points.",
        ("2 Inputs (x₁, x₂): ", "It is a straight LINE."),
        ("3 Inputs: ", "It becomes a flat PLANE (like paper)."),
        ("More Inputs: ", "Called a HYPERPLANE."),
        "Learning simply rotates and slides this line!",
    ], size_pt=18.2, space_after=11)
    add_real_life_banner(sl, "Real-Life Visualization: Fence Between Two Farms",
        "Imagine red apples on one side of a field and green pears on the other. Training a perceptron means moving a straight wooden fence until every fruit is on its right side!",
        top=5.58, h=1.20, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Use the wooden fence visual to make Decision Boundary feel natural even for non-math lovers.")

    # Slide 30
    sl = next_slide("Perceptron Learning Rule (How It Fixes Mistakes)", "PART C: LECTURE 3 – PERCEPTRON")
    steps4 = [
        ("1. Predict ŷ", "Compute current guess ŷ = step(w·x + b).", LIGHT_BLUE_BG, NAVY),
        ("2. Find Error e", "e = Target (t) − Predicted (ŷ). Either 0, +1, or −1.", LIGHT_TEAL_BG, TEAL),
        ("3. Update Weights", "If e ≠ 0:  wᵢ ← wᵢ + η · e · xᵢ   and   b ← b + η · e", LIGHT_AMBER_BG, AMBER_NODE),
        ("4. If e = 0?", "Prediction was RIGHT! Do nothing — keep weights unchanged.", LIGHT_GREEN_BG, GREEN_NODE),
    ]
    for si, (st, sb, sf, sc) in enumerate(steps4):
        col = si % 2; row = si // 2
        sx = 0.55 + col * 6.22; sy = 1.42 + row * 1.92
        add_card(sl, sx, sy, 6.00, 1.72, fill=sf, border=sc, border_pt=1.5)
        add_text_box(sl, sx + 0.22, sy + 0.16, 5.56, 1.40, [(st, 20.5, True, sc, 6), (sb, 18.2, False, CHARCOAL, 0)])

    add_card(sl, 0.55, 5.32, 12.23, 1.48, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.4)
    add_text_box(sl, 0.80, 5.44, 11.75, 1.25, [
        ("Meaning of η (Learning Rate): How Big Is Each Step?", 19.5, True, NAVY, 6),
        ("Like tuning a guitar string: too small η = takes forever; too big η = jumps past the right note. Common value: η = 0.1 or 0.2!", 18.0, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)
    add_notes(sl, "Explain mistake-driven learning: if e=0, weights never move. Only mistakes push the line!")

    # Slide 31
    sl = next_slide("Worked Example: AND Gate Training (Epoch 1)", "PART C: LECTURE 3 – PERCEPTRON")
    add_text_box(sl, 0.55, 1.28, 12.23, 0.40, [("Starting Values:   w₁ = 0.2,   w₂ = 0.4,   b = −0.3,   Learning Rate η = 0.2,   Fire if z ≥ 0", 18.5, True, TEAL, 0)])
    add_styled_table(sl, [
        ["Input (x₁, x₂)", "Target t", "z = w₁x₁ + w₂x₂ + b", "Pred ŷ", "Error e", "Action Taken → New (w₁, w₂, b)"],
        ["(0, 0)", "0", "−0.3 < 0", "0", "0 ✓", "Correct! Stay (0.2, 0.4, −0.3)"],
        ["(0, 1)", "0", "0.4 − 0.3 = +0.1 ≥ 0", "1", "−1 ✕", "Reduce w₂ & b → (0.2, 0.2, −0.5)"],
        ["(1, 0)", "0", "0.2 − 0.5 = −0.3 < 0", "0", "0 ✓", "Correct! Stay (0.2, 0.2, −0.5)"],
        ["(1, 1)", "1", "0.2 + 0.2 − 0.5 = −0.1 < 0", "0", "+1 ✕", "Increase all → (0.4, 0.4, −0.3)"],
    ], 0.55, 1.80, 12.23, 3.65, [1.55, 1.15, 2.75, 1.05, 1.15, 4.58], 15.8, NAVY, {0,1,3,4})
    add_real_life_banner(sl, "Notice What Happened in Epoch 1:",
        "Row (0,1) predicted 1 wrongly (e = −1), so we subtracted 0.2 from w₂ and b. Row (1,1) predicted 0 wrongly (e = +1), so we added 0.2!",
        top=5.65, h=1.12, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Go row-by-row on Epoch 1 with big clear text so every student follows the exact arithmetic.")

    # Slide 32
    sl = next_slide("Epoch 2 Update & Convergence in Epoch 3", "PART C: LECTURE 3 – PERCEPTRON")
    add_styled_table(sl, [
        ["Epoch", "Input", "Target", "Score z", "Pred ŷ", "Error e", "Updated (w₁, w₂, b)"],
        ["Epoch 2", "(0, 1)", "0", "0.4 − 0.3 = +0.1", "1", "−1 ✕", "(0.4, 0.2, −0.5)"],
        ["Epoch 2", "(1, 1)", "1", "0.4 + 0.2 − 0.5 = +0.1", "1", "0 ✓", "(0.4, 0.2, −0.5)"],
        ["Epoch 3", "All 4 rows", "0,0,0,1", "−0.5, −0.3, −0.1, +0.1", "Match!", "ALL 0 ✓", "DONE! Stop Training!"],
    ], 0.55, 1.38, 12.23, 2.38, [1.30, 1.30, 1.25, 2.35, 1.05, 1.28, 3.70], 15.2, TEAL, {0,1,2,4,5})
    add_framed_picture(sl, svgs["prog"], 0.55, 3.92, 12.23, 2.90, fill=WHITE, border=NAVY, caption="Watch the Straight Line Rotate Into the Exact Right Place Across 3 Epochs!")
    add_notes(sl, "Students see both the final math in Epoch 3 (errors=0 across all 4 rows) AND the visual line swinging into place.")

    # Slide 33
    sl = next_slide("Easy Python Code: Perceptron AND Trainer", "PART C: LECTURE 3 – PERCEPTRON")
    add_python_code_panel(
        sl,
        code_lines=[
            "# Perceptron Learning Rule for Logical AND",
            "def step(z):",
            "    return 1 if z >= 0 else 0",
            "",
            "data = [((0,0), 0), ((0,1), 0), ((1,0), 0), ((1,1), 1)]",
            "w1, w2, b, lr = 0.2, 0.4, -0.3, 0.2",
            "",
            "for epoch in range(1, 10):",
            "    errors = 0",
            "    for (x1, x2), target in data:",
            "        pred = step(w1 * x1 + w2 * x2 + b)",
            "        err = target - pred",
            "        if err != 0:",
            "            w1 += lr * err * x1",
            "            w2 += lr * err * x2",
            "            b  += lr * err",
            "            errors += 1",
            "    print(f'Epoch {epoch}: w=({w1:.1f}, {w2:.1f}), b={b:.1f}, err={errors}')",
            "    if errors == 0:",
            "        break",
        ],
        explain_pts=[
            "Uses zero external libraries — pure Python 3!",
            "Directly implements our exact hand trace above.",
            "Stops automatically the moment errors == 0.",
        ],
        output_txt="Epoch 1: w=(0.4, 0.4), b=-0.3, err=2\nEpoch 2: w=(0.4, 0.2), b=-0.5, err=1\nEpoch 3: w=(0.4, 0.2), b=-0.5, err=0",
    )
    add_notes(sl, "Run or trace this clean 18-line script with students — every number matches Slide 31 and Slide 32.")

    # Slide 34
    sl = next_slide("Perceptron Convergence Theorem", "PART C: LECTURE 3 – PERCEPTRON")
    add_card(sl, 0.55, 1.45, 5.95, 3.65, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.6)
    add_text_box(sl, 0.80, 1.62, 5.45, 0.46, [("Case 1: Linearly Separable Data ✓", 21.0, True, GREEN_NODE, 0)])
    add_bullet_list(sl, 0.78, 2.18, 5.50, 2.75, [
        "Meaning: One straight line CAN split the two classes.",
        "Guarantee: Perceptron ALWAYS finds a valid boundary in finite steps!",
        "Examples: AND gate, OR gate, NAND gate.",
    ], size_pt=18.5, space_after=13)

    add_card(sl, 6.83, 1.45, 5.95, 3.65, fill=LIGHT_RED_BG, border=RED_ACCENT, border_pt=1.6)
    add_text_box(sl, 7.08, 1.62, 5.45, 0.46, [("Case 2: NOT Linearly Separable ✕", 21.0, True, RED_ACCENT, 0)])
    add_bullet_list(sl, 7.05, 2.18, 5.50, 2.75, [
        "Meaning: NO single straight line can separate the classes.",
        "Result: Weights loop forever and NEVER settle!",
        "Famous Example: The XOR Gate!",
    ], size_pt=18.5, space_after=13)

    add_real_life_banner(sl, "Why This Theorem Was Famous (1962 Novikoff Proof):",
        "It proved single perceptrons are reliable for simple yes/no splits — AND explained exactly why AI hit a wall when problems aren't separable by one line.",
        top=5.35, h=1.38, fill=LIGHT_BLUE_BG, border=NAVY)
    add_notes(sl, "Keep the theorem statement crisp: guaranteed convergence IF and ONLY IF linearly separable.")

    # Slide 35
    sl = next_slide("The Famous XOR Problem (Minsky & Papert, 1969)", "PART C: LECTURE 3 – PERCEPTRON")
    add_framed_picture(sl, svgs["xor"], 0.55, 1.40, 7.35, 3.82, fill=WHITE, border=NAVY)
    add_card(sl, 8.10, 1.40, 4.68, 3.82, fill=LIGHT_GREY_BG, border=RED_ACCENT, border_pt=1.5)
    add_text_box(sl, 8.30, 1.52, 4.28, 0.42, [("XOR Truth Table (Different = 1):", 19.0, True, NAVY, 0)])
    add_styled_table(sl, [
        ["x₁", "x₂", "XOR Output"],
        ["0", "0", "0 (Same)"],
        ["0", "1", "1 (Different)"],
        ["1", "0", "1 (Different)"],
        ["1", "1", "0 (Same)"],
    ], 8.30, 2.02, 4.28, 2.55, [1.10, 1.10, 2.08], 15.5, RED_ACCENT, {0,1,2})
    add_text_box(sl, 8.30, 4.66, 4.28, 0.48, [("Blue points sit at opposite corners!", 15.5, True, RED_ACCENT, 0)], align=PP_ALIGN.CENTER)

    add_real_life_banner(sl, "Real-Life Analogy: Staircase 2-Way Light Switch!",
        "Staircase light turns ON when Top & Bottom switches are OPPOSITE (0,1 or 1,0), and OFF when both are same (0,0 or 1,1). One straight line can NEVER separate opposite corners → Needs an MLP!",
        top=5.42, h=1.35, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "The staircase 2-way light switch is an instant everyday illustration of XOR logic.")

    # Slide 36
    sl = next_slide("Lecture 3 Check Yourself: Quick Q&A", "PART C: LECTURE 3 – PERCEPTRON")
    q3 = [
        ("Q1: What equation is a 2D decision boundary?", "A: w₁x₁ + w₂x₂ + b = 0 (a straight line!).", NAVY, LIGHT_BLUE_BG),
        ("Q2: When does the Perceptron change its weights?", "A: ONLY when it makes a mistake (e = t − ŷ ≠ 0).", TEAL, LIGHT_TEAL_BG),
        ("Q3: Why can't a single Perceptron learn XOR?", "A: XOR classes sit on opposite corners — NOT linearly separable!", RED_ACCENT, LIGHT_RED_BG),
        ("Q4: If dataset is linearly separable, will it finish?", "A: Yes! Convergence Theorem guarantees finite updates.", GREEN_NODE, LIGHT_GREEN_BG),
    ]
    for qi, (qt, qa, qc, qf) in enumerate(q3):
        col = qi % 2; row = qi // 2
        qx = 0.55 + col * 6.22; qy = 1.45 + row * 2.65
        add_card(sl, qx, qy, 6.00, 2.40, fill=qf, border=qc, border_pt=1.5)
        add_text_box(sl, qx + 0.20, qy + 0.20, 5.60, 2.00, [(qt, 19.5, True, qc, 12), (qa, 18.5, False, CHARCOAL, 0)])
    add_notes(sl, "Recap Lecture 3 cleanly before unveiling the solution: Multilayer Perceptrons (MLP).")

    # =========================================================================
    # PART D: LECTURE 4 - MULTILAYER PERCEPTRON & FORWARD PASS (Slides 37-44)
    # =========================================================================
    # Slide 37
    sl = next_slide("What Is a Multilayer Perceptron (MLP)?", "PART D: LECTURE 4 – MLP", mark="PartD")
    add_framed_picture(sl, os.path.join(media_dir, "s44_3.jpg"), 0.55, 1.40, 6.45, 5.40, fill=WHITE, border=TEAL, caption="Input Layer → Hidden Layer(s) → Output Layer")
    add_card(sl, 7.22, 1.40, 5.56, 5.40, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 7.44, 1.54, 5.12, 0.44, [("3 Parts of Every MLP:", 20.5, True, NAVY, 0)])
    add_bullet_list(sl, 7.42, 2.10, 5.20, 4.50, [
        ("Input Layer: ", "Brings raw data values into the network."),
        ("Hidden Layer(s): ", "Team of neurons that find clever intermediate clues!"),
        ("Output Layer: ", "Gives the final decision or class score."),
        ("Dense / Fully Connected: ", "Every neuron connects to all neurons in the next layer."),
        ("Feedforward: ", "Data moves strictly left → right (no backward loops)."),
    ], size_pt=18.2, space_after=13)
    add_notes(sl, "Introduce MLP cleanly: adding just one Hidden Layer unlocks non-linear boundaries like XOR.")

    # Slide 38
    sl = next_slide("Solving XOR With One Hidden Layer (OR + NAND)", "PART D: LECTURE 4 – MLP")
    add_card(sl, 0.55, 1.40, 5.75, 2.35, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 0.78, 1.52, 5.30, 2.10, [
        ("Clever Idea: Break XOR Into 2 Simple Lines!", 20.0, True, TEAL, 8),
        ("• Hidden Neuron h₁ computes OR:  step(x₁ + x₂ − 0.5)", 17.5, False, CHARCOAL, 6),
        ("• Hidden Neuron h₂ computes NAND: step(−x₁ − x₂ + 1.5)", 17.5, False, CHARCOAL, 8),
        ("• Output Neuron computes AND:  XOR = AND(h₁, h₂)", 18.0, True, GREEN_NODE, 0),
    ])

    add_styled_table(sl, [
        ["x₁", "x₂", "h₁ = OR", "h₂ = NAND", "y = AND(h₁, h₂) = XOR"],
        ["0", "0", "0", "1", "0  ✓"],
        ["0", "1", "1", "1", "1  ✓"],
        ["1", "0", "1", "1", "1  ✓"],
        ["1", "1", "1", "0", "0  ✓"],
    ], 0.55, 3.92, 5.75, 2.88, [0.75, 0.75, 1.15, 1.30, 1.80], 15.5, NAVY, {0,1,2,3,4})

    add_card(sl, 6.52, 1.40, 6.26, 5.40, fill=LIGHT_GREY_BG, border=NAVY, border_pt=1.4)
    add_text_box(sl, 6.72, 1.52, 5.86, 0.42, [("2-2-1 MLP Solution Visualized:", 19.5, True, NAVY, 0)], align=PP_ALIGN.CENTER)
    add_circle_node(sl, 7.25, 3.05, 0.40, "x₁", fill=LIGHT_BLUE_BG, border=NAVY)
    add_circle_node(sl, 7.25, 5.15, 0.40, "x₂", fill=LIGHT_BLUE_BG, border=NAVY)
    add_circle_node(sl, 9.65, 2.85, 0.52, "h₁\nOR", fill=LIGHT_TEAL_BG, border=TEAL, fpt=15.0)
    add_circle_node(sl, 9.65, 5.35, 0.52, "h₂\nNAND", fill=LIGHT_TEAL_BG, border=TEAL, fpt=15.0)
    add_circle_node(sl, 11.90, 4.10, 0.55, "ŷ\nAND", fill=LIGHT_GREEN_BG, border=GREEN_NODE, fpt=15.0)
    for (x1, y1, x2, y2, col) in [
        (7.65, 3.05, 9.13, 2.85, NAVY), (7.65, 3.18, 9.15, 5.18, RED_ACCENT),
        (7.65, 5.02, 9.15, 3.02, NAVY), (7.65, 5.15, 9.13, 5.35, RED_ACCENT),
        (10.17, 2.95, 11.36, 3.98, GREEN_NODE), (10.17, 5.25, 11.36, 4.22, GREEN_NODE),
    ]:
        add_conn(sl, x1, y1, x2, y2, col=col, pt=2.0)
    add_text_box(sl, 6.72, 6.20, 5.86, 0.48, [("2 hidden neurons make 2 boundaries → Output AND combines them!", 15.0, True, TEAL, 0)], align=PP_ALIGN.CENTER)
    add_notes(sl, "Show students step-by-step: neither OR nor NAND alone is XOR, yet together they solve it cleanly!")

    # Slide 39
    sl = next_slide("How Hidden Layers Transform & Fold Space", "PART D: LECTURE 4 – MLP")
    add_framed_picture(sl, svgs["hmap"], 0.55, 1.40, 12.23, 3.75, fill=WHITE, border=NAVY)
    add_real_life_banner(sl, "Real-Life Intuition: Folding a Sheet of Paper!",
        "Look at points B(0,1) and C(1,0): in the hidden layer (h₁, h₂), BOTH points land on the exact same corner (1, 1)! Now one straight diagonal line easily separates them from A(0,1) and D(1,0).",
        top=5.35, h=1.40, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Explain feature space warping clearly: hidden layers fold tangled points together so the final layer stays simple.")

    # Slide 40
    sl = next_slide("Real-Life Example: What Different Layers Learn", "PART D: LECTURE 4 – MLP")
    add_framed_picture(sl, svgs["digits"], 0.55, 1.42, 12.23, 3.55, fill=WHITE, border=NAVY)
    add_card(sl, 0.55, 5.18, 12.23, 1.62, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.4)
    add_text_box(sl, 0.80, 5.30, 11.75, 1.38, [
        ("How Deep Networks Understand Handwriting, Faces & Voice:", 19.5, True, AMBER_NODE, 6),
        ("No single neuron understands the whole picture! Early layers detect tiny strokes/edges, middle layers assemble loops & eyes/noses, and deep layers recognize the full digit '8' or person's face.", 18.0, False, CHARCOAL, 0),
    ], valign=MSO_ANCHOR.MIDDLE)
    add_notes(sl, "Use SEML4221 Slide 45 handwritten digit story with our crisp 4-stage visual diagram.")

    # Slide 41
    sl = next_slide("Worked Forward Pass: Step 1 (Hidden Layer h₁, h₂)", "PART D: LECTURE 4 – MLP")
    add_card(sl, 0.55, 1.40, 5.65, 5.40, fill=WHITE, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.50, 5.30, 0.40, [("2-2-1 Sigmoid Network  (x₁ = 1,  x₂ = 0.5)", 18.5, True, NAVY, 0)], align=PP_ALIGN.CENTER)
    add_circle_node(sl, 1.35, 2.75, 0.42, "x₁ = 1", fill=LIGHT_BLUE_BG, border=NAVY, fpt=15)
    add_circle_node(sl, 1.35, 4.75, 0.42, "x₂ =\n0.5", fill=LIGHT_BLUE_BG, border=NAVY, fpt=14)
    add_circle_node(sl, 3.45, 2.75, 0.48, "h₁\n0.646", fill=LIGHT_TEAL_BG, border=TEAL, tcol=TEAL, fpt=15)
    add_circle_node(sl, 3.45, 4.75, 0.48, "h₂\n0.500", fill=LIGHT_TEAL_BG, border=TEAL, tcol=TEAL, fpt=15)
    add_circle_node(sl, 5.30, 3.75, 0.48, "ŷ\n?", fill=LIGHT_GREEN_BG, border=GREEN_NODE, tcol=GREEN_NODE, fpt=16)
    for (x1, y1, x2, y2, col) in [
        (1.77, 2.75, 2.97, 2.75, NAVY), (1.77, 2.95, 2.97, 4.55, RED_ACCENT),
        (1.77, 4.55, 2.97, 2.95, NAVY), (1.77, 4.75, 2.97, 4.75, NAVY),
        (3.93, 2.85, 4.82, 3.60, GREEN_NODE), (3.93, 4.65, 4.82, 3.90, RED_ACCENT),
    ]:
        add_conn(sl, x1, y1, x2, y2, col=col, pt=1.9)
    add_text_box(sl, 2.15, 2.40, 0.55, 0.30, [("0.4", 13.5, True, NAVY, 0)], margin_in=0)
    add_text_box(sl, 1.98, 3.32, 0.55, 0.30, [("−0.3", 13.5, True, RED_ACCENT, 0)], margin_in=0)
    add_text_box(sl, 2.05, 4.02, 0.55, 0.30, [("0.2", 13.5, True, NAVY, 0)], margin_in=0)
    add_text_box(sl, 2.15, 4.82, 0.55, 0.30, [("0.6", 13.5, True, NAVY, 0)], margin_in=0)
    add_text_box(sl, 3.12, 1.96, 0.85, 0.30, [("b=0.1", 13.5, True, TEAL, 0)], margin_in=0)
    add_text_box(sl, 3.12, 5.26, 0.85, 0.30, [("b=0", 13.5, True, TEAL, 0)], margin_in=0)
    add_text_box(sl, 4.25, 2.92, 0.55, 0.30, [("0.7", 13.5, True, GREEN_NODE, 0)], margin_in=0)
    add_text_box(sl, 4.25, 4.42, 0.55, 0.30, [("−0.5", 13.5, True, RED_ACCENT, 0)], margin_in=0)
    add_text_box(sl, 4.95, 2.98, 0.85, 0.30, [("b=0.2", 13.5, True, GREEN_NODE, 0)], margin_in=0)
    add_card(sl, 0.80, 5.72, 5.15, 0.88, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.1)
    add_text_box(sl, 0.92, 5.80, 4.90, 0.72, [("Formula Used:   σ(z) = 1 / (1 + e⁻ᶻ)", 18.0, True, AMBER_NODE, 0)], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_card(sl, 6.45, 1.40, 6.33, 2.55, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 6.68, 1.54, 5.88, 2.25, [
        ("Hidden Neuron h₁:", 20.0, True, NAVY, 8),
        ("z₁ = 0.4(1) + 0.2(0.5) + 0.1  =  0.6", 19.0, True, CHARCOAL, 8),
        ("h₁ = σ(0.6) = 1 / (1 + e⁻⁰·⁶)  =  0.646", 20.0, True, TEAL, 0),
    ])

    add_card(sl, 6.45, 4.15, 6.33, 2.65, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 6.68, 4.29, 5.88, 2.35, [
        ("Hidden Neuron h₂:", 20.0, True, TEAL, 8),
        ("z₂ = −0.3(1) + 0.6(0.5) + 0  =  0.0", 19.0, True, CHARCOAL, 8),
        ("h₂ = σ(0.0) = 1 / (1 + 1)  =  0.500", 20.0, True, GREEN_NODE, 0),
    ])
    add_notes(sl, "Splitting the Forward Pass across 2 slides keeps every equation big, spaced out, and stress-free.")

    # Slide 42
    sl = next_slide("Worked Forward Pass: Step 2 (Final Output ŷ)", "PART D: LECTURE 4 – MLP")
    add_card(sl, 0.55, 1.42, 12.23, 2.75, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.6)
    add_text_box(sl, 0.85, 1.58, 11.63, 2.40, [
        ("Now Pass Hidden Outputs (h₁ = 0.646,  h₂ = 0.500) to Output Neuron:", 21.0, True, NAVY, 12),
        ("Step A (Weighted Sum):   z_out = 0.7(0.646) + (−0.5)(0.500) + 0.2  =  0.452 − 0.250 + 0.200  =  0.402", 20.0, True, TEAL, 12),
        ("Step B (Sigmoid Squash):  ŷ = σ(0.402) = 1 / (1 + e⁻⁰·⁴⁰²)  =  0.599", 22.0, True, GREEN_NODE, 0),
    ])

    add_card(sl, 0.55, 4.40, 5.95, 2.40, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.80, 4.54, 5.45, 2.10, [
        ("What Does ŷ = 0.599 Mean?", 20.0, True, NAVY, 8),
        ("The network is 59.9% confident the answer is Class 1! With standard threshold 0.5 → Predicts Class 1.", 18.0, False, CHARCOAL, 0),
    ])

    add_card(sl, 6.83, 4.40, 5.95, 2.40, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 7.08, 4.54, 5.45, 2.10, [
        ("Summary of Forward Pass:", 20.0, True, AMBER_NODE, 8),
        ("Inputs → Hidden Layer Scores & Activations → Output Score & Probability. Always strictly left → right!", 18.0, False, CHARCOAL, 0),
    ])
    add_notes(sl, "Verify 0.7*0.646 - 0.5*0.5 + 0.2 = 0.402 and sigmoid(0.402) = 0.599.")

    # Slide 43
    sl = next_slide("How to Count Trainable Parameters in an MLP", "PART D: LECTURE 4 – MLP")
    add_card(sl, 1.05, 1.42, 11.23, 1.15, fill=NAVY, border=TEAL, border_pt=1.8)
    add_text_box(sl, 1.25, 1.50, 10.83, 0.98, [
        ("One Golden Formula per Dense Layer:   Params = (Inputs × Neurons) + Neurons", 23.0, True, WHITE, 2),
        ("Weights = Inputs × Neurons    |    Biases = Neurons (1 bias for every neuron)", 16.5, False, RGBColor(186, 230, 253), 0),
    ], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    add_styled_table(sl, [
        ["Network Example", "Layer-by-Layer Calculation", "Total Parameters"],
        ["2 – 2 – 1  (Our XOR Net)", "(2×2 + 2) + (2×1 + 1)  =  6 + 3", "9 parameters"],
        ["20 – 16 – 8 – 1", "(20×16 + 16) + (16×8 + 8) + (8×1 + 1)  =  336 + 136 + 9", "481 parameters"],
        ["784 – 128 – 64 – 10  (MNIST Digits)", "100,480 + 8,256 + 650", "109,386 parameters!"],
    ], 0.55, 2.78, 12.23, 2.75, [3.55, 6.28, 2.40], 16.0, TEAL, {2})

    add_real_life_banner(sl, "Exam Caution:",
        "Students often forget to add the '+ Neurons' for biases! Always count BOTH Weights AND Biases unless the question says 'weights only'.",
        top=5.72, h=1.08, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Work through 9, 481 and 109,386. Guaranteed 2-mark/5-mark exam winner!")

    # Slide 44
    sl = next_slide("Universal Approximation & Lecture 4 Quick Q&A", "PART D: LECTURE 4 – MLP")
    add_card(sl, 0.55, 1.42, 5.95, 5.38, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.5)
    add_text_box(sl, 0.80, 1.56, 5.45, 0.46, [("Universal Approximation Theorem:", 20.5, True, GREEN_NODE, 0)])
    add_bullet_list(sl, 0.78, 2.12, 5.50, 4.45, [
        "Cybenko (1989) & Hornik (1991) proved a big result!",
        "Even ONE hidden layer (with enough neurons + non-linear activation) can draw ANY smooth curve!",
        ("Catch: ", "A single wide layer may need HUGE neurons — going DEEPER needs far fewer weights!"),
        ("Real Life: ", "10 LEGO bricks stacked smartly beat 1,000 flat bricks."),
    ], size_pt=18.2, space_after=13)

    add_card(sl, 6.75, 1.42, 6.03, 5.38, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 6.98, 1.56, 5.58, 0.46, [("Lecture 4 Check Yourself:", 20.5, True, NAVY, 0)])
    add_bullet_list(sl, 6.95, 2.12, 5.65, 4.45, [
        ("Q1: ", "Which 2 gates inside hidden layer solve XOR? → OR & NAND (combined by AND)."),
        ("Q2: ", "How many parameters in a 4 → 3 dense layer? → (4×3) + 3 = 15."),
        ("Q3: ", "Does Deep mean wide or many layers? → Many stacked hidden layers!"),
        ("Q4: ", "Which direction does Forward Pass go? → Strictly Input → Hidden → Output."),
    ], size_pt=18.0, space_after=14)
    add_notes(sl, "Keep UAT intuitive: 1 wide layer CAN fit anything, while deep layers do it faster with fewer weights.")

    # =========================================================================
    # PART E: LECTURE 5 - ACTIVATION FUNCTIONS & SOFTMAX (Slides 45-53)
    # =========================================================================
    # Slide 45
    sl = next_slide("Why Must Activation Functions Be Non-Linear?", "PART E: LECTURE 5 – ACTIVATIONS", mark="PartE")
    add_framed_picture(sl, svgs["nonlin"], 0.55, 1.40, 12.23, 3.85, fill=WHITE, border=NAVY)
    add_real_life_banner(sl, "Math & Real-Life Reason:",
        "If every neuron just multiplies and adds (linear), then 100 hidden layers collapse into 1 straight line: W₂(W₁x) = W'x! Non-linear bends (Sigmoid, Tanh, ReLU) let networks fit circles, curves, faces & voice!",
        top=5.42, h=1.35, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "This is the #1 conceptual question on Lecture 5: without non-linearity, deep networks collapse into linear regression.")

    # Slide 46
    sl = next_slide("Real-Life Analogy for Each Activation Function", "PART E: LECTURE 5 – ACTIVATIONS")
    ana = [
        ("Step Function", "Wall Light Switch", "Strictly ON (1) or OFF (0) — zero middle setting.", NAVY, LIGHT_BLUE_BG),
        ("Sigmoid", "Rain Chance Gauge", "Smooth probability between 0% (0.0) and 100% (1.0).", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("Tanh", "Mood Meter (−1 to +1)", "Centred around 0 (Neutral): Sad (−1) ↔ Happy (+1).", TEAL, LIGHT_TEAL_BG),
        ("ReLU", "Bike Speedometer", "0 when parked (negative clipped), climbs steadily when positive!", GREEN_NODE, LIGHT_GREEN_BG),
        ("Softmax", "Quiz Vote Share", "Turns scores into percentages that always total 100%!", AMBER_NODE, LIGHT_AMBER_BG),
    ]
    for ai, (afn, area, adesc, ac, af) in enumerate(ana):
        ax = 0.55 + ai * 2.48
        add_card(sl, ax, 1.48, 2.30, 5.20, fill=af, border=ac, border_pt=1.5)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(ax), Inches(1.48), Inches(2.30), Inches(0.14)); bar.fill.solid(); bar.fill.fore_color.rgb = ac; no_border(bar)
        add_text_box(sl, ax + 0.14, 1.82, 2.02, 4.60, [
            (afn, 20.5, True, ac, 12),
            (area, 18.0, True, NAVY, 14),
            (adesc, 16.5, False, CHARCOAL, 0),
        ])
    add_notes(sl, "Give students this everyday analogy deck BEFORE showing formulas — they'll remember every activation effortlessly.")

    # Slide 47
    sl = next_slide("Step & Sigmoid Functions: Shapes & Uses", "PART E: LECTURE 5 – ACTIVATIONS")
    add_framed_picture(sl, svgs["acts_p1"], 0.55, 1.38, 12.23, 3.05, fill=WHITE, border=NAVY)
    add_card(sl, 0.55, 4.62, 5.95, 2.20, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.4)
    add_text_box(sl, 0.78, 4.74, 5.50, 1.95, [
        ("Step Function:  f(z) = 1 if z ≥ 0 else 0", 19.0, True, NAVY, 8),
        ("• Slope is 0 everywhere (can't train deep layers).", 17.0, False, CHARCOAL, 6),
        ("• Used ONLY in classical 1958 Perceptrons.", 17.0, False, CHARCOAL, 0),
    ])
    add_card(sl, 6.83, 4.62, 5.95, 2.20, fill=LIGHT_TEAL_BG, border=ACCENT_BLUE, border_pt=1.4)
    add_text_box(sl, 7.06, 4.74, 5.50, 1.95, [
        ("Sigmoid:  σ(z) = 1 / (1 + e⁻ᶻ)    Range (0, 1)", 19.0, True, ACCENT_BLUE, 8),
        ("• Smooth derivative: f'(z) = f(z)(1 − f(z)).", 17.0, False, CHARCOAL, 6),
        ("• Best Use: Binary output layer (Spam Yes/No!).", 17.0, True, GREEN_NODE, 0),
    ])
    add_notes(sl, "Note why Sigmoid fell out of favor inside deep hidden layers: flat ends shrink gradients toward zero.")

    # Slide 48
    sl = next_slide("Tanh & ReLU Functions: Why ReLU Won Deep Learning", "PART E: LECTURE 5 – ACTIVATIONS")
    add_framed_picture(sl, svgs["acts_p2"], 0.55, 1.38, 12.23, 3.05, fill=WHITE, border=TEAL)
    add_card(sl, 0.55, 4.62, 5.95, 2.20, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.4)
    add_text_box(sl, 0.78, 4.74, 5.50, 1.95, [
        ("Tanh:  (eᶻ − e⁻ᶻ)/(eᶻ + e⁻ᶻ)    Range (−1, +1)", 19.0, True, TEAL, 8),
        ("• Zero-centred! Better than Sigmoid in hidden layers.", 17.0, False, CHARCOAL, 6),
        ("• Popular inside RNNs and sequence models.", 17.0, False, CHARCOAL, 0),
    ])
    add_card(sl, 6.83, 4.62, 5.95, 2.20, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.4)
    add_text_box(sl, 7.06, 4.74, 5.50, 1.95, [
        ("ReLU:  max(0, z)    Range [0, ∞)", 19.0, True, GREEN_NODE, 8),
        ("• No slow eᶻ math! Slope = 1 when z > 0 (No vanishing!).", 17.0, False, CHARCOAL, 6),
        ("• #1 Default for hidden layers in modern Deep Learning!", 17.0, True, NAVY, 0),
    ])
    add_notes(sl, "Highlight why ReLU replaced Sigmoid/Tanh in hidden layers: super fast + preserves gradient for positive numbers.")

    # Slide 49
    sl = next_slide("Leaky ReLU & Key Deep Learning Pitfalls", "PART E: LECTURE 5 – ACTIVATIONS")
    add_card(sl, 0.55, 1.42, 5.95, 3.65, fill=LIGHT_RED_BG, border=RED_ACCENT, border_pt=1.5)
    add_text_box(sl, 0.80, 1.56, 5.45, 0.46, [("Problem 1: Vanishing Gradient (Sigmoid / Tanh)", 19.5, True, RED_ACCENT, 0)])
    add_bullet_list(sl, 0.78, 2.12, 5.50, 2.80, [
        "When z is very large (+10) or small (−10), the S-curve becomes completely flat!",
        "Flat slope ≈ 0 stops early layers from learning.",
    ], size_pt=18.0, space_after=12)

    add_card(sl, 6.83, 1.42, 5.95, 3.65, fill=LIGHT_GREEN_BG, border=GREEN_NODE, border_pt=1.5)
    add_text_box(sl, 7.08, 1.56, 5.45, 0.46, [("Problem 2: Dying ReLU → Fixed by Leaky ReLU!", 19.5, True, GREEN_NODE, 0)])
    add_bullet_list(sl, 7.05, 2.12, 5.50, 2.80, [
        "If z stays negative in ReLU, gradient = 0 forever ('dead neuron').",
        "Leaky ReLU: f(z) = max(0.01z, z) gives a tiny 1% slope so neurons stay alive!",
    ], size_pt=18.0, space_after=12)

    add_real_life_banner(sl, "Real-Life Analogy: Leaving a Tiny Pilot Light On!",
        "Regular ReLU shuts off completely when z < 0. Leaky ReLU leaves a tiny 0.01 spark on negative values so the neuron can always wake back up during training!",
        top=5.32, h=1.42, fill=LIGHT_AMBER_BG, border=AMBER_NODE)
    add_notes(sl, "Make Vanishing Gradient vs Dying ReLU super simple to tell apart in exams.")

    # Slide 50
    sl = next_slide("Softmax Function: Picking Among Multiple Classes", "PART E: LECTURE 5 – ACTIVATIONS")
    add_framed_picture(sl, svgs["softmax"], 0.55, 1.40, 6.60, 3.90, fill=WHITE, border=TEAL)
    add_card(sl, 7.38, 1.40, 5.40, 3.90, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 7.60, 1.54, 4.96, 0.44, [("How Softmax Calculates It:", 20.0, True, NAVY, 0)])
    add_bullet_list(sl, 7.58, 2.08, 5.05, 3.05, [
        "Formula:  Softmax(zᵢ) = e^(zᵢ) / Σ e^(zⱼ)",
        "Turns raw logits [2.0, 1.0, 0.1] into e-powers [7.389, 2.718, 1.105].",
        "Divide each by total 11.212 → [0.659, 0.242, 0.099].",
        "All outputs stay in (0,1) and sum strictly to 1.0!",
    ], size_pt=17.5, space_after=10)
    add_real_life_banner(sl, "Real-Life Use: Photo Tagger & Handwriting Classifier",
        "When classifying 10 digits (0–9) or 3 animals (Cat/Dog/Bird), Softmax sits at the final output layer so the model gives crisp confidence percentages!",
        top=5.50, h=1.28, fill=LIGHT_TEAL_BG, border=TEAL)
    add_notes(sl, "Walk through e^2.0=7.389, sum=11.212, and 65.9% Cat. This matches our verified Python output exactly.")

    # Slide 51
    sl = next_slide("Master Activation Cheat Table & Selection Rule", "PART E: LECTURE 5 – ACTIVATIONS")
    add_styled_table(sl, [
        ["Function", "Formula", "Output Range", "Best Place to Use"],
        ["Step", "1 if z ≥ 0 else 0", "{0, 1}", "Simple binary Perceptron only"],
        ["Sigmoid", "1 / (1 + e⁻ᶻ)", "(0, 1)", "Binary Classification Output (Spam / Yes-No)"],
        ["Tanh", "(eᶻ − e⁻ᶻ)/(eᶻ + e⁻ᶻ)", "(−1, +1)", "Hidden layers in RNNs / sequence nets"],
        ["ReLU", "max(0, z)", "[0, ∞)", "Default Hidden Layer in almost all Deep NNs"],
        ["Leaky ReLU", "max(0.01z, z)", "(−∞, ∞)", "Hidden Layer if many ReLU neurons die"],
        ["Softmax", "e^(zᵢ) / Σ e^(zⱼ)", "(0, 1), Σ=1", "Multi-class Output Layer (Digits 0–9)"],
    ], 0.55, 1.40, 12.23, 3.90, [1.80, 2.75, 2.00, 5.68], 15.5, NAVY, {2})
    add_real_life_banner(sl, "3-Second Layer Choosing Cheat Sheet:",
        "Hidden Layers → Start with ReLU!   |   2-Class Output → Sigmoid!   |   3+ Class Output → Softmax!   |   Number Output (Price) → Linear!",
        top=5.52, h=1.25, fill=LIGHT_GREEN_BG, border=GREEN_NODE)
    add_notes(sl, "Students should bookmark this slide for quick revision before any exam or coding lab.")

    # Slide 52
    sl = next_slide("Easy Python Code: Forward Pass & Activations", "PART E: LECTURE 5 – ACTIVATIONS")
    add_python_code_panel(
        sl,
        code_lines=[
            "import math",
            "",
            "def sigmoid(z): return 1 / (1 + math.exp(-z))",
            "def tanh(z):    return math.tanh(z)",
            "def relu(z):    return max(0.0, z)",
            "",
            "def softmax(scores):",
            "    exps = [math.exp(z) for z in scores]",
            "    total = sum(exps)",
            "    return [round(e / total, 3) for e in exps]",
            "",
            "# Verify 2-2-1 MLP Forward Pass (x1=1.0, x2=0.5)",
            "h1 = sigmoid(0.4 * 1.0 + 0.2 * 0.5 + 0.1)",
            "h2 = sigmoid(-0.3 * 1.0 + 0.6 * 0.5 + 0.0)",
            "y_hat = sigmoid(0.7 * h1 - 0.5 * h2 + 0.2)",
            "print(f'h1={h1:.3f}, h2={h2:.3f}, y_hat={y_hat:.3f}')",
            "print('Softmax =', softmax([2.0, 1.0, 0.1]))",
        ],
        explain_pts=[
            "4 crisp activation functions written cleanly in pure Python.",
            "Verifies both our Slide 41–42 forward pass AND Slide 50 Softmax!",
        ],
        output_txt="h1=0.646, h2=0.500, y_hat=0.599\nSoftmax = [0.659, 0.242, 0.099]",
    )
    add_notes(sl, "Notice every single decimal matches our hand calculations: 0.646, 0.500, 0.599 and [0.659, 0.242, 0.099].")

    # Slide 53
    sl = next_slide("Lecture 5 Check Yourself: Quick Q&A", "PART E: LECTURE 5 – ACTIVATIONS")
    q5 = [
        ("Q1: Why not use Linear activation in hidden layers?", "A: Stacking linear layers collapses into 1 single straight line!", NAVY, LIGHT_BLUE_BG),
        ("Q2: Which activation is default for deep hidden layers?", "A: ReLU — fast, non-linear, prevents vanishing on positive side.", GREEN_NODE, LIGHT_GREEN_BG),
        ("Q3: Sigmoid vs Softmax — when to use each?", "A: Sigmoid for 2 classes (Yes/No); Softmax for 3+ classes!", TEAL, LIGHT_TEAL_BG),
        ("Q4: Why does Leaky ReLU multiply negative z by 0.01?", "A: To stop neurons from dying permanently at 0 gradient!", AMBER_NODE, LIGHT_AMBER_BG),
    ]
    for qi, (qt, qa, qc, qf) in enumerate(q5):
        col = qi % 2; row = qi // 2
        qx = 0.55 + col * 6.22; qy = 1.45 + row * 2.65
        add_card(sl, qx, qy, 6.00, 2.40, fill=qf, border=qc, border_pt=1.5)
        add_text_box(sl, qx + 0.20, qy + 0.20, 5.60, 2.00, [(qt, 19.5, True, qc, 12), (qa, 18.5, False, CHARCOAL, 0)])
    add_notes(sl, "Quick self-check on Lecture 5 before wrapping up with Revision & Numericals.")

    # =========================================================================
    # REVISION & CLOSING (Slides 54-58)
    # =========================================================================
    # Slide 54
    sl = next_slide("Module 1 Summary: Six Big Takeaways", "REVISION & EXAM PREP", mark="Revision")
    takes = [
        ("1. Artificial Neuron", "Computes z = w·x + b, then fires y = f(z). Bias shifts threshold!", NAVY, LIGHT_BLUE_BG),
        ("2. Learning Paradigms", "Supervised (labels), Unsupervised (clusters), Reinforcement (rewards).", TEAL, LIGHT_TEAL_BG),
        ("3. Single Perceptron", "Learns a straight decision line for AND/OR — fails on XOR!", AMBER_NODE, LIGHT_AMBER_BG),
        ("4. Hidden Layers (MLP)", "Solve XOR by combining lines & reshaping feature space cleanly.", GREEN_NODE, LIGHT_GREEN_BG),
        ("5. Parameter Formula", "Each dense layer has (inputs × neurons) + neurons weights/biases.", ACCENT_BLUE, LIGHT_BLUE_BG),
        ("6. Activation Choice", "ReLU hidden, Sigmoid binary, Softmax multi-class!", NAVY, LIGHT_GREY_BG),
    ]
    for ti, (tt, tb, tc, tf) in enumerate(takes):
        col = ti % 3; row = ti // 3
        tx = 0.55 + col * 4.18; ty = 1.45 + row * 2.68
        add_card(sl, tx, ty, 3.88, 2.42, fill=tf, border=tc, border_pt=1.5)
        add_text_box(sl, tx + 0.16, ty + 0.20, 3.56, 2.05, [(tt, 20.0, True, tc, 10), (tb, 17.5, False, CHARCOAL, 0)])
    add_notes(sl, "Summarize the entire 5-lecture arc cleanly in 6 bite-sized takeaways.")

    # Slide 55
    sl = next_slide("10 Must-Know Terms in Plain English", "REVISION & EXAM PREP")
    add_styled_table(sl, [
        ["Term", "Simple Meaning"],
        ["1. Neuron", "Math unit computing z = w·x + b and output y = f(z)."],
        ["2. Weight (w)", "Number showing how important an input feature is."],
        ["3. Bias (b)", "Offset that shifts threshold left/right so neuron fires easier/harder."],
        ["4. Learning Rate (η)", "How large a step the Perceptron takes to fix a mistake."],
        ["5. Epoch", "One complete pass over every example in the dataset."],
    ], 0.55, 1.42, 5.95, 5.38, [2.25, 3.70], 15.5, NAVY)
    add_styled_table(sl, [
        ["Term", "Simple Meaning"],
        ["6. Linearly Separable", "Two classes that can be separated by 1 straight line."],
        ["7. Hidden Layer", "Middle neurons that build new patterns (edges → shapes)."],
        ["8. MLP", "Multilayer Perceptron — feedforward net with 1+ hidden layers."],
        ["9. Forward Pass", "Computing outputs strictly left → right layer by layer."],
        ["10. Softmax", "Turns raw scores into class percentages summing to 100%."],
    ], 6.83, 1.42, 5.95, 5.38, [2.30, 3.65], 15.5, TEAL)
    add_notes(sl, "Clean two-table flashcard glossary students can review in 2 minutes before any test.")

    # Slide 56
    sl = next_slide("University Exam Practice Questions", "REVISION & EXAM PREP")
    add_card(sl, 0.55, 1.40, 5.95, 2.55, fill=LIGHT_BLUE_BG, border=NAVY, border_pt=1.5)
    add_text_box(sl, 0.72, 1.48, 5.60, 0.38, [("Short Questions (2 Marks Each):", 18.5, True, NAVY, 0)])
    add_bullet_list(sl, 0.72, 1.92, 5.60, 1.95, [
        "Define a Perceptron and state its update rule.",
        "Differentiate Supervised vs Unsupervised learning.",
        "Why does an artificial neuron need a Bias term?",
        "Write the output ranges of Sigmoid and Tanh.",
    ], size_pt=16.0, space_after=6)
    add_card(sl, 0.55, 4.12, 5.95, 2.68, fill=LIGHT_TEAL_BG, border=TEAL, border_pt=1.5)
    add_text_box(sl, 0.72, 4.20, 5.60, 0.38, [("Long Questions (5 Marks Each):", 18.5, True, TEAL, 0)])
    add_bullet_list(sl, 0.72, 4.64, 5.60, 2.08, [
        "Explain biological vs artificial neuron with neat diagrams.",
        "What is the XOR problem? Show how an MLP solves it.",
        "Compare Sigmoid, Tanh & ReLU with formulas and uses.",
    ], size_pt=16.2, space_after=8)

    add_card(sl, 6.75, 1.40, 6.03, 5.40, fill=LIGHT_AMBER_BG, border=AMBER_NODE, border_pt=1.5)
    add_text_box(sl, 6.95, 1.50, 5.65, 0.44, [("3 Exam Numericals (Solutions Next Slide!):", 19.0, True, AMBER_NODE, 0)])
    add_bullet_list(sl, 6.95, 2.04, 5.65, 4.55, [
        ("Numerical 1: ", "Given x = [1, −2, 3], w = [0.5, 0.25, −1], b = 0.5, find z and output for Step, Sigmoid, and ReLU."),
        ("Numerical 2: ", "Train a Perceptron for the OR gate starting from w = [0, 0], b = 0, η = 1. Show all updates."),
        ("Numerical 3: ", "Count total trainable parameters (weights + biases) of a 20 – 16 – 8 – 1 dense MLP."),
    ], size_pt=17.5, space_after=18)
    add_notes(sl, "Assign these practice questions and let students attempt Numericals 1-3 before checking Slide 57.")

    # Slide 57
    num_sl = next_slide("Worked Solutions to Exam Numericals", "REVISION & EXAM PREP")
    sl = num_sl
    sols = [
        ("Numerical 1: Neuron Outputs", [
            "z = 0.5(1) + 0.25(−2) + (−1)(3) + 0.5",
            "z = 0.5 − 0.5 − 3 + 0.5 = −2.5",
            "Step(−2.5) = 0  (since z < 0)",
            "Sigmoid(−2.5) = 0.076",
            "ReLU(−2.5) = max(0, −2.5) = 0",
        ], NAVY, LIGHT_BLUE_BG),
        ("Numerical 2: OR Gate (η = 1)", [
            "Start: w = [0, 0], b = 0",
            "Epoch 1: (0,0)→b=−1; (0,1)→w₂=1,b=0",
            "Epoch 2: (0,0)→b=−1; (1,0)→w₁=1,b=0",
            "Epoch 3: (0,0)→b=−1; Epoch 4: 0 err!",
            "Final OR:  w = [1, 1],  b = −1",
        ], TEAL, LIGHT_TEAL_BG),
        ("Numerical 3: 20–16–8–1 Params", [
            "Layer 1 (20→16):  (20×16) + 16 = 336",
            "Layer 2 (16→8):   (16×8) + 8 = 136",
            "Layer 3 (8→1):    (8×1) + 1 = 9",
            "Total = 336 + 136 + 9",
            "Total = 481 parameters!",
        ], GREEN_NODE, LIGHT_GREEN_BG),
    ]
    for si, (st, sbul, sc, sf) in enumerate(sols):
        sx = 0.55 + si * 4.18
        add_card(sl, sx, 1.40, 3.88, 5.40, fill=sf, border=sc, border_pt=1.5)
        bar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(sx), Inches(1.40), Inches(3.88), Inches(0.11)); bar.fill.solid(); bar.fill.fore_color.rgb = sc; no_border(bar)
        add_text_box(sl, sx + 0.14, 1.58, 3.60, 0.46, [(st, 18.0, True, sc, 0)])
        add_bullet_list(sl, sx + 0.12, 2.16, 3.64, 4.45, sbul, size_pt=16.5, space_after=12)
    add_notes(sl, "Verify every step clearly: Sigmoid(-2.5)=0.076, OR w=[1,1], b=-1, and 481 total parameters.")

    # SLIDE 58: SHORT INTERACTIVE THANK YOU
    sl = next_slide("Thank You", "MODULE 1 COMPLETE")
    add_card(sl, 1.15, 1.55, 11.03, 3.45, fill=NAVY, border=RGBColor(56, 189, 248), border_pt=1.8, radius=0.05)
    hbar = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.15), Inches(4.90), Inches(11.03), Inches(0.10)); hbar.fill.solid(); hbar.fill.fore_color.rgb = TEAL; no_border(hbar)
    add_text_box(sl, 1.45, 1.78, 10.43, 2.95, [
        ("MODULE 1 COMPLETE  •  SEML4212", 14.0, True, RGBColor(94, 234, 212), 10),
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
    add_notes(sl, "Thank students cleanly and use the interactive buttons for quick navigation.")

    # Populate Slide 2 TOC
    assert slide_idx == TOTAL_SLIDES, f"Expected {TOTAL_SLIDES}, got {slide_idx}"
    pa_i, pa_s = section_starts["PartA"]
    pb_i, pb_s = section_starts["PartB"]
    pc_i, pc_s = section_starts["PartC"]
    pd_i, pd_s = section_starts["PartD"]
    pe_i, pe_s = section_starts["PartE"]
    rv_i, rv_s = section_starts["Revision"]
    toc_blocks = [
        ("Part A: From Biology to Neurons", f"Slides {pa_i+1} – {pb_i}", "What is NN, Hot Tea Story, Symbols, M-P, Cricket Match & Bias", pa_s, NAVY),
        ("Part B: Learning & Architectures", f"Slides {pb_i+1} – {pc_i}", "Supervised, Unsupervised, RL, Feedforward, MLP & RNN", pb_s, TEAL),
        ("Part C: Perceptron & XOR Limit", f"Slides {pc_i+1} – {pd_i}", "Decision Boundary, AND Epoch Trace, Python & XOR Limit", pc_s, NAVY),
        ("Part D: Multilayer Perceptron", f"Slides {pd_i+1} – {pe_i}", "XOR Solved, Digit Layers, 2-2-1 Forward Pass & Params", pd_s, TEAL),
        ("Part E: Activation Functions", f"Slides {pe_i+1} – {rv_i}", "Real-Life Analogies, Curves, Softmax Chart & Python Code", pe_s, NAVY),
        ("Revision: Glossary & Numericals", f"Slides {rv_i+1} – {TOTAL_SLIDES}", "6 Takeaways, 10 Terms, Exam Questions & Worked Solutions", rv_s, ACCENT_BLUE),
    ]
    for ti, (pt, sr, pd_t, tsl, col) in enumerate(toc_blocks):
        lx = 0.55 + (ti % 2) * 6.25
        ty = 1.40 + (ti // 2) * 1.78
        c = add_card(toc_slide, lx, ty, 5.95, 1.56, fill=LIGHT_GREY_BG, border=col, border_pt=1.4)
        c.click_action.target_slide = tsl
        strip = toc_slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(lx), Inches(ty), Inches(0.14), Inches(1.56))
        strip.fill.solid(); strip.fill.fore_color.rgb = col; no_border(strip)
        add_text_box(toc_slide, lx + 0.24, ty + 0.12, 5.55, 1.32, [(f"{pt}   ({sr})", 18.0, True, col, 5), (pd_t, 15.8, False, CHARCOAL, 0)])
    add_notes(toc_slide, "Use these clickable cards in Slide Show mode to jump straight to any section.")

    os.makedirs(os.path.dirname(out_pptx), exist_ok=True)
    prs.save(out_pptx)
    return len(prs.slides)


def build_notes_pdf(root: str, temp_dir: str, media_dir: str, svgs: dict[str, str], chrome_bin: str, out_pdf: str):
    def uri(p): return "file:///" + p.replace("\\", "/").lstrip("/")

    doc_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>SEML4212 Module 01 – Introduction to Neural Networks Notes</title>
  <style>
    @page {{ size: A4 portrait; margin: 13mm 13mm 16mm 13mm; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font-family: 'Segoe UI', Roboto, sans-serif; color: #0f172a; font-size: 9.1pt; line-height: 1.42; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
    .hero {{ background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 42%, #0284c7 78%, #06b6d4 100%); color: #fff; border-radius: 14px; padding: 14px 20px; margin-bottom: 10px; }}
    .hero-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 5px; }}
    .uni-tag {{ background: rgba(255,255,255,0.16); border: 1px solid rgba(255,255,255,0.28); padding: 3px 10px; border-radius: 999px; font-size: 7.8pt; font-weight: 700; }}
    .mod-tag {{ background: #06b6d4; color: #0f172a; padding: 3px 10px; border-radius: 999px; font-size: 7.8pt; font-weight: 800; }}
    .hero h1 {{ margin: 0 0 3px; font-size: 17pt; font-weight: 800; }}
    .hero p {{ margin: 0 0 9px; font-size: 8.6pt; color: #e0f2fe; }}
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
    .card.rose {{ border-left-color: #e11d48; background: rgba(255,241,242,0.84); border-color: #fecdd3; }}
    .card-title {{ font-size: 9.4pt; font-weight: 800; color: #0f172a; margin: 0 0 3px; display: flex; align-items: center; gap: 6px; }}
    .pill {{ font-size: 6.8pt; font-weight: 800; color: #fff; padding: 1.5px 6px; border-radius: 999px; text-transform: uppercase; }}
    .p-blue {{ background: #0284c7; }} .p-emerald {{ background: #059669; }} .p-amber {{ background: #d97706; }} .p-rose {{ background: #e11d48; }} .p-teal {{ background: #0d7377; }} .p-indigo {{ background: #4f46e5; }}
    .two-col {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }}
    .three-col {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 7px; }}
    ul {{ margin: 2px 0 0; padding-left: 15px; }}
    li {{ margin-bottom: 2px; }}
    .diag-box {{ background: rgba(255,255,255,0.90); border: 1.5px solid #cbd5e1; border-radius: 9px; padding: 6px; text-align: center; break-inside: avoid; }}
    .diag-box img {{ max-width: 100%; height: auto; max-height: 152px; object-fit: contain; }}
    .diag-cap {{ font-size: 7.7pt; font-weight: 700; color: #1e3a8a; margin-top: 2px; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 3px; font-size: 8.1pt; background: rgba(255,255,255,0.88); }}
    th {{ background: #0f172a; color: #fff; padding: 4px 6px; text-align: left; font-weight: 700; }}
    td {{ padding: 4px 6px; border-bottom: 1px solid #cbd5e1; vertical-align: top; }}
    tr:nth-child(even) td {{ background: rgba(241,245,249,0.72); }}
    .code-card {{ background: linear-gradient(160deg, #0f172a, #1e293b); color: #e2e8f0; border-radius: 9px; padding: 7px 10px; border: 1.5px solid #0284c7; break-inside: avoid; }}
    .code-hdr {{ font-size: 8.1pt; font-weight: 700; color: #7dd3fc; border-bottom: 1px solid rgba(255,255,255,0.14); padding-bottom: 3px; margin-bottom: 4px; }}
    pre {{ margin: 0; font-family: Consolas, monospace; font-size: 7.2pt; line-height: 1.32; white-space: pre-wrap; }}
    code {{ background: rgba(224,242,254,0.85); color: #0369a1; padding: 0.5px 4px; border-radius: 4px; font-weight: 700; font-family: Consolas, monospace; font-size: 8pt; }}
    .page-break {{ break-before: page; }}
  </style>
</head>
<body>
  <div id="top" class="hero">
    <div class="hero-top">
      <span class="uni-tag">School of Engineering, P P Savani University</span>
      <span class="mod-tag">SEML4212 • MODULE 01 NOTES</span>
    </div>
    <h1>Introduction to Neural Networks (Simple Study Booklet)</h1>
    <p>Presented by: <b>Mr. Rajkumar Sharma</b> &nbsp;|&nbsp; Easy Explanations, Real-Life Stories, Visual Diagrams, Python &amp; Exam Numericals</p>
    <div class="stats-grid">
      <div class="stat-box"><b>Lectures 1–5</b><span>Full CO1 Coverage</span></div>
      <div class="stat-box"><b>z = w·x + b</b><span>Core Neuron Rule</span></div>
      <div class="stat-box"><b>XOR Solved</b><span>MLP Hidden Layer</span></div>
      <div class="stat-box"><b>ReLU / Softmax</b><span>Modern Activations</span></div>
    </div>
  </div>

  <div class="toc-box">
    <div class="toc-title">Quick Study Jump</div>
    <div class="toc-grid">
      <a class="toc-btn g-blue" href="#sec-l1">1. Biological &amp; Artificial</a>
      <a class="toc-btn g-teal" href="#sec-l2">2. Learning &amp; Wiring</a>
      <a class="toc-btn g-indigo" href="#sec-l3">3. Perceptron &amp; XOR</a>
      <a class="toc-btn g-emerald" href="#sec-l4">4. MLP &amp; Forward Pass</a>
      <a class="toc-btn g-violet" href="#sec-l5">5. Activation Functions</a>
      <a class="toc-btn g-amber" href="#sec-labs">6. Python &amp; Exam Pack</a>
    </div>
  </div>

  <div id="sec-l1" class="sec-banner"><span>Lecture 1: Biological to Artificial Neurons &amp; Bias</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="two-col">
    <div class="card sky">
      <div class="card-title"><span class="pill p-blue">Simple Idea</span> Brain Cell → Math Model</div>
      <ul>
        <li><b>Real Life (Hot Tea Cup):</b> Dendrites feel heat → Soma adds warning → Axon fires pulse → Hand pulls back fast!</li>
        <li><b>McCulloch–Pitts (1943):</b> Binary <code>0/1</code> inputs, fixed threshold <code>θ</code> (AND <code>θ=2</code>, OR <code>θ=1</code>), cannot learn.</li>
        <li><b>Artificial Neuron:</b> <code>z = w·x + b</code>, output <code>y = f(z)</code>.</li>
        <li><b>Bias (b):</b> Shifts decision line away from origin <code>(0,0)</code> like <code>c</code> in <code>y=mx+c</code> (strict vs lenient pass cutoff!).</li>
      </ul>
    </div>
    <div class="diag-box">
      <img src="{uri(svgs['b2m'])}" alt="Biology to Math" />
      <div class="diag-cap">Dendrites (x) → Synapse (w) → Soma (Σ + b) → Axon f(z)</div>
    </div>
  </div>
  <div class="two-col" style="margin-top:6px;">
    <div class="card amber">
      <div class="card-title"><span class="pill p-amber">Real-Life Match</span> Cricket Match Decision Example</div>
      <ul>
        <li>Inputs: Good Weather <code>x₁=1</code> (w₁=2), Friends Going <code>x₂=1</code> (w₂=2), Free Time <code>x₃=0</code> (w₃=1), Bias <code>b=−3</code>.</li>
        <li>Compute: <code>z = 2(1) + 2(1) + 1(0) − 3 = +1 ≥ 0</code> → <b>Go to the match!</b> (Rainy day? <code>z=−1 → Stay home</code>.)</li>
      </ul>
    </div>
    <div class="diag-box">
      <img src="{uri(svgs['trad'])}" alt="Traditional vs NN" />
      <div class="diag-cap">Traditional Rules+Data vs Neural Network Examples+Answers</div>
    </div>
  </div>

  <div id="sec-l2" class="sec-banner teal"><span>Lecture 2: Learning Paradigms &amp; Architectures</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="three-col">
    <div class="card sky">
      <div class="card-title"><span class="pill p-blue">Supervised</span> With Answers</div>
      <p style="margin:0;">Learns from labelled examples. Real life: <b>Gmail Spam</b> (Classification) &amp; <b>House Price</b> (Regression).</p>
    </div>
    <div class="card teal">
      <div class="card-title"><span class="pill p-teal">Unsupervised</span> No Answers</div>
      <p style="margin:0;">Finds hidden groups automatically. Real life: <b>Netflix movie genres</b> &amp; <b>Shopping Basket</b> clustering.</p>
    </div>
    <div class="card amber">
      <div class="card-title"><span class="pill p-amber">Reinforcement</span> Rewards</div>
      <p style="margin:0;">Agent acts &amp; gets <code>+</code> reward / <code>−</code> penalty. Real life: <b>Traffic Light AI</b> &amp; <b>Self-Driving Cars</b>.</p>
    </div>
  </div>
  <div class="diag-box" style="margin-top:6px;">
    <img src="{uri(svgs['arch'])}" style="max-height:115px;" alt="Architectures" />
    <div class="diag-cap">Single-Layer Perceptron vs Multilayer Perceptron (MLP) vs Recurrent Memory Loop (RNN)</div>
  </div>

  <div id="sec-l3" class="sec-banner indigo page-break"><span>Lecture 3: Rosenblatt's Perceptron (1958) &amp; XOR Limit</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="two-col">
    <div class="card">
      <div class="card-title"><span class="pill p-indigo">Learning Rule</span> Update Formulas</div>
      <ul>
        <li><b>Prediction:</b> <code>ŷ = 1 if w·x + b ≥ 0 else 0</code> (Loan Approval / Spam filter!).</li>
        <li><b>Error:</b> <code>e = t − ŷ</code> &nbsp;|&nbsp; Update ONLY if <code>e ≠ 0</code>: <code>wᵢ ← wᵢ + η·e·xᵢ</code>, <code>b ← b + η·e</code>.</li>
        <li><b>Worked AND Trace:</b> Start <code>w=(0.2,0.4), b=-0.3, η=0.2</code> → converges in <b>Epoch 3</b> at <code>w=(0.4, 0.2), b=-0.5</code>!</li>
        <li><b>XOR Problem:</b> Opposite staircase light switches sit on opposite corners → <b>No 1 straight line works!</b></li>
      </ul>
    </div>
    <div class="diag-box">
      <img src="{uri(svgs['xor'])}" alt="AND vs XOR" />
      <div class="diag-cap">AND Gate (1 line works ✓) vs XOR Gate (No single straight line ✕)</div>
    </div>
  </div>

  <div id="sec-l4" class="sec-banner emerald"><span>Lecture 4: Multilayer Perceptron (MLP), Forward Pass &amp; Params</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="two-col">
    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Worked Forward Pass</span> 2-2-1 Sigmoid (x=[1, 0.5])</div>
      <ul>
        <li><b>XOR Solved:</b> <code>XOR = AND(OR, NAND)</code> → two hidden neurons fold opposite points together!</li>
        <li><b>Hidden h₁:</b> <code>z₁ = 0.4(1)+0.2(0.5)+0.1 = 0.6</code> → <code>σ(0.6) = 0.646</code></li>
        <li><b>Hidden h₂:</b> <code>z₂ = −0.3(1)+0.6(0.5)+0 = 0.0</code> → <code>σ(0.0) = 0.500</code></li>
        <li><b>Output ŷ:</b> <code>z = 0.7(0.646)−0.5(0.5)+0.2 = 0.402</code> → <code>σ(0.402) = 0.599</code> (Class 1!).</li>
        <li><b>Param Count:</b> <code>(inputs × neurons) + neurons</code> (e.g. <code>784→128→64→10 = 109,386</code>).</li>
      </ul>
    </div>
    <div class="diag-box">
      <img src="{uri(svgs['digits'])}" alt="What Layers Learn" />
      <div class="diag-cap">Real Life: Early edges → Middle loops → Recognized Handwritten Digit!</div>
    </div>
  </div>

  <div id="sec-l5" class="sec-banner violet"><span>Lecture 5: Activation Functions &amp; Softmax</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="two-col">
    <table>
      <thead><tr><th>Function</th><th>Formula &amp; Analogy</th><th>Range</th><th>Use</th></tr></thead>
      <tbody>
        <tr><td><b>Step</b></td><td><code>1 if z≥0 else 0</code> (Light switch)</td><td><code>{{0, 1}}</code></td><td>Perceptron</td></tr>
        <tr><td><b>Sigmoid</b></td><td><code>1/(1+e⁻ᶻ)</code> (Rain %)</td><td><code>(0,1)</code></td><td>Binary out</td></tr>
        <tr><td><b>Tanh</b></td><td><code>(eᶻ−e⁻ᶻ)/(eᶻ+e⁻ᶻ)</code> (Mood)</td><td><code>(−1,1)</code></td><td>RNN hidden</td></tr>
        <tr><td><b>ReLU</b></td><td><code>max(0, z)</code> (Speedometer)</td><td><code>[0,∞)</code></td><td>Default hidden</td></tr>
        <tr><td><b>Leaky</b></td><td><code>max(0.01z, z)</code> (Pilot light)</td><td><code>(−∞,∞)</code></td><td>Fixes dead ReLU</td></tr>
        <tr><td><b>Softmax</b></td><td><code>e^zᵢ / Σe^zⱼ</code> (Vote %)</td><td><code>Σ=1</code></td><td>Multi-class out</td></tr>
      </tbody>
    </table>
    <div class="diag-box">
      <img src="{uri(svgs['softmax'])}" alt="Softmax Bar Chart" />
      <div class="diag-cap">Softmax Turns [2.0, 1.0, 0.1] into Cat 65.9% • Dog 24.2% • Bird 9.9%</div>
    </div>
  </div>

  <div id="sec-labs" class="sec-banner page-break"><span>Verified Python Labs &amp; Exam Practice Pack</span><a class="back-link" href="#top">↑ Top</a></div>
  <div class="two-col">
    <div class="code-card">
      <div class="code-hdr">Lab 1 • Perceptron AND Trainer (Epoch 3: w=(0.4, 0.2), b=-0.5)</div>
      <pre>def step(z): return 1 if z &gt;= 0 else 0
data = [((0,0),0), ((0,1),0), ((1,0),0), ((1,1),1)]
w1, w2, b, lr = 0.2, 0.4, -0.3, 0.2
for epoch in range(1, 10):
    errors = 0
    for (x1, x2), t in data:
        e = t - step(w1*x1 + w2*x2 + b)
        if e != 0: w1+=lr*e*x1; w2+=lr*e*x2; b+=lr*e; errors+=1
    if errors == 0: print(epoch, round(w1,1), round(w2,1), round(b,1)); break</pre>
    </div>
    <div class="code-card">
      <div class="code-hdr">Lab 2 • Activations &amp; 2-2-1 MLP Forward Pass (y_hat=0.599)</div>
      <pre>import math
def sigmoid(z): return 1 / (1 + math.exp(-z))
def softmax(zs):
    exps = [math.exp(z) for z in zs]
    return [round(e / sum(exps), 3) for e in exps]
h1 = sigmoid(0.4*1.0 + 0.2*0.5 + 0.1)
h2 = sigmoid(-0.3*1.0 + 0.6*0.5)
y_hat = sigmoid(0.7*h1 - 0.5*h2 + 0.2)
print(round(y_hat, 3), softmax([2.0, 1.0, 0.1]))</pre>
    </div>
  </div>

  <div class="two-col" style="margin-top:8px;">
    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Exam Numericals</span> Worked Step-by-Step Solutions</div>
      <ul>
        <li><b>Num 1:</b> <code>x=[1,-2,3], w=[0.5,0.25,-1], b=0.5</code> → <code>z = −2.5</code>.<br/><code>Step = 0</code> &nbsp;|&nbsp; <code>Sigmoid = 0.076</code> &nbsp;|&nbsp; <code>ReLU = 0</code>.</li>
        <li><b>Num 2 (OR, η=1):</b> Start <code>[0,0], b=0</code> → Ep1: b=-1, w₂=1,b=0; Ep2: b=-1, w₁=1,b=0; Ep3: b=-1; Ep4: 0 errors → <code>w=[1,1], b=−1</code>.</li>
        <li><b>Num 3 (20-16-8-1 MLP):</b> <code>(20×16+16) + (16×8+8) + (8×1+1) = 336+136+9 = 481 trainable parameters</code>.</li>
      </ul>
    </div>
    <div class="card amber">
      <div class="card-title"><span class="pill p-amber">Practice Bank</span> University Exam Questions</div>
      <ul>
        <li><b>2-Mark Questions:</b> Define Perceptron; Supervised vs Unsupervised; Role of Bias; Sigmoid &amp; Tanh ranges.</li>
        <li><b>5-Mark Questions:</b> Biological vs Artificial Neuron (hot tea analogy); XOR problem &amp; MLP solution; Compare Sigmoid, Tanh &amp; ReLU.</li>
        <li><b>Reading Reference:</b> Goodfellow et al. (<i>Deep Learning</i> Ch. 1, 6.1–6.3) &amp; Chollet (<i>DL with Python</i> Ch. 1–2).</li>
      </ul>
    </div>
  </div>

  <div class="card sky" style="margin-top:6px;">
    <div class="card-title"><span class="pill p-blue">Glossary</span> 10 Must-Know Terms in Plain English</div>
    <p style="margin:0;">
      <b>Neuron:</b> computes <code>z = w·x + b</code> and <code>y = f(z)</code> •
      <b>Weight (w):</b> input importance •
      <b>Bias (b):</b> threshold shift •
      <b>Learning Rate (η):</b> step size •
      <b>Epoch:</b> 1 full pass over dataset •
      <b>Linearly Separable:</b> splittable by 1 line •
      <b>Hidden Layer:</b> builds new patterns •
      <b>MLP:</b> multi-layer feedforward net •
      <b>Forward Pass:</b> left-to-right prediction •
      <b>Softmax:</b> scores → probabilities summing to 1.
    </p>
  </div>
</body>
</html>"""

    html_p = os.path.join(temp_dir, "nndl_m1_notes.html")
    raw_p = os.path.join(temp_dir, "nndl_m1_raw.pdf")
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
        page.insert_text(pymupdf.Point(37, y), "School of Engineering, P.P. Savani University  |  SEML4212: Neural Networks & Deep Learning (MOD-01)  |  RKS", fontname="helv", fontsize=8.0, color=(0.35, 0.42, 0.50))
        lbl = f"Page {pi} of {tot}"
        lw = pymupdf.get_text_length(lbl, fontname="hebo", fontsize=8.4)
        page.insert_text(pymupdf.Point(r.width - 37 - lw, y), lbl, fontname="hebo", fontsize=8.4, color=(0.31, 0.27, 0.90))

    toc_targets = [
        (1, "MOD-01: Introduction to Neural Networks", "Introduction to Neural Networks"),
        (1, "Lecture 1: Biological to Artificial Neurons", "Lecture 1: Biological"),
        (1, "Lecture 2: Learning Paradigms & Architectures", "Lecture 2: Learning"),
        (1, "Lecture 3: Perceptron & XOR Limit", "Lecture 3: Rosenblatt"),
        (1, "Lecture 4: MLP, Forward Pass & Params", "Lecture 4: Multilayer"),
        (1, "Lecture 5: Activation Functions & Softmax", "Lecture 5: Activation"),
        (1, "Python Labs & Exam Numericals", "Verified Python Labs"),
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
    media_dir = os.path.join(temp_dir, "nndl_m1_media")
    subj_out = os.path.join(root, "output", "SEML4212_Neural_Networks_and_Deep_Learning")
    out_pptx = os.path.join(subj_out, "slides", "MOD-01 - Introduction to Neural Networks - Slides.pptx")
    out_pdf = os.path.join(subj_out, "pdf", "MOD-01 - Introduction to Neural Networks Notes.pdf")

    chrome_bin = find_chrome()
    svgs = build_cambria_diagrams(chrome_bin, temp_dir)
    nslides = build_pptx(root, temp_dir, media_dir, svgs, out_pptx)
    npages, ntoc = build_notes_pdf(root, temp_dir, media_dir, svgs, chrome_bin, out_pdf)
    print(f"Built PPTX: {out_pptx} ({nslides} slides)")
    print(f"Built Notes PDF: {out_pdf} ({npages} A4 pages, {ntoc} TOC bookmarks)")


if __name__ == "__main__":
    main()
