"""Generate BPSC TRE 4.0 MarksAnalysis & Cheat PDFs for Subjects 1-4."""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_tre4_engine import ROOT, build_cheat_pdf, build_marks_analysis_pdf

BASE_OUT = os.path.join(ROOT, "BPSC TRE 4.0")


def run_part1():
    # =========================================================================
    # 1. Computer_Systems_and_Organisation
    # =========================================================================
    s1 = "Computer_Systems_and_Organisation"
    d1 = os.path.join(BASE_OUT, s1)
    p = build_marks_analysis_pdf(
        os.path.join(d1, f"{s1}_MarksAnalysis.pdf"),
        s1,
        "Computer Systems and Organisation",
        "Syllabus Scope: Comp Organisation, Memory Units & Recovery, Software/OS, Boolean Logic & Gates, Number Systems & Encoding",
        (14, 14, 13, 14),
        "Consistently accounts for ~16–18% of Part III (80 Marks). TRE 1.0 tested basic hardware/gates directly; TRE 2.0 & 3.0 shifted heavily toward Number Base Conversions (Fractional Binary/Hex), De Morgan simplification, Truth Tables, Cache/Memory hierarchy, and OS CPU Scheduling/Interface concepts.",
        [
            ("Boolean Logic & De Morgan's Laws", 4, 4, 4, 4, "High", "NOT, AND, OR, NAND, NOR, XOR, Truth Tables, Gate Equivalence, SOP/POS"),
            ("Number Systems & Conversions", 3, 4, 4, 4, "High", "Binary, Octal, Decimal, Hexadecimal; fractional & 2's complement conversions"),
            ("CPU, Memory Units & Architecture", 3, 2, 2, 3, "High", "Von Neumann, ALU/CU/Registers, Cache, Primary/Secondary, Bit..PB"),
            ("Software Types & Translators", 2, 2, 1, 1, "Medium", "System Utilities, Drivers, Assembler vs Compiler vs Interpreter"),
            ("Operating System & Data Recovery", 1, 1, 1, 1, "Medium", "OS Functions, CLI/GUI, Data Deletion & Security Recovery"),
            ("Encoding Schemes (ASCII/ISCII/UTF)", 1, 1, 1, 1, "Medium", "7-bit ASCII, 8-bit ISCII, Unicode UTF-8 (variable) & UTF-32 (fixed)"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "14 Qs — Focused on basic memory unit ordering, universal gates (NAND/NOR), and compiler vs interpreter roles."),
            ("TRE 2.0 (Dec 2023)", "14 Qs — Shifted to fractional base conversion (e.g., (25.625)10 to Binary/Hex) & multi-gate Boolean truth outputs."),
            ("TRE 3.0 (Jul 2024)", "13 Qs — Added 5-option 'More than one' traps on De Morgan simplification, Cache hit ratio & UTF-8 vs UTF-32 byte length."),
        ],
        [
            "Expect Post-Grad depth on K-Map 3/4-variable simplification, Half/Full Adder gate counts, and 2's Complement signed range (-2^(n-1) to 2^(n-1)-1).",
            "Unicode encoding Qs test exact bit widths: ASCII=7-bit (128 chars), Extended ASCII=8-bit, UTF-8=1–4 bytes variable, UTF-32=4 bytes fixed.",
            "Memory Speed Ladder (Registers > L1/L2 Cache > RAM > SSD/HDD > Optical/Tape) is frequently paired with OS virtual memory.",
        ],
        [
            "Drill Number Conversion shortcuts (Binary ↔ Octal 3-bit groups; Binary ↔ Hex 4-bit groups) to solve in under 20 seconds.",
            "Memorize NAND & NOR realization counts (e.g., XOR needs 4 NAND gates or 5 NOR gates) — standard high-frequency PGT MCQ!",
            "Verify every De Morgan law by substituting A=1, B=0 when double-checking Option D/E traps.",
        ],
    )
    print("Built:", p)

    c1_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Computer Architecture &amp; Memory Units</h2>
        <ul class="pts">
          <li><strong>Von Neumann Components:</strong> Input → <strong>CPU</strong> (ALU arithmetic + CU control + Registers) ↔ Memory → Output.</li>
          <li><strong>Registers (Fastest):</strong> PC (next instruction addr), IR (current instruction), MAR (mem addr), MDR (data), Accumulator.</li>
          <li><strong>Memory Hierarchy (Speed ↓ / Cost ↓ / Size ↑):</strong> Registers → L1/L2/L3 Cache (SRAM) → RAM (DRAM) → ROM → SSD/HDD → Optical/Tape.</li>
          <li><strong>Data Deletion &amp; Recovery:</strong> Deleting only unlinks the file pointer in FAT/MFT; sectors stay recoverable until overwritten (secure wipe overwrites multiple passes).</li>
        </ul>
        <div class="formula-strip"><strong>Exact Binary Memory Ladder (Base 2¹⁰ = 1024):</strong><br>
          4 bits = 1 Nibble | 8 bits = 1 Byte | 1 KB = 1024 B | 1 MB = 1024 KB | 1 GB = 1024 MB | 1 TB = 1024 GB | 1 PB = 1024 TB (2⁵⁰ Bytes!)</div>
      </div>
      <div class="card cheat-sec">
        <h2>2. Number Systems &amp; Encoding Schemes</h2>
        <ul class="pts">
          <li><strong>Radix Values:</strong> Binary (base 2: 0–1), Octal (base 8: 0–7), Decimal (base 10: 0–9), Hexadecimal (base 16: 0–9, A–F).</li>
          <li><strong>Fast Groupings:</strong> <strong>1 Octal digit = 3 Binary bits</strong> (421); <strong>1 Hex digit = 4 Binary bits</strong> (8421).</li>
          <li><strong>Signed Representation (n bits):</strong> Sign-Magnitude / 1's Comp range: <code>-(2ⁿ⁻¹−1) to +(2ⁿ⁻¹−1)</code> (two zeros); <strong>2's Comp range:</strong> <code>-2ⁿ⁻¹ to +(2ⁿ⁻¹−1)</code> (unique zero).</li>
        </ul>
        <table class="cheat-tbl">
          <tr><th>Scheme</th><th>Bits / Bytes</th><th>Key Scope &amp; Exam Fact</th></tr>
          <tr><td><strong>ASCII</strong></td><td>7-bit (128 chars)</td><td>Standard English + Control; Ext-ASCII = 8-bit (256)</td></tr>
          <tr><td><strong>ISCII</strong></td><td>8-bit (1991 BIS)</td><td>Indian scripts (Devanagari, Tamil, etc.) unified</td></tr>
          <tr><td><strong>UTF-8</strong></td><td>1 to 4 bytes (var)</td><td>ASCII-compatible; dominant web encoding</td></tr>
          <tr><td><strong>UTF-32</strong></td><td>4 bytes (fixed 32-bit)</td><td>Fast indexing, largest RAM size per character</td></tr>
        </table>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Boolean Logic, De Morgan's Laws &amp; Gates</h2>
        <ul class="pts">
          <li><strong>Universal Gates:</strong> <strong>NAND</strong> and <strong>NOR</strong> — ANY Boolean expression/gate can be built using only NAND or only NOR.</li>
          <li><strong>De Morgan's Laws:</strong> <code>(A + B)' = A' · B'</code> and <code>(A · B)' = A' + B'</code> ("Break the line, change the sign").</li>
          <li><strong>Distributive / Absorption:</strong> <code>A + BC = (A+B)(A+C)</code> | <code>A + A'B = A + B</code> | <code>A + AB = A</code>.</li>
          <li><strong>XOR vs XNOR:</strong> <code>A ⊕ B = A'B + AB'</code> (1 when inputs differ); <code>XNOR = AB + A'B'</code> (Equality detector!).</li>
        </ul>
        <div class="callout"><strong>Universal NAND Count Shortcuts:</strong> NOT = 1 | AND = 2 | OR = 3 | XOR = 4 | XNOR = 5 NAND gates.<br><strong>Half Adder:</strong> Sum = A⊕B, Carry = A·B (5 NAND) | <strong>Full Adder:</strong> 2 XOR + 2 AND + 1 OR.</div>
      </div>
      <div class="card cheat-sec">
        <h2>4. System Software, Translators &amp; Operating System</h2>
        <table class="cheat-tbl">
          <tr><th>Translator / Software</th><th>Core Mechanism</th><th>Key Exam Distinction</th></tr>
          <tr><td><strong>Assembler</strong></td><td>Assembly → Machine Code</td><td>Mnemonic translation (1-to-1)</td></tr>
          <tr><td><strong>Compiler</strong></td><td>Whole High-Level → Obj/Exe</td><td>Fast execution; lists all errors at once (C/C++)</td></tr>
          <tr><td><strong>Interpreter</strong></td><td>Line-by-Line Execution</td><td>Stops at 1st error; no standalone .exe (Python)</td></tr>
        </table>
        <ul class="pts">
          <li><strong>OS Functions:</strong> Process scheduling, Memory management (Paging/Virtual), File management, Device drivers, Security.</li>
          <li><strong>OS User Interfaces:</strong> <strong>CLI</strong> (Bash/CMD — low RAM, scriptable), <strong>GUI</strong> (WIMP — Windows/Icons/Menus/Pointer), Touch &amp; Voice UI.</li>
        </ul>
      </div>
    </div>"""
    p = build_cheat_pdf(
        os.path.join(d1, f"{s1}_Cheat.pdf"), s1,
        "Computer Systems and Organisation",
        "Complete Formula Sheet: Memory Ladder, Conversions, Boolean Laws, Translators & Encoding",
        c1_html,
        [
            ("(101101)₂ to Decimal & Hex?", "Decimal = 32+8+4+1 = 45 | Hex = 0010 1101 = (2D)₁₆"),
            ("Decimal 0.625 to Binary?", "0.625×2=1.25(1), 0.25×2=0.5(0), 0.5×2=1.0(1) → (0.101)₂"),
            ("Boolean: Simplify A + A'B?", "Absorption/Distributive Law = A + B"),
            ("ASCII code range for 'A' and 'a'?", "'A' = 65 (0x41), 'Z'=90 | 'a' = 97 (0x61), '0' = 48 (gap=32)"),
            ("SRAM vs DRAM — which forms Cache?", "Cache = SRAM (Flip-flops, fast, no refresh); Main RAM = DRAM (Capacitor)"),
            ("1 Petabyte equals how many GB?", "1 PB = 1024 TB = 1024 × 1024 GB = 2²⁰ GB"),
        ],
    )
    print("Built:", p)

    # =========================================================================
    # 2. Computational_Thinking_and_Programming
    # =========================================================================
    s2 = "Computational_Thinking_and_Programming"
    d2 = os.path.join(BASE_OUT, s2)
    p = build_marks_analysis_pdf(
        os.path.join(d2, f"{s2}_MarksAnalysis.pdf"),
        s2,
        "Computational Thinking & Programming (Python)",
        "Syllabus Scope: Flowcharts/Pseudocode, Python Tokens, Types, Operators, Control Flow, Strings, Lists, Tuples, Dicts & Modules",
        (18, 17, 16, 16),
        "Highest single weightage block (~20% of Core CS)! Across TRE 1.0 → 3.0, simple syntax recall vanished and was replaced by tricky output-prediction snippets (slicing with negative steps, mutable alias traps `b = a`, dictionary `get()`/`setdefault()`, loop `break-else`, and operator precedence!).",
        [
            ("Lists, Tuples & Dict Manipulation", 5, 5, 5, 5, "High", "Slicing, aliasing vs copy(), mutable/immutable traps, nested indexing, dict methods"),
            ("Output Tracing (Loops & Conditionals)", 4, 5, 4, 4, "High", "for-else/while-else, break/continue, range steps, nested pattern loops"),
            ("Strings & Built-in String Methods", 3, 3, 3, 3, "High", "partition() vs split(), find() vs index(), negative slicing, immutability"),
            ("Tokens, Operators, Types & Precedence", 3, 2, 2, 2, "Medium", "l-value/r-value, is vs ==, ** right-associative, implicit vs explicit casting"),
            ("Python Standard Modules & Errors", 2, 1, 1, 1, "Medium", "math (ceil/floor), random (randint vs randrange), statistics, Syntax/Logic/Runtime"),
            ("Flowcharts, Pseudocode & Complexity", 1, 1, 1, 1, "Low", "Algorithm steps, linear search, min/max/mean logic, decomposition"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "18 Qs — Tested basic immutable vs mutable concepts, string indexing, and simple for-loop outputs."),
            ("TRE 2.0 (Dec 2023)", "17 Qs — Heavy focus on negative slicing (`s[::-2]`), `partition()` returning 3-tuple, and list alias side-effects."),
            ("TRE 3.0 (Jul 2024)", "16 Qs — Introduced PG-level Python traps: `for..else` with break, right-to-left `2**3**2 = 512`, `randint(a,b)` inclusive end vs `randrange(a,b)` exclusive!"),
        ],
        [
            "Know exact return types: `list.sort()` returns `None` (in-place) vs `sorted(iterable)` returns a NEW `list`!",
            "Tuple traps: `(5)` is `int`, MUST write `(5,)` for 1-element tuple; tuples containing a mutable list inside can still mutate that inner list!",
            "Watch Python's `is` operator: small ints [-5..256] are interned, whereas `==` compares values and `is` compares memory `id()`.",
        ],
        [
            "Dry-run every trace snippet with a quick variable state table before selecting Option D/E.",
            "Compare `find()` (returns -1) vs `index()` (raises ValueError) and `remove()` (by value) vs `pop()` (by index, returns item).",
            "Practice at least 15 tricky slicing/dictionary output MCQs daily.",
        ],
    )
    print("Built:", p)

    c2_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Python Tokens, Mutability, l-value &amp; Precedence</h2>
        <ul class="pts">
          <li><strong>Execution Modes:</strong> Interactive (`>>>` immediate) vs Script (`.py` file saved &amp; executed).</li>
          <li><strong>l-value vs r-value:</strong> Left of `=` must be a writable variable (`x = 5`); `5 = x` raises `SyntaxError`.</li>
          <li><strong>Immutable Types (cannot alter in-place):</strong> `int`, `float`, `bool`, `complex`, `str`, `tuple`, `None`.</li>
          <li><strong>Mutable Types (altered in-place):</strong> `list`, `dict`, `set`. Alias `b = a` shares SAME `id()`; `b = a.copy()` makes shallow copy.</li>
          <li><strong>Errors:</strong> <strong>Syntax</strong> (compile/parse fail), <strong>Runtime</strong> (ZeroDivisionError, IndexError, TypeError), <strong>Logical</strong> (wrong formula, runs cleanly!).</li>
        </ul>
        <div class="formula-strip"><strong>Operator Precedence (High → Low):</strong><br>
          <code>()</code> → <code>**</code> <em>(Right-to-Left! 2**3**2 = 512)</em> → Unary <code>+x, -x</code> → <code>*, /, //, %</code> → <code>+, -</code> → Relational (<code>&lt;, &lt;=, ==, !=</code>) → <code>is, in</code> → <code>not</code> → <code>and</code> → <code>or</code></div>
      </div>
      <div class="card cheat-sec">
        <h2>2. Control Flow &amp; Critical String Methods</h2>
        <ul class="pts">
          <li><strong>Loop-Else Clause:</strong> `else:` runs ONLY if loop finished naturally WITHOUT hitting `break`!</li>
          <li><strong>Slicing `seq[start : stop : step]`:</strong> Default `step=1`; negative step scans right-to-left (`s[::-1]` reverses).</li>
        </ul>
        <table class="cheat-tbl">
          <tr><th>Method</th><th>Behavior / Edge Case</th></tr>
          <tr><td><code>split(sep)</code> vs <code>partition(sep)</code></td><td><code>split()</code> returns list (drops sep); <code>partition()</code> ALWAYS returns 3-tuple `(before, sep, after)`.</td></tr>
          <tr><td><code>find(sub)</code> vs <code>index(sub)</code></td><td>Both return 1st index; if missing, `find()` → `-1`, `index()` → `ValueError`!</td></tr>
          <tr><td><code>strip() / lstrip() / rstrip()</code></td><td>Removes leading/trailing whitespace (or specified char set).</td></tr>
          <tr><td><code>isalnum/isalpha/isdigit/isspace</code></td><td>Boolean checks on non-empty string (`"123".isdigit()` → True; `""` → False).</td></tr>
        </table>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Lists, Tuples &amp; Dictionaries Mastery</h2>
        <table class="cheat-tbl">
          <tr><th>Collection Method</th><th>Exact Exam Behavior</th></tr>
          <tr><td><code>append(x)</code> vs <code>extend(it)</code></td><td><code>append([3,4])</code> adds 1 nested list; <code>extend([3,4])</code> adds 2 items!</td></tr>
          <tr><td><code>pop(i)</code> vs <code>remove(v)</code></td><td><code>pop(i)</code> deletes by index &amp; RETURNS item; <code>remove(v)</code> deletes 1st value `v`, returns `None`.</td></tr>
          <tr><td><code>sort()</code> vs <code>sorted()</code></td><td><code>L.sort()</code> mutates L in-place (returns `None`); <code>sorted(L)</code> returns new list (works on tuples/dicts!).</td></tr>
          <tr><td><code>d.get(k, def)</code> vs <code>d[k]</code></td><td><code>d[missing]</code> crashes `KeyError`; <code>d.get(k, 0)</code> safely returns `0`.</td></tr>
          <tr><td><code>d.setdefault(k, v)</code></td><td>Returns `d[k]` if present; else inserts `d[k] = v` and returns `v`.</td></tr>
          <tr><td><code>d.fromkeys(keys, val)</code></td><td>Builds new dict with shared value (`dict.fromkeys(['a','b'], 0)`).</td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>4. Standard Modules (`math`, `random`, `statistics`)</h2>
        <ul class="pts">
          <li><strong>math:</strong> `ceil(-4.2) = -4`, `floor(-4.2) = -5` (always rounds down!), `pow(2,3) = 8.0` (float!), `fabs(-5) = 5.0`, `sqrt()`.</li>
          <li><strong>random Traps:</strong>
            <ul>
              <li><code>random.random()</code> → `[0.0, 1.0)` float (never hits 1.0!).</li>
              <li><code>random.randint(a, b)</code> → <strong>BOTH `a` and `b` INCLUSIVE</strong> integer!</li>
              <li><code>random.randrange(a, b, step)</code> → `a` inclusive, <strong>`b` EXCLUSIVE</strong> (like `range()`!).</li>
            </ul>
          </li>
          <li><strong>statistics:</strong> `mean()` (average), `median()` (middle; avg of 2 mids if even), `mode()` (most frequent; returns first in Python 3.8+).</li>
        </ul>
      </div>
    </div>"""
    p = build_cheat_pdf(
        os.path.join(d2, f"{s2}_Cheat.pdf"), s2,
        "Computational Thinking & Programming (Python)",
        "Cheat Book: Precedence, Loop-Else, Slicing, Collection Edge Cases & Standard Modules",
        c2_html,
        [
            ("What is print(type((5))) vs type((5,))?", "(5) is int! Must add trailing comma (5,) for tuple!"),
            ("Output of -17 // 5 and -17 % 5 in Python?", "// floors towards -inf → -4; (-4×5) + 3 = -17 → mod = 3!"),
            ("Output of 'abc'.partition('x')?", "('abc', '', '') — always a 3-tuple!"),
            ("Difference between list.sort() & sorted(list)?", "list.sort() returns None (in-place); sorted() returns new list"),
            ("Can a tuple contain a list, and can it change?", "Yes: t = (1, [2, 3]); t[1].append(4) succeeds!"),
            ("randint(1, 5) vs randrange(1, 5) max output?", "randint(1,5) can output 5; randrange(1,5) stops at 4!"),
        ],
    )
    print("Built:", p)

    # =========================================================================
    # 3. Computational_Thinking_and_Programming_2
    # =========================================================================
    s3 = "Computational_Thinking_and_Programming_2"
    d3 = os.path.join(BASE_OUT, s3)
    p = build_marks_analysis_pdf(
        os.path.join(d3, f"{s3}_MarksAnalysis.pdf"),
        s3,
        "Computational Thinking & Programming – 2",
        "Syllabus Scope: Functions, Positional/Default Args, Global/Local Scope, Text Files, Binary (pickle) & CSV File Handling",
        (9, 10, 10, 10),
        "Consistent 9–10 Questions (~12.5% of paper)! BPSC frequently tests mutable default parameter traps (`def f(x, lst=[])`), `global` keyword scope errors (`UnboundLocalError`), file pointer `seek(offset, whence)` + `tell()`, `readlines()` newline behavior, and `pickle.dump`/`load` + `csv` `newline=''`!",
        [
            ("Text File Operations & Modes", 3, 4, 4, 4, "High", "r/r+/w/w+/a/a+, with open(), read/readline/readlines, seek & tell"),
            ("Functions, Arguments & LEGB Scope", 3, 3, 3, 3, "High", "Built-in/User/Module fns, default & positional args, global vs local scope"),
            ("Binary Files & Pickle Module", 2, 2, 2, 2, "High", "rb/wb/ab+, pickle.dump(), pickle.load(), EOFError try-except search/update"),
            ("CSV File Handling (csv module)", 1, 1, 1, 1, "Medium", "csv.writer(), writerow()/writerows(), csv.reader(), delimiter & newline=''"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "9 Qs — Direct questions on file open modes (`w` overwrites vs `a` appends) and `global` keyword usage."),
            ("TRE 2.0 (Dec 2023)", "10 Qs — Added `seek()`/`tell()` byte-offset tracing and `UnboundLocalError` on local variable shadowing."),
            ("TRE 3.0 (Jul 2024)", "10 Qs — Tested `pickle.load()` `EOFError` loop termination, `csv.reader` returning lists of strings, and non-default-before-default syntax rules."),
        ],
        [
            "PG-Level Trap: In Binary mode (`rb+`), `f.seek(-10, 1)` works cleanly, whereas in **Text mode (`r`)**, `seek(offset, 1/2)` ONLY allows `offset=0` (throws `io.UnsupportedOperation` otherwise in Python 3!).",
            "Parameter Ordering Rule: Positional (non-default) arguments MUST precede default arguments (`def f(a, b=2)` valid; `def f(a=2, b)` = SyntaxError!).",
            "`with open(...)` guarantees `close()` even when exceptions occur inside the block.",
        ],
        [
            "Memorize the full 6-mode Text/Binary matrix (`r, r+, w, w+, a, a+`: existence check, truncation, initial cursor position).",
            "Trace at least 10 `read(n)` + `tell()` + `seek()` step sequences.",
            "Remember `csv.reader()` reads every column as `str`, requiring `int()`/`float()` before arithmetic!",
        ],
    )
    print("Built:", p)

    c3_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Functions, Parameters &amp; LEGB Scope Rules</h2>
        <ul class="pts">
          <li><strong>Function Categories:</strong> Built-in (`len`, `max`), Module (`math.sqrt`), User-Defined (`def fn(p):`).</li>
          <li><strong>Argument Ordering Rule:</strong> Positional args ALWAYS before Default args; Keyword args after Positional args!</li>
          <li><strong>Multiple Returns:</strong> `return a, b` packs automatically into a <strong>Tuple `(a, b)`</strong>; zero `return` returns `None`.</li>
          <li><strong>LEGB Resolution:</strong> Local → Enclosing → Global → Built-in. Assigning a variable inside a function makes it <strong>Local</strong> unless declared `global x`!</li>
        </ul>
        <div class="trap-box"><strong>Mutable Default Argument Trap:</strong> <code>def add(x, L=[]): L.append(x); return L</code> shares the SAME list across calls! Use <code>L=None</code> safely.</div>
      </div>
      <div class="card cheat-sec">
        <h2>2. File Paths &amp; Complete File Open Modes Matrix</h2>
        <ul class="pts">
          <li><strong>Paths:</strong> <strong>Absolute</strong> starts from root (`C:\\Data\\a.txt`); <strong>Relative</strong> starts from current working dir (`data\\a.txt` or `../b.txt`).</li>
        </ul>
        <table class="cheat-tbl">
          <tr><th>Text / Bin</th><th>Creates New?</th><th>Truncates?</th><th>Initial Pointer</th><th>Missing File?</th></tr>
          <tr><td><code>r / rb</code></td><td>No (Read only)</td><td>No</td><td>Start (0)</td><td>FileNotFoundError</td></tr>
          <tr><td><code>r+ / rb+</code></td><td>No (Read+Write)</td><td>No</td><td>Start (0)</td><td>FileNotFoundError</td></tr>
          <tr><td><code>w / wb</code></td><td>Yes (Write only)</td><td><strong>YES (Wipes!)</strong></td><td>Start (0)</td><td>Creates cleanly</td></tr>
          <tr><td><code>w+ / wb+</code></td><td>Yes (Write+Read)</td><td><strong>YES (Wipes!)</strong></td><td>Start (0)</td><td>Creates cleanly</td></tr>
          <tr><td><code>a / ab</code></td><td>Yes (Append)</td><td>No</td><td><strong>End of File</strong></td><td>Creates cleanly</td></tr>
          <tr><td><code>a+ / ab+</code></td><td>Yes (Append+Read)</td><td>No</td><td><strong>End of File</strong></td><td>Creates cleanly</td></tr>
        </table>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Text File Methods, `seek()` &amp; `tell()`</h2>
        <ul class="pts">
          <li><code>f.read(n)</code>: Reads `n` chars (or entire file if omitted) as one `str`.</li>
          <li><code>f.readline()</code>: Reads <strong>one line</strong> including trailing `\\n` (`''` at EOF).</li>
          <li><code>f.readlines()</code>: Returns a <strong>`list` of lines</strong> (`\\n` kept on each line!).</li>
          <li><code>f.write(s)</code> vs <code>f.writelines(L)</code>: Writes `str` vs iterable of `str` (no auto `\\n` added!).</li>
          <li><code>f.tell()</code>: Returns current byte offset (`int`).</li>
          <li><code>f.seek(offset, whence=0)</code>: `0`=Start (default), `1`=Current, `2`=EOF <em>(1 &amp; 2 work with non-zero offsets ONLY in binary mode!)</em>.</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. Binary (`pickle`) &amp; CSV (`csv`) Patterns</h2>
        <pre class="code">import pickle
with open("rec.dat", "wb") as f:
    pickle.dump({"roll": 101, "marks": 92}, f)

with open("rec.dat", "rb") as f:
    try:
        while True: print(pickle.load(f))
    except EOFError: pass   # Clean binary EOF exit!

import csv
with open("stu.csv", "w", newline="") as f:
    csv.writer(f).writerow(["Roll", "Name"])
with open("stu.csv", "r") as f:
    for row in csv.reader(f): print(row) # list[str]</pre>
      </div>
    </div>"""
    p = build_cheat_pdf(
        os.path.join(d3, f"{s3}_Cheat.pdf"), s3,
        "Computational Thinking & Programming – 2",
        "Cheat Sheet: Functions, LEGB Scope, Text Modes Matrix, Seek/Tell, Pickle & CSV Files",
        c3_html,
        [
            ("What does csv.reader() yield for each row?", "A Python list of strings (even numbers arrive as strings!)"),
            ("Why pass newline='' when opening CSV for writing?", "Prevents blank empty rows between records on Windows!"),
            ("Exception raised when pickle.load() hits EOF?", "EOFError (handle inside try-except while True loop)!"),
            ("Text file seek(5, 1) in Python 3?", "Raises io.UnsupportedOperation (non-zero whence 1/2 requires 'rb')!"),
            ("Difference between w+ and r+ mode?", "w+ erases existing file & creates if absent; r+ keeps data & errors if absent"),
            ("If global x=10 and def f(): print(x); x=5?", "Raises UnboundLocalError because assignment x=5 makes x local!"),
        ],
    )
    print("Built:", p)

    # =========================================================================
    # 4. Data_Handling_using_Pandas
    # =========================================================================
    s4 = "Data_Handling_using_Pandas"
    d4 = os.path.join(BASE_OUT, s4)
    p = build_marks_analysis_pdf(
        os.path.join(d4, f"{s4}_MarksAnalysis.pdf"),
        s4,
        "Data Handling using Pandas & Matplotlib",
        "Syllabus Scope: Series & DataFrames, Slicing/loc/iloc, Boolean Indexing, Row/Col CRUD, CSV I/O & Matplotlib Plots",
        (4, 6, 7, 7),
        "Steadily rising weightage from 4 Qs (TRE 1.0) → 7 Qs (TRE 3.0 & expected TRE 4.0)! BPSC focuses sharply on `loc` (label-inclusive stop) vs `iloc` (position-exclusive stop), Series alignment yielding `NaN`, Boolean masking syntax `(df['A']>5) & (df['B']<10)`, and Matplotlib plot parameters.",
        [
            ("DataFrame Operations & Indexing", 2, 2, 3, 3, "High", "loc vs iloc, Boolean indexing, add/delete/rename rows & cols, drop(axis)"),
            ("Pandas Series & Vectorized Math", 1, 2, 2, 2, "High", "Create from ndarray/dict/scalar, index alignment NaN, head/tail"),
            ("CSV Import/Export & Attributes", 0, 1, 1, 1, "Medium", "read_csv(sep, header, names), to_csv(index=False), shape/size/axes"),
            ("Matplotlib Plotting & Customization", 1, 1, 1, 1, "Medium", "plot(), bar(), hist(bins), xlabel/ylabel/title/legend/savefig"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "4 Qs — Basic questions asking full form/creator of Pandas and `head()` default row count (5)."),
            ("TRE 2.0 (Dec 2023)", "6 Qs — Added Series dict indexing, `loc` vs `iloc` slice end difference, and `df.drop(axis=1)`."),
            ("TRE 3.0 (Jul 2024)", "7 Qs — Tested PG-level `NaN` propagation on mismatched Series indices, `read_csv(skiprows=...)`, and `hist()` vs `bar()` differences."),
        ],
        [
            "Guaranteed Exam Trap: `df.loc[1:3]` INCLUDES row label `3`, whereas `df.iloc[1:3]` EXCLUDES position `3` (returns 1 & 2)!",
            "`s1 + s2` aligns by index labels — unmatched labels produce `NaN` (unless `.add(s2, fill_value=0)` is used).",
            "In DataFrame Boolean filtering, NEVER write `and`/`or` — MUST use bitwise `&`, `|`, `~` with parentheses around each condition!",
        ],
        [
            "Master `loc` vs `iloc`, `drop(axis=0/1)`, `rename(columns=...)`, and `shape` vs `size` vs `ndim`.",
            "Remember `Series` is 1D (value-mutable, size-immutable) while `DataFrame` is 2D (both value & size mutable!).",
            "Practice differentiating `plt.bar()` (categorical comparisons) vs `plt.hist()` (continuous frequency bins).",
        ],
    )
    print("Built:", p)

    c4_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Pandas Series (1D Labeled Array)</h2>
        <ul class="pts">
          <li><strong>Properties:</strong> 1D, homogeneous dtype, <strong>value-mutable</strong>, size-immutable.</li>
          <li><strong>Creation:</strong>
            <ul>
              <li>From Scalar: `pd.Series(5, index=['a','b'])` → broadcasts `5` to all!</li>
              <li>From Dict: Keys become index automatically (`s = pd.Series({'x':10,'y':20})`).</li>
              <li>From ndarray: `pd.Series(np.array([10,20]), index=[1,2])`.</li>
            </ul>
          </li>
          <li><strong>Key Attributes:</strong> `.index`, `.values`, `.dtype`, `.shape`, `.size`, `.nbytes`, `.hasnans`, `.empty`.</li>
          <li><strong>Alignment Math:</strong> `s1 + s2` matches index labels; non-overlapping labels yield **`NaN`** (float)!</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. DataFrame Structure &amp; Crucial `loc` vs `iloc`</h2>
        <ul class="pts">
          <li><strong>Properties:</strong> 2D tabular, heterogeneous column dtypes, <strong>size &amp; value mutable</strong>.</li>
          <li><strong>Head / Tail Defaults:</strong> `df.head()` shows first **5** rows; `df.tail(n)` shows last `n` rows.</li>
        </ul>
        <table class="cheat-tbl">
          <tr><th>Feature</th><th><code>df.loc[row, col]</code> (Label)</th><th><code>df.iloc[row, col]</code> (Integer Pos)</th></tr>
          <tr><td>Selector Type</td><td>Explicit Index Labels</td><td>0-based Integer Indices</td></tr>
          <tr><td><strong>Slice Stop End</strong></td><td><strong>INCLUSIVE (`'a':'c'` includes `'c'`)</strong></td><td><strong>EXCLUSIVE (`0:3` → `0, 1, 2`)</strong></td></tr>
          <tr><td>Boolean Mask</td><td>Allowed (`df.loc[df['Age']>18]`)</td><td>Only boolean ndarray (`.values`)</td></tr>
        </table>
        <div class="trap-box"><strong>Boolean Indexing Rule:</strong> Wrap every condition: <code>df[(df['Marks'] >= 80) &amp; (df['Dept'] == 'CS')]</code>!</div>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Row/Column CRUD &amp; CSV Import/Export</h2>
        <ul class="pts">
          <li><strong>Add Column:</strong> `df['Total'] = df['M1'] + df['M2']` (assign new col key).</li>
          <li><strong>Delete Row/Col:</strong> `df.drop('row_lbl', axis=0)` | `df.drop(['col'], axis=1)` or `del df['col']` (mutates inplace!).</li>
          <li><strong>Rename:</strong> `df.rename(columns={'Old': 'New'}, inplace=True)`.</li>
          <li><strong>CSV Import:</strong> `pd.read_csv("f.csv", sep=",", skiprows=1, header=0, names=[...])`.</li>
          <li><strong>CSV Export:</strong> `df.to_csv("out.csv", index=False)` (suppresses extra 0,1,2 index column!).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. Matplotlib Visualization Essentials</h2>
        <table class="cheat-tbl">
          <tr><th>Plot Type &amp; Call</th><th>Best Used For</th><th>Must-Know Customizations</th></tr>
          <tr><td><code>plt.plot(x, y, marker='o')</code></td><td>Time trends &amp; continuous curves</td><td>`linestyle='--'`, `color='g'`, `linewidth=2`</td></tr>
          <tr><td><code>plt.bar(cats, vals)</code></td><td>Categorical bar comparison (`barh` = horizontal)</td><td>`width=0.5`, `color=['r','b']`</td></tr>
          <tr><td><code>plt.hist(data, bins=10)</code></td><td>Frequency distribution of continuous values</td><td>`bins` controls intervals, `edgecolor='k'`</td></tr>
        </table>
        <pre class="code">import matplotlib.pyplot as plt
plt.plot([1,2,3], [10,25,18], label="Sales")
plt.title("Monthly Trend"); plt.xlabel("Month")
plt.ylabel("Units"); plt.legend(); plt.grid(True)
plt.savefig("chart.png"); plt.show()</pre>
      </div>
    </div>"""
    p = build_cheat_pdf(
        os.path.join(d4, f"{s4}_Cheat.pdf"), s4,
        "Data Handling using Pandas & Matplotlib",
        "Cheat Sheet: Series Alignment, loc vs iloc, Boolean Masking, CSV Options & Plot Customization",
        c4_html,
        [
            ("df.loc[1:3] vs df.iloc[1:3] row count?", "loc[1:3] returns 3 rows (1,2,3); iloc[1:3] returns 2 rows (1,2)!"),
            ("Default value of axis in df.drop()?", "axis=0 (rows); must set axis=1 or columns=[...] for columns!"),
            ("Difference between df.shape and df.size?", "shape = (rows, cols) tuple; size = rows × cols total cells!"),
            ("How to save CSV without Pandas row index 0,1,2?", "df.to_csv('file.csv', index=False)"),
            ("What does hist() draw that bar() does not?", "Frequency distribution grouped into continuous numeric bins!"),
            ("How to select rows where Marks != NaN?", "df[df['Marks'].notna()] or df.dropna(subset=['Marks'])"),
        ],
    )
    print("Built:", p)


if __name__ == "__main__":
    run_part1()

