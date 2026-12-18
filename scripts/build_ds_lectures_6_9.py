"""Build Complete Lecture PPTX Decks + A4 Notes PDFs for SECE2221 Data Structures Modules 6 to 9."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pptx.dml.color import RGBColor
from build_sece4221_prac1 import (
    ACCENT_BLUE, GREEN_NODE, HL_BLUE, HL_GREEN, HL_RED, HL_TEAL,
    LIGHT_AMBER_BG, LIGHT_BLUE_BG, LIGHT_GREEN_BG, LIGHT_GREY_BG, LIGHT_RED_BG, LIGHT_TEAL_BG, NAVY, TEAL,
)
from ds_engine_diagrams import generate_all_ds_diagrams
from ds_engine_notes import build_ds_notes_pdf
from ds_engine_pptx import DSDeck


def run_modules_6_to_9():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    diag = generate_all_ds_diagrams(os.path.join(root, "temp", "ds_diagrams"))
    verified = json.load(open(os.path.join(root, "temp", "ds_verified_outputs.json"), encoding="utf-8"))
    s_dir = os.path.join(root, "output", "DS", "Lecture", "Slides")
    p_dir = os.path.join(root, "output", "DS", "Lecture", "PDFs")
    tmp = os.path.join(root, "temp")

    # =========================================================================
    # MODULE 6: LINKED LIST - II & APPLICATIONS (03 Hrs | 08%)
    # =========================================================================
    d6 = DSDeck("Module 6", os.path.join(s_dir, "MOD-06 - Linked List-II and Applications of Linked List - Slides.pptx"), 12)
    d6.add_cover(
        "SECE2221  •  SECTION II  •  MODULE 6",
        "Module 6: Linked List-II & Applications",
        [("Linked Stack (LIFO)", "blue"), ", ", ("Linked Queue (FIFO)", "teal"), ", ", ("Polynomial & Big-Int Math", "red"), " + Real-World Apps"],
        [("Syllabus Ref", "SECE2221 • Mod 06 (03 Hrs, 8%)"), ("Dynamic Benefit", "No Fixed MAX Overflow!"), ("Key Focus", "Head-Top Stack & Front/Rear Queue")],
        "Welcome to Module 6 (Section II start): using Linked Lists to build unbounded Stacks, Queues, Polynomials, and OS structures.",
    )
    d6.add_roadmap("Module 6 Lecture Roadmap", "MOD-06 OUTLINE", [
        ("Linked Stack (Slides 3–5)", "top pointer at head, push/pop/peek C code & zero fixed overflow", "LStack"),
        ("Linked Queue (Slides 6–8)", "front & rear pointers, enqueue/dequeue C code & empty edge-case", "LQueue"),
        ("Polynomial & Apps Table (Slides 9–10)", "Polynomial node struct, Big-Integer digits & 9 real-world uses", "Apps"),
        ("Array vs Linked Compare & Viva (Slides 11–12)", "Tradeoffs summary, revision Q&A & closing", "Wrap"),
    ], "Module 6 roadmap.")
    d6.add_split(
        "Stack Using Linked List: Concept & Pointer Rules", "LINKED STACK",
        "Why Implement Stack via Linked List?",
        [
            [("Unbounded Capacity: ", "green"), "Grows dynamically via ", ("malloc()", "teal"), " — never hits MAXSIZE unless RAM is full!"],
            [("Top = Head Node: ", "blue"), "Always insert & remove at the ", ("head (top)", "red"), " for ", ("O(1) speed", "green"), "."],
            [("Underflow Rule: ", "red"), "Stack is empty strictly when ", ("top == NULL", "red"), "."],
        ],
        "Step-by-Step Operations:",
        [
            [("1. push(x): ", "blue"), "Allocate newNode → set newNode->next = top → update top = newNode."],
            [("2. pop(): ", "red"), "Save temp = top → move top = top->next → ", ("free(temp)", "red"), "."],
            [("3. peek(): ", "teal"), "Return top->data without moving top pointer."],
            [("4. display(): ", "green"), "Walk temp from top until NULL printing values."],
        ],
        mark="LStack",
        notes="Explain why top sits at the head (not tail): deleting tail in SLL would cost O(n), whereas head pop is O(1)!",
    )
    d6.add_code(
        "C Program: Stack Using Linked List (Push, Pop, Peek)", "C CODE • LINKED STACK",
        "C  •  Dynamic LIFO Stack Using Struct Node*",
        [
            "#include <stdio.h>",
            "#include <stdlib.h>",
            "struct Node { int data; struct Node *next; };",
            "struct Node *top = NULL;",
            "void push(int x) {",
            "    struct Node *n = (struct Node*)malloc(sizeof(struct Node));",
            "    n->data = x; n->next = top; top = n;",
            "}",
            "int pop() {",
            '    if (!top) { printf("Stack Underflow!\\n"); return -1; }',
            "    struct Node *t = top; int val = t->data;",
            "    top = top->next; free(t); return val;",
            "}",
            'int peek() { return top ? top->data : -1; }',
        ],
        "Execution Trace (push 10, 20, 30 -> pop):",
        [
            [("After 3 Pushes: ", "blue"), "top → ", ("30 → 20 → 10 → NULL", "green"), "."],
            [("Pop & Free: ", "red"), "Removes 30 & calls ", ("free(t)", "red"), "; top moves to 20."],
            [("Time & Space: ", "teal"), "O(1) push/pop; 1 extra pointer per stored value."],
        ],
        "Pushed: 10, 20, 30 | Top=30 | Popped: 30\nStack: 20 -> 10 -> NULL",
        code_pt=11.8,
        notes="Matches Module6.docx push/pop logic cleanly without fixed array limits.",
    )
    d6.add_split(
        "Queue Using Linked List: Front & Rear Pointers", "LINKED QUEUE",
        "Dual-Pointer FIFO Architecture:",
        [
            [("front Pointer: ", "blue"), "Points to the ", ("oldest node (head)", "blue"), " where dequeue() removes."],
            [("rear Pointer: ", "teal"), "Points to the ", ("newest node (tail)", "teal"), " where enqueue() appends."],
            [("Why Two Pointers? ", "green"), "Makes BOTH enqueue() and dequeue() run in ", ("O(1) time", "green"), "!"],
        ],
        "Critical Edge Cases (Must Handle in C):",
        [
            [("First Enqueue (Empty Queue): ", "teal"), "If front == NULL, set BOTH ", ("front = rear = newNode", "teal"), "."],
            [("Last Dequeue (Becomes Empty): ", "red"), "After front = front->next becomes NULL, ", ("MUST reset rear = NULL", "red"), " to avoid dangling tail pointer!"],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_AMBER_BG, r_bdr=RGBColor(180, 83, 9),
        mark="LQueue",
        notes="Stress resetting rear = NULL when the last queued node is dequeued!",
    )
    d6.add_code(
        "C Program: Queue Using Linked List (Enqueue & Dequeue)", "C CODE • LINKED QUEUE",
        "C  •  Dynamic FIFO Queue (No Wasted Slots)",
        [
            "struct Node { int data; struct Node *next; };",
            "struct Node *front = NULL, *rear = NULL;",
            "void enqueue(int x) {",
            "    struct Node *n = (struct Node*)malloc(sizeof(struct Node));",
            "    n->data = x; n->next = NULL;",
            "    if (!rear) { front = rear = n; }",
            "    else { rear->next = n; rear = n; }",
            "}",
            "void dequeue() {",
            '    if (!front) { printf("Queue Underflow!\\n"); return; }',
            "    struct Node *t = front; front = front->next;",
            "    if (!front) rear = NULL; // Essential reset!",
            "    free(t);",
            "}",
        ],
        "Trace (10, 20, 30 -> Dequeue -> Display):",
        [
            [("Enqueue 10,20,30: ", "blue"), "front→[10]→[20]→[30]←rear."],
            [("Dequeue Once: ", "red"), "Removes [10], frees RAM; front advances to [20]."],
            [("No Circular Wrap Needed: ", "green"), "Heap nodes allocate cleanly without shifting!"],
        ],
        "Enqueued: 10 20 30 | Dequeued: 10\nQueue elements: 20 -> 30 -> NULL",
        code_pt=11.8,
        notes="Connect directly to Module 4's fixed queue limitation.",
    )
    d6.add_split(
        "Polynomial Arithmetic & Big Integer Handling", "APPLICATIONS • MATH",
        "Polynomial Representation Using Linked List:",
        [
            [("Node Fields: ", "blue"), "coeff (coefficient) + exp (exponent) + ", ("next", "teal"), "."],
            [("Example 5x³ + 4x + 2: ", "green"), "[5|3] → [4|1] → [2|0] → NULL."],
            [("Why Linked List Beats Array? ", "red"), "For ", ("9x¹⁰⁰⁰ + 1", "red"), ", an array wastes 999 zeros, while LL uses just ", ("2 nodes", "green"), "!"],
        ],
        "Arbitrary-Precision Big Integer Arithmetic:",
        [
            [("Beyond 64-Bit Limits: ", "amber"), "C long long stops at ~10¹⁹; cryptography needs 1000-digit numbers!"],
            [("Linked Node Storage: ", "teal"), "Store chunks of digits per node → exact addition/multiplication with carry propagation."],
        ],
        mark="Apps",
        notes="Explain the sparse-polynomial 9x^1000 + 1 example cleanly from Module62.pptx S22.",
    )
    d6.add_table_slide(
        "Nine Real-World Applications of Linked Lists", "APPLICATIONS TABLE",
        [
            ["Application Area", "How Linked Lists Power It"],
            [[("Stacks & Queues", 14.0, True, HL_BLUE)], "Dynamic LIFO/FIFO structures without fixed MAXSIZE overflow"],
            [[("Polynomial & Big-Int Math", 14.0, True, HL_TEAL)], "Stores non-zero (coeff, exp) terms & multi-thousand-digit numbers"],
            [[("Browser History & Undo/Redo", 14.0, True, HL_GREEN)], "Doubly Linked List navigates Back / Forward pages smoothly"],
            [[("OS Memory & CPU Scheduling", 14.0, True, HL_RED)], "Tracks free RAM blocks & circular Round-Robin process queues"],
            [[("Compilers & Music Playlists", 14.0, True, RGBColor(180, 83, 9))], "Symbol table variable chains & circular Next/Previous song playback"],
        ],
        [3.35, 8.88],
        [("Summary Insight: ", "teal"), "Wherever size changes dynamically or O(1) splicing is needed (without random [i] indexing), ", ("Linked Lists", "blue"), " shine!"],
        notes="Matches UNIT-6 S08 applications table cleanly.",
    )
    d6.add_split(
        "Module 6 Quick Comparison & Viva Q&A", "REVISION & VIVA",
        "Array Stack/Queue vs Linked Stack/Queue:",
        [
            [("Size Cap: ", "blue"), "Array is fixed at MAX; Linked grows dynamically with Heap."],
            [("Pointer RAM: ", "teal"), "Array = 0 bytes overhead; Linked = pointer per element."],
            [("Cache Locality: ", "green"), "Array has superior CPU cache hits; Linked scatters on heap."],
        ],
        "Top 3 Exam / Viva Questions:",
        [
            [("Q1. Where is TOP placed in a Linked Stack? ", "blue"), "At the head so push & pop both stay O(1)."],
            [("Q2. Why set rear = NULL when front becomes NULL? ", "red"), "Prevents rear from pointing to freed memory on empty queue."],
            [("Q3. Sparse polynomial 7x⁵⁰ + 2 uses how many LL nodes? ", "green"), "Only 2 nodes (vs 51 array slots)!"],
        ],
        mark="Wrap",
        notes="Wrap up Module 6 concisely.",
    )
    d6.add_thank_you("MODULE 6 COMPLETE", "Next: Module 7 — Trees, Binary Search Trees, Huffman, BFS/DFS, MST & Dijkstra")
    d6.save()

    build_ds_notes_pdf({
        "mod_num": "Module 6", "title": "Linked List-II & Applications",
        "subtitle": "Linked Stack (LIFO), Linked Queue (FIFO), Polynomial Arithmetic, Big Integers & OS Uses",
        "weightage": "03 Hours | 08% Weightage",
        "sections": [
            {"badge": "Linked Stack & Queue", "title": "Dynamic Stack & Queue via Pointers",
             "bullets": [
                 '<span class="kb">Linked Stack:</span> Maintain <code>top</code> at head of SLL → O(1) <code>push</code> and <code>pop</code> with zero MAXSIZE overflow.',
                 '<span class="kw">Linked Queue:</span> Maintain <code>front</code> (delete) and <code>rear</code> (insert). Reset <code>rear = NULL</code> when last item dequeues!',
             ],
             "code": {"title": "Linked Stack Push/Pop & Linked Queue Enqueue in C",
                      "body": "void push(int x){ struct Node *n=malloc(sizeof(*n)); n->data=x; n->next=top; top=n; }\nvoid enqueue(int x){ struct Node *n=malloc(sizeof(*n)); n->data=x; n->next=NULL;\n  if(!rear) front=rear=n; else { rear->next=n; rear=n; } }",
                      "output": "Stack: 20 -> 10 -> NULL | Queue: 20 -> 30 -> NULL"}},
            {"badge": "Applications", "title": "Polynomial Math, Big Integers & System Uses",
             "bullets": [
                 '<span class="kg">Polynomial Representation:</span> Node holds <code>(coeff, exp, next)</code> — stores <code>9x^1000 + 1</code> in 2 nodes instead of 1001 array cells!',
                 '<span class="kb">Other Uses:</span> Music/Browser history (DLL), Undo/Redo stacks, OS Free-list allocation &amp; Compiler Symbol Tables.',
             ]},
        ],
        "quiz": [
            ("Why is Stack TOP kept at the linked list head instead of tail?", "Head push and head pop are both O(1); deleting the tail of a singly linked list costs O(n)."),
            ("What bug occurs if enqueue() forgets front = rear = n when empty?", "front stays NULL and dequeue()/display() falsely report an empty queue."),
        ],
    }, os.path.join(p_dir, "MOD-06 - Linked List-II and Applications of Linked List Notes.pdf"), tmp)

    # =========================================================================
    # MODULE 7: TREES AND GRAPHS (12 Hrs | 25% — Highest Weightage!)
    # =========================================================================
    d7 = DSDeck("Module 7", os.path.join(s_dir, "MOD-07 - Trees and Graphs - Slides.pptx"), 20)
    d7.add_cover(
        "SECE2221  •  SECTION II  •  MODULE 7",
        "Module 7: Trees and Graphs",
        [("Binary Trees, BST, Heap & Huffman", "blue"), ", ", ("BFS & DFS Graph Traversals", "teal"), " + ", ("Kruskal, Prim MST & Dijkstra", "red")],
        [("Syllabus Ref", "SECE2221 • Mod 07 (12 Hrs, 25%)"), ("Non-Linear Core", "Hierarchies & Weighted Networks"), ("Verified Trees", "Inorder/BST/Huffman/MST/Shortest Path")],
        "Welcome to Module 7 — the highest weightage unit (12 hours, 25%) uniting Trees, BSTs, Heaps, Huffman Coding, and Graph Algorithms.",
    )
    d7.add_roadmap("Module 7 Lecture Roadmap", "MOD-07 OUTLINE", [
        ("Trees, Types & Traversals (Slides 3–7)", "Terms, Array/Linked rep, Binary Tree types, Threaded BT & General→BT", "Trees"),
        ("Heap, BST & Floor/Ceil (Slides 8–11)", "Max/Min-Heap heapify, BST Insert/Search/3 Delete cases & Floor/Ceil", "BSTHeap"),
        ("Huffman Coding Compression (Slides 12–13)", "Greedy min-heap prefix tree construction & verified code table", "Huffman"),
        ("Graphs, BFS/DFS, MST & Dijkstra (Slides 14–20)", "Adj Matrix vs List, BFS/DFS C logic, Kruskal/Prim MST & Dijkstra", "Graphs"),
    ], "Module 7 roadmap covering both Trees and Graphs thoroughly.")
    d7.add_split(
        "Tree Concepts, Terminology & Representations", "TREE BASICS",
        "Hierarchical Non-Linear Terminology:",
        [
            [("Root / Leaf: ", "blue"), "Topmost ancestor node (Root) vs nodes with ", ("0 children (Leaves)", "green"), "."],
            [("Parent / Child / Siblings: ", "teal"), "Nodes linked hierarchically; siblings share one parent."],
            [("Depth & Height: ", "red"), "Edges from root to node (Depth) vs longest path to leaf (Height)."],
        ],
        "Two Tree Representations in Memory:",
        [
            [("1. Linked Node Struct: ", "blue"), "data + ", ("struct Node *left, *right", "teal"), " — handles arbitrary shapes dynamically."],
            [("2. Array Index (1-Based): ", "green"), "Left child = ", ("2i", "green"), ", Right child = ", ("2i + 1", "green"), " (0-based: 2i+1, 2i+2)."],
            [("General → Binary Tree: ", "amber"), "Left pointer = First Child; Right pointer = Next Sibling!"],
        ],
        mark="Trees",
        notes="Include General-to-Binary Tree conversion rule (First-Child / Next-Sibling) from UNIT-7.",
    )
    d7.add_quad_slide(
        "Types of Binary Trees (By Child Structure)", "BINARY TREE TYPES",
        [
            ("1. Full Binary Tree", [
                [("Rule: ", "blue"), "Every node has ", ("0 or 2 children", "blue"), " (no single-child node!)."],
                [("Leaves: ", "teal"), "Always equals internal nodes + 1."],
            ]),
            ("2. Complete Binary Tree", [
                [("Rule: ", "green"), "All levels full except last, filled strictly ", ("left to right", "green"), "."],
                [("Key Use: ", "amber"), "Binary Heaps (zero gaps in array rep!)."],
            ]),
            ("3. Degenerate & Skewed Trees", [
                [("Degenerate: ", "red"), "Every internal node has ", ("only 1 child", "red"), " (acts like Linked List!)."],
                [("Skewed: ", "red"), "All nodes lean left-only or right-only → search degrades to O(n)."],
            ]),
            ("4. Threaded Binary Tree", [
                [("Optimization: ", "teal"), "Replaces wasted NULL pointers with ", ("threads", "teal"), " to Inorder predecessor/successor."],
                [("Benefit: ", "green"), "Enables stackless/non-recursive Inorder traversal!"],
            ]),
        ],
        notes="Cover Full, Complete, Degenerate/Skewed, and Single/Double Threaded Binary Trees.",
    )
    d7.add_diagram_slide(
        "Visual: Binary Search Tree & 3 Depth Traversals", "BST & TRAVERSALS",
        diag["m7_bst"],
        [("Traversal Rule: ", "blue"), "Inorder (Left-Root-Right) yields sorted order ", ("20 30 40 50 60 70 80", "green"), "; Preorder visits Root first (cloning); Postorder visits Root last (", ("deletion/freeing", "red"), ")."],
        mark="BSTHeap",
        notes="Same 7-node tree verified in Prac 10 C program!",
    )
    d7.add_split(
        "Heap Data Structure: Max-Heap, Min-Heap & Heapify", "HEAP • PRIORITY QUEUE",
        "What Is a Binary Heap?",
        [
            [("Complete Binary Tree: ", "blue"), "Stored cleanly inside a 0-indexed array (Left=", ("2i+1", "teal"), ", Right=", ("2i+2", "teal"), ")."],
            [("Max-Heap Property: ", "red"), "Parent ≥ Children → Largest key sits at root arr[0] in O(1)!"],
            [("Min-Heap Property: ", "green"), "Parent ≤ Children → Smallest key sits at root (used by Huffman, Prim, Dijkstra & A*)."],
        ],
        "Heap Operations & Build Complexity:",
        [
            [("Build Heapify: ", "teal"), "Start at last non-leaf ", ("n/2 - 1 down to 0", "blue"), " → ", ("O(n) total", "green"), "!"],
            [("Insert (Sift-Up): ", "blue"), "Place at end, swap upward → O(log n)."],
            [("Extract Root (Sift-Down): ", "red"), "Replace root with last element, heapify down → O(log n)."],
        ],
        notes="Contrast O(n) bottom-up BuildHeap vs O(log n) single insert/extract.",
    )
    d7.add_split(
        "Binary Search Tree (BST): Insert, Search & 3 Deletion Cases", "BST OPERATIONS",
        "BST Ordering Rule & Speed:",
        [
            [("Invariant: ", "blue"), "Left Subtree < Node < Right Subtree recursively."],
            [("Time Complexity: ", "green"), "Balanced: O(log n) Search/Insert/Delete | Skewed Worst: ", ("O(n)", "red"), "."],
            [("Floor(x) / Ceil(x): ", "teal"), "Floor = largest key ≤ x (e.g. Floor(58)=55 in Mod7); Ceil = smallest key ≥ x."],
        ],
        "Three BST Deletion Cases:",
        [
            [("Case 1 — Leaf Node: ", "green"), "Delete directly & free memory."],
            [("Case 2 — One Child: ", "blue"), "Bypass node by linking parent straight to its single child."],
            [("Case 3 — Two Children: ", "red"), "Copy ", ("Inorder Successor", "red"), " (min node in right subtree), then delete successor!"],
        ],
        notes="Highlight Case 3 Inorder Successor plus Floor/Ceil logic from Module7.docx.",
    )
    d7.add_code(
        "C Implementation: BST Insert, Delete & Traversals", "C CODE • BST",
        "C  •  BST Node Creation, Recursive Insert & Traversals",
        [
            "struct Node { int data; struct Node *left, *right; };",
            "struct Node* insert(struct Node* r, int x) {",
            "    if (!r) return newNode(x);",
            "    if (x < r->data) r->left = insert(r->left, x);",
            "    else if (x > r->data) r->right = insert(r->right, x);",
            "    return r;",
            "}",
            "void inorder(struct Node* r) {",
            '    if (r) { inorder(r->left); printf("%d ", r->data); inorder(r->right); }',
            "}",
            "// Delete Case 3 uses smallest node in right subtree:",
            "struct Node* minNode(struct Node* n) { while(n->left) n=n->left; return n; }",
        ],
        "Verified BST Output (50,30,70,20,40,60,80):",
        [
            [("Inorder: ", "green"), "Prints sorted sequence ", ("20 30 40 50 60 70 80", "green"), "."],
            [("Delete(30): ", "red"), "Replaced by successor 40 → Inorder becomes 20 40 50 60 70 80!"],
        ],
        verified["prac10_binary_tree_bst"],
        code_pt=11.8,
        notes="Matches Prac 10 verified C output directly.",
    )
    d7.add_diagram_slide(
        "Huffman Coding: Greedy Variable-Length Prefix Tree", "HUFFMAN CODING",
        diag["m7_huffman"],
        [("Huffman Rule: ", "teal"), "Repeatedly merge the ", ("2 lowest-frequency nodes", "red"), " from a Min-Heap ({a:5+b:9=14}, {c:12+d:13=25}, ...) — frequent char ", ("f:45 gets 1 bit (0)", "green"), ", rare ", ("a,b get 4 bits", "blue"), " with zero prefix ambiguity!"],
        mark="Huffman",
        notes="Every code word matches mod07_huffman verified Python run.",
    )
    d7.add_split(
        "Graph Concepts, Types & Memory Representations", "GRAPH BASICS",
        "Core Graph Terminology G = (V, E):",
        [
            [("Vertex & Edge: ", "blue"), "Vertices (nodes) linked by Directed (→) or Undirected edges."],
            [("Degree: ", "teal"), "Incident edges per node (Directed splits into ", ("In-Degree & Out-Degree", "teal"), ")."],
            [("Types: ", "green"), "Weighted vs Unweighted, Cyclic vs Acyclic, Connected vs Disconnected."],
        ],
        "Adjacency Matrix vs Adjacency List:",
        [
            [("Adjacency Matrix (V×V): ", "red"), "O(1) edge check, uses ", ("O(V²) space", "red"), " — best for ", ("Dense graphs", "blue"), "."],
            [("Adjacency List: ", "green"), "Each vertex stores neighbor list → uses ", ("O(V + E) space", "green"), " — best for ", ("Sparse graphs", "green"), "!"],
            [("Real Examples: ", "amber"), "Google Maps roads (Weighted), Web hyperlinks (Directed)."],
        ],
        mark="Graphs",
        notes="Contrast O(V²) matrix vs O(V+E) list clearly.",
    )
    d7.add_diagram_slide(
        "Graph Traversals: Breadth-First (BFS) vs Depth-First (DFS)", "BFS & DFS TRAVERSALS",
        diag["m7_graph"],
        [("Traversal Contrast (Start 0): ", "blue"), "BFS uses a ", ("FIFO Queue", "teal"), " visiting level-by-level (", ("0 1 2 3 4", "teal"), ", shortest unweighted hops); DFS uses a ", ("LIFO Stack / Recursion", "red"), " exploring deep (", ("0 1 3 4 2", "blue"), ", cycles/topological). Both take ", ("O(V + E)", "green"), "!"],
        notes="Matches Prac 11 verified BFS/DFS outputs.",
    )
    d7.add_code(
        "C Implementation: Graph BFS (Queue) & DFS (Recursion)", "C CODE • BFS & DFS",
        "C  •  Graph Traversals on 5-Vertex Adjacency Matrix",
        [
            "void bfs(int start, int V) {",
            "    int vis[10]={0}, q[20], f=0, r=0;",
            "    vis[start]=1; q[r++]=start;",
            "    while (f < r) {",
            "        int u = q[f++]; printf(\"%d \", u);",
            "        for (int v=0; v<V; v++)",
            "            if (adj[u][v] && !vis[v]) { vis[v]=1; q[r++]=v; }",
            "    }",
            "}",
            "void dfs(int u, int vis[], int V) {",
            '    vis[u]=1; printf("%d ", u);',
            "    for (int v=0; v<V; v++) if (adj[u][v] && !vis[v]) dfs(v, vis, V);",
            "}",
        ],
        "Visited Array Importance:",
        [
            [("Stop Infinite Loops: ", "red"), "Graphs contain cycles! Marking ", ("vis[v] = 1 upon Enqueue", "red"), " prevents duplicate pushes."],
            [("Applications: ", "green"), "BFS = shortest path/GPS; DFS = cycle detection & strongly connected parts."],
        ],
        verified["prac11_graph_bfs_dfs"],
        code_pt=11.6,
        notes="Highlight marking visited before enqueuing inside BFS.",
    )
    d7.add_diagram_slide(
        "Spanning Tree & Kruskal's Minimum Cost Spanning Tree", "MST • KRUSKAL",
        diag["m7_mst"],
        [("MST Properties: ", "blue"), "Connects all V vertices using ", ("exactly V − 1 edges (no cycles)", "teal"), "; Cayley's formula gives N^(N−2) spanning trees in complete graph. Kruskal sorts edges ascending & picks non-cyclic edges via ", ("Disjoint-Set (DSU)", "green"), " → ", ("Cost = 53", "red"), "!"],
        notes="Walk through Kruskal edges sorted 5, 6, 9, 10, 11, 12 from UNIT-7 cleanly.",
    )
    d7.add_split(
        "Prim's MST vs Kruskal's MST & Dijkstra's Shortest Path", "MST & SHORTEST PATH",
        "Prim's MST vs Kruskal's MST:",
        [
            [("Kruskal (Edge Greedy): ", "blue"), "Sorts all E edges (O(E log E)), uses DSU to skip cycles — ideal for ", ("Sparse graphs", "green"), "."],
            [("Prim (Vertex Greedy): ", "teal"), "Grows 1 connected tree outward via ", ("Min-Heap (priority_queue)", "teal"), " — ideal for ", ("Dense graphs", "blue"), "."],
        ],
        "Dijkstra's Shortest Path (No Negative Edges!):",
        [
            [("Goal: ", "red"), "Single-source shortest weighted paths from src to all vertices."],
            [("Greedy Relaxation: ", "green"), "If dist[u] + w(u,v) < dist[v], update dist[v] via Min-Heap."],
            [("UNIT-7 Example (src=0, V=5): ", "navy"), "Edges (0,1,4),(0,2,8),(1,4,6),(2,3,2),(3,4,10) → Shortest: ", ("0, 4, 8, 10, 10", "green"), "!"],
        ],
        notes="Ensure negative edge constraint of Dijkstra is explicitly emphasized!",
    )
    d7.add_split(
        "Module 7 Master Revision & Viva Preparation", "REVISION & VIVA",
        "Module 7 Summary Checkpoints:",
        [
            [("Binary Tree / BST: ", "blue"), "Inorder gives sorted BST keys; Delete 2-child node uses Inorder Successor."],
            [("Heap & Huffman: ", "teal"), "Min-Heap picks lowest freq pairs cleanly for prefix-free compression."],
            [("Graph Algos: ", "green"), "BFS (Queue, level) | DFS (Stack, deep) | Kruskal/Prim (MST) | Dijkstra (shortest path)."],
        ],
        "Top 3 Exam / Viva Questions:",
        [
            [("Q1. Why do Dijkstra's edges require weight ≥ 0? ", "red"), "Negative edges break the greedy assumption that popped shortest distance is final."],
            [("Q2. Edges in any Spanning Tree with V nodes? ", "blue"), "Always V - 1 acyclic edges."],
            [("Q3. How does Threaded BT skip recursion stack? ", "green"), "Replaces NULL child pointers with direct links to Inorder neighbor!"],
        ],
        mark="Wrap",
        notes="Complete Module 7 summary.",
    )
    d7.add_thank_you("MODULE 7 COMPLETE", "Next: Module 8 — Symbol Table, Hash Tables, Hash Functions & Collision Resolution")
    d7.save()

    build_ds_notes_pdf({
        "mod_num": "Module 7", "title": "Trees and Graphs",
        "subtitle": "Binary Trees, Traversals, Threaded BT, Heap, BST, Huffman Coding, BFS/DFS, Kruskal, Prim & Dijkstra",
        "weightage": "12 Hours | 25% Weightage",
        "sections": [
            {"badge": "Binary Trees & BST", "title": "Tree Types, Traversals & Binary Search Tree",
             "bullets": [
                 '<span class="kb">Traversals:</span> Inorder (L-Root-R = Sorted in BST), Preorder (Root-L-R), Postorder (L-R-Root).',
                 '<span class="kg">BST Deletion:</span> Leaf → remove; 1 child → bypass; 2 children → replace with <span class="kw">Inorder Successor</span>.',
                 '<span class="kb">Heap:</span> Complete tree in array (left <code>2i+1</code>, right <code>2i+2</code>); Heapify builds in O(n), Extract in O(log n).',
             ],
             "diagram": diag["m7_bst"]},
            {"badge": "Huffman Coding", "title": "Greedy Prefix-Free Compression Tree",
             "bullets": [
                 '<span class="kg">Prefix Property:</span> No codeword is prefix of another → unambiguous decoding.',
                 '<span class="kw">Example {a:5, b:9, c:12, d:13, e:16, f:45}:</span> Merges lowest pairs via Min-Heap → <code>f:0, c:100, d:101, e:111, a:1100, b:1101</code>.',
             ],
             "diagram": diag["m7_huffman"]},
            {"badge": "Graphs & MST", "title": "BFS, DFS, Kruskal MST, Prim MST & Dijkstra",
             "bullets": [
                 '<span class="kb">BFS (Queue) vs DFS (Stack):</span> Both run in <span class="kg">O(V + E)</span> on adjacency list; BFS finds fewest hops.',
                 '<span class="kw">MST (V-1 edges):</span> Kruskal sorts edges ascending via DSU (Cost = 53 below); Prim grows from start vertex via PQ.',
                 '<span class="kb">Dijkstra:</span> Non-negative single-source shortest path via edge relaxation + priority queue.',
             ],
             "diagram": diag["m7_mst"]},
        ],
        "quiz": [
            ("How many edges does a Minimum Spanning Tree of 7 vertices have?", "V - 1 = 6 edges, acyclic."),
            ("What condition must edges satisfy for Dijkstra's algorithm?", "All edge weights must be non-negative (>= 0)."),
            ("Why is Huffman coding called a Prefix Code?", "Only leaf nodes hold characters, so no character bit sequence can be a prefix of another."),
        ],
    }, os.path.join(p_dir, "MOD-07 - Trees and Graphs Notes.pdf"), tmp)

    # =========================================================================
    # MODULE 8: HASHING (04 Hrs | 10%)
    # =========================================================================
    d8 = DSDeck("Module 8", os.path.join(s_dir, "MOD-08 - Hashing - Slides.pptx"), 13)
    d8.add_cover(
        "SECE2221  •  SECTION II  •  MODULE 8",
        "Module 8: Hashing & Symbol Tables",
        [("Symbol Table ADT", "blue"), ", Hash Tables & Load Factor α, ", ("4 Hash Functions", "teal"), " + ", ("Collision Resolution & Linear Probing", "red")],
        [("Syllabus Ref", "SECE2221 • Mod 08 (04 Hrs, 10%)"), ("Course Outcome", "CO4: Hash Functions & Collision Handling"), ("Target Speed", "O(1) Average Key-Value Lookup")],
        "Welcome to Module 8: Compiler Symbol Tables, O(1) Hash Tables, Division/Mult/Mid-Square/Folding hashes, and Collision Resolution.",
    )
    d8.add_roadmap("Module 8 Lecture Roadmap", "MOD-08 OUTLINE", [
        ("Symbol Table ADT & Compilers (Slides 3–4)", "Identifier attributes (name, type, scope, addr) across 6 compiler phases", "SymTab"),
        ("Hash Table, Load Factor & Rules (Slides 5–6)", "Key→Index mapping, α = n/m, and 6 properties of good hash functions", "HashBase"),
        ("4 Hash Function Techniques (Slides 7–8)", "Division, Multiplication, Mid-Square & Folding with exact calculations", "HashFuncs"),
        ("Collisions, Probing & Comparison (Slides 9–13)", "Chaining vs Linear/Quadratic/Double hashing, C code & CO4 Viva", "Collisions"),
    ], "Module 8 roadmap.")
    d8.add_split(
        "Symbol Table ADT & Its Role Across 6 Compiler Phases", "SYMBOL TABLE ADT",
        "What Is a Symbol Table?",
        [
            [("Compiler Dictionary ADT: ", "blue"), "Maps variable/function names to ", ("Name, Type, Scope & Address", "teal"), "."],
            [("Example Entry: ", "green"), "x | int | Local | 2000", " — queried constantly during compilation!"],
            [("Importance: ", "red"), "Enables fast error detection, scope rules & type checking."],
        ],
        "Used in All 6 Compiler Phases (Mod 8):",
        [
            [("1–2. Lexical & Syntax: ", "blue"), "Inserts identifiers, data types, dimensions & line numbers."],
            [("3. Semantic Analysis: ", "red"), "Verifies assignment ", ("type compatibility", "red"), " via lookup."],
            [("4–6. ICG, Opt & Target: ", "green"), "Allocates temporary variables, registers & final addresses."],
        ],
        mark="SymTab",
        notes="Bridge Compiler Symbol Tables directly to why Hash Tables are chosen underneath.",
    )
    d8.add_split(
        "Hash Tables, Load Factor (α) & Hash Properties", "HASH CONCEPTS",
        "How O(1) Hash Tables Work:",
        [
            [("3 Components: ", "blue"), "Key → ", ("Hash Function h(k)", "red"), " → Hash Table Slot."],
            [("Load Factor α = n / m: ", "teal"), "Items stored (n) ÷ Table size (m). High α causes ", ("more collisions & slower search", "red"), "!"],
            [("Rehashing Fix: ", "green"), "Resize table (typically 2× size) when α > 0.70–0.75."],
        ],
        "Properties of a Good Hash Function:",
        [
            [("1. Deterministic: ", "blue"), "Same key ALWAYS yields exact same index."],
            [("2. Fast & Fixed Size: ", "teal"), "O(1) math returning valid index in [0, m-1]."],
            [("3. Uniform Distribution: ", "green"), "Spreads keys evenly across slots to avoid clustering."],
            [("4. Avalanche & Resistance: ", "amber"), "Tiny input change shifts hash drastically (vital in SHA-256)."],
        ],
        mark="HashBase",
        notes="Explain Load Factor alpha clearly.",
    )
    d8.add_quad_slide(
        "Four Classic Hash Function Techniques (With Examples)", "HASH FUNCTIONS",
        [
            ("1. Division Method (Most Popular)", [
                [("Formula: ", "blue"), "h(k) = k mod m  (choose ", ("m as a prime number", "green"), ")."],
                [("Ex: ", "teal"), "k = 12345, m = 95 → 12345 mod 95 = ", ("90", "red"), " | 1276 mod 11 = ", ("0", "green"), "."],
            ]),
            ("2. Multiplication Method", [
                [("Formula: ", "teal"), "h(k) = floor( m × ((k × A) mod 1) ), where 0 < A < 1."],
                [("Ex: ", "blue"), "k=12345, A=0.35784, m=100 → floor(100 × 0.5348) = ", ("53", "green"), "."],
            ]),
            ("3. Mid-Square Method", [
                [("Steps: ", "green"), "Square the key k², then extract ", ("middle digits", "green"), "."],
                [("Ex: ", "red"), "k = 60 → 60² = 3600 → middle 2 digits = ", ("60", "red"), "!"],
            ]),
            ("4. Folding Method", [
                [("Steps: ", "amber"), "Split key into equal chunks → sum chunks → mod m."],
                [("Ex: ", "blue"), "12345 → 12 + 34 + 5 = ", ("51", "green"), " → mod m."],
            ]),
        ],
        mark="HashFuncs",
        notes="Verify every numerical example from Module8.docx / UNIT-8 cleanly.",
    )
    d8.add_diagram_slide(
        "Collision Resolution: Separate Chaining vs Linear Probing", "COLLISION VISUAL",
        diag["m8_hashing"],
        [("Collision Rule: ", "red"), "When two keys map to the same slot (e.g., 15 & 25 mod 5 = 0), ", ("Separate Chaining", "blue"), " appends to a bucket linked list, while ", ("Linear Probing", "teal"), " probes next free array slot ", ("(h(k) + i) % n", "green"), "."],
        mark="Collisions",
        notes="Both Chaining and Linear Probing values match our verified Python run!",
    )
    d8.add_split(
        "Open Addressing: Linear, Quadratic & Double Hashing", "OPEN ADDRESSING",
        "1. Linear Probing vs 2. Quadratic Probing:",
        [
            [("Linear Probing: ", "blue"), "h(k, i) = (h(k) + i) % n — simple & cache-friendly, but suffers ", ("Primary Clustering", "red"), " (long occupied runs grow!)."],
            [("Quadratic Probing: ", "teal"), "h(k, i) = (h(k) + i²) % n — jumps H+1, H+4, H+9 to avoid primary clusters (may fail to probe empty slots if m isn't prime)."],
        ],
        "3. Double Hashing (Best Distribution!):",
        [
            [("Formula: ", "green"), "h(k, i) = (h₁(k) + i × h₂(k)) % n."],
            [("Rule for h₂(k): ", "red"), "Must NEVER return 0! E.g. h₁(k) = k mod 7, ", ("h₂(k) = 1 + (k mod 5)", "green"), "."],
            [("Benefit: ", "amber"), "Two keys colliding at h₁ jump by different strides h₂ → eliminates primary & secondary clustering!"],
        ],
        notes="Trace 22, 30, 50 mod 7 (Quadratic) and Double Hashing rules.",
    )
    d8.add_code(
        "C Program: Hash Table Insertion Using Linear Probing", "C CODE • HASHING",
        "C  •  Open-Addressed Linear Probing (m = 7)",
        [
            "#include <stdio.h>",
            "#define M 7",
            "int main() {",
            "    int ht[M]; for (int i=0; i<M; i++) ht[i] = -1;",
            "    int keys[] = {50, 700, 76, 85, 92, 73};",
            "    for (int k=0; k<6; k++) {",
            "        int idx = keys[k] % M;",
            "        while (ht[idx] != -1) idx = (idx + 1) % M; // Linear Probe",
            "        ht[idx] = keys[k];",
            "    }",
            '    for (int i=0; i<M; i++) printf("[%d]=%d  ", i, ht[i]);',
            "    return 0;",
            "}",
        ],
        "Trace of Collisions (h(k) = k % 7):",
        [
            [("Direct Hits: ", "green"), "50→1, 700→0, 76→6."],
            [("Probing Hits: ", "red"), "85%7=1(full)→", ("2", "red"), "; 92%7=1→2→", ("3", "red"), "; 73%7=3→", ("4", "red"), "!"],
        ],
        "[0]=700 [1]=50 [2]=85 [3]=92 [4]=73 [5]=-1 [6]=76",
        code_pt=11.8,
        notes="Exact verified output from ds_verify_c_programs.py.",
    )
    d8.add_table_slide(
        "Comparison of Collision Resolution Techniques (CO4)", "COMPARISON TABLE",
        [
            ["Method", "Space & Strategy", "Pros", "Cons"],
            [[("Separate Chaining", 14.0, True, HL_BLUE)], "Linked lists per bucket", "Never fills up; simple delete; α > 1 allowed", "Extra pointer RAM; cache misses"],
            [[("Linear Probing", 14.0, True, HL_TEAL)], "(h(k) + i) % n in-table", "Best CPU cache locality; zero pointers", [("Primary clustering slows searches", 14.0, True, HL_RED)]],
            [[("Quadratic Probing", 14.0, True, HL_GREEN)], "(h(k) + i²) % n", "Eliminates primary clustering", "Secondary clustering; m must be prime"],
            [[("Double Hashing", 14.0, True, RGBColor(180, 83, 9))], "(h₁ + i·h₂) % n", "Best uniform distribution; O(1) avg", "Requires evaluating 2 hash functions"],
        ],
        [2.35, 2.55, 3.85, 3.48],
        [("Tombstone Rule in Open Addressing: ", "red"), "Never reset a deleted slot back to -1 in Linear Probing — mark it ", ("DELETED", "red"), " so probes for later keys don't stop prematurely!"],
        mark="Wrap",
        notes="Add the tombstone deletion detail so students understand open-addressing search correctness.",
    )
    d8.add_split(
        "Module 8 Summary & CO4 Viva Questions", "REVISION & VIVA",
        "Key Formulae & Takeaways:",
        [
            [("Average Speed: ", "green"), "O(1) Insert/Search/Delete when Load Factor α stays low."],
            [("Division Choice: ", "blue"), "Choose table size m prime not close to 2ⁿ."],
            [("Applications: ", "teal"), "Compiler Symbol Tables, DB Hash Indexes, Bloom Filters & Cryptography."],
        ],
        "Top 3 CO4 Viva Questions:",
        [
            [("Q1. What is Primary Clustering? ", "red"), "In Linear Probing, colliding keys form long contiguous occupied blocks that keep growing."],
            [("Q2. Why must secondary hash h₂(k) never equal 0? ", "blue"), "If h₂(k)=0, (h₁ + i·0) stays stuck probing the same full slot forever!"],
            [("Q3. Chaining vs Open Addressing when table gets full? ", "green"), "Chaining handles α > 1 gracefully; Open Addressing MUST stop at α ≤ 1."],
        ],
        notes="Wrap up Module 8 cleanly.",
    )
    d8.add_thank_you("MODULE 8 COMPLETE", "Next: Module 9 — AVL, 2-3, 2-3-4, Red-Black, B/B+, Splay, DST & Tries")
    d8.save()

    build_ds_notes_pdf({
        "mod_num": "Module 8", "title": "Hashing",
        "subtitle": "Symbol Table ADT, Hash Tables, Load Factor, Division/Mult/Mid-Square/Folding & Collision Resolution",
        "weightage": "04 Hours | 10% Weightage",
        "sections": [
            {"badge": "Symbol Table & Hash", "title": "Symbol Table ADT & Hash Function Methods",
             "bullets": [
                 '<span class="kb">Symbol Table:</span> Compiler ADT tracking variable Name, Type, Scope &amp; Memory Address across all 6 compilation phases.',
                 '<span class="kg">4 Hash Functions:</span> Division (<code>k mod m</code> prime), Multiplication (<code>floor(m(kA mod 1))</code>), Mid-Square (middle digits of <code>k²</code>), Folding (sum chunks mod m).',
                 '<span class="kw">Load Factor α = n / m:</span> Keep α &lt; 0.75 via rehashing to preserve O(1) lookup.',
             ]},
            {"badge": "Collisions", "title": "Separate Chaining vs Open Addressing (Probing)",
             "bullets": [
                 '<span class="kb">Separate Chaining:</span> Bucket linked lists — handles α &gt; 1, uses pointer RAM.',
                 '<span class="kw">Open Addressing:</span> Linear <code>(h+i)%n</code> (primary clustering), Quadratic <code>(h+i²)%n</code>, Double Hashing <code>(h1 + i·h2)%n</code>.',
             ],
             "diagram": diag["m8_hashing"]},
            {"badge": "C Example", "title": "Linear Probing in C",
             "code": {"title": "Linear Probing Insert (M = 7)",
                      "body": "int idx = key % M;\nwhile(ht[idx] != -1) idx = (idx + 1) % M;\nht[idx] = key;",
                      "output": "Keys {50, 700, 76, 85, 92, 73} -> [700, 50, 85, 92, 73, -1, 76]"}},
        ],
        "quiz": [
            ("Why should table size m be prime in Division hashing?", "Reduces systematic collisions when keys share common factors with powers of 2 or 10."),
            ("Compare Primary Clustering vs Secondary Clustering.", "Linear probing merges chains into Primary Clusters; Quadratic probing only collides keys with identical initial hash (Secondary)."),
        ],
    }, os.path.join(p_dir, "MOD-08 - Hashing Notes.pdf"), tmp)

    # =========================================================================
    # MODULE 9: ADVANCED SEARCH STRUCTURES (04 Hrs | 07%)
    # =========================================================================
    d9 = DSDeck("Module 9", os.path.join(s_dir, "MOD-09 - Advanced Search Structures - Slides.pptx"), 15)
    d9.add_cover(
        "SECE2221  •  SECTION II  •  MODULE 9",
        "Module 9: Advanced Search Structures",
        [("AVL & Red-Black Trees", "blue"), ", ", ("2-3, 2-3-4, B-Tree & B+ Trees", "teal"), " + ", ("Splay Trees, DST & Tries", "red")],
        [("Syllabus Ref", "SECE2221 • Mod 09 (04 Hrs, 7%)"), ("Balanced Bound", "Guaranteed O(log n) Height"), ("Real Systems", "DB Indexes (B+), C++ Maps (RB), Autocomplete (Trie)")],
        "Welcome to Module 9 (Final Unit): self-balancing search trees, disk-friendly B/B+ trees, cache-friendly Splay trees, and prefix Tries.",
    )
    d9.add_roadmap("Module 9 Lecture Roadmap", "MOD-09 OUTLINE", [
        ("AVL & Red-Black Trees (Slides 3–5)", "Balance Factor {-1,0,+1}, LL/RR/LR/RL rotations & Red-Black 5 properties", "AVL"),
        ("2-3 & 2-3-4 Multi-Way Trees (Slides 6–7)", "Balanced 2/3/4-nodes, bottom-up vs top-down splits", "Multi"),
        ("B-Trees, B+ Trees & Splay (Slides 8–10)", "Disk block indexing, leaf-linked B+ range queries & Splay Zig/Zag", "BTree"),
        ("DST, Tries, Compare & Viva (Slides 11–15)", "Bit-wise DST, Trie prefix diagram, Master Table & Closing", "Trie"),
    ], "Module 9 roadmap.")
    d9.add_split(
        "AVL Trees: Balance Factor & Strictly Balanced BST", "AVL TREES",
        "Why Standard BST Fails & How AVL Fixes It:",
        [
            [("BST Skew Problem: ", "red"), "Inserting sorted keys {10, 20, 30, 40} creates an ", ("O(n) skewed chain", "red"), "!"],
            [("AVL Rule (Adelson-Velsky & Landis): ", "blue"), "Every node tracks Balance Factor ", ("BF = H(Left) − H(Right)", "blue"), "."],
            [("Valid Range: ", "green"), "BF MUST stay in ", ("{-1, 0, +1}", "green"), " — guarantees O(log n) worst-case height!"],
        ],
        "When Rebalancing Triggers (BF = ±2):",
        [
            [("LL Case (BF = +2, Left-Left): ", "blue"), "Single ", ("Clockwise Right", "blue"), " rotation."],
            [("RR Case (BF = -2, Right-Right): ", "teal"), "Single ", ("Anti-Clockwise Left", "teal"), " rotation."],
            [("LR Case (BF = +2, Left-Right): ", "green"), "Double rotation = RR(child) + LL(parent)."],
            [("RL Case (BF = -2, Right-Left): ", "red"), "Double rotation = LL(child) + RR(parent)."],
        ],
        mark="AVL",
        notes="Contrast single rotations (LL/RR) vs bent double rotations (LR/RL).",
    )
    d9.add_diagram_slide(
        "Visual: All Four AVL Rotations (LL, RR, LR, RL)", "AVL ROTATIONS",
        diag["m9_avl"],
        [("Rotation Trick (H, I, J, B, A): ", "teal"), "Insert B between A and C (LR/RL) vs outside A-B-C (LL/RR) — the ", ("middle value in sorted order ALWAYS rises to become root B", "green"), "!"],
        notes="Share that handy exam check: whichever of A,B,C is middle alphabetically becomes the rotated parent!",
    )
    d9.add_split(
        "Red-Black Trees vs AVL Trees (Self-Balancing BSTs)", "RED-BLACK TREES",
        "Five Properties of a Red-Black Tree:",
        [
            [("1. Color Bit: ", "red"), "Every node is colored either ", ("RED or BLACK", "red"), "."],
            [("2. Root & NIL Leaves: ", "navy"), "Root and all external NIL leaves are strictly BLACK."],
            [("3. No Double Red: ", "red"), "A RED node CANNOT have a RED parent or RED child."],
            [("4. Black-Height Rule: ", "teal"), "Every path from root to NIL contains the ", ("same count of BLACK nodes", "green"), "!"],
        ],
        "AVL vs Red-Black Tradeoff:",
        [
            [("AVL (More Rigid): ", "blue"), "Shorter height (~1.44 log n) → ", ("faster lookups", "blue"), ", more rotations on delete."],
            [("Red-Black (More Relaxed): ", "red"), "At most 2–3 rotations per insert/delete (O(1) amortized fix) → powers ", ("C++ std::map & Linux CFS", "green"), "!"],
        ],
        notes="Students love knowing std::map and Java TreeMap use Red-Black trees underneath!",
    )
    d9.add_split(
        "2-3 Trees & 2-3-4 Trees (Perfectly Height-Balanced)", "2-3 & 2-3-4 TREES",
        "2-3 Tree (B-Tree of Order 3):",
        [
            [("2-Node vs 3-Node: ", "blue"), "1 key + 2 children  OR  2 keys + 3 children."],
            [("Balanced Depth: ", "green"), "ALL leaves sit at the exact same level!"],
            [("Insert Split Rule: ", "teal"), "Overfull 3-node splits median upward into parent (grows from root!)."],
        ],
        "2-3-4 Tree Example {10, 20, 30, 40, 50, 60}:",
        [
            [("Insert 10, 20, 30: ", "blue"), "Root fills cleanly as 4-node [10 | 20 | 30]."],
            [("Before Insert 40: ", "red"), "Pre-split 4-node → Root becomes [20], children [10] & [30, 40]."],
            [("After 50, 60: ", "green"), "[30,40,50] splits pushing 40 up → Root [20 | 40] + leaves [10],[30],[50,60]!"],
        ],
        mark="Multi",
        notes="Walk through UNIT-9's exact {10..60} insertion trace cleanly.",
    )
    d9.add_split(
        "B-Trees vs B+ Trees (Database & File Indexing)", "B-TREE & B+ TREE",
        "B-Tree (Multi-Way Disk Index of Order m):",
        [
            [("High Fan-Out: ", "blue"), "Each disk page node holds dozens/hundreds of sorted keys (", ("height ≈ 3–4 for billions!", "green"), ")."],
            [("Data Placement: ", "teal"), "Keys & record pointers appear in BOTH internal and leaf nodes."],
            [("Order m Limits: ", "navy"), "Non-root internal nodes have ceil(m/2)..m children."],
        ],
        "B+ Tree (Why SQL Databases Prefer It!):",
        [
            [("Leaves Only Hold Data: ", "green"), "Internal nodes store ", ("routing keys only", "blue"), " → fits even MORE children per disk block!"],
            [("Linked Leaf Chain (Pnext): ", "red"), "All leaf blocks are linked sequentially like a DLL → blazing fast ", ("SQL BETWEEN range queries", "green"), "!"],
        ],
        mark="BTree",
        notes="Explain B-Tree vs B+ Tree clearly using SQL range-scan intuition.",
    )
    d9.add_split(
        "Splay Trees: Self-Adjusting Amortized BST", "SPLAY TREES",
        "How Splay Trees Work (Sleator & Tarjan, 1985):",
        [
            [("Move-to-Root (Splaying): ", "teal"), "Every search, insert, or delete rotates the accessed node all the way up to Root!"],
            [("6 Rotation Cases: ", "blue"), "Zig (R), Zag (L), Zig-Zig (RR), Zag-Zag (LL), Zig-Zag (RL), Zag-Zig (LR)."],
            [("Complexity: ", "green"), "O(log n) amortized time — no balance factor or color bit needed!"],
        ],
        "When to Use (vs When NOT to Use):",
        [
            [("Best For: ", "green"), "CPU/DNS Caches & 80/20 workloads where recent keys are queried repeatedly."],
            [("Limitation: ", "red"), "Single operation can hit ", ("O(n) worst case", "red"), " → unsafe for hard real-time systems!"],
        ],
        notes="Cover all 6 rotation names and amortized cache advantage from UNIT-9.",
    )
    d9.add_split(
        "Digital Search Trees (DST) & Tries (Prefix Trees)", "DST & TRIES",
        "Digital Search Tree (Bit-by-Bit Binary Branching):",
        [
            [("Bit Routing: ", "blue"), "Convert integer key to binary: bit ", ("0 → Left", "teal"), ", bit ", ("1 → Right", "red"), "."],
            [("Example Keys {4, 5, 6}: ", "green"), "4=(100), 5=(101), 6=(110) → Root → 1 → 0 → {4(0), 5(1)}!"],
            [("Update/Delete: ", "navy"), "Follow bits downward; supports lazy deletion or leaf pruning."],
        ],
        "Tries (String Prefix Search Trees):",
        [
            [("Edge = Character: ", "teal"), "Each node holds array child[26] + ", ("wordEnd flag", "green"), "."],
            [("Speed O(L): ", "green"), "Search/Insert/Prefix depends ONLY on word length L (even with 1,000,000 words!)."],
            [("Real Apps: ", "amber"), "Search engine autocomplete, spell checkers, IP routing."],
        ],
        mark="Trie",
        notes="Show exact {4, 5, 6} DST bit example from UNIT-9 S70.",
    )
    d9.add_diagram_slide(
        "Visual: Trie Prefix Tree Storing \"and\", \"ant\", \"dad\"", "TRIE PREFIX TREE",
        diag["m9_trie"],
        [("Trie Advantage: ", "green"), "\"and\" & \"ant\" share prefix nodes root→a→n; ", ("Prefix search \"da\"", "blue"), " stops after 2 hops returning True, while ", ("wordEnd=1 (*)", "teal"), " marks valid complete words!"],
        notes="Trace Insert('and'), Insert('ant'), Search('dad'), Prefix('da') matching UNIT-9.",
    )
    d9.add_table_slide(
        "Master Comparison: Advanced Search Structures", "COMPARISON TABLE",
        [
            ["Structure", "Search / Insert", "Balancing Rule", "Primary Real-World Use"],
            [[("AVL Tree", 14.0, True, HL_BLUE)], "O(log n) strict", "BF in {-1, 0, +1}", "Read-heavy in-memory lookups"],
            [[("Red-Black Tree", 14.0, True, HL_RED)], "O(log n) strict", "Color + Black-height", "C++ std::map, Linux kernel scheduler"],
            [[("B-Tree / B+ Tree", 14.0, True, HL_GREEN)], "O(log_m n) disk", "Split/Merge m-way", "MySQL/PostgreSQL DB & NTFS/ext4"],
            [[("Splay Tree", 14.0, True, HL_TEAL)], "O(log n) amort.", "Splay accessed to root", "Caches & garbage collectors"],
            [[("Trie / DST", 14.0, True, RGBColor(180, 83, 9))], "O(L) key length", "Bit / Char prefix tree", "Autocomplete, Dictionaries, IP Routers"],
        ],
        [2.30, 2.25, 2.85, 4.83],
        [("Full-Course Capstone Takeaway: ", "teal"), "Choosing between Hash Tables (O(1) exact), B+ Trees (O(log n) sorted range), and Tries (O(L) string prefix) separates strong engineers!"],
        notes="Unify the whole 9-module DS course cleanly.",
    )
    d9.add_split(
        "Module 9 Summary & Final Course Viva Q&A", "REVISION & VIVA",
        "Key Exam Highlights (Module 9):",
        [
            [("AVL vs RB: ", "blue"), "AVL balances strictly (more rotations); RB allows 2× height diff (fewer rotations)."],
            [("B vs B+: ", "teal"), "B+ stores records in linked leaves only for superior range scans."],
            [("Trie Speed: ", "green"), "O(L) where L is word length — independent of dictionary size N!"],
        ],
        "Top 3 Module 9 Viva Questions:",
        [
            [("Q1. Double rotation for Left-Right (LR) imbalance? ", "blue"), "RR rotation on child subtree followed by LL rotation on root."],
            [("Q2. Why do databases prefer B+ Tree over B-Tree? ", "green"), "Smaller internal nodes give huge fan-out + linked leaves avoid backtracking on range queries."],
            [("Q3. Main weakness of Splay Trees? ", "red"), "No strict height guarantee — one worst-case operation can take O(n)."],
        ],
        notes="Final Module 9 viva Q&A.",
    )
    d9.add_thank_you("MODULE 9 COMPLETE • SECE2221", "All 9 Data Structures Lecture Modules Complete! Next: Practicals 1–11")
    d9.save()

    build_ds_notes_pdf({
        "mod_num": "Module 9", "title": "Advanced Search Structures",
        "subtitle": "AVL Trees, 2-3 & 2-3-4 Trees, Red-Black Trees, B/B+ Trees, Splay Trees, Digital Search Trees & Tries",
        "weightage": "04 Hours | 07% Weightage",
        "sections": [
            {"badge": "Balanced BSTs", "title": "AVL Rotations & Red-Black Properties",
             "bullets": [
                 '<span class="kb">AVL Tree:</span> Enforces Balance Factor <code>H(L) - H(R)</code> in <code>{-1, 0, +1}</code> via <b>LL</b> (Right), <b>RR</b> (Left), <b>LR</b> (RR+LL), and <b>RL</b> (LL+RR) rotations.',
                 '<span class="kw">Red-Black Tree:</span> Black root, no two consecutive RED nodes, equal black-height on all root-to-NIL paths → powers C++ <code>std::map</code>.',
             ],
             "diagram": diag["m9_avl"]},
            {"badge": "Disk & Adaptive Trees", "title": "2-3, 2-3-4, B-Tree, B+ Tree & Splay Trees",
             "bullets": [
                 '<span class="kg">B-Tree vs B+ Tree:</span> Both are height-balanced m-way disk trees; B+ Tree stores record pointers ONLY in linked leaf pages (<code>Pnext</code>) for fast range scans.',
                 '<span class="kb">Splay Tree:</span> Self-adjusting BST bringing accessed node to root via Zig/Zag splays (<code>O(log n)</code> amortized cache speed).',
             ]},
            {"badge": "Strings & Bits", "title": "Digital Search Trees (DST) & Tries",
             "bullets": [
                 '<span class="kb">DST:</span> Branches bit-by-bit (0→Left, 1→Right) for keys like <code>{4:100, 5:101, 6:110}</code>.',
                 '<span class="kg">Trie (Prefix Tree):</span> Branches by character in <b>O(L)</b> time — supports autocomplete &amp; spell check independently of dictionary size.',
             ],
             "diagram": diag["m9_trie"]},
        ],
        "quiz": [
            ("What rotation sequence resolves an LR imbalance in an AVL tree?", "First apply RR (left rotation) on the left child, then LL (right rotation) on the unbalanced ancestor."),
            ("Why are B+ Tree internal nodes able to hold more keys than B-Tree nodes?", "B+ Tree internal nodes store only routing keys without bulky data/record pointers."),
            ("What does wordEnd = 1 indicate inside a Trie node?", "That the character path from the root down to this node forms a complete inserted dictionary word."),
        ],
    }, os.path.join(p_dir, "MOD-09 - Advanced Search Structures Notes.pdf"), tmp)


if __name__ == "__main__":
    run_modules_6_to_9()
