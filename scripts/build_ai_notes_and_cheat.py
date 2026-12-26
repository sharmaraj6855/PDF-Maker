"""
Master Builder for BPSC TRE 4.0 Artificial Intelligence (15.Artificial_Intelligence/):
Outputs strictly inside f:/PDF Maker/BPSC TRE 4.0/15.Artificial_Intelligence/
  1. AI_Notes.pdf  (Compact ~31 full pages: Page-1 2-Column Clickable Portal TOC +
                    Modules 01-13 [1p each] + Module 14 Exam Prep [CH 14 Master Matrices,
                    CH 15 30 Solved A*/Minimax/CM/Logic Drills, CH 16 Verified PYQs & Refs,
                    CH 17 100 Topic MCQs, CH 18 2 Full Mock Tests [100 Qs + Keys]])
  2. AI_Cheat.pdf  (Strictly 2 full A4 pages Rapid-Revision Cheat Book covering M01-M14 + SVGs)
"""
from __future__ import annotations

import html
import os
import shutil
import sys
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ai_notes_engine import (
    AI_DIR,
    TEMP_DIR,
    _stamp_top_right,
    pbadge as pb,
    pcluster,
    render_batch,
    srcbadge,
)
from ai_question_bank import generate_ai_mcq_suite, generate_ai_numerical_drills
from ai_svgs import (
    svg_agent_and_peas,
    svg_ann_activations_and_cm,
    svg_astar_and_search_tree,
    svg_kr_and_expert_system,
    svg_minimax_alphabeta,
)
from bpsc_notes_standard import (
    CAMBRIA_BLD,
    CAMBRIA_REG,
    TocLink,
    TocModule,
    TocSpec,
    build_portal_toc_pdf,
    splice_portal_and_bookmarks,
)
from build_ai_modules import build_ai_module_jobs

LETTERS = ["A", "B", "C", "D"]


def _find_y(doc: pymupdf.Document, page_1based: int, *needles: str, fallback: float = 0.0) -> float:
    pg = doc[page_1based - 1]
    lowered = [n.lower() for n in needles]
    for blk in pg.get_text("dict").get("blocks", []):
        if blk.get("type") != 0:
            continue
        for ln in blk.get("lines", []):
            y0 = ln["bbox"][1]
            if y0 < 95.0:
                continue
            txt = "".join(s["text"] for s in ln["spans"]).strip().lower()
            if any(n in txt for n in lowered):
                return max(0.0, round(y0 - 16.0, 1))
    return fallback


def _mcq_cards(items: list[tuple], start_q: int = 1, show_expl: bool = True) -> str:
    cards = []
    for offset, q in enumerate(items):
        qn = start_q + offset
        bkt, _, diff, prio, src, stem, opts, ans_i, expl = q
        src_h = f"{srcbadge(src)} " if ("TRE" in src.upper() or "STET" in src.upper() or "AIMA" in src.upper() or "PYQ" in src.upper()) else f"<span style='font-size:6.7pt;color:#475569'>[Practice · {html.escape(diff)}]</span> "
        opt_s = " &nbsp; ".join(f"<b>{LETTERS[k]})</b> {html.escape(str(opts[k]))}" for k in range(4))
        ans_h = (
            f"<div class='mcq-ans'>[OK] {LETTERS[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>— {html.escape(expl)}</span></div>"
        ) if show_expl else ""
        cards.append(
            f"<div class='mcq-card'>"
            f"<div style='margin-bottom:1px'><strong>Q{qn}.</strong> {pb(prio)} {src_h}"
            f"<span style='font-size:6.5pt;color:#0369A1'>({html.escape(bkt)})</span><br>"
            f"{html.escape(stem)}</div>"
            f"<div style='color:#1E293B'>{opt_s}</div>{ans_h}</div>"
        )
    return "".join(cards)


def _exam_prep_jobs() -> list[tuple[str, str, dict]]:
    drills = generate_ai_numerical_drills()
    topic_100, mock1_50, mock2_50 = generate_ai_mcq_suite()
    jobs: list[tuple[str, str, dict]] = []

    # ── CH 14: Master Complexity, Formulas, Pioneers & Exam Traps ─────────────
    ch14_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>14.1 Master AI Reference: Search Complexities, Formulas, Logic &amp; ML Metrics</h2>
    <div class="hdr-badges">{pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Domain</th><th>Critical Rule / Formula</th><th>Optimal / Special Exam Condition</th><th>Priority</th></tr>
    <tr><td><b>Search Complexity</b></td><td>BFS: `O(b^d)` Space | DFS: `O(b*m)` Space | IDDFS: `O(b*d)` Space</td><td>IDDFS = Complete + Optimal (unit) + linear RAM! Bidir = `O(b^(d/2))`</td><td>{pcluster()}</td></tr>
    <tr><td><b>Informed &amp; A*</b></td><td>Greedy: `h(n)` | UCS: `g(n)` | <b>A*: `f(n) = g(n) + h(n)`</b></td><td>Optimal if <b>Admissible `h(n) &lt;= h*(n)`</b>; Graph opt if Consistent</td><td>{pcluster()}</td></tr>
    <tr><td><b>Adversarial Games</b></td><td>Minimax `O(b^m)` -> <b>Alpha-Beta Pruning `O(b^(m/2))`</b></td><td>Cut-off whenever <b>`alpha &gt;= beta`</b> (returns IDENTICAL Minimax move!)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Logic &amp; Expert Sys</b></td><td>Modus Ponens (`P-&gt;Q, P =&gt; Q`), Tollens (`~Q =&gt; ~P`), Resolution (CNF)</td><td>Forward (Data -&gt; Goal, XCON) vs Backward (Goal -&gt; Data, MYCIN)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Confusion Matrix</b></td><td>`Acc=(TP+TN)/N` · `P=TP/(TP+FP)` · `R=TP/(TP+FN)`</td><td><b>F1-Score = `2*P*R/(P+R)`</b>; Single Perceptron fails XOR (needs MLP!)</td><td>{pcluster()}</td></tr>
    <tr><td><b>NLP &amp; Activations</b></td><td>Step `{{0,1}}`, Sigmoid `(0,1)`, Tanh `(-1,1)`, ReLU `max(0,z)`, Softmax</td><td>Stemming chops crude suffixes; Lemmatization yields true dictionary roots</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="grid2">
  <div class="box box-navy" style="margin-bottom:0">
    <h3>14.2 Must-Know AI Pioneers &amp; Landmarks</h3>
    <ul class="pts">
      <li><b>Alan Turing (1950):</b> Turing Test (*Computing Machinery &amp; Intelligence*)</li>
      <li><b>John McCarthy (1956):</b> Coined AI at <b>Dartmouth Conference</b> + LISP</li>
      <li><b>McCulloch-Pitts (1943) &amp; Rosenblatt (1958):</b> Math Neuron &amp; Perceptron</li>
      <li><b>Marvin Minsky &amp; John Searle:</b> Frames KR / Chinese Room Argument</li>
      <li><b>Feigenbaum &amp; Shortliffe:</b> DENDRAL (Chemistry) &amp; MYCIN (Medical ES)</li>
    </ul>
  </div>
  <div class="box box-amber" style="margin-bottom:0">
    <h3>14.3 Top 5 AI Exam Traps to Avoid</h3>
    <ul class="pts">
      <li><b>Trap 1 (`h &gt; h*`):</b> Overestimating `h(n)` violates A* optimality!</li>
      <li><b>Trap 2 (`Alpha-Beta`):</b> Never changes optimal Root value — only prunes useless subtrees.</li>
      <li><b>Trap 3 (`P-&gt;Q` converse):</b> `P-&gt;Q` &amp; `Q` does NOT imply `P` (only `~Q =&gt; ~P`!).</li>
      <li><b>Trap 4 (`Logistic Regression`):</b> Despite its name, it is binary <b>Classification</b> (`Sigmoid`)!</li>
      <li><b>Trap 5 (`Stemming vs Lemma`):</b> `'better' -&gt; 'good'` is Lemmatization; `'studi'` is Stemming!</li>
    </ul>
  </div>
</div>"""
    jobs.append(("14. Master Matrix & Formulas", "CH14_Master", {
        "out_pdf": os.path.join(TEMP_DIR, "ch14.pdf"), "module_label": "MODULE 14 • EXAM PREP — MASTER MATRICES",
        "doc_title": "Chapter 14: Master AI Complexity, Formulas, Pioneers & Traps",
        "subtitle": "Search O(b^d), A* Admissibility, Alpha-Beta, Chaining, Confusion Matrix & Activations",
        "header_short": "BPSC TRE 4.0  |  Artificial Intelligence  |  CH 14: Master Matrix",
        "pill": "HIGH-YIELD REVISION", "ch_tag": "CH 14", "ch_prio": "MIMP", "body_html": ch14_html,
    }))

    # ── CH 15: 30 Solved A*, Minimax, Confusion Matrix, Logic & Match Drills ──
    cards15 = []
    curr_grp = ""
    grp_names = {
        "M02 PEAS": "Group A: Agents, PEAS, Environment Axes & History Drills (Q1–Q5)",
        "M04 Complexity": "Group B: Complexity, A* Traces, Admissibility & Hill Climbing (Q6–Q11)",
        "M06 Minimax": "Group C: Minimax, Alpha-Beta Cutoffs, FOL & Chaining (Q12–Q16)",
        "M09 CM Math": "Group D: Confusion Matrix, Perceptron Math, ReLU & Overfitting (Q17–Q21)",
        "M11 Stem/Lem": "Group E: NLP Pipeline, Statement-Based & Match-Pairs Synthesis (Q22–Q30)",
    }
    for num, mod_tag, prio, prompt, sol in drills:
        if mod_tag in grp_names and mod_tag != curr_grp:
            curr_grp = mod_tag
            cards15.append(f"<div class='grp-bar'>{html.escape(grp_names[mod_tag])}</div>")
        cards15.append(
            f"<div class='num-card'>"
            f"<div style='margin-bottom:1.2px'><strong>Drill {num}.</strong> {pb(prio)} "
            f"<span style='font-size:6.6pt;color:#6D28D9;font-weight:700'>[{html.escape(mod_tag)}]</span><br>"
            f"<b>Prompt:</b> {html.escape(prompt)}</div>"
            f"<div style='color:#0F294A'><b>Solution:</b> {html.escape(sol)}</div></div>"
        )
    ch15_html = f"<div class='num-2col'>{''.join(cards15)}</div>"
    jobs.append(("15. 30 Solved Numerical & Match Drills", "CH15_Drills", {
        "out_pdf": os.path.join(TEMP_DIR, "ch15.pdf"), "module_label": "MODULE 14 • EXAM PREP — 30 SOLVED DRILLS",
        "doc_title": "Chapter 15: 30 Solved A*, Minimax, Confusion Matrix & Logic Drills",
        "subtitle": "Worked Numericals & Statement/Match Drills across Search, Logic, ML Metrics & ANNs",
        "header_short": "BPSC TRE 4.0  |  Artificial Intelligence  |  CH 15: 30 Solved Drills",
        "pill": "30 SOLVED DRILLS", "ch_tag": "CH 15", "ch_prio": "IMP", "body_html": ch15_html,
    }))

    # ── CH 16: Verified PYQs, Revision Checklist & Authoritative Sources ─────
    ch16_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>16.1 Verified Previous-Year Focus Concepts (BPSC TRE / STET / AIMA)</h2>
    <div class="hdr-badges">{pb('PYQ')} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Exam / Reference</th><th>Verified High-Frequency AI Topic Focus</th><th>Exact Winning Formula / Rule</th><th>Priority</th></tr>
    <tr><td><b>BPSC TRE (AI Search)</b></td><td>A* Optimality (`f=g+h`), BFS vs DFS, Hill Climbing &amp; State Space</td><td>Admissible `h(n) &lt;= h*(n)` never overestimates; BFS `O(b^d)` vs DFS `O(b*m)`</td><td>{pcluster()}</td></tr>
    <tr><td><b>BPSC TRE (Logic &amp; ES)</b></td><td>Forward vs Backward Chaining, Knowledge Rep &amp; MYCIN/DENDRAL</td><td>Forward = Data-&gt;Goal; Backward = Goal-&gt;Facts; KB + Inference Engine core</td><td>{pcluster()}</td></tr>
    <tr><td><b>Games &amp; Planning</b></td><td>Minimax vs Alpha-Beta Pruning (`alpha &gt;= beta`) &amp; Zero-Sum</td><td>Pruning preserves identical optimal root move while cutting `O(b^m) -&gt; O(b^(m/2))`</td><td>{pcluster()}</td></tr>
    <tr><td><b>ML, ANN &amp; NLP Basics</b></td><td>Confusion Matrix (`Precision/Recall/F1`), Perceptron/MLP XOR, NLP</td><td>`F1 = 2PR/(P+R)`; XOR needs hidden MLP; Lemma yields dictionary root</td><td>{pcluster()}</td></tr>
  </table>
  <div class="tip-box"><b>Zero-Fabrication Notice:</b> Recurring exam patterns reflect authentic topics in `Master_Syllabus.pdf` &amp; `BPSC_TRE_4.0_Strategy.pdf`. Technical foundations follow Russell &amp; Norvig (*AIMA*), Stanford CS221, and Scikit-learn/TensorFlow docs; chapter &amp; mock questions labeled `[Practice]` are original exam-pattern drills.</div>
</div>

<div class="grid2">
  <div class="box box-green" style="margin-bottom:0">
    <h3>16.2 Last-Minute 10-Point Exam Checklist</h3>
    <ol class="pts">
      <li><b>1956 Dartmouth (McCarthy)</b> | Turing Test (1950) | Chinese Room (Searle 1980).</li>
      <li><b>PEAS:</b> Performance, Environment, Actuators, Sensors; 5 Agent types.</li>
      <li><b>Search:</b> BFS Queue (`O(b^d)`), DFS Stack (`O(b*m)`), IDDFS (`O(b*d)`), UCS (`g(n)`).</li>
      <li><b>A*:</b> `f(n)=g(n)+h(n)`; Admissible `h &lt;= h*`; Greedy (`h`), Simulated Annealing escapes peaks.</li>
      <li><b>Games:</b> Minimax two-player zero-sum; Alpha-Beta prunes when `alpha &gt;= beta`.</li>
      <li><b>Logic &amp; KR:</b> FOL `ForAll/Exists`, Modus Ponens/Tollens, Resolution CNF, Semantic Nets, Frames, Scripts.</li>
      <li><b>Expert Sys:</b> KB + Inference Engine + Working Memory + Explanation; MYCIN/DENDRAL/XCON.</li>
      <li><b>ML &amp; Metrics:</b> Supervised/Unsup/RL; `Acc`, `Precision`, `Recall`, `F1 = 2PR/(P+R)`, Overfit.</li>
      <li><b>ANN &amp; DL:</b> `z = sum(wi*xi)+b`, Sigmoid `(0,1)`, Tanh `(-1,1)`, ReLU `max(0,z)`, Softmax; Backprop; CNN/RNN.</li>
      <li><b>NLP &amp; Ethics:</b> NLU vs NLG, 6 Levels, Token/Stop/Stem vs Lemma, NER/POS; Fairness + XAI + Oversight.</li>
    </ol>
  </div>
  <div class="box box-blue" style="margin-bottom:0">
    <h3>16.3 Authoritative Academic &amp; Technical References</h3>
    <ul class="pts">
      <li><b>Russell &amp; Norvig — AI: A Modern Approach (AIMA):</b> aima.cs.berkeley.edu</li>
      <li><b>Stanford CS221 Artificial Intelligence Notes:</b> stanford-cs221.github.io</li>
      <li><b>MIT OpenCourseWare AI (6.034 Patrick Winston):</b> ocw.mit.edu</li>
      <li><b>Scikit-learn Official User Guide (Metrics &amp; ML):</b> scikit-learn.org</li>
      <li><b>TensorFlow &amp; Keras Official Guides (ANN/CNN/RNN):</b> tensorflow.org</li>
      <li><b>GeeksforGeeks AI, ML &amp; NLP Tutorials:</b> geeksforgeeks.org/artificial-intelligence</li>
      <li><b>TutorialsPoint, Programiz &amp; W3Schools ML Notes:</b> tutorialspoint.com</li>
      <li><b>Official BPSC &amp; Bihar STET Computer Science Syllabus:</b> bpsc.bihar.gov.in</li>
    </ul>
  </div>
</div>"""
    jobs.append(("16. Verified PYQs & References", "CH16_PYQ_Refs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch16.pdf"), "module_label": "MODULE 14 • EXAM PREP — PYQ & REFERENCES",
        "doc_title": "Chapter 16: Verified PYQ Focus, Revision Checklist & References",
        "subtitle": "BPSC TRE/STET Alignment, 10-Point Exam Checklist & Russell-Norvig / Stanford Sources",
        "header_short": "BPSC TRE 4.0  |  Artificial Intelligence  |  CH 16: PYQs & References",
        "pill": "PYQ VERIFIED • REFS", "ch_tag": "CH 16", "ch_prio": "PYQ", "body_html": ch16_html,
    }))

    # ── CH 17: 100 Unique Topic-Wise Solved MCQs ───────────────────────────────
    sec_blocks = []
    curr_mod_tag = ""
    mod_titles = {
        "M01": "M01: Introduction to AI, Pioneers, Turing Test & AI Domains",
        "M02": "M02: Intelligent Agents, PEAS & Environment Classifications",
        "M03": "M03: State Space Search, Production Systems, CSP & AND-OR Graphs",
        "M04": "M04: Uninformed Search (BFS, DFS, DLS, IDDFS, UCS, Bidirectional)",
        "M05": "M05: Informed Search (A*, Admissibility, Hill Climbing, Simulated Annealing, AO*)",
        "M06": "M06: Game Playing, Zero-Sum Minimax & Alpha-Beta Pruning",
        "M07": "M07: Knowledge Representation, FOL, Resolution & Semantic Nets/Frames",
        "M08": "M08: Expert Systems Architecture, MYCIN, DENDRAL & Chaining",
        "M09": "M09: Machine Learning Fundamentals, Algorithms & Confusion Matrix Metrics",
        "M10": "M10: Artificial Neural Networks, Perceptron, Backprop, Activations & CNN/RNN",
        "M11": "M11: Natural Language Processing (NLU/NLG, Stem/Lemma, POS/NER)",
        "M12": "M12: Sector AI Applications, Computer Vision, GenAI & LLMs",
        "M13": "M13: Responsible AI Ethics, Fairness, XAI & Technical Limitations",
    }
    buf = []
    q_counter = 1
    for q in topic_100:
        mtag = q[1]
        if mtag != curr_mod_tag:
            if buf:
                sec_blocks.append(f"<div class='grp-bar'>{html.escape(mod_titles.get(curr_mod_tag, curr_mod_tag))}</div><div class='mcq-2col'>" + _mcq_cards(buf, q_counter - len(buf), True) + "</div>")
                buf = []
            curr_mod_tag = mtag
        buf.append(q)
        q_counter += 1
    if buf:
        sec_blocks.append(f"<div class='grp-bar'>{html.escape(mod_titles.get(curr_mod_tag, curr_mod_tag))}</div><div class='mcq-2col'>" + _mcq_cards(buf, q_counter - len(buf), True) + "</div>")
    ch17_html = (
        "<style>.mcq-card{padding:2.9px 5.8px;margin-bottom:2.7px;font-size:7.3pt;line-height:1.17}.mcq-ans{font-size:7.05pt}</style>"
        f"{''.join(sec_blocks)}"
    )
    jobs.append(("17. 100 Topic-Wise MCQs", "CH17_MCQs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch17.pdf"), "module_label": "MODULE 14 • EXAM PREP — 100 TOPIC MCQS",
        "doc_title": "Chapter 17: 100 Topic-Wise Solved MCQs (Easy · Mod · Hard)",
        "subtitle": "Complete 100-Question Question Bank covering Modules 01–13 with Explanations",
        "header_short": "BPSC TRE 4.0  |  Artificial Intelligence  |  CH 17: 100 Topic MCQs",
        "pill": "100 SOLVED MCQS", "ch_tag": "CH 17", "ch_prio": "MIMP", "body_html": ch17_html,
    }))

    # ── CH 18: 2 Full-Length Mock Tests (50 Qs each = 100 Exam MCQs) ───────────
    def _mock_page(mock_items: list[tuple], title: str) -> str:
        cards = _mcq_cards(mock_items, start_q=1, show_expl=False)
        ans_cells = []
        for idx, q in enumerate(mock_items, 1):
            ans_i = q[7]
            ans_txt = str(q[6][ans_i]).replace("`", "")
            if len(ans_txt) > 25:
                ans_txt = ans_txt[:25].rsplit(" ", 1)[0] + "..."
            ans_cells.append(f"<div class='ans-cell'>Q{idx}: {LETTERS[ans_i]} ({html.escape(ans_txt)})</div>")
        return (
            f"<div class='grp-bar'>{html.escape(title)}</div>"
            f"<div class='mcq-2col'>{cards}</div>"
            f"<div class='grp-bar' style='margin-top:6px'>Answer Key — {html.escape(title)}</div>"
            f"<div class='ans-grid'>{''.join(ans_cells)}</div>"
        )

    ch18_html = (
        _mock_page(mock1_50, "Mock Test 01 (50 Exam-Level Questions — Full AI Syllabus)")
        + "<div style='page-break-before:always'></div>"
        + _mock_page(mock2_50, "Mock Test 02 (50 Exam-Level Questions — Full AI Syllabus)")
    )
    jobs.append(("18. 2 Full Mock Tests (100 Qs)", "CH18_Mocks", {
        "out_pdf": os.path.join(TEMP_DIR, "ch18.pdf"), "module_label": "MODULE 14 • EXAM PREP — 2 MOCK TESTS",
        "doc_title": "Chapter 18: 2 Full-Length Mock Tests (100 Qs + Keys)",
        "subtitle": "Two 50-Question Timed Simulated Papers + Balanced 5-Column Answer Keys",
        "header_short": "BPSC TRE 4.0  |  Artificial Intelligence  |  CH 18: Mock Tests & Keys",
        "pill": "2 x 50 MOCK TESTS", "ch_tag": "CH 18", "ch_prio": "MIMP", "body_html": ch18_html,
    }))
    return jobs


def _build_cheat_pdf(out_cheat_pdf: str) -> None:
    """Render strictly 2 full A4 pages Rapid Revision Cheat Sheet covering M01-M14 + SVGs + Top MCQs."""
    cheat_css_override = """
    <style>
      body { font-size: 7.05pt; line-height: 1.13; }
      .banner { padding: 4.5px 10px; margin-bottom: 3px; }
      .banner h1 { font-size: 12.2pt; }
      .banner p { font-size: 6.95pt; }
      .sec-card { padding: 2.6px 5.4px; margin-bottom: 2.6px; }
      .sec-hdr h2 { font-size: 8.25pt; }
      table { font-size: 6.35pt; margin: 1.3px 0; }
      th, td { padding: 1.2px 2.7px; }
      ul.pts { margin: 0.8px 0 1.1px 12px; }
      ul.pts li { margin-bottom: 0.55px; }
      .grid2 { gap: 3.8px; margin-bottom: 2.6px; }
      .box { padding: 2.6px 4.6px; margin-bottom: 2px; }
      .box h3 { font-size: 7.55pt; margin-bottom: 1px; }
      .svg-box { padding: 1px; margin: 1.1px 0; }
      .mcq-card { padding: 2.0px 4.5px; margin-bottom: 2.1px; font-size: 6.4pt; line-height: 1.11; }
      .mcq-ans { font-size: 6.25pt; }
    </style>"""

    p1_html = f"""{cheat_css_override}
<div class="grid2">
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M01 &amp; M02: AI Pioneers, Types, Agents &amp; PEAS</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>1956 Dartmouth (McCarthy):</b> Coined AI + LISP; <b>Turing (1950):</b> Imitation Game; <b>Searle (1980):</b> Chinese Room (Weak vs Strong).</li>
      <li><b>ANI</b> (Narrow today) · <b>AGI</b> (Human-level) · <b>ASI</b> | <b>Traditional:</b> Rules+Data -&gt; Ans vs <b>ML:</b> Data+Ans -&gt; Model.</li>
      <li><b>PEAS:</b> Perf, Env, Actuators, Sensors | <b>5 Agents:</b> Simple Reflex, Model-Based, Goal-Based, Utility-Based, Learning (Critic).</li>
      <li><b>Env Axes:</b> Obs, Det/Stoch, Ep/Seq, Stat/Dyn, Disc/Cont, Single/Multi.</li>
    </ul>
  </div>
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M03 &amp; M04: State Space &amp; Blind Search Complexity</h2>{pb('MIMP')}</div>
    <table>
      <tr><th>Search</th><th>Comp?</th><th>Opt?</th><th>Time / Space</th></tr>
      <tr><td><b>BFS</b> (Queue)</td><td>YES</td><td>YES(1)</td><td>`O(b^d)` / <b>`O(b^d)`</b></td></tr>
      <tr><td><b>DFS</b> (Stack)</td><td>NO</td><td>NO</td><td>`O(b^m)` / <b>`O(b*m)`</b></td></tr>
      <tr><td><b>IDDFS</b> (DLS)</td><td><b>YES</b></td><td><b>YES(1)</b></td><td>`O(b^d)` / <b>`O(b*d)`</b></td></tr>
      <tr><td><b>UCS</b> (`g(n)`)</td><td>YES</td><td><b>YES(+)</b></td><td>Bidir: `O(b^(d/2))`</td></tr>
    </table>
    <ul class="pts">
      <li><b>5-Tuple + AND-OR:</b> Init, Act, Trans, Goal, Cost; AND sums children, OR takes min.</li>
    </ul>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr"><h2>M05: A* Search (`f = g + h`), Admissibility, Hill Climbing &amp; AO*</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_astar_and_search_tree()}</div>
  <ul class="pts">
    <li><b>Informed vs Hill Climb:</b> Greedy `f=h` (fast, suboptimal) | <b>A*:</b> Opt if `h(n) &lt;= h*(n)` (Admissible) &amp; Graph Consistent (`h(u)&lt;=c+h(v)`) | <b>Hill Climb:</b> Local Maxima/Plateaus/Ridges (fixed via <b>Simulated Annealing</b> `exp(-DeltaE/T)`) | <b>AO*</b> solves AND-OR graphs.</li>
  </ul>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>M06 &amp; M08: Game Trees (Alpha-Beta) &amp; Expert System Architecture</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_minimax_alphabeta()}</div>
  <div class="grid2" style="margin-bottom:0">
    <div class="box box-teal" style="margin-bottom:0">
      <h3>M07: Logic, KR &amp; Chaining</h3>
      <ul class="pts">
        <li><b>FOL:</b> `ForAll(x)`, `Exists(x)`, `P-&gt;Q == ~P v Q`, Modus Ponens/Tollens, CNF Resolution.</li>
        <li><b>Chaining:</b> Forward (Data-&gt;Goal, XCON) vs Backward (Goal-&gt;Facts, MYCIN).</li>
        <li><b>KR Forms:</b> Semantic Nets, Frames (Slots/Fillers), Scripts (Scenes), KGs.</li>
      </ul>
    </div>
    <div class="box box-navy" style="margin-bottom:0">
      <h3>M08: Expert Systems (MYCIN / DENDRAL)</h3>
      <ul class="pts">
        <li><b>Core:</b> Knowledge Base + Inference Engine + Working Memory + Explanation (`HOW/WHY`).</li>
        <li><b>Cases:</b> MYCIN (Blood Med, Backward + CF) | DENDRAL (Chem Mass-Spec).</li>
      </ul>
    </div>
  </div>
</div>"""

    p2_html = f"""{cheat_css_override}
<div class="sec-card">
  <div class="sec-hdr"><h2>M09 &amp; M10: Neural Networks, Activations &amp; Confusion Matrix Formulas</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_ann_activations_and_cm()}</div>
  <table>
    <tr><th>ML / DL Concept</th><th>Key Rule / Algorithm</th><th>Exact Exam Formula / Distinction</th><th>Priority</th></tr>
    <tr><td><b>ML Types &amp; Algos</b></td><td>Sup (KNN, SVM, Trees, NB, LogReg) · Unsup (K-Means) · RL</td><td><b>Logistic Reg</b> = Binary Classif (`Sigmoid`)! Overfit = High train / Low test</td><td>{pcluster()}</td></tr>
    <tr><td><b>Eval Metrics</b></td><td>Confusion Matrix: `TP, FP, FN, TN`</td><td>`Acc=(TP+TN)/N` · `P=TP/(TP+FP)` · `R=TP/(TP+FN)` · <b>`F1=2PR/(P+R)`</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>ANN vs DL</b></td><td>McCulloch-Pitts -&gt; Perceptron (no XOR) -&gt; MLP (Backprop)</td><td>`z=sum(wi*xi)+b`; <b>CNN</b> = Images (`Conv+Pool`); <b>RNN/LSTM</b> = Sequences</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="grid2">
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M11: NLP, NLU vs NLG &amp; Text Pipeline</h2>{pb('IMP')}</div>
    <ul class="pts">
      <li><b>NLP = NLU + NLG:</b> Lexical/Morphological -&gt; Syntactic (Parse) -&gt; Semantic (Meaning) -&gt; Discourse (Pronouns) -&gt; Pragmatic (Intent).</li>
      <li><b>Preprocessing:</b> Tokenize -&gt; Stop-words -&gt; <b>Stemming</b> (crude `'studi'`) vs <b>Lemmatization</b> (dictionary `'study'`, `'better'-&gt;'good'`).</li>
      <li><b>Tasks:</b> POS Tagging, NER, Sentiment, Translation (BHASHINI), Chatbots.</li>
    </ul>
  </div>
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M12 &amp; M13: Applied AI, LLMs &amp; Ethics</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>Sectors:</b> Healthcare MRI CV, Banking fraud, Agri leaf scan, Education adaptive tests, Cyber SOC anomalies.</li>
      <li><b>GenAI &amp; LLMs:</b> Transformer Self-Attention (`RAG` stops hallucinations) + AIoT + Big Data.</li>
      <li><b>Responsible AI:</b> Fairness/Debiasing, <b>Explainability (XAI)</b>, Privacy, Human-in-the-Loop Oversight (avoid Automation Bias!).</li>
    </ul>
  </div>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>Top 6 High-Yield Verified Concept &amp; Numerical Exam MCQs</h2>{pb('PYQ')}</div>
  <div class="mcq-2col">
    <div class="mcq-card"><b>Q1.</b> {pb('MIMP')} {srcbadge('BPSC TRE PYQ')} A* search (`f=g+h`) is Optimal in Tree Search when heuristic `h(n)` satisfies:<br>A) `h(n) &gt; h*(n)` &nbsp; <b>B) `0 &lt;= h(n) &lt;= h*(n)` (Admissible)</b> &nbsp; C) `h=inf` &nbsp; D) `g=0`<div class="mcq-ans">[OK] B) Never overestimates remaining true goal cost `h*(n)`.</div></div>
    <div class="mcq-card"><b>Q2.</b> {pb('MIMP')} {srcbadge('Search Space')} Linear-space `O(b*d)` search guaranteeing completeness &amp; optimality (unit cost)?<br>A) BFS (`O(b^d)`) &nbsp; B) Unbounded DFS &nbsp; <b>C) IDDFS</b> &nbsp; D) Hill Climb<div class="mcq-ans">[OK] C) IDDFS merges DFS linear RAM with BFS shortest-hop guarantee.</div></div>
    <div class="mcq-card"><b>Q3.</b> {pb('MIMP')} {srcbadge('Games & Logic')} Alpha-Beta cutoff condition AND MYCIN expert system chaining direction?<br><b>A) `alpha &gt;= beta` &amp; Backward Chaining</b> &nbsp; B) `alpha &lt; beta` &amp; Forward &nbsp; C) `b=0` &nbsp; D) None<div class="mcq-ans">[OK] A) Pruning at `alpha &gt;= beta` preserves Minimax output; MYCIN uses Goal-driven Backward Chaining.</div></div>
    <div class="mcq-card"><b>Q4.</b> {pb('MIMP')} {srcbadge('ML Metrics')} Confusion Matrix `TP=40, FP=10, FN=10, TN=40`. Compute `Precision` &amp; `F1-Score`:<br><b>A) `P = 0.80, F1 = 0.80`</b> &nbsp; B) `P=0.50, F1=0.40` &nbsp; C) `P=1.0` &nbsp; D) `F1=0.20`<div class="mcq-ans">[OK] A) `P = 40/50 = 0.80`, `R = 40/50 = 0.80`, `F1 = 2*0.8*0.8/1.6 = 0.80`.</div></div>
    <div class="mcq-card"><b>Q5.</b> {pb('MIMP')} {srcbadge('Neural Nets')} Why fails Single-Layer Perceptron on XOR, &amp; what output range has ReLU?<br><b>A) Not linearly separable (needs MLP) &amp; `[0, inf)`</b> &nbsp; B) `(-1,1)` &nbsp; C) Only `(0,1)` &nbsp; D) Never fails<div class="mcq-ans">[OK] A) MLP hidden non-linear layer (`ReLU(z) = max(0,z)`) solves non-linear boundaries.</div></div>
    <div class="mcq-card"><b>Q6.</b> {pb('IMP')} {srcbadge('NLP & Ethics')} Lemmatization of `'better'` &amp; which rule turns `P-&gt;Q, ~Q` into `~P`?<br><b>A) `'good'` &amp; Modus Tollens</b> &nbsp; B) `'bet'` &amp; Ponens &nbsp; C) `'bad'` &amp; K-Means &nbsp; D) Tokenize<div class="mcq-ans">[OK] A) Lemmatization returns valid lemma `'good'`; contrapositive deduction = Modus Tollens.</div></div>
  </div>
</div>"""

    c_p1 = os.path.join(TEMP_DIR, "cheat_p1.pdf")
    c_p2 = os.path.join(TEMP_DIR, "cheat_p2.pdf")
    hdr = "BPSC TRE 4.0  |  Artificial Intelligence — Rapid Revision Cheat Book"
    render_batch([
        {
            "out_pdf": c_p1, "module_label": "RAPID REVISION CHEAT BOOK • PART 1 (M01–M08)",
            "doc_title": "Artificial Intelligence — 2-Page Master Cheat Sheet",
            "subtitle": "Pioneers, Agents/PEAS, BFS/DFS/IDDFS/UCS, A* Trace SVG, Minimax/Alpha-Beta SVG, FOL & MYCIN",
            "pill": "PAGE 1 OF 2 • QUICK REV", "ch_tag": "CH 01", "ch_prio": "MIMP",
            "header_short": hdr, "body_html": p1_html,
        },
        {
            "out_pdf": c_p2, "module_label": "RAPID REVISION CHEAT BOOK • PART 2 (M09–M14 & PYQs)",
            "doc_title": "ML Metrics, Neural Nets, NLP, GenAI, Ethics & Top MCQs",
            "subtitle": "KNN/SVM/K-Means, Confusion Matrix F1, Perceptron/Activations SVG, Stem vs Lemma & Verified MCQs",
            "pill": "PAGE 2 OF 2 • QUICK REV", "ch_tag": "CH 02", "ch_prio": "MIMP",
            "header_short": hdr, "body_html": p2_html,
        },
    ], max_workers=2)

    merged = pymupdf.open()
    for path in (c_p1, c_p2):
        with pymupdf.open(path) as d:
            assert len(d) == 1, f"Cheat page {path} overflowed to {len(d)} pages!"
            merged.insert_pdf(d)

    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    for pi, pg in enumerate(merged, 1):
        r = pg.rect
        if pi > 1:
            sh = pg.new_shape()
            sh.draw_rect(pymupdf.Rect(30.0, 2.0, 424.0, 25.0))
            sh.finish(fill=(1.0, 1.0, 1.0), color=None)
            sh.commit(overlay=True)
            pg.draw_line((32, 26), (r.width - 32, 26), color=(0.82, 0.86, 0.92), width=0.6)
            tw_h = pymupdf.TextWriter(r)
            tw_h.append((32, 19.5), hdr[:85], font=f_reg, fontsize=7.6)
            tw_h.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)
        _stamp_top_right(pg, f_bld, f"CH 0{pi}", "MIMP")
        sh_bot = pg.new_shape()
        sh_bot.draw_rect(pymupdf.Rect(420.0, r.height - 25.0, r.width - 28.0, r.height - 4.0))
        sh_bot.finish(fill=(1.0, 1.0, 1.0), color=None)
        sh_bot.commit(overlay=True)
        p_str = f"Page {pi} of 2"
        pw = f_bld.text_length(p_str, fontsize=7.8)
        tw_p = pymupdf.TextWriter(r)
        tw_p.append((r.width - 32 - pw, r.height - 14), p_str, font=f_bld, fontsize=7.8)
        tw_p.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)

    merged.set_toc([
        [1, "Part 1: Foundations, Agents, Search (BFS/A*), Minimax, KR & Expert Systems", 1],
        [1, "Part 2: ML Metrics, Neural Nets, Activations, NLP, GenAI, Ethics & Top MCQs", 2],
    ])
    tmp_c = out_cheat_pdf + ".tmp.pdf"
    merged.save(tmp_c, garbage=4, deflate=True)
    merged.close()
    os.replace(tmp_c, out_cheat_pdf)


def main() -> None:
    os.makedirs(AI_DIR, exist_ok=True)
    if os.path.exists(TEMP_DIR):
        shutil.rmtree(TEMP_DIR, ignore_errors=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    mod_jobs = build_ai_module_jobs()
    prep_jobs = _exam_prep_jobs()
    all_specs = mod_jobs + prep_jobs
    render_res = render_batch([j[2] for j in all_specs], max_workers=4)

    part_pages: list[tuple[str, str, str, int, int]] = []
    merged_body = pymupdf.open()
    merged_body.new_page()  # Reserve index 0 for Page-1 Clickable Portal
    for (toc_title, key, spec_dict), (pdf_path, npg) in zip(all_specs, render_res):
        if key.startswith("M") and int(key[1:3]) <= 13 and npg != 1:
            raise RuntimeError(f"Module {key} rendered to {npg} pages instead of 1 page!")
        start_page_1based = 1 + len(merged_body)
        with pymupdf.open(pdf_path) as d:
            merged_body.insert_pdf(d)
        part_pages.append((toc_title, key, spec_dict["out_pdf"], start_page_1based, npg))

    body_tmp = os.path.join(TEMP_DIR, "ai_body_tmp.pdf")
    merged_body.save(body_tmp, garbage=4, deflate=True)
    merged_body.close()

    total_pages = 1 + sum(x[4] for x in part_pages)
    bdoc = pymupdf.open(body_tmp)

    def b_y(p_final: int, *needles: str, fallback: float = 0.0) -> float:
        return _find_y(bdoc, p_final, *needles, fallback=fallback)

    p_map = {x[1]: x[3] for x in part_pages}

    left_mods = [
        TocModule("01. Intro to AI & Pioneers", "1p", [
            TocLink("Dartmouth 1956, Turing Test, Chinese Room", p_map["M01_IntroAI"], 0.0),
        ], "left"),
        TocModule("02. Intelligent Agents & PEAS", "1p", [
            TocLink("Rationality, PEAS & 6 Environment Axes", p_map["M02_Agents"], 0.0),
            TocLink("5 Agent Types (Reflex to Learning)", p_map["M02_Agents"], b_y(p_map["M02_Agents"], "2.2 five types"), True),
        ], "left"),
        TocModule("03. State Space & CSP Search", "1p", [
            TocLink("5-Tuple, Complexity & AND-OR Reduction", p_map["M03_StateSpace"], 0.0),
        ], "left"),
        TocModule("04. Uninformed Search", "1p", [
            TocLink("BFS, DFS, DLS, IDDFS, UCS & Bidir Table", p_map["M04_Uninformed"], 0.0),
            TocLink("Search Pseudocode & IDDFS Stack Math", p_map["M04_Uninformed"], b_y(p_map["M04_Uninformed"], "4.2 pseudocode"), True),
        ], "left"),
        TocModule("05. Informed Search & A*", "1p", [
            TocLink("A* f=g+h Graph, Admissibility & Consistency", p_map["M05_Informed"], 0.0),
            TocLink("Hill Climb, Simulated Annealing & AO*", p_map["M05_Informed"], b_y(p_map["M05_Informed"], "5.2 hill"), True),
        ], "left"),
        TocModule("06. Adversarial Games (Minimax)", "1p", [
            TocLink("Zero-Sum Minimax & Alpha-Beta Cutoffs", p_map["M06_Games"], 0.0),
        ], "left"),
        TocModule("07. Knowledge Rep & FOL Logic", "1p", [
            TocLink("FOL Quantifiers, Resolution & Chaining", p_map["M07_KR"], 0.0),
            TocLink("Semantic Nets, Frames, Scripts & KGs", p_map["M07_KR"], b_y(p_map["M07_KR"], "7.2 semantic"), True),
        ], "left"),
    ]
    right_mods = [
        TocModule("08. Expert Systems", "1p", [
            TocLink("Architecture, MYCIN, DENDRAL & XCON", p_map["M08_ExpertSys"], 0.0),
        ], "right"),
        TocModule("09. Machine Learning Fundamentals", "1p", [
            TocLink("Sup/Unsup/RL, KNN, SVM, Trees & Naive Bayes", p_map["M09_ML"], 0.0),
            TocLink("Confusion Matrix: Prec, Recall & F1", p_map["M09_ML"], b_y(p_map["M09_ML"], "9.2 evaluation"), True),
        ], "right"),
        TocModule("10. Neural Nets & Deep Learning", "1p", [
            TocLink("Perceptron, MLP & Confusion Matrix SVG", p_map["M10_ANN"], 0.0),
            TocLink("Step/Sigmoid/Tanh/ReLU/Softmax, CNN/RNN", p_map["M10_ANN"], b_y(p_map["M10_ANN"], "10.2 activation"), True),
        ], "right"),
        TocModule("11. Natural Language Processing", "1p", [
            TocLink("NLU/NLG, 6 Levels, Stem vs Lemma & POS/NER", p_map["M11_NLP"], 0.0),
        ], "right"),
        TocModule("12. AI Apps & GenAI (LLMs)", "1p", [
            TocLink("Vision, Speech, Transformers, RAG & AIoT", p_map["M12_Apps"], 0.0),
        ], "right"),
        TocModule("13. AI Ethics & Limitations", "1p", [
            TocLink("Bias, Fairness, XAI, Oversight & Risks", p_map["M13_Ethics"], 0.0),
        ], "right"),
        TocModule("14. Exam Prep & 200-MCQ Suite", f"{total_pages - p_map['CH14_Master'] + 1}p", [
            TocLink("CH 14: Master Complexity Matrix & Traps", p_map["CH14_Master"], 0.0),
            TocLink("CH 15: 30 Solved A*/Minimax/CM Drills", p_map["CH15_Drills"], 0.0),
            TocLink("CH 16: Verified PYQs, Checklist & Refs", p_map["CH16_PYQ_Refs"], 0.0),
            TocLink("CH 17: 100 Topic-Wise Solved MCQs", p_map["CH17_MCQs"], 0.0),
            TocLink("CH 18: 2 Full Mock Tests (100 Qs + Keys)", p_map["CH18_Mocks"], 0.0),
        ], "right"),
    ]

    spec = TocSpec(
        subject_tag="SUBJECT PRIORITY #15  •  ARTIFICIAL INTELLIGENCE",
        priority_label="TIER 3 • 2/80 Qs TRE & STET",
        doc_title="BPSC TRE 4.0 — Artificial Intelligence Complete Study Material",
        subtitle="Agents/PEAS, BFS/DFS/A* Search, Minimax/Alpha-Beta, Logic/MYCIN, ML Metrics, ANN, NLP & Ethics",
        summary_title="VERIFIED SYLLABUS SCOPE & COMPLETE EXAM ROADMAP",
        summary_body=(
            "Covers all 14 AI Modules: Pioneers/Turing Test, PEAS & Agents, BFS/DFS/IDDFS/UCS, A* f=g+h "
            "numericals & Admissibility, Minimax & Alpha-Beta cutoffs, FOL/Resolution/Frames, MYCIN/DENDRAL, ML "
            "(Precision/Recall/F1), Perceptron/Activations/CNN/RNN, NLP Stem/Lemma, GenAI & Ethics + 200 MCQs."
        ),
        footer_subject="Artificial Intelligence",
        left_modules=left_mods,
        right_modules=right_mods,
        card_font_pt=6.85,
        compact=True,
    )

    toc_pdf = os.path.join(TEMP_DIR, "ai_portal_toc.pdf")
    build_portal_toc_pdf(spec, total_pages=total_pages, out_toc_pdf=toc_pdf, top_right_tag="CH 01 • MIMP")

    bookmarks: list[list] = [[1, "Syllabus Portal & Clickable Navigation", 1]]
    for title, key, _, p_start, _ in part_pages:
        bookmarks.append([1, title, p_start])
    for mod in left_mods + right_mods:
        for lk in mod.links:
            if lk.is_subtopic:
                bookmarks.append([2, lk.label, lk.page_1based])

    bdoc.close()

    out_notes = os.path.join(AI_DIR, "AI_Notes.pdf")
    stats = splice_portal_and_bookmarks(body_tmp, toc_pdf, bookmarks, out_pdf=out_notes)

    out_cheat = os.path.join(AI_DIR, "AI_Cheat.pdf")
    _build_cheat_pdf(out_cheat)

    shutil.rmtree(TEMP_DIR, ignore_errors=True)
    print(f"DONE AI_Notes -> {out_notes}: {stats}")
    with pymupdf.open(out_cheat) as cd:
        print(f"DONE AI_Cheat -> {out_cheat}: pages={len(cd)}, toc={len(cd.get_toc())}")


if __name__ == "__main__":
    main()
