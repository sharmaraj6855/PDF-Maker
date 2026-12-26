"""
Master Builder for BPSC TRE 4.0 Theory of Computation (11.Theory_of_Computation/):
Outputs strictly inside f:/PDF Maker/BPSC TRE 4.0/11.Theory_of_Computation/
  1. TOC_Notes.pdf  (~22-24 crisp full pages: Page-1 2-Column Clickable Portal TOC +
                     Modules 01-08 [1p each] + Module 9 Exam Prep [Master Theorems/Closures,
                     36 Solved Constructions/Conversions, Verified PYQs & Refs,
                     100 Topic MCQs, 2 Full Mock Tests [100 Qs + Keys]])
  2. TOC_Cheat.pdf  (Strictly 2 full A4 pages Rapid-Revision Cheat Book Covering M1-9 + SVGs)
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
from build_toc_modules import build_toc_module_jobs
from toc_notes_engine import (
    TEMP_DIR,
    TOC_DIR,
    _stamp_top_right,
    pbadge as pb,
    pcluster,
    render_batch,
    srcbadge,
)
from toc_question_bank import generate_toc_mcq_suite, generate_toc_solved_problems
from toc_svgs import (
    svg_chomsky_and_dfa,
    svg_complexity_classes,
    svg_pda_and_tm,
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


def _exam_prep_jobs() -> list[tuple[str, str, dict]]:
    jobs: list[tuple[str, str, dict]] = []

    # 09. Master Reference: Chomsky + Closure Matrix + Decidability + Formulas (1 full page)
    s09_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>09.1 Master Language Closure Properties &amp; Decidability Reference</h2> {pb('MIMP')}</div>
      <table style='font-size:7.45pt'>
        <tr><th>Set / Decision Property</th><th>Regular (DFA)</th><th>DCFL (DPDA)</th><th>CFL (NPDA)</th><th>Recursive</th><th>RE (TM)</th></tr>
        <tr><td><strong>Union (`U`) / Concat / `*`</strong></td><td>Yes</td><td>No (`*`/Concat No)</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
        <tr><td><strong>Intersection (`&cap;`)</strong></td><td>Yes</td><td>No</td><td><strong>NO!</strong> (`&cap; Reg = Yes`)</td><td>Yes</td><td>Yes</td></tr>
        <tr><td><strong>Complement (`~`) / Diff (`-`)</strong></td><td>Yes</td><td><strong>Yes! (`~` only)</strong></td><td><strong>NO!</strong></td><td>Yes</td><td><strong>NO!</strong></td></tr>
        <tr><td><strong>Membership / Emptiness</strong></td><td>Decidable</td><td>Decidable</td><td>Decidable</td><td>Undecidable</td><td>Semi (`w in L`)</td></tr>
        <tr><td><strong>Equivalence (`L1 == L2?`)</strong></td><td>Decidable</td><td>Decidable</td><td><strong>UNDECIDABLE!</strong></td><td>Undecidable</td><td>Undecidable</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>09.2 Key Theorems, Formula Shortcuts &amp; Canonical Language Traps</h2> {pb('MIMP')}</div>
      <table style='font-size:7.45pt'>
        <tr><th>Theorem / Formula</th><th>Exact Mathematical Rule</th><th>Priority</th><th>Critical Exam Example / Trap</th></tr>
        <tr><td><strong>DFA State Count Bounds</strong></td><td>Mod-`k` = `k`; Substr `|w|+1`; `n`-th from right = `2^n`; NFA&rarr;DFA `<= 2^n`</td><td>{pcluster()}</td><td>Complement `~L` keeps EXACT same min DFA states!</td></tr>
        <tr><td><strong>Arden's &amp; CNF Steps</strong></td><td>`R = Q + RP -> QP*`; CNF length `n` = <strong>`2n - 1` steps</strong> (`CYK O(n^3)`)</td><td>{pcluster()}</td><td>CFG simplify: `eps -> Unit -> Useless` order!</td></tr>
        <tr><td><strong>Canonical Language Ladder</strong></td><td>`a^n b^m` Reg | `a^n b^n` DCFL | `ww^R` NPDA | `a^n b^n c^n`, `ww`, `a^p` CSL</td><td>{pcluster()}</td><td>Pumping Lemma proves NON-regular/CF ONLY!</td></tr>
        <tr><td><strong>Rice, Halting, PCP &amp; Cook</strong></td><td>Non-trivial semantic `L(M)` = Undecidable | `SAT` = 1st NPC (`NP &cap; NPH`)</td><td>{pcluster()}</td><td>`HALT` is RE &amp; NP-Hard, yet NOT in NP!</td></tr>
      </table>
    </div>"""
    jobs.append(("09. Master Theorems, Chomsky/Closure/Decidability Matrix & Traps", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_s09_ref.pdf"),
        "module_label": "MODULE 09 · EXAM PREP · REFERENCE MATRIX", "pill": "CLOSURES · DECIDABILITY",
        "ch_tag": "CH 09", "ch_prio": "MIMP",
        "doc_title": "09. Master TOC Closure, Decidability & Theorem Reference",
        "subtitle": "Chomsky Hierarchy, Closure Matrix, Decidability Grid, Arden/CNF Formulas & Traps",
        "body_html": s09_html,
    }))

    # 10. 36 Solved Construction, Conversion & Theorem Problems (continuous 2-col)
    probs = generate_toc_solved_problems()
    prob_cards = "".join(
        f"<div class='num-card'>"
        f"<strong>Prob #{n:02d}</strong> {pb('MIMP' if diff in ('MIMP','Moderate','Hard') else 'IMP')} "
        f"<span style='font-size:6.8pt;color:#0369A1'>[{html.escape(mod)}]</span>: "
        f"<strong>{html.escape(q)}</strong><br>"
        f"<span style='color:#334155'>{html.escape(stp)}</span> &rarr; "
        f"<span style='font-weight:700;color:#15803D'>{html.escape(ans)}</span></div>"
        for n, mod, diff, q, stp, ans in probs
    )
    jobs.append(("10. 36 Solved TOC Construction, Conversion & Theorem Problems", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_s10_probs.pdf"),
        "module_label": "MODULE 09 · CONVERSIONS & PROOFS", "pill": "36 SOLVED · MIMP",
        "ch_tag": "CH 10", "ch_prio": "MIMP",
        "doc_title": "10. 36 Solved TOC Constructions, Conversions & Proofs",
        "subtitle": "Step-by-Step Min DFA States, Arden's RE, CNF/GNF, PDA/TM, Pumping, Rice's & Complexity Reductions",
        "body_html": f"<div class='num-2col'>{prob_cards}</div>",
    }))

    # 11. Verified PYQs, Last-Day Sprint & Sources (1 full page)
    s11_html = f"""
    <div class='box box-navy'><h3>Strict Verification Standard on Previous-Year Questions</h3>
      <p style='font-size:8.1pt'>All previous-year concepts below are verified against authentic <strong>BPSC TRE CS, STET Unit 11, GATE CS &amp; UGC NET CS</strong> papers (`Master_Syllabus.pdf`), clearly distinguished from Practice questions — zero invented years or stats.</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>11.1 Verified Previous-Year TOC Concepts (BPSC TRE / GATE / UGC NET)</h2> {pb('PYQ')}</div>
      <ol class='pts' style='font-size:8.05pt'>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Automaton accepting Type-2 Context-Free Grammar?</strong> &rarr; <strong>Pushdown Automaton (PDA)</strong> (`LBA` = Type-1, `TM` = Type-0).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>CFLs are NOT closed under which operations?</strong> &rarr; <strong>Intersection (`&cap;`) &amp; Complement (`~`)</strong> (`CFL &cap; Regular` IS CFL!).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Chomsky Normal Form (CNF) production format?</strong> &rarr; <strong>`A -> BC | a`</strong> (2 vars or 1 terminal).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Halting Problem classification?</strong> &rarr; <strong>Recursively Enumerable (RE) yet Undecidable</strong> (`Not Recursive`).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>DFA vs NFA power &amp; Pumping Lemma purpose?</strong> &rarr; <strong>Equal power (Regular)</strong>; Pumping Lemma is strictly a <strong>negative test</strong>.</li>
        <li>{srcbadge('GATE PYQ')} <strong>Arden's `R = Q + RP` &amp; `L, ~L` both RE?</strong> &rarr; <strong>`R = QP*`</strong>; Both `L, ~L` RE &rarr; <strong>`L` is Recursive (Decidable)</strong>.</li>
        <li>{srcbadge('GATE PYQ')} <strong>Rice's Theorem states what?</strong> &rarr; Any non-trivial semantic property of `L(M)` is <strong>Undecidable</strong>.</li>
        <li>{srcbadge('UGC NET PYQ')} <strong>NPDA vs DPDA &amp; Moore vs Mealy outputs?</strong> &rarr; <strong>`NPDA &gt; DPDA`</strong>; Moore emits `n+1` (state-only), Mealy emits `n`.</li>
      </ol>
    </div>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>11.2 Last-Minute Exam Sprint Checklist</h2> {pb('MIMP')}</div>
        <ul class='pts' style='font-size:7.85pt'>
          <li><strong>4 Chomsky Tiers:</strong> `FA (Type 3) &sub; PDA (Type 2) &sub; LBA (Type 1) &sub; TM (Type 0)`.</li>
          <li><strong>Power Traps:</strong> `DFA==NFA`, `DTM==NDTM==k-Tape`, ONLY <strong>`NPDA &gt; DPDA`</strong>!</li>
          <li><strong>CFL Non-Closures:</strong> NO under `&cap;, ~, -`; YES under `U, ·, *, Rev, &cap; Reg`.</li>
          <li><strong>Complexity:</strong> `P &sube; NP &sube; PSPACE &sube; EXPTIME`; `NPC = NP &cap; NP-Hard` (`SAT` 1st NPC).</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>11.3 Authoritative Reference Books &amp; Online URLs</h2> {pb('IMP')}</div>
        <table style='font-size:7.45pt'>
          <tr><th>Book / Platform</th><th>Verified Scope &amp; URL</th></tr>
          <tr><td><strong>Hopcroft, Motwani &amp; Ullman</strong></td><td><em>Intro to Automata Theory, Languages &amp; Computation</em> (DFA, CFG, TM)</td></tr>
          <tr><td><strong>Michael Sipser</strong></td><td><em>Introduction to the Theory of Computation</em> (Decidability, Rice, Complexity)</td></tr>
          <tr><td><strong>GeeksforGeeks TOC</strong></td><td><code>https://www.geeksforgeeks.org/theory-of-computation-automata-tutorials/</code></td></tr>
          <tr><td><strong>TutorialsPoint / NPTEL</strong></td><td><code>https://www.tutorialspoint.com/automata_theory/</code> · <code>https://nptel.ac.in/</code></td></tr>
        </table>
      </div>
    </div>"""
    jobs.append(("11. Verified PYQs, Last-Minute Revision & Authoritative Sources", "PYQ", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_s11_pyqs_refs.pdf"),
        "module_label": "MODULE 09 · VERIFIED PYQs & SOURCES", "pill": "BPSC + GATE + NET",
        "ch_tag": "CH 11", "ch_prio": "PYQ",
        "doc_title": "11. Verified PYQs, Last-Day Sprint & Authoritative Sources",
        "subtitle": "Authentic Previous-Year Concepts, Quick Sprint Sheet & Standard Textbook References",
        "body_html": s11_html,
    }))

    # 12. 100 Unique Topic-Wise Solved MCQs (continuous 2-col across 4 thematic groups)
    suite = generate_toc_mcq_suite(seed=1111)
    t100 = suite["topic_100"]
    topic_html = (
        "<div class='mcq-2col'>"
        + "<div class='grp-bar'>12.1 Group A: Strings, Chomsky Hierarchy, DFA/NFA &amp; Moore/Mealy (Q1–Q25)</div>"
        + _mcq_cards(t100[0:25], 1, True)
        + "<div class='grp-bar'>12.2 Group B: Regular Expressions, Arden's, Regular Closure &amp; Pumping Lemma (Q26–Q50)</div>"
        + _mcq_cards(t100[25:50], 26, True)
        + "<div class='grp-bar'>12.3 Group C: CFG, Ambiguity, CNF/GNF, Pushdown Automata &amp; CFL Closures (Q51–Q75)</div>"
        + _mcq_cards(t100[50:75], 51, True)
        + "<div class='grp-bar'>12.4 Group D: Turing Machines, Halting/PCP/Rice &amp; P/NP/NPC Complexity (Q76–Q100)</div>"
        + _mcq_cards(t100[75:100], 76, True)
        + "</div>"
    )
    jobs.append(("12. 100 Unique Topic-Wise Practice & PYQ MCQs (Solved)", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_s12_mcqs.pdf"),
        "module_label": "TOPIC QUESTION BANK · 100 MCQs", "pill": "100 SOLVED · MIMP",
        "ch_tag": "CH 12", "ch_prio": "MIMP",
        "doc_title": "12. 100 Solved TOC Topic-Wise MCQs (40E / 40M / 20H)",
        "subtitle": "Automata Construction, Closure Properties, Pumping, Decidability & Complexity Practice Bank",
        "body_html": topic_html,
    }))

    # 13. 2 Full-Length Mock Tests x 50 Qs (= 100 Exam MCQs + Keys at end)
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
            f"<div class='grp-bar'>13.{m_i} BPSC TRE Level TOC Mock Test {m_i:02d} (50 Questions · 20E/20M/10H)</div>"
            + _mcq_cards(mk, 1, show_expl=False)
            + f"<div class='grp-bar' style='border-left-color:#059669;background:#ECFDF5;color:#065F46'>"
              f"Mock Test {m_i:02d} Answer Key (Q01–Q50)</div>"
            + f"<div class='ans-grid' style='column-span:all'>{''.join(key_cells)}</div>"
        )
    jobs.append(("13. Full-Length Mock Tests 01 & 02 (100 Exam MCQs + Keys)", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_s13_mocks.pdf"),
        "module_label": "MOCK TESTS · 100 EXAM QUESTIONS", "pill": "2 FULL MOCKS · MIMP",
        "ch_tag": "CH 13", "ch_prio": "MIMP",
        "doc_title": "13. BPSC TRE 4.0 TOC Full-Length Mock Tests 01 & 02 (100 Qs)",
        "subtitle": "Two 50-Question Mixed-Syllabus Timed Exam Simulators with Complete Answer Keys",
        "body_html": f"<div class='mcq-2col'>{''.join(mock_html_parts)}</div>",
    }))

    return jobs


def _build_toc_notes() -> None:
    os.makedirs(TOC_DIR, exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    mod_jobs = build_toc_module_jobs()
    hb_jobs = _exam_prep_jobs()
    all_jobs = mod_jobs + hb_jobs

    print(f"Rendering {len(all_jobs)} TOC Notes chunks via Chrome (4 workers)...")
    rendered = render_batch([j[2] for j in all_jobs], max_workers=4)

    for (title, _, _), (spdf, cnt) in zip(mod_jobs, rendered[:8]):
        if cnt != 1:
            print(f"WARNING: {title} rendered {cnt} pages (expected 1 page)!")

    merged_raw_p = os.path.join(TEMP_DIR, "_toc_merged_raw.pdf")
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
        tw_l.append((32, r.height - 14), "BPSC TRE 4.0 Computer Science  |  Theory of Computation  |  Rajkumar Sharma", font=f_reg, fontsize=7.8)
        tw_l.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)
        ptxt = f"Page {pi} of {tot_pages}"
        pw = f_bld.text_length(ptxt, fontsize=7.8)
        tw_r = pymupdf.TextWriter(r)
        tw_r.append((r.width - 32 - pw, r.height - 14), ptxt, font=f_bld, fontsize=7.8)
        tw_r.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)

    merged.save(merged_raw_p, garbage=3, deflate=True)

    portal_titles = {
        "01.": "01. Module 1: Intro, Closures & Chomsky",
        "02.": "02. Module 2: DFA, NFA, Min & Moore/Mealy",
        "03.": "03. Module 3: Regex, Arden's & Pumping Lemma",
        "04.": "04. Module 4: CFG, Ambiguity, CNF & GNF",
        "05.": "05. Module 5: PDA (DPDA vs NPDA) & CFLs",
        "06.": "06. Module 6: Turing Machines & Church-Turing",
        "07.": "07. Module 7: Halting, PCP, Rice & Decidable",
        "08.": "08. Module 8: Complexity P, NP, NPC & PSPACE",
    }
    subtopic_needles = {
        "01.": [("1.1 Alphabets, Closures & Apps", "1.1 Formal Languages"),
                ("1.2 Chomsky Types 0–3 & DFA SVG", "1.2 Chomsky Hierarchy")],
        "02.": [("2.1 DFA, NFA, eps-NFA & Minimization", "2.1 Deterministic"),
                ("2.2 Moore vs Mealy Machines", "2.2 Moore vs Mealy")],
        "03.": [("3.1 RE Laws, Arden's & Linear Grammars", "3.1 Regular Expressions"),
                ("3.2 Reg Closure, Pumping & Myhill-Nerode", "3.2 Closure Properties")],
        "04.": [("4.1 CFG, Derivations & Ambiguity", "4.1 CFG, Derivations"),
                ("4.2 Simplification, CNF & GNF Steps", "4.2 CFG Simplification")],
        "05.": [("5.1 7-Tuple PDA, DPDA vs NPDA + SVG", "5.1 Pushdown Automaton"),
                ("5.2 CFL Closures & Pumping Lemma", "5.2 CFL Closure Properties")],
        "06.": [("6.1 TM Model, Variants & Church Thesis", "6.1 Turing Machine Model"),
                ("6.2 TM Design, Recursive vs RE", "6.2 TM Construction")],
        "07.": [("7.1 Halting, PCP & Rice's Theorem", "7.1 Decidable vs Undecidable"),
                ("7.2 Decidability Grid & Reductions", "7.2 Language Family")],
        "08.": [("8.1 P, NP, NP-Hard, NPC, Cook & PSPACE", "8.1 Time/Space Complexity")],
    }

    toc_left: list[TocModule] = []
    toc_right: list[TocModule] = []
    bookmarks: list[list] = [[1, "BPSC TRE 4.0 TOC Syllabus Portal (Table of Contents)", 1]]
    bookmarks.append([1, "Part A: Modules 01–08 (Core TOC Syllabus)", sec_meta[0][2]])

    for title, prio, p1, cnt, tag in sec_meta[:8]:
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
        if int(prefix[:2]) <= 6:
            toc_left.append(card)
        else:
            toc_right.append(card)

    s09_p, s09_c = sec_meta[8][2], sec_meta[8][3]
    s10_p, s10_c = sec_meta[9][2], sec_meta[9][3]
    s11_p, s11_c = sec_meta[10][2], sec_meta[10][3]
    s12_p, s12_c = sec_meta[11][2], sec_meta[11][3]
    s13_p, s13_c = sec_meta[12][2], sec_meta[12][3]

    def _find_any(start_p, count, needle):
        for cp in range(start_p, min(tot_pages + 1, start_p + count)):
            yh = _find_y(merged, cp, needle, fallback=-1.0)
            if yh >= 0:
                return cp, yh
        return start_p, 0.0

    gb_p, gb_y = _find_any(s12_p, s12_c, "12.2 group b")
    gc_p, gc_y = _find_any(s12_p, s12_c, "12.3 group c")
    gd_p, gd_y = _find_any(s12_p, s12_c, "12.4 group d")
    mk2_p, mk2_y = _find_any(s13_p, s13_c, "13.2 bpsc tre")

    toc_right.append(TocModule(
        title="09–11. Theorems, 36 Probs, PYQs & Refs",
        parts_label=f"p.{s09_p}–{s12_p-1}",
        links=[
            TocLink("09. Chomsky, Closure & Decidability", s09_p, 0.0, False),
            TocLink("10. 36 Solved Conversions & Proofs", s10_p, 0.0, True),
            TocLink("11. Verified PYQs, Sprint & Refs", s11_p, 0.0, True),
        ],
    ))
    toc_right.append(TocModule(
        title="12–13. 100 Topic MCQs & 2 Mock Tests",
        parts_label=f"p.{s12_p}–{tot_pages}",
        links=[
            TocLink("12. 100 Topic-Wise Solved MCQs", s12_p, 0.0, False),
            TocLink("↳ Group B–D (RE, CFG/PDA, TM, P/NP)", gb_p, gb_y, True),
            TocLink("13. Mock Test 01 (50 Qs + Key)", s13_p, 0.0, False),
            TocLink("↳ Mock Test 02 (50 Qs + Key)", mk2_p, mk2_y, True),
        ],
    ))

    bookmarks.extend([
        [1, f"Part B: Theorems, 36 Constructions, PYQs & Refs (p.{s09_p})", s09_p],
        [2, f"09. Closure, Decidability & Theorem Reference (p.{s09_p})", s09_p],
        [2, f"10. 36 Solved Constructions & Proofs (p.{s10_p})", s10_p],
        [2, f"11. Verified PYQs, Sprint & Sources (p.{s11_p})", s11_p],
        [1, f"Part C: 100 Topic-Wise Solved MCQs (p.{s12_p})", s12_p],
        [2, f"12.1 Group A: Intro & DFA/NFA (p.{s12_p})", s12_p],
        [2, f"12.2 Group B: RE, Arden & Pumping (p.{gb_p})", gb_p],
        [2, f"12.3 Group C: CFG, CNF & PDA (p.{gc_p})", gc_p],
        [2, f"12.4 Group D: TM, Halting & Complexity (p.{gd_p})", gd_p],
        [1, f"Part D: Full-Length Mock Tests 01 & 02 (p.{s13_p})", s13_p],
        [2, f"13.1 Mock Test 01 + Answer Key (p.{s13_p})", s13_p],
        [2, f"13.2 Mock Test 02 + Answer Key (p.{mk2_p})", mk2_p],
    ])
    merged.close()

    toc_p = os.path.join(TEMP_DIR, "_toc_portal_toc.pdf")
    spec = TocSpec(
        subject_tag="TOC",
        priority_label="SUBJECT PRIORITY #11 • TOC",
        doc_title="Theory of Computation — Complete Study Material",
        subtitle="Table of Contents & Self-Study Portal: 9 Modules, Chomsky/Closures, 36 Solved Problems, PYQs, 100 MCQs & 2 Mocks",
        summary_title=f"Consolidated BPSC TRE 4.0 TOC Resource (13 Chapters · {tot_pages - 1} Content Pages):",
        summary_body=(
            "Covers Formal Languages, Chomsky Hierarchy, DFA/NFA/Minimization, Moore/Mealy, Regular Expressions & Arden's, "
            "CFG/CNF/GNF, PDA (DPDA vs NPDA), Turing Machines, Halting/PCP/Rice's Undecidability, P/NP/NPC & 200 MCQs."
        ),
        footer_subject="Theory of Computation",
        left_modules=toc_left,
        right_modules=toc_right,
        compact=True,
    )
    toc_pages = build_portal_toc_pdf(spec, total_pages=tot_pages, out_toc_pdf=toc_p, top_right_tag="CH 01 • MIMP")
    assert toc_pages == 1, f"TOC Portal wrapped to {toc_pages} pages!"

    out_notes = os.path.join(TOC_DIR, "TOC_Notes.pdf")
    res = splice_portal_and_bookmarks(merged_raw_p, toc_p, bookmarks, out_pdf=out_notes)
    print(f"BUILT {out_notes}: {res}")


def _build_toc_cheat() -> None:
    """Strictly 2 FULL A4 Pages Rapid-Revision Cheat Book covering Modules 1-9 + SVGs + PYQs."""
    cheat_html = f"""
    <style>
      @page {{ size: A4; margin: 11mm 9.5mm 11mm 9.5mm; }}
      .banner {{ padding: 7.5px 12px; margin-bottom: 5px; }}
      .banner h1 {{ font-size: 14.5pt; }}
      .sec-card {{ padding: 4.5px 7.5px; margin-bottom: 4.5px; }}
      .sec-hdr {{ margin-bottom: 2.5px; padding-bottom: 1.8px; }}
      .sec-hdr h2 {{ font-size: 9.5pt; }}
      .svg-box {{ padding: 2px; margin: 3px 0; }}
      table {{ font-size: 7.2pt; margin: 2.5px 0; }}
      th, td {{ padding: 2.1px 4px; }}
      ul.pts li {{ margin-bottom: 1.2px; font-size: 7.45pt; line-height: 1.21; }}
    </style>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>1. Formal Strings, Chomsky &amp; Finite Automata (M1, M2)</h2> {pb('MIMP')}</div>
        <ul class='pts'>
          <li><strong>Closures &amp; Counts:</strong> `|eps|=0`, `|{{eps}}|=1`, `|phi|=0`. `Sigma+ = Sigma* - {{eps}}`. `|Sigma|=2` len `<=n`: `2^(n+1)-1`.</li>
          <li><strong>FA Equivalence:</strong> `DFA == NFA == eps-NFA` (all recognize Regular Languages); Subset NFA&rarr;DFA worst case = `2^n`.</li>
          <li><strong>DFA Shortcuts:</strong> Mod-`k` div = `k` states; Substr `|w|+1`; `n`-th from right: NFA=`n+1`, DFA=`2^n`; Complement `~L` flips F keeping states!</li>
          <li><strong>Moore vs Mealy:</strong> Moore output = state only (`n+1` length); Mealy = state+input (`n` length).</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>2. Regular Expr, Arden, CFG, CNF &amp; GNF (M3, M4)</h2> {pb('MIMP')}</div>
        <ul class='pts'>
          <li><strong>Arden's Theorem {pb('PYQ')}:</strong> `R = Q + RP` (`eps not in P`) &rarr; `R = QP*`! (Left `R=Q+PR -> P*Q`).</li>
          <li><strong>Pumping &amp; Myhill-Nerode:</strong> Pumping is strictly a <strong>negative test</strong>; Myhill-Nerode equivalence index gives exact min DFA!</li>
          <li><strong>CFG Simplify Order:</strong> Remove `eps` &rarr; Unit (`A->B`) &rarr; Useless. <strong>Ambiguity:</strong> `&gt;=2` parse trees.</li>
          <li><strong>Normal Forms {pb('PYQ')}:</strong> <strong>CNF: `A -> BC | a`</strong> (`2n-1` steps, `CYK O(n^3)`); <strong>GNF: `A -> a alpha`</strong>.</li>
        </ul>
      </div>
    </div>
    {svg_chomsky_and_dfa()}
    <div class='sec-card' style='margin-bottom:0'><div class='sec-hdr'><h2>3. Complete Chomsky Hierarchy &amp; Language Classification Table (HIGHEST PYQ!)</h2> {pb('MIMP')}</div>
      <table>
        <tr><th>Type</th><th>Grammar Rule</th><th>Automaton</th><th>Priority</th><th>Canonical Examples &amp; Power Rule</th></tr>
        <tr><td><strong>Type 3 (Reg)</strong></td><td>`A -> aB | a` (RL)</td><td>FA (DFA == NFA)</td><td>{pcluster()}</td><td>Finite languages, `a^n b^m`, `(0+11)*`</td></tr>
        <tr><td><strong>Type 2 (CFL)</strong></td><td>`A -> gamma`</td><td>PDA (<strong>NPDA &gt; DPDA</strong>)</td><td>{pcluster()}</td><td>`a^n b^n` (DCFL), `wcw^R` (DCFL), `ww^R` (NPDA!)</td></tr>
        <tr><td><strong>Type 1 (CSL)</strong></td><td>`|alpha| <= |beta|`</td><td>LBA (`Linear Tape`)</td><td>{pcluster()}</td><td><strong>`a^n b^n c^n`</strong>, <strong>`ww`</strong>, <strong>`a^p` (prime)</strong>, `a^(n^2)`</td></tr>
        <tr><td><strong>Type 0 (RE)</strong></td><td>`alpha -> beta`</td><td>TM (`DTM == NDTM`)</td><td>{pcluster()}</td><td>`HALT_TM`, `A_TM`, `PCP` (Semi-decidable, NOT Rec!)</td></tr>
      </table>
    </div>
    <div style='page-break-before: always;'></div>
    {svg_pda_and_tm()}
    <div class='sec-card'><div class='sec-hdr'><h2>4. Closure Matrix, Decidability, Halting, PCP &amp; Rice's Theorem (M5–M7)</h2> {pb('MIMP')}</div>
      <table>
        <tr><th>Language / Decision Property</th><th>Regular</th><th>DCFL</th><th>CFL</th><th>Recursive</th><th>RE (TM)</th></tr>
        <tr><td><strong>Union (`U`) / Concat / `*`</strong></td><td>Yes</td><td>No</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
        <tr><td><strong>Intersection (`&cap;`) &amp; Complement (`~`)</strong></td><td>Yes / Yes</td><td>No / <strong>Yes (~)</strong></td><td><strong>NO / NO!</strong> (`&cap; Reg=Yes`)</td><td>Yes / Yes</td><td>Yes / <strong>NO (~)</strong></td></tr>
        <tr><td><strong>Membership / Emptiness / Finiteness</strong></td><td>Decidable</td><td>Decidable</td><td>Decidable</td><td>Undecidable</td><td>Semi (Mem only)</td></tr>
        <tr><td><strong>Equivalence (`L1 == L2?`) / Ambiguity</strong></td><td>Decidable</td><td>Eq: Dec / N/A</td><td><strong>UNDECIDABLE!</strong></td><td>Undecidable</td><td>Undecidable</td></tr>
      </table>
      <p style='font-size:7.6pt;margin:2.5px 0'><strong>Undecidability Keys {pb('PYQ')}:</strong> `L` is Recursive iff BOTH `L` &amp; `~L` are RE! <strong>Rice's Theorem:</strong> ANY non-trivial semantic property of `L(M)` is Undecidable (state-count is syntactic = Decidable). `PCP (|Sigma|>=2)` &amp; `HALT_TM` are RE-Undecidable.</p>
    </div>
    {svg_complexity_classes()}
    <div class='sec-card' style='margin-bottom:0'><div class='sec-hdr'><h2>5. Top 6 Verified BPSC / GATE / NET Rapid Revision MCQs (M1–M8)</h2> {pb('PYQ')}</div>
      <ol class='pts' style='font-size:7.35pt'>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>CFLs are NOT closed under?</strong> &rarr; <strong>Intersection &amp; Complement</strong> (Closed under `&cap; Regular`, Union, `*`).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>CNF production shape &amp; steps for length `n=5`?</strong> &rarr; `A -> BC | a` taking `2n-1 = 9` steps!</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Computability class of Halting Problem (`HALT_TM`)?</strong> &rarr; <strong>RE (Semi-Decidable) yet Undecidable</strong>.</li>
        <li>{srcbadge('GATE PYQ')} <strong>Solution to Arden's `R = a + R(bc)` &amp; if `L, ~L` are both RE?</strong> &rarr; `R = a(bc)*`; `L` is <strong>Recursive (Decidable)</strong>.</li>
        <li>{srcbadge('UGC NET PYQ')} <strong>NPDA vs DPDA power &amp; Moore output length?</strong> &rarr; `NPDA &gt; DPDA`; Moore emits `n + 1` outputs.</li>
        <li><strong>Why is Halting Problem NP-Hard yet NOT NP-Complete?</strong> &rarr; Undecidable (fails membership in NP!), though `SAT <=_p HALT`.</li>
      </ol>
    </div>"""

    out_cheat = os.path.join(TOC_DIR, "TOC_Cheat.pdf")
    render_batch([{
        "out_pdf": out_cheat,
        "module_label": "COMPLETE TOC CHEAT BOOK (MODULES 01–09)", "pill": "ALL 9 MODULES · MIMP",
        "ch_tag": "CH 01–09", "ch_prio": "MIMP",
        "doc_title": "BPSC TRE 4.0 Theory of Computation — Cheat Book",
        "subtitle": "Chomsky Hierarchy, DFA/NFA Shortcuts, Arden's, CNF/GNF, PDA, TM, Closure/Decidability & P/NP/NPC",
        "header_short": "BPSC TRE 4.0  |  Theory of Computation — Rapid Revision Cheat Book",
        "body_html": cheat_html,
    }], max_workers=1)

    with pymupdf.open(out_cheat) as dch:
        assert len(dch) == 2, f"TOC_Cheat.pdf spilled to {len(dch)} pages (expected strictly 2 pages)!"
        f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
        _stamp_top_right(dch[0], f_bld, "CH 01–04", "MIMP")
        _stamp_top_right(dch[1], f_bld, "CH 05–09", "MIMP")
        dch.set_toc([
            [1, "1. Chomsky Hierarchy, DFA/NFA, Moore/Mealy, Arden & CNF/GNF (M1–M4)", 1],
            [1, "2. PDA, TM, Closures, Decidability, Rice, Complexity & PYQs (M5–M9)", 2],
        ])
        tmp = out_cheat + ".tmp.pdf"
        dch.save(tmp, garbage=4, deflate=True)
    os.replace(tmp, out_cheat)
    with pymupdf.open(out_cheat) as dv:
        print(f"BUILT {out_cheat}: {len(dv)} pages, {os.path.getsize(out_cheat)/1048576:.2f} MB")


if __name__ == "__main__":
    _build_toc_notes()
    _build_toc_cheat()
    shutil.rmtree(TEMP_DIR, ignore_errors=True)
    print("TOC build finished and TEMP_DIR cleaned.")
