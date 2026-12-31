"""
Tier 1 Comprehensive 5-8 Page Cheat Book Builder (BPSC TRE 4.0):
  1. 1.Programming_and_OOP/Prog_OOP_Cheat.pdf      (7 Pages)
  2. 3.Operating_Systems/OS_Cheat.pdf               (6 Pages)
  3. 4.Computer_Networks/CN_Cheat.pdf               (7 Pages)
  4. 5.Database_Management_System/DBMS_Cheat.pdf    (6 Pages)
  5. 6.SQL/SQL_Cheat.pdf                            (5 Pages)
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
import prog_svgs
import os_svgs
import cn_svgs
import dbms_svgs
import sql_svgs


def spec_prog_oop() -> dict:
    # 7 full A4 pages covering M01-M15 (C, C++, Java, Python, OOP, Precedence, Pointers, Files & PYQs)
    p1 = (
        card("1.1 Language Paradigms, Translators & Problem Solving (M01–M02)", "MIMP",
             f"<div class='def-box'><b>Compiler vs Interpreter:</b> A <b>Compiler</b> (`gcc`, `g++`) scans an entire source file at once, builds fast object `.obj`/`.exe` code via the <b>Linker</b> and <b>Loader</b>, and lists all syntax bugs together. An <b>Interpreter</b> (`Python`) executes line-by-line, stopping at the first runtime/syntax error.</div>"
             f"<div class='svg-box'>{prog_svgs.svg_compilation_flowchart()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Generations &amp; Paradigms:</b> Machine (`0/1`) -&gt; Assembly (`MOV, ADD` via Assembler) -&gt; High-Level Procedural (`C` top-down) -&gt; <b>OOP (`C++, Java, Python` bottom-up objects)</b> -&gt; Functional (`lambda, map`, no shared mutable state).</li>"
             f"<li><b>Flowchart Symbols:</b> Oval = Start/Stop, Parallelogram = Input/Output, Rectangle = Process, Diamond = Decision Branch (`If?`).</li>"
             f"<li><b>3 Program Errors:</b> <b>Syntax</b> (caught before run, missing `;`), <b>Runtime</b> (`1/0`, `NULL` dereference), <b>Logical</b> (`Hardest!` runs cleanly yet calculates wrong result like `+` instead of `*`). Dry run catches off-by-one bugs early!</li>"
             f"</ul>",
             sub="Source -> Obj -> Linker -> Loader, Flowcharts & Errors")
    )

    p2 = (
        card("1.2 C Fundamentals, Operators, Precedence & Casting (M03)", "MIMP",
             f"<div class='fml-box'>Associativity Traps: Assignment `=`, Ternary `?:`, and Unary `++ -- ! sizeof` associate <b>Right-to-Left (R-&gt;L)</b>! Arithmetic &amp; Relational go <b>Left-to-Right (L-&gt;R)</b>.</div>"
             f"<table><tr><th>C Concept</th><th>Core Rule &amp; Worked Example</th><th>Exam Verdict</th><th>Priority</th></tr>"
             f"<tr><td><b>Types &amp; Specifiers</b></td><td>`int %d`, `float %f`, `double %lf` (scanf!), `char %c`, `str %s`</td><td>`sizeof('A')` = <b>`4` bytes in C</b> vs `1` in C++!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Implicit vs Explicit Cast</b></td><td>`7 / 2` gives `3`; `(float)7 / 2` promotes to `3.5`</td><td>Explicit `(type)` cast prevents truncation loss</td><td>{pb('MIMP')}</td></tr>"
             f"<tr><td><b>Short-Circuit &amp; Bitwise</b></td><td>`0 &amp;&amp; y++` skips `y++`! `12 &amp; 10 = 8`, `5 &lt;&lt; 2 = 20`, `5 ^ 5 = 0`</td><td>Left-shift `k` multiplies by `2^k`; XOR self = `0`</td><td>{pcluster()}</td></tr></table>"
             f"{codeblk('int a = 3, b = 5; printf(\"%d %d\", (a>b ? 10 : 20), 5 << 2);', '20 20', 'C')}",
             sub="Data Types, Casts, Short-Circuit Logic & Bitwise Ops")
        + card("1.3 C Loops, Switch Fall-Through, Recursion & Storage Classes (M04)", "MIMP",
               f"<ul class='pts'>"
               f"<li><b>Loops &amp; `switch`:</b> `for`/`while` check at entry (`0+` runs); `do-while` checks at exit (`>= 1` run always!). Missing `break;` in `switch` causes fall-through into the next `case`. `continue` jumps to the next iteration; `break` exits loop.</li>"
               f"<li><b>Call by Value vs Address:</b> Value passes copies (caller stays unchanged); passing `&amp;x` into `int *p` updates caller's variable directly!</li>"
               f"<li><b>4 Storage Classes (`PYQ`):</b> `auto` (Stack, garbage), `register` (CPU reg, <b>NO `&amp;x` address!</b>), <b>`static` (BSS/Data `0`, keeps value across function calls!)</b>, `extern` (cross-file global visibility, `0`).</li>"
               f"</ul>",
               sub="Entry vs Exit Loops, Call by Address, auto/static/extern/register")
    )

    p3 = (
        card("2.1 C Pointers, Arrays, Strings & Dynamic Heap (`malloc/calloc`) (M05)", "MIMP",
             f"<div class='svg-box'>{prog_svgs.svg_c_pointers_memory()}</div>"
             f"<table><tr><th>C Pointer / String API</th><th>Exact Meaning &amp; Memory Rule</th><th>Worked Trap / Example</th><th>Priority</th></tr>"
             f"<tr><td><b>Array Decay &amp; 2D Ptr</b></td><td>`arr[i] == *(arr + i)`; `m[r][c] == *(*(m+r)+c)`</td><td>`int *p[5]` (5 ptrs) != `int (*p)[5]` (ptr to 5-int array)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>`malloc` vs `calloc`</b></td><td>`malloc(bytes)` = garbage RAM · `calloc(n, sz)` = <b>zero-filled!</b></td><td>Always `free(p); p = NULL;` to block Dangling Ptr!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>`&lt;string.h&gt;`</b></td><td>`strlen` excludes `'\\0'`; `strcmp(a,b)==0` when equal</td><td>`char s[]=\"AB\"` -&gt; `strlen=2`, `sizeof=3`!</td><td>{pb('MIMP')}</td></tr></table>",
             sub="Pointer Math, Null/Wild/Dangling Pointers & Heap Functions")
        + card("2.2 Structures vs Unions, Preprocessor Macros & C File I/O (M06)", "MIMP",
               f"<ul class='pts'>"
               f"<li><b>`struct` vs `union` vs `enum`:</b> `struct` reserves RAM for ALL fields (`sum + padding`); <b>`union` overlays all fields in ONE block (`size = max member`)</b>. Access pointer fields via `p-&gt;id`. `enum` increments defaults `+1`.</li>"
               f"<li><b>Preprocessor Macro Trap:</b> `#define SQ(x) x*x` turns `SQ(3+2)` into `3+2*3+2 = 11`! Always wrap: `#define SQ(x) ((x)*(x))` (= `25`).</li>"
               f"<li><b>C Files (`&lt;stdio.h&gt;`):</b> `\"w\"` wipes existing file; `\"a\"` appends; `\"rb\"/\"wb\"` keep exact structs for `fread/fwrite`. Detect `EOF (-1)` using `int ch`. Cursor: `fseek(fp, off, SEEK_SET|CUR|END)`, `ftell(fp)`, `rewind(fp)` (= Byte 0).</li>"
               f"</ul>",
               sub="Memory Overlay, Safe Macros & Random File Seek/Tell")
    )

    p4 = (
        card("3.1 C++ Fundamentals & 4 OOP Pillars (M07–M08)", "MIMP",
             f"<div class='def-box'><b>OOP Pillars (`Easy Words`):</b> (1) <b>Encapsulation:</b> Wrap variables + methods safely inside a class (`private:` / Python `__bal`). (2) <b>Abstraction:</b> Expose essential buttons (`interface / = 0`) while hiding complex internals. (3) <b>Inheritance (`IS-A`):</b> Child reuses Base traits. (4) <b>Polymorphism:</b> One call runs object-specific behavior (`draw()`).</div>"
             f"<ul class='pts'>"
               f"<li><b>C++ Essentials (`Stroustrup 1979`):</b> `using namespace std;`, streams `cin &gt;&gt;` / `cout &lt;&lt;`, type-safe <b>`new` / `delete[]`</b> (auto-calls constructors/destructors!), <b>References (`int &amp;r = x`)</b> cannot be NULL/rebound, right-to-left Default Args, `inline` optimization hint, `std::string` dynamic strings. In C++, `struct` members default to `public` whereas `class` defaults to `private`.</li>"
               f"</ul>",
             sub="C vs C++, new/delete[], References & Procedural vs OOP")
        + card("3.2 Classes, Constructors, Destructors, `static` & `friend` (M09)", "MIMP",
               f"{codeblk('''class Acc {
    double bal; static int n;
public:
    Acc(double b=0): bal(b) { n++; }          // Init list sets fields cleanly
    Acc(const Acc &o): bal(o.bal) { n++; }    // Copy Ctor MUST take const ref!
    ~Acc() { n--; }                           // Destructor: 0 args, NO overload!
    static int count() { return n; }          // NO 'this' ptr inside static!
    friend void audit(const Acc &a);          // Reads private; NOT inherited!
};''', 'Shared n tracks live objects cleanly', 'C++')}"
               f"<ul class='pts'><li><b>Deep vs Shallow Copy:</b> Classes with heap `int *p` need custom Copy Ctor + `~Acc()` (`Deep Copy`) to avoid double-free crashes!</li></ul>",
               sub="this Pointer, Copy Constructor Rule & Destructor Constraints")
    )

    p5 = (
        card("4.1 Inheritance Hierarchy, Diamond Fix & Virtual Polymorphism (M10–M11)", "MIMP",
             f"<div class='svg-box'>{prog_svgs.svg_cpp_inheritance_vtable()}</div>"
             f"<table><tr><th>OOP Rule</th><th>Exact Behavior / Output Rule</th><th>Priority</th></tr>"
             f"<tr><td><b>Ctor / Dtor Order (`PYQ`)</b></td><td>`A -&gt; B -&gt; D`: Constructors run <b>Base-&gt;Derived</b>; Destructors reverse <b>`~D -&gt; ~B -&gt; ~A`</b>!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>`public/prot/priv` Inherit</b></td><td>`public`: stays; `protected`: public-&gt;prot; `private`: all-&gt;priv; Base `private` NEVER accessible directly!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Overload vs Override</b></td><td>Overload = diff params (Compile-time Early); <b>Override = same params + `virtual` (`vtable` Runtime!)</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>5 Non-Overloadable Ops</b></td><td><b>`::` (Scope), `.` (Dot), `.*`, `?:` (Ternary), `sizeof`</b>; `virtual ~Base()` prevents heap leaks!</td><td>{pb('MIMP')}</td></tr></table>",
             sub="5 Inheritance Forms, Virtual Base, IS-A vs HAS-A & Pure Virtual =0")
        + card("4.2 C++ Templates, Exception Handling & STL Core (M12)", "IMP",
               f"<ul class='pts'>"
               f"<li><b>Templates (`template &lt;typename T&gt;`):</b> Generates type-safe generic functions/classes at compile time (`maxVal&lt;int&gt;`).</li>"
               f"<li><b>Exceptions (`try / throw / catch`):</b> Specific `catch(int)` precedes catch-all <b>`catch(...)` (MUST be LAST!)</b>. Uncaught throws trigger `std::terminate()`.</li>"
               f"<li><b>3 STL Pillars:</b> Containers (`vector` `O(1)` index &amp; `.at()`, `list` linked, sorted `map`), Iterators (`begin()/end()`), Algorithms (`sort`).</li>"
               f"</ul>",
               sub="Generic Programming, Stack Unwinding & Vector/Map Overview")
    )

    p6 = (
        card("5.1 Java Fundamentals (JDK/JRE/JVM), Interfaces & Threads (M13)", "MIMP",
             f"<div class='svg-box'>{prog_svgs.svg_exception_and_java_jvm()}</div>"
             f"<ul class='pts'>"
               f"<li><b>Java Portability:</b> `javac` compiles `.java` to neutral `.class` Bytecode run by OS-specific JVM+JIT (`WORA`). <b>`JDK &gt; JRE &gt; JVM`</b>.</li>"
               f"<li><b>Java vs C++ &amp; OOP:</b> Garbage collected (no pointer math); <b>Single `extends`</b> + Multiple <b>`implements Interface`</b>; `String` is immutable (`s1.equals(s2)` tests text, `==` tests reference!); `final` blocks inheritance/override.</li>"
               f"<li><b>Exceptions &amp; Threads:</b> Checked (`IOException` needs `throws`/`try`) vs Unchecked (`NullPointerException`). Spawn thread via `new Thread(runnable).start()` (NEVER `.run()` directly!).</li>"
               f"</ul>",
             sub="Bytecode, String Pool, Checked vs Unchecked & Runnable.start()")
        + card("5.2 Python Internals: Mutability, Slicing, LEGB & File I/O (M14)", "MIMP",
               f"<div class='svg-box'>{prog_svgs.svg_python_memory_and_legb()}</div>"
               f"{codeblk('''def f(x, L=None):
    L = [] if L is None else L   # Avoid L=[] persistent mutation bug!
    L.append(x); return L
for i in range(3):
    if i == 1: break
else: print("Skipped on break!")''', 'Break skips else cleanly; L=None resets cleanly', 'Python')}"
               f"<ul class='pts'><li><b>Top Python Traps (`PYQ`):</b> `2**3**2 = 512` (R-&gt;L), `-7 // 2 = -4` (floor), `L.sort()` returns `None` (`sorted()` returns new list), `dict` keys must be immutable (`(5,)` tuple needs comma!), `with open(..., 'rb')` + `pickle.dump/load`, `csv newline=''`, OOP uses explicit `self`, `__init__`, `__x` name mangling &amp; `ABC/@abstractmethod`.</li></ul>",
               sub="is vs ==, Trailing Comma Tuples, for..else, pickle/csv & ABC")
    )

    p7 = (
        card("6.1 Verified Exam Master Matrix & Top 8 PYQ/Output Traps (M15)", "PYQ",
             mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "Output of Python `print(2 ** 3 ** 2, -7 // 2, 10 / 4)`?",
                  "<b>A) 512 -4 2.5</b> &nbsp; B) 64 -3 2 &nbsp; C) 512 -3 2.5 &nbsp; D) Error",
                  "A) `**` is Right-to-Left (`2**9=512`); `//` floors toward `-inf` (`-3.5 -&gt; -4`); `/` always returns float."),
                 ("MIMP", "BPSC TRE PYQ", "In C++, creating `Derived` inheriting `Base`: Constructor & Destructor order?",
                  "<b>A) Ctor Base-&gt;Der, Dtor Der-&gt;Base</b> &nbsp; B) Der-&gt;Base both &nbsp; C) Base-&gt;Der both &nbsp; D) Random",
                  "A) Base subobject builds first on construction and tears down last on destruction!"),
                 ("MIMP", "BPSC TRE PYQ", "`a = [1, 2]; b = [1, 2]; print(a == b, a is b)` outputs:",
                  "<b>A) True False</b> &nbsp; B) True True &nbsp; C) False False &nbsp; D) TypeError",
                  "A) `==` checks equal element values; `is` checks RAM identity `id(a)==id(b)`."),
                 ("MIMP", "C Tracing", "In C: `#define SQ(x) x*x` -&gt; `SQ(3+2)`, AND `static int c=0` called 3x (`++c`):",
                  "<b>A) 11 and 1 2 3</b> &nbsp; B) 25 and 1 1 1 &nbsp; C) 11 and 0 0 0 &nbsp; D) Compile Error",
                  "A) Unparenthesized macro expands `3+2*3+2=11`; `static` initializes to 0 once &amp; persists!"),
                 ("MIMP", "C++ vtable", "`Base *p = new Der(); p-&gt;f();` calls `Base::f()` instead of `Der::f()` when:",
                  "<b>A) `f()` lacks `virtual` in `Base`</b> &nbsp; B) `Base` is abstract &nbsp; C) Using `new` &nbsp; D) `Der` public",
                  "A) Non-virtual calls use Static Early Binding via pointer type `Base*`!"),
                 ("MIMP", "Python Trap", "Output: `for i in range(3): if i==1: break` followed by `else: print('OK')`?",
                  "<b>A) Nothing prints (`break` skips `else:`)</b> &nbsp; B) OK &nbsp; C) 0 1 OK &nbsp; D) IndentationError",
                  "A) `for..else` runs `else:` strictly upon normal loop exhaustion without `break`."),
                 ("MIMP", "C Memory", "Difference between `malloc(20)` vs `calloc(5, 4)`, &amp; what pointer `free(p)` leaves:",
                  "<b>A) `calloc` zero-fills; leaves Dangling ptr</b> &nbsp; B) `malloc` zero-fills &nbsp; C) Null ptr &nbsp; D) Wild ptr",
                  "A) Always set `p = NULL;` after `free(p)` to prevent dangling use-after-free bugs!"),
                 ("IMP", "Java & Py", "Correct Java hierarchy &amp; Python exception block running even after `return`?",
                  "<b>A) JDK &gt; JRE &gt; JVM &amp; `finally:`</b> &nbsp; B) JVM &gt; JDK &amp; `else:` &nbsp; C) `.run()` thread &nbsp; D) `else` always",
                  "A) `finally:` executes unconditionally even when returning from `try`/`except`!"),
             ]),
             sub="Must-Review Output Questions Before Exam Hall")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "1.Programming_and_OOP", "Prog_OOP_Cheat.pdf"),
        "subject": "Programming (C, C++, Java, Python) & OOP",
        "priority_label": "TIER 1 #1 • 13–14/80 Qs + STET U9",
        "title": "Programming (C, C++, Java, Python) & OOP — Complete Revision Cheat Book",
        "subtitle": "Translators, Flowcharts, C Pointers/Structs/Files, C++ OOP/vtable/STL, Java JVM, Python Traps & Top MCQs",
        "sections": [
            ("1. Language Paradigms, Compilers & Flowcharts", "1. Build & Flow", "MIMP", p1),
            ("2. C Operators, Storage Classes & Recursion", "2. C Ops & Storage", "MIMP", p2),
            ("3. C Pointers, Heap (malloc/calloc), Unions & Files", "3. Pointers & Files", "MIMP", p3),
            ("4. C++ Basics, 4 OOP Pillars, Ctors & Friend", "4. OOP & Ctors", "MIMP", p4),
            ("5. C++ Inheritance, Virtual vtable, Templates & STL", "5. Inherit & Virtual", "MIMP", p5),
            ("6. Java JDK/JVM & Python Mutability/LEGB", "6. Java & Python", "MIMP", p6),
            ("7. Master Comparisons & Top Output PYQs", "7. Top PYQs", "PYQ", p7),
        ],
    }


def spec_os() -> dict:
    # 6 full A4 pages for 3.Operating_Systems/OS_Cheat.pdf
    p1 = (
        card("1.1 OS Fundamentals, Kernel Types & Dual-Mode Protection", "MIMP",
             f"<div class='def-box'><b>Operating System:</b> System software acting as <b>Resource Manager</b> (CPU, RAM, I/O) and <b>Control Program</b>. Switches hardware via <b>System Calls (Traps)</b> between <b>User Mode (`mode=1`)</b> and privileged <b>Kernel Mode (`mode=0`)</b> so buggy apps cannot crash hardware.</div>"
             f"<div class='svg-box'>{os_svgs.svg_os_layers_and_dual_mode()}</div>"
             f"<table><tr><th>OS Type / Kernel</th><th>Core Idea &amp; Mechanism</th><th>Example / Trade-off</th><th>Priority</th></tr>"
             f"<tr><td><b>Batch vs Time-Sharing</b></td><td>Batch groups similar jobs offline; Time-Sharing slices CPU quanta interactively</td><td>Time-sharing enables multitasking response</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Real-Time OS (`RTOS`)</b></td><td><b>Hard RTOS:</b> zero missed deadlines (airbags) · <b>Soft RTOS:</b> minor delay OK</td><td>VxWorks, RTLinux; deterministic scheduling</td><td>{pb('MIMP')}</td></tr>"
             f"<tr><td><b>Monolithic vs Microkernel</b></td><td><b>Monolithic:</b> all drivers/FS in kernel space (`fast Linux`) · <b>Microkernel:</b> IPC msg passing (`QNX`)</td><td>Microkernel = modular/safer; slower IPC copies</td><td>{pb('IMP')}</td></tr>"
             f"<tr><td><b>Booting (`Cold vs Warm`)</b></td><td>BIOS/UEFI POST -&gt; MBR/GPT Bootloader (`GRUB`) -&gt; Kernel init</td><td>Cold = power-on POST; Warm = OS restart (`Ctrl+Alt+Del`)</td><td>{pb('IMP')}</td></tr></table>",
             sub="Dual Mode, Syscalls, RTOS, Monolithic vs Microkernel & Booting")
    )

    p2 = (
        card("2.1 Processes, PCB, States, Threads & Context Switching", "MIMP",
             f"<div class='svg-box'>{os_svgs.svg_process_states_and_pcb()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Process vs Thread:</b> Process = isolated unit with own code, data, heap &amp; PCB (heavy context switch); <b>Thread = lightweight CPU execution unit sharing code, data &amp; open files of the same process</b> (private Registers + Stack + PC!).</li>"
             f"<li><b>Schedulers:</b> <b>Long-Term (Job)</b> controls Degree of Multiprogramming (`Disk-&gt;Ready`); <b>Short-Term (CPU)</b> picks next ready process (`ms!`); <b>Medium-Term</b> swaps idle processes to disk (Ready/Blocked Suspend).</li>"
             f"<li><b>Zombie vs Orphan (`PYQ`):</b> <b>Zombie</b> = terminated child waiting for parent's `wait()` PCB cleanup; <b>Orphan</b> = running child whose parent died (adopted by `init/systemd` PID 1).</li>"
             f"<li><b>`fork()` Formula (`PYQ`):</b> `n` consecutive `fork()` calls yield <b>`2^n` total processes (`2^n - 1` children)</b>!</li>"
             f"</ul>",
             sub="7-State Process Diagram, Schedulers, Threads, Zombie/Orphan & fork()")
    )

    p3 = (
        card("3.1 CPU Scheduling Algorithms & Turnaround/Waiting Formulas", "MIMP",
             f"<div class='fml-box'>Mandatory Formulas: &nbsp; `TAT = CT - AT` (Completion - Arrival) &nbsp;|&nbsp; `WT = TAT - BT` (Wait Time) &nbsp;|&nbsp; `RT = First_CPU_Start - AT`</div>"
             f"<table><tr><th>Scheduler</th><th>Preemptive?</th><th>Selection Rule</th><th>Key Exam Property / Trap</th><th>Priority</th></tr>"
             f"<tr><td><b>FCFS</b></td><td>No</td><td>Lowest Arrival Time (`Queue`)</td><td>Simple, zero starvation, suffers <b>Convoy Effect</b>!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>SJF / SRTF</b></td><td>No / <b>Yes</b></td><td>Shortest Burst (`Remaining`)</td><td><b>Mathematically MINIMUM Avg Waiting Time!</b> Starves long jobs</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Priority</b></td><td>Optional</td><td>Highest Priority rank</td><td>Low-priority jobs starve -&gt; solved via <b>Aging</b> (`boost over time`)</td><td>{pb('MIMP')}</td></tr>"
             f"<tr><td><b>Round Robin (`RR`)</b></td><td><b>Yes (Quantum q)</b></td><td>Circular Queue time-slice `q`</td><td>Interactive time-sharing! Too small `q` -&gt; high context-switch overhead; huge `q` -&gt; behaves like FCFS</td><td>{pcluster()}</td></tr></table>"
             f"<div class='ex-box'><b>Quick RR Numerical:</b> `P1(BT=5), P2(BT=3)` arrive at `t=0` with `q=2`: Gantt `[0-2 P1 | 2-4 P2 | 4-6 P1 | 6-7 P2 | 7-8 P1]` -&gt; `CT(P1)=8, CT(P2)=7` -&gt; `TAT=(8+7)/2 = 7.5`, `WT=(3+4)/2 = 3.5`!</div>",
             sub="FCFS Convoy, SRTF Optimality, Aging, Round Robin & Worked Gantt")
        + card("3.2 Synchronization, Semaphores & Classical Concurrency", "MIMP",
               f"<div class='svg-box'>{os_svgs.svg_sync_critical_and_classical()}</div>"
               f"<ul class='pts'>"
               f"<li><b>3 Critical Section Requirements:</b> (1) Mutual Exclusion, (2) Progress, (3) Bounded Waiting.</li>"
               f"<li><b>Mutex vs Semaphore (`PYQ`):</b> Mutex = locking ownership (only locker unlocks); <b>Counting Semaphore</b> = integer counter with atomic `wait(P)` (`S--`) &amp; `signal(V)` (`S++`) tracking N identical resources. Binary Semaphore (`{{0, 1}}`).</li>"
               f"</ul>",
               sub="Mutual Exclusion, Producer-Consumer, Readers-Writers & Dining Philosophers")
    )

    p4 = (
        card("4.1 Deadlocks: 4 Coffman Conditions, Prevention & Banker's Safety", "MIMP",
             f"<div class='svg-box'>{os_svgs.svg_deadlock_rag_and_banker()}</div>"
             f"<ul class='pts'>"
             f"<li><b>4 Necessary Coffman Conditions (ALL 4 must hold!):</b> (1) <b>Mutual Exclusion</b>, (2) <b>Hold &amp; Wait</b>, (3) <b>No Preemption</b>, (4) <b>Circular Wait</b> (Prevent circular wait via ordered resource numbering!).</li>"
             f"<li><b>RAG Rule (`PYQ`):</b> Single-instance resources: Cycle = <b>Deadlock guaranteed!</b> Multi-instance resources: Cycle = Necessary, NOT sufficient.</li>"
             f"<li><b>Banker's Formula (`Max_Need` Check):</b> `Need = Max - Allocation`. Safe sequence exists if every process's `Need &lt;= Work`. Deadlock-free max resources formula for `k` processes needing `m` each: `R >= k*(m - 1) + 1`!</li>"
             f"</ul>",
             sub="RAG Cycles, Prevention/Avoidance/Detection & Deadlock-Free Resource Math")
        + card("4.2 Contiguous Memory: Fixed/Var Partitions, Fragmentation & Placement", "IMP",
               f"<ul class='pts'>"
               f"<li><b>Internal vs External Fragmentation:</b> <b>Internal</b> wastes unused bytes INSIDE an allocated fixed partition/page frame; <b>External</b> splits free RAM into tiny non-contiguous holes between variable jobs (solved via <b>Compaction</b> or <b>Paging</b>!).</li>"
               f"<li><b>Hole Fitting:</b> First Fit (fastest), <b>Best Fit</b> (smallest adequate hole -> tiny fragments), Worst Fit (largest leftover hole).</li>"
               f"</ul>",
               sub="Logical vs Physical Address, Internal vs External Fragmentation")
    )

    p5 = (
        card("5.1 Virtual Memory: Paging, Multi-Level Tables, TLB EMAT & Thrashing", "MIMP",
             f"<div class='svg-box'>{os_svgs.svg_paging_and_tlb()}</div>"
             f"<div class='fml-box'>Paging &amp; EMAT Math: `Page Table Entries = VAS / Page_Size` &nbsp;|&nbsp; `EMAT = h*(c + m) + (1 - h)*(c + 2m)` (`h = TLB hit, c = TLB time, m = RAM time`)</div>"
             f"<table><tr><th>Page Replacement</th><th>Evicts Which Page?</th><th>Exam Trait / Belady's Anomaly (`PYQ`)</th><th>Priority</th></tr>"
             f"<tr><td><b>FIFO</b></td><td>Oldest loaded frame</td><td>Simple queue; <b>SUFFERS Belady's Anomaly</b> (more frames -&gt; MORE faults!)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Optimal (`OPT`)</b></td><td>Not used longest in FUTURE</td><td>Lowest possible page faults (Theoretical benchmark — impossible online)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>LRU</b></td><td>Not used longest in PAST</td><td>Stack algorithm (`ZERO Belady's Anomaly!`), approximates Optimal well</td><td>{pcluster()}</td></tr></table>"
             f"<ul class='pts'><li><b>Thrashing:</b> CPU spends more time swapping pages than executing! Fix via <b>Working Set Model</b> (Denning) or lowering multiprogramming degree. Segmentation supports user logical views (`Code/Stack/Heap`).</li></ul>",
             sub="Paging EMAT, TLB Hit Ratio, FIFO Belady Anomaly, LRU & Working Set")
    )

    p6 = (
        card("6.1 File Allocation, UNIX Inodes, Disk Scheduling & Top Exam PYQs", "MIMP",
             f"<div class='svg-box'>{os_svgs.svg_files_inode_and_disk()}</div>"
             f"<table><tr><th>Disk / File Concept</th><th>Core Mechanism &amp; Formula</th><th>Key Exam Verdict</th><th>Priority</th></tr>"
             f"<tr><td><b>Contiguous / Linked / Indexed</b></td><td>Contig (fast sequential, ext frag) · Linked (`FAT` slow random) · Indexed (`Inode`)</td><td>UNIX <b>Inode</b> supports direct + indirect blocks fast!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>FCFS / SSTF / SCAN / C-SCAN</b></td><td><b>SCAN (Elevator)</b> sweeps end-to-end; <b>C-SCAN</b> returns to `0` (`uniform wait`)</td><td><b>SSTF</b> minimizes average seek, yet can starve far tracks</td><td>{pcluster()}</td></tr></table>"
             + mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "With `n = 3` sequential `fork()` calls, how many total processes (including original parent) run?",
                  "<b>A) 8 (`2^3`)</b> &nbsp; B) 6 &nbsp; C) 3 &nbsp; D) 7",
                  "A) `2^3 = 8` processes total (`7` newly created child processes)."),
                 ("MIMP", "GATE / TRE", "Which page replacement algorithm exhibits Belady's Anomaly (`more frames -> more page faults`)?",
                  "<b>A) FIFO</b> &nbsp; B) LRU &nbsp; C) Optimal &nbsp; D) All algorithms",
                  "A) Stack algorithms (LRU, Optimal) NEVER suffer Belady's Anomaly; FIFO can!"),
                 ("MIMP", "OS Scheduling", "Which CPU algorithm yields minimum average waiting time & which suffers Convoy Effect?",
                  "<b>A) SRTF/SJF &amp; FCFS</b> &nbsp; B) RR &amp; Priority &nbsp; C) FCFS &amp; SJF &nbsp; D) Priority &amp; RR",
                  "A) SJF/SRTF provably minimizes avg waiting; FCFS stalls short jobs behind long CPU bursts."),
                 ("MIMP", "Memory / Deadlock", "4 processes each need max 3 tape drives. Minimum drives guaranteeing zero deadlock?",
                  "<b>A) 9 (`4*(3-1)+1`)</b> &nbsp; B) 12 &nbsp; C) 4 &nbsp; D) 8",
                  "A) `k*(m-1)+1 = 4*2+1 = 9`: even if all 4 hold 2 each (8), 1 free drive lets one finish!"),
             ]),
             sub="UNIX Inodes, SCAN vs C-SCAN Disk Seek & Verified OS Exam MCQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "3.Operating_Systems", "OS_Cheat.pdf"),
        "subject": "Operating Systems (OS)",
        "priority_label": "TIER 1 • HIGH-WEIGHTAGE PYQ",
        "title": "Operating Systems (OS) — Complete Quick Revision Cheat Book",
        "subtitle": "Kernels, PCBs/Threads, Scheduling Gantt & Formulas, Semaphores, Deadlocks/Banker, Virtual Memory & Disks",
        "sections": [
            ("1. OS Architecture, Kernels & Dual Mode", "1. OS & Kernels", "MIMP", p1),
            ("2. Processes, PCB, Threads & fork()", "2. Proc & Threads", "MIMP", p2),
            ("3. CPU Scheduling, Critical Section & Semaphores", "3. Sched & Sync", "MIMP", p3),
            ("4. Deadlocks, Banker's & Partitioning", "4. Deadlocks", "MIMP", p4),
            ("5. Paging, TLB EMAT, Replacement & Thrashing", "5. Virtual Mem", "MIMP", p5),
            ("6. File Allocation, Disk Scheduling & Top PYQs", "6. Disk & PYQs", "PYQ", p6),
        ],
    }


def spec_cn() -> dict:
    # 7 full A4 pages for 4.Computer_Networks/CN_Cheat.pdf
    p1 = (
        card("1.1 Data Communication, Transmission Modes & Network Topologies", "MIMP",
             f"<div class='svg-box'>{cn_svgs.svg_data_comm_and_topologies()}</div>"
             f"<div class='fml-box'>Full-Mesh Links Formula (`PYQ`): &nbsp; Links = `N*(N - 1)/2` &nbsp;|&nbsp; Ports per Node = `N - 1` &nbsp;|&nbsp; (e.g., `N = 6 -&gt; 15 links, 5 ports each`)</div>"
             f"<ul class='pts'>"
             f"<li><b>Simplex / Half-Duplex / Full-Duplex:</b> One-way (Keyboard/TV) · Alternating two-way (Walkie-Talkie) · Simultaneous two-way (Phone/Switched Ethernet).</li>"
             f"<li><b>Topologies:</b> <b>Mesh</b> (fault-tolerant, `O(N^2)` cost), <b>Star</b> (Switch hub; central SPOF), <b>Bus</b> (single backbone coax + terminators), <b>Ring</b> (Token passing), <b>Tree/Hybrid</b>.</li>"
             f"<li><b>Scale:</b> PAN (Bluetooth) &lt; LAN (Ethernet/Wi-Fi) &lt; MAN (Cable city) &lt; WAN (Internet). Bandwidth (`bps`) vs Latency (`Prop + Trans + Queue + Proc`).</li>"
             f"</ul>",
             sub="Mesh N(N-1)/2, Simplex/Half/Full-Duplex, Star/Bus/Ring & Delays")
    )

    p2 = (
        card("2.1 OSI 7-Layer vs TCP/IP 4-Layer Architecture & Encapsulation", "MIMP",
             f"<div class='svg-box'>{cn_svgs.svg_osi_and_tcpip_encapsulation()}</div>"
             f"<table><tr><th>OSI Layer (#)</th><th>PDU Name (`PYQ`)</th><th>Key Devices &amp; Core Protocols</th><th>Priority</th></tr>"
             f"<tr><td><b>7-5. App / Pres / Sess</b></td><td>Data / Message</td><td><b>Gateway</b> · HTTP/HTTPS, FTP, SMTP, DNS, DHCP, SSL/TLS</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>4. Transport</b></td><td><b>Segment / Datagram</b></td><td>End-to-End Port Addressing · <b>TCP</b> (Reliable), <b>UDP</b> (Fast)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>3. Network</b></td><td><b>Packet</b></td><td><b>Router, Layer-3 Switch</b> · IPv4, IPv6, ICMP, ARP, RIP/OSPF/BGP</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>2. Data Link</b></td><td><b>Frame</b></td><td><b>Switch, Bridge, NIC</b> (`MAC 48-bit`) · Ethernet, PPP, CSMA/CD, CRC</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>1. Physical</b></td><td><b>Bits (`0/1`)</b></td><td><b>Hub, Repeater</b> · Twisted Pair/Coax/Optical Fiber, Modulation</td><td>{pb('MIMP')}</td></tr></table>",
             sub="PDU Names (Bits->Frame->Packet->Segment), Devices & Protocols per Layer")
    )

    p3 = (
        card("3.1 Error Control (Parity/CRC/Hamming), Flow Control & MAC Protocols", "MIMP",
             f"<div class='svg-box'>{cn_svgs.svg_multiplexing_and_crc_hamming()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Hamming Distance (`d_min`) Formulas (`PYQ`):</b> Detect up to `s` bit errors: <b>`d_min &gt;= s + 1`</b>; Correct `t` errors: <b>`d_min &gt;= 2t + 1`</b>! Parity bits `r` for `m` data bits: <b>`2^r &gt;= m + r + 1`</b> (`m=4 -&gt; r=3` in Hamming(7,4)!).</li>"
             f"<li><b>ARQ Sliding Window Efficiency:</b> Stop-and-Wait (`W=1`), Go-Back-N (`max 2^k - 1`), Selective Repeat (`max 2^(k-1)`!).</li>"
             f"<li><b>MAC Protocols:</b> Slotted ALOHA max throughput `36.8%` (`1/e`) vs Pure ALOHA `18.4%` (`1/2e`). Wired Ethernet = <b>CSMA/CD</b> (Collision Detection + Binary Backoff); Wi-Fi 802.11 = <b>CSMA/CA</b> (Collision Avoidance + RTS/CTS!).</li>"
             f"</ul>",
             sub="Hamming 2^r>=m+r+1, CRC Polynomial, Go-Back-N vs SR & CSMA/CD vs CA")
    )

    p4 = (
        card("4.1 IPv4 Classes, Header Fields, CIDR Subnetting & IPv6", "MIMP",
             f"<div class='svg-box'>{cn_svgs.svg_subnetting_and_fragmentation()}</div>"
             f"<table><tr><th>IPv4 Class</th><th>1st Octet Range</th><th>Default Mask (`/`)</th><th>Usable Hosts (`2^h - 2`) &amp; Private Block</th></tr>"
             f"<tr><td><b>Class A</b></td><td>`1 – 126` (`127` Loopback!)</td><td>`/8` (`255.0.0.0`)</td><td>`2^24 - 2 = 16,777,214` · Private: `10.0.0.0/8`</td></tr>"
             f"<tr><td><b>Class B</b></td><td>`128 – 191`</td><td>`/16` (`255.255.0.0`)</td><td>`2^16 - 2 = 65,534` · Private: `172.16.0.0/12`</td></tr>"
             f"<tr><td><b>Class C</b></td><td>`192 – 223`</td><td>`/24` (`255.255.255.0`)</td><td>`2^8 - 2 = 254` · Private: `192.168.0.0/16`</td></tr>"
             f"<tr><td><b>Class D / E</b></td><td>`224–239` (D) · `240–255` (E)</td><td>No subnet mask</td><td>D = Multicast · E = Experimental/Research</td></tr></table>"
             f"<ul class='pts'><li><b>IPv4 (`32-bit`, TTL, Fragment Offset in `8-byte` units) vs IPv6 (`128-bit` Hex colons, fixed 40B header, NO router fragmentation, NO checksum!).</b> <b>ARP</b> maps `IP -&gt; MAC` (broadcast req, unicast reply); <b>NAT</b> maps private LAN IPs to public ISP IP.</li></ul>",
             sub="Classes A-E, Loopback 127.0.0.1, Private IPs, CIDR 2^h-2, IPv6 & ARP/NAT")
    )

    p5 = (
        card("5.1 Routing Algorithms: Distance Vector (RIP) vs Link State (OSPF) vs BGP", "MIMP",
             f"<div class='svg-box'>{cn_svgs.svg_routing_and_devices()}</div>"
             f"<table><tr><th>Protocol</th><th>Algorithm &amp; Scope</th><th>Metric &amp; Port / Transport</th><th>Key Exam Trait</th></tr>"
             f"<tr><td><b>RIP</b></td><td>Distance Vector (Bellman-Ford, Intra-AS)</td><td>Hop Count (<b>Max 15</b>; `16 = inf`) · UDP 520</td><td>Suffers <b>Count-to-Infinity</b> (Split Horizon fix)</td></tr>"
             f"<tr><td><b>OSPF</b></td><td>Link State (<b>Dijkstra SPF</b>, Intra-AS)</td><td>Bandwidth Cost · IP Proto 89</td><td>Fast convergence via LSA floods; no loops!</td></tr>"
             f"<tr><td><b>BGP</b></td><td>Path Vector (<b>Inter-AS</b> Internet!)</td><td>AS-Path / Policy · <b>TCP Port 179</b></td><td>Backbone routing glue between ISPs!</td></tr></table>",
             sub="Bellman-Ford Count-to-Infinity, Dijkstra OSPF & Internet BGP")
        + card("5.2 Transport Layer: TCP vs UDP, 3-Way Handshake & Congestion Control", "MIMP",
               f"<div class='svg-box'>{cn_svgs.svg_tcp_udp_and_handshakes()}</div>"
               f"<ul class='pts'>"
               f"<li><b>TCP (`20B+` hdr) vs UDP (`8B` hdr):</b> TCP = Connection-oriented (`SYN -&gt; SYN-ACK -&gt; ACK`), Ordered, Byte-stream, Flow Control (Sliding Window) &amp; Congestion Control (Slow Start exponential `cwnd*2` until `ssthresh`, AIMD, Triple-Dup-ACK Fast Retransmit). UDP = Connectionless fast datagrams (`DNS, DHCP, VoIP, Video`).</li>"
               f"</ul>",
               sub="3-Way Handshake, Flow vs Congestion (AIMD), TCP 20B vs UDP 8B")
    )

    p6 = (
        card("6.1 Application Protocols (DNS, HTTP/S, DHCP, Email) & Port Cheat Sheet", "MIMP",
             f"<table><tr><th>Protocol</th><th>Port (`Transport`)</th><th>Core Role &amp; Critical Exam Fact</th><th>Priority</th></tr>"
             f"<tr><td><b>FTP / SSH / Telnet</b></td><td>`20-21 (TCP)` / `22` / `23`</td><td>FTP Data/Ctrl (plaintext) · SSH encrypted shell · Telnet plaintext</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>SMTP / POP3 / IMAP</b></td><td>`25 (587)` / `110` / `143`</td><td>SMTP <b>Pushes</b> mail; POP3 downloads+deletes; <b>IMAP syncs server folders</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>DNS &amp; DHCP</b></td><td>`53 (UDP/TCP)` · `67/68 (UDP)`</td><td>DNS `Name -&gt; IP`; DHCP <b>DORA</b> (`Discover, Offer, Request, Ack`) dynamic IP!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>HTTP / HTTPS / SNMP</b></td><td>`80` / `443 (TLS)` / `161-162`</td><td>HTTP Stateless (`GET/POST`); HTTPS encrypts; SNMP manages network gear</td><td>{pcluster()}</td></tr></table>",
             sub="Must-Memorize TCP/UDP Port Numbers & Email Push/Pull Roles")
        + card("6.2 Network Security: CIA, RSA/AES, TLS, Firewalls & Attacks", "MIMP",
               f"<ul class='pts'>"
               f"<li><b>Symmetric (`AES/DES`, 1 shared key) vs Asymmetric (`RSA/ECC`, Public+Private):</b> TLS hybrid uses RSA/ECDHE for session key exchange + AES for fast bulk traffic. <b>Digital Signature:</b> Hash signed with <b>Sender's Private Key</b> guarantees Integrity + Non-Repudiation.</li>"
               f"<li><b>Defenses &amp; Threats:</b> Firewalls (Packet Filter Layer 3/4, Stateful, Proxy/WAF Layer 7, <b>DMZ</b>), IDS/IPS, VPN (IPsec), Phishing, MitM, DoS/DDoS (`SYN Flood`).</li>"
               f"</ul>",
               sub="Symmetric vs Asymmetric Keys, Signatures, DMZ & SYN Flood")
    )

    p7 = (
        card("7.1 Numerical Formulas & Top 8 Verified BPSC TRE Computer Network PYQs", "PYQ",
             f"<div class='fml-box'>Quick Formulas: &nbsp; `Trans Delay = L / B` &nbsp;|&nbsp; `Prop Delay = d / v` &nbsp;|&nbsp; `Bitrate = 2*B*log2(L)` (Nyquist) &nbsp;|&nbsp; `C = B*log2(1 + SNR)` (Shannon)</div>"
             + mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "In a fully connected Mesh network of `8` routers, how many duplex links &amp; ports/router are needed?",
                  "<b>A) 28 links &amp; 7 ports</b> &nbsp; B) 56 &amp; 8 &nbsp; C) 28 &amp; 8 &nbsp; D) 64 &amp; 7",
                  "A) Links = `8*7/2 = 28`; Ports per node = `8 - 1 = 7`."),
                 ("MIMP", "BPSC TRE PYQ", "Which OSI Layer performs IP logical routing (`Packets`) vs MAC physical framing (`Frames`)?",
                  "<b>A) Network (L3) &amp; Data Link (L2)</b> &nbsp; B) Transport &amp; Physical &nbsp; C) Session &amp; App &nbsp; D) L1 &amp; L7",
                  "A) Router works at Layer 3 (Packets); Switch works at Layer 2 (Frames + MAC)."),
                 ("MIMP", "GATE / TRE", "Subnet `/26` (`255.255.255.192`) divides a Class C network into how many subnets &amp; usable hosts/subnet?",
                  "<b>A) 4 subnets &amp; 62 usable hosts</b> &nbsp; B) 2 &amp; 126 &nbsp; C) 8 &amp; 30 &nbsp; D) 4 &amp; 64",
                  "A) `26 - 24 = 2` subnet bits (`2^2 = 4` subnets); `32 - 26 = 6` host bits (`2^6 - 2 = 62`)."),
                 ("MIMP", "Error Control", "Minimum Hamming Distance `d_min` to CORRECT all `2-bit` errors cleanly?",
                  "<b>A) `5` (`2*2 + 1`)</b> &nbsp; B) `3` &nbsp; C) `4` &nbsp; D) `2`",
                  "A) Error detection needs `s+1`, single/multi-bit correction strictly needs `2t + 1`!"),
                 ("MIMP", "Protocols", "Which protocol maps `IP -&gt; MAC` on a LAN &amp; which assigns IPs dynamically (`DORA`)?",
                  "<b>A) ARP &amp; DHCP</b> &nbsp; B) DNS &amp; FTP &nbsp; C) ICMP &amp; SMTP &nbsp; D) BGP &amp; RARP",
                  "A) ARP broadcasts IP asking for MAC; DHCP leases IP/Mask/Gateway/DNS via UDP 67/68."),
                 ("MIMP", "Transport", "Why does DNS standard lookup normally use UDP (`53`) while Web browsing uses TCP (`443`)?",
                  "<b>A) Short 1-packet low-latency query vs reliable multi-packet byte stream</b> &nbsp; B) UDP encrypts DNS &nbsp; C) TCP lacks ports &nbsp; D) No reason",
                  "A) UDP skips 3-way handshake overhead for tiny requests; zone transfers >512B use TCP."),
                 ("IMP", "Routing", "Max valid hop count in RIP before destination is treated as unreachable (`infinity`)?",
                  "<b>A) 15 (`16 = unreachable`)</b> &nbsp; B) 255 &nbsp; C) 64 &nbsp; D) 30",
                  "A) RIP restricts network diameter to 15 hops to bound Bellman-Ford convergence."),
                 ("IMP", "MAC / Wi-Fi", "Wired IEEE 802.3 Ethernet vs Wireless IEEE 802.11 Wi-Fi channel access:",
                  "<b>A) CSMA/CD vs CSMA/CA</b> &nbsp; B) CSMA/CA vs CSMA/CD &nbsp; C) Token Ring vs ALOHA &nbsp; D) FDMA vs TDMA",
                  "A) Wireless transceivers cannot listen while transmitting, hence Collision Avoidance (`RTS/CTS`)."),
             ]),
             sub="Key Channel Formulas + Verified CN PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "4.Computer_Networks", "CN_Cheat.pdf"),
        "subject": "Computer Networks (CN)",
        "priority_label": "TIER 1 • HIGH-WEIGHTAGE PYQ",
        "title": "Computer Networks (CN) — Complete Quick Revision Cheat Book",
        "subtitle": "Topologies, OSI vs TCP/IP, CRC/Hamming, CSMA/CD-CA, IPv4 Subnetting/IPv6, RIP/OSPF/BGP, TCP/UDP & Ports",
        "sections": [
            ("1. Data Comm, Duplex & Topologies", "1. Topologies", "MIMP", p1),
            ("2. OSI 7-Layer vs TCP/IP & PDUs", "2. OSI/TCP-IP", "MIMP", p2),
            ("3. CRC, Hamming, ARQ & MAC (CD/CA)", "3. Error & MAC", "MIMP", p3),
            ("4. IPv4 Classes, CIDR Subnetting & IPv6", "4. IP & Subnet", "MIMP", p4),
            ("5. Routing (RIP/OSPF/BGP) & TCP/UDP", "5. Routing/TCP", "MIMP", p5),
            ("6. App Protocols, Ports & Security", "6. Ports & Sec", "MIMP", p6),
            ("7. Formulas & Top CN Exam PYQs", "7. Top PYQs", "PYQ", p7),
        ],
    }


def spec_dbms() -> dict:
    # 6 full A4 pages for 5.Database_Management_System/DBMS_Cheat.pdf
    p1 = (
        card("1.1 DBMS Advantages, 3-Schema Architecture & Data Independence", "MIMP",
             f"<div class='def-box'><b>DBMS vs File System:</b> DBMS eliminates redundant copies, enforces integrity constraints, supports concurrent multi-user ACID access, and provides <b>Data Independence</b> (changing storage files without rewriting SQL queries!).</div>"
             f"<div class='svg-box'>{dbms_svgs.svg_3schema_and_3tier()}</div>"
             f"<ul class='pts'>"
             f"<li><b>Three-Schema Levels:</b> <b>External (View)</b> hides sensitive columns per role -&gt; <b>Conceptual (Logical)</b> defines full tables, types &amp; keys -&gt; <b>Internal (Physical)</b> manages B+ Tree files &amp; byte blocks.</li>"
             f"<li><b>Logical vs Physical Independence (`PYQ`):</b> <b>Logical</b> = change conceptual schema without breaking external views (`harder!`); <b>Physical</b> = change indexes/storage paths without altering logical tables.</li>"
             f"<li><b>Data Models:</b> Relational (Tables/Rows), ER (Entities/Relations), Hierarchical (1:N Tree), Network (M:N Graph), NoSQL (Document/Key-Value/Graph).</li>"
             f"</ul>",
             sub="3-Schema Levels, Logical vs Physical Independence & Data Models")
    )

    p2 = (
        card("2.1 ER / EER Model, Participation & ER-to-Relational Table Rules", "MIMP",
             f"<div class='svg-box'>{dbms_svgs.svg_data_models_and_er()}</div>"
             f"<table><tr><th>ER Concept / Mapping</th><th>Exact Diagram Notation &amp; Relational Table Rule</th><th>Priority</th></tr>"
             f"<tr><td><b>Attributes</b></td><td>Oval = Simple · Double Oval = Multi-valued (<b>separate table!</b>) · Dashed Oval = Derived (`age`)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Weak Entity</b></td><td><b>Double Rectangle + Double Diamond</b> (`no own full key!`): uses Owner PK + Partial Discriminator</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>1:1, 1:N, M:N Table Count (`PYQ`)</b></td><td>1:1 &amp; 1:N merge FK into `1`/total side -&gt; <b>0 extra table!</b> <b>M:N STRICTLY requires its own Junction table!</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>EER Generalization / ISA</b></td><td>Specialization (Top-Down `Emp-&gt;Eng/Mgr`) vs Generalization (Bottom-Up); Total/Disjoint</td><td>{pb('IMP')}</td></tr></table>",
             sub="Weak Entities, Multi-Valued Tables, 1:N Merge & M:N Junction Rule")
        + card("2.2 Relational Keys & Referential Integrity Constraints", "MIMP",
               f"<ul class='pts'>"
               f"<li><b>Key Hierarchy (`PYQ`):</b> <b>Super Key</b> (`uniquely identifies rows`, max count `2^(n-1)` if 1 single-col CK!) -&gt; <b>Candidate Key</b> (Minimal Super Key, NO proper subset is SK!) -&gt; <b>Primary Key</b> (`chosen CK`, <b>NOT NULL + UNIQUE</b>) -&gt; Alternate Key (other CKs).</li>"
               f"<li><b>Foreign Key &amp; Referential Integrity:</b> References a Parent's PK/Unique key (FK <b>CAN be NULL &amp; duplicate</b> unless constrained!). Parent `DELETE/UPDATE` triggers `CASCADE`, `SET NULL`, or `RESTRICT`.</li>"
               f"</ul>",
               sub="Super Key Counting Formula 2^(n-k), Candidate Keys & Foreign Key Rules")
    )

    p3 = (
        card("3.1 Relational Algebra (`σ π ⋈ ÷`) & Tuple/Domain Relational Calculus", "MIMP",
             f"<table><tr><th>Operator / Calculus</th><th>Notation &amp; Exact Behavior</th><th>Exam Property / Duplicate Trap</th></tr>"
             f"<tr><td><b>Select (`σ`) &amp; Project (`π`)</b></td><td>`σ_cond(R)` filters ROWS (horizontal) · `π_cols(R)` picks COLUMNS (vertical)</td><td>Relational Algebra `π` <b>auto-removes duplicates</b> (unlike SQL `SELECT`!)</td></tr>"
             f"<tr><td><b>Cartesian (`×`) &amp; Joins (`⋈`)</b></td><td>`|R × S| = |R| * |S|` rows · Natural Join matches common cols + deduplicates!</td><td>Outer Joins (`Left, Right, Full`) preserve unmatched NULLs</td></tr>"
             f"<tr><td><b>Division (`R ÷ S`, `PYQ`)</b></td><td>Finds `A` paired with <b>EVERY (`ALL`)</b> `B` in `S` (`'students enrolled in ALL courses'`)</td><td>Implemented via `π_A(R) - π_A((π_A(R)×S) - R)`!</td></tr>"
             f"<tr><td><b>TRC vs DRC</b></td><td>Declarative non-procedural: TRC `{{ t | P(t) }}` (tuple vars) vs DRC `{{&lt;x,y&gt; | P(x,y)}}`</td><td>SQL queries are closer to TRC (`what`, not `how`!)</td></tr></table>",
             sub="Select/Project Duplicates, Division 'ALL', Natural Join & TRC/DRC")
        + card("3.2 Functional Dependencies (FDs), Armstrong's Axioms & Attribute Closure", "MIMP",
               f"<div class='fml-box'>Armstrong Primary Rules: Reflexive (`Y subseteq X =&gt; X-&gt;Y`) · Augmentation (`X-&gt;Y =&gt; XZ-&gt;YZ`) · Transitive (`X-&gt;Y, Y-&gt;Z =&gt; X-&gt;Z`) + Union/Decomp</div>"
               f"<ul class='pts'><li><b>Finding Candidate Keys (`X+` Closure):</b> Attributes missing on RHS of ALL non-trivial FDs MUST belong to EVERY Candidate Key! Compute `(Key)+`: if it reaches ALL attributes of `R`, it's a Super Key.</li></ul>",
               sub="Reflexive, Augmentation, Transitive, Equivalence & Candidate Key Finder")
    )

    p4 = (
        card("4.1 Normalization (1NF -&gt; BCNF -&gt; 4NF/5NF) & Decomposition Laws", "MIMP",
             f"<div class='svg-box'>{dbms_svgs.svg_rel_norm_and_txn()}</div>"
             f"<table><tr><th>Normal Form</th><th>Eliminates What Anomaly?</th><th>Exact Formal Test (`X -&gt; Y`, non-trivial)</th><th>Priority</th></tr>"
             f"<tr><td><b>1NF</b></td><td>Multi-valued / nested arrays</td><td>Every attribute holds <b>atomic scalar values</b> only</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>2NF</b></td><td><b>Partial Dependency</b></td><td>No non-prime attr depends on <b>proper subset of Candidate Key</b>! (Single-col CK auto-2NF!)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>3NF</b></td><td><b>Transitive Dependency</b></td><td>Either `X` is Super Key <b>OR `Y` is Prime</b> (Always Lossless + Dep-Preserving!)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>BCNF (`PYQ`)</b></td><td>Every non-trivial FD violation</td><td><b>`X` MUST be a Super Key for EVERY non-trivial `X -&gt; Y`!</b> (Strictest FD form; may lose FD!)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>4NF / 5NF</b></td><td>Multi-Valued (`X -&gt;&gt; Y`) / Join Dep</td><td>4NF fixes independent multi-valued pairs; 5NF (`PJNF`) fixes lossless 3-way joins</td><td>{pb('IMP')}</td></tr></table>"
             f"<div class='fml-box'>Lossless Join Rule (`R1, R2`): `(R1 ∩ R2) -&gt; R1` OR `(R1 ∩ R2) -&gt; R2` (Common attribute MUST be Super Key of at least ONE piece!)</div>",
             sub="Partial vs Transitive vs BCNF Test, 4NF/5NF & Lossless Join Test")
    )

    p5 = (
        card("5.1 Transactions (ACID), Conflict Serializability & Lock Protocols (2PL)", "MIMP",
             f"<div class='svg-box'>{dbms_svgs.svg_precedence_waitfor_2pl()}</div>"
             f"<ul class='pts'>"
             f"<li><b>ACID Guarantees:</b> <b>Atomicity</b> (All-or-nothing, Undo/Redo logs), <b>Consistency</b> (constraints hold), <b>Isolation</b> (concurrency control), <b>Durability</b> (committed writes survive crash!).</li>"
             f"<li><b>Conflict Serializability (`PYQ`):</b> Two ops conflict if diff Txns, SAME item `X`, at least ONE is `Write(X)` (`R-W, W-R, W-W`). Draw Precedence Graph `Ti -&gt; Tj`; <b>ACYCLIC = Conflict Serializable!</b> (Blind Write allows View-only!).</li>"
             f"<li><b>2PL &amp; Strict 2PL:</b> Growing (acquire locks) then Shrinking (release locks) guarantees Conflict Serializability (`can Deadlock!` -> Wait-For cycle!). <b>Strict 2PL</b> holds ALL `X`-locks until Commit/Abort preventing <b>Cascading Rollbacks</b>!</li>"
             f"</ul>",
             sub="ACID, Precedence Graph Cycle Test, Blind Writes & Strict 2PL")
    )

    p6 = (
        card("6.1 Indexing (`B / B+ Trees`), Hashing, Warehouses & Top DBMS PYQs", "MIMP",
             f"<div class='svg-box'>{dbms_svgs.svg_btree_and_extendible_hashing()}</div>"
             f"<ul class='pts'>"
             f"<li><b>B-Tree vs B+ Tree (`PYQ`):</b> B-Tree keeps data pointers on ALL nodes; <b>B+ Tree stores data/record pointers strictly in LEAF nodes linked sequentially</b> -&gt; higher internal fan-out + super-fast SQL range scans (`BETWEEN`)!</li>"
             f"</ul>"
             + mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "Relation `R(A,B,C,D)` has `A` as only 1-column Candidate Key. Max total Super Keys?",
                  "<b>A) 8 (`2^(4-1)`)</b> &nbsp; B) 16 &nbsp; C) 4 &nbsp; D) 7",
                  "A) `A` must be present; remaining 3 attributes `{B,C,D}` can each be included or not (`2^3 = 8`)."),
                 ("MIMP", "BPSC TRE PYQ", "Which Normal Form ALWAYS has a Dependency-Preserving AND Lossless decomposition (whereas BCNF might not preserve FDs)?",
                  "<b>A) 3NF</b> &nbsp; B) 1NF &nbsp; C) 2NF &nbsp; D) 5NF",
                  "A) 3NF guarantees both Lossless &amp; Dependency-Preservation; BCNF prioritizes zero redundancy."),
                 ("MIMP", "GATE / TRE", "For `R(A, B, C)` split into `R1(A, B)` and `R2(B, C)`, when is decomposition guaranteed LOSSLESS?",
                  "<b>A) Common `B` is Super Key of `R1` OR `R2`</b> &nbsp; B) `A -&gt; C` only &nbsp; C) Never &nbsp; D) Always",
                  "A) Common intersection attribute `B` must functionally determine `R1` or `R2`."),
                 ("MIMP", "Transactions", "Which anomaly is prevented ONLY by Strict 2PL holding exclusive `X`-locks until Commit?",
                  "<b>A) Cascading Rollbacks / Dirty Reads</b> &nbsp; B) Deadlocks &nbsp; C) Redundant tables &nbsp; D) Lost B-tree",
                  "A) Releasing uncommitted write locks allows other txns to read dirty uncommitted values!"),
             ]),
             sub="B-Tree vs B+ Tree Range Scans, Super Key Math & Verified PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "5.Database_Management_System", "DBMS_Cheat.pdf"),
        "subject": "Database Management System (DBMS)",
        "priority_label": "TIER 1 • HIGH-WEIGHTAGE PYQ",
        "title": "Database Management System (DBMS) — Complete Revision Cheat Book",
        "subtitle": "3-Schema, ER Mapping, Keys Math, Relational Algebra, 1NF–BCNF/4NF, ACID, Precedence Graph, 2PL & B+ Trees",
        "sections": [
            ("1. 3-Schema, Independence & Models", "1. Arch & Models", "MIMP", p1),
            ("2. ER/EER Mapping, Keys & Referential Integrity", "2. ER & Keys", "MIMP", p2),
            ("3. Relational Algebra & Attribute Closure", "3. Rel Alg & FD", "MIMP", p3),
            ("4. Normalization (1NF–5NF) & Lossless Joins", "4. Normalization", "MIMP", p4),
            ("5. ACID Transactions, Serializability & Strict 2PL", "5. Txns & 2PL", "MIMP", p5),
            ("6. B/B+ Trees, Hashing & Top DBMS PYQs", "6. B+Tree & PYQs", "PYQ", p6),
        ],
    }


def spec_sql() -> dict:
    # 5 full A4 pages for 6.SQL/SQL_Cheat.pdf
    p1 = (
        card("1.1 SQL Sublanguages (`DDL, DML, DQL, TCL, DCL`) & Constraints", "MIMP",
             f"<table><tr><th>Sublanguage</th><th>Core SQL Commands</th><th>Auto-Commit? / Critical Exam Rule</th><th>Priority</th></tr>"
             f"<tr><td><b>DDL</b> (Schema)</td><td>`CREATE, ALTER, DROP, TRUNCATE, RENAME`</td><td><b>YES (`Auto-Commits!` Cannot Rollback TRUNCATE!)</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>DML</b> (Data Rows)</td><td>`INSERT, UPDATE, DELETE, MERGE`</td><td>No (Rollable via `TCL`!); `DELETE` supports `WHERE` + row triggers</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>DQL</b> (Querying)</td><td>`SELECT` (`DISTINCT, AS, WHERE, ORDER BY`)</td><td>Read-only query; Logical Execution starts at `FROM`, ends at `LIMIT`!</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>TCL &amp; DCL</b></td><td>`COMMIT, ROLLBACK, SAVEPOINT` · `GRANT, REVOKE`</td><td>Controls Transaction ACID persistence &amp; User Permissions</td><td>{pb('MIMP')}</td></tr></table>"
             f"<div class='ex-box'><b>Constraints &amp; `DROP` vs `TRUNCATE` vs `DELETE` (`PYQ`):</b> `PRIMARY KEY` (`NOT NULL + UNIQUE`), `UNIQUE` (`allows NULL`), `FOREIGN KEY`, `CHECK (age &gt;= 18)`, `DEFAULT`. <b>`DELETE`</b> removes selected rows logged &amp; rollbackable; <b>`TRUNCATE`</b> wipes ALL rows fast resetting `AUTO_INCREMENT`; <b>`DROP`</b> removes data + schema structure completely!</div>",
             sub="DDL/DML/DQL/TCL/DCL, DELETE vs TRUNCATE vs DROP & 6 Constraints")
    )

    p2 = (
        card("2.1 SQL Operators, `LIKE` Wildcards, Built-In Functions & 3-Valued NULL Logic", "MIMP",
             f"<div class='fml-box'>NULL Trap (`PYQ`!): `NULL = NULL` evaluates to `UNKNOWN` (NOT True)! Always test `col IS NULL` / `col IS NOT NULL`! And `COUNT(*)` counts NULL rows whereas `COUNT(col)` SKIPS NULLs!</div>"
             f"<div class='grid2'>"
             f"<div class='box box-navy'><h3>Pattern Matching &amp; Set Operators</h3><ul class='pts'>"
             f"<li><b>`LIKE` Wildcards:</b> `%` = 0 or more chars (`'A%'`), `_` = exact 1 char (`'_a%'`).</li>"
             f"<li><b>`BETWEEN a AND b`:</b> Inclusive both ends (`[a, b]`). `IN (1, 2)` vs `ANY/ALL`.</li>"
             f"<li><b>Set Ops:</b> `UNION` removes dupes (`slow`); `UNION ALL` keeps dupes (`fast!`); `INTERSECT`, `EXCEPT/MINUS` (match column count &amp; types!).</li></ul></div>"
             f"<div class='box box-teal'><h3>Scalar &amp; Aggregate Functions</h3><ul class='pts'>"
             f"<li><b>Aggregates:</b> `COUNT, SUM, AVG, MIN, MAX` (ignore NULLs except `COUNT(*)`!).</li>"
             f"<li><b>String &amp; Date:</b> `UPPER/LOWER, LENGTH, SUBSTRING, TRIM, CONCAT`, `COALESCE(a, b, 0)` picks first non-NULL! `NOW(), DATEDIFF`.</li>"
             f"<li><b>`CASE WHEN`:</b> Conditional SQL branching inside `SELECT` / `ORDER BY`.</li></ul></div></div>",
             sub="Three-Valued Logic, COUNT(*) vs COUNT(col), LIKE %, _ & UNION vs UNION ALL")
    )

    p3 = (
        card("3.1 SQL Joins (`INNER, LEFT, RIGHT, FULL, SELF, CROSS`) & `GROUP BY / HAVING`", "MIMP",
             f"<div class='svg-box'>{sql_svgs.svg_sql_joins_venn()}</div>"
             f"<div class='grid2'>"
             f"{codeblk('''SELECT dept, COUNT(*) AS emp_cnt, AVG(sal)
FROM Employee
WHERE active = 1        -- Filters RAW rows BEFORE grouping!
GROUP BY dept
HAVING COUNT(*) >= 5    -- Filters GROUPS AFTER aggregation!
ORDER BY emp_cnt DESC;''', 'Departments having >= 5 active employees', 'SQL')}"
             f"<div class='box box-amber'><h3>`WHERE` vs `HAVING` &amp; Self-Join (`PYQ`)</h3><ul class='pts'>"
             f"<li><b>`WHERE`:</b> Filters individual rows BEFORE `GROUP BY`; CANNOT contain `SUM()/COUNT()`!</li>"
             f"<li><b>`HAVING`:</b> Filters grouped buckets AFTER `GROUP BY`; CAN use aggregates!</li>"
             f"<li><b>Self Join:</b> Joins a table to itself via aliases (`Employee e JOIN Employee mgr ON e.mgr_id = mgr.id`).</li>"
             f"<li><b>`CROSS JOIN`:</b> Cartesian product (`|A| * |B|` rows, no `ON` needed!).</li></ul></div></div>",
             sub="Join Venn Map, Self-Join Employee-Manager & WHERE vs HAVING")
    )

    p4 = (
        card("4.1 Logical Query Order, Views, Indexes, CTEs & Window Functions", "MIMP",
             f"<div class='svg-box'>{sql_svgs.svg_sql_execution_and_windows()}</div>"
             f"<table><tr><th>Advanced SQL Feature</th><th>Key Syntax &amp; Exact Exam Rule</th><th>Priority</th></tr>"
             f"<tr><td><b>Logical Query Order (`PYQ`)</b></td><td><b>`FROM -&gt; WHERE -&gt; GROUP BY -&gt; HAVING -&gt; SELECT -&gt; DISTINCT -&gt; ORDER BY -&gt; LIMIT`</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Subquery vs Correlated / `EXISTS`</b></td><td>Non-correlated runs once inner-first; Correlated runs per outer row (`EXISTS` stops at 1st True match!)</td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>`ROW_NUMBER` vs `RANK` vs `DENSE_RANK`</b></td><td>Scores `100,100,90`: `ROW_NUM=1,2,3` · `RANK=1,1,3` (skips gap) · <b>`DENSE_RANK=1,1,2` (no gaps!)</b></td><td>{pcluster()}</td></tr>"
             f"<tr><td><b>Views &amp; Indexes &amp; CTEs</b></td><td>View = saved virtual SQL (`WITH CHECK OPTION`); Index = B+Tree speed (`slows INSERT/UPDATE`); `WITH cte AS (...)`</td><td>{pb('IMP')}</td></tr></table>",
             sub="Execution Sequence, Correlated EXISTS, Window Rank Ties & Views/Indexes")
    )

    p5 = (
        card("5.1 Triggers, Procedures & Top 8 BPSC TRE Verified SQL Queries / PYQs", "PYQ",
             f"{codeblk('''-- 2nd Highest Salary (Classic 3-Way Solution):
SELECT MAX(sal) FROM Emp WHERE sal < (SELECT MAX(sal) FROM Emp);
-- Or Window CTE (Safe on ties!):
WITH r AS (SELECT sal, DENSE_RANK() OVER (ORDER BY sal DESC) AS rk FROM Emp)
SELECT sal FROM r WHERE rk = 2;''', 'Returns exact 2nd highest unique salary', 'SQL')}"
             + mcq_block([
                 ("MIMP", "BPSC TRE PYQ", "Table `T` has 5 rows where column `Bonus` is `[100, NULL, 200, NULL, 300]`. What do `COUNT(*)` and `COUNT(Bonus)` return?",
                  "<b>A) 5 and 3</b> &nbsp; B) 5 and 5 &nbsp; C) 3 and 3 &nbsp; D) NULL",
                  "A) `COUNT(*)` counts all rows including NULLs (`5`); `COUNT(col)` ignores NULLs (`3`)!"),
                 ("MIMP", "BPSC TRE PYQ", "Which SQL command CANNOT be rolled back inside a transaction because it implicitly commits DDL?",
                  "<b>A) TRUNCATE TABLE</b> &nbsp; B) DELETE FROM &nbsp; C) UPDATE &nbsp; D) INSERT",
                  "A) `TRUNCATE` is DDL (deallocates pages &amp; resets identity); `DELETE` is logged DML."),
                 ("MIMP", "SQL Execution", "Why can't you filter `WHERE AVG(sal) &gt; 50000` in standard SQL?",
                  "<b>A) `WHERE` runs BEFORE `GROUP BY` &amp; aggregation — use `HAVING AVG(sal) &gt; 50000`!</b> &nbsp; B) Needs `ORDER BY` &nbsp; C) Use `LIKE` &nbsp; D) Use `DROP`",
                  "A) `FROM -&gt; WHERE -&gt; GROUP BY -&gt; HAVING` order forbids aggregates inside `WHERE`."),
                 ("MIMP", "Joins / Algebra", "A Left Table (4 rows) and Right Table (3 rows) have zero matching join keys. Rows in `LEFT JOIN` vs `CROSS JOIN`?",
                  "<b>A) 4 rows (NULLs on right) vs 12 rows</b> &nbsp; B) 0 vs 7 &nbsp; C) 3 vs 12 &nbsp; D) 7 vs 12",
                  "A) `LEFT JOIN` preserves all 4 left rows; `CROSS JOIN` yields `4 * 3 = 12`."),
                 ("MIMP", "Window Funcs", "For salaries `[90, 90, 80]`, what ranks do `RANK()` and `DENSE_RANK()` assign to `80`?",
                  "<b>A) `3` and `2`</b> &nbsp; B) `2` and `3` &nbsp; C) `3` and `3` &nbsp; D) `2` and `2`",
                  "A) `RANK` skips rank 2 on tie (`1,1,3`); `DENSE_RANK` keeps consecutive integers (`1,1,2`)."),
                 ("IMP", "Python-SQL", "In Python `mysql.connector`, after executing `INSERT` or `UPDATE` on a cursor, which call persists changes to DB?",
                  "<b>A) `conn.commit()`</b> &nbsp; B) `cursor.fetchall()` &nbsp; C) `conn.rollback()` &nbsp; D) `cursor.close()`",
                  "A) Official syllabus note (`Master_Syllabus.pdf`): DML requires `conn.commit()`!"),
             ]),
             sub="2nd Highest Salary Idiom, Python-SQL commit() & Top SQL PYQs")
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "6.SQL", "SQL_Cheat.pdf"),
        "subject": "Structured Query Language (SQL)",
        "priority_label": "TIER 1 • HIGH-WEIGHTAGE PYQ",
        "title": "Structured Query Language (SQL) — Complete Revision Cheat Book",
        "subtitle": "DDL/DML/TCL, Constraints, 3-Valued NULLs, Joins Venn, GROUP BY/HAVING, Window Rank & Top Queries",
        "sections": [
            ("1. DDL/DML/DQL/TCL & Constraints", "1. DDL/DML", "MIMP", p1),
            ("2. Wildcards, Functions & NULL Logic", "2. NULL & Funcs", "MIMP", p2),
            ("3. Joins Venn, Self-Join & GROUP BY/HAVING", "3. Joins & Group", "MIMP", p3),
            ("4. Query Order, Subqueries & Window Functions", "4. Exec & Win", "MIMP", p4),
            ("5. Queries, Python-SQL & Top SQL PYQs", "5. Queries & PYQs", "PYQ", p5),
        ],
    }


def main() -> None:
    from cheat_enrichments import ENRICH_SPECS
    pairs = [
        ("prog_oop", spec_prog_oop()),
        ("os", spec_os()),
        ("cn", spec_cn()),
        ("dbms", spec_dbms()),
        ("sql", spec_sql()),
    ]
    specs = []
    for k, sp in pairs:
        s = sp["sections"]
        sp["sections"] = s[:-1] + ENRICH_SPECS[k] + [s[-1]]
        specs.append(sp)
    results = render_cheat_batch(specs, max_workers=3)
    for r in results:
        print("TIER1 CHEAT:", r)


if __name__ == "__main__":
    main()
