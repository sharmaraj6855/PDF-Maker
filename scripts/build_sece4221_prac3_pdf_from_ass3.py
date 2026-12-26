"""
Builds the Rule-7 Cardless & Transparent 3D SVG PDF presentation for SECE4221 Practical 3
based directly on Ass3.pdf ("Practical - 3: Implementation of Depth-First Search (DFS)"),
updating ONLY:
  f:/PDF Maker/output/SECE4221_Artificial_Intelligence/Practical/Slides_PDF/PRAC-03 - Depth-First Search (DFS) - Slides.pdf
Does NOT modify any .pptx files inside Practical/Slides/.
Enforces GEMINI.md Rules 1-7: Cambria exclusively, single-line headers, soelogo.png,
centered faint watermark.png, Presented by: Mr. Rajkumar Sharma, RKS footer, red + cool
palette keyword highlights, transparent 3D SVGs, cardless general slides, noFill accent
borders ONLY on comparison tables, and compact light-mode Python code (10.6-11.0 pt).
"""
from __future__ import annotations

import html
import os
import shutil
import subprocess
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(__file__))
import build_sece4221_prac4_pdf_from_ass as base

OUT_PDF = os.path.join(
    base.ROOT, "output", "SECE4221_Artificial_Intelligence", "Practical",
    "Slides_PDF", "PRAC-03 - Depth-First Search (DFS) - Slides.pdf",
)
TMP_DIR = os.path.join(base.ROOT, "temp", "ai_prac3_pdf")

R, T, B, G, V, A = base.R, base.T, base.B, base.G, base.V, base.A


def svg_dfs_tree_hero() -> str:
    return f"""<svg viewBox='0 0 465 355' width='450' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>
  {base._SVG_DEFS}
  <!-- Tree edges -->
  <line x1='232' y1='48' x2='140' y2='122' stroke='#0D7377' stroke-width='4.2'/>
  <line x1='232' y1='48' x2='330' y2='122' stroke='#CBD5E1' stroke-width='2.4'/>
  <line x1='140' y1='122' x2='85' y2='202' stroke='#0D7377' stroke-width='4.2'/>
  <line x1='140' y1='122' x2='195' y2='202' stroke='#CBD5E1' stroke-width='2.4'/>
  <line x1='330' y1='122' x2='290' y2='202' stroke='#CBD5E1' stroke-width='2.4'/>
  <line x1='330' y1='122' x2='382' y2='202' stroke='#CBD5E1' stroke-width='2.4'/>
  <line x1='85' y1='202' x2='55' y2='282' stroke='#15803D' stroke-width='4.5'/>
  <line x1='85' y1='202' x2='122' y2='282' stroke='#CBD5E1' stroke-width='2.4'/>

  <g filter='url(#ds)'>
    <circle cx='232' cy='48' r='26' fill='url(#sNavy)' stroke='#93C5FD' stroke-width='1.5'/>
    <text x='232' y='53' text-anchor='middle' font-size='13' font-weight='bold' fill='#FFF'>START</text>
    <text x='320' y='44' font-size='13' font-weight='bold' fill='#0B6E73'>go deep first ↓</text>

    <circle cx='140' cy='122' r='22' fill='url(#sTeal)'/><text x='140' y='127' text-anchor='middle' font-size='13' font-weight='bold' fill='#FFF'>1</text>
    <circle cx='330' cy='122' r='21' fill='#E2E8F0' stroke='#64748B' stroke-width='1.5'/><text x='330' y='127' text-anchor='middle' font-size='12' font-weight='bold' fill='#475569'>—</text>

    <circle cx='85' cy='202' r='22' fill='url(#sTeal)'/><text x='85' y='207' text-anchor='middle' font-size='13' font-weight='bold' fill='#FFF'>2</text>
    <circle cx='195' cy='202' r='20' fill='#E2E8F0' stroke='#64748B'/><text x='195' y='207' text-anchor='middle' font-size='12' fill='#475569'>—</text>
    <circle cx='290' cy='202' r='20' fill='#E2E8F0' stroke='#64748B'/><text x='290' y='207' text-anchor='middle' font-size='12' fill='#475569'>—</text>
    <circle cx='382' cy='202' r='20' fill='#E2E8F0' stroke='#64748B'/><text x='382' y='207' text-anchor='middle' font-size='12' fill='#475569'>—</text>

    <circle cx='55' cy='282' r='25' fill='url(#sGreen)' stroke='#6EE7B7' stroke-width='1.8'/>
    <text x='55' y='287' text-anchor='middle' font-size='12.5' font-weight='bold' fill='#FFF'>GOAL</text>
    <circle cx='122' cy='282' r='18' fill='#E2E8F0' stroke='#64748B'/>
  </g>
  <text x='232' y='336' text-anchor='middle' font-size='13.5' font-weight='bold' fill='#0F294A'>LIFO Stack Exploration + Backtracking on Dead Ends</text>
</svg>"""


def svg_dfs_5step_output() -> str:
    boxes = [
        ("1. Initial State", "Start Config", "e.g. (0, 0) or board", "url(#gBlue)"),
        ("2. Goal State", "Stop Condition", "Jug = T or Goal board", "url(#gTeal)"),
        ("3. States Explored", "Stack-Pop Order", "Exact popped sequence", "url(#gNavy)"),
        ("4. Solution Path", "Op + State Steps", "Rebuilt via parent", "url(#gAmber)"),
        ("5. Step Count", "Path Length", "Note: NOT min guaranteed!", "url(#gGreen)"),
    ]
    parts = [f"<svg viewBox='0 0 1180 165' width='1150' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>{base._SVG_DEFS}"]
    for i, (h, sub, desc, grad) in enumerate(boxes):
        x = 12 + i * 234
        parts.append(f"<g filter='url(#ds)'><rect x='{x}' y='14' width='212' height='126' rx='12' fill='{grad}' stroke='#FFFFFF' stroke-opacity='0.45' stroke-width='1.5'/>")
        parts.append(f"<text x='{x+106}' y='46' text-anchor='middle' font-size='18' font-weight='bold' fill='#FFFFFF'>{h}</text>")
        parts.append(f"<line x1='{x+22}' y1='58' x2='{x+190}' y2='58' stroke='#FFFFFF' stroke-opacity='0.35'/>")
        parts.append(f"<text x='{x+106}' y='86' text-anchor='middle' font-size='15' font-weight='bold' fill='#FDE68A'>{sub}</text>")
        parts.append(f"<text x='{x+106}' y='116' text-anchor='middle' font-size='13' fill='#F1F5F9'>{desc}</text></g>")
        if i < 4:
            ax = x + 215
            parts.append(f"<polygon points='{ax},72 {ax+11},77 {ax},82' fill='#0F294A'/>")
    parts.append("</svg>")
    return "".join(parts)


def svg_stack_reverse() -> str:
    return f"""<svg viewBox='0 0 1140 230' width='1120' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>
  {base._SVG_DEFS}
  <text x='230' y='24' text-anchor='middle' font-size='17' font-weight='bold' fill='#0F294A'>1. Generated Successor Order</text>
  <rect x='25' y='42' width='410' height='155' rx='10' fill='none' stroke='#0369A1' stroke-width='2'/>
  <text x='46' y='74' font-size='15.5' font-weight='bold' fill='#15803D'>1st → Fill A  (Explore FIRST!)</text>
  <text x='46' y='100' font-size='15' fill='#0F294A'>2nd → Fill B</text>
  <text x='46' y='125' font-size='15' fill='#475569'>3rd → Empty A  |  4th → Empty B</text>
  <text x='46' y='150' font-size='15' fill='#475569'>5th → Pour A→B  |  6th → Pour B→A</text>
  <text x='230' y='182' text-anchor='middle' font-size='13.5' font-weight='bold' fill='#C41414'>Push onto LIFO stack in reversed(...) order!</text>

  <text x='535' y='120' text-anchor='middle' font-size='26' font-weight='bold' fill='#0F294A'>⟹</text>

  <text x='830' y='24' text-anchor='middle' font-size='17' font-weight='bold' fill='#0B6E73'>2. LIFO Stack Memory (pop() takes TOP)</text>
  <line x1='660' y1='40' x2='660' y2='202' stroke='#0F294A' stroke-width='3.5'/>
  <line x1='660' y1='202' x2='995' y2='202' stroke='#0F294A' stroke-width='3.5'/>
  <line x1='995' y1='40' x2='995' y2='202' stroke='#0F294A' stroke-width='3.5'/>

  <g filter='url(#ds)'>
    <rect x='674' y='50' width='306' height='36' rx='6' fill='url(#gGreen)'/>
    <text x='827' y='73' text-anchor='middle' font-size='15.5' font-weight='bold' fill='#FFF'>TOP → Fill A  (Popped Next!)</text>
    <rect x='674' y='94' width='306' height='32' rx='6' fill='url(#gTeal)'/>
    <text x='827' y='115' text-anchor='middle' font-size='14.5' font-weight='bold' fill='#FFF'>Fill B</text>
    <rect x='674' y='133' width='306' height='30' rx='6' fill='url(#gNavy)'/>
    <text x='827' y='153' text-anchor='middle' font-size='13.5' fill='#E2E8F0'>Empty A / B ...</text>
    <rect x='674' y='168' width='306' height='26' rx='5' fill='#E2E8F0' stroke='#64748B'/>
    <text x='827' y='186' text-anchor='middle' font-size='13' font-weight='bold' fill='#334155'>BOTTOM: Pour B→A</text>
  </g>
</svg>"""


def svg_wj_scen1_path() -> str:
    steps = [("(0, 0)", "Initial"), ("(4, 0)", "Fill A"), ("(4, 3)", "Fill B"),
             ("(0, 3)", "Empty A"), ("(3, 0)", "Pour B→A"), ("(3, 3)", "Fill B"), ("(4, 2)", "Pour B→A ✓")]
    parts = [f"<svg viewBox='0 0 1160 120' width='1140' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>{base._SVG_DEFS}"]
    for i, (st, op) in enumerate(steps):
        x = 12 + i * 165
        grad = "url(#gGreen)" if i == len(steps) - 1 else ("url(#gNavy)" if i == 0 else "url(#gTeal)")
        parts.append(f"<g filter='url(#ds)'><rect x='{x}' y='18' width='138' height='74' rx='9' fill='{grad}'/>")
        parts.append(f"<text x='{x+69}' y='46' text-anchor='middle' font-size='17' font-weight='bold' fill='#FFF'>{st}</text>")
        parts.append(f"<text x='{x+69}' y='74' text-anchor='middle' font-size='13.5' fill='#FDE68A'>{op}</text></g>")
        if i < len(steps) - 1:
            parts.append(f"<polygon points='{x+142},50 {x+156},55 {x+142},60' fill='#0F294A'/>")
    parts.append("</svg>")
    return "".join(parts)


def svg_8p_dfs_scenarios() -> str:
    boards = [
        ("Scenario 1 · Depth limit: 4", [1,2,3, 4,0,6, 7,5,8]),
        ("Scenario 2 · Depth limit: 6", [1,3,0, 4,2,5, 7,8,6]),
        ("Scenario 3 · Depth limit: 7", [1,2,3, 4,6,8, 7,0,5]),
        ("Scenario 4 · Depth limit: 10", [2,5,3, 1,0,6, 4,7,8]),
        ("Scenario 5 · Depth limit: 12", [4,1,3, 7,0,5, 8,2,6]),
        ("Scenario 6 · Depth limit: 14", [1,3,8, 4,2,5, 7,6,0]),
        ("Scenario 7 · Depth limit: 16", [0,1,5, 4,3,8, 7,6,2]),
        ("Scenario 8 · Depth limit: 18", [0,2,3, 1,7,6, 4,8,5]),
    ]
    parts = [f"<svg viewBox='0 0 1160 445' width='1140' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif'>{base._SVG_DEFS}"]
    for idx, (lbl, bd) in enumerate(boards):
        row, col = idx // 4, idx % 4
        bx = 42 + col * 285
        by = 34 + row * 218
        grad = "url(#gNavy)" if row == 0 else "url(#gTeal)"
        parts.append(base.svg_board_3d(bd, lbl, bx, by, tile=48, gap=6, accent=grad))
    parts.append("</svg>")
    return "".join(parts)


def build_slides() -> list[str]:
    slides: list[str] = []
    wm_u = base._uri(base.WATERMARK)
    lg_u = base._uri(base.SOELOGO)
    TOTAL = 15

    def wrap(idx: int, pill: str, title: str, inner_html: str) -> str:
        return f"""<div class='slide'>
  <img class='wm' src='{wm_u}'/>
  <div class='top-strip'></div>
  <div class='pill'>{pill}</div>
  <img class='logo' src='{lg_u}'/>
  <h1 class='stitle'>{title}</h1>
  <div class='hdr-rule'></div>
  <div class='body'>{inner_html}</div>
  <div class='ftr-rule'></div>
  <div class='ftr-l'>School of Engineering, P P Savani University &nbsp;|&nbsp; SECE4221 – Artificial Intelligence (Practical 3) &nbsp;|&nbsp; RKS</div>
  <div class='ftr-r'>Slide {idx} of {TOTAL}</div>
</div>"""

    # Slide 1: Cover
    slides.append(f"""<div class='slide'>
  <img class='wm' src='{wm_u}'/>
  <div style='position:absolute;left:0;top:0;width:0.42in;height:7.5in;background:#0F294A;z-index:2'></div>
  <div style='position:absolute;left:0.42in;top:0;width:0.14in;height:7.5in;background:#0D7377;z-index:2'></div>
  <img style='position:absolute;left:10.35in;top:0.28in;width:2.55in;z-index:3' src='{lg_u}'/>
  <div style='position:absolute;left:0.95in;top:1.15in;padding:4px 18px;border-radius:99px;background:#EFF6FF;border:1.3pt solid #0284C7;font-size:14pt;font-weight:700;color:#0F294A;z-index:3'>SECE4221 &nbsp;•&nbsp; ARTIFICIAL INTELLIGENCE LAB MANUAL</div>
  <h1 style='position:absolute;left:0.95in;top:1.65in;width:7.2in;margin:0;font-size:34pt;line-height:1.12;color:#0F294A;z-index:3'>Practical 3: Implementation of Depth-First Search (DFS)</h1>
  <p style='position:absolute;left:0.95in;top:2.82in;width:6.8in;font-size:19.5pt;color:#0B6E73;margin:0;z-index:3'>Blind {R('LIFO Stack')} Exploration, {B('Backtracking')}, {G('Water Jug')} &amp; {T('Depth-Limited 8-Puzzle')}</p>
  <div style='position:absolute;left:0.95in;top:3.65in;width:6.7in;display:grid;grid-template-columns:1fr 1fr;gap:14px;z-index:3'>
    <div class='lbar'><div style='font-size:14pt;font-weight:700;color:#0B6E73'>Part A: Water Jug</div><div style='font-size:15.5pt'>8 Scenarios · Fill, Empty, Pour with {B('LIFO Stack')}</div></div>
    <div class='lbar-t'><div style='font-size:14pt;font-weight:700;color:#0369A1'>Part B: 8-Puzzle</div><div style='font-size:15.5pt'>8 Boards · {R('Depth-Limited DFS')} &amp; Cycle Check</div></div>
  </div>
  <div style='position:absolute;right:0.45in;top:1.90in;z-index:2'>{svg_dfs_tree_hero()}</div>
  <div style='position:absolute;left:0.95in;top:5.45in;width:6.2in;border-top:1.5pt solid #CBD5E1;padding-top:12px;z-index:3'>
    <div style='font-size:20pt;font-weight:700;color:#0F294A'>Presented by: &nbsp;<span style='color:#0B6E73'>Mr. Rajkumar Sharma</span></div>
    <div style='font-size:15.5pt;color:#475569;margin-top:4px'>School of Engineering &nbsp;|&nbsp; P P Savani University</div>
  </div>
</div>""")

    # Slide 2: General Instructions & Objective
    slides.append(wrap(2, "INSTRUCTIONS & OBJECTIVE", "Lab Instructions & Practical Objective (CO1)", f"""
    <div class='col2'>
      <div>
        <h2 class='sh sh-bar'>Instructions (General):</h2>
        <ul class='bpts'>
          <li>Work {B('individually')} using {T('Google Colab, Jupyter Notebook, or VS Code')}.</li>
          <li>Implement {R('Depth-First Search (DFS)')} using a {B('LIFO Stack')} ({T('Python list')} append/pop or recursion).</li>
          <li>Add {G('clear comments')} in code explaining stack push order &amp; cycle checks.</li>
          <li>Test the program with multiple initial and goal states.</li>
          <li>Include {V('output screenshots')} &amp; brief explanation in your practical record.</li>
        </ul>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Practical Objective:</h2>
        <ul class='bpts'>
          <li>Understand and implement {R('DFS')} to explore a state space by going {T('as deep as possible')} along one branch before {B('backtracking')}.</li>
          <li>Find a valid path from initial state to goal state using {R('DFS')}.</li>
          <li>Compare the path length, explored count &amp; effort of {R('DFS')} against {G('BFS (Practical 2)')} on the exact same problems.</li>
        </ul>
      </div>
    </div>"""))

    # Slide 3: Task 01 & Task 02
    slides.append(wrap(3, "LAB TASKS", "Task 01 & Task 02: Domains & 5 Expected Outputs", f"""
    <div class='col2' style='margin-bottom:14px'>
      <div class='lbar-b' style='font-size:17.5pt'>
        <strong style='color:#0F294A'>TASK 01 — Part A ({B('Water Jug')}):</strong> Solve using two ungraduated jugs to measure the target quantity of water.
      </div>
      <div class='lbar-t' style='font-size:17.5pt'>
        <strong style='color:#0B6E73'>TASK 01 — Part B ({T('8-Puzzle DL-DFS')}):</strong> Reach goal board using {R('depth-limited DFS')} &amp; path cycle check.
      </div>
    </div>
    {svg_dfs_5step_output()}
    <div class='lbar-r' style='font-size:18pt;margin-top:16px'>
      <strong>TASK 02 Question:</strong> Why does {R('DFS NOT guarantee shortest path')} even with equal action costs? → Because DFS commits deeply to the {B('first valid branch')} reaching the goal (even depth 22) without checking shallower levels first like {G('BFS')}!
    </div>"""))

    # Slide 4: Stack Push-in-Reverse Mechanics
    slides.append(wrap(4, "STACK MECHANICS", "DFS LIFO Stack Mechanics & Reverse Push Rule", f"""
    <div style='margin-top:4px'>{svg_stack_reverse()}</div>
    <div class='col2' style='margin-top:16px'>
      <div class='lbar-g' style='font-size:17.5pt'>
        <strong>Why Reverse Before Pushing?</strong><br>A stack pops {T('Last-In, First-Out')}. Pushing <code>reversed(successors)</code> puts the {G('1st listed rule on TOP')} so it is expanded first!
      </div>
      <div class='lbar-r' style='font-size:17.5pt'>
        <strong>Path Sensitivity Alert:</strong><br>Unlike BFS, the solution path found by DFS depends directly on {R('successor ordering')}. Always document your move order in the lab record!
      </div>
    </div>"""))

    # Slide 5: Part A Water Jug Rules & 8 Scenarios
    slides.append(wrap(5, "PART A: WATER JUG", "Part A: Water Jug Rules & All 8 Assigned Scenarios", f"""
    <div style='display:grid;grid-template-columns:1.1fr 0.9fr;gap:0.4in;align-items:start'>
      <div>
        <table class='tbl' style='font-size:15pt'>
          <tr><th>Scenario</th><th>Jug A</th><th>Jug B</th><th>Target</th></tr>
          <tr><td>1 (Prac 2)</td><td>4 litres</td><td>3 litres</td><td>{G('2 litres')}</td></tr>
          <tr><td>2</td><td>5 litres</td><td>3 litres</td><td>4 litres</td></tr>
          <tr><td>3</td><td>7 litres</td><td>4 litres</td><td>5 litres</td></tr>
          <tr><td>4</td><td>8 litres</td><td>5 litres</td><td>{R('3 litres')}</td></tr>
          <tr><td>5</td><td>6 litres</td><td>4 litres</td><td>2 litres</td></tr>
          <tr><td>6</td><td>9 litres</td><td>4 litres</td><td>7 litres</td></tr>
          <tr><td>7</td><td>10 litres</td><td>6 litres</td><td>8 litres</td></tr>
          <tr><td>8</td><td>11 litres</td><td>7 litres</td><td>6 litres</td></tr>
        </table>
      </div>
      <div>
        <h2 class='sh sh-bar'>Common Rules for All Scenarios:</h2>
        <ul class='bpts' style='font-size:17.5pt'>
          <li>Two jugs available with {R('no measurement markings')}.</li>
          <li>Only 3 allowed ops: {B('Fill completely')}, {B('Empty completely')}, or {T('Pour')} until source empty or destination full.</li>
          <li>Water {R('cannot be wasted')} during pouring; start state is {B('(0, 0)')}.</li>
          <li>Use the {G('same scenario as Practical 2 (BFS)')} for direct comparison in Task 03!</li>
        </ul>
      </div>
    </div>"""))

    # Slide 6: Part A Example Scenario 1 + Path Trace Table
    slides.append(wrap(6, "PART A: EXAMPLE TRACE", "Part A Example: Scenario 1 Representation & Trace Table", f"""
    <div class='lbar-t' style='font-size:17.5pt;margin-bottom:8px'>
      Scenario 1 ({B('A=4, B=3, Target=2')}): Start {B('(0,0)')} → Goal when {G('a == 2 or b == 2')}. Successor order: {T('Fill A, Fill B, Empty A, Empty B, Pour A→B, Pour B→A')}.
    </div>
    {svg_wj_scen1_path()}
    <div class='col2' style='margin-top:10px'>
      <div>
        <h2 class='sh sh-bar'>Record Your DFS Solution Path:</h2>
        <table class='tbl' style='font-size:14pt'>
          <tr><th>Step</th><th>Operation</th><th>State (A, B)</th></tr>
          <tr><td>0</td><td>Initial state</td><td>(0, 0)</td></tr>
          <tr><td>1</td><td>Fill A</td><td>(4, 0)</td></tr>
          <tr><td>2</td><td>Fill B</td><td>(4, 3)</td></tr>
          <tr><td>3</td><td>Empty A</td><td>(0, 3)</td></tr>
          <tr><td>4..6</td><td>Pour B→A → Fill B → Pour B→A</td><td>{G('(4, 2) [6 steps]')}</td></tr>
        </table>
      </div>
      <div class='lbar-r' style='font-size:17pt;margin-top:14px'>
        <strong>Comparison Note:</strong><br>Using this exact push order, DFS reaches {G('(4, 2)')} in {R('6 steps')} (7 popped), while BFS finds {G('4 steps')}! Test how your scenario behaves!
      </div>
    </div>"""))

    # Slide 7: Part A Student Coding Rules & Water Jug DFS Python Code
    slides.append(wrap(7, "PART A: PYTHON CODE", "Part A Student Rules & Water Jug DFS Solver", f"""
    <div style='display:grid;grid-template-columns:0.85fr 1.15fr;gap:0.35in;align-items:start'>
      <div>
        <h2 class='sh sh-bar'>Student Coding Rules:</h2>
        <ul class='bpts' style='font-size:16pt'>
          <li>Represent state as tuple {B('(Jug_A, Jug_B)')}.</li>
          <li>Use {T('LIFO stack')} (<code>list.append</code> / <code>pop</code>).</li>
          <li>Maintain {G('visited set')} to prevent cycles.</li>
          <li>Store parent dict / path &amp; {R('never hardcode')} steps.</li>
        </ul>
      </div>
      <div>{base.hi_py('''def water_jug_dfs(cap_a, cap_b, target):
    stack = [((0, 0), [("Initial", (0, 0))])]
    visited, popped = set(), []
    while stack:
        (a, b), path = stack.pop()
        if (a, b) in visited: continue
        visited.add((a, b)); popped.append((a, b))
        if a == target or b == target:
            return path, popped
        pa = min(a, cap_b - b); pb = min(b, cap_a - a)
        succs = [
            ("Fill A", (cap_a, b)), ("Fill B", (a, cap_b)),
            ("Empty A", (0, b)),    ("Empty B", (a, 0)),
            ("Pour A->B", (a - pa, b + pa)),
            ("Pour B->A", (a + pb, b - pb)),
        ]
        for op, nxt in reversed(succs):
            if nxt not in visited:
                stack.append((nxt, path + [(op, nxt)]))
    return [], popped''', 10.6)}</div>
    </div>"""))

    # Slide 8: Part B 8-Puzzle Depth-Limited DFS Rules & Goal State
    slides.append(wrap(8, "PART B: 8-PUZZLE", "Part B: 8-Puzzle Depth-Limited DFS Rules & Goal", f"""
    <div style='display:grid;grid-template-columns:1.25fr 0.75fr;gap:0.4in;align-items:start'>
      <div>
        <h2 class='sh sh-bar'>Common Rules for 8-Puzzle Scenarios:</h2>
        <ul class='bpts'>
          <li>3 × 3 grid with tiles {B('1–8')} and one blank ({R('0')}); only the blank moves ({T('Up, Down, Left, Right')}).</li>
          <li>Each move costs {B('1 step')}; display solution path &amp; step count.</li>
          <li>Use {R('depth-limited DFS')}: do {R('not expand deeper')} than your scenario's assigned depth limit!</li>
          <li>Check current branch ({G('cycle check')}) so states already on the current path are not revisited.</li>
        </ul>
      </div>
      <div style='text-align:center'>
        <h2 class='sh-teal sh-bar-teal'>Common Goal State:</h2>
        <svg viewBox='0 0 210 210' width='205' xmlns='http://www.w3.org/2000/svg' font-family='Cambria, Georgia, serif' style='margin-top:8px'>
          {base._SVG_DEFS}
          {base.svg_board_3d([1,2,3, 4,5,6, 7,8,0], "Same Goal (All 8)", 25, 22, tile=48, gap=6, accent="url(#gNavy)")}
        </svg>
      </div>
    </div>"""))

    # Slide 9: Part B All 8 Scenarios & Depth Limits
    slides.append(wrap(9, "PART B: SCENARIOS 1–8", "Part B: All 8 Assigned 8-Puzzle Scenarios & Limits", f"""
    <div style='text-align:center;margin-top:2px'>{svg_8p_dfs_scenarios()}</div>
    <div class='lbar-r' style='font-size:17pt;margin-top:6px'>
      Notice each scenario enforces a {R('strict depth limit')} (<b>4</b> to <b>18</b>). Without a limit, blind DFS explores massive dead branches!
    </div>"""))

    # Slide 10: Part B Instructions & Recording Table
    slides.append(wrap(10, "PART B: RECORDING", "Part B: Instructions & DFS Solution Trace Table", f"""
    <div style='display:grid;grid-template-columns:1.05fr 0.95fr;gap:0.4in;align-items:start'>
      <div>
        <h2 class='sh sh-bar'>Part B Student Instructions:</h2>
        <ul class='bpts' style='font-size:16.8pt'>
          <li>Represent state as a {B('tuple of 9 ints')} with {R('0')} blank; implement {T('depth-limited DFS')} via stack or recursion.</li>
          <li>Skip states already on current path; store parent/path to reconstruct route.</li>
          <li>If DFS finds {R('no solution within the limit')}, report it &amp; explain why depth limit matters.</li>
          <li>Run same board with {G('BFS')} and add metrics to {B('Task 03')} comparison table!</li>
        </ul>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Record DFS Path (State Move Order):</h2>
        <table class='tbl' style='margin-top:8px;font-size:14.5pt'>
          <tr><th>Step</th><th>Move</th><th>State (row1 · row2 · row3)</th></tr>
          <tr><td>0</td><td>Initial State</td><td>(assigned initial board)</td></tr>
          <tr><td>1</td><td>—</td><td>—</td></tr>
          <tr><td>2</td><td>—</td><td>—</td></tr>
          <tr><td>3..K</td><td>...</td><td>{G('1 2 3 · 4 5 6 · 7 8 _')}</td></tr>
        </table>
      </div>
    </div>"""))

    # Slide 11: Part B Python Code
    slides.append(wrap(11, "PART B: PYTHON CODE", "Part B Python Code: Depth-Limited DFS & BFS Solver", f"""
    <div class='col2' style='gap:0.32in'>
      <div>{base.hi_py('''from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def get_moves(s):
    z = s.index(0); r, c = z // 3, z % 3
    out = []
    for mv, (dr, dc) in [('Up',(-1,0)),('Down',(1,0)),('Left',(0,-1)),('Right',(0,1))]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            nz = nr * 3 + nc; l = list(s)
            l[z], l[nz] = l[nz], l[z]; out.append((mv, tuple(l)))
    return out

def dldfs_8puzzle(start, limit):
    stack = [(start, 0, [("Initial", start)], {start})]
    explored = 0
    while stack:
        st, depth, path, on_path = stack.pop()
        explored += 1
        if st == GOAL: return path, explored
        if depth < limit:
            for mv, nxt in reversed(get_moves(st)):
                if nxt not in on_path:
                    stack.append((nxt, depth + 1, path + [(mv, nxt)], on_path | {nxt}))
    return [], explored''', 10.4)}</div>
      <div>{base.hi_py('''def bfs_8puzzle(start):
    q = deque([(start, 0)])
    visited, explored = {start}, 0
    while q:
        st, steps = q.popleft(); explored += 1
        if st == GOAL: return steps, explored
        for _, nxt in get_moves(st):
            if nxt not in visited:
                visited.add(nxt); q.append((nxt, steps + 1))
    return -1, explored

# Example Scenario 1 (limit=4) vs Scenario 3 (limit=7)
for sc, board, lim in [(1, (1,2,3,4,0,6,7,5,8), 4),
                       (3, (1,2,3,4,6,8,7,0,5), 7)]:
    dp, de = dldfs_8puzzle(board, lim)
    bs, be = bfs_8puzzle(board)
    print(f"Scen {sc}: DFS={len(dp)-1} ({de} exp) | BFS={bs} ({be} exp)")''', 10.4)}</div>
    </div>"""))

    # Slide 12: Verified Executed Benchmarks
    slides.append(wrap(12, "VERIFIED OUTPUTS", "Verified Runs: Water Jug & 8-Puzzle DFS vs BFS", f"""
    <div style='display:grid;grid-template-columns:1.15fr 0.85fr;gap:0.4in;align-items:start'>
      <div>
        <h2 class='sh sh-bar'>Part A Water Jug Executed Results (Live Python):</h2>
        <div class='cmp-wrap' style='margin-top:8px'>
          <table class='tbl' style='font-size:14pt'>
            <tr><th>Scenario</th><th>DFS Steps</th><th>DFS Exp</th><th>BFS Steps</th><th>BFS Exp</th></tr>
            <tr><td>1: (4,3)→2</td><td>6</td><td>7</td><td>{G('4 (Opt)')}</td><td>10</td></tr>
            <tr><td>2: (5,3)→4</td><td>10</td><td>11</td><td>{G('6 (Opt)')}</td><td>13</td></tr>
            <tr><td>4: (8,5)→3</td><td>{R('22 (Deep!)')}</td><td>23</td><td>{G('2 (Opt)')}</td><td>5</td></tr>
            <tr><td>5: (6,4)→2</td><td>6</td><td>7</td><td>{G('2 (Opt)')}</td><td>5</td></tr>
            <tr><td>8: (11,7)→6</td><td>12</td><td>13</td><td>{G('10 (Opt)')}</td><td>22</td></tr>
          </table>
        </div>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Part B 8-Puzzle Executed Results:</h2>
        <div class='cmp-wrap' style='margin-top:8px'>
          <table class='tbl' style='font-size:14pt'>
            <tr><th>Board (Limit)</th><th>DL-DFS Steps</th><th>DFS Exp</th><th>BFS Steps</th><th>BFS Exp</th></tr>
            <tr><td>Scen 1 (4)</td><td>2</td><td>16</td><td>2</td><td>9</td></tr>
            <tr><td>Scen 2 (6)</td><td>4</td><td>72</td><td>4</td><td>29</td></tr>
            <tr><td>Scen 3 (7)</td><td>{R('7')}</td><td>97</td><td>{G('5 (Opt)')}</td><td>59</td></tr>
            <tr><td>Scen 4 (10)</td><td>6</td><td>35</td><td>6</td><td>71</td></tr>
            <tr><td>Scen 5 (12)</td><td>8</td><td>950</td><td>8</td><td>243</td></tr>
          </table>
        </div>
      </div>
    </div>"""))

    # Slide 13: Task 03 Complete Comparison Table
    slides.append(wrap(13, "TASK 03: COMPARISON", "Task 03: Complete BFS vs DFS Comparison Table", f"""
    <p style='font-size:17.5pt;margin:0 0 10px'>Complete one comparison table per part (Part A Water Jug &amp; Part B 8-Puzzle):</p>
    <div class='cmp-wrap'>
      <table class='tbl' style='font-size:15.5pt'>
        <tr><th style='width:34%'>Criterion</th><th style='width:33%'>BFS (Practical 2)</th><th style='width:33%'>DFS (Practical 3)</th></tr>
        <tr><td><strong>Data structure used</strong></td><td>{B('Queue (FIFO / deque)')}</td><td>{T('Stack (LIFO list) / Recursion')}</td></tr>
        <tr><td><strong>Number of steps in solution path</strong></td><td>{G('Minimum / Optimal (equal cost)')}</td><td>{R('Not minimum (depends on push order)')}</td></tr>
        <tr><td><strong>Number of states explored</strong></td><td>Often larger in Water Jug; steady by level</td><td>Often deeper or fails if limit too small</td></tr>
        <tr><td><strong>Shortest path guaranteed?</strong></td><td>{G('Yes (for equal action cost)')}</td><td>{R('No (finds first goal branch reached)')}</td></tr>
        <tr><td><strong>Which used less memory, and why?</strong></td><td colspan='2'>{G('DFS uses far less memory')} — {T('O(b·m)')} storing only the active single path + siblings, whereas BFS stores every frontier node across levels in {R('O(b^d)')} memory!</td></tr>
      </table>
    </div>"""))

    # Slide 14: Submission & Viva Review
    slides.append(wrap(14, "SUBMISSION & VIVA", "Submission Checklist & Viva Key Takeaways", f"""
    <div class='col2'>
      <div>
        <h2 class='sh sh-bar'>Practical Record Submission:</h2>
        <ul class='bpts'>
          <li>Submit complete {B('Python source code')} ({R('no hardcoded solution!')}) with clear comments.</li>
          <li>Attach {T('output screenshots')} &amp; filled solution path tables for both {B('Part A')} and {T('Part B')}.</li>
          <li>State the exact {G('successor move order')} used in your stack pushes.</li>
          <li>Include completed {B('Task 03 (DFS vs BFS)')} comparison tables for Part A &amp; Part B.</li>
        </ul>
      </div>
      <div>
        <h2 class='sh-teal sh-bar-teal'>Quick Viva Questions &amp; Answers:</h2>
        <div class='lbar-r' style='font-size:16.5pt'><strong>Q1:</strong> Why use a {R('depth limit')} in Part B 8-Puzzle?<br>→ Unbounded DFS can chase thousands of deep non-optimal states cleanly prevented by the limit.</div>
        <div class='lbar-b' style='font-size:16.5pt'><strong>Q2:</strong> Why does Part B skip {B('on_path')} states instead of global visited?<br>→ Another shallower branch might reuse a state at smaller depth!</div>
        <div class='lbar-t' style='font-size:16.5pt'><strong>Q3:</strong> Time &amp; Space Complexity of DFS?<br>→ Time: {R('O(b^m)')}, Space: {G('O(b·m)')} (linear in max depth <b>m</b>).</div>
      </div>
    </div>"""))

    # Slide 15: Clean Interactive Thank You Closing Slide
    slides.append(f"""<div class='slide'>
  <img class='wm' src='{wm_u}'/>
  <div style='position:absolute;left:0;top:0;width:0.42in;height:7.5in;background:#0F294A;z-index:2'></div>
  <div style='position:absolute;left:0.42in;top:0;width:0.14in;height:7.5in;background:#0D7377;z-index:2'></div>
  <img style='position:absolute;left:10.35in;top:0.28in;width:2.55in;z-index:3' src='{lg_u}'/>
  <div style='position:absolute;left:1.2in;top:2.1in;width:6.6in;z-index:3'>
    <div style='display:inline-block;padding:4px 16px;border-radius:99px;background:#ECFDF5;border:1.2pt solid #15803D;color:#15803D;font-size:13.5pt;font-weight:700'>SECE4221 • ARTIFICIAL INTELLIGENCE LAB</div>
    <h1 style='font-size:56pt;color:#0F294A;margin:14px 0 8px'>Thank You</h1>
    <p style='font-size:21pt;color:#0B6E73;margin:0 0 22px'>Practical 3: Depth-First Search (Water Jug &amp; 8-Puzzle)</p>
    <div style='border-top:1.5pt solid #CBD5E1;padding-top:12px'>
      <div style='font-size:19.5pt;font-weight:700;color:#0F294A'>Presented by: &nbsp;<span style='color:#0B6E73'>Mr. Rajkumar Sharma</span></div>
      <div style='font-size:15pt;color:#475569;margin-top:4px'>School of Engineering &nbsp;|&nbsp; P P Savani University</div>
    </div>
  </div>
  <div style='position:absolute;right:0.65in;top:1.85in;z-index:2'>{svg_dfs_tree_hero()}</div>
  <div class='ftr-rule'></div>
  <div class='ftr-l'>School of Engineering, P P Savani University &nbsp;|&nbsp; SECE4221 – Artificial Intelligence (Practical 3) &nbsp;|&nbsp; RKS</div>
  <div class='ftr-r'>Slide {TOTAL} of {TOTAL}</div>
</div>""")

    return slides


def main():
    if os.path.exists(TMP_DIR):
        shutil.rmtree(TMP_DIR)
    os.makedirs(TMP_DIR, exist_ok=True)
    slides = build_slides()
    full_html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{base.SLIDE_CSS}</style></head><body>{''.join(slides)}</body></html>"
    hp = os.path.join(TMP_DIR, "prac3.html")
    rp = os.path.join(TMP_DIR, "prac3_raw.pdf")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = base._find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={rp}", base._uri(hp)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    doc = pymupdf.open(rp)
    toc = [
        [1, "Cover: Practical 3 — Depth-First Search (DFS)", 1],
        [1, "Lab Instructions & Practical Objective", 2],
        [1, "Task 01 & Task 02: Domains & Expected Outputs", 3],
        [1, "DFS Stack Mechanics & Reverse Push Order", 4],
        [1, "Part A: Water Jug Rules & All 8 Scenarios", 5],
        [1, "Part A Worked Trace: Scenario 1", 6],
        [1, "Part A Rules & Water Jug DFS Python Code", 7],
        [1, "Part B: 8-Puzzle Depth-Limited DFS Rules", 8],
        [1, "Part B: Assigned Scenarios (1–8) & Limits", 9],
        [1, "Part B Rules & Solution Trace Table", 10],
        [1, "Part B Python Code: DL-DFS & BFS Solver", 11],
        [1, "Verified Runs: DFS vs BFS Benchmarks", 12],
        [1, "Task 03: Complete BFS vs DFS Comparison", 13],
        [1, "Submission Checklist & Viva Takeaways", 14],
        [1, "Closing — Thank You", 15],
    ]
    doc.set_toc(toc)
    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
    tmp_out = OUT_PDF + ".tmp.pdf"
    doc.save(tmp_out, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp_out, OUT_PDF)
    print(f"SAVED {OUT_PDF} ({len(slides)} slides)")


if __name__ == "__main__":
    main()
