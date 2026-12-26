"""
Phase 3: Generates all 8 PDFs inside
BPSC TRE 4.0/2.Data_Structures_and_Algorithms/Notes/03_Data_Structures/
covering all 35 Data Structures JSON topics cleanly in Cambria.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from dsa_notes_engine import NOTES_ROOT, highlight_cpp, pbadge, render_dsa_pdf
from dsa_svgs import svg_bst_and_avl, svg_graph_and_reps, svg_heap_and_hashing, svg_linked_list, svg_stack_and_queue

OUT_DS = os.path.join(NOTES_ROOT, "03_Data_Structures")
MOD = "03. Data Structures"
REFS_DS = (
    "<div class='ref-strip'><strong>Verified References:</strong> "
    "<a href='https://www.geeksforgeeks.org/data-structures/'>GeeksforGeeks DSA</a> · "
    "<a href='https://www.programiz.com/dsa'>Programiz DSA</a> · "
    "<a href='https://www.tutorialspoint.com/data_structures_algorithms/'>TutorialsPoint DSA</a> · "
    "<a href='https://www.w3schools.com/dsa/'>W3Schools DSA</a></div>"
)


def make_01_foundations():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.1 Introduction, Data Types vs ADTs &amp; Classification</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> A <strong>Data Structure (DS)</strong> is a systematic way to organize, store, and access data in memory efficiently. An <strong>Abstract Data Type (ADT)</strong> defines <em>WHAT</em> operations exist (`Push, Pop`) independently of <em>HOW</em> memory implements them (Array vs Linked List).</div>
    <table>
      <tr><th>Classification Basis</th><th>Categories</th><th>Examples &amp; Key Distinctions</th></tr>
      <tr><td><strong>Organization</strong></td><td><strong>Linear</strong> vs <strong>Non-Linear</strong></td><td>Linear (sequential: Array, Stack, Queue, LL) · Non-Linear (hierarchical/network: <strong>Tree, Graph</strong>)</td></tr>
      <tr><td><strong>Memory Lifetime</strong></td><td><strong>Static</strong> vs <strong>Dynamic</strong></td><td>Static (fixed compile-time size: Array) · Dynamic (grows at runtime: Linked List, Vector)</td></tr>
      <tr><td><strong>Homogeneity</strong></td><td>Homogeneous vs Non-Homo</td><td>Array (same type) vs Struct / Record (mixed types)</td></tr>
    </table>
    <div class='tip-box'><strong>Real-Life Analogy:</strong> A Stack ADT is like a stack of dinner plates—you only care about placing on top (`Push`) and taking from top (`Pop`), not whether the plates sit in a metal cylinder (`Array`) or linked hooks (`Linked List`).</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.2 Time/Space Complexity &amp; Asymptotic Notations (Big O, Ω, Θ)</h2> {pbadge("IMP")}</div>
    <p><strong>Introduction:</strong> Complexity measures growth rate relative to input size <code>n</code>, independent of hardware speed. <strong>Time Complexity</strong> counts primitive operations; <strong>Space Complexity</strong> includes input + auxiliary (extra/stack) memory.</p>
    <table>
      <tr><th>Notation</th><th>Formal Bound &amp; Exam Meaning</th><th>Formal Condition (n ≥ n0)</th></tr>
      <tr><td><strong>Big-O (O)</strong></td><td><strong>Upper Bound (Worst Case)</strong> — Never slower than c·g(n)</td><td><code>0 &lt;= f(n) &lt;= c · g(n)</code></td></tr>
      <tr><td><strong>Big-Omega (Ω)</strong></td><td><strong>Lower Bound (Best Case)</strong> — At least c·g(n) work</td><td><code>0 &lt;= c · g(n) &lt;= f(n)</code></td></tr>
      <tr><td><strong>Big-Theta (Θ)</strong></td><td><strong>Tight Bound (Exact Rate)</strong> — Sandwiched cleanly</td><td><code>c1·g(n) &lt;= f(n) &lt;= c2·g(n)</code></td></tr>
    </table>
    <div class='ok-box'><strong>Growth Rate Ladder (Fastest ★ → Slowest ✗):</strong> <code>O(1) &lt; O(log log n) &lt; O(log n) &lt; O(√n) &lt; O(n) &lt; O(n log n) &lt; O(n^2) &lt; O(n^3) &lt; O(2^n) &lt; O(n!)</code></div>
    <div class='mcq'><strong>Q1 <span class='tag-pyq'>[VERIFIED PYQ CONCEPT — TRE CS]</span>:</strong> Which of the following is a NON-LINEAR data structure?<br>
      A) Stack &nbsp; B) Queue &nbsp; C) Linked List &nbsp; D) Tree
      <div class='mcq-ans'>Ans: D) Tree — Arrays, Stacks, Queues, and Linked Lists organize elements linearly; Trees and Graphs are non-linear.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> What is the time complexity of two nested loops running `i = 1..n` and `j = 1..n` (incrementing `j *= 2`)?<br>
      A) `O(n^2)` &nbsp; B) `O(n log n)` &nbsp; C) `O(log n)` &nbsp; D) `O(n)`
      <div class='mcq-ans'>Ans: B) `O(n log n)` — Outer runs `n` times; inner halves/doubles (`j *= 2`) taking `log2(n)` steps!</div></div>
  </div>
  {REFS_DS}"""
    return render_dsa_pdf(body, os.path.join(OUT_DS, "01_DS_Foundations_ADTs_and_Complexity.pdf"),
                          MOD, "01. DS Foundations, ADTs, Classification & Asymptotics",
                          "Covers Topics 1–7: ADTs, Linear vs Non-Linear, Static vs Dynamic, Time/Space & Big-O/Omega/Theta",
                          "03_Data_Structures · Part 1/8", "ds_01")


def make_02_arrays_sparse():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.1 Array Operations &amp; Memory Addressing Formulas</h2> {pbadge("IMP")}</div>
    <div class='cx-strip'>
      <div class='cx-pill'><b>Access A[i]</b>O(1)</div>
      <div class='cx-pill'><b>Insert End</b>O(1) if free</div>
      <div class='cx-pill'><b>Insert / Delete Mid</b>O(n) shift</div>
      <div class='cx-pill'><b>Linear Search</b>O(n)</div>
    </div>
    <p><strong>Core Operations:</strong> Traversal (`O(n)`), Insertion at index `k` shifts `[k..n-1]` right by 1 (`O(n)`), Deletion at index `k` shifts `[k+1..n-1]` left (`O(n)`).</p>
    {highlight_cpp("""#include <stdio.h>
int main() {
    int a[10] = {10, 20, 40, 50}, n = 4, pos = 2, val = 30;
    for (int i = n; i > pos; i--) a[i] = a[i - 1];   // Shift right O(n)
    a[pos] = val; n++;
    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>10 20 30 40 50</code> (Shifts `50` and `40` right to insert `30` cleanly at index 2).</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.2 Sparse Matrices (3-Tuple Triplet &amp; Linked List Representations)</h2> {pbadge("MEDIUM")}</div>
    <div class='def-box'><strong>Definition:</strong> A matrix where the vast majority of elements are <strong>zero (0)</strong> (&gt;50–70% zeros). Storing full `M × N` wastes RAM; instead store ONLY non-zero entries as <strong>3-Tuples <code>(Row, Column, Value)</code></strong>!</div>
    <div class='two-col'>
      <div>
        <strong>Triplet (3-Tuple) Array Format:</strong>
        <ul class='pts'>
          <li>Row 0 holds header metadata: `(TotalRows, TotalCols, NonZeroCount)`.</li>
          <li>Subsequent `k` rows hold `(row_idx, col_idx, val)`.</li>
          <li>Saves RAM whenever <code>3 × (k + 1) &lt; M × N</code>!</li>
        </ul>
      </div>
      <div>
        <strong>Special Sparse Matrices &amp; Real-Life Uses:</strong>
        <ul class='pts'>
          <li><strong>Lower Triangular (`i >= j`):</strong> Non-zeros &lt;= `n(n+1)/2` | <strong>Tridiagonal:</strong> `3n - 2` entries!</li>
          <li><strong>Real-Life:</strong> Graph Adjacency Matrices, PageRank web links, ML user-movie rating matrices!</li>
        </ul>
      </div>
    </div>
    {highlight_cpp("""#include <iostream>
using namespace std;
int main() {
    int m[3][4] = {{0,0,3,0},{0,0,5,7},{0,2,0,0}};
    int trip[10][3], k = 1;
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 4; j++)
            if (m[i][j] != 0) { trip[k][0]=i; trip[k][1]=j; trip[k][2]=m[i][j]; k++; }
    trip[0][0] = 3; trip[0][1] = 4; trip[0][2] = k - 1;
    cout << "Rows=" << trip[0][0] << " NonZero=" << trip[0][2]
         << " First=(" << trip[1][0] << "," << trip[1][1] << "," << trip[1][2] << ")\\n";
    return 0;
}""")}
    <div class='io-box'><strong>Output:</strong> <code>Rows=3 NonZero=4 First=(0,2,3)</code> (Shrinks 12 cells down to compact triplet metadata!).</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Maximum non-zero elements possible in an `n × n` Tridiagonal Matrix (main + sub + super diagonals)?<br>
      A) `3n` &nbsp; B) `3n - 2` &nbsp; C) `n(n+1)/2` &nbsp; D) `2n - 1`
      <div class='mcq-ans'>Ans: B) `3n - 2` — Main diagonal has `n` items; sub-diagonal and super-diagonal have `n - 1` each (`n + 2(n-1) = 3n - 2`).</div></div>
  </div>
  {REFS_DS}"""
    return render_dsa_pdf(body, os.path.join(OUT_DS, "02_Arrays_and_Sparse_Matrices.pdf"),
                          MOD, "02. Arrays, Operations & Sparse Matrices",
                          "Covers Topics 8–9: Array CRUD Shift Complexity, 3-Tuple Triplet Format & Diagonal Matrices",
                          "03_Data_Structures · Part 2/8", "ds_02")


def make_03_linked_lists():
    code_ll = highlight_cpp("""#include <iostream>
using namespace std;
struct Node { int data; Node *next; Node(int d): data(d), next(nullptr) {} };

Node* insertFront(Node *head, int val) { Node *n = new Node(val); n->next = head; return n; }
Node* reverseList(Node *head) {
    Node *prev = nullptr, *curr = head, *nxt = nullptr;
    while (curr) { nxt = curr->next; curr->next = prev; prev = curr; curr = nxt; }
    return prev;
}
int main() {
    Node *head = nullptr;
    head = insertFront(head, 30); head = insertFront(head, 20); head = insertFront(head, 10);
    head = reverseList(head);           // Reverses 10->20->30 into 30->20->10!
    for (Node *t = head; t; t = t->next) cout << t->data << " -> ";
    cout << "NULL\\n";
    return 0;
}""")
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>3.1 Singly, Doubly &amp; Circular Linked Lists (Insert, Delete, Reverse)</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> A <strong>Linked List</strong> is a dynamic linear collection of non-contiguous Heap nodes connected by pointers (`next` / `prev`). It supports `O(1)` head insertions without reallocating memory, at the cost of `O(n)` sequential access.</div>
    {svg_linked_list()}
    <div class='cx-strip'>
      <div class='cx-pill'><b>Insert / Del Head</b>O(1)</div>
      <div class='cx-pill'><b>Insert / Del End</b>O(n) / O(1) w/ tail</div>
      <div class='cx-pill'><b>Search Node</b>O(n) (NO Binary!)</div>
      <div class='cx-pill'><b>Extra Space / Node</b>1 or 2 Pointers</div>
    </div>
    <table>
      <tr><th>Variant</th><th>Node Structure</th><th>Key Operations &amp; Exam Advantage</th></tr>
      <tr><td><strong>Singly LL (SLL)</strong></td><td><code>[Data | next]</code></td><td>Smallest memory; 1-way traversal only (`prev` unavailable directly!)</td></tr>
      <tr><td><strong>Doubly LL (DLL)</strong></td><td><code>[prev | Data | next]</code></td><td>2-way traversal + <strong>O(1) delete</strong> of an arbitrary given node pointer! (Used in LRU Cache)</td></tr>
      <tr><td><strong>Circular LL (CLL)</strong></td><td>Last node `next = head`</td><td>Can reach entire list from any node; ideal for <strong>Round-Robin CPU scheduling</strong>!</td></tr>
    </table>
    {code_ll}
    <div class='io-box'><strong>Dry Run (`reverseList`):</strong> Iterations flip pointers step-by-step via 3 pointers (`prev, curr, nxt`): `10->NULL`, `20->10`, `30->20`. Output: <code>30 -> 20 -> 10 -> NULL</code>.</div>
    <div class='trap-box'><strong>Binary Search Trap on Linked List:</strong> Even on a sorted Linked List, Binary Search still takes <strong>O(n)</strong> time (NOT O(log n)!) because reaching the middle node requires `O(n)` sequential pointer hops!</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Worst-case time complexity to delete the last node of a Singly Linked List when ONLY the `head` pointer is given?<br>
      A) `O(1)` &nbsp; B) `O(log n)` &nbsp; C) `O(n)` &nbsp; D) `O(n log n)`
      <div class='mcq-ans'>Ans: C) `O(n)` — Must traverse from `head` to the second-last node to update its `next` pointer to `NULL` (even a `tail` ptr alone wouldn't point to the predecessor in SLL!).</div></div>
  </div>
  {REFS_DS}"""
    return render_dsa_pdf(body, os.path.join(OUT_DS, "03_Linked_Lists_Singly_Doubly_Circular.pdf"),
                          MOD, "03. Linked Lists: Singly, Doubly & Circular",
                          "Covers Topics 10–11: Node Diagrams, Insert/Delete/Reverse Algorithms, LRU & Round-Robin Applications",
                          "03_Data_Structures · Part 3/8", "ds_03")


def make_04_stacks_expr():
    code_st = highlight_cpp("""#include <iostream>
#include <stack>
#include <cctype>
using namespace std;
int evalPostfix(string exp) {
    stack<int> st;
    for (char c : exp) {
        if (isdigit(c)) st.push(c - '0');
        else {
            int b = st.top(); st.pop();        // 2nd operand popped FIRST!
            int a = st.top(); st.pop();        // 1st operand popped SECOND!
            if (c=='+') st.push(a+b); else if (c=='-') st.push(a-b);
            else if (c=='*') st.push(a*b); else if (c=='/') st.push(a/b);
        }
    }
    return st.top();
}
int main() { cout << "Postfix 53+82-* = " << evalPostfix("53+82-*") << "\\n"; return 0; }""")
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>4.1 Stack ADT, Operations &amp; Expression Conversions (Infix / Prefix / Postfix)</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> A <strong>Stack</strong> is a linear LIFO (<strong>Last-In, First-Out</strong>) structure where all insertions (`Push`) and deletions (`Pop`) happen at one end called <strong><code>TOP</code></strong>. All core operations (`Push, Pop, Peek, isEmpty`) take <strong>O(1)</strong> time!</div>
    {svg_stack_and_queue()}
    <div class='two-col'>
      <div>
        <strong>Core Stack Applications (Exam Favorites!):</strong>
        <ul class='pts'>
          <li><strong>Recursion &amp; Call Stack</strong> (`Verified TRE PYQ!`)</li>
          <li>Infix ↔ Postfix / Prefix conversions &amp; evaluation</li>
          <li>Balanced Parentheses `((a+b)*c)`, Browser Back, Undo/Redo, DFS</li>
        </ul>
      </div>
      <div>
        <strong>Infix → Postfix Precedence Rules:</strong>
        <ul class='pts'>
          <li><strong>^ (Power, Right→Left)</strong> &gt; <strong>* / % (L→R)</strong> &gt; <strong>+ - (L→R)</strong></li>
          <li>If incoming op has `<=` precedence than `st.top()`, POP until strictly lower (except `^` Right-Associative: push `^` on `^`!).</li>
        </ul>
      </div>
    </div>
    <table>
      <tr><th>Notation</th><th>Format &amp; Example (`(A + B) * C`)</th><th>How Compiler / Stack Evaluates</th></tr>
      <tr><td><strong>Infix</strong></td><td>Operator BETWEEN operands: <code>(A + B) * C</code></td><td>Needs parentheses &amp; precedence rules</td></tr>
      <tr><td><strong>Prefix (Polish)</strong></td><td>Operator BEFORE operands: <code>* + A B C</code></td><td>Scan <strong>Right → Left</strong> (`a` popped first, then `b`)</td></tr>
      <tr><td><strong>Postfix (Reverse Polish)</strong></td><td>Operator AFTER operands: <code>A B + C *</code></td><td>Scan <strong>Left → Right</strong> (`b` popped first, then `a` → compute `a op b`!)</td></tr>
    </table>
    {code_st}
    <div class='io-box'><strong>Dry Run (`53+82-*`):</strong> Push `5, 3` → `+` → `5+3=8` → Push `8, 2` → `-` → `8-2=6` → `*` → `8*6=48`! Output: <code>Postfix 53+82-* = 48</code>.</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Evaluate the postfix expression <code>6 2 3 + - 3 8 2 / + *</code>:<br>
      A) 7 &nbsp; B) 21 &nbsp; C) 14 &nbsp; D) 35
      <div class='mcq-ans'>Ans: A) 7 — Trace: `6-(2+3)=1`, `3+(8/2)=7`, then `1 * 7 = 7`! (Trap: `6-5`, not `5-6`!)</div></div>
  </div>
  {REFS_DS}"""
    return render_dsa_pdf(body, os.path.join(OUT_DS, "04_Stacks_and_Expression_Evaluation.pdf"),
                          MOD, "04. Stacks & Infix / Prefix / Postfix Evaluation",
                          "Covers Topics 12–15: LIFO Push/Pop O(1), Recursion Stack, Conversion Rules & Postfix Dry Run",
                          "03_Data_Structures · Part 4/8", "ds_04")


def make_05_queues():
    code_q = highlight_cpp("""#include <iostream>
using namespace std;
class CircularQueue {
    int a[5], front = -1, rear = -1, cap = 5;
public:
    bool full() { return (rear + 1) % cap == front; }
    void push(int x) {
        if (full()) return;
        if (front == -1) front = 0;
        rear = (rear + 1) % cap; a[rear] = x;
    }
    int pop() {
        if (front == -1) return -1;
        int v = a[front];
        if (front == rear) front = rear = -1; else front = (front + 1) % cap;
        return v;
    }
};
int main() { CircularQueue q; q.push(10); q.push(20); cout << q.pop() << " " << q.pop() << "\\n"; }""")
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>5.1 Linear Queue, Circular Queue, Deque &amp; Priority Queue</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> A <strong>Queue</strong> is a linear FIFO (<strong>First-In, First-Out</strong>) structure where insertions (`Enqueue`) occur at <strong><code>REAR</code></strong> and deletions (`Dequeue`) occur at <strong><code>FRONT</code></strong>. Both operations take <strong>O(1)</strong> time!</div>
    <table>
      <tr><th>Queue Variant</th><th>Core Mechanism &amp; Condition</th><th>Real-Life &amp; Algorithm Applications</th></tr>
      <tr><td><strong>Linear Queue</strong></td><td>Front advances rightward; suffers <strong>False Overflow</strong> (wasted slots left of front!)</td><td>Simple print spooler / ticket line</td></tr>
      <tr><td><strong>Circular Queue</strong></td><td>Wrap-around indices <code>(i + 1) % N</code>. Full: <strong><code>(rear + 1) % N == front</code></strong></td><td>OS Round-Robin CPU scheduler, ring buffers</td></tr>
      <tr><td><strong>Deque (Double-Ended)</strong></td><td>Insert/Delete at BOTH front &amp; rear in `O(1)` (Input/Output restricted)</td><td>Sliding Window Maximum (`O(n)`), STL `deque`</td></tr>
      <tr><td><strong>Priority Queue</strong></td><td>Dequeue returns highest/lowest priority item first (`Binary Heap`: <strong>O(log n)</strong>)</td><td>Dijkstra's shortest path, Prim's MST, Huffman coding, OS priority scheduling</td></tr>
    </table>
    {code_q}
    <div class='io-box'><strong>Output:</strong> <code>10 20</code> (Resetting `front = rear = -1` when removing the last item cleanly marks the circular queue empty!).</div>
    <div class='tip-box'><strong>Classical Queue-Stack Equivalence Fact (`Verified TRE Pattern`):</strong> Minimum queues needed to implement 1 Stack = <strong>2 queues</strong> (or 1 rotated queue), and minimum stacks needed to implement 1 Queue = <strong>2 stacks</strong> (`O(1)` amortized!).</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> In a circular queue of array size `N`, which condition detects FULL when 1 slot is kept empty?<br>
      A) `rear == N - 1` &nbsp; B) `front == rear` &nbsp; C) `(rear + 1) % N == front` &nbsp; D) `rear == front - 1`
      <div class='mcq-ans'>Ans: C) `(rear + 1) % N == front` properly handles wrap-around from `N-1` back to `0`.</div></div>
  </div>
  {REFS_DS}"""
    return render_dsa_pdf(body, os.path.join(OUT_DS, "05_Queues_Circular_Deque_and_Priority.pdf"),
                          MOD, "05. Queues: Linear, Circular, Deque & Priority Queue",
                          "Covers Topics 16–19: FIFO Enqueue/Dequeue, Modulo Full Condition, Sliding Deque & Heap Priority Queue",
                          "03_Data_Structures · Part 5/8", "ds_05")


def make_06_trees_bst():
    code_bst = highlight_cpp("""#include <iostream>
using namespace std;
struct Node { int v; Node *L, *R; Node(int x): v(x), L(nullptr), R(nullptr) {} };
Node* insert(Node *r, int k) {
    if (!r) return new Node(k);
    if (k < r->v) r->L = insert(r->L, k); else if (k > r->v) r->R = insert(r->R, k);
    return r;
}
void inorder(Node *r) { if (!r) return; inorder(r->L); cout << r->v << " "; inorder(r->R); }
int main() {
    Node *root = nullptr; for (int x : {8, 3, 10, 1, 6}) root = insert(root, x);
    cout << "Inorder BST: "; inorder(root); cout << "\\n";
    return 0;
}""")
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>6.1 Trees, Binary Trees, Traversals &amp; Binary Search Trees (BST)</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> A <strong>Tree</strong> is a connected acyclic graph (`N` nodes → exact <strong>`N - 1` edges</strong>). In a <strong>Binary Tree</strong>, each node has at most <strong>2 children</strong> (`Left`, `Right`). A <strong>BST</strong> maintains `Left &lt; Root &lt; Right` recursively.</div>
    {svg_bst_and_avl()}
    <table>
      <tr><th>Binary Tree Formula (0-based Root Height `h`)</th><th>Exact Value</th><th>Exam Significance</th></tr>
      <tr><td>Max nodes at level `k` / in height `h`</td><td><code>2^k</code> / <code>2^(h+1) - 1</code></td><td>Min height for `n` nodes = <code>floor(log2(n))</code></td></tr>
      <tr><td>Full / Strictly Binary Tree with `L` leaves</td><td><code>Internal Nodes = L - 1</code></td><td>Total nodes = <code>2L - 1</code> (`always odd!`)</td></tr>
      <tr><td>Distinct Binary Trees with `n` unlabeled nodes</td><td><code>Catalan: C(2n, n) / (n + 1)</code></td><td>For `n=3`: `5` binary trees (`1, 2, 5, 14, 42...`)</td></tr>
    </table>
    <ul class='pts'>
      <li><strong>Tree Traversals (DFS vs BFS):</strong> <strong>Preorder (`NLR`)</strong> copies tree / gives Prefix | <strong>Inorder (`LNR`)</strong> gives <strong>Sorted Ascending</strong> on BST! | <strong>Postorder (`LRN`)</strong> deletes nodes safely / gives Postfix | <strong>Level-Order</strong> uses a <strong>Queue</strong> (`BFS`)!</li>
      <li><strong>Unique Tree Reconstruction Rule:</strong> Requires <strong>Inorder + Preorder</strong> OR <strong>Inorder + Postorder</strong> (Preorder + Postorder alone CANNOT uniquely build general binary trees!).</li>
      <li><strong>BST Operations:</strong> Search/Insert/Delete = <strong>O(h)</strong> (`O(log n)` balanced, degrades to <strong>O(n)</strong> skewed!). Deleting a 2-child node swaps with its <strong>Inorder Successor</strong> (min of right subtree) or Inorder Predecessor!</li>
    </ul>
    {code_bst}
    <div class='io-box'><strong>Output (`Verified TRE PYQ Example {{8,3,10,1,6}}`):</strong> <code>Inorder BST: 1 3 6 8 10</code>!</div>
    <div class='mcq'><strong>Q1 <span class='tag-pyq'>[VERIFIED PYQ CONCEPT — UTpaper / TRE CS]</span>:</strong> Inserting keys `8, 3, 10, 1, 6` into an empty BST produces which Inorder traversal?<br>
      A) 8, 3, 10, 1, 6 &nbsp; B) 1, 6, 3, 10, 8 &nbsp; C) 1, 3, 6, 8, 10 &nbsp; D) 10, 8, 6, 3, 1
      <div class='mcq-ans'>Ans: C) 1, 3, 6, 8, 10 — Inorder traversal (`LNR`) of any valid BST always outputs keys in strictly ascending order!</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> How many structurally distinct binary trees exist with `n = 4` unlabeled nodes?<br>
      A) 12 &nbsp; B) 14 &nbsp; C) 16 &nbsp; D) 8
      <div class='mcq-ans'>Ans: B) 14 — Catalan Number `C(8, 4) / 5 = 70 / 5 = 14`.</div></div>
  </div>
  {REFS_DS}"""
    return render_dsa_pdf(body, os.path.join(OUT_DS, "06_Trees_Binary_Trees_and_BST.pdf"),
                          MOD, "06. Trees, Binary Tree Formulas, Traversals & BST",
                          "Covers Topics 20–23: Level/Node Identities, Catalan, Pre/In/Post/Level Traversals & BST Deletion",
                          "03_Data_Structures · Part 6/8", "ds_06")


def make_07_avl_heaps_btrees():
    code_hp = highlight_cpp("""#include <iostream>
#include <algorithm>
using namespace std;
void heapify(int a[], int n, int i) {       // Max-Heapify in O(log n)
    int lg = i, l = 2*i + 1, r = 2*i + 2;
    if (l < n && a[l] > a[lg]) lg = l;
    if (r < n && a[r] > a[lg]) lg = r;
    if (lg != i) { swap(a[i], a[lg]); heapify(a, n, lg); }
}
int main() {
    int a[] = {4, 10, 3, 5, 1}, n = 5;
    for (int i = n/2 - 1; i >= 0; i--) heapify(a, n, i); // Build Heap O(n)!
    cout << "Max Heap Root=" << a[0] << "\\n";
    return 0;
}""")
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>7.1 AVL Trees &amp; Rotations (LL, RR, LR, RL)</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> An <strong>AVL Tree</strong> (Adelson-Velsky &amp; Landis) is a self-balancing BST where every node's <strong>Balance Factor</strong> `BF = Height(Left) - Height(Right)` stays in <strong><code>{{-1, 0, +1}}</code></strong>, guaranteeing height <strong>O(log n)</strong> always!</div>
    <table>
      <tr><th>Insertion Imbalance Case</th><th>Trigger Pattern</th><th>Exact Rotation Fix</th></tr>
      <tr><td><strong>LL / RR</strong> (Outside)</td><td>Left child's Left / Right child's Right</td><td><strong>Single Right Rotation (R)</strong> / Single Left Rotation (L)</td></tr>
      <tr><td><strong>LR / RL</strong> (Zig-Zag)</td><td>Left child's Right / Right child's Left</td><td><strong>Left then Right (LR)</strong> / <strong>Right then Left (RL)</strong> double rotation</td></tr>
    </table>
    <div class='tip-box'><strong>Min Nodes in AVL Height `h` (`N(h)`):</strong> `N(0)=1, N(1)=2, N(h) = 1 + N(h-1) + N(h-2)` (Fibonacci recurrence — hence `h &lt; 1.44 log2(n)`!).</div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>7.2 Binary Heaps (Min/Max), B-Trees &amp; B+ Trees</h2> {pbadge("HIGH")}</div>
    <ul class='pts'>
      <li><strong>Binary Heap (Complete Binary Tree in 0-indexed Array):</strong> Parent = <code>(i - 1)/2</code> · Left = <code>2i + 1</code> · Right = <code>2i + 2</code>. <strong>Max-Heap:</strong> `Parent >= Children` (root is MAX!). <strong>Min-Heap:</strong> `Parent <= Children` (root is MIN!).</li>
      <li><strong>Crucial Exam Complexity:</strong> Peek Min/Max = <strong>O(1)</strong> | Insert/Extract = <strong>O(log n)</strong> | <strong>Build-Heap</strong> (bottom-up Floyd) = <strong>O(n) linear time!</strong></li>
      <li><strong>B-Tree vs B+ Tree (Disk / DBMS Indexing):</strong> Both multi-way balanced search trees (`all leaves at same depth!`). In <strong>B-Tree</strong>, keys + data pointers live in internal &amp; leaf nodes. In <strong>B+ Tree</strong>, <strong>ALL data pointers reside ONLY in linked Leaves</strong> (`sequential range queries super fast!`).</li>
    </ul>
    {code_hp}
    <div class='io-box'><strong>Output:</strong> <code>Max Heap Root=10</code> (`build-heap` runs `heapify` from `n/2 - 1` down to `0` in exact `O(n)` time!).</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Inserting keys `10, 20, 30` sequentially into an initially empty AVL tree requires which rotation?<br>
      A) LL Right Rotation &nbsp; B) RR Single Left Rotation &nbsp; C) LR Double Rotation &nbsp; D) RL Double Rotation
      <div class='mcq-ans'>Ans: B) RR Single Left Rotation — `10->20->30` leans right-right (`BF(10) = -2`), balanced cleanly by a Left rotation around `10`.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> What is the tight time complexity to build a Binary Max-Heap from an unsorted array of `n` integers using bottom-up `heapify()`?<br>
      A) `O(n log n)` &nbsp; B) `O(n)` &nbsp; C) `O(log n)` &nbsp; D) `O(n^2)`
      <div class='mcq-ans'>Ans: B) `O(n)` — Sum of heights `∑ (n / 2^(h+1)) · h` converges to `2n`, giving linear `O(n)`!</div></div>
  </div>
  {REFS_DS}"""
    return render_dsa_pdf(body, os.path.join(OUT_DS, "07_AVL_Heaps_and_BTrees.pdf"),
                          MOD, "07. AVL Trees, Binary Heaps, B-Trees & B+ Trees",
                          "Covers Topics 24–27: LL/RR/LR/RL Rotations, Min/Max Heap O(n) Build, B-Tree vs B+ Tree DB Indexing",
                          "03_Data_Structures · Part 7/8", "ds_07")


def make_08_graphs_hashing_overview():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>8.1 Graphs, Representations (Matrix vs List) &amp; Traversals (BFS/DFS)</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> A <strong>Graph `G = (V, E)`</strong> consists of Vertices (`V`) and Edges (`E`). Types: Undirected (Handshaking Lemma: <code>∑ degree = 2|E|</code>), Directed (Digraph: `∑ indeg = ∑ outdeg = |E|`), Weighted, Cyclic vs <strong>DAG</strong> (Directed Acyclic Graph).</div>
    {svg_graph_and_reps()}
    <div class='two-col'>
      <div><strong>BFS (Queue · Level-by-Level):</strong> <code>O(V + E)</code> list / <code>O(V^2)</code> matrix. Finds <strong>shortest path in unweighted graphs</strong>!</div>
      <div><strong>DFS (Stack / Recursion):</strong> <code>O(V + E)</code> list. Used for <strong>Cycle Detection, Topological Sort, Biconnected Components</strong>!</div>
    </div>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>8.2 Hashing, Hash Functions, Collisions &amp; Search/Sort Overview</h2> {pbadge("IMP")}</div>
    <p><strong>Introduction:</strong> Hashing maps arbitrary keys via a hash function `h(k)` (e.g., Division `k % M`, Mid-Square, Folding) to table slots for <strong>O(1) average lookup</strong>! Two distinct keys hashing to the same slot cause a <strong>Collision</strong>.</p>
    {svg_heap_and_hashing()}
    <table>
      <tr><th>Collision Resolution Technique</th><th>How Collisions Are Handled</th><th>Trade-off &amp; Load Factor <code>α = n / m</code></th></tr>
      <tr><td><strong>Separate Chaining (Open Hashing)</strong></td><td>Each bucket points to a Linked List (`vector/list`)</td><td><code>α &gt; 1</code> allowed; extra pointer space; avg search `O(1 + α)`</td></tr>
      <tr><td><strong>Linear Probing (Open Addressing)</strong></td><td>Probe <code>(h(k) + i) % m</code> sequentially</td><td>High cache locality, suffers <strong>Primary Clustering</strong>!</td></tr>
      <tr><td><strong>Quadratic Probing</strong></td><td>Probe <code>(h(k) + c1·i + c2·i^2) % m</code></td><td>Fixes primary clustering; minor <em>Secondary Clustering</em></td></tr>
      <tr><td><strong>Double Hashing (Best Open Addr)</strong></td><td>Probe <code>(h1(k) + i · h2(k)) % m</code></td><td>Zero clustering! Needs `h2(k) != 0` &amp; coprime to `m`</td></tr>
    </table>
    <p><strong>Searching &amp; Sorting Bridge (Full deep dive in Module 04!):</strong> <em>Searching</em> compares Linear (`O(n)`, unsorted) vs Binary (`O(log n)`, sorted). <em>Sorting</em> arranges data via Comparison (`O(n^2)` Bubble/Selection/Insertion; `O(n log n)` Merge/Quick/Heap) or Linear Non-Comparison (`O(n + k)` Counting/Radix/Bucket).</p>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which hashing technique suffers from "Primary Clustering" (long contiguous blocks of occupied slots)?<br>
      A) Separate Chaining &nbsp; B) Linear Probing &nbsp; C) Double Hashing &nbsp; D) Rehashing
      <div class='mcq-ans'>Ans: B) Linear Probing checks consecutive indices `+1, +2, +3...`, causing occupied runs to merge and grow.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> Maximum edges in a simple undirected graph with `n` vertices (no self-loops or parallel edges)?<br>
      A) `n - 1` &nbsp; B) `n(n - 1)` &nbsp; C) `n(n - 1) / 2` &nbsp; D) `2^n`
      <div class='mcq-ans'>Ans: C) `n(n - 1) / 2` (`C(n, 2)` pairs of distinct vertices!).</div></div>
  </div>
  {REFS_DS}"""
    return render_dsa_pdf(body, os.path.join(OUT_DS, "08_Graphs_Hashing_and_Search_Sort_Overview.pdf"),
                          MOD, "08. Graphs, Hashing, Collisions & Search/Sort Overview",
                          "Covers Topics 28–35: Adj Matrix vs List, BFS/DFS, Hash Functions, Chaining vs Probing & Search/Sort Intro",
                          "03_Data_Structures · Part 8/8", "ds_08")


def main():
    builders = [make_01_foundations, make_02_arrays_sparse, make_03_linked_lists,
                make_04_stacks_expr, make_05_queues, make_06_trees_bst,
                make_07_avl_heaps_btrees, make_08_graphs_hashing_overview]
    for fn in builders:
        pages = fn()
        print(f"DS PDF -> {fn.__name__}: {pages} pages")


if __name__ == "__main__":
    main()
