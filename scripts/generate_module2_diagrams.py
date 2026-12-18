#!/usr/bin/env python3
"""
Renders crisp, accurately labeled vector diagrams for Module-02 slides
using Chrome Headless (--screenshot) + Pillow cropping.
"""

import os
import subprocess
import sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svg_3d_styler import stylize_svg_3d


CHROME_CANDIDATES = [
    r"C:\Users\HP\.cache\puppeteer\chrome-headless-shell\win64-156.0.8078.47\chrome-headless-shell-win64\chrome-headless-shell.exe",
    r"C:\Users\HP\.cache\puppeteer\chrome\win64-156.0.8078.47\chrome-win64\chrome.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]


def find_chrome():
    for c in CHROME_CANDIDATES:
        if os.path.exists(c):
            return c
    raise FileNotFoundError("Chrome headless binary not found.")


def render_svg_to_png(chrome_bin: str, svg_markup: str, width: int, height: int, out_png: str, temp_dir: str):
    svg_markup = stylize_svg_3d(svg_markup, is_cover=("cover_" in os.path.basename(out_png)))
    html_path = os.path.join(temp_dir, "_diag.html")
    raw_png = os.path.join(temp_dir, "_diag_raw.png")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
  html, body {{ margin: 0; padding: 0; overflow: hidden; background: transparent; }}
</style>
</head>
<body>{svg_markup}</body>
</html>""")

    file_url = "file:///" + html_path.replace("\\", "/").lstrip("/")
    subprocess.run(
        [
            chrome_bin,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            f"--window-size={width},{height}",
            f"--screenshot={raw_png}",
            file_url,
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    img = Image.open(raw_png)
    if img.size != (width, height):
        img = img.crop((0, 0, min(width, img.width), min(height, img.height)))
    img.save(out_png)


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    out_dir = os.path.join(root, "assets", "images", "module_02")
    temp_dir = os.path.join(root, "temp")
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(temp_dir, exist_ok=True)
    chrome_bin = find_chrome()

    # 1. Cover Banner (1600 x 528)
    cover_svg = """
    <svg xmlns="http://www.w3.org/2000/svg" width="1600" height="528" viewBox="0 0 1600 528">
      <defs>
        <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#0B132B"/>
          <stop offset="50%" stop-color="#1C2541"/>
          <stop offset="100%" stop-color="#1E3A8A"/>
        </linearGradient>
        <radialGradient id="glow1" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.35"/>
          <stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="glow2" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#F59E0B" stop-opacity="0.35"/>
          <stop offset="100%" stop-color="#F59E0B" stop-opacity="0"/>
        </radialGradient>
      </defs>
      <rect width="1600" height="528" fill="url(#bg)"/>
      <circle cx="380" cy="240" r="240" fill="url(#glow1)"/>
      <circle cx="1220" cy="240" r="260" fill="url(#glow2)"/>
      <!-- Faint grid lines -->
      <g stroke="#334155" stroke-width="1" opacity="0.35">
        <line x1="0" y1="132" x2="1600" y2="132"/>
        <line x1="0" y1="264" x2="1600" y2="264"/>
        <line x1="0" y1="396" x2="1600" y2="396"/>
        <line x1="320" y1="0" x2="320" y2="528"/>
        <line x1="640" y1="0" x2="640" y2="528"/>
        <line x1="960" y1="0" x2="960" y2="528"/>
        <line x1="1280" y1="0" x2="1280" y2="528"/>
      </g>
      <!-- Search Graph Edges -->
      <g stroke="#60A5FA" stroke-width="3" opacity="0.45">
        <line x1="220" y1="264" x2="450" y2="120"/>
        <line x1="220" y1="264" x2="450" y2="410"/>
        <line x1="450" y1="120" x2="730" y2="95"/>
        <line x1="450" y1="120" x2="730" y2="245"/>
        <line x1="450" y1="410" x2="730" y2="245"/>
        <line x1="450" y1="410" x2="730" y2="430"/>
        <line x1="730" y1="95" x2="1040" y2="155"/>
        <line x1="730" y1="245" x2="1040" y2="155"/>
        <line x1="730" y1="245" x2="1040" y2="365"/>
        <line x1="730" y1="430" x2="1040" y2="365"/>
        <line x1="1040" y1="155" x2="1360" y2="255"/>
        <line x1="1040" y1="365" x2="1360" y2="255"/>
      </g>
      <!-- Optimal Heuristic Path Highlight -->
      <polyline points="220,264 450,120 730,245 1040,155 1360,255"
                fill="none" stroke="#FBBF24" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Nodes -->
      <g>
        <circle cx="450" cy="410" r="22" fill="#1E293B" stroke="#60A5FA" stroke-width="4"/>
        <circle cx="730" cy="95" r="22" fill="#1E293B" stroke="#60A5FA" stroke-width="4"/>
        <circle cx="730" cy="430" r="22" fill="#1E293B" stroke="#60A5FA" stroke-width="4"/>
        <circle cx="1040" cy="365" r="22" fill="#1E293B" stroke="#60A5FA" stroke-width="4"/>
        <!-- Optimal Path Nodes -->
        <circle cx="220" cy="264" r="30" fill="#0EA5E9" stroke="#E0F2FE" stroke-width="5"/>
        <circle cx="450" cy="120" r="26" fill="#0284C7" stroke="#FBBF24" stroke-width="5"/>
        <circle cx="730" cy="245" r="26" fill="#0284C7" stroke="#FBBF24" stroke-width="5"/>
        <circle cx="1040" cy="155" r="26" fill="#0284C7" stroke="#FBBF24" stroke-width="5"/>
        <circle cx="1360" cy="255" r="32" fill="#10B981" stroke="#FDE047" stroke-width="6"/>
      </g>
    </svg>"""
    render_svg_to_png(chrome_bin, cover_svg, 1600, 528, os.path.join(out_dir, "cover_banner.png"), temp_dir)

    # 2. BFS vs DFS Diagram (1100 x 540)
    bfs_dfs_svg = """
    <svg xmlns="http://www.w3.org/2000/svg" width="1100" height="540" viewBox="0 0 1100 540" font-family="Segoe UI, Arial, sans-serif">
      <rect width="1100" height="540" fill="#FFFFFF"/>
      <!-- Divider -->
      <line x1="550" y1="30" x2="550" y2="510" stroke="#CBD5E1" stroke-width="3" stroke-dasharray="8,6"/>
      <!-- Left: BFS -->
      <rect x="35" y="18" width="480" height="46" rx="10" fill="#0284C7"/>
      <text x="275" y="48" text-anchor="middle" fill="#FFFFFF" font-size="22" font-weight="bold">BFS: Breadth-First Search (Level by Level)</text>
      <!-- BFS Level dashed lines -->
      <g stroke="#BAE6FD" stroke-width="2" stroke-dasharray="5,5">
        <line x1="35" y1="125" x2="495" y2="125"/>
        <line x1="35" y1="245" x2="495" y2="245"/>
        <line x1="35" y1="365" x2="495" y2="365"/>
      </g>
      <text x="35" y="117" fill="#0284C7" font-size="14" font-weight="bold">Level 0</text>
      <text x="35" y="237" fill="#0284C7" font-size="14" font-weight="bold">Level 1</text>
      <text x="35" y="346" fill="#0284C7" font-size="14" font-weight="bold">Level 2</text>
      <!-- BFS Edges -->
      <g stroke="#64748B" stroke-width="3">
        <line x1="275" y1="125" x2="175" y2="245"/>
        <line x1="275" y1="125" x2="375" y2="245"/>
        <line x1="175" y1="245" x2="115" y2="365"/>
        <line x1="175" y1="245" x2="225" y2="365"/>
        <line x1="375" y1="245" x2="325" y2="365"/>
        <line x1="375" y1="245" x2="435" y2="365"/>
      </g>
      <!-- BFS Nodes & Order -->
      <g text-anchor="middle">
        <circle cx="275" cy="125" r="28" fill="#0284C7"/><text x="275" y="133" fill="#FFF" font-size="22" font-weight="bold">A</text>
        <circle cx="305" cy="100" r="12" fill="#F59E0B"/><text x="305" y="105" fill="#FFF" font-size="13" font-weight="bold">1</text>

        <circle cx="175" cy="245" r="28" fill="#0EA5E9"/><text x="175" y="253" fill="#FFF" font-size="22" font-weight="bold">B</text>
        <circle cx="205" cy="220" r="12" fill="#F59E0B"/><text x="205" y="225" fill="#FFF" font-size="13" font-weight="bold">2</text>

        <circle cx="375" cy="245" r="28" fill="#0EA5E9"/><text x="375" y="253" fill="#FFF" font-size="22" font-weight="bold">C</text>
        <circle cx="405" cy="220" r="12" fill="#F59E0B"/><text x="405" y="225" fill="#FFF" font-size="13" font-weight="bold">3</text>

        <circle cx="115" cy="365" r="26" fill="#38BDF8"/><text x="115" y="373" fill="#0F172A" font-size="20" font-weight="bold">D</text>
        <circle cx="143" cy="342" r="12" fill="#F59E0B"/><text x="143" y="347" fill="#FFF" font-size="13" font-weight="bold">4</text>

        <circle cx="225" cy="365" r="26" fill="#38BDF8"/><text x="225" y="373" fill="#0F172A" font-size="20" font-weight="bold">E</text>
        <circle cx="253" cy="342" r="12" fill="#F59E0B"/><text x="253" y="347" fill="#FFF" font-size="13" font-weight="bold">5</text>

        <circle cx="325" cy="365" r="26" fill="#38BDF8"/><text x="325" y="373" fill="#0F172A" font-size="20" font-weight="bold">F</text>
        <circle cx="353" cy="342" r="12" fill="#F59E0B"/><text x="353" y="347" fill="#FFF" font-size="13" font-weight="bold">6</text>

        <circle cx="435" cy="365" r="26" fill="#38BDF8"/><text x="435" y="373" fill="#0F172A" font-size="20" font-weight="bold">G</text>
        <circle cx="463" cy="342" r="12" fill="#F59E0B"/><text x="463" y="347" fill="#FFF" font-size="13" font-weight="bold">7</text>
      </g>
      <rect x="65" y="435" width="420" height="58" rx="10" fill="#E0F2FE" stroke="#0284C7" stroke-width="2"/>
      <text x="275" y="460" text-anchor="middle" fill="#0369A1" font-size="17" font-weight="bold">Queue (FIFO): A → B → C → D → E → F → G</text>
      <text x="275" y="483" text-anchor="middle" fill="#334155" font-size="14">Explores all neighbours first before going deeper</text>

      <!-- Right: DFS -->
      <rect x="585" y="18" width="480" height="46" rx="10" fill="#059669"/>
      <text x="825" y="48" text-anchor="middle" fill="#FFFFFF" font-size="22" font-weight="bold">DFS: Depth-First Search (Go Deep First)</text>
      <!-- DFS Edges -->
      <g stroke="#64748B" stroke-width="3">
        <line x1="825" y1="125" x2="725" y2="245"/>
        <line x1="825" y1="125" x2="925" y2="245"/>
        <line x1="725" y1="245" x2="665" y2="365"/>
        <line x1="725" y1="245" x2="775" y2="365"/>
        <line x1="925" y1="245" x2="875" y2="365"/>
        <line x1="925" y1="245" x2="985" y2="365"/>
      </g>
      <!-- Deep path highlight -->
      <polyline points="825,125 725,245 665,365" fill="none" stroke="#10B981" stroke-width="7" opacity="0.45"/>
      <g text-anchor="middle">
        <circle cx="825" cy="125" r="28" fill="#059669"/><text x="825" y="133" fill="#FFF" font-size="22" font-weight="bold">A</text>
        <circle cx="855" cy="100" r="12" fill="#E11D48"/><text x="855" y="105" fill="#FFF" font-size="13" font-weight="bold">1</text>

        <circle cx="725" cy="245" r="28" fill="#10B981"/><text x="725" y="253" fill="#FFF" font-size="22" font-weight="bold">B</text>
        <circle cx="755" cy="220" r="12" fill="#E11D48"/><text x="755" y="225" fill="#FFF" font-size="13" font-weight="bold">2</text>

        <circle cx="925" cy="245" r="28" fill="#10B981"/><text x="925" y="253" fill="#FFF" font-size="22" font-weight="bold">C</text>
        <circle cx="955" cy="220" r="12" fill="#E11D48"/><text x="955" y="225" fill="#FFF" font-size="13" font-weight="bold">5</text>

        <circle cx="665" cy="365" r="26" fill="#6EE7B7"/><text x="665" y="373" fill="#0F172A" font-size="20" font-weight="bold">D</text>
        <circle cx="693" cy="342" r="12" fill="#E11D48"/><text x="693" y="347" fill="#FFF" font-size="13" font-weight="bold">3</text>

        <circle cx="775" cy="365" r="26" fill="#6EE7B7"/><text x="775" y="373" fill="#0F172A" font-size="20" font-weight="bold">E</text>
        <circle cx="803" cy="342" r="12" fill="#E11D48"/><text x="803" y="347" fill="#FFF" font-size="13" font-weight="bold">4</text>

        <circle cx="875" cy="365" r="26" fill="#6EE7B7"/><text x="875" y="373" fill="#0F172A" font-size="20" font-weight="bold">F</text>
        <circle cx="903" cy="342" r="12" fill="#E11D48"/><text x="903" y="347" fill="#FFF" font-size="13" font-weight="bold">6</text>

        <circle cx="985" cy="365" r="26" fill="#6EE7B7"/><text x="985" y="373" fill="#0F172A" font-size="20" font-weight="bold">G</text>
        <circle cx="1013" cy="342" r="12" fill="#E11D48"/><text x="1013" y="347" fill="#FFF" font-size="13" font-weight="bold">7</text>
      </g>
      <rect x="615" y="435" width="420" height="58" rx="10" fill="#ECFDF5" stroke="#059669" stroke-width="2"/>
      <text x="825" y="460" text-anchor="middle" fill="#047857" font-size="17" font-weight="bold">Stack (LIFO): A → B → D → E → C → F → G</text>
      <text x="825" y="483" text-anchor="middle" fill="#334155" font-size="14">Goes all the way down one branch, then backtracks</text>
    </svg>"""
    render_svg_to_png(chrome_bin, bfs_dfs_svg, 1100, 540, os.path.join(out_dir, "bfs_dfs_diagram.png"), temp_dir)

    # 3. A* Route Map Diagram (Surat -> PPSU) (1100 x 560)
    astar_svg = """
    <svg xmlns="http://www.w3.org/2000/svg" width="1100" height="560" viewBox="0 0 1100 560" font-family="Segoe UI, Arial, sans-serif">
      <rect width="1100" height="560" fill="#FFFFFF"/>
      <rect x="25" y="16" width="1050" height="48" rx="10" fill="#1E3A8A"/>
      <text x="550" y="48" text-anchor="middle" fill="#FFFFFF" font-size="22" font-weight="bold">Real-Life A* Example: Finding Shortest Route from Surat to PPSU</text>

      <!-- Edges -->
      <line x1="150" y1="280" x2="410" y2="150" stroke="#10B981" stroke-width="7"/>
      <line x1="410" y1="150" x2="680" y2="150" stroke="#10B981" stroke-width="7"/>
      <line x1="680" y1="150" x2="940" y2="280" stroke="#10B981" stroke-width="7"/>

      <line x1="150" y1="280" x2="450" y2="410" stroke="#94A3B8" stroke-width="4" stroke-dasharray="8,5"/>
      <line x1="450" y1="410" x2="940" y2="280" stroke="#94A3B8" stroke-width="4" stroke-dasharray="8,5"/>
      <line x1="410" y1="150" x2="450" y2="410" stroke="#CBD5E1" stroke-width="3"/>

      <!-- Edge cost labels g(n) -->
      <g text-anchor="middle" font-weight="bold">
        <rect x="235" y="185" width="76" height="28" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
        <text x="273" y="205" fill="#047857" font-size="15">18 km</text>

        <rect x="507" y="116" width="76" height="28" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
        <text x="545" y="136" fill="#047857" font-size="15">15 km</text>

        <rect x="780" y="182" width="76" height="28" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
        <text x="818" y="202" fill="#047857" font-size="15">14 km</text>

        <rect x="245" y="348" width="76" height="28" rx="6" fill="#F1F5F9" stroke="#94A3B8" stroke-width="2"/>
        <text x="283" y="368" fill="#475569" font-size="15">32 km</text>

        <rect x="665" y="346" width="76" height="28" rx="6" fill="#F1F5F9" stroke="#94A3B8" stroke-width="2"/>
        <text x="703" y="366" fill="#475569" font-size="15">38 km</text>

        <rect x="442" y="265" width="66" height="26" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
        <text x="475" y="283" fill="#64748B" font-size="13">24 km</text>
      </g>

      <!-- Nodes -->
      <g text-anchor="middle">
        <!-- Surat -->
        <circle cx="150" cy="280" r="44" fill="#0284C7" stroke="#BAE6FD" stroke-width="5"/>
        <text x="150" y="278" fill="#FFF" font-size="18" font-weight="bold">Surat</text>
        <text x="150" y="298" fill="#E0F2FE" font-size="12">(START)</text>
        <rect x="95" y="332" width="110" height="24" rx="5" fill="#EFF6FF" stroke="#3B82F6"/>
        <text x="150" y="349" fill="#1D4ED8" font-size="13" font-weight="bold">h = 45 km</text>

        <!-- Kamrej -->
        <circle cx="410" cy="150" r="40" fill="#10B981" stroke="#A7F3D0" stroke-width="5"/>
        <text x="410" y="156" fill="#FFF" font-size="17" font-weight="bold">Kamrej</text>
        <rect x="330" y="76" width="160" height="26" rx="6" fill="#FEF3C7" stroke="#F59E0B"/>
        <text x="410" y="94" fill="#92400E" font-size="13" font-weight="bold">g=18, h=28 → f=46</text>

        <!-- Kim -->
        <circle cx="680" cy="150" r="40" fill="#10B981" stroke="#A7F3D0" stroke-width="5"/>
        <text x="680" y="156" fill="#FFF" font-size="17" font-weight="bold">Kim</text>
        <rect x="600" y="76" width="160" height="26" rx="6" fill="#FEF3C7" stroke="#F59E0B"/>
        <text x="680" y="94" fill="#92400E" font-size="13" font-weight="bold">g=33, h=14 → f=47</text>

        <!-- Bardoli -->
        <circle cx="450" cy="410" r="40" fill="#64748B" stroke="#CBD5E1" stroke-width="4"/>
        <text x="450" y="416" fill="#FFF" font-size="17" font-weight="bold">Bardoli</text>
        <rect x="370" y="458" width="160" height="26" rx="6" fill="#FEE2E2" stroke="#EF4444"/>
        <text x="450" y="476" fill="#991B1B" font-size="13" font-weight="bold">g=32, h=36 → f=68</text>

        <!-- PPSU -->
        <circle cx="940" cy="280" r="48" fill="#059669" stroke="#FDE047" stroke-width="6"/>
        <text x="940" y="276" fill="#FFF" font-size="19" font-weight="bold">PPSU</text>
        <text x="940" y="297" fill="#ECFDF5" font-size="12">(GOAL)</text>
        <rect x="865" y="336" width="150" height="26" rx="6" fill="#ECFDF5" stroke="#059669"/>
        <text x="940" y="354" fill="#065F46" font-size="13" font-weight="bold">g=47, h=0 → f=47</text>
      </g>

      <!-- Bottom Summary -->
      <rect x="25" y="502" width="1050" height="44" rx="8" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
      <text x="550" y="530" text-anchor="middle" fill="#065F46" font-size="17" font-weight="bold">Optimal A* Route: Surat → Kamrej → Kim → PPSU (Total Distance = 47 km vs Bardoli = 70 km)</text>
    </svg>"""
    render_svg_to_png(chrome_bin, astar_svg, 1100, 560, os.path.join(out_dir, "astar_map_diagram.png"), temp_dir)

    # 4. Production System Cycle Diagram (1000 x 500)
    prod_svg = """
    <svg xmlns="http://www.w3.org/2000/svg" width="1000" height="500" viewBox="0 0 1000 500" font-family="Segoe UI, Arial, sans-serif">
      <rect width="1000" height="500" fill="#FFFFFF"/>
      <defs>
        <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
          <path d="M 0 1 L 10 5 L 0 9 z" fill="#1E40AF"/>
        </marker>
      </defs>
      <!-- Title -->
      <rect x="40" y="16" width="920" height="46" rx="10" fill="#1E3A8A"/>
      <text x="500" y="46" text-anchor="middle" fill="#FFF" font-size="21" font-weight="bold">Architecture of a Production System</text>

      <!-- 3 Main Boxes -->
      <rect x="55" y="130" width="260" height="175" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="3"/>
      <rect x="55" y="130" width="260" height="42" rx="10" fill="#2563EB"/>
      <text x="185" y="158" text-anchor="middle" fill="#FFF" font-size="17" font-weight="bold">1. Global Database</text>
      <text x="185" y="205" text-anchor="middle" fill="#1E293B" font-size="15" font-weight="bold">(Working Memory)</text>
      <text x="185" y="238" text-anchor="middle" fill="#475569" font-size="14">Stores current problem</text>
      <text x="185" y="260" text-anchor="middle" fill="#475569" font-size="14">state and known facts.</text>

      <rect x="370" y="130" width="260" height="175" rx="14" fill="#FEF3C7" stroke="#D97706" stroke-width="3"/>
      <rect x="370" y="130" width="260" height="42" rx="10" fill="#D97706"/>
      <text x="500" y="158" text-anchor="middle" fill="#FFF" font-size="17" font-weight="bold">2. Control Strategy</text>
      <text x="500" y="205" text-anchor="middle" fill="#1E293B" font-size="15" font-weight="bold">(Inference Engine)</text>
      <text x="500" y="238" text-anchor="middle" fill="#475569" font-size="14">Decides WHICH rule to</text>
      <text x="500" y="260" text-anchor="middle" fill="#475569" font-size="14">apply next (Conflict Res.)</text>

      <rect x="685" y="130" width="260" height="175" rx="14" fill="#ECFDF5" stroke="#059669" stroke-width="3"/>
      <rect x="685" y="130" width="260" height="42" rx="10" fill="#059669"/>
      <text x="815" y="158" text-anchor="middle" fill="#FFF" font-size="17" font-weight="bold">3. Production Rules</text>
      <text x="815" y="205" text-anchor="middle" fill="#1E293B" font-size="15" font-weight="bold">(Knowledge Base)</text>
      <text x="815" y="238" text-anchor="middle" fill="#475569" font-size="14">IF &lt;condition&gt;</text>
      <text x="815" y="260" text-anchor="middle" fill="#475569" font-size="14">THEN &lt;action&gt;</text>

      <!-- Arrows -->
      <line x1="315" y1="195" x2="365" y2="195" stroke="#1E40AF" stroke-width="4" marker-end="url(#arr)"/>
      <line x1="365" y1="245" x2="315" y2="245" stroke="#1E40AF" stroke-width="4" marker-end="url(#arr)"/>
      <line x1="630" y1="195" x2="680" y2="195" stroke="#1E40AF" stroke-width="4" marker-end="url(#arr)"/>
      <line x1="680" y1="245" x2="630" y2="245" stroke="#1E40AF" stroke-width="4" marker-end="url(#arr)"/>

      <!-- Cycle Steps Bottom -->
      <rect x="55" y="345" width="890" height="125" rx="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2"/>
      <text x="500" y="378" text-anchor="middle" fill="#0F172A" font-size="17" font-weight="bold">Recognize – Act Cycle (Repeated until Goal is Reached):</text>
      <text x="500" y="410" text-anchor="middle" fill="#1E40AF" font-size="16" font-weight="bold">1. MATCH rules to Global Database   →   2. SELECT best rule (Control)   →   3. EXECUTE &amp; Update State</text>
      <text x="500" y="445" text-anchor="middle" fill="#059669" font-size="15" font-weight="bold">Real-Life Example: Traffic Signal Controller  |  Automatic AC Thermostat  |  Medical Expert System</text>
    </svg>"""
    render_svg_to_png(chrome_bin, prod_svg, 1000, 500, os.path.join(out_dir, "production_system_diagram.png"), temp_dir)

    # 5. Water Jug State Space Path Diagram (1050 x 500)
    jug_svg = """
    <svg xmlns="http://www.w3.org/2000/svg" width="1050" height="500" viewBox="0 0 1050 500" font-family="Segoe UI, Arial, sans-serif">
      <rect width="1050" height="500" fill="#FFFFFF"/>
      <defs>
        <marker id="arr2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto">
          <path d="M 0 1 L 10 5 L 0 9 z" fill="#0284C7"/>
        </marker>
      </defs>
      <rect x="25" y="15" width="1000" height="46" rx="10" fill="#0F172A"/>
      <text x="525" y="46" text-anchor="middle" fill="#FFF" font-size="21" font-weight="bold">State Space Solution: 4-Litre &amp; 3-Litre Water Jug Problem (Goal: 2 Litres in 4L Jug)</text>

      <!-- Step Boxes -->
      <!-- Row 1: 4 steps -->
      <g text-anchor="middle">
        <rect x="35" y="100" width="190" height="115" rx="12" fill="#EFF6FF" stroke="#0284C7" stroke-width="3"/>
        <text x="130" y="132" fill="#0284C7" font-size="15" font-weight="bold">Start State</text>
        <text x="130" y="168" fill="#0F172A" font-size="28" font-weight="bold">(0, 0)</text>
        <text x="130" y="198" fill="#475569" font-size="13">Both jugs empty</text>

        <line x1="225" y1="158" x2="275" y2="158" stroke="#0284C7" stroke-width="4" marker-end="url(#arr2)"/>
        <text x="250" y="145" fill="#0369A1" font-size="12" font-weight="bold">Fill 3L</text>

        <rect x="285" y="100" width="190" height="115" rx="12" fill="#F8FAFC" stroke="#3B82F6" stroke-width="2.5"/>
        <text x="380" y="132" fill="#2563EB" font-size="15" font-weight="bold">Step 1</text>
        <text x="380" y="168" fill="#0F172A" font-size="28" font-weight="bold">(0, 3)</text>
        <text x="380" y="198" fill="#475569" font-size="13">Fill 3L jug completely</text>

        <line x1="475" y1="158" x2="525" y2="158" stroke="#0284C7" stroke-width="4" marker-end="url(#arr2)"/>
        <text x="500" y="145" fill="#0369A1" font-size="12" font-weight="bold">Pour</text>

        <rect x="535" y="100" width="190" height="115" rx="12" fill="#F8FAFC" stroke="#3B82F6" stroke-width="2.5"/>
        <text x="630" y="132" fill="#2563EB" font-size="15" font-weight="bold">Step 2</text>
        <text x="630" y="168" fill="#0F172A" font-size="28" font-weight="bold">(3, 0)</text>
        <text x="630" y="198" fill="#475569" font-size="13">Pour 3L into 4L jug</text>

        <line x1="725" y1="158" x2="775" y2="158" stroke="#0284C7" stroke-width="4" marker-end="url(#arr2)"/>
        <text x="750" y="145" fill="#0369A1" font-size="12" font-weight="bold">Fill 3L</text>

        <rect x="785" y="100" width="210" height="115" rx="12" fill="#F8FAFC" stroke="#3B82F6" stroke-width="2.5"/>
        <text x="890" y="132" fill="#2563EB" font-size="15" font-weight="bold">Step 3</text>
        <text x="890" y="168" fill="#0F172A" font-size="28" font-weight="bold">(3, 3)</text>
        <text x="890" y="198" fill="#475569" font-size="13">Fill 3L jug again</text>
      </g>

      <!-- Connector down to Row 2 -->
      <path d="M 890 215 L 890 265 L 130 265 L 130 295" fill="none" stroke="#0284C7" stroke-width="4" marker-end="url(#arr2)"/>

      <!-- Row 2: 3 steps -->
      <g text-anchor="middle">
        <rect x="35" y="305" width="250" height="120" rx="12" fill="#FEF3C7" stroke="#D97706" stroke-width="2.5"/>
        <text x="160" y="338" fill="#B45309" font-size="15" font-weight="bold">Step 4: Pour 3L → 4L till full</text>
        <text x="160" y="376" fill="#0F172A" font-size="28" font-weight="bold">(4, 2)</text>
        <text x="160" y="408" fill="#475569" font-size="13">1L moves, 2L remains in 3L jug</text>

        <line x1="285" y1="365" x2="365" y2="365" stroke="#0284C7" stroke-width="4" marker-end="url(#arr2)"/>
        <text x="325" y="352" fill="#0369A1" font-size="12" font-weight="bold">Empty 4L</text>

        <rect x="375" y="305" width="250" height="120" rx="12" fill="#FEF3C7" stroke="#D97706" stroke-width="2.5"/>
        <text x="500" y="338" fill="#B45309" font-size="15" font-weight="bold">Step 5: Empty 4L Jug</text>
        <text x="500" y="376" fill="#0F172A" font-size="28" font-weight="bold">(0, 2)</text>
        <text x="500" y="408" fill="#475569" font-size="13">4L jug empty, 3L holds 2L</text>

        <line x1="625" y1="365" x2="705" y2="365" stroke="#0284C7" stroke-width="4" marker-end="url(#arr2)"/>
        <text x="665" y="352" fill="#0369A1" font-size="12" font-weight="bold">Pour</text>

        <rect x="715" y="305" width="280" height="120" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="4"/>
        <text x="855" y="338" fill="#047857" font-size="16" font-weight="bold">GOAL REACHED! (Step 6)</text>
        <text x="855" y="376" fill="#065F46" font-size="30" font-weight="bold">(2, 0)</text>
        <text x="855" y="408" fill="#065F46" font-size="14" font-weight="bold">2 Litres in 4L jug!</text>
      </g>

      <text x="525" y="472" text-anchor="middle" fill="#334155" font-size="15" font-weight="bold">State (x, y) = (Water in 4L Jug, Water in 3L Jug)  |  Goal = (2, y)</text>
    </svg>"""
    render_svg_to_png(chrome_bin, jug_svg, 1050, 500, os.path.join(out_dir, "water_jug_diagram.png"), temp_dir)

    print("Generated all Module-02 diagrams in:", out_dir)


if __name__ == "__main__":
    main()
