"""Master Builder for BPSC TRE 4.0 Digital Logic (7.Digital_Logic/):
Produces ONLY 3 files directly inside f:/PDF Maker/BPSC TRE 4.0/7.Digital_Logic/
(zero DL_Notes and DL_Cheats subfolder):
  1. DL_Notes.pdf            (Complete Study Material ~30-45 pages, Clickable TOC & Bookmarks)
  2. DL_Cheat.pdf            (2-3 Page Complete Rapid-Revision Cheatsheet with SVGs)
  3. DL_Complete_Notes.docx  (Formatted Word A4 Document in Cambria 18pt/14pt/12pt)
"""
from __future__ import annotations
import html
import os
import sys
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dl_notes_engine import DL_DIR, TEMP_DIR, render_batch, write_dl_docx, pbadge as pb
from dl_svgs import svg_logic_gates_universal, svg_kmap_and_mux, svg_sequential_fsm_timing
from dl_question_bank import generate_dl_solved_numericals, generate_dl_mcq_suite
from build_dl_modules_and_handbooks import build_all_dl_sections


def build_dl_deliverables() -> None:
    os.makedirs(DL_DIR, exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    # 1. Build all Modules 01-12 + Handbooks + 45 Numericals + 100 Topic MCQs + 50 Mocks
    sec_list = build_all_dl_sections()

    merged_body = pymupdf.open()
    entries: list[tuple[int, str, str, int, int]] = []
    cur_pg = 0
    for idx, (title, prio, spath) in enumerate(sec_list, 1):
        with pymupdf.open(spath) as sd:
            cnt = len(sd)
            merged_body.insert_pdf(sd)
        entries.append((idx, title, prio, cur_pg, cnt))
        cur_pg += cnt

    def _toc_html(toc_cnt: int) -> str:
        trs = "".join(
            f"<tr><td style='width:24px'><strong>{idx:02d}</strong></td>"
            f"<td><span style='color:#0F294A;font-weight:700'>[{idx:02d}] {html.escape(title)}</span></td>"
            f"<td style='width:62px'>{pb(prio)}</td><td style='width:34px;text-align:center'>{cnt}p</td>"
            f"<td style='width:44px;text-align:right;color:#0369A1;font-weight:700'>p. {toc_cnt + st + 1}</td></tr>"
            for idx, title, prio, st, cnt in entries
        )
        return (
            f"<div class='box box-navy' style='padding:4.5px 8px;margin-bottom:5px'>"
            f"<p style='font-size:8.1pt;margin:0'><strong>Consolidated Digital Logic Study Book ({toc_cnt + cur_pg} Pages):</strong> "
            f"Covers all 12 Official Syllabus Modules (Beginner to Advanced), SVG Circuits &amp; K-Maps, All Formulas &amp; Truth Tables, "
            f"45 Step-by-Step Solved Numericals, Verified PYQs, 100 Topic MCQs (4 x 25), 50 Mock MCQs (2 x 25) &amp; References. "
            f"Click any row below to jump directly.</p></div>"
            f"<div class='sec-card' style='break-inside:auto;padding:5px 8px'>"
            f"<table style='font-size:7.35pt;break-inside:auto;margin:0'>"
            f"<tr><th>#</th><th>Module / Study Section (Click to Jump)</th><th>Tag</th><th>Size</th><th>Page</th></tr>{trs}</table></div>"
        )

    cover_tmp = os.path.join(TEMP_DIR, "_dl_notes_toc.pdf")
    render_batch([{
        "out_pdf": cover_tmp,
        "module_label": "CONSOLIDATED DIGITAL LOGIC BOOK", "pill": "ALL 12 MODULES",
        "doc_title": "BPSC TRE 4.0 Digital Logic & Number Systems",
        "subtitle": "Complete Syllabus Study Book (Cambria Edition) · Modules 1–12, SVGs, Numericals, MCQs, Mocks & PYQs",
        "body_html": _toc_html(1),
    }], max_workers=1)
    with pymupdf.open(cover_tmp) as cd:
        toc_cnt = len(cd)
    render_batch([{
        "out_pdf": cover_tmp,
        "module_label": "CONSOLIDATED DIGITAL LOGIC BOOK", "pill": f"{toc_cnt + cur_pg} PAGES",
        "doc_title": "BPSC TRE 4.0 Digital Logic & Number Systems",
        "subtitle": "Complete Syllabus Study Book (Cambria Edition) · Modules 1–12, SVGs, Numericals, MCQs, Mocks & PYQs",
        "body_html": _toc_html(toc_cnt),
    }], max_workers=1)

    final_doc = pymupdf.open(cover_tmp)
    final_doc.insert_pdf(merged_body)
    merged_body.close()

    bookmarks = [[1, "Table of Contents & Study Guide", 1]]
    for idx, title, prio, st, cnt in entries:
        t0 = toc_cnt + st
        bookmarks.append([1, f"{title} (p. {t0+1})", t0 + 1])
        anchor = f"[{idx:02d}]"
        for p_i in range(toc_cnt):
            pg = final_doc[p_i]
            hits = pg.search_for(anchor)
            if hits:
                r = hits[0]
                pg.insert_link({"kind": pymupdf.LINK_GOTO, "from": pymupdf.Rect(30, r.y0 - 1.5, pg.rect.width - 30, r.y1 + 1.5), "page": t0, "to": pymupdf.Point(0, 0)})
                break
    final_doc.set_toc(bookmarks)

    tot = len(final_doc)
    reg_p = r"C:\Windows\Fonts\cambria.ttc"
    bld_p = r"C:\Windows\Fonts\cambriab.ttf"
    for pi, pg in enumerate(final_doc, 1):
        r = pg.rect
        if os.path.exists(reg_p):
            pg.insert_font(fontname="CambriaFtrR", fontfile=reg_p)
        if os.path.exists(bld_p):
            pg.insert_font(fontname="CambriaFtrB", fontfile=bld_p)
        fr = "CambriaFtrR" if os.path.exists(reg_p) else "helv"
        fb = "CambriaFtrB" if os.path.exists(bld_p) else "helv"
        pg.draw_rect(pymupdf.Rect(0, r.height - 27, r.width, r.height), color=None, fill=(1, 1, 1))
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        pg.insert_text((32, r.height - 14), "BPSC TRE 4.0 Computer Science  |  Digital Logic Preparation  |  Rajkumar Sharma", fontname=fr, fontsize=7.8, color=(0.30, 0.36, 0.46))
        pg.insert_text((r.width - 82, r.height - 14), f"Page {pi} of {tot}", fontname=fb, fontsize=7.8, color=(0.06, 0.16, 0.29))

    out_notes = os.path.join(DL_DIR, "DL_Notes.pdf")
    tmp_notes = out_notes + ".tmp.pdf"
    final_doc.save(tmp_notes, garbage=4, deflate=True)
    final_doc.close()
    os.replace(tmp_notes, out_notes)
    print(f"BUILT {out_notes} ({tot} pages, {os.path.getsize(out_notes)/1048576:.2f} MB)")

    # 2. Build Complete Multi-Page DL_Cheat.pdf directly inside 7.Digital_Logic/
    cheat_html = f"""
    <div class='box box-navy'><h3>Complete BPSC TRE 4.0 Digital Logic Cheat Sheet (All 12 Modules)</h3>
      <p style='font-size:8.1pt'>Fast last-minute summary covering Number Systems, IEEE 754, Codes &amp; Hamming, Logic Gates &amp; Universal Counts, Boolean Algebra &amp; K-Maps, Adders/MUX/Encoders, Flip-Flops, Counters &amp; Shift Registers, Moore vs Mealy FSMs, Memory/PLDs &amp; ADC/DAC/CMOS Logic Families.</p>
    </div>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>1. Number Systems, Ranges &amp; Codes (M1–M3)</h2> {pb('IMPORTANT')}</div>
        <ul class='pts'>
          <li><strong>Base Groupings:</strong> `1 Octal = 3 bits (4-2-1)`; `1 Hex = 4 bits (8-4-2-1)`. Negative Logic flips `AND &harr; OR`!</li>
          <li><strong>Signed Ranges (`n` bits):</strong> Sign-Mag / 1's Comp: `-(2^(n-1)-1)..+(2^(n-1)-1)` (two 0s); <strong>2's Comp: `-2^(n-1)..+(2^(n-1)-1)`</strong> (unique 0!). Overflow = `C_in(MSB) XOR C_out(MSB)`.</li>
          <li><strong>IEEE 754 (32-bit):</strong> `1 Sign + 8 Exp (Bias 127) + 23 Mantissa`.</li>
          <li><strong>Codes &amp; Error:</strong> Excess-3 = BCD + `0011` (self-complementing); Gray = unit-distance (`G_i = B_(i+1) XOR B_i`); Hamming `2^r >= m + r + 1`; ASCII `'0'=48, 'A'=65, 'a'=97`.</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>2. Boolean Laws, K-Maps &amp; Universal Gates (M4–M6)</h2> {pb('PYQ')}</div>
        <ul class='pts'>
          <li><strong>De Morgan:</strong> `(A·B)' = A' + B'`; `(A+B)' = A'·B'`. Duality swaps `AND&harr;OR`, `0&harr;1`.</li>
          <li><strong>Absorption &amp; Consensus:</strong> `A + A'B = A + B`; `AB + A'C + BC = AB + A'C`. Function count (`n` vars) = `2^(2^n)`.</li>
          <li><strong>K-Map Grouping:</strong> Gray axes (`00,01,11,10`); group size `2^k` drops `k` vars (`Pair=1, Quad=2, Octet=3`). Use Quine-McCluskey for `&gt;4` vars!</li>
          <li><strong>Universal Counts:</strong> NAND -> `NOT=1, AND=2, OR=3, XOR=4, XNOR=5`; NOR -> `NOT=1, OR=2, AND=3, XNOR=4, XOR=5`.</li>
        </ul>
      </div>
    </div>
    {svg_logic_gates_universal()}
    {svg_kmap_and_mux()}
    <div class='sec-card'><div class='sec-hdr'><h2>3. Combinational, Sequential, Counters, FSMs &amp; Memory (M7–M12)</h2> {pb('IMPORTANT')}</div>
      <table style='font-size:7.55pt'>
        <tr><th>Topic / Circuit</th><th>Exact Boolean Formula / Pin &amp; Timing Rule</th><th>Critical BPSC Exam Trap</th></tr>
        <tr><td><strong>Adders &amp; MUX</strong></td><td>HA: `S=A XOR B, C=AB`; FA: `2 HA + 1 OR` (`9 NAND`); CLA uses `G_i, P_i`; `2^n:1` MUX needs `2^n-1` `2:1` MUXes</td><td>BCD Adder adds <strong>`0110 (+6)`</strong> whenever sum &gt; 9 or `C_out=1`!</td></tr>
        <tr><td><strong>Flip-Flops</strong></td><td>SR: `Q+=S+R'Q`; <strong>JK: `Q+=JQ'+K'Q`</strong>; D: `Q+=D`; T: `Q+=T XOR Q`; `T_min >= t_pd + t_comb + t_su`</td><td>JK Race-Around (`J=K=1, t_pw > t_pd`) fixed by Master-Slave / Edge FF!</td></tr>
        <tr><td><strong>Counters &amp; Shift</strong></td><td>Mod-`N` FFs: `N <= 2^k`; Ring = `n` states (`f/n`); <strong>Johnson = `2n` states</strong> (`f/2n`); PIPO = 1 clock!</td><td>Mod-10 Decade / Mod-12 counter both need <strong>`4` Flip-Flops</strong> (`16 >= 12`).</td></tr>
        <tr><td><strong>FSM &amp; Memory/PLDs</strong></td><td>Moore output inside state (`+1` state); Mealy on transition; Chip `2^k x m` -> `k` Addr, `m` Data lines</td><td>PROM: Fixed AND, Prog OR | PAL: Prog AND, Fixed OR | <strong>PLA: Both Prog</strong>!</td></tr>
        <tr><td><strong>ADC / DAC &amp; Families</strong></td><td>Flash ADC: `2^n-1` comparators (`1` clk); SAR: `n` clks; R-2R DAC: only `R, 2R`; Nyquist `f_s >= 2 f_max`</td><td><strong>ECL</strong> = fastest (`~1 ns`), highest power; <strong>CMOS</strong> = lowest static power &amp; max fan-out!</td></tr>
      </table>
    </div>
    {svg_sequential_fsm_timing()}"""

    out_cheat = os.path.join(DL_DIR, "DL_Cheat.pdf")
    render_batch([{
        "out_pdf": out_cheat,
        "module_label": "DIGITAL LOGIC COMPLETE CHEAT BOOK", "pill": "ALL 12 MODULES",
        "doc_title": "BPSC TRE 4.0 Digital Logic & Number Systems — Complete Cheat Sheet",
        "subtitle": "All Formulas, Truth Tables, Universal Gates, K-Maps, Adders/MUX, Flip-Flops, Counters, FSMs, PLDs & Logic Families",
        "body_html": cheat_html,
    }], max_workers=1)
    with pymupdf.open(out_cheat) as dch:
        print(f"BUILT {out_cheat} ({len(dch)} pages, {os.path.getsize(out_cheat)/1048576:.2f} MB)")

    # 3. Build DL_Complete_Notes.docx directly inside 7.Digital_Logic/ (Cambria 18pt/14pt/12pt, 1.15 spacing, A4!)
    toc_docx = [
        "Module 1: Introduction to Digital Logic, Signals & Logic Levels",
        "Module 2: Number Systems, Conversions, 1's/2's Complements & IEEE 754",
        "Module 3: Binary Codes (BCD/Excess-3/Gray/ASCII) & Error Detection (Hamming/CRC)",
        "Module 4: Logic Gates, Truth Tables & Universal Gate Realizations",
        "Module 5: Boolean Algebra Laws, De Morgan's Theorems & Duality",
        "Module 6: Canonical Forms (SOP/POS), K-Maps (2–5 Var) & Quine-McCluskey",
        "Module 7: Combinational Circuits (Adders, Subtractors, MUX, Decoder, Comparator)",
        "Module 8: Sequential Circuits, Flip-Flops (SR/JK/D/T), Conversions & Timing",
        "Module 9: Counters (Ripple, Sync, Mod-N, Ring, Johnson) & Shift Registers",
        "Module 10: Finite State Machines (Moore vs Mealy) & Sequence Detectors",
        "Module 11: Memory Organization (SRAM/DRAM/ROM) & PLDs (PROM/PAL/PLA/FPGA)",
        "Module 12: A/D & D/A Converters, Sampling & Logic Families (TTL/ECL/CMOS)",
        "Appendix A: Top Solved Numericals, Verified PYQs, Practice MCQs & Reference Links",
    ]

    nums = generate_dl_solved_numericals()
    mcqs = generate_dl_mcq_suite(seed=2030)
    sample_mcq_lines = [
        f"Q{i}. [{q[4]}] {q[5]} -> Ans: {['A','B','C','D'][q[7]]}) {q[6][q[7]]} ({q[8]})"
        for i, q in enumerate(mcqs["topic_banks"][0][1][:8] + mcqs["topic_banks"][1][1][:6], 1)
    ]

    docx_modules = [
        {
            "title": "Module 1: Introduction to Digital Logic & Number Fundamentals",
            "tag": "HIGH WEIGHTAGE",
            "intro": "Analog signals vary continuously over time and amplitude, whereas digital systems encode data into discrete HIGH (1) and LOW (0) binary logic levels with superior noise immunity.",
            "subsections": [
                ("1.1 Positive vs Negative Logic & Characteristics", [
                    "Positive Logic: HIGH voltage (+5V/+3.3V) = 1, LOW (0V) = 0.",
                    "Negative Logic: HIGH voltage = 0, LOW voltage = 1 (physical Positive AND acts as Negative OR!).",
                    "Real-Life Examples: Digital clock vs analog dial watch; MP3 lossless packet audio vs vinyl noise.",
                ]),
            ],
            "tables": [
                (["Property", "Analog System", "Digital System"], [
                    ["Representation", "Continuous waveform", "Discrete binary levels (0 and 1)"],
                    ["Noise Immunity", "Low (noise accumulates)", "High (regenerative thresholds)"],
                    ["Storage & Security", "Degrades across copies", "Lossless compression, encryption & ECC"],
                ])
            ],
            "formula_callout": "Valid TTL thresholds: HIGH = 2.4V–5.0V, LOW = 0.0V–0.8V.",
            "summary": "Digital systems dominate modern electronics via exact reproducibility, scalability, and noise immunity.",
        },
        {
            "title": "Module 2: Number Systems, Complements & IEEE 754 Floating Point",
            "tag": "IMPORTANT | BPSC FOCUS",
            "intro": "Digital computers operate in Binary (base 2) and use Octal (base 8, 3-bit groups) and Hexadecimal (base 16, 4-bit groups) as compact notation for memory addresses and machine words.",
            "subsections": [
                ("2.1 Base Conversions & Binary Arithmetic", [
                    "Decimal -> Base r: Divide integer part repeatedly by r (bottom-up); multiply fractional part by r (top-down). Example: (25.625)_10 = (11001.101)_2.",
                    "Hex <-> Octal: Bridge through Binary (never convert directly!). Example: (37)_8 = 011111_2 = (1F)_16.",
                    "1's Complement flips all bits; 2's Complement adds 1 to 1's Complement and gives a UNIQUE zero.",
                    "IEEE 754 Single Precision (32-bit): 1 Sign + 8 Biased Exponent (e + 127) + 23 Normalized Mantissa. Double Precision (64-bit): Bias 1023 + 52 Mantissa.",
                ]),
            ],
            "tables": [
                (["n-bit System", "Exact Signed Range", "Zero States", "Overflow Check"], [
                    ["Unsigned", "0 to 2^n - 1", "1 (000...0)", "Carry out MSB = 1"],
                    ["Sign-Mag / 1's Comp", "-(2^(n-1)-1) to +(2^(n-1)-1)", "2 (+0 and -0)", "Magnitude / end-around carry"],
                    ["2's Complement", "-2^(n-1) to +(2^(n-1)-1)", "1 (Unique 0)", "C_in(MSB) XOR C_out(MSB) = 1"],
                ])
            ],
            "formula_callout": "8-bit 2's Comp Range = -128 to +127. (-12.75)_10 in IEEE 754 Single = 0xC14C0000.",
            "summary": "Always double-check fractional multiplications top-down and watch signed boundary ranges on BPSC options D/E.",
        },
        {
            "title": "Module 3: Binary Codes, Character Encodings & Error Detection",
            "tag": "IMPORTANT | PYQ",
            "intro": "Codes map decimal numbers and characters to bit patterns while enabling hardware error detection and single-bit correction.",
            "subsections": [
                ("3.1 Weighted, Non-Weighted, ASCII & Hamming / CRC", [
                    "BCD (8421): 4 bits per decimal digit; Excess-3 = BCD + 0011 (non-weighted, self-complementing).",
                    "Gray Code: Unit-distance code differing by 1 bit per step (G_MSB = B_MSB; G_i = B_(i+1) XOR B_i).",
                    "Character Codes: ASCII (7-bit: '0'=48, 'A'=65, 'a'=97), ISCII (8-bit Indian scripts), EBCDIC (8-bit IBM), Unicode UTF-8 (1-4 bytes) & UTF-32 (fixed 4 bytes).",
                    "Parity detects single-bit errors; Hamming SEC-DED corrects 1 bit / detects 2 bits using r parity bits where 2^r >= m + r + 1; CRC uses Modulo-2 polynomial division.",
                ]),
            ],
            "formula_callout": "Hamming parity condition: 2^r >= m + r + 1 (For m=7 data bits, minimum r = 4).",
            "summary": "Gray code eliminates mechanical encoder glitches cleanly; Hamming(11,7) requires 4 parity bits.",
        },
        {
            "title": "Module 4: Logic Gates & Universal Gate Realizations",
            "tag": "IMPORTANT | PYQ",
            "intro": "Logic gates execute elementary Boolean switching functions physically inside integrated circuits.",
            "subsections": [
                ("4.1 Basic, Universal & Derived Gates", [
                    "Basic Gates: AND (Y=A·B), OR (Y=A+B), NOT (Y=A'), Buffer (Y=A).",
                    "Derived Gates: XOR (A'B + AB', odd-1s detector) and XNOR (AB + A'B', equality detector).",
                    "Universal Gates (NAND and NOR) implement every Boolean gate using identical chips cleanly.",
                ]),
            ],
            "tables": [
                (["Target Gate", "Min 2-Input NAND Gates", "Min 2-Input NOR Gates"], [
                    ["NOT", "1", "1"],
                    ["AND", "2", "3"],
                    ["OR", "3", "2"],
                    ["XOR", "4", "5"],
                    ["XNOR", "5", "4"],
                ])
            ],
            "formula_callout": "Universal Rule: XOR = 4 NAND or 5 NOR gates; XNOR = 5 NAND or 4 NOR gates.",
            "summary": "Memorizing NAND/NOR realization counts solves frequent BPSC TRE MCQs in under 10 seconds.",
        },
        {
            "title": "Module 5: Boolean Algebra Laws, De Morgan & Duality",
            "tag": "IMPORTANT | FORMULA",
            "intro": "Boolean algebra simplifies complex gate networks systematically without changing truth table outputs.",
            "subsections": [
                ("5.1 Key Laws & Principle of Duality", [
                    "Identity & Null: A·1=A, A+0=A, A·0=0, A+1=1 | Idempotent: A·A=A, A+A=A | Complement: A·A'=0, A+A'=1.",
                    "Distributive: A(B+C)=AB+AC AND A+BC=(A+B)(A+C).",
                    "Absorption: A + AB = A, A + A'B = A + B | Consensus Theorem: AB + A'C + BC = AB + A'C.",
                    "De Morgan's Theorems: (A·B)' = A' + B' and (A+B)' = A'·B'. Principle of Duality swaps AND<->OR and 0<->1.",
                ]),
            ],
            "formula_callout": "Total distinct n-variable Boolean functions = 2^(2^n) (e.g., n=3 -> 256 functions).",
            "summary": "Test algebraic simplifications cleanly using A=1, B=0 substitution before finalizing options.",
        },
        {
            "title": "Module 6: Canonical Forms, K-Maps (2–5 Var) & Quine-McCluskey",
            "tag": "IMPORTANT | PYQ",
            "intro": "Systematic graphical (Karnaugh Map) and tabular (Quine-McCluskey) minimization produces hazard-free minimal SOP and POS hardware.",
            "subsections": [
                ("6.1 Minterms, Maxterms, K-Maps & Quine-McCluskey", [
                    "Canonical SOP sums Minterms (1-rows, Sigma m); Canonical POS multiplies Maxterms (0-rows, Pi M); m_i' = M_i.",
                    "K-Map axes use Gray ordering (00, 01, 11, 10) allowing edge and corner wrap-arounds; each group of 2^k eliminates k literals.",
                    "Prime Implicant (PI) = maximal power-of-2 group; Essential PI (EPI) uniquely covers at least one minterm.",
                    "5-Var K-Map overlays two 4-var grids (A=0 and A=1); Quine-McCluskey tabulates binary weight groups systematically for >= 5 variables.",
                ]),
            ],
            "formula_callout": "4-Var Quad removes 2 variables; Octet (8 cells) removes 3 variables cleanly.",
            "summary": "Select all Essential Prime Implicants (EPIs) first before adding remaining minimal cover PIs.",
        },
        {
            "title": "Module 7: Combinational Circuits (Adders, MUX, Encoders, Comparators)",
            "tag": "IMPORTANT | BPSC FOCUS",
            "intro": "Combinational circuit outputs depend strictly on present input combinations with zero memory feedback.",
            "subsections": [
                ("7.1 Arithmetic & Data-Routing Blocks", [
                    "Half Adder: Sum = A XOR B, Carry = A·B. Full Adder: 2 HAs + 1 OR gate (Sum = A XOR B XOR Cin, Cout = AB + Cin(A XOR B)).",
                    "Carry Look-Ahead Adder (CLA) uses Generate (G_i=A_i·B_i) & Propagate (P_i=A_i XOR B_i) to cut O(n) ripple delay.",
                    "BCD Adder adds 0110 (+6) correction whenever binary sum > 9 or Carry = 1.",
                    "Multiplexer (2^n:1) acts as Universal Combinational Generator; N:1 MUX tree uses (N-1) 2:1 MUXes. Priority Encoder & Decoder/7-Segment round out MSI circuits.",
                ]),
            ],
            "formula_callout": "4:1 MUX builds ANY 3-variable Boolean function using 2 select lines!",
            "summary": "Know Full Adder, Carry Look-Ahead, +6 BCD correction, MUX universal synthesis, and Priority Encoder.",
        },
        {
            "title": "Module 8: Sequential Circuits, Flip-Flops & Timing",
            "tag": "IMPORTANT | PYQ",
            "intro": "Sequential circuits pair combinational logic with clocked memory flip-flops so present state determines future transitions.",
            "subsections": [
                ("8.1 Flip-Flop Equations, Race-Around & Timing", [
                    "SR FF (S=1,R=1 Forbidden): Q+ = S + R'Q | D FF (Data): Q+ = D | T FF (Toggle): Q+ = T XOR Q.",
                    "JK FF: Q+ = JQ' + K'Q (fixes SR invalid state by toggling when J=1, K=1).",
                    "Race-Around Condition occurs when J=K=1 in level-triggered JK with t_pw > t_pd; solved by Master-Slave JK or Edge-Triggering.",
                    "Clock Constraint: T_min >= t_pd + t_comb + t_su (f_max = 1 / T_min); Hold Time t_h protects post-edge capture.",
                ]),
            ],
            "formula_callout": "JK Excitation Table (0->0, 0->1, 1->0, 1->1): J = 0,1,X,X | K = X,X,1,0.",
            "summary": "Master Characteristic & Excitation Tables to convert any flip-flop into another effortlessly.",
        },
        {
            "title": "Module 9: Counters & Shift Registers",
            "tag": "IMPORTANT | NUMERICAL",
            "intro": "Counters step through predetermined binary state sequences for frequency division and timing control, while shift registers move bits serially or in parallel.",
            "subsections": [
                ("9.1 Mod-N, Ring, Johnson & Shift Registers", [
                    "Asynchronous (Ripple) counters clock cascade Q outputs (slower); Synchronous counters share a single common clock (faster, glitch-free).",
                    "Mod-N Counter needs smallest k Flip-Flops with 2^k >= N (e.g., Mod-10 Decade & Mod-12 both need 4 FFs).",
                    "Ring Counter (n FFs, Q_last -> D_0) gives n states (f/n); Johnson Counter (n FFs, Q'_last -> D_0) gives 2n states (f/2n).",
                    "Shift Registers: SISO (n load, 2n-1 total clocks), SIPO, PISO, PIPO (1 clock), and Universal Shift Register (IC 74194).",
                ]),
            ],
            "formula_callout": "Total clock output division across cascade = product of modulus divisors!",
            "summary": "Remember Ring = n states vs Johnson = 2n states cleanly.",
        },
        {
            "title": "Module 10: Finite State Machines (Moore vs Mealy)",
            "tag": "HIGH WEIGHTAGE",
            "intro": "Finite State Machines formalize sequential controller behavior into finite states, input alphabets, next-state transitions, and output actions.",
            "subsections": [
                ("10.1 Moore vs Mealy & Sequence Detectors", [
                    "Moore Machine: Output depends ONLY on current state (inside state bubble; needs >= L+1 states; glitch-free).",
                    "Mealy Machine: Output depends on state AND current input (on transition edge; fewer states; zero-delay response).",
                    "Sequence Detector ('101'): Overlapping reuses trailing suffix '1' (detects 2 matches in '10101'); Non-overlapping resets to S0 (detects 1).",
                ]),
            ],
            "formula_callout": "Mealy uses <= states than equivalent Moore machine (typically L vs L+1 for L-bit detector).",
            "summary": "Distinguish overlapping vs non-overlapping transitions cleanly when drawing state diagrams.",
        },
        {
            "title": "Module 11: Memory Organization & Programmable Logic (PLDs)",
            "tag": "IMPORTANT | PYQ",
            "intro": "Semiconductor memories and programmable logic fabrics (PROM, PAL, PLA, CPLD, FPGA) form the storage and reconfigurable hardware core.",
            "subsections": [
                ("11.1 SRAM/DRAM, ROM Variants, Expansion & PLDs", [
                    "SRAM (6T latch, CPU cache, no refresh) vs DRAM (1T1C capacitor, main RAM, needs periodic refresh).",
                    "ROM -> PROM (one-time fuse) -> EPROM (UV quartz erase) -> EEPROM -> Flash Memory (block erase).",
                    "A (2^k x m) memory chip requires k Address lines and m Data lines; Expansion chips = Target Cap / Chip Cap.",
                    "PROM (Fixed AND + Prog OR), PAL (Prog AND + Fixed OR), PLA (Both AND & OR Programmable), CPLD & LUT-based FPGA.",
                ]),
            ],
            "formula_callout": "64K x 16 RAM = 16 Address lines + 16 Data lines = 1 Mbit capacity.",
            "summary": "PLA gives full flexibility by programming both AND and OR arrays.",
        },
        {
            "title": "Module 12: Advanced Digital Electronics (ADC/DAC & Logic Families)",
            "tag": "IMPORTANT | PYQ",
            "intro": "ADC/DAC bridges analog sensors to digital processors, while TTL, ECL, and CMOS define speed, power, noise margin, and fan-out trade-offs.",
            "subsections": [
                ("12.1 Converters, Sampling & Logic Families", [
                    "DAC: R-2R Ladder uses strictly R and 2R resistors; Resolution Delta V = V_FS / (2^n - 1).",
                    "ADC: Flash ADC (fastest, 1 clock, 2^n - 1 comparators), SAR ADC (n clocks), Counter ADC (<= 2^n - 1 clocks), Dual-Slope (noise rejection).",
                    "Nyquist Sampling Theorem: Minimum sampling rate f_s >= 2 · f_max prevents aliasing.",
                    "Logic Families: TTL (BJT 5V), ECL (non-saturating, fastest ~1ns, highest power), CMOS (lowest static power, widest noise margin, max fan-out), Tri-state & Open-Collector wired-AND.",
                ]),
            ],
            "formula_callout": "Speed-Power Product (FOM) = Propagation Delay x Power Dissipation (lower = better!).",
            "summary": "Flash ADC = fastest converter; ECL = fastest logic family; CMOS = lowest static power.",
        },
        {
            "title": "Appendix A: Top Solved Numericals, Practice MCQs & Reference Links",
            "tag": "REVISION & PRACTICE",
            "intro": "Representative worked numericals, solved MCQs, verified PYQ policy, and authoritative learning URLs for BPSC TRE 4.0 revision.",
            "subsections": [
                ("Sample Worked Numericals (From 45 Verified Problems)", [
                    f"Num #{n:02d} [{mod}]: {q} -> {stp} Ans: {ans}" for n, mod, _, q, stp, ans in nums[:10]
                ]),
                ("Sample Practice MCQs (With Solutions)", sample_mcq_lines),
                ("Verified Educational & Official Sources", [
                    "GeeksforGeeks Digital Logic: https://www.geeksforgeeks.org/digital-electronics-logic-design-tutorials/",
                    "Electronics Tutorials & All About Circuits: https://www.electronics-tutorials.ws/ & https://www.allaboutcircuits.com/textbook/digital/",
                    "TutorialsPoint / NPTEL: https://www.tutorialspoint.com/digital_circuits/ & https://nptel.ac.in/",
                    "Official Exam Scope: BPSC TRE CS Syllabus & Bihar STET Paper-II Unit 1 (Master_Syllabus.pdf).",
                ]),
            ],
            "summary": "Zero unverified PYQs; pair DL_Complete_Notes.docx with DL_Notes.pdf & DL_Cheat.pdf for rapid daily practice.",
        },
    ]

    out_docx = os.path.join(DL_DIR, "DL_Complete_Notes.docx")
    write_dl_docx(out_docx, "BPSC TRE 4.0 — Digital Logic & Number Systems Complete Study Book", toc_docx, docx_modules)
    print(f"BUILT {out_docx} ({os.path.getsize(out_docx)/1024:.1f} KB)")


if __name__ == "__main__":
    build_dl_deliverables()
