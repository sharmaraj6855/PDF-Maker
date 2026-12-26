"""
Phase 4: Generates all 6 PDFs inside
BPSC TRE 4.0/2.Data_Structures_and_Algorithms/Notes/04_Algorithms/
covering all 37 Algorithms JSON topics cleanly in Cambria.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from dsa_notes_engine import NOTES_ROOT, highlight_cpp, pbadge, render_dsa_pdf
from dsa_svgs import svg_flowchart_loop, svg_merge_sort_tree, svg_mst_shortest_path, svg_p_np_venn, svg_sorting_quicksort

OUT_ALGO = os.path.join(NOTES_ROOT, "04_Algorithms")
MOD = "04. Algorithms"
REFS_ALGO = (
    "<div class='ref-strip'><strong>Verified References:</strong> "
    "<a href='https://www.geeksforgeeks.org/fundamentals-of-algorithms/'>GeeksforGeeks Algorithms</a> · "
    "<a href='https://cp-algorithms.com/'>CP-Algorithms</a> · "
    "<a href='https://www.programiz.com/dsa/algorithm'>Programiz Algo</a> · "
    "<a href='https://www.tutorialspoint.com/data_structures_algorithms/'>TutorialsPoint Algo</a></div>"
)


def make_01_algo_foundations():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.1 Characteristics, Pseudocode, Flowcharts &amp; Complexity Cases</h2> {pbadge("IMP")}</div>
    <div class='def-box'><strong>Definition:</strong> An <strong>Algorithm</strong> is a finite, unambiguous, step-by-step procedure transforming valid inputs into desired outputs. Every valid algorithm satisfies <strong>5 Characteristics</strong>: <em>Input (0+), Output (1+), Definiteness (clear), Finiteness (terminates!), Effectiveness (doable steps)</em>.</div>
    {svg_flowchart_loop()}
    <div class='two-col'>
      <div>
        <strong>Pseudocode vs Flowchart vs Program:</strong>
        <ul class='pts'>
          <li><strong>Pseudocode:</strong> Language-neutral English + structured math syntax.</li>
          <li><strong>Flowchart:</strong> Visual shapes — <em>Oval</em> (Start/Stop), <em>Parallelogram</em> (I/O), <em>Rectangle</em> (Process), <em>Diamond</em> (Decision).</li>
        </ul>
      </div>
      <div>
        <strong>Best, Average &amp; Worst-Case Analysis:</strong>
        <ul class='pts'>
          <li><strong>Best Case (Ω):</strong> Minimum steps (e.g., Linear Search hits index 0 → `O(1)`).</li>
          <li><strong>Average Case (Θ):</strong> Expected cost across uniform inputs (`(n+1)/2` → `O(n)`).</li>
          <li><strong>Worst Case (O):</strong> Maximum guaranteed upper bound (`O(n)`).</li>
        </ul>
      </div>
    </div>
    <table>
      <tr><th>Master Theorem: <code>T(n) = a·T(n/b) + Θ(n^d · log^k n)</code></th><th>Resulting Complexity</th><th>Classic Algorithm Example</th></tr>
      <tr><td><strong>Case 1:</strong> `log_b(a) &gt; d` (Leaves dominate)</td><td><code>Θ(n^(log_b a))</code></td><td>Tree traversals `T(n)=2T(n/2)+1` → `Θ(n)`</td></tr>
      <tr><td><strong>Case 2:</strong> `log_b(a) == d` (Equal work per level)</td><td><code>Θ(n^d · log^(k+1) n)</code></td><td><strong>Merge Sort</strong> `2T(n/2)+n` → `Θ(n log n)`; <strong>Binary Search</strong> → `Θ(log n)`</td></tr>
      <tr><td><strong>Case 3:</strong> `log_b(a) &lt; d` (Root dominates)</td><td><code>Θ(n^d · log^k n)</code></td><td>`T(n) = T(n/2) + n` → `Θ(n)`</td></tr>
    </table>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Using Master Theorem, what is the tight bound for <code>T(n) = 2T(n/2) + n</code>?<br>
      A) `Θ(n)` &nbsp; B) `Θ(log n)` &nbsp; C) `Θ(n log n)` &nbsp; D) `Θ(n^2)`
      <div class='mcq-ans'>Ans: C) `Θ(n log n)` — `a=2, b=2, d=1`, so `log_2(2) = 1 == d` → Case 2 gives `Θ(n log n)`.</div></div>
  </div>
  {REFS_ALGO}"""
    return render_dsa_pdf(body, os.path.join(OUT_ALGO, "01_Algorithm_Foundations_and_Complexity.pdf"),
                          MOD, "01. Algorithm Foundations, Flowcharts & Complexity",
                          "Covers Topics 1–7: 5 Properties, Pseudocode/Flowcharts, Best/Avg/Worst, Asymptotics & Master Theorem",
                          "04_Algorithms · Part 1/6", "al_01")


def make_02_search_basic_sort():
    code_bs = highlight_cpp("""#include <iostream>
using namespace std;
int binarySearch(int a[], int n, int key) {
    int l = 0, r = n - 1;
    while (l <= r) {
        int mid = l + (r - l) / 2;      // Prevents (l + r) integer overflow!
        if (a[mid] == key) return mid;
        if (a[mid] < key) l = mid + 1; else r = mid - 1;
    }
    return -1;
}
void insertionSort(int a[], int n) {
    for (int i = 1; i < n; i++) {
        int key = a[i], j = i - 1;
        while (j >= 0 && a[j] > key) { a[j + 1] = a[j]; j--; }
        a[j + 1] = key;                 // Inserts key into sorted prefix a[0..i-1]
    }
}
int main() {
    int a[] = {25, 10, 40, 5, 30}; insertionSort(a, 5);
    cout << "Idx of 30=" << binarySearch(a, 5, 30) << "\\n";
    return 0;
}""")
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.1 Linear Search &amp; Binary Search</h2> {pbadge("IMP")}</div>
    <ul class='pts'>
      <li><strong>Linear Search:</strong> Works on ANY unsorted/sorted array or linked list (`O(1)` best, <strong>O(n)</strong> worst, `O(1)` space).</li>
      <li><strong>Binary Search:</strong> Requires <strong>Sorted Array (random access)</strong>! Halves range each step (`T(n) = T(n/2) + 1`): Best `O(1)`, Avg/Worst <strong>O(log n)</strong> (`Iterative Space O(1)`, `Recursive O(log n)`).</li>
    </ul>
  </div>

  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.2 Quadratic Basic Sorts: Bubble, Selection &amp; Insertion Sort</h2> {pbadge("IMP")}</div>
    <table>
      <tr><th>Algorithm</th><th>Core Principle &amp; Exam Distinction</th><th>Best</th><th>Avg / Worst</th><th>Space / Stable</th></tr>
      <tr><td><strong>Bubble Sort</strong></td><td>Adjacent swaps bubble largest to end each pass. Flag exits early if sorted!</td><td><code>O(n)</code> (opt)</td><td><code>O(n^2)</code></td><td>O(1) / <strong>Stable ✓</strong></td></tr>
      <tr><td><strong>Selection Sort</strong></td><td>Picks min from unsorted suffix &amp; swaps ONCE/pass (<strong>min swaps `n-1`</strong>!).</td><td><code>O(n^2)</code></td><td><code>O(n^2)</code></td><td>O(1) / <strong>Unstable ✗</strong></td></tr>
      <tr><td><strong>Insertion Sort</strong></td><td>Shifts sorted prefix right to insert card. <strong>Best for nearly-sorted / tiny `n`</strong>!</td><td><strong><code>O(n)</code></strong></td><td><code>O(n^2)</code></td><td>O(1) / <strong>Stable ✓</strong></td></tr>
    </table>
    {code_bs}
    <div class='io-box'><strong>Dry Run (`{{25, 10, 40, 5, 30}}`):</strong> Insertion passes → `[10,25,...]` → `[10,25,40,...]` → `[5,10,25,40,30]` → `[5,10,25,30,40]`. Binary search hits `mid=3` (`30`)! Output: <code>Idx of 30=3</code>.</div>
    <div class='mcq'><strong>Q1 <span class='tag-pyq'>[VERIFIED PYQ CONCEPT — TRE CS]</span>:</strong> Time complexity of Binary Search on a sorted array of `n` elements is:<br>
      A) `O(n)` &nbsp; B) `O(n log n)` &nbsp; C) `O(log n)` &nbsp; D) `O(1)`
      <div class='mcq-ans'>Ans: C) `O(log n)` — Each comparison discards half of the remaining search interval.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which `O(n^2)` sorting algorithm always performs at most `n - 1` swaps in the worst case (ideal when disk writes are costly)?<br>
      A) Bubble Sort &nbsp; B) Insertion Sort &nbsp; C) Selection Sort &nbsp; D) Quick Sort
      <div class='mcq-ans'>Ans: C) Selection Sort performs exactly 1 swap per pass (`O(n)` total swaps vs `O(n^2)` in Bubble/Insertion!).</div></div>
  </div>
  {REFS_ALGO}"""
    return render_dsa_pdf(body, os.path.join(OUT_ALGO, "02_Searching_and_Basic_Sorting.pdf"),
                          MOD, "02. Searching & Basic Sorting (Bubble, Selection, Insertion)",
                          "Covers Topics 8–12: Linear vs Binary Search, Overflow-Safe mid, O(n) Adaptive Insertion & Selection Swaps",
                          "04_Algorithms · Part 2/6", "al_02")


def make_03_adv_linear_sorts():
    code_ms = highlight_cpp("""#include <iostream>
#include <vector>
using namespace std;
void mergeArr(vector<int>& a, int l, int m, int r) {
    vector<int> L(a.begin()+l, a.begin()+m+1), R(a.begin()+m+1, a.begin()+r+1);
    int i = 0, j = 0, k = l;
    while (i < (int)L.size() && j < (int)R.size()) a[k++] = (L[i] <= R[j]) ? L[i++] : R[j++];
    while (i < (int)L.size()) a[k++] = L[i++];
    while (j < (int)R.size()) a[k++] = R[j++];
}
void mergeSort(vector<int>& a, int l, int r) {
    if (l >= r) return;
    int m = l + (r - l) / 2;
    mergeSort(a, l, m); mergeSort(a, m + 1, r); mergeArr(a, l, m, r);
}
int main() { vector<int> v = {38, 27, 43, 3, 9}; mergeSort(v, 0, 4); for (int x : v) cout << x << " "; }""")
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>3.1 Merge Sort, Quick Sort, Heap Sort &amp; Linear Sorts (Counting, Radix, Bucket)</h2> {pbadge("IMP")}</div>
    {svg_merge_sort_tree()}
    {svg_sorting_quicksort()}
    <table>
      <tr><th>Sorting Algorithm</th><th>Best</th><th>Average</th><th>Worst</th><th>Space</th><th>Stable?</th><th>Key BPSC Exam Fact</th></tr>
      <tr><td><strong>Bubble Sort (Opt)</strong></td><td>O(n)</td><td>O(n^2)</td><td>O(n^2)</td><td>O(1)</td><td>Yes ✓</td><td>Swapped flag stops early</td></tr>
      <tr><td><strong>Selection Sort</strong></td><td>O(n^2)</td><td>O(n^2)</td><td>O(n^2)</td><td>O(1)</td><td><strong>No ✗</strong></td><td>Min writes `O(n)` swaps</td></tr>
      <tr><td><strong>Insertion Sort</strong></td><td><strong>O(n)</strong></td><td>O(n^2)</td><td>O(n^2)</td><td>O(1)</td><td>Yes ✓</td><td>Online &amp; nearly sorted fast</td></tr>
      <tr><td><strong>Merge Sort</strong></td><td>O(n log n)</td><td>O(n log n)</td><td><strong>O(n log n)</strong></td><td>O(n)</td><td><strong>Yes ✓</strong></td><td>Best for <strong>Linked Lists</strong> &amp; External Sort</td></tr>
      <tr><td><strong>Quick Sort</strong></td><td>O(n log n)</td><td>O(n log n)</td><td><strong>O(n^2)</strong></td><td>O(log n)</td><td><strong>No ✗</strong></td><td>Fastest in-practice cache; sorted pivot trap!</td></tr>
      <tr><td><strong>Heap Sort</strong></td><td>O(n log n)</td><td>O(n log n)</td><td><strong>O(n log n)</strong></td><td><strong>O(1)</strong></td><td><strong>No ✗</strong></td><td>Guaranteed O(n log n) + O(1) space!</td></tr>
      <tr><td><strong>Counting Sort</strong></td><td>O(n + k)</td><td>O(n + k)</td><td>O(n + k)</td><td>O(n + k)</td><td>Yes ✓</td><td>Small integer range `0..k` (Non-comparison)</td></tr>
      <tr><td><strong>Radix Sort</strong></td><td>O(d(n+b))</td><td>O(d(n+b))</td><td>O(d(n+b))</td><td>O(n + b)</td><td><strong>Yes ✓</strong></td><td>Digit-by-digit LSD using Counting Sort!</td></tr>
      <tr><td><strong>Bucket Sort</strong></td><td>O(n + k)</td><td>O(n + k)</td><td>O(n^2)</td><td>O(n)</td><td>Yes ✓</td><td>Uniformly distributed floats `[0, 1)`</td></tr>
    </table>
    {code_ms}
    <div class='io-box'><strong>Output:</strong> <code>3 9 27 38 43</code> (`L[i] <= R[j]` preserves relative order → Stability!).</div>
    <div class='trap-box'><strong>Comparison Sort Lower Bound Theorem:</strong> ANY comparison-based sorting algorithm MUST take at least <strong>Ω(n log n)</strong> comparisons in the worst case (`decision tree leaves >= n!`)! Linear `O(n)` sorts bypass comparisons using key digits/buckets.</div>
    <div class='mcq'><strong>Q1 <span class='tag-pyq'>[VERIFIED PYQ CONCEPT — TRE CS]</span>:</strong> What is the worst-case time complexity of Quick Sort?<br>
      A) `O(n log n)` &nbsp; B) `O(n^2)` &nbsp; C) `O(n)` &nbsp; D) `O(log n)`
      <div class='mcq-ans'>Ans: B) `O(n^2)` — Occurs on already-sorted / reverse-sorted input with end-pivot selection.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which sorting algorithm is BOTH `O(n log n)` worst-case AND `O(1)` auxiliary space?<br>
      A) Merge Sort &nbsp; B) Quick Sort &nbsp; C) Heap Sort &nbsp; D) Counting Sort
      <div class='mcq-ans'>Ans: C) Heap Sort (`Merge` needs `O(n)` array; `Quick` can degrade to `O(n^2)`).</div></div>
  </div>
  {REFS_ALGO}"""
    return render_dsa_pdf(body, os.path.join(OUT_ALGO, "03_Divide_Conquer_Heapsort_and_Linear_Sorts.pdf"),
                          MOD, "03. Merge, Quick, Heap, Counting, Radix & Bucket Sort",
                          "Covers Topics 13–19: D&C Sorts, Linear Non-Comparison Sorts & Master 9-Algorithm Comparison",
                          "04_Algorithms · Part 3/6", "al_03")


def make_04_paradigms():
    code_dp = highlight_cpp("""#include <iostream>
#include <vector>
using namespace std;
int knapsack01(int W, vector<int>& wt, vector<int>& val) {
    int n = wt.size();
    vector<int> dp(W + 1, 0);
    for (int i = 0; i < n; i++)
        for (int w = W; w >= wt[i]; w--)        // Reverse loop avoids reusing item i!
            dp[w] = max(dp[w], val[i] + dp[w - wt[i]]);
    return dp[W];
}
int main() {
    vector<int> wt = {1, 3, 4}, val = {15, 20, 30};
    cout << "Max 0/1 Knapsack (W=4) = " << knapsack01(4, wt, val) << "\\n";
    return 0;
}""")
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>4.1 Algorithm Design Paradigms: Recursion, D&amp;C, Greedy, DP, Backtracking &amp; B&amp;B</h2> {pbadge("IMP")}</div>
    <table>
      <tr><th>Paradigm</th><th>Core Working Principle</th><th>Classic Exam Algorithms</th></tr>
      <tr><td><strong>Recursion</strong></td><td>Function calls itself on smaller subproblem until Base Case</td><td>Factorial, Fibonacci (`O(2^n)` naive), Tower of Hanoi (`2^n - 1` moves)</td></tr>
      <tr><td><strong>Divide &amp; Conquer</strong></td><td>Split into <em>independent</em> subproblems → Solve → Combine</td><td>Binary Search, Merge Sort, Quick Sort, Strassen Matrix, Min-Max</td></tr>
      <tr><td><strong>Greedy</strong></td><td>Makes <strong>locally optimal choice</strong> at each step (`no undo!`)</td><td><strong>Fractional Knapsack</strong>, Huffman Coding, Prim/Kruskal MST, Dijkstra, Activity Sel</td></tr>
      <tr><td><strong>Dynamic Programming</strong></td><td><strong>Optimal Substructure + Overlapping Subproblems</strong> (Memoization / Tabulation!)</td><td><strong>0/1 Knapsack</strong>, LCS, Matrix Chain, Floyd-Warshall, OBST, Coin Change</td></tr>
      <tr><td><strong>Backtracking (DFS)</strong></td><td>Explores state-space DFS; prunes invalid branches immediately</td><td><strong>N-Queens (8-Queens)</strong>, Sudoku, Hamiltonian Cycle, Subset Sum, Graph Coloring</td></tr>
      <tr><td><strong>Branch &amp; Bound (BFS)</strong></td><td>Uses bounding cost function to prune non-optimal branches (Minimization)</td><td><strong>TSP</strong> exact solver, 0/1 Knapsack optimization, Assignment problem</td></tr>
    </table>
    {code_dp}
    <div class='io-box'><strong>Dry Run &amp; Output (`wt={{1,3,4}}, val={{15,20,30}}, W=4`):</strong> Pick item 0 (`15`) + item 1 (`20`) = `35` beats single item 2 (`30`)! Output: <code>Max 0/1 Knapsack (W=4) = 35</code>.</div>
    <div class='trap-box'><strong>IMP Exam Trap (Knapsack Split!):</strong> <strong>Fractional Knapsack</strong> is solved optimally by <strong>Greedy (`val/wt` ratio)</strong> in `O(n log n)`, whereas <strong>0/1 Knapsack</strong> CANNOT be solved by Greedy — requires <strong>Dynamic Programming (`O(n·W)`)</strong>!</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Minimum disk moves required to solve the Tower of Hanoi puzzle for `n = 5` disks?<br>
      A) 15 &nbsp; B) 31 &nbsp; C) 32 &nbsp; D) 63
      <div class='mcq-ans'>Ans: B) 31 — Exact recurrence `T(n) = 2T(n-1) + 1 = 2^n - 1 = 2^5 - 1 = 31` moves.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which two properties must hold for a problem to be efficiently solved by Dynamic Programming?<br>
      A) Randomization &amp; Greed &nbsp; B) Optimal Substructure &amp; Overlapping Subproblems &nbsp; C) Independent Subproblems only &nbsp; D) Sorted input
      <div class='mcq-ans'>Ans: B) Optimal Substructure + Overlapping Subproblems (cached via Memoization or Bottom-Up DP table).</div></div>
  </div>
  {REFS_ALGO}"""
    return render_dsa_pdf(body, os.path.join(OUT_ALGO, "04_Algorithm_Design_Paradigms.pdf"),
                          MOD, "04. Design Paradigms: D&C, Greedy, DP, Backtracking & B&B",
                          "Covers Topics 20–25: Recursion TOH 2^n-1, Knapsack Greedy vs DP, N-Queens Backtracking & Branch-Bound",
                          "04_Algorithms · Part 4/6", "al_04")


def make_05_graph_algos():
    code_dij = highlight_cpp("""#include <iostream>
#include <vector>
#include <queue>
using namespace std;
void dijkstra(int V, vector<vector<pair<int,int>>>& adj, int src) {
    vector<int> dist(V, 1e9); dist[src] = 0;
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<>> pq;
    pq.push({0, src});
    while (!pq.empty()) {
        auto [d, u] = pq.top(); pq.pop();
        if (d > dist[u]) continue;
        for (auto [v, w] : adj[u])
            if (dist[u] + w < dist[v]) { dist[v] = dist[u] + w; pq.push({dist[v], v}); }
    }
    for (int i = 0; i < V; i++) cout << "dist[" << i << "]=" << dist[i] << " ";
}
int main() {
    vector<vector<pair<int,int>>> adj(3);
    adj[0].push_back({1, 4}); adj[0].push_back({2, 1}); adj[2].push_back({1, 2});
    dijkstra(3, adj, 0); cout << "\\n";
    return 0;
}""")
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>5.1 Graph Traversals, Topological Sort, Shortest Paths &amp; MSTs</h2> {pbadge("IMP")}</div>
    <p><strong>Introduction:</strong> Graph algorithms power GPS navigation (Shortest Path), network cable wiring (MST), and build-system dependency ordering (Topological Sort on a <strong>DAG</strong> only!).</p>
    {svg_mst_shortest_path()}
    <table>
      <tr><th>Algorithm &amp; Paradigm</th><th>Target Problem &amp; Constraints</th><th>Time Complexity</th><th>Critical Exam Limitation</th></tr>
      <tr><td><strong>BFS / DFS</strong></td><td>Unweighted shortest path / Cycle &amp; Topology</td><td><code>O(V + E)</code></td><td>Topological sort requires <strong>DAG</strong> (acyclic!)</td></tr>
      <tr><td><strong>Dijkstra's (Greedy)</strong></td><td>Single-Source Shortest Path (SSSP)</td><td><code>O((V+E) log V)</code> heap</td><td><strong>FAILS on negative edge weights!</strong></td></tr>
      <tr><td><strong>Bellman-Ford (DP)</strong></td><td>Single-Source Shortest Path (`V-1` relaxations)</td><td><code>O(V · E)</code></td><td>Handles negative weights &amp; <strong>detects neg cycle</strong>!</td></tr>
      <tr><td><strong>Floyd-Warshall (DP)</strong></td><td><strong>All-Pairs Shortest Path</strong> (`k` via node)</td><td><code>O(V^3)</code> (`O(V^2)` space)</td><td>Supports negative weights (no neg cycle)</td></tr>
      <tr><td><strong>Kruskal's MST (Greedy)</strong></td><td>Sort edges ascending + <strong>Disjoint Set (Union-Find)</strong></td><td><code>O(E log E)</code></td><td>Best for <strong>Sparse graphs</strong>; Spanning tree has `V-1` edges!</td></tr>
      <tr><td><strong>Prim's MST (Greedy)</strong></td><td>Grow connected tree from start vertex via Min-Heap</td><td><code>O(E log V)</code></td><td>Best for <strong>Dense graphs</strong></td></tr>
    </table>
    {code_dij}
    <div class='io-box'><strong>Trace &amp; Output:</strong> `0->1` direct costs `4`, via `0->2->1` relaxes to `1 + 2 = 3`! Output: <code>dist[0]=0 dist[1]=3 dist[2]=1</code>.</div>
    <div class='mcq'><strong>Q1 <span class='tag-pyq'>[VERIFIED PYQ CONCEPT — UTpaper / TRE CS]</span>:</strong> A Minimum Spanning Tree of a connected weighted graph with `V` vertices ALWAYS contains how many edges?<br>
      A) `V` &nbsp; B) `V - 1` &nbsp; C) `V + 1` &nbsp; D) `V(V - 1)/2`
      <div class='mcq-ans'>Ans: B) `V - 1` — Any tree on `V` vertices is minimally connected and acyclic with exactly `V - 1` edges.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which shortest-path algorithm uses Dynamic Programming to find shortest paths between ALL pairs of vertices in `O(V^3)`?<br>
      A) Dijkstra &nbsp; B) Prim &nbsp; C) Floyd-Warshall &nbsp; D) Kruskal
      <div class='mcq-ans'>Ans: C) Floyd-Warshall runs triple nested loops `(k, i, j)` over intermediate vertices `k`.</div></div>
  </div>
  {REFS_ALGO}"""
    return render_dsa_pdf(body, os.path.join(OUT_ALGO, "05_Graph_Algorithms_Shortest_Path_and_MST.pdf"),
                          MOD, "05. Graph Algorithms: BFS/DFS, Topo, Shortest Paths & MST",
                          "Covers Topics 26–35: Topological DAG, Dijkstra vs Bellman-Ford vs Floyd-Warshall, Kruskal DSU & Prim MST",
                          "04_Algorithms · Part 5/6", "al_05")


def make_06_p_np():
    body = f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>6.1 Tractability: P, NP, NP-Hard &amp; NP-Complete Classes</h2> {pbadge("MEDIUM")}</div>
    <div class='def-box'><strong>Definition:</strong> Complexity theory classifies decision problems (Yes/No) by how fast a deterministic or non-deterministic Turing Machine solves or verifies them in polynomial time `O(n^k)`.</div>
    {svg_p_np_venn()}
    <table>
      <tr><th>Class</th><th>Formal Definition (Deterministic vs Verification)</th><th>Verified Benchmark Problems</th></tr>
      <tr><td><strong>P</strong> (Polynomial)</td><td><strong>Solvable</strong> in polynomial time by a Deterministic TM (`efficient!`)</td><td>Sorting, Binary Search, BFS, Dijkstra, MST, 2-SAT</td></tr>
      <tr><td><strong>NP</strong> (Nondet Poly)</td><td><strong>Verifiable</strong> in polynomial time given a certificate (`P ⊆ NP`!)</td><td>All of `P`, plus Factorization, Graph Isomorphism</td></tr>
      <tr><td><strong>NP-Hard</strong></td><td>At least as hard as EVERY problem in NP (`L <=_p H`). <em>May NOT be in NP!</em></td><td><strong>Halting Problem</strong> (Undecidable!), TSP Optimization</td></tr>
      <tr><td><strong>NP-Complete (NPC)</strong></td><td>Inside <strong>BOTH `NP` AND `NP-Hard`</strong> (Cook-Levin Theorem: 1st NPC = SAT!)</td><td><strong>SAT, 3-SAT, Clique, Vertex Cover, Hamiltonian Cycle, 0/1 Knapsack decision</strong></td></tr>
    </table>
    <div class='tip-box'><strong>Critical Reduction Rule:</strong> To prove a new problem `X` is NP-Complete: (1) Prove `X ∈ NP`, AND (2) Reduce a known NP-Complete problem `Y` to `X` in polynomial time (`Y <=_p X`, meaning `X` is at least as hard as `Y`!). If ANY single NPC problem is solved in P, then <strong>P = NP</strong>!</div>
    <div class='mcq'><strong>Q1 <span class='tag-prac'>[PRACTICE]</span>:</strong> Which problem was proven to be the VERY FIRST NP-Complete problem by the Cook-Levin Theorem (1971)?<br>
      A) Halting Problem &nbsp; B) Boolean Satisfiability (SAT) &nbsp; C) Binary Search &nbsp; D) Shortest Path
      <div class='mcq-ans'>Ans: B) Boolean Satisfiability (SAT) — All NP problems reduce in polynomial time to SAT.</div></div>
    <div class='mcq'><strong>Q2 <span class='tag-prac'>[PRACTICE]</span>:</strong> Why is the Halting Problem classified as NP-Hard but NOT NP-Complete?<br>
      A) It runs in `O(1)` &nbsp; B) It is undecidable, hence NOT inside NP! &nbsp; C) It is in P &nbsp; D) It uses a Queue
      <div class='mcq-ans'>Ans: B) Being undecidable, solutions cannot even be verified in finite polynomial time, so it lies outside NP.</div></div>
  </div>
  {REFS_ALGO}"""
    return render_dsa_pdf(body, os.path.join(OUT_ALGO, "06_Complexity_Classes_P_NP_and_NPComplete.pdf"),
                          MOD, "06. Complexity Classes: P, NP, NP-Hard & NP-Complete",
                          "Covers Topics 36–37: Polynomial Verification, Cook-Levin Reductions, Halting Problem vs 3-SAT/Clique/TSP",
                          "04_Algorithms · Part 6/6", "al_06")


def main():
    builders = [make_01_algo_foundations, make_02_search_basic_sort, make_03_adv_linear_sorts,
                make_04_paradigms, make_05_graph_algos, make_06_p_np]
    for fn in builders:
        pages = fn()
        print(f"Algo PDF -> {fn.__name__}: {pages} pages")


if __name__ == "__main__":
    main()
