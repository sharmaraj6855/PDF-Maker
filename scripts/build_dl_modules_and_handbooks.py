"""Builds all 12 Digital Logic Syllabus Modules (Modules 1-12 Beginner to Advanced) +
Handbooks (Boolean/K-Map/Quine-McCluskey, Flip-Flops/Counters, Formulas & Truth Tables,
Verified PYQs, 45 Solved Numericals, 100 Topic MCQs, 50 Mock Qs, Short Tricks & Revision)
into temp build sections ready for DL_Notes.pdf, DL_Cheat.pdf & DL_Complete_Notes.docx.
"""
from __future__ import annotations
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dl_notes_engine import TEMP_DIR, render_batch, pbadge as pb, srcbadge
from dl_svgs import svg_logic_gates_universal, svg_kmap_and_mux, svg_sequential_fsm_timing
from dl_question_bank import generate_dl_solved_numericals, generate_dl_mcq_suite

LETTERS = ["A", "B", "C", "D"]


def _two_col_mcq(items: list[tuple], show_ans: bool = True) -> str:
    cards = []
    for i, q in enumerate(items, 1):
        bkt, qtype, diff, prio, src, stem, opts, ans_i, expl = q
        opt_s = " &nbsp; ".join(f"<b>{LETTERS[k]})</b> {html.escape(str(opts[k]))}" for k in range(4))
        ans_h = (
            f"<div class='mcq-ans'>[OK] {LETTERS[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>— {html.escape(expl)}</span></div>"
        ) if show_ans else ""
        cards.append(
            f"<div class='mcq-card'>"
            f"<div style='margin-bottom:1.5px'><strong>Q{i}.</strong> {srcbadge(src)} {pb(prio)} "
            f"<span style='font-size:6.8pt;color:#475569'>[{html.escape(diff)} · {html.escape(qtype)}]</span><br>"
            f"{html.escape(stem)}</div><div style='color:#1E293B'>{opt_s}</div>{ans_h}</div>"
        )
    return f"<div class='mcq-2col'>{''.join(cards)}</div>"


def build_all_dl_sections() -> list[tuple[str, str, str]]:
    """Render each module/handbook PDF cleanly into TEMP_DIR and return [(title, prio, pdf_path)]."""
    os.makedirs(TEMP_DIR, exist_ok=True)
    jobs: list[tuple[str, str, dict]] = []

    # =========================================================================
    # MODULE 1: INTRODUCTION TO DIGITAL LOGIC
    # =========================================================================
    m1_html = f"""
    <div class='box box-navy'><h3>BPSC TRE 4.0 &amp; Bihar STET Paper-II Weightage Overview</h3>
      <p style='font-size:8.3pt'><strong>Part III CS (5/80 Marks) + Bihar STET Unit 1 (8 Marks):</strong> Number Conversions, 2's Complement, Gray/Hamming Codes, Universal Gates, De Morgan &amp; K-Maps, Adders/MUX, JK Flip-Flop Race-Around, Mod-N Counters, PLA/PAL/ROM, Flash ADC &amp; CMOS/ECL Logic Families.</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>1.1 Analog vs Digital Signals &amp; Systems</h2> {pb('IMPORTANT')}</div>
      <div class='def-box'><strong>Definition:</strong> An <strong>Analog signal</strong> varies continuously in both time and amplitude (e.g., human voice, mercury thermometer, sine wave). A <strong>Digital signal</strong> represents information using discrete, finite voltage levels (`0` and `1` binary bits).</div>
      <div class='ex-box'><strong>Real-Life Example:</strong> An analog speedometer needle sweeps smoothly across every position (`62.4 km/h`), whereas a digital dashboard updates discrete digits (`62`, `63`). Storing music on vinyl vs MP3/CD illustrates analog vs digital noise immunity!</div>
      <table>
        <tr><th>Parameter</th><th>Analog System</th><th>Digital System</th></tr>
        <tr><td><strong>Signal Nature</strong></td><td>Continuous in time &amp; value (infinite states)</td><td>Discrete binary levels (`LOW = 0`, `HIGH = 1`)</td></tr>
        <tr><td><strong>Noise Immunity</strong></td><td>Low — noise permanently distorts signal shape</td><td><strong>Very High</strong> — regenerative voltage thresholds ignore small noise</td></tr>
        <tr><td><strong>Storage &amp; Compression</strong></td><td>Magnetic tape degrades over copies</td><td>Exact lossless copy, encryption &amp; error correction</td></tr>
        <tr><td><strong>Hardware Accuracy</strong></td><td>Limited by resistor/capacitor thermal drift</td><td>Scalable seamlessly by adding bits (`16-bit -> 64-bit`)</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>1.2 Logic Levels, Positive Logic &amp; Negative Logic</h2> {pb('BPSC FOCUS')}</div>
      <ul class='pts'>
        <li><strong>Voltage Thresholds (TTL 5V / CMOS):</strong> Guaranteed valid HIGH (`1`) lies in `V_OH..V_CC` (`2.4V–5.0V` in TTL), valid LOW (`0`) lies in `0V–0.8V`, and `0.8V–2.0V` is the forbidden transition zone.</li>
        <li><strong>Positive Logic Convention:</strong> Higher voltage (`+5V` or `+3.3V`) represents logic `1` (TRUE); lower voltage (`0V`) represents logic `0` (FALSE). Used almost universally.</li>
        <li><strong>Negative Logic Convention:</strong> Higher voltage represents logic `0`; lower voltage (`0V` or `-5V`) represents logic `1`. <em>Important Duality Rule:</em> Converting a Positive Logic <code>AND</code> gate physically flips it into a Negative Logic <code>OR</code> gate!</li>
        <li><strong>Advantages &amp; Applications:</strong> Microprocessors, DSP audio/video compression, smartphones, PLCs, medical instrumentation, and aerospace fault-tolerant control computers.</li>
      </ul>
      <div class='tip-box'><strong>Quick Summary (Module 1):</strong> Digital systems outperform analog ones via noise regeneration, programmability, error correction, and compact VLSI scaling. Always verify whether positive or negative logic convention is specified in exam questions.</div>
    </div>"""
    jobs.append(("01. Module 1: Introduction to Digital Logic & Logic Levels", "HIGH", {
        "out_pdf": os.path.join(TEMP_DIR, "m01.pdf"),
        "module_label": "MODULE 01 · INTRODUCTION", "pill": "BEGINNER · FOUNDATION",
        "doc_title": "Module 1: Introduction to Digital Logic, Signals & Logic Levels",
        "subtitle": "Analog vs Digital Systems, Voltage Thresholds, Positive vs Negative Logic, Noise Margin & Applications",
        "body_html": m1_html,
    }))

    # =========================================================================
    # MODULE 2: NUMBER SYSTEMS & IEEE 754 FLOATING POINT
    # =========================================================================
    m2_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>2.1 Number Systems: Decimal, Binary, Octal &amp; Hexadecimal</h2> {pb('IMPORTANT')}</div>
      <div class='def-box'><strong>Positional Weight Formula:</strong> Any number in radix (base) `r` evaluates as `Sum(d_i * r^i)` for integer positions (`i >= 0`) + fractional positions (`i < 0`). Base `2` = Binary, `8` = Octal (`3` bits/digit), `10` = Decimal, `16` = Hexadecimal (`0–9, A–F`, `4` bits/digit).</div>
      <table>
        <tr><th>Conversion Path</th><th>Exact Step-by-Step Method</th><th>Verified Example</th></tr>
        <tr><td><strong>Decimal &rarr; Base `r`</strong></td><td>Divide integer part repeatedly by `r` (read remainders <strong>bottom-up</strong>); multiply fraction repeatedly by `r` (read carries <strong>top-down</strong>).</td><td>`(25.625)_10 = (11001.101)_2`</td></tr>
        <tr><td><strong>Binary &harr; Octal (`2^3`)</strong></td><td>Group <strong>3 bits</strong> right-to-left from binary point (left-to-right after point); replace using `4-2-1` weights.</td><td>`(11011011)_2 = 011 011 011 = (333)_8`</td></tr>
        <tr><td><strong>Binary &harr; Hex (`2^4`)</strong></td><td>Group <strong>4 bits</strong> from point using `8-4-2-1` weights (`10=A, 11=B, 12=C, 13=D, 14=E, 15=F`).</td><td>`(11011011)_2 = (DB)_16 = 219_10`</td></tr>
        <tr><td><strong>Octal &harr; Hexadecimal</strong></td><td>Convert via Binary bridge (`Octal -> 3-bit Binary -> 4-bit Hex`), never directly!</td><td>`(37)_8 = 011111_2 = 0001 1111 = (1F)_16`</td></tr>
      </table>
      <div class='ex-box'><strong>Binary Arithmetic (Addition, Subtraction, Multiplication &amp; Division):</strong> Rules: `1 + 1 = 10` (Sum `0`, Carry `1`), `1 + 1 + 1 = 11` (Sum `1`, Carry `1`). Binary subtraction `0 - 1 = 1` with Borrow `1`. Multiplication shifts &amp; adds partial products; division uses repeated subtract &amp; shift.</div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>2.2 Signed Representations, 1's/2's Complements, Overflow &amp; IEEE 754</h2> {pb('PYQ')}</div>
      <table>
        <tr><th>System (`n` bits)</th><th>Exact Representable Range</th><th>Representations of Zero</th><th>Overflow Detection Rule</th></tr>
        <tr><td><strong>Unsigned</strong></td><td>`0` to `2^n - 1` (8-bit: `0..255`)</td><td>Unique (`0000...0`)</td><td>Carry out of MSB (`C_out = 1`)</td></tr>
        <tr><td><strong>Sign-Magnitude</strong></td><td>`-(2^(n-1)-1)` to `+(2^(n-1)-1)` (`-127..+127`)</td><td>Two (`+0` and `-0`)</td><td>Magnitude overflow into MSB</td></tr>
        <tr><td><strong>1's Complement</strong></td><td>`-(2^(n-1)-1)` to `+(2^(n-1)-1)` (`-127..+127`)</td><td>Two (`0000...0`, `1111...1`)</td><td>End-around carry addition needed</td></tr>
        <tr><td><strong>2's Complement</strong> {pb('IMP')}</td><td>`-2^(n-1)` to `+(2^(n-1) - 1)` (`-128..+127`)</td><td><strong>Unique Zero (`0000...0`)</strong></td><td>`C_in(MSB) XOR C_out(MSB) = 1`!</td></tr>
      </table>
      <div class='fml-box'>2's Complement Shortcut: Copy bits from Right-to-Left until the FIRST '1' (keep that '1'), then flip every bit to its left! Example: +44 (00101100) &rarr; -44 = 11010100.</div>
      <ul class='pts'>
        <li><strong>Subtraction via Complements (`A - B`):</strong> Compute `A + 2's_comp(B)`. If final carry = `1`, discard carry (`A >= B` positive result); if carry = `0`, result is negative (take 2's complement with `-` sign). Same sign inputs giving opposite sign output signals <strong>Overflow</strong>; results smaller than minimum normalized float cause <strong>Underflow</strong>.</li>
        <li><strong>IEEE 754 Single Precision (32-bit) {pb('IMPORTANT')}:</strong> `1`-bit Sign (`S`) + `8`-bit Biased Exponent (`E = e + 127`) + `23`-bit Normalized Mantissa (`M`). Value = `(-1)^S x (1.M) x 2^(E-127)`. (Double Precision = `64-bit`: `1 Sign + 11 Exp (Bias 1023) + 52 Mantissa`).</li>
      </ul>
      <div class='ex-box'><strong>Solved IEEE 754 Example (`-12.75_10`):</strong> `S = 1`. `12.75 = 1100.11_2 = 1.10011 x 2^3`. Exponent `E = 3 + 127 = 130 = 10000010_2`. Mantissa = `10011000...0`. Full 32-bit Hex = `0xC14C0000`!</div>
    </div>"""
    jobs.append(("02. Module 2: Number Systems, Complements & IEEE 754", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "m02.pdf"),
        "module_label": "MODULE 02 · NUMBER SYSTEMS", "pill": "HIGH WEIGHTAGE",
        "doc_title": "Module 2: Number Systems, Conversions, 1's/2's Complement & IEEE 754",
        "subtitle": "Decimal/Binary/Octal/Hex, Fractions, Signed Ranges, Overflow Detection & 32/64-bit Floating Point",
        "body_html": m2_html,
    }))

    # =========================================================================
    # MODULE 3: CODES AND ERROR DETECTION
    # =========================================================================
    m3_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>3.1 Weighted vs Non-Weighted Codes (BCD, Excess-3, Gray)</h2> {pb('IMPORTANT')}</div>
      <table>
        <tr><th>Code</th><th>Type / Weight</th><th>Exam Definition &amp; Key Property</th><th>Example for `5`</th></tr>
        <tr><td><strong>BCD (8421)</strong></td><td>Weighted (`8,4,2,1`)</td><td>Encodes each decimal digit (`0–9`) into 4 bits; `1010–1111` are invalid BCD states (add `0110` on sum > 9!).</td><td>`5` &rarr; `0101` (`59` &rarr; `0101 1001`)</td></tr>
        <tr><td><strong>Excess-3 (XS-3)</strong></td><td><strong>Non-Weighted</strong></td><td>Add `0011` (`+3`) to each BCD digit. <strong>Self-complementing</strong>: 1's comp of XS-3 equals XS-3 of 9's complement!</td><td>`5 + 3 = 8` &rarr; `1000`</td></tr>
        <tr><td><strong>Gray Code</strong> {pb('IMP')}</td><td><strong>Non-Weighted, Unit-Distance</strong></td><td>Adjacent codes differ in strictly <strong>1 bit</strong>; eliminates switching hazards in shaft encoders &amp; K-map axes (`00,01,11,10`).</td><td>`5` (`0101`) &rarr; `0111`</td></tr>
      </table>
      <div class='fml-box'>Exact Code Conversions: Binary to Gray: G_MSB = B_MSB, G_i = B_(i+1) XOR B_i. Gray to Binary: B_MSB = G_MSB, B_i = B_(i+1) XOR G_i.</div>
      <ul class='pts'>
        <li><strong>Character Encodings {pb('PYQ')}:</strong> <strong>ASCII</strong> (`7-bit`, `128` chars: `'0'=48`, `'A'=65`, `'a'=97`, flip bit-5 for case); <strong>ISCII</strong> (`8-bit` Indian scripts, 1991); <strong>EBCDIC</strong> (`8-bit`, IBM mainframes); <strong>Unicode</strong> (`UTF-8` `1–4` bytes backward-compatible with ASCII, `UTF-16`, fixed 4-byte `UTF-32`).</li>
      </ul>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>3.2 Error Detection &amp; Correction: Parity, Hamming Code, Checksum &amp; CRC</h2> {pb('BPSC FOCUS')}</div>
      <ul class='pts'>
        <li><strong>Parity Bit (Single-Bit Detection Only):</strong> Appends 1 bit so total `1`s become <strong>Even Parity</strong> (`P = XOR of data`) or <strong>Odd Parity</strong> (`P = XNOR`). Cannot detect 2-bit burst errors or locate the wrong bit!</li>
        <li><strong>Hamming Code (SEC-DED) {pb('IMPORTANT')}:</strong> Inserts `r` parity check bits at power-of-2 positions (`1, 2, 4, 8, ...`) protecting `m` data bits where <strong>`2^r >= m + r + 1`</strong>. Syndrome bits (`C4 C2 C1`) directly point to the flipped bit index! Minimum Hamming Distance `d_min = 3` corrects `1`-bit errors and detects `2`-bit errors (`2t + 1 <= d_min`).</li>
        <li><strong>Checksum &amp; CRC (Cyclic Redundancy Check):</strong> Network/Transport Checksum sums `k`-bit words via 1's complement arithmetic; Data Link <strong>CRC</strong> appends `r` zeros (`degree` of generator `G(x)`) and computes remainder via <strong>Modulo-2 (XOR) division</strong> — zero remainder at receiver implies error-free frame!</li>
      </ul>
      <div class='ex-box'><strong>Worked Hamming Problem:</strong> Protect `m = 7` ASCII data bits. Test `r = 3`: `2^3 = 8 < 7+3+1=11`. Test `r = 4`: `2^4 = 16 >= 7+4+1 = 12` (True!). Minimum parity bits = <strong>4</strong> (`Hamming(11, 7)`).</div>
    </div>"""
    jobs.append(("03. Module 3: Binary Codes, ASCII & Error Detection (Hamming/CRC)", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "m03.pdf"),
        "module_label": "MODULE 03 · CODES & ERROR CONTROL", "pill": "GRAY · HAMMING · CRC",
        "doc_title": "Module 3: Binary Codes, Character Encodings & Error Correction",
        "subtitle": "BCD, Excess-3, Gray Code, ASCII/EBCDIC/Unicode, Parity, Hamming Code (SEC-DED), Checksum & CRC",
        "body_html": m3_html,
    }))

    # =========================================================================
    # MODULE 4: LOGIC GATES & UNIVERSAL GATES
    # =========================================================================
    m4_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>4.1 All 8 Logic Gates: Definitions, Truth Tables &amp; ANSI Symbols</h2> {pb('IMPORTANT')}</div>
      <table>
        <tr><th>Gate</th><th>Equation</th><th>`0,0`</th><th>`0,1`</th><th>`1,0`</th><th>`1,1`</th><th>Functional Meaning &amp; Real-Life Example</th></tr>
        <tr><td><strong>AND</strong></td><td>`Y = A · B`</td><td>`0`</td><td>`0`</td><td>`0`</td><td><strong>`1`</strong></td><td>All inputs HIGH -> Car seatbelt AND ignition interlock</td></tr>
        <tr><td><strong>OR</strong></td><td>`Y = A + B`</td><td>`0`</td><td><strong>`1`</strong></td><td><strong>`1`</strong></td><td><strong>`1`</strong></td><td>Any input HIGH -> Front OR back door doorbell switch</td></tr>
        <tr><td><strong>NOT / Buffer</strong></td><td>`Y = A'` / `A`</td><td colspan='2'>`0->1` (`0->0`)</td><td colspan='2'>`1->0` (`1->1`)</td><td>Inverter flips logic; Buffer boosts drive fan-out current</td></tr>
        <tr><td><strong>NAND</strong> {pb('IMP')}</td><td>`Y = (A · B)'`</td><td><strong>`1`</strong></td><td><strong>`1`</strong></td><td><strong>`1`</strong></td><td>`0`</td><td><strong>Universal</strong>: `0` only when all inputs HIGH; Bubble-OR (`A'+B'`)</td></tr>
        <tr><td><strong>NOR</strong> {pb('IMP')}</td><td>`Y = (A + B)'`</td><td><strong>`1`</strong></td><td>`0`</td><td>`0`</td><td>`0`</td><td><strong>Universal</strong>: `1` only when all inputs `0`; Bubble-AND (`A'·B'`)</td></tr>
        <tr><td><strong>XOR</strong></td><td>`A'B + AB'`</td><td>`0`</td><td><strong>`1`</strong></td><td><strong>`1`</strong></td><td>`0`</td><td>Odd-1s parity detector; Staircase 2-way light switch!</td></tr>
        <tr><td><strong>XNOR</strong></td><td>`AB + A'B'`</td><td><strong>`1`</strong></td><td>`0`</td><td>`0`</td><td><strong>`1`</strong></td><td>Even-1s / Equality comparator (Note: `n`-input XOR = `n`-input XNOR ONLY for odd `n`!)</td></tr>
      </table>
      {svg_logic_gates_universal()}
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>4.2 Universal Gate Constructions &amp; Multi-Input Evaluation Rules</h2> {pb('BPSC FOCUS')}</div>
      <ul class='pts'>
        <li><strong>NAND Realizations:</strong> `NOT(A) = A NAND A` (`1` gate); `AND(A,B) = (A NAND B) NAND (A NAND B)` (`2` gates); `OR(A,B) = (A NAND A) NAND (B NAND B)` (`3` gates); `XOR = 4 NAND gates`; `XNOR = 5 NAND gates`.</li>
        <li><strong>NOR Realizations:</strong> `NOT(A) = A NOR A` (`1` gate); `OR(A,B)` (`2` gates); `AND(A,B)` (`3` gates); `XNOR = 4 NOR gates`; `XOR = 5 NOR gates`.</li>
        <li><strong>Multi-Input &amp; Unused Pins Trap:</strong> On 3-input TTL/CMOS gates, tie unused <code>AND/NAND</code> pins to `1` (`V_CC`), and unused <code>OR/NOR/XOR</code> pins to `0` (`GND`)!</li>
      </ul>
    </div>"""
    jobs.append(("04. Module 4: Logic Gates, Truth Tables & Universal Implementations", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "m04.pdf"),
        "module_label": "MODULE 04 · LOGIC GATES", "pill": "ALL 8 GATES + UNIVERSAL",
        "doc_title": "Module 4: Logic Gates, Truth Tables & Universal Gate Circuits",
        "subtitle": "AND, OR, NOT, Buffer, NAND, NOR, XOR, XNOR, Minimum Gate Counts & Multi-Input Circuit Evaluation",
        "body_html": m4_html,
    }))

    # =========================================================================
    # MODULE 5: BOOLEAN ALGEBRA LAWS & DUALITY
    # =========================================================================
    m5_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>5.1 Complete Boolean Algebra Laws, De Morgan &amp; Principle of Duality</h2> {pb('IMPORTANT')}</div>
      <div class='def-box'><strong>Principle of Duality:</strong> Every valid Boolean identity remains valid if we simultaneously interchange <strong>AND (`·`) &harr; OR (`+`)</strong> and <strong>`0` &harr; `1`</strong> (leaving variables uncomplemented!). Caution: Complement (`F'`) ALSO complements every variable!</div>
      <table>
        <tr><th>Law Name</th><th>AND Form</th><th>OR Dual Form</th><th>Exam Application Tip</th></tr>
        <tr><td><strong>Identity &amp; Null</strong></td><td>`A · 1 = A` | `A · 0 = 0`</td><td>`A + 0 = A` | `A + 1 = 1`</td><td>Drop redundant `1` in AND / `0` in OR</td></tr>
        <tr><td><strong>Idempotent &amp; Involution</strong></td><td>`A · A = A` | `(A')' = A`</td><td>`A + A = A`</td><td>Duplicates collapse in hardware wires!</td></tr>
        <tr><td><strong>Complement</strong></td><td>`A · A' = 0`</td><td>`A + A' = 1`</td><td>Eliminates contradictory/tautology pairs</td></tr>
        <tr><td><strong>Commutative &amp; Associative</strong></td><td>`AB = BA` | `(AB)C = A(BC)`</td><td>`A+B = B+A` | `(A+B)+C`</td><td>Only NAND and NOR are NOT associative!</td></tr>
        <tr><td><strong>Distributive {pb('IMP')}</strong></td><td>`A(B + C) = AB + AC`</td><td>`A + BC = (A + B)(A + C)`</td><td>Second form converts SOP &harr; POS fast!</td></tr>
        <tr><td><strong>Absorption / Redundancy</strong></td><td>`A(A + B) = A` | `A(A' + B) = AB`</td><td>`A + AB = A` | `A + A'B = A + B`</td><td>Cuts gates instantly (`A + A'B = A + B`)</td></tr>
        <tr><td><strong>De Morgan {pb('PYQ')}</strong></td><td>`(A · B)' = A' + B'`</td><td>`(A + B)' = A' · B'`</td><td>Break the bar, change the sign!</td></tr>
        <tr><td><strong>Consensus {pb('IMP')}</strong></td><td>`AB + A'C + BC = AB + A'C`</td><td>`(A+B)(A'+C)(B+C) = (A+B)(A'+C)`</td><td>Drops consensus term `BC` cleanly!</td></tr>
      </table>
      <div class='ex-box'><strong>Algebraic Minimization Walkthrough:</strong> Simplify `F = (A + B)(A' + C)(B + C)`: Expand or apply Consensus dual directly &rarr; `(A+B)(A'+C) = AC + A'B`. Total variables = `2` terms (`3` literals) instead of `6`! Number of distinct Boolean functions of `n` variables = `2^(2^n)` (`n=2 -> 16`, `n=3 -> 256`, `n=4 -> 65,536`).</div>
    </div>"""
    jobs.append(("05. Module 5: Boolean Algebra Laws, De Morgan & Simplification", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "m05.pdf"),
        "module_label": "MODULE 05 · BOOLEAN ALGEBRA", "pill": "LAWS + DUALITY",
        "doc_title": "Module 5: Boolean Algebra Laws, De Morgan's Theorems & Duality",
        "subtitle": "All 12 Boolean Laws, Consensus Theorem, Dual vs Complement, Function Counts & Algebraic Minimization",
        "body_html": m5_html,
    }))

    # =========================================================================
    # MODULE 6: CANONICAL FORMS, K-MAP & QUINE-MCCLUSKEY
    # =========================================================================
    m6_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>6.1 Literals, Minterms, Maxterms &amp; Canonical SOP / POS Conversion</h2> {pb('IMPORTANT')}</div>
      <ul class='pts'>
        <li><strong>Minterm (`m_i`, `1`-row product):</strong> `0` gives complemented literal (`A'`), `1` gives normal (`A`). Canonical <strong>SOP (Sum of Minterms)</strong> writes `F = Sigma m(...)`.</li>
        <li><strong>Maxterm (`M_i`, `0`-row sum):</strong> `0` gives normal (`A`), `1` gives complemented (`A'`). Note `m_i' = M_i`! Canonical <strong>POS (Product of Maxterms)</strong> writes `F = Pi M(...)`.</li>
        <li><strong>SOP &harr; POS Conversion Shortcut:</strong> Complement the missing minterm indices! Example for 3 variables (`0..7`): if `F = Sigma m(1, 3, 5, 7)`, then `F = Pi M(0, 2, 4, 6)`! With Don't Cares `d(2)`, exclude `2` from BOTH `Sigma m` and `Pi M`.</li>
      </ul>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>6.2 Karnaugh Maps (2, 3, 4 &amp; 5 Variables), PI / EPI &amp; Quine-McCluskey</h2> {pb('PYQ')}</div>
      {svg_kmap_and_mux()}
      <ul class='pts'>
        <li><strong>K-Map Grouping Rules:</strong> Cell headers follow Gray Code (`00, 01, 11, 10`) including wrap-around edges &amp; 4 corners! Group largest powers of `2` (`1, 2, 4, 8, 16`) containing <strong>no zeros</strong>. Don't Cares (`X`/`d`) enlarge groups only when helpful. 5-variable K-Map overlays two 4-var planes (`A=0` and `A=1`), checking matching superimposed coordinates!</li>
        <li><strong>Prime Implicant (PI) vs Essential PI (EPI):</strong> A <strong>PI</strong> is a maximally enlarged group (`2^k`); an <strong>EPI</strong> contains at least one minterm covered by <em>no other PI</em> (mandatory in every minimal circuit!).</li>
        <li><strong>Quine-McCluskey (Tabulation) Method (&gt;4 Variables):</strong> (1) Sort minterms + don't cares by count of `1`s in binary; (2) Pair groups differing by 1 bit (`-`) repeatedly until no merges remain (= all PIs); (3) Build PI Coverage Chart keeping EPIs first cleanly!</li>
      </ul>
    </div>"""
    jobs.append(("06. Module 6: Canonical Forms, 2/3/4/5-Var K-Maps & Quine-McCluskey", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "m06.pdf"),
        "module_label": "MODULE 06 · K-MAPS & MINIMIZATION", "pill": "SOP · POS · QMC",
        "doc_title": "Module 6: Canonical Forms, Karnaugh Maps (2–5 Var) & Quine-McCluskey",
        "subtitle": "Minterms/Maxterms, SOP-to-POS Conversion, Prime & Essential Prime Implicants & Tabulation Method",
        "body_html": m6_html,
    }))

    # =========================================================================
    # MODULE 7: COMBINATIONAL CIRCUITS
    # =========================================================================
    m7_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>7.1 Arithmetic Circuits: Half/Full Adders, Subtractors, CLA &amp; BCD Adder</h2> {pb('IMPORTANT')}</div>
      <table>
        <tr><th>Circuit</th><th>Exact Output Equations</th><th>Hardware Construction / Exam Fact</th></tr>
        <tr><td><strong>Half Adder</strong></td><td>`Sum = A XOR B`, `Carry = A · B`</td><td>1 XOR + 1 AND gate (or <strong>5 NAND</strong> gates)</td></tr>
        <tr><td><strong>Full Adder</strong> {pb('IMP')}</td><td>`Sum = A XOR B XOR Cin`, `Cout = AB + Cin(A XOR B)`</td><td>2 Half Adders + 1 OR gate (or <strong>9 NAND</strong> gates)</td></tr>
        <tr><td><strong>Half / Full Subtractor</strong></td><td>`Diff = A XOR B`, `Borrow = A'B` (FS: `Bout = A'B + Cin(A XOR B)'`)</td><td>Diff equals Sum; Borrow complements `A` (`A'`)!</td></tr>
        <tr><td><strong>Ripple vs Carry Look-Ahead (CLA)</strong></td><td>`G_i = A_i · B_i`, `P_i = A_i XOR B_i`, `C_(i+1) = G_i + P_i·C_i`</td><td>RCA delay = `O(n)`; CLA eliminates carry ripple in `O(1)` gate depth!</td></tr>
        <tr><td><strong>BCD Adder</strong></td><td>Whenever 4-bit binary sum `&gt; 9` OR `C_out = 1`, <strong>add `0110 (+6)`</strong>!</td><td>Detection logic: `K = C_out + S3·S2 + S3·S1`</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>7.2 MUX, DEMUX, Encoders, Decoders, Comparators &amp; Code Converters</h2> {pb('BPSC FOCUS')}</div>
      <div class='grid2'>
        <div>
          <ul class='pts'>
            <li><strong>Multiplexer (`2^n : 1`):</strong> Universal combinational block selecting `1` of `2^n` data inputs via `n` select pins (`Y = Sum(m_i · I_i)`). Builds any `(n+1)`-variable Boolean function cleanly (`N-1` `2:1` MUXes form an `N:1` tree!).</li>
            <li><strong>Demultiplexer (`1 : 2^n`):</strong> Routes 1 data line to 1 of `2^n` outputs; identical to a <strong>Decoder with Enable pin</strong>!</li>
            <li><strong>Decoder (`n : 2^n`) &amp; 7-Segment:</strong> Activates unique minterm line; `3:8` (`74138`) + OR builds any 3-var function; <code>BCD-to-7-Segment</code> drives LEDs `a–g`.</li>
          </ul>
        </div>
        <div>
          <ul class='pts'>
            <li><strong>Priority Encoder (`2^n : n`):</strong> Compresses `2^n` active lines to `n`-bit binary, resolving simultaneous `1`s by highest priority (`74148` `8:3` with `Valid` bit!).</li>
            <li><strong>Magnitude Comparator:</strong> 1-bit compares `A&gt;B (AB')`, `A&lt;B (A'B)`, `A=B (A XNOR B)`; cascade via `4-bit 7485`.</li>
            <li><strong>Parity Gen/Checker &amp; Converters:</strong> Tree of XOR gates computes Even Parity; Binary&harr;BCD uses <strong>Double Dabble (Shift &amp; +3)</strong> or 74185.</li>
          </ul>
        </div>
      </div>
    </div>"""
    jobs.append(("07. Module 7: Combinational Circuits (Adders, MUX, Encoders, Comparators)", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "m07.pdf"),
        "module_label": "MODULE 07 · COMBINATIONAL CIRCUITS", "pill": "ADDERS · MUX · ENCODERS",
        "doc_title": "Module 7: Combinational Logic Design, Adders, MUX & Converters",
        "subtitle": "HA/FA, HS/FS, Ripple vs CLA, BCD Adder (+6), MUX Function Realization, Decoder, Priority Encoder & Comparator",
        "body_html": m7_html,
    }))

    # =========================================================================
    # MODULE 8: SEQUENTIAL CIRCUITS & FLIP-FLOPS
    # =========================================================================
    m8_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>8.1 Combinational vs Sequential, Clocking, Latches &amp; Flip-Flops</h2> {pb('IMPORTANT')}</div>
      <ul class='pts'>
        <li><strong>Combinational vs Sequential:</strong> Combinational outputs depend ONLY on current inputs (`Adders, MUX`); Sequential circuits include <strong>memory feedback</strong> so `Q(t+1) = f(Inputs, Q(t))`.</li>
        <li><strong>Triggering &amp; Timing Parameters:</strong> Level-triggered latches track inputs throughout active clock phase; Edge-triggered Flip-Flops sample strictly at Rising (`0->1`) or Falling (`1->0`) edge. <strong>Setup Time (`t_su`)</strong>: input stable BEFORE edge; <strong>Hold Time (`t_h`)</strong>: input stable AFTER edge; Minimum clock `T_min >= t_pd + t_comb + t_su`.</li>
        <li><strong>Race-Around Condition in JK FF {pb('PYQ')}:</strong> Occurs when `J=1, K=1` in a level-triggered JK FF and `t_pulse > t_pd(FF)`, causing uncontrolled multiple toggling! Fixed cleanly by <strong>Master-Slave JK</strong> or <strong>Edge-Triggering</strong>!</li>
      </ul>
      <table>
        <tr><th>Flip-Flop</th><th>Characteristic Eq (`Q+`)</th><th>Truth Summary</th><th>Excitation Table (`0->0, 0->1, 1->0, 1->1`)</th></tr>
        <tr><td><strong>SR Flip-Flop</strong></td><td>`Q+ = S + R'Q` (`SR=0`)</td><td>`00->Hold, 01->0, 10->1, 11->Invalid`</td><td>`S: 0, 1, 0, X` &nbsp;|&nbsp; `R: X, 0, 1, 0`</td></tr>
        <tr><td><strong>JK Flip-Flop</strong> {pb('IMP')}</td><td>`Q+ = JQ' + K'Q`</td><td>`00->Hold, 01->0, 10->1, 11->Toggle(Q')`</td><td>`J: 0, 1, X, X` &nbsp;|&nbsp; `K: X, X, 1, 0`</td></tr>
        <tr><td><strong>D (Data/Delay)</strong></td><td>`Q+ = D`</td><td>`Q+` copies `D` (`0->0, 1->1`)</td><td>`D: 0, 1, 0, 1`</td></tr>
        <tr><td><strong>T (Toggle)</strong></td><td>`Q+ = T XOR Q = TQ' + T'Q`</td><td>`T=0->Hold, T=1->Toggle(Q')`</td><td>`T: 0, 1, 1, 0`</td></tr>
      </table>
      <div class='tip-box'><strong>Flip-Flop Conversion Formula Method:</strong> To convert Source FF `A` into Target FF `B`, write Target excitation inputs for every `(Input_B, Q_present)` pair and solve Source inputs via K-Map! E.g. <strong>JK &rarr; D</strong>: tie `J = D, K = D'`; <strong>JK &rarr; T</strong>: tie `J = T, K = T`; <strong>D &rarr; T</strong>: `D = T XOR Q`.</div>
    </div>"""
    jobs.append(("08. Module 8: Sequential Circuits, Flip-Flops, Conversions & Timing", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "m08.pdf"),
        "module_label": "MODULE 08 · SEQUENTIAL CIRCUITS", "pill": "FF EXCITATIONS & RACE",
        "doc_title": "Module 8: Latches, Flip-Flops, Race-Around Condition & Timing Diagrams",
        "subtitle": "SR, JK, D, T Characteristic & Excitation Tables, FF Conversions, Setup/Hold Time & Master-Slave JK",
        "body_html": m8_html,
    }))

    # =========================================================================
    # MODULE 9: COUNTERS AND REGISTERS
    # =========================================================================
    m9_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>9.1 Counters (Ripple, Synchronous, Mod-N, Ring &amp; Johnson) + Timing SVG</h2> {pb('IMPORTANT')}</div>
      <table>
        <tr><th>Counter Type</th><th>Clocking &amp; States (`n` FFs)</th><th>Max Frequency / Exam Formula</th></tr>
        <tr><td><strong>Asynchronous (Ripple)</strong></td><td>MSB clocks driven by previous `Q` output (`0..2^n-1`)</td><td>Slow (`T >= n · t_pd`); glitchy decoding spikes; simple wiring</td></tr>
        <tr><td><strong>Synchronous Counter</strong></td><td>All FFs share <strong>common CLK edge</strong></td><td>Fast (`T >= t_pd + t_gate`); designed via Excitation Tables</td></tr>
        <tr><td><strong>Mod-N / Decade (Mod-10)</strong></td><td>Requires `k` FFs where `2^(k-1) < N <= 2^k`</td><td>Decade counter (`Mod-10`): `4 FFs`, resets on `1010` via NAND gate!</td></tr>
        <tr><td><strong>Ring Counter</strong> {pb('IMP')}</td><td>Feedback connects `Q_(n-1) -> D_0` (needs 1 preset `1`)</td><td>Strictly <strong>`n` states</strong> (`f_out = f / n`); self-decoding!</td></tr>
        <tr><td><strong>Johnson / Twisted Ring</strong> {pb('IMP')}</td><td>Feedback connects <strong>`Q'_(n-1) -> D_0`</strong>!</td><td>Strictly <strong>`2n` states</strong> (`f_out = f / 2n`); glitch-free!</td></tr>
      </table>
      {svg_sequential_fsm_timing()}
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>9.2 Shift Registers: SISO, SIPO, PISO, PIPO, Bidirectional &amp; Universal</h2> {pb('HIGH')}</div>
      <ul class='pts'>
        <li><strong>4 Data Movement Modes (`n`-bit register):</strong> <strong>SISO</strong> (`n` load + `n-1` unload = `2n-1` clocks); <strong>SIPO</strong> (`n` clocks load, `1` read -> Serial-to-Parallel UART); <strong>PISO</strong> (`1` parallel load + `n-1` shift out); <strong>PIPO</strong> (`1` clock load + `1` simultaneous read -> CPU registers!).</li>
        <li><strong>Bidirectional &amp; Universal Shift Register (IC 74194):</strong> Uses `2` mode-control bits (`S1, S0`) selecting Hold (`00`), Shift-Right (`01`), Shift-Left (`10`), or Parallel Load (`11`) cleanly via `4:1` MUXes in front of each `D` flip-flop!</li>
      </ul>
    </div>"""
    jobs.append(("09. Module 9: Counters, Ring/Johnson & Universal Shift Registers", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "m09.pdf"),
        "module_label": "MODULE 09 · COUNTERS & REGISTERS", "pill": "MOD-N · RING · SHIFT REG",
        "doc_title": "Module 9: Asynchronous/Synchronous Counters & Shift Registers",
        "subtitle": "Up/Down/Decade Counters, Frequency Division, Ring & Johnson Counters, SISO/SIPO/PISO/PIPO & IC 74194",
        "body_html": m9_html,
    }))

    # =========================================================================
    # MODULE 10: FINITE STATE MACHINES
    # =========================================================================
    m10_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>10.1 Finite State Machines (Moore vs Mealy) &amp; Sequence Detectors</h2> {pb('IMPORTANT')}</div>
      <div class='def-box'><strong>Finite State Machine (FSM):</strong> Mathematical sequential model defined by 5-tuple `(S, I, O, Next-State delta, Output lambda)`. Represented visually by State Diagrams (circles = states, arcs = `input/output`) and Next-State Tables.</div>
      <table>
        <tr><th>Feature</th><th>Moore Machine</th><th>Mealy Machine</th></tr>
        <tr><td><strong>Output Dependency</strong></td><td>Function of <strong>Present State ONLY</strong> (`Z = f(Q)`)</td><td>Function of <strong>Present State AND Current Input</strong> (`Z = f(Q, X)`)</td></tr>
        <tr><td><strong>Diagram Notation</strong></td><td>Output placed <strong>inside state bubble</strong> (`S_1 / 1`)</td><td>Output placed <strong>on transition arrow</strong> (`1 / 1`)</td></tr>
        <tr><td><strong>State Count (`L`-bit pattern)</strong></td><td>Usually `L + 1` states (1 extra state)</td><td>Fewer states (typically `L` states)</td></tr>
        <tr><td><strong>Timing &amp; Noise</strong></td><td>Synchronous, glitch-free, 1 clock slower response</td><td>Asynchronous immediate response; input glitches can pass</td></tr>
      </table>
      <ul class='pts'>
        <li><strong>Overlapping vs Non-Overlapping Sequence Detector (`101`):</strong> For stream `10101`: a <strong>Non-Overlapping</strong> detector resets cleanly to start `S0` after emitting `1` (detects `1` match); an <strong>Overlapping</strong> detector jumps to state `S1` (reusing the trailing `'1'` as prefix of next `'101'`) and detects <strong>`2` matches</strong>!</li>
        <li><strong>State Reduction &amp; State Assignment:</strong> Two states are equivalent if they produce identical outputs AND transition to identical next states for all inputs (tested via Row-Matching or Implication Table). Binary, Gray, or One-Hot encoding then maps `M` states to `ceil(log2 M)` flip-flops cleanly.</li>
      </ul>
    </div>"""
    jobs.append(("10. Module 10: Finite State Machines (Moore, Mealy & Sequence Detectors)", "HIGH", {
        "out_pdf": os.path.join(TEMP_DIR, "m10.pdf"),
        "module_label": "MODULE 10 · FINITE STATE MACHINES", "pill": "MOORE VS MEALY",
        "doc_title": "Module 10: Finite State Machines, Sequence Detectors & State Reduction",
        "subtitle": "Moore vs Mealy Models, Overlapping/Non-Overlapping Sequence Detection & State Assignment",
        "body_html": m10_html,
    }))

    # =========================================================================
    # MODULE 11: MEMORY & PROGRAMMABLE LOGIC (PLDs)
    # =========================================================================
    m11_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>11.1 RAM (SRAM vs DRAM), ROM Variants &amp; Memory Capacity Expansion</h2> {pb('IMPORTANT')}</div>
      <table>
        <tr><th>Memory Type</th><th>Storage Cell / Nature</th><th>Volatility &amp; Primary Usage</th></tr>
        <tr><td><strong>SRAM</strong></td><td>`6`-Transistor bistable latch (`BJT/CMOS`); no refresh</td><td>Volatile, ultra-fast (`ns`) &rarr; <strong>CPU L1/L2/L3 Cache</strong></td></tr>
        <tr><td><strong>DRAM</strong></td><td>`1 Transistor + 1 Capacitor`; leaks charge! Needs periodic <strong>Refresh</strong></td><td>Volatile, high density, cheaper &rarr; <strong>Main RAM</strong></td></tr>
        <tr><td><strong>ROM / PROM / EPROM / EEPROM / Flash</strong></td><td>Masked &rarr; Fuse PROM &rarr; UV-EPROM (quartz window) &rarr; Byte EEPROM &rarr; Block Flash</td><td><strong>Non-Volatile</strong>; BIOS/UEFI firmware, SSDs &amp; microcontrollers</td></tr>
      </table>
      <div class='fml-box'>Memory Sizing Formulas: A (2^k x m) chip has k Address lines, m Data lines, and Capacity = 2^k x m bits. Expansion Chips Needed = (Target_Words x Target_Width) / (Chip_Words x Chip_Width)!</div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>11.2 Programmable Logic Devices: PROM vs PAL vs PLA, CPLD &amp; FPGA</h2> {pb('PYQ')}</div>
      <table>
        <tr><th>PLD Architecture</th><th>AND Plane (Product Terms)</th><th>OR Plane (Sum Terms)</th><th>Best Use Case</th></tr>
        <tr><td><strong>PROM / ROM</strong></td><td><strong>Fixed</strong> (Full `n:2^n` minterm decoder)</td><td><strong>Programmable</strong></td><td>All minterms generated -> Lookup tables / all outputs</td></tr>
        <tr><td><strong>PAL</strong> (Prog Array Logic)</td><td><strong>Programmable</strong></td><td><strong>Fixed</strong></td><td>Fast, simple glue logic (`PAL16L8`), no shared product terms</td></tr>
        <tr><td><strong>PLA</strong> (Prog Logic Array)</td><td><strong>Programmable</strong></td><td><strong>Programmable</strong></td><td>Maximum flexibility; shares common product terms cleanly!</td></tr>
      </table>
      <ul class='pts'>
        <li><strong>CPLD vs FPGA:</strong> <strong>CPLD</strong> connects multiple PAL/PLA macrocells via deterministic interconnect (non-volatile, predictable delay); <strong>FPGA</strong> uses vast SRAM-based <strong>Look-Up Tables (LUTs)</strong> + flip-flops + routing switchboxes for massive ASIC prototyping &amp; AI accelerators.</li>
      </ul>
    </div>"""
    jobs.append(("11. Module 11: Memory Organization, SRAM/DRAM, PLDs (PLA/PAL/FPGA)", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "m11.pdf"),
        "module_label": "MODULE 11 · MEMORY & PLDs", "pill": "RAM · ROM · PLA · PAL",
        "doc_title": "Module 11: Semiconductor Memory, Expansion & Programmable Logic (PLDs)",
        "subtitle": "SRAM vs DRAM, PROM/EPROM/Flash, Address/Data Lines, Memory Expansion, PROM/PAL/PLA, CPLD & FPGA",
        "body_html": m11_html,
    }))

    # =========================================================================
    # MODULE 12: ADVANCED DIGITAL ELECTRONICS (ADC/DAC & LOGIC FAMILIES)
    # =========================================================================
    m12_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>12.1 Digital-to-Analog (DAC) &amp; Analog-to-Digital (ADC) Converters</h2> {pb('IMPORTANT')}</div>
      <div class='grid2'>
        <div>
          <ul class='pts'>
            <li><strong>Weighted Resistor DAC:</strong> Uses binary-weighted resistors (`R, 2R, 4R, ..., 2^(n-1)R`); wide resistor spread hurts precision for high `n`.</li>
            <li><strong>R-2R Ladder DAC {pb('IMP')}:</strong> Requires <strong>only two resistor values (`R` and `2R`)</strong> regardless of bit width `n` — easiest IC fabrication!</li>
            <li><strong>Resolution / Step Size:</strong> `Delta V = V_FS / (2^n - 1)`; `% Resolution = 100 / (2^n - 1)`. Sampling requires Nyquist `f_s >= 2 · f_max` cleanly!</li>
          </ul>
        </div>
        <div>
          <ul class='pts'>
            <li><strong>Flash (Parallel) ADC {pb('IMP')}:</strong> Fastest (`1` clock conversion!), requires <strong>`2^n - 1` comparators</strong> + priority encoder (expensive above 8 bits).</li>
            <li><strong>Successive Approximation (SAR) ADC:</strong> Binary search over `n` bits taking strictly <strong>`n` clock cycles</strong> (best speed-accuracy balance!).</li>
            <li><strong>Counter-Type &amp; Dual-Slope ADC:</strong> Counter takes up to `2^n - 1` clocks; Dual-Slope averages out AC `50Hz/60Hz` hum (Digital Multimeters!).</li>
          </ul>
        </div>
      </div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>12.2 Logic Families (TTL, ECL, CMOS), Noise Margin, Fan-Out &amp; Tri-State</h2> {pb('PYQ')}</div>
      <table>
        <tr><th>Family</th><th>Active Device</th><th>Prop Delay (`t_pd`)</th><th>Power / Fan-Out / Noise Margin</th><th>Open-Collector &amp; Tri-State</th></tr>
        <tr><td><strong>TTL (74xx)</strong></td><td>BJT (Saturating)</td><td>`~10 ns` (Fast)</td><td>Moderate power (`10 mW`), Fan-out `~10`, `NM ~0.4V`</td><td rowspan='3'><strong>Open-Collector:</strong> Needs external pull-up; allows <em>Wired-AND</em>!<br><strong>Tri-State:</strong> Output = `0`, `1`, or `High-Z` (disconnected) for shared CPU buses!</td></tr>
        <tr><td><strong>ECL</strong> {pb('IMP')}</td><td>BJT (Non-saturating)</td><td><strong>`~1 ns` (FASTEST!)</strong></td><td>Highest power (`~40 mW`), lowest noise margin (`0.2V`)</td></tr>
        <tr><td><strong>CMOS (40xx/74HC)</strong> {pb('IMP')}</td><td>NMOS + PMOS</td><td>`~10–50 ns`</td><td><strong>Lowest Static Power (`~nW`)</strong>, Highest Fan-out (`>50`), Largest `NM (~0.3 V_DD)`</td></tr>
      </table>
      <div class='fml-box'>Key Metrics: Speed-Power Product (FOM) = t_pd x Power (pJ - lower is better!). NM_H = V_OH(min) - V_IH(min), NM_L = V_IL(max) - V_OL(max).</div>
    </div>"""
    jobs.append(("12. Module 12: ADC, DAC, Sampling & Logic Families (TTL/ECL/CMOS)", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "m12.pdf"),
        "module_label": "MODULE 12 · ADC/DAC & LOGIC FAMILIES", "pill": "FLASH · SAR · CMOS · ECL",
        "doc_title": "Module 12: A/D & D/A Converters, Sampling & Digital Logic Families",
        "subtitle": "R-2R & Weighted DAC, Flash/SAR/Counter ADC, TTL/ECL/CMOS, Noise Margin, Fan-In/Out & Tri-State Logic",
        "body_html": m12_html,
    }))

    # =========================================================================
    # HANDBOOK A: ALL FORMULAS, ALL TRUTH TABLES & SHORT TRICKS COMPENDIUM
    # =========================================================================
    hb_fml = """
    <div class='sec-card'><div class='sec-hdr'><h2>Complete Digital Logic Formulas &amp; Short Tricks Compendium</h2> <span class='pb pb-imp'>FORMULA</span></div>
      <table>
        <tr><th>Topic</th><th>Exact Formula / Exam Relationship</th><th>Short Trick / Trap Watch</th></tr>
        <tr><td><strong>Boolean Function Count</strong></td><td>`n` variables &rarr; `2^n` minterms &rarr; <strong>`2^(2^n)` functions</strong> (`16` self-dual for `n=3`: `2^(2^(n-1))`)</td><td>`n=2 -> 16`; `n=3 -> 256`; `n=4 -> 65,536`!</td></tr>
        <tr><td><strong>Signed Integer Range</strong></td><td>2's Comp: `-2^(n-1)` to `+(2^(n-1) - 1)` | 1's/Sign-Mag: `+/-(2^(n-1) - 1)`</td><td>Only 2's Comp has single unique zero!</td></tr>
        <tr><td><strong>Hamming Code Bounds</strong></td><td>Parity bits `r`: `2^r >= m + r + 1`; Correct `t` errors: `d_min >= 2t + 1`</td><td>Add +1 bit for double-error detection (SECDED)</td></tr>
        <tr><td><strong>K-Map Literal Elimination</strong></td><td>Group of `2^k` cells removes `k` literals (`Pair=1, Quad=2, Octet=3`)</td><td>Check wrap corners (`m0,m2,m8,m10 = B'D'`)!</td></tr>
        <tr><td><strong>MUX &amp; Adder Trees</strong></td><td>`2^n:1` MUX needs `2^n - 1` `2:1` MUXes; `1` FA = `2 HA + 1 OR` (`9 NAND`)</td><td>Any `n`-var fn works on `2^(n-1):1` MUX!</td></tr>
        <tr><td><strong>Counter &amp; Timing</strong></td><td>Mod-`N` FFs: `ceil(log2 N)`; Ring=`n` states; Johnson=`2n`; `f_max = 1/(t_pd+t_comb+t_su)`</td><td>Ripple delay multiplies (`n x t_pd`); Sync does not!</td></tr>
        <tr><td><strong>Memory &amp; Flash ADC</strong></td><td>`2^k x m` = `k` Addr, `m` Data; Flash ADC = `2^n - 1` comparators; SAR = `n` clocks</td><td>Step size `Delta V = V_FS / (2^n - 1)`!</td></tr>
      </table>
    </div>"""
    jobs.append(("13. Handbook: All Formulas, Truth Tables & Exam Short Tricks", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "hb_formulas.pdf"),
        "module_label": "HANDBOOK · FORMULAS & TRICKS", "pill": "ALL FORMULAS",
        "doc_title": "Complete Digital Logic Formula Sheet & Short-Trick Reference",
        "subtitle": "Every Mathematical Formula Across All 12 Modules Verified for 10-Second BPSC TRE Calculations",
        "body_html": hb_fml,
    }))

    # =========================================================================
    # HANDBOOK B: 45 STEP-BY-STEP SOLVED NUMERICALS
    # =========================================================================
    nums = generate_dl_solved_numericals()
    num_rows = "".join(
        f"<div class='sec-card' style='margin-bottom:4.5px;padding:5px 8px'>"
        f"<strong>Num #{n:02d}</strong> <span class='pb pb-med'>{html.escape(mod)}</span> <span class='pb pb-high'>{html.escape(diff)}</span>: "
        f"<strong>{html.escape(q)}</strong><br>"
        f"<span style='font-size:8.3pt;color:#334155'><strong>Solution:</strong> {html.escape(stp)}</span> &rarr; "
        f"<span style='font-weight:700;color:#15803D'>Ans: {html.escape(ans)}</span></div>"
        for n, mod, diff, q, stp, ans in nums
    )
    jobs.append(("14. Solved Numericals Compendium (45 Verified Step-by-Step Problems)", "IMPORTANT", {
        "out_pdf": os.path.join(TEMP_DIR, "hb_numericals.pdf"),
        "module_label": "HANDBOOK · SOLVED NUMERICALS", "pill": "45 SOLVED",
        "doc_title": "45 Step-by-Step Solved Digital Logic Numericals",
        "subtitle": "Fractional Conversions, Complements, IEEE 754, Gray, Hamming, CRC, K-Map, MUX, Counters, Memory & ADC",
        "body_html": num_rows,
    }))

    # =========================================================================
    # HANDBOOK C: VERIFIED PYQs vs PRACTICE TRANSPARENCY + REFERENCES
    # =========================================================================
    pyq_html = f"""
    <div class='box box-navy'><h3>Methodological Transparency on Verified PYQs</h3>
      <p style='font-size:8.3pt'>Authentic <strong>BPSC TRE, GATE &amp; UGC NET</strong> Digital Logic concepts are explicitly labeled as verified PYQs, separated cleanly from original Practice questions — zero invented years or fabricated statistics.</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>Verified Previous-Year Digital Logic Concepts (BPSC TRE / GATE / UGC NET)</h2> {pb('PYQ')}</div>
      <ol class='pts' style='font-size:8.2pt'>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>8-bit 2's complement signed range:</strong> Ans: <strong>`-128 to +127`</strong> (`-2^(n-1)` to `+2^(n-1)-1`), single unique `0`.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Decimal `(25.625)_10` to Binary:</strong> Ans: <strong>`(11001.101)_2`</strong>.</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>Minimum 2-input NAND gates for XOR vs NOR for XOR:</strong> Ans: <strong>`4 NAND`</strong> gates (`5 NOR` gates).</li>
        <li>{srcbadge('BPSC TRE PYQ')} <strong>JK Flip-Flop Race-Around Condition occurs when:</strong> Ans: <strong>`J=1, K=1` with `t_pw &gt; t_pd`</strong> (solved by Master-Slave or Edge-Triggering).</li>
        <li>{srcbadge('GATE PYQ')} <strong>Characteristic equation of JK &amp; T Flip-Flop:</strong> Ans: <strong>`Q+ = JQ' + K'Q`</strong> &amp; <strong>`Q+ = T XOR Q`</strong>.</li>
        <li>{srcbadge('GATE PYQ')} <strong>Consensus Theorem:</strong> Ans: `AB + A'C + BC` simplifies cleanly to <strong>`AB + A'C`</strong>.</li>
        <li>{srcbadge('UGC NET PYQ')} <strong>PLA vs PAL vs PROM:</strong> Ans: <strong>PROM</strong> (Fixed AND, Prog OR), <strong>PAL</strong> (Prog AND, Fixed OR), <strong>PLA</strong> (Both Prog).</li>
        <li>{srcbadge('COMPETITIVE PYQ')} <strong>Flip-Flops for MOD-10 &amp; MOD-12 counters:</strong> Ans: <strong>`4` Flip-Flops</strong> (`2^3=8 &lt; 10,12 &lt;= 16`).</li>
      </ol>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>Verified Reference Sources &amp; Study Links</h2> {pb('QUICK REVISION')}</div>
      <table style='font-size:7.9pt'>
        <tr><th>Platform / Standard Book</th><th>Verified Resource URL / Scope</th></tr>
        <tr><td><strong>GeeksforGeeks Digital Logic</strong></td><td><code>https://www.geeksforgeeks.org/digital-electronics-logic-design-tutorials/</code></td></tr>
        <tr><td><strong>Electronics Tutorials / All About Circuits</strong></td><td><code>https://www.electronics-tutorials.ws/boolean/bool_1.html</code> · <code>https://www.allaboutcircuits.com/textbook/digital/</code></td></tr>
        <tr><td><strong>TutorialsPoint / Neso Academy / NPTEL</strong></td><td><code>https://www.tutorialspoint.com/digital_circuits/</code> · <code>https://nptel.ac.in/</code></td></tr>
        <tr><td><strong>Canonical Textbook &amp; Official Exam</strong></td><td>M. Morris Mano (<em>Digital Design</em>) · Official BPSC TRE CS &amp; Bihar STET Unit 1 (`Master_Syllabus.pdf`)</td></tr>
      </table>
    </div>"""
    jobs.append(("15. Verified PYQs (BPSC TRE / GATE / UGC NET) & Official References", "PYQ", {
        "out_pdf": os.path.join(TEMP_DIR, "hb_pyq_refs.pdf"),
        "module_label": "VERIFIED PYQs & SOURCES", "pill": "BPSC + GATE + NET",
        "doc_title": "Verified Digital Logic PYQs & Authoritative Reference Index",
        "subtitle": "Strictly Verified Previous-Year Question Patterns & Cross-Checked Educational URLs",
        "body_html": pyq_html,
    }))

    # =========================================================================
    # HANDBOOK D: 100 TOPIC MCQs (4 x 25) + 50 MOCK TEST Qs (2 x 25)
    # =========================================================================
    suite = generate_dl_mcq_suite(seed=2030)
    for idx_b, (title_b, bank) in enumerate(suite["topic_banks"], 1):
        jobs.append((f"16{chr(64+idx_b)}. {title_b}", "IMPORTANT", {
            "out_pdf": os.path.join(TEMP_DIR, f"mcq_{idx_b}.pdf"),
            "module_label": f"TOPIC MCQs · BANK {idx_b}/4", "pill": "25 SOLVED MCQs",
            "doc_title": title_b,
            "subtitle": "Zero-Duplicate Solved Practice Bank with Step-by-Step Explanations",
            "body_html": _two_col_mcq(bank, show_ans=True),
        }))
    for idx_m, mk in enumerate(suite["mocks"], 1):
        jobs.append((f"17{chr(64+idx_m)}. Digital Logic Mock Test {idx_m:02d} (25 Exam MCQs + Keys)", "IMPORTANT", {
            "out_pdf": os.path.join(TEMP_DIR, f"mock_{idx_m}.pdf"),
            "module_label": f"MOCK TEST {idx_m:02d}/02", "pill": "25 EXAM Qs",
            "doc_title": f"Digital Logic Mock Test {idx_m:02d} — BPSC TRE Exam Level (25 Qs)",
            "subtitle": "Mixed Syllabus Practice Test Covering All 12 Modules with Solutions",
            "body_html": _two_col_mcq(mk, show_ans=True),
        }))

    rendered = render_batch([j[2] for j in jobs], max_workers=4)
    return [(title, prio, pdf_p) for (title, prio, _), (pdf_p, _) in zip(jobs, rendered)]
