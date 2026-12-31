"""
Build: f:\\PDF Maker\\BPSC TRE 4.0\\SCERT\\SCERT_11th.pdf
Complete BSEB / SCERT Bihar Class 11 Computer Science Notes (Units 1-4:
Computer Fundamentals, OS, Problem Solving, OOP Intro, Full C++ Core, Number Systems & Gates).
Simple English, highlighted key terms (.kw), daily-life examples (.ex-box), MIMP/IMP badges,
Cambria typography, SVG diagrams, clickable Page-1 TOC, and Rajkumar Sharma footer.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncert_pdf_engine import ROOT, codeblk, kw, render_notes_pdf
from ncert_svgs import (
    svg_11_computer_block,
    svg_11_flowchart_symbols,
    svg_11_logic_gates,
)
from scert_svgs import svg_scert11_cpp_exec, svg_scert11_loops

SCERT_DIR = os.path.join(ROOT, "BPSC TRE 4.0", "SCERT")


def build_scert11_notes() -> None:
    chapters = [
        # ---------------- CH 01 ----------------
        {
            "cid": 1,
            "title": "Evolution & Functional Components of Computers",
            "ncert_code": "SCERT XI Unit 1 (06 Marks)",
            "subtitle": "Generations (1st–5th), CPU (ALU/CU), Primary/Cache/Secondary Memory & I/O",
            "summary_topics": "Abacus to 5th Gen, IPO Cycle, ALU/CU/Registers, RAM vs ROM, Memory Units",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "1.1 Evolution & Five Generations of Computers",
                    "priority": "IMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Early Calculating Aids:</b> {kw('Abacus')} &rarr; " + kw("Napier's Bones") + f" &rarr; {kw('Pascaline')} (Blaise Pascal, 1642) &rarr; {kw('Analytical Engine')} (Charles Babbage — Father of Computer) &rarr; {kw('ENIAC / EDVAC')} (stored program by John von Neumann).</li>"
                        "</ul>"
                        "<table>"
                        "<tr><th>Generation</th><th>Core Switching Hardware</th><th>Language &amp; Feature</th><th>Example Systems</th></tr>"
                        "<tr><td><b>1st (1940–56)</b></td><td>Vacuum Tubes</td><td>Machine code (`0/1`), bulky, hot</td><td>ENIAC, UNIVAC-I, EDVAC</td></tr>"
                        "<tr><td><b>2nd (1956–63)</b></td><td>Transistors</td><td>Assembly, FORTRAN, COBOL</td><td>IBM 1401, IBM 7094</td></tr>"
                        "<tr><td><b>3rd (1964–71)</b></td><td>Integrated Circuits (ICs)</td><td>High-level C/Pascal, OS introduced</td><td>IBM 360, PDP-8</td></tr>"
                        "<tr><td><b>4th (1971–Present)</b></td><td>VLSI Microprocessors</td><td>GUI, PCs, C++, Internet</td><td>Intel 4004, Core i7/i9</td></tr>"
                        "<tr><td><b>5th (AI Era)</b></td><td>ULSI &amp; Parallel AI Chips</td><td>Artificial Intelligence, Robotics, NLP</td><td>Quantum/AI Clusters</td></tr>"
                        "</table>"
                    ),
                },
                {
                    "name": "1.2 Functional Units, CPU & Memory Hierarchy",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>Every computer follows the {kw('IPO Cycle')} (Input &rarr; Process &rarr; Output) coordinated over the System Bus (Data, Address, Control lines).</div>"
                        "<ul class='pts'>"
                        f"<li><b>{kw('ALU (Arithmetic Logic Unit)')}:</b> Executes arithmetic (`+ - * /`) and relational/logical comparisons (`< > ==`).</li>"
                        f"<li><b>{kw('CU (Control Unit)')}:</b> Fetches instructions, decodes opcodes, and sends timing control signals — acts as a traffic police officer.</li>"
                        f"<li><b>{kw('Primary Memory')}:</b> {kw('RAM')} (volatile active workspace — cleared on power-off) vs {kw('ROM')} (non-volatile permanent BIOS boot chip).</li>"
                        f"<li><b>{kw('Cache Memory')}:</b> Ultra-fast SRAM between CPU and RAM storing frequent instructions. Memory scale: 1 Byte = 8 bits, 1 KB = 1024 B, 1 MB = 1024 KB, 1 GB = 1024 MB, 1 TB = 1024 GB.</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> Your <b>school bag</b> is Secondary SSD/HDD (permanent storage), your <b>classroom desk</b> is RAM (active books during lecture), and your <b>hand</b> holding a pen is CPU Register!</div>"
                    ),
                    "svg": svg_11_computer_block(),
                },
            ],
        },
        # ---------------- CH 02 ----------------
        {
            "cid": 2,
            "title": "Booting, Operating Systems & Software Concepts",
            "ncert_code": "SCERT XI Unit 1 (OS & Software)",
            "subtitle": "Cold vs Warm Booting, OS Functions, Directory Paths & Compilers vs Interpreters",
            "summary_topics": "Cold/Warm Boot, POST/BIOS, Process/Memory/File/Device Mgmt, Translator Types",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "2.1 Booting Process & Operating System Functions",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Booting')}:</b> Starting the computer by running BIOS {kw('POST')} (Power-On Self Test) from ROM and loading the Operating System kernel into RAM.</li>"
                        f"<li><b>{kw('Cold Booting vs Warm Booting')}:</b> Cold Booting powers ON from completely turned-off state; Warm Booting restarts an already-running system (`Ctrl+Alt+Del` or Restart menu) without cutting full hardware power!</li>"
                        f"<li><b>4 Core Functions of an Operating System (OS):</b> (1) {kw('Process Management')} (CPU scheduling &amp; multitasking), (2) {kw('Memory Management')} (RAM allocation/deallocation), (3) {kw('File Management')} (hierarchical folders, pathnames like `C:\\Docs\\prog.cpp`, create/rename/delete), (4) {kw('Device Management')} (drivers for printer/USB).</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> Waking up in the morning from deep sleep is <b>Cold Boot</b>; splashing water on your face between classes without sleeping again is <b>Warm Boot</b>.</div>"
                    ),
                },
                {
                    "name": "2.2 Software Categories & Language Translators",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Translator / Software</th><th>Function &amp; Input/Output</th><th>Key SCERT Exam Distinction</th></tr>"
                        "<tr><td><b>Assembler</b></td><td>Translates Assembly mnemonics (`ADD, MOV`) &rarr; Machine code</td><td>1-to-1 hardware instruction mapping</td></tr>"
                        "<tr><td><b>Compiler</b></td><td>Translates ENTIRE C/C++ source program at once &rarr; Object/EXE</td><td>Lists all syntax errors together; fast runtime</td></tr>"
                        "<tr><td><b>Interpreter</b></td><td>Translates &amp; runs source code line-by-line (Python/BASIC)</td><td>Stops on 1st error line; zero separate `.exe` saved</td></tr>"
                        "<tr><td><b>Utility &amp; Application</b></td><td>Utilities maintain system (Antivirus, Backup); Apps solve user tasks</td><td>OS &amp; Drivers = System Software; MS Word = Application</td></tr>"
                        "</table>"
                    ),
                },
            ],
        },
        # ---------------- CH 03 ----------------
        {
            "cid": 3,
            "title": "Problem Solving, Algorithms, Flowcharts & Errors",
            "ncert_code": "SCERT XI Unit 2 (10 Marks)",
            "subtitle": "Modular Programming, Algorithms, Flowchart Symbols, Pseudocode & Debugging",
            "summary_topics": "Algorithms, Flowcharts, Pseudocode, Syntax/Logical/Runtime Errors, Testing",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "3.1 Algorithms, Flowcharts & Pseudocode",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Algorithm')}:</b> Finite, step-by-step unambiguous English instructions to solve a task cleanly. Must stop in finite steps.</li>"
                        f"<li><b>{kw('Flowchart')}:</b> Visual diagram using standardized shapes connected by directional flow arrows (Oval = Start/Stop, Parallelogram = Input/Output, Rectangle = Process, Diamond = Decision).</li>"
                        f"<li><b>{kw('Pseudocode')}:</b> Syntax-free structured English outline (`INPUT`, `IF...THEN...ELSE`, `WHILE`) used before coding in C++.</li>"
                        f"<li><b>{kw('Modular Programming')}:</b> Splitting a large program into small testable functions (`top-down design`) for clarity and reuse.</li>"
                        "</ul>"
                    ),
                    "svg": svg_11_flowchart_symbols(),
                },
                {
                    "name": "3.2 Types of Programming Errors & Debugging",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Error Type</th><th>When Detected?</th><th>Exact C++ Example &amp; Fix</th></tr>"
                        "<tr><td><b>Syntax Error</b></td><td>At compile time (before running)</td><td>Missing semicolon `;` or misspelled `cot <<`</td></tr>"
                        "<tr><td><b>Logical Error</b></td><td>Program runs cleanly, wrong output!</td><td>Writing `avg = a + b / 2;` instead of `(a + b) / 2;`</td></tr>"
                        "<tr><td><b>Runtime Error</b></td><td>Program crashes mid-execution</td><td>Dividing by zero (`10 / n` when `n = 0`)</td></tr>"
                        "<tr><td><b>Semantic Error</b></td><td>Meaningless / invalid assignment</td><td>Writing `a + b = c;` instead of `c = a + b;`</td></tr>"
                        "</table>"
                    ),
                },
            ],
        },
        # ---------------- CH 04 ----------------
        {
            "cid": 4,
            "title": "Introduction to Object-Oriented Programming (OOP)",
            "ncert_code": "SCERT XI Unit 2 (OOP Concepts)",
            "subtitle": "Procedural vs OOP, Class, Object, Encapsulation, Abstraction, Inheritance & Polymorphism",
            "summary_topics": "Procedural vs OOP, Data Hiding, Encapsulation, Abstraction, Inheritance, Polymorphism",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "4.1 Procedural vs OOP Paradigm & Core Pillars",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Procedural Programming (C):</b> Top-down focus on functions; global data travels openly and lacks protection.</li>"
                        f"<li><b>{kw('Object-Oriented Programming (C++)')}:</b> Bottom-up focus on objects uniting data and functions together securely!</li>"
                        f"<li><b>{kw('Class & Object')}:</b> A Class is a blueprint (`Student`), while an Object is a real runtime instance (`s1, s2`).</li>"
                        f"<li><b>{kw('Encapsulation & Data Hiding')}:</b> Wrapping variables and member functions inside one class (`private` hides sensitive data).</li>"
                        f"<li><b>{kw('Abstraction')}:</b> Showing essential features while hiding background complexity (ATM buttons hide bank database code).</li>"
                        f"<li><b>{kw('Inheritance & Polymorphism')}:</b> Reusing parent class properties in child classes (`Inheritance`), and one name performing multiple behaviors (`Polymorphism` — e.g., function overloading).</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> A car's <b>Engineering Blueprint</b> is a Class; actual cars on the road are Objects; pressing the brake pedal without seeing hydraulic pipes is <b>Abstraction</b>!</div>"
                    ),
                },
            ],
        },
        # ---------------- CH 05 ----------------
        {
            "cid": 5,
            "title": "Getting Started with C++: Tokens, Types & I/O",
            "ncert_code": "SCERT XI Unit 3 (C++ Foundation)",
            "subtitle": "Bjarne Stroustrup, Tokens, Data Types, Modifiers, cin/cout, Scope & :: Operator",
            "summary_topics": "C++ Structure, Tokens, int/float/double/char, const, Insertion << / Extraction >>",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "5.1 C++ Program Structure & Compilation Flow",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li>Developed by {kw('Bjarne Stroustrup')} (1979–83, Bell Labs) as 'C with Classes'.</li>"
                        "<li><b>5 Token Types:</b> Keywords (`int, class, return`), Identifiers (must start with letter or `_`), Literals/Constants (`'A', 42`), Operators (`+, <<, ::`), Punctuators (`; { }`).</li>"
                        f"<li><b>I/O Streams (`<iostream>`):</b> `cout <<` uses {kw('Insertion (Put-to) Operator')}; `cin >>` uses {kw('Extraction (Get-from) Operator')}. `endl` inserts a newline and flushes buffer.</li>"
                        "</ul>"
                        + codeblk("#include <iostream>\nusing namespace std;\nint main() {\n    const float PI = 3.14f;  // Read-only constant\n    int r; cin >> r;\n    cout << \"Area = \" << PI * r * r << endl;\n    return 0;\n}", "Area = 78.5 (for r = 5)", lang="C++")
                    ),
                    "svg": svg_scert11_cpp_exec(),
                },
                {
                    "name": "5.2 Fundamental Data Types, Sizes & Scope Resolution (::)",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Data Type</th><th>Typical Size (32/64-bit)</th><th>Range / Precision</th><th>Exam Key Note</th></tr>"
                        "<tr><td><code>char</code></td><td>1 Byte (8 bits)</td><td>-128 to +127 (ASCII)</td><td>Enclosed in single quotes `'A'`</td></tr>"
                        "<tr><td><code>int</code></td><td>4 Bytes (2 in Turbo C++)</td><td>-2<sup>31</sup> to 2<sup>31</sup>-1</td><td>`unsigned` doubles positive max</td></tr>"
                        "<tr><td><code>float / double</code></td><td>4 Bytes / 8 Bytes</td><td>7 digits / 15 decimal digits</td><td>Default decimal literal is `double`</td></tr>"
                        "<tr><td><code>void / bool</code></td><td>0 Bytes / 1 Byte</td><td>Empty type / `true` or `false`</td><td>`void` functions return nothing</td></tr>"
                        "</table>"
                        "<ul class='pts'>"
                        f"<li><b>{kw('Scope Resolution Operator (::)')}:</b> Accesses a global variable hidden by a same-named local variable (`cout << ::x;`) or defines class functions outside class!</li>"
                        "</ul>"
                    ),
                },
            ],
        },
        # ---------------- CH 06 ----------------
        {
            "cid": 6,
            "title": "Operators, Expressions & Type Conversion in C++",
            "ncert_code": "SCERT XI Unit 3 (44 Marks Core)",
            "subtitle": "Arithmetic, ++/--, Relational, Logical, Ternary (?:), Bitwise & Type Casting",
            "summary_topics": "Prefix vs Postfix ++, Integer Division, ?: Ternary, Bitwise & | ^ << >>, Casting",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "6.1 Increment/Decrement (++ / --), Ternary & Bitwise Operators",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Prefix (++x) vs Postfix (x++)')}:</b> Prefix changes `x` FIRST then uses new value; Postfix uses OLD value FIRST then increments! Example: `int x=5; y = x++ + ++x;` &rarr; `5 + 7 = 12`.</li>"
                        f"<li><b>Integer Division Trap:</b> In C++, `5 / 2` gives integer `2` (fractional `.5` truncated!); use `5.0 / 2` or `(float)5 / 2` for `2.5`!</li>"
                        f"<li><b>{kw('Ternary / Conditional Operator (? :)')}:</b> Only 3-operand operator (`max = (a > b) ? a : b;`).</li>"
                        f"<li><b>{kw('Bitwise Operators')}:</b> `&` (AND), `|` (OR), `^` (XOR), `~` (1's complement), `<<` (Left shift = multiply by 2<sup>k</sup>), `>>` (Right shift = divide by 2<sup>k</sup>).</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "6.2 Operator Precedence & Implicit vs Explicit Type Conversion",
                    "priority": "IMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Implicit Conversion (Type Promotion)')}:</b> Compiler automatically promotes smaller types to largest operand type in mixed expressions: `char → int → long → float → double`.</li>"
                        f"<li><b>{kw('Explicit Casting')}:</b> Programmer forces conversion (`(float)a / b` or `static_cast<float>(a) / b`).</li>"
                        f"<li><b>Precedence Highlights (High → Low):</b> `::` → `() []` → `++ -- ! ~ (unary)` → `* / %` → `+ -` → `<< >>` → `< <= > >=` → `== !=` → `&&` → `||` → `?:` → `=` → `,` (Comma lowest!).</li>"
                        "</ul>"
                    ),
                },
            ],
        },
        # ---------------- CH 07 ----------------
        {
            "cid": 7,
            "title": "Flow of Control: Selection, Loops & Jump Statements",
            "ncert_code": "SCERT XI Unit 3 (Control Flow)",
            "subtitle": "if-else, switch-case Fall-Through, for / while vs do-while & break / continue / goto",
            "summary_topics": "if-else Ladder, switch-case Trap, Entry vs Exit Loops, break/continue/goto",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "7.1 Conditional Branching: if-else & switch-case",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('switch(expr)')}:</b> Expression MUST evaluate strictly to an <b>integer or `char`</b> (floating-point `float`/`double` and strings are INVALID in C++ `switch`!).</li>"
                        f"<li><b>{kw('Fall-Through Trap')}:</b> Forgetting `break;` inside a `case` causes execution to fall straight into the next `case` blindly!</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "7.2 Entry-Controlled (for/while) vs Exit-Controlled (do-while) Loops",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Feature</th><th><code>while</code> / <code>for</code> Loop</th><th><code>do ... while</code> Loop</th></tr>"
                        "<tr><td><b>Control Type</b></td><td><b>Entry-Controlled</b> (tests condition BEFORE entry)</td><td><b>Exit-Controlled</b> (tests condition AFTER body)</td></tr>"
                        "<tr><td><b>Min Executions</b></td><td><b>0 times</b> if condition starts False</td><td><b>Guaranteed at least 1 time</b> even if False!</td></tr>"
                        "<tr><td><b>Semicolon Rule</b></td><td>NO semicolon after `while(cond)` header</td><td>MUST end with semicolon: `while(cond);`</td></tr>"
                        "</table>"
                        "<ul class='pts'>"
                        f"<li><b>Jump Statements:</b> {kw('break')} exits innermost loop/`switch`; {kw('continue')} jumps directly to next iteration; {kw('goto')} jumps unconditionally to a named label.</li>"
                        "</ul>"
                        + "<div class='ex-box'><b>Daily-Life Example:</b> Checking a movie ticket at the hall door before sitting is a <b>while loop</b>; eating the first spoonful to taste if soup is hot is a <b>do-while loop</b>!</div>"
                    ),
                    "svg": svg_scert11_loops(),
                },
            ],
        },
        # ---------------- CH 08 ----------------
        {
            "cid": 8,
            "title": "Functions, Recursion & Reference Passing in C++",
            "ncert_code": "SCERT XI Unit 3 (Modular C++)",
            "subtitle": "Function Prototypes, Call by Value vs Reference (&), Default Args & Library Headers",
            "summary_topics": "Prototype, Pass-by-Value vs Reference (&), Default Args, inline, cmath/cctype",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "8.1 Call by Value vs Call by Reference & Default Arguments",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Feature</th><th>Call by Value (<code>void f(int x)</code>)</th><th>Call by Reference (<code>void f(int &amp;x)</code>)</th></tr>"
                        "<tr><td><b>What Is Passed?</b></td><td>Separate duplicate copy of actual argument</td><td>Alias reference (`&`) sharing exact caller memory!</td></tr>"
                        "<tr><td><b>Caller Variable Modified?</b></td><td><b>NO</b> (original stays safe)</td><td><b>YES</b> (swaps/updates reflect directly in caller!)</td></tr>"
                        "</table>"
                        "<ul class='pts'>"
                        f"<li><b>{kw('Function Prototype')}:</b> Declares return type, name &amp; parameter types before `main()` so C++ type-checks calls cleanly.</li>"
                        f"<li><b>{kw('Default Arguments Rule')}:</b> Assigned right-to-left ONLY (`int sum(int a, int b=5)` valid; `int sum(int a=5, int b)` is a compile error!).</li>"
                        f"<li><b>{kw('Inline Function')}:</b> Replaces call overhead with code body directly at call site for tiny fast functions (`inline int sq(int x)`).</li>"
                        "</ul>"
                        + codeblk("void swapRef(int &a, int &b) { int t = a; a = b; b = t; }\n// Calling swapRef(x, y) swaps actual x and y in caller!", "Swaps x and y in-place via reference alias &", lang="C++")
                    ),
                },
                {
                    "name": "8.2 Standard C++ Library Header Functions (SCERT Must-Know)",
                    "priority": "IMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>`<cmath>`:</b> `sqrt(x)`, `pow(x, y)`, `fabs(x)`, `ceil(x)`, `floor(x)`, `sin(x)`.</li>"
                        f"<li><b>`<cctype>`:</b> `isalpha(c)`, `isdigit(c)`, `isalnum(c)`, `isupper(c)`, `toupper(c)`, `tolower(c)`.</li>"
                        f"<li><b>`<cstdlib>`:</b> `rand()` (random integer), `srand(seed)`, `exit(0)` (terminates program).</li>"
                        "</ul>"
                    ),
                },
            ],
        },
        # ---------------- CH 09 ----------------
        {
            "cid": 9,
            "title": "Arrays (1D & 2D) and C-Style Strings in C++",
            "ncert_code": "SCERT XI Unit 3 (Arrays & Strings)",
            "subtitle": "Contiguous Memory, Bounds, 2D Matrices, Null-Terminated char[] & <cstring>",
            "summary_topics": "0-Based Indexing, Size Bytes, 2D Matrix Storage, '\\0' Sentinel, strlen/strcpy/strcmp",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "9.1 One-Dimensional & Two-Dimensional Arrays in C++",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>An {kw('Array')} is a fixed-size collection of <b>homogeneous (same-type) elements</b> stored in <b>contiguous memory locations</b> indexed from `0` to `N - 1`.</div>"
                        "<ul class='pts'>"
                        f"<li><b>Total Memory Formula:</b> `int a[10];` occupies `10 &times; sizeof(int) = 40 bytes` (if 4-byte int). Last valid index is `N - 1 = 9`.</li>"
                        f"<li><b>2D Matrix `int m[R][C];`:</b> Stored row-by-row ({kw('Row-Major Order')}) in C++ RAM (`R &times; C` total elements). Diagonal elements satisfy `i == j` (main) or `i + j == N - 1` (secondary).</li>"
                        "</ul>"
                        + codeblk("int arr[] = {10, 20, 30};      // Auto-sized 3 ints (12 bytes)\nint m[2][3] = {{1,2,3}, {4,5,6}};", "m[1][2] = 6", lang="C++")
                    ),
                },
                {
                    "name": "9.2 C-Style Null-Terminated Strings & <cstring> Functions",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Null Character (`\\\\0`)')}:</b> Every C-string `char s[] = \"BIHAR\";` automatically ends with invisible sentinel `'\\0'`, requiring `5 + 1 = 6 bytes`!</li>"
                        "<li><b>`cin >> s` vs `cin.getline(s, n)`:</b> `cin >>` stops at first space; `cin.getline()` reads multi-word lines safely with spaces!</li>"
                        "</ul>"
                        "<table>"
                        "<tr><th>&lt;cstring&gt; Function</th><th>Purpose</th><th>Important Exam Output</th></tr>"
                        "<tr><td><code>strlen(s)</code></td><td>Returns character length <b>EXCLUDING `'\\0'`</b></td><td><code>strlen(\"PATNA\") == 5</code> (size is 6 bytes!)</td></tr>"
                        "<tr><td><code>strcpy(dest, src)</code></td><td>Copies <code>src</code> into <code>dest</code> (`s1 = s2` is illegal on arrays!)</td><td>Always ensure `dest` is large enough</td></tr>"
                        "<tr><td><code>strcat(s1, s2)</code></td><td>Appends `s2` cleanly onto end of `s1`</td><td>Overwrites `s1`'s trailing `'\\0'`</td></tr>"
                        "<tr><td><code>strcmp(s1, s2)</code></td><td>Compares ASCII lexicographically</td><td><b><code>0</code> if EQUAL</b>, `<0` if `s1 < s2`, `>0` if `s1 > s2`</td></tr>"
                        "</table>"
                    ),
                },
            ],
        },
        # ---------------- CH 10 ----------------
        {
            "cid": 10,
            "title": "Number Systems, Complements, Encoding & Logic Gates",
            "ncert_code": "SCERT XI Unit 4 (10 Marks)",
            "subtitle": "Bin/Oct/Dec/Hex Conversions, 1's & 2's Complement Arithmetic, ASCII & Logic Gates",
            "summary_topics": "Base Conversions, Binary Add/Sub, 1's/2's Complement, ASCII/Unicode, Logic Gates",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "10.1 Number Conversions & 1's / 2's Complement Arithmetic",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Base Shortcuts:</b> Split Binary in groups of <b>3 bits</b> for Octal (`0–7`) and <b>4 bits</b> for Hexadecimal (`0–9, A–F`).</li>"
                        "<li><b>" + kw("1's Complement") + ":</b> Flip every bit (`0 &harr; 1`). Has TWO zeros (`+0 = 0000`, `-0 = 1111`).</li>"
                        "<li><b>" + kw("2's Complement (Standard CPU Negative Encoding)") + ":</b> Take " + kw("1's Complement + 1") + "! Single unique zero; range for `n`-bit signed = `-2<sup>n-1</sup>` to `+2<sup>n-1</sup> - 1` (8-bit: `-128` to `+127`).</li>"
                        f"<li><b>Binary Addition Rules:</b> `1 + 1 = 10` (Sum 0, Carry 1); `1 + 1 + 1 = 11` (Sum 1, Carry 1).</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Worked Example (`-13` in 8-bit 2's Complement):</b> `+13 = 00001101` &rarr; flip bits (1's comp) = `11110010` &rarr; add `1` = <b>`11110011`</b>!</div>"
                    ),
                },
                {
                    "name": "10.2 Character Encoding & Basic/Universal Logic Gates",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Encoding:</b> {kw('ASCII')} (7-bit 128 chars: `'A'=65`, `'a'=97`, `'0'=48`), {kw('ISCII')} (8-bit Indian scripts), {kw('Unicode')} (universal UTF-8/16/32).</li>"
                        f"<li><b>Logic Gates:</b> Basic (`AND, OR, NOT`), {kw('Universal Gates (NAND, NOR)')} can build ANY Boolean circuit, and `XOR` (`A'B + AB'`) outputs 1 when inputs differ.</li>"
                        "<li><b>" + kw("De Morgan's Laws") + ":</b> `(A + B)' = A' · B'` and `(A · B)' = A' + B'`.</li>"
                        "</ul>"
                    ),
                    "svg": svg_11_logic_gates(),
                },
            ],
        },
    ]

    spec = {
        "out_dir": SCERT_DIR,
        "book_series": "SCERT",
        "pdf_filename": "SCERT_11th.pdf",
        "class_label": "Class XI",
        "banner_top_left": "BPSC TRE 4.0 (PGT CS) & BSEB BIHAR BOARD  •  SCERT CLASS XI COMPLETE NOTES",
        "banner_pill": "10 OFFICIAL SCERT CHAPTERS (UNITS 1–4) • MIMP & IMP MARKED",
        "title": "SCERT Bihar (BSEB) Class 11 Computer Science — Complete Notes",
        "subtitle": "Fundamentals, Operating Systems, Flowcharts, OOP Intro, Full C++ Programming, Arrays, Number Systems & Gates",
        "kpi1": "SCERT BSEB Class XI",
        "kpi4": "C++ Core (44/70 Marks)",
        "header_label": "BPSC TRE 4.0  |  BSEB SCERT Class 11 Computer Science Notes (Units 1–4)",
        "footer_label": "BPSC TRE 4.0 & BSEB Computer Science  |  SCERT Class 11th Notes  |  Rajkumar Sharma",
        "toc_root_title": "SCERT Class 11 Computer Science — Complete Notes",
        "chapters": chapters,
    }
    out_p, pages, toc_n = render_notes_pdf(spec)
    print(f"BUILT: {out_p} | pages={pages} | toc={toc_n}")


if __name__ == "__main__":
    build_scert11_notes()
