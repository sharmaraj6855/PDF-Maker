"""
Build High-Yield 7-8 Page DSA Quick Revision Cheat Book using Unified Engine
  -> BPSC TRE 4.0/2.Data_Structures_and_Algorithms/DSA_Cheat.pdf

Covers:
  - 100% C, C++, Data Structures & Algorithms syllabus (beginner to advanced)
  - Visual SVG architecture / pointer / tree / heap / graph / sorting diagrams
  - All 19 Important Comparisons Matrix + Master Time/Space Complexity Matrix
  - Simple Analogies, 5-Point Last-Minute Checklist & Essential Code Idioms
  - Top 8 Verified BPSC TRE / GATE DSA PYQs & Output Traps
  - Clickable Page-1 Quick Jump pills, PDF Bookmarks, MIMP/IMP/PYQ badges,
    transparent CH XX header stamps, centered tables & Rajkumar Sharma footer.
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
    render_cheat_book,
)
import dsa_svgs as svgs


def _pure_cambria(s: str) -> str:
    """Keep glyph set purely inside Cambria (avoid CambriaMath/SegoeUISymbol fallback)."""
    for old, new in (
        ("\u2713", "Yes"),
        ("\u2717", "No"),
        ("\u2208", "in"),
        ("\u2286", "sub"),
        ("\u2229", "AND"),
        ("\u2211", "Sum "),
        ("\u27f9", "=>"),
        ("\u2190", "<-"),
        ("\u2192", "->"),
        ("\u2191", "^"),
        ("\u2194", "<->"),
        ("\u2264", "<="),
        ("\u2265", ">="),
        ("\u2260", "!="),
        ("\u2261", "=="),
    ):
        s = s.replace(old, new)
    return s


def _svg2(s1: str, s2: str) -> str:
    return (
        "<div class='grid2'>"
        f"<div class='svg-box'>{_pure_cambria(s1)}</div>"
        f"<div class='svg-box'>{_pure_cambria(s2)}</div>"
        "</div>"
    )


def spec_dsa() -> dict:
    # --- 1. C PROGRAMMING ---
    c_11 = card(
        "1.1 C Foundations, Data Types, Precedence & Control Flow",
        "MIMP",
        "<ul class='pts'>"
        "<li><b>C Pipeline (`1972 Ritchie`):</b> `.c` -> Preprocessor (`#include/#define` -> `.i`) -> Compiler (`.s`) -> Assembler (`.o`) -> Linker (`.exe`); starts at `int main(void)`.</li>"
        "<li><b>Types &amp; Ranges:</b> `char` (`1B`, `-128..127` / `0..255`), `short` (`2B`), `int` (`4B`), `float` (`4B`, 6 digits), `double` (`8B`, 15 digits); implicit `char->int->float->double`.</li>"
        f"<li><b>Operator Precedence ({pb('PYQ')}):</b> `() [] -> .` (`L->R`) &gt; Unary `++ -- ! ~ * &amp; sizeof` (<b>R-&gt;L</b>) &gt; `* / %` &gt; `+ -` &gt; `&lt;&lt; &gt;&gt;` &gt; `&lt; &lt;= ==` &gt; `&amp; ^ | &amp;&amp; ||` &gt; Ternary `?:` (<b>R-&gt;L</b>) &gt; `=` (<b>R-&gt;L</b>). Short-circuit `0 &amp;&amp; y++` skips `y++`!</li>"
        "<li><b>`switch` &amp; Loops:</b> `switch` accepts <b>int/char ONLY</b> (no float/str); missing `break;` triggers fall-through! `do-while` runs `&gt;= 1` time (`exit-check`).</li>"
        "</ul>"
        + f"<div class='svg-box'>{_pure_cambria(svgs.svg_c_memory_layout())}</div>",
        sub="32 Keywords, Right-to-Left Unary/Ternary, Short-Circuit & Memory Layout",
    )

    c_12 = card(
        "1.2 C Arrays, Strings, Pointers, Structs, DMA & Storage Classes",
        "MIMP",
        "<ul class='pts'>"
        "<li><b>2D Arrays Formula (`PYQ`):</b> <b>Row-Major:</b> `B + w*[(i-Lr)*N + (j-Lc)]` · <b>Col-Major:</b> `B + w*[(j-Lc)*M + (i-Lr)]`; `arr[i] == *(arr+i) == i[arr]`.</li>"
        "<li><b>4 Storage Classes:</b> `auto` (Stack, garbage), `register` (CPU reg, <b>no `&amp;x`</b>), <b>`static` (BSS `0`, persists across calls!)</b>, `extern` (cross-file link).</li>"
        "<li><b>`struct` vs `union`:</b> `struct` sums member sizes + alignment padding; <b>`union` shares max member size (`1` active!)</b>.</li>"
        "<li><b>Heap DMA (`stdlib.h`) &amp; Traps:</b> `malloc(n*sz)` (garbage), `calloc(n,sz)` (`0`-init), `free(p); p=NULL;` blocks Dangling Ptr! Macro `#define SQ(x) ((x)*(x))`!</li>"
        "<li><b>Files &amp; Bitwise:</b> `fopen(\"r/w/a/rb\")`, `EOF (-1)`, `fseek/ftell`; `x &amp; 1` (odd), `x &amp; (x-1) == 0` (power of `2`), `x &lt;&lt; k = x*2^k`.</li>"
        "</ul>"
        + f"<div class='svg-box'>{_pure_cambria(svgs.svg_pointer_diagram())}</div>",
        sub="Row/Col-Major Math, static Persistence, Union Overlap, calloc vs malloc",
    )

    # --- 2. C++ & OOP ---
    cpp_2 = card(
        "2.1 C++ vs C, References, OOP, Virtual/vtable, Templates & STL",
        "MIMP",
        "<ul class='pts'>"
        "<li><b>C++ Essentials (`Stroustrup`):</b> `sizeof('A')` = <b>`1B` in C++ vs `4B` in C</b>; `struct` defaults `public` vs `class` `private`; empty class = `1 byte`.</li>"
        "<li><b>Overload / Inline / Refs:</b> Overloading differentiates param count/type (return type alone fails!); default args fill <b>right-to-left</b>; Reference `int&amp; r=x` cannot be NULL/rebound. `new/delete` call Constructors/Destructors (`Base->Derived` Ctor; `Derived->Base` Dtor!).</li>"
        "<li><b>Diamond &amp; `vtable` (`PYQ`):</b> `virtual public Base` fixes Diamond duplicate; `virtual void f() = 0;` creates <b>Abstract Class</b>; `:: . .* ?: sizeof typeid` CANNOT overload!</li>"
        "<li><b>STL (`O` complexity):</b> `vector` (`O(1)` index), `list` (`O(1)` mid splice), `set/map` (<b>Red-Black Tree `O(log n)` sorted</b>), `unordered_map` (Hash `O(1)` avg), `sort()` (`Introsort O(n log n)`).</li>"
        "</ul>"
        + _svg2(svgs.svg_cpp_diamond_vtable(), svgs.svg_recursion_stack()),
        sub="Ctor/Dtor Order, Virtual Diamond Fix, vptr/vtable & STL Big-O",
    )

    # --- 3. DATA STRUCTURES ---
    ds_31 = card(
        "3.1 Asymptotics, Linked Lists (SLL/DLL/CLL), Stacks & Queues",
        "MIMP",
        "<ul class='pts'>"
        "<li><b>Asymptotics Order (`PYQ`):</b> `1 &lt; log log n &lt; log n &lt; sqrt(n) &lt; n &lt; n log n &lt; n^2 &lt; n^3 &lt; 2^n &lt; n!`; `Big-O` (upper), `Omega` (lower), `Theta` (tight).</li>"
        "<li><b>Sparse Matrix &amp; Linked Lists:</b> Sparse stores 3-Tuples `(R, C, V)`. SLL tail delete needs `O(n)` without prev; <b>DLL deletes given node in `O(1)`</b>! Circular LL serves OS Round-Robin.</li>"
        "<li><b>Stack (`LIFO`) &amp; Postfix:</b> Push/Pop `O(1)`; uses: Recursion, DFS, Parentheses, Infix->Postfix (`^` R->L &gt; `* / %` &gt; `+ -` L->R); pop `B`, then `A` -> `A op B`.</li>"
        "<li><b>Queues (`FIFO`, Circular, PQ):</b> Circular Queue full when <b>`(rear+1)%N == front`</b>; Count = `(rear-front+N)%N+1`. Deque models both Stack &amp; Queue; Priority Queue uses Heap `O(log n)`!</li>"
        "</ul>"
        + _svg2(svgs.svg_linked_list(), svgs.svg_stack_and_queue()),
        sub="SLL vs DLL O(1), Postfix Eval Order, Circular Wrap & Priority Queue",
    )

    ds_32 = card(
        "3.2 Trees, Traversals, BST, AVL Rotations & Binary Heaps",
        "MIMP",
        "<ul class='pts'>"
        "<li><b>Binary Tree Bounds (`PYQ`):</b> `N` nodes = `N-1` edges; level `k` max `2^k`; height `h` max `2^(h+1)-1`; min `h = floor(log2 n)`; Strict BT `L` leaves = `2L-1` nodes; <b>Catalan: `C(2n,n)/(n+1)`</b>!</li>"
        "<li><b>Traversals &amp; BST:</b> Pre (`NLR`), <b>Inorder (`LNR` = BST Sorted Asc!)</b>, Post (`LRN`). Unique tree needs <b>Inorder + (Pre OR Post)</b>! Delete 2-child node swaps <b>Inorder Successor</b> (`min right`).</li>"
        "<li><b>AVL Tree (`O(log n)`):</b> Balance Factor `H(L) - H(R) in {-1, 0, +1}`; 4 rotations: `LL` (Right), `RR` (Left), `LR`, `RL`.</li>"
        "<li><b>Binary Heap (`0-idx`):</b> `left = 2i+1`, `right = 2i+2`, `parent = (i-1)//2`; peek `O(1)`, push/pop `O(log n)`, <b>Floyd `BuildHeap = O(n)`</b>!</li>"
        "</ul>"
        + f"<div class='svg-box'>{_pure_cambria(svgs.svg_bst_and_avl())}</div>",
        sub="Catalan Count, Inorder Sorted BST, AVL BF Rotations & Floyd O(n) BuildHeap",
    )

    ds_33 = card(
        "3.3 B/B+ Trees, Graph Representations, BFS/DFS & Hashing",
        "MIMP",
        "<ul class='pts'>"
        "<li><b>B-Tree vs B+ Tree (`DBMS`):</b> B-Tree puts data in all nodes; <b>B+ Tree puts record ptrs ONLY in linked leaves</b> -> higher branching fan-out &amp; instant range scans!</li>"
        "<li><b>Graphs (`Handshaking`):</b> `Sum deg(v) = 2|E|`; simple undirected max `V(V-1)/2` edges. Matrix = `O(V^2)` space (`O(1)` check); List = `O(V+E)` (sparse). BFS (Queue shortest unweighted) &amp; DFS (Stack/Rec cycles/topo) = `O(V+E)`.</li>"
        "<li><b>Hashing (`alpha = n/m`):</b> Linear Probing `(h+i)%m` (`primary clustering`), Quadratic (`(h+i^2)%m`, secondary), Double Hash (`best!`); Separate Chaining allows `alpha &gt; 1` (`miss 1+alpha, hit 1+alpha/2`).</li>"
        "</ul>"
        + _svg2(svgs.svg_heap_and_hashing(), svgs.svg_graph_and_reps()),
        sub="B+ Leaf Linkage, Handshaking 2E, Probing Clustering & Chaining Math",
    )

    # --- 4. ALGORITHMS ---
    algo_41 = card(
        "4.1 Master Theorem, Binary Search & All 9 Sorting Algorithms",
        "MIMP",
        "<ul class='pts'>"
        "<li><b>Master Thm (`T(n) = aT(n/b) + Theta(n^d)`):</b> `p = log_b(a)`. `p &gt; d => Theta(n^p)` | `p == d => Theta(n^d log n)` (`MergeSort a=2,b=2,d=1`) | `p &lt; d => Theta(n^d)`.</li>"
        "<li><b>Binary Search:</b> Sorted random-access ONLY, `mid = l + (r-l)/2`, worst `floor(log2 n)+1 = O(log n)` comparisons. Comparison lower bound = `Omega(n log n)`!</li>"
        "<li><b>9 Sorts Summary (`PYQ`):</b> <b>Bubble</b> (`O(n)` flag, stable), <b>Selection</b> (`O(n^2)`, min `O(n)` swaps, unstable), <b>Insertion</b> (`O(n)` nearly sorted, stable), <b>Merge</b> (`O(n log n)` always, `O(n)` space, stable, LL/External), <b>Quick</b> (`O(n log n)` avg, <b>`O(n^2)` sorted end-pivot</b>, unstable), <b>Heap</b> (`O(n log n)` always, `O(1)` space, unstable), Linear non-comp: <b>Counting `O(n+k)`</b>, <b>Radix `O(d(n+b))`</b>, <b>Bucket `O(n+k)`</b> (ALL stable!).</li>"
        "</ul>"
        + _svg2(svgs.svg_merge_sort_tree(), svgs.svg_sorting_quicksort()),
        sub="Master Theorem 3 Cases, n log n Lower Bound & All 9 Sorts Comparison",
    )

    algo_42 = card(
        "4.2 Greedy, DP, Backtracking, Graph Algos, P/NP & Code Idioms",
        "MIMP",
        "<ul class='pts'>"
        "<li><b>Greedy vs DP (`PYQ`):</b> Greedy locks local best (`Activity Sel, Huffman, Fractional Knapsack, Kruskal/Prim, Dijkstra`); <b>DP</b> needs Overlapping Subproblems + Optimal Substructure (`0/1 Knapsack O(nW), LCS O(mn), Floyd-Warshall O(V^3)`).</li>"
        "<li><b>Shortest Path &amp; MST (`V-1` edges):</b> Unweighted = <b>BFS</b> `O(V+E)`; Non-neg weights = <b>Dijkstra</b> `O((V+E)log V)`; Neg edges + neg-cycle = <b>Bellman-Ford</b> `O(VE)` (`V-1` passes); All-pairs = <b>Floyd</b> `O(V^3)`. <b>Kruskal</b> `O(E log E)` (DSU edges, sparse) vs <b>Prim</b> `O(E log V)` (Min-Heap, dense). <b>Topo Sort = DAG ONLY!</b></li>"
        "<li><b>Backtrack vs B&amp;B &amp; P/NP:</b> Backtrack uses DFS + constraints (`N-Queens`); B&amp;B uses BFS/bounds (`TSP`). `P sub NP`, <b>NP-Complete = `NP AND NP-Hard`</b> (`SAT, 3-SAT, Clique`), `Halting Problem` = NP-Hard!</li>"
        "</ul>"
        + "<div class='grid2'>"
        + "<div>"
        + codeblk(
            "int bs(int a[], int n, int k) {\n"
            "  int l = 0, r = n - 1;\n"
            "  while (l <= r) { int m = l + (r-l)/2;\n"
            "    if (a[m] == k) return m;\n"
            "    (a[m] < k) ? (l = m+1) : (r = m-1); }\n"
            "  return -1;\n"
            "}",
            "Binary Search O(log n)",
            "C++",
        )
        + "</div>"
        + f"<div class='svg-box'>{_pure_cambria(svgs.svg_mst_shortest_path() + svgs.svg_p_np_venn())}</div>"
        + "</div>",
        sub="Dijkstra vs Bellman vs Floyd, Kruskal DSU vs Prim & Core Binary Search Code",
    )

    # --- 5. ALL 19 COMPARISONS MATRIX ---
    cmp_rows = [
        ("1. C vs C++", "Procedural; sizeof('A')=4; malloc/free", "OOP+Generic; sizeof('A')=1; new/delete", pcluster()),
        ("2. Compiler vs Interpreter", "Translates whole file; fast exe; lists all errors", "Line-by-line run; slower; stops on 1st error", pb("MIMP")),
        ("3. Array vs Linked List", "Contiguous RAM; O(1) index; Binary Search OK", "Non-contiguous Heap; O(n) index; O(1) ptr ins", pcluster()),
        ("4. Stack vs Queue", "LIFO; 1 end (TOP); Recursion, DFS, Postfix", "FIFO; 2 ends (REAR/FRONT); BFS, CPU Sched", pcluster()),
        ("5. Linear vs Non-Linear", "Single sequence (Array, LL, Stack, Queue)", "Tree, BST, Heap, Graph (Hierarchy/Network)", pb("IMP")),
        ("6. Singly vs Doubly LL", "1 ptr (next); 1-way; tail del O(n)", "2 ptrs (prev+next); 2-way; O(1) del given node", pb("MIMP")),
        ("7. Linear vs Circular Q", "Linear wastes front slots (False Overflow)", "Wraps (rear+1)%N == front reuses slots cleanly", pb("MIMP")),
        ("8. BFS vs DFS", "Queue; Level-order; Unweighted shortest path", "Stack/Rec; Depth-first; Cycles, Topo Sort", pcluster()),
        ("9. Tree vs Graph", "Acyclic connected; exact V-1 edges; 1 root", "Cycles/disconnected allowed; any edge count", pcluster()),
        ("10. Binary Tree vs BST", "Any values; <=2 children; search O(n)", "Left < Root < Right; Inorder = Sorted asc!", pcluster()),
        ("11. Min vs Max Heap", "Parent <= Children; Root = Min (Dijkstra/Prim)", "Parent >= Children; Root = Max (HeapSort)", pb("MIMP")),
        ("12. Static vs Dynamic", "Compile-time / Stack fixed size; auto freed", "Runtime Heap (malloc/new); manual free/delete", pb("MIMP")),
        ("13. Value vs Reference", "Copies value; caller variable safe", "Passes address/alias; mutates caller variable", pcluster()),
        ("14. Struct vs Union", "Sum of fields (+padding); all active", "Max field size ONLY; shared RAM, 1 active", pb("MIMP")),
        ("15. Recursion vs Iteration", "Call stack O(depth); cleaner trees; overflow risk", "Loops O(1) space; faster, zero stack frame", pb("IMP")),
        ("16. Linear vs Binary Search", "Works on unsorted list; O(n) worst", "Sorted random-access ONLY; O(log n) worst", pcluster()),
        ("17. Stable vs Unstable", "Keeps equal order (Ins, Bub, Merge, Count)", "May swap equals (Quick, Heap, Selection)", pcluster()),
        ("18. Greedy vs DP", "Local best once; no re-eval (Dijkstra/MST)", "All subproblems + memo/table (0/1 Knap/Floyd)", pcluster()),
        ("19. Best / Avg / Worst", "Best = Omega lower | Avg = expected case", "Worst = O upper guarantee (exam benchmark)", pb("MIMP")),
    ]
    cmp_trs = "".join(
        f"<tr><td><b>{k}</b></td><td>{a}</td><td>{b}</td><td>{p}</td></tr>"
        for k, a, b, p in cmp_rows
    )
    cmp_5 = card(
        "5. All 19 Important Comparisons & Differences Matrix (Centered Exam Table)",
        "MIMP",
        f"<table><tr><th>Comparison Pair</th><th>Option A</th><th>Option B</th><th>Priority</th></tr>{cmp_trs}</table>",
        sub="Complete 19 Syllabus Distinction Pairs for BPSC TRE 4.0",
    )

    # --- 6. COMPLEXITY & SIMPLE ANALOGIES ---
    cx_61 = card(
        "6.1 Master Time & Space Complexity Matrix (Algorithms & Data Structures)",
        "MIMP",
        "<table>"
        "<tr><th>Algorithm / DS</th><th>Best</th><th>Average</th><th>Worst</th><th>Aux Space</th><th>Exam Note</th></tr>"
        "<tr><td><b>Array Access / Mid Ins</b></td><td>`O(1) / O(1)`</td><td>`O(1) / O(n)`</td><td>`O(1) / O(n)`</td><td>`O(1)`</td><td>Contiguous random access</td></tr>"
        "<tr><td><b>SLL Head / Tail Del</b></td><td>`O(1) / O(n)`</td><td>`O(1) / O(n)`</td><td>`O(1) / O(n)`</td><td>`O(1)`</td><td>DLL given-node del `O(1)`</td></tr>"
        "<tr><td><b>Stack / Circular Queue</b></td><td>`O(1)`</td><td>`O(1)`</td><td>`O(1)`</td><td>`O(1)` op</td><td>LIFO / FIFO array or LL</td></tr>"
        "<tr><td><b>BST Search / Ins / Del</b></td><td>`O(log n)`</td><td>`O(log n)`</td><td><b>`O(n)` skewed</b></td><td>`O(h)`</td><td>Inorder gives sorted keys</td></tr>"
        "<tr><td><b>AVL / RB / B-Tree</b></td><td>`O(log n)`</td><td>`O(log n)`</td><td><b>`O(log n)`</b></td><td>`O(log n)`</td><td>Strict height balance</td></tr>"
        "<tr><td><b>Binary Heap (Peek/Push/Build)</b></td><td>`O(1)`</td><td>`O(log n)`</td><td>`O(log n) / O(n)`</td><td>`O(1)`</td><td><b>Floyd BuildHeap = `O(n)`!</b></td></tr>"
        "<tr><td><b>Hash Table / unordered_map</b></td><td>`O(1)`</td><td>`O(1)`</td><td>`O(n)`</td><td>`O(n)`</td><td>Avg assumes low `alpha`</td></tr>"
        "<tr><td><b>Linear / Binary Search</b></td><td>`O(1) / O(1)`</td><td>`O(n) / O(log n)`</td><td>`O(n) / O(log n)`</td><td>`O(1)`</td><td>Binary needs sorted array</td></tr>"
        "<tr><td><b>Bubble (Flag) / Insertion</b></td><td><b>`O(n)`</b></td><td>`O(n^2)`</td><td>`O(n^2)`</td><td>`O(1)`</td><td><b>Stable + Adaptive</b></td></tr>"
        "<tr><td><b>Selection Sort</b></td><td>`O(n^2)`</td><td>`O(n^2)`</td><td>`O(n^2)`</td><td>`O(1)`</td><td>Unstable · Min `O(n)` swaps</td></tr>"
        "<tr><td><b>Merge Sort</b></td><td>`O(n log n)`</td><td>`O(n log n)`</td><td><b>`O(n log n)`</b></td><td>`O(n)`</td><td>Stable · Best for LL/Disk</td></tr>"
        "<tr><td><b>Quick Sort</b></td><td>`O(n log n)`</td><td>`O(n log n)`</td><td><b>`O(n^2)` sorted</b></td><td>`O(log n)`</td><td>Unstable · Fastest cache</td></tr>"
        "<tr><td><b>Heap Sort</b></td><td>`O(n log n)`</td><td>`O(n log n)`</td><td><b>`O(n log n)`</b></td><td><b>`O(1)`</b></td><td>Unstable · Guaranteed In-place</td></tr>"
        "<tr><td><b>Counting / Radix / Bucket</b></td><td>`O(n+k)`</td><td>`O(n+k)/O(d(n+b))`</td><td>`O(n+k)`</td><td>`O(n+k)`</td><td><b>Stable</b> (Non-comparison)</td></tr>"
        "<tr><td><b>BFS / DFS / Topo (List)</b></td><td>`O(V + E)`</td><td>`O(V + E)`</td><td>`O(V + E)`</td><td>`O(V)`</td><td>Matrix uses `O(V^2)`</td></tr>"
        "<tr><td><b>Dijkstra / Bellman / Floyd</b></td><td>—</td><td>—</td><td>`O((V+E)logV) / VE / V^3`</td><td>`O(V) / O(V^2)`</td><td>Kruskal `E log E`, Prim `E log V`</td></tr>"
        "</table>",
        sub="Every Complexity Asked in BPSC TRE / STET / GATE CS",
    )

    cx_62 = card(
        "6.2 Simple Analogies, Formulas & 5-Point Exam Hall Checklist",
        "MIMP",
        "<div class='ex-box'><b>Easy Mental Models:</b> "
        "<ul class='pts'>"
        "<li><b>Stack vs Queue:</b> Stack = stack of cafeteria plates (Last-In First-Out); Queue = railway ticket line (First-In First-Out).</li>"
        "<li><b>Circular Queue:</b> Clock dial wrapping cleanly from `11` back to `0` (`(rear+1)%N == front`) so no front slot goes wasted!</li>"
        "<li><b>Greedy vs DP:</b> Greedy picks biggest coin each step (`fast, shortsighted`); DP checks subproblem tables (`smart, global optimal`).</li>"
        "<li><b>`static` Variable:</b> A piggy bank kept permanently on a fixed shelf between visits instead of thrown away like `auto`!</li>"
        "</ul></div>"
        "<div class='fml-box'>Quick Formulas: Max Nodes(h) = `2^(h+1)-1` | Strict Leaves L -> `2L-1` nodes | Simple Graph Max `V(V-1)/2` | Circular Count `(rear-front+N)%N+1`</div>"
        "<div class='tip-box'><b>5-Point Exam Hall Checklist:</b><ol class='pts'>"
        "<li>`sizeof('A')` = `4` (C) vs `1` (C++); `:: . .* ?: sizeof` CANNOT overload; `malloc` leaves garbage vs `calloc` zero-fills!</li>"
        "<li>DLL deletes given node in `O(1)`; BST <b>Inorder = sorted</b>; Unique BT needs <b>Inorder + Pre/Post</b>!</li>"
        "<li><b>BuildHeap = `O(n)`</b>; HeapSort = `O(n log n)` + `O(1)` space; MergeSort = `O(n log n)` stable (`best for Linked List`).</li>"
        "<li><b>Kruskal</b> = `O(E log E)` (edges + DSU); <b>Dijkstra</b> fails negative edges (`Bellman-Ford O(VE)` detects neg cycle!).</li>"
        "<li><b>Topological Sort exists ONLY for DAGs</b>; `Chaining` permits `alpha &gt; 1`; NP-Complete = `NP AND NP-Hard`!</li>"
        "</ol></div>",
        sub="Real-Life Intuition, Formula Strip & Last-Minute Checklist",
    )

    # --- 7. TOP VERIFIED DSA PYQs / MCQs ---
    pyq_7 = card(
        "7.1 Core C++ STL / BST Code Patterns & Worked Complexity Tracing",
        "MIMP",
        "<div class='grid2'>"
        + "<div>"
        + codeblk(
            "class Shape { public: virtual void draw() = 0; virtual ~Shape(){} };\n"
            "vector<int> v = {40, 10, 30}; sort(v.begin(), v.end()); // O(n log n)\n"
            "unordered_map<int, int> freq; freq[10]++;               // Avg O(1)",
            "Abstract vtable + STL sort & Hash",
            "C++",
        )
        + "</div>"
        + "<div>"
        + codeblk(
            "Node* insertBST(Node* root, int key) {\n"
            "  if (!root) return new Node(key);\n"
            "  if (key < root->val) root->L = insertBST(root->L, key);\n"
            "  else                 root->R = insertBST(root->R, key);\n"
            "  return root;\n"
            "}",
            "BST Insert Avg O(log n) | Skew O(n)",
            "C++",
        )
        + "</div></div>"
        + "<div class='ex-box'><b>Worked Trace Check:</b> (1) <b>2D Row-Major (`int A[4][5]`, base `1000`, `w=4B`):</b> Addr(`A[2][3]`) = `1000 + 4*(2*5 + 3) = 1052`! "
        "(2) <b>Postfix Eval `5 3 2 * +`:</b> Push `5`, `3`, `2` -> `*` pops `3*2=6` -> `+` pops `5+6 = 11`! "
        "(3) <b>Tree Nodes (`Height h = 4`):</b> Max nodes `2^(4+1) - 1 = 31`; Strict BT with `10` leaves has `2*10 - 1 = 19` nodes!</div>",
        sub="Exam-Ready C++ / BST Idioms & Worked Address/Postfix Math",
    ) + card(
        "7.2 Top 8 Verified BPSC TRE / GATE DSA PYQs & Output Traps",
        "PYQ",
        mcq_block([
            ("MIMP", "BPSC TRE PYQ", "Minimum time complexity of building a Binary Max-Heap from an unsorted array of n elements?",
             "A) O(n)  B) O(n log n)  C) O(log n)  D) O(n^2)",
             "A) Floyd bottom-up BuildHeap runs in exact O(n) linear time (NOT O(n log n)!)."),
            ("MIMP", "BPSC TRE PYQ", "Which tree traversal on a Binary Search Tree (BST) ALWAYS produces elements in sorted ascending order?",
             "A) Preorder  B) Inorder (LNR)  C) Postorder  D) Level-order",
             "B) Inorder (Left -> Root -> Right) visits keys in non-decreasing sorted order."),
            ("MIMP", "GATE PYQ", "Which sorting algorithm guarantees O(n log n) worst-case time WITH O(1) auxiliary space?",
             "A) Merge Sort  B) Quick Sort  C) Heap Sort  D) Insertion Sort",
             "C) HeapSort = O(n log n) worst + O(1) aux space; Merge needs O(n) RAM; Quick can hit O(n^2)."),
            ("MIMP", "GATE PYQ", "Time complexity of Bellman-Ford Single-Source Shortest Path on graph with V vertices and E edges?",
             "A) O(V + E)  B) O(V * E)  C) O(V^3)  D) O(E log V)",
             "B) Bellman-Ford relaxes all E edges across V-1 passes => O(V * E), handling negative weights!"),
            ("MIMP", "STET PYQ", "Full/Empty wrap-around condition for a Circular Queue of size N (1 empty sentinel slot)?",
             "A) (rear+1)%N == front  B) rear == front  C) rear == N-1  D) front == -1",
             "A) (rear + 1) % N == front detects Circular Queue full without ambiguity!"),
            ("IMP", "GATE PYQ", "In C++, which operator set CANNOT be overloaded under any circumstance?",
             "A) + - * /  B) [] () ->  C) :: . .* ?: sizeof  D) << >> == !=",
             "C) Scope ::, member ., ptr-to-member .*, ternary ?:, sizeof and typeid cannot be overloaded!"),
            ("MIMP", "BPSC TRE PYQ", "To uniquely reconstruct a general Binary Tree, which pair of traversals is sufficient?",
             "A) Preorder + Postorder  B) Inorder + Preorder (or Postorder)  C) Pre + Level  D) Any single one",
             "B) Inorder is mandatory to split Left vs Right subtrees cleanly around each root!"),
            ("IMP", "GATE PYQ", "Worst-case time of QuickSort on an already sorted array using last element as pivot?",
             "A) O(n)  B) O(n log n)  C) O(n^2)  D) O(log n)",
             "C) Skewed (n-1, 0) partitions yield T(n) = T(n-1) + n => O(n^2); randomized pivot fixes it!"),
        ]),
        sub="Must-Solve Output & Complexity Questions Before Exam Hall",
    )

    return {
        "out_pdf": os.path.join(BPSC_ROOT, "2.Data_Structures_and_Algorithms", "DSA_Cheat.pdf"),
        "subject": "Data Structures & Algorithms (DSA)",
        "priority_label": "TIER 1 #2 • HIGHEST WEIGHTAGE PYQ",
        "title": "Data Structures & Algorithms (DSA) — Complete Revision Cheat Book",
        "subtitle": "C, C++ OOP/STL, Arrays, Linked Lists, Stacks/Queues, Trees/BST/AVL, Heaps, Graphs, 9 Sorts, Greedy/DP & Top PYQs",
        "sections": [
            ("1.1 C Basics, Precedence & Loops", "1.1 C Basics", "MIMP", c_11),
            ("1.2 Arrays, Pointers, DMA & Static", "1.2 C Ptrs/DMA", "MIMP", c_12),
            ("2.1 C++ OOP, Virtual, Diamond & STL", "2.1 C++ & STL", "MIMP", cpp_2),
            ("3.1 Linked Lists, Stacks & Queues", "3.1 LL/Stk/Q", "MIMP", ds_31),
            ("3.2 Trees, BST, AVL & Binary Heaps", "3.2 Trees/AVL", "MIMP", ds_32),
            ("3.3 B+ Trees, Graphs & Hashing", "3.3 Graph/Hash", "MIMP", ds_33),
            ("4.1 Master Thm & All 9 Sorts", "4.1 Sorts", "MIMP", algo_41),
            ("4.2 Greedy/DP, Shortest Path & Code", "4.2 Graph/DP", "MIMP", algo_42),
            ("5. All 19 Important Comparisons", "5. 19 Compares", "MIMP", cmp_5),
            ("6.1 Master Time/Space Complexity", "6.1 Big-O Sheet", "MIMP", cx_61),
            ("6.2 Analogies, Formulas & Checklist", "6.2 Checklist", "MIMP", cx_62),
            ("7. Code Idioms, Math & Top DSA PYQs", "7. Code & PYQs", "PYQ", pyq_7),
        ],
    }


def main() -> None:
    res = render_cheat_book(spec_dsa())
    print("DSA CHEAT:", res)


if __name__ == "__main__":
    main()
