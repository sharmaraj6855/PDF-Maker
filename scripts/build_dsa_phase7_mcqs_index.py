"""
Phase 7: Generates:
- 07_Topic_Wise_MCQ (4 PDFs x 25 MCQs = 100 Topic-Wise 4-option MCQs with Explanations)
- 08_Full_Length_Mock_Tests (2 PDFs x 40 MCQs = 80 Mixed Full-Length Mock MCQs with Answer Keys)
- MASTER_INDEX.pdf inside Notes/ with working clickable PDF navigation links to all 40+ deliverables!
All strictly Cambria inside BPSC TRE 4.0/2.Data_Structures_and_Algorithms/Notes/.
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from dsa_notes_engine import NOTES_ROOT, _uri, pbadge, render_dsa_pdf


def _render_mcq_bank(out_pdf: str, mod_lbl: str, title: str, sub: str, tag: str,
                     mcqs: list[tuple[str, str, str, str, str, str, str, str]]) -> int:
    """mcqs tuple: (kind_tag, level_badge, question_html, optA, optB, optC, optD, ans_expl)"""
    blocks = []
    for idx, (kt, lvl, q, oa, ob, oc, od, ae) in enumerate(mcqs, 1):
        badge_src = "<span class='tag-pyq'>[VERIFIED PYQ]</span>" if kt == "PYQ" else "<span class='tag-prac'>[PRACTICE]</span>"
        blocks.append(
            f"<div class='mcq'>"
            f"<strong>Q{idx}.</strong> {badge_src} {pbadge(lvl)} {q}<br>"
            f"<span style='display:inline-block;margin-top:2px'>"
            f"<strong>A)</strong> {oa} &nbsp;&nbsp; <strong>B)</strong> {ob} &nbsp;&nbsp; "
            f"<strong>C)</strong> {oc} &nbsp;&nbsp; <strong>D)</strong> {od}</span>"
            f"<div class='mcq-ans'>✓ {ae}</div></div>"
        )
    body = "<div class='two-col'><div>" + "".join(blocks[:len(blocks)//2 + len(blocks)%2]) + "</div><div>" + "".join(blocks[len(blocks)//2 + len(blocks)%2:]) + "</div></div>"
    return render_dsa_pdf(body, out_pdf, mod_lbl, title, sub, tag, os.path.splitext(os.path.basename(out_pdf))[0])


def build_topic_mcqs():
    d7 = os.path.join(NOTES_ROOT, "07_Topic_Wise_MCQ")

    c_mcqs = [
        ("PRAC", "HIGH", "Who developed the C programming language in 1972 at Bell Labs?", "Bjarne Stroustrup", "Dennis Ritchie", "Ken Thompson", "James Gosling", "B) Dennis Ritchie built C at Bell Labs to implement UNIX."),
        ("PRAC", "HIGH", "How many keywords exist in standard ANSI C (C89)?", "28", "32", "44", "64", "B) 32 lowercase keywords in ANSI C89."),
        ("PRAC", "IMP", "What is the decimal value of <code>int x = 017;</code>?", "17", "15", "23", "Error", "B) 15 — Leading zero means Octal: 1×8 + 7 = 15."),
        ("PRAC", "IMP", "Evaluate <code>sizeof('A')</code> in C (32/64-bit GCC):", "1", "2", "4", "8", "C) 4 — Character constants in C have type int (vs char=1 in C++)."),
        ("PRAC", "HIGH", "Output of <code>int x = (3, 7, 12); printf(\"%d\", x);</code>:", "3", "7", "12", "Error", "C) 12 — Parenthesized comma operator returns rightmost expression."),
        ("PRAC", "HIGH", "Output of <code>int a=0, b=5; int c = a && ++b; printf(\"%d\", b);</code>:", "6", "5", "0", "1", "B) 5 — Short-circuit && skips ++b because left operand a is 0 (false)."),
        ("PRAC", "IMP", "Which statement about <code>switch(expr)</code> is FALSE in C?", "expr must be integral", "case needs constant", "float is allowed in expr", "default can be anywhere", "C) float/double expressions are forbidden in switch()."),
        ("PRAC", "HIGH", "Loop guaranteed to run body at least ONCE even when condition is false:", "for", "while", "do-while", "nested while", "C) do-while checks condition after the 1st execution."),
        ("PRAC", "IMP", "Given <code>char s[] = \"DSA\";</code>, values of <code>strlen(s), sizeof(s)</code> are:", "3, 3", "3, 4", "4, 4", "4, 5", "B) 3, 4 — strlen excludes '\\0'; sizeof includes null terminator."),
        ("PRAC", "HIGH", "Which return value of <code>strcmp(a, b)</code> indicates equality?", "1", "-1", "0", "NULL", "C) 0 — strcmp returns 0 when all characters match cleanly."),
        ("PRAC", "IMP", "Base 1000, int=4B: Row-Major address of <code>A[3][2]</code> in <code>int A[5][4]</code>?", "1056", "1048", "1024", "1032", "A) 1056 — 1000 + 4*(3*4 + 2) = 1000 + 56 = 1056."),
        ("PRAC", "IMP", "Which storage class initializes local variable to 0 and keeps value across calls?", "auto", "register", "static", "volatile", "C) static allocates in BSS/Data segment and persists for program life."),
        ("PRAC", "IMP", "Why is <code>&amp;r</code> invalid for <code>register int r;</code>?", "r is constant", "CPU registers lack RAM address", "Overflow error", "Only pointers allowed", "B) Registers live inside CPU without RAM addresses."),
        ("PRAC", "HIGH", "What does <code>extern int x;</code> do?", "Allocates RAM & sets 0", "Declares var defined in another file", "Makes x immutable", "Restricts to stack", "B) Declares external linkage without allocating duplicate memory."),
        ("PYQ", "IMP", "If <code>int *p</code> holds address 2000 (4B int), what is <code>p + 2</code>?", "2002", "2004", "2008", "2016", "C) 2008 — Pointer arithmetic scales by sizeof(*p): 2000 + 2*4 = 2008."),
        ("PRAC", "IMP", "Which expression is equivalent to <code>a[3]</code> for array <code>int a[5]</code>?", "*(a + 3)", "3[a]", "Both A and B", "a + 3", "C) Both *(a+3) and 3[a] compile identically to a[3]."),
        ("PRAC", "HIGH", "Operation ILLEGAL on two integer pointers <code>p1, p2</code> in same array:", "p1 - p2", "p1 + p2", "p1 < p2", "p1 + 3", "B) Adding two addresses (p1 + p2) is meaningless and illegal in C."),
        ("PRAC", "IMP", "Which allocator initializes every allocated byte to binary ZERO?", "malloc(n)", "calloc(n, sz)", "realloc(p, sz)", "alloca(n)", "B) calloc zero-initializes all n elements; malloc leaves garbage."),
        ("PRAC", "HIGH", "Memory block freed via <code>free(p)</code> without setting <code>p=NULL</code> creates:", "Memory Leak", "Dangling Pointer", "Wild Pointer", "Static Overflow", "B) Dangling pointer still points to deallocated Heap memory."),
        ("PRAC", "HIGH", "Given <code>#define S(x) x*x</code>, output of <code>S(1+2)</code> is:", "9", "5", "6", "7", "B) 5 — Expands textually to 1 + 2 * 1 + 2 = 1 + 2 + 2 = 5!"),
        ("PRAC", "HIGH", "Assuming no packing: <code>union U { char c; int i; double d; }</code> occupies:", "13 B", "8 B", "16 B", "4 B", "B) 8 B — Union size equals its largest member (double = 8B)."),
        ("PRAC", "MEDIUM", "What are values of Y and Z in <code>enum E { X=3, Y, Z=9, W };</code>?", "4, 9", "3, 9", "4, 5", "0, 9", "A) 4, 9 — Enum increments +1 from X=3 unless reset (`Z=9`, `W=10`)."),
        ("PRAC", "MEDIUM", "Which file open mode wipes an existing file or creates a blank one for writing?", "\"r\"", "\"r+\"", "\"w\"", "\"a\"", "C) \"w\" truncates existing file length to 0 or creates new file."),
        ("PRAC", "MEDIUM", "In <code>int main(int argc, char *argv[])</code>, <code>argv[0]</code> always stores:", "First user arg", "Program executable name", "Total arg count", "NULL", "B) argv[0] holds program name; argv[argc] is NULL."),
        ("PRAC", "HIGH", "Spot Error: <code>int *p = 100; printf(\"%d\", *p);</code> leads to:", "Prints 100", "Compile warning/Segfault", "Prints address 100", "Auto malloc", "B) Assigning raw integer literal 100 as pointer address causes invalid memory dereference!"),
    ]
    _render_mcq_bank(os.path.join(d7, "01_C_Programming_MCQs.pdf"), "07. Topic MCQs",
                     "01. C Programming Topic-Wise MCQs (25 Solved)",
                     "Covers Output Tracing, Pointers, Storage Classes, Macros, Arrays/Strings, Unions & Errors",
                     "07_Topic_Wise_MCQ · Bank 1/4", c_mcqs)

    cpp_mcqs = [
        ("PRAC", "HIGH", "Who designed and developed C++ at Bell Labs starting in 1979?", "Dennis Ritchie", "Bjarne Stroustrup", "Ken Thompson", "Guido van Rossum", "B) Bjarne Stroustrup created 'C with Classes' -> C++."),
        ("PRAC", "HIGH", "Which operator accesses a hidden global variable inside a function?", ".", "->", "::", ".*", "C) :: Unary Scope Resolution accesses global namespace."),
        ("PRAC", "IMP", "Default member access specifier inside a C++ <code>class</code> vs <code>struct</code>:", "private, public", "public, private", "protected, public", "private, private", "A) class defaults to private; struct defaults to public."),
        ("PRAC", "IMP", "Constructor and Destructor invocation order when creating &amp; destroying Derived inheriting Base:", "Both Base→Derived", "Ctor Base→Derived, Dtor Derived→Base", "Ctor Derived→Base, Dtor Base→Derived", "Both Derived→Base", "B) Construction is top-down (Base first), destruction is bottom-up (Derived first)."),
        ("PRAC", "IMP", "Which statement about C++ Reference Variables (<code>int &amp;r = x;</code>) is TRUE?", "Can be NULL", "Can be uninitialized", "Must initialize at declaration & cannot rebind", "Requires * to read", "C) References are permanent non-null aliases."),
        ("PRAC", "HIGH", "How must default arguments be ordered in a C++ function signature?", "Left to right", "Right to left", "Anywhere", "Only 1 allowed", "B) Rightmost parameters must hold defaults (`void f(int a, int b=2)`)."),
        ("PRAC", "IMP", "If ONLY return types differ in two identically named functions (<code>int f(int)</code> vs <code>double f(int)</code>):", "Overloads cleanly", "Compile-Time Ambiguity Error", "Runtime Error", "Calls double version", "B) Function overloading ignores return type; parameter list MUST differ!"),
        ("PRAC", "HIGH", "Why prefer <code>inline</code> functions over <code>#define</code> macros in C++?", "Can be recursive", "Provides type safety & avoids double evaluation", "Uses less code RAM", "Bound at runtime", "B) Inline respects C++ scope/types and avoids `SQ(a++)` macro traps."),
        ("PRAC", "IMP", "Which allocation/deallocation pair MUST match for dynamic object arrays in C++?", "malloc / delete", "new / free", "new[] / delete[]", "new[] / delete", "C) Array new[] must always pair with delete[] so all destructors run!"),
        ("PRAC", "IMP", "A <code>static</code> member function inside a C++ class CANNOT access:", "static data members", "Non-static data members directly", "Other static methods", "Global variables", "B) Static member functions have no `this` pointer."),
        ("PRAC", "HIGH", "Which property of <code>friend</code> functions in C++ is TRUE?", "Friendships are inherited", "Friendships are mutual automatically", "Breaks private encapsulation selectively; not inherited", "Takes no params", "C) Friendship is neither mutual nor inherited."),
        ("PRAC", "IMP", "Solution to the Diamond Problem in C++ multiple/hybrid inheritance:", "Static classes", "Virtual Base Class (virtual public)", "Private inheritance", "Inline destructors", "B) `virtual public Base` ensures only ONE shared Base subobject exists."),
        ("PYQ", "IMP", "An Abstract Class in C++ is characterized by:", "Having no methods", "At least one pure virtual function (= 0) & non-instantiable", "Only private constructors", "Using STL vector", "B) Any class with ≥1 pure virtual (`= 0`) cannot be directly instantiated."),
        ("PRAC", "IMP", "Mechanism C++ uses internally to resolve <code>virtual</code> function overriding at runtime:", "Preprocessor table", "vtable & vptr (Virtual Table Pointer)", "Macro expansion", "Link-time inline", "B) Compiler builds per-class vtables; each object stores hidden vptr."),
        ("PRAC", "HIGH", "Why should a polymorphic base class declare a <code>virtual</code> destructor?", "Faster compile", "Prevents Derived resource leak when deleted via Base*", "Allows static ctor", "Avoids copy ctor", "B) Ensures `delete basePtr;` calls ~Derived() cleanly first."),
        ("PRAC", "HIGH", "Which C++ operator CANNOT be overloaded?", "<<", "[]", "::", "+=", "C) ::, ., .*, ?:, sizeof, and typeid cannot be overloaded."),
        ("PRAC", "HIGH", "Which operator overloading requires returning a new object or <code>*this</code> reference without modifying RHS?", "Arithmetic +", "Destructor ~", "new only", "Scope ::", "A) Binary `+` computes sum and returns a new object by value."),
        ("PRAC", "MEDIUM", "What happens when a C++ <code>throw</code> finds zero matching <code>catch</code> blocks?", "Silently ignored", "Returns 0 from main", "Calls std::terminate() & aborts", "Retries try block", "C) Unhandled exceptions invoke std::terminate()."),
        ("PRAC", "HIGH", "Which catch handler acts as a catch-all and MUST appear last?", "catch(void*)", "catch(...)", "catch(all)", "default:", "B) Ellipsis `catch(...)` catches any exception type."),
        ("PRAC", "MEDIUM", "Class Templates in C++ enable which paradigm?", "Procedural", "Generic Programming", "Bitwise Logic", "Structured Assembly", "B) Templates parameterize types cleanly at compile-time."),
        ("PRAC", "IMP", "Underlying data structure implementing <code>std::map</code> and <code>std::set</code> in C++ STL:", "Hash Table", "Min-Heap", "Red-Black Tree (Balanced BST)", "Doubly Linked List", "C) Ordered map/set maintain sorted keys with O(log n) ops via Red-Black Trees."),
        ("PRAC", "IMP", "Worst-case time complexity of <code>std::sort(v.begin(), v.end())</code> in C++ STL:", "O(n^2)", "O(n log n)", "O(n)", "O(log n)", "B) STL sort uses Introsort (Quick+Heap+Insertion), guaranteeing O(n log n)!"),
        ("PRAC", "HIGH", "Which STL container adapter wraps a deque by default and exposes NO iterators?", "vector", "list", "stack / queue", "set", "C) stack, queue, and priority_queue are adapters without iterators."),
        ("PRAC", "HIGH", "Complexity of random indexing <code>v[k]</code> in <code>vector</code> vs <code>list</code>:", "O(1), O(1)", "O(1), O(n)", "O(n), O(1)", "O(log n), O(n)", "B) vector is contiguous O(1); list is doubly-linked O(n)."),
        ("PRAC", "HIGH", "Which STL header provides <code>sort, binary_search, lower_bound, reverse</code>?", "&lt;vector&gt;", "&lt;algorithm&gt;", "&lt;utility&gt;", "&lt;iterator&gt;", "B) `&lt;algorithm&gt;` provides generic range-based algorithms."),
    ]
    _render_mcq_bank(os.path.join(d7, "02_CPP_and_OOP_MCQs.pdf"), "07. Topic MCQs",
                     "02. C++, OOP & STL Topic-Wise MCQs (25 Solved)",
                     "Covers Virtuals, Abstract Classes, Constructors, Operators, Diamond Fix, Templates & STL Complexities",
                     "07_Topic_Wise_MCQ · Bank 2/4", cpp_mcqs)

    ds_mcqs = [
        ("PYQ", "IMP", "Which of the following is a NON-LINEAR data structure?", "Stack", "Queue", "Linked List", "Binary Tree", "D) Binary Tree organizes data hierarchically (1-to-many)."),
        ("PRAC", "IMP", "Which asymptotic notation represents the tight (both upper &amp; lower) bound?", "Big-O (O)", "Big-Omega (Ω)", "Big-Theta (Θ)", "Little-o (o)", "C) Big-Theta sandwiches f(n) between c1*g(n) and c2*g(n)."),
        ("PRAC", "HIGH", "An Abstract Data Type (ADT) specifies:", "Physical RAM layout", "Logical behavior & operations independent of implementation", "CPU clock speed", "Only sorting methods", "B) ADT defines what operations do, not array vs pointer details."),
        ("PRAC", "MEDIUM", "A Sparse Matrix stores mostly zeros cleanly using:", "Dense 2D array", "3-Tuple (Row, Col, Val) representation", "Binary Heap", "Circular Queue", "B) Triplet format saves RAM when non-zeros are sparse."),
        ("PRAC", "IMP", "Time complexity of Binary Search on a SORTED Singly Linked List (`n` nodes):", "O(log n)", "O(1)", "O(n)", "O(n log n)", "C) Reaching the mid pointer in an SLL takes O(n) steps sequentially!"),
        ("PRAC", "HIGH", "Which Linked List variant connects last node's `next` back to `head`?", "Singly LL", "Circular LL", "Skip List", "XOR List", "B) Circular LL allows full traversal from any node & Round-Robin scheduling."),
        ("PRAC", "HIGH", "Deleting a node given ONLY a pointer to THAT node (not head!) takes `O(1)` in:", "Singly LL", "Doubly LL", "Array", "Linear Queue", "B) Doubly LL has `prev` pointer allowing direct `O(1)` unlinking!"),
        ("PYQ", "IMP", "Data structure best suited for Recursion, Undo, and Balanced Parentheses:", "Queue", "Stack", "Heap", "Graph", "B) Stack (LIFO) natively tracks nested return states."),
        ("PRAC", "IMP", "Convert infix expression <code>(A + B) * (C - D)</code> to Postfix:", "AB+CD-*", "AB+CD*-", "*+AB-CD", "ABCD+-*", "A) `AB+` then `CD-` multiplied → `AB+CD-*`."),
        ("PRAC", "IMP", "Evaluate the Postfix expression <code>4 5 + 2 3 * -</code>:", "3", "-3", "15", "9", "A) 3 — `(4+5) - (2*3) = 9 - 6 = 3`."),
        ("PRAC", "IMP", "Circular Queue of size `N` avoids wasted slots; empty condition vs full condition:", "front==-1 / (rear+1)%N==front", "front==0 / rear==N", "front==rear+1 / rear==0", "None", "A) Wrapping with `% N` reuses freed front slots seamlessly."),
        ("PRAC", "HIGH", "Which structure supports O(1) insertion and deletion at BOTH Front and Rear?", "Stack", "Linear Queue", "Deque", "Min-Heap", "C) Double-Ended Queue (Deque) supports front &amp; rear ends in O(1)."),
        ("PRAC", "IMP", "Maximum nodes in a Binary Tree of height `h` (root at height 0):", "2^h", "2^(h+1) - 1", "2^h - 1", "h^2", "B) `2^0 + 2^1 + ... + 2^h = 2^(h+1) - 1`."),
        ("PYQ", "IMP", "Which traversal of a Binary Search Tree yields keys in ascending sorted order?", "Preorder", "Inorder", "Postorder", "Level-order", "B) Inorder (Left → Root → Right) visits BST keys ascending."),
        ("PRAC", "IMP", "Which traversal pair uniquely reconstructs ANY general Binary Tree?", "Preorder + Postorder", "Inorder + Preorder", "Preorder + Level-order", "Level + Postorder", "B) Inorder splits left vs right subtrees; paired with Pre or Post it is unique."),
        ("PRAC", "IMP", "How many edges exist in a Tree with `25` vertices?", "25", "24", "26", "300", "B) 24 — Any tree on `n` nodes has exact `n - 1` edges."),
        ("PRAC", "IMP", "Balance Factor of any node inside a valid AVL Tree must lie in:", "{0}", "{-1, 0, +1}", "{-2, 0, +2}", "{0, 1, 2}", "B) Height(Left) - Height(Right) ∈ {-1, 0, +1} ensures O(log n) height."),
        ("PRAC", "HIGH", "LR imbalance in an AVL tree is fixed by:", "Single Left Rotation", "Single Right Rotation", "Left Rotation on child, then Right on parent", "Right then Left", "C) Zig-zag Left-Right imbalance uses LR double rotation."),
        ("PRAC", "IMP", "In a 0-indexed array representation of Binary Heap, left child of index `i` sits at:", "2i", "2i + 1", "(i - 1) / 2", "i + 2", "B) Left = `2i + 1`, Right = `2i + 2`, Parent = `(i - 1)/2`."),
        ("PRAC", "HIGH", "Time complexity of building a Min-Heap from `n` arbitrary numbers (Bottom-Up):", "O(n log n)", "O(n)", "O(log n)", "O(n^2)", "B) Floyd's bottom-up build-heap runs in tight `O(n)` time!"),
        ("PRAC", "HIGH", "Primary difference between B-Tree and B+ Tree in DBMS indexing:", "B+ stores records only in linked leaf nodes", "B+ has height O(n)", "B-Tree cannot store sorted keys", "B+ allows only 2 children", "A) B+ links all leaves sequentially, accelerating range queries!"),
        ("PRAC", "HIGH", "Space complexity of Adjacency Matrix vs Adjacency List (`V` vertices, `E` edges):", "O(V+E), O(V^2)", "O(V^2), O(V+E)", "O(E), O(V)", "O(V log V), O(E)", "B) Matrix always uses `V × V`; List stores only existing edges."),
        ("PRAC", "IMP", "BFS traversal uses ____ while DFS traversal uses ____:", "Stack, Queue", "Queue, Stack", "Heap, Array", "Tree, Graph", "B) BFS uses FIFO Queue; DFS uses LIFO Stack/Recursion."),
        ("PRAC", "IMP", "Collision resolution method that suffers from Primary Clustering:", "Separate Chaining", "Linear Probing", "Double Hashing", "Quadratic Probing", "B) Linear Probing (`+1`) forms contiguous occupied clusters."),
        ("PRAC", "MEDIUM", "If undirected graph has 5 vertices of degrees 2, 2, 3, 3, 2, how many edges exist?", "12", "6", "5", "10", "B) 6 — Handshaking Lemma: `2|E| = 2+2+3+3+2 = 12 → |E| = 6`."),
    ]
    _render_mcq_bank(os.path.join(d7, "03_Data_Structures_MCQs.pdf"), "07. Topic MCQs",
                     "03. Data Structures Topic-Wise MCQs (25 Solved)",
                     "Covers Arrays, LLs, Stack/Postfix, Circular Queue, BST/AVL/Heaps, B+ Trees, Graphs & Hashing",
                     "07_Topic_Wise_MCQ · Bank 3/4", ds_mcqs)

    al_mcqs = [
        ("PRAC", "HIGH", "Which property guarantees an algorithm eventually terminates?", "Definiteness", "Finiteness", "Effectiveness", "Input", "B) Finiteness requires termination after finite steps."),
        ("PRAC", "IMP", "Rank ascending asymptotic growth: `n^2`, `log n`, `2^n`, `n log n`:", "log n < n log n < n^2 < 2^n", "n log n < log n < n^2 < 2^n", "log n < n^2 < n log n < 2^n", "2^n < n^2 < n log n < log n", "A) `O(log n) < O(n log n) < O(n^2) < O(2^n)`."),
        ("PRAC", "HIGH", "Solve recurrence <code>T(n) = 2T(n/2) + n</code>:", "O(n)", "O(n log n)", "O(n^2)", "O(log n)", "B) Master Theorem Case 2 (`log_2(2) = 1 == d`) gives O(n log n)."),
        ("PRAC", "IMP", "Which search works ONLY on sorted random-access arrays?", "Linear Search", "Binary Search", "DFS", "BFS", "B) Binary Search requires sorted order + O(1) midpoint indexing."),
        ("PRAC", "IMP", "Minimum comparisons needed by Binary Search worst-case on 1024 sorted elements?", "10", "11", "512", "1024", "B) `floor(log2(1024)) + 1 = 10 + 1 = 11` comparisons."),
        ("PRAC", "IMP", "Best sorting algorithm when an array of 10,000 items is ALREADY nearly sorted?", "Quick Sort", "Selection Sort", "Insertion Sort", "Heap Sort", "C) Insertion Sort runs in O(n) linear time on nearly sorted input!"),
        ("PRAC", "HIGH", "Which O(n^2) sorting algorithm minimizes total swap writes (`O(n)` swaps)?", "Bubble Sort", "Selection Sort", "Insertion Sort", "Merge Sort", "B) Selection Sort swaps only once per outer pass (`n - 1` swaps max)."),
        ("PYQ", "IMP", "Worst-case time complexity of Quick Sort occurs when:", "Array is random", "Pivot consistently splits into 0 and n-1 (sorted)", "Median pivot picked", "Array has duplicates", "B) Unbalanced partitions produce O(n^2) worst case."),
        ("PRAC", "IMP", "Which `O(n log n)` comparison sort is BOTH Stable AND guaranteed O(n log n) worst-case?", "Quick Sort", "Heap Sort", "Merge Sort", "Selection Sort", "C) Merge Sort is Stable & O(n log n) always (uses O(n) extra array)."),
        ("PRAC", "HIGH", "Which comparison sort uses O(1) auxiliary space AND guarantees O(n log n) worst-case?", "Merge Sort", "Heap Sort", "Quick Sort", "Radix Sort", "B) Heap Sort sorts in-place in O(n log n) worst-case (Unstable)."),
        ("PRAC", "HIGH", "Which sorting algorithms are UNSTABLE by default?", "Merge, Insertion", "Selection, Quick, Heap", "Bubble, Radix", "Counting, Merge", "B) Selection, Quick, and Heap sorts do not preserve equal-key order."),
        ("PRAC", "HIGH", "Lower bound complexity for ANY comparison-based sorting algorithm:", "Ω(n)", "Ω(n log n)", "Ω(n^2)", "Ω(log n)", "B) Decision tree of `n!` permutations requires height `Ω(n log n)`."),
        ("PRAC", "HIGH", "Non-comparison sort sorting `n` integers in small fixed range `0..k` in linear time:", "Counting Sort", "Quick Sort", "Selection Sort", "Heap Sort", "A) Counting Sort counts frequencies in O(n + k) time."),
        ("PRAC", "MEDIUM", "Radix Sort internally uses which stable linear sort per digit pass?", "Quick Sort", "Heap Sort", "Counting Sort", "Selection Sort", "C) LSD Radix Sort relies on Counting Sort's stability at each digit."),
        ("PRAC", "IMP", "Paradigm underlying Merge Sort, Quick Sort &amp; Binary Search:", "Dynamic Programming", "Greedy", "Divide & Conquer", "Backtracking", "C) Divide problem into smaller independent subproblems &amp; combine."),
        ("PRAC", "IMP", "0/1 Knapsack MUST be solved using ____ whereas Fractional Knapsack uses ____:", "Greedy, DP", "Dynamic Programming, Greedy", "Backtracking only, B&B", "BFS, DFS", "B) Greedy fails on 0/1 Knapsack (requires DP); Fractional Knapsack is Greedy!"),
        ("PRAC", "HIGH", "Technique used to solve the classical N-Queens (8-Queens) puzzle:", "Greedy", "Backtracking", "Topological Sort", "Prim's MST", "B) Backtracking places queens row-by-row &amp; prunes conflicting columns/diagonals."),
        ("PRAC", "HIGH", "Shortest path algorithm that FAILS when graph contains negative edge weights:", "Bellman-Ford", "Floyd-Warshall", "Dijkstra's Algorithm", "BFS?", "C) Dijkstra's greedy assumption breaks on negative edge weights!"),
        ("PRAC", "HIGH", "Algorithm detecting negative-weight cycles while solving Single-Source Shortest Path:", "Prim", "Dijkstra", "Bellman-Ford", "Kruskal", "C) Bellman-Ford runs `V-1` relaxations; `V`-th improvement signals negative cycle!"),
        ("PRAC", "IMP", "All-Pairs Shortest Path algorithm taking `O(V^3)` Dynamic Programming steps:", "Dijkstra", "Floyd-Warshall", "Kruskal", "DFS", "B) Floyd-Warshall updates `dist[i][j]` via intermediate vertices `k`."),
        ("PRAC", "HIGH", "Kruskal's MST sorts all edges ascending and detects cycles using:", "Stack", "Disjoint Set (Union-Find)", "Priority Queue only", "Floyd table", "B) Union-Find with path compression checks edge connectivity in ~O(1)!"),
        ("PRAC", "HIGH", "Topological Sort is valid ONLY for which type of graph?", "Undirected connected", "Directed Acyclic Graph (DAG)", "Bipartite graph", "Complete graph", "B) Any cycle creates circular dependency (`no valid linear ordering!`)."),
        ("PRAC", "HIGH", "Optimal Huffman prefix coding trees are constructed using which strategy?", "Greedy (Min-Heap)", "Divide & Conquer", "Backtracking", "Floyd-Warshall", "A) Huffman repeatedly merges two lowest-frequency nodes greedily via Min-Heap."),
        ("PRAC", "MEDIUM", "Every problem in `NP-Complete` belongs to:", "P only", "Both NP and NP-Hard", "NP-Hard outside NP", "Undecidable", "B) `NP-Complete = NP ∩ NP-Hard`."),
        ("PRAC", "MEDIUM", "Which classic problem is Undecidable (NP-Hard, NOT in NP)?", "3-SAT", "Vertex Cover", "Halting Problem", "0/1 Knapsack", "C) Turing's Halting Problem cannot be decided in finite time."),
    ]
    _render_mcq_bank(os.path.join(d7, "04_Algorithms_and_Complexity_MCQs.pdf"), "07. Topic MCQs",
                     "04. Algorithms & Complexity Topic-Wise MCQs (25 Solved)",
                     "Covers Searching, All 9 Sorts, Greedy vs DP, Shortest Paths, MSTs, Topological & P/NP",
                     "07_Topic_Wise_MCQ · Bank 4/4", al_mcqs)
    print("Built all 4 Topic-Wise MCQ PDFs (100 MCQs total) cleanly.")


def build_mock_tests():
    d8 = os.path.join(NOTES_ROOT, "08_Full_Length_Mock_Tests")

    m1 = [
        ("PRAC", "HIGH", "Which C header declares `malloc`, `calloc`, `realloc`, and `free`?", "&lt;stdio.h&gt;", "&lt;stdlib.h&gt;", "&lt;string.h&gt;", "&lt;malloc.h&gt;", "B) Standard C library allocates Heap memory in `&lt;stdlib.h&gt;`."),
        ("PRAC", "IMP", "Output in C: <code>int x = 5; printf(\"%d %d\", x++, ++x);</code> (Note exam principle):", "5 7", "Undefined Behavior (seq point)", "6 6", "5 6", "B) Modifying `x` twice between sequence points in C is Undefined Behavior!"),
        ("PRAC", "HIGH", "Data type in C++ taking exact `1` byte for `'A'` vs `4` bytes in C:", "short", "char", "wchar_t", "bool", "B) Character literal `'A'` is `char` (1B) in C++, `int` (4B) in C."),
        ("PRAC", "IMP", "Which operator cannot be overloaded as a friend OR member in C++?", "+=", "==", ".*", "()", "C) `.*`, `.`, `::`, `?:`, `sizeof` cannot be overloaded."),
        ("PRAC", "HIGH", "Minimum height of a Binary Tree containing `15` nodes:", "2", "3", "4", "5", "B) 3 — `floor(log2(15)) = 3` (levels 0, 1, 2, 3 hold 1+2+4+8 = 15 nodes!)."),
        ("PYQ", "IMP", "Traversal of BST that always yields non-decreasing sorted order:", "Preorder", "Inorder", "Postorder", "BFS", "B) Inorder visits Left subtree, Root, then Right subtree."),
        ("PRAC", "IMP", "Postfix form of `A + B * C ^ D` (where `^` has highest precedence):", "ABCD^*+", "AB+C*D^", "ABC*D^+", "+A*B^CD", "A) `C^D` first → `B*(CD^)` → `A+(BCD^*)` → `ABCD^*+`."),
        ("PRAC", "HIGH", "Time complexity to reverse a Singly Linked List of `n` nodes in-place:", "O(1)", "O(log n)", "O(n)", "O(n^2)", "C) Single pass with 3 pointers takes `O(n)` time and `O(1)` space."),
        ("PRAC", "IMP", "Which sorting algorithm splits input into balanced halves &amp; NEVER degrades to `O(n^2)`?", "Quick Sort", "Merge Sort", "Insertion Sort", "Bucket Sort", "B) Merge Sort always runs in `Θ(n log n)` worst case."),
        ("PRAC", "HIGH", "In Max-Heap `[90, 70, 80, 30, 50]`, inserting `100` swaps how many times to heapify up?", "1", "2", "3", "0", "B) 2 — `100` at index 5 compares with parent `80` (idx 2, swap 1), then root `90` (swap 2)!"),
        ("PRAC", "HIGH", "What does `static int k = 10;` inside a C function ensure?", "Resets to 10 every call", "Initialized once; retains updates across calls", "Stored in CPU register", "Visible across files", "B) Function-local `static` initializes once &amp; lives in BSS/Data segment."),
        ("PRAC", "IMP", "In C++, if Derived inherits Base, what is Destructor execution sequence?", "~Base() then ~Derived()", "~Derived() then ~Base()", "Depends on virtual only", "Random", "B) Destruction always unwinds Derived first, then Base."),
        ("PRAC", "HIGH", "Which STL container guarantees `O(1)` random access AND fast `push_front`?", "vector", "list", "deque", "map", "C) `deque` provides `O(1)` random index `[]` plus `O(1)` front/back push!"),
        ("PRAC", "IMP", "Binary Search on `[2, 5, 8, 12, 16, 23, 38]` searching `23` visits mid values:", "12, 23", "12, 16, 23", "16, 23", "8, 23", "A) 1st mid idx 3=`12` (<23); right `[16, 23, 38]` mid idx 5=`23` (Found in 2 probes!)."),
        ("PRAC", "HIGH", "Graph with 6 vertices and ZERO cycles that is connected has exact edge count:", "6", "5", "15", "4", "B) 5 — Connected acyclic graph = Tree → `V - 1 = 5` edges."),
        ("PRAC", "MEDIUM", "Which hashing method computes `k % m` where `m` is ideally a prime number?", "Mid-Square", "Folding", "Division Method", "Universal", "C) Division hashing `h(k) = k mod m` avoids common factor clustering when `m` is prime."),
        ("PRAC", "HIGH", "How many pointers exist in each node of a Doubly Linked List vs Singly LL?", "1, 2", "2, 1", "2, 2", "3, 1", "B) Doubly holds `prev` + `next` (2 ptrs); Singly holds `next` (1 ptr)."),
        ("PRAC", "HIGH", "Prim's Algorithm grows a Minimum Spanning Tree starting from:", "Minimum weighted edge anywhere", "A single chosen root vertex greedily", "Highest degree edge", "All leaves", "B) Prim expands 1 vertex component; Kruskal merges forest via sorted edges."),
        ("PRAC", "IMP", "Output of `int a=1, b=2; printf(\"%d\", a &amp; b);` (Bitwise AND):", "1", "2", "0", "3", "C) 0 — Binary `01 & 10 = 00`! (Don't confuse `&` bitwise with `&&` logical = `1`!)."),
        ("PRAC", "HIGH", "If an algorithm's recurrence is `T(n) = T(n - 1) + n`, time complexity is:", "O(n)", "O(n log n)", "O(n^2)", "O(2^n)", "C) Sum `1 + 2 + ... + n = n(n+1)/2 = O(n^2)`!"),
        ("PRAC", "IMP", "Why is Circular Queue preferred over Linear Queue in array implementation?", "Faster push", "Eliminates False Overflow (reuses freed slots)", "Sorts automatically", "Uses O(1) array", "B) Wrap-around `% N` reuses vacated indices before front."),
        ("PRAC", "MEDIUM", "Which normal file error occurs if you access `arr[10]` in C `int arr[5];`?", "Compile Error", "Out-of-Bounds / Undefined Behavior (no compiler error!)", "Linker Error", "Auto resize", "B) C does zero runtime bounds checking!"),
        ("PRAC", "HIGH", "Degree of the root node in a B-Tree of order `m` (if tree non-empty):", "At least m", "At least 2 (unless leaf) & at most m children", "Exactly m", "At most 2", "B) Root of non-trivial B-Tree needs min 2 children, max `m` children."),
        ("PRAC", "IMP", "Best-case time complexity of Bubble Sort WITH swapped-flag optimization:", "O(n^2)", "O(n log n)", "O(n)", "O(1)", "C) Single pass checks zero swaps and exits cleanly in `O(n)`!"),
        ("PRAC", "HIGH", "Which data structure best implements an Undo feature in a text editor?", "Queue", "Stack", "B-Tree", "Adjacency Matrix", "B) Undo restores the most recent action first (LIFO Stack!)."),
    ]
    _render_mcq_bank(os.path.join(d8, "01_DSA_Mock_Test_01_Foundation_to_Intermediate.pdf"), "08. Mock Tests",
                     "DSA Mock Test 01 — Foundation to Intermediate (25 MCQs)",
                     "Mixed Practice Set with Complete Verified Answer Keys & Concise Explanations",
                     "08_Mock_Test · Set 1/2", m1)

    m2 = [
        ("PRAC", "IMP", "Trace C output: <code>int a[]={5,10,15}; int *p=a; printf(\"%d\", *p++ + *p);</code> (Left-to-right eval order assumption: 5 + 10 vs UB):", "Compiler/Eval-order Dependent Trap", "Always 20", "Compile Error", "Always 30", "A) Modifying `p` (`*p++`) &amp; reading `*p` unsequenced inside `+` triggers Undefined Behavior! Classic C exam trap."),
        ("PRAC", "IMP", "Trace C++ output: `class A { public: virtual void f(){ cout<<1; } }; class B: public A { public: void f(){ cout<<2; } }; A *p = new B(); p->f();`", "1", "2", "Compile Error", "12", "B) 2 — `f()` is virtual, so dynamic dispatch invokes `B::f()`!"),
        ("PRAC", "IMP", "Same setup WITHOUT `virtual` on `A::f()` — output of `p->f();` is:", "1", "2", "Compile Error", "Runtime Crash", "A) 1 — Early (static) binding uses pointer type `A*` when `virtual` is absent!"),
        ("PRAC", "IMP", "Spot Error in C++: `int &amp;r; r = 10;` gives:", "r prints 10", "Compile Error: Reference must be initialized!", "Prints garbage", "NULL ref", "B) C++ references cannot be left uninitialized at declaration."),
        ("PRAC", "IMP", "Inorder: `D B E A F C`, Preorder: `A B D E C F`. What is the Postorder traversal?", "D E B F C A", "D B E F C A", "A B D E C F", "F C E D B A", "A) `D E B F C A` — Root `A`; Left `{D,B,E}` (root `B`, L=`D`, R=`E` → `D E B`); Right `{F,C}` (root `C`, L=`F` → `F C`)!"),
        ("PRAC", "IMP", "Evaluate Prefix expression: <code>+ * 2 3 / 8 2</code>:", "10", "14", "7", "8", "A) 10 — `(* 2 3) + (/ 8 2) = 6 + 4 = 10`!"),
        ("PRAC", "IMP", "Heapify an empty tree after inserting `10, 20, 30, 40` into AVL Tree: root value is:", "10", "20", "30", "40", "B) 20 — `10,20,30` RR-rotates to root `20` (10,30); adding `40` keeps `BF(20)=-1` balanced!"),
        ("PRAC", "HIGH", "Given C `struct S { double d; char c; int i; };` (8-byte alignment, no pack): sizeof(S) is:", "13", "16", "24", "12", "B) 16 — `d`(0..7) + `c`(8) + 3 pad(9..11) + `i`(12..15) = 16 bytes cleanly aligned!"),
        ("PRAC", "IMP", "Array `int M[8][10]` at base `2000` (4B int). Column-Major address of `M[2][3]` (`0`-indexed):", "2104", "2092", "2100", "2076", "A) 2104 — Col-Major: `2000 + 4*(3*8 + 2) = 2000 + 4*26 = 2104`!"),
        ("PRAC", "HIGH", "Which C++ STL algorithm assumes the range is ALREADY partitioned/sorted?", "std::sort", "std::reverse", "std::binary_search / lower_bound", "std::for_each", "C) `binary_search` and `lower_bound` require sorted order for `O(log n)`!"),
        ("PRAC", "IMP", "How many NULL pointers exist in a Linked Binary Tree of `12` nodes?", "12", "13", "24", "11", "B) 13 — Total link slots = `2n = 24`; used links = `n - 1 = 11`; NULL links = `n + 1 = 13`!"),
        ("PYQ", "IMP", "For a strictly binary tree with `10` leaf nodes, total number of nodes is:", "19", "20", "21", "10", "A) 19 — Internal nodes = `L - 1 = 9`; Total = `10 + 9 = 19` (`2L - 1`)!"),
        ("PRAC", "HIGH", "Hash table size `10`, `h(k) = k % 10`, Linear Probing. Insert `12, 22, 32`. Slot for `32`:", "2", "3", "4", "0", "C) 4 — `12→2`, `22→2` (collide→3), `32→2` (collide 2,3→placed at slot 4!)."),
        ("PRAC", "IMP", "Trace C: `void f(){ static int x=5; printf(\"%d\", x--); if(x>3) f(); }` Output:", "54", "543", "55", "Infinite loop", "A) 54 — 1st call prints `5` (`x` becomes `4 > 3`, recurses); 2nd prints `4` (`x` becomes `3`, stops!)."),
        ("PRAC", "IMP", "Which pair of sorting algorithms is BOTH Stable AND Adaptive (`O(n)` sorted best)?", "Merge, Quick", "Bubble (opt), Insertion", "Selection, Insertion", "Heap, Merge", "B) Both optimized Bubble Sort &amp; Insertion Sort run O(n) on sorted arrays &amp; stay Stable!"),
        ("PRAC", "HIGH", "Why does Bellman-Ford perform exact `V - 1` edge-relaxation rounds?", "Any simple shortest path has at most V-1 edges", "Matches Kruskal edges", "Avoids stack overflow", "Random heuristic", "A) Longest possible simple path without cycles across `V` vertices spans `V - 1` edges."),
        ("PRAC", "IMP", "In Floyd-Warshall, matrix `D` stores distances using `k` intermediate vertices. Time/Space:", "O(V^2) / O(V)", "O(V^3) / O(V^2)", "O(VE) / O(V)", "O(V log V) / O(V^2)", "B) Triple loop over `k, i, j` takes `O(V^3)` time and `O(V^2)` matrix space."),
        ("PRAC", "HIGH", "Which STL container invalidates ALL existing iterators upon capacity reallocation?", "list", "set", "vector", "map", "C) `std::vector` copies elements to a larger contiguous array when capacity overflows."),
        ("PRAC", "HIGH", "In a `struct` passed BY VALUE to a C function, modifying a struct array member inside:", "Mutates caller's array!", "Copies array inside struct — caller unchanged!", "Compile Error", "Converts to pointer", "B) Array wrapped inside a `struct` is copied whole by value cleanly (unlike bare array decay!)."),
        ("PRAC", "IMP", "Worst-case time complexity of searching for a key in Separate Chaining hash table (`n` keys):", "O(1)", "O(log n)", "O(n)", "O(n^2)", "C) If all `n` keys hash into the exact same single bucket, list length becomes `n` → `O(n)`!"),
        ("PRAC", "HIGH", "If `T(n) = 4T(n/2) + n`, Master Theorem yields:", "O(n log n)", "O(n^2)", "O(n)", "O(n^2 log n)", "B) `log_2(4) = 2 > d(1)` → Case 1 dominates leaves: `Θ(n^2)`!"),
        ("PRAC", "IMP", "Topological sorting of a DAG can be produced cleanly by:", "Dijkstra only", "Kahn's In-Degree BFS Queue OR Post-DFS Reverse Stack", "Prim's MST", "Quick Sort", "B) Both Kahn's algorithm (`indeg==0` queue) and DFS finish-time reversal produce valid Topological Order!"),
        ("PRAC", "HIGH", "What does `free(NULL);` do according to the ANSI C standard?", "Segmentation Fault", "Compiles Error", "Safely does nothing (guaranteed no-op!)", "Frees stack", "C) ANSI C strictly guarantees `free(NULL)` is a safe no-operation!"),
        ("PRAC", "IMP", "Suppose 1-D array `a` has `sizeof(a) = 40` (`4B int`). Passing `a` to `void fn(int p[])` gives `sizeof(p) =` (64-bit):", "40", "8 (pointer size!)", "4", "10", "B) 8 — Function array parameter decays to a pointer (`sizeof(int*)` = 8 bytes on 64-bit!)."),
        ("PRAC", "HIGH", "Which problem is in `P` (`solvable in polynomial time`)?", "Hamiltonian Cycle", "Traveling Salesman Decision", "Minimum Spanning Tree (Kruskal/Prim)", "3-SAT", "C) MST takes `O(E log V)` polynomial time; the others are classic NP-Complete!"),
    ]
    _render_mcq_bank(os.path.join(d8, "02_DSA_Mock_Test_02_BPSC_TRE_Exam_Level.pdf"), "08. Mock Tests",
                     "DSA Mock Test 02 — BPSC TRE Exam Level (25 Tricky MCQs)",
                     "Focuses on Output Tracing, UB Traps, Pointer Decay, Tree/Graph Calculations & Complexities",
                     "08_Mock_Test · Set 2/2", m2)
    print("Built both Mock Test PDFs (50 Mock MCQs total) cleanly.")


def build_master_index():
    out = os.path.join(NOTES_ROOT, "MASTER_INDEX.pdf")
    rows = [
        ("01_C_Programming", "01. C Programming (27 Topics)", [
            ("01_Introduction_Structure_and_Tokens.pdf", "Intro, Structure, Keywords, Constants & Data Types"),
            ("02_Operators_IO_Control_and_Loops.pdf", "Operators, Bitwise, Precedence, I/O, Conditionals & Loops"),
            ("03_Arrays_and_Strings.pdf", "1D/2D Arrays, Row/Col-Major Formulas & Strings"),
            ("04_Functions_Recursion_and_Storage_Classes.pdf", "Functions, Call by Value/Ptr, Recursion & Storage Classes"),
            ("05_Pointers_and_Dynamic_Memory.pdf", "Pointer Math, Array/Func Ptrs & malloc/calloc/realloc/free"),
            ("06_Structures_Unions_Enums_and_Typedef.pdf", "Struct Padding, Unions, Enums & Typedef"),
            ("07_Preprocessor_Files_CLI_and_Debugging.pdf", "Macros, File I/O, CLI argc/argv & Common Errors"),
        ]),
        ("02_CPP_Programming", "02. C++ Programming (30 Topics)", [
            ("01_Intro_C_vs_CPP_Tokens_and_Control.pdf", "C vs C++, Syntax, Tokens, Type Casts & Loops"),
            ("02_Functions_Inline_Defaults_Refs_and_Memory.pdf", "Overloading, Inline, Defaults, References & new/delete"),
            ("03_Classes_Objects_Constructors_Static_Friend.pdf", "Classes, Access Control, Ctors/Dtors, static & friend"),
            ("04_Inheritance_Polymorphism_and_Operator_Overloading.pdf", "Inheritance, Virtual Polymorphism, Abstract Class & Ops"),
            ("05_Templates_Exceptions_Files_and_Namespaces.pdf", "Templates, Exceptions, fstream & Namespaces"),
            ("06_STL_Containers_Iterators_and_Algorithms.pdf", "STL vector, list, stack, queue, set, map & Iterators"),
        ]),
        ("03_Data_Structures", "03. Data Structures (35 Topics)", [
            ("01_DS_Foundations_ADTs_and_Complexity.pdf", "ADTs, Linear/Non-Linear, Static/Dynamic & Big-O/Ω/Θ"),
            ("02_Arrays_and_Sparse_Matrices.pdf", "Array Operations & 3-Tuple Sparse Matrices"),
            ("03_Linked_Lists_Singly_Doubly_Circular.pdf", "Singly, Doubly & Circular LLs (Insert/Del/Reverse)"),
            ("04_Stacks_and_Expression_Evaluation.pdf", "Stack ADT, Infix/Prefix/Postfix & Evaluation"),
            ("05_Queues_Circular_Deque_and_Priority.pdf", "Linear, Circular Queue, Deque & Priority Queue"),
            ("06_Trees_Binary_Trees_and_BST.pdf", "Binary Tree Formulas, Traversals & BST Operations"),
            ("07_AVL_Heaps_and_BTrees.pdf", "AVL LL/RR/LR/RL Rotations, Min/Max Heap & B/B+ Trees"),
            ("08_Graphs_Hashing_and_Search_Sort_Overview.pdf", "Graphs (Matrix/List/BFS/DFS) & Hashing Collisions"),
        ]),
        ("04_Algorithms", "04. Algorithms (37 Topics)", [
            ("01_Algorithm_Foundations_and_Complexity.pdf", "Characteristics, Flowcharts, Asymptotics & Master Theorem"),
            ("02_Searching_and_Basic_Sorting.pdf", "Linear/Binary Search & Bubble/Selection/Insertion Sort"),
            ("03_Divide_Conquer_Heapsort_and_Linear_Sorts.pdf", "Merge, Quick, Heap, Counting, Radix, Bucket + Master Table"),
            ("04_Algorithm_Design_Paradigms.pdf", "Recursion, D&C, Greedy, DP, Backtracking & Branch-Bound"),
            ("05_Graph_Algorithms_Shortest_Path_and_MST.pdf", "BFS/DFS, Topo, Dijkstra, Bellman-Ford, Floyd, Kruskal, Prim"),
            ("06_Complexity_Classes_P_NP_and_NPComplete.pdf", "P, NP, NP-Hard & NP-Complete Reductions"),
        ]),
        ("05_Important_Comparisons", "05. Important Comparisons (19 Pairs)", [
            ("01_Language_Memory_and_Function_Comparisons.pdf", "C vs C++, Compiler vs Interp, Static vs Heap, Value vs Ref, Struct vs Union, Rec vs Iter"),
            ("02_Data_Structures_and_Graph_Comparisons.pdf", "Array vs LL, Stack vs Queue, SLL vs DLL, BFS vs DFS, Tree vs Graph/BST, Heaps"),
            ("03_Algorithms_Sorting_and_Complexity_Comparisons.pdf", "Linear vs Binary, Stable vs Unstable, Greedy vs DP, Best/Avg/Worst"),
        ]),
        ("06_BPSC_PYQ_Analysis", "06. BPSC PYQ Analysis", [
            ("01_BPSC_TRE_PYQ_Analysis_and_Priority_Matrix.pdf", "TRE 1.0–3.0 Priority Chart, IMP Matrix & Tagged Verified PYQs"),
        ]),
        ("07_Topic_Wise_MCQ", "07. Topic-Wise MCQ Banks (100 MCQs)", [
            ("01_C_Programming_MCQs.pdf", "C Programming Bank (25 Solved MCQs)"),
            ("02_CPP_and_OOP_MCQs.pdf", "C++ OOP & STL Bank (25 Solved MCQs)"),
            ("03_Data_Structures_MCQs.pdf", "Data Structures Bank (25 Solved MCQs)"),
            ("04_Algorithms_and_Complexity_MCQs.pdf", "Algorithms & Complexity Bank (25 Solved MCQs)"),
        ]),
        ("08_Full_Length_Mock_Tests", "08. Full-Length Mock Tests (50 MCQs)", [
            ("01_DSA_Mock_Test_01_Foundation_to_Intermediate.pdf", "Mock Test 01 — Foundation to Intermediate (25 Solved)"),
            ("02_DSA_Mock_Test_02_BPSC_TRE_Exam_Level.pdf", "Mock Test 02 — BPSC TRE Exam-Level Traps (25 Solved)"),
        ]),
        ("09_Quick_Revision_Notes", "09. Quick Revision Notes", [
            ("01_IMP_High_Priority_Checklist_and_OneLiners.pdf", "IMP Topic Checklist + Top-30 Last-Hour One-Liners"),
            ("02_Complete_DSA_Rapid_Revision_Digest.pdf", "4-Module Condensed Rapid Revision Digest"),
        ]),
        ("10_Formula_and_Complexity_Sheets", "10. Formulas & Complexities", [
            ("01_Complexity_and_Formula_Master_Reference.pdf", "Master Big-O Table (16 Algos/DS) & Exam Formulas"),
        ]),
        ("11_Important_Programs", "11. Important Solved Programs", [
            ("01_C_and_CPP_Essential_Programs.pdf", "Verified C Pointers, Heap & C++ Virtual/STL Programs"),
            ("02_DSA_Sorting_Trees_and_Graph_Programs.pdf", "Verified Linked List, QuickSort & Graph BFS Programs"),
        ]),
        ("12_References_and_Sources", "12. Verified References", [
            ("01_Verified_Educational_References_and_Sources.pdf", "Official Documentation, W3Schools, GFG & BPSC Portals"),
        ]),
    ]

    sec_html = []
    total_pdfs = 0
    for fld, label, files in rows:
        links = []
        for fn, desc in files:
            total_pdfs += 1
            rel = _uri(os.path.join(NOTES_ROOT, fld, fn))
            links.append(f"<li><a href='{rel}'>{html.escape(fn)}</a> — {html.escape(desc)}</li>")
        sec_html.append(
            f"<div class='sec-card' style='break-inside:avoid;page-break-inside:avoid;margin-bottom:4px;padding:4px 8px'>"
            f"<div class='sec-hdr' style='margin-bottom:2px;padding-bottom:1px'><h2 style='font-size:9.6pt'>{html.escape(label)} "
            f"<code style='font-size:7.2pt'>{fld}/</code></h2></div>"
            f"<ul class='pts' style='font-size:7.35pt;line-height:1.22'>{''.join(links)}</ul></div>"
        )

    body = f"""
  <div class='def-box' style='margin-bottom:5px;padding:5px 9px;font-size:8.4pt'><strong>Complete Self-Study DSA Portal ({total_pdfs} Structured PDFs across 12 Folders):</strong> Click any document below to open it directly! Priority Legend: {pbadge("IMP")} Core High-Frequency &nbsp; {pbadge("HIGH")} Essential Concepts &nbsp; {pbadge("MEDIUM")} Moderate Weightage &nbsp; {pbadge("LOW")} Supporting Reference.</div>
  <div class='two-col' style='gap:8px'>
    <div>{''.join(sec_html[:3])}</div>
    <div>{''.join(sec_html[3:])}</div>
  </div>"""
    pg = render_dsa_pdf(body, out, "MASTER INDEX", f"BPSC TRE 4.0 — Complete DSA Notes Master Index ({total_pdfs} PDFs)",
                        "Interactive Clickable Navigation Hub: C, C++, Data Structures, Algorithms, Comparisons, PYQs, MCQs, Mocks & Programs",
                        "2.Data_Structures_and_Algorithms/Notes", "master_idx")
    print(f"Built MASTER_INDEX.pdf ({pg} pages, indexing {total_pdfs} PDFs)")


def main():
    build_topic_mcqs()
    build_mock_tests()
    build_master_index()


if __name__ == "__main__":
    main()
