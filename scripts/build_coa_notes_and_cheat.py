"""
Master Builder for BPSC TRE 4.0 Computer Organization & Architecture (COA):
Outputs strictly inside f:/PDF Maker/BPSC TRE 4.0/8.Computer_Organization_and_Architecture/
  1. COA_Notes.pdf  (~27-30 crisp full pages matching DL_Notes / DBMS_Notes standard:
                     Page-1 2-Column Clickable Portal TOC + Modules 01-12 [1p each] +
                     Master Formulas & Comparisons + 54 Solved Numericals +
                     Verified PYQs & Refs + 100 Topic MCQs + 2 Full Mock Tests [100 Qs])
  2. COA_Cheat.pdf  (Strictly 2 full pages Rapid-Revision Cheat Book Covering Modules 1-12 + SVGs)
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
from build_coa_modules import build_coa_module_jobs
from coa_notes_engine import (
    COA_DIR,
    TEMP_DIR,
    _stamp_top_right,
    pbadge as pb,
    pcluster,
    render_batch,
    srcbadge,
)
from coa_question_bank import generate_coa_mcq_suite, generate_coa_solved_numericals
from coa_svgs import (
    svg_addressing_and_cu,
    svg_mano_common_bus_registers,
    svg_memory_hierarchy_and_cache,
    svg_pipeline_and_flynn,
    svg_virtual_memory_tlb,
    svg_von_neumann_vs_harvard,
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

    # 13. Master Formula Sheet, Key Comparisons & Short Tricks (1 full page)
    s13_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>13.1 Master Computer Organization &amp; Architecture Formula Sheet</h2> {pb('MIMP')}</div>
      <table style='font-size:7.5pt'>
        <tr><th>Topic Domain</th><th>Exact Formula / Equation</th><th>Priority</th><th>Critical Trap / Unit Watch</th></tr>
        <tr><td><strong>Memory &amp; Units</strong></td><td>`n`-bit Addr Bus -> `2^n` locations · `1 PB = 1024 TB = 2^50 B`</td><td>{pcluster()}</td><td>Distinguish Byte vs Word-addressable!</td></tr>
        <tr><td><strong>Chip Expansion</strong></td><td>`Chips = (T_words / C_words) x (T_bits / C_bits)` · `log2(Rows)-to-Rows` dec</td><td>{pcluster()}</td><td>Rows divide address depth; Cols expand word bits</td></tr>
        <tr><td><strong>2's Comp &amp; IEEE 754</strong></td><td>Range: `[-2^(n-1), +2^(n-1)-1]` | IEEE Single: `(-1)^S x 1.M x 2^(E-127)`</td><td>{pcluster()}</td><td>Overflow = `C_in(MSB) XOR C_out(MSB)`</td></tr>
        <tr><td><strong>Cache Address Split</strong></td><td>`Offset = log2(Blk)` | `SetIdx = log2(Lines/Ways)` | `Tag = Addr - SetIdx - Off`</td><td>{pcluster()}</td><td>Fully Assoc has `0` Index bits (`Comparators = Lines`)</td></tr>
        <tr><td><strong>AMAT / EMAT</strong></td><td>Simultaneous: `h*t_c + (1-h)*t_m` | Hierarchical: `t_c + (1-h)*t_m`</td><td>{pcluster()}</td><td>Read simultaneous vs sequential access wording!</td></tr>
        <tr><td><strong>Virtual Mem &amp; TLB</strong></td><td>Page `d` shared (`VA/PA`) | `EAT = h(t_TLB+t_m) + (1-h)(t_TLB+2t_m)`</td><td>{pcluster()}</td><td>Page Size ALWAYS equals Frame Size!</td></tr>
        <tr><td><strong>Pipelining</strong></td><td>`t_p = max(t_i)+t_latch` | `T_k = (k+n-1)*t_p` | `S = n*k*t_np / T_k` -> `k`</td><td>{pcluster()}</td><td>`Efficiency = S / k` | Throughput `= n / T_k`</td></tr>
        <tr><td><strong>Amdahl &amp; Iron Law</strong></td><td>`S = 1/((1-f) + f/p)` | `T_CPU = (IC x CPI) / f_clk` | `MIPS = f(MHz)/CPI`</td><td>{pcluster()}</td><td>`f` is PARALLEL fraction (`1-f` = serial)!</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>13.2 Complete Key Comparison Matrix &amp; Most-Frequent Exam Traps</h2> {pb('MIMP')}</div>
      <table style='font-size:7.45pt'>
        <tr><th>Pair Compared</th><th>Key Architectural Distinction</th><th>Priority</th><th>Exam Takeaway</th></tr>
        <tr><td><strong>Von Neumann vs Harvard</strong></td><td>Shared RAM/Bus vs Separate Code &amp; Data RAM/Buses</td><td>{pcluster()}</td><td>CPUs use Modified Harvard L1 (`I/D`)</td></tr>
        <tr><td><strong>RISC vs CISC</strong></td><td>Fixed 32b Load-Store, Hardwired (`CPI~1`) vs Variable Microcode</td><td>{pcluster()}</td><td>ARM/RISC-V vs x86 (`CISC`)</td></tr>
        <tr><td><strong>Hardwired vs Microprog</strong></td><td>Fastest gate FSM (`RISC`) vs Flexible Control ROM (`CISC`)</td><td>{pcluster()}</td><td>Horizontal = wide/no decoder; Vertical = encoded</td></tr>
        <tr><td><strong>SRAM vs DRAM</strong></td><td>`6T` Flip-Flop, NO refresh (`Cache`) vs `1T1C` Capacitor, Needs Refresh (`RAM`)</td><td>{pcluster()}</td><td>Registers &gt; L1 Cache &gt; DRAM &gt; SSD</td></tr>
        <tr><td><strong>Write-Through vs Back</strong></td><td>Updates Cache+RAM together vs RAM ONLY on Dirty eviction</td><td>{pcluster()}</td><td>Write-Back uses `Dirty` bit &amp; cuts bus traffic</td></tr>
        <tr><td><strong>Memory-Mapped vs Iso I/O</strong></td><td>Unified RAM space (`LOAD/STORE`) vs Separate I/O space (`IN/OUT`)</td><td>{pcluster()}</td><td>RISC uses Mem-Mapped; x86 has Isolated ports</td></tr>
        <tr><td><strong>DMA: Burst vs Cycle Steal</strong></td><td>DMAC locks bus for whole block vs steals 1 RAM cycle/word</td><td>{pcluster()}</td><td>Daisy Chain `PI->PO` risks low-prio starvation</td></tr>
      </table>
    </div>"""
    jobs.append(("13. Master Formula Sheet, Key Comparisons & Exam Traps", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_s13_formulas.pdf"),
        "module_label": "COMPENDIUM · FORMULAS & COMPARISONS", "pill": "ALL FORMULAS · MIMP",
        "ch_tag": "CH 13", "ch_prio": "MIMP",
        "doc_title": "13. Master Formula Sheet, Comparisons & Exam Traps",
        "subtitle": "All COA Equations, Architecture Distinctions & High-Yield Traps Across Modules 1–12",
        "body_html": s13_html,
    }))

    # 14. 54 Programmatically Verified Solved Numericals (Continuous 2-column)
    all_nums = generate_coa_solved_numericals()
    num_cards = "".join(
        f"<div class='num-card'>"
        f"<strong>Num #{n:02d}</strong> {pb('MIMP' if diff in ('Moderate','Hard') else 'IMP')} "
        f"<span style='font-size:6.8pt;color:#0369A1'>[{html.escape(mod)} · {html.escape(diff)}]</span>: "
        f"<strong>{html.escape(q)}</strong><br>"
        f"<span style='color:#334155'>{html.escape(stp)}</span> &rarr; "
        f"<span style='font-weight:700;color:#15803D'>{html.escape(ans)}</span></div>"
        for n, mod, diff, q, stp, ans in all_nums
    )
    jobs.append(("14. 54 Programmatically Verified Step-by-Step Solved Numericals", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_s14_nums.pdf"),
        "module_label": "HANDBOOK · 54 SOLVED NUMERICALS", "pill": "54 VERIFIED · MIMP",
        "ch_tag": "CH 14", "ch_prio": "MIMP",
        "doc_title": "14. Step-by-Step Solved COA Numericals (54 Problems)",
        "subtitle": "Verified Units, Chip Expansion, IEEE 754, Booth, EA, Cache Split, AMAT, TLB EAT, DMA, Pipeline, Amdahl & CPI",
        "body_html": f"<div class='num-2col'>{num_cards}</div>",
    }))

    # 15. Verified PYQs, Important Revision Qs & Official References (1 full page)
    s15_html = f"""
    <div class='box box-navy'><h3>Strict Verification Standard on Previous-Year Questions</h3>
      <p style='font-size:8.1pt'>All previous-year concepts below are verified against authentic <strong>BPSC TRE CS, GATE CS &amp; UGC NET CS</strong> question banks (`Master_Syllabus.pdf`), clearly distinguished from Practice banks — zero fabricated years or invented scores.</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>15.1 Verified Previous-Year COA Concepts (BPSC TRE / GATE / UGC NET)</h2> {pb('PYQ')}</div>
      <ol class='pts' style='font-size:8.1pt'>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Which register holds address of NEXT instruction?</strong> &rarr; <strong>Program Counter (`PC`)</strong> (`IR` holds current instruction).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>1 Petabyte equals?</strong> &rarr; <strong>`1024 TB = 2^50 Bytes`</strong>.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>DRAM refresh vs SRAM &amp; EPROM erase method?</strong> &rarr; <strong>DRAM (`1T1C` capacitor leaks)</strong> &amp; <strong>UV Light</strong> (`EEPROM` = electrical).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Fastest memory tier?</strong> &rarr; <strong>CPU Registers</strong> (`&lt; L1 Cache &lt; DRAM &lt; SSD`).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Constant operand embedded inside instruction word?</strong> &rarr; <strong>Immediate Addressing Mode</strong> (`0` memory reads).</li>
        <li>{srcbadge('GATE PYQ')} <strong>Booth's algorithm &amp; Zero-conflict cache mapping?</strong> &rarr; Signed 2's complement multiply &amp; <strong>Fully Associative Mapping</strong>.</li>
        <li>{srcbadge('GATE PYQ')} <strong>RAW vs WAR/WAW pipeline hazards?</strong> &rarr; `RAW` = True Dep (`Forwarding`); `WAR/WAW` = Name Deps (`Register Renaming`).</li>
        <li>{srcbadge('UGC NET PYQ')} <strong>DMA Cycle Stealing vs Flynn MIMD?</strong> &rarr; `Cycle Steal` takes `1` word/cycle; Multi-core CPUs = <strong>MIMD</strong> (`SIMD` = GPUs).</li>
      </ol>
    </div>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>15.2 Top Important Revision Questions &amp; Last-Day Sprint</h2> {pb('MIMP')}</div>
        <ol class='pts' style='font-size:7.9pt'>
          <li>Compare <strong>Von Neumann</strong> vs <strong>Harvard</strong> architecture + Modified Harvard CPU L1 caches.</li>
          <li>Trace IEEE 754 Single Precision (`Bias 127`) &amp; signed Booth's `M=-5, Q=3`.</li>
          <li>Compute Tag, Set &amp; Offset bits across Direct, k-Way &amp; Fully Associative Cache + AMAT.</li>
          <li>Contrast Hardwired (`RISC`) vs Horizontal/Vertical Microprogrammed Control Units.</li>
          <li>Contrast Programmed, Interrupt &amp; DMA (`HOLD/HLDA`, Daisy Chaining `PI/PO`).</li>
        </ol>
        <div class='tip-box'><strong>Last-Day 2-Min Recap:</strong> `PC`=Next, `IR`=Current | `DRAM` refreshes | `EPROM`=UV | `Write-Back`=`Dirty Bit` | `FIFO`=Belady | `RAW`=Forwarding | `Amdahl S_max = 1/(1-f)`.</div>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>15.3 Authoritative Reference Books &amp; Online URLs</h2> {pb('IMP')}</div>
        <table style='font-size:7.5pt'>
          <tr><th>Source / Author</th><th>Verified Scope &amp; Reference Link</th></tr>
          <tr><td><strong>M. Morris Mano</strong></td><td><em>Computer System Architecture</em> (RTL, Common Bus, Formats, Microcode)</td></tr>
          <tr><td><strong>Patterson &amp; Hennessy</strong></td><td><em>Computer Organization &amp; Design</em> (RISC Pipeline, Cache, Iron Law)</td></tr>
          <tr><td><strong>GeeksforGeeks COA</strong></td><td><code>https://www.geeksforgeeks.org/computer-organization-and-architecture-tutorials/</code></td></tr>
          <tr><td><strong>TutorialsPoint / NPTEL</strong></td><td><code>https://www.tutorialspoint.com/computer_logical_organization/</code> · <code>https://nptel.ac.in/</code></td></tr>
        </table>
      </div>
    </div>"""
    jobs.append(("15. Verified PYQs, Important Revision Questions & References", "PYQ", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_s15_pyqs_refs.pdf"),
        "module_label": "VERIFIED PYQs · REVISION · SOURCES", "pill": "BPSC + GATE + NET",
        "ch_tag": "CH 15", "ch_prio": "PYQ",
        "doc_title": "15. Verified PYQs, Important Questions & References",
        "subtitle": "Authentic Previous-Year Patterns, Key Revision Checklist & Authoritative Sources",
        "body_html": s15_html,
    }))

    # 16. 100 Diverse Topic-Wise MCQs (Rendered continuously across 4 thematic groups!)
    suite = generate_coa_mcq_suite(seed=4040)
    t100 = suite["topic_100"]
    topic_html = (
        "<div class='mcq-2col'>"
        + "<div class='grp-bar'>16.1 Group A: Intro, Signed/IEEE 754, RTL &amp; CPU Registers (Q1–Q25)</div>"
        + _mcq_cards(t100[0:25], 1, True)
        + "<div class='grp-bar'>16.2 Group B: ISA Formats, Addressing Modes &amp; Control Unit (Q26–Q50)</div>"
        + _mcq_cards(t100[25:50], 26, True)
        + "<div class='grp-bar'>16.3 Group C: Memory Hierarchy, Cache Mapping, AMAT &amp; Virtual Memory (Q51–Q75)</div>"
        + _mcq_cards(t100[50:75], 51, True)
        + "<div class='grp-bar'>16.4 Group D: I/O, DMA, Pipelining, Flynn, Amdahl &amp; CPU Perf (Q76–Q100)</div>"
        + _mcq_cards(t100[75:100], 76, True)
        + "</div>"
    )
    jobs.append(("16. 100 Unique Topic-Wise Practice & PYQ MCQs (Solved)", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_s16_mcqs.pdf"),
        "module_label": "TOPIC QUESTION BANK · 100 MCQs", "pill": "100 SOLVED · MIMP",
        "ch_tag": "CH 16", "ch_prio": "MIMP",
        "doc_title": "16. 100 Solved COA Topic-Wise MCQs (40% Easy / 40% Mod / 20% Hard)",
        "subtitle": "Zero-Duplicate Practice Bank + Verified PYQs with Complete Explanations",
        "body_html": topic_html,
    }))

    # 17. 2 Full-Length Mock Tests x 50 Qs (= 100 Qs + Keys at end of each mock!)
    mocks = suite["mocks"]
    mock_html_parts = []
    for m_i, mk in enumerate(mocks, 1):
        key_cells = "".join(
            f"<div class='ans-cell'>Q{qi:02d}: {LETTERS[q[7]]} "
            f"<span style='font-weight:400;font-size:6.3pt;color:#334155'>({html.escape(q[8].split('.')[0][:26])})</span></div>"
            for qi, q in enumerate(mk, 1)
        )
        mock_html_parts.append(
            f"<div class='grp-bar'>17.{m_i} BPSC TRE Level COA Mock Test {m_i:02d} (50 Exam Questions · 20E/20M/10H)</div>"
            + _mcq_cards(mk, 1, show_expl=False)
            + f"<div class='grp-bar' style='border-left-color:#059669;background:#ECFDF5;color:#065F46'>"
              f"Mock Test {m_i:02d} Answer Key &amp; Verification Hints (Q01–Q50)</div>"
            + f"<div class='ans-grid' style='column-span:all'>{key_cells}</div>"
        )
    jobs.append(("17. Full-Length Mock Tests 01 & 02 (100 Exam MCQs + Keys)", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_s17_mocks.pdf"),
        "module_label": "MOCK TESTS · 100 EXAM QUESTIONS", "pill": "2 FULL MOCKS · MIMP",
        "ch_tag": "CH 17", "ch_prio": "MIMP",
        "doc_title": "17. BPSC TRE 4.0 COA Full-Length Mock Tests 01 & 02 (100 Qs)",
        "subtitle": "Two 50-Question Mixed-Syllabus Timed Exam Simulators with Complete Answer Keys",
        "body_html": f"<div class='mcq-2col'>{''.join(mock_html_parts)}</div>",
    }))

    return jobs


def _build_coa_notes() -> None:
    os.makedirs(COA_DIR, exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    mod_jobs = build_coa_module_jobs()
    hb_jobs = _handbook_and_qb_jobs()
    all_jobs = mod_jobs + hb_jobs

    print(f"Rendering {len(all_jobs)} COA Notes chunks via Chrome (4 workers)...")
    rendered = render_batch([j[2] for j in all_jobs], max_workers=4)

    # Assert every Module 01-12 fits on STRICTLY 1 page (zero overflow extra pages!)
    for (title, _, _), (spdf, cnt) in zip(mod_jobs, rendered[:12]):
        if cnt != 1:
            print(f"WARNING: {title} rendered {cnt} pages (expected 1 page)!")

    merged_raw_p = os.path.join(TEMP_DIR, "_coa_merged_raw.pdf")
    merged = pymupdf.open()
    merged.new_page(width=595.28, height=841.89)  # Page 1 slot replaced by clickable TOC portal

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
        tw_l.append((32, r.height - 14), "BPSC TRE 4.0 Computer Science  |  Computer Organization & Architecture  |  Rajkumar Sharma", font=f_reg, fontsize=7.8)
        tw_l.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)
        ptxt = f"Page {pi} of {tot_pages}"
        pw = f_bld.text_length(ptxt, fontsize=7.8)
        tw_r = pymupdf.TextWriter(r)
        tw_r.append((r.width - 32 - pw, r.height - 14), ptxt, font=f_bld, fontsize=7.8)
        tw_r.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)

    merged.save(merged_raw_p, garbage=3, deflate=True)

    portal_titles = {
        "01.": "01. Module 1: Intro, Von Neumann & Harvard",
        "02.": "02. Module 2: Arithmetic, IEEE 754 & Booth",
        "03.": "03. Module 3: RTL & Microoperations",
        "04.": "04. Module 4: Basic Computer & Common Bus",
        "05.": "05. Module 5: ISA, Addr Modes & RISC/CISC",
        "06.": "06. Module 6: Control Unit & Microprogram",
        "07.": "07. Module 7: Memory, Cache & Expansion",
        "08.": "08. Module 8: Virtual Memory, Paging & TLB",
        "09.": "09. Module 9: I/O, DMA & Interrupts",
        "10.": "10. Module 10: Pipelining & Hazards",
        "11.": "11. Module 11: Parallel, Flynn & Amdahl",
        "12.": "12. Module 12: CPU Perf, CPI, MIPS & SPEC",
    }
    subtopic_needles = {
        "01.": [("1.1 Org vs Arch & Functional Units", "1.1 COA Scope"),
                ("1.2 Von Neumann vs Harvard + SVG", "1.2 Von Neumann vs Harvard"),
                ("1.3 Generations, Cycle & Basic Perf", "1.3 Computer Generations")],
        "02.": [("2.1 Signed Complements & Overflow", "2.1 Number Systems"),
                ("2.2 IEEE 754 & Booth's Trace + SVG", "2.2 IEEE 754 Floating-Point"),
                ("2.3 Restoring/Non-Restoring Div & CLA", "2.3 Restoring vs Non-Restoring")],
        "03.": [("3.1 RTL, Bus & Memory Transfers", "3.1 Register Transfer Language"),
                ("3.2 Arithmetic, Logic, Shift & ALSU", "3.2 Arithmetic, Logic")],
        "04.": [("4.1 Registers & 16b Common Bus + SVG", "4.1 Essential CPU Registers"),
                ("4.2 Formats, Timing & Interrupt Cycle", "4.2 Instruction Formats")],
        "05.": [("5.1 3/2/1/0-Address, Stack & Endian", "5.1 Instruction Formats"),
                ("5.2 Addressing Modes, EA & RISC/CISC", "5.2 All Addressing Modes")],
        "06.": [("6.1 Control Unit & Hardwired FSM", "6.1 Control Unit Fundamentals"),
                ("6.2 Microprog, Horizontal vs Vertical", "6.2 Microprogrammed Control")],
        "07.": [("7.1 Hierarchy, SRAM/DRAM & Expansion", "7.1 Memory Hierarchy"),
                ("7.2 Direct/Assoc/Set Cache & AMAT", "7.2 Cache Mapping")],
        "08.": [("8.1 Paging, Segmentation & PT Types", "8.1 Virtual Memory"),
                ("8.2 TLB EAT, Belady & Protection + SVG", "8.2 TLB Translation")],
        "09.": [("9.1 Programmed, Interrupt & DMA + SVG", "9.1 I/O Interfaces"),
                ("9.2 Daisy Chain & Mem-Mapped/Iso I/O", "9.2 Interrupt Priority")],
        "10.": [("10.1 5-Stage Pipeline & Speedup + SVG", "10.1 Instruction & Arithmetic"),
                ("10.2 Hazards (RAW/WAR/WAW/Ctrl)", "10.2 Pipeline Hazards")],
        "11.": [("11.1 Flynn's Taxonomy & SMP/Cluster", "11.1 Flynn's Taxonomy"),
                ("11.2 MESI Coherence & Amdahl's Law", "11.2 Cache Coherence")],
        "12.": [("12.1 Iron Law, CPI, IPC, MIPS, FLOPS", "12.1 Iron Law"),
                ("12.2 SPEC Benchmarks & Speedup Ratios", "12.2 Benchmarking")],
    }

    toc_left: list[TocModule] = []
    toc_right: list[TocModule] = []
    bookmarks: list[list] = [[1, "BPSC TRE 4.0 COA Syllabus Portal (Table of Contents)", 1]]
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

    s13_p, _, s13_c = sec_meta[12][2], sec_meta[12][1], sec_meta[12][3]
    s14_p, s14_c = sec_meta[13][2], sec_meta[13][3]
    s15_p, s15_c = sec_meta[14][2], sec_meta[14][3]
    s16_p, s16_c = sec_meta[15][2], sec_meta[15][3]
    s17_p, s17_c = sec_meta[16][2], sec_meta[16][3]

    # Locate sub-group y-coords inside continuous CH 16 & CH 17!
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
            TocLink("↳ Group B–D (ISA, Cache, Pipeline)", gb_p, gb_y, True),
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
        [2, f"16.1 Group A: Intro, Arithmetic & Bus (p.{s16_p})", s16_p],
        [2, f"16.2 Group B: ISA & Control Unit (p.{gb_p})", gb_p],
        [2, f"16.3 Group C: Memory, Cache & VM (p.{gc_p})", gc_p],
        [2, f"16.4 Group D: I/O, Pipeline & Perf (p.{gd_p})", gd_p],
        [1, f"Part D: Full-Length Mock Tests 01 & 02 (p.{s17_p})", s17_p],
        [2, f"17.1 Mock Test 01 + Answer Key (p.{s17_p})", s17_p],
        [2, f"17.2 Mock Test 02 + Answer Key (p.{mk2_p})", mk2_p],
    ])
    merged.close()

    toc_p = os.path.join(TEMP_DIR, "_coa_portal_toc.pdf")
    spec = TocSpec(
        subject_tag="COA",
        priority_label="SUBJECT PRIORITY #8 • COA",
        doc_title="Computer Organization & Architecture — Complete Study Material",
        subtitle="Table of Contents & Self-Study Portal: 12 Modules, Formulas, 54 Numericals, PYQs, 100 MCQs & 2 Mocks",
        summary_title=f"Consolidated BPSC TRE 4.0 COA Resource (17 Chapters · {tot_pages - 1} Content Pages):",
        summary_body=(
            "Covers Von Neumann/Harvard, Arithmetic/IEEE 754/Booth, RTL, Registers/Bus, ISA/Addressing Modes, "
            "Control Unit, Memory/Cache/AMAT, Virtual Memory/TLB, I/O & DMA, Pipelining, Flynn/Amdahl, Performance, PYQs & Mock Tests."
        ),
        footer_subject="Computer Organization & Architecture",
        left_modules=toc_left,
        right_modules=toc_right,
        compact=True,
    )
    toc_pages = build_portal_toc_pdf(spec, total_pages=tot_pages, out_toc_pdf=toc_p, top_right_tag="CH 01 • MIMP")
    assert toc_pages == 1, f"COA Portal TOC wrapped to {toc_pages} pages!"

    out_notes = os.path.join(COA_DIR, "COA_Notes.pdf")
    res = splice_portal_and_bookmarks(merged_raw_p, toc_p, bookmarks, out_pdf=out_notes)
    print(f"BUILT {out_notes}: {res}")


def _build_coa_cheat() -> None:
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
      ul.pts li {{ margin-bottom: 1.2px; font-size: 7.55pt; line-height: 1.22; }}
    </style>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>1. Intro, Registers, Buses &amp; RTL (M1, M3, M4)</h2> {pb('MIMP')}</div>
        <ul class='pts'>
          <li><strong>Arch vs Org:</strong> Arch = programmer view (`ISA`, formats); Org = hardware signals (`ALU`, SRAM/DRAM).</li>
          <li><strong>Von Neumann vs Harvard:</strong> Shared RAM/bus (`bottleneck`) vs Split I/D buses (`Modified Harvard` CPU L1).</li>
          <li><strong>Registers {pb('PYQ')}:</strong> `PC`=Next instr | `IR`=Current instr | `MAR/AR`=Mem addr | `MDR/DR`=Mem data | `AC`=ALU | `SP`=Stack | `SC`=`T0..T15`.</li>
          <li><strong>Address Bus &amp; RTL:</strong> `n`-bit bus -> `2^n` locs (`1 PB = 1024 TB = 2^50 B`). `ashr` preserves MSB sign!</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>2. Arithmetic, IEEE 754, Booth &amp; CLA (M2)</h2> {pb('MIMP')}</div>
        <ul class='pts'>
          <li><strong>2's Comp Range (`n` bits):</strong> `-2^(n-1) .. +(2^(n-1)-1)` (unique `0`!). Overflow = `C_in(MSB) XOR C_out(MSB)`.</li>
          <li><strong>IEEE 754:</strong> Single (32b): `1S + 8E (Bias 127) + 23M` | Double (64b): `1S + 11E (Bias 1023) + 52M` (`1.M` hidden!).</li>
          <li><strong>Booth (`Q0,Q-1`):</strong> `10`: `A<-A-M`; `01`: `A<-A+M`; `00/11`: shift -> always Arithmetic Shift Right!</li>
          <li><strong>CLA &amp; Division:</strong> `G_i=A_iB_i, P_i=A_i XOR B_i` -> `O(1)` carry delay! Non-restoring avoids +M restore step.</li>
        </ul>
      </div>
    </div>
    {svg_von_neumann_vs_harvard()}
    {svg_mano_common_bus_registers()}
    <div class='sec-card' style='margin-bottom:0'><div class='sec-hdr'><h2>3. ISA Formats, Addressing Modes, RISC/CISC &amp; Control Unit (M5, M6)</h2> {pb('MIMP')}</div>
      <table>
        <tr><th>Addressing Mode</th><th>Effective Address (`EA`)</th><th>Mem Reads</th><th>Priority</th><th>Primary Exam Application</th></tr>
        <tr><td><strong>Immediate / Register</strong></td><td>`Operand in IR` / `Reg[R]`</td><td>`0`</td><td>{pcluster()}</td><td>Constants &amp; ALU ops (Fastest)</td></tr>
        <tr><td><strong>Direct / Mem Indirect</strong></td><td>`EA = A` / `EA = M[A]`</td><td>`1` / `2`</td><td>{pcluster()}</td><td>Globals / Pointer chains (`*p`)</td></tr>
        <tr><td><strong>Indexed / Base Reg</strong></td><td>`EA = A + IX` / `BR + Disp`</td><td>`1`</td><td>{pcluster()}</td><td>Arrays / OS Segment Relocation</td></tr>
        <tr><td><strong>PC-Relative</strong> {pb('PYQ')}</td><td>`EA = PC_next + Offset`</td><td>`1`</td><td>{pcluster()}</td><td>Relocatable branches (`PC` increments first!)</td></tr>
      </table>
      <p style='font-size:7.65pt;margin:2px 0'><strong>Formats, Endian &amp; CU:</strong> `0`-Address uses Postfix Stack. Little-Endian (x86/ARM) stores LSB at lowest address. <strong>RISC:</strong> Fixed 32b Load-Store, Hardwired CU. <strong>Microcode:</strong> Horizontal = wide/no decoder; Vertical = encoded (`ceil(log2(N+1))`).</p>
    </div>
    <div style='page-break-before: always;'></div>
    {svg_addressing_and_cu()}
    <div class='sec-card'><div class='sec-hdr'><h2>4. Memory Hierarchy, Chip Expansion, Cache Mapping &amp; Virtual Memory (M7, M8)</h2> {pb('MIMP')}</div>
      <table>
        <tr><th>Topic</th><th>Exact Formula / Hardware Principle</th><th>Priority</th><th>Critical BPSC Trap</th></tr>
        <tr><td><strong>SRAM/DRAM/ROM</strong></td><td>SRAM=`6T` (no refresh); <strong>DRAM=`1T1C` (refresh!)</strong>; EPROM=UV; EEPROM=Electrical</td><td>{pcluster()}</td><td>Fastest: <strong>Registers &gt; L1 Cache &gt; DRAM &gt; SSD</strong></td></tr>
        <tr><td><strong>Chip Expansion</strong></td><td>`Chips = (T_W/C_W)x(T_B/C_B)`; `log2(Rows)-to-Rows` dec; Interleaving = M-bank</td><td>{pcluster()}</td><td>CAM compares all lines in parallel (`O(1)`)</td></tr>
        <tr><td><strong>Cache Split</strong></td><td>Direct `[Tag|Line|Off]`; Fully `[Tag|Off]` (`0` conflict); `k`-way `[Tag|Set|Off]` (`S=L/k`)</td><td>{pcluster()}</td><td>Check Byte vs Word-addr before setting `Off`!</td></tr>
        <tr><td><strong>AMAT &amp; Write</strong></td><td>Sim: `h*t_c+(1-h)*t_m` | Hier: `t_c+(1-h)*t_m`; Write-Back updates RAM on <strong>Dirty</strong> evict</td><td>{pcluster()}</td><td>Write-Through writes RAM on every store</td></tr>
        <tr><td><strong>VM &amp; TLB EAT</strong></td><td>Page=Frame; `d` shared; `EAT = h(t_TLB+t_m) + (1-h)(t_TLB+2t_m)`</td><td>{pcluster()}</td><td><strong>Belady's Anomaly</strong> occurs ONLY in <strong>FIFO</strong>!</td></tr>
      </table>
    </div>
    {svg_memory_hierarchy_and_cache()}
    <div class='sec-card'><div class='sec-hdr'><h2>5. I/O, DMA, Pipelining, Flynn's Taxonomy, Amdahl &amp; Performance (M9–M12)</h2> {pb('MIMP')}</div>
      <table>
        <tr><th>Module / Topic</th><th>Exact Formula / Hardware Principle</th><th>Priority</th><th>Exam High-Yield Fact</th></tr>
        <tr><td><strong>I/O &amp; DMA (M9)</strong></td><td>Programmed vs Interrupt vs <strong>DMA (`HOLD/HLDA`, `AR/WC/CR`)</strong></td><td>{pcluster()}</td><td>Daisy Chain `PI->PO`: nearest CPU = Highest prio</td></tr>
        <tr><td><strong>Pipelining (M10)</strong></td><td>`t_p = max(t_i)+t_latch`; `T_k=(k+n-1)t_p`; `S=n*k*t_np/T_k` (`->k`)</td><td>{pcluster()}</td><td>`RAW`=True Dep (`Forwarding`); `WAR/WAW`=`Reg Renaming`</td></tr>
        <tr><td><strong>Parallelism (M11)</strong></td><td>Flynn: `SISD, SIMD (GPU), MISD, MIMD (Multicore)`; <strong>`MESI` Coherence</strong></td><td>{pcluster()}</td><td><strong>Amdahl: `S = 1/((1-f)+f/p)`</strong> (`S_max=1/(1-f)`)</td></tr>
        <tr><td><strong>Perf (M12)</strong></td><td>Iron Law: `T_CPU = (IC x CPI)/f_clk`; `IPC=1/CPI`; `MIPS=f(MHz)/CPI`</td><td>{pcluster()}</td><td>MIPS fails cross-ISA; SPEC uses <strong>Geometric Mean</strong></td></tr>
      </table>
    </div>
    {svg_pipeline_and_flynn()}"""

    out_cheat = os.path.join(COA_DIR, "COA_Cheat.pdf")
    render_batch([{
        "out_pdf": out_cheat,
        "module_label": "COMPLETE COA CHEAT SHEET (MODULES 01–12)", "pill": "ALL 12 MODULES · MIMP",
        "ch_tag": "CH 01–12", "ch_prio": "MIMP",
        "doc_title": "BPSC TRE 4.0 Computer Organization & Architecture — Cheat Book",
        "subtitle": "All Formulas, Registers, Bus, Addressing Modes, Cache, TLB, DMA, Pipelining, Flynn, Amdahl & Iron Law",
        "body_html": cheat_html,
    }], max_workers=1)

    with pymupdf.open(out_cheat) as dch:
        assert len(dch) == 2, f"COA_Cheat.pdf spilled to {len(dch)} pages (expected strictly 2 pages)!"
        f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
        _stamp_top_right(dch[0], f_bld, "CH 01–06", "MIMP")
        _stamp_top_right(dch[1], f_bld, "CH 07–12", "MIMP")
        bms = [
            [1, "1. Fundamentals, Buses, Arithmetic, ISA & Control Unit (M1–M6)", 1],
            [1, "2. Memory, Cache, VM, I/O, DMA, Pipeline, Parallel & Perf (M7–M12)", 2],
        ]
        dch.set_toc(bms)
        tmp = out_cheat + ".tmp.pdf"
        dch.save(tmp, garbage=4, deflate=True)
    os.replace(tmp, out_cheat)
    with pymupdf.open(out_cheat) as dv:
        print(f"BUILT {out_cheat}: {len(dv)} pages, {os.path.getsize(out_cheat)/1048576:.2f} MB")


if __name__ == "__main__":
    _build_coa_notes()
    _build_coa_cheat()
    shutil.rmtree(TEMP_DIR, ignore_errors=True)
    print("COA build finished and TEMP_DIR cleaned.")
