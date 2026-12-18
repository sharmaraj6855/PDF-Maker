#!/usr/bin/env python3
"""
Builds a cool, colorful, publication-ready A4 PDF study notes booklet
for SECE4221 Module 01 (Introduction to Artificial Intelligence),
matching MOD-02 Notes styling with crisp diagrams, comparison tables,
real-life examples, easy Python code, quiz checkpoint, 60pt diagonal
watermark, and clickable PDF sidebar TOC bookmarks.

Saves ONLY into output/SECE4221_Artificial_Intelligence/pdf/.
"""

import os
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
  <title>SECE4221 Module 01 – Introduction to Artificial Intelligence Notes</title>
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
      font-size: 9.5pt;
      line-height: 1.46;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}

    /* Cool Ocean / Indigo / Cyan Hero Header */
    .hero {{
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 42%, #0284c7 78%, #06b6d4 100%);
      color: #ffffff;
      border-radius: 14px;
      padding: 16px 20px;
      margin-bottom: 11px;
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
      font-size: 8pt;
      font-weight: 700;
      letter-spacing: 0.4px;
    }}
    .mod-tag {{
      background: #06b6d4;
      color: #0f172a;
      padding: 3px 11px;
      border-radius: 999px;
      font-size: 8pt;
      font-weight: 800;
    }}
    .hero h1 {{
      margin: 0 0 4px;
      font-size: 18pt;
      font-weight: 800;
      line-height: 1.2;
    }}
    .hero p {{
      margin: 0 0 10px;
      font-size: 9.2pt;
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
    .stat-box b {{ display: block; font-size: 10.5pt; color: #ffffff; }}
    .stat-box span {{ font-size: 7.2pt; color: #bae6fd; }}

    /* Quick Jump Navigation */
    .toc-box {{
      background: rgba(240, 249, 255, 0.85);
      border: 1.5px solid #bae6fd;
      border-radius: 11px;
      padding: 9px 11px;
      margin-bottom: 11px;
    }}
    .toc-title {{
      font-size: 9.3pt;
      font-weight: 800;
      color: #0c4a6e;
      margin: 0 0 6px;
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
      font-size: 7.8pt;
      font-weight: 700;
      padding: 5.5px 6px;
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
      padding: 6.5px 12px;
      border-radius: 9px;
      font-size: 10.6pt;
      font-weight: 800;
      margin: 11px 0 7px;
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
      font-size: 7.4pt;
      background: rgba(255, 255, 255, 0.22);
      padding: 2px 8px;
      border-radius: 999px;
    }}

    /* Cards & Callouts */
    .card {{
      background: rgba(255, 255, 255, 0.80);
      border: 1px solid #cbd5e1;
      border-left: 4px solid #0284c7;
      border-radius: 9px;
      padding: 8px 11px;
      margin-bottom: 8px;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .card.indigo {{ border-left-color: #4f46e5; }}
    .card.teal {{ border-left-color: #0d9488; }}
    .card.emerald {{ border-left-color: #059669; background: rgba(236, 253, 245, 0.84); border-color: #a7f3d0; }}
    .card.sky {{ border-left-color: #0284c7; background: rgba(240, 249, 255, 0.86); border-color: #bae6fd; }}
    .card.amber {{ border-left-color: #d97706; background: rgba(255, 251, 235, 0.86); border-color: #fde68a; }}
    .card.rose {{ border-left-color: #e11d48; background: rgba(255, 241, 242, 0.84); border-color: #fecdd3; }}

    .card-title {{
      font-size: 9.8pt;
      font-weight: 800;
      color: #0f172a;
      margin: 0 0 4px;
      display: flex;
      align-items: center;
      gap: 6px;
    }}
    .pill {{
      font-size: 7pt;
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

    ul, ol {{ margin: 4px 0 2px; padding-left: 17px; }}
    li {{ margin-bottom: 2.5px; }}
    p {{ margin: 0 0 5px; }}

    .two-col {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
    }}
    .three-col {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
    }}

    /* Data Tables */
    table.data-tbl {{
      width: 100%;
      border-collapse: collapse;
      margin: 4px 0 8px;
      font-size: 8.5pt;
      background: rgba(255, 255, 255, 0.88);
      border-radius: 8px;
      overflow: hidden;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    table.data-tbl th {{
      background: linear-gradient(90deg, #1e3a8a, #0284c7);
      color: #ffffff;
      text-align: left;
      padding: 5.5px 8px;
      font-weight: 700;
    }}
    table.data-tbl td {{
      padding: 5px 8px;
      border-bottom: 1px solid #e2e8f0;
      vertical-align: top;
    }}
    table.data-tbl tr:nth-child(even) td {{
      background: rgba(239, 246, 255, 0.72);
    }}

    /* Magic Square Mini Board */
    table.ms-board {{
      border-collapse: collapse;
      width: 118px;
      text-align: center;
      font-weight: 800;
      font-size: 11pt;
      margin: 0 auto;
    }}
    table.ms-board td {{
      border: 1.6px solid #0284c7;
      height: 30px;
      width: 39px;
      background: #ffffff;
    }}
    table.ms-board td.hit {{ background: #dbeafe; color: #1e3a8a; }}
    table.ms-board td.win {{ background: #dcfce7; color: #15803d; }}

    /* Code Box */
    .code-panel {{
      background: #0f1f38;
      color: #f8fafc;
      border: 1.5px solid #0d7377;
      border-radius: 9px;
      padding: 8px 12px;
      font-family: Consolas, monospace;
      font-size: 7.6pt;
      line-height: 1.44;
      break-inside: avoid;
      margin: 5px 0 8px;
    }}
    .code-hdr {{
      color: #7dd3fc;
      font-weight: 700;
      font-size: 8pt;
      border-bottom: 1px solid #38bdf8;
      padding-bottom: 3px;
      margin-bottom: 5px;
    }}
    .kw {{ color: #a5b4fc; font-weight: 700; }}
    .fn {{ color: #38bdf8; font-weight: 700; }}
    .st {{ color: #fde68a; }}
    .nm {{ color: #67e8f9; font-weight: 700; }}
    .cm {{ color: #6ee7b7; font-style: italic; }}

    /* Visual Strip / Diagram */
    .diagram-card {{
      background: rgba(255, 255, 255, 0.90);
      border: 1.5px solid #cbd5e1;
      border-radius: 10px;
      padding: 7px 9px;
      margin: 5px 0 8px;
      text-align: center;
      break-inside: avoid;
      page-break-inside: avoid;
    }}
    .diagram-card img {{
      max-width: 100%;
      height: auto;
      max-height: 155px;
      border-radius: 6px;
    }}
    .diagram-cap {{
      font-size: 8pt;
      font-weight: 700;
      color: #0369a1;
      margin-top: 3px;
    }}
    .formula-box {{
      background: linear-gradient(135deg, #eef2ff, #e0f2fe);
      border: 2px solid #6366f1;
      border-radius: 10px;
      padding: 7px 12px;
      text-align: center;
      margin: 5px 0 8px;
      break-inside: avoid;
    }}
    .formula-main {{
      font-size: 12.5pt;
      font-weight: 800;
      color: #1e1b4b;
    }}
    .formula-sub {{
      font-size: 8.2pt;
      color: #334155;
      margin-top: 2px;
    }}
    code {{
      background: #e0f2fe;
      color: #0369a1;
      padding: 1px 4px;
      border-radius: 4px;
      font-family: Consolas, monospace;
      font-size: 8.2pt;
      font-weight: 700;
    }}
  </style>
</head>
<body>

  <!-- HERO COVER -->
  <div id="top" class="hero">
    <div class="hero-top">
      <span class="uni-tag">School of Engineering • P.P. Savani University • Presented by: Mr. Rajkumar Sharma</span>
      <span class="mod-tag">MODULE 01 NOTES</span>
    </div>
    <h1>Introduction to Artificial Intelligence</h1>
    <p>SECE4221 – Artificial Intelligence &bull; Core Foundations, Intelligent Agents, AI Problems, Techniques, Applications &amp; History</p>
    <div class="stats-grid">
      <div class="stat-box"><b>SECE4221</b><span>4 Credits (200 Marks)</span></div>
      <div class="stat-box"><b>4 Approaches</b><span>Russell &amp; Norvig Matrix</span></div>
      <div class="stat-box"><b>PEAS Agent</b><span>Sensors + Logic → Actuators</span></div>
      <div class="stat-box"><b>3 Tic-Tac-Toe</b><span>Lookup, Rules &amp; Minimax</span></div>
    </div>
  </div>

  <!-- QUICK NAVIGATION -->
  <div class="toc-box">
    <div class="toc-title">Quick Topic Navigation (Click to Jump in Digital PDF Viewers)</div>
    <div class="toc-grid">
      <a class="toc-btn g-blue" href="#sec1">1. What is AI &amp; Approaches</a>
      <a class="toc-btn g-teal" href="#sec2">2. Turing Test &amp; Criticism</a>
      <a class="toc-btn g-indigo" href="#sec3">3. AI Types &amp; AI-ML-DL</a>
      <a class="toc-btn g-emerald" href="#sec4">4. Intelligent Agents &amp; PEAS</a>
      <a class="toc-btn g-violet" href="#sec5">5. AI Problems &amp; PSSH</a>
      <a class="toc-btn g-sky" href="#sec6">6. Tic-Tac-Toe &amp; Python</a>
      <a class="toc-btn g-amber" href="#sec7">7. Areas, Ethics &amp; Apps</a>
      <a class="toc-btn g-slate" href="#sec8">8. History, Trends &amp; Quiz</a>
    </div>
  </div>

  <!-- SECTION 1 -->
  <div id="sec1" class="sec-banner">
    <span>1. What is Artificial Intelligence &amp; Four Approaches</span>
    <a class="back-link" href="#top">&#8593; Top</a>
  </div>

  <div class="two-col">
    <div class="card sky">
      <div class="card-title"><span class="pill p-blue">Definition</span> Breaking Down AI</div>
      <p><strong>Artificial:</strong> Something designed and created by humans.</p>
      <p><strong>Intelligence:</strong> The ability to learn, understand, think, solve problems, and make smart decisions.</p>
      <p><strong>AI Definition:</strong> A branch of Computer Science focused on developing machines and programs capable of tasks requiring human intelligence (learning, reasoning, perception, and language).</p>
    </div>
    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Real-Life</span> Google Maps: Surat &rarr; PPSU</div>
      <ul>
        <li>Collects real-time speed, road closures &amp; traffic data.</li>
        <li><strong>Road A:</strong> 10 mins (Less Traffic) &rarr; <em>Recommended &#10003;</em></li>
        <li><strong>Road B:</strong> 30 mins (Heavy Traffic) &rarr; <em>Avoided &#10007;</em></li>
        <li><strong>Everyday AI:</strong> ChatGPT (text), YouTube (recommendations), Face Unlock (vision), Siri/Alexa (speech), Self-driving cars.</li>
      </ul>
    </div>
  </div>

  <table class="data-tbl">
    <thead>
      <tr>
        <th style="width:22%;">Approach (Russell &amp; Norvig)</th>
        <th style="width:40%;">Core Focus</th>
        <th style="width:38%;">Real-Life Example</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><strong>1. Thinking Humanly</strong></td><td>Simulating human cognitive thought processes.</td><td>Modelling how a student thinks while solving math.</td></tr>
      <tr><td><strong>2. Thinking Rationally</strong></td><td>Using strict formal logic rules (Laws of Thought).</td><td>Solving mathematical proofs cleanly via logic.</td></tr>
      <tr><td><strong>3. Acting Humanly</strong></td><td>Behaving like a human (Turing Test behaviour).</td><td>Conversational chatbot chatting like a friend.</td></tr>
      <tr><td><strong>4. Acting Rationally</strong></td><td>Choosing the best action to achieve goals reliably.</td><td>Self-driving car choosing the safest fastest route.</td></tr>
    </tbody>
  </table>

  <!-- SECTION 2 -->
  <div id="sec2" class="sec-banner teal">
    <span>2. The Turing Test (1950) &amp; Major Criticisms</span>
    <a class="back-link" href="#top">&#8593; Top</a>
  </div>

  <div class="two-col">
    <div class="card teal">
      <div class="card-title"><span class="pill p-teal">1950 Test</span> How Turing Test Works</div>
      <ul>
        <li><strong>Evaluator (C):</strong> Chats via text with two hidden participants — <strong>Human (A)</strong> and <strong>Machine (B)</strong>.</li>
        <li><strong>Pass Rule:</strong> If evaluator cannot reliably distinguish machine from human, the AI passes.</li>
        <li><strong>4 Required Capabilities:</strong> Natural Language Processing (NLP), Knowledge Representation, Automated Reasoning &amp; Machine Learning.</li>
      </ul>
    </div>
    <div class="card rose">
      <div class="card-title"><span class="pill p-rose">Criticism</span> Searle's Chinese Room &amp; CAPTCHA</div>
      <ul>
        <li><strong>Chinese Room (John Searle, 1980):</strong> A non-Chinese speaker follows an English rulebook to send valid Chinese replies without understanding meaning.</li>
        <li><strong>CAPTCHA (Reverse Turing Test):</strong> Website challenges bots (e.g. <em>"Select all traffic lights"</em>) to prove user is human.</li>
        <li><strong>Key Flaw:</strong> Tests imitation, not real comprehension.</li>
      </ul>
    </div>
  </div>

  <!-- SECTION 3 -->
  <div id="sec3" class="sec-banner indigo">
    <span>3. Types of AI, Components of Intelligence &amp; AI / ML / DL</span>
    <a class="back-link" href="#top">&#8593; Top</a>
  </div>

  <div class="three-col">
    <div class="card sky">
      <div class="card-title"><span class="pill p-blue">Today</span> Narrow AI</div>
      <p>Trained for <strong>one specific task</strong>. Cannot generalise across fields.</p>
      <p><em>Ex: Face Unlock, Spam Filters, Chess engines, Voice Assistants.</em></p>
    </div>
    <div class="card teal">
      <div class="card-title"><span class="pill p-teal">Research</span> General AI</div>
      <p>Human-level intelligence capable of transferring skills across any domain.</p>
      <p><em>Status: Not yet achieved.</em></p>
    </div>
    <div class="card amber">
      <div class="card-title"><span class="pill p-amber">Theory</span> Super AI</div>
      <p>Hypothetical AI surpassing humans in science, reasoning &amp; creativity.</p>
      <p><em>Status: Purely theoretical.</em></p>
    </div>
  </div>

  <div class="two-col">
    <div class="card indigo">
      <div class="card-title"><span class="pill p-indigo">Nested Hierarchy</span> AI &sup; Machine Learning &sup; Deep Learning</div>
      <ul>
        <li><strong>Artificial Intelligence (AI):</strong> Broad field enabling machines to perform intelligent tasks (includes symbolic rules &amp; search).</li>
        <li><strong>Machine Learning (ML):</strong> Subset of AI that learns predictive patterns directly from data (e.g. Spam filtering).</li>
        <li><strong>Deep Learning (DL):</strong> Subset of ML using multi-layer neural networks (e.g. Handwritten digits, Face recognition).</li>
        <li><strong>Rule:</strong> Every DL &sub; ML &sub; AI, but <em>not every AI uses ML</em>.</li>
      </ul>
    </div>
    <div class="card">
      <div class="card-title"><span class="pill p-blue">Comparison</span> Human vs Artificial Intelligence</div>
      <ul>
        <li><strong>Learning:</strong> Humans learn from few examples; AI needs large data.</li>
        <li><strong>Speed &amp; Fatigue:</strong> AI computes rapidly 24&times;7 without tiredness.</li>
        <li><strong>Common Sense &amp; Emotions:</strong> Humans hold real feelings &amp; context; AI struggles with jokes &amp; physical intuition.</li>
        <li><strong>5 Intelligence Components:</strong> Reasoning, Learning, Problem Solving, Perception &amp; Language.</li>
      </ul>
    </div>
  </div>

  <!-- SECTION 4 -->
  <div id="sec4" class="sec-banner emerald">
    <span>4. Intelligent Agents &amp; PEAS Framework</span>
    <a class="back-link" href="#top">&#8593; Top</a>
  </div>

  <div class="formula-box">
    <div class="formula-main">Agent &nbsp;=&nbsp; Architecture &nbsp;+&nbsp; Agent Program</div>
    <div class="formula-sub">Environment &rarr; Percepts &rarr; Sensors &rarr; AI Logic (Agent Program) &rarr; Actuators &rarr; Actions &rarr; Environment</div>
  </div>

  <div class="two-col">
    <div>
      <table class="data-tbl">
        <thead>
          <tr><th>PEAS</th><th>Automated Taxi Breakdown</th></tr>
        </thead>
        <tbody>
          <tr><td><strong>P – Performance</strong></td><td>Safety, passenger comfort, legal driving, minimum time &amp; cost.</td></tr>
          <tr><td><strong>E – Environment</strong></td><td>Roads, traffic signals, pedestrians, passengers &amp; weather.</td></tr>
          <tr><td><strong>A – Actuators</strong></td><td>Steering wheel, brakes, accelerator, horn &amp; display.</td></tr>
          <tr><td><strong>S – Sensors</strong></td><td>Cameras, Radar, LiDAR, GPS, speedometer &amp; odometry.</td></tr>
        </tbody>
      </table>
      <div class="card teal">
        <div class="card-title"><span class="pill p-teal">Examples</span> Agents in Action</div>
        <p><strong>Robot Vacuum:</strong> Bump/dirt sensors &rarr; Suction/wheels.<br>
        <strong>AI Chatbot:</strong> User text/voice input &rarr; Text/speech reply.</p>
      </div>
    </div>
    <div class="diagram-card">
      <img src="{img_uri('slide06_shape3.png')}" alt="Self-Driving Car Sensors Diagram">
      <div class="diagram-cap">Autonomous Taxi Sensors: GPS, LiDAR, Video Cameras, Radar &amp; Odometry</div>
    </div>
  </div>

  <!-- SECTION 5 -->
  <div id="sec5" class="sec-banner violet">
    <span>5. The AI Problems, Moravec's Paradox &amp; Underlying Assumption</span>
    <a class="back-link" href="#top">&#8593; Top</a>
  </div>

  <div class="three-col">
    <div class="card teal">
      <div class="card-title"><span class="pill p-teal">Task 1</span> Mundane Tasks</div>
      <p>Everyday human abilities: speech recognition, vision, natural language &amp; robot walking.</p>
    </div>
    <div class="card">
      <div class="card-title"><span class="pill p-blue">Task 2</span> Formal Tasks</div>
      <p>Well-defined rule systems: Chess, Checkers, mathematics &amp; theorem proving.</p>
    </div>
    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Task 3</span> Expert Tasks</div>
      <p>Specialised skills: medical MRI diagnosis, engineering design &amp; fraud analysis.</p>
    </div>
  </div>

  <div class="two-col">
    <div class="card amber">
      <div class="card-title"><span class="pill p-amber">Paradox</span> Moravec's Paradox</div>
      <p>Everyday sensory-motor tasks easy for humans (<strong>recognising faces, walking on uneven ground, understanding jokes</strong>) are hard for computers, whereas formal tasks (<strong>playing chess</strong>) are easier for AI.</p>
    </div>
    <div class="card sky">
      <div class="card-title"><span class="pill p-blue">Hypothesis</span> Physical Symbol System (PSSH)</div>
      <p><strong>Newell &amp; Simon:</strong> <em>"A physical symbol system has the <strong>necessary and sufficient</strong> means for general intelligent action."</em> Computers manipulate symbols &amp; structures via rules.</p>
    </div>
  </div>

  <!-- SECTION 6 -->
  <div id="sec6" class="sec-banner">
    <span>6. AI Techniques: Tic-Tac-Toe (3 Approaches) &amp; Easy Python Code</span>
    <a class="back-link" href="#top">&#8593; Top</a>
  </div>

  <div class="card sky">
    <div class="card-title"><span class="pill p-blue">Why AI Techniques?</span> 5 Core Characteristics</div>
    <p>An AI technique organises knowledge to avoid expensive brute search: <strong>1. Generalisation</strong> (compact rules), <strong>2. Understandability</strong>, <strong>3. Modifiability</strong>, <strong>4. Handling Uncertainty</strong>, and <strong>5. Efficiency</strong>.</p>
  </div>

  <table class="data-tbl">
    <thead>
      <tr>
        <th>Feature</th>
        <th>Program 1: Lookup Table</th>
        <th>Program 2: Rule-Based / Magic Square</th>
        <th>Program 3: Minimax Search</th>
      </tr>
    </thead>
    <tbody>
      <tr><td><strong>Method</strong></td><td>9-cell vector mapped to saved best move.</td><td>Prime cell encoding (<code>Blank=2, X=3, O=5</code>) &amp; sum-15 grid.</td><td>Look-ahead tree evaluating future opponent moves.</td></tr>
      <tr><td><strong>Working</strong></td><td>Stores all <strong>3<sup>9</sup> = 19,683</strong> board entries.</td><td>Checks line product <code>18</code> (win) / <code>50</code> (block), or <code>15 - (a + b)</code>.</td><td>AI <strong>maximises</strong> score while opponent <strong>minimises</strong>.</td></tr>
      <tr><td><strong>Limitation</strong></td><td>Massive memory; cannot scale to Chess.</td><td>Rigid predefined rules for complex games.</td><td>Higher computation needed at deep search levels.</td></tr>
    </tbody>
  </table>

  <div class="two-col">
    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Magic Square</span> Winning Check Example</div>
      <p>Every row, column &amp; diagonal adds up to <strong>15</strong>. If X holds <strong>8</strong> and <strong>5</strong>, required cell = <code>15 - (8 + 5) = 2</code>!</p>
      <table class="ms-board">
        <tr><td class="hit">8 (X)</td><td>1</td><td>6</td></tr>
        <tr><td>3</td><td class="hit">5 (X)</td><td>7</td></tr>
        <tr><td>4</td><td>9</td><td class="win">2 &#10003;</td></tr>
      </table>
    </div>
    <div class="code-panel">
      <div class="code-hdr">Python 3 &bull; Magic Square Move Finder (Verified Output: Winning move for X: 2)</div>
      <span class="kw">def</span> <span class="fn">find_winning_move</span>(player_cells, empty_cells):<br>
      &nbsp;&nbsp;<span class="kw">for</span> i <span class="kw">in</span> <span class="fn">range</span>(<span class="fn">len</span>(player_cells)):<br>
      &nbsp;&nbsp;&nbsp;&nbsp;<span class="kw">for</span> j <span class="kw">in</span> <span class="fn">range</span>(i + <span class="nm">1</span>, <span class="fn">len</span>(player_cells)):<br>
      &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;need = <span class="nm">15</span> - (player_cells[i] + player_cells[j])<br>
      &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="kw">if</span> need <span class="kw">in</span> empty_cells: <span class="kw">return</span> need<br>
      <br>
      x_pos, empty = [<span class="nm">8</span>, <span class="nm">5</span>], [<span class="nm">1</span>, <span class="nm">6</span>, <span class="nm">3</span>, <span class="nm">7</span>, <span class="nm">4</span>, <span class="nm">9</span>, <span class="nm">2</span>]<br>
      <span class="fn">print</span>(<span class="st">'Winning move for X:'</span>, <span class="fn">find_winning_move</span>(x_pos, empty))
    </div>
  </div>

  <!-- SECTION 7 -->
  <div id="sec7" class="sec-banner teal">
    <span>7. Goals, Major Areas, Real-World Applications &amp; Ethical Issues</span>
    <a class="back-link" href="#top">&#8593; Top</a>
  </div>

  <div class="two-col">
    <div class="card">
      <div class="card-title"><span class="pill p-blue">2 Goals &amp; 10 Areas</span> Scope of AI</div>
      <ul>
        <li><strong>Scientific Goal:</strong> Understand how human intelligence works.</li>
        <li><strong>Engineering Goal:</strong> Build fast, accurate problem-solving systems.</li>
        <li><strong>10 Major AI Areas:</strong> Machine Learning, NLP, Computer Vision, Robotics, Expert Systems, Speech Recognition, Knowledge Representation, Planning, Game Playing &amp; Neural Networks.</li>
      </ul>
    </div>
    <div class="card rose">
      <div class="card-title"><span class="pill p-rose">Pros, Cons &amp; Ethics</span> Responsible AI</div>
      <ul>
        <li><strong>Advantages:</strong> Runs 24&times;7, rapid processing, handles hazardous tasks.</li>
        <li><strong>Limitations:</strong> Needs large clean data, lacks common sense, job shifts.</li>
        <li><strong>Ethical Issues:</strong> Bias &amp; Fairness, Privacy, Misinformation (deepfakes), Employment &amp; Accountability.</li>
        <li><strong>5 Ethical Pillars:</strong> Fairness, Transparency, Privacy, Safety, Accountability.</li>
      </ul>
    </div>
  </div>

  <div class="three-col">
    <div class="diagram-card">
      <img src="{img_uri('slide40_shape3.png')}" alt="Healthcare MRI AI">
      <div class="diagram-cap">Healthcare: MRI Scan &amp; Disease Prediction</div>
    </div>
    <div class="diagram-card">
      <img src="{img_uri('slide40_shape4.png')}" alt="Banking Fraud Detection">
      <div class="diagram-cap">Banking: Real-Time Fraud Detection</div>
    </div>
    <div class="diagram-card">
      <img src="{img_uri('slide41_shape4.png')}" alt="Smart Agriculture Drone">
      <div class="diagram-cap">Agriculture: Crop Disease &amp; Smart Drones</div>
    </div>
  </div>

  <!-- SECTION 8 -->
  <div id="sec8" class="sec-banner indigo">
    <span>8. History of AI, Current Trends &amp; Self-Check Quiz</span>
    <a class="back-link" href="#top">&#8593; Top</a>
  </div>

  <div class="two-col">
    <table class="data-tbl">
      <thead><tr><th style="width:24%;">Year</th><th>Milestone Development</th></tr></thead>
      <tbody>
        <tr><td><strong>1943 / 1950</strong></td><td>McCulloch-Pitts neuron model; Turing Test paper.</td></tr>
        <tr><td><strong>1956 / 1958</strong></td><td>Dartmouth Workshop coined "AI"; LISP language.</td></tr>
        <tr><td><strong>1966 / 1970s</strong></td><td>ELIZA chatbot; Expert systems &amp; 1st AI Winter.</td></tr>
        <tr><td><strong>1986 / 1997</strong></td><td>Backpropagation; IBM Deep Blue defeated Kasparov.</td></tr>
        <tr><td><strong>2012 / 2016</strong></td><td>AlexNet Deep Learning boom; AlphaGo beat Lee Sedol.</td></tr>
        <tr><td><strong>2017 / 2022+</strong></td><td>Transformers &amp; Generative AI (ChatGPT, Agents).</td></tr>
      </tbody>
    </table>
    <div class="card emerald">
      <div class="card-title"><span class="pill p-emerald">Interactive Quiz</span> Is It AI or Fixed Rules?</div>
      <ul>
        <li><strong>Basic Calculator:</strong> &#10007; NO &mdash; executes fixed formulas.</li>
        <li><strong>Spam Email Filter:</strong> &#10003; YES &mdash; learns from email patterns.</li>
        <li><strong>Face Unlock:</strong> &#10003; YES &mdash; deep vision facial recognition.</li>
        <li><strong>Basic Thermostat:</strong> &#10007; NO &mdash; fixed temperature switch.</li>
        <li><strong>Google Maps / Netflix:</strong> &#10003; YES &mdash; traffic &amp; user prediction.</li>
      </ul>
      <p style="margin-top:5px;"><strong>Current Trends:</strong> Generative AI, Multimodal AI, AI Agents, Edge AI &amp; AI for Science.</p>
    </div>
  </div>

</body>
</html>"""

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
            "School of Engineering, P.P. Savani University  |  SECE4221: Artificial Intelligence (Module 01 Notes)  |  RKS",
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
        (1, "Module 01: Introduction to AI", "Introduction to Artificial Intelligence"),
        (1, "1. What is AI & Four Approaches", "1. What is Artificial Intelligence"),
        (1, "2. The Turing Test & Criticism", "2. The Turing Test"),
        (1, "3. Types of AI & AI / ML / DL", "3. Types of AI"),
        (1, "4. Intelligent Agents & PEAS", "4. Intelligent Agents"),
        (1, "5. AI Problems, Paradox & PSSH", "5. The AI Problems"),
        (1, "6. Tic-Tac-Toe & Python Code", "6. AI Techniques"),
        (1, "7. Goals, Areas, Apps & Ethics", "7. Goals, Major Areas"),
        (1, "8. History, Trends & Quiz", "8. History of AI"),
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
    assets_dir = os.path.join(temp_dir, "mod1_media")
    os.makedirs(temp_dir, exist_ok=True)

    html_path = os.path.join(temp_dir, "module1_notes.html")
    raw_pdf = os.path.join(temp_dir, "module1_raw.pdf")
    subject_pdf = os.path.join(
        root, "output", "SECE4221_Artificial_Intelligence", "pdf",
        "MOD-01 - Introduction to Artificial Intelligence Notes.pdf",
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
