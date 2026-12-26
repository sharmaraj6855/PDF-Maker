"""
Builds Subject folders 5-10 under f:\\PDF Maker\\BPSC TRE 4.0\\:
5. Data_Structures_and_Algorithms
6. Data_Handling_using_Pandas
7. Database_Management_System
8. Computer_Networks
9. Software_Engineering
10. Web_Technologies
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from bpsc_tre4_engine import build_cheat_pdf, build_marks_analysis_pdf

BASE_OUT = r"f:\PDF Maker\BPSC TRE 4.0"


def main():
    # =========================================================================
    # 5. Data_Structures_and_Algorithms (STET Unit 3 + Unit 4 Merged)
    # =========================================================================
    s5 = "Data_Structures_and_Algorithms"
    d5 = os.path.join(BASE_OUT, "2.Data_Structures_and_Algorithms")
    build_marks_analysis_pdf(
        os.path.join(d5, "DSA_Notes.pdf"), s5,
        "Data Structures & Algorithms",
        "Scope: Asymptotics & Recurrences, Arrays/Sparse Matrix, Stacks/Queues/Linked Lists, Trees (BST/AVL/B-Tree/Huffman), Graphs, Hashing, Sorting & Design Paradigms",
        (10, 11, 11, 11),
        "#2 Highest-weightage subject (10–11 Qs = ~13.8% of TRE Part III; ~12 Marks combined across STET Units 3 & 4)! Tests Infix-to-Postfix conversion, Array Row/Col-Major address math, Sorting time/space comparisons, BST Inorder/Preorder construction, AVL rotations, Hashing, Graph BFS/DFS & Recurrences.",
        [
            ("Trees: Binary, BST, AVL, Heap & Huffman", 3, 3, 3, 3, "High", "Inorder/Preorder/Postorder, BST rules, AVL rotations, Heapify, B-Tree order"),
            ("Stacks, Queues, Linked Lists & Arrays", 2, 3, 3, 3, "High", "Row/Col Major 2D address, Sparse Matrix, Postfix eval, Circular Queue, SLL/DLL"),
            ("Sorting, Searching & Hashing", 2, 2, 2, 2, "High", "Merge/Quick/Heap/Insertion/Counting Sort, Binary Search, Chaining/Probing"),
            ("Asymptotics, Recurrences & Complexity", 2, 2, 2, 2, "High", "Big-O/Omega/Theta, Master Theorem, Space-Time tradeoff, NP-Hard vs NP-Complete"),
            ("Graphs, Shortest Path & Paradigms", 1, 1, 1, 1, "Medium", "BFS/DFS, Prim/Kruskal MST, Floyd-Warshall, Divide & Conquer, Backtracking 8-Queens"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "7 Qs — Stack LIFO / Queue FIFO, Binary Search O(log n), Bubble/Selection sort complexity, and BST Inorder sorted output."),
            ("TRE 2.0 (Dec 2023)", "7 Qs — Row-Major 2D array address formula, Postfix evaluation using stack, QuickSort worst-case O(n^2) vs MergeSort O(n log n)."),
            ("TRE 3.0 & STET", "8 Qs (TRE) / ~12 Qs (STET) — AVL tree Balance Factor (-1,0,+1), Recurrence `T(n)=2T(n/2)+n`, BFS Queue vs DFS Stack, Kruskal/Prim greedy MST!"),
        ],
        [
            "<strong>Tree Traversal Reconstruction:</strong> A unique Binary Tree requires <strong>Inorder + Preorder</strong> OR <strong>Inorder + Postorder</strong> (Preorder + Postorder alone is ambiguous!).",
            "<strong>AVL Tree Rule:</strong> Height of <code>n</code>-node AVL tree is strictly <code>O(log n)</code>; Balance Factor = <code>Height(L) - Height(R) in {-1, 0, +1}</code>.",
            "<strong>NP Classes:</strong> <code>P subseteq NP</code>; <strong>NP-Complete</strong> = in NP AND NP-Hard (e.g., 3-SAT, TSP decision, Hamiltonian Cycle). Halting Problem is undecidable (NP-Hard, NOT in NP).",
        ],
        [
            "Memorize Sorting Table cold (Best/Avg/Worst/Space/Stability) — 1–2 guaranteed Qs every cycle!",
            "Verify 2D Array Address formula by testing index `[0][0]` cleanly (Base + w × ((i - lr)×cols + (j - lc))).",
            "Know Graph Data Structures: Adjacency Matrix uses <code>O(V^2)</code> space (dense); Adjacency List uses <code>O(V + E)</code> (sparse).",
        ],
    )
    c5_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Arrays, Stacks, Queues &amp; Linked Lists</h2>
        <ul class="pts">
          <li><strong>Row-Major Address:</strong> <code>Addr(A[i][j]) = B + w × [(i - Lr)·N + (j - Lc)]</code> (N = columns).</li>
          <li><strong>Column-Major Address:</strong> <code>Addr(A[i][j]) = B + w × [(j - Lc)·M + (i - Lr)]</code> (M = rows).</li>
          <li><strong>Sparse Matrix:</strong> Majority elements zero; stored as 3-Tuple <code>(Row, Col, Val)</code> or Linked List.</li>
          <li><strong>Stack (LIFO):</strong> Recursion/Call stack, Function calls, Infix→Postfix/Prefix, Valid parentheses. Overflow when <code>top == n-1</code>.</li>
          <li><strong>Queue (FIFO):</strong> <strong>Circular Queue</strong> full when <code>(rear + 1) % N == front</code> (fixes wasted space!). <strong>Priority Queue</strong> uses <strong>Binary Heap</strong> (`O(log n)` insert/del)!</li>
          <li><strong>Linked List:</strong> O(1) insert/delete at head; O(n) random access (unlike Array O(1)!). Doubly LL has <code>prev</code> + <code>next</code> pointers.</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. Trees, Graphs &amp; Hashing</h2>
        <ul class="pts">
          <li><strong>Binary Tree Identities:</strong> Max nodes at level <code>k</code> (0-root) = <code>2^k</code> | Max in height <code>h</code> = <code>2^(h+1)-1</code> | <strong>Catalan trees</strong> with <code>n</code> nodes = <code>C(2n,n)/(n+1)</code>.</li>
          <li><strong>Traversals:</strong> <strong>Inorder (LNR)</strong> gives <strong>Sorted Ascending</strong> on BST! <strong>Preorder (NLR)</strong> clones tree; <strong>Postorder (LRN)</strong> deletes tree/evaluates expression!</li>
          <li><strong>AVL / B-Tree / Huffman:</strong> AVL self-balances via LL/RR/LR/RL rotations. B-Tree minimizes disk I/O (DB indexing). Huffman coding = greedy optimal prefix codes!</li>
          <li><strong>Graph Traversals:</strong> <strong>BFS (Queue)</strong> finds shortest path in unweighted graphs; <strong>DFS (Stack/Rec)</strong> detects cycles &amp; Topological Sort!</li>
          <li><strong>Hashing Collisions:</strong> Separate Chaining vs Open Addressing (Linear Probing → primary clustering, Quadratic, Double Hashing). Ideal load factor &lt; 0.75.</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Sorting &amp; Searching Complexity Matrix</h2>
        <table class="cheat-tbl">
          <tr><th>Algorithm</th><th>Best</th><th>Average</th><th>Worst</th><th>Space / Stable</th></tr>
          <tr><td><strong>Insertion Sort</strong></td><td>O(n)</td><td>O(n^2)</td><td>O(n^2)</td><td>O(1) / Stable ✓</td></tr>
          <tr><td><strong>Bubble / Selection</strong></td><td>O(n) / O(n^2)</td><td>O(n^2)</td><td>O(n^2)</td><td>O(1) / Bub ✓, Sel ✗</td></tr>
          <tr><td><strong>Merge Sort</strong></td><td>O(n log n)</td><td>O(n log n)</td><td>O(n log n)</td><td>O(n) / Stable ✓</td></tr>
          <tr><td><strong>Quick Sort</strong></td><td>O(n log n)</td><td>O(n log n)</td><td>O(n^2) sorted</td><td>O(log n) / Unstable ✗</td></tr>
          <tr><td><strong>Heap Sort</strong></td><td>O(n log n)</td><td>O(n log n)</td><td>O(n log n)</td><td>O(1) / Unstable ✗</td></tr>
          <tr><td><strong>Counting / Bucket</strong></td><td>O(n + k)</td><td>O(n + k)</td><td>O(n + k) / O(n^2)</td><td>Non-comparison / ✓</td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>4. Asymptotics &amp; Algorithm Design Paradigms</h2>
        <ul class="pts">
          <li><strong>Notations:</strong> <strong>Big-O</strong> (Upper bound worst), <strong>Omega Ω</strong> (Lower bound best), <strong>Theta Θ</strong> (Tight bound). Order: <code>1 &lt; log log n &lt; log n &lt; sqrt(n) &lt; n &lt; n log n &lt; n^2 &lt; 2^n &lt; n!</code>.</li>
          <li><strong>Master Theorem (<code>T(n)=aT(n/b)+n^d</code>):</strong> Compare <code>log_b(a)</code> vs <code>d</code>: Binary Search = <code>O(log n)</code> | MergeSort = <code>O(n log n)</code>.</li>
          <li><strong>Divide &amp; Conquer:</strong> Binary Search, Merge Sort, Quick Sort, Strassen Matrix, Min-Max.</li>
          <li><strong>Dynamic Programming:</strong> Optimal Substructure + Overlapping Subproblems (Floyd-Warshall <code>O(V^3)</code> all-pair, OBST, Multistage Graphs, 0/1 Knapsack).</li>
          <li><strong>Greedy &amp; Backtracking:</strong> Greedy = Prim/Kruskal MST, Dijkstra, Huffman. Backtracking = 8-Queens, Hamiltonian Cycle (DFS pruning).</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d5, "DSA_Cheat.pdf"), s5,
        "Data Structures & Algorithms",
        "Cheat Sheet: Array Indexing, Postfix, Sorting Complexity, BST/AVL, Hashing, Graphs & Asymptotics",
        c5_html,
        [
            ("Postfix of infix expression A + B * C - D?", "A B C * + D - (* higher than +,-; +,- left-associative)"),
            ("Which sort takes O(n) on already-sorted input?", "Insertion Sort (or Bubble Sort with swapped-flag check)!"),
            ("Data structures used by BFS vs DFS?", "BFS = Queue (FIFO); DFS = Stack / Recursion (LIFO)!"),
            ("Minimum comparisons in Binary Search on 1024 items?", "log2(1024) + 1 = 11 comparisons worst case!"),
            ("Which all-pair shortest path algorithm uses Dynamic Programming?", "Floyd-Warshall Algorithm — O(V^3) time!"),
        ],
    )

    # =========================================================================
    # 6. Data_Handling_using_Pandas
    # =========================================================================
    s6 = "Data_Handling_using_Pandas"
    d6 = os.path.join(BASE_OUT, "10.Data_Handling_using_Pandas")
    build_marks_analysis_pdf(
        os.path.join(d6, "Pandas_Notes.pdf"), s6,
        "Data Handling using Pandas & Matplotlib",
        "Scope: Series, DataFrame, loc vs iloc, Boolean Indexing, Missing NaN Alignment, CSV Read/Write & Matplotlib Line/Bar/Histogram Plots",
        (3, 4, 4, 4),
        "Rising NCERT Class 12 IP unit (3 → 4 Qs = ~5% of TRE Part III; ~3M in STET)! Questions specifically target `loc` (inclusive end) vs `iloc` (exclusive end), `NaN` float coercion in mismatched Series math, `df.shape` vs `df.size`, and `plt.hist()` vs `plt.bar()`.",
        [
            ("DataFrame Creation, Attributes & Indexing", 1, 2, 2, 2, "High", "loc vs iloc slicing, head()/tail(), shape/size/ndim/columns/T, del vs drop"),
            ("Pandas Series Creation & Alignment Math", 1, 1, 1, 1, "High", "Scalar broadcast, dict keys, s1+s2 index matching -> NaN float64"),
            ("CSV Import/Export, Boolean Masks & Plots", 1, 1, 1, 1, "Medium", "read_csv/to_csv(index=False), & | ~ masks, plot/bar/hist(bins=)"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "3 Qs — Series index alignment producing `NaN`, basic `df.head()` default (5 rows)."),
            ("TRE 2.0 (Dec 2023)", "4 Qs — `df.loc['a':'c']` (includes `'c'`) vs `df.iloc[0:2]` (excludes 2), `read_csv` parameters."),
            ("TRE 3.0 & STET", "5 Qs (TRE) / ~3 Qs (STET) — Multi-condition Boolean masking (`&` not `and`!), `df.drop(axis=1)`, `plt.hist()` frequency bins!"),
        ],
        [
            "<strong><code>loc</code> vs <code>iloc</code> Golden Rule:</strong> Label slicing <code>df.loc['a':'c']</code> <strong>INCLUDES</strong> `'c'`; Positional slicing <code>df.iloc[0:3]</code> <strong>EXCLUDES</strong> `3`!",
            "<strong>Boolean Operator Trap:</strong> Pandas element-wise Boolean logic requires <code>&amp;</code>, <code>|</code>, <code>~</code> with parentheses — Python `and`/`or` raises `ValueError`!",
            "<strong><code>NaN</code> Type Rule:</strong> Adding two integer Series with unmatched labels turns the result into <code>float64</code> because `NaN` is IEEE-754 float!",
        ],
        [
            "Verify `axis=0` (Rows, default in `drop()`) vs `axis=1` (Columns) cleanly.",
            "Remember `df.count()` skips `NaN` values, whereas `len(df)` counts all rows!",
            "Know Matplotlib calls: `plot` (line), `bar`/`barh` (categorical), `hist` (frequency distribution).",
        ],
    )
    c6_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Pandas Series (1D Labeled Array)</h2>
        <ul class="pts">
          <li><strong>Properties:</strong> 1D, homogeneous dtype, <strong>value-mutable</strong>, <strong>size-immutable</strong>.</li>
          <li><strong>Creation:</strong><br>
            • From Scalar: <code>pd.Series(5, index=['a','b'])</code> → broadcasts <code>5</code> to all!<br>
            • From Dict: Keys become index automatically (<code>s = pd.Series({'x':10,'y':20})</code>).<br>
            • From ndarray: <code>pd.Series(np.array([10,20]), index=[1,2])</code>.</li>
          <li><strong>Key Attributes:</strong> <code>.index</code>, <code>.values</code>, <code>.dtype</code>, <code>.shape</code>, <code>.size</code>, <code>.nbytes</code>, <code>.hasnans</code>, <code>.empty</code>.</li>
          <li><strong>Alignment Math:</strong> <code>s1 + s2</code> matches index labels; non-overlapping labels yield <strong><code>NaN</code></strong> (float)!</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. DataFrame Structure &amp; Crucial <code>loc</code> vs <code>iloc</code></h2>
        <ul class="pts">
          <li><strong>Properties:</strong> 2D tabular, heterogeneous column dtypes, <strong>size &amp; value mutable</strong>.</li>
          <li><strong>Head / Tail Defaults:</strong> <code>df.head()</code> shows first <strong>5</strong> rows; <code>df.tail(n)</code> shows last <code>n</code> rows.</li>
        </ul>
        <table class="cheat-tbl">
          <tr><th>Feature</th><th><code>df.loc[row, col]</code> (Label)</th><th><code>df.iloc[row, col]</code> (Pos)</th></tr>
          <tr><td>Selector Type</td><td>Explicit Index Labels</td><td>0-based Integer Indices</td></tr>
          <tr><td><strong>Slice Stop End</strong></td><td><strong>INCLUSIVE (`'a':'c'` incl `'c'`)</strong></td><td><strong>EXCLUSIVE (`0:3` → `0, 1, 2`)</strong></td></tr>
          <tr><td>Boolean Mask</td><td>Allowed (`df.loc[df['Age']&gt;18]`)</td><td>Bool ndarray (`.values`) only</td></tr>
        </table>
        <div class="trap-box"><strong>Boolean Indexing Rule:</strong> Wrap every condition: <code>df[(df['Marks'] &gt;= 80) &amp; (df['Dept'] == 'CS')]</code>!</div>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Row/Column CRUD &amp; CSV Import/Export</h2>
        <ul class="pts">
          <li><strong>Add Column:</strong> <code>df['Total'] = df['M1'] + df['M2']</code> (assign new col key).</li>
          <li><strong>Delete Row/Col:</strong> <code>df.drop('row_lbl', axis=0)</code> | <code>df.drop(['col'], axis=1)</code> or <code>del df['col']</code> (mutates inplace!).</li>
          <li><strong>Rename:</strong> <code>df.rename(columns={'Old': 'New'}, inplace=True)</code>.</li>
          <li><strong>CSV Import:</strong> <code>pd.read_csv("f.csv", sep=",", skiprows=1, header=0, names=[...])</code>.</li>
          <li><strong>CSV Export:</strong> <code>df.to_csv("out.csv", index=False)</code> (suppresses extra 0,1,2 index column!).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. Matplotlib Visualization Essentials</h2>
        <table class="cheat-tbl">
          <tr><th>Plot Type &amp; Call</th><th>Best Used For</th><th>Must-Know Options</th></tr>
          <tr><td><code>plt.plot(x, y, marker='o')</code></td><td>Time trends &amp; curves</td><td><code>linestyle='--'</code>, <code>linewidth=2</code></td></tr>
          <tr><td><code>plt.bar(cats, vals)</code></td><td>Categorical bars (`barh` horiz)</td><td><code>width=0.5</code>, <code>color=['r','b']</code></td></tr>
          <tr><td><code>plt.hist(data, bins=10)</code></td><td>Continuous frequency dist</td><td><code>bins</code> count, <code>edgecolor='k'</code></td></tr>
        </table>
        <pre class="code">import matplotlib.pyplot as plt
plt.plot([1,2,3], [10,25,18], label="Sales")
plt.title("Monthly Trend"); plt.xlabel("Month")
plt.ylabel("Units"); plt.legend(); plt.grid(True)
plt.savefig("chart.png"); plt.show()</pre>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d6, "Pandas_Cheat.pdf"), s6,
        "Data Handling using Pandas & Matplotlib",
        "Cheat Sheet: Series Alignment, loc vs iloc, Boolean Masking, CSV Options & Plot Customization",
        c6_html,
        [
            ("df.loc[1:3] vs df.iloc[1:3] row count?", "loc[1:3] returns 3 rows (1,2,3); iloc[1:3] returns 2 rows (1,2)!"),
            ("Default value of axis in df.drop()?", "axis=0 (rows); must set axis=1 or columns=[...] for columns!"),
            ("Difference between df.shape and df.size?", "shape = (rows, cols) tuple; size = rows × cols total cells!"),
            ("How to save CSV without Pandas row index 0,1,2?", "df.to_csv('file.csv', index=False)"),
            ("Which function draws a frequency distribution histogram?", "plt.hist(data, bins=...)"),
        ],
    )

    # =========================================================================
    # 7. Database_Management_System (TRE DBMS/SQL + STET Unit 6 Merged)
    # =========================================================================
    s7 = "Database_Management_System"
    d7 = os.path.join(BASE_OUT, "5.Database_Management_System")
    build_marks_analysis_pdf(
        os.path.join(d7, "DBMS_Notes.pdf"), s7,
        "Database Management System & SQL",
        "Scope: 3-Level Arch, ER Model, Keys/Degree/Cardinality, Normalization (1NF–BCNF) & Codd, ACID & 2PC Concurrency (Paired with 6.SQL = 11 Qs Total!)",
        (6, 5, 6, 6),
        "Core DBMS Theory & Design block (5–6 Qs/year + 5–6 Qs in `6.SQL` = **11 Qs / ~13.8% combined** in TRE Part III; 10M total in STET Unit 6)! Focuses on ER-to-Table mapping, Candidate/Foreign Keys, Degree/Cardinality, 2NF vs 3NF vs BCNF Functional Dependencies, ACID & Two-Phase Locking.",
        [
            ("Normalization (1NF–BCNF) & Codd's Rules", 2, 2, 2, 2, "High", "FD Closure, Partial/Transitive Dep, BCNF (LHS Superkey), Lossless Join"),
            ("ER Model, Keys, Degree/Cardinality & Arch", 2, 2, 2, 2, "High", "3-Level ANSI-SPARC, Physical/Logical Data Independence, Super/Candidate/PK/FK"),
            ("Transactions, ACID, Concurrency & 2PL/2PC", 2, 1, 2, 2, "High", "Conflict Serializability, 2PL Growing/Shrinking, 2-Phase Commit, Timestamp"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "10 Qs — Relational Keys, Degree & Cardinality, DDL vs DML, and basic Joins."),
            ("TRE 2.0 (Dec 2023)", "9 Qs — `HAVING` vs `WHERE`, Normalization normal form identification (2NF vs 3NF vs BCNF), and Cartesian Product rows."),
            ("TRE 3.0 & STET", "9 Qs (TRE) / ~10 Qs (STET) — MySQL 1-indexed `SUBSTR`/`INSTR`, `COUNT(*)` NULL handling, Conflict Serializability, and 2-Phase Locking!"),
        ],
        [
            "<strong>Normalization Key:</strong> <strong>2NF</strong> removes Partial Dependency (Non-prime ← Proper subset of Candidate Key); <strong>3NF</strong> removes Transitive Dependency; <strong>BCNF</strong> requires EVERY nontrivial FD <code>X→Y</code> to have <code>X</code> as a Superkey!",
            "<strong>SQL <code>NULL</code> &amp; 1-Indexed Traps:</strong> `COUNT(*)` includes NULLs, `COUNT(col)` ignores NULLs; `MID()/SUBSTR()/INSTR()` start at index <strong>1</strong>!",
            "<strong>ACID &amp; 2PL:</strong> <strong>2-Phase Locking (2PL)</strong> (Growing phase + Shrinking phase) guarantees <strong>Conflict Serializability</strong> (strict 2PL avoids cascading rollbacks).",
        ],
        [
            "Practice Degree &amp; Cardinality math on 2-table Joins (Natural Join merges duplicate equality columns!).",
            "Know exact SQL execution order: <code>FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY</code>.",
            "Remember <code>con.commit()</code> is mandatory after INSERT/UPDATE/DELETE in `mysql.connector`!",
        ],
    )
    c7_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. 3-Level Arch, ER Model, Keys &amp; Joins</h2>
        <ul class="pts">
          <li><strong>ANSI-SPARC 3 Levels:</strong> External (User Views) ↔ Conceptual (Logical Schema) ↔ Internal (Physical storage). <strong>Logical Data Indep:</strong> Change conceptual without touching views; <strong>Physical:</strong> Change storage without touching conceptual!</li>
          <li><strong>Relational Metrics:</strong> <strong>Degree</strong> = Columns (Attributes); <strong>Cardinality</strong> = Rows (Tuples). <strong>ER Mapping:</strong> M:N relationship requires a separate junction table (both PKs as composite PK!).</li>
          <li><strong>Keys:</strong> <strong>Super Key</strong> → unique row id. <strong>Candidate</strong> → minimal Super Key. <strong>Primary</strong> → chosen Candidate + NOT NULL (1/table). <strong>Foreign Key</strong> → refs PK (enforces Referential Integrity; CAN be NULL/dup).</li>
          <li><strong>Join Math (R: m×c1, S: n×c2):</strong> Cartesian Product = <code>m×n</code> rows, <code>c1+c2</code> cols; Natural Join eliminates 1 duplicate join col!</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. Normalization (Codd) &amp; ACID Concurrency</h2>
        <ul class="pts">
          <li><strong>1NF:</strong> Atomic values only (no multivalued/nested attributes).</li>
          <li><strong>2NF:</strong> In 1NF + No <strong>Partial Dependency</strong> (composite key needed!).</li>
          <li><strong>3NF:</strong> In 2NF + No <strong>Transitive Dependency</strong> (Non-prime → Non-prime). Always preserves dependencies &amp; lossless!</li>
          <li><strong>BCNF:</strong> For every FD <code>X→Y</code>, <code>X</code> MUST be a <strong>Superkey</strong> (strictest FD form; may lose dep preservation).</li>
          <li><strong>ACID Properties:</strong> <strong>Atomicity</strong> (Log/Rollback), <strong>Consistency</strong> (DB Constraints), <strong>Isolation</strong> (Concurrency Locking/2PL/Timestamp), <strong>Durability</strong> (Stable disk log).</li>
          <li><strong>2-Phase Commit (2PC):</strong> Coordinator Phase-1 (Prepare/Vote) + Phase-2 (Commit/Abort) for distributed atomicity!</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. SQL Commands, Functions (1-Indexed!) &amp; NULL</h2>
        <ul class="pts">
          <li><strong>DDL (Auto-commit):</strong> <code>CREATE, ALTER, DROP, TRUNCATE</code> | <strong>DML:</strong> <code>INSERT, UPDATE, DELETE</code> | <strong>TCL:</strong> <code>COMMIT, ROLLBACK</code>.</li>
          <li><strong><code>WHERE</code> vs <code>HAVING</code>:</strong> <code>WHERE</code> filters rows BEFORE <code>GROUP BY</code> (no aggs); <code>HAVING</code> filters groups AFTER <code>GROUP BY</code>.</li>
          <li><strong><code>NULL</code> &amp; LIKE:</strong> Use <code>IS NULL</code> (never <code>= NULL</code>!). <code>%</code> = 0+ chars, <code>_</code> = 1 char.</li>
        </ul>
        <table class="cheat-tbl">
          <tr><th>Category</th><th>MySQL Function &amp; Output Examples</th></tr>
          <tr><td><strong>Math</strong></td><td><code>POWER(2,3)→8</code> | <code>ROUND(156, -1)→160</code> | <code>MOD(17,5)→2</code></td></tr>
          <tr><td><strong>Text</strong></td><td><code>SUBSTR('PYTHON',3,2)→'TH'</code> | <code>INSTR('PROGRAM','OG')→3</code> | <code>TRIM(' x ')→'x'</code></td></tr>
          <tr><td><strong>Date / Agg</strong></td><td><code>MONTHNAME('2024-07-19')→'July'</code> | <code>COUNT(*)</code> counts NULLs, <code>COUNT(col)</code> skips!</td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>4. Python–SQL Interface (<code>mysql.connector</code>)</h2>
        <pre class="code">import mysql.connector as mc
con = mc.connect(host="localhost", user="root",
                 passwd="pw", database="school")
cur = con.cursor()
cur.execute("SELECT name FROM stu WHERE marks &gt;= %s", (80,))
row1 = cur.fetchone()       # 1 tuple or None
rest = cur.fetchall()       # list of all remaining tuples
print("Count:", cur.rowcount)
cur.execute("INSERT INTO stu VALUES (105, 'Asha', 91)")
con.commit()                # REQUIRED for DML writes!
con.close()</pre>
        <div class="callout"><strong>TRICK:</strong> <code>DELETE</code> removes rows (DML, rollbackable); <code>TRUNCATE</code> wipes table fast (DDL, resets auto_inc); <code>DROP</code> deletes schema!</div>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d7, "DBMS_Cheat.pdf"), s7,
        "Database Management System & SQL",
        "Cheat Sheet: 3-Level Arch, ER, Normalization (1NF–BCNF), ACID/2PL, SQL Functions & Python Connector",
        c7_html,
        [
            ("Column marks = [10, NULL, 20, NULL]: COUNT(*) vs COUNT(marks)?", "COUNT(*) = 4 | COUNT(marks) = 2 | AVG(marks) = 30/2 = 15!"),
            ("Highest normal form always guaranteeing dependency preservation?", "3NF (BCNF guarantees lossless join but NOT always dependency preservation!)"),
            ("Output of INSTR('INFORMATICS', 'MAT')?", "6 (MySQL string positions ALWAYS start at 1!)"),
            ("Which locking protocol ensures Conflict Serializability?", "Two-Phase Locking (2PL — Growing then Shrinking phase)!"),
            ("SQL clause execution sequence?", "FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY"),
        ],
    )

    # =========================================================================
    # 8. Computer_Networks (TRE CN + STET Unit 7 Merged)
    # =========================================================================
    s8 = "Computer_Networks"
    d8 = os.path.join(BASE_OUT, "4.Computer_Networks")
    build_marks_analysis_pdf(
        os.path.join(d8, "CN_Notes.pdf"), s8,
        "Computer Networks & Web Services",
        "Scope: ARPANET, Switching, Guided/Unguided Media, Topologies, Devices, OSI/TCP-IP, Error/Flow Control, IPv4 Subnetting, Ports/Protocols, HTML/XML & DNS",
        (7, 7, 7, 7),
        "Consistent #4 Tier-1 pillar (~7 Qs = ~8.8% of TRE Part III; ~10 Marks in STET Unit 7)! Combines Network Hardware/Topologies/Ports with PG-depth concepts: OSI 7-Layer mapping, Stop-and-Wait / Go-Back-N Sliding Window, CRC/Checksum error control, Classful/CIDR Subnetting, MAC CSMA/CD vs CSMA/CA, and TCP vs UDP.",
        [
            ("OSI / TCP-IP Layers, Ports & Protocols", 2, 2, 2, 2, "High", "HTTP/80, HTTPS/443, FTP/20-21, SMTP/25, POP3/110, Telnet/23, SNMP/161, TCP vs UDP"),
            ("IPv4, Subnetting, Classless CIDR & ARP", 2, 2, 2, 2, "High", "Class A/B/C/D/E, Private IPs, Subnet Mask/Broadcast addr, IPv4 32 vs IPv6 128"),
            ("Data Link Control, MAC & Devices", 2, 2, 2, 2, "High", "Hub (L1), Switch (L2 MAC), Router (L3 IP), Gateway (L7), CSMA/CD, Stop-Wait/GBN"),
            ("Topologies, Media, Switching & Web", 1, 1, 1, 1, "Medium", "Mesh n(n-1)/2, Circuit vs Packet, Optical Fiber TIR, HTML vs XML, DNS/Cookies"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "10 Qs — Network types (PAN/LAN/MAN/WAN), Mesh cables, Hub vs Switch vs Router, and SMTP vs POP3."),
            ("TRE 2.0 (Dec 2023)", "8 Qs — Exact port numbers, Optical Fiber TIR physics, RJ45 8-pin jack, and Classful IPv4 ranges."),
            ("TRE 3.0 & STET", "8 Qs (TRE) / ~10 Qs (STET) — Sliding Window max frame/seq math, CIDR usable host count (`2^h - 2`), ARP (IP→MAC) vs RARP, and TCP 3-way handshake!"),
        ],
        [
            "<strong>Usable Hosts in Subnet:</strong> With <code>h</code> host bits, total IPs = <code>2^h</code>, usable host IPs = <code>2^h - 2</code> (subtract Network ID &amp; Broadcast IP)!",
            "<strong>CSMA/CD vs CSMA/CA:</strong> Wired Ethernet (IEEE 802.3) uses <strong>CSMA/CD</strong> (Collision Detection); Wireless Wi-Fi (IEEE 802.11) uses <strong>CSMA/CA</strong> (Collision Avoidance — hidden terminal!).",
            "<strong>Go-Back-N vs Selective Repeat Window Size:</strong> With <code>k</code>-bit seq numbers, GBN max sender window = <code>2^k - 1</code>; SR max window = <code>2^(k-1)</code>!",
        ],
        [
            "Memorize Port Table + Transport (TCP vs UDP) + OSI Layer mapping cold.",
            "Distinguish Baud Rate (signal changes/sec) vs Bit Rate (`BitRate = Baud × bits/symbol`).",
            "Remember Mesh links = `n(n-1)/2`, ports/node = `n - 1`.",
        ],
    )
    c8_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. OSI 7-Layer, Devices, Media &amp; Switching</h2>
        <table class="cheat-tbl">
          <tr><th>OSI Layer (PDU)</th><th>Key Devices &amp; Core Functions</th></tr>
          <tr><td><strong>7–5 App/Pres/Sess</strong> (Data)</td><td>Gateway (L7); HTTP, FTP, SMTP, DNS, Encryption/SSL, Dialog</td></tr>
          <tr><td><strong>4 Transport</strong> (Segment)</td><td>Process-to-process Port addressing, Sockets, TCP (reliable) vs UDP (fast)</td></tr>
          <tr><td><strong>3 Network</strong> (Packet)</td><td><strong>Router</strong> (L3 IP routing), IPv4/IPv6, ICMP, ARP (IP→MAC), NAT</td></tr>
          <tr><td><strong>2 Data Link</strong> (Frame)</td><td><strong>Switch/Bridge</strong> (48-bit MAC), Framing, CRC, Flow (Stop-Wait/GBN), CSMA/CD</td></tr>
          <tr><td><strong>1 Physical</strong> (Bits)</td><td><strong>Hub / Repeater</strong>, Modems, RJ45, Twisted Pair/Coax/Fiber (TIR!), Manchester</td></tr>
        </table>
        <ul class="pts">
          <li><strong>Switching:</strong> <strong>Circuit Switching</strong> (dedicated end-to-end PSTN path) vs <strong>Packet Switching</strong> (store-and-forward dynamic sharing, Internet).</li>
          <li><strong>Topologies:</strong> <strong>Bus</strong> (terminators), <strong>Star</strong> (Switch hub), <strong>Tree</strong>, <strong>Mesh</strong> (<code>n(n-1)/2</code> cables; max reliability).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. IPv4 Addressing, Subnetting &amp; Error/MAC</h2>
        <table class="cheat-tbl">
          <tr><th>IPv4 Class</th><th>1st Octet Range</th><th>Default Mask / Private Range</th></tr>
          <tr><td><strong>Class A</strong></td><td><code>1 – 126</code> (127 Loopback)</td><td><code>255.0.0.0 (/8)</code> · Priv: <code>10.x.x.x</code></td></tr>
          <tr><td><strong>Class B</strong></td><td><code>128 – 191</code></td><td><code>255.255.0.0 (/16)</code> · Priv: <code>172.16–31.x.x</code></td></tr>
          <tr><td><strong>Class C</strong></td><td><code>192 – 223</code></td><td><code>255.255.255.0 (/24)</code> · Priv: <code>192.168.x.x</code></td></tr>
          <tr><td><strong>D / E</strong></td><td><code>224–239</code> (Multicast) / <code>240–255</code></td><td>No subnet mask (Research / Multicast)</td></tr>
        </table>
        <ul class="pts">
          <li><strong>Subnetting Formula:</strong> Usable hosts in `/n` subnet = <code>2^(32-n) - 2</code> (e.g., `/26` has `32-26=6` host bits → `62` hosts!).</li>
          <li><strong>Addresses Size:</strong> MAC = <code>48 bits</code> | IPv4 = <code>32 bits</code> | IPv6 = <code>128 bits</code> (Hex colons).</li>
          <li><strong>MAC Protocols:</strong> Ethernet `802.3` = <strong>CSMA/CD</strong> | Wi-Fi `802.11` = <strong>CSMA/CA</strong> | Token Ring = Contention-free polling.</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Essential Ports &amp; Protocols Matrix</h2>
        <table class="cheat-tbl">
          <tr><th>Protocol</th><th>Port / L4</th><th>Core Exam Role</th></tr>
          <tr><td><strong>FTP / SSH / TELNET</strong></td><td>20-21 / 22 / 23 (TCP)</td><td>File xfer / Encrypted CLI / Plain remote login</td></tr>
          <tr><td><strong>SMTP / POP3 / IMAP</strong></td><td>25 / 110 / 143 (TCP)</td><td>SMTP <strong>Sends</strong> mail; POP3 &amp; IMAP <strong>Receive</strong> mail</td></tr>
          <tr><td><strong>DNS</strong></td><td>53 (UDP &amp; TCP)</td><td>Domain Name → IP resolution (`hierarchy`)</td></tr>
          <tr><td><strong>HTTP / HTTPS</strong></td><td>80 / 443 (TCP)</td><td>Web hypertext (HTTPS adds TLS/SSL encryption)</td></tr>
          <tr><td><strong>SNMP / VoIP / PPP</strong></td><td>161 (UDP) / RTP / L2</td><td>Network monitoring / IP voice / Serial link</td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>4. Web Services, Mobile Tech &amp; Browsers</h2>
        <ul class="pts">
          <li><strong>URL Anatomy:</strong> <code>https://www.bpsc.bih.nic.in:443/home</code> → <code>Scheme://Domain:Port/Path</code>.</li>
          <li><strong>HTML vs XML:</strong> HTML presents data (predefined tags, case-insensitive); <strong>XML</strong> stores/transports data (user tags, strict nesting, case-sensitive!).</li>
          <li><strong>Static vs Dynamic:</strong> Static serves fixed `.html`; Dynamic generates pages server-side per request.</li>
          <li><strong>Mobile &amp; Browser:</strong> GSM (TDMA voice), GPRS (packet data), WLL (wireless local loop). <strong>Cookie</strong> = small client text file storing session state!</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d8, "CN_Cheat.pdf"), s8,
        "Computer Networks & Web Services",
        "Cheat Sheet: OSI 7-Layer, Devices, IPv4/CIDR Subnetting, MAC, Port Numbers & Protocols",
        c8_html,
        [
            ("Usable hosts in a /27 IPv4 subnet?", "Host bits = 32 - 27 = 5 → 2^5 - 2 = 30 usable hosts!"),
            ("Protocol resolving IP address to 48-bit MAC address?", "ARP (Address Resolution Protocol)!"),
            ("Switch vs Hub collision domain?", "Hub = 1 shared collision domain (broadcasts); Switch = 1 per port!"),
            ("Ethernet (IEEE 802.3) vs Wi-Fi (802.11) MAC access?", "Ethernet = CSMA/CD (Collision Detection); Wi-Fi = CSMA/CA!"),
            ("Links needed for 7 nodes in Full Mesh topology?", "7 × 6 / 2 = 21 bidirectional cables (6 ports per node)!"),
        ],
    )

    # =========================================================================
    # 9. Software_Engineering (STET Unit 8 + Verified TRE SE)
    # =========================================================================
    s9 = "Software_Engineering"
    d9 = os.path.join(BASE_OUT, "9.Software_Engineering")
    build_marks_analysis_pdf(
        os.path.join(d9, "SE_Notes.pdf"), s9,
        "Software Engineering",
        "Scope: SDLC Models (Waterfall/Prototype/Spiral/Agile), COCOMO/FP/Halstead Metrics, SRS, Coupling & Cohesion, Testing (Black/White-Box), ISO 9000 & SEI CMM",
        (4, 4, 4, 4),
        "Consistent 4 Qs in TRE Part III & ~5 Marks in STET Unit 8! Very high-accuracy theoretical unit: focuses heavily on SDLC model selection (Waterfall vs Spiral risk analysis vs Agile), Coupling (low best) vs Cohesion (high best), Black-Box vs White-Box Testing (Cyclomatic Complexity), and SEI CMM 5 Maturity Levels.",
        [
            ("SDLC Models & Requirements (SRS)", 1, 1, 1, 1, "High", "Waterfall, Prototype, Spiral (Risk), Agile/RAD, SRS functional/non-functional"),
            ("Software Design: Coupling, Cohesion & DFD", 1, 1, 1, 1, "High", "Cohesion (Functional best → Coincidental worst), Coupling (Data best → Content worst)"),
            ("Testing Strategies & Cyclomatic Complexity", 1, 1, 1, 1, "High", "Unit/Integration/System/Regression, Black (Equiv/BVA) vs White (V(G)=E-N+2)"),
            ("Metrics, COCOMO, Quality (ISO/CMM) & Maint.", 1, 1, 1, 1, "Medium", "LOC/FP, Basic COCOMO (Organic/Semi/Embedded), Halstead, Musa, CMM Levels 1–5"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "4 Qs — Best SDLC when requirements unclear (Prototype), Spiral Risk phase, White vs Black box testing."),
            ("TRE 2.0 (Dec 2023)", "4 Qs — SEI CMM Level 3 (Defined) vs Level 5 (Optimizing), Best Cohesion (Functional) vs Worst Coupling (Content)."),
            ("TRE 3.0 & STET", "4 Qs (TRE) / ~5 Qs (STET) — McCabe Cyclomatic Complexity `V(G) = E - N + 2P`, Function Point metrics, and Preventive vs Corrective Maintenance!"),
        ],
        [
            "<strong>Golden Design Maxim:</strong> Strive for <strong>HIGH Cohesion</strong> (Functional = best; Coincidental = worst) and <strong>LOW Coupling</strong> (Data = best; Content = worst)!",
            "<strong>McCabe Cyclomatic Complexity:</strong> Formula <code>V(G) = E - N + 2</code> = <code>Predicate Nodes (P) + 1</code> = <code>Bounded Regions + 1</code> (gives min White-Box test cases!).",
            "<strong>Maintenance Types Split:</strong> Adaptive (env change), Corrective (bug fix), Perfective (~60%, new enhancements!), Preventive (future maintainability).",
        ],
        [
            "Memorize SEI CMM 5 Levels in exact order: <strong>1 Initial → 2 Repeatable → 3 Defined → 4 Managed → 5 Optimizing</strong>.",
            "Remember <strong>Alpha Testing</strong> = developer site by end-users; <strong>Beta Testing</strong> = customer site without devs.",
            "Distinguish Validation (Are we building the <em>right</em> product?) vs Verification (Are we building the product <em>right</em>?).",
        ],
    )
    c9_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. SDLC Models, SRS &amp; Size/Cost Estimation</h2>
        <ul class="pts">
          <li><strong>Waterfall:</strong> Linear sequential phases; best when requirements are stable &amp; clear (no backtracking!).</li>
          <li><strong>Prototype:</strong> Build quick throwaway mockups when customer requirements are vague/unclear.</li>
          <li><strong>Spiral Model (Boehm):</strong> 4 quadrants repeating (Objectives → <strong>Risk Analysis</strong> → Engineering → Evaluation); best for large, high-risk systems!</li>
          <li><strong>Agile / RAD:</strong> Short iterative sprints, rapid delivery, continuous customer feedback.</li>
          <li><strong>SRS Qualities:</strong> Unambiguous, Complete, Consistent, Verifiable, Modifiable, Traceable.</li>
          <li><strong>COCOMO &amp; Metrics:</strong> <strong>LOC</strong> (lang dependent) vs <strong>FP</strong> (Function Points: lang independent!). Basic COCOMO modes: <em>Organic</em> (small easy), <em>Semi-detached</em>, <em>Embedded</em> (tight hardware constraints).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. Design: Coupling, Cohesion &amp; Reliability</h2>
        <table class="cheat-tbl">
          <tr><th>Metric &amp; Target</th><th>Hierarchy (Best ★ → Worst ✗)</th></tr>
          <tr><td><strong>Cohesion</strong><br>(Target: <strong>HIGH</strong>!)</td><td><strong>Functional ★</strong> &gt; Sequential &gt; Communicational &gt; Procedural &gt; Temporal &gt; Logical &gt; <strong>Coincidental ✗</strong></td></tr>
          <tr><td><strong>Coupling</strong><br>(Target: <strong>LOW</strong>!)</td><td><strong>Data ★</strong> &gt; Stamp &gt; Control &gt; External &gt; Common (Global) &gt; <strong>Content ✗</strong> (modifies internal code!)</td></tr>
        </table>
        <ul class="pts">
          <li><strong>DFD (Structured Analysis):</strong> Processes (circles), Data Stores (parallel lines), External Entities (boxes), Data Flows (arrows). Level-0 = Context Diagram!</li>
          <li><strong>Halstead &amp; Putnam:</strong> Halstead uses distinct/total operators (`n1, N1`) &amp; operands (`n2, N2`). Putnam links effort to schedule compression!</li>
          <li><strong>Musa Model:</strong> Software reliability measured via failure intensity decay over execution time; <strong>MTBF = MTTF + MTTR</strong>.</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Software Testing &amp; Cyclomatic Complexity</h2>
        <table class="cheat-tbl">
          <tr><th>Black-Box (Behavioral/Functional)</th><th>White-Box (Structural/Glass)</th></tr>
          <tr><td>Tests I/O specs WITHOUT code access</td><td>Tests internal code paths &amp; branches</td></tr>
          <tr><td>Equivalence Partitioning, Boundary Value Analysis (BVA), Decision Tables</td><td>Statement, Branch, Path Coverage; <strong>Basis Path Testing</strong></td></tr>
        </table>
        <ul class="pts">
          <li><strong>Levels Order:</strong> Unit Testing (Modules; Drivers &amp; Stubs) → Integration (Top-Down/Bottom-Up) → System → Acceptance (Alpha &amp; Beta) → Regression (after fixes).</li>
          <li><strong>McCabe Formula:</strong> <code>V(G) = E - N + 2</code> (1 graph) = <code>Conditionals (P) + 1</code> = upper bound on independent paths!</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. ISO 9000 vs SEI CMM &amp; Maintenance</h2>
        <ul class="pts">
          <li><strong>SEI CMM (5 Maturity Levels):</strong><br>
            L1 <strong>Initial</strong> (ad-hoc chaos) → L2 <strong>Repeatable</strong> (project tracking) → L3 <strong>Defined</strong> (org standard process) → L4 <strong>Managed</strong> (quantitative metrics) → L5 <strong>Optimizing</strong> (continuous process improvement!).</li>
          <li><strong>ISO 9001 vs CMM:</strong> ISO 9000 is generic pass/fail audit certification across industries; CMM has 5 staged levels dedicated specifically to Software!</li>
          <li><strong>Maintenance Costs:</strong> Consumes ~60–70% of total lifecycle cost! Split: <strong>Perfective</strong> (~60% enhancements), Adaptive (20% platform), Corrective (17% bugs), Preventive (3% reverse engineering/refactoring).</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d9, "SE_Cheat.pdf"), s9,
        "Software Engineering",
        "Cheat Sheet: SDLC Spiral/Waterfall, Coupling & Cohesion Order, Black/White-Box, McCabe V(G) & CMM",
        c9_html,
        [
            ("Best Cohesion and Best Coupling in module design?", "Functional Cohesion (Best) & Data Coupling (Best)!"),
            ("SDLC model explicitly incorporating Risk Analysis?", "Boehm's Spiral Model!"),
            ("Control Flow Graph has E=12 edges, N=10 nodes. Cyclomatic Complexity?", "V(G) = E - N + 2 = 12 - 10 + 2 = 4 independent paths!"),
            ("Difference between Boundary Value Analysis and Statement Coverage?", "BVA = Black-Box testing; Statement Coverage = White-Box testing!"),
            ("SEI CMM Level 5 name?", "Optimizing (Level 4 = Managed, Level 3 = Defined)!"),
        ],
    )

    # =========================================================================
    # 10. Web_Technologies (STET Unit 10 + TRE HTML/XML)
    # =========================================================================
    s10 = "Web_Technologies"
    d10 = os.path.join(BASE_OUT, "13.Web_Technologies")
    build_marks_analysis_pdf(
        os.path.join(d10, "Web_Notes.pdf"), s10,
        "Web-Based Application Development",
        "Scope: HTML5, CSS3, JavaScript & DOM, jQuery, HTTP Forms & Sessions, XML & DTD, Node.js, Git Version Control & PHP–MySQL Integration",
        (2, 2, 2, 2),
        "Consistent 2 Qs in TRE Part III & ~5 Marks in STET Unit 10! Covers HTML vs XML semantics, CSS Box Model & Selector specificity (`#id > .class > tag`), JavaScript DOM/typeof quirks (`typeof NaN === 'number'`, `let` vs `var`), HTTP GET vs POST stateless Sessions, PHP-MySQL functions, and Git basic workflow.",
        [
            ("HTML5, CSS3 & XML / DTD", 1, 1, 1, 1, "High", "Semantic tags, col/rowspan, CSS Id/Class specificity, XML well-formed vs DTD valid"),
            ("JavaScript, DOM, HTTP Forms & Git", 1, 1, 1, 1, "High", "DOM getElementById, == vs ===, GET vs POST, Cookies vs Sessions, PHP/Node/Git"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "3 Qs — Basic HTML table tags (`<tr>`, `<th>`, `colspan`), XML vs HTML, and GET vs POST."),
            ("TRE 2.0 (Dec 2023)", "3 Qs — JavaScript `typeof` quirks, CSS selector priority (`#id` vs `.class`), HTTP status codes (200/404/500)."),
            ("TRE 3.0 & STET", "3 Qs (TRE) / ~5 Qs (STET) — PHP `$` variable & `$_POST`, DTD `!ELEMENT`/`!ATTLIST`, Node.js async V8 engine, and Git commands!"),
        ],
        [
            "<strong>XML Well-Formed vs Valid:</strong> <strong>Well-formed XML</strong> obeys syntax rules (1 root, closed matching tags, case-sensitive); <strong>Valid XML</strong> is well-formed AND conforms to a <strong>DTD / XSD schema</strong>!",
            "<strong>HTTP Statelessness:</strong> HTTP is stateless; <strong>Cookies</strong> store data on Client browser, whereas <strong>Sessions</strong> store data on Server (linked via Session ID cookie)!",
            "<strong>CSS Specificity Order:</strong> Inline `style=\"\"` (1000) &gt; `#id` (100) &gt; `.class` / `:hover` (10) &gt; `element` (1)!",
        ],
        [
            "Remember JS triple-equals `===` checks BOTH value &amp; type (`'5' == 5` is true, `'5' === 5` is false!).",
            "Know HTML Table attributes: `colspan` merges horizontally across columns; `rowspan` merges vertically across rows.",
            "Review Git core cycle: `git init` → `git add` (stage) → `git commit` (snapshot) → `git push` (remote).",
        ],
    )
    c10_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. HTML5, CSS3 &amp; XML / DTD</h2>
        <ul class="pts">
          <li><strong>HTML Structure:</strong> Root <code>&lt;html&gt;</code>; <code>&lt;head&gt;</code> (meta, title, CSS); <code>&lt;body&gt;</code>. Lists: <code>&lt;ul&gt;</code>, <code>&lt;ol&gt;</code>, <code>&lt;dl&gt;</code>. Tables: <code>&lt;tr&gt;</code> row, <code>&lt;th&gt;</code> bold header, <code>&lt;td&gt;</code> data; <code>colspan</code> / <code>rowspan</code>.</li>
          <li><strong>CSS Box Model (Inside→Out):</strong> <strong>Content → Padding → Border → Margin</strong>. Types: Inline &gt; Internal (`&lt;style&gt;`) &gt; External (`&lt;link rel="stylesheet"&gt;`).</li>
          <li><strong>Selectors:</strong> Element (`p`), Class (`.btn` — reusable!), ID (`#nav` — unique!), Descendant (`div p`).</li>
          <li><strong>XML &amp; DTD:</strong> User-defined tags, strict single root element, case-sensitive! <strong>DTD</strong> defines allowed structure (`&lt;!ELEMENT&gt;`, `+` 1+, `*` 0+, `?` 0 or 1).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. JavaScript, DOM &amp; jQuery</h2>
        <ul class="pts">
          <li><strong>Variables:</strong> <code>var</code> (function-scoped, hoisted) vs <code>let</code> / <code>const</code> (ES6 block-scoped!).</li>
          <li><strong>Tricky Types:</strong> <code>typeof null === "object"</code> | <code>typeof NaN === "number"</code> | <code>"5" + 2 = "52"</code> vs <code>"5" - 2 = 3</code>!</li>
          <li><strong><code>==</code> vs <code>===</code>:</strong> <code>==</code> coerces types; <code>===</code> strict equality (no coercion).</li>
          <li><strong>DOM Access:</strong> <code>document.getElementById("id")</code>, <code>.querySelector(".cls")</code>, <code>.innerHTML</code>, <code>.addEventListener("click", fn)</code>.</li>
          <li><strong>jQuery Shortcut:</strong> <code>$(document).ready(fn)</code>; <code>$("#id").hide()</code>, <code>$.ajax(...)</code> ("Write less, do more").</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. HTTP Forms, Sessions &amp; PHP–MySQL</h2>
        <table class="cheat-tbl">
          <tr><th>HTTP GET</th><th>HTTP POST</th></tr>
          <tr><td>Appends data to URL (`?k=v`); <strong>cached/bookmarked</strong>; length limit (~2KB); unsafe for passwords</td><td>Sends data inside HTTP body; <strong>no length limit</strong>; not in URL/history; used for login/uploads</td></tr>
        </table>
        <ul class="pts">
          <li><strong>HTTP Codes:</strong> <code>200</code> OK | <code>301/302</code> Redirect | <code>403</code> Forbidden | <code>404</code> Not Found | <code>500</code> Server Error.</li>
          <li><strong>PHP &amp; MySQL:</strong> Vars start with <code>$</code> (`$x=10`). Superglobals: <code>$_GET</code>, <code>$_POST</code>, <code>$_SESSION</code> (`session_start()` first!). DB: <code>mysqli_connect()</code> → <code>mysqli_query()</code> → <code>mysqli_fetch_assoc()</code>.</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. Node.js, Git &amp; Cookies vs Sessions</h2>
        <ul class="pts">
          <li><strong>Node.js:</strong> Server-side JS runtime built on Google Chrome's <strong>V8 Engine</strong>; <strong>Single-threaded, Non-blocking Event-Driven I/O</strong> (`npm` package manager, `require()`).</li>
          <li><strong>Git Commands:</strong> <code>git clone</code> (copy repo) | <code>git status</code> | <code>git add .</code> (Working→Staging) | <code>git commit -m</code> (Local Repo) | <code>git branch / merge</code> | <code>git pull / push</code>.</li>
          <li><strong>Cookie vs Session:</strong> Cookie saved on Client (max ~4KB, client can disable); Session stored on Server (secure, scales memory).</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d10, "Web_Cheat.pdf"), s10,
        "Web-Based Application Development",
        "Cheat Sheet: HTML5/CSS Box Model, JS/DOM/jQuery, XML/DTD, HTTP GET/POST, PHP-MySQL, Node.js & Git",
        c10_html,
        [
            ("CSS specificity priority among Inline, #id, .class, element?", "Inline (1000) > #id (100) > .class (10) > element (1)"),
            ("Output in JavaScript: '5' + 2 vs '5' - 2?", "'5' + 2 = '52' (string concat); '5' - 2 = 3 (numeric sub)!"),
            ("HTTP Status Code 404 vs 500?", "404 = Client Error (Resource Not Found); 500 = Internal Server Error!"),
            ("Does Well-Formed XML require a DTD?", "NO — Well-Formed checks syntax; Valid XML requires DTD/XSD compliance!"),
            ("Which Git command moves changes from Working Dir to Staging Area?", "git add <file> (followed by git commit to save snapshot)!"),
        ],
    )
    print("Built Part A (Subjects 5-10) cleanly.")


if __name__ == "__main__":
    main()
