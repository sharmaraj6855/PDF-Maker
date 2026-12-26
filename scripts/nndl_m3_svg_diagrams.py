"""Generate 8 transparent 32-bit RGBA 3D SVGs for SEML4212 NNDL Module 3 (Deep Learning Basics)."""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ds_svg_diagrams import render_svg_batch


def get_nndl_m3_svgs() -> list[tuple[str, int, int, str]]:
    svgs: list[tuple[str, int, int, str]] = []

    # 1. Cover Hero (640 x 445)
    svgs.append(("cover_nndl_m3_hero", 640, 445, """
  <!-- Top 3D Optimizer Pill -->
  <rect x="44" y="30" width="552" height="54" rx="14" fill="#0f294a" stroke="#0d7377" stroke-width="2"/>
  <text x="320" y="63" text-anchor="middle" font-size="19.5" font-weight="bold" fill="#5eead4">θ ← θ − η · m̂ / (√v̂ + ε)    [Adam Optimizer]</text>

  <!-- Deep Layered 3D Spheres -->
  <line x1="110" y1="150" x2="225" y2="130" stroke="#0369a1" stroke-width="2.2"/>
  <line x1="110" y1="150" x2="225" y2="230" stroke="#0369a1" stroke-width="2.2"/>
  <line x1="110" y1="250" x2="225" y2="130" stroke="#0369a1" stroke-width="2.2"/>
  <line x1="110" y1="250" x2="225" y2="230" stroke="#0369a1" stroke-width="2.2"/>
  <line x1="110" y1="250" x2="225" y2="330" stroke="#0369a1" stroke-width="2.2"/>
  <line x1="225" y1="130" x2="345" y2="180" stroke="#0d7377" stroke-width="2.2"/>
  <line x1="225" y1="230" x2="345" y2="180" stroke="#0d7377" stroke-width="2.2"/>
  <line x1="225" y1="230" x2="345" y2="290" stroke="#0d7377" stroke-width="2.2"/>
  <line x1="225" y1="330" x2="345" y2="290" stroke="#0d7377" stroke-width="2.2"/>
  <line x1="345" y1="180" x2="455" y2="235" stroke="#15803d" stroke-width="2.8"/>
  <line x1="345" y1="290" x2="455" y2="235" stroke="#15803d" stroke-width="2.8"/>
  <!-- Residual Skip Curve -->
  <path d="M 110 150 Q 280 76 455 215" fill="none" stroke="#d97706" stroke-width="3.2" stroke-dasharray="6,4"/>
  <text x="285" y="108" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#b45309">Skip (+x) Highway</text>

  <circle cx="110" cy="150" r="22" fill="#0369a1"/><circle cx="110" cy="250" r="22" fill="#0369a1"/>
  <circle cx="110" cy="350" r="22" fill="#0369a1"/>
  <circle cx="225" cy="130" r="21" fill="#0d7377"/><circle cx="225" cy="230" r="21" fill="#0d7377"/>
  <circle cx="225" cy="330" r="21" fill="#0d7377"/>
  <circle cx="345" cy="180" r="22" fill="#6d28d9"/><circle cx="345" cy="290" r="22" fill="#6d28d9"/>
  <circle cx="455" cy="235" r="28" fill="#15803d"/><text x="455" y="240" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">ŷ</text>

  <!-- Floating Loss Mini Badges -->
  <rect x="498" y="128" width="118" height="44" rx="10" fill="#0369a1"/><text x="557" y="155" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">He / Xavier</text>
  <rect x="498" y="196" width="118" height="44" rx="10" fill="#c41414"/><text x="557" y="223" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Clip Grad</text>
  <rect x="498" y="264" width="118" height="44" rx="10" fill="#0d7377"/><text x="557" y="291" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">RMSProp</text>
  <text x="320" y="414" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Deep Hierarchy  •  Gradient Stability  •  Fast Optimizers</text>
"""))

    # 2. Shallow vs Deep Feature Hierarchy (1080 x 390)
    svgs.append(("nndl_m3_shallow_vs_deep", 1080, 390, """
  <text x="540" y="34" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">How Deep Networks Learn Step-by-Step Hierarchy</text>
  <rect x="35" y="68" width="175" height="230" rx="14" fill="#0f294a"/>
  <text x="122" y="148" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Raw Pixels</text>
  <text x="122" y="182" text-anchor="middle" font-size="15" fill="#ffffff">(Edges, Dots)</text>
  <text x="122" y="216" text-anchor="middle" font-size="14.5" fill="#93c5fd">Input Layer x</text>
  <line x1="215" y1="183" x2="255" y2="183" stroke="#0369a1" stroke-width="3.5" marker-end="url(#arrB)"/>

  <rect x="262" y="88" width="185" height="190" rx="14" fill="#0369a1"/>
  <text x="354" y="156" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">Layer 1: Edges</text>
  <text x="354" y="188" text-anchor="middle" font-size="14.5" fill="#e0f2fe">Curves &amp; Corners</text>
  <text x="354" y="218" text-anchor="middle" font-size="14.5" fill="#fde68a">Low-level features</text>
  <line x1="452" y1="183" x2="492" y2="183" stroke="#0d7377" stroke-width="3.5" marker-end="url(#arrT)"/>

  <rect x="498" y="88" width="195" height="190" rx="14" fill="#0d7377"/>
  <text x="595" y="156" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">Layer 2: Parts</text>
  <text x="595" y="188" text-anchor="middle" font-size="14.5" fill="#ccfbf1">Eyes, Ears, Wheels</text>
  <text x="595" y="218" text-anchor="middle" font-size="14.5" fill="#fde68a">Mid-level shapes</text>
  <line x1="698" y1="183" x2="738" y2="183" stroke="#6d28d9" stroke-width="3.5" marker-end="url(#arr)"/>

  <rect x="744" y="88" width="185" height="190" rx="14" fill="#6d28d9"/>
  <text x="836" y="156" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">Layer 3: Objects</text>
  <text x="836" y="188" text-anchor="middle" font-size="14.5" fill="#ede9fe">Full Face / Car</text>
  <text x="836" y="218" text-anchor="middle" font-size="14.5" fill="#fde68a">High-level semantics</text>
  <line x1="934" y1="183" x2="972" y2="183" stroke="#15803d" stroke-width="3.5" marker-end="url(#arrG)"/>

  <circle cx="1020" cy="183" r="40" fill="#15803d"/><text x="1020" y="189" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Class ŷ</text>
  <text x="540" y="346" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">Deep layers reuse features exponentially — needing FAR fewer neurons than a single giant shallow layer!</text>
"""))

    # 3. Vanishing Gradient Chain Rule (1080 x 390)
    svgs.append(("nndl_m3_vanishing_grad", 1080, 390, """
  <text x="540" y="34" text-anchor="middle" font-size="20" font-weight="bold" fill="#c41414">Vanishing Gradient: Sigmoid Backprop Shrinks Signal × 0.25 per Layer!</text>

  <rect x="52" y="76" width="175" height="82" rx="12" fill="#fee2e2" stroke="#c41414" stroke-width="2.2"/>
  <text x="139" y="110" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#c41414">Layer 1 Grad</text>
  <text x="139" y="138" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">0.0039 (Frozen!)</text>
  <line x1="286" y1="117" x2="234" y2="117" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>

  <rect x="292" y="76" width="175" height="82" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2.2"/>
  <text x="379" y="110" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#b45309">Layer 2 Grad</text>
  <text x="379" y="138" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">0.0156 (Tiny)</text>
  <line x1="526" y1="117" x2="474" y2="117" stroke="#b45309" stroke-width="3" marker-end="url(#arr)"/>

  <rect x="532" y="76" width="175" height="82" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.2"/>
  <text x="619" y="110" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#0369a1">Layer 3 Grad</text>
  <text x="619" y="138" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">0.0625 (Weak)</text>
  <line x1="766" y1="117" x2="714" y2="117" stroke="#0369a1" stroke-width="3" marker-end="url(#arrB)"/>

  <rect x="772" y="76" width="248" height="82" rx="12" fill="#0f294a"/>
  <text x="896" y="110" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#5eead4">Loss L Backward Flow</text>
  <text x="896" y="138" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">σ'(z) max = 0.25 at z=0!</text>

  <!-- ReLU Rescue Row -->
  <text x="540" y="210" text-anchor="middle" font-size="19" font-weight="bold" fill="#15803d">ReLU Rescue: Derivative = 1.0 for z &gt; 0 (Zero Shrinkage!)</text>
  <rect x="90" y="236" width="900" height="74" rx="14" fill="#15803d"/>
  <text x="540" y="278" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">∂L/∂w₁ = 1.0 × 1.0 × 1.0 × ∂L/∂ŷ   →   Healthy Signal Reaches Early Layers!</text>
  <text x="540" y="346" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Combine ReLU + He Initialization + BatchNorm + Skip Connections for 100+ Layer Nets!</text>
"""))

    # 4. Exploding Gradient & Clipping + Skip Highway (1080 x 380)
    svgs.append(("nndl_m3_exploding_grad", 1080, 380, """
  <text x="275" y="36" text-anchor="middle" font-size="19" font-weight="bold" fill="#c41414">1. Gradient Clipping (Stops Explosion)</text>
  <line x1="65" y1="50" x2="485" y2="50" stroke="#c41414" stroke-width="2.5"/>
  <rect x="75" y="76" width="400" height="62" rx="12" fill="#c41414"/>
  <text x="275" y="112" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Huge Gradient ||g|| = 450 &gt; Max Norm 1.0</text>
  <line x1="275" y1="142" x2="275" y2="184" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="75" y="188" width="400" height="64" rx="12" fill="#0f294a"/>
  <text x="275" y="226" text-anchor="middle" font-size="16" font-weight="bold" fill="#5eead4">Rescale: g ← g × (1.0 / ||g||)  [Same Direction!]</text>
  <text x="275" y="294" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Prevents NaN weights when weights w &gt; 1 multiply!</text>

  <line x1="540" y1="24" x2="540" y2="356" stroke="#cbd5e1" stroke-width="2"/>

  <text x="805" y="36" text-anchor="middle" font-size="19" font-weight="bold" fill="#0369a1">2. Residual Skip Block: y = F(x) + x</text>
  <line x1="600" y1="50" x2="1010" y2="50" stroke="#0369a1" stroke-width="2.5"/>
  <circle cx="620" cy="180" r="28" fill="#0369a1"/><text x="620" y="186" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">x</text>
  <line x1="650" y1="180" x2="725" y2="180" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <rect x="730" y="142" width="175" height="76" rx="12" fill="#0d7377"/>
  <text x="817" y="186" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Layers F(x)</text>
  <line x1="908" y1="180" x2="968" y2="180" stroke="#0f294a" stroke-width="3" marker-end="url(#arr)"/>
  <circle cx="1002" cy="180" r="26" fill="#15803d"/><text x="1002" y="186" text-anchor="middle" font-size="22" font-weight="bold" fill="#ffffff">+</text>
  <!-- Skip arc -->
  <path d="M 620 150 Q 811 66 1002 150" fill="none" stroke="#d97706" stroke-width="4" marker-end="url(#arr)"/>
  <text x="811" y="96" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#b45309">Identity Highway (+1 Gradient!)</text>
  <text x="805" y="294" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">∂y/∂x = ∂F/∂x + 1 → Gradient never dies!</text>
"""))

    # 5. Xavier & He Initialization Zone (1080 x 380)
    svgs.append(("nndl_m3_init_norm", 1080, 380, """
  <rect x="35" y="64" width="315" height="236" rx="14" fill="#fee2e2" stroke="#c41414" stroke-width="2.2"/>
  <rect x="55" y="82" width="275" height="44" rx="10" fill="#c41414"/>
  <text x="192" y="110" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Too Small (w ≈ 0.001)</text>
  <text x="192" y="166" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Variance → 0 by Layer 5</text>
  <text x="192" y="200" text-anchor="middle" font-size="15" fill="#334155">Activations &amp; gradients collapse</text>
  <text x="192" y="236" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Network learns NOTHING!</text>

  <rect x="382" y="42" width="316" height="280" rx="14" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>
  <rect x="402" y="60" width="276" height="48" rx="10" fill="#15803d"/>
  <text x="540" y="90" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">Xavier &amp; He (Ideal Var!)</text>
  <text x="540" y="148" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Xavier (Tanh/Sigmoid):</text>
  <text x="540" y="176" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">Var(W) = 1 / n_in</text>
  <text x="540" y="218" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">He Init (ReLU / Leaky):</text>
  <text x="540" y="246" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#15803d">Var(W) = 2 / n_in</text>
  <text x="540" y="292" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0d7377">Keeps Signal Variance = 1.0!</text>

  <rect x="730" y="64" width="315" height="236" rx="14" fill="#fef3c7" stroke="#b45309" stroke-width="2.2"/>
  <rect x="750" y="82" width="275" height="44" rx="10" fill="#b45309"/>
  <text x="887" y="110" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Too Large (w ≈ 5.0)</text>
  <text x="887" y="166" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Variance → ∞ / Saturates</text>
  <text x="887" y="200" text-anchor="middle" font-size="15" fill="#334155">Sigmoid sticks at 0 or 1</text>
  <text x="887" y="236" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Loss explodes to NaN!</text>
"""))

    # 6. SGD Zig-Zag vs Momentum (1080 x 390)
    svgs.append(("nndl_m3_sgd_vs_momentum", 1080, 390, """
  <text x="275" y="34" text-anchor="middle" font-size="19" font-weight="bold" fill="#c41414">Plain SGD: Noisy Valley Zig-Zag</text>
  <ellipse cx="275" cy="195" rx="215" ry="110" fill="none" stroke="#94a3b8" stroke-width="2"/>
  <ellipse cx="275" cy="195" rx="140" ry="68" fill="none" stroke="#94a3b8" stroke-width="2"/>
  <ellipse cx="275" cy="195" rx="65" ry="30" fill="none" stroke="#0369a1" stroke-width="2"/>
  <polyline points="90,145 140,255 185,140 230,240 265,165 275,195" fill="none" stroke="#c41414" stroke-width="4" stroke-linejoin="round"/>
  <circle cx="90" cy="145" r="11" fill="#0369a1"/>
  <circle cx="275" cy="195" r="13" fill="#15803d"/>
  <text x="275" y="350" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#c41414">Slow tiny progress along valley floor!</text>

  <line x1="540" y1="24" x2="540" y2="366" stroke="#cbd5e1" stroke-width="2"/>

  <text x="805" y="34" text-anchor="middle" font-size="19" font-weight="bold" fill="#15803d">SGD + Momentum (β = 0.9): Smooth Race!</text>
  <ellipse cx="805" cy="195" rx="215" ry="110" fill="none" stroke="#94a3b8" stroke-width="2"/>
  <ellipse cx="805" cy="195" rx="140" ry="68" fill="none" stroke="#94a3b8" stroke-width="2"/>
  <ellipse cx="805" cy="195" rx="65" ry="30" fill="none" stroke="#0d7377" stroke-width="2"/>
  <path d="M 620 145 Q 690 218 805 195" fill="none" stroke="#15803d" stroke-width="5" stroke-linecap="round"/>
  <circle cx="620" cy="145" r="11" fill="#0369a1"/>
  <circle cx="805" cy="195" r="14" fill="#15803d"/>
  <text x="805" y="350" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#15803d">Oscillations cancel; velocity accelerates forward!</text>
"""))

    # 7. Adam Architecture Flow (1080 x 400)
    svgs.append(("nndl_m3_rmsprop_adam", 1080, 400, """
  <rect x="40" y="154" width="175" height="90" rx="14" fill="#0f294a"/>
  <text x="127" y="192" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">Gradient g_t</text>
  <text x="127" y="220" text-anchor="middle" font-size="15" fill="#ffffff">g_t = ∇L(θ)</text>

  <line x1="218" y1="176" x2="292" y2="108" stroke="#0369a1" stroke-width="3.2" marker-end="url(#arrB)"/>
  <line x1="218" y1="222" x2="292" y2="292" stroke="#0d7377" stroke-width="3.2" marker-end="url(#arrT)"/>

  <rect x="298" y="48" width="280" height="106" rx="14" fill="#0369a1"/>
  <text x="438" y="84" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">1st Moment (Momentum)</text>
  <text x="438" y="114" text-anchor="middle" font-size="15.5" fill="#e0f2fe">m_t = β₁·m + (1−β₁)·g_t</text>
  <text x="438" y="138" text-anchor="middle" font-size="13.5" fill="#fde68a">m̂_t = m_t / (1 − β₁^t)  [β₁=0.9]</text>

  <rect x="298" y="246" width="280" height="106" rx="14" fill="#0d7377"/>
  <text x="438" y="282" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">2nd Moment (RMSProp)</text>
  <text x="438" y="312" text-anchor="middle" font-size="15.5" fill="#ccfbf1">v_t = β₂·v + (1−β₂)·g_t²</text>
  <text x="438" y="336" text-anchor="middle" font-size="13.5" fill="#fde68a">v̂_t = v_t / (1 − β₂^t)  [β₂=0.999]</text>

  <line x1="582" y1="101" x2="665" y2="176" stroke="#0369a1" stroke-width="3.2" marker-end="url(#arrB)"/>
  <line x1="582" y1="299" x2="665" y2="222" stroke="#0d7377" stroke-width="3.2" marker-end="url(#arrT)"/>

  <rect x="670" y="134" width="370" height="132" rx="16" fill="#15803d"/>
  <text x="855" y="178" text-anchor="middle" font-size="19" font-weight="bold" fill="#ffffff">Adam Final Weight Update</text>
  <text x="855" y="214" text-anchor="middle" font-size="17.5" font-weight="bold" fill="#fde68a">θ_new = θ − η · m̂_t / (√v̂_t + ε)</text>
  <text x="855" y="246" text-anchor="middle" font-size="14" fill="#dcfce7">Smart direction + adaptive step per weight!</text>
"""))

    # 8. Convergence Curve Race (1080 x 390)
    svgs.append(("nndl_m3_opt_compare", 1080, 390, """
  <text x="540" y="34" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">Training Loss Convergence: SGD vs Momentum vs RMSProp vs Adam</text>
  <line x1="110" y1="320" x2="820" y2="320" stroke="#0f294a" stroke-width="3.5" marker-end="url(#arr)"/>
  <line x1="110" y1="320" x2="110" y2="62" stroke="#0f294a" stroke-width="3.5" marker-end="url(#arr)"/>
  <text x="465" y="362" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Training Epochs →</text>
  <text x="58" y="195" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a" transform="rotate(-90 58 195)">Loss L(θ)</text>

  <!-- Curves -->
  <path d="M 125 84 Q 320 205 790 250" fill="none" stroke="#c41414" stroke-width="4" stroke-dasharray="7,5"/>
  <path d="M 125 84 Q 260 220 790 282" fill="none" stroke="#b45309" stroke-width="4"/>
  <path d="M 125 84 Q 210 255 790 298" fill="none" stroke="#0369a1" stroke-width="4"/>
  <path d="M 125 84 Q 170 285 790 308" fill="none" stroke="#15803d" stroke-width="5"/>

  <!-- Legend -->
  <rect x="840" y="88" width="215" height="44" rx="10" fill="#c41414"/><text x="947" y="116" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">SGD (Slow / Noisy)</text>
  <rect x="840" y="148" width="215" height="44" rx="10" fill="#b45309"/><text x="947" y="176" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Momentum (Faster)</text>
  <rect x="840" y="208" width="215" height="44" rx="10" fill="#0369a1"/><text x="947" y="236" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">RMSProp (Adaptive)</text>
  <rect x="840" y="268" width="215" height="44" rx="10" fill="#15803d"/><text x="947" y="296" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Adam (Fastest Default!)</text>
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
