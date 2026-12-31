"""
Module Builders (Modules 01 to 14) for BPSC TRE 4.0 Programming (C, C++, Java, Python) & OOP.
Strictly engineered to fit 1 full crisp A4 page per module without overflowing into sparse pages.
Covers 100% of Modules 1-14 in the syllabus JSON + BPSC TRE / STET Unit 9 verified topics
without repeating DSA algorithms already covered in DSA_Notes.pdf.
"""
from __future__ import annotations

import os
from prog_notes_engine import (
    TEMP_DIR,
    codeblk,
    pbadge as pb,
    pcluster,
    syn_badge as sb,
)
from prog_svgs import (
    svg_c_pointers_memory,
    svg_compilation_flowchart,
    svg_cpp_inheritance_vtable,
    svg_exception_and_java_jvm,
    svg_python_memory_and_legb,
)


def build_prog_module_jobs() -> list[tuple[str, str, dict]]:
    jobs: list[tuple[str, str, dict]] = []

    # ── MODULE 01: Introduction to Programming Fundamentals (1 Page) ──────────
    m01_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.1 Language Generations, Paradigms &amp; Compilation Pipeline</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_compilation_flowchart()}</div>
  <table>
    <tr><th>Level / Paradigm</th><th>Core Characteristics &amp; Execution</th><th>Representative Languages</th><th>Priority</th></tr>
    <tr><td><b>Machine &amp; Assembly (Low)</b></td><td>Raw binary `0/1` opcodes or CPU mnemonics (`MOV, ADD`); hardware-tied</td><td>x86 Machine Code, NASM/MASM</td><td>{pb('IMP')}</td></tr>
    <tr><td><b>High-Level &amp; Procedural</b></td><td>Human-readable top-down modules &amp; shared state; portable via compiler</td><td><b>C</b>, Pascal, Fortran</td><td>{pcluster()}</td></tr>
    <tr><td><b>Structured vs Object-Oriented</b></td><td><b>Structured:</b> Sequence/Selection/Iteration (no `goto`) · <b>OOP:</b> Classes+Objects</td><td>C (Struct) vs <b>C++, Java, Python</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>Functional &amp; Event-Driven</b></td><td>Pure immutable math expressions (`map/lambda`) vs UI click/timer event loops</td><td>Haskell, Python `lambda`; JS, GUI</td><td>{pb('IMP')}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>1.2 Compiler vs Interpreter vs Assembler &amp; IDE/Build Stages</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Translators &amp; Linking/Loading</h3>
      <ul class="pts">
        <li><b>Compiler (`gcc, g++`):</b> Scans whole source, reports ALL syntax errors together, emits fast `.obj` -&gt; <b>Linker</b> merges libraries into `.exe` -&gt; <b>Loader</b> loads into RAM.</li>
        <li><b>Interpreter (`CPython`):</b> Translates &amp; runs line-by-line; stops on first error; slower loops, great debugging.</li>
        <li><b>Assembler:</b> Translates mnemonics 1-to-1 to binary.</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>IDE Stages &amp; Characteristics of Good Code</h3>
      <ul class="pts">
        <li><b>IDE (`VS Code, Eclipse, PyCharm`):</b> Combines syntax editor, compiler/interpreter &amp; step debugger.</li>
        <li><b>Development Stages:</b> Edit Source -&gt; Compile/Link -&gt; Execute -&gt; Test &amp; Debug.</li>
        <li><b>Good Program Traits:</b> Correctness, Readability (clean naming/indentation), Efficiency, Portability &amp; Maintainability.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("01. Intro to Programming", "M01_Intro", {
        "out_pdf": os.path.join(TEMP_DIR, "m01.pdf"), "module_label": "MODULE 01 • PROGRAMMING FUNDAMENTALS",
        "doc_title": "Module 01: Language Paradigms, Translators, Linking & IDE Stages",
        "subtitle": "Machine/Assembly/High-Level, Procedural/OOP/Functional, Compiler vs Interpreter & Linker/Loader",
        "pill": "FOUNDATIONS • SYL", "ch_tag": "CH 01", "ch_prio": "MIMP", "body_html": m01_html,
    }))

    # ── MODULE 02: Problem Solving & Program Development (1 Page) ──────────────
    m02_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.1 Problem Analysis, Design Approaches &amp; Algorithm vs Flowchart</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Design / Tool Concept</th><th>Key Rule &amp; Definition</th><th>Exam Distinction</th><th>Priority</th></tr>
    <tr><td><b>Top-Down vs Bottom-Up</b></td><td><b>Top-Down:</b> Split main problem into sub-functions (`C`) · <b>Bottom-Up:</b> Build classes first (`OOP`)</td><td>Stepwise Refinement refines top-down steps incrementally</td><td>{pcluster()}</td></tr>
    <tr><td><b>Algorithm</b></td><td>Finite, unambiguous step-by-step recipe with `0+` Inputs &amp; `&gt;=1` Output</td><td>Must be deterministic, finite &amp; effective</td><td>{pcluster()}</td></tr>
    <tr><td><b>Pseudocode vs Flowchart</b></td><td><b>Pseudocode:</b> Syntax-free structured English · <b>Flowchart:</b> Visual symbol diagram</td><td>Oval (`Start/End`), Parallelogram (`I/O`), Rect (`Proc`), Diamond (`Decision`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Iterative vs Recursive</b></td><td><b>Loop:</b> `O(1)` fast state · <b>Recursion:</b> Function calls self cleanly toward Base Case</td><td>Missing Base Case overflows Call Stack (`StackOverflow`)!</td><td>{pb('MIMP')}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>2.2 Dry Run Tracing, Testing, Debugging &amp; Program Errors</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-amber" style="margin-bottom:0">
      <h3>Three Types of Program Errors</h3>
      <ul class="pts">
        <li><b>Syntax Error:</b> Grammar violation (`missing ;`, bad indent) caught BEFORE run.</li>
        <li><b>Runtime Error:</b> Legal syntax fails live (`divide by 0`, `NULL deref`, `IndexError`).</li>
        <li><b>Logical Error (`Hardest`):</b> Runs cleanly without crashes yet prints WRONG output (`+` instead of `*`, off-by-one `&lt;=` vs `&lt;`)!</li>
      </ul>
    </div>
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Dry Run Example (`Factorial N=3`)</h3>
      <pre class="code-blk">Step  i    fact   Condition (i &lt;= 3)
Init  1     1      True  -&gt; fact = 1*1 = 1
L2    2     2      True  -&gt; fact = 1*2 = 2
L3    3     6      True  -&gt; fact = 2*3 = 6
Exit  4     6      False -&gt; Print 6</pre>
    </div>
  </div>
  <div class="tip-box"><b>Modular Design &amp; Debugging:</b> Break large software into single-purpose functions; verify edge cases (`0, negative, empty`) with Dry Run tables &amp; breakpoints.</div>
</div>"""
    jobs.append(("02. Problem Solving & Errors", "M02_ProbSolv", {
        "out_pdf": os.path.join(TEMP_DIR, "m02.pdf"), "module_label": "MODULE 02 • PROBLEM SOLVING & DEBUGGING",
        "doc_title": "Module 02: Top-Down Design, Flowcharts, Dry Run & Error Types",
        "subtitle": "Stepwise Refinement, Algorithm vs Pseudocode, Modular Design, Syntax/Runtime/Logical Errors",
        "pill": "FLOWCHARTS • ERRORS", "ch_tag": "CH 02", "ch_prio": "MIMP", "body_html": m02_html,
    }))

    # ── MODULE 03: C Programming Language Fundamentals (1 Page) ────────────────
    m03_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.1 C Program Structure, Tokens, Data Types, Type Casting &amp; I/O</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk('''#include <stdio.h>   // Preprocessor header
int main() {         // Entry point
    int a = 7, b = 2;
    float r = (float)a / b;  // Explicit cast
    printf("%d %.1f\\n", a / b, r);
    return 0;        // Clean OS exit status
}''', "3 3.5", "C")}
    </div>
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Tokens, Types &amp; Format Specifiers</h3>
      <ul class="pts">
        <li><b>Keywords (`32` C89):</b> `int, float, char, double, void, struct, return...`</li>
        <li><b>Identifiers:</b> Letters/digits/`_` only; CANNOT start with digit!</li>
        <li><b>Modifiers:</b> `short, long, signed, unsigned`; **User/Derived:** arrays, pointers, `struct, union, enum`.</li>
        <li><b>Specifiers:</b> `%d` (int), `%f` (float), `%lf` (double scanf!), `%c`, `%s`, `%p` (ptr). Escape: `\\n, \\t, \\\\`.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>3.2 Operators, Precedence, Associativity &amp; Evaluation Rules</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Precedence Tier (High-&gt;Low)</th><th>Operators</th><th>Associativity</th><th>Key Exam Rule / Trap</th></tr>
    <tr><td><b>1. Postfix &amp; Unary</b></td><td>`() [] -&gt;` · `++ -- ! ~ sizeof (type)`</td><td>L-&gt;R / <b>R-&gt;L</b></td><td>`sizeof('A')` = `4` (`int`) in C vs `1` in C++!</td></tr>
    <tr><td><b>2. Arithmetic &amp; Shift</b></td><td>`* / %` &gt; `+ -` &gt; `&lt;&lt; &gt;&gt;`</td><td>L -&gt; R</td><td>`x &lt;&lt; 2` multiplies by `4`; `x &gt;&gt; 1` divides by `2`</td></tr>
    <tr><td><b>3. Relational &amp; Equality</b></td><td>`&lt; &lt;= &gt; &gt;=` &gt; `== !=`</td><td>L -&gt; R</td><td>`a &lt; b &lt; c` parses `(a&lt;b) &lt; c` (yields 0 or 1 &lt; c — NOT math!)</td></tr>
    <tr><td><b>4. Bitwise &amp; Logical</b></td><td>`&amp;` &gt; `^` &gt; `|` &gt; `&amp;&amp;` &gt; `||`</td><td>L -&gt; R</td><td><b>Short-circuit:</b> `0 &amp;&amp; y++` skips `y++`! `5 ^ 5 = 0`!</td></tr>
    <tr><td><b>5. Ternary, Assign &amp; Comma</b></td><td>`?:` &gt; `= += -=` &gt; `,`</td><td><b>R -&gt; L</b> (`,`: L-&gt;R)</td><td>`a = b = 5` assigns right-to-left; comma returns rightmost expr</td></tr>
  </table>
</div>"""
    jobs.append(("03. C Language Fundamentals", "M03_CFund", {
        "out_pdf": os.path.join(TEMP_DIR, "m03.pdf"), "module_label": "MODULE 03 • C FUNDAMENTALS",
        "doc_title": "Module 03: C Structure, Data Types, Casting & Operator Precedence",
        "subtitle": "K&R Basics, Format Specifiers, Implicit/Explicit Cast, Bitwise, Short-Circuit & Associativity",
        "pill": "C BASICS • PRECEDENCE", "ch_tag": "CH 03", "ch_prio": "MIMP", "body_html": m03_html,
    }))

    # ── MODULE 04: Control Flow, Functions, Recursion & Storage Classes (1 Page)
    m04_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.1 Decision Making, Loops (`while` vs `do-while`) &amp; Jump Statements</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk('''int n = 2;
switch (n) {
    case 1: printf("A");
    case 2: printf("B");  // NO break -> falls through!
    case 3: printf("C"); break;
    default: printf("D");
}''', "BC", "C")}
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Loops, `break`, `continue` &amp; `goto`</h3>
      <ul class="pts">
        <li><b>Entry-Controlled (`for, while`):</b> Checks condition FIRST (`0+` runs).</li>
        <li><b>Exit-Controlled (`do-while`):</b> Runs body ONCE before testing (`1+` runs!).</li>
        <li><b>`break` vs `continue`:</b> `break` terminates loop/switch; `continue` skips to next iteration. Avoid `goto` spaghetti jumps!</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>4.2 Functions, Call by Value vs Address, Recursion &amp; Storage Classes</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Storage Class</th><th>Memory Location</th><th>Default Initial</th><th>Scope &amp; Lifetime Exam Rule</th></tr>
    <tr><td><b>`auto`</b> (default local)</td><td>Stack RAM</td><td><b>Garbage</b></td><td>Local block scope; destroyed on function return</td></tr>
    <tr><td><b>`static`</b></td><td>Data / BSS Segment</td><td><b>Zero (`0`)</b></td><td>Local block (or file global); <b>retains value across ALL calls!</b></td></tr>
    <tr><td><b>`extern`</b></td><td>Data / BSS Segment</td><td><b>Zero (`0`)</b></td><td>Global cross-file visibility (`extern int g;` references `file1.c`)</td></tr>
    <tr><td><b>`register`</b></td><td>CPU Register hint</td><td>Garbage</td><td>Fastest loop counters; <b>NO `&amp;x` memory address allowed in C!</b></td></tr>
  </table>
  <div class="grid2" style="margin-bottom:0">
    {codeblk('''void inc(int v, int *p) { v++; (*p)++; }
int main() {
    int a=10, b=10; inc(a, &b);
    printf("%d %d", a, b); // Value vs Address
}''', "10 11", "C")}
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Prototypes, Recursion &amp; CLI Args</h3>
      <ul class="pts">
        <li><b>Direct vs Indirect Recursion:</b> `f()` calls `f()` vs `f()-&gt;g()-&gt;f()`.</li>
        <li><b>`main(int argc, char *argv[])`:</b> `argc` counts args (`argv[0]`=exe name); `&lt;stdarg.h&gt;` handles `va_list` variadics.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("04. C Loops, Functions & Storage", "M04_CCtrl", {
        "out_pdf": os.path.join(TEMP_DIR, "m04.pdf"), "module_label": "MODULE 04 • C CONTROL & FUNCTIONS",
        "doc_title": "Module 04: switch/Loops, Pointers Call-by-Address & Storage Classes",
        "subtitle": "Entry vs Exit Loops, Fall-through, Recursion, auto/static/extern/register & Command-Line Args",
        "pill": "STORAGE CLASSES • C", "ch_tag": "CH 04", "ch_prio": "MIMP", "body_html": m04_html,
    }))

    # ── MODULE 05: Arrays, Strings, Pointers & Heap in C (1 Page) ────────────
    m05_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.1 Pointers, Pointer Arithmetic, Double Pointers &amp; Heap Allocation</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_c_pointers_memory()}</div>
  <div class="grid2">
    <div>
      {codeblk('''#include <stdlib.h>
int a[4] = {10, 20, 30, 40};
int *p = a;  // p points to &a[0]
int *h = (int*)calloc(3, sizeof(int)); // 0,0,0
printf("%d %d %d\\n", *(p+2), p[1], h[0]);
free(h); h = NULL; // Safe: no Dangling ptr!''', "30 20 0", "C")}
    </div>
    <div class="box box-amber" style="margin-bottom:0">
      <h3>Special Pointers &amp; `malloc` vs `calloc`</h3>
      <ul class="pts">
        <li><b>`NULL` (`0`), `void*` (generic — cast before `*`), `Wild` (uninit!), `Dangling` (freed!).</b></li>
        <li><b>Array Decay:</b> `arr[i] == *(arr + i)`; 2D `m[r][c] == *(*(m+r)+c)`.</li>
        <li><b>Function Pointer:</b> `int (*fp)(int, int) = add; fp(2, 3);`.</li>
        <li><b>Common Bugs:</b> Out-of-bounds read, double `free()`, missing `free()` leak.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>5.2 C Character Arrays, Strings (`&lt;string.h&gt;`) &amp; Null Terminator</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>C String Function</th><th>Syntax &amp; Exact Behavior</th><th>Worked Output Example</th></tr>
    <tr><td><b>`strlen(s)`</b></td><td>Counts characters BEFORE `\\0` (excludes null byte!)</td><td>`char s[]="TRE"; strlen(s)=3, sizeof(s)=4`</td></tr>
    <tr><td><b>`strcpy(dst, src)`</b></td><td>Copies `src` (including `\\0`) into `dst` buffer</td><td>Needs `dst` sized `&gt;= strlen(src)+1`!</td></tr>
    <tr><td><b>`strcat(dst, src)`</b></td><td>Appends `src` onto end of `dst` string</td><td>`char d[10]="BP"; strcat(d,"SC") -&gt; "BPSC"`</td></tr>
    <tr><td><b>`strcmp(s1, s2)`</b></td><td>Lexicographic compare (`0` equal, `&lt;0` if `s1&lt;s2`, `&gt;0` if `&gt;`)</td><td>`strcmp("AI","AI")==0; strcmp("a","c")&lt;0`</td></tr>
  </table>
</div>"""
    jobs.append(("05. C Arrays, Strings & Pointers", "M05_CPtrs", {
        "out_pdf": os.path.join(TEMP_DIR, "m05.pdf"), "module_label": "MODULE 05 • ARRAYS, STRINGS & POINTERS",
        "doc_title": "Module 05: C Pointers, Array Decay, Heap (malloc/calloc) & Strings",
        "subtitle": "Address/Dereference, Pointer Math, Null/Void/Wild/Dangling Pointers & <string.h> Functions",
        "pill": "POINTERS • HEAP", "ch_tag": "CH 05", "ch_prio": "MIMP", "body_html": m05_html,
    }))

    # ── MODULE 06: Structures, Unions, Preprocessors & C Files (1 Page) ──────
    m06_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.1 Structures vs Unions, `enum`, `typedef`, Bit Fields &amp; Preprocessors</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk('''#define SQ(x) ((x)*(x)) // Macro safe parens!
struct Emp { int id; char g; };   // Separate RAM
union Tag  { int id; double d; }; // Shared max(4,8)=8B
enum St { LOW=1, MED, HIGH=10 };  // MED=2
int main() {
    struct Emp e = {101, 'A'};
    struct Emp *p = &e;
    printf("%d %d %d", p->id, MED, SQ(3+2));
}''', "101 2 25", "C")}
    </div>
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Struct vs Union, Bit Fields &amp; Directives</h3>
      <ul class="pts">
        <li><b>`struct` vs `union`:</b> Struct allocates sum of all fields; Union overlays ALL fields in ONE block (`size = max member`).</li>
        <li><b>Nested &amp; Array of Structs:</b> Access via `.` or pointer `-&gt;`.</li>
        <li><b>Bit Fields:</b> `unsigned flg : 1;` packs flags tightly into bits.</li>
        <li><b>Preprocessors:</b> `#include`, `#define`, `#undef`, `#ifdef/#endif` expand text cleanly BEFORE compiler runs!</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>6.2 C File Handling (`fopen`, Modes, Random Seek &amp; Binary I/O)</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>C File API / Mode</th><th>Text (`"r","w","a"`) vs Binary (`"rb","wb","ab"`)</th><th>Exam Rule / Cursor Offset</th></tr>
    <tr><td><b>`fopen` / `fclose`</b></td><td>`FILE *fp = fopen("f.txt","w");` (`w` TRUNCATES!; `a` appends)</td><td>Always check `if (fp == NULL)` &amp; call `fclose(fp)`</td></tr>
    <tr><td><b>Char &amp; Text I/O</b></td><td>`fgetc(fp)` / `fputc(c, fp)` · `fprintf` / `fscanf`</td><td>Use `int ch` (NOT `char`) to detect `EOF == -1` cleanly!</td></tr>
    <tr><td><b>Binary Block I/O</b></td><td>`fread(&amp;s, sizeof(s), 1, fp)` / `fwrite(&amp;s, sizeof(s), 1, fp)`</td><td>Preserves exact struct bytes faster without text conversion</td></tr>
    <tr><td><b>Random Access</b></td><td>`fseek(fp, offset, SEEK_SET|CUR|END)` · `ftell(fp)` · `rewind(fp)`</td><td>`ftell` gives current byte offset; `rewind` moves to byte `0`</td></tr>
  </table>
</div>"""
    jobs.append(("06. C Structs, Macros & File I/O", "M06_CStructs", {
        "out_pdf": os.path.join(TEMP_DIR, "m06.pdf"), "module_label": "MODULE 06 • STRUCTS, UNIONS & FILES",
        "doc_title": "Module 06: C Structures, Unions, Preprocessor Macros & File I/O",
        "subtitle": "struct vs union Size, Arrow ->, enum/typedef, #define Macro Traps, fseek/ftell & Binary Files",
        "pill": "STRUCT/UNION • FILES", "ch_tag": "CH 06", "ch_prio": "MIMP", "body_html": m06_html,
    }))

    # ── MODULE 07: Introduction to C++ Programming (1 Page) ──────────────────
    m07_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.1 C vs C++ Comparison, Namespaces, I/O Streams &amp; Key Additions</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Feature</th><th>C Language (Dennis Ritchie, 1972)</th><th>C++ (Bjarne Stroustrup, 1979)</th></tr>
    <tr><td><b>Paradigm &amp; Focus</b></td><td>Procedural top-down (`functions + structs`)</td><td><b>Multi-paradigm OOP</b> (`classes, templates, STL`)</td></tr>
    <tr><td><b>Console I/O</b></td><td>`printf` / `scanf` with format specifiers</td><td>Type-safe streams `cin &gt;&gt;` &amp; `cout &lt;&lt;` (`std` namespace)</td></tr>
    <tr><td><b>Dynamic Heap</b></td><td>`malloc` / `calloc` / `free` (no constructors)</td><td>Type-safe <b>`new` / `delete[]`</b> (auto-calls Ctors/Dtors!)</td></tr>
    <tr><td><b>Variables &amp; Structs</b></td><td>Pointer-only ref; `struct` = data only (no methods)</td><td><b>Reference aliases (`int &amp;r`)</b>; `struct` allows methods (`public` default)</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>7.2 Default Args, Inline, References, Function Overloading &amp; `std::string`</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk('''#include <iostream>
#include <string>
using namespace std;
inline int sq(int x) { return x * x; }
int sum(int a, int b = 5) { return a + b; } // Default R->L
double sum(double a, double b) { return a + b; }
void bump(int &r) { r += 10; } // C++ Reference
int main() {
    int n = 4; bump(n);
    string s = "TRE"; s += "4";
    cout << n << " " << sum(3) << " " << sq(3) << " " << s;
}''', "14 8 9 TRE4", "C++")}
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Critical C++ Exam Rules</h3>
      <ul class="pts">
        <li><b>Namespaces (`using namespace std;`):</b> Groups identifiers preventing global collisions (`std::cout`, `::globalVar`).</li>
        <li><b>Default Arguments:</b> Always trail right-to-left without gaps!</li>
        <li><b>Function Overloading:</b> Differs in param count/types/order — NEVER by return type alone!</li>
        <li><b>`std::string` vs C `char[]`:</b> Auto-resizes dynamically (`s.length()`), supports `+`, safe from buffer overflow.</li>
        <li><b>`new` / `delete[]`:</b> Always pair `new T[k]` with `delete[] p;`!</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("07. C++ Fundamentals", "M07_CppIntro", {
        "out_pdf": os.path.join(TEMP_DIR, "m07.pdf"), "module_label": "MODULE 07 • C++ FUNDAMENTALS",
        "doc_title": "Module 07: C vs C++, Streams, References, Inline & Overloading",
        "subtitle": "Namespaces, new/delete[], Default Arguments, std::string & Output Tracing",
        "pill": "C++ BASICS • SYL", "ch_tag": "CH 07", "ch_prio": "MIMP", "body_html": m07_html,
    }))

    # ── MODULE 08: Fundamentals of Object-Oriented Programming (1 Page) ───────
    m08_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.1 Procedural vs OOP, Classes/Objects &amp; the Four OOP Pillars</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="def-box"><b>Object-Oriented Programming (OOP):</b> Bottom-up software model bundling <b>Data Members (State)</b> and <b>Member Functions (Behavior)</b> inside cohesive units (`Classes`), interacting cleanly via <b>Message Passing</b> (`obj.method()`). Real-life analogy: Class = Blueprint of a Car; Objects = Maruti &amp; Tata instances sharing interface yet isolated state.</div>
  <table>
    <tr><th>4 Core Pillars + OOP Terms</th><th>Exact Technical Meaning</th><th>Real-Life Analogy / Code Mechanism</th><th>Priority</th></tr>
    <tr><td><b>1. Encapsulation</b></td><td>Wrapping data + functions in one unit &amp; restricting direct access</td><td>Capsule shell; C++ `private:` / Python `__bal`</td><td>{pcluster()}</td></tr>
    <tr><td><b>2. Data Abstraction</b></td><td>Exposing essential public features while hiding internal complexity</td><td>Car steering + pedals (`virtual = 0`, Java `interface`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>3. Inheritance</b></td><td>New class reuses &amp; extends existing Base properties (`IS-A`)</td><td>Child inherits traits (`class Car : public Vehicle`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>4. Polymorphism</b></td><td>One interface taking many contextual behaviors (`compile / runtime`)</td><td>`draw()` draws Circle or Square via <b>Dynamic Binding</b></td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>8.2 Procedural vs OOP Comparison + Advantages &amp; Limitations</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Dimension</th><th>Procedural Programming (`C`)</th><th>Object-Oriented Programming (`C++/Java/Py`)</th></tr>
    <tr><td><b>Approach &amp; Core Unit</b></td><td>Top-down · Functions operate on open data</td><td><b>Bottom-up · Objects bundle private state + methods</b></td></tr>
    <tr><td><b>Data Security &amp; Modifiability</b></td><td>Global data exposed; fragile to change</td><td>High information hiding; local maintenance safe</td></tr>
    <tr><td><b>Pros vs Limitations</b></td><td><b>Fastest raw metal execution; hard to scale large GUIs</b></td><td><b>Reusable &amp; modular; slightly higher RAM/design setup</b></td></tr>
  </table>
</div>"""
    jobs.append(("08. OOP Pillars & Design", "M08_OOP", {
        "out_pdf": os.path.join(TEMP_DIR, "m08.pdf"), "module_label": "MODULE 08 • OOP FUNDAMENTALS",
        "doc_title": "Module 08: Procedural vs OOP, Abstraction, Encapsulation & Pillars",
        "subtitle": "Classes vs Objects, Information Hiding, Dynamic Binding, Message Passing & OOP Trade-offs",
        "pill": "4 OOP PILLARS • PYQ", "ch_tag": "CH 08", "ch_prio": "MIMP", "body_html": m08_html,
    }))

    # ── MODULE 09: Classes, Ctors, Dtors, Static, Friend & `this` (1 Page) ───
    m09_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.1 Classes, Access Specifiers, `this`, `static` &amp; `friend` Functions</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk('''class Bank {
    double bal;
    static int cnt;     // Shared across ALL objects!
public:
    Bank(double b = 0) : bal(b) { cnt++; } // Default/Param
    Bank(const Bank &o) : bal(o.bal) { cnt++; } // Copy Ctor
    ~Bank() { cnt--; }  // ~Destructor: 0 args, NO overload!
    static int count() { return cnt; } // No 'this' ptr!
    friend void audit(const Bank &b);  // Reads private!
};
int Bank::cnt = 0; // Must define static outside class!''', "Tracks shared cnt across objects cleanly", "C++")}
    </div>
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Key Member &amp; Constructor Mechanics</h3>
      <ul class="pts">
        <li><b>Access:</b> `private` (same class only), `protected` (+derived), `public` (all callers). Outside methods use `Class::fn()`.</li>
        <li><b>`this` Pointer:</b> Implicit pointer to calling object inside non-static methods (`disambiguates this-&gt;x = x`).</li>
        <li><b>`friend` Function / Class:</b> Non-member allowed private access; NOT symmetric, NOT inherited!</li>
        <li><b>`const` Methods:</b> `int get() const` reads safely on `const` objects.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>9.2 Constructors (Default/Param/Copy/Dynamic) vs Destructors &amp; Objects</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Aspect</th><th>Constructor (`ClassName(...)`)</th><th>Destructor (`~ClassName()`)</th></tr>
    <tr><td><b>Purpose &amp; Invocation</b></td><td>Initializes object (incl. `new` dynamic alloc) at creation</td><td>Frees heap/file resources automatically at scope exit/`delete`</td></tr>
    <tr><td><b>Parameters &amp; Overloading</b></td><td><b>Can be overloaded</b> (`Default, Param, Copy(const T&amp;)`)</td><td><b>ZERO params, NO return type, CANNOT overload!</b></td></tr>
    <tr><td><b>Object Arrays &amp; Pass/Ret</b></td><td>`Box a[3];` runs Ctors `0 -&gt; 1 -&gt; 2`</td><td>Exits scope destroying strictly in reverse `2 -&gt; 1 -&gt; 0`</td></tr>
  </table>
</div>"""
    jobs.append(("09. Classes, Ctor, Dtor & Friend", "M09_Classes", {
        "out_pdf": os.path.join(TEMP_DIR, "m09.pdf"), "module_label": "MODULE 09 • CLASSES, CTORS & DTORS",
        "doc_title": "Module 09: Access Specifiers, Static, Friend, Copy Ctor & Destructor",
        "subtitle": "Scope ::, this Pointer, Constructor Overloading, Deep Copy Rule & Destructor Sequence",
        "pill": "CTOR/DTOR • STATIC", "ch_tag": "CH 09", "ch_prio": "MIMP", "body_html": m09_html,
    }))

    # ── MODULE 10: Inheritance in OOP (1 Page) ───────────────────────────────
    m10_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.1 Five Types of Inheritance, Diamond Problem &amp; Virtual Base Class</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_cpp_inheritance_vtable()}</div>
  <table>
    <tr><th>Base Member Specifier</th><th>`public` Inheritance</th><th>`protected` Inheritance</th><th>`private` Inheritance</th></tr>
    <tr><td><b>Base `public:`</b></td><td>Stays `public` in Derived</td><td>Becomes `protected`</td><td>Becomes `private`</td></tr>
    <tr><td><b>Base `protected:`</b></td><td>Stays `protected` in Derived</td><td>Stays `protected`</td><td>Becomes `private`</td></tr>
    <tr><td><b>Base `private:`</b></td><td><b>Inaccessible directly</b></td><td><b>Inaccessible directly</b></td><td><b>Inaccessible directly</b></td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.2 Constructor/Destructor Order, Multiple Ambiguity &amp; IS-A vs HAS-A</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2">
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Hierarchy Types &amp; Diamond Resolution</h3>
      <ul class="pts">
        <li><b>5 Forms:</b> Single (`A-&gt;B`), Multilevel (`A-&gt;B-&gt;C`), Multiple (`A,B-&gt;C`), Hierarchical (`A-&gt;B,C`), Hybrid (mix!).</li>
        <li><b>Ctor/Dtor Rule (`PYQ`):</b> Construction runs <b>Base -&gt; Derived</b>; Destruction runs reverse <b>Derived -&gt; Base</b>.</li>
        <li><b>Ambiguity Fix:</b> Use scope `obj.B::show()` OR `virtual public A` to eliminate duplicate grand-base copy in Diamonds!</li>
      </ul>
    </div>
    <div class="box box-amber" style="margin-bottom:0">
      <h3>IS-A vs HAS-A (Composition / Aggregation)</h3>
      <ul class="pts">
        <li><b>`IS-A` (Inheritance):</b> `Car` IS-A `Vehicle` (`tight coupling, shares behavior`).</li>
        <li><b>`HAS-A` Composition (Strong):</b> `House` owns `Room`; destroying parent destroys child.</li>
        <li><b>`HAS-A` Aggregation (Weak):</b> `Team` holds `Player*`; Player survives without Team!</li>
        <li><b>Trade-off:</b> Prefer Composition when only internal code reuse is needed.</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("10. Inheritance & Diamond MRO", "M10_Inherit", {
        "out_pdf": os.path.join(TEMP_DIR, "m10.pdf"), "module_label": "MODULE 10 • INHERITANCE & RELATIONSHIPS",
        "doc_title": "Module 10: 5 Inheritance Types, Visibility Modes & Virtual Base Class",
        "subtitle": "Ctor/Dtor Call Sequence, Multiple Ambiguity, Diamond Problem & IS-A vs HAS-A Composition",
        "pill": "INHERITANCE • PYQ", "ch_tag": "CH 10", "ch_prio": "MIMP", "body_html": m10_html,
    }))

    # ── MODULE 11: Polymorphism, Overloading & Virtual Functions (1 Page) ──────
    m11_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>11.1 Compile-Time vs Runtime Polymorphism &amp; Virtual Dispatch Tracing</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk('''struct Shape {
    virtual void draw() { cout << "Shape "; } // Late!
    void info() { cout << "BaseInfo"; }        // Early!
    virtual ~Shape() {} // Essential virtual destructor!
};
struct Circle : Shape {
    void draw() override { cout << "Circle "; }
    void info() { cout << "CircleInfo"; }
};
int main() { Shape *p = new Circle(); p->draw(); p->info(); delete p; }''', "Circle BaseInfo", "C++")}
    </div>
    <div class="box box-blue" style="margin-bottom:0">
      <h3>Early vs Late Binding &amp; Pure Virtual (`= 0`)</h3>
      <ul class="pts">
        <li><b>Early / Static Binding:</b> Resolved at compile time (`Function/Operator Overloading`, non-virtual calls).</li>
        <li><b>Late / Dynamic Binding:</b> Resolved at runtime via `vptr -&gt; vtable` when calling `virtual` methods on `Base*`!</li>
        <li><b>Abstract Class (`Pure Virtual = 0`):</b> `virtual void area() = 0;` prevents creating Base object (`Contract`!).</li>
        <li><b>Virtual Destructor:</b> Ensures `delete basePtr` calls `~Derived()` first!</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>11.2 Operator Overloading Rules &amp; Overloading vs Overriding Matrix</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Comparison Aspect</th><th>Function / Operator Overloading</th><th>Function Overriding (`virtual`)</th></tr>
    <tr><td><b>Binding Time &amp; Scope</b></td><td><b>Compile-Time (Early)</b> · Same class scope</td><td><b>Runtime (Late)</b> · Across Base &amp; Derived classes</td></tr>
    <tr><td><b>Signature Rule</b></td><td>Same name, <b>DIFFERENT params</b> (`count/type`)</td><td><b>IDENTICAL name + params + signature</b></td></tr>
    <tr><td><b>Operator Overloading Rules</b></td><td colspan="2">Unary `++()` vs Postfix `++(int)`; Binary `operator+`; <b>CANNOT overload `::`, `.`, `.*`, `?:`, `sizeof`!</b></td></tr>
  </table>
</div>"""
    jobs.append(("11. Polymorphism & Virtual Functions", "M11_Poly", {
        "out_pdf": os.path.join(TEMP_DIR, "m11.pdf"), "module_label": "MODULE 11 • POLYMORPHISM & VIRTUAL",
        "doc_title": "Module 11: Operator Overloading, Overriding, Virtual & Abstract Class",
        "subtitle": "Early vs Late Binding, vtable Tracing, Pure Virtual (=0), Virtual Destructor & Non-Overloadables",
        "pill": "POLYMORPHISM • VTABLE", "ch_tag": "CH 11", "ch_prio": "MIMP", "body_html": m11_html,
    }))

    # ── MODULE 12: Templates, Exception Handling & STL Overview (1 Page) ──────
    m12_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>12.1 Generic Programming (`Function` &amp; `Class Templates`) &amp; Basic STL</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk('''template <typename T>
T maxVal(T a, T b) { return (a > b) ? a : b; }
template <class U>
class Box { public: U v; Box(U x): v(x) {} };
// STL vector<T>, list<T>, iterators & sort():
vector<int> nums = {30, 10, 20};
sort(nums.begin(), nums.end()); // 10, 20, 30''', "Generic compile-time specialization + O(N log N) sort", "C++")}
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Templates &amp; STL Pillars (Non-DSA Overview)</h3>
      <ul class="pts">
        <li><b>Generic Programming:</b> Write type-independent logic once; compiler generates type-safe code for `int, double, string`!</li>
        <li><b>3 STL Components:</b> <b>Containers</b> (`vector, list, map`), <b>Iterators</b> (`begin()/end()`), &amp; <b>Algorithms</b> (`sort, find`).</li>
        <li><b>`vector` vs `list`:</b> `vector` gives `O(1)` contiguous `v[i]` (and safe `.at(i)`); `list` = doubly-linked nodes.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>12.2 Exception Handling (`try / throw / catch`) &amp; Propagation Rules</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="grid2" style="margin-bottom:0">
    <div>
      {codeblk('''try {
    int den = 0;
    if (den == 0) throw 404;
} catch (int code) {
    cout << "Code: " << code; // Specific first!
} catch (...) {
    cout << "Generic Catch-All"; // MUST be LAST!
}''', "Code: 404", "C++")}
    </div>
    <div class="box box-amber" style="margin-bottom:0">
      <h3>Exception Semantics vs Error Codes</h3>
      <ul class="pts">
        <li><b>Multiple &amp; Nested `try`:</b> Specific types match top-down; <b>`catch(...)`</b> catches anything remaining at the end.</li>
        <li><b>Propagation:</b> Uncaught `throw` unwinds stack frames to caller `try` or invokes `std::terminate()`.</li>
        <li><b>Advantage:</b> Cleanly separates happy path from recovery (`std::runtime_error`), unlike ignored C `-1` flags!</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("12. Templates, Exceptions & STL", "M12_TmplEx", {
        "out_pdf": os.path.join(TEMP_DIR, "m12.pdf"), "module_label": "MODULE 12 • TEMPLATES, EXCEPTIONS & STL",
        "doc_title": "Module 12: C++ Templates, try/throw/catch & STL Core Overview",
        "subtitle": "Function/Class Templates, Multiple & Catch-All Handlers, Stack Unwinding & Containers/Iterators",
        "pill": "TEMPLATES • EXCEPTIONS", "ch_tag": "CH 12", "ch_prio": "IMP", "body_html": m12_html,
    }))

    # ── MODULE 13: Java Programming Fundamentals (1 Page) ────────────────────
    m13_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>13.1 JDK/JRE/JVM Architecture, Bytecode &amp; Java vs C++ Comparison</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <div class="svg-box">{svg_exception_and_java_jvm()}</div>
  <table>
    <tr><th>Feature</th><th>Java (James Gosling, 1995)</th><th>C++</th></tr>
    <tr><td><b>Portability &amp; Execution</b></td><td><b>WORA:</b> `javac` -&gt; `.class` Bytecode -&gt; <b>JVM + JIT</b></td><td>Compiled directly to native CPU `.exe` binary</td></tr>
    <tr><td><b>Memory &amp; Pointers</b></td><td>Auto <b>Garbage Collector</b>; NO pointer arithmetic</td><td>Manual `new/delete[]` &amp; full pointer access</td></tr>
    <tr><td><b>Multiple Inheritance</b></td><td><b>Single `extends`</b> + Multiple <b>`implements Interface`</b></td><td>Multiple class inheritance + `virtual` base</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>13.2 Java Program Structure, Strings, Abstract vs Interface &amp; Threads</h2>
    <div class="hdr-badges">{sb(True)} {pb('IMP')}</div>
  </div>
  <div class="grid2">
    <div>
      {codeblk('''interface Pay { void pay(); }
class UPI implements Pay {
    public void pay() { System.out.println("Paid!"); }
    public static void main(String[] args) {
        new UPI().pay(); // static main runs w/o obj!
    }
}''', "Paid!", "Java")}
    </div>
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Key Java Rules (`Modifiers, Exceptions, Threads`)</h3>
      <ul class="pts">
        <li><b>Modifiers:</b> `private &lt; default &lt; protected &lt; public`; `final` class (`String`, immutable!) cannot be extended.</li>
        <li><b>Strings:</b> `s1 == s2` checks reference; `s1.equals(s2)` checks text!</li>
        <li><b>Packages &amp; Exceptions:</b> Checked (`IOException` needs `throws` or `try-catch-finally`) vs Unchecked (`RuntimeException`).</li>
        <li><b>Threads:</b> Extend `Thread` or implement `Runnable`; call <b>`.start()`</b> (NOT `.run()`!) for parallel thread stack!</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("13. Java Fundamentals & JVM", "M13_Java", {
        "out_pdf": os.path.join(TEMP_DIR, "m13.pdf"), "module_label": "MODULE 13 • JAVA FUNDAMENTALS",
        "doc_title": "Module 13: JDK/JRE/JVM, Bytecode, Abstract vs Interface & Threads",
        "subtitle": "Java vs C++, Single Class Inheritance, Checked Exceptions, Immutable Strings & Runnable",
        "pill": "JAVA • JVM/JDK", "ch_tag": "CH 13", "ch_prio": "MIMP", "body_html": m13_html,
    }))

    # ── MODULE 14: Python Programming Fundamentals (1 Page) ──────────────────
    m14_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>14.1 Python Memory Model, Mutability, Slicing &amp; LEGB Scope</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <div class="svg-box">{svg_python_memory_and_legb()}</div>
  <div class="grid2">
    <div>
      {codeblk('''def add(x, L=None):
    L = [] if L is None else L  # Safe mutable default!
    L.append(x); return L
sq = lambda n: n * n            # Anonymous lambda
nums = [x for x in range(5) if x % 2] # [1, 3]
print(2 ** 3 ** 2, -7 // 2, sq(4), nums)''', "512 -4 16 [1, 3]", "Python")}
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Collections (`list/tuple/set/dict`) &amp; Traps</h3>
      <ul class="pts">
        <li><b>Lists `[ ]`:</b> Mutable (`sort()` returns `None` vs `sorted()`); aliasing `b = a` vs shallow copy `a[:]`.</li>
        <li><b>Tuples `( )`:</b> Immutable (`(5,)` needs trailing comma!); safe as `dict` keys.</li>
        <li><b>Sets `{{ }}` &amp; Dicts `{{k:v}}`:</b> Unique unordered items (`&amp; | -`); `d.get(k, def)` prevents `KeyError`.</li>
        <li><b>`for..else` (`PYQ`):</b> `else:` runs ONLY if loop finished WITHOUT `break`!</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>14.2 Python File I/O (`pickle/csv`), Exceptions &amp; Python OOP vs C/C++/Java</h2>
    <div class="hdr-badges">{sb(True)} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Aspect</th><th>C</th><th>C++</th><th>Java</th><th>Python</th></tr>
    <tr><td><b>Typing &amp; Speed</b></td><td>Static · Ultra-fast native</td><td>Static · Fast native + OOP</td><td>Static · Portable JVM + JIT</td><td><b>Dynamic · Interpreted</b> (fast coding!)</td></tr>
    <tr><td><b>Memory &amp; Files</b></td><td>`malloc/free` · `fopen/fseek`</td><td>`new/delete[]` · `fstream`</td><td>Auto GC · `BufferedReader`</td><td>Auto GC · `with open` (`pickle/csv/seek`)</td></tr>
    <tr><td><b>OOP Syntax</b></td><td>No Classes (`structs`)</td><td>`this`, Multi-Inher, `=0`</td><td>`this`, `extends` + `interface`</td><td><b>Explicit `self`, `__init__`, `__x` mangle, `ABC`</b></td></tr>
  </table>
</div>"""
    jobs.append(("14. Python Fundamentals & OOP", "M14_Python", {
        "out_pdf": os.path.join(TEMP_DIR, "m14.pdf"), "module_label": "MODULE 14 • PYTHON & CROSS-LANGUAGE",
        "doc_title": "Module 14: Python Mutability, Collections, LEGB, Files & OOP",
        "subtitle": "is vs ==, Slicing, Lambda, Mutable Default Trap, for..else, pickle/csv & C/C++/Java/Python Table",
        "pill": "PYTHON • PYQ FAVORITE", "ch_tag": "CH 14", "ch_prio": "MIMP", "body_html": m14_html,
    }))

    return jobs
