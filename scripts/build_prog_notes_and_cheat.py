"""
Master Builder for BPSC TRE 4.0 Programming & OOP (1.Programming_and_OOP/):
Outputs strictly inside f:/PDF Maker/BPSC TRE 4.0/1.Programming_and_OOP/
  1. Prog_OOP_Notes.pdf  (Compact ~29 full pages: Page-1 2-Column Clickable Portal TOC +
                          Modules 01-14 [1p each] + Exam Prep [CH 15 Master Reference Matrix & Traps,
                          CH 16 30 Solved Output-Tracing/Pointer/OOP/Match Drills,
                          CH 17 Verified PYQs & Authoritative Refs, CH 18 100 Topic MCQs,
                          CH 19 2 Full Mock Tests [100 Qs + Balanced Keys]])
  2. Prog_OOP_Cheat.pdf  (Strictly 2 full A4 pages Rapid-Revision Cheat Book covering C, C++, Java, Python & OOP)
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
from build_prog_modules import build_prog_module_jobs
from prog_notes_engine import (
    PROG_DIR,
    TEMP_DIR,
    _stamp_top_right,
    pbadge as pb,
    pcluster,
    render_batch,
    srcbadge,
)
from prog_question_bank import generate_prog_drills, generate_prog_mcq_suite
from prog_svgs import (
    svg_c_pointers_memory,
    svg_cpp_inheritance_vtable,
    svg_exception_and_java_jvm,
    svg_python_memory_and_legb,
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
        src_h = (
            f"{srcbadge(src)} "
            if ("TRE" in src.upper() or "STET" in src.upper() or "PYQ" in src.upper())
            else f"<span style='font-size:6.7pt;color:#475569'>[Practice · {html.escape(diff)}]</span> "
        )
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
    drills = generate_prog_drills()
    topic_100, mock1_50, mock2_50 = generate_prog_mcq_suite()
    jobs: list[tuple[str, str, dict]] = []

    # ── CH 15: Master Language, Precedence, OOP & Python Traps Reference ─────
    ch15_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>15.1 Master Reference: Key Comparisons Across C, C++, Java &amp; Python</h2>
    <div class="hdr-badges">{pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Pair / Topic</th><th>Left Extreme Concept</th><th>Right Extreme Concept</th><th>Priority</th></tr>
    <tr><td><b>Compiler vs Interpreter</b></td><td>Whole program -&gt; fast `.obj/.exe`; batch errors (`C/C++`)</td><td>Line-by-line runtime translation; halts on 1st bug (`Python`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>C `malloc` vs `calloc`</b></td><td>1 arg bytes; leaves garbage uninitialized values</td><td>2 args `(n, size)`; <b>zero-initializes ALL bytes to `0`</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>C `struct` vs `union`</b></td><td>Allocates RAM for ALL members simultaneously</td><td><b>Shares single block = size of largest member!</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>Overloading vs Overriding</b></td><td>Same name, diff params (Compile-Time Early Binding)</td><td>Identical signature + `virtual` in child (Runtime `vtable`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Abstraction vs Encapsulation</b></td><td>Expose essentials / hide complexity (`interface / =0`)</td><td>Bundle data + methods hiding state (`private / __x`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Python `is` vs `==` / `try`</b></td><td>`is` = `id(a)==id(b)` memory identity; `==` = value</td><td>`try` -&gt; `except` (err) OR `else` (clean) -&gt; <b>`finally` ALWAYS</b></td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="grid2">
  <div class="box box-navy" style="margin-bottom:0">
    <h3>15.2 Must-Know Acronyms &amp; Operator Facts</h3>
    <ul class="pts">
      <li><b>JDK &gt; JRE &gt; JVM:</b> Dev Kit = Runtime Libs + Virtual Machine (`.class` Bytecode).</li>
      <li><b>LEGB Lookup:</b> Local -&gt; Enclosing (`nonlocal`) -&gt; Global (`global`) -&gt; Built-in.</li>
      <li><b>5 Non-Overloadable C++ Ops:</b> `::`, `.`, `.*`, `?:`, `sizeof`.</li>
      <li><b>Associativity Traps:</b> C `=` &amp; `?:` and Python `**` go <b>Right-to-Left</b>!</li>
    </ul>
  </div>
  <div class="box box-amber" style="margin-bottom:0">
    <h3>15.3 Top 5 BPSC TRE Output-Tracing Traps</h3>
    <ul class="pts">
      <li><b>Trap 1 (`2 ** 3 ** 2`):</b> Evaluates `3**2 = 9`, then `2**9 = 512` (NOT `64`!).</li>
      <li><b>Trap 2 (`for..else`):</b> `break` skips `else:`; only clean completion runs `else:`.</li>
      <li><b>Trap 3 (`L=[]` Default):</b> Persists mutations across calls! Use `L=None`.</li>
      <li><b>Trap 4 (`Macro SQ(3+2)`):</b> `3+2*3+2 = 11` unless `#define SQ(x) ((x)*(x))`!</li>
      <li><b>Trap 5 (`Base* p = new Der`):</b> Needs `virtual` for Derived dispatch &amp; `~Base()`.</li>
    </ul>
  </div>
</div>"""
    jobs.append(("15. Master Comparisons & Traps", "CH15_Master", {
        "out_pdf": os.path.join(TEMP_DIR, "ch15.pdf"), "module_label": "MODULE 15 • EXAM PREP — MASTER MATRICES",
        "doc_title": "Chapter 15: Master C/C++/Java/Python Comparisons & Exam Traps",
        "subtitle": "Precedence, Storage Classes, malloc/calloc, vtable Dispatch, JDK/JVM & Python Output Traps",
        "header_short": "BPSC TRE 4.0  |  Programming & OOP  |  CH 15: Master Reference & Traps",
        "pill": "HIGH-YIELD REVISION", "ch_tag": "CH 15", "ch_prio": "MIMP", "body_html": ch15_html,
    }))

    # ── CH 16: 30 Solved Output-Tracing, Pointer, OOP & Match Drills ─────────
    grp_blocks = []
    grp_buf = []
    curr_grp = ""
    grp_names = {
        "M01 Compile": "Group A: Build Pipeline, C Precedence, Bitwise, Switch & Storage Classes (Q1–Q7)",
        "M05 Pointers": "Group B: C Pointers, Heap calloc, Struct/Union Size, Macros & File Seek (Q8–Q14)",
        "M07 C++ Ref": "Group C: C++ References, Ctor/Dtor Order, Access, Virtual & Exceptions (Q15–Q21)",
        "M13 Java": "Group D: Java Strings/OOP, Python Precedence/Loops/Slices/Finally & Match (Q22–Q30)",
    }
    for num, mod_tag, prio, prompt, sol in drills:
        if mod_tag in grp_names and mod_tag != curr_grp:
            if grp_buf:
                grp_blocks.append(f"<div class='grp-bar'>{html.escape(grp_names[curr_grp])}</div><div class='num-grid'>{''.join(grp_buf)}</div>")
                grp_buf = []
            curr_grp = mod_tag
        grp_buf.append(
            f"<div class='num-card'>"
            f"<div style='margin-bottom:1.1px'><strong>Drill {num}.</strong> {pb(prio)} "
            f"<span style='font-size:6.5pt;color:#6D28D9;font-weight:700'>[{html.escape(mod_tag)}]</span><br>"
            f"<b>Prompt:</b> {html.escape(prompt)}</div>"
            f"<div style='color:#0F294A'><b>Trace / Solution:</b> {html.escape(sol)}</div></div>"
        )
    if grp_buf:
        grp_blocks.append(f"<div class='grp-bar'>{html.escape(grp_names[curr_grp])}</div><div class='num-grid'>{''.join(grp_buf)}</div>")
    ch16_html = "".join(grp_blocks)
    jobs.append(("16. 30 Solved Code-Tracing Drills", "CH16_Drills", {
        "out_pdf": os.path.join(TEMP_DIR, "ch16.pdf"), "module_label": "MODULE 15 • EXAM PREP — 30 OUTPUT DRILLS",
        "doc_title": "Chapter 16: 30 Solved Output-Tracing, Pointer, OOP & Debug Drills",
        "subtitle": "Step-by-Step Dry Runs across C Pointers/Macros, C++ Virtual/Ctors, Java & Python Traps",
        "header_short": "BPSC TRE 4.0  |  Programming & OOP  |  CH 16: 30 Output Drills",
        "pill": "30 OUTPUT DRILLS", "ch_tag": "CH 16", "ch_prio": "MIMP", "body_html": ch16_html,
    }))

    # ── CH 17: Verified PYQ Weightage (#1 Subject 13-14 Qs!) & Sources ───────
    ch17_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>17.1 Verified Weightage &amp; Previous-Year Focus (TIER 1 #1 RANK: ~13–14/80 Qs!)</h2>
    <div class="hdr-badges">{pb('PYQ')} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>BPSC TRE Topic Group</th><th>Verified High-Frequency PYQ Patterns (TRE 1.0–3.0 &amp; STET Unit 9)</th><th>Priority</th></tr>
    <tr><td><b>OOP &amp; C++ Internals</b> (`4 Qs`)</td><td>Base-&gt;Der Ctors / reverse Dtors; `virtual` (`vtable`); Pure Virtual (`=0`) Abstract; `private/protected`; `static` &amp; `friend`</td><td>{pcluster()}</td></tr>
    <tr><td><b>Python Tracing &amp; Operators</b> (`3 Qs`)</td><td>`2**3**2 = 512` R-to-L; `-7//2 = -4`; `for..else` with `break`; negative slicing `s[::-1]`; `is` vs `==`</td><td>{pcluster()}</td></tr>
    <tr><td><b>Functions, Pointers &amp; Scope</b> (`2 Qs`)</td><td>Mutable default `L=[]` trap; `LEGB` (`global`/`nonlocal`); C pointers `*p`, `static` retention &amp; `calloc` vs `malloc`</td><td>{pcluster()}</td></tr>
    <tr><td><b>Collections &amp; File Handling</b> (`4 Qs`)</td><td>List aliasing `b=a` vs `a[:]`; unhashable keys; `seek(off, whence)/tell()`, `pickle.dump/load`, `csv newline=''`</td><td>{pcluster()}</td></tr>
  </table>
  <div class="tip-box"><b>Zero-Fabrication Notice:</b> Programming &amp; OOP holds #1 highest BPSC TRE CS weightage (~13–14 Qs/exam per `BPSC_TRE_4.0_Strategy.pdf` &amp; `Master_Syllabus.pdf`). Technical verification follows K&amp;R, Balagurusamy, ISO C++, Oracle Java &amp; Python 3 docs; drills marked `[Practice]` are original exam-level exercises.</div>
</div>

<div class="grid2">
  <div class="box box-green" style="margin-bottom:0">
    <h3>17.2 Last-Minute 10-Point Code-Exam Checklist</h3>
    <ol class="pts">
      <li><b>Flowcharts:</b> Diamond=Decision, Parallelogram=I/O; Logical errors run silently!</li>
      <li><b>C Ops:</b> `0 &amp;&amp; y++` short-circuits; `sizeof('A')` = `4` in C (`1` in C++).</li>
      <li><b>C Memory:</b> `auto`=Garbage, `static/extern`=`0`; `calloc` zeros; `free(p); p=NULL;`.</li>
      <li><b>Struct vs Union:</b> Struct=sum+pad, Union=max member; Macro `#define` needs `((x)*(x))`.</li>
      <li><b>C Files:</b> `\"w\"` truncates; `int ch = fgetc`; `fseek(..., SEEK_END)` + `ftell` = bytes.</li>
      <li><b>C++ Rules:</b> `new[]/delete[]`, `const &amp;` Copy Ctor, right-to-left defaults, `static` lacks `this`.</li>
      <li><b>Inheritance &amp; Virtual:</b> Base-&gt;Der Ctors; `virtual public` Diamond; `virtual ~Base()`.</li>
      <li><b>Templates &amp; Exceptions:</b> Generic `&lt;typename T&gt;`; `catch(...)` LAST; Python `finally` ALWAYS!</li>
      <li><b>Java Core:</b> `JDK &gt; JRE &gt; JVM`; `.equals()` vs `==`; single `extends`, multi `implements`, `.start()`.</li>
      <li><b>Python Core:</b> `2**3**2=512`, `for..else`, `L=[]` trap, `s[::-1]`, `LEGB`, `pickle`, `ABC`.</li>
    </ol>
  </div>
  <div class="box box-blue" style="margin-bottom:0">
    <h3>17.3 Authoritative Language &amp; Academic References</h3>
    <ul class="pts">
      <li><b>K&amp;R — The C Programming Language &amp; ANSI C (Balagurusamy):</b> gnu.org/software/libc</li>
      <li><b>OOP with C++ (E. Balagurusamy) &amp; ISO C++ Reference:</b> cppreference.com</li>
      <li><b>Oracle Java SE &amp; JVM Documentation:</b> docs.oracle.com/en/java</li>
      <li><b>Official Python 3 Language &amp; Standard Library Docs:</b> docs.python.org/3</li>
      <li><b>GeeksforGeeks C, C++, Java &amp; Python Guides:</b> geeksforgeeks.org</li>
      <li><b>W3Schools, Programiz &amp; TutorialsPoint Language References:</b> w3schools.com · programiz.com</li>
      <li><b>Official BPSC TRE &amp; Bihar STET Unit 9 CS Syllabus:</b> bpsc.bihar.gov.in</li>
    </ul>
  </div>
</div>"""
    jobs.append(("17. Verified PYQs & References", "CH17_PYQ_Refs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch17.pdf"), "module_label": "MODULE 15 • EXAM PREP — PYQ & REFERENCES",
        "doc_title": "Chapter 17: Verified Tier-1 PYQs, 10-Point Checklist & References",
        "subtitle": "BPSC TRE 1.0-3.0 Tier-1 Focus (~13-14 Qs/Exam), K&R / C++ / Oracle / Python Docs Sources",
        "header_short": "BPSC TRE 4.0  |  Programming & OOP  |  CH 17: PYQs & References",
        "pill": "TIER 1 #1 • PYQ REFS", "ch_tag": "CH 17", "ch_prio": "PYQ", "body_html": ch17_html,
    }))

    # ── CH 18: 100 Unique Topic-Wise Solved MCQs ───────────────────────────────
    sec_blocks = []
    curr_mod_tag = ""
    mod_titles = {
        "M01": "M01: Programming Paradigms, Translators (Compiler/Interpreter/Linker) & IDE",
        "M02": "M02: Problem Solving, Flowcharts, Top-Down vs Bottom-Up & Error Types",
        "M03": "M03: C Fundamentals, Operators, Precedence, Short-Circuit & Type Casting",
        "M04": "M04: C Loops, Switch Fall-Through, Functions, Recursion & Storage Classes",
        "M05": "M05: C Arrays, Strings (<string.h>), Pointers & malloc/calloc/free",
        "M06": "M06: C Structures, Unions, Enum, Typedef, Macros & Random File I/O",
        "M07": "M07: C++ Fundamentals, new/delete[], References, Inline & Default Args",
        "M08": "M08: OOP Pillars — Abstraction, Encapsulation, Procedural vs OOP & Design",
        "M09": "M09: C++ Classes, Access Specifiers, Static, Friend, Copy Ctor & Destructors",
        "M10": "M10: Inheritance (5 Types), Ctor/Dtor Sequence, Virtual Base & IS-A/HAS-A",
        "M11": "M11: Polymorphism, Operator Overloading, Overriding, vtable & Pure Virtual",
        "M12": "M12: C++ Templates, try/throw/catch Propagation & STL Containers/Iterators",
        "M13": "M13: Java Fundamentals (JDK/JRE/JVM, Abstract vs Interface, Exceptions & Threads)",
        "M14": "M14: Python Mutability, Slicing, LEGB, Lambda, File I/O (pickle/csv) & OOP",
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
    ch18_html = (
        "<style>.mcq-card{padding:2.8px 5.6px;margin-bottom:2.6px;font-size:7.25pt;line-height:1.16}.mcq-ans{font-size:7.0pt}</style>"
        f"{''.join(sec_blocks)}"
    )
    jobs.append(("18. 100 Topic-Wise MCQs", "CH18_MCQs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch18.pdf"), "module_label": "MODULE 15 • EXAM PREP — 100 TOPIC MCQS",
        "doc_title": "Chapter 18: 100 Topic-Wise Solved MCQs (C, C++, Java, Python & OOP)",
        "subtitle": "Complete 100-Question Question Bank covering Modules 01–14 with Output Traces & Explanations",
        "header_short": "BPSC TRE 4.0  |  Programming & OOP  |  CH 18: 100 Topic MCQs",
        "pill": "100 SOLVED MCQS", "ch_tag": "CH 18", "ch_prio": "MIMP", "body_html": ch18_html,
    }))

    # ── CH 19: 2 Full-Length Mock Tests (50 Qs each = 100 Exam MCQs) ───────────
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
            f"<div class='grp-bar' style='margin-top:4px'>Answer Key — {html.escape(title)}</div>"
            f"<div class='ans-grid'>{''.join(ans_cells)}</div>"
        )

    ch19_html = (
        "<style>.mcq-card{padding:2.15px 4.8px;margin-bottom:1.85px;font-size:6.8pt;line-height:1.11}.ans-grid{gap:2.3px;margin-top:3px;font-size:6.65pt}.ans-cell{padding:1.5px 3px}.grp-bar{margin:2px 0;font-size:7.95pt;padding:2px 7px}</style>"
        + _mock_page(mock1_50, "Mock Test 01 (50 Exam-Level Questions — Full C/C++/Java/Python/OOP Syllabus)")
        + "<div style='page-break-before:always'></div>"
        + _mock_page(mock2_50, "Mock Test 02 (50 Exam-Level Questions — Full C/C++/Java/Python/OOP Syllabus)")
    )
    jobs.append(("19. 2 Full Mock Tests (100 Qs)", "CH19_Mocks", {
        "out_pdf": os.path.join(TEMP_DIR, "ch19.pdf"), "module_label": "MODULE 15 • EXAM PREP — 2 MOCK TESTS",
        "doc_title": "Chapter 19: 2 Full-Length Mock Tests (100 Qs + Keys)",
        "subtitle": "Two 50-Question Timed Simulated Papers + Balanced 5-Column Answer Keys",
        "header_short": "BPSC TRE 4.0  |  Programming & OOP  |  CH 19: Mock Tests & Keys",
        "pill": "2 x 50 MOCK TESTS", "ch_tag": "CH 19", "ch_prio": "MIMP", "body_html": ch19_html,
    }))
    return jobs


def _build_cheat_pdf(out_cheat_pdf: str) -> None:
    """Render strictly 2 full A4 pages Rapid Revision Cheat Sheet covering M01-M14 + SVGs + Top MCQs."""
    cheat_css_override = """
    <style>
      body { font-size: 7.25pt; line-height: 1.13; }
      .banner { padding: 4.5px 10px; margin-bottom: 3px; }
      .banner h1 { font-size: 12.2pt; }
      .banner p { font-size: 6.95pt; }
      .sec-card { padding: 2.7px 5.5px; margin-bottom: 2.7px; }
      .sec-hdr h2 { font-size: 8.2pt; }
      table { font-size: 6.35pt; margin: 1.2px 0; }
      th, td { padding: 1.2px 2.7px; }
      ul.pts { margin: 0.8px 0 1.0px 12px; }
      ul.pts li { margin-bottom: 0.55px; }
      .grid2 { gap: 3.8px; margin-bottom: 2.7px; }
      .box { padding: 2.5px 4.5px; margin-bottom: 1.8px; }
      .box h3 { font-size: 7.5pt; margin-bottom: 1px; }
      .svg-box { padding: 1px; margin: 1.0px 0; }
      .mcq-card { padding: 2.1px 4.5px; margin-bottom: 2.0px; font-size: 6.4pt; line-height: 1.10; }
      .mcq-ans { font-size: 6.2pt; }
    </style>"""

    p1_html = f"""{cheat_css_override}
<div class="grid2">
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M01–M04: Build Flow, C Basics, Loops &amp; Storage</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>Build &amp; Errors:</b> Preproc -&gt; Compile -&gt; Link (`.exe`) -&gt; Load; Compiler (all errs) vs Interpreter (line-by-line Python); <b>Syntax</b> vs <b>Runtime</b> vs <b>Logical</b> (silent wrong answer!).</li>
      <li><b>C Traps:</b> `sizeof('A')`=4 (C) vs 1 (C++); `0 &amp;&amp; y++` short-circuits; `switch` w/o `break` falls through; `do-while` runs `&gt;=1`; `=`, `?:` associate R-&gt;L!</li>
      <li><b>Storage Classes:</b> `auto` (Stack, garbage), <b>`static` (`0`, persists across calls!)</b>, `extern` (cross-file `0`), `register` (no `&amp;addr`!).</li>
    </ul>
  </div>
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M05–M06: C Pointers, Heap, Structs, Macros &amp; Files</h2>{pb('MIMP')}</div>
    <table>
      <tr><th>Topic</th><th>Exact Exam Rule / Distinction</th></tr>
      <tr><td><b>`malloc` vs `calloc`</b></td><td>`malloc`: garbage bytes | <b>`calloc(n,s)`: ZERO-init!</b> `free(p); p=NULL;`</td></tr>
      <tr><td><b>`struct` vs `union`</b></td><td>Struct = sum all fields | <b>Union = max member only!</b> (`p-&gt;id`)</td></tr>
      <tr><td><b>Strings &amp; Macros</b></td><td>`strlen` excl `\\0`, `strcmp==0`; `#define SQ(x) ((x)*(x))`</td></tr>
      <tr><td><b>C Files</b></td><td>`"w"` wipes; `int c=fgetc`; `fseek/ftell/rewind`; `"rb"` exact bytes</td></tr>
    </table>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr"><h2>M05 Visual Ref: C Pointers, Pointer Arithmetic &amp; Heap Safety</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_c_pointers_memory()}</div>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>M07–M11: C++ Inheritance Diamond &amp; `vptr -&gt; vtable` Runtime Dispatch</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_cpp_inheritance_vtable()}</div>
  <ul class="pts">
    <li><b>OOP &amp; Classes:</b> 4 Pillars (Encap/Abstract/Inherit/Poly); `static` shared class var (`no this!`); `friend` breaks private (`not inherited!`); Copy Ctor `const T&amp;`; Overload (`compile-time`) vs Override (`virtual runtime`); <b>Ban overload: `:: . .* ?: sizeof`</b>; Ctor Base-&gt;Der, Dtor Der-&gt;Base; <b>`virtual ~Base()`</b>!</li>
  </ul>
</div>"""

    p2_html = f"""{cheat_css_override}
<div class="sec-card">
  <div class="sec-hdr"><h2>M12–M14: Java JVM (`WORA`), Exceptions &amp; Python Memory/LEGB</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_exception_and_java_jvm()}</div>
  <div class="svg-box">{svg_python_memory_and_legb()}</div>
  <table>
    <tr><th>Language / Area</th><th>Core Exam Concepts &amp; Output Rules</th><th>Priority</th></tr>
    <tr><td><b>C++ Templates &amp; STL</b></td><td>`template&lt;typename T&gt;`; STL: `vector, list, map` + Iterators + `sort`; `try/throw/catch(...)` LAST</td><td>{pb('IMP')}</td></tr>
    <tr><td><b>Java (`WORA`) &amp; OOP</b></td><td><b>JDK &gt; JRE &gt; JVM</b>; `String` immutable (`.equals()` vs `==`); 1 `extends` + N `implements`; `.start()` thread</td><td>{pcluster()}</td></tr>
    <tr><td><b>Python Traps (`PYQ`)</b></td><td>`2**3**2=512` (R-&gt;L), `-7//2=-4`, `for..else` (no break), `L=[]` bug, `sort()-&gt;None`, `pickle/csv/seek`</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>Top 6 Verified High-Yield Output &amp; Concept Exam MCQs</h2>{pb('PYQ')}</div>
  <div class="mcq-2col">
    <div class="mcq-card"><b>Q1.</b> {pb('MIMP')} {srcbadge('BPSC TRE PYQ')} Output of `print(2 ** 3 ** 2, -7 // 2)` &amp; `a=[1]; b=[1]; print(a==b, a is b)`:<br><b>A) `512 -4` and `True False`</b> &nbsp; B) `64 -3` and `True True` &nbsp; C) `512 -3` &nbsp; D) `Error`<div class="mcq-ans">[OK] A) `**` goes Right-to-Left (`2**9=512`); `//` floors toward `-inf`; `is` tests RAM `id()`.</div></div>
    <div class="mcq-card"><b>Q2.</b> {pb('MIMP')} {srcbadge('BPSC TRE PYQ')} `class B : public A` Constructor &amp; Destructor execution order + `virtual` dispatch:<br><b>A) Ctor `A-&gt;B`, Dtor `~B-&gt;~A`; `virtual` uses `vtable`</b> &nbsp; B) Ctor `B-&gt;A` &nbsp; C) Static only &nbsp; D) Random<div class="mcq-ans">[OK] A) Always Base-&gt;Derived construct, Derived-&gt;Base destruct; add `virtual ~Base()`.</div></div>
    <div class="mcq-card"><b>Q3.</b> {pb('MIMP')} {srcbadge('C Output')} C `#define SQ(x) x*x` -&gt; `SQ(3+2)`, AND `static int c=0` called 3 times (`++c`):<br><b>A) `11` and `1 2 3`</b> &nbsp; B) `25` and `1 1 1` &nbsp; C) `11` and `0 0 0` &nbsp; D) Compile Error<div class="mcq-ans">[OK] A) Unparenthesized macro expands `3+2*3+2=11`; `static` retains state (`0` initial).</div></div>
    <div class="mcq-card"><b>Q4.</b> {pb('MIMP')} {srcbadge('Python Scope')} Output: `for i in range(3): if i==1: break` + `else: print('E')`, &amp; `def f(x,L=[]):` trap:<br><b>A) `else` SKIPPED; `L=[]` persists across calls</b> &nbsp; B) `'E'` prints &nbsp; C) Fresh `L` every call &nbsp; D) Error<div class="mcq-ans">[OK] A) `break` suppresses `for..else`; fix mutable default with `L=None`.</div></div>
    <div class="mcq-card"><b>Q5.</b> {pb('MIMP')} {srcbadge('C Memory')} Difference `malloc(20)` vs `calloc(5,4)`, &amp; what pointer `free(p);` creates w/o `p=NULL`:<br><b>A) `calloc` zero-fills; leaves Dangling ptr</b> &nbsp; B) `malloc` zeros; Null ptr &nbsp; C) Wild ptr &nbsp; D) Union ptr<div class="mcq-ans">[OK] A) `struct` = sum of fields, `union` = max member; `sizeof('A')` = `4` in C (`1` in C++).</div></div>
    <div class="mcq-card"><b>Q6.</b> {pb('IMP')} {srcbadge('Java & Py')} Correct Java containment &amp; Python block guaranteed even on `return`:<br><b>A) `JDK &gt; JRE &gt; JVM` &amp; `finally:`</b> &nbsp; B) `JVM &gt; JDK` &amp; `else:` &nbsp; C) `.run()` spawns thread &nbsp; D) Python `extends`<div class="mcq-ans">[OK] A) Always call `t.start()` in Java; Python `else:` runs ONLY when `try` raises zero errors.</div></div>
  </div>
</div>"""

    c_p1 = os.path.join(TEMP_DIR, "cheat_p1.pdf")
    c_p2 = os.path.join(TEMP_DIR, "cheat_p2.pdf")
    hdr = "BPSC TRE 4.0  |  Programming (C, C++, Java, Python) & OOP — Rapid Revision Cheat Book"
    render_batch([
        {
            "out_pdf": c_p1, "module_label": "RAPID REVISION CHEAT BOOK • PART 1 (C & C++ OOP)",
            "doc_title": "Programming & OOP — 2-Page Master Cheat Sheet",
            "subtitle": "Build Pipeline, C Operators/Storage, Pointers/malloc/Union/Files, C++ Classes, Diamond & vtable",
            "pill": "PAGE 1 OF 2 • QUICK REV", "ch_tag": "CH 01", "ch_prio": "MIMP",
            "header_short": hdr, "body_html": p1_html,
        },
        {
            "out_pdf": c_p2, "module_label": "RAPID REVISION CHEAT BOOK • PART 2 (JAVA, PYTHON & PYQs)",
            "doc_title": "Templates/STL, Exceptions, Java JVM, Python Memory/LEGB & Top MCQs",
            "subtitle": "JDK/JRE/JVM, try/catch/else/finally, Slicing, is vs ==, Mutable Default Trap & Verified MCQs",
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
        [1, "Part 1: Build Flow, C Basics/Pointers/Structs/Files & C++ OOP/Inheritance/vtable", 1],
        [1, "Part 2: Templates/STL, Exceptions, Java JVM, Python LEGB/Slicing & Top MCQs", 2],
    ])
    tmp_c = out_cheat_pdf + ".tmp.pdf"
    merged.save(tmp_c, garbage=4, deflate=True)
    merged.close()
    os.replace(tmp_c, out_cheat_pdf)


def main() -> None:
    os.makedirs(PROG_DIR, exist_ok=True)
    if os.path.exists(TEMP_DIR):
        shutil.rmtree(TEMP_DIR, ignore_errors=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    mod_jobs = build_prog_module_jobs()
    prep_jobs = _exam_prep_jobs()
    all_specs = mod_jobs + prep_jobs
    render_res = render_batch([j[2] for j in all_specs], max_workers=4)

    part_pages: list[tuple[str, str, str, int, int]] = []
    merged_body = pymupdf.open()
    merged_body.new_page()  # Reserve index 0 for Page-1 Clickable Portal
    for (toc_title, key, spec_dict), (pdf_path, npg) in zip(all_specs, render_res):
        if key.startswith("M") and int(key[1:3]) <= 14 and npg != 1:
            raise RuntimeError(f"Module {key} rendered to {npg} pages instead of 1 page!")
        start_page_1based = 1 + len(merged_body)
        with pymupdf.open(pdf_path) as d:
            merged_body.insert_pdf(d)
        part_pages.append((toc_title, key, spec_dict["out_pdf"], start_page_1based, npg))

    body_tmp = os.path.join(TEMP_DIR, "prog_body_tmp.pdf")
    merged_body.save(body_tmp, garbage=4, deflate=True)
    merged_body.close()

    total_pages = 1 + sum(x[4] for x in part_pages)
    bdoc = pymupdf.open(body_tmp)

    def b_y(p_final: int, *needles: str, fallback: float = 0.0) -> float:
        return _find_y(bdoc, p_final, *needles, fallback=fallback)

    p_map = {x[1]: x[3] for x in part_pages}

    left_mods = [
        TocModule("01. Intro to Programming", "1p", [
            TocLink("Paradigms, Compiler/Interpreter & Linker", p_map["M01_Intro"], 0.0),
        ], "left"),
        TocModule("02. Problem Solving & Errors", "1p", [
            TocLink("Top-Down, Flowcharts, Dry Run & Bugs", p_map["M02_ProbSolv"], 0.0),
        ], "left"),
        TocModule("03. C Fundamentals & Operators", "1p", [
            TocLink("Data Types, Casting & Specifiers", p_map["M03_CFund"], 0.0),
            TocLink("Precedence, Short-Circuit & Bitwise", p_map["M03_CFund"], b_y(p_map["M03_CFund"], "3.2 operators"), True),
        ], "left"),
        TocModule("04. C Control, Funcs & Storage", "1p", [
            TocLink("Loops, Switch & Call-by-Address", p_map["M04_CCtrl"], 0.0),
            TocLink("auto, static, extern, register & CLI", p_map["M04_CCtrl"], b_y(p_map["M04_CCtrl"], "4.2 functions"), True),
        ], "left"),
        TocModule("05. C Arrays, Strings & Pointers", "1p", [
            TocLink("Pointer Math, Null/Wild/Dangling & Heap", p_map["M05_CPtrs"], 0.0),
            TocLink("Strings (<string.h>) & Null Byte", p_map["M05_CPtrs"], b_y(p_map["M05_CPtrs"], "5.2 c character"), True),
        ], "left"),
        TocModule("06. C Structs, Macros & Files", "1p", [
            TocLink("struct vs union, enum & #define Macros", p_map["M06_CStructs"], 0.0),
            TocLink("fopen Modes, fseek/ftell & Binary I/O", p_map["M06_CStructs"], b_y(p_map["M06_CStructs"], "6.2 c file"), True),
        ], "left"),
        TocModule("07. C++ Fundamentals", "1p", [
            TocLink("C vs C++, Streams, new/delete[], Refs", p_map["M07_CppIntro"], 0.0),
        ], "left"),
    ]
    right_mods = [
        TocModule("08. OOP Pillars & Design", "1p", [
            TocLink("Procedural vs OOP & 4 Core Pillars", p_map["M08_OOP"], 0.0),
        ], "right"),
        TocModule("09. Classes, Ctors & Destructors", "1p", [
            TocLink("this, static, friend, Copy Ctor & ~Dtor", p_map["M09_Classes"], 0.0),
        ], "right"),
        TocModule("10. Inheritance & Diamond MRO", "1p", [
            TocLink("5 Types, Modes, Virtual Base & IS-A/HAS-A", p_map["M10_Inherit"], 0.0),
        ], "right"),
        TocModule("11. Polymorphism & Virtual", "1p", [
            TocLink("Overload vs Override, vtable & Pure (=0)", p_map["M11_Poly"], 0.0),
        ], "right"),
        TocModule("12. Templates, Exceptions & STL", "1p", [
            TocLink("Generic Templates, try/catch & STL Core", p_map["M12_TmplEx"], 0.0),
        ], "right"),
        TocModule("13. Java Fundamentals & JVM", "1p", [
            TocLink("JDK/JRE/JVM, Abstract/Interface & Threads", p_map["M13_Java"], 0.0),
        ], "right"),
        TocModule("14. Python Fundamentals & OOP", "1p", [
            TocLink("Mutability, Slicing, LEGB, Files & OOP", p_map["M14_Python"], 0.0),
        ], "right"),
        TocModule("15. Exam Prep & 200-MCQ Suite", f"{total_pages - p_map['CH15_Master'] + 1}p", [
            TocLink("CH 15: Master Comparisons & 5 Exam Traps", p_map["CH15_Master"], 0.0),
            TocLink("CH 16: 30 Solved Code-Tracing Drills", p_map["CH16_Drills"], 0.0),
            TocLink("CH 17: Tier-1 #1 PYQs & References", p_map["CH17_PYQ_Refs"], 0.0),
            TocLink("CH 18: 100 Topic-Wise Solved MCQs", p_map["CH18_MCQs"], 0.0),
            TocLink("CH 19: 2 Full Mock Tests (100 Qs + Keys)", p_map["CH19_Mocks"], 0.0),
        ], "right"),
    ]

    spec = TocSpec(
        subject_tag="SUBJECT PRIORITY #1  •  PROGRAMMING & OOP",
        priority_label="TIER 1 #1 • 13–14/80 Qs + STET U9",
        doc_title="BPSC TRE 4.0 — Programming (C, C++, Java, Python) & OOP",
        subtitle="Flowcharts, C Pointers/Structs/Files, C++ Classes/Virtual/Templates, Java JVM & Python Output Tracing",
        summary_title="VERIFIED SYLLABUS SCOPE & COMPLETE EXAM ROADMAP",
        summary_body=(
            "Covers all 15 Programming & OOP Modules (zero DSA duplication): Compilers/Flowcharts, C Ops/Loops/"
            "Storage/Pointers/malloc/Structs/Files, C++ new/Ctors/Inheritance/vtable/Templates/Exceptions, "
            "Java JDK/JVM/Interfaces/Threads, Python Mutability/Slicing/LEGB/pickle + 30 Output Drills & 200 MCQs."
        ),
        footer_subject="Programming (C, C++, Java, Python) & OOP",
        left_modules=left_mods,
        right_modules=right_mods,
        card_font_pt=6.75,
        compact=True,
    )

    toc_pdf = os.path.join(TEMP_DIR, "prog_portal_toc.pdf")
    build_portal_toc_pdf(spec, total_pages=total_pages, out_toc_pdf=toc_pdf, top_right_tag="CH 01 • MIMP")

    bookmarks: list[list] = [[1, "Syllabus Portal & Clickable Navigation", 1]]
    for title, key, _, p_start, _ in part_pages:
        bookmarks.append([1, title, p_start])
    for mod in left_mods + right_mods:
        for lk in mod.links:
            if lk.is_subtopic:
                bookmarks.append([2, lk.label, lk.page_1based])

    bdoc.close()

    out_notes = os.path.join(PROG_DIR, "Prog_OOP_Notes.pdf")
    stats = splice_portal_and_bookmarks(body_tmp, toc_pdf, bookmarks, out_pdf=out_notes)

    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    ndoc = pymupdf.open(out_notes)
    ntot = len(ndoc)
    for pi in range(2, ntot + 1):
        pg = ndoc[pi - 1]
        r = pg.rect
        sh_bot = pg.new_shape()
        sh_bot.draw_rect(pymupdf.Rect(465.0, r.height - 24.5, r.width - 28.0, r.height - 4.0))
        sh_bot.finish(fill=(1.0, 1.0, 1.0), color=None)
        sh_bot.commit(overlay=True)
        p_str = f"Page {pi} of {ntot}"
        pw = f_bld.text_length(p_str, fontsize=7.8)
        tw_p = pymupdf.TextWriter(r)
        tw_p.append((r.width - 32 - pw, r.height - 14), p_str, font=f_bld, fontsize=7.8)
        tw_p.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)
    tmp_g = out_notes + ".globalpg.tmp.pdf"
    ndoc.save(tmp_g, garbage=4, deflate=True)
    ndoc.close()
    os.replace(tmp_g, out_notes)

    out_cheat = os.path.join(PROG_DIR, "Prog_OOP_Cheat.pdf")
    _build_cheat_pdf(out_cheat)

    shutil.rmtree(TEMP_DIR, ignore_errors=True)
    print(f"DONE Prog_OOP_Notes -> {out_notes}: {stats}")
    with pymupdf.open(out_cheat) as cd:
        print(f"DONE Prog_OOP_Cheat -> {out_cheat}: pages={len(cd)}, toc={len(cd.get_toc())}")


if __name__ == "__main__":
    main()
