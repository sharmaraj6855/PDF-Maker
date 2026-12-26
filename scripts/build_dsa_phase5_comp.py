"""
Phase 5: Generates all 3 PDFs inside
BPSC TRE 4.0/2.Data_Structures_and_Algorithms/Notes/05_Important_Comparisons/
covering all 19 Comparisons & Differences JSON topics cleanly in Cambria.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from dsa_notes_engine import NOTES_ROOT, pbadge, render_dsa_pdf

OUT_CMP = os.path.join(NOTES_ROOT, "05_Important_Comparisons")
MOD = "05. Comparisons"


def _cmp_tbl(title: str, tag: str, h1: str, h2: str, rows: list[tuple[str, str, str]], tip: str) -> str:
    trs = "".join(f"<tr><td><strong>{k}</strong></td><td>{a}</td><td>{b}</td></tr>" for k, a, b in rows)
    return f"""
  <div class='sec-card' style='break-inside:avoid;page-break-inside:avoid'>
    <div class='sec-hdr'><h2>{title}</h2> {pbadge(tag)}</div>
    <table><tr><th style='width:20%'>Parameter</th><th style='width:40%'>{h1}</th><th style='width:40%'>{h2}</th></tr>{trs}</table>
    <div class='tip-box'><strong>Exam Takeaway:</strong> {tip}</div>
  </div>"""


def make_01_lang_mem_func():
    body = (
        _cmp_tbl("1. C vs C++", "IMP", "C Programming", "C++ Programming", [
            ("Paradigm", "Procedural (Top-Down, function-centric)", "Multi-paradigm OOP + Generic + Procedural (Bottom-Up)"),
            ("Security", "No encapsulation / access modifiers", "Strong encapsulation via private, protected, public"),
            ("Polymorphism", "Not supported natively", "Function/Operator Overloading + Virtual Overriding"),
            ("Memory Ops", "malloc/calloc/free (library functions)", "new/delete (operators calling constructors/destructors)"),
            ("Literal 'A'", "Type int (sizeof('A') = 4 bytes)", "Type char (sizeof('A') = 1 byte)"),
        ], "BPSC repeatedly traps sizeof('A'), struct default access (public in C++, no methods in C), and virtuals!")
        + _cmp_tbl("2. Compiler vs Interpreter", "HIGH", "Compiler (C / C++)", "Interpreter (Python)", [
            ("Translation Unit", "Whole source program at once → machine code", "Statement-by-statement at runtime"),
            ("Speed & Errors", "Faster execution; lists ALL syntax errors together", "Slower execution; stops immediately at 1st error"),
            ("Output Binary", "Generates standalone executable (.exe/.out)", "No standalone binary; needs interpreter installed"),
        ], "JIT compilers (JVM/PyPy) hybridize both: compile hot bytecode paths at runtime.")
        + _cmp_tbl("3. Static vs Dynamic Memory Allocation", "IMP", "Static (Compile-Time / Stack)", "Dynamic (Runtime / Heap)", [
            ("Allocation Time", "Fixed at compile time / function entry", "Allocated on-demand at runtime via malloc/new"),
            ("Lifetime", "Ends when block/program exits", "Persists until explicit free() / delete"),
            ("Speed & Risk", "Faster (stack pointer move); Overflow risk", "Slightly slower; Fragmentation & Memory Leak risk"),
        ], "Arrays use Static/Stack (unless heap-allocated); Linked Lists & Trees rely on Dynamic Heap memory.")
        + _cmp_tbl("4. Call by Value vs Call by Reference", "IMP", "Call by Value", "Call by Reference (Pointers / C++ &)", [
            ("What Passes", "Copy of actual value", "Memory address / alias of original variable"),
            ("Original Mutated?", "NO — changes stay strictly local", "YES — directly modifies caller variable!"),
            ("Extra Memory", "Duplicates large structs", "Zero copy overhead (ideal for large objects/const&)"),
        ], "In C, swap(&a, &b) simulates call-by-reference using pointers; C++ adds native references swap(int &x, int &y).")
        + _cmp_tbl("5. Structure vs Union", "HIGH", "struct", "union", [
            ("Memory Size", "Sum of all member sizes + alignment padding", "Size of LARGEST single member"),
            ("Active Data", "All members store values simultaneously", "Only ONE member valid at a time (shared RAM)"),
            ("Use Case", "Linked List / Tree Nodes, records", "Memory-constrained variants, type-punning registers"),
        ], "struct Node { int d; struct Node *next; }; CANNOT hold non-pointer self member!")
        + _cmp_tbl("6. Recursion vs Iteration", "HIGH", "Recursion (Function calls self)", "Iteration (for / while Loop)", [
            ("Termination", "Hits Base Case condition", "Loop condition becomes false"),
            ("Memory / Overhead", "O(depth) Call Stack frames + call overhead", "O(1) constant auxiliary memory, faster execution"),
            ("Infinite Behavior", "Crashes with Stack Overflow!", "Runs indefinitely without crashing stack"),
        ], "Tail recursion (e.g. tail factorial) can be optimized by compilers into O(1)-space iteration!")
    )
    return render_dsa_pdf(body, os.path.join(OUT_CMP, "01_Language_Memory_and_Function_Comparisons.pdf"),
                          MOD, "01. Language, Memory & Function Differences (1–6)",
                          "Covers Comparisons 1–6: C vs C++, Compiler vs Interpreter, Static vs Dynamic, Value vs Ref, Struct vs Union & Recursion vs Iteration",
                          "05_Important_Comparisons · Part 1/3", "cmp_01")


def make_02_ds_graph():
    body = (
        _cmp_tbl("7. Array vs Linked List", "IMP", "Array", "Linked List", [
            ("Memory Layout", "Contiguous RAM (fixed or resize copy)", "Non-contiguous Heap nodes linked via pointers"),
            ("Random Access", "O(1) via base + i*w", "O(n) sequential traversal from HEAD"),
            ("Insert/Delete Mid", "O(n) element shifting", "O(1) pointer update (given predecessor ptr)"),
            ("Binary Search", "O(log n) if sorted", "O(n) even if sorted (no O(1) mid jump!)"),
        ], "Use Array for frequent index reads & cache speed; use Linked List for frequent O(1) head/mid pointer splices.")
        + _cmp_tbl("8. Stack vs Queue", "IMP", "Stack", "Queue", [
            ("Access Principle", "LIFO (Last-In, First-Out)", "FIFO (First-In, First-Out)"),
            ("Active Ends", "1 End ONLY (TOP for Push & Pop)", "2 Ends (REAR Enqueue, FRONT Dequeue)"),
            ("Applications", "Recursion, DFS, Postfix eval, Undo", "BFS, CPU Scheduling, Print Spooler"),
        ], "2 Queues implement 1 Stack; 2 Stacks implement 1 Queue (`Verified TRE Pattern`).")
        + _cmp_tbl("9. Linear vs Non-Linear Data Structures", "HIGH", "Linear DS", "Non-Linear DS", [
            ("Arrangement", "Sequential single-level (prev/next 1-to-1)", "Hierarchical / Networked (1-to-many / many-to-many)"),
            ("Traversal", "Single loop pass traverses all", "Requires recursion/queue/stack (DFS/BFS/Inorder)"),
            ("Examples", "Array, Linked List, Stack, Queue", "Binary Tree, BST, AVL, Heap, B-Tree, Graph"),
        ], "VERIFIED TRE PYQ: Always distinguish Tree/Graph (Non-linear) from Stack/Queue/Array/LL (Linear)!")
        + _cmp_tbl("10. Singly vs Doubly Linked List & 11. Linear vs Circular Queue", "HIGH", "Singly LL / Linear Queue", "Doubly LL / Circular Queue", [
            ("LL Direction & Del", "1 pointer (next); delete needs prev ptr O(n)", "2 ptrs (prev+next); O(1) delete given target node"),
            ("Queue Wrap-Around", "Linear Queue wastes freed front slots (False Overflow)", "Circular Queue wraps (rear+1)%N == front cleanly"),
        ], "Circular Linked Lists power Round-Robin OS task rings; Doubly Linked Lists power Browser History & LRU Cache.")
        + _cmp_tbl("12. BFS vs DFS & 13. Tree vs Graph", "IMP", "BFS / Tree", "DFS / Graph", [
            ("Helper DS", "BFS uses Queue (FIFO) level-by-level", "DFS uses Stack / Recursion (LIFO) deep-first"),
            ("Shortest Path / Cycle", "BFS finds unweighted shortest path", "DFS detects cycles, Topological Sort, SCC"),
            ("Tree vs Graph", "Tree = Connected, Acyclic, EXACT V-1 edges, 1 root", "Graph = Arbitrary cycles, disconnected components allowed"),
        ], "Every Tree is a Graph, NOT every Graph is a Tree!")
        + _cmp_tbl("14. Binary Tree vs BST & 15. Min Heap vs Max Heap", "IMP", "Binary Tree / Min Heap", "Binary Search Tree (BST) / Max Heap", [
            ("Ordering Rule", "BT: ≤2 children, unordered keys | Min Heap: Parent <= Children", "BST: Left < Root < Right (Sorted Inorder!) | Max Heap: Parent >= Children"),
            ("Search & Root", "BT Search O(n) | Min Heap root = Minimum O(1)", "BST Search O(log n) avg, O(n) skewed | Max Heap root = Maximum (HeapSort asc)"),
        ], "Min-Heap powers Dijkstra & Prim; Max-Heap sorts arrays ascending in O(1) extra space via HeapSort!")
    )
    return render_dsa_pdf(body, os.path.join(OUT_CMP, "02_Data_Structures_and_Graph_Comparisons.pdf"),
                          MOD, "02. Data Structures & Graph Comparisons (7–15)",
                          "Covers Comparisons 7–15: Array vs LL, Stack vs Queue, Linear vs Non-Linear, BFS vs DFS, Tree vs BST & Heaps",
                          "05_Important_Comparisons · Part 2/3", "cmp_02")


def make_03_algo_complexity():
    body = (
        _cmp_tbl("16. Linear Search vs Binary Search", "IMP", "Linear Search", "Binary Search", [
            ("Input Requirement", "Works on ANY unsorted or sorted data / LL", "STRICTLY requires Sorted Random-Access Array"),
            ("Worst Time / Space", "O(n) / O(1)", "O(log n) / O(1) iter, O(log n) recursive stack"),
        ], "Binary Search cuts 1,000,000 elements down to at most ~20 comparisons!")
        + _cmp_tbl("17. Stable vs Unstable Sorting", "IMP", "Stable Sorting", "Unstable Sorting", [
            ("Equal Keys Order", "PRESERVES original relative order of equal keys", "May swap/reorder equal-key records arbitrarily"),
            ("Algorithms", "Bubble, Insertion, Merge, Counting, Radix, Bucket", "Selection Sort, Quick Sort, Heap Sort"),
        ], "Stability is essential when sorting multi-column tables (e.g., sort by Name, then stably by Marks!).")
        + _cmp_tbl("18. Greedy vs Dynamic Programming", "IMP", "Greedy Method", "Dynamic Programming (DP)", [
            ("Decision Strategy", "Best local choice right now — NEVER reconsiders", "Evaluates ALL overlapping subproblems + caches optimal"),
            ("Guarantee & Cost", "Fast O(n log n), NOT always globally optimal", "Guaranteed optimal if substructure holds; higher table RAM"),
            ("Classic Splits", "Fractional Knapsack, Kruskal, Prim, Dijkstra, Huffman", "0/1 Knapsack, LCS, Floyd-Warshall, Matrix Chain, OBST"),
        ], "0/1 Knapsack = DP (Greedy fails!), Fractional Knapsack = Greedy!")
        + _cmp_tbl("19. Best vs Average vs Worst-Case Complexity", "HIGH", "Best Case (Ω) / Average Case (Θ)", "Worst Case (O)", [
            ("Definition", "Best = min ops (ideal input); Avg = expected across inputs", "Worst = MAX steps over ANY input of size n (Upper Bound)"),
            ("Exam Examples", "Insertion Best = O(n) | QuickSort Avg = O(n log n)", "QuickSort Worst = O(n^2) | MergeSort Worst = O(n log n)"),
        ], "Software engineering guarantees & competitive exams judge safety using Worst-Case Big-O!")
    )
    return render_dsa_pdf(body, os.path.join(OUT_CMP, "03_Algorithms_Sorting_and_Complexity_Comparisons.pdf"),
                          MOD, "03. Algorithms, Sorting & Complexity Differences (16–19)",
                          "Covers Comparisons 16–19: Linear vs Binary Search, Stable vs Unstable, Greedy vs DP & Best/Avg/Worst",
                          "05_Important_Comparisons · Part 3/3", "cmp_03")


def main():
    for fn in (make_01_lang_mem_func, make_02_ds_graph, make_03_algo_complexity):
        print(f"Comparison PDF -> {fn.__name__}: {fn()} pages")


if __name__ == "__main__":
    main()
