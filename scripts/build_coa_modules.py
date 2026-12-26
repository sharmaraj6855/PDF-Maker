"""
Builds all 12 BPSC TRE 4.0 Computer Organization & Architecture (COA) Modules (Beginner to Advanced).
Every syllabus & supplementary topic is covered in detail with:
  - Simple definitions & real-life analogies
  - Step-by-step working principles, formulas & verified calculations
  - Crisp Cambria vector SVGs
  - Centered comparison tables & MIMP / IMP / PYQ priority badges
  - Pros/cons, applications, common mistakes, short tricks, FAQs & chapter summaries
"""
from __future__ import annotations

import html
import os

from coa_notes_engine import (
    TEMP_DIR,
    booth_trace,
    ieee754_single,
    pbadge as pb,
    pcluster,
    syn_badge,
)
from coa_svgs import (
    svg_addressing_and_cu,
    svg_booth_and_ieee754,
    svg_dma_and_daisy_chain,
    svg_mano_common_bus_registers,
    svg_memory_hierarchy_and_cache,
    svg_pipeline_and_flynn,
    svg_virtual_memory_tlb,
    svg_von_neumann_vs_harvard,
)


def build_coa_module_jobs() -> list[tuple[str, str, dict]]:
    """Return list of (title, priority, render_job_dict) for Modules 01-12."""
    os.makedirs(TEMP_DIR, exist_ok=True)
    jobs: list[tuple[str, str, dict]] = []

    # Verified programmatic examples embedded directly inside Module 2!
    r_ieee = ieee754_single(-12.75)
    r_booth = booth_trace(-5, 3, n_bits=4)
    booth_rows = "".join(
        f"<tr><td><strong>Step {s}</strong></td><td>{html.escape(op)}</td>"
        f"<td><code>{a}</code></td><td><code>{q}</code></td><td><code>{qm1}</code></td></tr>"
        for s, op, a, q, qm1 in r_booth["steps"]
    )

    # =========================================================================
    # MODULE 01: INTRODUCTION TO COA
    # =========================================================================
    m1_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>1.1 COA Scope, Organization vs Architecture &amp; Functional Units</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Scope &amp; Weightage:</strong> <strong>4–5/80 Qs</strong> in BPSC TRE CS Part III &amp; <strong>~7 Marks</strong> in Bihar STET Unit 2. <strong>Computer Architecture</strong> specifies programmer-visible attributes (ISA, instruction formats, addressing modes, word size), whereas <strong>Computer Organization</strong> implements physical hardware (control signals, datapaths, SRAM/DRAM timing, adders). <em>Analogy:</em> Architecture = driving steering/pedals; Organization = petrol V6 vs electric motor!</div>
      <table>
        <tr><th>Parameter</th><th>Computer Architecture (What)</th><th>Computer Organization (How)</th><th>Priority</th></tr>
        <tr><td><strong>Design View</strong></td><td>ISA, Op-codes, Data Types, Addressing Modes</td><td>Control Unit, Microcode, Memory Bus, Pipeline</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Compatibility</strong></td><td>x86-64 maintains ISA stability across decades</td><td>Core i3 vs i9 vs Zen vary cache &amp; execution units</td><td>{pcluster()}</td></tr>
      </table>
      <p style='font-size:8.0pt;margin:2px 0'><strong>Five Functional Units:</strong> (1) <strong>Input</strong> (to binary) · (2) <strong>Memory</strong> (RAM/Cache/Disk) · (3) <strong>ALU</strong> (arithmetic/logic) · (4) <strong>Control Unit</strong> (timing signals) · (5) <strong>Output</strong>.</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>1.2 Von Neumann vs Harvard Architecture &amp; Stored Program Concept</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Stored Program Concept (Von Neumann, 1945):</strong> Program instructions and data share the <em>same read-write memory</em> as binary words, enabling dynamic branching and self-contained OS loaders without physical rewiring.</div>
      {svg_von_neumann_vs_harvard()}
      <table>
        <tr><th>Feature</th><th>Von Neumann Architecture</th><th>Harvard Architecture</th><th>Priority</th></tr>
        <tr><td><strong>Memory &amp; Fetch</strong></td><td>Single shared RAM + bus (<em>Von Neumann Bottleneck</em>)</td><td>Split Code &amp; Data RAM/buses (Simultaneous fetch!)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Modern CPUs</strong></td><td>Modified Harvard inside CPU (Unified RAM + Split L1 I/D-Cache)</td><td>DSPs &amp; Microcontrollers (AVR, PIC, Embedded ARM)</td><td>{pcluster()}</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>1.3 Computer Generations, Instruction Cycle &amp; Basic Performance</h2><div class='hdr-badges'>{syn_badge(False)} {pb('IMP')}</div></div>
      <div class='grid2'>
        <table style='font-size:7.2pt'>
          <tr><th>Gen</th><th>Switching Tech &amp; Memory</th><th>Representative Era</th></tr>
          <tr><td><strong>1st (1940–56)</strong></td><td>Vacuum Tubes + Drum RAM</td><td>ENIAC, UNIVAC-I</td></tr>
          <tr><td><strong>2nd (1956–63)</strong></td><td>Transistors + Magnetic Core</td><td>IBM 7090, Assembly</td></tr>
          <tr><td><strong>3rd (1964–71)</strong></td><td>SSI/MSI ICs + Semi RAM</td><td>IBM 360, Time-Sharing</td></tr>
          <tr><td><strong>4th (1971–Now)</strong></td><td>VLSI Microprocessors</td><td>Intel 4004, x86, ARM</td></tr>
          <tr><td><strong>5th (AI Era)</strong></td><td>ULSI + Tensor / Parallel</td><td>Multi-core Clusters</td></tr>
        </table>
        <div>
          <div class='ex-box'><strong>Instruction Cycle:</strong> (1) <strong>Fetch</strong> (`MAR<-PC; IR<-M[MAR]; PC++`), (2) <strong>Decode</strong>, (3) <strong>Operand EA</strong>, (4) <strong>Execute</strong>, (5) <strong>Interrupt Check</strong>. <strong>Perf:</strong> `T_CPU = (IC x CPI) / f_clk`.</div>
          <div class='tip-box'><strong>Mistakes &amp; Summary:</strong> Do NOT confuse `IR` (current opcode) with `PC` (next addr). Modern PCs use <em>Modified Harvard</em> L1 caches to overcome Von Neumann stalls!</div>
        </div>
      </div>
    </div>"""
    jobs.append(("01. Introduction to COA, Von Neumann vs Harvard & Instruction Cycle", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m01.pdf"),
        "module_label": "MODULE 01 · INTRODUCTION TO COA", "pill": "FOUNDATION · MIMP",
        "ch_tag": "CH 01", "ch_prio": "MIMP",
        "doc_title": "01. Introduction to Computer Organization & Architecture",
        "subtitle": "Org vs Arch, Functional Units, Von Neumann vs Harvard, Stored Program, Generations & Instruction Cycle",
        "body_html": m1_html,
    }))

    # =========================================================================
    # MODULE 02: DATA REPRESENTATION & COMPUTER ARITHMETIC
    # =========================================================================
    m2_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>2.1 Number Systems, Signed Complements, Fixed-Point &amp; Overflow</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Complement Arithmetic:</strong> Digital hardware simplifies subtraction (`A - B = A + (-B)`) by adding the 2's complement. Unsigned `n`-bit values span `0 .. 2^n - 1`; Sign-Magnitude &amp; 1's Complement span `-(2^(n-1)-1) .. +(2^(n-1)-1)` (two zeros `+0, -0`); <strong>2's Complement spans `-2^(n-1) .. +(2^(n-1)-1)` with a SINGLE unique zero</strong>!</div>
      <table>
        <tr><th>Format (8-bit example)</th><th>+0</th><th>-0 / Min Negative</th><th>Signed Overflow Detection</th></tr>
        <tr><td><strong>Sign-Magnitude</strong></td><td>`0000 0000`</td><td>`1000 0000` (`-0`) · Min `-127`</td><td>Carry flips sign unexpectedly</td></tr>
        <tr><td><strong>1's Complement</strong></td><td>`0000 0000`</td><td>`1111 1111` (`-0`) · Min `-127`</td><td>Requires End-Around Carry add!</td></tr>
        <tr><td><strong>2's Complement</strong> {pb('MIMP')}</td><td>`0000 0000` (Unique!)</td><td>No `-0` · Min `-128` (`10000000`)</td><td>`Overflow = C_in(MSB) XOR C_out(MSB) = 1`</td></tr>
      </table>
      <div class='ex-box'><strong>Fixed-Point &amp; Binary Arithmetic:</strong> Fixed-point assigns fixed bits left/right of binary point (`Q4.4` scales by `2^-4 = 1/16`, fast in DSPs without FPU). <strong>Overflow Rule:</strong> Adding two numbers of the SAME sign (`+A + +B` giving negative MSB, or `-A + -B` giving positive MSB) causes Overflow (`V = 1`); opposite-sign addition NEVER overflows! <em>Underflow</em> occurs when a tiny normalized non-zero float rounds to `0` (`E_biased = 0`).</div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>2.2 IEEE 754 Floating-Point Standard &amp; Booth's Multiplication</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='fml-box'>IEEE 754 Value = (-1)^S x (1.Mantissa) x 2^(E - Bias) | Single (32b): 1S + 8E (Bias 127) + 23M | Double (64b): 1S + 11E (Bias 1023) + 52M</div>
      {svg_booth_and_ieee754()}
      <div class='grid2'>
        <div class='ex-box'><strong>Worked IEEE 754 Example (`{r_ieee['val']}`):</strong> Sign `S = {r_ieee['sign']}` (Negative). `12.75_10 = 1100.11_2 = 1.10011 x 2^3`. Biased Exp = `127 + {r_ieee['exp_unbiased']} = {r_ieee['exp_biased']}` = `{r_ieee['exp_bits']}`. Mantissa (drop hidden `1.`) = `10011000...` -> Hex = <strong>`{r_ieee['hex']}`</strong>! <em>Special codes:</em> `E=0, M=0` is Zero; `E=255, M=0` is `+/-Inf`; `E=255, M!=0` is `NaN`; `E=0, M!=0` is Denormal.</div>
        <div>
          <table style='font-size:7.3pt'>
            <tr><th>Booth's Trace (M=-5, Q=3)</th><th>Operation</th><th>A</th><th>Q</th><th>Q[-1]</th></tr>
            {booth_rows}
          </table>
          <p style='font-size:7.8pt;margin:2px 0'><strong>Product (`A,Q`):</strong> `11110001_2` = <strong>`{r_booth['product']}`</strong> (`-5 x 3 = -15` verified!)</p>
        </div>
      </div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>2.3 Restoring vs Non-Restoring Division, Carry Look-Ahead Adder (CLA) &amp; ALU</h2><div class='hdr-badges'>{syn_badge(True)} {pb('IMP')}</div></div>
      <div class='grid2'>
        <div>
          <ul class='pts' style='font-size:8.2pt'>
            <li><strong>Restoring Division (`A,Q` unsigned `n` bits):</strong> Shift Left `(A,Q)`, compute `A <- A - M`. If `A < 0`, set `Q[0]=0` and <em>restore</em> `A <- A + M`; else `Q[0]=1`. (Needs up to 2 adds/step).</li>
            <li><strong>Non-Restoring Division:</strong> Avoids immediate restore! If `A >= 0`: Shift Left &amp; `A <- A - M`; if `A < 0`: Shift Left &amp; `A <- A + M`. Finally if `A < 0`, add `+M` once! (Faster, uniform `1` add/step).</li>
          </ul>
        </div>
        <div>
          <ul class='pts' style='font-size:8.2pt'>
            <li><strong>Carry Look-Ahead Adder (CLA) {pb('MIMP')}:</strong> Eliminates Ripple-Carry `O(n)` delay using Generate `G_i = A_i · B_i` &amp; Propagate `P_i = A_i XOR B_i`. Carry `C_(i+1) = G_i + P_i C_i` computes ALL carries in `O(1)` 2-level gate delay!</li>
            <li><strong>ALU Organization:</strong> Combines Arithmetic unit (Full Adders + Carry-in `C_in` + MUX for `B / B' / 0 / 1`) &amp; Logic unit (`AND, OR, XOR, NOT`) driving status flags `Z, S, C, V`.</li>
          </ul>
        </div>
      </div>
      <div class='tip-box'><strong>Common Mistakes, Tricks &amp; Summary:</strong> Do NOT forget the <strong>hidden implicit `1.`</strong> in IEEE 754 normalized mantissa! In Booth's algorithm, remember Arithmetic Shift Right copies the MSB sign bit of `A` (`ASR`, never logical shift). Watch `C_in XOR C_out` at the MSB for signed 2's complement overflow!</div>
    </div>"""
    jobs.append(("02. Module 2: Data Representation, IEEE 754, Booth, Division & CLA ALU", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m02.pdf"),
        "module_label": "MODULE 02 · COMPUTER ARITHMETIC", "pill": "IEEE 754 · BOOTH · CLA",
        "ch_tag": "CH 02", "ch_prio": "MIMP",
        "doc_title": "02. Data Representation & Computer Arithmetic",
        "subtitle": "Number Systems, 2's Complement, Overflow, IEEE 754, Booth's Multiplication, Division, CLA & ALU",
        "body_html": m2_html,
    }))

    # =========================================================================
    # MODULE 03: REGISTER TRANSFER LANGUAGE (RTL) & MICROOPERATIONS
    # =========================================================================
    m3_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>3.1 Register Transfer Language (RTL), Conditional Transfers &amp; Bus/Memory</h2><div class='hdr-badges'>{syn_badge(True)} {pb('IMP')}</div></div>
      <div class='def-box'><strong>Definition:</strong> <strong>Register Transfer Language (RTL)</strong> is a symbolic notation describing microoperations (elementary operations completed in 1 clock cycle) on binary data stored inside CPU registers. Brackets denote registers (`R1, MAR, PC`); arrows denote transfers (`R2 <- R1`); colons specify control conditions (`P: R2 <- R1`).</div>
      <div class='anl-box'><strong>Real-Life Analogy:</strong> RTL acts like a traffic controller's signal sheet: `If Signal P is Green (P=1): move Cargo from Warehouse R1 onto Lane Bus to Warehouse R2 on the next clock bell!`</div>
      <table>
        <tr><th>RTL Notation</th><th>Exact Meaning &amp; Hardware Action</th><th>Type / Condition</th></tr>
        <tr><td>`R2 <- R1`</td><td>Parallel load all bits of `R1` into `R2` on clock edge</td><td>Register Transfer</td></tr>
        <tr><td>`P: R2 <- R1, R1 <- R2`</td><td>If `P=1`, swap registers simultaneously using edge-triggered FFs</td><td>Simultaneous Swap</td></tr>
        <tr><td>`Read: DR <- M[AR]`</td><td>Memory Read: fetch word addressed by `AR` into Data Reg `DR`</td><td>Memory Transfer</td></tr>
        <tr><td>`Write: M[AR] <- R1`</td><td>Memory Write: store contents of `R1` into RAM at address `AR`</td><td>Memory Transfer</td></tr>
        <tr><td>`K1: BUS <- R1, R2 <- BUS`</td><td>Place `R1` on shared Common Bus via MUX select; assert `LD(R2)`</td><td>Bus Organization</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>3.2 Arithmetic, Logic &amp; Shift Microoperations + 1-Bit ALSU</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='grid2'>
        <div>
          <table style='font-size:7.6pt'>
            <tr><th>Category</th><th>Symbolic RTL</th><th>Description</th></tr>
            <tr><td><strong>Arithmetic</strong></td><td>`R3 <- R1 + R2`<br>`R3 <- R1 + R2' + 1`<br>`R1 <- R1 + 1`</td><td>Binary Add<br>2's Comp Subtract<br>Increment (CLR/INR)</td></tr>
            <tr><td><strong>Logic</strong></td><td>`Selective-Set (A <- A + B)`<br>`Selective-Clear (A <- A · B')`<br>`Mask (A <- A · B)`<br>`Selective-Comp (A <- A XOR B)`</td><td>Set bits where B=1 (OR)<br>Zero bits where B=1 (AND NOT)<br>Keep bits where B=1 (AND)<br>Flip bits where B=1 (XOR)</td></tr>
          </table>
        </div>
        <div>
          <table style='font-size:7.6pt'>
            <tr><th>Shift Type</th><th>RTL &amp; Rule (Exam Focus!)</th><th>Use Case</th></tr>
            <tr><td><strong>Logical (`shl/shr`)</strong></td><td>Fills vacated bit with `0`</td><td>Unsigned x2 / /2</td></tr>
            <tr><td><strong>Circular (`cil/cir`)</strong></td><td>Rotates MSB &harr; LSB (`no bit lost`)</td><td>Crypto / Rotations</td></tr>
            <tr><td><strong>Arithmetic (`ashl/ashr`)</strong> {pb('MIMP')}</td><td>`ashr` <strong>preserves Sign MSB bit</strong>!</td><td>Signed divide by `2`</td></tr>
          </table>
          <div class='ex-box'><strong>Arithmetic Logic Shift Unit (ALSU):</strong> Uses `S3S2` MUX (`00=Arithmetic, 01=Logic, 10=SHR, 11=SHL`) and `S1S0` + `C_in` to drive all 4 micro-op classes in one datapath!</div>
        </div>
      </div>
      <div class='tip-box'><strong>Mistakes, Exam Shortcuts &amp; Summary:</strong> `R1 <- R1' + 1` is 2's complement negation (`-R1`), NOT decrement (`R1 - 1`)! Selective-Clear uses `AND` with `B'`, whereas Masking uses `AND` with `B`. `ashr` MUST copy the sign bit into MSB (`-8 = 1000` -> `ashr` gives `1100 = -4`), whereas `shr` wrongly puts `0` (`0100 = +4`)!</div>
    </div>"""
    jobs.append(("03. Module 3: Register Transfer Language (RTL) & Microoperations", "IMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m03.pdf"),
        "module_label": "MODULE 03 · RTL & MICROOPERATIONS", "pill": "RTL · BUS · ALSU",
        "ch_tag": "CH 03", "ch_prio": "IMP",
        "doc_title": "03. Register Transfer Language & Microoperations",
        "subtitle": "RTL Syntax, Common Bus Transfers, Memory Read/Write, Arithmetic, Selective Logic, Shifts & ALSU",
        "body_html": m3_html,
    }))

    # =========================================================================
    # MODULE 04: BASIC COMPUTER ORGANIZATION (MANO ARCHITECTURE)
    # =========================================================================
    m4_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>4.1 Essential CPU Registers &amp; 16-Bit Common Bus System</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Definition:</strong> A stored-program Basic Computer (`4096 x 16` RAM = 12-bit address, 16-bit word) connects 6 registers plus main memory onto a single <strong>16-bit Common Bus</strong> controlled by `S2 S1 S0` multiplexer select lines (`3` bits choose `1` active source).</div>
      {svg_mano_common_bus_registers()}
      <table>
        <tr><th>Register</th><th>Width</th><th>Primary Role in Instruction Cycle</th><th>BPSC PYQ Tag</th></tr>
        <tr><td><strong>PC (Program Counter)</strong></td><td>12 bits</td><td>Stores address of the <strong>NEXT</strong> instruction to be fetched</td><td>{pb('PYQ')}</td></tr>
        <tr><td><strong>AR / MAR (Address Reg)</strong></td><td>12 bits</td><td>Holds target memory address during RAM Read/Write</td><td>{pb('MIMP')}</td></tr>
        <tr><td><strong>IR (Instruction Reg)</strong></td><td>16 bits</td><td>Holds binary machine instruction currently being decoded</td><td>{pb('PYQ')}</td></tr>
        <tr><td><strong>DR / MDR (Data Reg)</strong></td><td>16 bits</td><td>Buffers operand fetched from or written to Main Memory</td><td>{pb('IMP')}</td></tr>
        <tr><td><strong>AC (Accumulator)</strong></td><td>16 bits</td><td>General processor register storing ALU inputs &amp; outputs (+ `E` carry flip-flop)</td><td>{pb('MIMP')}</td></tr>
        <tr><td><strong>TR / INPR / OUTR / SC</strong></td><td>16/8/4b</td><td>Temp Reg (`TR`), 8-bit I/O Char Buffers (`INPR/OUTR`), Sequence Counter (`T0..T15`)</td><td>{pb('IMP')}</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>4.2 Instruction Formats, Instruction Classes, Timing &amp; Interrupt Cycle</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='grid3'>
        <div class='box box-blue'><h3>Memory-Reference (`000..110`)</h3>
          <p style='font-size:7.9pt'>Format: `[I(1b) | Opcode(3b) | Addr(12b)]`. `I=0` Direct; `I=1` Indirect.<br><strong>7 Ops:</strong> `AND, ADD, LDA, STA, BUN` (Uncond Jump), `BSA` (Subroutine Link), `ISZ` (Inc &amp; Skip if 0).</p>
        </div>
        <div class='box box-teal'><h3>Register-Ref (`Opcode=111, I=0`)</h3>
          <p style='font-size:7.9pt'>Starts with `0x7xxx` (`T3`). Operates directly on `AC, E` in 1 clock!<br><strong>12 Ops:</strong> `CLA, CLE, CMA, CME, CIR, CIL, INC, SPA, SNA, SZA, SZE, HLT`.</p>
        </div>
        <div class='box box-amber'><h3>I/O-Ref (`Opcode=111, I=1`)</h3>
          <p style='font-size:7.9pt'>Starts with `0xFxxx` (`T3`). Transfers `8-bit` bytes or polls flags.<br><strong>6 Ops:</strong> `INP, OUT, SKI` (Input Flag), `SKO` (Output Flag), `ION, IOF`.</p>
        </div>
      </div>
      <div class='ex-box'><strong>Instruction &amp; Interrupt Execution Cycles (`R` Flip-Flop):</strong>
        When `R = 0` (Instruction Cycle): `T0: AR <- PC`, `T1: IR <- M[AR], PC <- PC + 1`, `T2: Decode IR(12-14), AR <- IR(0-11), I <- IR(15)`, `T3` handles indirect `AR <- M[AR]` if `D7'I`, `T4+` executes instruction &amp; resets `SC <- 0`. Whenever `IEN=1` and `FGI+FGO=1`, `R <- 1` triggers Interrupt Cycle (`T0: AR<-0, TR<-PC`; `T1: M[0]<-PC, PC<-0`; `T2: PC<-PC+1 (1), IEN<-0, R<-0`) saving return address at `M[0]`!
      </div>
      <div class='tip-box'><strong>Quick Summary &amp; Trap Check:</strong> Only <strong>ONE</strong> device drives the Common Bus (`S2S1S0`), whereas multiple registers may load simultaneously (`LD=1`)? Actually usually one source drives bus; multiple could latch if enabled. Remember `BSA` writes return address at `M[EA]` and jumps to `EA + 1`, while Interrupt Cycle saves `PC` at fixed location `M[0]` and jumps to `M[1]`!</div>
    </div>"""
    jobs.append(("04. Module 4: Basic Computer Organization, Registers & Instruction Cycle", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m04.pdf"),
        "module_label": "MODULE 04 · BASIC COMPUTER ORG", "pill": "REGISTERS · BUS · CYCLES",
        "ch_tag": "CH 04", "ch_prio": "MIMP",
        "doc_title": "04. Basic Computer Organization & Timing Control",
        "subtitle": "CPU Registers (PC/IR/AR/DR/AC), 16-Bit Common Bus, Instruction Formats, Execution & Interrupt Cycles",
        "body_html": m4_html,
    }))

    # =========================================================================
    # MODULE 05: INSTRUCTION SET ARCHITECTURE (ISA) & ADDRESSING MODES
    # =========================================================================
    m5_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>5.1 Instruction Formats (3/2/1/0-Address), Stack Org &amp; Endianness</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>ISA Formats:</strong> Every machine instruction pairs an <strong>Opcode</strong> (what operation) with 0–3 explicit <strong>Operand Specifiers</strong> (where data resides). Fewer explicit addresses shrink instruction byte length at the cost of executing more instructions per expression.</div>
      <table>
        <tr><th>Format Type</th><th>Hardware Implicit Target</th><th>Sample Expression `X = (A+B)*(C+D)`</th><th>Code Density &amp; CPU Type</th></tr>
        <tr><td><strong>3-Address</strong></td><td>All 3 explicit (`Dest, Src1, Src2`)</td><td>`ADD R1,A,B; ADD R2,C,D; MUL X,R1,R2` (`3` instr)</td><td>Long instr bits, fewest instructions (RISC Reg)</td></tr>
        <tr><td><strong>2-Address</strong></td><td>First operand overwritten (`R1 <- R1 + B`)</td><td>`MOV R1,A; ADD R1,B; MOV R2,C; ADD R2,D; MUL R1,R2; MOV X,R1`</td><td>Standard General-Purpose (x86)</td></tr>
        <tr><td><strong>1-Address</strong></td><td>Implicit <strong>Accumulator (`AC`)</strong></td><td>`LDA A; ADD B; STA T; LDA C; ADD D; MUL T; STA X`</td><td>Simple microcontrollers (`8085`)</td></tr>
        <tr><td><strong>0-Address</strong> {pb('MIMP')}</td><td>Implicit LIFO <strong>Stack (`TOS`)</strong></td><td>`PUSH A; PUSH B; ADD; PUSH C; PUSH D; ADD; MUL; POP X`</td><td>Postfix RPN Stack Machines (JVM/WASM)</td></tr>
      </table>
      <div class='ex-box'><strong>Stack Organization &amp; Endianness:</strong> CPU stack tracks Top via `SP` (`FULL/EMTY` flags). <em>Big-Endian</em> stores MSB at lowest byte address (`0x12345678` -> `12 34 56 78`, Network/Motorola); <em>Little-Endian</em> stores LSB at lowest address (`78 56 34 12`, x86/ARM default!).</div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>5.2 All Addressing Modes, Effective Address (EA) &amp; RISC vs CISC</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      {svg_addressing_and_cu()}
      <table style='font-size:7.6pt'>
        <tr><th>Addressing Mode</th><th>Effective Address (EA) Formula</th><th>Mem Refs</th><th>Primary Programming Use</th></tr>
        <tr><td><strong>Implied / Register</strong></td><td>Implicit or `Operand = Reg[R]`</td><td><strong>`0`</strong></td><td>ALU register operations, fastest!</td></tr>
        <tr><td><strong>Immediate (`#Val`)</strong></td><td>No EA (`Operand inside IR`)</td><td><strong>`0`</strong></td><td>Constants, loop bounds (`MOV R1, #5`)</td></tr>
        <tr><td><strong>Direct (Absolute)</strong></td><td>`EA = Addr Field A` (`Op = M[A]`)</td><td><strong>`1`</strong></td><td>Global static variables</td></tr>
        <tr><td><strong>Indirect (`@A` / `(R)`)</strong></td><td>Mem Indirect `EA = M[A]` | Reg Indirect `EA = R`</td><td><strong>`2` / `1`</strong></td><td>Pointers (`*ptr`), dynamic linking</td></tr>
        <tr><td><strong>Indexed (`A(IX)`)</strong></td><td>`EA = A + IX` (`Autoinc: Use R, R++`)</td><td><strong>`1`</strong></td><td>Arrays &amp; sequential buffer loops</td></tr>
        <tr><td><strong>PC-Relative / Base Reg</strong> {pb('MIMP')}</td><td>`EA = PC + Offset` | `EA = BR + Disp`</td><td><strong>`1`</strong></td><td>Relocatable branches &amp; OS code segments!</td></tr>
      </table>
      <div class='grid2'>
        <div class='box box-green'><h3>RISC (Reduced ISC · ARM, MIPS, RISC-V)</h3>
          <p style='font-size:7.8pt'>Fixed 32-bit length, <strong>Load-Store Architecture</strong> (only `LD/ST` touch RAM!), single-cycle `CPI ~ 1`, simple Hardwired CU, large register file (`32+`), heavy pipelining.</p>
        </div>
        <div class='box box-amber'><h3>CISC (Complex ISC · x86, VAX)</h3>
          <p style='font-size:7.8pt'>Variable-length (`1–15B`), memory-to-memory ops allowed, multi-cycle `CPI (2–15)`, complex Microprogrammed ROM CU, compact machine code, fewer registers originally.</p>
        </div>
      </div>
      <div class='tip-box'><strong>EA Calculation Trap &amp; Summary:</strong> During <em>PC-Relative</em> branching, `PC` has <strong>ALREADY incremented</strong> past the current instruction (`PC_next = PC_cur + Instr_Bytes`) BEFORE adding signed displacement! Example: Branch at `PC=1000` (4B) with offset `-24` targets `EA = 1004 - 24 = 980`.</div>
    </div>"""
    jobs.append(("05. Module 5: Instruction Set Architecture (ISA), Addressing Modes & RISC vs CISC", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m05.pdf"),
        "module_label": "MODULE 05 · ISA & ADDRESSING MODES", "pill": "MODES · EA · RISC/CISC",
        "ch_tag": "CH 05", "ch_prio": "MIMP",
        "doc_title": "05. Instruction Set Architecture & Addressing Modes",
        "subtitle": "3/2/1/0-Address Formats, Stack Machines, All Addressing Modes, EA Numericals, Load-Store & RISC vs CISC",
        "body_html": m5_html,
    }))

    # =========================================================================
    # MODULE 06: CONTROL UNIT (HARDWIRED vs MICROPROGRAMMED)
    # =========================================================================
    m6_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>6.1 Control Unit Fundamentals &amp; Hardwired Control Unit</h2><div class='hdr-badges'>{syn_badge(True)} {pb('IMP')}</div></div>
      <div class='def-box'><strong>Definition:</strong> The <strong>Control Unit (CU)</strong> orchestrates all CPU data movement, ALU functions, and memory/I-O cycles by asserting precise sequences of binary control signals (`LD, INR, CLR, Read, Write, MUX Sel`) synchronized to the system clock.</div>
      <div class='anl-box'><strong>Real-Life Analogy:</strong> A <em>Hardwired CU</em> is like a custom-built mechanical watch gear train — blindingly fast and exact, yet changing one rule requires rebuilding metal gears. A <em>Microprogrammed CU</em> is like a programmable music box cylinder (ROM) — slightly slower per beat, yet changing the tune simply swaps the stored ROM pattern!</div>
      <ul class='pts' style='font-size:8.3pt'>
        <li><strong>Hardwired Control Architecture:</strong> Combines Opcode Decoder (`IR`), Sequence Counter / Ring Counter (`T0..Tn`), and Condition Flag Logic directly using Combinational Logic Gates &amp; Flip-Flops (Mealy/Moore FSM). Generates minimal propagation delay, making it mandatory for high-frequency <strong>RISC CPUs</strong>.</li>
        <li><strong>Limitation:</strong> Combinational equations explode in complexity for hundreds of variable-length CISC instructions, making post-silicon bug fixes impossible without hardware respin.</li>
      </ul>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>6.2 Microprogrammed Control, Sequencing &amp; Horizontal vs Vertical</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <ul class='pts' style='font-size:8.2pt'>
        <li><strong>Core Components:</strong> <strong>Control Memory (CM)</strong> (fast ROM storing microprograms), <strong>Control Address Register (`CAR`)</strong> (holds address of next microinstruction), <strong>Control Data Register (`CDR`)</strong> (latches current microinstruction bits), and <strong>Next-Address Sequencer</strong> (handles Mapping from Opcode -> `CAR`, conditional Branching via `MUX`, Subroutine `SBR`, and `CAR + 1`).</li>
        <li><strong>Control Word Anatomy:</strong> `[ Micro-operation Control Signals | Condition Select | Branch Logic | Next Micro-Address ]`.</li>
      </ul>
      <table>
        <tr><th>Comparison Dimension</th><th>Hardwired Control Unit</th><th>Horizontal Microprogrammed CU</th><th>Vertical Microprogrammed CU</th></tr>
        <tr><td><strong>Implementation</strong></td><td>Fixed logic gates + FSM FFs</td><td>Control Memory (1 bit per signal)</td><td>Control Memory (Encoded `k -> 2^k` fields)</td></tr>
        <tr><td><strong>Control Word Width</strong></td><td>No control memory words</td><td><strong>Wide</strong> (`40–120+` bits/word)</td><td><strong>Compact / Narrow</strong> (`16–32` bits/word)</td></tr>
        <tr><td><strong>External Decoders</strong></td><td>Instruction decoder only</td><td><strong>None</strong> (Zero decoding delay!)</td><td>Required (`k-to-2^k` decoders on each field)</td></tr>
        <tr><td><strong>Execution Speed</strong></td><td><strong>Fastest</strong> (Gate delay only)</td><td>Fast (ROM read, parallel signals)</td><td>Slower (ROM read + decoder delay)</td></tr>
        <tr><td><strong>Parallelism &amp; ISA</strong></td><td>High · Best for <strong>RISC</strong></td><td><strong>High</strong> (Multiple simultaneous ops)</td><td>Low (1 encoded op per field) · Best <strong>CISC</strong></td></tr>
      </table>
      <div class='ex-box'><strong>Microinstruction Field Calculation Example:</strong> A CPU has `1024`-word Control Memory (`10`-bit `CAR`), `28` control signals grouped into `3` mutually exclusive fields of sizes `(7, 15, 7)` signals, plus `4` condition modes (`2b`) and `4` branch actions (`2b`). <strong>Horizontal width</strong> = `28 + 2 + 2 + 10 = 42 bits`. <strong>Vertical encoded width</strong> = `ceil(log2(7+1))+ceil(log2(15+1))+ceil(log2(7+1))` (`3+4+3=10b`) `+ 2 + 2 + 10 = 24 bits`! (Remember `+1` for no-op code!).</div>
      <div class='tip-box'><strong>Common Trap &amp; Summary:</strong> When encoding `N` mutually exclusive signals inside a vertical field, ALWAYS check if a "none-active" (`NOP`) state is needed -> `ceil(log2(N + 1))` bits! Microcode enabled IBM System/360 and x86 CPUs to emulate legacy instructions seamlessly and even patch microcode firmware updates!</div>
    </div>"""
    jobs.append(("06. Module 6: Control Unit Design (Hardwired vs Microprogrammed)", "IMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m06.pdf"),
        "module_label": "MODULE 06 · CONTROL UNIT", "pill": "HARDWIRED · MICROCODE",
        "ch_tag": "CH 06", "ch_prio": "IMP",
        "doc_title": "06. Control Unit Design & Microprogramming",
        "subtitle": "Hardwired FSM vs Microprogrammed ROM, CAR/CDR Sequencing, Horizontal vs Vertical Formats",
        "body_html": m6_html,
    }))

    # =========================================================================
    # MODULE 07: MEMORY ORGANIZATION & CACHE MAPPING (HIGHEST WEIGHTAGE!)
    # =========================================================================
    m7_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>7.1 Memory Hierarchy, SRAM vs DRAM, ROM Family &amp; Chip Expansion</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Locality of Reference:</strong> Caches achieve `&gt;95%` hit rates because programs obey <strong>Temporal Locality</strong> (loops reuse recently touched addresses soon) and <strong>Spatial Locality</strong> (arrays/code access neighboring addresses -> solved by loading multi-byte Cache Blocks!).</div>
      {svg_memory_hierarchy_and_cache()}
      <div class='grid2'>
        <table style='font-size:7.4pt'>
          <tr><th>Memory</th><th>Cell / Principle</th><th>Speed &amp; Refresh</th><th>Role</th></tr>
          <tr><td><strong>SRAM</strong> {pb('MIMP')}</td><td>6-Transistor Flip-Flop</td><td>Fastest (`1–5ns`) · <strong>NO Refresh</strong></td><td>L1/L2/L3 Cache</td></tr>
          <tr><td><strong>DRAM</strong> {pb('MIMP')}</td><td>1 Transistor + 1 Capacitor</td><td>Slower (`50ns`) · <strong>Needs Refresh!</strong></td><td>Main RAM</td></tr>
          <tr><td><strong>PROM / EPROM</strong></td><td>Fuse OTP / <strong>UV Light</strong> Erase</td><td>Non-volatile · Chip-wide erase</td><td>Firmware</td></tr>
          <tr><td><strong>EEPROM / Flash</strong></td><td>Electrically Byte / Block Erase</td><td>Non-volatile · In-circuit write</td><td>BIOS / SSDs</td></tr>
        </table>
        <div class='ex-box'><strong>Units &amp; Chip Expansion PYQs:</strong>
          `1 Byte = 8b` | `1 KB = 2^10` | `1 MB = 2^20` | `1 GB = 2^30` | `1 TB = 2^40` | <strong>`1 PB = 1024 TB = 2^50 B`</strong>.<br>
          <strong>Chip Count Formula:</strong> To build `T_words x T_bits` using `C_words x C_bits` chips: `Rows = T_words / C_words`, `Cols = T_bits / C_bits`, `Total = Rows x Cols`, with `log2(Rows)-to-Rows` decoder! E.g. `4096x8` from `512x8` chips needs `(4096/512)x1 = 8 chips` + `3-to-8` decoder.
          <strong>Interleaving &amp; CAM:</strong> <em>Low-order interleaving</em> spreads consecutive words across `M` banks enabling `M`-fold parallel burst access! <em>Associative Memory (CAM)</em> searches all words simultaneously by <strong>Content</strong> rather than Address (`O(1)` lookup in TLBs/Cache tags!).
        </div>
      </div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>7.2 Cache Mapping (Direct / Associative / Set-Assoc), Write Policies &amp; AMAT</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <table>
        <tr><th>Mapping Type</th><th>Address Format</th><th>Placement Rule</th><th>Comparators</th><th>Conflict Miss &amp; Cost</th></tr>
        <tr><td><strong>Direct Mapped (`k=1`)</strong></td><td>`[ Tag | Line Index L | Offset W ]`</td><td>`Line = Block mod Lines`</td><td>`1`</td><td>High conflict miss · Simplest!</td></tr>
        <tr><td><strong>Fully Associative (`S=1`)</strong></td><td>`[ Tag (N-W bits) | Offset W ]`</td><td>Block fits in ANY line</td><td>`Lines` (All!)</td><td><strong>Zero conflict miss</strong> · Expensive CAM</td></tr>
        <tr><td><strong>k-Way Set Assoc (`S=L/k`)</strong></td><td>`[ Tag | Set Index s | Offset W ]`</td><td>`Set = Block mod S`</td><td>`k` per lookup</td><td>Balanced sweet spot (`L1: 4/8-way`)</td></tr>
      </table>
      <div class='fml-box'>Replacement: LRU (Best hit, uses age stack), FIFO, LFU, Random | Write Policies: Write-Through (updates Cache+RAM always) vs Write-Back (updates RAM ONLY on eviction if Dirty=1) | EMAT (Simultaneous) = h*t_c + (1-h)*t_m | EMAT (Hierarchical/Serial) = t_c + (1-h)*t_m</div>
      <div class='tip-box'><strong>Exam Traps &amp; Numerical Check:</strong> Always check if Main Memory is <strong>Byte-Addressable</strong> vs <strong>Word-Addressable</strong> before finding `Offset` bits (`W = log2(Block Size in Addressable Units)`). Watch <em>Simultaneous</em> (`h*t_c + (1-h)*t_m`, e.g., `0.9*10 + 0.1*100 = 19 ns`) vs <em>Hierarchical</em> (`t_c + (1-h)*(t_m)`, or `h*t_c + (1-h)*(t_c + t_m)`)!</div>
    </div>"""
    jobs.append(("07. Module 7: Memory Organization, Chip Expansion, Cache Mapping & AMAT", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m07.pdf"),
        "module_label": "MODULE 07 · MEMORY & CACHE", "pill": "HIGHEST WEIGHTAGE · MIMP",
        "ch_tag": "CH 07", "ch_prio": "MIMP",
        "doc_title": "07. Memory Organization & Cache Mapping",
        "subtitle": "Hierarchy, SRAM/DRAM/ROM, Chip Expansion, Interleaving, CAM, Direct/Assoc/Set-Assoc Cache & AMAT",
        "body_html": m7_html,
    }))

    # =========================================================================
    # MODULE 08: VIRTUAL MEMORY, PAGING, SEGMENTATION & TLB
    # =========================================================================
    m8_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>8.1 Virtual Memory, Paging, Segmentation &amp; Page Table Variants</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Definition:</strong> <strong>Virtual Memory</strong> decouples a program's logical address space from limited physical DRAM by storing inactive pages on disk and dynamically loading demanded pages via hardware MMU + OS Page Tables.</div>
      <div class='anl-box'><strong>Real-Life Analogy:</strong> A thick encyclopedia stays on the basement shelf (Disk), while only the 5 open chapters you are currently reading sit on your desk (RAM Frames), with a quick sticky-note bookmark list on your hand (TLB)!</div>
      <table>
        <tr><th>Feature</th><th>Paging (Fixed Blocks)</th><th>Segmentation (Logical Variable Blocks)</th></tr>
        <tr><td><strong>Block Size</strong></td><td>Fixed equal Pages = Frames (`4 KB`)</td><td>Variable logical units (`Code, Heap, Stack`)</td></tr>
        <tr><td><strong>Fragmentation</strong></td><td><strong>Internal</strong> (last page half-empty) · Zero External</td><td><strong>External</strong> (variable RAM holes) · Zero Internal</td></tr>
        <tr><td><strong>Address Format</strong></td><td>`[ Page No. p | Offset d ]` (invisible split)</td><td>`[ Segment s | Offset d ]` checked against `Limit` (`s >= Limit -> Trap!`)</td></tr>
        <tr><td><strong>Protection</strong></td><td>Per-Page bits (`R/W/X, Valid, Dirty`)</td><td>Natural semantic protection per module (`Read-only Code`)</td></tr>
      </table>
      <p style='font-size:8.2pt;margin:3px 0'><strong>Page Table Structures:</strong> Linear PT (`2^p` entries — huge on 64-bit!), <strong>Multi-Level Hierarchical PT</strong> (pages the outer table -> saves RAM), <strong>Inverted Page Table</strong> (`1` entry per <em>Physical Frame</em> globally, small fixed size!), and <strong>Hashed PT</strong>.</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>8.2 TLB Translation, Page Faults, Belady's Anomaly &amp; Protection</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      {svg_virtual_memory_tlb()}
      <div class='grid2'>
        <div class='fml-box'>VA-to-PA: Page Offset `d = log2(Page Size)` stays IDENTICAL! Page Table Size = `(2^p entries) x PTE_bytes` | TLB EAT (no Page Fault) = `h(t_TLB + t_m) + (1-h)(t_TLB + 2*t_m)`</div>
        <div class='ex-box'><strong>Worked TLB Example:</strong> `t_TLB = 10ns`, `t_m = 100ns`, `h = 0.90`.<br>
          `EAT = 0.90*(10+100) + 0.10*(10+200) = 99 + 21 =` <strong>`120 ns`</strong>!<br>
          With Page Fault Rate `pf = 10^-6` &amp; `t_disk = 8 ms`: add `pf * t_disk` (`+8,000 ns` -> shows why minimizing page faults is critical!).
        </div>
      </div>
      <div class='tip-box'><strong>Exam Traps &amp; Summary (Module 8):</strong> (1) <strong>Page Size MUST always equal Frame Size!</strong> (2) <strong>Belady's Anomaly</strong> (more frames causing <em>more</em> page faults!) occurs ONLY in <strong>FIFO</strong>, NEVER in stack algorithms (`LRU`, `Optimal`)! (3) TLB is flushed on process context switch unless tagged with <strong>ASID</strong>.</div>
    </div>"""
    jobs.append(("08. Module 8: Virtual Memory, Paging, Segmentation & TLB", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m08.pdf"),
        "module_label": "MODULE 08 · VIRTUAL MEMORY & TLB", "pill": "PAGING · TLB · EAT",
        "ch_tag": "CH 08", "ch_prio": "MIMP",
        "doc_title": "08. Virtual Memory, Paging, Segmentation & TLB",
        "subtitle": "Demand Paging, Segmentation, Multi-Level/Inverted Page Tables, TLB EAT, Page Faults & Protection",
        "body_html": m8_html,
    }))

    # =========================================================================
    # MODULE 09: INPUT-OUTPUT ORGANIZATION, DMA & INTERRUPTS
    # =========================================================================
    m9_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>9.1 I/O Interfaces, Programmed vs Interrupt-Driven I/O &amp; DMA</h2><div class='hdr-badges'>{syn_badge(True)} {pb('IMP')}</div></div>
      <div class='def-box'><strong>I/O Transfer Modes:</strong> CPU interfaces with slow mechanical peripherals via <strong>I/O Interface Controllers</strong> (Data, Status, Control registers + Bus Transceivers) using three progressive strategies:</div>
      {svg_dma_and_daisy_chain()}
      <table>
        <tr><th>Mode</th><th>CPU Involvement</th><th>Trigger Mechanism</th><th>Ideal Throughput / Usage</th></tr>
        <tr><td><strong>Programmed I/O</strong></td><td>100% busy waiting (`Polling loop`)</td><td>CPU checks Status `FGI/FGO` continuously</td><td>Simple tiny microcontrollers</td></tr>
        <tr><td><strong>Interrupt-Driven I/O</strong></td><td>CPU works freely; interrupted per byte/word</td><td>Device asserts hardware `INTR` line</td><td>Keyboards, mice, UART packets</td></tr>
        <tr><td><strong>DMA Transfer</strong> {pb('MIMP')}</td><td>Interrupted <strong>ONLY at Start &amp; Finish</strong></td><td>`HOLD` -> `HLDA`; DMAC masters bus!</td><td>NVMe SSDs, NICs, Framebuffers</td></tr>
      </table>
      <p style='font-size:8.2pt;margin:3px 0'><strong>DMA Sub-Modes:</strong> <strong>Burst Mode</strong> (DMAC holds bus continuously for whole block — fastest I/O, stalls CPU briefly); <strong>Cycle Stealing</strong> (transfers 1 word per stolen CPU memory cycle); <strong>Transparent DMA</strong> (uses bus ONLY during CPU internal decode/execute idle cycles).</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>9.2 Interrupt Priority (Daisy Chain / Vectored), Memory-Mapped vs Isolated &amp; Serial/Sync</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='grid2'>
        <div>
          <ul class='pts' style='font-size:8.1pt'>
            <li><strong>Vectored vs Non-Vectored:</strong> <em>Vectored Interrupt</em> supplies its own unique Interrupt Vector Address (`VAD`) directly for immediate ISR jump (`x86 INT`); <em>Non-Vectored</em> jumps to one fixed ISR that polls devices.</li>
            <li><strong>Daisy Chaining vs Polling:</strong> Hardware serial wire `PI -> PO` resolves simultaneous interrupts in 1 bus cycle (`Device 1` closest to CPU = Highest Priority); software polling loops sequentially (`slower`).</li>
            <li><strong>Sync vs Async &amp; Handshaking:</strong> <em>Synchronous</em> shares a common clock (fast, distance-limited); <em>Asynchronous</em> uses <strong>Strobe</strong> (1-wire blind) or <strong>Handshaking</strong> (`Req + Ack` two-wire closed loop — never misses slow peripherals!).</li>
            <li><strong>Serial vs Parallel:</strong> Serial (`RS-232/UART, USB, PCIe, SATA`) sends 1 bit/wire (no skew at GHz speeds!); Parallel (`old LPT/PATA`) sends 8–32 bits/clock (crosstalk &amp; clock skew limit cable length).</li>
          </ul>
        </div>
        <div>
          <table style='font-size:7.6pt'>
            <tr><th>Metric</th><th>Memory-Mapped I/O</th><th>Isolated (Port) I/O</th></tr>
            <tr><td><strong>Address Space</strong></td><td>Shared with Main RAM</td><td>Separate (`16-bit I/O space`)</td></tr>
            <tr><td><strong>Instructions</strong></td><td>Any `LOAD/STORE/ADD`</td><td>Dedicated `IN / OUT` only</td></tr>
            <tr><td><strong>Control Pins</strong></td><td>Common `MEMR / MEMW`</td><td>Distinct `IOR / IOW` pins</td></tr>
            <tr><td><strong>Address Capacity</strong></td><td>Reduces max RAM slightly</td><td>Preserves 100% RAM capacity</td></tr>
            <tr><td><strong>CPUs Using It</strong></td><td>RISC (ARM, MIPS, RISC-V)</td><td>Intel x86 (`IN/OUT` ports)</td></tr>
          </table>
        </div>
      </div>
      <div class='tip-box'><strong>Exam Short Tricks &amp; Summary:</strong> In Daisy Chaining, if `Device 1` hogs interrupts continuously, `Device 3` suffers <strong>Starvation</strong>! DMA Controller ALWAYS needs 3 registers: <strong>Address Register (`AR`)</strong>, <strong>Word Count (`WC`)</strong>, and <strong>Control/Status (`CR`)</strong> (`WC` hits `0` -> triggers `TC` completion interrupt).</div>
    </div>"""
    jobs.append(("09. Module 9: Input/Output Organization, DMA & Interrupt Priority", "IMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m09.pdf"),
        "module_label": "MODULE 09 · I/O & DMA", "pill": "DMA · DAISY CHAIN · I/O",
        "ch_tag": "CH 09", "ch_prio": "IMP",
        "doc_title": "09. Input/Output Organization, Interrupts & DMA",
        "subtitle": "Programmed/Interrupt I/O, DMA (Burst/Cycle Steal), Daisy Chaining, Memory-Mapped vs Isolated I/O",
        "body_html": m9_html,
    }))

    # =========================================================================
    # MODULE 10: INSTRUCTION PIPELINING & HAZARDS
    # =========================================================================
    m10_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>10.1 Instruction &amp; Arithmetic Pipelining, Speedup, Throughput &amp; Efficiency</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Definition:</strong> <strong>Pipelining</strong> decomposes sequential instruction execution into `k` independent hardware stages (`IF, ID, EX, MEM, WB`) separated by inter-stage registers (latches), enabling up to `k` instructions to execute simultaneously in assembly-line fashion (increasing <strong>Throughput</strong>, NOT reducing single-instruction <strong>Latency</strong>!).</div>
      {svg_pipeline_and_flynn()}
      <div class='fml-box'>Clock Cycle t_p = max(t_stage) + t_latch | Pipelined Time T_k = (k + n - 1)*t_p | Speedup S = T_nonpipe / T_k -> k as n->inf | Efficiency = S / k | CPI_eff = 1 + Stall_Cycles/Instr</div>
      <div class='ex-box'><strong>Worked Speedup &amp; Arithmetic Pipeline Example:</strong> Suppose 5 stages have delays `[50, 70, 80, 60, 50] ns` + `t_latch = 10 ns`. Non-pipelined latency = `50+70+80+60+50 = 310 ns`. Pipeline clock `t_p = max(80) + 10 =` <strong>`90 ns`</strong>! For `n = 100` instructions: `T_pipe = (5+100-1)*90 = 9,360 ns` vs `T_non = 31,000 ns` -> Speedup `S = 31000/9360 =` <strong>`3.31x`</strong> (Asymptotic `S_max = 310/90 = 3.44x`). <strong>Arithmetic Pipelining</strong> splits IEEE floating-point addition into 4 overlapped stages: Exponent Compare -> Mantissa Align -> Add/Sub -> Normalize!</div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>10.2 Pipeline Hazards (Structural, Data RAW/WAR/WAW, Control) &amp; Mitigations</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <table>
        <tr><th>Hazard Class</th><th>Root Cause</th><th>Hardware / Compiler Mitigation</th><th>BPSC Priority</th></tr>
        <tr><td><strong>Structural Hazard</strong></td><td>Hardware resource conflict (e.g., 1 unified RAM accessed in `IF` &amp; `MEM` together)</td><td>Split L1 I-Cache &amp; D-Cache, multi-port Register File, stall</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Data: RAW (True Dep)</strong></td><td>`I2` reads register BEFORE `I1` writes it (`ADD R1,..; SUB R2,R1,..`)</td><td><strong>Operand / Data Forwarding (Bypassing)</strong>, Compiler NOP scheduling</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Data: WAR &amp; WAW (False)</strong></td><td>Name reuse (`Anti` / `Output` dependence in Out-of-Order CPUs)</td><td><strong>Register Renaming</strong> (eliminates 100% of false deps!)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Control Hazard</strong></td><td>Branch alters `PC` target after `IF` (`IF` fetched wrong path!)</td><td><strong>Branch Prediction (2-bit Saturating / BTB)</strong>, Delayed Branch Slot, Early ID Resolution</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Common Traps &amp; Summary:</strong> (1) Pipelining slightly <em>increases</em> individual instruction latency due to latch overhead while boosting <strong>Throughput up to `k`x</strong>! (2) Even with Data Forwarding, a <strong>Load-Use (`LW -> ADD`)</strong> still stalls `1` clock because data arrives only after `MEM`! (3) 2-bit saturating predictors avoid mispredicting twice at loop exit.</div>
    </div>"""
    jobs.append(("10. Module 10: Instruction Pipelining, Hazards, Forwarding & Speedup", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m10.pdf"),
        "module_label": "MODULE 10 · PIPELINING", "pill": "HAZARDS · SPEEDUP · FORWARDING",
        "ch_tag": "CH 10", "ch_prio": "MIMP",
        "doc_title": "10. Instruction & Arithmetic Pipelining",
        "subtitle": "5-Stage Pipeline, Timing, Speedup, Efficiency, Structural/RAW/WAR/WAW/Control Hazards & Branch Prediction",
        "body_html": m10_html,
    }))

    # =========================================================================
    # MODULE 11: PARALLEL PROCESSING, FLYNN'S TAXONOMY & CACHE COHERENCE
    # =========================================================================
    m11_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>11.1 Flynn's Taxonomy, Multicore vs Multiprocessor &amp; Shared vs Distributed Memory</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Flynn's Classification (1966):</strong> Classifies parallel architectures by multiplicity of <strong>Instruction Streams (`IS`)</strong> and <strong>Data Streams (`DS`)</strong>: <strong>SISD</strong> (classic single-core CPU), <strong>SIMD</strong> (GPUs, AVX vector engines — 1 control unit broadcasting to `N` ALUs), <strong>MISD</strong> (redundant fault-tolerant avionics / systolic pipes), and <strong>MIMD</strong> (multi-core CPUs &amp; distributed clusters).</div>
      <table>
        <tr><th>Comparison</th><th>Shared Memory Multiprocessor (Tightly Coupled)</th><th>Distributed Memory Multicomputer (Loosely Coupled)</th></tr>
        <tr><td><strong>Address Space</strong></td><td>Single global physical address space (`UMA / SMP` vs `NUMA`)</td><td>Private local RAM per node (`Clusters / Supercomputers`)</td></tr>
        <tr><td><strong>Communication</strong></td><td>Implicit fast Loads &amp; Stores (`Locks / Semaphores`)</td><td>Explicit Message Passing (`MPI Send/Recv` over Network)</td></tr>
        <tr><td><strong>Scalability &amp; Coherence</strong></td><td>Limited by bus/interconnect (`Needs Cache Coherence`)</td><td>Scales to 100,000+ nodes (`No global hardware coherence`)</td></tr>
      </table>
      <p style='font-size:8.2pt;margin:3px 0'><strong>Multiprocessor vs Multicore:</strong> <em>Multiprocessor</em> places separate CPU chips on multi-socket motherboards; <em>Multicore</em> integrates `2–128` independent MIMD execution cores onto ONE silicon die sharing L3 cache for nanosecond inter-core communication.</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>11.2 Cache Coherence (Snooping &amp; MESI) &amp; Amdahl's Law</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='grid2'>
        <div>
          <ul class='pts' style='font-size:8.1pt'>
            <li><strong>Cache Coherence Problem:</strong> When Core 1 and Core 2 cache the same address `X`, modifying `X` in Core 1 leaves stale values in Core 2! Solved via <strong>Bus Snooping</strong> (Write-Invalidate vs Write-Update) or Directory Protocols on large NUMA.</li>
            <li><strong>MESI Snooping Protocol States:</strong> Each cache line tracks 4 states: <strong>M (Modified)</strong> (dirty, sole copy), <strong>E (Exclusive)</strong> (clean, sole copy), <strong>S (Shared)</strong> (clean, replicated across cores), <strong>I (Invalid)</strong> (stale/unusable).</li>
          </ul>
        </div>
        <div>
          <div class='fml-box'>Amdahl's Law: Speedup S(p) = 1 / ((1 - f) + f / p) | Max Speedup S_inf = 1 / (1 - f)</div>
          <div class='ex-box'><strong>Worked Amdahl Numerical:</strong> Suppose `80%` (`f=0.8`) of a program runs in parallel on `p=4` cores (`20%` serial).<br>
            `S(4) = 1 / (0.20 + 0.80/4) = 1 / (0.20 + 0.20) =` <strong>`2.50x`</strong>! Even with `1,000,000` cores, `S_max = 1/0.20 = 5.0x`!
          </div>
        </div>
      </div>
      <div class='tip-box'><strong>Exam Short Tricks &amp; Summary:</strong> Always identify whether `f` is the <strong>parallelizable</strong> or <strong>serial</strong> fraction! If question says "30% serial", then `(1-f) = 0.30` and `f = 0.70`, limiting max speedup forever to `1/0.30 = 3.33x`! Remember <strong>MIMD = Multicore</strong>, <strong>SIMD = GPU/Vector</strong>.</div>
    </div>"""
    jobs.append(("11. Module 11: Parallel Processing, Flynn's Taxonomy, Cache Coherence & Amdahl's Law", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m11.pdf"),
        "module_label": "MODULE 11 · PARALLEL PROCESSING", "pill": "FLYNN · MESI · AMDAHL",
        "ch_tag": "CH 11", "ch_prio": "MIMP",
        "doc_title": "11. Parallel Processing, Cache Coherence & Amdahl's Law",
        "subtitle": "Flynn's SISD/SIMD/MISD/MIMD, SMP vs NUMA, Distributed Clusters, MESI Protocol & Amdahl's Law",
        "body_html": m11_html,
    }))

    # =========================================================================
    # MODULE 12: COMPUTER PERFORMANCE & BENCHMARKING
    # =========================================================================
    m12_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>12.1 Iron Law of CPU Performance, CPI, IPC, MIPS &amp; FLOPS</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Iron Law of Processor Performance:</strong> True performance is inversely proportional to <strong>CPU Execution Time (`T_CPU`)</strong> (`Speedup = T_old / T_new`), NOT clock frequency alone! Every architecture optimization affects one or more of the 3 Iron Law terms:</div>
      <div class='fml-box'>T_CPU = Instruction Count (IC) x CPI x Clock Cycle Time (T_clk) = (IC x CPI) / Clock Freq (f) | Weighted CPI = Sum(CPI_i x Freq_i) | IPC = 1 / CPI</div>
      <table>
        <tr><th>Metric</th><th>Exact Mathematical Formula</th><th>Interpretation &amp; Critical Exam Pitfall</th></tr>
        <tr><td><strong>Clock Period vs Freq</strong></td><td>`T_clk = 1 / f_clk` (`2 GHz -> 0.5 ns`)</td><td>Higher `f_clk` helps ONLY if `IC` and `CPI` do not worsen proportionally!</td></tr>
        <tr><td><strong>CPI &amp; Weighted CPI</strong></td><td>`CPI = Total Cycles / IC = Sum(CPI_i * (IC_i/IC))`</td><td>Must weight by <em>dynamic instruction frequency</em>, NOT raw mean!</td></tr>
        <tr><td><strong>IPC (Superscalar)</strong></td><td>`IPC = 1 / CPI` (`Instructions Per Clock`)</td><td>Modern out-of-order CPUs fetch `2–6` ops/cycle (`IPC > 1, CPI < 1`)!</td></tr>
        <tr><td><strong>MIPS {pb('PYQ')}</strong></td><td>`MIPS = IC / (T_CPU * 10^6) = f_clk / (CPI * 10^6)`</td><td><strong>Trap:</strong> Fails across ISAs (RISC needs more simple instructions -> higher MIPS even if slower!)</td></tr>
        <tr><td><strong>FLOPS (Scientific)</strong></td><td>`MFLOPS / GFLOPS / TFLOPS = FP Ops / (T * 10^k)`</td><td>Standard supercomputer benchmark (`TOP500 Linpack`)!</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>12.2 Benchmarking (SPEC / Linpack), Speedup Comparisons &amp; Worked Numericals</h2><div class='hdr-badges'>{syn_badge(True)} {pb('IMP')}</div></div>
      <div class='grid2'>
        <div class='ex-box'><strong>Worked Weighted CPI &amp; Speedup Problem:</strong><br>
          A benchmark has <strong>50% ALU</strong> (`CPI=1`), <strong>30% Load/Store</strong> (`CPI=3`), <strong>20% Branch</strong> (`CPI=2`), running `200M` instructions at `2 GHz`.<br>
          `CPI_avg = 0.5(1) + 0.3(3) + 0.2(2) = 0.5 + 0.9 + 0.4 =` <strong>`1.80`</strong>.<br>
          `T_CPU = (200x10^6 x 1.80) / (2x10^9) =` <strong>`0.18 s`</strong>.<br>
          `MIPS = 2000 MHz / 1.80 =` <strong>`1,111.1 MIPS`</strong>!<br>
          If compiler removes `15%` ALU loads reducing `T` to `0.15 s`, `Speedup = 0.18 / 0.15 = 1.20x` (`20%` faster).
        </div>
        <div>
          <ul class='pts' style='font-size:8.1pt'>
            <li><strong>Benchmarking Suites:</strong> Real workloads beat toy kernels! <strong>SPEC CPU</strong> uses Geometric Mean of execution ratios normalized to a reference machine; <strong>LINPACK</strong> measures dense linear algebra (`FLOPS`); <strong>Dhrystone / Whetstone</strong> test synthetic int/FP loops.</li>
            <li><strong>Geometric vs Arithmetic Mean:</strong> SPEC benchmarks summarize normalized speedup ratios using the <strong>Geometric Mean</strong> (`(Prod R_i)^(1/n)`) so switching the baseline machine never alters the winner ranking!</li>
          </ul>
          <div class='trap-box'><strong>Trap &amp; Summary:</strong> A `4 GHz` CPU with `CPI = 2.0` is SLOWER on the same `IC` than a `3 GHz` CPU with `CPI = 1.0` (`T1 = 2/4 = 0.5` vs `T2 = 1/3 = 0.33`)! Never compare GHz or MIPS blindly across different ISAs.</div>
        </div>
      </div>
    </div>"""
    jobs.append(("12. Module 12: Computer Performance, CPI, MIPS, FLOPS & Benchmarking", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "coa_m12.pdf"),
        "module_label": "MODULE 12 · PERFORMANCE & BENCHMARKS", "pill": "IRON LAW · CPI · SPEC",
        "ch_tag": "CH 12", "ch_prio": "MIMP",
        "doc_title": "12. Computer Performance & Benchmarking",
        "subtitle": "Iron Law (IC x CPI x T_clk), Weighted Average CPI, IPC, MIPS, FLOPS, SPEC & Speedup Analysis",
        "body_html": m12_html,
    }))

    return jobs
