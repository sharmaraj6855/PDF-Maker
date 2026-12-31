"""Generate 17 transparent 32-bit RGBA 3D SVGs for SEML4212 NNDL Module 3 (Deep Learning Basics).
Maintains strictly professional academic terminology, Cambria typography, cool 3D gradients,
transparent chart panels, and full coverage of all reference & syllabus concepts."""
from __future__ import annotations

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ds_svg_diagrams import render_svg_batch


def _bipartite_edges(x1: int, ys1: list[int], x2: int, ys2: list[int], stroke: str = "#64748b", width: float = 1.4, opacity: float = 0.65) -> str:
    parts = []
    for y1 in ys1:
        for y2 in ys2:
            parts.append(
                f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{width}" stroke-opacity="{opacity}"/>'
            )
    return "\n  ".join(parts)


def _node_circles(x: int, ys: list[int], r: int, fill: str, stroke: str = "#0f294a") -> str:
    return "\n  ".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>' for y in ys
    )


def _ellipse_contours(cx: int, cy: int, rx_list=(108, 84, 60, 38, 18), ry_list=(46, 35, 24, 15, 7)) -> str:
    return "\n  ".join(
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-opacity="0.72"/>'
        for rx, ry in zip(rx_list, ry_list)
    )


def _sigmoid_curve_svg() -> str:
    def px(z: float) -> float:
        return 120.0 + (z + 6.0) / 12.0 * 840.0

    def py(val: float) -> float:
        return 290.0 - val * 220.0

    sig_pts, deriv_pts = [], []
    for k in range(121):
        z = -6.0 + k * 0.1
        s = 1.0 / (1.0 + math.exp(-z))
        ds = s * (1.0 - s)
        sig_pts.append(f"{px(z):.1f},{py(s):.1f}")
        deriv_pts.append(f"{px(z):.1f},{py(ds):.1f}")

    y_025 = py(0.25)
    y_100 = py(1.0)
    return f"""
  <text x="540" y="34" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Sigmoid Activation σ(z) vs. Derivative σ'(z) — Maximum Slope = 0.25</text>

  <rect x="120" y="64" width="210" height="226" rx="8" fill="#c41414" fill-opacity="0.05"/>
  <rect x="750" y="64" width="210" height="226" rx="8" fill="#c41414" fill-opacity="0.05"/>
  <text x="225" y="92" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Negative Saturation (z ≤ −3)</text>
  <text x="225" y="112" text-anchor="middle" font-size="13.5" fill="#7f1d1d">Derivative σ'(z) ≈ 0</text>
  <text x="855" y="256" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Positive Saturation (z ≥ +3)</text>
  <text x="855" y="276" text-anchor="middle" font-size="13.5" fill="#7f1d1d">At z = 5, σ'(z) = 0.007</text>

  <line x1="120" y1="{y_025:.1f}" x2="960" y2="{y_025:.1f}" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="6,5"/>
  <line x1="120" y1="{y_100:.1f}" x2="960" y2="{y_100:.1f}" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="6,5"/>

  <line x1="115" y1="290" x2="985" y2="290" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <line x1="540" y1="298" x2="540" y2="52" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>

  <text x="120" y="316" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">−6</text>
  <text x="330" y="316" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">−3</text>
  <text x="540" y="316" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">0</text>
  <text x="750" y="316" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">+3</text>
  <text x="960" y="316" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">+6</text>
  <text x="996" y="295" font-size="16" font-weight="bold" fill="#0f294a">z</text>

  <text x="106" y="295" text-anchor="end" font-size="14.5" font-weight="bold" fill="#0f294a">0</text>
  <text x="106" y="{y_025+5:.1f}" text-anchor="end" font-size="14.5" font-weight="bold" fill="#c41414">0.25</text>
  <text x="106" y="{y_100+5:.1f}" text-anchor="end" font-size="14.5" font-weight="bold" fill="#0369a1">1.0</text>

  <polyline points="{' '.join(sig_pts)}" fill="none" stroke="#0369a1" stroke-width="4.5" stroke-linecap="round"/>
  <polyline points="{' '.join(deriv_pts)}" fill="none" stroke="#c41414" stroke-width="4" stroke-dasharray="8,5" stroke-linecap="round"/>

  <circle cx="540" cy="{y_025:.1f}" r="9" fill="#c41414" stroke="#ffffff" stroke-width="2.5"/>
  <rect x="562" y="182" width="246" height="44" rx="10" fill="none" stroke="#c41414" stroke-width="2.2"/>
  <text x="685" y="209" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#c41414">Peak σ'(0) = 0.25 (Upper Bound)</text>

  <rect x="738" y="114" width="212" height="42" rx="10" fill="none" stroke="#0369a1" stroke-width="2.2"/>
  <text x="844" y="140" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0369a1">σ(z) = 1 / (1 + e⁻ᶻ)</text>
  <text x="540" y="356" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Even at its optimal center (z = 0), Sigmoid attenuates backpropagated gradients by at least 4× per layer.</text>
"""


def _measured_10layer_bars_svg() -> str:
    bars = []
    relu_logs = [-0.42, -0.10, -0.05, -0.06, -0.04, -0.07, -0.05, -0.08, -0.12, -0.25]
    sig_logs = [-8.1, -6.5, -5.6, -4.9, -4.2, -3.5, -2.8, -2.1, -1.5, -0.95]

    for idx in range(10):
        layer_num = idx + 1
        cx = 152 + idx * 62
        s_top = 78.0 - sig_logs[idx] * 24.0
        s_h = max(6.0, 294.0 - s_top)
        bars.append(f'<rect x="{cx - 21}" y="{s_top:.1f}" width="19" height="{s_h:.1f}" rx="3" fill="#c41414"/>')
        r_top = 78.0 - relu_logs[idx] * 24.0
        r_h = max(10.0, 294.0 - r_top)
        bars.append(f'<rect x="{cx + 2}" y="{r_top:.1f}" width="19" height="{r_h:.1f}" rx="3" fill="#0369a1"/>')
        bars.append(f'<text x="{cx}" y="316" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">{layer_num}</text>')

    return f"""
  <text x="540" y="34" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Measured Gradient Size Across 10 Layers (Log Scale)</text>

  <line x1="110" y1="78" x2="755" y2="78" stroke="#cbd5e1" stroke-width="1.5"/>
  <line x1="110" y1="150" x2="755" y2="150" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="5,4"/>
  <line x1="110" y1="222" x2="755" y2="222" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="5,4"/>
  <line x1="110" y1="294" x2="765" y2="294" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <line x1="110" y1="294" x2="110" y2="56" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>

  <text x="100" y="83" text-anchor="end" font-size="14.5" font-weight="bold" fill="#0f294a">1</text>
  <text x="100" y="155" text-anchor="end" font-size="14.5" font-weight="bold" fill="#0f294a">10⁻³</text>
  <text x="100" y="227" text-anchor="end" font-size="14.5" font-weight="bold" fill="#0f294a">10⁻⁶</text>
  <text x="100" y="298" text-anchor="end" font-size="14.5" font-weight="bold" fill="#c41414">10⁻⁹</text>

  {''.join(bars)}

  <text x="430" y="346" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Layer Index (1 = Input-Side Layer, 10 = Output-Side Layer)</text>

  <rect x="782" y="76" width="272" height="104" rx="12" fill="none" stroke="#c41414" stroke-width="2.2"/>
  <rect x="802" y="90" width="20" height="16" rx="3" fill="#c41414"/>
  <text x="832" y="104" font-size="16" font-weight="bold" fill="#c41414">Sigmoid Activation</text>
  <text x="918" y="134" text-anchor="middle" font-size="14" fill="#0f294a">Layer 1 gradient is ~6×10⁶×</text>
  <text x="918" y="158" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">smaller → early layers stall</text>

  <rect x="782" y="200" width="272" height="104" rx="12" fill="none" stroke="#0369a1" stroke-width="2.2"/>
  <rect x="802" y="214" width="20" height="16" rx="3" fill="#0369a1"/>
  <text x="832" y="228" font-size="16" font-weight="bold" fill="#0369a1">ReLU + He Initialization</text>
  <text x="918" y="258" text-anchor="middle" font-size="14" fill="#0f294a">Preserves uniform gradient</text>
  <text x="918" y="282" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">scale across all 10 layers</text>
"""


def get_nndl_m3_svgs() -> list[tuple[str, int, int, str]]:
    svgs: list[tuple[str, int, int, str]] = []

    # 1. Cover Hero (640 x 445) — Clean scientific deep network + loss descent matching Module 2 simplicity
    svgs.append(("cover_nndl_m3_hero", 640, 445, """
  <!-- Clean 4-Layer Deep Network (Left) -->
  <line x1="92" y1="145" x2="188" y2="112" stroke="#0369a1" stroke-width="2"/>
  <line x1="92" y1="145" x2="188" y2="188" stroke="#0369a1" stroke-width="2"/>
  <line x1="92" y1="145" x2="188" y2="264" stroke="#0369a1" stroke-width="2"/>
  <line x1="92" y1="225" x2="188" y2="112" stroke="#0369a1" stroke-width="2"/>
  <line x1="92" y1="225" x2="188" y2="188" stroke="#0369a1" stroke-width="2"/>
  <line x1="92" y1="225" x2="188" y2="264" stroke="#0369a1" stroke-width="2"/>
  <line x1="92" y1="225" x2="188" y2="340" stroke="#0369a1" stroke-width="2"/>
  <line x1="92" y1="305" x2="188" y2="188" stroke="#0369a1" stroke-width="2"/>
  <line x1="92" y1="305" x2="188" y2="264" stroke="#0369a1" stroke-width="2"/>
  <line x1="92" y1="305" x2="188" y2="340" stroke="#0369a1" stroke-width="2"/>

  <line x1="188" y1="112" x2="286" y2="148" stroke="#0d7377" stroke-width="2"/>
  <line x1="188" y1="188" x2="286" y2="148" stroke="#0d7377" stroke-width="2"/>
  <line x1="188" y1="188" x2="286" y2="225" stroke="#0d7377" stroke-width="2"/>
  <line x1="188" y1="264" x2="286" y2="225" stroke="#0d7377" stroke-width="2"/>
  <line x1="188" y1="264" x2="286" y2="302" stroke="#0d7377" stroke-width="2"/>
  <line x1="188" y1="340" x2="286" y2="302" stroke="#0d7377" stroke-width="2"/>

  <line x1="286" y1="148" x2="366" y2="225" stroke="#15803d" stroke-width="2.4"/>
  <line x1="286" y1="225" x2="366" y2="225" stroke="#15803d" stroke-width="2.4"/>
  <line x1="286" y1="302" x2="366" y2="225" stroke="#15803d" stroke-width="2.4"/>

  <circle cx="92" cy="145" r="18" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <circle cx="92" cy="225" r="18" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>
  <circle cx="92" cy="305" r="18" fill="#e0f2fe" stroke="#0f294a" stroke-width="2"/>

  <circle cx="188" cy="112" r="16" fill="#0369a1"/>
  <circle cx="188" cy="188" r="16" fill="#0369a1"/>
  <circle cx="188" cy="264" r="16" fill="#0369a1"/>
  <circle cx="188" cy="340" r="16" fill="#0369a1"/>

  <circle cx="286" cy="148" r="16" fill="#0d7377"/>
  <circle cx="286" cy="225" r="16" fill="#0d7377"/>
  <circle cx="286" cy="302" r="16" fill="#0d7377"/>

  <circle cx="366" cy="225" r="21" fill="#15803d"/>
  <text x="366" y="231" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">ŷ</text>

  <line x1="395" y1="225" x2="432" y2="225" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>

  <!-- Clean Loss Valley Optimization Curve (Right) -->
  <path d="M 446 135 Q 530 355 612 135" fill="none" stroke="#0f294a" stroke-width="3.6"/>
  <path d="M 456 146 Q 486 240 530 245" fill="none" stroke="#c41414" stroke-width="3.2" stroke-dasharray="5,4" marker-end="url(#arrR)"/>
  <circle cx="456" cy="146" r="8" fill="#c41414"/>
  <circle cx="530" cy="245" r="10" fill="#15803d"/>
  <text x="530" y="280" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">Minimum Loss</text>
  <text x="530" y="108" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Optimization</text>
  <text x="228" y="390" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Deep Stacked Layers  →  Loss Minimization</text>
"""))

    # 2. Shallow (3->9->1) vs Deep (3->4->4->4->4->1) Topology
    sh_in = [132, 195, 258]
    sh_hid = [86 + i * 27 for i in range(9)]
    sh_out = [195]
    dp_xs = [615, 700, 785, 870, 955, 1028]
    dp_mid = [114, 168, 222, 276]
    svgs.append(("nndl_m3_shallow_vs_deep_net", 1080, 390, f"""
  <text x="260" y="34" text-anchor="middle" font-size="19.5" font-weight="bold" fill="#c41414">Shallow Architecture (1 Hidden Layer)</text>
  {_bipartite_edges(90, sh_in, 260, sh_hid, "#64748b", 1.2, 0.55)}
  {_bipartite_edges(260, sh_hid, 425, sh_out, "#0369a1", 1.3, 0.65)}
  {_node_circles(90, sh_in, 15, "#e0f2fe", "#0f294a")}
  {_node_circles(260, sh_hid, 10, "#fee2e2", "#c41414")}
  {_node_circles(425, sh_out, 16, "#dcfce7", "#15803d")}
  <text x="260" y="348" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Requires large width to model complex non-linear rules</text>

  <line x1="540" y1="22" x2="540" y2="365" stroke="#cbd5e1" stroke-width="2.2"/>

  <text x="820" y="34" text-anchor="middle" font-size="19.5" font-weight="bold" fill="#15803d">Deep Architecture (2+ Stacked Hidden Layers)</text>
  {_bipartite_edges(dp_xs[0], sh_in, dp_xs[1], dp_mid, "#0369a1", 1.2, 0.6)}
  {_bipartite_edges(dp_xs[1], dp_mid, dp_xs[2], dp_mid, "#0d7377", 1.2, 0.6)}
  {_bipartite_edges(dp_xs[2], dp_mid, dp_xs[3], dp_mid, "#0d7377", 1.2, 0.6)}
  {_bipartite_edges(dp_xs[3], dp_mid, dp_xs[4], dp_mid, "#6d28d9", 1.2, 0.6)}
  {_bipartite_edges(dp_xs[4], dp_mid, dp_xs[5], sh_out, "#15803d", 1.5, 0.7)}
  {_node_circles(dp_xs[0], sh_in, 14, "#e0f2fe", "#0f294a")}
  {_node_circles(dp_xs[1], dp_mid, 13, "#ccfbf1", "#0d7377")}
  {_node_circles(dp_xs[2], dp_mid, 13, "#ccfbf1", "#0d7377")}
  {_node_circles(dp_xs[3], dp_mid, 13, "#ede9fe", "#6d28d9")}
  {_node_circles(dp_xs[4], dp_mid, 13, "#ede9fe", "#6d28d9")}
  {_node_circles(dp_xs[5], sh_out, 16, "#15803d", "#0f294a")}
  <text x="820" y="348" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#15803d">Sequential hidden layers build abstractions step by step</text>
"""))

    # 3. Hierarchical Representation Learning (1080 x 390)
    svgs.append(("nndl_m3_shallow_vs_deep", 1080, 390, """
  <text x="540" y="34" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Hierarchical Feature Learning Across Deep Network Layers</text>
  <rect x="35" y="68" width="175" height="230" rx="14" fill="#0f294a"/>
  <text x="122" y="148" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Input Data</text>
  <text x="122" y="182" text-anchor="middle" font-size="15" fill="#ffffff">(Raw Pixels)</text>
  <text x="122" y="216" text-anchor="middle" font-size="14.5" fill="#93c5fd">Vector a[0] = x</text>
  <line x1="215" y1="183" x2="255" y2="183" stroke="#0369a1" stroke-width="3.5" marker-end="url(#arrB)"/>

  <rect x="262" y="88" width="185" height="190" rx="14" fill="#0369a1"/>
  <text x="354" y="156" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">Layer 1: Edges</text>
  <text x="354" y="188" text-anchor="middle" font-size="14.5" fill="#e0f2fe">Lines &amp; Corners</text>
  <text x="354" y="218" text-anchor="middle" font-size="14.5" fill="#fde68a">Low-level features</text>
  <line x1="452" y1="183" x2="492" y2="183" stroke="#0d7377" stroke-width="3.5" marker-end="url(#arrT)"/>

  <rect x="498" y="88" width="195" height="190" rx="14" fill="#0d7377"/>
  <text x="595" y="156" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">Layer 2: Shapes</text>
  <text x="595" y="188" text-anchor="middle" font-size="14.5" fill="#ccfbf1">Eyes, Ears, Wheels</text>
  <text x="595" y="218" text-anchor="middle" font-size="14.5" fill="#fde68a">Mid-level motifs</text>
  <line x1="698" y1="183" x2="738" y2="183" stroke="#6d28d9" stroke-width="3.5" marker-end="url(#arr)"/>

  <rect x="744" y="88" width="185" height="190" rx="14" fill="#6d28d9"/>
  <text x="836" y="156" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">Layer 3: Objects</text>
  <text x="836" y="188" text-anchor="middle" font-size="14.5" fill="#ede9fe">Complete Concepts</text>
  <text x="836" y="218" text-anchor="middle" font-size="14.5" fill="#fde68a">High-level semantics</text>
  <line x1="934" y1="183" x2="972" y2="183" stroke="#15803d" stroke-width="3.5" marker-end="url(#arrG)"/>

  <circle cx="1020" cy="183" r="40" fill="#15803d"/><text x="1020" y="189" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Class ŷ</text>
  <text x="540" y="346" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">Each deeper layer composes simpler learned representations into higher-order concepts.</text>
"""))

    # 4. Forward Propagation Layer by Layer (a[0]=x -> L1 -> L2 -> L3 -> output a[4]=ŷ)
    lx = [95, 225, 355, 485, 610]
    ly_in = [110, 185, 260]
    ly_hid = [86, 152, 218, 284]
    ly_out = [140, 230]
    svgs.append(("nndl_m3_layer_by_layer", 1080, 390, f"""
  <text x="540" y="34" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Forward Propagation Through a 4-Layer Deep Neural Network</text>
  {_bipartite_edges(lx[0], ly_in, lx[1], ly_hid, "#0369a1", 1.5, 0.58)}
  {_bipartite_edges(lx[1], ly_hid, lx[2], ly_hid, "#0d7377", 1.5, 0.58)}
  {_bipartite_edges(lx[2], ly_hid, lx[3], ly_hid, "#6d28d9", 1.5, 0.58)}
  {_bipartite_edges(lx[3], ly_hid, lx[4], ly_out, "#15803d", 1.8, 0.70)}
  {_node_circles(lx[0], ly_in, 15, "#e0f2fe", "#0f294a")}
  {_node_circles(lx[1], ly_hid, 14, "#ccfbf1", "#0d7377")}
  {_node_circles(lx[2], ly_hid, 14, "#e0f2fe", "#0369a1")}
  {_node_circles(lx[3], ly_hid, 14, "#ede9fe", "#6d28d9")}
  {_node_circles(lx[4], ly_out, 16, "#dcfce7", "#15803d")}

  <text x="{lx[0]}" y="330" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">Input a[0] = x</text>
  <text x="{lx[1]}" y="330" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0d7377">Hidden Layer 1</text>
  <text x="{lx[2]}" y="330" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0369a1">Hidden Layer 2</text>
  <text x="{lx[3]}" y="330" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#6d28d9">Hidden Layer 3</text>
  <text x="{lx[4]}" y="330" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">Output a[4] = ŷ</text>

  <rect x="688" y="72" width="360" height="94" rx="14" fill="#0f294a"/>
  <text x="868" y="110" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#5eead4">z[l] = W[l] · a[l−1] + b[l]</text>
  <text x="868" y="144" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#fde68a">a[l] = g(z[l])</text>

  <rect x="688" y="186" width="360" height="148" rx="14" fill="none" stroke="#0369a1" stroke-width="2.2"/>
  <text x="868" y="218" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Matrix Dimensions for Layer l = 1..L:</text>
  <text x="868" y="248" text-anchor="middle" font-size="14.5" fill="#1e293b">• Weight Matrix W[l] shape: n[l] × n[l−1]</text>
  <text x="868" y="276" text-anchor="middle" font-size="14.5" fill="#1e293b">• Bias Vector b[l] length: n[l]</text>
  <text x="868" y="304" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0d7377">• Output a[l] feeds Layer (l + 1)</text>
"""))

    # 5. MNIST Parameter Pipeline (1080 x 390)
    svgs.append(("nndl_m3_param_count", 1080, 390, """
  <text x="540" y="34" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Parameter Calculation: 784 → 256 → 128 → 64 → 10 Classification Network</text>
  <rect x="28" y="88" width="128" height="190" rx="14" fill="#0f294a"/>
  <text x="92" y="150" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Input</text>
  <text x="92" y="182" text-anchor="middle" font-size="20" font-weight="bold" fill="#ffffff">784</text>
  <text x="92" y="214" text-anchor="middle" font-size="13.5" fill="#93c5fd">28×28 pixels</text>
  <text x="92" y="242" text-anchor="middle" font-size="13" fill="#fde68a">0 params</text>
  <line x1="160" y1="183" x2="208" y2="183" stroke="#0369a1" stroke-width="3.2" marker-end="url(#arrB)"/>

  <rect x="214" y="76" width="176" height="214" rx="14" fill="#0369a1"/>
  <text x="302" y="114" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Hidden 1 (256)</text>
  <text x="302" y="148" text-anchor="middle" font-size="14" fill="#e0f2fe">W[1]: 256 × 784</text>
  <text x="302" y="176" text-anchor="middle" font-size="14" fill="#e0f2fe">b[1]: +256 biases</text>
  <rect x="232" y="198" width="140" height="44" rx="8" fill="#0f294a"/>
  <text x="302" y="226" text-anchor="middle" font-size="16" font-weight="bold" fill="#fde68a">200,960</text>
  <text x="302" y="268" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#ffffff">82.8% of weights</text>
  <line x1="394" y1="183" x2="438" y2="183" stroke="#0d7377" stroke-width="3.2" marker-end="url(#arrT)"/>

  <rect x="444" y="88" width="166" height="190" rx="14" fill="#0d7377"/>
  <text x="527" y="124" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Hidden 2 (128)</text>
  <text x="527" y="156" text-anchor="middle" font-size="14" fill="#ccfbf1">W[2]: 128 × 256</text>
  <text x="527" y="182" text-anchor="middle" font-size="14" fill="#ccfbf1">b[2]: +128 biases</text>
  <rect x="462" y="204" width="130" height="42" rx="8" fill="#0f294a"/>
  <text x="527" y="231" text-anchor="middle" font-size="16" font-weight="bold" fill="#5eead4">32,896</text>
  <line x1="614" y1="183" x2="658" y2="183" stroke="#6d28d9" stroke-width="3.2" marker-end="url(#arr)"/>

  <rect x="664" y="98" width="156" height="170" rx="14" fill="#6d28d9"/>
  <text x="742" y="132" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Hidden 3 (64)</text>
  <text x="742" y="162" text-anchor="middle" font-size="14" fill="#ede9fe">W[3]: 64 × 128</text>
  <text x="742" y="188" text-anchor="middle" font-size="14" fill="#ede9fe">b[3]: +64 biases</text>
  <rect x="682" y="206" width="120" height="40" rx="8" fill="#0f294a"/>
  <text x="742" y="232" text-anchor="middle" font-size="16" font-weight="bold" fill="#fde68a">8,256</text>
  <line x1="824" y1="183" x2="868" y2="183" stroke="#15803d" stroke-width="3.2" marker-end="url(#arrG)"/>

  <rect x="874" y="108" width="176" height="150" rx="14" fill="#15803d"/>
  <text x="962" y="140" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Output (10)</text>
  <text x="962" y="168" text-anchor="middle" font-size="14" fill="#dcfce7">W[4]: 10×64 + 10</text>
  <rect x="894" y="188" width="136" height="42" rx="8" fill="#0f294a"/>
  <text x="962" y="215" text-anchor="middle" font-size="16" font-weight="bold" fill="#6ee7b7">650 params</text>

  <rect x="190" y="314" width="700" height="52" rx="12" fill="none" stroke="#c41414" stroke-width="2.2"/>
  <text x="540" y="346" text-anchor="middle" font-size="17.5" font-weight="bold" fill="#c41414">Total Trainable = 200,960 + 32,896 + 8,256 + 650 = 242,762  (+512 BN = 243,274)</text>
"""))

    # 6. Vanishing Gradient Chain Rule (1080 x 390)
    svgs.append(("nndl_m3_vanishing_grad", 1080, 390, """
  <text x="540" y="34" text-anchor="middle" font-size="20" font-weight="bold" fill="#c41414">Backpropagation Chain Rule: Exponential Signal Attenuation with Sigmoid</text>
  <rect x="52" y="76" width="175" height="82" rx="12" fill="none" stroke="#c41414" stroke-width="2.2"/>
  <text x="139" y="110" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#c41414">Layer 1 Gradient</text>
  <text x="139" y="138" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">0.0039 (Near Zero)</text>
  <line x1="286" y1="117" x2="234" y2="117" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>
  <rect x="292" y="76" width="175" height="82" rx="12" fill="none" stroke="#b45309" stroke-width="2.2"/>
  <text x="379" y="110" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#b45309">Layer 2 Gradient</text>
  <text x="379" y="138" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">0.0156 (Minimal)</text>
  <line x1="526" y1="117" x2="474" y2="117" stroke="#b45309" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="532" y="76" width="175" height="82" rx="12" fill="none" stroke="#0369a1" stroke-width="2.2"/>
  <text x="619" y="110" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#0369a1">Layer 3 Gradient</text>
  <text x="619" y="138" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">0.0625 (Reduced)</text>
  <line x1="766" y1="117" x2="714" y2="117" stroke="#0369a1" stroke-width="3" marker-end="url(#arrB)"/>
  <rect x="772" y="76" width="248" height="82" rx="12" fill="#0f294a"/>
  <text x="896" y="110" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#5eead4">Output Layer Error</text>
  <text x="896" y="138" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">Max σ'(z) = 0.25 at z = 0</text>

  <text x="540" y="210" text-anchor="middle" font-size="19" font-weight="bold" fill="#15803d">ReLU Advantage: Derivative Equals 1.0 for All Positive z</text>
  <rect x="90" y="236" width="900" height="74" rx="14" fill="#15803d"/>
  <text x="540" y="278" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">∂L/∂w₁ = 1.0 × 1.0 × 1.0 × ∂L/∂ŷ   →   Error Signal Reaches Early Layers Unattenuated</text>
  <text x="540" y="346" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Maintaining local derivative products near 1.0 preserves stable gradient flow across deep architectures.</text>
"""))

    # 7. Sigmoid & Derivative Curve
    svgs.append(("nndl_m3_sigmoid_slope_curve", 1080, 390, _sigmoid_curve_svg()))

    # 8. Measured 10-Layer Grouped Log-Scale Bar Chart
    svgs.append(("nndl_m3_measured_10layer", 1080, 390, _measured_10layer_bars_svg()))

    # 9. Exploding Gradient Clipping + Skip Highway (1080 x 380)
    svgs.append(("nndl_m3_exploding_grad", 1080, 380, """
  <text x="275" y="36" text-anchor="middle" font-size="19" font-weight="bold" fill="#c41414">1. Gradient Clipping (Norm Rescaling)</text>
  <line x1="65" y1="50" x2="485" y2="50" stroke="#c41414" stroke-width="2.5"/>
  <rect x="75" y="76" width="400" height="62" rx="12" fill="#c41414"/>
  <text x="275" y="112" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Gradient Norm ||g|| = 450 &gt; Threshold c = 1.0</text>
  <line x1="275" y1="142" x2="275" y2="184" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="75" y="188" width="400" height="64" rx="12" fill="#0f294a"/>
  <text x="275" y="226" text-anchor="middle" font-size="16" font-weight="bold" fill="#5eead4">Rescale: g ← g × (1.0 / ||g||)  [Direction Preserved]</text>
  <text x="275" y="294" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Prevents numerical overflow (NaN) during large spikes</text>

  <line x1="540" y1="24" x2="540" y2="356" stroke="#cbd5e1" stroke-width="2"/>

  <text x="805" y="36" text-anchor="middle" font-size="19" font-weight="bold" fill="#0369a1">2. Residual Skip Block: y = F(x) + x</text>
  <line x1="600" y1="50" x2="1010" y2="50" stroke="#0369a1" stroke-width="2.5"/>
  <circle cx="620" cy="180" r="28" fill="#0369a1"/><text x="620" y="186" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">x</text>
  <line x1="650" y1="180" x2="725" y2="180" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="730" y="142" width="175" height="76" rx="12" fill="#0d7377"/>
  <text x="817" y="186" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Residual F(x)</text>
  <line x1="908" y1="180" x2="968" y2="180" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <circle cx="1002" cy="180" r="26" fill="#15803d"/><text x="1002" y="186" text-anchor="middle" font-size="22" font-weight="bold" fill="#ffffff">+</text>
  <path d="M 620 150 Q 811 66 1002 150" fill="none" stroke="#d97706" stroke-width="4" marker-end="url(#arr)"/>
  <text x="811" y="96" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#b45309">Identity Shortcut (+1 Gradient Path)</text>
  <text x="805" y="294" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">∂y/∂x = ∂F/∂x + 1 enables training 150+ layer networks</text>
"""))

    # 10. Xavier & He Initialization Zone (1080 x 380)
    svgs.append(("nndl_m3_init_norm", 1080, 380, """
  <rect x="35" y="64" width="315" height="236" rx="14" fill="none" stroke="#c41414" stroke-width="2.2"/>
  <rect x="55" y="82" width="275" height="44" rx="10" fill="#c41414"/>
  <text x="192" y="110" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Under-Scaled (σ = 0.01)</text>
  <text x="192" y="166" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">L1: 0.05 → L5: 5.3×10⁻⁷</text>
  <text x="192" y="200" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">L10: 1.5×10⁻¹³ (Collapsed)</text>
  <text x="192" y="242" text-anchor="middle" font-size="14.5" fill="#334155">Signal variance decays to zero</text>

  <rect x="382" y="42" width="316" height="280" rx="14" fill="none" stroke="#15803d" stroke-width="2.5"/>
  <rect x="402" y="60" width="276" height="48" rx="10" fill="#15803d"/>
  <text x="540" y="90" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">Xavier &amp; He Variance Scaling</text>
  <text x="540" y="144" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0369a1">Xavier (Sigmoid/Tanh): 1 / n_in</text>
  <text x="540" y="176" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">He (ReLU): 2 / n_in</text>
  <text x="540" y="216" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">L1: 0.82 → L5: 1.17 → L10: 0.88</text>
  <text x="540" y="254" text-anchor="middle" font-size="14.5" fill="#0d7377">Maintains steady unit variance</text>
  <text x="540" y="290" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#0f294a">n_in=256: Xavier 0.0625, He 0.088</text>

  <rect x="730" y="64" width="315" height="236" rx="14" fill="none" stroke="#b45309" stroke-width="2.2"/>
  <rect x="750" y="82" width="275" height="44" rx="10" fill="#b45309"/>
  <text x="887" y="110" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Over-Scaled or Identical</text>
  <text x="887" y="166" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Too large → Diverges (NaN)</text>
  <text x="887" y="200" text-anchor="middle" font-size="15" fill="#334155">Zero init → Weight symmetry:</text>
  <text x="887" y="236" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#c41414">Neurons fail to differentiate</text>
"""))

    # 11. Batch Normalization Pipeline + Clip Circle (1080 x 390)
    svgs.append(("nndl_m3_batchnorm_clip", 1080, 390, """
  <text x="345" y="34" text-anchor="middle" font-size="19" font-weight="bold" fill="#0369a1">Batch Normalization: Worked Mini-Batch [2, 4, 6, 8]</text>
  <rect x="28" y="64" width="142" height="118" rx="12" fill="#0f294a"/>
  <text x="99" y="102" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#5eead4">1. Mini-Batch</text>
  <text x="99" y="132" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">[2, 4, 6, 8]</text>
  <text x="99" y="160" text-anchor="middle" font-size="13.5" fill="#fde68a">μ=5, σ²=5</text>
  <line x1="174" y1="123" x2="212" y2="123" stroke="#0369a1" stroke-width="3" marker-end="url(#arrB)"/>

  <rect x="218" y="64" width="218" height="118" rx="12" fill="#0369a1"/>
  <text x="327" y="100" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">2. Normalize (x−μ)/√(σ²+ε)</text>
  <text x="327" y="132" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#fde68a">[−1.34, −0.45, +0.45, +1.34]</text>
  <text x="327" y="160" text-anchor="middle" font-size="13.5" fill="#e0f2fe">Mean = 0.0, Variance = 1.0</text>
  <line x1="440" y1="123" x2="478" y2="123" stroke="#0d7377" stroke-width="3" marker-end="url(#arrT)"/>

  <rect x="484" y="64" width="182" height="118" rx="12" fill="#15803d"/>
  <text x="575" y="102" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">3. Scale &amp; Shift</text>
  <text x="575" y="132" text-anchor="middle" font-size="16" font-weight="bold" fill="#fde68a">y = γ · x̂ + β</text>
  <text x="575" y="160" text-anchor="middle" font-size="13" fill="#dcfce7">γ, β learned via SGD</text>

  <rect x="28" y="214" width="638" height="132" rx="14" fill="none" stroke="#0369a1" stroke-width="2.2"/>
  <text x="347" y="248" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#0f294a">Key Properties: Stabilizes Activation Distributions Across Depth</text>
  <text x="347" y="280" text-anchor="middle" font-size="15" fill="#334155">• Prevents internal covariate shift and enables larger stable learning rates</text>
  <text x="347" y="310" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">• During inference: applies running mean μ and running variance σ²</text>

  <line x1="692" y1="24" x2="692" y2="366" stroke="#cbd5e1" stroke-width="2"/>

  <text x="886" y="34" text-anchor="middle" font-size="19" font-weight="bold" fill="#c41414">Norm Clipping (Threshold c = 1)</text>
  <circle cx="848" cy="238" r="68" fill="none" stroke="#15803d" stroke-width="3.2" stroke-dasharray="6,4"/>
  <line x1="744" y1="238" x2="960" y2="238" stroke="#94a3b8" stroke-width="1.6"/>
  <line x1="848" y1="120" x2="848" y2="330" stroke="#94a3b8" stroke-width="1.6"/>
  <line x1="848" y1="238" x2="982" y2="82" stroke="#64748b" stroke-width="3.8" stroke-dasharray="6,4" marker-end="url(#arr)"/>
  <text x="988" y="88" font-size="14" font-weight="bold" fill="#0f294a">g=[3,4], ||g||=5</text>
  <line x1="848" y1="238" x2="889" y2="184" stroke="#c41414" stroke-width="5" marker-end="url(#arrR)"/>
  <circle cx="889" cy="184" r="7" fill="#d97706" stroke="#0f294a" stroke-width="1.5"/>
  <text x="965" y="180" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">clipped [0.6, 0.8]</text>
  <text x="886" y="352" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Caps magnitude while preserving direction</text>
"""))

    # 12. NEW SVG: Loss Landscape Geometry (Minimum vs Saddle Point vs Ravine)
    svgs.append(("nndl_m3_loss_surface", 1080, 390, f"""
  <text x="540" y="32" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Loss Surface Shapes: Why Basic Gradient Descent Struggles</text>

  <!-- Panel 1: Local vs Global Minimum -->
  <rect x="20" y="56" width="330" height="284" rx="14" fill="none" stroke="#0369a1" stroke-width="2.2"/>
  <text x="185" y="86" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#0369a1">1. Local vs. Global Minimum</text>
  <path d="M 48 135 Q 88 265 130 220 Q 160 185 188 180 Q 225 178 258 278 Q 290 285 322 128" fill="none" stroke="#0f294a" stroke-width="3.6"/>
  <circle cx="102" cy="226" r="8" fill="#d97706"/><text x="108" y="256" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#b45309">Local Min</text>
  <circle cx="272" cy="276" r="9" fill="#15803d"/><text x="272" y="308" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#15803d">Global Min</text>
  <text x="185" y="328" text-anchor="middle" font-size="13.5" fill="#475569">∇L = 0 may stop at higher valley</text>

  <!-- Panel 2: Saddle Point -->
  <rect x="375" y="56" width="330" height="284" rx="14" fill="none" stroke="#6d28d9" stroke-width="2.2"/>
  <text x="540" y="86" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#6d28d9">2. Saddle Point (∇L = 0 Plateau)</text>
  <path d="M 405 140 Q 475 210 540 210 Q 605 210 675 280" fill="none" stroke="#6d28d9" stroke-width="3.6"/>
  <path d="M 430 270 Q 540 165 650 270" fill="none" stroke="#94a3b8" stroke-width="2.2" stroke-dasharray="5,4"/>
  <circle cx="540" cy="210" r="9" fill="#c41414"/>
  <text x="540" y="180" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">∇L ≈ 0 (Stalls Plain SGD)</text>
  <text x="540" y="328" text-anchor="middle" font-size="13.5" fill="#475569">Up in one axis, down in another</text>

  <!-- Panel 3: Ill-Conditioned Ravine -->
  <rect x="730" y="56" width="330" height="284" rx="14" fill="none" stroke="#c41414" stroke-width="2.2"/>
  <text x="895" y="86" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#c41414">3. Ill-Conditioned Ravine</text>
  {_ellipse_contours(905, 198, (118, 86, 54, 24), (48, 34, 20, 9))}
  <polyline points="802,154 824,244 848,162 874,234 900,174 912,210" fill="none" stroke="#c41414" stroke-width="3"/>
  <text x="895" y="294" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#c41414">Oscillates across steep walls</text>
  <text x="895" y="328" text-anchor="middle" font-size="13.5" fill="#475569">Steep cross-slope vs flat valley axis</text>

  <text x="540" y="370" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Modern optimizers overcome saddle points and ravines using velocity memory and per-parameter scaling.</text>
"""))

    # 13. Concentric Valley: Plain SGD vs Momentum (1080 x 390)
    svgs.append(("nndl_m3_sgd_vs_momentum", 1080, 390, f"""
  <text x="275" y="34" text-anchor="middle" font-size="19" font-weight="bold" fill="#c41414">Plain SGD (η = 0.09): Steep Cross-Slope Oscillation</text>
  {_ellipse_contours(295, 186, (210, 160, 110, 65, 25), (86, 62, 42, 24, 9))}
  <circle cx="108" cy="112" r="8" fill="#0f294a"/>
  <text x="108" y="96" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#0f294a">Initial (Loss 56)</text>
  <polyline points="108,112 122,268 138,118 156,250 174,132 192,234 210,148 228,218 246,164 264,202 276,186" fill="none" stroke="#c41414" stroke-width="3.2" stroke-linejoin="round"/>
  <text x="295" y="192" text-anchor="middle" font-size="22" font-weight="bold" fill="#15803d">+</text>
  <text x="335" y="214" font-size="13.5" font-weight="bold" fill="#15803d">Minimum</text>
  <text x="275" y="342" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#c41414">Loss after 40 iterations: 0.40 (slow valley traversal)</text>

  <line x1="540" y1="22" x2="540" y2="365" stroke="#cbd5e1" stroke-width="2.2"/>

  <text x="805" y="34" text-anchor="middle" font-size="19" font-weight="bold" fill="#15803d">SGD + Momentum (η = 0.03, β = 0.9): Damped Acceleration</text>
  {_ellipse_contours(830, 186, (210, 160, 110, 65, 25), (86, 62, 42, 24, 9))}
  <circle cx="640" cy="112" r="8" fill="#0f294a"/>
  <text x="640" y="96" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#0f294a">Initial (Loss 56)</text>
  <polyline points="640,112 666,248 708,140 762,216 806,162 840,198 854,178 838,186" fill="none" stroke="#0369a1" stroke-width="3.6" stroke-linejoin="round"/>
  <circle cx="838" cy="186" r="6" fill="#15803d"/>
  <text x="830" y="192" text-anchor="middle" font-size="22" font-weight="bold" fill="#15803d">+</text>
  <text x="805" y="342" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#15803d">Loss after 40 iterations: 0.07 (oscillations damped)</text>
"""))

    # 14. NEW SVG: Standard Momentum vs Nesterov Look-Ahead Vector
    svgs.append(("nndl_m3_nesterov_lookahead", 1080, 380, """
  <text x="270" y="36" text-anchor="middle" font-size="19" font-weight="bold" fill="#0369a1">Standard Momentum Update</text>
  <line x1="65" y1="52" x2="475" y2="52" stroke="#0369a1" stroke-width="2.2"/>
  <circle cx="110" cy="240" r="11" fill="#0f294a"/>
  <text x="110" y="274" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">w_t</text>
  <line x1="120" y1="232" x2="265" y2="112" stroke="#0369a1" stroke-width="3.5" marker-end="url(#arrB)"/>
  <text x="170" y="142" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">1. Compute ∇L(w_t)</text>
  <line x1="274" y1="112" x2="412" y2="132" stroke="#0d7377" stroke-width="3.5" marker-end="url(#arrT)"/>
  <text x="355" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">2. Add β·v_t</text>
  <line x1="120" y1="238" x2="415" y2="138" stroke="#15803d" stroke-width="4.2" stroke-dasharray="6,4" marker-end="url(#arrG)"/>
  <text x="295" y="218" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#15803d">Actual step to w_{t+1}</text>
  <text x="270" y="328" text-anchor="middle" font-size="14.5" fill="#475569">Evaluates slope at w_t before velocity shift</text>

  <line x1="540" y1="24" x2="540" y2="356" stroke="#cbd5e1" stroke-width="2.2"/>

  <text x="810" y="36" text-anchor="middle" font-size="19" font-weight="bold" fill="#15803d">Nesterov Accelerated Gradient (NAG)</text>
  <line x1="595" y1="52" x2="1025" y2="52" stroke="#15803d" stroke-width="2.2"/>
  <circle cx="620" cy="240" r="11" fill="#0f294a"/>
  <text x="620" y="274" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">w_t</text>
  <line x1="630" y1="236" x2="805" y2="212" stroke="#d97706" stroke-width="3.5" marker-end="url(#arr)"/>
  <text x="720" y="254" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#b45309">1. Look-ahead shift</text>
  <circle cx="814" cy="210" r="8" fill="#d97706"/>
  <text x="842" y="232" font-size="14" font-weight="bold" fill="#b45309">w_ahead</text>
  <line x1="818" y1="204" x2="928" y2="118" stroke="#c41414" stroke-width="3.5" marker-end="url(#arrR)"/>
  <text x="935" y="102" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#c41414">2. Correction ∇L(w_ahead)</text>
  <line x1="630" y1="235" x2="926" y2="122" stroke="#15803d" stroke-width="4.2" stroke-dasharray="6,4" marker-end="url(#arrG)"/>
  <text x="745" y="152" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#15803d">Corrected step w_{t+1}</text>
  <text x="810" y="328" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">Looks ahead along velocity vector, reducing overshoot</text>
"""))

    # 15. Adam Architecture Flow (1080 x 400)
    svgs.append(("nndl_m3_rmsprop_adam", 1080, 400, """
  <rect x="40" y="154" width="175" height="90" rx="14" fill="#0f294a"/>
  <text x="127" y="192" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Gradient g_t</text>
  <text x="127" y="220" text-anchor="middle" font-size="15" fill="#ffffff">g_t = ∇L(θ_t)</text>

  <line x1="218" y1="176" x2="292" y2="108" stroke="#0369a1" stroke-width="3.2" marker-end="url(#arrB)"/>
  <line x1="218" y1="222" x2="292" y2="292" stroke="#0d7377" stroke-width="3.2" marker-end="url(#arrT)"/>

  <rect x="298" y="48" width="280" height="106" rx="14" fill="#0369a1"/>
  <text x="438" y="84" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">1st Moment (Mean / Direction)</text>
  <text x="438" y="114" text-anchor="middle" font-size="15.5" fill="#e0f2fe">m_t = β₁·m + (1−β₁)·g_t</text>
  <text x="438" y="138" text-anchor="middle" font-size="13.5" fill="#fde68a">m̂_t = m_t / (1 − β₁^t)  [β₁=0.9]</text>

  <rect x="298" y="246" width="280" height="106" rx="14" fill="#0d7377"/>
  <text x="438" y="282" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">2nd Moment (Variance / Scale)</text>
  <text x="438" y="312" text-anchor="middle" font-size="15.5" fill="#ccfbf1">v_t = β₂·v + (1−β₂)·g_t²</text>
  <text x="438" y="336" text-anchor="middle" font-size="13.5" fill="#fde68a">v̂_t = v_t / (1 − β₂^t)  [β₂=0.999]</text>

  <line x1="582" y1="101" x2="665" y2="176" stroke="#0369a1" stroke-width="3.2" marker-end="url(#arrB)"/>
  <line x1="582" y1="299" x2="665" y2="222" stroke="#0d7377" stroke-width="3.2" marker-end="url(#arrT)"/>

  <rect x="670" y="134" width="370" height="132" rx="16" fill="#15803d"/>
  <text x="855" y="178" text-anchor="middle" font-size="19" font-weight="bold" fill="#ffffff">Adam Parameter Update</text>
  <text x="855" y="214" text-anchor="middle" font-size="17.5" font-weight="bold" fill="#fde68a">θ_{t+1} = θ_t − η · m̂_t / (√v̂_t + ε)</text>
  <text x="855" y="246" text-anchor="middle" font-size="14" fill="#dcfce7">Bias-corrected momentum + adaptive step scaling</text>
"""))

    # 16. Four Optimizers on the Same Valley (4 Transparent Panels, 1080 x 390)
    svgs.append(("nndl_m3_four_opt_valleys", 1080, 390, f"""
  <text x="540" y="32" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Four Optimizers Compared on the Same Valley (40 Steps, Start Loss = 56)</text>

  <rect x="18" y="54" width="246" height="278" rx="14" fill="none" stroke="#94a3b8" stroke-width="2.2"/>
  <text x="141" y="84" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">SGD (η = 0.09)</text>
  {_ellipse_contours(150, 175, (92, 68, 44, 24), (42, 30, 18, 9))}
  <circle cx="64" cy="134" r="6" fill="#0f294a"/>
  <polyline points="64,134 74,218 84,138 96,208 108,150 120,196 132,162 142,184" fill="none" stroke="#c41414" stroke-width="2.6"/>
  <text x="150" y="180" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">+</text>
  <text x="141" y="282" text-anchor="middle" font-size="13.5" fill="#475569">High transverse oscillation</text>
  <text x="141" y="308" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#c41414">Final Loss (40 steps): 0.40</text>

  <rect x="284" y="54" width="246" height="278" rx="14" fill="none" stroke="#0369a1" stroke-width="2.2"/>
  <text x="407" y="84" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">Momentum (η = 0.03)</text>
  {_ellipse_contours(416, 175, (92, 68, 44, 24), (42, 30, 18, 9))}
  <circle cx="330" cy="134" r="6" fill="#0f294a"/>
  <polyline points="330,134 344,212 370,148 400,198 424,162 434,184 420,175" fill="none" stroke="#0369a1" stroke-width="2.8"/>
  <text x="416" y="180" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">+</text>
  <text x="407" y="282" text-anchor="middle" font-size="13.5" fill="#475569">Accelerated valley progress</text>
  <text x="407" y="308" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0369a1">Final Loss (40 steps): 0.07</text>

  <rect x="550" y="54" width="246" height="278" rx="14" fill="none" stroke="#0d7377" stroke-width="2.2"/>
  <text x="673" y="84" text-anchor="middle" font-size="16" font-weight="bold" fill="#0d7377">RMSProp (η = 0.3)</text>
  {_ellipse_contours(682, 175, (92, 68, 44, 24), (42, 30, 18, 9))}
  <circle cx="596" cy="134" r="6" fill="#0f294a"/>
  <path d="M 596 134 Q 610 175 682 175" fill="none" stroke="#0d7377" stroke-width="3.2"/>
  <text x="682" y="180" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">+</text>
  <text x="673" y="282" text-anchor="middle" font-size="13.5" fill="#475569">Direct scaled convergence</text>
  <text x="673" y="308" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">Final Loss (40 steps): &lt; 0.001</text>

  <rect x="816" y="54" width="246" height="278" rx="14" fill="none" stroke="#d97706" stroke-width="2.4"/>
  <text x="939" y="84" text-anchor="middle" font-size="16" font-weight="bold" fill="#b45309">Adam (η = 0.3)</text>
  {_ellipse_contours(948, 175, (92, 68, 44, 24), (42, 30, 18, 9))}
  <circle cx="862" cy="134" r="6" fill="#0f294a"/>
  <path d="M 862 134 Q 896 196 958 175" fill="none" stroke="#d97706" stroke-width="3.2"/>
  <text x="948" y="180" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">+</text>
  <text x="939" y="282" text-anchor="middle" font-size="13.5" fill="#475569">Rapid adaptive convergence</text>
  <text x="939" y="308" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#b45309">Final Loss (40 steps): 0.14</text>

  <text x="540" y="366" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Adaptive methods equalize updates across steep and shallow axes; Adam serves as the standard default.</text>
"""))

    # 17. Learning Rate Schedules & ReduceLROnPlateau (1080 x 390)
    svgs.append(("nndl_m3_lr_schedule", 1080, 390, """
  <text x="540" y="34" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Learning Rate Schedules: Coarse Exploration to Fine Convergence</text>
  <line x1="115" y1="312" x2="725" y2="312" stroke="#0f294a" stroke-width="3.2" marker-end="url(#arr)"/>
  <line x1="115" y1="312" x2="115" y2="68" stroke="#0f294a" stroke-width="3.2" marker-end="url(#arr)"/>
  <text x="420" y="354" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#0f294a">Training Epochs →</text>
  <text x="62" y="190" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#0f294a" transform="rotate(-90 62 190)">Learning Rate η</text>

  <polyline points="125,112 290,112 290,185 470,185 470,248 690,248" fill="none" stroke="#0369a1" stroke-width="4.5"/>
  <path d="M 125 280 L 185 95 C 320 98, 490 282, 690 294" fill="none" stroke="#15803d" stroke-width="4.5"/>

  <rect x="755" y="72" width="295" height="72" rx="12" fill="#0369a1"/>
  <text x="902" y="102" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#ffffff">Step Decay (×0.1)</text>
  <text x="902" y="130" text-anchor="middle" font-size="14" fill="#e0f2fe">Reduces η by 10× at fixed epochs</text>

  <rect x="755" y="160" width="295" height="72" rx="12" fill="#15803d"/>
  <text x="902" y="190" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#ffffff">Warmup + Cosine Decay</text>
  <text x="902" y="218" text-anchor="middle" font-size="14" fill="#dcfce7">Gradual ramp followed by smooth decay</text>

  <rect x="755" y="248" width="295" height="82" rx="12" fill="#0f294a"/>
  <text x="902" y="280" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#5eead4">ReduceLROnPlateau</text>
  <text x="902" y="308" text-anchor="middle" font-size="13.5" fill="#fde68a">monitor='val_loss', factor=0.1</text>
"""))

    # 18. Traditional ML vs Deep Learning Pipeline Comparison (1080 x 390)
    svgs.append(("nndl_m3_ml_vs_dl", 1080, 390, """
  <text x="540" y="32" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Traditional Machine Learning vs. Deep Learning Workflow</text>

  <!-- Row 1: Traditional ML -->
  <rect x="30" y="64" width="1020" height="122" rx="14" fill="none" stroke="#c41414" stroke-width="2.2"/>
  <text x="52" y="92" font-size="15.5" font-weight="bold" fill="#c41414">Traditional Machine Learning (Manual Features Required)</text>
  <rect x="52" y="108" width="180" height="58" rx="10" fill="#0f294a"/>
  <text x="142" y="142" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Raw Input Data</text>
  <line x1="238" y1="137" x2="292" y2="137" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>

  <rect x="298" y="108" width="250" height="58" rx="10" fill="#b45309"/>
  <text x="423" y="133" text-anchor="middle" font-size="15" font-weight="bold" fill="#ffffff">Human Hand-Crafts Rules</text>
  <text x="423" y="154" text-anchor="middle" font-size="13" fill="#fef3c7">(Manual Feature Extraction)</text>
  <line x1="554" y1="137" x2="608" y2="137" stroke="#b45309" stroke-width="3" marker-end="url(#arr)"/>

  <rect x="614" y="108" width="205" height="58" rx="10" fill="#0369a1"/>
  <text x="716" y="142" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">Classifier Model</text>
  <line x1="825" y1="137" x2="878" y2="137" stroke="#0369a1" stroke-width="3" marker-end="url(#arrB)"/>

  <rect x="884" y="108" width="144" height="58" rx="10" fill="#475569"/>
  <text x="956" y="142" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Prediction</text>

  <!-- Row 2: Deep Learning -->
  <rect x="30" y="210" width="1020" height="128" rx="14" fill="none" stroke="#15803d" stroke-width="2.4"/>
  <text x="52" y="238" font-size="15.5" font-weight="bold" fill="#15803d">Deep Learning (Learns Features &amp; Prediction Automatically Together)</text>
  <rect x="52" y="256" width="180" height="60" rx="10" fill="#0f294a"/>
  <text x="142" y="291" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Raw Input Data</text>
  <line x1="238" y1="286" x2="292" y2="286" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>

  <rect x="298" y="256" width="521" height="60" rx="10" fill="#0d7377"/>
  <text x="558" y="282" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Stacked Deep Layers: Edges → Shapes → Objects + Classifier</text>
  <text x="558" y="303" text-anchor="middle" font-size="13.5" fill="#ccfbf1">Automatic Feature Learning End-to-End</text>
  <line x1="825" y1="286" x2="878" y2="286" stroke="#15803d" stroke-width="3" marker-end="url(#arrG)"/>

  <rect x="884" y="256" width="144" height="60" rx="10" fill="#15803d"/>
  <text x="956" y="291" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Prediction</text>

  <text x="540" y="368" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Deep Learning removes manual rule-writing by learning both useful features and final decisions from examples.</text>
"""))

    return svgs


def generate_all(root: str) -> dict[str, str]:
    out_dir = os.path.join(root, "temp", "nndl_m3_svgs")
    temp_dir = os.path.join(root, "temp")
    return render_svg_batch(get_nndl_m3_svgs(), out_dir, temp_dir, transparent_bg=True)


if __name__ == "__main__":
    r = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    res = generate_all(r)
    print(f"Rendered {len(res)} NNDL Module 3 Transparent 3D SVGs.")
