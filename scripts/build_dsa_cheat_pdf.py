"""
Builds the comprehensive, concise, exam-oriented DSA_Cheat.pdf inside:
  f:/PDF Maker/BPSC TRE 4.0/2.Data_Structures_and_Algorithms/DSA_Cheat.pdf
Covers EVERY topic & subtopic from C Programming (27), C++ Programming (30),
Data Structures (35), Algorithms (37), and Important Comparisons (19), plus
Complexity Matrices, Formulas, and BPSC TRE PYQ Rapid-Fire Traps with IMP labels.
Exclusively Cambria typography, footer with full name 'Rajkumar Sharma' (zero 'RKS', zero 'Complete Notes').
"""
from __future__ import annotations

import os
import subprocess
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(__file__))
import dsa_notes_engine as eng
import dsa_svgs as svgs

OUT_CHEAT = os.path.join(eng.ROOT, "BPSC TRE 4.0", "2.Data_Structures_and_Algorithms", "DSA_Cheat.pdf")
TMP_DIR = os.path.join(eng.ROOT, "temp", "dsa_cheat")

CHEAT_CSS = eng.DSA_CSS + """
  @page { size: A4; margin: 11mm 10mm 13mm 10mm; }
  body { font-size: 8.1pt; line-height: 1.32; }
  .banner {
    background: linear-gradient(125deg, #7C2D12 0%, #B45309 50%, #1E3A8A 125%);
    padding: 9px 14px; margin-bottom: 7px; border-bottom: 3px solid #FDE047;
  }
  .banner h1 { font-size: 14.5pt; }
  .banner p { font-size: 8.2pt; }
  .ch-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-top: 2.8px solid #B45309;
    border-radius: 7px; padding: 6px 9px; margin-bottom: 6.5px;
    break-inside: avoid; page-break-inside: avoid;
  }
  .ch-hdr {
    display: flex; justify-content: space-between; align-items: center; gap: 6px;
    border-bottom: 1.2px solid #FDE68A; padding-bottom: 2.5px; margin-bottom: 4px;
    break-after: avoid; page-break-after: avoid;
  }
  .ch-hdr h2 { margin: 0; font-size: 10.2pt; color: #0F172A; }
  .ch-hdr .subtag { font-size: 7.4pt; color: #92400E; font-weight: 700; }
  ul.cpts { margin: 2px 0 2px 13px; padding: 0; }
  ul.cpts li { margin-bottom: 1.8px; }
  table.ctbl { width: 100%; border-collapse: collapse; margin: 3px 0; font-size: 7.6pt; }
  table.ctbl th { background: #1E3A8A; color: #FFFFFF; padding: 3px 5px; border: 1px solid #1E3A8A; }
  table.ctbl td { padding: 2.5px 5px; border: 1px solid #CBD5E1; }
  table.ctbl tr:nth-child(even) td { background: #F8FAFC; }
  code { font-size: 7.5pt; padding: 0 2.5px; }
  .svg-box { margin: 3.5px 0; padding: 3px; }
  .svg-box svg { max-width: 98%; max-height: 112px; width: auto; height: auto; }
  pre.code { font-size: 7.4pt; padding: 4px 7px; margin: 3px 0; line-height: 1.25; }
  .mini-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; align-items: start; }
  .trap-mini {
    background: #FFF1F2; border-left: 3.5px solid #DC2626; padding: 3px 7px;
    border-radius: 4px; font-size: 7.6pt; margin-top: 3px;
  }
"""


def _card(title: str, lvl: str, subtag: str, body_html: str) -> str:
    return (
        f"<div class='ch-card'>"
        f"<div class='ch-hdr'><div><h2>{title}</h2>"
        f"{f'<span class=\"subtag\">{subtag}</span>' if subtag else ''}</div>"
        f"{eng.pbadge(lvl)}</div>"
        f"{body_html}</div>"
    )


def build_cheat_body() -> str:
    b = eng.pbadge

    # ---------------- SECTION 1: C PROGRAMMING (All 27 Topics) ----------------
    c_sec1 = _card(
        "1.1 C Foundations, Tokens, Types, Operators & Control Flow (Topics 1–10)",
        "IMP",
        "Topics: Intro, Structure, Keywords, Data Types, Precedence, I/O, Switch, Loops, Jump",
        f"""
        <ul class='cpts'>
          <li><strong>C Features &amp; Program Structure:</strong> Procedural, middle-level (Dennis Ritchie, 1972). Pipeline: <code>.c</code> → Preprocessor (<code>#include</code>/<code>#define</code> → <code>.i</code>) → Compiler (<code>.s</code>) → Assembler (<code>.o</code>) → Linker → executable; entry point <code>int main(void)</code>.</li>
          <li><strong>Tokens, Keywords &amp; Constants:</strong> 32 C89 keywords (all lowercase); identifiers start with letter or <code>_</code>; constants via <code>const</code> (typed, scoped) vs <code>#define</code> (untyped text substitution).</li>
          <li><strong>Data Types &amp; Modifiers:</strong> <code>char</code> (1B, -128..127 / <code>unsigned</code> 0..255), <code>short</code> (2B), <code>int</code> (4B, -2^31..2^31-1), <code>long</code> (4/8B), <code>float</code> (4B, 6 digits), <code>double</code> (8B, 15 digits); implicit widening <code>char→int→unsigned→long→float→double</code>.</li>
          <li><strong>Operators &amp; Precedence {b('IMP')}:</strong> Highest: <code>() [] -&gt; .</code> (L→R) &gt; Unary <code>++ -- ! ~ * &amp; sizeof</code> (<strong>R→L</strong>) &gt; <code>* / %</code> &gt; <code>+ -</code> &gt; <code>&lt;&lt; &gt;&gt;</code> &gt; Relational &gt; <code>== !=</code> &gt; <code>&amp;</code> &gt; <code>^</code> &gt; <code>|</code> &gt; <code>&amp;&amp;</code> &gt; <code>||</code> &gt; Ternary <code>?:</code> (<strong>R→L</strong>) &gt; Assignment <code>= +=</code> (<strong>R→L</strong>) &gt; Comma <code>,</code> (lowest). Short-circuit: <code>0 &amp;&amp; f()</code> skips <code>f()</code>!</li>
          <li><strong>I/O Functions:</strong> <code>printf/scanf</code> (<code>%d %c %s %f %lf %p %u</code>; <code>scanf</code> needs address <code>&amp;x</code> and returns items read), <code>getchar/putchar</code>, safe <code>fgets()</code>.</li>
          <li><strong>Conditionals, Loops &amp; Jumps:</strong> <code>if / else-if</code> (else binds to nearest <code>if</code>); <code>switch</code> accepts <strong>int/char only</strong> (no float/string), missing <code>break</code> causes <strong>fallthrough</strong>! Loops: <code>for</code>, <code>while</code> (entry-controlled), <code>do-while</code> (exit-controlled, executes ≥1 time). <code>break</code> exits loop/switch; <code>continue</code> skips iteration; <code>goto</code> local function jump.</li>
        </ul>
        {svgs.svg_c_memory_layout()}"""
    )

    c_sec2 = _card(
        "1.2 Arrays, Strings, Functions, Recursion & Storage Classes (Topics 11–16)",
        "IMP",
        "Topics: 1D/2D Arrays, Strings, Functions, Call Value/Ref, Recursion, Storage Classes",
        f"""
        <ul class='cpts'>
          <li><strong>Arrays (1D &amp; Multidimensional) {b('IMP')}:</strong> Contiguous homogeneous memory, 0-based index, no bounds checking! Row-Major 2D: <code>B + w·[(i - Lr)·N + (j - Lc)]</code>; Col-Major: <code>B + w·[(j - Lc)·M + (i - Lr)]</code>.</li>
          <li><strong>Strings (<code>&lt;string.h&gt;</code>):</strong> Char array terminated by <code>'\\0'</code> (needs <code>len+1</code> bytes). <code>strlen</code> (excludes <code>'\\0'</code>), <code>strcpy</code>, <code>strcat</code>, <code>strcmp</code> (returns <code>0</code> if equal, <code>&lt;0</code> or <code>&gt;0</code>).</li>
          <li><strong>Functions, Call by Value vs Reference {b('IMP')}:</strong> Declaration (prototype) tells compiler types; Call by Value copies values (caller unchanged); Pointer-based Call by Reference passes <code>&amp;x</code> so <code>*p = val</code> mutates caller variable.</li>
          <li><strong>Recursion:</strong> Function calling itself via OS Call Stack (LIFO); MUST have a reachable <strong>base case</strong> or causes Stack Overflow; Tail recursion puts recursive call as last op (compiler optimizes to loop).</li>
          <li><strong>4 Storage Classes {b('IMP')}:</strong> <code>auto</code> (Stack, garbage, block), <code>register</code> (CPU reg hint, <strong>cannot apply &amp;</strong>), <code>static</code> (Data segment, <strong>init 0</strong>, retains value across calls; file-private if global), <code>extern</code> (external linkage declaration, zero new memory).</li>
        </ul>"""
    )

    c_sec3 = _card(
        "1.3 Pointers, Structs/Unions, DMA, Files, CLI & Bitwise (Topics 17–27)",
        "IMP",
        "Topics: Ptr Math, Ptr-Arrays/Funcs, Struct/Union, Enum, DMA, Macros, Files, CLI, Bitwise, Debug",
        f"""
        <ul class='cpts'>
          <li><strong>Pointers, Arrays &amp; Functions {b('IMP')}:</strong> <code>p + k</code> jumps by <code>k × sizeof(*p)</code>; subtracting two pointers in same array yields element count; adding pointers invalid! <code>a[i] ≡ *(a + i) ≡ i[a]</code>. Pointer size is fixed (4B on 32-bit, 8B on 64-bit). Types: <code>NULL</code> (safe), <code>void*</code> (generic, cast before deref), <strong>Wild</strong> (uninit), <strong>Dangling</strong> (points to freed memory), <strong>Function Ptr</strong> <code>int (*fp)(int,int)</code>.</li>
          <li><strong>Struct vs Union vs Enum vs Typedef {b('HIGH')}:</strong> <code>struct</code> allocates sum of members + alignment padding; <code>union</code> allocates <code>max(member sizes)</code> (one active value at a time). <code>enum</code> assigns integer constants (default 0,1,2...); <code>typedef</code> creates type alias (unlike <code>#define</code>, respects pointers: <code>typedef int* IP; IP a,b;</code> makes BOTH pointers!).</li>
          <li><strong>Dynamic Memory Allocation (<code>&lt;stdlib.h&gt;</code>) {b('IMP')}:</strong> <code>malloc(n*sz)</code> (1 arg, garbage), <code>calloc(n, sz)</code> (2 args, zero-init), <code>realloc(p, new_sz)</code> (resizes block), <code>free(p); p=NULL;</code> (prevents memory leak &amp; dangling ptr).</li>
          <li><strong>Preprocessor &amp; Macros:</strong> <code>#define SQR(x) ((x)*(x))</code> (no parentheses causes operator precedence bugs like <code>SQR(1+2) → 1+2*1+2=5</code>!), <code>#ifdef/#ifndef/#endif</code> header guards.</li>
          <li><strong>File Handling, CLI, Bitwise &amp; Debugging:</strong> <code>FILE *fp = fopen(f, "r/w/a/rb/wb")</code>, <code>fprintf/fscanf/fread/fwrite/fseek/ftell/fclose</code>, <code>EOF (-1)</code>. CLI: <code>int main(int argc, char *argv[])</code> where <code>argv[0]</code> = program name! Bitwise: <code>x &amp; 1</code> odd check, <code>x &amp; (x-1) == 0</code> power-of-2 check, <code>x &lt;&lt; k ≡ x·2^k</code>, <code>x &gt;&gt; k ≡ floor(x/2^k)</code>. Common errors: Syntax (compile-time), Runtime (Segfault / div-by-0), Logical, Undefined Behavior (<code>printf("%d %d", ++x, x++)</code>).</li>
        </ul>
        {svgs.svg_pointer_diagram()}"""
    )

    # ---------------- SECTION 2: C++ PROGRAMMING (All 30 Topics) ----------------
    cpp_sec1 = _card(
        "2.1 C++ Basics, C vs C++, Overloading, Inline, Refs & Memory (Topics 1–12)",
        "HIGH",
        "Topics: Intro, C vs C++, Syntax, Tokens, Casts, Ops, Loops, Overloading, Inline, Defaults, Refs, DMA",
        f"""
        <ul class='cpts'>
          <li><strong>C++ Intro &amp; C vs C++ {b('IMP')}:</strong> OOP + Generic + Procedural (Stroustrup). <code>sizeof('A')</code> = <code>1B</code> in C++ vs <code>4B</code> in C; <code>struct</code> members default <code>public</code> in C++ (vs <code>class</code> <code>private</code>). Uses <code>iostream</code> (<code>cin/cout</code>), range <code>for(auto x:v)</code>, <code>nullptr</code>.</li>
          <li><strong>Tokens, Types, Casts &amp; Operators:</strong> Type casts: <code>static_cast</code> (compile-time), <code>dynamic_cast</code> (runtime polymorphic check), <code>const_cast</code>, <code>reinterpret_cast</code>. Scope resolution <code>::</code> accesses global/class scope.</li>
          <li><strong>Functions, Overloading, Inline &amp; Defaults:</strong> Function overloading uses name mangling via param count/types/order (<strong>return type alone CANNOT overload</strong>!). <code>inline</code> suggests compiler code-inlining (type-safe vs macros). Default args MUST be filled strictly <strong>right-to-left</strong>.</li>
          <li><strong>References &amp; Dynamic Memory:</strong> Reference <code>int&amp; r = x</code> MUST be initialized, cannot be <code>NULL</code>, cannot rebind. Memory: <code>new</code> / <code>delete</code> (and <code>new[]</code> / <code>delete[]</code>) are operators that invoke <strong>constructors &amp; destructors</strong> automatically (unlike <code>malloc/free</code>).</li>
        </ul>"""
    )

    cpp_sec2 = _card(
        "2.2 Classes, Constructors, Inheritance, Polymorphism, Templates & STL (Topics 13–30)",
        "IMP",
        "Topics: Classes, Access, Ctors/Dtors, Static/Friend, Inheritance, Virtual/Abstract, Operators, Templates, Exc, Files, NS, STL, Iterators",
        f"""
        <ul class='cpts'>
          <li><strong>Classes, Access &amp; <code>this</code>:</strong> <code>private</code> (class only), <code>protected</code> (class + derived), <code>public</code> (all). Empty class size = <code>1 byte</code>! Every non-static member method receives hidden <code>this</code> pointer.</li>
          <li><strong>Constructors, Copy Ctor, Destructors, Static &amp; Friend {b('IMP')}:</strong> Execution order: <strong>Base→Derived Constructor</strong>; <strong>Derived→Base Destructor</strong>. Copy ctor signature MUST take <code>const T&amp;</code> (else infinite recursion!). Deep copy clones heap pointers; shallow copy risks double-free. <code>static</code> member shared by all objects, defined outside class, static method has no <code>this</code>. <code>friend</code> breaks encapsulation (NOT inherited, symmetric, or transitive).</li>
          <li><strong>Inheritance &amp; Virtual Polymorphism {b('IMP')}:</strong> 5 types: Single, Multilevel, Multiple, Hierarchical, Hybrid. Multiple inheritance causes <strong>Diamond Problem</strong> → solved by <code>virtual public Base</code>. Compile-time poly = overloading/templates; Runtime poly = <code>virtual</code> function + Base ptr/ref using hidden <code>vptr → vtable</code>! <code>virtual void f() = 0;</code> creates an <strong>Abstract Class</strong> (cannot instantiate!). Always use <code>virtual ~Base()</code> when deleting via base pointer. Encapsulation = hiding data; Abstraction = exposing essential interface.</li>
          <li><strong>Operator Overloading {b('IMP')}:</strong> Operators that <strong>CANNOT</strong> be overloaded: <code>::  .  .*  ?:  sizeof  typeid</code>. Operators <code>= () [] -&gt;</code> MUST be non-static members (not friend!).</li>
          <li><strong>Templates, Exceptions, Files &amp; Namespaces:</strong> <code>template &lt;typename T&gt;</code> compiles per-type instantiation. <code>try {{ throw e; }} catch(T&amp; e) {{}} catch(...) {{}}</code> handles exceptions via stack unwinding. File I/O: <code>ifstream</code> (in), <code>ofstream</code> (out), <code>fstream</code> (both). <code>namespace</code> prevents global symbol clashes.</li>
          <li><strong>STL Containers &amp; Iterators {b('HIGH')}:</strong> Sequence: <code>vector</code> (dyn array, <code>O(1)</code> random/push_back), <code>list</code> (DLL, <code>O(1)</code> mid insert), <code>deque</code>. Adapters: <code>stack</code>, <code>queue</code>, <code>priority_queue</code> (heap). Associative (Red-Black Tree, sorted, <code>O(log n)</code>): <code>set, map, multiset, multimap</code>. Unordered (Hash Table, <code>O(1)</code> avg): <code>unordered_set, unordered_map</code>. <code>&lt;algorithm&gt;</code>: <code>sort O(n log n)</code> Introsort, <code>binary_search, lower_bound, upper_bound</code>. Iterators: Input, Output, Forward, Bidirectional (list/map/set), Random-Access (vector/deque).</li>
        </ul>"""
    )

    cpp_vis = _card(
        "2.3 Visual Reference: C++ Diamond Fix, vptr/vtable & Recursion / Row-Major Map",
        "IMP",
        "High-Yield Concept Diagrams for C++ & Array/Stack Internals",
        svgs.svg_cpp_diamond_vtable() + svgs.svg_recursion_stack()
    )

    # ---------------- SECTION 3: DATA STRUCTURES (All 35 Topics) ----------------
    ds_sec1 = _card(
        "3.1 DS Foundations, Asymptotics, Arrays, Sparse, Linked Lists, Stacks & Queues (Topics 1–19)",
        "IMP",
        "Topics: ADTs, Classification, Asymptotics, Arrays, Sparse, SLL/DLL/CLL, Stack, Infix/Postfix, Queue/Circular/Deque/PQ",
        f"""
        <ul class='cpts'>
          <li><strong>DS Intro, ADTs &amp; Classification:</strong> ADT specifies logical operations independent of memory implementation. Linear (Array, LL, Stack, Queue) vs Non-Linear (Tree, Graph); Static (fixed Array) vs Dynamic (Linked List/Heap).</li>
          <li><strong>Complexity &amp; Asymptotic Notations {b('IMP')}:</strong> <strong>Big-O</strong> (upper/worst), <strong>Omega Ω</strong> (lower/best), <strong>Theta Θ</strong> (tight). Order: <code>1 &lt; log log n &lt; log n &lt; √n &lt; n &lt; n log n &lt; n^2 &lt; n^3 &lt; 2^n &lt; n!</code>.</li>
          <li><strong>Arrays &amp; Sparse Matrices:</strong> Random access <code>O(1)</code>, mid insert/delete <code>O(n)</code>. Sparse Matrix (mostly zeros) stored via <strong>3-Tuple (Row, Col, Val)</strong> or Linked List.</li>
          <li><strong>Linked Lists (Singly, Doubly, Circular) {b('HIGH')}:</strong> Heap nodes, non-contiguous, no <code>O(1)</code> binary search. SLL head insert/del <code>O(1)</code>; tail del needs prev <code>O(n)</code>. DLL stores <code>prev+next</code> → deletes given node in <code>O(1)</code>! Circular LL connects last <code>next → head</code> (OS round-robin scheduling).</li>
          <li><strong>Stack (LIFO) &amp; Expression Evaluation {b('IMP')}:</strong> Push/Pop/Peek <code>O(1)</code>; 1 end (<code>TOP</code>). Uses: recursion, DFS, balanced parens, undo, conversion/eval. <strong>Precedence:</strong> <code>^</code> (R→L) &gt; <code>* / %</code> (L→R) &gt; <code>+ -</code> (L→R). Infix→Postfix uses operator stack; Postfix eval pushes operands, pops 2 on operator (`B` right, `A` left: <code>A op B</code>).</li>
          <li><strong>Queues (Linear, Circular, Deque, Priority Queue) {b('IMP')}:</strong> FIFO (<code>REAR</code> Enqueue, <code>FRONT</code> Dequeue). Linear queue suffers false overflow. <strong>Circular Queue:</strong> Full if <code>(rear+1)%N == front</code>; Count = <code>(rear-front+N)%N+1</code>. Deque allows both-end ops (implements both Stack &amp; Queue; 2 Stacks implement 1 Queue &amp; vice versa!). Priority Queue uses Binary Heap (<code>O(log n)</code> push/pop, <code>O(1)</code> peek).</li>
        </ul>"""
    )

    ds_vis1 = _card(
        "3.1b Visual Reference: Linked Lists (SLL/DLL) & Stack / Circular Queue",
        "IMP",
        "Pointer Links, LIFO Stack & Modulo Wrap-Around",
        svgs.svg_linked_list() + svgs.svg_stack_and_queue()
    )

    ds_sec2 = _card(
        "3.2 Trees, Traversals, BST, AVL, Heaps, B/B+ Trees, Graphs & Hashing (Topics 20–35)",
        "IMP",
        "Topics: Terminology, BT Properties, BST, Traversals, AVL, Heaps, B/B+ Trees, Graphs, Matrix/List, BFS/DFS, Hashing, Collisions",
        f"""
        <ul class='cpts'>
          <li><strong>Trees &amp; Binary Tree Formulas {b('IMP')}:</strong> Tree (`N` nodes) has exact <code>N - 1</code> edges (acyclic connected). Binary Tree (`≤2` children): Max nodes at level `k` = <code>2^k</code>; Max total of height `h` = <code>2^(h+1) - 1</code>; Min height = <code>floor(log2(n))</code>; Strict BT with `L` leaves has <code>L - 1</code> internal nodes &amp; <code>2L - 1</code> total nodes; Distinct unlabeled BTs = Catalan <code>C(2n, n)/(n+1)</code>.</li>
          <li><strong>Tree Traversals &amp; BST {b('IMP')}:</strong> Preorder (`NLR`, copy tree/Prefix), Inorder (`LNR`, <strong>BST sorted ascending!</strong>), Postorder (`LRN`, delete tree/Postfix), Level-order (Queue BFS). Unique binary tree reconstruction needs <strong>Inorder + Preorder</strong> OR <strong>Inorder + Postorder</strong>. BST (`Left &lt; Root &lt; Right`): balanced search/ins/del <code>O(log n)</code>, skewed <code>O(n)</code>; 2-child delete swaps with <strong>Inorder Successor</strong> (min right) or Inorder Predecessor!</li>
          <li><strong>AVL Trees &amp; Rotations {b('IMP')}:</strong> Self-balancing BST keeping <code>BF = Height(L) - Height(R) ∈ {{-1, 0, +1}}</code> (<code>O(log n)</code> worst search/ins/del). 4 rotations: <strong>LL</strong> (Right), <strong>RR</strong> (Left), <strong>LR</strong> (Left-then-Right), <strong>RL</strong> (Right-then-Left).</li>
          <li><strong>Heaps &amp; B/B+ Trees {b('IMP')}:</strong> Binary Heap (Complete BT in 0-indexed array): <code>left=2i+1</code>, <code>right=2i+2</code>, <code>parent=(i-1)/2</code>. Max/Min heap peek <code>O(1)</code>, push/pop <code>O(log n)</code>, Floyd bottom-up <code>BuildHeap = O(n)</code>! <strong>B-Tree:</strong> Balanced m-way disk tree (keys &amp; data in all nodes). <strong>B+ Tree:</strong> Data ONLY in leaf nodes linked sequentially → faster range scans in DBMS!</li>
          <li><strong>Graphs &amp; Representations {b('HIGH')}:</strong> Handshaking Lemma: <code>∑ deg(v) = 2|E|</code>; simple undirected max edges = <code>V(V-1)/2</code>. Adjacency Matrix: <code>O(V^2)</code> space, <code>O(1)</code> edge check (dense graphs). Adjacency List: <code>O(V+E)</code> space (sparse graphs). Traversal: BFS (Queue, shortest unweighted path) &amp; DFS (Stack/Rec, cycle/topo) both <code>O(V+E)</code>.</li>
          <li><strong>Hashing &amp; Collision Resolution {b('IMP')}:</strong> Load factor <code>α = n/m</code>. Hash functions: Division <code>k mod m</code> (`m` prime), Mid-square, Folding, Multiplication. Open Addressing (all in table): Linear probing (<code>(h+i)%m</code> → primary clustering), Quadratic (<code>(h+i^2)%m</code> → secondary clustering), Double Hashing (<code>(h1+i·h2)%m</code> → best distribution). Chaining (linked lists at buckets; handles `α &gt; 1`, avg ops <code>O(1+α)</code>).</li>
        </ul>"""
    )

    ds_vis2 = _card(
        "3.2b Visual Reference: BST/AVL Rotation, Max-Heap/Hashing & Graph Matrix/List",
        "IMP",
        "Tree Invariants, 0-Indexed Heap/Chaining & Graph Representations",
        svgs.svg_bst_and_avl() + svgs.svg_heap_and_hashing() + svgs.svg_graph_and_reps()
    )

    # ---------------- SECTION 4: ALGORITHMS (All 37 Topics) ----------------
    algo_sec1 = _card(
        "4.1 Algorithm Foundations, Analysis, Recurrences, Searching & All 9 Sorts (Topics 1–19)",
        "IMP",
        "Topics: Characteristics, Analysis, Master Thm, Linear/Binary Search, Bubble/Sel/Ins/Merge/Quick/Heap/Count/Radix/Bucket",
        f"""
        <ul class='cpts'>
          <li><strong>Algorithm Properties &amp; Analysis:</strong> Must have Input, Output, Definiteness, Finiteness, Effectiveness; represented via Pseudocode or Flowcharts. Best / Avg / Worst-case time; Auxiliary vs Total space.</li>
          <li><strong>Master Theorem (<code>T(n) = aT(n/b) + Θ(n^d)</code>, <code>a≥1, b&gt;1</code>) {b('IMP')}:</strong> Let <code>p = log_b(a)</code>. Case 1 (<code>p &gt; d</code>): <code>Θ(n^p)</code> | Case 2 (<code>p == d</code>): <code>Θ(n^d log n)</code> (Binary Search `a=1,b=2,d=0 → log n`; MergeSort `a=2,b=2,d=1 → n log n`) | Case 3 (<code>p &lt; d</code>): <code>Θ(n^d)</code>.</li>
          <li><strong>Searching {b('IMP')}:</strong> <strong>Linear Search</strong> works on unsorted data in <code>O(n)</code>. <strong>Binary Search</strong> requires sorted random-access array: <code>mid = l + (r-l)/2</code>, worst time <code>O(log n)</code> (`floor(log2 n)+1` comparisons).</li>
          <li><strong>Sorting Facts &amp; Decision-Tree Lower Bound {b('IMP')}:</strong> Comparison-based sorts require at least <code>Ω(n log n)</code> worst-case comparisons! <strong>Bubble</strong> (`O(n)` sorted with swapped flag, stable), <strong>Selection</strong> (`O(n^2)` always, minimum `O(n)` swaps, unstable), <strong>Insertion</strong> (`O(n)` nearly-sorted online, stable), <strong>Merge Sort</strong> (`O(n log n)` guaranteed, `O(n)` space, stable — best for Linked Lists &amp; external sort), <strong>Quick Sort</strong> (in-place partition, `O(n log n)` avg, <strong>O(n^2) worst</strong> on sorted input with end-pivot, `O(log n)` stack, unstable), <strong>Heap Sort</strong> (`O(n log n)` always, `O(1)` space, unstable). Non-comparison linear sorts: <strong>Counting</strong> (`O(n+k)`, small ints, stable), <strong>Radix</strong> (`O(d(n+b))`, digit LSD, stable), <strong>Bucket</strong> (`O(n+k)` avg, uniform `[0,1)`).</li>
        </ul>"""
    )

    algo_vis1 = _card(
        "4.1b Visual Reference: Merge Sort Recursion Tree & QuickSort Partitioning",
        "IMP",
        "Divide & Conquer Splits vs In-Place Pivot Swap",
        svgs.svg_merge_sort_tree() + svgs.svg_sorting_quicksort()
    )

    algo_sec2 = _card(
        "4.2 Algorithm Design Paradigms, Graph Algorithms & P/NP Classes (Topics 20–37)",
        "IMP",
        "Topics: Recursion, D&C, Greedy, DP, Backtrack, B&B, BFS/DFS, Dijkstra, Bellman, Floyd, Kruskal, Prim, Topo, P/NP/NPC",
        f"""
        <ul class='cpts'>
          <li><strong>Recursion &amp; Divide-and-Conquer:</strong> Break into independent subproblems → solve recursively → combine (Binary Search, Merge Sort, Quick Sort, Strassen Matrix `O(n^2.81)`).</li>
          <li><strong>Greedy Algorithms {b('IMP')}:</strong> Irrevocable locally optimal choice at each step (fast, no guarantee unless Greedy Choice Property holds): Activity Selection, Huffman Coding, Fractional Knapsack, Prim/Kruskal MST, Dijkstra.</li>
          <li><strong>Dynamic Programming {b('IMP')}:</strong> Needs <strong>Optimal Substructure + Overlapping Subproblems</strong>; Memoization (Top-Down) or Tabulation (Bottom-Up): 0/1 Knapsack `O(nW)`, LCS `O(mn)`, Matrix Chain Mult `O(n^3)`, Floyd-Warshall, Bellman-Ford.</li>
          <li><strong>Backtracking vs Branch &amp; Bound:</strong> <strong>Backtracking</strong> (DFS + pruning constraint checks: N-Queens, Subset Sum, Graph Coloring, Hamiltonian Cycle). <strong>Branch &amp; Bound</strong> (BFS/Best-First + bounding function pruning optimization problems: TSP, 0/1 Knapsack).</li>
          <li><strong>Graph Shortest Paths, MST &amp; Topological Sort {b('IMP')}:</strong>
            Unweighted SSSP = <strong>BFS</strong> <code>O(V+E)</code>. Non-neg weighted SSSP = <strong>Dijkstra</strong> <code>O((V+E)log V)</code>. Negative edges + neg-cycle detect = <strong>Bellman-Ford</strong> <code>O(VE)</code> (`V-1` passes). All-pairs SP = <strong>Floyd-Warshall</strong> <code>O(V^3)</code>. <strong>MST</strong> (`V-1` edges connecting all vertices min weight): <strong>Kruskal</strong> <code>O(E log E)</code> (sort edges + Disjoint Set Union; sparse) vs <strong>Prim</strong> <code>O(E log V)</code> (Min-Heap; dense). <strong>Topological Sort</strong> exists <strong>ONLY for DAGs</strong> (Kahn BFS in-degree 0 or DFS finish stack).</li>
          <li><strong>P, NP, NP-Hard &amp; NP-Complete {b('LOW')}:</strong> <strong>P</strong>: solvable in poly time. <strong>NP</strong>: solution verifiable in poly time (<code>P ⊆ NP</code>). <strong>NP-Hard</strong>: every NP problem poly-reduces to it (need not be in NP, e.g. Halting Problem). <strong>NP-Complete</strong> = <code>NP ∩ NP-Hard</code> (SAT, 3-SAT, Clique, Vertex Cover, TSP-Decision; Cook-Levin).</li>
        </ul>"""
    )

    # ---------------- SECTION 5: ALL 19 COMPARISONS MATRIX ----------------
    cmp_rows = [
        ("1. C vs C++", "IMP", "Procedural; sizeof('A')=4; malloc/free; no OOP", "OOP+Generic; sizeof('A')=1; new/delete; classes"),
        ("2. Compiler vs Interpreter", "HIGH", "Translates entire code → binary; fast run; lists all errs", "Line-by-line runtime; slower; stops at 1st error"),
        ("3. Array vs Linked List", "IMP", "Contiguous RAM; O(1) index; O(n) mid ins; Binary Search", "Non-contiguous Heap; O(n) access; O(1) ptr ins"),
        ("4. Stack vs Queue", "IMP", "LIFO; 1 end (TOP); Recursion, DFS, Postfix", "FIFO; 2 ends (REAR/FRONT); BFS, CPU Scheduling"),
        ("5. Linear vs Non-Linear DS", "HIGH", "Single sequence (Array, LL, Stack, Queue)", "Hierarchical/Network (Tree, BST, Heap, Graph)"),
        ("6. Singly vs Doubly LL", "HIGH", "1 ptr (next); 1-way; tail del no-prev O(n)", "2 ptrs (prev+next); 2-way; O(1) del given node"),
        ("7. Linear vs Circular Queue", "HIGH", "Linear wastes front slots (False Overflow)", "Circular wraps (rear+1)%N == front cleanly"),
        ("8. BFS vs DFS", "IMP", "Queue; Level-order; Unweighted shortest path; O(V+E)", "Stack/Rec; Depth-first; Cycles, Topo Sort; O(V+E)"),
        ("9. Tree vs Graph", "IMP", "Acyclic connected; exact V-1 edges; 1 root", "May have cycles/disconnected; any edges; no root"),
        ("10. Binary Tree vs BST", "IMP", "Any values; ≤2 children; unordered search O(n)", "Strict Left < Root < Right; Inorder = Sorted asc!"),
        ("11. Min Heap vs Max Heap", "HIGH", "Parent ≤ Children; Root = Minimum (Dijkstra/Prim)", "Parent ≥ Children; Root = Maximum (HeapSort asc)"),
        ("12. Static vs Dynamic Mem", "IMP", "Compile-time / Stack fixed size; auto freed", "Runtime Heap (malloc/new); manual free/delete"),
        ("13. Call Value vs Reference", "IMP", "Copies value; safe from mutation", "Passes address/alias; modifies caller variable"),
        ("14. Structure vs Union", "HIGH", "Sum of member sizes (+padding); all active", "Max member size; shared memory, 1 active"),
        ("15. Recursion vs Iteration", "MED", "Call stack O(depth); cleaner trees; overflow risk", "Loop vars O(1) space; faster, zero stack overhead"),
        ("16. Linear vs Binary Search", "IMP", "Any unsorted list; O(n) worst", "Sorted random-access array ONLY; O(log n) worst"),
        ("17. Stable vs Unstable Sort", "IMP", "Preserves equal keys order (Ins, Bub, Merge, Count)", "May reorder equal keys (Quick, Heap, Selection)"),
        ("18. Greedy vs DP", "IMP", "Local best once; no re-eval; Dijkstra/MST", "All subproblems + memo/table; 0/1 Knapsack/Floyd"),
        ("19. Best / Avg / Worst Case", "HIGH", "Best=Ω lower | Avg=expected", "Worst=O upper guarantee (used in competitive/exams)"),
    ]
    cmp_trs = "".join(
        f"<tr><td><strong>{k}</strong> {b(lvl)}</td><td>{c1}</td><td>{c2}</td></tr>"
        for k, lvl, c1, c2 in cmp_rows
    )
    cmp_sec = _card(
        "5. All 19 Important Comparisons & Differences Matrix (100% Covered)",
        "IMP",
        "All 19 Pairs from BPSC TRE Syllabus",
        f"<table class='ctbl'><tr><th style='width:25%'>Comparison Pair</th><th style='width:37.5%'>Option A</th><th style='width:37.5%'>Option B</th></tr>{cmp_trs}</table>"
    )

    # ---------------- SECTION 6: MASTER COMPLEXITY, FORMULAS & PYQ TRAPS ----------------
    cx_sec = _card(
        "6.1 Master Time & Space Complexity Matrix (Algorithms & Data Structures)",
        "IMP",
        "Verified Big-O Sheet",
        """
        <table class='ctbl'>
          <tr><th>Algorithm / Data Structure</th><th>Best</th><th>Average</th><th>Worst</th><th>Aux Space</th><th>Stable / Exam Note</th></tr>
          <tr><td><strong>Array Access / Mid Insert</strong></td><td>O(1) / O(1)</td><td>O(1) / O(n)</td><td>O(1) / O(n)</td><td>O(1)</td><td>Contiguous random access</td></tr>
          <tr><td><strong>Linked List Head / Tail Del (SLL)</strong></td><td>O(1) / O(n)</td><td>O(1) / O(n)</td><td>O(1) / O(n)</td><td>O(1)</td><td>DLL node del O(1)</td></tr>
          <tr><td><strong>Stack / Circular Queue Ops</strong></td><td>O(1)</td><td>O(1)</td><td>O(1)</td><td>O(1) op</td><td>LIFO / FIFO array or LL</td></tr>
          <tr><td><strong>BST Search / Insert / Delete</strong></td><td>O(log n)</td><td>O(log n)</td><td><strong>O(n)</strong> skewed</td><td>O(h)</td><td>Inorder gives sorted</td></tr>
          <tr><td><strong>AVL Tree / Red-Black / B-Tree</strong></td><td>O(log n)</td><td>O(log n)</td><td><strong>O(log n)</strong></td><td>O(log n)</td><td>Strict balanced height</td></tr>
          <tr><td><strong>Binary Heap (Peek / Push-Pop / Build)</strong></td><td>O(1)</td><td>O(log n)</td><td>O(log n) / <strong>O(n)</strong></td><td>O(1)</td><td>Floyd BuildHeap = O(n)!</td></tr>
          <tr><td><strong>Hash Table / unordered_map</strong></td><td>O(1)</td><td>O(1)</td><td>O(n)</td><td>O(n)</td><td>Avg assumes low load α</td></tr>
          <tr><td><strong>Linear Search / Binary Search</strong></td><td>O(1) / O(1)</td><td>O(n) / O(log n)</td><td>O(n) / <strong>O(log n)</strong></td><td>O(1)</td><td>Binary needs sorted arr</td></tr>
          <tr><td><strong>Bubble (Opt) / Insertion Sort</strong></td><td><strong>O(n)</strong></td><td>O(n^2)</td><td>O(n^2)</td><td>O(1)</td><td>Yes ✓ (Stable, Adaptive)</td></tr>
          <tr><td><strong>Selection Sort</strong></td><td>O(n^2)</td><td>O(n^2)</td><td>O(n^2)</td><td>O(1)</td><td>No ✗ (Min O(n) swaps)</td></tr>
          <tr><td><strong>Merge Sort</strong></td><td>O(n log n)</td><td>O(n log n)</td><td><strong>O(n log n)</strong></td><td>O(n)</td><td>Yes ✓ (Best for LL/Ext)</td></tr>
          <tr><td><strong>Quick Sort</strong></td><td>O(n log n)</td><td>O(n log n)</td><td><strong>O(n^2)</strong> sorted</td><td>O(log n)</td><td>No ✗ (Fastest cache)</td></tr>
          <tr><td><strong>Heap Sort</strong></td><td>O(n log n)</td><td>O(n log n)</td><td><strong>O(n log n)</strong></td><td><strong>O(1)</strong></td><td>No ✗ (Guaranteed+In-place)</td></tr>
          <tr><td><strong>Counting / Radix / Bucket Sort</strong></td><td>O(n+k)</td><td>O(n+k)/O(d(n+b))</td><td>O(n+k) / O(n^2) Bkt</td><td>O(n+k)</td><td>Yes ✓ (Non-comparison)</td></tr>
          <tr><td><strong>BFS / DFS / Topo Sort (Adj List)</strong></td><td>O(V + E)</td><td>O(V + E)</td><td>O(V + E)</td><td>O(V)</td><td>Matrix takes O(V^2)</td></tr>
          <tr><td><strong>Dijkstra / Bellman / Floyd / MST</strong></td><td>—</td><td>—</td><td>O((V+E)logV) / O(VE) / O(V^3)</td><td>O(V)/O(V^2)</td><td>Kruskal E log E, Prim E log V</td></tr>
        </table>"""
    )

    frm_sec = _card(
        "6.2 Essential Formulas, Quick Syntax & BPSC TRE High-Yield Traps",
        "IMP",
        "Last-Minute Verification & PYQ Pattern Bank",
        f"""
        <div class='mini-grid'>
          <div>
            <ul class='cpts'>
              <li><strong>Row-Major:</strong> <code>B + w·[(i-Lr)N + (j-Lc)]</code> | <strong>Col-Major:</strong> <code>B + w·[(j-Lc)M + (i-Lr)]</code></li>
              <li><strong>Circular Queue Full:</strong> <code>(rear+1)%N == front</code> | Count: <code>(rear-front+N)%N+1</code></li>
              <li><strong>Binary Tree Bounds:</strong> Level k max <code>2^k</code>; Total max <code>2^(h+1)-1</code>; Min H <code>floor(log2 n)</code>; Catalan <code>C(2n,n)/(n+1)</code>; Strict leaves L → Total <code>2L-1</code>.</li>
              <li><strong>Graph &amp; Hashing:</strong> <code>∑deg(v)=2E</code>; Simple max edges <code>V(V-1)/2</code>; Tree/MST <code>V-1</code> edges; Load factor <code>α = n/m</code> (Chaining miss <code>1+α</code>, hit <code>1+α/2</code>).</li>
            </ul>
          </div>
          <div>
            <div class='trap-mini'><strong>Top BPSC TRE PYQ Traps {b('IMP')}:</strong>
              <br>• BST Inorder traversal ALWAYS yields sorted ascending keys; AVL worst case is <code>O(log n)</code>.
              <br>• Abstract class in C++ has ≥1 pure virtual (<code>= 0</code>) and CANNOT be instantiated.
              <br>• <code>sizeof('A')</code> is <code>4</code> (int) in C, <code>1</code> (char) in C++. <code>:: . .* ?: sizeof</code> cannot overload!
              <br>• <code>BuildHeap</code> takes <strong>O(n)</strong>; <code>QuickSort</code> worst = <strong>O(n^2)</strong>; <code>Floyd-Warshall</code> = <strong>O(V^3)</strong> DP!
              <br>• Reconstructing a unique Binary Tree requires <strong>Inorder</strong> + (Preorder OR Postorder).
              <br>• <code>static</code> local keeps value across calls &amp; defaults to 0; <code>free(p); p=NULL;</code> stops dangling pointers.
            </div>
          </div>
        </div>"""
    )

    algo_vis2 = _card(
        "4.2b Visual Reference: Dijkstra Relaxation, Kruskal MST & P/NP Classes",
        "IMP",
        "Greedy Edge Relaxation, Spanning Tree V-1 Rule & Complexity Venn",
        svgs.svg_mst_shortest_path() + svgs.svg_p_np_venn()
    )

    syntax_sec = _card(
        "4.3 Essential Exam Syntax & Core Code Idioms (C, C++, Trees, Search & Graph)",
        "HIGH",
        "Compact Compilable Patterns for Output & Code-Tracing Questions",
        f"""
        <div class='mini-grid'>
          <div>
            {eng.highlight_cpp('''// 1. C: Pointers, malloc & Function Ptr
int add(int a, int b) { return a + b; }
int *p = (int*)calloc(4, sizeof(int));
int (*fp)(int,int) = add; // fp(3,4)==7
free(p); p = NULL;        // No dangling!

// 2. C++: Abstract Class & STL
class S { public: virtual void f()=0; virtual ~S(){} };
sort(v.begin(), v.end()); // Introsort O(n log n)
unordered_map<int,int> m; // Avg O(1) lookup''')}
          </div>
          <div>
            {eng.highlight_cpp('''// 3. Binary Search & BST Insert
int bs(int a[], int n, int k) {
  int l=0, r=n-1;
  while(l<=r){ int m=l+(r-l)/2;
    if(a[m]==k) return m; (a[m]<k)? l=m+1 : r=m-1; }
  return -1;
}
Node* ins(Node* r, int k) {
  if(!r) return new Node(k);
  if(k < r->v) r->L=ins(r->L,k); else r->R=ins(r->R,k);
  return r;
}''')}
          </div>
        </div>"""
    )

    return (
        c_sec1 + c_sec2 + c_sec3
        + cpp_sec1 + cpp_sec2 + cpp_vis
        + ds_sec1 + ds_vis1 + ds_sec2 + ds_vis2
        + algo_sec1 + algo_vis1 + algo_sec2 + algo_vis2 + syntax_sec
        + cmp_sec
        + cx_sec + frm_sec
    )


def main():
    os.makedirs(TMP_DIR, exist_ok=True)
    html_p = os.path.join(TMP_DIR, "_dsa_cheat.html")
    raw_p = os.path.join(TMP_DIR, "_dsa_cheat_raw.pdf")

    body = build_cheat_body()
    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CHEAT_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT COMPUTER SCIENCE)  •  ALL-IN-ONE REVISION CHEAT BOOK</span>
      <span class="pill">100% SYLLABUS COVERED · IMP TAGGED</span>
    </div>
    <h1>Data Structures &amp; Algorithms — Complete Quick Revision Cheat Sheet</h1>
    <p>Concise Definitions, Syntax, Formulas, Complexity Matrices, All 19 Comparisons &amp; Exam Traps (C, C++, DS &amp; Algorithms)</p>
  </div>
  {eng._fmt_inline_md(body)}
</body></html>"""

    with open(html_p, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = eng._find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={raw_p}", eng._uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    doc = pymupdf.open(raw_p)
    tot = len(doc)
    reg_p = r"C:\Windows\Fonts\cambria.ttc"
    bld_p = r"C:\Windows\Fonts\cambriab.ttf"
    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        if os.path.exists(reg_p):
            pg.insert_font(fontname="CambriaReg", fontfile=reg_p)
        if os.path.exists(bld_p):
            pg.insert_font(fontname="CambriaBold", fontfile=bld_p)
        fr = "CambriaReg" if os.path.exists(reg_p) else "helv"
        fb = "CambriaBold" if os.path.exists(bld_p) else "helv"
        if pi > 1:
            pg.draw_line((28, 22), (r.width - 28, 22), color=(0.82, 0.86, 0.92), width=0.6)
            pg.insert_text((28, 17), "BPSC TRE 4.0  |  DSA Quick Revision Cheat Sheet (C, C++, DS & Algorithms)", fontname=fr, fontsize=7.5, color=(0.35, 0.42, 0.52))
            pg.insert_text((r.width - 110, 17), "CHEAT SHEET · IMP", fontname=fb, fontsize=7.5, color=(0.70, 0.33, 0.04))
        pg.draw_line((28, r.height - 24), (r.width - 28, r.height - 24), color=(0.78, 0.83, 0.90), width=0.7)
        pg.insert_text(
            (28, r.height - 13),
            "BPSC TRE 4.0 Computer Science  |  DSA Quick Revision Cheat Sheet  |  Rajkumar Sharma",
            fontname=fr, fontsize=7.7, color=(0.30, 0.36, 0.46),
        )
        pg.insert_text((r.width - 78, r.height - 13), f"Page {pi} of {tot}", fontname=fb, fontsize=7.7, color=(0.06, 0.14, 0.36))

    # Add outline bookmarks for quick navigation
    toc = [[1, "DSA Quick Revision Cheat Sheet (Cover)", 1]]
    for title in [
        "1.1 C Foundations, Tokens & Control Flow",
        "1.2 C Arrays, Strings, Functions & Storage Classes",
        "1.3 C Pointers, Structs, DMA, Files & Bitwise",
        "2.1 C++ Basics, C vs C++, Overloading & Memory",
        "2.2 C++ OOP, Virtual, Templates & STL",
        "3.1 DS Foundations, Arrays, Linked Lists, Stacks & Queues",
        "3.2 Trees, BST, AVL, Heaps, B-Trees, Graphs & Hashing",
        "4.1 Algorithm Analysis, Master Thm, Search & 9 Sorts",
        "4.2 Design Paradigms, Graph Algos & P/NP",
        "4.3 Essential Exam Syntax & Core Code Idioms",
        "5. All 19 Important Comparisons Matrix",
        "6.1 Master Time & Space Complexity Sheet",
        "6.2 Exam Formulas & BPSC TRE Traps",
    ]:
        prefix = title.split(" ", 1)[0]
        found_pg = 1
        for pi, pg in enumerate(doc, 1):
            if prefix in pg.get_text("text"):
                found_pg = pi
                break
        toc.append([2, title, found_pg])
    doc.set_toc(toc)

    os.makedirs(os.path.dirname(OUT_CHEAT), exist_ok=True)
    tmp_out = OUT_CHEAT + ".tmp.pdf"
    doc.save(tmp_out, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp_out, OUT_CHEAT)
    print(f"BUILT DSA_Cheat.pdf cleanly: {OUT_CHEAT} ({tot} pages)")


if __name__ == "__main__":
    main()
