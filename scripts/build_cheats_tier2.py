"""
Tier 2 Comprehensive 5-8 Page Cheat Book Builder (BPSC TRE 4.0):
  6.  7.Digital_Logic/DL_Cheat.pdf                        (5 Pages)
  7.  8.Computer_Organization_and_Architecture/COA_Cheat.pdf (6 Pages)
  8.  9.Software_Engineering/SE_Cheat.pdf                 (5 Pages)
  9.  10.Data_Handling_using_Pandas/Pandas_Cheat.pdf      (5 Pages)
  10. 11.Theory_of_Computation/TOC_Cheat.pdf              (6 Pages)
  11. 12.Society_Law_and_Ethics/Ethics_Cheat.pdf          (5 Pages)
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_cheat_engine import (
    BPSC_ROOT,
    card,
    codeblk,
    mcq_block,
    pb,
    pcluster,
    render_cheat_batch,
)
import dl_svgs
import coa_svgs
import se_svgs
import pandas_svgs
import toc_svgs
import ethics_svgs


def spec_dl() -> dict:
    # 5 full A4 pages for 7.Digital_Logic/DL_Cheat.pdf
    p1 = (
        card("1.1 Number Systems, Signed Complements & Codes (Gray, BCD, Hamming)", "MIMP",
             f"<div class='fml-box'>n-bit Integer Ranges: Unsigned `0 .. 2^n - 1` | Sign-Mag &amp; 1's Comp `-(2^(n-1)-1) .. +(2^(n-1)-1)` (Two Zeros!) | <b>2's Comp `-2^(n-1) .. +(2^(n-1)-1)` (Unique 0!)</b></div>"
             f"<table><tr><th>Code / Format</th><th>Core Rule &amp; Formula</th><th>Worked Conversion Example</th><th>Priority</th></tr>"
             f"<tr><td><b>Base Conversions</b></td><td>Binary-Octal (group `3` bits) · Binary-Hex (group `4` bits)</td><td>`(110101)_2 = 65_8 = 35_16`</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>BCD (`8421`) &amp; Excess-3</b></td><td>BCD encodes each decimal digit in 4 bits (`0-9`); XS-3 = `BCD + 3` (<b>Self-Comp!</b>)</td><td>Decimal `29` -&gt; BCD `0010 1001` (`&gt;=1010` invalid!)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Gray Code (`PYQ`)</b></td><td>Adjacent codes differ by <b>1 bit ONLY</b>! `G_k = B_(k+1) XOR B_k`</td><td>Binary `1011` -&gt; MSB `1`, `1^0=1, 0^1=1, 1^1=0` -&gt; `1110`</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Hamming ECC</b></td><td>Parity `r` bits satisfy <b>`2^r &gt;= m + r + 1`</b>; placed at `1, 2, 4, 8...`</td><td>For `m=4` data bits, `2^3 = 8 &gt;= 4+3+1` -&gt; Hamming(7,4)!</td><td>{pcluster()}</td></tr></table>",
             sub="Base Conversions, 2's Complement Range, Gray XOR, Excess-3 & Hamming")
    )

    p2 = (
        card("2.1 Logic Gates, Universal Gates (`NAND / NOR`) & Implementation Counts", "MIMP",
             f"<div class='svg-box'>{dl_svgs.svg_logic_gates_universal()}</div>"
             f"<table><tr><th>Gate To Build</th><th>Min `NAND` Gates Needed</th><th>Min `NOR` Gates Needed</th><th>Parity / Identity Fact</th></tr>"
             f"<tr><td><b>NOT / Buffer</b></td><td>`1` / `2`</td><td>`1` / `2`</td><td>Universal gates implement ANY Boolean function!</td></tr>"
             f"<tr><td><b>AND / OR</b></td><td>AND = `2`, OR = `3`</td><td>AND = `3`, OR = `2`</td><td>Swap AND/OR counts between NAND &amp; NOR!</td></tr>"
             f"<tr><td><b>XOR / XNOR (`PYQ`)</b></td><td><b>XOR = `4`, XNOR = `5`</b></td><td><b>XOR = `5`, XNOR = `4`</b></td><td>XOR (`A'B+AB'`): odd-1s parity; XNOR: equality check!</td></tr></table>",
             sub="7 Logic Gates Truth Tables & Exact Minimum NAND/NOR Gate Counts")
    )

    p3 = (
        card("3.1 Boolean Algebra, De Morgan's Theorems, K-Maps & Mux Design", "MIMP",
             f"<div class='svg-box'>{dl_svgs.svg_kmap_and_mux()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Key Laws:</b> <b>De Morgan's:</b> `(A+B)' = A'B'` &amp; `(AB)' = A'+B'`; <b>Absorption:</b> `A + AB = A`; <b>Distributive (Boolean extra!):</b> `A + BC = (A+B)(A+C)`; <b>Consensus:</b> `AB + A'C + BC = AB + A'C`.</li>"
             f"<li><b>Canonical Forms (`n` vars -&gt; `2^(2^n)` functions!):</b> SOP (`Sum of Minterms Sigma m`) vs POS (`Product of Maxterms Pi M`).</li>"
             f"<li><b>K-Map Grouping Rules (`Gray Code order 00,01,11,10`):</b> Group powers of 2 (`1,2,4,8`); wrap edges; Don't-Cares `X` enlarge groups. Group size `2^k` eliminates `k` variables!</li>"
             f"</ul>",
             sub="De Morgan, Consensus, Minterms/Maxterms, Gray K-Maps & Don't-Cares")
    )

    p4 = (
        card("4.1 Combinational vs Sequential Circuits, Flip-Flops, Counters & Registers", "MIMP",
             f"<div class='svg-box'>{dl_svgs.svg_sequential_fsm_timing()}</div>"
             f"<table><tr><th>Comb / Seq Block</th><th>Key Hardware Formula / Characteristic Equation</th><th>Exam / Race-Around Fact</th><th>Priority</th></tr>"
             f"<tr><td><b>Adders &amp; MUX/Decoder</b></td><td>Half Sum `A^B`, Carry `AB`; `2^n:1` MUX (`n` select lines); `n:2^n` Decoder</td><td>Full Adder = `2 HA + 1 OR` · MUX acts as Universal builder!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>SR &amp; JK Flip-Flop (`PYQ`)</b></td><td>SR: `S=1,R=1` <b>INVALID!</b> · JK: `J=1,K=1` <b>TOGGLES (`Q'`)!</b></td><td>JK `J=K=1` long pulse causes <b>Race-Around</b> -&gt; fixed by Master-Slave/Edge!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>D &amp; T Flip-Flop</b></td><td>D (Data/Delay): `Q_next = D` · T (Toggle): `Q_next = T XOR Q`</td><td>D builds Shift Registers (`SISO..PIPO`); T builds Ripple Counters!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>MOD-N Counter &amp; Ring/Johnson</b></td><td>Max `MOD &lt;= 2^n` (`n` FFs) · Ring (`n` states) · <b>Johnson (`2n` states!)</b></td><td>Cascade MOD-A * MOD-B = MOD-(A*B); Ripple freq = `f_clk / 2^n`</td><td>{pcluster()}</td></tr></table>",
             sub="Adders, Universal MUX, SR Invalid vs JK Toggle Race-Around & MOD Counters")
    )

    p5 = (
        card("5.1 PLD (`ROM/PAL/PLA`), Mealy vs Moore FSM & Top Digital Logic PYQs", "PYQ",
             f"<div class='ex-box'><b>PAL vs PLA vs PROM (`PYQ`):</b> PROM = Fixed AND + Prog OR · PAL = Prog AND + Fixed OR · <b>PLA = Both AND &amp; OR Programmable!</b> <b>Moore FSM</b> output depends ONLY on State; <b>Mealy FSM</b> depends on State + Input (fewer states!).</div>"
             + mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "Minimum number of 2-input `NAND` gates required to implement a 2-input `XOR` &amp; `AND` gate?",
                  "<b>A) `4` (XOR) and `2` (AND)</b> &nbsp; B) 5 and 3 &nbsp; C) 3 and 2 &nbsp; D) 2 and 1",
                  "A) XOR uses 4 NANDs (5 NORs); XNOR uses 5 NANDs (4 NORs)."),
                 ("MIMP", "BPSC TRE PYQ", "8-bit 2's Complement representable integer range (`unique zero`):",
                  "<b>A) `-128 to +127`</b> &nbsp; B) `-127 to +127` &nbsp; C) `0 to 255` &nbsp; D) `-256 to +255`",
                  "A) Formula `-2^(n-1) .. +(2^(n-1) - 1)` gives `-128 .. +127`."),
                 ("MIMP", "Sequential", "How many Flip-Flops minimum are needed to build a `MOD-25` Counter, &amp; states in a 4-FF Johnson Counter?",
                  "<b>A) `5` FFs &amp; `8` states (`2n`)</b> &nbsp; B) 4 FFs &amp; 16 &nbsp; C) 5 FFs &amp; 4 &nbsp; D) 25 FFs &amp; 8",
                  "A) `2^4 = 16 < 25 <= 2^5 = 32` (5 FFs); Johnson counter gives `2n = 8` distinct states."),
                 ("MIMP", "Codes / Math", "Convert Decimal `43` to Binary and 4-bit Binary `1010` to Gray Code:",
                  "<b>A) `101011` and `1111`</b> &nbsp; B) `101101` and `1010` &nbsp; C) `110011` &nbsp; D) `101001`",
                  "A) `32+8+2+1=43`; Gray of `1010`: `1, 1^0=1, 0^1=1, 1^0=1 -&gt; 1111`."),
                 ("IMP", "Flip-Flops", "Master-Slave JK Flip-Flop specifically solves which flaw of level-triggered JK?",
                  "<b>A) Race-Around condition when `J=1, K=1`</b> &nbsp; B) Floating ground &nbsp; C) Gray skew &nbsp; D) PAL fuses",
                  "A) Output changes only once per clock cycle on trailing edge!"),
                 ("IMP", "Boolean", "Total distinct Boolean functions possible with `n = 3` variables (`2^(2^n)`):",
                  "<b>A) `256` (`2^8`)</b> &nbsp; B) `8` &nbsp; C) `64` &nbsp; D) `16`",
                  "A) Each of `2^3 = 8` truth-table rows picks `0` or `1` -> `2^8 = 256`."),
             ]),
             sub="PROM/PAL/PLA Matrix, Mealy vs Moore & Verified Digital Logic PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "7.Digital_Logic", "DL_Cheat.pdf"),
        "subject": "Digital Logic",
        "priority_label": "TIER 2 • HIGH-YIELD PYQ",
        "title": "Digital Logic & Circuit Design — Complete Quick Revision Cheat Book",
        "subtitle": "Number Systems, Gray/Hamming ECC, Universal NAND/NOR, K-Maps, MUX/Adders, Flip-Flops, Counters & PLA/FSM",
        "sections": [
            ("1. Number Systems, Complements & Gray/Hamming", "1. Num & Codes", "MIMP", p1),
            ("2. Logic Gates & Universal NAND/NOR Counts", "2. Logic Gates", "MIMP", p2),
            ("3. Boolean Laws, K-Maps & Minterms/Maxterms", "3. Boolean/KMap", "MIMP", p3),
            ("4. Combinational Circuits, Flip-Flops & Counters", "4. Comb & Seq", "MIMP", p4),
            ("5. PLDs (PAL/PLA), FSMs & Top DL PYQs", "5. PLDs & PYQs", "PYQ", p5),
        ],
    }


def spec_coa() -> dict:
    # 6 full A4 pages for 8.Computer_Organization_and_Architecture/COA_Cheat.pdf
    p1 = (
        card("1.1 Von Neumann vs Harvard Architecture, Basic Computer & RTL Registers", "MIMP",
             f"<div class='svg-box'>{coa_svgs.svg_von_neumann_vs_harvard()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Architecture vs Organization:</b> Architecture = programmer-visible attributes (Instruction Set, bits, addressing); Organization = hardware units, busses, SRAM/DRAM caches implementing it.</li>"
             f"<li><b>Von Neumann Bottleneck:</b> Shared single data+instruction bus restricts CPU throughput; <b>Harvard</b> separates Instruction &amp; Data busses (`DSP, MCU, L1 Split Cache`).</li>"
             f"<li><b>Mano Basic Registers (`PYQ`):</b> <b>PC</b> (next instr addr), <b>MAR/AR</b> (RAM address), <b>MBR/DR</b> (RAM data), <b>IR</b> (current opcode), <b>AC</b> (Accumulator), <b>SP</b> (Stack top). Fetch: `MAR &lt;- PC; IR &lt;- M[MAR]; PC &lt;- PC + 1`.</li>"
             f"</ul>",
             sub="Stored Program, Harvard L1 Split, Mano 16-bit Registers & Fetch Cycle")
    )

    p2 = (
        card("2.1 IEEE 754 Floating Point, Booth's Multiplication & ISA Formats", "MIMP",
             f"<div class='svg-box'>{coa_svgs.svg_booth_and_ieee754()}</div>"
             f"<table><tr><th>ISA / Arithmetic</th><th>Exact Format / Formula</th><th>Key Exam Verdict</th><th>Priority</th></tr>"
             f"<tr><td><b>IEEE 754 Single / Double</b></td><td><b>32-bit:</b> `1 Sign + 8 Exp (Bias 127) + 23 Mantissa`<br><b>64-bit:</b> `1 Sign + 11 Exp (Bias 1023) + 52 Mantissa`</td><td>Implicit leading `1.M`; `-1^S * (1.M) * 2^(E - Bias)`!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Booth's &amp; Division</b></td><td>Fast signed 2's-comp multiplication skipping `00/11` bit runs</td><td>Restoring (restores A on `-`) vs Non-Restoring division</td><td>{pb('IMP')}</td></tr>"
             f"<tr><td><b>0 / 1 / 2 / 3-Addr ISA</b></td><td>0-Addr (Stack `ADD`), 1-Addr (`AC`), 2-Addr (CISC), 3-Addr (`RISC`)</td><td>3-Addr compact expression; 0-Addr tiniest instruction!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>RISC vs CISC (`PYQ`)</b></td><td><b>RISC:</b> Fixed length, Load/Store RAM, Hardwired CU, ~1 CPI<br><b>CISC:</b> Variable length, Mem-to-Mem ops, Microprogrammed CU</td><td>Modern x86 decodes CISC ops internally into RISC micro-ops!</td><td>{pcluster()}</td></tr></table>",
             sub="IEEE 754 Bias 127/1023, Booth Signed Mult, 0-3 Address & RISC vs CISC")
    )

    p3 = (
        card("3.1 Addressing Modes (Effective Address EA Formulas) & Control Unit", "MIMP",
             f"<div class='svg-box'>{coa_svgs.svg_addressing_and_cu()}</div>"
             f"<table><tr><th>Addressing Mode</th><th>Effective Address (`EA`) Formula</th><th>Primary Programming Use</th></tr>"
             f"<tr><td><b>Immediate / Direct</b></td><td>Operand INSIDE instruction (`#5`) / `EA = Addr`</td><td>Constants (0 mem reads!) / Static Globals (1 RAM read)</td></tr>"
             f"<tr><td><b>Indirect / Reg Indirect</b></td><td>`EA = M[Addr]` (2 RAM reads!) / `EA = [R]` (pointers)</td><td>C Pointers &amp; multi-level dynamic references</td></tr>"
             f"<tr><td><b>PC-Relative / Indexed</b></td><td>`EA = PC_next + Offset` / `EA = Base + Index_Reg`</td><td>Position-independent Branches / Traversing Arrays!</td></tr></table>"
             f"<ul class='pts'><li><b>Hardwired CU</b> (combinational FSM logic -> ultra-fast RISC, hard to modify) vs <b>Microprogrammed CU</b> (`Control Memory` ROM of microinstructions; Horizontal wider/faster parallel vs Vertical encoded/compact!).</li></ul>",
             sub="EA Math, Relocation PC-Relative, Hardwired vs Horizontal/Vertical CU")
    )

    p4 = (
        card("4.1 Memory Hierarchy, Cache Mapping (`Tag/Set/Word`) & AMAT Math", "MIMP",
             f"<div class='svg-box'>{coa_svgs.svg_memory_hierarchy_and_cache()}</div>"
             f"<div class='fml-box'>Cache Math (`PYQ`!): `Total RAM Bits = Address = Tag + Line/Set_Idx + Block_Offset` | `AMAT = H*Tc + (1-H)*(Tc + Tm)` (Sequential) or `AMAT = Tc + (1-H)*Tm` (Simul)</div>"
             f"<table><tr><th>Cache Mapping</th><th>Index Bits Formula</th><th>Comparators &amp; Conflict Thrashing</th></tr>"
             f"<tr><td><b>Direct Mapped</b></td><td>`Block_Num mod N_lines` (`log2(Lines)` idx bits)</td><td><b>1 comparator</b> (`fastest!`), highest conflict misses!</td></tr>"
             f"<tr><td><b>Fully Associative</b></td><td><b>`0` index bits</b> (any block in any line!)</td><td>Compares ALL tags concurrently (expensive), ZERO conflict!</td></tr>"
             f"<tr><td><b>K-Way Set Associative</b></td><td>`S = Lines / K` sets (`log2(S)` set idx bits)</td><td>`K` comparators balanced; <b>Write-Through vs Write-Back (Dirty bit)</b></td></tr></table>",
             sub="Tag/Index/Offset Split, Direct vs Set-Associative, AMAT & Write-Back")
    )

    p5 = (
        card("5.1 Instruction Pipelining (Hazards & Speedup) & I/O DMA Transfer", "MIMP",
             f"<div class='svg-box'>{coa_svgs.svg_pipeline_and_flynn()}</div>"
             f"<div class='fml-box'>Pipeline Clock &amp; Speedup (`PYQ`!): `Tp = max(stage delays) + Latch` | `k-stage n-instr Time = (k + n - 1) * Tp` | `Ideal Speedup = k` (`As n -&gt; inf`)</div>"
             f"<ul class='pts'>"
             f"<li><b>3 Pipeline Hazards:</b> <b>Structural</b> (hardware bus conflict), <b>Data</b> (`RAW` True, `WAR`, `WAW` -> solved by <b>Operand Forwarding</b> / Renaming), <b>Control</b> (branches -> Branch Prediction / Delayed Branch).</li>"
             f"<li><b>I/O Modes &amp; Interrupts:</b> Programmed I/O (CPU busy-waits) -&gt; Interrupt-Driven (ISR) -&gt; <b>DMA Controller (`Cycle Stealing` / Burst transfers bulk disk blocks directly to RAM bypassing CPU per byte!)</b>. Daisy Chaining resolves interrupt priority (`closest to CPU wins`).</li>"
             f"</ul>",
             sub="(k+n-1) Cycles, Forwarding Data Hazards, Flynn SISD-MIMD & DMA")
    )

    p6 = (
        card("6.1 Verified COA Formula Quick-Checks & Top BPSC TRE PYQs", "PYQ",
             mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "5-stage instruction pipeline (`Tp = 10ns`) executes `100` independent instructions. Total time &amp; ideal speedup?",
                  "<b>A) `1040 ns` &amp; `5x`</b> &nbsp; B) `5000 ns` &amp; `5x` &nbsp; C) `1000 ns` &nbsp; D) `510 ns`",
                  "A) `(k + n - 1) * Tp = (5 + 100 - 1) * 10 = 1040 ns` (vs 5000 ns non-pipelined)!"),
                 ("MIMP", "GATE / COA", "32-bit physical address space, `64 KB` 4-way Set-Associative cache, `64 B` block size. Find `[Tag | Set | Offset]` bits:",
                  "<b>A) `18 | 8 | 6`</b> &nbsp; B) `16 | 10 | 6` &nbsp; C) `20 | 6 | 6` &nbsp; D) `14 | 12 | 6`",
                  "A) Offset = `log2(64) = 6`; Total lines = `64K / 64 = 1024`; Sets = `1024 / 4 = 256` (`8` set bits); Tag = `32 - 8 - 6 = 18`!"),
                 ("MIMP", "IEEE 754", "Bias used for Exponent field in IEEE 754 Single Precision (`32-bit`) vs Double Precision (`64-bit`)?",
                  "<b>A) `127` &amp; `1023`</b> &nbsp; B) `128` &amp; `1024` &nbsp; C) `64` &amp; `512` &nbsp; D) `255` &amp; `2047`",
                  "A) `2^(k-1) - 1`: 8-bit exp -> `127`; 11-bit exp -> `1023`."),
                 ("MIMP", "Memory / IO", "Which I/O technique transfers large disk blocks straight to RAM without interrupting CPU on every single byte?",
                  "<b>A) DMA (Direct Memory Access)</b> &nbsp; B) Polling Programmed I/O &nbsp; C) Busy Wait &nbsp; D) Only ALU",
                  "A) DMA acts as bus master (`HOLD/HLDA`) moving entire blocks, interrupting CPU only on completion!"),
                 ("IMP", "ISA / RISC", "Which addressing mode stores operand value directly inside the instruction bits requiring zero memory fetch?",
                  "<b>A) Immediate Addressing</b> &nbsp; B) Indirect &nbsp; C) Direct &nbsp; D) Indexed",
                  "A) Useful for small constants (`ADD R1, #5`)."),
                 ("IMP", "Hazards", "Which Data Hazard is eliminated cleanly using ALU-to-ALU Operand Forwarding without stalling?",
                  "<b>A) RAW (Read After Write — True Dependency)</b> &nbsp; B) Structural bus &nbsp; C) Page fault &nbsp; D) Interrupt",
                  "A) Forwards computed ALU value directly to next instruction's EX stage before WB!"),
             ]),
             sub="Worked Pipeline/Cache Numericals & Verified COA PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "8.Computer_Organization_and_Architecture", "COA_Cheat.pdf"),
        "subject": "Computer Organization & Architecture (COA)",
        "priority_label": "TIER 2 • NUMERICAL HEAVY",
        "title": "Computer Organization & Architecture (COA) — Revision Cheat Book",
        "subtitle": "Von Neumann/Harvard, IEEE 754, Booth's, Addressing Modes, Cache Mapping/AMAT, Pipelining & DMA",
        "sections": [
            ("1. Von Neumann vs Harvard & Registers", "1. Arch & Regs", "MIMP", p1),
            ("2. IEEE 754, Booth's, ISA & RISC/CISC", "2. IEEE & ISA", "MIMP", p2),
            ("3. Addressing Modes & Control Units", "3. Addr & CU", "MIMP", p3),
            ("4. Cache Mapping (Tag/Set/Word) & AMAT", "4. Cache Math", "MIMP", p4),
            ("5. Pipelining Hazards, Flynn & DMA I/O", "5. Pipe & DMA", "MIMP", p5),
            ("6. Worked Numericals & Top COA PYQs", "6. Top PYQs", "PYQ", p6),
        ],
    }


def spec_se() -> dict:
    # 5 full A4 pages for 9.Software_Engineering/SE_Cheat.pdf
    p1 = (
        card("1.1 SDLC Process Models (`Waterfall, V-Model, Spiral, RAD, Agile`)", "MIMP",
             f"<div class='svg-box'>{se_svgs.svg_sdlc_waterfall_and_spiral()}</div>"
             f"<table><tr><th>SDLC Model</th><th>Core Mechanism &amp; Best Use Case</th><th>Key Weakness / Exam Fact</th><th>Priority</th></tr>"
             f"<tr><td><b>Waterfall &amp; V-Model</b></td><td>Sequential phases (`Req-&gt;Design-&gt;Code-&gt;Test`); V ties test levels to specs</td><td><b>Rigid to late changes!</b> Best for stable clear scopes</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Prototype &amp; RAD</b></td><td>Quick mock UI clarifies vague reqs; RAD delivers components in `60–90` days</td><td>Prototype throwaway vs Evolutionary; RAD needs skilled teams</td><td>{pb('IMP')}</td></tr>"
             f"<tr><td><b>Spiral (Barry Boehm)</b></td><td>4 Quadrants iterated per loop: Objectives, <b>Risk Analysis</b>, Engg, Eval</td><td><b>Explicit Risk Management focus!</b> Expensive for small apps</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Agile / Scrum (`PYQ`)</b></td><td>Working software &gt; docs; Sprints (`1–4 wks`), Standups, Backlog, Retrospective</td><td>PO (what), <b>Scrum Master (process)</b>, Dev Team (`3-9`)</td><td>{pcluster()}</td></tr></table>",
             sub="Boehm Spiral Quadrants, V-Model Verification vs Validation & Scrum Roles")
    )

    p2 = (
        card("2.1 Requirements Engineering, SRS (IEEE 830), DFDs & Modular Design", "MIMP",
             f"<div class='svg-box'>{se_svgs.svg_dfd_and_cohesion_coupling()}</div>"
             f"<div class='fml-box'>Golden Software Design Rule (`PYQ`!): Aim for <b>HIGH Cohesion</b> (single-focused module) + <b>LOW Coupling</b> (minimal inter-module interdependence)!</div>"
             f"<ul class='pts'>"
             f"<li><b>Requirements &amp; SRS:</b> <b>Functional</b> (features: 'generate OTP') vs <b>Non-Functional</b> (latency `&lt;2s`, uptime `99.9%`). Good IEEE SRS = Complete, Consistent, Unambiguous, Verifiable, Traceable (`RTM`). Feasibility: Technical, Economic (`ROI`), Operational, Schedule.</li>"
             f"<li><b>Cohesion Rank (Worst -&gt; Best):</b> Coincidental &lt; Logical &lt; Temporal &lt; Procedural &lt; Communicational &lt; Sequential &lt; <b>Functional (`BEST!`)</b>.</li>"
             f"<li><b>Coupling Rank (Best -&gt; Worst):</b> <b>Data (`BEST!`)</b> &lt; Stamp &lt; Control &lt; External &lt; Common (Global) &lt; <b>Content (`WORST!`)</b>.</li>"
             f"</ul>",
             sub="IEEE SRS, DFD Rules, Cohesion High-to-Low & Coupling Low-to-High")
    )

    p3 = (
        card("3.1 UML Diagrams, Software Metrics (`LOC, FP`) & COCOMO Estimation", "MIMP",
             f"<div class='svg-box'>{se_svgs.svg_uml_class_usecase()}</div>"
             f"<table><tr><th>UML / Estimation Concept</th><th>Key Notation / Exact Formula</th><th>Exam Fact / Distinction</th></tr>"
             f"<tr><td><b>UML Structural vs Behavioral</b></td><td><b>Static:</b> Class, Object, Component, Deployment · <b>Dynamic:</b> Use Case, Sequence, Activity, State</td><td>Class boxes: `[Name | Attributes | Methods]`; Diamond filled = Composition!</td></tr>"
             f"<tr><td><b>Function Points (`FP`)</b></td><td>Inputs, Outputs, Inquiries, Files, Interfaces weighted x VAF</td><td><b>Language-independent</b> early size metric (unlike `LOC`!)</td></tr>"
             f"<tr><td><b>COCOMO (Boehm `1981`)</b></td><td>`Effort = a * (KLOC)^b` (PM) · `Time = c * (Effort)^d` (Months)</td><td><b>Organic (`a=2.4, b=1.05`)</b> · Semi-Detached (`3.0, 1.12`) · <b>Embedded (`3.6, 1.20`)</b></td></tr></table>",
             sub="UML 2 Categories, Language-Free Function Points & COCOMO Modes")
    )

    p4 = (
        card("4.1 Software Testing, Cyclomatic Complexity `V(G)`, Maintenance & Quality", "MIMP",
             f"<div class='svg-box'>{se_svgs.svg_testing_and_cfg()}</div>"
             f"<div class='fml-box'>McCabe Cyclomatic Complexity (`PYQ`!): &nbsp; `V(G) = E - N + 2` &nbsp;=&nbsp; `Predicate_Nodes(P) + 1` &nbsp;=&nbsp; `Bounded_Regions + 1` (Min test cases for Basis Path!)</div>"
             f"<table><tr><th>Testing / Process</th><th>Core Definition &amp; Technique</th><th>Exam Contrast</th><th>Priority</th></tr>"
             f"<tr><td><b>Black-Box vs White-Box</b></td><td><b>Black (Spec):</b> Equivalence Partitioning &amp; Boundary Value · <b>White (Code):</b> Branch/Path</td><td>Unit -&gt; Integration -&gt; System -&gt; Acceptance (`Alpha/Beta`)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Verification vs Validation</b></td><td>Verification: 'Build product RIGHT' (Static Reviews) · Validation: 'Build RIGHT product' (Run)</td><td>Regression testing re-runs after fixes to verify no new bugs!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>4 Maintenance Types (`PYQ`)</b></td><td><b>Corrective</b> (fix bugs), <b>Adaptive</b> (new OS/cloud), <b>Perfective</b> (new features — ~60%!), <b>Preventive</b></td><td>SCM controls version baselines; <b>CMMI Levels 1–5</b> (`Initial -&gt; Optimizing`)</td><td>{pcluster()}</td></tr></table>",
             sub="Black vs White Box, V(G) Basis Path, Regression, Maintenance & CMMI 1-5")
    )

    p5 = (
        card("5.1 DevOps, PERT/CPM Basics & Top BPSC TRE Software Engg PYQs", "PYQ",
             f"<div class='svg-box'>{se_svgs.svg_scrum_and_devops()}</div>"
             + mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "Most desirable combination of Module Coupling and Module Cohesion in Software Design:",
                  "<b>A) LOW Coupling &amp; HIGH Cohesion</b> &nbsp; B) High Coupling &amp; Low Cohesion &nbsp; C) Content Coupling &nbsp; D) Coincidental Cohesion",
                  "A) Independent single-responsibility modules minimize ripple bugs and maximize reuse."),
                 ("MIMP", "BPSC TRE PYQ", "A Control Flow Graph has `12` edges, `10` nodes, and `1` connected component. Compute Cyclomatic Complexity `V(G)`:",
                  "<b>A) `4` (`12 - 10 + 2`)</b> &nbsp; B) `2` &nbsp; C) `22` &nbsp; D) `12`",
                  "A) `V(G) = E - N + 2 = 4` independent basis test paths minimum!"),
                 ("MIMP", "SDLC / Risk", "Which SDLC model explicitly incorporates a dedicated Risk Analysis quadrant on every iterative loop?",
                  "<b>A) Spiral Model (Barry Boehm)</b> &nbsp; B) Waterfall &nbsp; C) Big Bang &nbsp; D) Pure Code-and-Fix",
                  "A) Identifies &amp; mitigates technical/cost risks before committing heavy build effort."),
                 ("MIMP", "Maintenance", "Updating billing code so an old ERP works after migrating from Windows 10 to Linux Cloud is:",
                  "<b>A) Adaptive Maintenance</b> &nbsp; B) Corrective &nbsp; C) Preventive &nbsp; D) Unit Testing",
                  "A) Adapts software to changed hardware/OS/regulatory environments."),
                 ("IMP", "CMMI Levels", "Correct ascending order of the 5 CMMI Maturity Levels:",
                  "<b>A) Initial -&gt; Managed -&gt; Defined -&gt; Quantitatively Managed -&gt; Optimizing</b> &nbsp; B) Optimizing -&gt; Initial &nbsp; C) Alpha -&gt; Beta &nbsp; D) Static -&gt; Dynamic",
                  "A) Continuous process improvement sits at Level 5 (`Optimizing`)."),
                 ("IMP", "Testing", "Testing boundary ages `17, 18, 19` and `59, 60, 61` for rule `18 <= age <= 60` uses:",
                  "<b>A) Boundary Value Analysis (Black-Box)</b> &nbsp; B) Branch White-Box &nbsp; C) COCOMO &nbsp; D) White-Box Loop",
                  "A) Most off-by-one conditional bugs cluster right on min/max boundary edges!"),
             ]),
             sub="Scrum/DevOps Pipeline & Verified Software Engineering PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "9.Software_Engineering", "SE_Cheat.pdf"),
        "subject": "Software Engineering (SE)",
        "priority_label": "TIER 2 • HIGH-YIELD DESIGN/TEST",
        "title": "Software Engineering (SE) — Complete Quick Revision Cheat Book",
        "subtitle": "SDLC Models (Spiral/Agile), SRS/DFDs, Cohesion/Coupling, UML, COCOMO, Testing V(G), Maintenance & CMMI",
        "sections": [
            ("1. SDLC Models (Waterfall, Spiral, RAD, Agile)", "1. SDLC Models", "MIMP", p1),
            ("2. SRS, DFDs, Cohesion & Coupling", "2. Design & SRS", "MIMP", p2),
            ("3. UML Diagrams, FP & COCOMO Estimation", "3. UML & COCOMO", "MIMP", p3),
            ("4. Testing, V(G), Maintenance & CMMI", "4. Testing & QA", "MIMP", p4),
            ("5. DevOps & Top Software Engg PYQs", "5. DevOps & PYQs", "PYQ", p5),
        ],
    }


def spec_pandas() -> dict:
    # 5 full A4 pages for 10.Data_Handling_using_Pandas/Pandas_Cheat.pdf
    p1 = (
        card("1.1 Pandas Data Structures, Series Creation & Vectorized Operations", "MIMP",
             f"<div class='def-box'><b>Python Pandas (`import pandas as pd`):</b> High-speed panel data library built atop <b>NumPy C-arrays</b>. Core objects: <b>1D `Series`</b> (labeled homogeneous vector) &amp; <b>2D `DataFrame`</b> (tabular rows x columns with heterogeneous dtypes).</div>"
             f"<div class='svg-box'>{pandas_svgs.svg_pandas_structures_and_loc()}</div>"
             f"{codeblk('''import pandas as pd
s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
print(s['b'], s.values, s.index.tolist(), s * 2)''', '20  [10 20 30]  [\'a\',\'b\',\'c\']  [20, 40, 60]', 'Python')}",
             sub="Series vs NumPy Array, Custom Labels & Label Alignment NaN")
    )

    p2 = (
        card("2.1 DataFrame Indexing (`loc` vs `iloc`, `at/iat`), Attributes & Edits", "MIMP",
             f"<table><tr><th>Accessor / Method</th><th>Lookup Type &amp; Bounds Trap (`PYQ`!)</th><th>Worked Slice Example</th><th>Priority</th></tr>"
             f"<tr><td><b>`df.loc[r, c]`</b></td><td>Label-based · <b>STOP label IS INCLUSIVE!</b></td><td>`df.loc['r1':'r3', 'Name']` keeps `'r3'`!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>`df.iloc[i, j]`</b></td><td>0-based Integer position · <b>STOP IS EXCLUSIVE!</b></td><td>`df.iloc[0:3, 0:2]` returns rows `0,1,2` only!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>`at[]` / `iat[]`</b></td><td>Ultra-fast single scalar cell access (label / int)</td><td>`df.at[2, 'Marks'] = 95`</td><td>{pb('IMP')}</td></tr>"
             f"<tr><td><b>Inspection APIs</b></td><td>`head(5)`, `tail(5)`, `info()`, `describe()`, `shape`, `dtypes`</td><td>`describe()` summarizes numeric stats (`NaN` auto-skipped!)</td><td>{pb('MIMP')}</td></tr></table>"
             f"<ul class='pts'><li><b>Row/Col Ops:</b> Add col `df['Total'] = df['A'] + df['B']`; Delete via `df.drop('col', axis=1, inplace=True)`; Rename via `df.rename(columns={{'A':'Alpha'}})`!</li></ul>",
             sub="loc Inclusive Stop vs iloc Exclusive Stop, shape/dtypes & drop(axis=1)")
    )

    p3 = (
        card("3.1 File I/O (`CSV/Excel/JSON/SQL`) & Data Cleaning (`NaN`/Duplicates)", "MIMP",
             f"<div class='grid2'>"
             f"{codeblk('''df = pd.read_csv('marks.csv', sep=',', header=0, na_values=['NA'])
df.to_csv('out.csv', index=False) # Avoid extra Unnamed: 0 col!
# Missing Data & Types:
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
df.drop_duplicates(subset=['Roll'], keep='first', inplace=True)''', 'Cleans NAs & deduplicates cleanly without index bloat', 'Python')}"
             f"<div class='box box-navy'><h3>Cleaning &amp; Casting Toolkit</h3><ul class='pts'>"
             f"<li><b>Missing Check:</b> `df.isna().sum()` (`notna()` opposite).</li>"
             f"<li><b>Drop vs Fill:</b> `dropna(axis=0)` removes rows; `fillna(0 / method)` imputes cleanly (`NaN == NaN` is `False` in Python!).</li>"
             f"<li><b>Duplicates &amp; Cast:</b> `duplicated()` returns Bool mask; `drop_duplicates()` removes dupes; `df['Roll'].astype(int)` casts dtype!</li></ul></div></div>",
             sub="read_csv Params, index=False, isna/dropna/fillna & astype()")
    )

    p4 = (
        card("4.1 Manipulation (`sort, apply, map`), `groupby()`, Joins (`merge/concat`) & Reshaping", "MIMP",
             f"<div class='svg-box'>{pandas_svgs.svg_groupby_and_joins()}</div>"
             f"<table><tr><th>Operation</th><th>Key Syntax &amp; Options</th><th>Exam / Output Rule</th></tr>"
             f"<tr><td><b>Filter &amp; Sort</b></td><td>`df[(df['Age']&gt;18) &amp; (df['Pass']==True)]` (`&amp;` NOT `and`!)</td><td>`sort_values('Marks', ascending=False)` vs `sort_index()`</td></tr>"
             f"<tr><td><b>`apply` / `map` / Counts</b></td><td>`df['Col'].map(fn)` (Series 1D) · `df.apply(fn, axis=1)`</td><td>`df['City'].value_counts()` sorts descending frequencies!</td></tr>"
             f"<tr><td><b>`groupby()` &amp; `agg()`</b></td><td>`df.groupby('Dept')['Sal'].agg(['mean','max','count'])`</td><td>Split-Apply-Combine splits groups ignoring NaNs</td></tr>"
             f"<tr><td><b>Combine &amp; Reshape</b></td><td>`pd.concat([d1,d2])` · `pd.merge(d1,d2, on='id', how='left')`</td><td>`pivot_table()` aggregates dupes; `melt()` wide -&gt; tall!</td></tr></table>",
             sub="Boolean Filtering (& |), GroupBy Split-Apply-Combine, Merge vs Concat & Pivot/Melt")
    )

    p5 = (
        card("5.1 Datetime Time-Series, Plotting (`Matplotlib`) & Top Pandas PYQs", "PYQ",
             f"<div class='svg-box'>{pandas_svgs.svg_matplotlib_chart_guide()}</div>"
             + mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "Output of `df.loc[1:3]` vs `df.iloc[1:3]` on DataFrame with default integer index `[0, 1, 2, 3, 4]`:",
                  "<b>A) `loc` returns 3 rows (`1,2,3`); `iloc` returns 2 rows (`1,2`)</b> &nbsp; B) Both 2 rows &nbsp; C) Both 3 rows &nbsp; D) KeyError",
                  "A) `loc` treats endpoints as INCLUSIVE labels; `iloc` treats stop index as EXCLUSIVE!"),
                 ("MIMP", "Pandas IO", "Which parameter in `df.to_csv('data.csv')` prevents saving unwanted `0, 1, 2...` row index numbers as a column?",
                  "<b>A) `index=False`</b> &nbsp; B) `header=None` &nbsp; C) `sep=';'` &nbsp; D) `na_rep='0'`",
                  "A) Eliminates `'Unnamed: 0'` extra index column on reload!"),
                 ("MIMP", "Filtering", "Why does `df[df['A'] > 5 and df['B'] < 10]` raise `ValueError` in Pandas?",
                  "<b>A) Must use bitwise `&amp;` with parentheses `(cond1) &amp; (cond2)`</b> &nbsp; B) Use `OR` &nbsp; C) Missing semicolon &nbsp; D) Invalid Series",
                  "A) Python `and` cannot evaluate truthiness of multi-row Boolean Series!"),
                 ("MIMP", "Series Math", "Adding `s1([1,2], index=['a','b']) + s2([10,20], index=['b','c'])` produces:",
                  "<b>A) `a: NaN, b: 12.0, c: NaN`</b> &nbsp; B) `[11, 22]` &nbsp; C) IndexError &nbsp; D) `a: 1, b: 22`",
                  "A) Pandas aligns arithmetic by index labels; unmatched keys yield `NaN` (float)!"),
                 ("IMP", "Time Series", "Which method converts string dates `'2026-08-15'` into datetime index &amp; computes 7-day moving average?",
                  "<b>A) `pd.to_datetime()` &amp; `.rolling(7).mean()`</b> &nbsp; B) `astype(int)` &nbsp; C) `dropna()` &nbsp; D) `melt()`",
                  "A) `resample('M').sum()` groups monthly frequency after `set_index`."),
                 ("IMP", "Visuals", "Which `df.plot(kind=...)` visualizes numeric distribution frequency bins vs quartiles/outliers?",
                  "<b>A) `'hist'` vs `'box'`</b> &nbsp; B) `'pie'` vs `'line'` &nbsp; C) `'bar'` only &nbsp; D) `'scatter'`",
                  "A) Histogram bins continuous ranges; Box plot marks Median, IQR &amp; outliers."),
             ]),
             sub="Datetime Resample/Rolling, Matplotlib Plot Types & Top Pandas PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "10.Data_Handling_using_Pandas", "Pandas_Cheat.pdf"),
        "subject": "Data Handling Using Pandas",
        "priority_label": "TIER 2 • NCERT + DATA SCIENCE",
        "title": "Data Handling Using Pandas — Complete Quick Revision Cheat Book",
        "subtitle": "Series vs DataFrame, loc vs iloc, CSV/SQL I/O, Data Cleaning, GroupBy/Merge, Pivot, Time Series & Charts",
        "sections": [
            ("1. Pandas Intro & Series Vector Ops", "1. Series Intro", "MIMP", p1),
            ("2. DataFrames, loc vs iloc & Edits", "2. loc vs iloc", "MIMP", p2),
            ("3. File I/O (CSV/Excel/SQL) & Cleaning", "3. I/O & Clean", "MIMP", p3),
            ("4. GroupBy, Merge Joins, Pivot & Melt", "4. Group & Merge", "MIMP", p4),
            ("5. Time Series, Plots & Top Pandas PYQs", "5. Plots & PYQs", "PYQ", p5),
        ],
    }


def spec_toc() -> dict:
    # 6 full A4 pages for 11.Theory_of_Computation/TOC_Cheat.pdf
    p1 = (
        card("1.1 Formal Languages, Closures (`Sigma* / Sigma+`) & Chomsky Hierarchy", "MIMP",
             f"<div class='fml-box'>String Length `|epsilon| = 0` · Substrings of length-n unique-char string = `n(n+1)/2 + 1` · `Sigma+ = Sigma* - {{epsilon}}` · `|L|` Countably Infinite; `2^(Sigma*)` Uncountable!</div>"
             f"<div class='svg-box'>{toc_svgs.svg_chomsky_and_dfa()}</div>"
             f"<table><tr><th>Chomsky Type</th><th>Language / Grammar</th><th>Recognizing Automaton</th><th>Example Language</th><th>Priority</th></tr>"
             f"<tr><td><b>Type 3 (Smallest)</b></td><td><b>Regular</b> (`A-&gt;aB | a`)</td><td><b>Finite Automata (`DFA/NFA`)</b></td><td>`(a+b)*abb`, Div-by-3</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Type 2</b></td><td><b>Context-Free (`CFG`: `A-&gt;alpha`)</b></td><td><b>Pushdown Automata (`PDA`, 1 Stack)</b></td><td>`{{a^n b^n}}`, Balanced `()`</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Type 1</b></td><td><b>Context-Sensitive (`CSG`: `|a|&lt;=|b|`)</b></td><td><b>Linear Bounded Automata (`LBA`)</b></td><td>`{{a^n b^n c^n}}`</td><td>{pb('IMP')}</td></tr>"
             f"<tr><td><b>Type 0 (Largest)</b></td><td><b>Recursively Enumerable (`RE`)</b></td><td><b>Turing Machine (`TM` Unbounded Tape)</b></td><td>`L_u` Acceptance (`Halts if Yes`)</td><td>{pcluster()}</td></tr></table>",
             sub="Chomsky Containment T3 < T2 < T1 < T0, Strings & Automata Power")
    )

    p2 = (
        card("2.1 Finite Automata (`DFA vs NFA`, Minimization, Moore & Mealy)", "MIMP",
             f"<table><tr><th>Automaton Feature</th><th>DFA (`Deterministic`)</th><th>NFA / Epsilon-NFA</th></tr>"
             f"<tr><td><b>Transition Function `delta`</b></td><td>`Q x Sigma -&gt; Q` (EXACT 1 path per symbol)</td><td>`Q x (Sigma U {{eps}}) -&gt; 2^Q` (0, 1 or many paths)</td></tr>"
             f"<tr><td><b>Power &amp; State Bound (`PYQ`)</b></td><td>Exact SAME language class (`Regular`)!</td><td><b>`n`-state NFA -&gt; at most `2^n` DFA states!</b></td></tr>"
             f"<tr><td><b>Moore vs Mealy Machine</b></td><td><b>Moore:</b> Output on <b>State (`n+1` len)</b></td><td><b>Mealy:</b> Output on <b>Transition Edge (`n` len)</b></td></tr></table>"
             f"<ul class='pts'><li><b>Myhill-Nerode Theorem:</b> Number of states in minimal DFA equals exact count of Equivalence Classes distinguishing suffix extensions! Regular Expressions (`Arden's: R = Q + RP =&gt; Q P*`) convert cleanly to/from FA.</li></ul>",
             sub="2^n NFA-to-DFA Blowup, Moore (n+1) vs Mealy (n), Myhill-Nerode & Arden's")
    )

    p3 = (
        card("3.1 Context-Free Grammar (CFG), Simplification, CNF/GNF & PDA", "MIMP",
             f"<div class='svg-box'>{toc_svgs.svg_pda_and_tm()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Ambiguity:</b> Grammar is Ambiguous if ONE string has `&gt;=2` distinct Parse Trees (or `&gt;=2` Leftmost Derivations). Some CFLs are <b>Inherently Ambiguous</b> (`{{a^i b^j c^k : i=j or j=k}}`).</li>"
             f"<li><b>Normal Forms (`PYQ`):</b> Simplify CFG in order: (1) Useless symbols -&gt; (2) Null `epsilon` -&gt; (3) Unit `A-&gt;B`. <b>Chomsky Normal Form (`CNF`):</b> ONLY `A -&gt; BC` or `A -&gt; a` (derivation length for string len `n` = strictly `2n - 1` steps!). <b>Greibach (`GNF`):</b> `A -&gt; a alpha` (`n` steps!).</li>"
             f"<li><b>DPDA vs NPDA (`PYQ`!):</b> Unlike DFA==NFA, <b>`DPDA` is STRICTLY WEAKER than `NPDA`!</b> `{{ww^R}}` palindromes need NPDA (non-deterministic midpoint guess)! Two acceptance modes (Final State vs Empty Stack) are equivalent for NPDA.</li>"
             f"</ul>",
             sub="CNF 2n-1 Steps, Ambiguity, Simplification Order & NPDA > DPDA")
    )

    p4 = (
        card("4.1 Turing Machines, Recursive vs RE Languages & Undecidability", "MIMP",
             f"<div class='svg-box'>{toc_svgs.svg_complexity_classes()}</div>"
             f"<table><tr><th>Language Class / Problem</th><th>TM Behavior &amp; Decidability Status</th><th>Classic Exam / Rice's Theorem Fact</th><th>Priority</th></tr>"
             f"<tr><td><b>Recursive (`Decidable`)</b></td><td>TM <b>ALWAYS HALTS</b> (`Accept` OR `Reject`)</td><td>Closed under Complement! Regular/CFL/CSL subset Recursive</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Recursively Enum (`RE`)</b></td><td>Halts &amp; accepts if `w in L`; may <b>LOOP FOREVER</b> if not!</td><td><b>If BOTH `L` &amp; `L'` are RE =&gt; `L` is Recursive (`Decidable`)!</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Undecidable Classics (`PYQ`)</b></td><td><b>Halting Problem (`HALT_TM`)</b>, `A_TM`, <b>PCP</b> (for alphabet `&gt;=2`), Empty CFL? NO (Empty CFG IS decidable; CFG Equivalence is UNDECIDABLE!)</td><td><b>Rice's Theorem:</b> ANY non-trivial semantic property of TM languages is Undecidable!</td><td>{pcluster()}</td></tr></table>",
             sub="Decidable vs Semi-Decidable (L+L'=Rec), Halting Problem, PCP & Rice's Thm")
    )

    p5 = (
        card("5.1 Master Closure Properties Matrix (REGULAR vs DCFL vs CFL vs REC vs RE)", "MIMP",
             f"<table><tr><th>Operation</th><th>Regular</th><th>DCFL</th><th>CFL</th><th>Recursive</th><th>RE</th></tr>"
             f"<tr><td><b>Union (`U`) &amp; Concat / Kleene*</b></td><td><b>YES</b></td><td><b>NO</b></td><td><b>YES</b></td><td><b>YES</b></td><td><b>YES</b></td></tr>"
             f"<tr><td><b>Intersection (`cap`) (`PYQ`!)</b></td><td><b>YES</b></td><td><b>NO</b></td><td><b>NO!!</b></td><td><b>YES</b></td><td><b>YES</b></td></tr>"
             f"<tr><td><b>Complement (`L'`) (`PYQ`!)</b></td><td><b>YES</b></td><td><b>YES!!</b></td><td><b>NO!!</b></td><td><b>YES</b></td><td><b>NO!!</b></td></tr>"
             f"<tr><td><b>Intersection with Regular</b></td><td>YES</td><td><b>YES</b></td><td><b>YES!!</b></td><td>YES</td><td>YES</td></tr></table>"
             f"<div class='tip-box'><b>Pumping Lemma Rule (`Not for Proving Regular!`):</b> Used ONLY to DISPROVE regularity (`{{a^n b^n}}`, primes) or CFL (`{{a^n b^n c^n}}`, `{{ww}}`) by contradiction! <b>P vs NP:</b> P (poly verify+solve) subseteq NP (poly verify); NP-Complete = SAT, 3-SAT, Clique, Vertex Cover, TSP!</div>",
             sub="CFL Not Closed under Intersection/Complement! DCFL Closed under Complement!")
    )

    p6 = (
        card("6.1 Verified GATE / BPSC TRE Theory of Computation PYQs", "PYQ",
             mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "Language `L = {{a^n b^n c^n : n &gt;= 1}}` belongs cleanly to which minimum Chomsky class?",
                  "<b>A) Context-Sensitive (Type 1) — NOT Context-Free</b> &nbsp; B) Regular &nbsp; C) Type 2 CFL &nbsp; D) Finite",
                  "A) Single PDA stack matches two counts (`a^n b^n`), failing on 3 equal counts (`a^n b^n c^n`)!"),
                 ("MIMP", "GATE / NET", "Context-Free Languages (`CFL`) are NOT closed under which pair of operations?",
                  "<b>A) Intersection &amp; Complement</b> &nbsp; B) Union &amp; Concatenation &nbsp; C) Kleene Star &amp; Union &nbsp; D) Regular Intersect",
                  "A) `L1 = a^n b^n c^m` &amp; `L2 = a^m b^n c^n` are both CFL, yet `L1 cap L2 = a^n b^n c^n` is NOT CFL!"),
                 ("MIMP", "GATE / TOC", "If BOTH a language `L` and its complement `L'` are Recursively Enumerable (`RE`), then `L` is guaranteed:",
                  "<b>A) Decidable / Recursive</b> &nbsp; B) Non-RE &nbsp; C) Strictly Regular &nbsp; D) Strictly Empty",
                  "A) Run TMs for `L` and `L'` in parallel — one MUST halt and accept!"),
                 ("MIMP", "Automata", "A CNF grammar derives a string of length `n = 6` terminals. Exact number of derivation steps?",
                  "<b>A) `11` (`2n - 1`)</b> &nbsp; B) `6` &nbsp; C) `12` &nbsp; D) `36`",
                  "A) `n - 1 = 5` binary non-terminal splits (`A->BC`) + `n = 6` terminal rules (`A->a`) = `11`!"),
                 ("MIMP", "PDA / NPDA", "Which statement accurately compares DFA/NFA vs DPDA/NPDA power?",
                  "<b>A) DFA == NFA, whereas NPDA &gt; DPDA (`{{ww^R}}` needs NPDA!)</b> &nbsp; B) NFA &gt; DFA &nbsp; C) DPDA == NPDA &nbsp; D) Both equal TM",
                  "A) Nondeterminism adds strict extra language power for Pushdown Automata!"),
                 ("IMP", "Decidability", "Which problem IS Decidable (`YES` algorithm exists) for Context-Free Grammars (`CFG`)?",
                  "<b>A) Emptiness (`L(G) == empty?`) &amp; Membership</b> &nbsp; B) Equivalence `L(G1)==L(G2)` &nbsp; C) Ambiguity &nbsp; D) Halting TM",
                  "A) Emptiness &amp; CYK Membership are decidable for CFGs; Equivalence &amp; Ambiguity are Undecidable!"),
             ]),
             sub="Must-Know Closure, CNF Steps, Chomsky & Undecidability PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "11.Theory_of_Computation", "TOC_Cheat.pdf"),
        "subject": "Theory of Computation (TOC)",
        "priority_label": "TIER 2 • GATE/NET + TRE PYQ",
        "title": "Theory of Computation (TOC) — Complete Quick Revision Cheat Book",
        "subtitle": "Chomsky Hierarchy, DFA/NFA/Moore/Mealy, Regex/Arden, CFG/CNF, DPDA vs NPDA, Turing/Halting & Closures",
        "sections": [
            ("1. Strings, Closures & Chomsky Hierarchy", "1. Chomsky", "MIMP", p1),
            ("2. Finite Automata (DFA/NFA & Moore/Mealy)", "2. FA & Regex", "MIMP", p2),
            ("3. CFG Simplification, CNF & Pushdown Automata", "3. CFG & PDA", "MIMP", p3),
            ("4. Turing Machines, Decidability & Rice's Thm", "4. TM & Decid", "MIMP", p4),
            ("5. Master Closure Matrix & P/NP Classes", "5. Closures", "MIMP", p5),
            ("6. Verified GATE/TRE TOC Exam PYQs", "6. Top PYQs", "PYQ", p6),
        ],
    }


def spec_ethics() -> dict:
    # 5 full A4 pages for 12.Society_Law_and_Ethics/Ethics_Cheat.pdf
    p1 = (
        card("1.1 Digital Society, Digital Divide, Plagiarism & Cyber Ethics", "MIMP",
             f"<div class='def-box'><b>Computer &amp; Cyber Ethics:</b> Moral principles governing responsible use of computers, data &amp; networks — respecting privacy, honesty, IP ownership, and avoiding harm or unfair algorithmic exclusion.</div>"
             f"<ul class='pts'>"
             f"<li><b>Digital Society &amp; Digital Divide (`PYQ`):</b> Gap between communities having fast Internet/digital literacy vs those lacking access (`rural/elderly/economic`). Bridged via <b>Digital India, BharatNet, PMGDISHA, Accessible UI (`screen readers/WCAG`)</b>.</li>"
             f"<li><b>Plagiarism vs IPR Infringement:</b> <b>Plagiarism</b> = ethical offense passing someone else's writing/code as yours without citation; <b>Copyright/Piracy</b> = illegal unauthorized copying/distribution (`Section 63 Copyright Act`).</li>"
             f"<li><b>Netiquette &amp; Digital Footprints:</b> Active (posts/tweets) vs Passive (cookies/IP logs) permanent trails; polite verified communication online.</li>"
             f"</ul>",
             sub="Digital Inclusion, Active/Passive Footprints, Netiquette & Plagiarism")
    )

    p2 = (
        card("2.1 Information Technology Act, 2000 (Amended 2008) — Key Sections", "MIMP",
             f"<div class='svg-box'>{ethics_svgs.svg_it_act_framework()}</div>"
             f"<table><tr><th>IT Act Section</th><th>Exact Legal Subject</th><th>Penalty / Exam Verification Fact</th><th>Priority</th></tr>"
             f"<tr><td><b>Sec 4 &amp; Sec 5 &amp; Sec 10A</b></td><td>Electronic Records, Digital Sig &amp; E-Contracts</td><td>Grants electronic contracts/OTP/PKI full legal validity (`10A added 2008`)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Sec 43 &amp; Sec 66</b></td><td>Unauthorized Access / Virus Damage</td><td>Sec 43 = Civil compensation; Sec 66 = Criminal dishonest hacking (`3 yrs / Rs 5L`)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Sec 66C &amp; Sec 66D (`PYQ`)</b></td><td><b>Identity Theft (`66C`)</b> &amp; Impersonation (`66D`)</td><td>Fraudulent password/signature theft vs cheating by personation (`3 yrs / Rs 1L`)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Sec 66F &amp; Sec 67 &amp; Sec 79</b></td><td>Cyber Terrorism, Obscenity, Intermediary</td><td>`66F` = Life imprisonment; <b>`Sec 79` = Safe Harbour protection</b> if due diligence kept!</td><td>{pb('MIMP')}</td></tr></table>",
             sub="IT Act 2000 Core Sections: 4, 5, 10A, 43, 66C/D/F, 67 & Sec 79")
    )

    p3 = (
        card("3.1 Privacy, DPDP Act 2023 & Cybercrime / Social Engineering", "MIMP",
             f"<div class='svg-box'>{ethics_svgs.svg_dpdp_2023_flow()}</div>"
             f"<ul class='pts'>"
             f"<li><b>DPDP Act, 2023 (India):</b> Protects <b>Data Principal</b> (user/citizen) against misuse by <b>Data Fiduciary</b> (platform/company); requires free, informed, withdrawable <b>Consent</b>, breach reporting &amp; creates <b>Data Protection Board (`penalties up to Rs 250 Cr!`)</b>.</li>"
             f"<li><b>Major Cybercrimes:</b> <b>Phishing</b> (fake emails), <b>Smishing</b> (SMS), <b>Vishing</b> (voice OTP scam), <b>Ransomware</b> (encrypts files demanding crypto), <b>Cyberbullying / Cyberstalking</b>, &amp; <b>Social Engineering</b> (human trust manipulation!).</li>"
             f"<li><b>Ethical Hacking (`White Hat` vs `Black Hat` vs `Grey Hat`):</b> Authorized vulnerability testing with written scope &amp; <b>Responsible Disclosure</b>.</li>"
             f"</ul>",
             sub="Data Principal vs Fiduciary, Consent Rights, Phishing/Ransomware & White Hat")
    )

    p4 = (
        card("4.1 Intellectual Property Rights (IPR) & FOSS / Creative Commons Licenses", "MIMP",
             f"<div class='svg-box'>{ethics_svgs.svg_ipr_and_foss()}</div>"
             f"<table><tr><th>IPR / Software License</th><th>Protects What / Core Rule</th><th>Duration / Key Exam Distinction</th><th>Priority</th></tr>"
             f"<tr><td><b>Copyright vs Patent vs TM</b></td><td><b>Copyright:</b> Expression/Code/Books · <b>Patent:</b> Novel Invention · <b>TM:</b> Logos/Brands</td><td>Copyright: Life+60 yrs (IN); Patent: <b>20 yrs</b>; Trademark: 10 yrs (renewable)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>GPL (Copyleft) vs MIT/BSD (`PYQ`)</b></td><td><b>GPL:</b> Derivative modifications MUST stay open-source (`Viral Copyleft`) · <b>MIT/Apache:</b> Permissive!</td><td>Permissive (`MIT/BSD`) allows proprietary commercial bundling cleanly!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Freeware vs Shareware vs FOSS</b></td><td>Freeware (`Rs 0 closed binary`) · Shareware (`time/feature trial`) · FOSS (`source code + modify`)</td><td>Creative Commons (`BY/NC/SA/ND`) manages open digital content sharing</td><td>{pb('IMP')}</td></tr></table>",
             sub="Copyright/Patent/Trademark Terms, Copyleft GPL vs Permissive MIT & CC")
    )

    p5 = (
        card("5.1 E-Waste Management, AI Ethics & Top BPSC TRE Law/Ethics PYQs", "PYQ",
             f"<div class='svg-box'>{ethics_svgs.svg_egov_and_ethical_ai()}</div>"
             f"<ul class='pts'><li><b>E-Waste Hazards &amp; Rules:</b> Toxic Lead/Mercury/Cadmium pollute groundwater if dumped; follow <b>Reduce, Reuse, Refurbish, Certified Recycle (`EPR` Extended Producer Responsibility)</b>. <b>AI Ethics:</b> Mitigate training bias, ensure XAI transparency &amp; human oversight!</li></ul>"
             + mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "Which section of the IT Act, 2000 specifically penalizes Identity Theft (`stealing OTP/password/e-sig`) vs Impersonation Cheating?",
                  "<b>A) Section 66C &amp; Section 66D</b> &nbsp; B) Section 4 &amp; Section 5 &nbsp; C) Section 79 &nbsp; D) Section 10A",
                  "A) `66C` covers identity theft (`up to 3 yrs + Rs 1L`); `66D` covers cheating by personation."),
                 ("MIMP", "BPSC TRE PYQ", "Fundamental difference between GNU GPL and MIT/BSD Open-Source licenses:",
                  "<b>A) GPL Copyleft forces derivatives open-source; MIT permits closed proprietary derivatives</b> &nbsp; B) GPL forbids free copying &nbsp; C) MIT hides source code &nbsp; D) Both require fee",
                  "A) GPL enforces share-alike source disclosure across derived releases!"),
                 ("MIMP", "Privacy Law", "Under India's DPDP Act, 2023, who is the 'Data Principal' vs 'Data Fiduciary'?",
                  "<b>A) Individual citizen vs Organization processing data</b> &nbsp; B) Tax officer vs Router &nbsp; C) Hacker vs Antivirus &nbsp; D) Cloud disk vs CPU",
                  "A) Data Principal grants &amp; can withdraw explicit consent over personal data."),
                 ("MIMP", "IPR / Law", "Validity duration of a granted Indian Patent vs Copyright for literary/software works?",
                  "<b>A) Patent: 20 years; Copyright: Author's Lifetime + 60 years</b> &nbsp; B) 5 &amp; 10 yrs &nbsp; C) Forever both &nbsp; D) 1 yr both",
                  "A) Memorize exact statutory Indian IPR protection spans!"),
                 ("IMP", "Cybercrime", "Tricking an employee by phone call impersonating IT support to extract company VPN login uses:",
                  "<b>A) Vishing / Social Engineering</b> &nbsp; B) Compiler error &nbsp; C) GPL Copyleft &nbsp; D) E-Waste EPR",
                  "A) Voice phishing exploits human psychology rather than software bugs."),
                 ("IMP", "Green IT", "Best responsible disposal method for dead lithium batteries, CRT monitors &amp; motherboards containing heavy metals:",
                  "<b>A) Certified E-Waste Recyclers (`EPR`)</b> &nbsp; B) Burning outdoors &nbsp; C) Dumping in landfills &nbsp; D) Pouring acid",
                  "A) Recovers precious copper/gold safely while containing lead/mercury toxins."),
             ]),
             sub="E-Waste Heavy Metals/EPR, Ethical AI & Verified Law/Ethics PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "12.Society_Law_and_Ethics", "Ethics_Cheat.pdf"),
        "subject": "Society, Law and Ethics",
        "priority_label": "TIER 2 • IT ACT + IPR PYQ",
        "title": "Society, Law and Ethics — Complete Quick Revision Cheat Book",
        "subtitle": "Digital Divide, IT Act 2000 (Sec 4–79), DPDP Act 2023, Cybercrimes, IPR/GPL vs MIT, E-Waste & Ethical AI",
        "sections": [
            ("1. Digital Society, Divide & Plagiarism", "1. Society/Ethics", "MIMP", p1),
            ("2. Information Technology Act, 2000 Sections", "2. IT Act 2000", "MIMP", p2),
            ("3. Privacy (DPDP 2023) & Cybercrimes", "3. DPDP & Cyber", "MIMP", p3),
            ("4. IPR (Copyright/Patent) & FOSS Licenses", "4. IPR & GPL/MIT", "MIMP", p4),
            ("5. E-Waste, Ethical AI & Top Law PYQs", "5. E-Waste & PYQs", "PYQ", p5),
        ],
    }


def main() -> None:
    from cheat_enrichments import ENRICH_SPECS
    pairs = [
        ("dl", spec_dl()),
        ("coa", spec_coa()),
        ("se", spec_se()),
        ("pandas", spec_pandas()),
        ("toc", spec_toc()),
        ("ethics", spec_ethics()),
    ]
    specs = []
    for k, sp in pairs:
        s = sp["sections"]
        sp["sections"] = s[:-1] + ENRICH_SPECS[k] + [s[-1]]
        specs.append(sp)
    results = render_cheat_batch(specs, max_workers=3)
    for r in results:
        print("TIER2 CHEAT:", r)


if __name__ == "__main__":
    main()
