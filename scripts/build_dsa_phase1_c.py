"""
Phase 1: Generates all 7 PDFs inside
BPSC TRE 4.0/2.Data_Structures_and_Algorithms/Notes/01_C_Programming/
covering all 27 JSON syllabus topics for C Programming cleanly in Cambria.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from dsa_notes_engine import NOTES_ROOT, highlight_cpp, pbadge, render_dsa_pdf
from dsa_svgs import svg_c_memory_layout, svg_flowchart_loop, svg_pointer_diagram, svg_recursion_stack

OUT_C = os.path.join(NOTES_ROOT, "01_C_Programming")
MOD = "01. C Programming"
REFS_C = (
    "<div class='ref-strip'><strong>Verified References:</strong> "
    "<a href='https://www.learn-c.org/'>Learn-C.org</a> · "
    "<a href='https://www.geeksforgeeks.org/c-programming-language/'>GeeksforGeeks C</a> · "
    "<a href='https://www.tutorialspoint.com/cprogramming/'>TutorialsPoint C</a> · "
    "<a href='https://www.programiz.com/c-programming'>Programiz C</a> · "
    "<a href='https://www.w3schools.com/c/'>W3Schools C</a></div>"
)


def make_01_intro():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.1 Introduction to C, Features &amp; Structure of a C Program</h2> {pbadge("HIGH")}</div>
    <div class='def-box'><strong>Definition:</strong> C is a general-purpose, procedural, middle-level programming language developed by <strong>Dennis Ritchie</strong> at Bell Labs in <strong>1972</strong> to build the UNIX OS. It bridges high-level readability with low-level hardware memory access via pointers.</div>
    <p><strong>Simple Intro &amp; Key Terminology:</strong> Think of C like driving a manual-transmission sports car—you control memory addresses directly (fast speed, zero hidden overhead), unlike automatic high-level languages. Essential terms: <strong>Source File (.c)</strong>, <strong>Preprocessor (#include)</strong>, <strong>Compiler (.obj/.o)</strong>, <strong>Linker (.exe)</strong>, and <strong><code>main()</code> Entry Point</strong>.</p>
    {svg_c_memory_layout()}
    <div class='two-col'>
      <div>
        <strong>Core Features &amp; Working Principle:</strong>
        <ul class='pts'>
          <li><strong>Step-by-Step Build Pipeline:</strong> Source (<code>.c</code>) → Preprocessor (expands <code>#include/#define</code> to <code>.i</code>) → Compiler (Assembly <code>.s</code>) → Assembler (Object <code>.o</code>) → Linker (links <code>libc</code> → executable!).</li>
          <li><strong>Middle-Level Power:</strong> Supports bit manipulation &amp; raw memory pointers alongside structured loops and functions.</li>
          <li><strong>Portable &amp; Fast:</strong> Static typing + minimal runtime makes C kernels (Linux, Git, Python CPython) ultra-fast.</li>
        </ul>
      </div>
      <div>
        <strong>Applications, Pros &amp; Limitations:</strong>
        <ul class='pts'>
          <li><strong>Real-Life Applications:</strong> OS Kernels (Linux/Windows), Embedded Firmware (IoT), Database Engines (MySQL/SQLite).</li>
          <li><strong>Advantages:</strong> Predictable memory, fast execution, rich operator set.</li>
          <li><strong>Disadvantages:</strong> No built-in OOP, no automatic garbage collection, zero bounds checking on arrays.</li>
        </ul>
      </div>
    </div>
    {highlight_cpp("""#include <stdio.h>              // Preprocessor: includes printf()
#define PI 3.14159              // Macro constant (text substitution)
int globalVar = 100;            // Global variable (Data segment)

int main(void) {                // OS execution starts here
    int radius = 5;             // Local variable (Stack frame)
    double area = PI * radius * radius;
    printf("Radius=%d, Area=%.2f\\n", radius, area);
    return 0;                   // 0 signals normal termination to OS
}""")}
    <div class='io-box'><strong>Sample Input / Output:</strong> No stdin · <strong>Output:</strong> <code>Radius=5, Area=78.54</code> | <strong>Line-by-Line:</strong> L1 pulls header prototypes; L2 substitutes <code>PI</code> pre-compile; L5 starts execution; L7 computes expression in double; L9 returns status 0.</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.2 Tokens: Keywords, Identifiers, Constants &amp; Variables</h2> {pbadge("HIGH")}</div>
    <p><strong>Introduction:</strong> Tokens are the smallest individual building blocks recognized by the C compiler: <strong>Keywords</strong>, <strong>Identifiers</strong>, <strong>Constants</strong>, <strong>Strings</strong>, <strong>Operators</strong>, and <strong>Special Symbols</strong>.</p>
    <table>
      <tr><th>Token Type</th><th>Strict ANSI C89/C99 Rule</th><th>Valid Examples</th><th>Invalid / Trap Examples</th></tr>
      <tr><td><strong>Keywords</strong></td><td><strong>32 reserved words</strong> in ANSI C89 (all lowercase!). Cannot be variable names.</td><td><code>int, static, const, volatile, sizeof</code></td><td><code>Int</code> (case-sensitive), <code>auto</code> as var</td></tr>
      <tr><td><strong>Identifiers</strong></td><td>Start with letter (`A-Z/a-z`) or `_`; followed by letters/digits/`_`. Max 31 significant (C89).</td><td><code>_count, stu_1, maxVal</code></td><td><code>1num</code> (digit start), <code>a-b</code>, <code>int</code></td></tr>
      <tr><td><strong>Constants</strong></td><td>Fixed values via <code>#define</code> (no memory/type) or <code>const</code> (typed read-only!).</td><td><code>0x1F</code> (Hex=31), <code>012</code> (Oct=10!)</td><td>Modifying `const` variable later</td></tr>
    </table>
    <div class='trap-box'><strong>Common Exam Trap:</strong> Leading zero in C integer literal means <strong>Octal (Base 8)</strong>! So <code>int x = 012;</code> equals <strong>Decimal 10</strong>, and <code>08</code> is a syntax error (8 isn't an octal digit)!</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.3 Data Types, Type Modifiers &amp; Revision MCQs</h2> {pbadge("IMP")}</div>
    <p><strong>Working Principle:</strong> Data types tell the compiler (a) how many bytes to reserve and (b) how to interpret the raw binary bits (e.g., two's complement integer vs IEEE-754 float). Modifiers: <code>signed, unsigned, short, long</code>.</p>
    <table>
      <tr><th>Data Type (64-bit LP64/LLP64)</th><th>Size (Bytes)</th><th>Format Specifier</th><th>Exact Value Range &amp; Exam Fact</th></tr>
      <tr><td><code>char</code> / <code>unsigned char</code></td><td><strong>1 Byte</strong></td><td><code>%c</code></td><td>Signed: <code>-128 to +127</code> | Unsigned: <code>0 to 255</code> (ASCII chars)</td></tr>
      <tr><td><code>short int</code></td><td>2 Bytes</td><td><code>%hd</code></td><td><code>-32,768 to +32,767</code> (wraps cleanly on overflow)</td></tr>
      <tr><td><code>int</code> / <code>unsigned int</code></td><td><strong>4 Bytes</strong> (2 on 16-bit)</td><td><code>%d</code> / <code>%u</code></td><td><code>-2^31 to 2^31-1</code> (~2.14e9) | Unsigned: <code>0 to 4.29e9</code></td></tr>
      <tr><td><code>long long int</code></td><td>8 Bytes</td><td><code>%lld</code></td><td><code>-2^63 to 2^63-1</code> (used for huge DSA sums!)</td></tr>
      <tr><td><code>float</code> / <code>double</code></td><td>4 B / 8 B</td><td><code>%f</code> / <code>%lf</code></td><td>float: 6-7 decimal digits | double: 15-16 digits (IEEE-754)</td></tr>
    </table>
    <div class='tip-box'><strong>IMP Revision Points:</strong> (1) `sizeof` is a compile-time unary <strong>operator</strong> (NOT a function) returning `size_t` (`%zu`). (2) Signed integer overflow is <strong>Undefined Behavior</strong>; unsigned wraps modulo `2^n`. (3) Format specifier mismatch (`%d` for `float`) prints garbage!</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> What is the decimal output of <code>int x = 014; printf("%d", x);</code> in C?<br>
      A) 14 &nbsp; B) 12 &nbsp; C) 20 &nbsp; D) Compile Error
      <div class='mcq-ans'>Ans: B) 12 — Leading `0` denotes Octal Base-8: 1×8 + 4 = 12.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> How many reserved keywords exist in standard ANSI C (C89)?<br>
      A) 28 &nbsp; B) 32 &nbsp; C) 48 &nbsp; D) 64
      <div class='mcq-ans'>Ans: B) 32 — Classic ANSI C defines 32 lowercase keywords (C99 added 5 more like inline/restrict).</div></div>
    <div class='mcq'><strong>Q3 <span class='tag-prac'>[PRACTICE]</span>:</strong> What does <code>sizeof('A')</code> evaluate to in C (vs C++)?<br>
      A) 1 in C, 1 in C++ &nbsp; B) 4 in C, 1 in C++ &nbsp; C) 1 in C, 4 in C++ &nbsp; D) 8 in both
      <div class='mcq-ans'>Ans: B) 4 in C, 1 in C++ — In C, character literals are of type `int` (4B); in C++, they have type `char` (1B)!</div></div>
  </div>
  {REFS_C}"""
    return render_dsa_pdf(body, os.path.join(OUT_C, "01_Introduction_Structure_and_Tokens.pdf"),
                          MOD, "01. C Introduction, Structure, Tokens & Data Types",
                          "Covers Topics 1–4: Features, Build Pipeline, Keywords/Identifiers, Constants, Modifiers & Ranges",
                          "01_C_Programming · Part 1/7", "c_01")


def make_02_ops_io_ctrl():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.1 Operators, Bitwise Logic, Precedence &amp; Associativity</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> Operators perform mathematical, relational, logical, or bit-level operations on operands. <strong>Precedence</strong> decides which operator binds tighter; <strong>Associativity</strong> breaks ties among equal-precedence operators.</div>
    <p><strong>Simple Explanation &amp; Real-Life Analogy:</strong> Like BODMAS in arithmetic, precedence ensures `a + b * c` computes `b * c` first. **Short-circuiting** (`&&` and `||`) works like an emergency door: if the left operand in `0 && (++x)` is false, `++x` NEVER executes!</p>
    <table>
      <tr><th>Category</th><th>Operators (High → Low Precedence)</th><th>Associativity</th><th>Critical Exam Behavior / Trap</th></tr>
      <tr><td>Postfix / Unary</td><td><code>() [] -> .</code> then <code>++ -- ! ~ (type) * &amp; sizeof</code></td><td>L→R then <strong>R→L</strong></td><td><code>*p++</code> increments pointer, NOT value (`(*p)++`!)</td></tr>
      <tr><td>Arithmetic / Shift</td><td><code>* / %</code> &gt; <code>+ -</code> &gt; <code>&lt;&lt; &gt;&gt;</code></td><td>Left → Right</td><td><code>x &lt;&lt; k</code> = <code>x * 2^k</code>; <code>x &gt;&gt; k</code> = <code>x / 2^k</code></td></tr>
      <tr><td>Relational / Eq</td><td><code>&lt; &lt;= &gt; &gt;=</code> &gt; <code>== !=</code></td><td>Left → Right</td><td><code>if (a=5)</code> assigns 5 (always true!), NOT <code>a==5</code>!</td></tr>
      <tr><td><strong>Bitwise</strong></td><td><code>&amp;</code> (AND) &gt; <code>^</code> (XOR) &gt; <code>|</code> (OR)</td><td>Left → Right</td><td>Check odd/even: <code>(n &amp; 1)</code>; Swap: <code>a^=b; b^=a; a^=b;</code></td></tr>
      <tr><td>Logical / Ternary / Assign</td><td><code>&amp;&amp;</code> &gt; <code>||</code> &gt; <code>?:</code> (<strong>R→L</strong>) &gt; <code>= +=</code> (<strong>R→L</strong>) &gt; <code>,</code></td><td>See Col 2</td><td>Comma operator <code>(a=2, b=5, a+b)</code> returns rightmost `7`!</td></tr>
    </table>
    {highlight_cpp("""#include <stdio.h>
int main() {
    int a = 5, b = 3;           // Binary: a=0101, b=0011
    int res = (a & 1) ? (a << 2) : (b >> 1);
    int shortC = (a < 2) && (++b > 0); // ++b NOT executed!
    printf("XOR=%d, res=%d, b=%d, shortC=%d\\n", a ^ b, res, b, shortC);
    return 0;
}""")}
    <div class='io-box'><strong>Dry Run &amp; Output:</strong> `5 & 1` is `1` (odd → True), so `res = 5 << 2 = 20`. Next `a < 2` is false (`5 < 2` is 0), so `&&` short-circuits and `b` stays `3`! Output: <code>XOR=6, res=20, b=3, shortC=0</code>.</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.2 Input/Output Functions &amp; Control Statements (If, Switch, Loops)</h2> {pbadge("HIGH")}</div>
    <p><strong>I/O Functions:</strong> Formatted (<code>printf</code> returns chars printed; <code>scanf</code> requires `&amp;` addresses and returns items successfully read!) vs Unformatted (<code>getchar/putchar</code>, <code>fgets</code> — safe alternative to removed `gets`).</p>
    {svg_flowchart_loop()}
    <div class='two-col'>
      <div>
        <strong>Conditionals &amp; Switch Rules:</strong>
        <ul class='pts'>
          <li><strong>if / else-if / nested if:</strong> Dangling `else` always matches the nearest unmatched `if`.</li>
          <li><strong>switch(expr):</strong> Only accepts <strong>integral</strong> (`int`, `char`, `enum`) — NEVER `float`/`double`! Without `break;`, execution falls through into subsequent cases!</li>
        </ul>
      </div>
      <div>
        <strong>Loops, Break, Continue &amp; Goto:</strong>
        <ul class='pts'>
          <li><strong>for / while (Entry-Controlled):</strong> Condition tested first (runs 0+ times).</li>
          <li><strong>do-while (Exit-Controlled):</strong> Body runs <strong>at least 1 time</strong>; ends with semicolon `;`!</li>
          <li><strong>break</strong> exits loop/switch; <strong>continue</strong> skips current iteration; <strong>goto</strong> jumps unconditionally (discouraged except deep nested error cleanup).</li>
        </ul>
      </div>
    </div>
    {highlight_cpp("""#include <stdio.h>
int main() {
    int i, sum = 0;
    for (i = 1; i <= 5; i++) {
        if (i == 3) continue;   // Skips 3, proceeds to i=4
        if (i == 5) break;      // Exits loop before adding 5
        sum += i;
    }
    printf("sum=%d, final_i=%d\\n", sum, i);
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>sum=7, final_i=5</code> (`1 + 2 + 4 = 7`; loop stops at `i==5` before `i++`).</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Output of <code>int x = printf("ABC"); printf("%d", x);</code>?<br>
      A) ABC3 &nbsp; B) ABC1 &nbsp; C) 3ABC &nbsp; D) Compile Error
      <div class='mcq-ans'>Ans: A) ABC3 — First `printf` outputs `"ABC"` and returns integer count `3`.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which loop executes its body at least once even if the condition is initially false?<br>
      A) for &nbsp; B) while &nbsp; C) do-while &nbsp; D) nested for
      <div class='mcq-ans'>Ans: C) do-while — Exit-controlled loop checks condition AFTER the first iteration.</div></div>
  </div>
  {REFS_C}"""
    return render_dsa_pdf(body, os.path.join(OUT_C, "02_Operators_IO_Control_and_Loops.pdf"),
                          MOD, "02. Operators, Bitwise, I/O, Conditionals & Loops",
                          "Covers Topics 5–10: Precedence, Short-Circuiting, Bitwise Math, printf/scanf, switch & Loop Control",
                          "01_C_Programming · Part 2/7", "c_02")


def make_03_arrays_strings():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>3.1 One-Dimensional &amp; Multidimensional Arrays</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> An array is a fixed-size, homogeneous collection of elements stored in <strong>contiguous RAM locations</strong> allowing <strong>O(1)</strong> constant-time random access via index arithmetic.</div>
    <div class='cx-strip'>
      <div class='cx-pill'><b>Random Access</b>O(1)</div>
      <div class='cx-pill'><b>Linear Search</b>O(n)</div>
      <div class='cx-pill'><b>Insert / Delete Mid</b>O(n) shift</div>
      <div class='cx-pill'><b>2D Storage in C</b>Row-Major!</div>
    </div>
    <p><strong>Exam Formulas (Must Memorize):</strong> For `A[M][N]` with element size `w` bytes and base address `B`:</p>
    <ul class='pts'>
      <li><strong>1D Address:</strong> <code>Addr(A[i]) = B + w × (i - LB)</code> (in C, `LB = 0`, so `B + w × i`).</li>
      <li><strong>2D Row-Major (C/C++/Java):</strong> <code>Addr(A[i][j]) = B + w × [(i - Lr) × N + (j - Lc)]</code>.</li>
      <li><strong>2D Column-Major (Fortran/MATLAB):</strong> <code>Addr(A[i][j]) = B + w × [(j - Lc) × M + (i - Lr)]</code>.</li>
    </ul>
    {highlight_cpp("""#include <stdio.h>
int main() {
    int mat[2][3] = {{1, 2, 3}, {4, 5, 6}}, sum = 0;
    for (int i = 0; i < 2; i++)
        for (int j = 0; j < 3; j++) sum += mat[i][j];
    printf("mat[1][2]=%d, Total=%d\\n", mat[1][2], sum);
    return 0;
}""")}
    <div class='io-box'><strong>Dry Run &amp; Output:</strong> Row 0 holds `{{1,2,3}}`, Row 1 holds `{{4,5,6}}`. `mat[1][2] = 6`, `Total = 21`. Output: <code>mat[1][2]=6, Total=21</code>.</div>
    <div class='trap-box'><strong>Common Mistake:</strong> Writing <code>int arr[5] = {{1}};</code> sets `arr[0]=1` and <strong>remaining elements = 0</strong> (partial initialization zeroes rest!). Uninitialized local arrays contain garbage values!</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>3.2 Strings &amp; Standard <code>&lt;string.h&gt;</code> Functions</h2> {pbadge("IMP")}</div>
    <p><strong>Introduction:</strong> In C, a string is a 1D `char` array terminated strictly by the null byte <strong><code>'\\0'</code></strong> (ASCII 0). Without `'\\0'`, `printf("%s")` overruns memory!</p>
    <table>
      <tr><th>Function</th><th>Purpose &amp; Complexity</th><th>Critical Exam Distinction (`strlen` vs `sizeof`!)</th></tr>
      <tr><td><code>strlen(s)</code></td><td>Count chars BEFORE `'\\0'` · <strong>O(n)</strong></td><td><code>char s[] = "BPSC";</code> → <code>strlen(s)=4</code>, <strong><code>sizeof(s)=5</code></strong>!</td></tr>
      <tr><td><code>strcpy / strncpy</code></td><td>Copy src into dest · O(n)</td><td>Must ensure `dest` buffer has space for `'\\0'` (`dest = src` fails!).</td></tr>
      <tr><td><code>strcat / strncat</code></td><td>Appends src onto dest end · O(n+m)</td><td>Overwrites dest's original `'\\0'`, adds new `'\\0'`.</td></tr>
      <tr><td><code>strcmp(s1, s2)</code></td><td>Lexicographical ASCII compare · O(n)</td><td>Returns <strong>0 if equal</strong>, `&lt;0` if `s1 &lt; s2`, `&gt;0` if `s1 &gt; s2`!</td></tr>
    </table>
    {highlight_cpp("""#include <stdio.h>
#include <string.h>
int main() {
    char a[20] = "TRE", b[] = "4.0";
    strcat(a, b);               // Appends "4.0" -> "TRE4.0"
    printf("%s len=%zu size=%zu cmp=%d\\n", a, strlen(a), sizeof(a), strcmp("AB", "AC"));
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>TRE4.0 len=6 size=20 cmp=-1</code> (`'B' - 'C' = 66 - 67 = -1`).</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Given `int A[10][20]` at base 1000 (`sizeof(int)=4`), what is Row-Major address of `A[2][5]`?<br>
      A) 1180 &nbsp; B) 1100 &nbsp; C) 1140 &nbsp; D) 1088
      <div class='mcq-ans'>Ans: A) 1180 — `1000 + 4 × (2 × 20 + 5) = 1000 + 4 × 45 = 1180`.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> What does `strcmp("cat", "cat")` return in C?<br>
      A) 1 &nbsp; B) 0 &nbsp; C) -1 &nbsp; D) NULL
      <div class='mcq-ans'>Ans: B) 0 — Beware: `if (strcmp(s1, s2))` triggers when strings are DIFFERENT, so check `== 0`!</div></div>
  </div>
  {REFS_C}"""
    return render_dsa_pdf(body, os.path.join(OUT_C, "03_Arrays_and_Strings.pdf"),
                          MOD, "03. Arrays (1D/2D), Addressing & C Strings",
                          "Covers Topics 11–12: Row/Col-Major Formulas, Partial Init, Null-Terminated Strings & <string.h>",
                          "01_C_Programming · Part 3/7", "c_03")


def make_04_funcs_rec_storage():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>4.1 Functions, Call by Value vs Pointer Reference &amp; Recursion</h2> {pbadge("IMP")}</div>
    <p><strong>Introduction:</strong> Functions modularize code into reusable blocks (Prototype → Call → Definition). C natively passes arguments <strong>ONLY by Value</strong> (copies value); to mutate caller variables inside a function, pass their memory addresses via pointers (<em>Call by Reference simulation</em>).</p>
    <div class='two-col'>
      <div>
        <strong>Call by Value vs Pointer Reference:</strong>
        <ul class='pts'>
          <li><strong>Call by Value:</strong> Formal parameter gets a separate copy (`swap(a, b)` leaves caller `a, b` unchanged!).</li>
          <li><strong>Call by Pointer:</strong> Pass `&amp;a, &amp;b` into `int *x, int *y`; dereference `*x = *y` mutates original memory!</li>
        </ul>
      </div>
      <div>
        <strong>Recursion Rules &amp; Stack Frame:</strong>
        <ul class='pts'>
          <li>Requires a <strong>Base Case</strong> (stops recursion) + <strong>Recursive Case</strong> shrinking problem toward base.</li>
          <li>Every active call pushes local variables + return address onto the <strong>Call Stack (`O(depth)` space)</strong>. Missing base case triggers <strong>Stack Overflow</strong>!</li>
        </ul>
      </div>
    </div>
    {svg_recursion_stack()}
    {highlight_cpp("""#include <stdio.h>
void swapPtr(int *x, int *y) { int t = *x; *x = *y; *y = t; }
long long fact(int n) {
    if (n <= 1) return 1;       // Base case
    return n * fact(n - 1);     // Recursive step: O(n) time & O(n) stack space
}
int main() {
    int a = 3, b = 5;
    swapPtr(&a, &b);
    printf("Swapped: a=%d b=%d | fact(5)=%lld\\n", a, b, fact(5));
    return 0;
}""")}
    <div class='io-box'><strong>Dry Run (`fact(5)`):</strong> `5 * fact(4) → 5*4*3*2*1 = 120`. Output: <code>Swapped: a=5 b=3 | fact(5)=120</code>.</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>4.2 Storage Classes in C (<code>auto</code>, <code>register</code>, <code>static</code>, <code>extern</code>)</h2> {pbadge("IMP")}</div>
    <p><strong>Introduction:</strong> A Storage Class specifies <strong>4 properties</strong> of a variable: Storage Location (RAM vs CPU register), Default Initial Value, Scope (block vs file vs program), and Lifetime (when destroyed).</p>
    <table>
      <tr><th>Storage Class</th><th>Storage Location</th><th>Default Initial Value</th><th>Scope &amp; Lifetime</th><th>Key Exam Behavior / Use Case</th></tr>
      <tr><td><code>auto</code></td><td>Stack (RAM)</td><td><strong>Garbage</strong></td><td>Local block · Till block ends</td><td>Default for all local variables.</td></tr>
      <tr><td><code>register</code></td><td>CPU Register</td><td>Garbage</td><td>Local block · Till block ends</td><td>Hint only; <strong>CANNOT take <code>&amp;r</code> address!</strong></td></tr>
      <tr><td><code>static</code></td><td>Data/BSS Segment</td><td><strong>0 (Zero)</strong></td><td>Local (or file if global) · <strong>Entire program!</strong></td><td>Preserves value between function calls!</td></tr>
      <tr><td><code>extern</code></td><td>Data/BSS Segment</td><td><strong>0 (Zero)</strong></td><td>Global across multiple files · Program life</td><td>Declares global var defined elsewhere (`no new RAM`).</td></tr>
    </table>
    {highlight_cpp("""#include <stdio.h>
void counter() {
    static int c = 0;           // Initialized ONCE in BSS; persists across calls!
    int a = 0;                  // Auto resets to 0 on every call
    c++; a++;
    printf("static c=%d, auto a=%d\\n", c, a);
}
int main() { counter(); counter(); counter(); return 0; }""")}
    <div class='io-box'><strong>Output:</strong> Line 1: `static c=1, auto a=1` · Line 2: `static c=2, auto a=1` · Line 3: `static c=3, auto a=1`.</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which operation is ILLEGAL in C for a variable declared as `register int x = 5;`?<br>
      A) `x++` &nbsp; B) `printf("%d", x)` &nbsp; C) `int *p = &amp;x;` &nbsp; D) `x = x * 2;`
      <div class='mcq-ans'>Ans: C) `int *p = &amp;x;` — CPU registers do not have RAM memory addresses, so unary `&amp;` is forbidden in C.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-pyq'>[VERIFIED PYQ CONCEPT — TRE CS]</span>:</strong> Which data structure does the compiler internally use to manage recursive function calls and return addresses?<br>
      A) Queue &nbsp; B) Stack &nbsp; C) Priority Queue &nbsp; D) Circular Linked List
      <div class='mcq-ans'>Ans: B) Stack — LIFO Call Stack stores each activation frame (locals, params, return pointer).</div></div>
  </div>
  {REFS_C}"""
    return render_dsa_pdf(body, os.path.join(OUT_C, "04_Functions_Recursion_and_Storage_Classes.pdf"),
                          MOD, "04. Functions, Recursion & Storage Classes",
                          "Covers Topics 13–16: Prototypes, Call by Value/Pointer, Stack Recursion & auto/register/static/extern",
                          "01_C_Programming · Part 4/7", "c_04")


def make_05_pointers_dma():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>5.1 Pointers, Pointer Arithmetic, Arrays &amp; Functions</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> A pointer is a variable storing the <strong>memory address</strong> of another variable (`int *p = &amp;x;`). All pointers on a 64-bit machine occupy <strong>8 bytes</strong> (4B on 32-bit), regardless of base type!</div>
    {svg_pointer_diagram()}
    <ul class='pts'>
      <li><strong>Pointer Arithmetic:</strong> Adding `k` to pointer `p` of type `T*` moves address by <code>k × sizeof(T)</code> bytes! Subtracting two pointers into the same array returns element count (`p2 - p1`), whereas adding two pointers (`p1 + p2`) is <strong>Illegal</strong>!</li>
      <li><strong>Array Decay Rule:</strong> Array name `arr` decays to `&amp;arr[0]` (a <strong>constant pointer</strong> — `arr++` is illegal, but `p++` on `int *p = arr` works!). Formula: <code>arr[i] ≡ *(arr + i) ≡ *(i + arr) ≡ i[arr]</code>!</li>
      <li><strong>Special Pointers:</strong> <code>NULL</code> (points nowhere), <code>void *</code> (generic pointer — must cast before dereference!), <strong>Dangling Pointer</strong> (points to freed memory!), <strong>Wild Pointer</strong> (uninitialized), <strong>Function Pointer</strong> (`int (*fp)(int, int) = add;`).</li>
    </ul>
    {highlight_cpp("""#include <stdio.h>
int add(int a, int b) { return a + b; }
int main() {
    int a[] = {10, 20, 30, 40};
    int *p = a;
    printf("*(p+2)=%d, 2[a]=%d, *p++=%d, next=%d\\n", *(p+2), 2[a], *p++, *p);
    int (*fn)(int, int) = add;          // Function pointer
    printf("fn(7, 8)=%d\\n", fn(7, 8));
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> `*(p+2)=30, 2[a]=30, *p++=10, next=20` · `fn(7, 8)=15` (Note: `printf` arg order right-to-left on some compilers; `*p++` returns `10` then moves `p` to `20`).</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>5.2 Dynamic Memory Allocation: <code>malloc</code>, <code>calloc</code>, <code>realloc</code>, <code>free</code></h2> {pbadge("IMP")}</div>
    <p><strong>Introduction:</strong> Dynamic Memory Allocation (<code>&lt;stdlib.h&gt;</code>) reserves Heap memory at <strong>runtime</strong> when data size isn't known at compile time (e.g., Linked Lists, dynamic arrays).</p>
    <table>
      <tr><th>Function</th><th>Syntax</th><th>Init Value</th><th>Exam Key Fact</th></tr>
      <tr><td><code>malloc(sz)</code></td><td><code>(int*)malloc(n * sizeof(int))</code></td><td><strong>Garbage</strong></td><td>Single arg (total bytes); faster; returns <code>NULL</code> on failure.</td></tr>
      <tr><td><code>calloc(n, sz)</code></td><td><code>(int*)calloc(n, sizeof(int))</code></td><td><strong>All Zero (0)</strong></td><td>Two args (count, elem size); slightly slower due to zeroing!</td></tr>
      <tr><td><code>realloc(p, sz)</code></td><td><code>(int*)realloc(p, new_bytes)</code></td><td>Preserves old</td><td>Resizes existing block (may move &amp; copy to new heap block!).</td></tr>
      <tr><td><code>free(p)</code></td><td><code>free(p); p = NULL;</code></td><td>Deallocates</td><td>Fails to call → <strong>Memory Leak</strong>; reuse without `p=NULL` → <strong>Dangling</strong>!</td></tr>
    </table>
    {highlight_cpp("""#include <stdio.h>
#include <stdlib.h>
int main() {
    int *arr = (int*)calloc(3, sizeof(int));    // [0, 0, 0]
    if (!arr) return 1;
    arr[0] = 10; arr[1] = 20;
    arr = (int*)realloc(arr, 5 * sizeof(int));  // Resize safely to 5 ints
    arr[3] = 40;
    printf("%d %d %d\\n", arr[0], arr[2], arr[3]);
    free(arr); arr = NULL;                      // Prevent dangling pointer!
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>10 0 40</code> (`arr[2]` remained 0 from `calloc`!).</div>
    <div class='mcq'><strong>Q1 <span class='tag-pyq'>[VERIFIED PYQ CONCEPT — TRE CS]</span>:</strong> If `int *p` holds address `1000` (`sizeof(int)=4`), what is `p + 3`?<br>
      A) 1003 &nbsp; B) 1006 &nbsp; C) 1012 &nbsp; D) 1004
      <div class='mcq-ans'>Ans: C) 1012 — `1000 + 3 × sizeof(int) = 1000 + 12 = 1012`.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which DMA function initializes all allocated bytes to zero?<br>
      A) malloc &nbsp; B) calloc &nbsp; C) realloc &nbsp; D) free
      <div class='mcq-ans'>Ans: B) calloc — "Contiguous Allocation" takes 2 arguments and zero-initializes memory.</div></div>
  </div>
  {REFS_C}"""
    return render_dsa_pdf(body, os.path.join(OUT_C, "05_Pointers_and_Dynamic_Memory.pdf"),
                          MOD, "05. Pointers, Arithmetic & Dynamic Memory (Heap)",
                          "Covers Topics 17–19 & 22: Pointer Math, Arrays/Function Ptrs, malloc/calloc/realloc/free & Leaks",
                          "01_C_Programming · Part 5/7", "c_05")


def make_06_struct_union_enum():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>6.1 Structures, Padding &amp; Unions</h2> {pbadge("HIGH")}</div>
    <div class='def-box'><strong>Definition:</strong> A <strong><code>struct</code></strong> groups heterogeneous variables where every member has its <strong>own separate memory</strong>. A <strong><code>union</code></strong> lets all members <strong>share the exact same memory space</strong> (only 1 member active at a time!).</div>
    <table>
      <tr><th>Aspect</th><th><code>struct</code></th><th><code>union</code></th></tr>
      <tr><td><strong>Memory Allocation</strong></td><td><code>Sum of member sizes + alignment padding</code></td><td><code>Size of largest member (+ tail alignment)</code></td></tr>
      <tr><td><strong>Active Members</strong></td><td>All members hold independent values simultaneously</td><td>Only the <strong>most recently written</strong> member is valid</td></tr>
      <tr><td><strong>Member Access</strong></td><td>Dot <code>s.id</code> (object) · Arrow <code>ptr-&gt;id</code> (pointer)</td><td>Same: <code>u.f</code> and <code>uptr-&gt;f</code></td></tr>
      <tr><td><strong>DSA Usage</strong></td><td>Linked List / Tree Nodes (`int data; struct Node *next;`)</td><td>Memory-constrained embedded registers / variant records</td></tr>
    </table>
    {highlight_cpp("""#include <stdio.h>
struct S { char c; int x; };    // Padding: 1 + 3(pad) + 4 = 8 bytes!
union U  { char c; int x; };    // Shared: max(1, 4) = 4 bytes!
int main() {
    union U u;
    u.x = 65;                   // Sets lowest byte to 65 ('A' on little-endian)
    printf("sizeof(S)=%zu sizeof(U)=%zu | u.x=%d u.c=%c\\n",
           sizeof(struct S), sizeof(union U), u.x, u.c);
    return 0;
}""")}
    <div class='io-box'><strong>Output (64-bit x86):</strong> <code>sizeof(S)=8 sizeof(U)=4 | u.x=65 u.c=A</code> (CPU aligns 4-byte `int` to 4-byte boundary via 3 padding bytes!).</div>
    <div class='trap-box'><strong>Self-Referential Struct Rule:</strong> A struct CANNOT contain an instance of itself (`struct Node next;` fails!), ONLY a <strong>pointer</strong> to itself (`struct Node *next;`) — foundation of Linked Lists &amp; Trees!</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>6.2 Enumerations (<code>enum</code>) &amp; Type Aliasing (<code>typedef</code>)</h2> {pbadge("MEDIUM")}</div>
    <p><strong>Explanation:</strong> <code>enum</code> assigns readable named integer constants starting at <code>0</code> by default (incrementing +1 unless overridden). <code>typedef</code> creates clean type aliases (does NOT create a new type, unlike `#define` which is pure text substitution!).</p>
    {highlight_cpp("""#include <stdio.h>
typedef struct Node { int val; struct Node *next; } Node;
enum Day { MON = 1, TUE, WED = 10, THU }; // TUE=2, THU=11!
int main() {
    Node n1 = {42, NULL};
    enum Day d = THU;
    printf("Node val=%d, THU=%d\\n", n1.val, d);
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>Node val=42, THU=11</code>.</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Assuming 1-byte `char`, 4-byte `int`, 8-byte `double` (no struct packing), what is `sizeof(union X {{ char c; int a; double d; }})`?<br>
      A) 13 &nbsp; B) 8 &nbsp; C) 16 &nbsp; D) 4
      <div class='mcq-ans'>Ans: B) 8 — A union allocates memory equal to its single largest member (`double` = 8 bytes).</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> What are values of `B` and `C` in `enum Color {{ A = 5, B, C = 1, D }};`?<br>
      A) 6, 1 &nbsp; B) 5, 1 &nbsp; C) 6, 7 &nbsp; D) 0, 1
      <div class='mcq-ans'>Ans: A) 6, 1 — Enum increments previous value by +1 unless explicitly reassigned (`D` becomes 2).</div></div>
  </div>
  {REFS_C}"""
    return render_dsa_pdf(body, os.path.join(OUT_C, "06_Structures_Unions_Enums_and_Typedef.pdf"),
                          MOD, "06. Structures, Unions, Enumerations & Typedef",
                          "Covers Topics 20–21: Struct Alignment/Padding, Shared Union Memory, Self-Referential Structs & enum/typedef",
                          "01_C_Programming · Part 6/7", "c_06")


def make_07_preproc_files_cli_debug():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>7.1 Preprocessor Directives, Parameterized Macros &amp; Common Traps</h2> {pbadge("HIGH")}</div>
    <p><strong>Introduction:</strong> Preprocessor lines start with `#` (NO trailing semicolon!) and execute BEFORE compilation. Common directives: `#include` (headers), `#define` (object &amp; function-like macros), `#ifdef / #ifndef / #endif` (include guards).</p>
    <div class='trap-box'><strong>Classic Macro Operator Trap!</strong> <code>#define SQ(x) x * x</code> called as <code>SQ(2 + 3)</code> expands literally to <code>2 + 3 * 2 + 3 = 11</code> (NOT 25!). Fix: ALWAYS wrap parameters AND outer expression: <code>#define SQ(x) ((x) * (x))</code>!</div>
    {highlight_cpp("""#include <stdio.h>
#define SQ(x) ((x) * (x))
int main() {
    printf("SQ(2+3)=%d | Line=%d\\n", SQ(2 + 3), __LINE__);
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>SQ(2+3)=25 | Line=4</code> (<code>__LINE__</code>, <code>__FILE__</code>, <code>__DATE__</code> are predefined ANSI macros!).</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>7.2 File Handling in C, Command-Line Args &amp; Debugging</h2> {pbadge("MEDIUM")}</div>
    <p><strong>File I/O (`FILE *fp`):</strong> Opens stream via <code>fopen("name", mode)</code>: <code>"r"</code> (NULL if missing), <code>"w"</code> (creates/truncates), <code>"a"</code> (appends), <code>"r+"/"w+"</code> (read+write), and binary <code>"rb"/"wb"</code> (`fread`/`fwrite`). Navigation: <code>ftell(fp)</code>, <code>fseek(fp, off, SEEK_SET|SEEK_CUR|SEEK_END)</code>, <code>rewind(fp)</code>, <code>fclose(fp)</code>.</p>
    <p><strong>Command-Line Arguments:</strong> <code>int main(int argc, char *argv[])</code> where <strong><code>argc</code></strong> = argument count (&gt;=1, `argv[0]` is program name!), and `argv[argc]` is always `NULL`.</p>
    <p><strong>3 Error Categories:</strong> <em>Compile-Time/Syntax</em> (missing `;`, bad type), <em>Linker Error</em> (undefined reference to `main`/function), <em>Runtime/Logical</em> (divide by 0, segfault NULL dereference, infinite loop). Debug with `gdb` / compiler `-Wall -Wextra`!</p>
    {highlight_cpp("""#include <stdio.h>
int main(int argc, char *argv[]) {
    FILE *fp = fopen("note.txt", "w");
    if (!fp) return 1;
    fprintf(fp, "Args=%d, Prog=%s\\n", argc, argv[0]);
    fclose(fp);
    return 0;
}""")}
    <div class='io-box'><strong>Run `./app hello`:</strong> `argc = 2`, `argv[0] = "./app"`, `argv[1] = "hello"`. Writes `Args=2, Prog=./app` into `note.txt`.</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Given `#define MUL(a,b) a*b`, what is `MUL(2+3, 4+1)`?<br>
      A) 25 &nbsp; B) 15 &nbsp; C) 11 &nbsp; D) 17
      <div class='mcq-ans'>Ans: B) 15 — Expands textually to `2 + 3 * 4 + 1 = 2 + 12 + 1 = 15`!</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> What is `argv[0]` when invoking `./dsa_test 10 20` from terminal?<br>
      A) `"10"` &nbsp; B) `"20"` &nbsp; C) `"./dsa_test"` &nbsp; D) `"3"`
      <div class='mcq-ans'>Ans: C) `"./dsa_test"` — `argv[0]` always holds the executable program name, and `argc == 3`.</div></div>
  </div>
  {REFS_C}"""
    return render_dsa_pdf(body, os.path.join(OUT_C, "07_Preprocessor_Files_CLI_and_Debugging.pdf"),
                          MOD, "07. Preprocessor Macros, File I/O, CLI Args & Debugging",
                          "Covers Topics 23–27: #define Macro Expansion Traps, fopen Modes, fseek/ftell, argc/argv & Errors",
                          "01_C_Programming · Part 7/7", "c_07")


def main():
    builders = [make_01_intro, make_02_ops_io_ctrl, make_03_arrays_strings,
                make_04_funcs_rec_storage, make_05_pointers_dma,
                make_06_struct_union_enum, make_07_preproc_files_cli_debug]
    for fn in builders:
        pages = fn()
        print(f"C PDF -> {fn.__name__}: {pages} pages")


if __name__ == "__main__":
    main()
