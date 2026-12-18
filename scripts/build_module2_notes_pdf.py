#!/usr/bin/env python3
"""
Builds a cool, colorful, publication-ready A4 PDF study notes booklet
for SECE4221 Module 02 (Problems, State Space Search & Heuristic Search Techniques),
embedding all diagrams, real-life examples, easy-to-understand explanations,
comparison tables, practice quiz, clickable TOC bookmarks, and cool page footers.
"""

import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PIL import Image
try:
    import pymupdf as fitz
except ImportError:
    import fitz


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


def build_notes_html(html_path: str, assets_dir: str):
    def img_uri(filename: str) -> str:
        p = os.path.join(assets_dir, filename).replace("\\", "/")
        return f"file:///{p.lstrip('/')}"

    doc_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>SECE4221 Module 02 – State Space Search &amp; Heuristic Search Notes</title>
  <style>
    @page {{
      size: A4 portrait;
      margin: 13mm 13mm 16mm 13mm;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
      color: #0f172a;
      font-size: 9.6pt;
      line-height: 1.48;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    /* Cool Ocean / Indigo / Cyan Hero Header */
    .hero {{
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 42%, #0284c7 78%, #06b6d4 100%);
      color: #ffffff;
      border-radius: 14px;
      padding: 18px 22px;
      margin-bottom: 12px;
    }}
    .hero-top {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 6px;
    }}
    .uni-tag {{
      background: rgba(255, 255, 255, 0.16);
      border: 1px solid rgba(255, 255, 255, 0.28);
      padding: 3px 11px;
      border-radius: 999px;
      font-size: 8.2pt;
      font-weight: 700;
      letter-spacing: 0.4px;
    }}
    .mod-tag {{
      background: #06b6d4;
      color: #0f172a;
      padding: 3px 11px;
      border-radius: 999px;
      font-size: 8.2pt;
      font-weight: 800;
    }}
    .hero h1 {{
      margin: 0 0 4px;
      font-size: 18.5pt;
      font-weight: 800;
      line-height: 1.2;
    }}
    .hero p {{
      margin: 0 0 11px;
      font-size: 9.4pt;
      color: #e0f2fe;
    }}
    .stats-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 8px;
    }}
    .stat-box {{
      background: rgba(255, 255, 255, 0.14);
      border: 1px solid rgba(255, 255, 255, 0.24);
      border-radius: 8px;
      padding: 5px 8px;
      text-align: center;
    }}
    .stat-box b {{ display: block; font-size: 11.5pt; color: #ffffff; }}
    .stat-box span {{ font-size: 7.4pt; color: #bae6fd; }}

    /* Quick Jump Navigation */
    .toc-box {{
      background: rgba(240, 249, 255, 0.85);
      border: 1.5px solid #bae6fd;
      border-radius: 11px;
      padding: 10px 12px;
      margin-bottom: 12px;
    }}
    .toc-title {{
      font-size: 9.5pt;
      font-weight: 800;
      color: #0c4a6e;
      margin: 0 0 7px;
    }}
    .toc-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 6px;
    }}
    .toc-btn {{
      display: block;
      text-decoration: none;
      color: #ffffff;
      font-size: 8pt;
      font-weight: 700;
      padding: 6px 7px;
      border-radius: 7px;
      text-align: center;
    }}
    .g-blue {{ background: linear-gradient(135deg, #1d4ed8, #0284c7); }}
    .g-teal {{ background: linear-gradient(135deg, #0d9488, #06b6d4); }}
    .g-indigo {{ background: linear-gradient(135deg, #4338ca, #6366f1); }}
    .g-emerald {{ background: linear-gradient(135deg, #059669, #10b981); }}
    .g-violet {{ background: linear-gradient(135deg, #6d28d9, #8b5cf6); }}
    .g-sky {{ background: linear-gradient(135deg, #0369a1, #38bdf8); }}
    .g-amber {{ background: linear-gradient(135deg, #d97706, #f59e0b); }}
    .g-slate {{ background: linear-gradient(135deg, #0f172a, #334155); }}

    /* Section Headers */
    .sec-banner {{
      background: linear-gradient(90deg, #0f172a, #1e40af, #0284c7);
      color: #ffffff;
      padding: 7px 13px;
      border-radius: 9px;
      font-size: 11pt;
      font-weight: 800;
      margin: 12px 0 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      break-after: avoid;
      page-break-after: avoid;
    }}
    .sec-banner.teal {{ background: linear-gradient(90deg, #115e59, #0d9488, #06b6d4); }}
    .sec-banner.indigo {{ background: linear-gradient(90deg, #312e81, #4f46e5, #0ea5e9); }}
    .sec-banner.emerald {{ background: linear-gradient(90deg, #065f46, #059669, #14b8a6); }}
    .sec-banner.violet {{ background: linear-gradient(90deg, #4c1d95, #7c3aed, #2563eb); }}
    .back-link {{
      color: #ffffff;
      text-decoration: none;
      font-size: 7.6pt;
      background: rgba(255, 255, 255, 0.22);
      padding: 2px 8px;
      border-radius: 999px;
    }}

    /* Cool Cards & Callouts */
    .card {{
      background: rgba(255, 255, 255, 0.78);
      border: 1px solid #cbd5e1;
      border-left: 4px solid #0284c7;
      border-radius: 9px;
      padding: 9px 12px;
      margin-bottom: 8px;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .card.indigo {{ border-left-color: #4f46e5; }}
    .card.teal {{ border-left-color: #0d9488; }}
    .card.emerald {{ border-left-color: #059669; background: rgba(236, 253, 245, 0.80); border-color: #a7f3d0; }}
    .card.sky {{ border-left-color: #0284c7; background: rgba(240, 249, 255, 0.82); border-color: #bae6fd; }}
    .card.amber {{ border-left-color: #d97706; background: rgba(255, 251, 235, 0.84); border-color: #fde68a; }}
    .card.rose {{ border-left-color: #e11d48; background: rgba(255, 241, 242, 0.82); border-color: #fecdd3; }}

    .card-title {{
      font-size: 10pt;
      font-weight: 800;
      color: #0f172a;
      margin: 0 0 4px;
      display: flex;
      align-items: center;
      gap: 6px;
    }}
    .pill {{
      font-size: 7.2pt;
      font-weight: 800;
      color: #ffffff;
      padding: 1.5px 7px;
      border-radius: 999px;
      text-transform: uppercase;
    }}
    .p-blue {{ background: #0284c7; }}
    .p-emerald {{ background: #059669; }}
    .p-indigo {{ background: #4f46e5; }}
    .p-amber {{ background: #d97706; }}
    .p-rose {{ background: #e11d48; }}
    .p-teal {{ background: #0d9488; }}

    ul, ol {{ margin: 4px 0 2px; padding-left: 18px; }}
    li {{ margin-bottom: 2.5px; }}
    p {{ margin: 0 0 5px; }}

    .two-col {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }}
    .puzzle-row {{
      display: grid;
      grid-template-columns: 1.55fr 1fr;
      gap: 10px;
      align-items: center;
    }}
    .puzzle-boards {{
      display: flex;
      gap: 12px;
      justify-content: center;
    }}
    table.mini-board {{
      border-collapse: collapse;
      width: 108px;
      text-align: center;
      font-weight: 800;
      font-size: 11pt;
    }}
    table.mini-board th {{
      background: #0284c7;
      color: #fff;
      font-size: 8pt;
      padding: 3px;
    }}
    table.mini-board th.goal {{ background: #059669; }}
    table.mini-board td {{
      border: 1.5px solid #94a3b8;
      height: 28px;
      width: 36px;
      background: #ffffff;
    }}

    /* Data Tables */
    table.data-tbl {{
      width: 100%;
      border-collapse: collapse;
      margin: 4px 0 8px;
      font-size: 8.6pt;
      background: rgba(255, 255, 255, 0.85);
      border-radius: 8px;
      overflow: hidden;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    table.data-tbl th {{
      background: linear-gradient(90deg, #1e3a8a, #0284c7);
      color: #ffffff;
      text-align: left;
      padding: 6px 8px;
      font-weight: 700;
    }}
    table.data-tbl td {{
      padding: 5.5px 8px;
      border-bottom: 1px solid #e2e8f0;
      vertical-align: top;
    }}
    table.data-tbl tr:nth-child(even) td {{
      background: rgba(239, 246, 255, 0.72);
    }}

    /* Formula Spotlight */
    .formula-box {{
      background: linear-gradient(135deg, #eef2ff, #e0f2fe);
      border: 2px solid #6366f1;
      border-radius: 10px;
      padding: 9px 14px;
      text-align: center;
      margin: 6px 0 8px;
      break-inside: avoid;
    }}
    .formula-main {{
      font-size: 14pt;
      font-weight: 800;
      color: #1e1b4b;
      letter-spacing: 0.4px;
    }}
    .formula-sub {{
      font-size: 8.5pt;
      color: #334155;
      margin-top: 2px;
    }}

    /* Diagrams */
    .diagram-card {{
      background: rgba(255, 255, 255, 0.88);
      border: 1.5px solid #cbd5e1;
      border-radius: 10px;
      padding: 8px;
      margin: 6px 0 9px;
      text-align: center;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .diagram-card img {{
      max-width: 100%;
      height: auto;
      max-height: 235px;
      border-radius: 6px;
    }}
    .diagram-cap {{
      font-size: 8.2pt;
      font-weight: 700;
      color: #0369a1;
      margin-top: 4px;
    }}

    code {{
      background: #e0f2fe;
      color: #0369a1;
      padding: 1px 5px;
      border-radius: 4px;
      font-family: Consolas, monospace;
      font-size: 8.5pt;
      font-weight: 700;
    }}
    .page-break {{
      page-break-before: always;
      break-before: page;
    }}
  </style>
</head>
<body>

  <!-- HERO COVER BANNER -->
  <div class="hero" id="toc">
    <div class="hero-top">
      <span class="uni-tag">School of Engineering &bull; P.P. Savani University &bull; Presented by: Mr. Rajkumar Sharma</span>
      <span class="mod-tag">MODULE 02 STUDY NOTES</span>
    </div>
    <h1>Problems, State Space Search &amp; Heuristic Search Techniques</h1>
    <p>SECE4221 &ndash; Artificial Intelligence &bull; Easy Explanations, Real-Life Examples, Diagrams &amp; Exam Summary</p>
    <div class="stats-grid">
      <div class="stat-box"><b>SECE4221</b><span>Course Code</span></div>
      <div class="stat-box"><b>07 Hours</b><span>Lecture Duration</span></div>
      <div class="stat-box"><b>15%</b><span>Exam Weightage</span></div>
      <div class="stat-box"><b>RBT 1, 2, 3</b><span>Remember &bull; Apply</span></div>
    </div>
  </div>

  <!-- INTERACTIVE NAVIGATION HUB -->
  <div class="toc-box">
    <div class="toc-title">&#128279; Quick-Jump Study Index (Click any topic to jump directly)</div>
    <div class="toc-grid">
      <a class="toc-btn g-blue" href="#sec-state-space">1. State Space Search</a>
      <a class="toc-btn g-teal" href="#sec-examples">2. 8-Puzzle &amp; Water Jug</a>
      <a class="toc-btn g-indigo" href="#sec-production">3. Production Systems</a>
      <a class="toc-btn g-sky" href="#sec-uninformed">4. BFS &amp; DFS Search</a>
      <a class="toc-btn g-violet" href="#sec-hill">5. Hill Climbing</a>
      <a class="toc-btn g-emerald" href="#sec-best-astar">6. Best-First &amp; A*</a>
      <a class="toc-btn g-amber" href="#sec-compare">7. Comparison Table</a>
      <a class="toc-btn g-slate" href="#sec-quiz">8. Summary &amp; Quiz</a>
    </div>
  </div>

  <!-- SECTION 1: STATE SPACE SEARCH -->
  <div class="sec-banner" id="sec-state-space">
    <span>1. Defining Problems as a State Space Search</span>
    <a class="back-link" href="#toc">&#8593; Top</a>
  </div>

  <div class="two-col">
    <div class="card sky">
      <div class="card-title"><span class="pill p-blue">Concept</span> Problem Solving in AI</div>
      <p>In daily life, solving a problem means going from <strong>where we are now</strong> to <strong>where we want to be</strong>.</p>
      <ul>
        <li><strong>Start State:</strong> Where the problem begins.</li>
        <li><strong>Actions (Moves):</strong> Steps the AI agent can take.</li>
        <li><strong>Goal State:</strong> The final answer we want to reach.</li>
      </ul>
      <p>Finding the right sequence of steps from Start to Goal is called <strong>Search</strong>.</p>
    </div>

    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Real-Life</span> State Space &amp; Graph</div>
      <p><strong>State:</strong> A snapshot of the problem at any moment.</p>
      <p><strong>State Space:</strong> All possible states reachable from the start state.</p>
      <p><strong>Analogy:</strong> Like a city metro map &mdash; stations are <strong>States</strong> and train routes are <strong>Actions</strong>.</p>
    </div>
  </div>

  <table class="data-tbl">
    <thead>
      <tr>
        <th style="width:22%;">Component</th>
        <th style="width:39%;">Easy Meaning</th>
        <th style="width:39%;">Real-Life Example (Surat &rarr; PPSU)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>1. Initial State</strong></td>
        <td>The starting situation of the agent.</td>
        <td>Your car is parked at Surat Railway Station.</td>
      </tr>
      <tr>
        <td><strong>2. Actions</strong></td>
        <td>Legal moves allowed from a state.</td>
        <td>Turn left, go straight, take Highway NH-48.</td>
      </tr>
      <tr>
        <td><strong>3. Transition Model</strong></td>
        <td>What new state you reach after an action.</td>
        <td>Driving via NH-48 takes you from Surat to Kamrej.</td>
      </tr>
      <tr>
        <td><strong>4. Goal Test</strong></td>
        <td>Checks if the current state is the goal.</td>
        <td>Have we arrived at PPSU Main Gate? (Yes / No)</td>
      </tr>
      <tr>
        <td><strong>5. Path Cost</strong></td>
        <td>Total cost of the journey (km, time, or steps).</td>
        <td>Total distance = 47 km (or 55 minutes).</td>
      </tr>
    </tbody>
  </table>

  <!-- SECTION 2: 8-PUZZLE & WATER JUG -->
  <div class="sec-banner teal" id="sec-examples">
    <span>2. Classic State Space Examples: 8-Puzzle &amp; Water Jug Problem</span>
    <a class="back-link" href="#toc">&#8593; Top</a>
  </div>

  <div class="card">
    <div class="puzzle-row">
      <div>
        <div class="card-title"><span class="pill p-teal">Example 1</span> The 8-Puzzle Problem</div>
        <ul>
          <li><strong>States:</strong> Any arrangement of 8 numbered tiles (1&ndash;8) and 1 empty blank space on a 3&times;3 board.</li>
          <li><strong>Initial State:</strong> Shuffled starting board.</li>
          <li><strong>Actions:</strong> Move the blank space <code>Up</code>, <code>Down</code>, <code>Left</code>, or <code>Right</code>.</li>
          <li><strong>Goal Test:</strong> Tiles arranged cleanly in order <code>1</code> to <code>8</code>.</li>
          <li><strong>Path Cost:</strong> Each single tile slide costs <strong>1 step</strong>.</li>
        </ul>
      </div>
      <div class="puzzle-boards">
        <table class="mini-board">
          <tr><th colspan="3">Start State</th></tr>
          <tr><td>7</td><td>2</td><td>4</td></tr>
          <tr><td>5</td><td style="background:#e0f2fe;">&nbsp;</td><td>6</td></tr>
          <tr><td>8</td><td>3</td><td>1</td></tr>
        </table>
        <table class="mini-board">
          <tr><th colspan="3" class="goal">Goal State</th></tr>
          <tr><td>1</td><td>2</td><td>3</td></tr>
          <tr><td>4</td><td>5</td><td>6</td></tr>
          <tr><td>7</td><td>8</td><td style="background:#d1fae5;">&nbsp;</td></tr>
        </table>
      </div>
    </div>
  </div>

  <div class="card sky">
    <div class="card-title"><span class="pill p-blue">Example 2</span> The 4-Litre &amp; 3-Litre Water Jug Problem</div>
    <p><strong>Problem:</strong> You have two unmarked jugs (4L and 3L) and unlimited water. Measure <strong>exactly 2 Litres</strong> in the 4L jug. State is written as <code>(x, y)</code> where <code>x</code> = water in 4L jug and <code>y</code> = water in 3L jug.</p>
  </div>

  <div class="diagram-card">
    <img src="{img_uri('water_jug_diagram.png')}" alt="Water Jug State Space Path Diagram">
    <div class="diagram-cap">Figure 1: Step-by-Step State Space Path for Water Jug Problem: (0,0) &rarr; (0,3) &rarr; (3,0) &rarr; (3,3) &rarr; (4,2) &rarr; (0,2) &rarr; (2,0)</div>
  </div>

  <!-- SECTION 3: PRODUCTION SYSTEMS -->
  <div class="page-break"></div>
  <div class="sec-banner indigo" id="sec-production">
    <span>3. Production Systems: Architecture, Control &amp; Problem Characteristics</span>
    <a class="back-link" href="#toc">&#8593; Top</a>
  </div>

  <div class="two-col">
    <div class="card indigo">
      <div class="card-title"><span class="pill p-indigo">Framework</span> 3 Parts of a Production System</div>
      <ol>
        <li><strong>Production Rules:</strong> Rules written as <code>IF &lt;condition&gt; THEN &lt;action&gt;</code>.</li>
        <li><strong>Global Database (Working Memory):</strong> Stores the current state and known facts.</li>
        <li><strong>Control Strategy:</strong> Picks <strong>which</strong> matching rule runs next.</li>
      </ol>
    </div>

    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Control</span> Qualities of a Good Control Strategy</div>
      <ul>
        <li><strong>1. Causes Motion:</strong> Moves the state forward so the system never gets stuck in an infinite loop (e.g. filling &amp; emptying the same jug forever).</li>
        <li><strong>2. Systematic:</strong> Explores paths cleanly in an organized order so the goal is not missed.</li>
      </ul>
    </div>
  </div>

  <div class="diagram-card">
    <img src="{img_uri('production_system_diagram.png')}" alt="Production System Architecture">
    <div class="diagram-cap">Figure 2: Production System Recognize&ndash;Act Cycle (Match &rarr; Select Rule &rarr; Execute &amp; Update State)</div>
  </div>

  <table class="data-tbl">
    <thead>
      <tr>
        <th style="width:24%;">AI Problem Characteristic</th>
        <th style="width:40%;">Key Question to Ask</th>
        <th style="width:36%;">Easy Real-Life Example</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Decomposability</strong></td>
        <td>Can the problem be split into smaller independent sub-problems?</td>
        <td>Cleaning a house room by room.</td>
      </tr>
      <tr>
        <td><strong>Recoverability</strong></td>
        <td>Can a wrong step be undone easily?</td>
        <td>8-Puzzle (Yes) vs Chess (Cannot undo moves).</td>
      </tr>
      <tr>
        <td><strong>Predictability</strong></td>
        <td>Is the outcome of an action 100% known?</td>
        <td>8-Puzzle (Certain) vs Rolling Dice (Uncertain).</td>
      </tr>
      <tr>
        <td><strong>Good vs Best Solution</strong></td>
        <td>Do we need ANY valid answer or the BEST one?</td>
        <td>Any route vs Shortest route on Google Maps.</td>
      </tr>
    </tbody>
  </table>

  <!-- SECTION 4: UNINFORMED SEARCH (BFS & DFS) -->
  <div class="page-break"></div>
  <div class="sec-banner" id="sec-uninformed">
    <span>4. Uninformed (Blind) Search: Breadth-First (BFS) &amp; Depth-First (DFS)</span>
    <a class="back-link" href="#toc">&#8593; Top</a>
  </div>

  <div class="card sky">
    <div class="card-title"><span class="pill p-blue">Overview</span> Uninformed vs Informed Search</div>
    <p><strong>Uninformed (Blind) Search</strong> has <strong>no clue</strong> how close a state is to the goal &mdash; like searching for a friend&rsquo;s house without a map. <strong>Informed (Heuristic) Search</strong> uses an educated guess <code>h(n)</code> to head straight toward the goal &mdash; like following highway distance signboards.</p>
  </div>

  <div class="two-col">
    <div class="card sky">
      <div class="card-title"><span class="pill p-blue">BFS</span> Breadth-First Search</div>
      <ul>
        <li>Explores the tree <strong>level by level</strong> from top to bottom.</li>
        <li>Uses a <strong>Queue (FIFO)</strong> &mdash; First In, First Out.</li>
        <li><strong>Real-Life Example:</strong> Searching every room on the ground floor completely before going upstairs.</li>
        <li><strong>Complete?</strong> Yes &nbsp;|&nbsp; <strong>Optimal?</strong> Yes (for equal step costs).</li>
        <li><strong>Time &amp; Space:</strong> <code>O(b^d)</code> &mdash; needs <strong>high memory</strong>!</li>
      </ul>
    </div>

    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">DFS</span> Depth-First Search</div>
      <ul>
        <li>Goes <strong>as deep as possible</strong> down one branch before backtracking.</li>
        <li>Uses a <strong>Stack (LIFO)</strong> or recursion.</li>
        <li><strong>Real-Life Example:</strong> Walking down one maze corridor until a dead end, then stepping back to try another turn.</li>
        <li><strong>Complete?</strong> No (loops) &nbsp;|&nbsp; <strong>Optimal?</strong> No.</li>
        <li><strong>Time:</strong> <code>O(b^m)</code> &nbsp;|&nbsp; <strong>Space:</strong> <code>O(b &times; m)</code> (<strong>very low memory</strong>!).</li>
      </ul>
    </div>
  </div>

  <div class="diagram-card">
    <img src="{img_uri('bfs_dfs_diagram.png')}" alt="BFS vs DFS Diagram">
    <div class="diagram-cap">Figure 3: Traversal Order Comparison &mdash; BFS (A&rarr;B&rarr;C&rarr;D&rarr;E&rarr;F&rarr;G) vs DFS (A&rarr;B&rarr;D&rarr;E&rarr;C&rarr;F&rarr;G)</div>
  </div>

  <!-- SECTION 5: HILL CLIMBING -->
  <div class="page-break"></div>
  <div class="sec-banner violet" id="sec-hill">
    <span>5. Heuristic Search: Hill Climbing &amp; Its Limitations</span>
    <a class="back-link" href="#toc">&#8593; Top</a>
  </div>

  <div class="two-col">
    <div class="card indigo">
      <div class="card-title"><span class="pill p-indigo">Heuristic h(n)</span> What is a Heuristic?</div>
      <p>A <strong>heuristic</strong> <code>h(n)</code> is a smart rule-of-thumb that estimates how close node <code>n</code> is to the goal.</p>
      <p><strong>Example:</strong> Straight-line air distance from Surat to PPSU helps you pick the right highway direction immediately.</p>
    </div>

    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Hill Climbing</span> Climbing in Thick Fog</div>
      <p>Hill Climbing always moves to a neighbor with a <strong>better value</strong> and stops when no neighbor is better &mdash; like climbing a hill in thick fog by only checking steps near your feet. Uses almost <strong>zero memory</strong> (<code>O(1)</code>).</p>
    </div>
  </div>

  <table class="data-tbl">
    <thead>
      <tr>
        <th style="width:28%;">Hill Climbing Variant</th>
        <th style="width:42%;">How It Chooses the Next Step</th>
        <th style="width:30%;">Key Benefit / Note</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Simple Hill Climbing</strong></td>
        <td>Checks neighbors one by one and picks the <strong>first</strong> better state.</td>
        <td>Fast, but may miss steeper climbs.</td>
      </tr>
      <tr>
        <td><strong>Steepest-Ascent Hill Climbing</strong></td>
        <td>Checks <strong>all</strong> neighbors first and chooses the <strong>best</strong> one.</td>
        <td>Better path quality; slightly slower per step.</td>
      </tr>
      <tr>
        <td><strong>Stochastic Hill Climbing</strong></td>
        <td>Picks randomly among uphill neighbors.</td>
        <td>Helps avoid repeating the same bad path.</td>
      </tr>
    </tbody>
  </table>

  <div class="diagram-card">
    <img src="{img_uri('hill_climbing_diagram.jpg')}" alt="Hill Climbing Search Landscape">
    <div class="diagram-cap">Figure 4: Hill Climbing Landscape &mdash; Local Maximum, Shoulder, Global Maximum, and Plateau</div>
  </div>

  <div class="two-col">
    <div class="card rose">
      <div class="card-title"><span class="pill p-rose">Pitfalls</span> 3 Traps Where Hill Climbing Fails</div>
      <ul>
        <li><strong>Local Maximum:</strong> A smaller peak where all neighbors are lower, trapping the climber before reaching the Global Maximum.</li>
        <li><strong>Plateau:</strong> A flat region where all neighbors have the exact same value.</li>
        <li><strong>Ridge / Shoulder:</strong> A narrow upward slope where single-step moves go downhill.</li>
      </ul>
    </div>

    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Solutions</span> How to Escape These Traps</div>
      <ul>
        <li><strong>Random-Restart:</strong> Start climbing again from several random positions and keep the highest peak found.</li>
        <li><strong>Backtracking:</strong> Remember earlier choices and step back to try another path.</li>
        <li><strong>Simulated Annealing:</strong> Allow occasional small downhill moves early on to escape local peaks.</li>
      </ul>
    </div>
  </div>

  <!-- SECTION 6: BEST-FIRST & A* ALGORITHM -->
  <div class="page-break"></div>
  <div class="sec-banner emerald" id="sec-best-astar">
    <span>6. Best-First Search &amp; The A* Algorithm</span>
    <a class="back-link" href="#toc">&#8593; Top</a>
  </div>

  <div class="two-col">
    <div class="card amber">
      <div class="card-title"><span class="pill p-amber">Greedy</span> Best-First Search: f(n) = h(n)</div>
      <ul>
        <li>Uses a Priority Queue ordered by <code>h(n)</code> alone.</li>
        <li>Always picks the node that <em>looks</em> closest to the goal, ignoring how far we already travelled.</li>
        <li><strong>Real-Life Trap:</strong> Taking a shortcut that points straight toward PPSU, even if it later hits a huge detour.</li>
        <li><strong>Fast</strong>, but <strong>not guaranteed optimal</strong>!</li>
      </ul>
    </div>

    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Optimal</span> A* Search: f(n) = g(n) + h(n)</div>
      <ul>
        <li>Combines <strong>exact past cost</strong> + <strong>estimated future cost</strong>.</li>
        <li><code>g(n)</code> = Exact road distance travelled from Start to <code>n</code>.</li>
        <li><code>h(n)</code> = Estimated straight-line distance from <code>n</code> to Goal.</li>
        <li>Always expands the node with the <strong>smallest f(n)</strong>!</li>
      </ul>
    </div>
  </div>

  <div class="formula-box">
    <div class="formula-main">A* Evaluation Function: &nbsp; f(n) = g(n) + h(n)</div>
    <div class="formula-sub">Admissible Heuristic: <strong>0 &le; h(n) &le; h*(n)</strong> (never overestimates true cost) &nbsp;|&nbsp; Consistent: <strong>h(n) &le; cost(n &rarr; n&prime;) + h(n&prime;)</strong></div>
  </div>

  <div class="diagram-card">
    <img src="{img_uri('astar_map_diagram.png')}" alt="A* Search Real-Life Surat to PPSU Map">
    <div class="diagram-cap">Figure 5: Real-Life A* Route Example &mdash; Surat &rarr; Kamrej (f=46) &rarr; Kim (f=47) &rarr; PPSU (47 km) beats Bardoli (f=68, total 70 km)</div>
  </div>

  <div class="card sky">
    <div class="card-title"><span class="pill p-blue">Optimality</span> Why Admissibility Guarantees the Best Route</div>
    <p>A heuristic <code>h(n)</code> is <strong>admissible</strong> if it never overestimates the true remaining distance. In real life, straight-line air distance between two cities can <strong>never</strong> be longer than the actual driving road &mdash; so straight-line distance is always admissible, making A* <strong>100% Complete and Optimal</strong>!</p>
  </div>

  <!-- SECTION 7: ALGORITHM COMPARISON -->
  <div class="sec-banner indigo" id="sec-compare">
    <span>7. Complete Search Algorithms Comparison Table</span>
    <a class="back-link" href="#toc">&#8593; Top</a>
  </div>

  <table class="data-tbl">
    <thead>
      <tr>
        <th style="width:20%;">Algorithm</th>
        <th style="width:26%;">Evaluation / Strategy</th>
        <th style="width:14%;">Complete?</th>
        <th style="width:22%;">Optimal?</th>
        <th style="width:18%;">Memory</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>BFS</strong></td>
        <td>Level by level (FIFO Queue)</td>
        <td>Yes</td>
        <td>Yes (equal step cost)</td>
        <td>High <code>O(b^d)</code></td>
      </tr>
      <tr>
        <td><strong>DFS</strong></td>
        <td>Deep branch first (LIFO Stack)</td>
        <td>No</td>
        <td>No</td>
        <td>Low <code>O(b&times;m)</code></td>
      </tr>
      <tr>
        <td><strong>Hill Climbing</strong></td>
        <td>Best immediate neighbor</td>
        <td>No</td>
        <td>No (Local max trap)</td>
        <td>Very Low <code>O(1)</code></td>
      </tr>
      <tr>
        <td><strong>Greedy Best-First</strong></td>
        <td><code>f(n) = h(n)</code></td>
        <td>No</td>
        <td>No</td>
        <td>High <code>O(b^m)</code></td>
      </tr>
      <tr>
        <td><strong>A* Search</strong></td>
        <td><code>f(n) = g(n) + h(n)</code></td>
        <td>Yes</td>
        <td>Yes (if admissible)</td>
        <td>High <code>O(b^d)</code></td>
      </tr>
    </tbody>
  </table>

  <!-- SECTION 8: SUMMARY & PRACTICE QUIZ -->
  <div class="sec-banner teal" id="sec-quiz">
    <span>8. Module 02 Quick Summary &amp; Exam Practice Questions</span>
    <a class="back-link" href="#toc">&#8593; Top</a>
  </div>

  <div class="two-col">
    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Summary</span> Key Exam Takeaways</div>
      <ul>
        <li><strong>State Space</strong> defines a problem using Initial State, Actions, Transition Model, Goal Test &amp; Path Cost.</li>
        <li><strong>Production Systems</strong> follow the Recognize&ndash;Act cycle with Rules, Working Memory, and Control Strategy.</li>
        <li><strong>BFS</strong> guarantees shortest unit paths; <strong>DFS</strong> uses minimal memory; <strong>Hill Climbing</strong> can get stuck at Local Maxima or Plateaus.</li>
        <li><strong>A*</strong> combines <code>g(n) + h(n)</code> and guarantees the optimal path when <code>h(n)</code> is admissible.</li>
      </ul>
    </div>

    <div class="card amber">
      <div class="card-title"><span class="pill p-amber">Quiz</span> Practice Questions for Revision</div>
      <ol>
        <li>Define the 8-Puzzle problem using all 5 State Space components.</li>
        <li>Write the 6 steps to measure 2 Litres in a 4L &amp; 3L Water Jug.</li>
        <li>Why can Hill Climbing fail to reach the Global Maximum?</li>
        <li>In A*, if <code>g(n) = 20</code> and <code>h(n) = 15</code>, compute <code>f(n)</code> and explain what each term means.</li>
        <li>Compare BFS and DFS with a real-life example.</li>
      </ol>
    </div>
  </div>

  <div class="card sky">
    <div class="card-title"><span class="pill p-blue">Answer Key</span> Quick Answers &amp; Worked Solutions</div>
    <ul>
      <li><strong>Q1 (8-Puzzle):</strong> Initial = shuffled board; Actions = slide blank Up/Down/Left/Right; Transition = resulting tile layout; Goal Test = tiles 1&ndash;8 in order; Path Cost = 1 per move.</li>
      <li><strong>Q2 (Water Jug):</strong> <code>(0,0) &rarr; (0,3) &rarr; (3,0) &rarr; (3,3) &rarr; (4,2) &rarr; (0,2) &rarr; (2,0)</code> (6 transitions).</li>
      <li><strong>Q3 (Hill Climbing):</strong> It only checks immediate neighbors with zero lookahead, so it stops whenever all adjacent steps are lower (<strong>Local Maximum</strong>) or equal (<strong>Plateau</strong>).</li>
      <li><strong>Q4 (A* Calculation):</strong> <code>f(n) = g(n) + h(n) = 20 + 15 = 35</code>, where <code>20</code> is exact distance travelled so far and <code>15</code> is estimated remaining distance to the goal.</li>
      <li><strong>Q5 (BFS vs DFS):</strong> <strong>BFS</strong> uses a Queue (FIFO) and checks level by level (like checking all rooms on the ground floor first); <strong>DFS</strong> uses a Stack (LIFO) and follows one branch to the end before backtracking (like walking through a maze).</li>
    </ul>
  </div>

  <div class="card indigo">
    <div class="card-title"><span class="pill p-indigo">Exam Cheat Sheet</span> Must-Remember Formulas &amp; Rules</div>
    <ul>
      <li><strong>A* Total Cost:</strong> <code>f(n) = g(n) + h(n)</code> &nbsp;|&nbsp; <strong>Greedy Best-First:</strong> <code>f(n) = h(n)</code></li>
      <li><strong>Admissibility Rule:</strong> <code>0 &le; h(n) &le; h*(n)</code> (straight-line distance never overestimates real road length).</li>
      <li><strong>Space Complexity Winner:</strong> DFS <code>O(b&times;m)</code> &amp; Hill Climbing <code>O(1)</code> vs BFS &amp; A* <code>O(b^d)</code>.</li>
    </ul>
  </div>

</body>
</html>
"""
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(doc_html)
    return html_path


def prepare_faint_watermark(src_png: str, dst_png: str, opacity: float = 0.10) -> str:
    os.makedirs(os.path.dirname(dst_png), exist_ok=True)
    im = Image.open(src_png).convert("RGBA")
    r, g, b, a = im.split()
    a = a.point(lambda p: int(p * opacity))
    out = Image.merge("RGBA", (r, g, b, a))
    out.save(dst_png)
    return dst_png


def finalize_pdf(raw_pdf: str, out_pdf: str, wm_png: str):
    """Adds subtle centered watermark.png, PDF sidebar TOC bookmarks, and RKS page footers."""
    doc = fitz.open(raw_pdf)
    total_pages = len(doc)

    with Image.open(wm_png) as wim:
        iw, ih = wim.size

    for idx, page in enumerate(doc):
        rect = page.rect
        wm_w = 340.0
        wm_h = wm_w * (ih / iw)
        wm_rect = fitz.Rect(
            (rect.width - wm_w) / 2.0,
            (rect.height - wm_h) / 2.0,
            (rect.width + wm_w) / 2.0,
            (rect.height + wm_h) / 2.0,
        )
        page.insert_image(wm_rect, filename=wm_png, overlay=False)

        y = rect.height - 17
        page.insert_text(
            fitz.Point(37, y),
            "School of Engineering, P.P. Savani University  |  SECE4221: Artificial Intelligence (Module 02 Notes)  |  RKS",
            fontname="helv",
            fontsize=8.2,
            color=(0.01, 0.41, 0.63),
        )
        lbl = f"Page {idx + 1} of {total_pages}"
        lbl_w = fitz.get_text_length(lbl, fontname="hebo", fontsize=8.5)
        page.insert_text(
            fitz.Point(rect.width - 37 - lbl_w, y),
            lbl,
            fontname="hebo",
            fontsize=8.5,
            color=(0.31, 0.27, 0.90),
        )

    toc_targets = [
        (1, "Module 02: State Space & Heuristic Search", "Problems, State Space Search"),
        (1, "1. Defining Problems as State Space Search", "1. Defining Problems"),
        (1, "2. Classic Examples: 8-Puzzle & Water Jug", "2. Classic State Space"),
        (1, "3. Production Systems & Control Strategies", "3. Production Systems"),
        (1, "4. Uninformed Search: BFS & DFS", "4. Uninformed"),
        (1, "5. Heuristic Search: Hill Climbing", "5. Heuristic Search"),
        (1, "6. Best-First Search & A* Algorithm", "6. Best-First Search"),
        (1, "7. Search Algorithms Comparison Table", "7. Complete Search"),
        (1, "8. Module 02 Summary & Practice Quiz", "8. Module 02 Quick Summary"),
    ]
    toc_entries = []
    for lvl, title, needle in toc_targets:
        found_p = 1
        for pno, page in enumerate(doc, 1):
            if page.search_for(needle):
                found_p = pno
                break
        toc_entries.append([lvl, title, found_p])

    doc.set_toc(toc_entries)
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    doc.save(out_pdf, garbage=4, deflate=True)
    doc.close()

    return total_pages, len(toc_entries)


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    temp_dir = os.path.join(root, "temp")
    assets_dir = os.path.join(root, "assets", "images", "module_02")
    os.makedirs(temp_dir, exist_ok=True)

    html_path = os.path.join(temp_dir, "module2_notes.html")
    raw_pdf = os.path.join(temp_dir, "module2_raw.pdf")
    subject_pdf = os.path.join(
        root, "output", "SECE4221_Artificial_Intelligence", "pdf",
        "MOD-02 - State Space Search & Heuristic Search Notes.pdf"
    )

    build_notes_html(html_path, assets_dir)
    chrome_bin = find_chrome()
    file_url = "file:///" + html_path.replace("\\", "/").lstrip("/")

    subprocess.run(
        [
            chrome_bin,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={raw_pdf}",
            file_url,
        ],
        check=True,
    )

    wm_png = prepare_faint_watermark(
        os.path.join(root, "watermark.png"),
        os.path.join(temp_dir, "watermark_faint.png"),
        opacity=0.10,
    )
    pages, toc_count = finalize_pdf(raw_pdf, subject_pdf, wm_png)
    for tmp in (html_path, raw_pdf):
        if os.path.exists(tmp):
            os.remove(tmp)
    print(f"Saved ONLY in pdf/: {subject_pdf} ({pages} A4 pages, {toc_count} TOC bookmarks)")


if __name__ == "__main__":
    main()
