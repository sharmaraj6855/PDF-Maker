"""
Master Builder for BPSC TRE 4.0 Software Engineering (9.Software_Engineering/):
Outputs strictly inside f:/PDF Maker/BPSC TRE 4.0/9.Software_Engineering/
  1. SE_Notes.pdf  (~27-29 crisp full pages: Page-1 2-Column Clickable Portal TOC +
                    Modules 01-12 [1p each] + Master Formulas & Comparisons +
                    54 Solved Numericals + Verified PYQs & Refs + 100 Topic MCQs +
                    2 Full Mock Tests [100 Qs + Keys])
  2. SE_Cheat.pdf  (Strictly 2 full A4 pages Rapid-Revision Cheat Book Covering M1-12 + SVGs)
"""
from __future__ import annotations

import html
import os
import shutil
import sys
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_notes_standard import (
    CAMBRIA_BLD,
    CAMBRIA_REG,
    TocLink,
    TocModule,
    TocSpec,
    build_portal_toc_pdf,
    splice_portal_and_bookmarks,
)
from build_se_modules import build_se_module_jobs
from se_notes_engine import (
    SE_DIR,
    TEMP_DIR,
    _stamp_top_right,
    pbadge as pb,
    pcluster,
    render_batch,
    srcbadge,
)
from se_question_bank import generate_se_mcq_suite, generate_se_solved_numericals
from se_svgs import (
    svg_dfd_and_cohesion_coupling,
    svg_pert_cpm_and_cmm,
    svg_scrum_and_devops,
    svg_sdlc_waterfall_and_spiral,
    svg_testing_and_cfg,
    svg_uml_class_usecase,
)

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
        src_h = f"{srcbadge(src)} " if "PYQ" in src.upper() else f"<span style='font-size:6.8pt;color:#475569'>[Practice · {html.escape(diff)}]</span> "
        opt_s = " &nbsp; ".join(f"<b>{LETTERS[k]})</b> {html.escape(str(opts[k]))}" for k in range(4))
        ans_h = (
            f"<div class='mcq-ans'>[OK] {LETTERS[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>— {html.escape(expl)}</span></div>"
        ) if show_expl else ""
        cards.append(
            f"<div class='mcq-card'>"
            f"<div style='margin-bottom:1.2px'><strong>Q{qn}.</strong> {pb(prio)} {src_h}"
            f"<span style='font-size:6.7pt;color:#0369A1'>({html.escape(bkt)})</span><br>"
            f"{html.escape(stem)}</div>"
            f"<div style='color:#1E293B'>{opt_s}</div>{ans_h}</div>"
        )
    return "".join(cards)


def _handbook_and_qb_jobs() -> list[tuple[str, str, dict]]:
    jobs: list[tuple[str, str, dict]] = []

    # 13. Master Formula Sheet & Key Comparisons (1 full page)
    s13_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>13.1 Master Software Engineering Formula &amp; Metric Sheet</h2> {pb('MIMP')}</div>
      <table style='font-size:7.45pt'>
        <tr><th>SE Metric / Topic</th><th>Exact Exam Formula</th><th>Priority</th><th>Critical Trap / Condition</th></tr>
        <tr><td><strong>Cyclomatic Complexity</strong></td><td>`V(G) = E - N + 2P = Predicate + 1 = Regions`</td><td>{pcluster()}</td><td>Keep `P` for multiple disconnected modules!</td></tr>
        <tr><td><strong>Function Point (FP)</strong></td><td>`VAF = 0.65 + (0.01 x TDI)` · `FP = UFP x VAF`</td><td>{pcluster()}</td><td>`TDI in [0..70]` gives `VAF in [0.65..1.35]`</td></tr>
        <tr><td><strong>Basic COCOMO</strong></td><td>`E = a_b(KLOC)^b_b` [PM] · `D = c_b(E)^d_b` [m] · `Staff = E/D`</td><td>{pcluster()}</td><td>`a_b`: `2.4 / 3.0 / 3.6`; `c_b = 2.5` always!</td></tr>
        <tr><td><strong>Halstead Science</strong></td><td>`n=n1+n2`, `N=N1+N2`, `V=N log2 n`, `D=(n1/2)(N2/n2)`, `E=DV`</td><td>{pcluster()}</td><td>`n1, n2` distinct; `N1, N2` total occurrences!</td></tr>
        <tr><td><strong>PERT &amp; CPM Slack</strong></td><td>`Te = (O+4M+P)/6` · `SD = (P-O)/6` · `Slack = LS - ES`</td><td>{pcluster()}</td><td>Critical Path activities always have `Slack = 0`!</td></tr>
        <tr><td><strong>Black-Box BVA</strong></td><td>Standard `= 4n + 1` | Robust `= 6n + 1` | Worst `= 5^n`</td><td>{pcluster()}</td><td>Valid for `n` independent bounded variables</td></tr>
        <tr><td><strong>Reliability &amp; EVM</strong></td><td>`MTBF = MTTF + MTTR` | `Avail = MTTF/MTBF` | `CPI=EV/AC`</td><td>{pcluster()}</td><td>`CPI &lt; 1` Over Budget · `SPI &lt; 1` Behind Schedule!</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>13.2 Complete Key SE Comparisons &amp; Most-Frequent Exam Traps</h2> {pb('MIMP')}</div>
      <table style='font-size:7.4pt'>
        <tr><th>Concept Pair</th><th>Core Architectural / Process Contrast</th><th>Priority</th><th>Exam Takeaway</th></tr>
        <tr><td><strong>Waterfall vs Spiral vs Agile</strong></td><td>Linear fixed scope vs Risk-quadrant loops vs Rapid 1–4 wk Sprints</td><td>{pcluster()}</td><td>Risk -> Spiral; Unclear -> Prototype</td></tr>
        <tr><td><strong>Cohesion vs Coupling</strong></td><td>Intra-module focus (<em>Functional best</em>) vs Inter-module dep (<em>Data best</em>)</td><td>{pcluster()}</td><td>Aim: High Cohesion + Low Coupling!</td></tr>
        <tr><td><strong>Verification vs Validation</strong></td><td>Static SRS check ("Product right?") vs Dynamic test ("Right product?")</td><td>{pcluster()}</td><td>Inspection = Verify; Acceptance = Validate</td></tr>
        <tr><td><strong>Alpha vs Beta vs Regression</strong></td><td>Users at Dev site vs Customers at Client site vs Post-patch suite</td><td>{pcluster()}</td><td>Stubs = Top-Down; Drivers = Bottom-Up</td></tr>
        <tr><td><strong>SQA vs QC · ISO vs CMM</strong></td><td>Process vs Product | Binary cert vs 5 Levels (`Initial..Optimizing`)</td><td>{pcluster()}</td><td>Level 3 = Defined; Level 5 = Optimizing</td></tr>
        <tr><td><strong>4 Maintenance Types</strong></td><td>Corrective (bugs), Adaptive (OS/env), Perfective (~50% feat), Preventive</td><td>{pcluster()}</td><td>Reverse Eng analyzes; Reeng transforms!</td></tr>
      </table>
    </div>"""
    jobs.append(("13. Master SE Formula Sheet, Key Comparisons & Exam Traps", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_s13_formulas.pdf"),
        "module_label": "COMPENDIUM · FORMULAS & COMPARISONS", "pill": "ALL FORMULAS · MIMP",
        "ch_tag": "CH 13", "ch_prio": "MIMP",
        "doc_title": "13. Master SE Formula Sheet, Comparisons & Exam Traps",
        "subtitle": "All SE Complexity, COCOMO, FP, Halstead, PERT/CPM, EVM, Testing & Quality Equations",
        "body_html": s13_html,
    }))

    # 14. 54 Step-by-Step Solved SE Numericals (continuous 2-col)
    all_nums = generate_se_solved_numericals()
    num_cards = "".join(
        f"<div class='num-card'>"
        f"<strong>Num #{n:02d}</strong> {pb('MIMP' if diff in ('Moderate','Hard') else 'IMP')} "
        f"<span style='font-size:6.8pt;color:#0369A1'>[{html.escape(mod)} · {html.escape(diff)}]</span>: "
        f"<strong>{html.escape(q)}</strong><br>"
        f"<span style='color:#334155'>{html.escape(stp)}</span> &rarr; "
        f"<span style='font-weight:700;color:#15803D'>{html.escape(ans)}</span></div>"
        for n, mod, diff, q, stp, ans in all_nums
    )
    jobs.append(("14. 54 Programmatically Verified Solved SE Numericals", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_s14_nums.pdf"),
        "module_label": "HANDBOOK · 54 SOLVED NUMERICALS", "pill": "54 VERIFIED · MIMP",
        "ch_tag": "CH 14", "ch_prio": "MIMP",
        "doc_title": "14. Step-by-Step Solved SE Numericals (54 Problems)",
        "subtitle": "Verified Cyclomatic V(G), Function Point, COCOMO, Halstead, PERT/CPM, BVA, Reliability & EVM",
        "body_html": f"<div class='num-2col'>{num_cards}</div>",
    }))

    # 15. Verified PYQs, Important Revision Questions & References (1 full page)
    s15_html = f"""
    <div class='box box-navy'><h3>Strict Verification Standard on Previous-Year Questions</h3>
      <p style='font-size:8.1pt'>All previous-year concepts below are verified against authentic <strong>BPSC TRE CS, GATE CS &amp; UGC NET CS</strong> question banks (`Master_Syllabus.pdf`), cleanly distinguished from Practice banks — zero fabricated years or invented scores.</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>15.1 Verified Previous-Year SE Concepts (BPSC TRE / GATE / UGC NET)</h2> {pb('PYQ')}</div>
      <ol class='pts' style='font-size:8.05pt'>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>SDLC model focused explicitly on Risk Analysis?</strong> &rarr; <strong>Boehm's Spiral Model</strong>.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Best Cohesion &amp; Best/Worst Coupling?</strong> &rarr; <strong>Functional Cohesion</strong> + <strong>Data Coupling (Best)</strong> / <strong>Content (Worst)</strong>.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>McCabe Cyclomatic Complexity formula?</strong> &rarr; <strong>`V(G) = E - N + 2P = Predicates + 1`</strong>.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>SEI CMM 5 Maturity Levels in order?</strong> &rarr; <strong>1 Initial &rarr; 2 Repeatable &rarr; 3 Defined &rarr; 4 Managed &rarr; 5 Optimizing</strong>.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Alpha vs Beta &amp; Regression Testing?</strong> &rarr; Alpha = Dev site; Beta = Live Customer site; Regression = re-test after fix.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Updating app for new OS / environment?</strong> &rarr; <strong>Adaptive Maintenance</strong> (~25%).</li>
        <li>{srcbadge('GATE PYQ')} <strong>Top-Down vs Bottom-Up Integration Helpers?</strong> &rarr; Top-Down uses <strong>Stubs</strong>; Bottom-Up uses <strong>Drivers</strong>.</li>
        <li>{srcbadge('UGC NET PYQ')} <strong>Verification vs Validation &amp; COCOMO Modes?</strong> &rarr; Verification = static SRS check; Tight real-time = <strong>Embedded</strong>.</li>
      </ol>
    </div>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>15.2 Top Important Revision Questions &amp; Last-Day Sprint</h2> {pb('MIMP')}</div>
        <ol class='pts' style='font-size:7.85pt'>
          <li>Compare <strong>Waterfall, Prototype, Spiral, V-Model &amp; Agile</strong> with real-world selection triggers.</li>
          <li>Order all <strong>7 Cohesion levels</strong> and all <strong>6 Coupling levels</strong> + Level-0 Context DFD rule.</li>
          <li>Contrast <strong>Black-Box</strong> (`ECP, BVA 4n+1`) vs <strong>White-Box</strong> (`Statement < Branch < Condition < Path`).</li>
          <li>Solve <strong>Cyclomatic V(G), Function Point (VAF), Basic COCOMO &amp; PERT `(O+4M+P)/6`</strong> numericals.</li>
          <li>Summarize <strong>4 Maintenance types, 9 UML diagrams &amp; Scrum roles/events/artifacts</strong>.</li>
        </ol>
        <div class='tip-box'><strong>Last-Day 2-Min Recap:</strong> Functional best | Data best | Spiral=Risk | Stub=TopDown | Beta=Client | `V(G)=E-N+2P` | CMM `3=Defined, 5=Optimizing` | `Available=MTTF/(MTTF+MTTR)`.</div>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>15.3 Authoritative Reference Books &amp; Online Sources</h2> {pb('IMP')}</div>
        <table style='font-size:7.45pt'>
          <tr><th>Source / Author</th><th>Verified Scope &amp; Reference URL</th></tr>
          <tr><td><strong>Roger S. Pressman</strong></td><td><em>Software Engineering: A Practitioner's Approach</em> (SDLC, Design, Metrics)</td></tr>
          <tr><td><strong>Ian Sommerville / R. Mall</strong></td><td><em>Software Engineering</em> &amp; <em>Fundamentals of SE</em> (RE, Testing, CMM, Agile)</td></tr>
          <tr><td><strong>GeeksforGeeks SE</strong></td><td><code>https://www.geeksforgeeks.org/software-engineering/</code></td></tr>
          <tr><td><strong>TutorialsPoint / NPTEL</strong></td><td><code>https://www.tutorialspoint.com/software_engineering/</code> · <code>https://nptel.ac.in/</code></td></tr>
        </table>
      </div>
    </div>"""
    jobs.append(("15. Verified PYQs, Important Revision Questions & References", "PYQ", {
        "out_pdf": os.path.join(TEMP_DIR, "se_s15_pyqs_refs.pdf"),
        "module_label": "VERIFIED PYQs · REVISION · SOURCES", "pill": "BPSC + GATE + NET",
        "ch_tag": "CH 15", "ch_prio": "PYQ",
        "doc_title": "15. Verified PYQs, Important Questions & References",
        "subtitle": "Authentic Previous-Year Patterns, Key Revision Checklist & Authoritative Sources",
        "body_html": s15_html,
    }))

    # 16. 100 Diverse Topic-Wise MCQs (continuous 2-col across 4 thematic groups)
    suite = generate_se_mcq_suite(seed=9090)
    t100 = suite["topic_100"]
    topic_html = (
        "<div class='mcq-2col'>"
        + "<div class='grp-bar'>16.1 Group A: Intro, SDLC Models &amp; Requirements Engineering / SRS (Q1–Q25)</div>"
        + _mcq_cards(t100[0:25], 1, True)
        + "<div class='grp-bar'>16.2 Group B: Design, Cohesion/Coupling, DFD &amp; UML Modelling (Q26–Q50)</div>"
        + _mcq_cards(t100[25:50], 26, True)
        + "<div class='grp-bar'>16.3 Group C: Testing, V(G), Function Points, Halstead &amp; Reliability (Q51–Q75)</div>"
        + _mcq_cards(t100[50:75], 51, True)
        + "<div class='grp-bar'>16.4 Group D: PERT/CPM, COCOMO, SQA/CMM, Maintenance &amp; Agile/DevOps (Q76–Q100)</div>"
        + _mcq_cards(t100[75:100], 76, True)
        + "</div>"
    )
    jobs.append(("16. 100 Unique Topic-Wise Practice & PYQ MCQs (Solved)", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_s16_mcqs.pdf"),
        "module_label": "TOPIC QUESTION BANK · 100 MCQs", "pill": "100 SOLVED · MIMP",
        "ch_tag": "CH 16", "ch_prio": "MIMP",
        "doc_title": "16. 100 Solved SE Topic-Wise MCQs (40% Easy / 40% Mod / 20% Hard)",
        "subtitle": "Conceptual, Numerical, Assertion-Reason, Match, Multi-Stmt & Case-Study MCQs with Keys",
        "body_html": topic_html,
    }))

    # 17. 2 Full-Length Mock Tests x 50 Qs (= 100 Exam MCQs + Keys at end)
    mocks = suite["mocks"]
    mock_html_parts = []
    for m_i, mk in enumerate(mocks, 1):
        key_cells = []
        for qi, q in enumerate(mk, 1):
            ans_txt = str(q[6][q[7]])
            short_h = ans_txt if len(ans_txt) <= 28 else ans_txt[:27].rsplit(" ", 1)[0]
            key_cells.append(
                f"<div class='ans-cell'>Q{qi:02d}: {LETTERS[q[7]]} "
                f"<span style='font-weight:400;font-size:6.3pt;color:#334155'>({html.escape(short_h)})</span></div>"
            )
        mock_html_parts.append(
            f"<div class='grp-bar'>17.{m_i} BPSC TRE Level SE Mock Test {m_i:02d} (50 Exam Questions · 20E/20M/10H)</div>"
            + _mcq_cards(mk, 1, show_expl=False)
            + f"<div class='grp-bar' style='border-left-color:#059669;background:#ECFDF5;color:#065F46'>"
              f"Mock Test {m_i:02d} Answer Key (Q01–Q50)</div>"
            + f"<div class='ans-grid' style='column-span:all'>{''.join(key_cells)}</div>"
        )
    jobs.append(("17. Full-Length Mock Tests 01 & 02 (100 Exam MCQs + Keys)", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "se_s17_mocks.pdf"),
        "module_label": "MOCK TESTS · 100 EXAM QUESTIONS", "pill": "2 FULL MOCKS · MIMP",
        "ch_tag": "CH 17", "ch_prio": "MIMP",
        "doc_title": "17. BPSC TRE 4.0 SE Full-Length Mock Tests 01 & 02 (100 Qs)",
        "subtitle": "Two 50-Question Mixed-Syllabus Timed Exam Simulators with Complete Answer Keys",
        "body_html": f"<div class='mcq-2col'>{''.join(mock_html_parts)}</div>",
    }))

    return jobs


def _build_se_notes() -> None:
    os.makedirs(SE_DIR, exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    mod_jobs = build_se_module_jobs()
    hb_jobs = _handbook_and_qb_jobs()
    all_jobs = mod_jobs + hb_jobs

    print(f"Rendering {len(all_jobs)} SE Notes chunks via Chrome (4 workers)...")
    rendered = render_batch([j[2] for j in all_jobs], max_workers=4)

    for (title, _, _), (spdf, cnt) in zip(mod_jobs, rendered[:12]):
        if cnt != 1:
            print(f"WARNING: {title} rendered {cnt} pages (expected 1 page)!")

    merged_raw_p = os.path.join(TEMP_DIR, "_se_merged_raw.pdf")
    merged = pymupdf.open()
    merged.new_page(width=595.28, height=841.89)

    sec_meta: list[tuple[str, str, int, int, str]] = []
    cur_p = 2
    for (title, prio, job_dict), (spdf, cnt) in zip(all_jobs, rendered):
        with pymupdf.open(spdf) as sd:
            merged.insert_pdf(sd)
        sec_meta.append((title, prio, cur_p, cnt, job_dict["ch_tag"]))
        cur_p += cnt

    tot_pages = len(merged)
    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    for pi in range(2, tot_pages + 1):
        pg = merged[pi - 1]
        r = pg.rect
        pg.draw_rect(pymupdf.Rect(0, r.height - 27.5, r.width, r.height), color=None, fill=(1, 1, 1), overlay=True)
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        tw_l = pymupdf.TextWriter(r)
        tw_l.append((32, r.height - 14), "BPSC TRE 4.0 Computer Science  |  Software Engineering  |  Rajkumar Sharma", font=f_reg, fontsize=7.8)
        tw_l.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)
        ptxt = f"Page {pi} of {tot_pages}"
        pw = f_bld.text_length(ptxt, fontsize=7.8)
        tw_r = pymupdf.TextWriter(r)
        tw_r.append((r.width - 32 - pw, r.height - 14), ptxt, font=f_bld, fontsize=7.8)
        tw_r.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)

    merged.save(merged_raw_p, garbage=3, deflate=True)

    portal_titles = {
        "01.": "01. Module 1: Intro, Crisis, Myths & SDLC",
        "02.": "02. Module 2: SDLC Models & Comparisons",
        "03.": "03. Module 3: Requirements, Feasibility & SRS",
        "04.": "04. Module 4: Design, Cohesion, Coupling & DFD",
        "05.": "05. Module 5: UML 2.0 & OO Modelling",
        "06.": "06. Module 6: Testing (V&V, BVA, CFG)",
        "07.": "07. Module 7: Metrics, V(G), FP & Reliability",
        "08.": "08. Module 8: PM, PERT/CPM, Risk & EVM",
        "09.": "09. Module 9: Cost Estimation & COCOMO",
        "10.": "10. Module 10: SQA, Reviews, ISO & CMM 1–5",
        "11.": "11. Module 11: Maintenance, Reeng & SCM/Git",
        "12.": "12. Module 12: Agile, Scrum, XP & DevOps CI/CD",
    }
    subtopic_needles = {
        "01.": [("1.1 Scope, Crisis & Traditional vs SE", "1.1 Scope"),
                ("1.2 Principles, Myths & Process SDLC", "1.2 SE Core Principles")],
        "02.": [("2.1 Waterfall, V-Model & Spiral + SVG", "2.1 Classical, V-Model")],
        "03.": [("3.1 RE Pipeline, FR/NFR & Feasibility", "3.1 Requirements Engineering"),
                ("3.2 IEEE 830 SRS Standards & RTM", "3.2 IEEE 830 SRS")],
        "04.": [("4.1 HLD/LLD, 7 Cohesions & 6 Couplings", "4.1 Design Principles"),
                ("4.2 DFD 0/1/2, Structure Charts & Arch", "4.2 Structured vs OOD")],
        "05.": [("5.1 9 UML Diagrams & Arrows + SVG", "5.1 Object-Oriented Pillars")],
        "06.": [("6.1 V&V, Stubs/Drivers, Alpha/Beta", "6.1 Verification vs Validation"),
                ("6.2 Black/White-Box & Basis CFG + SVG", "6.2 Black-Box, White-Box")],
        "07.": [("7.1 LOC, Function Point & V(G) Metrics", "7.1 Product/Process/Project"),
                ("7.2 Halstead, Defect Density & MTBF", "7.2 Halstead Science")],
        "08.": [("8.1 WBS, Gantt, PERT & CPM + SVG", "8.1 PM Planning"),
                ("8.2 Risk RMMM & Earned Value (EVM)", "8.2 Risk Management")],
        "09.": [("9.1 Delphi & Basic COCOMO Table", "9.1 Estimation Techniques"),
                ("9.2 Interm/Detailed COCOMO & COCOMO II", "9.2 Intermediate/Detailed")],
        "10.": [("10.1 SQA/QC, FTR & McCall/ISO 25010", "10.1 SQA vs QC"),
                ("10.2 ISO 9001 & SEI CMM Levels 1–5", "10.2 ISO 9001 vs SEI CMM")],
        "11.": [("11.1 4 Maintenance Types & Reengineering", "11.1 Four Maintenance"),
                ("11.2 SCM Pillars, Baselines & Git", "11.2 Software Configuration")],
        "12.": [("12.1 Agile, Scrum, Kanban, XP & CI/CD", "12.1 Agile Manifesto")],
    }

    toc_left: list[TocModule] = []
    toc_right: list[TocModule] = []
    bookmarks: list[list] = [[1, "BPSC TRE 4.0 SE Syllabus Portal (Table of Contents)", 1]]
    bookmarks.append([1, "Part A: Modules 01–12 (Official Syllabus + Supplementary)", sec_meta[0][2]])

    for title, prio, p1, cnt, tag in sec_meta[:12]:
        prefix = title[:3]
        bookmarks.append([2, f"{title} (p.{p1})", p1])
        links = [TocLink(f"M{prefix[:2]}: Module Overview", p1, 0.0, False)]
        for s_lbl, needle in subtopic_needles.get(prefix, []):
            sp_p, sy = p1, 0.0
            for cand_p in range(p1, min(tot_pages + 1, p1 + cnt)):
                y_hit = _find_y(merged, cand_p, needle, fallback=-1.0)
                if y_hit >= 0:
                    sp_p, sy = cand_p, y_hit
                    break
            bookmarks.append([3, s_lbl, sp_p])
            links.append(TocLink(s_lbl, sp_p, sy, True))
        card = TocModule(title=portal_titles[prefix], parts_label=f"p.{p1}" if cnt == 1 else f"p.{p1}–{p1+cnt-1}", links=links)
        if int(prefix[:2]) <= 8:
            toc_left.append(card)
        else:
            toc_right.append(card)

    s13_p, s13_c = sec_meta[12][2], sec_meta[12][3]
    s14_p, s14_c = sec_meta[13][2], sec_meta[13][3]
    s15_p, s15_c = sec_meta[14][2], sec_meta[14][3]
    s16_p, s16_c = sec_meta[15][2], sec_meta[15][3]
    s17_p, s17_c = sec_meta[16][2], sec_meta[16][3]

    def _find_any(start_p, count, needle):
        for cp in range(start_p, min(tot_pages + 1, start_p + count)):
            yh = _find_y(merged, cp, needle, fallback=-1.0)
            if yh >= 0:
                return cp, yh
        return start_p, 0.0

    gb_p, gb_y = _find_any(s16_p, s16_c, "16.2 group b")
    gc_p, gc_y = _find_any(s16_p, s16_c, "16.3 group c")
    gd_p, gd_y = _find_any(s16_p, s16_c, "16.4 group d")
    mk2_p, mk2_y = _find_any(s17_p, s17_c, "17.2 bpsc tre")

    toc_right.append(TocModule(
        title="13–15. Formulas, 54 Nums, PYQs & Refs",
        parts_label=f"p.{s13_p}–{s16_p-1}",
        links=[
            TocLink("13. Master Formulas & Comparisons", s13_p, 0.0, False),
            TocLink("14. 54 Step-by-Step Solved Numericals", s14_p, 0.0, True),
            TocLink("15. Verified PYQs, Sprint & Refs", s15_p, 0.0, True),
        ],
    ))
    toc_right.append(TocModule(
        title="16–17. 100 Topic MCQs & 2 Mock Tests",
        parts_label=f"p.{s16_p}–{tot_pages}",
        links=[
            TocLink("16. 100 Topic-Wise Solved MCQs", s16_p, 0.0, False),
            TocLink("↳ Group B–D (Design, Test, Agile)", gb_p, gb_y, True),
            TocLink("17. Mock Test 01 (50 Qs + Key)", s17_p, 0.0, False),
            TocLink("↳ Mock Test 02 (50 Qs + Key)", mk2_p, mk2_y, True),
        ],
    ))

    bookmarks.extend([
        [1, f"Part B: Formulas, 54 Numericals, PYQs & Refs (p.{s13_p})", s13_p],
        [2, f"13. Master Formulas & Key Comparisons (p.{s13_p})", s13_p],
        [2, f"14. 54 Programmatically Verified Numericals (p.{s14_p})", s14_p],
        [2, f"15. Verified PYQs, Important Qs & Refs (p.{s15_p})", s15_p],
        [1, f"Part C: 100 Topic-Wise Solved MCQs (p.{s16_p})", s16_p],
        [2, f"16.1 Group A: Intro, SDLC & SRS (p.{s16_p})", s16_p],
        [2, f"16.2 Group B: Design & UML (p.{gb_p})", gb_p],
        [2, f"16.3 Group C: Testing, V(G) & Metrics (p.{gc_p})", gc_p],
        [2, f"16.4 Group D: PM, COCOMO, CMM & Agile (p.{gd_p})", gd_p],
        [1, f"Part D: Full-Length Mock Tests 01 & 02 (p.{s17_p})", s17_p],
        [2, f"17.1 Mock Test 01 + Answer Key (p.{s17_p})", s17_p],
        [2, f"17.2 Mock Test 02 + Answer Key (p.{mk2_p})", mk2_p],
    ])
    merged.close()

    toc_p = os.path.join(TEMP_DIR, "_se_portal_toc.pdf")
    spec = TocSpec(
        subject_tag="SE",
        priority_label="SUBJECT PRIORITY #9 • SE",
        doc_title="Software Engineering — Complete Study Material",
        subtitle="Table of Contents & Self-Study Portal: 12 Modules, Formulas, 54 Numericals, PYQs, 100 MCQs & 2 Mocks",
        summary_title=f"Consolidated BPSC TRE 4.0 SE Resource (17 Chapters · {tot_pages - 1} Content Pages):",
        summary_body=(
            "Covers SDLC Models (Waterfall/V/Prototype/Spiral/Agile), Requirements & IEEE 830 SRS, Cohesion/Coupling & DFD, "
            "9 UML Diagrams, Black/White-Box Testing & V(G), FP/Halstead/COCOMO, PERT/CPM/EVM, ISO/CMM 1–5, Maintenance & DevOps."
        ),
        footer_subject="Software Engineering",
        left_modules=toc_left,
        right_modules=toc_right,
        compact=True,
    )
    toc_pages = build_portal_toc_pdf(spec, total_pages=tot_pages, out_toc_pdf=toc_p, top_right_tag="CH 01 • MIMP")
    assert toc_pages == 1, f"SE Portal TOC wrapped to {toc_pages} pages!"

    out_notes = os.path.join(SE_DIR, "SE_Notes.pdf")
    res = splice_portal_and_bookmarks(merged_raw_p, toc_p, bookmarks, out_pdf=out_notes)
    print(f"BUILT {out_notes}: {res}")


def _build_se_cheat() -> None:
    """Strictly 2 FULL A4 Pages Rapid-Revision Cheat Sheet covering Modules 1-12."""
    cheat_html = f"""
    <style>
      @page {{ size: A4; margin: 11mm 9.5mm 11mm 9.5mm; }}
      .banner {{ padding: 7.5px 12px; margin-bottom: 5px; }}
      .banner h1 {{ font-size: 14.5pt; }}
      .sec-card {{ padding: 4.5px 7.5px; margin-bottom: 4.5px; }}
      .sec-hdr {{ margin-bottom: 2.5px; padding-bottom: 1.8px; }}
      .sec-hdr h2 {{ font-size: 9.6pt; }}
      .svg-box {{ padding: 2px; margin: 3px 0; }}
      table {{ font-size: 7.25pt; margin: 2.5px 0; }}
      th, td {{ padding: 2.2px 4px; }}
      ul.pts li {{ margin-bottom: 1.2px; font-size: 7.5pt; line-height: 1.22; }}
    </style>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>1. SE Myths, SDLC Models &amp; SRS (M1–M3)</h2> {pb('MIMP')}</div>
        <ul class='pts'>
          <li><strong>SE Myths &amp; Crisis:</strong> Software never wears out mechanically; changes add bugs. <strong>Brooks' Law:</strong> Adding devs to late project delays it! Maintenance takes <strong>60–80%</strong> cost.</li>
          <li><strong>SDLC Triggers:</strong> Fixed specs = <strong>Waterfall/V-Model</strong> | Unclear UI = <strong>Prototype</strong> | High Risk = <strong>Spiral</strong> | Fast pivots = <strong>Agile</strong>.</li>
          <li><strong>SRS (IEEE 830):</strong> Specifies <em>WHAT</em> (not HOW): Correct, Unambiguous, Complete, Consistent, Verifiable, Traceable (`RTM`).</li>
          <li><strong>FR vs NFR:</strong> FR = features ("Login OTP"); NFR = quality ("&lt;1.5s, 99.9%, TLS").</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>2. Design, Cohesion, Coupling &amp; UML (M4, M5)</h2> {pb('MIMP')}</div>
        <ul class='pts'>
          <li><strong>Golden Maxim {pb('PYQ')}:</strong> Maximize <strong>Cohesion</strong> + Minimize <strong>Coupling</strong>!</li>
          <li><strong>Cohesion (Best&rarr;Worst):</strong> <strong>Functional</strong> &gt; Sequential &gt; Communicational &gt; Procedural &gt; Temporal &gt; Logical &gt; <strong>Coincidental</strong>.</li>
          <li><strong>Coupling (Best&rarr;Worst):</strong> <strong>Data</strong> &gt; Stamp &gt; Control &gt; External &gt; Common &gt; <strong>Content (Worst)</strong>.</li>
          <li><strong>UML Keys:</strong> Level-0 Context DFD has NO Data Stores! Use Case: `&lt;&lt;include&gt;&gt;` mandatory, `&lt;&lt;extend&gt;&gt;` optional. <strong>Aggregation (`◇`)</strong> weak; <strong>Composition (`◆`)</strong> strong.</li>
        </ul>
      </div>
    </div>
    {svg_sdlc_waterfall_and_spiral()}
    {svg_dfd_and_cohesion_coupling()}
    {svg_uml_class_usecase()}
    <div style='page-break-before: always;'></div>
    {svg_testing_and_cfg()}
    <div class='sec-card'><div class='sec-hdr'><h2>3. Software Testing, Cyclomatic V(G), FP, Halstead &amp; Reliability (M6, M7)</h2> {pb('MIMP')}</div>
      <table>
        <tr><th>Concept / Formula</th><th>Exact Definition / Mathematical Rule</th><th>Priority</th><th>Key BPSC Exam Trap</th></tr>
        <tr><td><strong>V&amp;V &amp; Test Levels</strong></td><td>Verify = static SRS ("Product right?"); Validate = dynamic ("Right product?")</td><td>{pcluster()}</td><td>Top-Down = <strong>Stubs</strong> | Bottom-Up = <strong>Drivers</strong> | Beta = Customer site!</td></tr>
        <tr><td><strong>Black vs White-Box</strong></td><td>BVA (`4n+1`, Rob `6n+1`, Worst `5^n`); White: `Stmt < Branch < Cond < Path`</td><td>{pcluster()}</td><td>Regression re-tests unchanged features; Smoke = wide build check</td></tr>
        <tr><td><strong>Cyclomatic &amp; FP</strong></td><td><strong>`V(G) = E - N + 2P = Pred + 1 = Regions`</strong> | `FP = UFP * (0.65 + 0.01*TDI)`</td><td>{pcluster()}</td><td>Keep `V(G) <= 10`; FP is programming-language independent!</td></tr>
        <tr><td><strong>Halstead &amp; Rel.</strong></td><td>`n=n1+n2, N=N1+N2, V=N log2 n` | `MTBF = MTTF + MTTR`; `Avail = MTTF/MTBF`</td><td>{pcluster()}</td><td>Lowercase `n1,n2` distinct vs Uppercase `N1,N2` total occurrences!</td></tr>
      </table>
    </div>
    {svg_pert_cpm_and_cmm()}
    <div class='sec-card'><div class='sec-hdr'><h2>4. PM (PERT/CPM/EVM), COCOMO, CMM 1–5, Maintenance &amp; Agile/DevOps (M8–M12)</h2> {pb('MIMP')}</div>
      <table>
        <tr><th>Module / Area</th><th>Exact Formula / Architecture Rule</th><th>Priority</th><th>Exam High-Yield Point</th></tr>
        <tr><td><strong>PERT / CPM / EVM</strong></td><td>`Te=(O+4M+P)/6`, `SD=(P-O)/6`; Critical `Slack=0`; `CPI=EV/AC`, `SPI=EV/PV`</td><td>{pcluster()}</td><td>CPM = deterministic; PERT = probabilistic; `CPI&lt;1` Over Budget!</td></tr>
        <tr><td><strong>COCOMO (M9)</strong></td><td>`E = a_b(KLOC)^b_b`, `D = c_b(E)^d_b`, `Staff = E/D` (`c_b = 2.5` always!)</td><td>{pcluster()}</td><td>Org `2.4, 1.05` | Semi `3.0, 1.12` | Emb `3.6, 1.20`; Interm `x EAF`</td></tr>
        <tr><td><strong>CMM 1–5 &amp; ISO</strong></td><td><strong>1 Initial &rarr; 2 Repeatable &rarr; 3 Defined &rarr; 4 Managed &rarr; 5 Optimizing</strong></td><td>{pcluster()}</td><td>SQA = Process, QC = Product; ISO 25010 has 8 quality traits!</td></tr>
        <tr><td><strong>Maint / Agile (M11–12)</strong></td><td>Corrective, <strong>Adaptive (OS/Env)</strong>, Perfective (~50%), Preventive; Scrum+TDD+CI/CD</td><td>{pcluster()}</td><td>Reverse Eng = analyze only; Reeng = modernize; Kanban = WIP limit!</td></tr>
      </table>
    </div>
    {svg_scrum_and_devops()}"""

    out_cheat = os.path.join(SE_DIR, "SE_Cheat.pdf")
    render_batch([{
        "out_pdf": out_cheat,
        "module_label": "COMPLETE SE CHEAT SHEET (MODULES 01–12)", "pill": "ALL 12 MODULES · MIMP",
        "ch_tag": "CH 01–12", "ch_prio": "MIMP",
        "doc_title": "BPSC TRE 4.0 Software Engineering — Cheat Book",
        "subtitle": "All SDLC Models, SRS, Cohesion/Coupling, 9 UML Diagrams, V(G)/FP/COCOMO/Halstead, PERT/CPM, CMM 1–5 & Agile",
        "body_html": cheat_html,
    }], max_workers=1)

    with pymupdf.open(out_cheat) as dch:
        assert len(dch) == 2, f"SE_Cheat.pdf spilled to {len(dch)} pages (expected strictly 2 pages)!"
        f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
        _stamp_top_right(dch[0], f_bld, "CH 01–06", "MIMP")
        _stamp_top_right(dch[1], f_bld, "CH 07–12", "MIMP")
        dch.set_toc([
            [1, "1. SE Myths, SDLC Models, SRS, Design Cohesion/Coupling & UML (M1–M5)", 1],
            [1, "2. Testing, Metrics V(G)/FP/Halstead, PERT/CPM, COCOMO, CMM & Agile (M6–M12)", 2],
        ])
        tmp = out_cheat + ".tmp.pdf"
        dch.save(tmp, garbage=4, deflate=True)
    os.replace(tmp, out_cheat)
    with pymupdf.open(out_cheat) as dv:
        print(f"BUILT {out_cheat}: {len(dv)} pages, {os.path.getsize(out_cheat)/1048576:.2f} MB")


if __name__ == "__main__":
    _build_se_notes()
    _build_se_cheat()
    shutil.rmtree(TEMP_DIR, ignore_errors=True)
    print("SE build finished and TEMP_DIR cleaned.")
