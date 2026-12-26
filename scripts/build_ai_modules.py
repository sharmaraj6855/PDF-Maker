"""
Module Builders (Modules 01 to 13) for BPSC TRE 4.0 Artificial Intelligence.
Strictly engineered to fit 1 full crisp A4 page per module without overflowing into sparse pages.
Covers 100% of Modules 1-13 in the syllabus JSON + BPSC TRE / STET verified topics.
"""
from __future__ import annotations

import os
from ai_notes_engine import (
    TEMP_DIR,
    codeblk,
    pbadge as pb,
    pcluster,
    syn_badge as sb,
)
from ai_svgs import (
    svg_agent_and_peas,
    svg_ann_activations_and_cm,
    svg_astar_and_search_tree,
    svg_kr_and_expert_system,
    svg_minimax_alphabeta,
)


def build_ai_module_jobs() -> list[tuple[str, str, dict]]:
    jobs: list[tuple[str, str, dict]] = []

    # ── MODULE 01: Introduction to Artificial Intelligence (1 Page) ────────────
    m01_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.1 AI Definition, Pioneers (Dartmouth 1956), Turing Test &amp; Chinese Room</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Artificial Intelligence (John McCarthy, 1956 Dartmouth Conference):</b> Science &amp; engineering of making intelligent machines and computer programs (`LISP` creator). <b>Alan Turing (1950):</b> Proposed the <b>Turing Test (Imitation Game)</b> checking if typed replies are indistinguishable from a human. <b>John Searle (1980):</b> <b>Chinese Room Argument</b> distinguishes <b>Weak AI</b> (simulation) from <b>Strong AI</b> (true conscious mind; syntax != semantics).</div>
  <table>
    <tr><th>Classification / Comparison</th><th>Left Side Concept</th><th>Right Side Concept</th><th>Priority</th></tr>
    <tr><td><b>Narrow vs General vs Super AI</b></td><td><b>ANI (Narrow):</b> Task-specific (Chess, Siri, Vision — exists today!)</td><td><b>AGI (General):</b> Human-level all-task · <b>ASI (Super):</b> Surpasses humans</td><td>{pcluster()}</td></tr>
    <tr><td><b>Traditional Code vs AI / ML</b></td><td>Fixed human Rules + Data -&gt; Outputs (brittle on edge cases)</td><td>Data + Answers -&gt; Learns adaptive Model; generalizes &amp; handles uncertainty</td><td>{pcluster()}</td></tr>
    <tr><td><b>Human vs Artificial Intel</b></td><td>Emotional, intuitive, slow math, adaptive common sense</td><td>Ultra-fast matrix compute, 24x7 uptime, lacks genuine common sense</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.2 AI Goals, Characteristics, Assumptions, Domains &amp; Pros/Limits</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Core AI Goals &amp; Techniques:</b> Replicate reasoning, learning, perception, planning &amp; natural language. <b>AI Techniques</b> capture generalizable structured knowledge so state search stays tractable despite incomplete/noisy inputs (<b>Physical Symbol System Hypothesis</b> — Newell &amp; Simon).</li>
    <li><b>Branches &amp; Trade-offs:</b> Search/Planning, Knowledge Representation, Expert Systems, Machine Learning / Deep Learning (`DL inside ML inside AI`), NLP, Computer Vision &amp; Robotics. <b>Pros:</b> automation, medical precision, safety; <b>Limits:</b> data/compute cost, bias, job shifts &amp; brittleness.</li>
  </ul>
</div>"""
    jobs.append(("01. Intro to Artificial Intelligence", "M01_IntroAI", {
        "out_pdf": os.path.join(TEMP_DIR, "m01.pdf"), "module_label": "MODULE 01 • INTRO TO AI",
        "doc_title": "Module 01: AI Foundations, Pioneers, Turing Test & AI Types",
        "subtitle": "Dartmouth 1956, Weak vs Strong AI, Narrow/General/Super AI, Chinese Room & Domains",
        "pill": "FOUNDATION • PIONEERS", "ch_tag": "CH 01", "ch_prio": "MIMP", "body_html": m01_html,
    }))

    # ── MODULE 02: Intelligent Agents & Environments (1 Page) ──────────────────
    m02_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.1 Rational Agents, Percepts, Agent Function vs Program &amp; PEAS</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_agent_and_peas()}</div>
  <table>
    <tr><th>Environment Dimension</th><th>Left Extreme (Simple)</th><th>Right Extreme (Complex)</th><th>Classic Example</th></tr>
    <tr><td><b>Observable</b></td><td><b>Fully Obs:</b> Sensors see full state (`Chess`)</td><td><b>Partially Obs:</b> Hidden/noisy (`Self-Driving`)</td><td>Poker / Highway = Partial</td></tr>
    <tr><td><b>Deterministic vs Stochastic</b></td><td>Next state 100% fixed by action (`8-Puzzle`)</td><td>Random outcomes/uncertainty (`Weather`, `Ludo`)</td><td>Driving = Stochastic</td></tr>
    <tr><td><b>Episodic vs Sequential</b></td><td>Atomic isolated steps (`Image classification`)</td><td>Current action affects future (`Chess`, `Medical`)</td><td>Sequential needs lookahead!</td></tr>
    <tr><td><b>Static vs Dynamic / Discrete</b></td><td><b>Static:</b> World waits (`Crossword`) · <b>Discrete:</b> Finite states</td><td><b>Dynamic:</b> World shifts (`Traffic`) · <b>Continuous:</b> Steer°</td><td>Chess + Clock = Semi-dynamic</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.2 Five Types of Intelligent Agents &amp; Real-Life Applications</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <ul class="pts">
    <li><b>1. Simple Reflex:</b> Condition-action rules on *current* percept (`if dirty -> suck`). Fails without memory in partial visibility!</li>
    <li><b>2. Model-Based Reflex:</b> Tracks internal state history ("how world works") to handle partial observability.</li>
    <li><b>3. Goal-Based:</b> Uses search/planning (`A*`) considering future outcomes to satisfy explicit Goal states.</li>
    <li><b>4. Utility-Based:</b> Scores trade-offs via real utility scale (safety vs speed vs comfort). <b>5. Learning Agent:</b> Critic + Learning Element + Performance Element + Problem Generator (explores!).</li>
  </ul>
</div>"""
    jobs.append(("02. Intelligent Agents & PEAS", "M02_Agents", {
        "out_pdf": os.path.join(TEMP_DIR, "m02.pdf"), "module_label": "MODULE 02 • INTELLIGENT AGENTS",
        "doc_title": "Module 02: Rational Agents, PEAS, Environment Matrix & 5 Agents",
        "subtitle": "Sensors/Actuators, Agent = Arch + Program, 6 Environment Axes & Reflex-to-Learning Agents",
        "pill": "AIMA CORE • PEAS & AGENTS", "ch_tag": "CH 02", "ch_prio": "MIMP", "body_html": m02_html,
    }))

    # ── MODULE 03: Problem Solving & State Space Search (1 Page) ───────────────
    m03_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.1 Problem Formulation, State Space Graph vs Search Tree &amp; CSP</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>5-Tuple Search Formulation:</b> <b>(1) Initial State</b> (`s0`), <b>(2) Actions</b>, <b>(3) Transition Model</b> (`Result(s,a)` operators), <b>(4) Goal Test</b>, and <b>(5) Path Cost</b> `g(n)`. The <b>State Space Graph</b> models unique states linked by transitions; expanding it builds a <b>Search Tree</b> (`Closed/Explored` set prevents infinite loops!). In <b>Constraint Satisfaction Problems (CSP)</b> like N-Queens or Map Coloring, assignments must obey all constraints simultaneously.</div>
  <table>
    <tr><th>Search Parameter / Metric</th><th>Formal Meaning</th><th>Why It Matters in Exams</th><th>Priority</th></tr>
    <tr><td><b>`b`, `d`, `m` Terminology</b></td><td>`b`: Branching Factor · `d`: Shallowest goal depth · `m`: Max depth</td><td>Governs exponential tree growth `O(b^d)` vs `O(b*m)`!</td><td>{pcluster()}</td></tr>
    <tr><td><b>Completeness &amp; Optimality</b></td><td><b>Complete:</b> Always finds solution if solvable · <b>Optimal:</b> Lowest cost path</td><td>DFS fails Completeness on infinite branches!</td><td>{pcluster()}</td></tr>
    <tr><td><b>Time &amp; Space Complexity</b></td><td>Time = generated nodes · Space = max frontier nodes stored in RAM</td><td>BFS `O(b^d)` RAM bottleneck vs DFS/IDDFS `O(b*m)`/`O(b*d)`!</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.2 Production Systems, Control Strategies &amp; AND-OR Problem Reduction</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Production Systems (Syllabus Focus):</b> Global Database + Production Rules (`IF -> THEN`) + Control Strategy (irrevocable vs tentative/backtracking) resolving conflicts cleanly.</li>
    <li><b>Problem Reduction &amp; AND-OR Graphs:</b> Decomposes huge problems into smaller subgoals — <b>OR arcs</b> pick the minimum-cost single alternative; <b>AND arcs</b> require solving ALL coupled subgoals (`sum` of child costs + edges), solved heuristically via <b>AO*</b>!</li>
  </ul>
</div>"""
    jobs.append(("03. State Space & Problem Solving", "M03_StateSpace", {
        "out_pdf": os.path.join(TEMP_DIR, "m03.pdf"), "module_label": "MODULE 03 • STATE SPACE SEARCH",
        "doc_title": "Module 03: Problem Formulation, State Space, Complexity & AND-OR",
        "subtitle": "5-Tuple Formulation, Graph vs Tree, b/d/m Metrics, Production Systems & Problem Reduction",
        "pill": "FOUNDATIONS • COMPLEXITY", "ch_tag": "CH 03", "ch_prio": "MIMP", "body_html": m03_html,
    }))

    # ── MODULE 04: Uninformed Search Techniques (1 Page) ───────────────────────
    m04_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.1 Blind Search Algorithms: BFS, DFS, DLS, IDDFS, UCS &amp; Bidirectional</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Algorithm &amp; Frontier</th><th>Complete?</th><th>Optimal?</th><th>Time</th><th>Space Complexity</th><th>Priority</th></tr>
    <tr><td><b>BFS</b> (FIFO Queue)</td><td><b>YES</b> (finite `b`)</td><td><b>YES</b> (unit cost)</td><td>`O(b^d)`</td><td><b>`O(b^d)` (High!)</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>DFS</b> (LIFO Stack)</td><td><b>NO</b> (loops/inf `m`)</td><td><b>NO</b></td><td>`O(b^m)`</td><td><b>`O(b * m)` (Linear!)</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>DLS</b> (DFS limit `l`)</td><td>NO (`l &lt; d`)</td><td>NO</td><td>`O(b^l)`</td><td>`O(b * l)`</td><td>{pcluster()}</td></tr>
    <tr><td><b>IDDFS</b> (Inc limit `l=0..`)</td><td><b>YES</b></td><td><b>YES</b> (unit cost)</td><td>`O(b^d)`</td><td><b>`O(b * d)` (Best!)</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>UCS</b> (Min-Heap `g(n)`)</td><td><b>YES</b> (`c &gt;= e &gt; 0`)</td><td><b>YES</b> (any `+` cost)</td><td>`O(b^(1+C*/e))`</td><td>`O(b^(1+C*/e))`</td><td>{pcluster()}</td></tr>
    <tr><td><b>Bidirectional BFS</b></td><td><b>YES</b></td><td><b>YES</b> (unit cost)</td><td><b>`O(b^(d/2))`</b></td><td>`O(b^(d/2))`</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.2 Pseudocode, Step-by-Step Search Tree Trace &amp; BFS vs DFS Trade-offs</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk("BFS(start, goal):  // Frontier = Queue\n  Q.push(start); visited={start}\n  while Q: n = Q.pop_front()\n    if n==goal: return PATH\n    for v in adj[n]:\n      if v not in visited: Q.push(v)", "Level order: S -> A,B -> C,D (shortest hops!).")}
    </div>
    <div>
      {codeblk("UCS(start, goal):  // Priority Queue on g(n)\n  PQ.push((0, start))\n  while PQ: cost, n = PQ.pop_min()\n    if n==goal: return cost // check on POP!\n    relax neighbors with cost + edge_w", "Optimal on weighted edges (checks goal on POP!).")}
    </div>
  </div>
  <div class="tip-box"><b>IDDFS Secret Exam Fact:</b> Why doesn't repeating shallow depths ruin IDDFS time? Over ~80%+ of nodes lie at bottom depth `d`, so IDDFS keeps BFS time `O(b^d)` + tiny `O(b*d)` stack space!</div>
</div>"""
    jobs.append(("04. Uninformed Search Algorithms", "M04_Uninformed", {
        "out_pdf": os.path.join(TEMP_DIR, "m04.pdf"), "module_label": "MODULE 04 • UNINFORMED SEARCH",
        "doc_title": "Module 04: BFS, DFS, DLS, IDDFS, UCS & Bidirectional Search",
        "subtitle": "Queue vs Stack vs Heap, Exact Time/Space b^d Formulas, Optimal Weighted UCS & Traces",
        "pill": "GUARANTEED PYQ • COMPLEXITY", "ch_tag": "CH 04", "ch_prio": "MIMP", "body_html": m04_html,
    }))

    # ── MODULE 05: Informed & Heuristic Search Techniques (1 Page) ─────────────
    m05_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.1 Heuristics `h(n)`, Greedy BFS, A* Search (`f = g + h`) &amp; Admissibility</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_astar_and_search_tree()}</div>
  <div class="fml-box">A* Core: `f(n) = g(n) + h(n)` | Admissible (`Tree Opt`): `0 <= h(n) <= h*(n)` | Consistent (`Graph Opt`): `h(u) <= c(u,v) + h(v)` | Dominant: `h2 >= h1` expands fewer nodes!</div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.2 Hill Climbing, Simulated Annealing, AO* &amp; Informed Search Comparison</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Algorithm</th><th>Evaluation Rule `f(n)`</th><th>Optimal?</th><th>Main Failure / Real-World Use</th><th>Priority</th></tr>
    <tr><td><b>Greedy Best-First</b></td><td>`f(n) = h(n)` (future guess only)</td><td><b>NO</b></td><td>Deceptive low-`h` traps/loops; ultra fast</td><td>{pcluster()}</td></tr>
    <tr><td><b>A* Search</b></td><td>`f(n) = g(n) + h(n)`</td><td><b>YES</b> (`h` adm/cons)</td><td>Memory-heavy `O(b^d)`; GPS Maps &amp; Games</td><td>{pcluster()}</td></tr>
    <tr><td><b>Hill Climbing</b></td><td>Picks best immediate uphill neighbor</td><td><b>NO</b></td><td>Stuck on <b>Local Maxima, Plateaus, Ridges</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>Simulated Annealing</b></td><td>Downhill move prob `exp(-DeltaE / T)`</td><td>Asymptotic</td><td>Escapes local peaks as `T` cools; VLSI layout</td><td>{pcluster()}</td></tr>
    <tr><td><b>AO* Algorithm</b></td><td>AND-OR graph cost propagation</td><td><b>YES</b> (adm `h`)</td><td>Problem decomposition &amp; automated planning</td><td>{pcluster()}</td></tr>
  </table>
</div>"""
    jobs.append(("05. Informed & Heuristic Search (A*)", "M05_Informed", {
        "out_pdf": os.path.join(TEMP_DIR, "m05.pdf"), "module_label": "MODULE 05 • INFORMED SEARCH & A*",
        "doc_title": "Module 05: A* Algorithm, Admissible Heuristics, Hill Climb & AO*",
        "subtitle": "Worked A* Priority Trace, Admissible vs Consistent, Local Maxima/Plateaus & Annealing",
        "pill": "HIGHEST WEIGHTAGE • A* MATH", "ch_tag": "CH 05", "ch_prio": "MIMP", "body_html": m05_html,
    }))

    # ── MODULE 06: Game Playing & Adversarial Search (1 Page) ──────────────────
    m06_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.1 Two-Player Zero-Sum Games, Minimax &amp; Alpha-Beta Pruning</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_minimax_alphabeta()}</div>
  <ul class="pts">
    <li><b>Zero-Sum Games:</b> `Utility(MAX) + Utility(MIN) = 0` (`+1` Win, `0` Draw, `-1` Loss). <b>MAX</b> maximizes utility; <b>MIN</b> assumes optimal opponent minimizing MAX's score.</li>
    <li><b>Cut-off Depth &amp; Heuristic `EVAL(s)`:</b> Practical chess (`~10^120` states) stops DFS at cut-off depth `d` and applies heuristic material/positional `EVAL(s)`.</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.2 Minimax vs Alpha-Beta Pruning, Pseudocode &amp; Complexity Cutoff</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk("alphabeta(node, alpha, beta, isMax):\n  if isLeaf(node): return utility(node)\n  if isMax:\n    for child in node:\n      alpha = max(alpha, alphabeta(child, alpha, beta, False))\n      if alpha >= beta: break // BETA CUTOFF!\n    return alpha")}
    </div>
    <table>
      <tr><th>Feature</th><th>Plain Minimax</th><th>Alpha-Beta Pruning</th></tr>
      <tr><td><b>Optimal Move Found?</b></td><td>Exact Optimal</td><td><b>IDENTICAL Exact Optimal!</b></td></tr>
      <tr><td><b>Best-Case Time</b></td><td>`O(b^m)`</td><td><b>`O(b^(m/2))`</b> (2x Depth!)</td></tr>
      <tr><td><b>Worst-Case Time</b></td><td>`O(b^m)`</td><td>`O(b^m)` (bad move order)</td></tr>
      <tr><td><b>Pruning Condition</b></td><td>None (visits all)</td><td><b>`alpha >= beta`</b> cutoff!</td></tr>
    </table>
  </div>
</div>"""
    jobs.append(("06. Game Playing & Alpha-Beta", "M06_Games", {
        "out_pdf": os.path.join(TEMP_DIR, "m06.pdf"), "module_label": "MODULE 06 • ADVERSARIAL SEARCH",
        "doc_title": "Module 06: Game Playing, Minimax & Alpha-Beta Pruning",
        "subtitle": "Zero-Sum Game Trees, MAX/MIN Evaluation, alpha>=beta Cutoffs & O(b^(m/2)) Complexity",
        "pill": "FREQUENT NUMERICAL • GAMES", "ch_tag": "CH 06", "ch_prio": "MIMP", "body_html": m06_html,
    }))

    # ── MODULE 07: Knowledge Representation & Reasoning (1 Page) ───────────────
    m07_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.1 Knowledge Types, Propositional vs First-Order Logic &amp; Inference</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Types of Knowledge:</b> <b>Declarative</b> (facts/WHAT) · <b>Procedural</b> (how-to rules) · <b>Meta-Knowledge</b> (knowledge about reliability/priority) · <b>Heuristic</b> (rules of thumb). <b>Logical Connectives:</b> Negation `~P`, Conjunction `P ^ Q`, Disjunction `P v Q`, Implication `P -&gt; Q` (`~P v Q`), Biconditional `P &lt;-&gt; Q`. <b>FOL Quantifiers:</b> Universal `ForAll(x)` (for all) &amp; Existential `Exists(x)` (there exists; `~(ForAll x P) == Exists x ~P`).</div>
  <div class="grid2">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Key Logical Inference Rules</h3>
      <ul class="pts">
        <li><b>Modus Ponens:</b> `P -&gt; Q`, `P` `=&gt; Q`</li>
        <li><b>Modus Tollens:</b> `P -&gt; Q`, `~Q` `=&gt; ~P`</li>
        <li><b>Resolution (Refutation):</b> Convert KB + negated goal to <b>CNF</b>; resolve `(A v B)` &amp; `(~A v C)` `=&gt; (B v C)` down to empty contradiction!</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Forward vs Backward Chaining</h3>
      <ul class="pts">
        <li><b>Forward (Data-Driven):</b> Known facts fire rules toward conclusions (Monitoring/XCON).</li>
        <li><b>Backward (Goal-Driven):</b> Hypothesis traces rules back to verify facts (Diagnosis/MYCIN).</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.2 Semantic Networks, Frames, Scripts, Production Rules &amp; Knowledge Graphs</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <table>
    <tr><th>KR Technique</th><th>Structure &amp; Reasoning Mechanism</th><th>Strength / Limitation</th><th>Priority</th></tr>
    <tr><td><b>Propositional / FOL</b></td><td>Truth propositions / Objects + Predicates + `ForAll / Exists`</td><td>Exact formal inference; struggles with vague rules</td><td>{pcluster()}</td></tr>
    <tr><td><b>Semantic Nets &amp; KG</b></td><td>Graph nodes linked by `IS-A`, `HAS-A` (`Subject-Pred-Obj`)</td><td>Natural inheritance; triple ambiguity if unstandardized</td><td>{pcluster()}</td></tr>
    <tr><td><b>Frames (Minsky)</b></td><td>Objects organized as <b>Slots &amp; Fillers</b> + default values</td><td>Structured OOP reuse; static event handling</td><td>{pcluster()}</td></tr>
    <tr><td><b>Scripts &amp; Rules</b></td><td>Stereotypical event scenes (Restaurant) / `IF-THEN` rules</td><td>Models temporal sequences &amp; modular expert rules</td><td>{pcluster()}</td></tr>
  </table>
</div>"""
    jobs.append(("07. Knowledge Rep & Logic", "M07_KR", {
        "out_pdf": os.path.join(TEMP_DIR, "m07.pdf"), "module_label": "MODULE 07 • KNOWLEDGE & LOGIC",
        "doc_title": "Module 07: Knowledge Representation, FOL, Resolution & Chains",
        "subtitle": "Declarative vs Procedural, FOL ForAll/Exists, Modus Ponens/Tollens, Semantic Nets, Frames & Scripts",
        "pill": "LOGIC & KR CORE", "ch_tag": "CH 07", "ch_prio": "MIMP", "body_html": m07_html,
    }))

    # ── MODULE 08: Expert Systems (1 Page) ─────────────────────────────────────
    m08_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.1 Expert System Architecture, Components &amp; Chaining Control</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_kr_and_expert_system()}</div>
  <ul class="pts">
    <li><b>Core Modules:</b> <b>Knowledge Base (KB)</b> (long-term facts + `IF-THEN` heuristic rules), <b>Working Memory</b> (active session data), <b>Inference Engine</b> (Forward/Backward Chaining + conflict resolution), <b>Explanation Facility</b> (`HOW`/`WHY`), <b>Knowledge Acquisition</b> (via <b>Knowledge Engineer</b>) &amp; <b>User Interface</b>.</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.2 Classic Systems (MYCIN, DENDRAL, XCON) &amp; vs Conventional Code</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Landmark System</th><th>Application Domain &amp; Reasoning Style</th><th>Priority</th></tr>
    <tr><td><b>MYCIN (Stanford)</b></td><td>Diagnosed bacterial blood infections (~600 rules, <b>Backward Chaining + Certainty Factors</b>)</td><td>{pcluster()}</td></tr>
    <tr><td><b>DENDRAL (1965)</b></td><td>Identified organic molecular chemical structure from mass-spectrometry graphs</td><td>{pcluster()}</td></tr>
    <tr><td><b>XCON / R1 (DEC)</b></td><td>Configured VAX computer systems automatically using <b>Forward Chaining</b></td><td>{pcluster()}</td></tr>
  </table>
  <div class="ex-box"><b>Expert System vs Conventional Program:</b> Separates modular Knowledge Base from Inference Engine, handles incomplete/uncertain symbolic heuristics (`CF`), and explains reasoning transparently; limitations include Knowledge Acquisition bottleneck and zero creative common sense.</div>
</div>"""
    jobs.append(("08. Expert Systems (MYCIN/DENDRAL)", "M08_ExpertSys", {
        "out_pdf": os.path.join(TEMP_DIR, "m08.pdf"), "module_label": "MODULE 08 • EXPERT SYSTEMS",
        "doc_title": "Module 08: Expert System Architecture, MYCIN, DENDRAL & Chaining",
        "subtitle": "KB, Inference Engine, Working Memory, Explanation Facility, Knowledge Engineer & vs Traditional",
        "pill": "GUARANTEED PYQ • MYCIN", "ch_tag": "CH 08", "ch_prio": "MIMP", "body_html": m08_html,
    }))

    # ── MODULE 09: Machine Learning Fundamentals (1 Page) ──────────────────────
    m09_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.1 ML Types (Supervised/Unsupervised/RL/Semi) &amp; Core Algorithms</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>Train vs Test Split &amp; Fit:</b> Features (`X`) + Labels (`Y`) train models; unseen Test data detects <b>Overfitting</b> (high variance: `99%` train / `60%` test) vs <b>Underfitting</b> (high bias: low both). <b>Semi-Supervised</b> blends small labeled + large unlabeled sets. <b>Association</b> (`Apriori`) discovers market-basket rules (`Bread -&gt; Butter`).</div>
  <table>
    <tr><th>Algorithm</th><th>Paradigm &amp; Task</th><th>Core Mechanism / Exam Keyword</th><th>Priority</th></tr>
    <tr><td><b>Linear &amp; Logistic Reg</b></td><td>Sup. Regression / Binary Classif</td><td>Fits line `y=mx+c` (MSE) vs <b>Sigmoid probability `(0,1)`</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>Decision Tree &amp; KNN</b></td><td>Sup. Classif / Reg</td><td>Information Gain / Entropy split vs <b>K nearest distance majority vote</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>Naive Bayes &amp; SVM</b></td><td>Sup. Classif</td><td>Conditional independence Bayes rule vs <b>Maximum Margin Hyperplane</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>K-Means &amp; Q-Learning</b></td><td>Unsupervised / Reinforcement</td><td>Centroid distance iterative clustering vs <b>Trial-Reward Policy</b></td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.2 Evaluation Metrics: Confusion Matrix, Precision, Recall &amp; F1-Score</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="fml-box">Accuracy = `(TP+TN)/(TP+TN+FP+FN)` | Precision = `TP/(TP+FP)` | Recall = `TP/(TP+FN)` | F1 = `2*P*R/(P+R)`</div>
  <div class="ex-box"><b>Worked Confusion Matrix Check:</b> `TP=40, FP=10, FN=10, TN=40` -&gt; Accuracy = `80%`, Precision = `40/50 = 0.80`, Recall = `40/50 = 0.80`, F1 = `0.80`. Caution: On imbalanced 99:1 medical datasets, Accuracy hides `Recall = 0%` misses (`FN`)!</div>
</div>"""
    jobs.append(("09. Machine Learning Fundamentals", "M09_ML", {
        "out_pdf": os.path.join(TEMP_DIR, "m09.pdf"), "module_label": "MODULE 09 • MACHINE LEARNING",
        "doc_title": "Module 09: ML Algorithms, Confusion Matrix, Precision, Recall & F1",
        "subtitle": "KNN, SVM, Trees, Naive Bayes, K-Means, Linear/Logistic Reg, Overfitting & Evaluation Metrics",
        "pill": "NUMERICAL FOCUS • METRICS", "ch_tag": "CH 09", "ch_prio": "MIMP", "body_html": m09_html,
    }))

    # ── MODULE 10: Artificial Neural Networks & Deep Learning (1 Page) ─────────
    m10_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.1 Biological vs Artificial Neuron, McCulloch-Pitts, Perceptron &amp; MLP</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_ann_activations_and_cm()}</div>
  <ul class="pts">
    <li><b>Evolution:</b> <b>McCulloch-Pitts (1943)</b> binary threshold -&gt; <b>Rosenblatt Perceptron (1958)</b> single-layer linear classifier (`fails on XOR!`) -&gt; <b>Multilayer Perceptron (MLP)</b> feedforward neural network with non-linear hidden layers solving complex patterns via <b>Backpropagation</b> (Gradient Descent + Chain Rule).</li>
  </ul>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.2 Activation Functions, Deep Learning vs ANN, CNN &amp; RNN Basics</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Activation / Architecture</th><th>Formula / Output Range</th><th>Key Role in Neural Networks</th><th>Priority</th></tr>
    <tr><td><b>Binary Step / Sigmoid</b></td><td>`{{0, 1}}` / `1/(1+e^-z)` in `(0, 1)`</td><td>Threshold step / Binary probability output</td><td>{pcluster()}</td></tr>
    <tr><td><b>Tanh / ReLU / Softmax</b></td><td>`(-1,+1)` / `max(0,z)` / `e^zi/sum(e^zj)`</td><td>Zero-centered / Fast hidden default / Multi-class probs</td><td>{pcluster()}</td></tr>
    <tr><td><b>ANN vs DL / CNN / RNN</b></td><td>1-2 hidden layers vs Deep multi-layer reps</td><td><b>CNN:</b> Spatial images (`Conv+Pool`) | <b>RNN/LSTM:</b> Sequential time/text</td><td>{pcluster()}</td></tr>
  </table>
</div>"""
    jobs.append(("10. Neural Networks & Deep Learning", "M10_ANN", {
        "out_pdf": os.path.join(TEMP_DIR, "m10.pdf"), "module_label": "MODULE 10 • NEURAL NETWORKS & DL",
        "doc_title": "Module 10: Perceptron, MLP, Backprop, Activations, CNN & RNN",
        "subtitle": "Biological/Artificial Neuron, McCulloch-Pitts, Step/Sigmoid/Tanh/ReLU/Softmax & Confusion Matrix",
        "pill": "HIGH YIELD • ACTIVATIONS", "ch_tag": "CH 10", "ch_prio": "MIMP", "body_html": m10_html,
    }))

    # ── MODULE 11: Natural Language Processing (NLP) (1 Page) ──────────────────
    m11_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>11.1 NLP vs NLU vs NLG, Six Levels of NLP &amp; Text Preprocessing</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="def-box"><b>NLP = NLU + NLG:</b> <b>Natural Language Understanding (NLU)</b> extracts structured intent/meaning from messy human speech/text; <b>Natural Language Generation (NLG)</b> generates fluent sentences from data. <b>Human vs Computer Language:</b> Human text has lexical/syntactic ambiguity, idioms, sarcasm &amp; implied context; programming code has unambiguous CFGs.</div>
  <table>
    <tr><th>NLP Analysis Level</th><th>Core Function Performed</th><th>Preprocessing / Concrete Example</th><th>Priority</th></tr>
    <tr><td><b>Lexical &amp; Morphological</b></td><td>Tokenization, word roots, prefixes/suffixes</td><td>`'un-happi-ness'`; <b>Stop-words</b> (`the, is`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Syntactic (Parsing)</b></td><td>Grammar structure &amp; parse trees (`POS Tagging`)</td><td>Flags invalid `'Sleeps dog fast'` syntax</td><td>{pcluster()}</td></tr>
    <tr><td><b>Semantic Analysis</b></td><td>Literal sentence meaning &amp; entity tags (`NER`)</td><td>`Apple` = Org vs fruit; `'New Delhi'` = LOC</td><td>{pcluster()}</td></tr>
    <tr><td><b>Discourse &amp; Pragmatic</b></td><td>Multi-sentence pronouns (`it/she`) + real intent</td><td>`'Can you pass salt?'` = polite request!</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>11.2 Stemming vs Lemmatization &amp; Major Real-World NLP Applications</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Stemming vs Lemmatization:</b> <b>Stemming</b> chops suffixes rapidly (`'studies' -&gt; 'studi'` non-word); <b>Lemmatization</b> uses POS + dictionary to return valid lemmas (`'better' -&gt; 'good'`, `'was' -&gt; 'be'`).</li>
    <li><b>Applications &amp; Challenges:</b> Machine Translation (<b>BHASHINI</b>), Sentiment Analysis, Speech Recognition (ASR), Chatbots &amp; Summarization; challenged by regional low-resource languages, sarcasm, and polysemy.</li>
  </ul>
</div>"""
    jobs.append(("11. Natural Language Processing (NLP)", "M11_NLP", {
        "out_pdf": os.path.join(TEMP_DIR, "m11.pdf"), "module_label": "MODULE 11 • NLP, NLU & NLG",
        "doc_title": "Module 11: NLP Levels, Tokenization, Stem/Lemma, POS, NER & NLG",
        "subtitle": "NLU vs NLG, Morphological to Pragmatic Levels, Sentiment Analysis, Translation & Chatbots",
        "pill": "LANGUAGE AI • PREPROCESSING", "ch_tag": "CH 11", "ch_prio": "IMP", "body_html": m11_html,
    }))

    # ── MODULE 12: AI Applications & Emerging AI Tech (1 Page) ─────────────────
    m12_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>12.1 Sector-Wise AI Applications &amp; Emerging Generative AI (LLMs)</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <table>
    <tr><th>Domain Sector</th><th>Core AI Technologies Used</th><th>Indian &amp; Global Real-World Examples</th><th>Priority</th></tr>
    <tr><td><b>Healthcare &amp; Vision</b></td><td>Computer Vision CNNs, XAI triage</td><td>MRI tumor screening, diabetic retinopathy scan (AIIMS/Aravind)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Education &amp; Finance</b></td><td>Adaptive ML, NLP, Anomaly Scoring</td><td>Personalized quizzes, UPI real-time fraud flags, credit risk</td><td>{pcluster()}</td></tr>
    <tr><td><b>Agri, City &amp; Transport</b></td><td>AIoT, Autonomous CV, Big Data</td><td>Leaf disease mobile scan, smart traffic signals, ADAS/autonomous cars</td><td>{pcluster()}</td></tr>
    <tr><td><b>Gaming, Cyber &amp; Robots</b></td><td>MCTS/RL, UEBA SOC, SLAM</td><td>AlphaGo/Chess, zero-day malware detection, warehouse Cobots</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>12.2 Computer Vision, Speech Processing, LLMs, AIoT &amp; Big Data Fusion</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Generative AI &amp; LLMs:</b> Built on <b>Transformer Self-Attention</b> (`Vaswani 2017`) predicting next tokens to draft code, summaries, and chat replies; mitigate <b>hallucinations</b> via <b>RAG</b> (Retrieval-Augmented Generation) grounding!</li>
    <li><b>AI + IoT + Big Data Loop:</b> IoT sensors feed continuous velocity telemetry into Big Data lakes while Computer Vision, Speech Processing &amp; predictive ML automate intelligent city/factory actions end-to-end.</li>
  </ul>
</div>"""
    jobs.append(("12. AI Applications & GenAI (LLMs)", "M12_Apps", {
        "out_pdf": os.path.join(TEMP_DIR, "m12.pdf"), "module_label": "MODULE 12 • AI APPS & GENERATIVE AI",
        "doc_title": "Module 12: AI across Sectors, Vision, Speech, GenAI & LLMs",
        "subtitle": "Healthcare, Education, Finance, Agri, Cyber, Transformers/RAG, AIoT & Big Data Fusion",
        "pill": "APPLIED AI & LLMS", "ch_tag": "CH 12", "ch_prio": "IMP", "body_html": m12_html,
    }))

    # ── MODULE 13: AI Ethics, Challenges & Limitations (1 Page) ────────────────
    m13_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>13.1 Responsible AI Pillars: Fairness, Bias, Transparency (XAI) &amp; Privacy</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Ethical Hazards in Real AI Systems</h3>
      <ul class="pts">
        <li><b>Algorithmic Bias:</b> Skewed historical hiring/medical data leads models to discriminate unfairly unless audited.</li>
        <li><b>Black-Box Opacity:</b> Complex deep models hide decision reasoning unless paired with <b>Explainable AI (XAI)</b>.</li>
        <li><b>Privacy &amp; Security:</b> Training-data memorization, adversarial evasion &amp; deepfake impersonation.</li>
      </ul>
    </div>
    <div class="box box-green" style="margin-bottom:0">
      <h3>Governance, Accountability &amp; Employment</h3>
      <ul class="pts">
        <li><b>Accountability &amp; Human Oversight:</b> Keep <b>Human-in-the-Loop</b> review in medical/judicial verdicts; guard against <b>Automation Bias</b>.</li>
        <li><b>Employment &amp; Society:</b> Routine tasks automate -> requires STEM/AI reskilling for human-AI collaboration.</li>
        <li><b>DPDP Compliance:</b> Enforce consent, anonymization &amp; minimization cleanly.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>13.2 Core Technical Limitations &amp; Risks of Current Narrow AI Systems</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <ul class="pts">
    <li><b>Fundamental Limits:</b> No genuine human common sense, causal empathy, or cross-domain zero-shot adaptability (`Narrow AI`); brittle under unseen distribution shifts, hungry for labelled data &amp; GPU electricity, and prone to overconfident LLM hallucinations if ungrounded.</li>
    <li><b>Balanced Principle:</b> Responsible AI aligns fast pattern compute with transparency, fairness, safety validation, and final human ethical accountability!</li>
  </ul>
</div>"""
    jobs.append(("13. AI Ethics, Fairness & Limits", "M13_Ethics", {
        "out_pdf": os.path.join(TEMP_DIR, "m13.pdf"), "module_label": "MODULE 13 • RESPONSIBLE AI & ETHICS",
        "doc_title": "Module 13: Responsible AI, Bias, XAI, Oversight & Limitations",
        "subtitle": "Algorithmic Fairness, Transparency, Privacy/Security, Employment Impact & AI Risk Bounds",
        "pill": "ETHICS & GOVERNANCE", "ch_tag": "CH 13", "ch_prio": "MIMP", "body_html": m13_html,
    }))

    return jobs
