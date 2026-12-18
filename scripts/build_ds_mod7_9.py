"""Build detailed beginner-to-advanced Lecture PPTXs and A4 Notes PDFs for DS Modules 7, 8, and 9."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ds_engine_pptx import (
    DSDeck,
    NAVY,
    TEAL,
    ACCENT_BLUE,
    GREEN_NODE,
    LIGHT_AMBER_BG,
    LIGHT_BLUE_BG,
    LIGHT_GREEN_BG,
    LIGHT_GREY_BG,
    LIGHT_RED_BG,
    LIGHT_TEAL_BG,
    HL_RED,
)
from ds_engine_notes import build_ds_notes_pdf
from ds_svg_diagrams import build_all_svgs

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DS = os.path.join(ROOT, "output", "DS", "Lecture")
TEMP_DIR = os.path.join(ROOT, "temp")

with open(os.path.join(TEMP_DIR, "ds_verified_outputs.json"), "r", encoding="utf-8") as _f:
    VERIFIED = json.load(_f)


# ==============================================================================
# MODULE 7: TREES AND GRAPHS (~38 SLIDES — 25% WEIGHTAGE)
# ==============================================================================
def build_mod7(svgs: dict[str, str]):
    out_pptx = os.path.join(OUT_DS, "Slides", "MOD-07 - Trees and Graphs - Slides.pptx")
    out_pdf = os.path.join(OUT_DS, "PDFs", "MOD-07 - Trees and Graphs Notes.pdf")
    d = DSDeck("Module 7", out_pptx, 38)

    # S1: Cover
    d.add_cover(
        "MODULE 7  |  12 HRS  |  25% WEIGHT",
        "Trees, BSTs, Heaps, Huffman & Graphs",
        [
            "From ", ("Trees & Threaded BT", "blue"), " to ",
            ("BST, Heaps & Huffman", "teal"), " and ", ("BFS, DFS, MST & Dijkstra", "red"),
        ],
        [
            ("Hierarchical Trees", "BT, General->Binary, Threaded, BST & Heaps"),
            ("Greedy Compression", "Variable-Length Huffman Prefix Trees"),
            ("Graph Algorithms", "BFS, DFS, Kruskal/Prim MST & Dijkstra"),
        ],
        "Module 7 carries 25% of total syllabus weightage (12 hours). Emphasize both structural invariants and step-by-step traces.",
    )

    # S2: Roadmap
    d.add_roadmap(
        "Module 7 Lecture Roadmap (25% Weightage)",
        "NAVIGATION",
        [
            ("1. Tree Basics & Conversions", "Terminology, array/linked reps, BT types & General->Binary", "SEC1"),
            ("2. Traversals & Threaded BT", "Pre/In/Post/Level, rebuild from In+Pre & Threaded O(1) stack", "SEC2"),
            ("3. BST, Deletion & Heaps", "O(h) Search/Insert, 3 Delete cases & Max-Heap / HeapSort", "SEC3"),
            ("4. Huffman Greedy Coding", "Optimal prefix-free binary tree & bit savings calculation", "SEC4"),
            ("5. Graphs, BFS & DFS", "Directed/Weighted graphs, Adj Matrix/List & Queue/Stack walks", "SEC5"),
            ("6. MST (Kruskal/Prim) & Dijkstra", "Disjoint Set Union, Prim heap & greedy shortest-path relaxation", "SEC6"),
        ],
        "Preview all six sections of Module 7.",
    )

    # S3: Story Hero
    d.add_story_hero_slide(
        "Real-Life Stories: File Folders vs City Networks",
        "INTUITION BUILDER",
        "Hierarchies Without Cycles (Trees) vs General Connections (Graphs)",
        [
            "Your laptop's ", ("C:\\ > Users > Projects", "blue"),
            " folder hierarchy strictly flows top-down with ", ("ZERO cycles", "red"),
            " — that is a ", ("Tree", "teal"), ". Meanwhile, ", ("Google Maps city roads & Instagram followers", "green"),
            " form two-way loops and shortcuts — that is a ", ("Graph", "blue"), "!",
        ],
        [
            ("Binary Search Trees", [
                ["Find 1 word in 1,000,000 entries in ~", ("20 comparisons", "green"), "."],
                ["Powers sorted dictionaries & databases."],
            ]),
            ("ZIP / JPEG Compression", [
                ["Huffman trees shrink frequent bytes ('e', ' ') to ", ("1–3 bits", "teal"), "."],
                ["Saves 30–70% internet bandwidth daily!"],
            ]),
            ("Fiber Cables & GPS", [
                ["Minimum cable cost across cities = ", ("Kruskal / Prim MST", "blue"), "."],
                ["Fastest route home = ", ("Dijkstra Shortest Path", "red"), "!"],
            ]),
        ],
        "Ground Trees vs Graphs in everyday file systems, ZIP files, and Maps.",
        mark="SEC1",
    )

    # S4: Tree Terminology
    d.add_split(
        "Tree Fundamentals & Essential Terminology",
        "TREE BASICS",
        "Structural Node Roles",
        [
            [("Root:", "red"), " Unique top ancestor with no parent (depth = 0)."],
            [("Edge / Link:", "blue"), " Directed connection (parent -> child). Exact edges in N-node tree = ", ("N - 1", "green"), "!"],
            [("Parent / Child / Siblings:", "teal"), " Nodes sharing the same parent are Siblings."],
            [("Leaf vs Internal:", "navy"), " Leaf has degree = 0 (no children); Internal has >= 1 child."],
        ],
        "Key Tree Metrics to Distinguish",
        [
            [("Degree of Node:", "blue"), " Count of its direct children (Degree of Tree = max node degree)."],
            [("Depth of Node:", "teal"), " Edges downward from ", ("Root to Node", "blue"), " (Root = 0)."],
            [("Height of Node:", "red"), " Longest edges downward from ", ("Node to a Leaf", "red"), " (Leaf = 0)."],
            [("Subtree & Forest:", "green"), " A Forest is disjoint trees remaining when Root is deleted!"],
        ],
        notes="Clarify Depth (measured from Root down) vs Height (measured from Leaf up).",
    )

    # S5: Binary Tree Properties & Bounds
    d.add_split(
        "Binary Trees: Mathematical Bounds & Representations",
        "BINARY TREE MATH",
        "Four Essential Exam Formulas",
        [
            ["Max nodes at level k (root level 0): ", ("2ᵏ", "blue"), "."],
            ["Max nodes in Binary Tree of height h: ", ("2^(h+1) - 1", "green"), "."],
            ["Minimum height with N nodes: ", ("floor(log₂ N)", "teal"), "."],
            ["Strict Binary Tree (0 or 2 children): ", ("Leaves = Internal Nodes + 1", "red"), "!"],
        ],
        "Two Physical Representations in C",
        [
            [("1. Array Rep (Complete / Heap):", "blue"), " Root at 0, left = 2i + 1, right = 2i + 2, parent = (i-1)/2."],
            [("2. Linked Rep (General BT/BST):", "teal"), " struct TNode { int data; struct TNode *left, *right; };"],
            ["Warning: Array rep wastes huge RAM on ", ("Skewed trees", "red"), "!"],
        ],
        notes="Show that a right-skewed chain of height 20 would require 2^21 array slots for just 21 nodes!",
    )

    # S6: Visual SVG Binary Tree Types & General -> Binary
    d.add_diagram_slide(
        "Binary Tree Types & General-to-Binary Conversion",
        "VISUAL TAXONOMY",
        svgs["m7_tree_types"],
        [
            ("Structural Contrast: ", "navy"), ("Complete BT", "green"), " stays compact (2i+1 heap map); ",
            ("Skewed BT", "red"), " degrades search to O(n); Right-panel converts ANY multi-child ",
            ("General Tree", "teal"), " into Binary using ", ("Left = First Child, Right = Next Sibling", "blue"), "!",
        ],
        notes="Trace General Tree A->{B,C,D} transforming into A.left=B, B.right=C, C.right=D cleanly.",
    )

    # S7: Binary Tree Types Breakdown
    d.add_quad_slide(
        "Four Binary Tree Types at a Glance",
        "BT VARIANTS",
        [
            ("1. Full / Strict Binary Tree", [
                ["Every node has ", ("0 or 2 children", "blue"), " — never 1."],
                ["Used in Expression Trees & Huffman coding trees."],
            ]),
            ("2. Complete Binary Tree", [
                ["All levels full except possibly last, filled ", ("strictly left-to-right", "green"), "."],
                ["Backbone of Array Binary Heaps (0 gaps!)."],
            ]),
            ("3. Perfect Binary Tree", [
                ["All internals have 2 children AND all leaves share ", ("exact same depth", "teal"), "."],
                ["Contains exactly 2^(h+1) - 1 nodes."],
            ]),
            ("4. Degenerate / Skewed Tree", [
                ["Every parent has only 1 child (behaves like an SLL!)."],
                ["Height becomes n - 1 -> ", ("O(n) search disaster", "red"), "!"],
            ]),
        ],
        notes="Review all four standard binary tree definitions cleanly.",
    )

    # S8: Tree Traversals
    d.add_three_col_slide(
        "Binary Tree Traversals: DFS (3) vs Level-Order BFS",
        "TRAVERSALS",
        [
            ("Depth-First Orders (Recursive)", [
                [("Preorder (N → L → R):", "blue"), " Visit root BEFORE subtrees (cloning trees, Prefix math)."],
                [("Inorder (L → N → R):", "green"), " Produces ", ("SORTED keys", "green"), " in any BST!"],
                [("Postorder (L → R → N):", "red"), " Visit children BEFORE parent (deleting/freeing tree, Postfix)."],
            ]),
            ("Level-Order (BFS via Queue)", [
                ["Visits Level 0 -> Level 1 -> Level 2 left-to-right."],
                ["Uses a ", ("FIFO Queue", "teal"), " (enqueue left then right child)."],
                ["Complexity: ", ("O(n) Time, O(w) Space", "blue"), "."],
            ]),
            ("Expression Trees", [
                ["Build tree of (a + b) * (c - d) (operators internal, operands leaves)."],
                ["Preorder -> ", ("Prefix *+ab-cd", "blue"), "."],
                ["Postorder -> ", ("Postfix ab+cd-*", "red"), "!"],
            ]),
        ],
        notes="Connect Postorder deletion (free children before freeing parent) and Expression Trees right back to Module 4!",
        mark="SEC2",
    )

    # S9: Rebuilding Unique Binary Tree from Traversals
    d.add_split(
        "Exam Classic: Rebuilding Tree from Pre + Inorder",
        "TREE RECONSTRUCTION",
        "Why Pre + Postorder Alone Ambiguous",
        [
            ["Preorder/Postorder ONLY locate Root — they cannot prove whether a single child goes Left or Right!"],
            [("Mandatory Rule:", "red"), " You MUST know ", ("Inorder (L N R)", "green"), " + either Preorder or Postorder to split Left vs Right uniquely!"],
        ],
        "Step-by-Step Recipe (Pre + In)",
        [
            ["Given Pre = [50, 30, 20, 40, 70] & In = [20, 30, 40, 50, 70]."],
            ["1. First item in Pre (50) = ", ("Root", "red"), "!"],
            ["2. Split In around 50: Left {20, 30, 40}, Right {70}."],
            ["3. Recurse cleanly! Result matches our BST SVG!"],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=HL_RED, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Do this quick reconstruction example — appears almost every semester on DS exams.",
    )

    # S10: Threaded Binary Trees Theory
    d.add_split(
        "Threaded Binary Trees: Reclaiming Wasted NULL Links",
        "THREADED BT",
        "Why Half of All Tree Pointers Sit Idle",
        [
            ["In an N-node Binary Tree there are 2N total child pointers, only N - 1 point to real children."],
            ["Remaining ", ("N + 1 pointers (> 50%) are wasted NULLs", "red"), "!"],
            ["Idea (Perlis & Thornton): Replace wasted NULLs with ", ("Threads", "teal"), " pointing to Inorder neighbors!"],
        ],
        "Single vs Double Threaded + Traversal Win",
        [
            [("Right-Single Threaded:", "blue"), " Replaces NULL right ptr -> ", ("Inorder Successor", "green"), "."],
            [("Double Threaded:", "teal"), " Also replaces NULL left ptr -> ", ("Inorder Predecessor", "blue"), "."],
            ["Uses boolean flags lthread, rthread (1 = thread, 0 = real child)."],
            [("Win:", "green"), " Inorder traversal needs ", ("ZERO Recursion & ZERO Stack (O(1) space)", "green"), "!"],
        ],
        notes="Explain why lthread/rthread boolean tags are necessary so code doesn't dereference a thread thinking it's a real child subtree.",
    )

    # S11: Visual SVG Threaded Binary Tree
    d.add_diagram_slide(
        "Single-Threaded Binary Tree (Red Threads → Successor)",
        "VISUAL DIAGRAM",
        svgs["m7_threaded"],
        [
            ("No Stack Needed: ", "navy"), "Dotted ", ("red threads", "red"),
            " connect 1 -> 3 and 3 -> 6 directly along Inorder sequence (1, 3, 6, 8), cutting auxiliary memory to ",
            ("O(1)", "green"), "!",
        ],
        notes="Follow the red dotted threads: start leftmost (1) -> follow thread to (3) -> follow thread to (6) -> go right to (8).",
    )

    # S12: Binary Search Tree (BST) Basics
    d.add_split(
        "Binary Search Tree (BST): Ordering Invariant",
        "BST BASICS",
        "The BST Property (Recursive Everywhere!)",
        [
            ["For EVERY node X in the tree:"],
            ["- ALL keys in X->left subtree are ", ("strictly < X->key", "blue"), "."],
            ["- ALL keys in X->right subtree are ", ("strictly > X->key", "teal"), "."],
            ["- ", ("Crucial Fact:", "green"), " BST ", ("Inorder traversal ALWAYS yields sorted output", "green"), "!"],
        ],
        "BST Search & Insert Complexities",
        [
            ["Compare target k against root->key: eliminate half the tree each hop!"],
            [("Balanced BST Height h = O(log n):", "green"), " Search, Insert, Delete run in ", ("O(log n)", "green"), "."],
            [("Skewed BST (1, 2, 3, 4, 5):", "red"), " Degrades to linked chain -> ", ("O(n)", "red"), " (Fixed by AVL in Mod 9!)."],
        ],
        notes="Emphasize that ALL keys in left subtree must be smaller — not just direct child!",
        mark="SEC3",
    )

    # S13: Visual SVG BST
    d.add_diagram_slide(
        "BST Visual Trace: Inorder, Preorder & Postorder",
        "VISUAL DIAGRAM",
        svgs["m7_bst"],
        [
            ("Verified Traversal Rule: ", "navy"), ("Inorder", "green"),
            " prints sorted 20 30 40 50 60 70 80; ", ("Preorder", "blue"), " leads with root 50; ",
            ("Postorder", "red"), " ends with root 50.",
        ],
        notes="Check all three traversal outputs directly against the 7-node BST graphic.",
    )

    # S14: BST Verified C Code
    d.add_code(
        "C Implementation: BST Insert, Inorder & Delete Node",
        "VERIFIED C CODE",
        "bst_operations.c",
        [
            "#include <stdio.h>",
            "#include <stdlib.h>",
            "typedef struct T { int k; struct T *l, *r; } T;",
            "T* ins(T *p, int v){ if(!p){ p=malloc(sizeof(T)); p->k=v; p->l=p->r=NULL; return p; }",
            "    if(v < p->k) p->l = ins(p->l, v); else if(v > p->k) p->r = ins(p->r, v); return p; }",
            "T* minNode(T *p){ while(p->l) p = p->l; return p; }",
            "T* del(T *p, int v){ if(!p) return p;",
            "    if(v < p->k) p->l = del(p->l, v); else if(v > p->k) p->r = del(p->r, v);",
            "    else { if(!p->l){ T *t=p->r; free(p); return t; } if(!p->r){ T *t=p->l; free(p); return t; }",
            "        T *s = minNode(p->r); p->k = s->k; p->r = del(p->r, s->k); } return p; }",
            "void inord(T *p){ if(p){ inord(p->l); printf(\"%d \", p->k); inord(p->r); } }",
        ],
        "Walk-Through of Verified Output",
        [
            ["Insert {50, 30, 20, 40, 70, 60, 80} -> Inorder = ", ("20 30 40 50 60 70 80", "green"), "."],
            ["del(root, 30) triggers Case 3 (two children 20, 40), replaces 30 with Inorder Successor 40, deletes leaf 40!"],
            ["Post-deletion Inorder: ", ("20 40 50 60 70 80", "blue"), " cleanly sorted!"],
        ],
        VERIFIED["prac10_binary_tree_bst"],
        code_pt=10.2,
        notes="Walk through Case 3 carefully on line 10.",
    )

    # S15: Visual SVG BST 3 Deletion Cases + Max-Heap
    d.add_diagram_slide(
        "BST 3 Deletion Cases & Max-Heap Array Mapping",
        "VISUAL DIAGRAM",
        svgs["m7_bst_delete_heap"],
        [
            ("Side-by-Side Insight: ", "navy"), "BST Deletion handles ", ("0, 1, or 2 children (Inorder Successor)", "red"),
            "; Binary Max-Heap stores a ", ("Complete BT directly inside a 1D array", "blue"), " with zero pointers!",
        ],
        notes="Connect 2i+1 left child and 2i+2 right child back to the array representation introduced earlier.",
    )

    # S16: Heaps & HeapSort Deep Dive
    d.add_split(
        "Binary Heaps, Heapify & HeapSort (O(n log n))",
        "HEAPS & HEAPSORT",
        "Max-Heap vs Min-Heap Rules",
        [
            ["Heap = ", ("Complete Binary Tree", "green"), " stored cleanly in array H[0..n-1]."],
            [("Max-Heap Property:", "red"), " Parent H[(i-1)/2] >= both children (H[0] = Global Max!)."],
            [("Min-Heap Property:", "blue"), " Parent <= both children (H[0] = Global Min — Dijkstra/Prim/Huffman!)."],
            ["Important: Heaps are NOT globally sorted (only vertical parent>=child ordering)!"],
        ],
        "Heap Operations & In-Place HeapSort",
        [
            [("Insert (Sift-Up):", "teal"), " Put at end, swap upward -> ", ("O(log n)", "green"), "."],
            [("Extract Max/Min (Heapify-Down):", "blue"), " Swap H[0] with last H[n-1], shrink n--, push down -> ", ("O(log n)", "green"), "."],
            [("Bottom-Up Build-Heap:", "green"), " Surprisingly ", ("O(n) linear time", "green"), "!"],
            [("HeapSort:", "red"), " Build Max-Heap + N extractions -> ", ("O(n log n) worst-case, O(1) space", "green"), ", Unstable."],
        ],
        notes="Highlight Bottom-Up Build-Heap being O(n), not O(n log n) — classic exam & interview question!",
    )

    # S17: Huffman Coding Theory
    d.add_split(
        "Greedy Huffman Coding: Optimal Prefix Compression",
        "HUFFMAN CODING",
        "Fixed ASCII vs Variable-Length Prefix Codes",
        [
            ["Standard ASCII assigns ", ("8 fixed bits", "red"), " to EVERY char (100 chars = 800 bits!)."],
            ["Idea (David Huffman, 1952): Give frequent chars ", ("short bit codes (f = 0)", "green"), ", rare chars longer codes (a = 1100)."],
            [("Prefix-Free Rule:", "blue"), " NO codeword is a prefix of another -> decoded unambiguously without separators!"],
        ],
        "Greedy Build Algorithm (Min-Heap)",
        [
            ["1. Create 1 leaf node per (char, freq) and insert all into a ", ("Min-Heap", "teal"), "."],
            ["2. Extract the TWO nodes with ", ("smallest frequencies", "red"), "."],
            ["3. Merge under a new internal node (sum = f1 + f2); Left edge=0, Right=1."],
            ["4. Re-insert merged node; repeat n - 1 times until 1 Root remains!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Explain why prefix-free property is guaranteed: every symbol sits ONLY at a leaf!",
        mark="SEC4",
    )

    # S18: Visual SVG Huffman Tree
    d.add_diagram_slide(
        "Huffman Tree Construction & 72% Bit Savings",
        "VISUAL COMPRESSION",
        svgs["m7_huffman"],
        [
            ("Verified Savings: ", "green"), "Encoding {f:45, e:16, d:13, c:12, b:9, a:5} with ASCII needs ",
            ("800 bits", "red"), "; Huffman Prefix Tree compresses to ", ("45*1 + 12*3 + 13*3 + 16*3 + 5*4 + 9*4 = 224 bits", "green"), "!",
        ],
        notes="Verify 224 bits mathematically step-by-step on the board with students!",
    )

    # S19: Graph Fundamentals & Types
    d.add_split(
        "Graph Definitions, Concepts & Graph Types",
        "GRAPH BASICS",
        "Mathematical Graph G = (V, E)",
        [
            [("Vertices (V):", "blue"), " Entities (cities, web pages, users)."],
            [("Edges (E):", "teal"), " Connections (u, v) between pairs of vertices."],
            ["Degree = incident edges (In-Degree + Out-Degree in directed graphs)."],
            ["Handshake Lemma: Sum of degrees in undirected graph = ", ("2 |E|", "green"), "!"],
        ],
        "Essential Graph Classifications",
        [
            [("Undirected vs Directed (Digraph):", "blue"), " Two-way roads vs one-way streets."],
            [("Weighted vs Unweighted:", "teal"), " Edges carry distance, cost, or latency."],
            [("Connected vs Disconnected / Cyclic vs Acyclic (DAG):", "red"), " Course prerequisites form a DAG!"],
            [("Complete Graph K_V:", "green"), " Every pair connected -> ", ("V(V - 1) / 2", "green"), " edges (Dense)."],
        ],
        notes="Introduce G=(V,E), In-Degree/Out-Degree, DAGs, and Complete graphs.",
        mark="SEC5",
    )

    # S20: Adjacency Matrix vs Adjacency List
    d.add_table_slide(
        "Graph Representations: Adjacency Matrix vs List",
        "REPRESENTATION",
        [
            ["Dimension", "Adjacency Matrix adj[V][V]", "Adjacency List Array of V SLLs"],
            ["Memory Required", "O(V²) — wastes RAM on sparse graphs!", "O(V + E) — stores only actual edges"],
            ["Check Edge (u, v) Exists?", "O(1) instant matrix lookup", "O(deg(u)) list scan"],
            ["Iterate All Neighbors of u", "O(V) (must scan zeros too)", "O(deg(u)) — optimal for BFS/DFS!"],
            ["Add Edge (u, v)", "O(1)", "O(1) prepend to u's SLL"],
            ["Best Domain", "Dense graphs (E ≈ V²), Floyd-Warshall", "Real-world sparse graphs (Roads, Web, Social)"],
        ],
        [2.50, 4.70, 5.03],
        [
            ("Scale Proof: ", "red"), "A social network of V = 100,000 users with 50 friends each needs ",
            ("10 GB Matrix (V²)", "red"), " vs only ", ("~40 MB Adjacency List (V+E)", "green"), "!",
        ],
        notes="Always use that 100k user calculation to prove why real graphs use Adjacency Lists.",
    )

    # S21: Visual SVG Graph BFS & DFS
    d.add_diagram_slide(
        "Graph Traversal: Level-Wise BFS vs Backtracking DFS",
        "VISUAL TRAVERSAL",
        svgs["m7_graph"],
        [
            ("Two Complementary Walks: ", "navy"), ("BFS (Queue)", "green"),
            " ripples outward level-by-level (0, 1, 2, 3, 4 -> ", ("Shortest Unweighted Path!", "green"),
            "); ", ("DFS (Stack/Recursion)", "red"), " dives deep down branch 0→1→3→4 before backtracking to 2!",
        ],
        notes="Trace exact node visit sequences against both boxes.",
    )

    # S22: BFS & DFS Verified C Code
    d.add_code(
        "C Implementation: Graph Breadth-First & Depth-First",
        "VERIFIED C CODE",
        "graph_bfs_dfs.c",
        [
            "#include <stdio.h>",
            "int adj[5][5]={{0,1,1,0,0},{1,0,0,1,0},{1,0,0,0,1},{0,1,0,0,1},{0,0,1,1,0}};",
            "void bfs(int s) {",
            "    int vis[5]={0}, q[10], f=0, r=0; vis[s]=1; q[r++]=s;",
            "    printf(\"BFS: \");",
            "    while(f < r) { int u=q[f++]; printf(\"%d \", u);",
            "        for(int v=0; v<5; v++) if(adj[u][v] && !vis[v]){ vis[v]=1; q[r++]=v; }",
            "    } printf(\"\\n\");",
            "}",
            "void dfsRec(int u, int vis[]) { vis[u]=1; printf(\"%d \", u);",
            "    for(int v=0; v<5; v++) if(adj[u][v] && !vis[v]) dfsRec(v, vis); }",
        ],
        "Crucial visited[] Rule",
        [
            ["Unlike Trees, Graphs have ", ("CYCLES", "red"), " -> without vis[], BFS/DFS loops forever!"],
            ["BFS marks vis[v] = 1 ", ("BEFORE pushing to Queue", "teal"), " so nodes aren't enqueued twice."],
            ["Adjacency List complexity: ", ("O(V + E)", "green"), "; Adjacency Matrix: O(V²)."],
        ],
        VERIFIED["prac11_graph_bfs_dfs"],
        code_pt=10.5,
        notes="Highlight marking visited on enqueue (not dequeue!) to prevent duplicate queue entries.",
    )

    # S23: BFS vs DFS Comparison
    d.add_table_slide(
        "Graph Traversal Comparison: BFS vs DFS",
        "BFS VS DFS",
        [
            ["Feature", "Breadth-First Search (BFS)", "Depth-First Search (DFS)"],
            ["Auxiliary Structure", "FIFO Queue", "Call Stack (Recursion) or Explicit Stack"],
            ["Exploration Pattern", "Level-by-level nearest ripples first", "Dives deep down one path, then backtracks"],
            ["Shortest Path Guarantee?", "YES (minimum edges in unweighted graphs!)", "NO (finds A path, not necessarily shortest)"],
            ["Memory Footprint", "Higher on wide graphs (O(width))", "Lower on deep narrow trees (O(depth))"],
            ["Classic Applications", "GPS unweighted hops, Peer-to-Peer, Friend suggestions", "Cycle detection, Topological Sort, Maze / AI Search"],
        ],
        [2.60, 4.80, 4.83],
        [
            ("Rule of Thumb: ", "navy"), "Pick ", ("BFS", "green"), " for shortest hops / nearest neighbors; pick ",
            ("DFS", "blue"), " for cycle detection, Topological Sort, and connected components!",
        ],
        notes="Contrast Queue (BFS shortest path) vs Stack (DFS cycle/topological tasks).",
    )

    # S24: Spanning Tree & MST Motivation
    d.add_split(
        "Spanning Trees & Minimum Spanning Tree (MST)",
        "SPANNING TREES",
        "What Is a Spanning Tree?",
        [
            ["Subgraph connecting ", ("ALL V vertices", "blue"), " using ", ("exactly V - 1 edges", "green"), " with ZERO cycles."],
            ["Cayley's Formula: A complete graph K_N has ", ("N^(N-2)", "red"), " spanning trees (K_4 -> 16)!"],
            ["Adding 1 extra edge creates 1 cycle; removing 1 edge disconnects graph."],
        ],
        "MST Real-World Power Grid Story",
        [
            ["Connect all V villages / office floors with fiber cable using ", ("minimum total cost", "green"), "!"],
            ["Greedy MST Algorithms: ", ("Kruskal's", "blue"), " (Edge-focused) & ", ("Prim's", "teal"), " (Vertex-focused)."],
            ["Note: Negative edge weights work fine in MST (unlike Dijkstra!)."],
        ],
        notes="Mention Cayley's N^(N-2) formula — frequently asked in MCQs!",
        mark="SEC6",
    )

    # S25: Visual SVG MST Kruskal & Prim
    d.add_diagram_slide(
        "Minimum Spanning Tree: Kruskal & Prim (Cost = 53)",
        "VISUAL MST",
        svgs["m7_mst"],
        [
            ("Cut Property Verified: ", "green"), "Both Kruskal (ascending edges via ", ("Disjoint Set Union", "blue"),
            ") and Prim (greedy frontier Min-Heap from A) select the identical 5-edge spanning tree summing to ",
            ("4 + 5 + 8 + 16 + 20 = 53", "red"), "!",
        ],
        notes="Walk edge-by-edge showing why edge 14 (B-C) or 25 (B-E) is skipped to avoid cycles.",
    )

    # S26: Kruskal vs Prim Detail Comparison
    d.add_split(
        "Kruskal's MST vs Prim's MST Algorithms",
        "KRUSKAL VS PRIM",
        "Kruskal's Algorithm (Sort Edges + DSU)",
        [
            ["1. Sort ALL E edges by ascending weight: ", ("O(E log E)", "blue"), "."],
            ["2. Pick smallest edge (u, v). If find(u) != find(v) (different components), union & add!"],
            ["3. Reject if same component (prevents cycle); stop at V - 1 edges."],
            [("Best For:", "green"), " ", ("Sparse graphs", "green"), " or edge-list input; handles disconnected forests cleanly."],
        ],
        "Prim's Algorithm (Min-Heap Frontier)",
        [
            ["1. Start at root A, put (cost, neighbor) into ", ("Min-Heap", "teal"), "."],
            ["2. Pop cheapest edge leading to an UNVISITED vertex v; add to tree."],
            ["3. Push/relax v's outgoing neighbors; repeat until V vertices joined."],
            [("Time:", "blue"), " O(E log V) w/ Heap (O(V²) w/ Matrix -> ", ("Best for Dense graphs!", "teal"), ")."],
        ],
        notes="Remember the simple mnemonic: Kruskal sorts Edges (Sparse winner); Prim grows from Vertices (Dense winner).",
    )

    # S27: Dijkstra Shortest Path Theory
    d.add_split(
        "Dijkstra's Single-Source Shortest Path Algorithm",
        "SHORTEST PATH",
        "Greedy Edge Relaxation Mechanism",
        [
            ["Goal: Find shortest distance from ", ("Source S to EVERY reachable vertex", "blue"), "."],
            ["Initialize dist[S] = 0, all others dist[v] = INF."],
            ["Repeatedly pick unvisited vertex u with minimum dist[u] via Min-Heap."],
            [("Edge Relaxation:", "green"), " if(dist[u] + w(u,v) < dist[v]) dist[v] = dist[u] + w(u,v);"],
        ],
        "Critical Constraint: Negative Edge Weights!",
        [
            ["Time Complexity: ", ("O((V + E) log V)", "teal"), " with Binary Min-Heap + Adj List."],
            [("Fatal Assumption:", "red"), " ALL edge weights MUST be ", ("NON-NEGATIVE (w >= 0)", "red"), "!"],
            ["Why? Once vertex u is popped as final, a negative backward shortcut later would invalidate it -> use Bellman-Ford when weights are negative!"],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_RED_BG, r_bdr=HL_RED,
        notes="Explain why Dijkstra fails on negative edges (greedy settled nodes can't reopen safely).",
    )

    # S28: Visual SVG Dijkstra
    d.add_diagram_slide(
        "Dijkstra Relaxation Step-by-Step (Source = 0)",
        "VISUAL SHORTEST PATH",
        svgs["m7_dijkstra"],
        [
            ("Watch Vertex 4 Relax! ", "navy"), "Initially 0→1→4 gives cost 4 + 9 = 13; later picking 3 (dist=10) relaxes (3,4, w=1) down to ",
            ("optimal cost 11", "green"), " (dist = [0, 4, 8, 10, 11])!",
        ],
        notes="Trace vertex 4 updating from 13 down to 11 — crystal clear demonstration of relaxation.",
    )

    # S29: MST vs Dijkstra Subtle Contrast
    d.add_split(
        "Exam Trap: Why MST Is Not Dijkstra's Shortest Path",
        "CONCEPT CHECK",
        "Minimum Spanning Tree (Prim / Kruskal)",
        [
            ["Minimizes ", ("SUM of ALL edge weights", "green"), " across the entire network (Σ w(e))."],
            ["Goal: Connect every node with cheapest total cable length."],
            ["Path between A and D inside an MST might be longer than a direct highway!"],
        ],
        "Shortest Path Tree (Dijkstra)",
        [
            ["Minimizes ", ("individual distance from Source S to each node", "blue"), "."],
            ["Greedy score uses ", ("cumulative path dist[u] + w", "red"), " (Prim only uses single edge w!)."],
            ["Both use a Min-Heap in O(E log V) — only the priority key differs!"],
        ],
        notes="Compare Prim's single edge weight key w(u,v) vs Dijkstra's cumulative dist[u] + w(u,v) — classic conceptual exam question!",
    )

    # S30..S38: Let's fill remaining 9 slides up to exact 38 cleanly:
    # S30: Tree vs Graph Master Distinction
    d.add_split(
        "Complete Contrast: Trees vs Graphs",
        "TREE VS GRAPH",
        "Trees (Specialized Hierarchical Graphs)",
        [
            ["Rooted hierarchy with strict ", ("1 parent per non-root node", "blue"), "."],
            ["Connected AND ", ("Acyclic (0 cycles)", "green"), "."],
            ["Exactly ", ("V - 1 edges", "teal"), " for V nodes; unique path between any pair."],
            ["Traversed via Pre/In/Post/Level order."],
        ],
        "Graphs (General Pairwise Networks)",
        [
            ["No root node; any vertex can connect to any other."],
            ["Can contain ", ("cycles, self-loops & disconnected islands", "red"), "."],
            ["Edges range from 0 up to V(V-1)/2 undirected."],
            ["Traversed via BFS / DFS using visited[] array."],
        ],
        notes="Remind students: every Tree is a connected acyclic Graph, NOT vice versa!",
    )

    # S31: HeapSort Dry Run + C Logic
    d.add_code(
        "C Snippet: Max-Heapify Down & HeapSort Driver",
        "HEAPSORT CODE",
        "heapsort_core.c",
        [
            "void heapify(int a[], int n, int i) {",
            "    int largest = i, l = 2*i + 1, r = 2*i + 2;",
            "    if(l < n && a[l] > a[largest]) largest = l;",
            "    if(r < n && a[r] > a[largest]) largest = r;",
            "    if(largest != i) {",
            "        int t=a[i]; a[i]=a[largest]; a[largest]=t;",
            "        heapify(a, n, largest);",
            "    }",
            "}",
            "void heapSort(int a[], int n) {",
            "    for(int i = n/2 - 1; i >= 0; i--) heapify(a, n, i); // Build O(n)",
            "    for(int i = n-1; i > 0; i--) {",
            "        int t=a[0]; a[0]=a[i]; a[i]=t; heapify(a, i, 0); // Extract max",
            "    }",
            "}",
        ],
        "Why i = n/2 - 1 Starts Bottom-Up",
        [
            ["Leaves (n/2 .. n-1) already satisfy Max-Heap property trivially."],
            ["Sifting only internal nodes backward builds heap in ", ("O(n)", "green"), "!"],
            ["Second loop swaps Max a[0] to end a[i] -> sorts in-place ", ("O(n log n)", "green"), "."],
        ],
        "Input: {40, 10, 30, 50, 20} -> HeapSort: 10 20 30 40 50",
        code_pt=10.5,
        notes="Highlight why leaves n/2..n-1 are skipped during Build-Heap.",
    )

    # S32: Topological Sort & DAG Applications (Bonus Advanced Graph Skill)
    d.add_split(
        "DAG Applications & Topological Ordering (Kahn / DFS)",
        "ADVANCED GRAPHS",
        "Prerequisite Scheduling Without Deadlocks",
        [
            ["A ", ("Directed Acyclic Graph (DAG)", "blue"), " models dependencies (Course C1 before C2, Makefile targets, Maven jars)."],
            [("Topological Order:", "green"), " Linear ordering where for every edge u -> v, u appears BEFORE v."],
            ["Time Complexity = ", ("O(V + E)", "teal"), " using In-Degree Queue (Kahn's Algo) or DFS Finish Stack!"],
        ],
        "Cycle Detection Bonus",
        [
            ["If Kahn's Queue visits < V vertices, the graph HAS a ", ("dependency cycle (deadlock)", "red"), "!"],
            ["Used in Git commit DAGs, Compiler instruction scheduling & Spreadsheet formula recalculation."],
        ],
        notes="Students appreciate how a simple Queue + In-Degree array solves build-dependency ordering.",
    )

    # S33: Beginner -> Intermediate -> Advanced Progression
    d.add_three_col_slide(
        "Progression: Beginner to Advanced Trees & Graphs",
        "LEARNING LADDER",
        [
            ("Beginner Level", [
                ["Master tree Height/Depth terms & Pre/In/Post traversals."],
                ["Insert & search keys in a BST (O(h))."],
                ["Build Adjacency Matrix vs Adjacency List cleanly."],
            ]),
            ("Intermediate Level", [
                ["Solve BST 2-child Deletion via Inorder Successor."],
                ["Encode prefix trees with ", ("Huffman", "teal"), " & traverse Graphs via ", ("BFS / DFS", "blue"), "."],
                ["Thread NULL pointers (lthread/rthread) for O(1) stack."],
            ]),
            ("Advanced Level", [
                ["Prove O(n) Build-Heap & run ", ("O(n log n) In-Place HeapSort", "green"), "."],
                ["Compute MST via ", ("Kruskal (DSU) / Prim", "amber"), " (O(E log V))."],
                ["Run ", ("Dijkstra", "red"), " shortest paths & Kahn Topological Sort."],
            ]),
        ],
        notes="Summarize beginner -> intermediate -> advanced mastery across Module 7.",
    )

    # S34: Master Complexity Table
    d.add_table_slide(
        "Module 7 Master Tree & Graph Algorithms Table",
        "MASTER COMPARISON",
        [
            ["Algorithm / Structure", "Time Complexity", "Space", "Data Structure Used", "Key Condition / Property"],
            ["BT Traversals (Pre/In/Post)", "O(n)", "O(h) stack", "Recursion / Stack (O(1) Threaded)", "Inorder of BST = Sorted sequence"],
            ["BST Search / Insert / Delete", "Avg O(log n), Worst O(n)", "O(h)", "Binary Nodes", "Degrades on sorted insert -> fix w/ AVL"],
            ["HeapSort / Build-Heap", "Sort O(n log n) / Build O(n)", "O(1) in-place", "1D Array Complete BT", "Unstable; deterministic worst-case"],
            ["Huffman Coding", "O(n log n)", "O(n)", "Min-Heap + Binary Tree", "Optimal prefix-free variable compression"],
            ["BFS / DFS (Adj List)", "O(V + E)", "O(V)", "BFS: Queue | DFS: Stack", "BFS yields unweighted shortest hops"],
            ["Kruskal / Prim / Dijkstra", "O(E log E) / O(E log V)", "O(V + E)", "DSU / Min-Heap", "Dijkstra forbids negative weights (w>=0)!"],
        ],
        [2.75, 2.35, 1.50, 2.50, 3.13],
        [
            ("Module 7 Exam Gold: ", "navy"), "25% of exam marks sit in this single table — practice one dry run of ",
            ("BST Delete, Huffman, BFS/DFS, Kruskal/Prim & Dijkstra", "green"), " on paper!",
        ],
        notes="Walk through all 6 rows cleanly.",
    )

    # S35: Common Exam Traps
    d.add_split(
        "Top Mistakes in Module 7 Exams & Coding Labs",
        "DEBUGGING",
        "Tree, BST & Heap Mistakes",
        [
            ["Deleting 2-child BST node without copying Inorder Successor/Predecessor first."],
            ["Trying to reconstruct a unique Binary Tree using ONLY Preorder + Postorder."],
            ["Thinking Min-Heap's smallest leaves must be sorted at the bottom."],
            ["In Huffman, encoding internal nodes (only ", ("LEAVES", "green"), " store symbols!)."],
        ],
        "Graph, MST & Shortest Path Mistakes",
        [
            ["Forgetting visited[] in cyclic graphs -> infinite BFS/DFS loop!"],
            ["Marking vis[v]=1 on Queue POP instead of PUSH -> pushes duplicates!"],
            ["Running Dijkstra on negative edge weights -> wrong shortest path."],
            ["Confusing MST minimum total edge sum with Dijkstra source paths."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=HL_RED, r_bg=LIGHT_AMBER_BG, r_bdr=NAVY,
        notes="Highlight every high-frequency exam pitfall cleanly.",
    )

    # S36: Module 7 Summary
    d.add_split(
        "Module 7 Complete Summary",
        "SUMMARY",
        "Everything Covered Across 12 Syllabus Hours",
        [
            ["Trees: General->Binary conversion, Pre/In/Post/Level, Threaded O(1) stack, Expression Trees."],
            ["BST & Heap: O(log n) balanced ordering, 3-case delete, O(n) Build-Heap, O(n log n) HeapSort."],
            ["Huffman: Greedy prefix-free tree saving 70%+ bits in ZIP/PNG."],
            ["Graphs: Matrix vs List, BFS Queue vs DFS Stack, Kruskal/Prim MST & Dijkstra relaxation."],
        ],
        "Bridge to Module 8: Hashing & Symbols",
        [
            ["Tree lookups (BST) take ", ("O(log n)", "blue"), " comparisons."],
            ["Can we jump directly to ", ("O(1) Expected Lookup", "green"), " using math instead of tree branches? -> ", ("Module 8 Hashing", "red"), "!"],
        ],
        notes="Transition from O(log n) tree lookup to O(1) hashing in Module 8.",
    )

    # S37: Viva Q&A
    d.add_quad_slide(
        "Module 7 Exam & Viva Practice Questions",
        "SELF CHECK",
        [
            ("Q1. Threaded BT Main Advantage?", [
                ["Replaces N+1 wasted NULL pointers with threads."],
                [("Ans:", "green"), " Inorder runs in O(1) auxiliary space without Stack!"],
            ]),
            ("Q2. Why Heapify Build Is O(n), Not O(n log n)?", [
                ["Half of nodes are leaves (0 work), 1/4 move max 1 step."],
                [("Ans:", "blue"), " Convergent series Σ h / 2^(h+1) bounds cleanly to O(n)!"],
            ]),
            ("Q3. When Does Kruskal Beat Prim?", [
                ["Edges E far fewer than V²."],
                [("Ans:", "teal"), " Sparse graphs (E ≈ V) favor Kruskal; Dense favor Prim!"],
            ]),
            ("Q4. Why Can't Dijkstra Handle w < 0?", [
                ["Greedy finalized distance assumes paths never shrink."],
                [("Ans:", "red"), " Negative edge later bypasses settled vertex -> Bellman-Ford needed!"],
            ]),
        ],
        notes="Quick-fire Module 7 oral viva review.",
    )

    # S38: Thank You
    d.add_thank_you("Module 7", "Next: Module 8 — Symbol Tables & Hashing (O(1) Lookup)", "Conclude Module 7.")
    d.save()

    build_ds_notes_pdf({
        "mod_num": "Module 7",
        "title": "Trees, BSTs, Threaded Trees, Heaps, Huffman, Graphs, MST & Dijkstra",
        "subtitle": "Syllabus Topic: Binary/General/Threaded Trees, BST, Heaps, Huffman Coding, BFS, DFS, Kruskal/Prim MST, Dijkstra",
        "weightage": "12 Hrs | 25% Weightage",
        "sections": [
            {
                "badge": "7.1 Trees & Traversals",
                "title": "Tree Properties, Types, General→Binary & Threaded BT",
                "bullets": [
                    "An N-node tree has <span class='kg'>N - 1 edges</span> and zero cycles; max nodes at height h is <code>2^(h+1) - 1</code>.",
                    "<span class='kb'>General → Binary:</span> Left pointer = First Child; Right pointer = Next Sibling.",
                    "<span class='kb'>Traversals:</span> Preorder (NLR), Inorder (LNR -> sorted in BST!), Postorder (LRN), Level-Order BFS. Unique rebuild requires <code>Inorder</code> + Pre/Post.",
                    "<span class='kg'>Threaded Binary Tree:</span> Reclaims <code>N+1</code> NULL pointers to Inorder neighbors so traversal takes <span class='kg'>O(1) space</span>!",
                ],
                "diagram": svgs["m7_tree_types"],
            },
            {
                "badge": "7.2 BST & Heaps",
                "title": "Binary Search Tree (3 Deletion Cases) & Binary Heaps",
                "bullets": [
                    "<span class='kb'>BST Invariant:</span> Left subtree keys &lt; Root &lt; Right subtree keys -> Search/Insert <span class='kg'>O(h)</span>.",
                    "<span class='kw'>3 Deletion Cases:</span> (1) Leaf -> free; (2) 1 Child -> bypass; (3) 2 Children -> copy Inorder Successor &amp; delete successor.",
                    "<span class='kb'>Max/Min Heap:</span> Complete BT in array (<code>2i+1, 2i+2</code>); Bottom-Up Build takes <span class='kg'>O(n)</span>; HeapSort takes <span class='kg'>O(n log n) in-place</span>.",
                ],
                "diagram": svgs["m7_bst_delete_heap"],
            },
            {
                "badge": "7.3 Huffman & Graphs",
                "title": "Huffman Prefix Compression, BFS, DFS, MST & Dijkstra",
                "bullets": [
                    "<span class='kg'>Huffman Coding:</span> Merges 2 smallest-freq nodes via Min-Heap -> prefix-free codes (e.g., 224 bits vs 800 ASCII bits!).",
                    "<span class='kb'>Graph Reps:</span> Adj Matrix <code>O(V^2)</code> (dense) vs Adj List <code>O(V+E)</code> (sparse). <span class='kb'>BFS (Queue):</span> unweighted shortest path; <span class='kb'>DFS (Stack):</span> cycles &amp; DAGs.",
                    "<span class='kg'>MST:</span> <span class='kb'>Kruskal</span> sorts edges + DSU (<span class='kg'>Sparse</span>); <span class='kb'>Prim</span> grows via Min-Heap (<span class='kg'>Dense</span>) — both cost 53 on sample graph.",
                    "<span class='kw'>Dijkstra:</span> Greedy edge relaxation <code>if(dist[u]+w &lt; dist[v])</code> in <code>O((V+E) log V)</code> — strictly forbids negative edges!",
                ],
                "diagram": svgs["m7_dijkstra"],
                "code": {
                    "title": "bst_and_graph_verified.c",
                    "body": '// BST Delete 2-child successor: T* s = minNode(p->r); p->k = s->k; p->r = del(p->r, s->k);\n// Graph BFS: mark vis[v]=1 BEFORE enqueuing to avoid duplicate pushes!',
                    "output": "BST Inorder: 20 30 40 50 60 70 80 | Del(30): 20 40 50 60 70 80 | BFS: 0 1 2 3 4 | DFS: 0 1 3 4 2",
                },
            },
        ],
        "quiz": [
            ("Why can't Preorder + Postorder reconstruct a unique Binary Tree?", "A single child cannot be distinguished as Left vs Right without Inorder."),
            ("What does a Threaded Binary Tree store in NULL pointers?", "Inorder Predecessor/Successor links, enabling O(1) stackless Inorder traversal."),
            ("How is Case 3 (two children) deleted in a BST?", "Replace node key with its Inorder Successor (min of right subtree) or Predecessor, then delete that duplicate node."),
            ("Why is Bottom-Up Build-Heap O(n) rather than O(n log n)?", "Most nodes sit near bottom leaves and sift down 0 or 1 level (convergent geometric series)."),
            ("Compare Kruskal vs Prim MST selection criteria.", "Kruskal beats Prim on Sparse graphs (sorts edges + DSU); Prim beats Kruskal on Dense graphs (Min-Heap/Matrix)."),
            ("Why does Dijkstra fail if any edge has negative weight?", "Because once a vertex is settled greedily as shortest, a later negative edge cannot safely reduce it."),
        ],
    }, out_pdf, TEMP_DIR)


# ==============================================================================
# MODULE 8: SYMBOL TABLE AND HASHING (~26 SLIDES)
# ==============================================================================
def build_mod8(svgs: dict[str, str]):
    out_pptx = os.path.join(OUT_DS, "Slides", "MOD-08 - Symbol Table and Hashing - Slides.pptx")
    out_pdf = os.path.join(OUT_DS, "PDFs", "MOD-08 - Symbol Table and Hashing Notes.pdf")
    d = DSDeck("Module 8", out_pptx, 26)

    # S1: Cover
    d.add_cover(
        "MODULE 8  |  04 HRS  |  10% WEIGHT",
        "Symbol Tables & Hash Tables (O(1) Lookup)",
        [
            "From ", ("Symbol Tables", "blue"), " to ",
            ("Hash Functions & Collisions", "teal"), " and ", ("Chaining vs Open Addressing", "red"),
        ],
        [
            ("Compiler Backbone", "6 Phases Using Symbol Tables & Scopes"),
            ("Hash Math", "Division, Multiplication, Mid-Square & Folding"),
            ("Collision Mastery", "Chaining, Linear/Quadratic Probing & Double Hash"),
        ],
        "Introduce Module 8: how Hashing breaks O(log n) comparison bounds down to O(1) expected time.",
    )

    # S2: Roadmap
    d.add_roadmap(
        "Module 8 Lecture Roadmap",
        "NAVIGATION",
        [
            ("1. Symbol Table & Compilers", "Dictionary ADT, 6 compiler phases & nested scope stacks", "SEC1"),
            ("2. Hashing & Collision Math", "O(1) index mapping, Pigeonhole Principle & Birthday Paradox", "SEC2"),
            ("3. Hash Function Methods", "Prime Division, Multiplication, Mid-Square, Folding & String hash", "SEC3"),
            ("4. Separate Chaining", "Bucket Linked Lists, Load Factor alpha & average probe cost", "SEC4"),
            ("5. Open Addressing Probing", "Linear (clustering), Quadratic, Double Hashing & Tombstones", "SEC5"),
            ("6. Rehashing, C Code & Viva", "Dynamic resizing, verified Linear Probing & Exam Numericals", "SEC6"),
        ],
        "Review Module 8's path from Symbol Tables to Open Addressing.",
    )

    # S3: Story Hero
    d.add_story_hero_slide(
        "Real-Life Stories: Locker Key vs Linear Lists",
        "INTUITION BUILDER",
        "Turning Names into Direct Memory Locker Numbers in O(1)",
        [
            "Suppose a gym checks 1,000 paper slips one by one (O(n)) vs flipping through an alphabetized binder (O(log n)). Instead, imagine an ",
            ("Airport Locker Formula", "teal"), ": take your Roll Number k, compute ",
            ("slot = k % 11", "red"), ", and walk straight to locker #slot in ", ("ONE single step (O(1))", "green"),
            "! When two keys land on the same locker, that's a ", ("Collision", "blue"), "!",
        ],
        [
            ("C / Python Compilers", [
                ["Every variable (int x = 5;) lives in the ", ("Symbol Table", "blue"), "."],
                ["Compiler checks type & memory offset in O(1)!"],
            ]),
            ("Python dict / C++ Hash Map", [
                ["Backed directly by ", ("Hash Tables", "teal"), " with Load Factor alpha resizing."],
                ["Lookup speed stays near constant for 1M keys!"],
            ]),
            ("Password Verification", [
                ["Cryptographic hash (SHA-256) stores irreversible digest."],
                ["Data-structure hash optimizes uniform bucket spread!"],
            ]),
        ],
        "Use the locker formula story to make h(k) = index crystal clear for beginners.",
        mark="SEC1",
    )

    # S4: Symbol Table Basics & Scope Rules
    d.add_split(
        "Symbol Table: Concept & Scope Management",
        "SYMBOL TABLES",
        "What Information Lives in a Symbol Table?",
        [
            ["Dictionary data structure tracking every ", ("variable, function, constant & struct", "blue"), " in source code."],
            ["Record Attributes: ", ("Identifier Name, Data Type, Scope Level, Size & RAM Address/Offset", "teal"), "."],
            ["Core Operations: insert(sym), lookup(name), delete_scope()."],
        ],
        "Nested Scopes & Local Shadowing",
        [
            ["When entering { ... }, compiler pushes a new ", ("Local Hash/List Scope", "green"), "."],
            ["Lookup checks ", ("innermost local scope FIRST", "red"), ", falling back to Global scope -> enables variable shadowing!"],
            ["Exiting } pops & discards local symbols cleanly in O(locals)."],
        ],
        notes="Explain why compilers prefer chained hash scopes for fast exit cleanup at '}' braces.",
    )

    # S5: Visual SVG Symbol Table Across 6 Compiler Phases
    d.add_diagram_slide(
        "How Every Compiler Phase Uses the Symbol Table",
        "VISUAL ARCHITECTURE",
        svgs["m8_compiler_symtab"],
        [
            ("Central Hub: ", "navy"), ("Lexical", "blue"), " inserts tokens, ", ("Syntax/Semantic", "teal"),
            " attaches types & resolves scope, and ", ("Code Generator", "green"),
            " reads exact RAM offsets to emit assembly instructions!",
        ],
        notes="Walk all six phases around the central Symbol Table Hash Bucket table in the SVG.",
    )

    # S6: Symbol Table Data Structure Comparison
    d.add_table_slide(
        "Choosing a Backend for Symbol Tables",
        "BACKEND COMPARISON",
        [
            ["Implementation Structure", "Search (lookup)", "Insert (insert)", "Delete / Scope Exit", "Best Scenario"],
            ["Unsorted Linked List", "O(n)", "O(1) prepend", "O(n)", "Tiny (<15 locals) blocks"],
            ["Sorted Array (Binary Search)", "O(log n)", "O(n) shifts", "O(n) shifts", "Static read-only keyword tables"],
            ["Balanced BST (AVL / RB)", "O(log n)", "O(log n)", "O(log n)", "Ordered listing & guaranteed worst bound"],
            ["Hash Table (with Chaining)", "O(1) expected", "O(1) expected", "O(1) expected", "Industry standard (GCC, LLVM, Java!)"],
        ],
        [2.75, 1.95, 1.85, 2.15, 3.53],
        [
            ("Compiler Standard: ", "green"), "Modern compilers (GCC, LLVM, V8) choose ", ("Hash Tables", "green"),
            " because compilers execute millions of lookups during parsing!",
        ],
        notes="Compare Binary Search sorted arrays (slow insert!) vs Hash Tables (fast both!).",
    )

    # S7: Hashing & Birthday Paradox
    d.add_split(
        "Hashing Basics, Collisions & Birthday Paradox",
        "HASHING THEORY",
        "Properties of a Good Hash Function h(k)",
        [
            ["1. ", ("Deterministic:", "blue"), " Same key MUST always produce the exact same index."],
            ["2. ", ("Fast Computation:", "green"), " Executes in O(1) simple integer/bit arithmetic."],
            ["3. ", ("Uniform Distribution:", "teal"), " Spreads real-world clustered keys evenly across 0..m-1."],
        ],
        "Why Collisions Happen (h(k1)==h(k2))",
        [
            [("Pigeonhole Principle:", "red"), " Universe of 32-bit ints (4.29 billion) > Table size m (100) -> collisions guaranteed!"],
            [("Birthday Paradox Surprise:", "amber"), " In a 365-slot table, just ", ("23 keys", "red"), " give > 50% collision chance!"],
            ["Therefore, every Hash Table MUST pair a strong h(k) with ", ("Collision Resolution", "green"), "."],
        ],
        notes="Students love the Birthday Paradox intuition — 23 people for >50% chance in 365 slots!",
        mark="SEC2",
    )

    # S8: Visual SVG Hash Functions & Load Factor
    d.add_diagram_slide(
        "Hash Function Methods & Load Factor α Trigger",
        "VISUAL DIAGRAM",
        svgs["m8_hash_methods"],
        [
            ("Design Toolkit: ", "navy"), ("Division (k % prime m)", "blue"), ", ",
            ("Mid-Square (mid(k²)) ", "teal"), ", and ", ("Folding (chunk sum)", "amber"),
            " spread keys evenly; once ", ("Load Factor α = n/m >= 0.70", "red"), ", ", ("Rehashing", "green"), " doubles table size!",
        ],
        notes="Walk left-to-right across all 4 cards in m8_hash_methods.",
        mark="SEC3",
    )

    # S9: Hash Functions Math Details (Division, Multiplication, Mid-Square, Folding, String Hash)
    d.add_split(
        "Deep Dive: 5 Standard Hash Functions",
        "HASH METHODS",
        "Numeric Key Hash Methods",
        [
            [("1. Division Method:", "blue"), " h(k) = k % m. Rule: Pick prime m far from 2^p (m=11, 101, NOT 16, 100!)."],
            [("2. Multiplication (Knuth):", "teal"), " h(k) = floor(m * ((k * A) mod 1)) (A ≈ 0.6180339887 Golden Ratio!)."],
            [("3. Mid-Square:", "green"), " Compute k² and extract central digits (depends on ALL digits of k)."],
            [("4. Folding:", "amber"), " Shift Fold (12+34+56=102) or Boundary Fold (reverse odd/even chunks -> 12+43+56)."],
        ],
        "String Key Polynomial Rolling Hash",
        [
            ["Strings like \"count\" cannot directly use %!"],
            [("Bad Hash:", "red"), " Simply summing ASCII (\"abc\" == \"cba\" -> collides!)."],
            [("Good Polynomial Rolling Hash:", "green"), "\nh(s) = (s[0]*P⁰ + s[1]*P¹ + s[2]*P² ...) % m (P = 31 or 131)."],
            ["Distinguishes anagrams completely in O(len)!"],
        ],
        notes="Warn against summing ASCII characters because anagrams collide 100% of the time!",
    )

    # S10: Visual SVG Collision Resolution (Chaining vs Linear Probing)
    d.add_diagram_slide(
        "Collisions: Separate Chaining vs Linear Probing",
        "VISUAL TRACE",
        svgs["m8_hashing"],
        [
            ("Verified Trace (h(k) = k % 7, insert 50, 700, 76, 85, 92, 73): ", "navy"),
            ("Chaining", "green"), " attaches colliding items into bucket linked lists; ",
            ("Linear Probing", "red"), " steps (h(k)+i)%7 to next empty slot -> ",
            ("[700, 50, 85, 92, 73, -, 76]", "blue"), "!",
        ],
        notes="Verify every slot in Linear Probing matches temp/ds_verified_outputs.json!",
        mark="SEC4",
    )

    # S11: Separate Chaining Deep Dive
    d.add_split(
        "Open Hashing: Separate Chaining Analysis",
        "SEPARATE CHAINING",
        "Mechanism & Advantages",
        [
            ["Each array slot table[i] holds a ", ("Singly Linked List head", "blue"), " of all keys hashing to i."],
            [("Supports α > 1:", "green"), " Never strictly runs out of slots (graceful degradation)."],
            [("Easy Deletion:", "teal"), " Just unlink and free(node) cleanly — NO tombstones needed!"],
        ],
        "Load Factor α = n/m & Avg Probes",
        [
            ["Unsuccessful Search avg probes: ", ("Θ(1 + α)", "blue"), "."],
            ["Successful Search avg probes: ", ("Θ(1 + α / 2)", "green"), "."],
            ["If n = O(m) (α ≈ 1.0), expected Search/Insert/Delete = ", ("O(1)", "green"), "!"],
            ["Worst-case if bad hash hits 1 bucket: O(n) (Java 8 switches len > 8 chains to Red-Black Tree!)."],
        ],
        notes="Mention Java 8 HashMap switching long chains (>8 nodes) into Balanced Trees — bridges Mod 8 & Mod 9!",
    )

    # S12: Open Addressing 1 — Linear Probing & Primary Clustering
    d.add_split(
        "Closed Hashing: Linear Probing & Primary Clustering",
        "OPEN ADDRESSING 1",
        "How Linear Probing Works (i = 0, 1, 2...)",
        [
            ["Stores ALL keys directly inside the fixed table array (0 pointer RAM overhead!)."],
            ["Probe sequence: ", ("h(k, i) = (h(k) + i) % m", "blue"), "."],
            ["Great ", ("CPU Cache Locality", "green"), " because consecutive array slots sit on the same 64B cache line!"],
        ],
        "The Primary Clustering Bottleneck",
        [
            ["Contiguous occupied runs grow longer and longer like snowballs."],
            ["Any new key landing anywhere inside a 20-slot block must walk the ENTIRE block and appends to its tail!"],
            ["Requires keeping ", ("Load Factor α <= 0.70", "red"), " to avoid dramatic slowdown."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_RED_BG, r_bdr=HL_RED,
        notes="Use the traffic-jam snowball analogy for Primary Clustering.",
        mark="SEC5",
    )

    # S13: Quadratic Probing & Double Hashing
    d.add_split(
        "Quadratic Probing & Double Hashing (No Clustering!)",
        "OPEN ADDRESSING 2",
        "Quadratic Probing: (h(k) + i²) % m",
        [
            ["Steps by +1, +4, +9, +16... instead of +1, +2, +3 -> ", ("kills Primary Clustering", "green"), "!"],
            ["Flaw 1: ", ("Secondary Clustering", "amber"), " (keys with identical h(k) follow same offsets)."],
            ["Flaw 2: May fail to visit empty slots unless ", ("m is prime AND α < 0.5", "red"), "!"],
        ],
        "Double Hashing: (h1(k) + i * h2(k)) % m",
        [
            ["Uses a SECOND independent hash h2(k) as custom step size!"],
            ["Eliminates ", ("BOTH Primary AND Secondary Clustering", "green"), "!"],
            [("Mandatory h2(k) Rules:", "red"), " h2(k) MUST NEVER evaluate to 0 (e.g., h2(k) = R - (k % R) for prime R < m) and must be coprime to m!"],
        ],
        notes="Highlight why h2(k) == 0 creates an infinite loop if poorly chosen!",
    )

    # S14: Verified C Code Linear Probing
    d.add_code(
        "C Implementation: Linear Probing Hash Table (m = 7)",
        "VERIFIED C CODE",
        "hash_linear_probing.c",
        [
            "#include <stdio.h>",
            "#define M 7",
            "#define EMPTY -1",
            "#define TOMB  -2",
            "int ht[M];",
            "void insertLP(int k) {",
            "    int idx = k % M;",
            "    for(int i = 0; i < M; i++) {",
            "        int slot = (idx + i) % M;",
            "        if(ht[slot] == EMPTY || ht[slot] == TOMB) { ht[slot] = k; return; }",
            "    }",
            "}",
            "int searchLP(int k) {",
            "    int idx = k % M;",
            "    for(int i = 0; i < M; i++) {",
            "        int slot = (idx + i) % M;",
            "        if(ht[slot] == EMPTY) return -1; // stops safely on EMPTY, skips TOMB!",
            "        if(ht[slot] == k) return slot;",
            "    } return -1;",
            "}",
        ],
        "Output & Tombstone Design",
        [
            ["Insert 50, 700, 76, 85, 92, 73 -> ", ("[700, 50, 85, 92, 73, EMPTY, 76]", "green"), "."],
            ["Notice 85 (85%7=1, taken by 50) probed cleanly to index 2!"],
            ["TOMB = -2 lets searchLP step past deleted items without premature stop!"],
        ],
        "Table (m=7): [700, 50, 85, 92, 73, None, 76]",
        code_pt=10.3,
        notes="Point to line 10 (insert reuses EMPTY or TOMB) vs line 17 (search ONLY stops on EMPTY, NOT TOMB!).",
        mark="SEC6",
    )

    # S15: Deletion Tombstones & Rehashing
    d.add_split(
        "Critical Mechanisms: Tombstone Deletion & Rehashing",
        "REHASHING & DELETE",
        "Why Setting EMPTY Breaks Lookup!",
        [
            ["Suppose 50, 85 both hashed near slot 1 -> 85 landed at slot 2."],
            ["If you delete 50 by writing ", ("EMPTY (-1)", "red"), ", searching for 85 sees EMPTY at slot 1 and falsely returns NOT FOUND!"],
            [("Fix (Lazy Deletion):", "green"), " Mark deleted slot with ", ("TOMBSTONE (-2)", "green"), ": Search steps OVER -2; Insert reuses -2!"],
        ],
        "Dynamic Rehashing (α = n / m Threshold)",
        [
            ["When Load Factor exceeds threshold (α >= 0.70 Open Addr; 1.0 Chaining):"],
            ["1. Allocate new array of ", ("prime size ≈ 2 * m", "blue"), "."],
            ["2. Recompute k % new_m for every active key (discarding Tombstones!)."],
            ["Amortized Insert stays ", ("O(1)", "green"), " across all insertions!"],
        ],
        notes="Tracing the 50/85 tombstone bug is the single clearest way to teach lazy deletion.",
    )

    # S16..S22: Fill remaining slides cleanly up to 26 exact!
    # S16: Static vs Dynamic Hashing (Extendible / Linear Preview)
    d.add_split(
        "Static vs Dynamic Hashing for Databases",
        "ADVANCED HASHING",
        "Static Hashing Limit on 10M+ Disk Rows",
        [
            ["Rehashing a 10 GB database table in one pause freezes production queries!"],
            ["Need hashing that grows/shrinks disk buckets ", ("incrementally", "teal"), " without stopping queries."],
        ],
        "Dynamic Hashing (Extendible & Linear)",
        [
            [("Extendible Hashing:", "blue"), " Directory of pointers doubles depth (d -> d+1) on bucket overflow; splits ONLY the full bucket!"],
            [("Linear Hashing:", "green"), " Splits buckets 0, 1, 2... round-robin via pointer sp with zero directory table!"],
            ["Directly used in PostgreSQL Hash Indexes & enterprise DBMS engines."],
        ],
        notes="Briefly bridge Hashing to DBMS Extendible & Linear Hashing.",
    )

    # S17: Cryptographic vs Data Structure Hash Comparison
    d.add_split(
        "Data-Structure Hash vs Cryptographic Hash (SHA-256)",
        "SYSTEMS VIEW",
        "Non-Crypto Hash (Murmur3 / FNV-1a)",
        [
            ["Goal: ", ("Ultra-fast nanoseconds (O(1))", "green"), " + uniform modulo spread."],
            ["Security is optional (non-adversarial keys) unless DoS-protected."],
            ["Example output: 32-bit or 64-bit integer bucket index."],
        ],
        "Crypto Hash (SHA-256 / BLAKE3)",
        [
            ["Goal: ", ("One-way Preimage & Collision Resistance", "red"), " + Avalanche Effect (1 bit flip changes 50% output bits!)."],
            ["Intentionally slower for passwords (bcrypt/Argon2) -> never use as raw hash-table index!"],
        ],
        notes="Clarify why nobody uses SHA-256 to hash array buckets inside a tight C loop!",
    )

    # S18: Worked Exam Numericals (Chaining vs Linear vs Double Hashing)
    d.add_split(
        "Worked Exam Numerical: Compare All 3 Probing Rules",
        "EXAM NUMERICAL",
        "Keys {27, 18, 29, 28, 39, 13} into Size m = 10",
        [
            ["Hash h1(k) = k % 10: 27->7, 18->8, 29->9, 28->8!, 39->9!, 13->3."],
            [("Linear Probing:", "blue"), " 28 tries 8(busy)->9(busy)->0! 39 tries 9->0->1!"],
            ["Notice slots [28@0, 39@1, ..., 13@3, ..., 27@7, 18@8, 29@9] wrap around index 9 -> 0 cleanly!"],
        ],
        "Trace Double Hash (h2(k) = 7 - k%7)",
        [
            ["28: h1=8 busy, h2(28) = 7 - 0 = 7 -> (8 + 7) % 10 = ", ("5", "green"), " (direct hit!)."],
            ["39: h1=9 busy, h2(39) = 7 - 4 = 3 -> (9 + 3) % 10 = ", ("2", "green"), " (direct hit!)."],
            ["Result: ", ("ZERO clustering pile-up", "teal"), "!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Walk every modulo probe carefully — university exams test exact step-by-step slot placement!",
    )

    # S19: Master Collision Comparison Table
    d.add_table_slide(
        "Master Comparison: Collision Resolution Strategies",
        "MASTER COMPARISON",
        [
            ["Technique", "Extra Memory", "Clustering?", "Max Load Factor α", "Cache Speed", "Best Application"],
            ["Separate Chaining", "Yes (SLL pointers)", "None", "Can exceed 1.0", "Medium (ptr chase)", "General dynamic maps (unordered_map)"],
            ["Linear Probing", "0 bytes", "Severe Primary", "Keep <= 0.70", "Best (linear scan!)", "Cache-hot small keys / Compilers"],
            ["Quadratic Probing", "0 bytes", "Secondary only", "Keep <= 0.50 (m prime)", "Good", "Moderate load open addressing"],
            ["Double Hashing", "0 bytes", "None at all!", "Keep <= 0.75", "Moderate (jumps)", "Dense open-addressed tables"],
        ],
        [2.20, 1.85, 1.85, 2.15, 1.90, 2.28],
        [
            ("Engineering Verdict: ", "navy"), "Pick ", ("Separate Chaining", "blue"), " when table fills variably & deletions are heavy; pick ",
            ("Linear Probing / Double Hashing", "teal"), " when tight RAM and low α demand peak cache performance!",
        ],
        notes="Compare all 4 strategies across clustering, load factor, and cache locality.",
    )

    # S20: 3-Col Progression
    d.add_three_col_slide(
        "Progression: Beginner to Advanced Hashing",
        "LEARNING LADDER",
        [
            ("Beginner Level", [
                ["Understand Symbol Table roles across Compiler phases."],
                ["Compute Division k % m and place keys in Chaining."],
                ["Identify when h(k1) == h(k2) collides."],
            ]),
            ("Intermediate Level", [
                ["Trace Linear, Quadratic & Double Hashing step-by-step."],
                ["Track Load Factor α = n/m & Tombstone (-2) deletes."],
                ["Pick prime m & R < m coprime steps."],
            ]),
            ("Advanced Engineering Level", [
                ["Design Polynomial Rolling Hashes for strings."],
                ["Tune α <= 0.7 with dynamic ", ("2x Prime Rehashing", "green"), "."],
                ["Compare Extendible / Linear Dynamic DB Hashing."],
            ]),
        ],
        notes="Summarize beginner to advanced hashing mastery.",
    )

    # S21: Bug Traps & Best Practices
    d.add_split(
        "Common Mistakes in Hash Table Labs & Exams",
        "DEBUGGING",
        "Design & Formula Bugs",
        [
            ["Picking m = 10 or m = 100 (looks only at last decimal digits -> massive collisions!)."],
            ["Allowing h2(k) == 0 in Double Hashing (infinite loop on collision!)."],
            ["Summing string ASCII values (\"STOP\" == \"POTS\")."],
        ],
        "Implementation & Deletion Bugs",
        [
            ["Overwriting deleted Linear Probing slots with EMPTY (-1) instead of TOMBSTONE (-2)."],
            ["Using % m without (k % m + m) % m on negative integers in C!"],
            ["Forgetting to reset or free Tombstones during Rehashing."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=HL_RED, r_bg=LIGHT_AMBER_BG, r_bdr=NAVY,
        notes="Point out negative k % m returning negative index in C if negative integers are hashed!",
    )

    # S22: Dictionary / Set ADT Real-World Ecosystem
    d.add_quad_slide(
        "Real-World Systems Powered by Hash Tables",
        "APPLICATIONS",
        [
            ("1. Compilers & Interpreters", [
                ["Symbol Tables resolve variable scope & types in O(1)."],
                ["Python dict / JS Objects store properties as compact hash tables!"],
            ]),
            ("2. Database Hash Joins & Indexes", [
                ["SQL INNER JOIN on huge unsorted tables builds an in-memory Hash Table in O(N + M)."],
                ["Beats O(N log N) Sort-Merge Join when RAM fits!"],
            ]),
            ("3. Caches, DNS & Deduplication", [
                ["Memcached / Redis / DNS servers map URLs & IP keys in microseconds."],
                ["Git & Cloud storage deduplicate identical file chunks via content hashes."],
            ]),
            ("4. Spell Checkers & Routing Tables", [
                ["Bloom Filters (bit-array + multiple hashes!) check membership with tiny RAM."],
                ["Caches misses cleanly before hitting slow disk DBs!"],
            ]),
        ],
        notes="Mention Bloom Filters & SQL Hash Joins briefly to connect hashing to databases and networks.",
    )

    # S23: Rehashing & Cost Amortization Proof Intuition
    d.add_split(
        "Why Dynamic Rehashing Stays Amortized O(1)",
        "AMORTIZED ANALYSIS",
        "Doubling Capacity (m -> 2m) Intuition",
        [
            ["Rehashing n items takes O(n) occasionally -> sounds slow?"],
            ["Wait! Before hitting capacity n, you had ", ("n/2 cheap O(1) inserts", "green"), " since last resize!"],
            ["Spreading O(n) resize work across n/2 previous inserts adds just ", ("<= 2 extra units per insert", "teal"), "!"],
        ],
        "Compare Against Fixed +10 Resize (Trap!)",
        [
            ["Growing hash table by +10 slots instead of x2 forces O(n²) total resize work -> ", ("disastrous!", "red"), "."],
            ["Geometric ~2x prime growth guarantees ", ("Amortized O(1)", "green"), " everywhere!"],
        ],
        notes="Contrast x2 geometric growth (Amortized O(1)) vs +C linear growth (O(n^2)).",
    )

    # S24: Module 8 Summary
    d.add_split(
        "Module 8 Complete Summary",
        "SUMMARY",
        "Key Hashing & Symbol Table Concepts",
        [
            ["Symbol Tables coordinate Lexical -> Syntax -> Semantic -> Codegen compiler phases."],
            ["Hash functions (Division, Mult, Mid-Square, Folding, Rolling) map keys in O(1)."],
            ["Chaining links collisions dynamically (α > 1 okay); Open Addressing probes array slots (Tombstones required!)."],
            ["Keep α <= 0.70 via prime table doubling for reliable O(1) lookup."],
        ],
        "Bridge to Module 9: Balanced Trees",
        [
            ["Hashing gives O(1) exact key match, EXCEPT it ", ("CANNOT sort keys or answer range queries (BETWEEN 20 AND 60)", "red"), "!"],
            ["Module 9 builds ", ("AVL, Red-Black, 2-3-4, B/B+, Splay, DST & Tries", "blue"), " for ordered & disk/prefix speed!"],
        ],
        notes="Exact contrast: Hash = O(1) point lookup; Module 9 Trees = O(log n) sorted & range queries!",
    )

    # S25: Viva Q&A
    d.add_quad_slide(
        "Module 8 Exam & Viva Practice Questions",
        "SELF CHECK",
        [
            ("Q1. Why Pick a Prime Table Size m?", [
                ["Avoids alignment with common powers of 2 or 10 in keys."],
                [("Ans:", "green"), " Minimizes clustering patterns cleanly!"],
            ]),
            ("Q2. Linear vs Quadratic vs Double Probing?", [
                ["Which eliminates BOTH Primary & Secondary clustering?"],
                [("Ans:", "blue"), " Double Hashing ((h1 + i*h2) % m)!"],
            ]),
            ("Q3. Why TOMBSTONE (-2) on Open Addressing Delete?", [
                ["Writing EMPTY stops subsequent probe chains early."],
                [("Ans:", "red"), " Search steps OVER Tombstones; Insert reuses them!"],
            ]),
            ("Q4. Can Hash Tables Answer Range Queries Fast?", [
                ["e.g., SELECT * WHERE marks BETWEEN 80 AND 95."],
                [("Ans:", "teal"), " NO! Keys scatter randomly -> use AVL / B+ Tree (Module 9)!"],
            ]),
        ],
        notes="Review all four Module 8 viva questions cleanly.",
    )

    # S26: Thank You
    d.add_thank_you("Module 8", "Next: Module 9 — AVL, 2-3-4, Red-Black, B/B+, Splay & Tries", "Conclude Module 8.")
    d.save()

    build_ds_notes_pdf({
        "mod_num": "Module 8",
        "title": "Symbol Tables, Hash Functions, Collision Resolution & Rehashing",
        "subtitle": "Syllabus Topic: Symbol Table in Compilers, Hash Methods, Chaining, Linear/Quadratic/Double Probing & Rehashing",
        "weightage": "04 Hrs | 10% Weightage",
        "sections": [
            {
                "badge": "8.1 Symbol Tables",
                "title": "Symbol Table ADT & Compiler Scope Stack",
                "bullets": [
                    "Compiles identifiers with <span class='kb'>Name, Type, Scope, Size, RAM Offset</span> across Lexical, Syntax, Semantic, IR, Optimizer &amp; Codegen phases.",
                    "Inner nested scopes push local hash tables checked <span class='kg'>inner-to-outer</span> for variable shadowing.",
                ],
                "diagram": svgs["m8_compiler_symtab"],
            },
            {
                "badge": "8.2 Hash Functions",
                "title": "Division, Multiplication, Mid-Square, Folding & Load Factor",
                "bullets": [
                    "<span class='kb'>Division:</span> <code>k % prime_m</code>. <span class='kb'>Multiplication:</span> <code>floor(m * ((k*A) mod 1))</code>. <span class='kb'>Mid-Square:</span> central digits of <code>k^2</code>.",
                    "<span class='kb'>Folding:</span> Shift or boundary sum of key chunks. <span class='kg'>String Rolling Hash:</span> <code>Sum(c[i] * P^i) % m</code> distinguishes anagrams.",
                    "<span class='kw'>Rehashing:</span> When <code>alpha = n/m &gt;= 0.70</code> (Open Addr), double to next prime &amp; re-insert (amortized <code>O(1)</code>).",
                ],
                "diagram": svgs["m8_hash_methods"],
            },
            {
                "badge": "8.3 Collisions",
                "title": "Separate Chaining vs Linear / Quadratic / Double Probing",
                "bullets": [
                    "<span class='kg'>Separate Chaining:</span> Each slot holds an SLL; allows <code>alpha &gt; 1</code>, zero tombstones needed. Avg search: <code>Theta(1 + alpha/2)</code>.",
                    "<span class='kw'>Linear Probing:</span> <code>(h(k) + i) % m</code> — best CPU cache locality but suffers <span class='kw'>Primary Clustering</span>.",
                    "<span class='kb'>Quadratic:</span> <code>(h(k) + i^2) % m</code> (Secondary clustering). <span class='kg'>Double Hashing:</span> <code>(h1(k) + i*h2(k)) % m</code> kills all clustering (ensure <code>h2(k) != 0</code>!).",
                    "<span class='kw'>Lazy Deletion Trap:</span> Always overwrite deleted Open Addressing slots with <code>TOMBSTONE (-2)</code>, never <code>EMPTY (-1)</code>!",
                ],
                "diagram": svgs["m8_hashing"],
                "code": {
                    "title": "linear_probing_tombstone.c",
                    "body": 'if(ht[slot] == EMPTY) return -1; // Search stops on EMPTY, steps OVER TOMB (-2)!\n// Insert reuses either EMPTY or TOMB!',
                    "output": "h(k)=k%7 Insert 50,700,76,85,92,73 -> [700, 50, 85, 92, 73, None, 76]",
                },
            },
        ],
        "quiz": [
            ("Why can't a Hash Table answer range queries efficiently?", "Keys are scattered pseudo-randomly without ordering; sorted range scans require Balanced Trees / B+ Trees."),
            ("Why pick a prime table size m in Division Hashing?", "Prevents correlations with binary or decimal patterns (e.g. even keys or shared factors) causing bucket pileups."),
            ("Compare Primary vs Secondary Clustering.", "Primary (Linear Probing) snowballs adjacent occupied runs; Secondary (Quadratic) makes equal-home keys trace identical offsets."),
            ("What constraint must h2(k) satisfy in Double Hashing?", "h2(k) must NEVER be 0 (infinite loop) and should be coprime to table size m."),
            ("Why use TOMBSTONE (-2) instead of EMPTY (-1) when deleting in Linear Probing?", "Setting EMPTY breaks lookup probe chains for later colliding elements; search must continue past deleted slots."),
            ("Why use geometric 2x prime expansion on Rehash rather than +10 slots?", "Doubling guarantees O(1) amortized insert cost; linear +C resizing costs O(n^2)."),
        ],
    }, out_pdf, TEMP_DIR)


# ==============================================================================
# MODULE 9: ADVANCED TREES — AVL, 2-3, 2-3-4, RED-BLACK, B/B+, SPLAY, DST, TRIE
# ==============================================================================
def build_mod9(svgs: dict[str, str]):
    out_pptx = os.path.join(OUT_DS, "Slides", "MOD-09 - Multiway and Balanced Search Trees - Slides.pptx")
    out_pdf = os.path.join(OUT_DS, "PDFs", "MOD-09 - Multiway and Balanced Search Trees Notes.pdf")
    d = DSDeck("Module 9", out_pptx, 30)

    # S1: Cover
    d.add_cover(
        "MODULE 9  |  04 HRS  |  10% WEIGHT",
        "AVL, Multiway, Red-Black, B/B+, Splay & Tries",
        [
            "From ", ("AVL & Red-Black Trees", "blue"), " to ",
            ("Disk B / B+ Trees", "teal"), " and ", ("Splay, DST & Prefix Tries", "green"),
        ],
        [
            ("Self-Balancing RAM", "AVL (LL, RR, LR, RL) & Red-Black Invariants"),
            ("Multiway & Disk", "2-3, 2-3-4 Splits, B-Tree & B+ Range Leaves"),
            ("Specialized Trees", "Splay Cache, Digital Search & O(L) Tries"),
        ],
        "Introduce Module 9: conquering BST worst-case skewness in RAM, Disks/Databases, and String Prefix search.",
    )

    # S2: Roadmap
    d.add_roadmap(
        "Module 9 Lecture Roadmap",
        "NAVIGATION",
        [
            ("1. Skewed BST Failure & AVL", "Why sorted inserts ruin BST -> Balance Factor & LL/RR/LR/RL", "SEC1"),
            ("2. AVL Build & C Structure", "Step-by-step {H,I,J,B,A} rotations + AVLNode C structure", "SEC2"),
            ("3. 2-3, 2-3-4 & Red-Black", "Top-down node splits, 5 RB color rules & AVL comparison", "SEC3"),
            ("4. B-Trees & B+ Trees", "SSD block math, B-Tree splits & B+ Pnext SQL range queries", "SEC4"),
            ("5. Splay, DST & Tries", "Zig/Zig-Zig cache, bitwise branching & O(L) Autocomplete Trie", "SEC5"),
            ("6. Master Matrix & Wrap-Up", "All 9 structures compared + Viva Q&As + Full Course Map", "SEC6"),
        ],
        "Preview all Module 9 advanced tree architectures.",
    )

    # S3: Story Hero
    d.add_story_hero_slide(
        "Story: Why Plain BSTs Collapse & Disks Need Wide Nodes",
        "INTUITION BUILDER",
        "Two Crises That Invented Module 9's Advanced Trees",
        [
            "Crisis 1 (Skewness): Insert Roll Numbers ", ("1, 2, 3, ..., 100,000", "red"),
            " sequentially into a normal BST -> builds a 100,000-tall vertical line (O(n)!). Crisis 2 (Slow Disks): Reading 1 node per SSD sector seek wastes 99% of a 4 KB disk block! Solution: ",
            ("Self-Balancing Rotations (AVL/RB)", "blue"), " fix RAM height, while ", ("Wide Multiway Nodes (B/B+)", "green"),
            " pack 100+ sorted keys per disk page!",
        ],
        [
            ("AVL & Red-Black", [
                ["Rotate links locally to guarantee ", ("h = O(log n)", "green"), " ALWAYS."],
                ["Powers C++ std::map & Linux schedulers."],
            ]),
            ("MySQL / NTFS B+ Trees", [
                ["Index 1 Billion disk rows in just ", ("3–4 SSD reads", "teal"), "!"],
                ["Linked leaf pointers answer BETWEEN instantaneously."],
            ]),
            ("Google Autocomplete Trie", [
                ["Follow 1 branch per typed character (O(L) independent of word count!)."],
                ["Zero hash collisions + sorted prefix completion!"],
            ]),
        ],
        "Frame the entire Module 9 syllabus around Skewness Prevention, Disk Block Efficiency, and Prefix Matching.",
        mark="SEC1",
    )

    # S4: AVL Trees Fundamentals
    d.add_split(
        "AVL Trees: Adelson-Velsky & Landis Invariant",
        "AVL BASICS",
        "Balance Factor Definition",
        [
            ["Invented in 1962 — the ", ("world's FIRST self-balancing BST", "teal"), "!"],
            ["For EVERY node N: ", ("Balance Factor (BF) = Height(Left) - Height(Right)", "red"), "."],
            [("Valid AVL States:", "green"), " Strictly ", ("BF in {-1, 0, +1}", "green"), "."],
            ["If any insertion/deletion pushes |BF| == 2, restore balance bottom-up via 1 or 2 rotations (O(1) links!)."],
        ],
        "Four Imbalance Cases & Matching Rotations",
        [
            [("LL Imbalance (BF = +2, left-left):", "blue"), " Single ", ("Right Rotation", "green"), "."],
            [("RR Imbalance (BF = -2, right-right):", "teal"), " Single ", ("Left Rotation", "green"), "."],
            [("LR Imbalance (BF = +2, child -1):", "red"), " Rotate child LEFT, then node RIGHT."],
            [("RL Imbalance (BF = -2, child +1):", "amber"), " Rotate child RIGHT, then node LEFT."],
        ],
        notes="Contrast Single (outer heavy LL/RR) vs Double (zigzag inner heavy LR/RL) clearly.",
    )

    # S5: Visual SVG AVL Rotations
    d.add_diagram_slide(
        "AVL Self-Balancing: Single vs Double Rotations",
        "VISUAL ROTATIONS",
        svgs["m9_avl"],
        [
            ("Rotation Secret: ", "navy"), "Single rotations pull straight outer lines (LL/RR) into O(log n) triangles; ",
            ("Double rotations (LR/RL)", "red"), " first straighten the zigzag bend, then balance — keeping ",
            ("100% sorted BST Inorder untouched", "green"), "!",
        ],
        notes="Trace Inorder keys {10, 20, 30} before and after rotation to prove sorted order is preserved!",
    )

    # S6: AVL Step-by-Step Build Trace ({H, I, J, B, A} + LR Demo)
    d.add_split(
        "Worked Trace: Building an AVL Tree Step-by-Step",
        "AVL DRY RUN",
        "Syllabus Example: Insert {H, I, J, B, A}",
        [
            ["1. Insert H, then I (H->right = I), then J (I->right = J)."],
            ["   H becomes BF = -2 (straight Right-Right!)."],
            ["2. Apply ", ("Single Left Rotation at H", "blue"), " -> I rises to Root (H left, J right), all BF = 0!"],
            ["3. Insert B (H->left=B, H.BF=+1, I.BF=+1 — valid!)."],
            ["4. Insert A (B->left=A) -> ", ("H hits BF = +2 (LL!)", "red"), " -> Right Rotate at H -> B(A, H)!"],
        ],
        "Verify Final AVL Tree & Height Guarantee",
        [
            ["Final Balanced Root = I, Left = B(A, H), Right = J."],
            ["All node BFs: I(+1), B(0), A(0), H(0), J(0) — ", ("100% valid AVL", "green"), "!"],
            ["Guaranteed Max Height: ", ("h <= 1.44 * log₂(n + 2)", "teal"), " -> worst-case O(log n) guaranteed forever!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="This {H, I, J, B, A} sequence comes straight from standard DS reference notes.",
        mark="SEC2",
    )

    # S7: AVL C Node & Rotation Snippet
    d.add_code(
        "C Snippet: AVL Node Structure & Right Rotation",
        "AVL C CODE",
        "avl_rotations.c",
        [
            "typedef struct AVL { int k, h; struct AVL *l, *r; } AVL;",
            "int ht(AVL *n) { return n ? n->h : 0; }",
            "int max(int a, int b) { return a > b ? a : b; }",
            "int getBF(AVL *n) { return n ? ht(n->l) - ht(n->r) : 0; }",
            "AVL* rightRotate(AVL *y) {",
            "    AVL *x = y->l, *T2 = x->r;",
            "    x->r = y; y->l = T2; // Rewire 2 pointers in O(1)!",
            "    y->h = 1 + max(ht(y->l), ht(y->r)); // Update child y FIRST!",
            "    x->h = 1 + max(ht(x->l), ht(x->r)); // Then new root x!",
            "    return x;",
            "}",
        ],
        "Critical Rotation Line Order",
        [
            ["Always save T2 = x->r (orphan middle subtree) and attach to y->l!"],
            ["Update y->h ", ("BEFORE", "red"), " x->h because y is now a child of x!"],
            ["All 4 rotations (LL, RR, LR, RL) execute in strict ", ("O(1) time", "green"), "."],
        ],
        "rightRotate(30 -> l:20 -> l:10) => Root 20(10, 30), all heights updated!",
        code_pt=10.8,
        notes="Point out why y->h MUST update before x->h cleanly.",
    )

    # S8: Multiway (m-Way) Search Trees
    d.add_split(
        "Multiway (m-Way) Search Trees: Why Multiple Keys/Node",
        "MULTIWAY TREES",
        "Limitations of 2-Way (Binary) Disk Trees",
        [
            ["Binary node holds 1 key and 2 pointers (4% of a 4 KB SSD page -> wastes 96%!)."],
            ["1,000,000 rows in binary tree -> height ~20 slow disk seeks (20 * 5ms = 100ms!)."],
        ],
        "General m-Way Search Tree Invariant",
        [
            ["Each node holds up to ", ("m - 1 sorted keys", "blue"), " and up to ", ("m child pointers", "teal"), "."],
            ["Keys partition value ranges: Subtree_0 < K1 < Subtree_1 < K2 ...."],
            ["Setting m = 100 shrinks height for 1,000,000 keys down to just ", ("3 levels", "green"), "!"],
            ["Unbalanced m-way trees still skew -> solved by ", ("2-3, 2-3-4 & B-Trees", "red"), "!"],
        ],
        notes="Use the 4 KB disk page justification for wide m-way nodes.",
    )

    # S9: 2-3 Trees & 2-3-4 Trees
    d.add_split(
        "2-3 Trees and 2-3-4 Trees: Perfect Leaf Balance",
        "2-3 & 2-3-4 TREES",
        "Exact Node Capacities & Equal Leaf Depth",
        [
            [("2-3 Tree (order 3):", "blue"), " Nodes are 2-nodes (1 key, 2 children) or 3-nodes (2 keys, 3 children)."],
            [("2-3-4 Tree (order 4):", "teal"), " Also allows 4-nodes (3 keys, 4 children) — root splits grow height upward equally so ", ("ALL leaves ALWAYS stay at the same depth", "green"), "!"],
        ],
        "Trace 2-3-4 Build: {10,20,30,40,50,60}",
        [
            ["1. Insert 10, 20, 30 -> single 4-node [10 | 20 | 30]."],
            ["2. Before inserting 40, split [10|20|30]: ", ("promote middle 20", "red"), " to Root -> [10], [30]."],
            ["3. Insert 40, 50 into right child -> [30 | 40 | 50]; Split before 60 pushes 40 up -> Root [20 | 40] with leaves [10], [30], [50 | 60]!"],
        ],
        notes="Walk carefully through pre-emptive splitting in 2-3-4 trees.",
        mark="SEC3",
    )

    # S10: Red-Black Trees
    d.add_split(
        "Red-Black Trees: 5 Rules & Real-World Dominance",
        "RED-BLACK TREES",
        "The Five Mandatory Red-Black Properties",
        [
            ["1. Every node is either ", ("RED", "red"), " or ", ("BLACK", "navy"), "."],
            ["2. ", ("Root", "navy"), " and every NULL leaf are ALWAYS ", ("BLACK", "navy"), "."],
            ["3. ", ("No Two Consecutive Reds:", "red"), " A RED node cannot have a RED child."],
            ["4. ", ("Equal Black-Height:", "green"), " Every root-to-NULL path has the SAME count of BLACK nodes."],
            ["Result: Longest path <= ", ("2 x Shortest path -> h <= 2 log₂(n+1)", "teal"), "!"],
        ],
        "Isomorphism & AVL vs Red-Black Choice",
        [
            ["Fun Equivalence: Every ", ("Red-Black Tree IS a 2-3-4 Tree", "blue"), " encoded in binary (Red links glue sibling keys into 3/4-nodes)!"],
            ["Requires at most ", ("2 rotations on insert / 3 on delete", "green"), " (AVL delete may cascade O(log n) rotations up!)."],
            ["Powers C++ std::map/set, Java TreeMap & Linux CFS scheduler!"],
        ],
        notes="Compare AVL (strict 1.44 log n faster lookup) vs Red-Black (O(1) bounded delete rotations faster write-heavy).",
    )

    # S11: AVL vs Red-Black Table
    d.add_table_slide(
        "AVL Tree vs Red-Black Tree: Side-by-Side",
        "AVL VS RED-BLACK",
        [
            ["Metric", "AVL Tree", "Red-Black Tree"],
            ["Balance Strictness", "Strict: |BF| <= 1 everywhere", "Looser: Black-Height balanced"],
            ["Worst-Case Height h", "1.44 log₂(n + 2) — shorter!", "2.00 log₂(n + 1)"],
            ["Search Speed", "Slightly faster (shallower tree)", "Slightly taller worst-case paths"],
            ["Insert / Delete Rotations", "Delete can cascade O(log n) rotations", "Guaranteed <= 2 (Ins) / <= 3 (Del) rotations!"],
            ["Extra Node Metadata", "1 int height (~4B)", "1 bit color (often packed into pointer bit!)"],
            ["Best Domain", "Read-heavy in-memory lookups", "Mixed insert/delete (C++ std::map, Linux OS)"],
        ],
        [2.50, 4.75, 4.98],
        [
            ("Engineering Verdict: ", "navy"), "Pick ", ("AVL", "blue"), " when searches outnumber updates 10:1; pick ",
            ("Red-Black", "red"), " for general-purpose OS/language libraries with frequent inserts & deletes!",
        ],
        notes="Walk through all 6 rows cleanly.",
    )

    # S12: B-Trees Fundamentals
    d.add_split(
        "B-Trees (Order m): Optimized for SSD & HDD Blocks",
        "B-TREES",
        "Why Disks Reject Binary Search Trees",
        [
            ["B-Tree generalizes 2-3-4 trees to arbitrary branching factor m (e.g., m = 200 keys fit in 1 4KB SSD block!)."],
            [("Node Key Rules (Order m):", "blue"), "\n- Root: 1 to m-1 keys (unless leaf).\n- Internal: ceil(m/2) - 1 to m - 1 keys.\n- ALL leaves stay at the exact same level!"],
        ],
        "B-Tree Insertion & Deletion Operations",
        [
            [("Insertion (Splits):", "teal"), " Insert into leaf; if full (m keys), split around median and push median UP (O(log_m N) disk reads)."],
            [("Deletion (Borrow / Merge):", "red"), " If node underflows < ceil(m/2)-1, borrow from rich sibling via parent OR merge 2 underflow siblings + parent separator!"],
        ],
        notes="Clarify order m child bounds vs m-1 key bounds clearly.",
        mark="SEC4",
    )

    # S13: B+ Trees Architecture
    d.add_split(
        "B+ Trees: Why MySQL & PostgreSQL Prefer B+ Over B-Tree",
        "B+ TREES",
        "Key Architectural Difference from B-Trees",
        [
            [("B-Tree:", "blue"), " Stores data records INSIDE BOTH internal nodes AND leaves."],
            [("B+ Tree:", "green"), " Internal nodes store ", ("ONLY routing index keys", "teal"), "; ALL actual data pointers live at Leaves!"],
            [("Bonus 1 (Higher Fan-Out):", "green"), " Without record payloads in internal nodes, ", ("2–4x more keys", "green"), " fit per 4 KB RAM/disk page -> even shallower height!"],
        ],
        "Sequential Pnext Leaves (Range Scans)",
        [
            ["Every Leaf links horizontally to its right sibling via ", ("Pnext", "red"), "."],
            ["To run SELECT * WHERE id BETWEEN 20 AND 60: find 20 once, then glide rightward across leaves without climbing back up!"],
            ["Powers ", ("MySQL InnoDB, PostgreSQL, SQLite, NTFS, ext4 & APFS", "blue"), "!"],
        ],
        notes="Highlight BOTH wins of B+ Trees: higher internal fan-out AND Pnext horizontal leaf scanning.",
    )

    # S14: Visual SVG B+ Tree
    d.add_diagram_slide(
        "B+ Tree Linked Data Leaves & SQL Range Query Scan",
        "VISUAL ARCHITECTURE",
        svgs["m9_bplus"],
        [
            ("Database Magic: ", "navy"), "Root [30 | 60] holds pure routing guides; ALL records live in ",
            ("sorted Leaf 1 -> Leaf 2 -> Leaf 3", "green"), " chained by red Pnext pointers for instant range scans!",
        ],
        notes="Walk through SELECT * WHERE key BETWEEN 20 AND 60 across Leaf 1 -> Leaf 2 -> Leaf 3.",
    )

    # S15: B-Tree vs B+ Tree Comparison Table
    d.add_table_slide(
        "B-Tree vs B+ Tree Comparison",
        "B VS B+ TREE",
        [
            ["Feature", "B-Tree", "B+ Tree"],
            ["Data Payload Storage", "Stored in Internal AND Leaf nodes", "Stored ONLY in Leaf nodes"],
            ["Internal Node Keys", "Keys NOT duplicated in leaves", "Routing separator copies exist in leaves too"],
            ["Branching Factor (Fan-Out)", "Smaller (payloads eat space)", "Larger (more routing keys per 4 KB block!)"],
            ["Single Point Lookup", "Can stop early at Root/Internal node", "Always descends to Leaf (predictable uniform latency)"],
            ["Sequential / Range Queries", "Must traverse up-and-down subtrees (O(k + log n))", "Ultra-fast linear Pnext leaf pointer scan!"],
            ["Real-World Adoption", "MongoDB WiredTiger (partial), older FS", "MySQL InnoDB, PostgreSQL, Oracle, NTFS, ext4"],
        ],
        [2.50, 4.70, 5.03],
        [
            ("DB Rule: ", "green"), "Every modern RDBMS defaults to ", ("B+ Trees", "green"),
            " because internal nodes hold more routing keys AND Pnext makes range queries effortless!",
        ],
        notes="Compare early-stop point lookups in B-Tree vs uniform leaf depth + Pnext scans in B+ Tree.",
    )

    # S16: Splay Trees & Digital Search Trees Theory
    d.add_split(
        "Splay Trees (Temporal Locality) & Digital Search Trees",
        "SPLAY & DST",
        "Splay Trees: Move-to-Root Cache",
        [
            ["Every accessed, inserted, or deleted node x is ", ("splayed up to Root", "teal"), " via Zig / Zig-Zig / Zig-Zag rotations!"],
            ["Stores NO height or color bit per node."],
            ["Single worst access can take O(n), yet ANY sequence of M operations guarantees ", ("Amortized O(log n)", "green"), "!"],
            ["Ideal when 20% hot keys get 80% queries (caches, GCC optimizer)."],
        ],
        "Digital Search Tree (DST): Branch on Key Bits!",
        [
            ["Stores keys in nodes like a BST, EXCEPT left/right decision tests ", ("binary bits of k (0=Left, 1=Right)", "blue"), " rather than k < node->key!"],
            ["Bit 0 checked at level 0, bit 1 at level 1, etc."],
            ["Max tree depth strictly bounded by ", ("key bit width w (e.g., 32 bits)", "red"), " regardless of sorted order!"],
        ],
        notes="Contrast Splay (temporal access cache) vs DST (radix bit-by-bit branching).",
        mark="SEC5",
    )

    # S17: Visual SVG 2-3-4 Split + Splay + DST
    d.add_diagram_slide(
        "Advanced Trees Visualized: 2-3-4 Split, Splay & DST",
        "VISUAL SUMMARY",
        svgs["m9_multiway_dst_splay"],
        [
            ("Three Distinct Ideas: ", "navy"), ("2-3-4", "blue"), " splits full nodes upward; ",
            ("Splay", "teal"), " bubbles hot accessed keys to Root (Zig-Zig/Zig-Zag); ",
            ("DST", "amber"), " branches strictly on individual key bits (0=L, 1=R)!",
        ],
        notes="Trace DST insertion of {4(100), 1(001), 5(101), 6(110)} bit by bit on the right panel.",
    )

    # S18: Trie (Prefix Tree) Deep Dive
    d.add_split(
        "Trie (Prefix Tree): O(L) String & Autocomplete Engine",
        "TRIE / PREFIX TREE",
        "How Tries Beat Hashing on Strings",
        [
            ["Stores strings character-by-character along edges (a..z array of 26 child pointers + bool wordEnd)."],
            ["Time complexity for Insert, Exact Search & Prefix Check = ", ("O(L)", "green"), " (L = word length) — ", ("INDEPENDENT of 10 Million stored words!", "red"), "!"],
            ["Shares common prefixes (\"and\", \"ant\", \"android\") cleanly in memory."],
        ],
        "Trie Gains vs Radix Compression",
        [
            [("Wins Over Hash Table:", "green"), " Alphabetical sorted listing (DFS), prefix autocomplete (startsWith(\"da\")), zero hash collisions!"],
            [("Memory Cost:", "red"), " Sparse 26 pointers per node wastes RAM -> solved by ", ("Compressed Radix / Patricia Tries", "teal"), "!"],
            ["Powers Google search suggestions, T9 dictionaries & IP longest-prefix routers."],
        ],
        notes="Explain why Hash Tables CANNOT answer 'find all words starting with ant' quickly, whereas Tries excel.",
    )

    # S19: Visual SVG Trie
    d.add_diagram_slide(
        "Trie Prefix Structure: \"and\", \"ant\" & \"dad\"",
        "VISUAL DIAGRAM",
        svgs["m9_trie"],
        [
            ("Shared Prefix Path: ", "navy"), "\"and\" and \"ant\" share root → a → n before branching at d* vs t*; searching startsWith(\"da\") verifies in just ",
            ("2 pointer hops (O(L))", "green"), "!",
        ],
        notes="Highlight * Marks wordEnd = 1 on d* and t* nodes.",
    )

    # S20..S30: Let's pack slides 20–30 cleanly with Trie C code, Master Table, Progression, Bug Traps, Exam Numericals, Grand Course Wrap-up (Mods 1–9), Viva Q&A, Thank You -> wait let's count carefully!
    # S20: Trie C Code
    d.add_code(
        "C Snippet: Trie Node, Insert & Search (O(L) Time)",
        "TRIE C CODE",
        "trie_prefix.c",
        [
            "typedef struct Trie { struct Trie *ch[26]; int wordEnd; } Trie;",
            "Trie* mkTrie() { Trie *n = (Trie*)calloc(1, sizeof(Trie)); return n; } // zeroed!",
            "void insert(Trie *root, const char *w) {",
            "    Trie *p = root;",
            "    for(int i = 0; w[i]; i++) {",
            "        int idx = w[i] - 'a';",
            "        if(!p->ch[idx]) p->ch[idx] = mkTrie();",
            "        p = p->ch[idx];",
            "    }",
            "    p->wordEnd = 1;",
            "}",
            "int search(Trie *root, const char *w) {",
            "    Trie *p = root;",
            "    for(int i = 0; w[i]; i++) { if(!(p = p->ch[w[i]-'a'])) return 0; }",
            "    return p->wordEnd; // returns 1 only if full word, not just prefix!",
            "}",
        ],
        "Notice calloc & wordEnd Details",
        [
            ["Using calloc(1, sizeof(Trie)) sets all 26 child pointers + wordEnd cleanly to 0/NULL!"],
            ["If \"and\" inserted and search \"an\": loop reaches 'n', returns p->wordEnd == 0 (prefix only!)."],
            ["Total steps = strlen(w) -> strict ", ("O(L)", "green"), " time!"],
        ],
        "Insert(and, ant, dad) | search(ant)=1 | search(an)=0 | startsWith(an)=1",
        code_pt=10.3,
        notes="Link calloc() back to Module 5 and show how cleanly it initializes 26 pointers.",
    )

    # S21: Splay Rotation Rules Deep Check
    d.add_split(
        "Splay Tree: Zig, Zig-Zig & Zig-Zag Rotation Cases",
        "SPLAY MECHANICS",
        "How Splaying Halves Deep Unbalanced Paths",
        [
            [("1. Zig (Parent = Root):", "blue"), " Single Left/Right rotation promotes x cleanly to Root."],
            [("2. Zig-Zig (Left-Left or Right-Right):", "green"), " Rotate ", ("Grandparent FIRST, then Parent", "red"), " (critical! Rotating Parent first does NOT compress long chains!)."],
            [("3. Zig-Zag (Left-Right or Right-Left):", "teal"), " Standard AVL double rotation (Parent then Grandparent)."],
        ],
        "Amortized Performance Guarantee",
        [
            ["Why Zig-Zig rotates Grandparent first? Proves ", ("Amortized O(log n)", "green"), " by halving every visited spine's depth!"],
            ["90/10 real-world access skewness (hot items queried repeatedly) runs ", ("EVEN FASTER than AVL (O(1) avg for top keys)", "teal"), "!"],
        ],
        notes="Emphasize Grandparent-before-Parent on Zig-Zig — the single theoretical subtle detail of Splay Trees!",
    )

    # S22: Master Comparison Table (All Module 9 Trees)
    d.add_table_slide(
        "Master Matrix: All Advanced Search Trees Compared",
        "MASTER COMPARISON",
        [
            ["Tree Structure", "Search / Ins / Del", "Balance Mechanism", "Storage Media", "Killer Strength"],
            ["AVL Tree", "Worst O(log n)", "|BF| <= 1 (1.44 log n)", "In-Memory RAM", "Fastest binary search lookups"],
            ["Red-Black Tree", "Worst O(log n)", "Color rules (2 log n)", "In-Memory RAM", "<= 3 delete rotations (STL/Kernel)"],
            ["2-3 / 2-3-4 Tree", "Worst O(log n)", "All leaves same depth", "RAM / Concept", "Direct blueprint for RB & B-Trees"],
            ["B-Tree / B+ Tree", "O(log_m N)", "Min ceil(m/2) keys/node", "SSD / HDD Disks", "B+ Pnext links SQL range queries"],
            ["Splay Tree", "Amortized O(log n)", "Move accessed key to Root", "In-Memory RAM", "Temporal hot-key cache without metadata"],
            ["DST & Trie", "O(w) / O(L)", "Key bits / Char alphabet", "RAM / Routers", "Prefix autocomplete & zero collisions"],
        ],
        [2.25, 1.95, 2.55, 1.85, 3.63],
        [
            ("Architecture Rule: ", "navy"), "Pick ", ("AVL/RB", "blue"), " for RAM dictionaries, ",
            ("B+ Tree", "green"), " for Disk Databases, ", ("Splay", "teal"), " for skewed hot caches, and ",
            ("Trie", "amber"), " for string prefix search!",
        ],
        notes="Walk across all 6 families — this unifies the entire Module 9 syllabus.",
        mark="SEC6",
    )

    # S23: Beginner -> Intermediate -> Advanced Progression
    d.add_three_col_slide(
        "Progression: Beginner to Advanced Search Trees",
        "LEARNING LADDER",
        [
            ("Beginner Level", [
                ["Spot BST skewness (O(n)) and compute AVL Balance Factors."],
                ["Identify LL, RR, LR, RL rotation patterns cleanly."],
                ["Trace basic Trie character insertions (a..z)."],
            ]),
            ("Intermediate Level", [
                ["Execute full AVL builds ({H,I,J,B,A}) and 2-3-4 node splits."],
                ["Verify the 5 Red-Black invariants & B+ Pnext range walks."],
                ["Trace bitwise 0/1 insertion paths in a DST."],
            ]),
            ("Advanced Engineering Level", [
                ["Select AVL vs RB vs B+ vs Splay vs Hash vs Trie for real systems."],
                ["Explain Splay Zig-Zig GP-first amortized analysis."],
                ["Optimize Trie memory via Radix / Patricia Compression."],
            ]),
        ],
        notes="Review beginner -> intermediate -> advanced synthesis across Module 9.",
    )

    # S24: Worked AVL & B-Tree Exam Numericals
    d.add_split(
        "Worked Exam Numerical: AVL LR Double Rotation",
        "EXAM PRACTICE",
        "Insert {30, 10, 20} into Empty AVL Tree",
        [
            ["1. Insert 30: Root 30 (BF=0)."],
            ["2. Insert 10: 30->left = 10 (30.BF = +1, 10.BF = 0)."],
            ["3. Insert 20: 10->right = 20 -> 30.BF = +2 & child 10.BF = -1 (opposite signs -> ", ("LR Imbalance!", "red"), ")."],
        ],
        "Two-Step LR Resolution",
        [
            ["Step A: ", ("Left Rotate child 10", "blue"), " -> 20 moves up (20->left = 10), tree becomes straight LL (30 -> 20 -> 10)."],
            ["Step B: ", ("Right Rotate root 30", "green"), " -> 20 rises to Root (20->left=10, 20->right=30)."],
            ["All BF = 0 — sorted Inorder 10, 20, 30 preserved!"],
        ],
        notes="Contrast opposite-sign BF (+2, -1 -> Double LR!) vs same-sign (+2, +1 -> Single LL!).",
    )

    # S25: Common Exam Traps & Bug Checklist
    d.add_split(
        "Common Mistakes in Advanced Trees Exams",
        "DEBUGGING",
        "AVL, Red-Black & Splay Mistakes",
        [
            ["Doing a single Right Rotation on LR (+2, -1) imbalance (produces invalid RL!)."],
            ["Reversing BF = Right - Left vs Left - Right mid-problem -> stick to ONE sign convention!"],
            ["Rotating Parent before Grandparent in Splay Zig-Zig (fails depth halving)."],
            ["Forgetting T2 = x->r middle subtree re-attachment during rotation!"],
        ],
        "B/B+ Tree, DST & Trie Mistakes",
        [
            ["Claiming B-Tree internal nodes duplicate keys (only ", ("B+ Tree", "green"), " duplicates separator keys!)."],
            ["Counting keys instead of children for Order m vs Min Keys ceil(m/2)-1."],
            ["Returning 1 on Trie search(\"an\") when only \"and\" was inserted (wordEnd check!)."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=HL_RED, r_bg=LIGHT_AMBER_BG, r_bdr=NAVY,
        notes="Check every one of these 7 traps before exams.",
    )

    # S26: Complete Course Wrap-Up (Modules 1 to 9 Grand Map!)
    d.add_table_slide(
        "Grand Semester Synthesis: Choosing From Modules 1–9",
        "FULL COURSE MAP",
        [
            ["Problem Need / Bottleneck", "Best Data Structure (Module)", "Time Complexity", "Why It Wins"],
            ["Fast fixed grid / matrix indexing", "1D / 2D Array / Sparse (Mod 2)", "O(1) access", "Contiguous cache + offset math"],
            ["Fast search on static sorted array", "Binary Search (Mod 3)", "O(log n)", "Zero extra pointer RAM"],
            ["LIFO / Undo / FIFO / Scheduling", "Stack, Circular Q, Deque (Mod 4)", "O(1)", "Strict end-only modulo wrap"],
            ["Dynamic unpredictable edits / Poly", "SLL / DLL / Linked App (Mod 5–6)", "O(1) head / O(m+n)", "Heap growth without fixed MAX"],
            ["Hierarchical / Shortest Path / MST", "BST, Heap, Huffman, Graph (Mod 7)", "O(log n) / O(E log V)", "Models non-linear networks cleanly"],
            ["Instant Key-Value point lookup", "Hash Table + Rehashing (Mod 8)", "O(1) expected", "Compiles keys directly to buckets"],
            ["Sorted RAM / Disk Index / Prefix", "AVL/RB, B+ Tree, Trie (Mod 9)", "O(log n) / O(L)", "Guaranteed balance + range/prefix queries"],
        ],
        [2.95, 2.85, 2.00, 4.43],
        [
            ("Full SECE2221 Vision: ", "navy"), "True Data Structures mastery means seeing ",
            ("Modules 1–9 as ONE unified engineering toolbox", "green"), " — never forcing an array where a B+ Tree, Hash Table, or Graph belongs!",
        ],
        notes="Show students how all 9 modules interlock into one complete engineering decision map.",
    )

    # S27: Exam Revision Checklist
    d.add_split(
        "Final University Exam & Coding Interview Checklist",
        "EXAM PREP",
        "Top High-Yield Derivations & Numericals",
        [
            ["Mod 2: 2D Row/Column-Major Address Math with negative lower bounds + Sparse Triplet."],
            ["Mod 3–4: Radix passes, Infix → Postfix → Eval trace, Circular Queue wrap, Hanoi 2ⁿ-1."],
            ["Mod 7 (25%!): Reconstruct BT (In+Pre), BST Delete Case 3, Huffman bits, Kruskal/Prim MST & Dijkstra."],
            ["Mod 8–9: Linear/Double Hashing slots + Tombstones, AVL {H,I,J,B,A} rotations, B+ Pnext."],
        ],
        "Code & Viva Essentials",
        [
            ["Master pointer hygiene: guard NULL, free Heap blocks, if(!front) rear=NULL, malloc vs calloc."],
            ["State Exact Complexities: Binary O(log n), Radix O(d(n+b)), Build-Heap O(n), Dijkstra O(E log V), Trie O(L)."],
        ],
        notes="Final pre-exam checklist summarizing top mark-scoring topics across Modules 1–9.",
    )

    # S28: Summary
    d.add_split(
        "Module 9 Complete Summary",
        "SUMMARY",
        "What You Mastered in Module 9",
        [
            ["AVL Trees enforce |BF| <= 1 (1.44 log n) via LL, RR, LR, RL rotations."],
            ["Red-Black Trees enforce 5 color invariants (2 log n) matching 2-3-4 splits with <= 3 delete rotations."],
            ["B-Trees and B+ Trees maximize SSD fan-out (Pnext linked leaves power SQL range queries)."],
            ["Splay Trees cache hot keys; DST branches by bits; Tries deliver O(L) prefix autocomplete."],
        ],
        "Congratulations on Completing SECE2221!",
        [
            ["You have progressed from basic primitive types (Module 1) to ", ("production database B+ Trees, Graphs, Hashing & Tries (Modules 7–9)", "green"), "!"],
            ["Practice all 11 Lab Practicals alongside these lecture notes!"],
        ],
        notes="Congratulate students on completing the full 9-module SECE2221 Data Structures journey.",
    )

    # S29: Viva Q&A
    d.add_quad_slide(
        "Module 9 Exam & Viva Practice Questions",
        "SELF CHECK",
        [
            ("Q1. Single vs Double AVL Rotation Trigger?", [
                ["Compare signs of node BF = +2/-2 and heavy child BF."],
                [("Ans:", "blue"), " Same signs (+2, +1 or -2, -1) -> Single (LL/RR); Opposite signs -> Double (LR/RL)!"],
            ]),
            ("Q2. Why Red-Black Over AVL in C++ std::map?", [
                ["Heavy real-world mixed insert + erase workloads."],
                [("Ans:", "red"), " Red-Black guarantees <= 2–3 rotations (O(1)); AVL delete can cascade O(log n)!"],
            ]),
            ("Q3. Two Big Wins of B+ Tree Over B-Tree?", [
                ["Used in MySQL InnoDB & NTFS file systems."],
                [("Ans:", "green"), " Larger internal fan-out + horizontal Pnext leaf pointers for fast SQL range scans!"],
            ]),
            ("Q4. Trie Time Complexity for Searching ant in 1M Words?", [
                ["Does N = 1,000,000 affect Trie search time?"],
                [("Ans:", "teal"), " NO! Strictly O(L) = 3 hops (L = query length)!"],
            ]),
        ],
        notes="Final oral viva Q&A for Module 9.",
    )

    # S30: Thank You
    d.add_thank_you("Module 9 & Course Complete", "Best Wishes for SECE2221 Exams & Coding Interviews!", "Conclude Module 9 and full Data Structures lecture series.")
    d.save()

    build_ds_notes_pdf({
        "mod_num": "Module 9",
        "title": "AVL, 2-3, 2-3-4, Red-Black, B/B+, Splay, Digital Search Trees & Tries",
        "subtitle": "Syllabus Topic: Height-Balanced AVL, Multiway 2-3/2-3-4, Red-Black, B/B+ Trees, Splay, DST & Tries",
        "weightage": "04 Hrs | 10% Weightage",
        "sections": [
            {
                "badge": "9.1 AVL & Multiway",
                "title": "AVL Balance Rotations (LL, RR, LR, RL) & Red-Black / 2-3-4",
                "bullets": [
                    "<span class='kw'>AVL Invariant:</span> <code>BF = H_L - H_R in {-1, 0, +1}</code> guarantees <code>h &lt;= 1.44 log2(n)</code>. Same-sign imbalance -> Single (<code>LL/RR</code>); Opposite-sign -> Double (<code>LR/RL</code>).",
                    "<span class='kb'>2-3 / 2-3-4 Trees:</span> Split full 4-nodes upward so all leaves maintain equal depth (isomorphic to Red-Black Trees).",
                    "<span class='kg'>Red-Black Trees:</span> 5 rules (Root/NULL Black, no Red-Red parent-child, equal Black-Height) -> <code>&lt;= 3</code> delete rotations (C++ <code>std::map</code>, Linux).",
                ],
                "diagram": svgs["m9_avl"],
                "tip": "Syllabus Build Trace: Inserting {H, I, J, B, A} triggers Left Rotate on H (for I-J) and Right Rotate on H (for B-A) -> Root I with B(A,H) and J.",
            },
            {
                "badge": "9.2 B & B+ Trees",
                "title": "Disk-Optimized B-Trees & B+ Trees with Pnext Range Links",
                "bullets": [
                    "<span class='kb'>B-Tree (Order m):</span> Nodes hold <code>ceil(m/2)-1</code> to <code>m-1</code> keys, packing 100+ keys per 4 KB SSD page for 3–4 disk read height.",
                    "<span class='kg'>B+ Tree Upgrade:</span> Internal nodes store ONLY routing keys (higher fan-out!), while ALL data lives in leaves chained by <code>Pnext</code> for instant SQL <code>BETWEEN</code> range queries.",
                ],
                "diagram": svgs["m9_bplus"],
            },
            {
                "badge": "9.3 Splay, DST & Tries",
                "title": "Splay Trees, Digital Search Trees & O(L) Prefix Tries",
                "bullets": [
                    "<span class='kb'>Splay Tree:</span> Moves every accessed node to Root via <code>Zig</code>, <code>Zig-Zig (GP first!)</code>, and <code>Zig-Zag</code> -> Amortized <code>O(log n)</code> with zero balance metadata.",
                    "<span class='kb'>Digital Search Tree (DST):</span> Stores keys in nodes and branches strictly on individual binary bits (<code>0=L, 1=R</code>) up to bit-width <code>w</code>.",
                    "<span class='kg'>Trie (Prefix Tree):</span> Branches 1 link per character (<code>a..z</code>) for <span class='kg'>O(L)</span> exact/prefix search independent of dictionary size.",
                ],
                "diagram": svgs["m9_multiway_dst_splay"],
                "table": {
                    "headers": ["Tree", "Search/Ins/Del", "Key Rule", "Best Real-World Use"],
                    "rows": [
                        ["AVL Tree", "O(log n) worst", "|BF| <= 1", "Read-heavy RAM lookups"],
                        ["Red-Black Tree", "O(log n) worst", "No Red-Red; equal Black-H", "C++ std::map, Linux CFS"],
                        ["B+ Tree", "O(log_m N)", "Data at Pnext-linked leaves", "MySQL InnoDB, NTFS, ext4"],
                        ["Splay Tree", "O(log n) amort.", "Splay accessed key to Root", "Hot-key temporal caches"],
                        ["Trie", "O(L) query len", "Shared char prefixes + wordEnd", "Autocomplete, IP routing"],
                    ],
                },
            },
        ],
        "quiz": [
            ("How do you decide Single vs Double rotation in an AVL tree?", "Check BF signs: same sign (+2/+1 or -2/-1) uses Single LL/RR; opposite signs (+2/-1 or -2/+1) use Double LR/RL."),
            ("Why do C++ std::map and Java TreeMap use Red-Black instead of AVL?", "Red-Black guarantees at most 2 insert / 3 delete rotations, whereas AVL deletion can cascade O(log n) rotations."),
            ("Explain why B+ Trees outperform B-Trees on SQL BETWEEN range scans.", "B+ leaves store all records sorted and chained via Pnext links, allowing linear scanning without re-traversing parent nodes."),
            ("What order must Zig-Zig rotations happen in a Splay Tree?", "Rotate Grandparent FIRST, then Parent, which provably halves deep path lengths for amortized O(log n)."),
            ("How does a Digital Search Tree decide left vs right branching?", "By testing the k-th binary bit (0=Left, 1=Right) of the integer key rather than comparing two keys directly."),
            ("What happens if search(\"an\") is called on a Trie containing only \"and\"?", "Loop walks a->n cleanly, then checks wordEnd == 0 and returns False (0), whereas startsWith(\"an\") returns True (1)."),
        ],
    }, out_pdf, TEMP_DIR)


if __name__ == "__main__":
    all_svgs = build_all_svgs()
    build_mod7(all_svgs)
    build_mod8(all_svgs)
    build_mod9(all_svgs)
    print("Modules 7-9 Lectures & Notes built cleanly!")
