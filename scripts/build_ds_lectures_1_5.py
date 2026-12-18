"""Build Complete Lecture PPTX Decks + A4 Notes PDFs for SECE2221 Data Structures Modules 1 to 5."""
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


def run_modules_1_to_5():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    diag = generate_all_ds_diagrams(os.path.join(root, "temp", "ds_diagrams"))
    verified = json.load(open(os.path.join(root, "temp", "ds_verified_outputs.json"), encoding="utf-8"))
    s_dir = os.path.join(root, "output", "DS", "Lecture", "Slides")
    p_dir = os.path.join(root, "output", "DS", "Lecture", "PDFs")
    tmp = os.path.join(root, "temp")

    # =========================================================================
    # MODULE 1: INTRODUCTION TO DATA STRUCTURES (04 Hrs | 10%)
    # =========================================================================
    d1 = DSDeck("Module 1", os.path.join(s_dir, "MOD-01 - Introduction to Data Structures - Slides.pptx"), 12)
    d1.add_cover(
        "SECE2221  •  SECTION I  •  MODULE 1",
        "Module 1: Introduction to Data Structures",
        ["Basic Terminology, ", ("Primitive vs Non-Primitive", "red"), ", Linear & Non-Linear + ", ("6 Core Operations", "blue")],
        [("Syllabus Ref", "SECE2221 • Mod 01 (04 Hrs, 10%)"), ("Course Outcome", "CO1: Differentiate Primitive & Non-Primitive"), ("Key Focus", "Memory Efficiency & Classification")],
        "Welcome to SECE2221 Data Structures Module 1. Establish foundational terminology and how programs organize memory.",
    )
    d1.add_roadmap("Module 1 Lecture Roadmap", "MOD-01 OUTLINE", [
        ("C Foundations & Basic Terms (Slides 3–4)", "Data types, variables, operators + Data, Information, Field, Record & File", "Terms"),
        ("Classification Hierarchy (Slides 5–6)", "Visual tree dividing Primitive vs Non-Primitive & Linear vs Non-Linear", "Classify"),
        ("Linear & Non-Linear Catalog (Slides 7–8)", "Arrays, Linked Lists, Stacks, Queues + Trees, Heaps & Graphs", "Catalog"),
        ("6 Operations, ADT & Summary (Slides 9–12)", "Traversal, Insertion, Deletion, Search, Sort, Update, ADT & Recap", "Ops"),
    ], "Preview the four logical parts of Module 1.")
    d1.add_split(
        "C Prerequisites: Data Types, Variables & Control Flow", "PREREQUISITES",
        "Building Blocks Before DS:",
        [
            [("Data Type: ", "blue"), "Defines size & value kind (", ("int, char, float, double, bool", "teal"), ")."],
            [("Variable: ", "teal"), "Named memory box holding a stored value."],
            [("Operators: ", "red"), "Arithmetic (+, -, *, /, %), Relational (==, !=, <), Logical (&&, ||, !)."],
            [("Control & Modularity: ", "green"), "if-else decisions, for/while loops & reusable functions."],
        ],
        "Why Data Structures Matter (GfG / W3Schools):",
        [
            [("Fast Access: ", "green"), "Choosing the right structure cuts search from ", ("O(n) to O(1) or O(log n)", "red"), "."],
            [("Memory Control: ", "blue"), "Avoids wasted RAM across millions of records."],
            [("Real-Life Analogy: ", "amber"), "Searching an unindexed pile of papers vs an alphabetically tabbed ", ("library cabinet", "teal"), "!"],
        ],
        notes="Bridge SECE1020 C programming basics directly into why Data Structures determine speed and memory.",
    )
    d1.add_split(
        "Basic Data Terminology & Hierarchy", "BASIC TERMINOLOGY",
        "Core Definitions:",
        [
            [("Data (Raw Facts): ", "red"), "45, \"Amit\", True — raw values with no context alone."],
            [("Information: ", "green"), "Processed data with meaning (\"Amit scored 85, Age 45\")."],
            [("Data Structure: ", "teal"), "Organized way to store data for ", ("efficient access & modification", "blue"), "."],
            [("Element / Entity: ", "navy"), "Single stored item or real-world object (Student, Book)."],
        ],
        "Database Record Hierarchy:",
        [
            [("1. Field: ", "blue"), "Single attribute column (e.g., RollNo = 101)."],
            [("2. Record: ", "teal"), "Group of related fields for one Student (RollNo + Name + Marks)."],
            [("3. File: ", "green"), "Collection of all Student records on disk."],
            [("Key Takeaway: ", "amber"), "Data → Field → Record → File → Data Structure!"],
        ],
        mark="Terms",
        notes="Walk students from raw values like 45 up to structured records and files.",
    )
    d1.add_diagram_slide(
        "Complete Classification of Data Structures", "HIERARCHY VISUAL",
        diag["m1_classify"],
        [("Classification Rule: ", "red"), "Primitive types hold single atomic values in hardware, while ", ("Non-Primitive structures", "teal"), " organize collections linearly or hierarchically."],
        mark="Classify",
        notes="Use the visual classification hierarchy to anchor every data structure students will study from Module 2 to Module 9.",
    )
    d1.add_split(
        "Primitive vs Non-Primitive Data Structures", "CLASSIFICATION",
        "Primitive Data Structures:",
        [
            [("Built-In by C: ", "blue"), "Predefined directly in the language compiler."],
            [("Atomic Value: ", "teal"), "Stores a ", ("single value", "red"), " at one location."],
            [("C Examples: ", "green"), "int (4B), float (4B), char (1B), double (8B), pointer."],
        ],
        "Non-Primitive Data Structures:",
        [
            [("Derived / Composite: ", "teal"), "Built by combining primitive types."],
            [("Multi-Element: ", "blue"), "Stores homogeneous or heterogeneous collections dynamically."],
            [("Two Branches: ", "red"), "Linear (sequential) vs Non-Linear (trees/graphs)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Highlight C01 explicitly: contrast single-value primitives with structured non-primitives.",
    )
    d1.add_split(
        "Linear Data Structures: Sequential Memory Models", "LINEAR DS",
        "4 Classic Linear Structures:",
        [
            [("Array: ", "blue"), "Fixed size, ", ("contiguous RAM", "red"), ", O(1) index access."],
            [("Linked List: ", "teal"), "Dynamic nodes linked via ", ("next pointers", "teal"), " + trailing NULL."],
            [("Stack (LIFO): ", "green"), "Insert/delete only at TOP — e.g., stack of plates or Undo."],
            [("Queue (FIFO): ", "amber"), "Insert at REAR, delete at FRONT — e.g., ticket counter line."],
        ],
        "Additional Linear Variants:",
        [
            [("Deque: ", "blue"), "Double-ended queue allowing insertion & deletion at both ends."],
            [("String: ", "teal"), "Character array terminated by ", ("'\\0' null byte", "red"), " in C."],
            [("Key Advantage: ", "green"), "Single-level traversal visits every item from index 0 to n-1 cleanly."],
        ],
        notes="Connect Stacks and Queues to everyday analogies: pile of books (LIFO) vs bus ticket line (FIFO).",
    )
    d1.add_split(
        "Non-Linear Data Structures: Trees & Graphs", "NON-LINEAR DS",
        "Trees (Hierarchical Structure):",
        [
            [("Parent-Child Links: ", "teal"), "Organizes folders, org charts & compilers."],
            [("Tree Variants: ", "blue"), "Binary Tree, ", ("BST (O(log n))", "green"), ", Heap, AVL, B-Tree & B+ Tree."],
            [("Tries: ", "violet"), "Prefix trees powering keyboard autocomplete."],
        ],
        "Graphs (Network Connections):",
        [
            [("Vertices & Edges: ", "red"), "Models cities, social networks & web links (", ("G = (V, E)", "red"), ")."],
            [("Graph Types: ", "blue"), "Directed, Undirected & Weighted Graphs."],
            [("Traversal: ", "green"), "BFS & DFS explore multi-level connections (Module 7)."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_AMBER_BG, r_bdr=RGBColor(180, 83, 9),
        notes="Contrast linear single-level traversal with multi-level trees and arbitrary graph networks.",
    )
    d1.add_quad_slide(
        "Six Fundamental Operations on Data Structures", "6 CORE OPERATIONS",
        [
            ("1. Traversal & 2. Insertion", [
                [("Traversal: ", "blue"), "Visit every element once (printing an array)."],
                [("Insertion: ", "green"), "Add a new element (push() onto stack or insert node)."],
            ]),
            ("3. Deletion & 4. Searching", [
                [("Deletion: ", "red"), "Remove an existing item (dequeue() from queue)."],
                [("Searching: ", "teal"), "Locate index/position (Linear O(n) vs Binary O(log n))."],
            ]),
            ("5. Sorting & 6. Updation", [
                [("Sorting: ", "blue"), "Arrange ascending/descending (Bubble, Quick, Radix)."],
                [("Updation: ", "green"), "Modify an existing element in-place via index or pointer."],
            ]),
            ("Algorithm Complexity Basics (W3Schools)", [
                [("Time Complexity: ", "red"), "How runtime scales with input size n (e.g., O(1), O(log n), O(n²))."],
                [("Space Complexity: ", "teal"), "Extra RAM needed beyond the input itself."],
            ]),
        ],
        mark="Ops",
        notes="Explain all 6 operations cleanly with W3Schools Big-O notation framing.",
    )
    d1.add_table_slide(
        "Linear vs Non-Linear Data Structures Comparison", "COMPARISON",
        [
            ["Dimension", "Linear Data Structures", "Non-Linear Data Structures"],
            ["Arrangement", "Sequential, single-level order", "Hierarchical or network (multi-level)"],
            ["Traversal", "Single pass visits all elements", [("Multiple paths / passes (DFS, BFS)", 14.0, True, HL_TEAL)]],
            ["Memory Efficiency", "Arrays waste pre-allocated slots", [("Dynamic links allocated per node", 14.0, True, HL_GREEN)]],
            ["Examples", "Array, Linked List, Stack, Queue", "Binary Tree, BST, AVL, Heap, Graph"],
            ["Complexity", "Simple to code in C arrays", "Better search/model power (O(log n))"],
        ],
        [2.60, 4.70, 4.93],
        [("Exam Tip: ", "red"), "Choose Linear structures for simple sequences/histories; choose Non-Linear ", ("Trees & Graphs", "teal"), " for hierarchies, fast indexing & shortest-path networks."],
        notes="Summarize Module 1 comparison for 5-mark university exam questions.",
    )
    d1.add_split(
        "ADT Concept & Module 1 Exam Revision", "ADT & REVISION",
        "What Is an Abstract Data Type (ADT)?",
        [
            [("Logical Behavior Only: ", "blue"), "Defines WHAT operations exist, hiding ", ("HOW they are coded", "red"), "."],
            [("Example — List/Stack ADT: ", "teal"), "push(), pop(), peek() work whether backed by Array OR Linked List."],
            [("CO1 Milestone Achieved: ", "green"), "Ready for Module 2: Arrays & Sparse Matrices!"],
        ],
        "Quick Revision Questions:",
        [
            [("Q1. Raw data vs Information? ", "blue"), "45 is raw data; \"Age = 45 yrs\" is information."],
            [("Q2. Why are Arrays linear? ", "teal"), "Elements sit sequentially in contiguous RAM."],
            [("Q3. List 6 DS operations: ", "green"), "Traverse, Insert, Delete, Search, Sort, Update."],
        ],
        notes="Review ADT intuition and quick viva questions.",
    )
    d1.add_thank_you("MODULE 1 COMPLETE", "Next: Module 2 — Arrays, Sparse Matrices & Row/Column-Major Order")
    d1.save()

    build_ds_notes_pdf({
        "mod_num": "Module 1", "title": "Introduction to Data Structures",
        "subtitle": "Basic Terminology, Primitive vs Non-Primitive, Linear & Non-Linear DS, 6 Operations & ADT Basics",
        "weightage": "04 Hours | 10% Weightage",
        "sections": [
            {"badge": "Terminology", "title": "Data, Information & Record Hierarchy",
             "bullets": [
                 '<span class="kw">Data:</span> Raw unorganized facts (e.g., 45, "Amit", True) without context.',
                 '<span class="kb">Information:</span> Meaningful processed data ("Student Amit scored 85 marks").',
                 '<span class="kg">Hierarchy:</span> Field (single attribute) → Record (group of fields) → File (collection of records).',
             ],
             "analogy": "A raw library pile of loose book slips is Data; arranging them into an indexed catalog drawer is a Data Structure!"},
            {"badge": "Classification", "title": "Primitive vs Non-Primitive & Linear vs Non-Linear",
             "bullets": [
                 '<span class="kb">Primitive:</span> Built-in atomic types (<code>int</code>, <code>float</code>, <code>char</code>, <code>double</code>, pointer).',
                 '<span class="kg">Non-Primitive Linear:</span> Array, Linked List, Stack (LIFO), Queue (FIFO), Deque, String.',
                 '<span class="kw">Non-Primitive Non-Linear:</span> Trees (Binary, BST, AVL, Heap, B-Tree), Graphs &amp; Tries.',
             ],
             "diagram": diag["m1_classify"]},
            {"badge": "Operations", "title": "6 Operations & Linear vs Non-Linear Table",
             "bullets": [
                 '<span class="kb">Operations:</span> Traversal (visit all), Insertion (add), Deletion (remove), Searching (locate), Sorting (order), Updation (modify).',
                 '<span class="kg">ADT (Abstract Data Type):</span> Mathematical specification of operations independent of Array vs Linked List implementation.',
             ],
             "table": {"headers": ["Aspect", "Linear DS", "Non-Linear DS"],
                       "rows": [["Order", "Sequential (1 level)", "Hierarchical / Network"],
                                ["Memory", "Contiguous (Array) or Linked", "Dynamic pointers / adjacency"],
                                ["Examples", "Array, Stack, Queue, LL", "BST, AVL, Heap, Graph, Trie"]]}},
        ],
        "quiz": [
            ("Differentiate Primitive and Non-Primitive data structures.", "Primitives hold single atomic values built into C (int, char); Non-primitives organize multi-element collections (Array, Tree, Graph)."),
            ("Why is Stack called LIFO and Queue called FIFO?", "Stack removes the Last Inserted element first via top; Queue removes the First Inserted element first via front."),
            ("What are the 6 standard operations on Data Structures?", "Traversal, Insertion, Deletion, Searching, Sorting, and Updation."),
        ],
    }, os.path.join(p_dir, "MOD-01 - Introduction to Data Structures Notes.pdf"), tmp)

    # =========================================================================
    # MODULE 2: ARRAY & SPARSE MATRICES (04 Hrs | 10%)
    # =========================================================================
    d2 = DSDeck("Module 2", os.path.join(s_dir, "MOD-02 - Array - Slides.pptx"), 13)
    d2.add_cover(
        "SECE2221  •  SECTION I  •  MODULE 2",
        "Module 2: Arrays & Sparse Matrices",
        ["1D/2D Arrays, ", ("Array as ADT", "blue"), ", C Operations, ", ("Sparse Triplet Format", "red"), " & Row/Column-Major Order"],
        [("Syllabus Ref", "SECE2221 • Mod 02 (04 Hrs, 10%)"), ("Access Speed", "O(1) Random Access via Index"), ("Memory Focus", "Contiguous RAM & Triplet Table")],
        "Welcome to Module 2 covering 1D & 2D arrays, Array ADT, C traversal/insertion/deletion, Sparse Matrices, and memory order.",
    )
    d2.add_roadmap("Module 2 Lecture Roadmap", "MOD-02 OUTLINE", [
        ("Array Basics & ADT (Slides 3–5)", "Contiguous RAM, 0-based indexing, fixed size, homogeneous ADT & complexity", "Basics"),
        ("1D & 2D Array C Code (Slides 6–8)", "Declaration, partial initialization, Insert/Delete shifting & verified output", "Code"),
        ("Sparse Matrices & Order (Slides 9–11)", "Triplet (Row, Col, Val) representation + Row-Major vs Column-Major addresses", "Sparse"),
        ("Applications & Summary (Slides 12–13)", "Matrix math, exam formula recap & quick viva preparation", "Wrap"),
    ], "Module 2 roadmap covering Arrays, Sparse matrices, and Row/Column-major memory ordering.")
    d2.add_split(
        "Array Definition, 1D Declaration & Initialization", "1D ARRAYS",
        "Key Properties of Arrays:",
        [
            [("Homogeneous Collection: ", "blue"), "Stores elements of the ", ("same data type", "red"), " under one name."],
            [("Contiguous Memory: ", "teal"), "Elements sit side-by-side in RAM allowing ", ("O(1) random access", "green"), "."],
            [("Fixed Capacity: ", "red"), "Static size chosen at declaration cannot grow dynamically."],
            [("0-Based Indexing: ", "navy"), "arr[0] is first item; arr[n-1] is last item."],
        ],
        "C Declaration & Initialization:",
        [
            [("Declaration: ", "blue"), "int arr[5]; // allocates 5 × 4 = 20 bytes."],
            [("Full Init: ", "teal"), "int marks[5] = {90, 80, 70, 60, 50};"],
            [("Partial Init: ", "green"), "int a[5] = {1, 2}; // becomes {1, 2, 0, 0, 0} automatically!"],
            [("Real-Life Example: ", "amber"), "Numbered apartment mailboxes in a single corridor row."],
        ],
        mark="Basics",
        notes="Highlight partial initialization filling remaining slots with 0 — a frequent C quiz question.",
    )
    d2.add_split(
        "Array as Abstract Data Type (ADT) & Address Math", "ARRAY ADT",
        "Array ADT Characteristics:",
        [
            [("Finite Ordered List: ", "blue"), "Pairs every valid index (0..n-1) with a typed element."],
            [("Core Operations: ", "teal"), "get(index) O(1), set(index, val) O(1), traverse O(n)."],
            [("Insert / Delete Cost: ", "red"), "O(n) worst case due to ", ("element shifting", "red"), "!"],
        ],
        "1D Address Formula (Base = B):",
        [
            [("Address(arr[i]): ", "green"), "B + i × sizeof(type)", " (for 0-based index)."],
            [("Example: ", "blue"), "If B = 1000 & int = 4B → arr[3] sits at 1000 + 3×4 = ", ("1012", "red"), "."],
            [("Why O(1)? ", "teal"), "CPU jumps straight to byte 1012 with ", ("zero loops", "green"), "!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Show the exact byte-offset formula proving why array lookup is O(1) while insert/delete is O(n).",
    )
    d2.add_table_slide(
        "Time Complexity of Array Operations (W3Schools / GfG)", "COMPLEXITY",
        [
            ["Operation", "Average / Worst Time", "Why It Takes That Time"],
            [[("Access / Update arr[i]", 14.5, True, HL_GREEN)], "O(1) Constant", "Direct offset math B + i × size"],
            [[("Traversal / Sum", 14.5, True, HL_BLUE)], "O(n) Linear", "Visits every element 0 .. n-1 once"],
            [[("Insert at Index 0 / Middle", 14.5, True, HL_RED)], "O(n) Linear", "Shifts subsequent elements 1 slot right"],
            [[("Delete at Index 0 / Middle", 14.5, True, HL_RED)], "O(n) Linear", "Shifts subsequent elements 1 slot left"],
            [[("Insert at End (if space left)", 14.5, True, HL_TEAL)], "O(1) Constant", "Writes directly at arr[n++]"],
        ],
        [3.10, 2.75, 6.38],
        [("Tradeoff Alert: ", "red"), "Arrays give blazing ", ("O(1) random reads", "green"), ", whereas frequent mid-list insertions favor ", ("Linked Lists (O(1) pointer rewire)", "teal"), "."],
        notes="Contrast Array O(1) read vs O(n) shift cleanly before Module 5 Linked Lists.",
    )
    d2.add_code(
        "C Program (1/2): Array Declaration, Display & Sum", "C CODE • 1D ARRAY",
        "C  •  1D Array Traversal & Sum (UNIT-2 / Prac 1)",
        [
            "#include <stdio.h>",
            "int main() {",
            "    int numbers[5] = {10, 20, 30, 40, 50};",
            "    int sum = 0;",
            '    printf("Array elements: ");',
            "    for (int i = 0; i < 5; i++) {",
            '        printf("%d ", numbers[i]);',
            "        sum += numbers[i];",
            "    }",
            '    printf("\\nTotal Sum = %d\\n", sum);',
            "    return 0;",
            "}",
        ],
        "How the Loop Works:",
        [
            [("numbers[i]: ", "blue"), "Accesses elements sequentially from index 0 to 4."],
            [("sum += numbers[i]: ", "teal"), "Accumulates all values in ", ("O(n) time, O(1) extra space", "green"), "."],
            [("Zero Indexing: ", "red"), "Loop stops at ", ("i < 5", "red"), " to prevent out-of-bounds access!"],
        ],
        "Array elements: 10 20 30 40 50\nTotal Sum = 150",
        code_pt=12.4, mark="Code",
        notes="Matches both UNIT-2 S14 and Practical 1 array sum program.",
    )
    d2.add_code(
        "C Program (2/2): Inserting & Deleting at Position", "C CODE • SHIFTING",
        "C  •  Array Insert(pos=2, val=25) & Delete(pos=2)",
        [
            "#include <stdio.h>",
            "int main() {",
            "    int a[10] = {10, 20, 30, 40, 50}, n = 5, pos = 2, val = 25;",
            "    // Insert: shift right from n down to pos+1",
            "    for (int i = n; i > pos; i--) a[i] = a[i - 1];",
            "    a[pos] = val; n++;",
            '    printf("After Insert: ");',
            '    for (int i = 0; i < n; i++) printf("%d ", a[i]);',
            "    // Delete: shift left from pos to n-2",
            "    for (int i = pos; i < n - 1; i++) a[i] = a[i + 1];",
            "    n--;",
            '    printf("\\nAfter Delete: ");',
            '    for (int i = 0; i < n; i++) printf("%d ", a[i]);',
            "    return 0;",
            "}",
        ],
        "Why Direction Matters:",
        [
            [("Insert → Right Shift: ", "green"), "Loop ", ("backwards (n down to pos)", "green"), " so values aren't overwritten!"],
            [("Delete → Left Shift: ", "red"), "Loop ", ("forwards (pos to n-2)", "red"), " to close the gap."],
        ],
        "After Insert: 10 20 25 30 40 50\nAfter Delete: 10 20 30 40 50",
        code_pt=11.6,
        notes="Students always swap loop directions during exams — stress backwards for insert, forwards for delete!",
    )
    d2.add_split(
        "2D Arrays (Matrices) & Address Calculation", "2D ARRAYS",
        "Two-Dimensional Matrix Representation:",
        [
            [("Matrix Syntax: ", "blue"), "int x[3][3] = {{1,2,3}, {4,5,6}, {7,8,9}};"],
            [("Grid Structure: ", "teal"), "Array of 1D row arrays accessed by ", ("x[row][col]", "red"), "."],
            [("Total Cells: ", "green"), "Rows × Columns (e.g. 3 × 3 = 9 integers = 36 bytes)."],
        ],
        "Row-Major vs Column-Major (M × N Matrix):",
        [
            [("Row-Major (C Language): ", "teal"), "Stores Row 0, then Row 1: Address = B + [i×N + j] × size."],
            [("Column-Major (Fortran): ", "red"), "Stores Col 0, then Col 1: Address = B + [j×M + i] × size."],
            [("Exam Note: ", "amber"), "Same 2D matrix maps into completely different 1D RAM order!"],
        ],
        notes="Give a quick numerical check for B=100, 3x4 int array: Row-Major is C's standard!",
    )
    d2.add_diagram_slide(
        "Visual: Row/Column-Major & Sparse Matrix Triplets", "MEMORY & SPARSE",
        diag["m2_sparse"],
        [("Key Concept: ", "red"), "Row-major flattens matrix [1,2;3,4] to [1,2,3,4], while ", ("Sparse Triplet Format (Row, Col, Val)", "teal"), " shrinks 12 zeros down to just 2 non-zero rows!"],
        mark="Sparse",
        notes="Walk left-to-right across both panels in the diagram.",
    )
    d2.add_split(
        "Sparse Matrices: Definition, Triplets & Advantages", "SPARSE MATRICES",
        "When Is a Matrix Sparse?",
        [
            [("Definition: ", "blue"), "A matrix where ", ("most elements are zero", "red"), " (e.g., 10 zeros in a 3×4 grid)."],
            [("Triplet Tuple: ", "teal"), "Store ", ("(Row, Column, Value)", "green"), " only for non-zero items + header row (rows, cols, count)."],
            [("Linked List Option: ", "violet"), "Each node holds row, col, val, next pointer when dynamic."],
        ],
        "3 Major Advantages of Sparse Format:",
        [
            [("1. Saves Memory: ", "green"), "Eliminates storing millions of redundant zeroes (e.g., 1000×1000 road graph)."],
            [("2. Faster Math: ", "blue"), "Skips ", ("0 × x = 0", "red"), " calculations in matrix addition/multiplication."],
            [("3. Real Applications: ", "amber"), "Graph adjacency matrices, ML TF-IDF text vectors & image filters."],
        ],
        notes="Connect Sparse Matrices directly to ML/AI feature vectors and large sparse graphs.",
    )
    d2.add_code(
        "C Program: Representing a Sparse Matrix as Triplets", "C CODE • SPARSE",
        "C  •  Convert 3×4 Matrix Into Compact Triplet Array",
        [
            "#include <stdio.h>",
            "int main() {",
            "    int mat[3][4] = {{0,0,0,5}, {0,8,0,0}, {0,0,0,0}};",
            "    int triplet[10][3], k = 1;",
            "    for (int i = 0; i < 3; i++)",
            "        for (int j = 0; j < 4; j++)",
            "            if (mat[i][j] != 0) {",
            "                triplet[k][0]=i; triplet[k][1]=j; triplet[k][2]=mat[i][j]; k++;",
            "            }",
            "    triplet[0][0]=3; triplet[0][1]=4; triplet[0][2]=k-1;",
            '    for (int r = 0; r < k; r++)',
            '        printf("%d  %d  %d\\n", triplet[r][0], triplet[r][1], triplet[r][2]);',
            "    return 0;",
            "}",
        ],
        "Triplet Header & Rows:",
        [
            [("Row 0 (Metadata): ", "blue"), "(3, 4, 2) means 3 rows, 4 cols, ", ("2 non-zero values", "green"), "."],
            [("Row 1 & 2: ", "teal"), "(0, 3, 5) and (1, 1, 8) reconstruct the entire matrix cleanly!"],
        ],
        "3  4  2\n0  3  5\n1  1  8",
        code_pt=11.6,
        notes="Demonstrate compact 3-column triplet encoding live.",
    )
    d2.add_split(
        "Module 2 Quick Recap & Viva Questions", "REVISION & VIVA",
        "Module 2 Formula & Fact Sheet:",
        [
            [("1D Address: ", "blue"), "B + i × sizeof(elem) → O(1) lookup."],
            [("2D Row-Major (C): ", "teal"), "B + (i × Cols + j) × sizeof(elem)."],
            [("Sparse Triplet: ", "green"), "Header (M, N, nonZero) + (row, col, val) rows."],
        ],
        "Expected Exam / Viva Q&A:",
        [
            [("Q1. Why is array insertion O(n)? ", "red"), "Shifting trailing elements right takes up to n steps."],
            [("Q2. What happens to uninitialized array slots? ", "teal"), "Partial init sets remaining items to 0."],
            [("Q3. C uses Row or Column-major? ", "green"), "Row-major (contiguous along rows)."],
        ],
        mark="Wrap",
        notes="Conclude Module 2 with quick oral revision.",
    )
    d2.add_thank_you("MODULE 2 COMPLETE", "Next: Module 3 — Linear/Binary Search & Sorting Algorithms")
    d2.save()

    build_ds_notes_pdf({
        "mod_num": "Module 2", "title": "Array & Sparse Matrices",
        "subtitle": "1D/2D Arrays, Array ADT, Shifting Operations, Triplet Sparse Format & Row/Column-Major Order",
        "weightage": "04 Hours | 10% Weightage",
        "sections": [
            {"badge": "Array ADT", "title": "1D/2D Representation & Complexity",
             "bullets": [
                 '<span class="kb">Fixed Contiguous Array:</span> Homogeneous elements indexed from <code>0</code> to <code>n-1</code> with <span class="kg">O(1) random access</span>.',
                 '<span class="kw">Address Formula (1D):</span> <code>Addr(a[i]) = Base + i × sizeof(type)</code>. Shifting makes mid-array Insert/Delete <span class="kw">O(n)</span>.',
             ],
             "analogy": "Numbered lockers along a wall: knowing locker #42 lets you walk straight there in 1 step (O(1)), without opening #0..#41!"},
            {"badge": "Memory & Sparse", "title": "Row/Column-Major Order & Sparse Triplet Matrix",
             "bullets": [
                 '<span class="kb">Row-Major (C):</span> Elements stored row-by-row: <code>B + (i × Cols + j) × w</code>.',
                 '<span class="kw">Column-Major (Fortran):</span> Elements stored column-by-column: <code>B + (j × Rows + i) × w</code>.',
                 '<span class="kg">Sparse Matrix:</span> Mostly zeros — compressed via Triplet <code>(Row, Col, Value)</code> saving RAM & math time.',
             ],
             "diagram": diag["m2_sparse"]},
            {"badge": "C Programs", "title": "Array Insert/Delete & Triplet Code",
             "code": {"title": "Array Insert(pos=2, val=25) & Delete in C",
                      "body": "for(int i=n; i>pos; i--) a[i] = a[i-1]; a[pos]=val; n++; // Insert\nfor(int i=pos; i<n-1; i++) a[i] = a[i+1]; n--;           // Delete",
                      "output": "After Insert: 10 20 25 30 40 50 | After Delete: 10 20 30 40 50"}},
        ],
        "quiz": [
            ("Why can an array not grow dynamically at runtime?", "Static arrays reserve one contiguous block at compile time; growing might collide with adjacent variables."),
            ("What does row 0 represent in a Sparse Matrix Triplet table?", "Total rows, total columns, and count of non-zero elements (e.g., 3, 4, 2)."),
            ("Compare Row-Major and Column-Major for [[1,2],[3,4]].", "Row-Major stores 1, 2, 3, 4 (used in C); Column-Major stores 1, 3, 2, 4 (used in Fortran)."),
        ],
    }, os.path.join(p_dir, "MOD-02 - Array Notes.pdf"), tmp)

    # =========================================================================
    # MODULE 3: SEARCHING AND SORTING (04 Hrs | 10%)
    # =========================================================================
    d3 = DSDeck("Module 3", os.path.join(s_dir, "MOD-03 - Searching and Sorting - Slides.pptx"), 15)
    d3.add_cover(
        "SECE2221  •  SECTION I  •  MODULE 3",
        "Module 3: Searching and Sorting",
        [("Linear & Binary Search", "blue"), ", ", ("Bubble, Selection & Insertion Sort", "red"), " + Non-Comparative ", ("Radix Sort", "green")],
        [("Syllabus Ref", "SECE2221 • Mod 03 (04 Hrs, 10%)"), ("Search Speed", "O(n) Linear vs O(log n) Binary"), ("Sort Spectrum", "O(n²) Comparison vs O(n·k) Radix")],
        "Welcome to Module 3: sequential vs interval search and 4 core sorting algorithms with verified C passes.",
    )
    d3.add_roadmap("Module 3 Lecture Roadmap", "MOD-03 OUTLINE", [
        ("Searching Algorithms (Slides 3–6)", "Linear Search O(n) vs Binary Search O(log n), iterative & recursive C code", "Search"),
        ("Bubble & Selection Sort (Slides 7–9)", "Adjacent bubbling vs min-selection swaps + verified dry-run passes", "BubbleSel"),
        ("Insertion & Radix Sort (Slides 10–12)", "Playing-card shift sort (O(n) best) + LSD digit-by-digit Radix Sort", "InsRad"),
        ("Big-O Master Table & Viva (Slides 13–15)", "Best/Avg/Worst time, space, stability & closing exam questions", "Wrap"),
    ], "Module 3 roadmap.")
    d3.add_code(
        "Linear Search: Iterative C Code & Complexity", "SEARCHING • O(n)",
        "C  •  Linear Search in Unsorted Array",
        [
            "#include <stdio.h>",
            "int linearSearch(int arr[], int n, int x) {",
            "    for (int i = 0; i < n; i++)",
            "        if (arr[i] == x) return i; // match found",
            "    return -1; // not present",
            "}",
            "int main() {",
            "    int arr[] = {10, 20, 80, 30, 60, 50, 110};",
            '    printf("110 -> Index %d\\n", linearSearch(arr, 7, 110));',
            '    printf("99  -> Index %d\\n", linearSearch(arr, 7, 99));',
            "    return 0;",
            "}",
        ],
        "Key Facts (W3Schools / UNIT-3):",
        [
            [("Works Anywhere: ", "green"), "No sorting required before searching."],
            [("Time Complexity: ", "red"), "Best ", ("O(1)", "green"), " (first item), Worst ", ("O(n)", "red"), "."],
            [("Auxiliary Space: ", "blue"), "O(1) iterative, O(n) recursive call stack."],
        ],
        verified["prac02_linear_search"], code_pt=12.2, mark="Search",
        notes="Contrast Linear Search simplicity on small unsorted arrays against Binary Search.",
    )
    d3.add_diagram_slide(
        "Binary Search Visual Trace: Divide & Conquer", "SEARCHING • O(log n)",
        diag["m3_search"],
        [("Prerequisite: ", "red"), "Array MUST be ", ("sorted ascending", "blue"), "! Comparing with middle cuts remaining candidates in ", ("half every step → O(log₂ n)", "green"), "!"],
        notes="Trace low=0, high=6, mid=3 comparing 50 < 80, then low=4..6 finding 80 at index 5 in just 2 steps!",
    )
    d3.add_code(
        "Binary Search: Iterative & Recursive C Logic", "C CODE • BINARY SEARCH",
        "C  •  Iterative Binary Search (Sorted Array)",
        [
            "#include <stdio.h>",
            "int binarySearch(int a[], int n, int key) {",
            "    int low = 0, high = n - 1;",
            "    while (low <= high) {",
            "        int mid = low + (high - low) / 2; // safe midpoint",
            "        if (a[mid] == key) return mid;",
            "        else if (a[mid] < key) low = mid + 1;",
            "        else high = mid - 1;",
            "    }",
            "    return -1;",
            "}",
            "int main() {",
            "    int a[] = {10, 20, 30, 50, 60, 80, 110};",
            '    printf("Search 80 -> Index: %d\\n", binarySearch(a, 7, 80));',
            "    return 0;",
            "}",
        ],
        "Iterative vs Recursive:",
        [
            [("low + (high-low)/2: ", "teal"), "Prevents integer overflow on giant arrays."],
            [("Time Complexity: ", "green"), "O(log₂ n) — 1,000,000 items take only ~20 checks!"],
            [("Space Cost: ", "blue"), "O(1) iterative vs ", ("O(log n)", "red"), " recursive stack."],
        ],
        "Search 80 -> Index: 5 | Search 45 -> Index: -1",
        code_pt=11.8,
        notes="Highlight overflow-safe midpoint formula from GfG/UNIT-3.",
    )
    d3.add_split(
        "Linear Search vs Binary Search Summary", "SEARCH CONTRAST",
        "When to Use Linear Search:",
        [
            [("Unsorted Data: ", "blue"), "Data changes frequently with no time to sort."],
            [("Linked Lists: ", "teal"), "No O(1) middle index access in linked lists anyway."],
            [("Tiny Lists: ", "green"), "Fast for < 20 elements in cache."],
        ],
        "When to Use Binary Search:",
        [
            [("Sorted & Static Arrays: ", "green"), "Dictionary lookup, phonebook, database index."],
            [("Scale Factor: ", "red"), "At n = 10⁹, Linear needs ~10⁹ ops vs Binary ", ("30 ops", "green"), "!"],
            [("Catch: ", "amber"), "Must keep array sorted after insertions."],
        ],
        notes="Clear side-by-side decision rule.",
    )
    d3.add_code(
        "Bubble Sort: Adjacent Swapping & Passes", "SORTING • BUBBLE SORT",
        "C  •  Bubble Sort with Early-Exit Flag Optimization",
        [
            "#include <stdio.h>",
            "void bubbleSort(int a[], int n) {",
            "    for (int step = 0; step < n - 1; step++) {",
            "        int swapped = 0;",
            "        for (int i = 0; i < n - step - 1; i++) {",
            "            if (a[i] > a[i + 1]) {",
            "                int t = a[i]; a[i] = a[i+1]; a[i+1] = t;",
            "                swapped = 1;",
            "            }",
            "        }",
            "        if (!swapped) break; // Already sorted -> O(n)!",
            "    }",
            "}",
        ],
        "How Bubble Sort Works:",
        [
            [("Analogy: ", "amber"), "Heaviest element ", ("bubbles up to the right end", "blue"), " every pass!"],
            [("Best Case O(n): ", "green"), "swapped flag exits early on sorted array."],
            [("Stable Sort: ", "teal"), "Preserves order of equal values; ", ("O(n²) worst case", "red"), "."],
        ],
        verified["prac04_bubble_sort"],
        code_pt=12.0, mark="BubbleSel",
        notes="Trace {-2, 45, 0, 11, -9} pass by pass cleanly.",
    )
    d3.add_code(
        "Selection Sort: Minimum Selection & Minimal Swaps", "SORTING • SELECTION",
        "C  •  Selection Sort (At Most n-1 Total Swaps!)",
        [
            "#include <stdio.h>",
            "void selectionSort(int a[], int n) {",
            "    for (int step = 0; step < n - 1; step++) {",
            "        int min_idx = step;",
            "        for (int i = step + 1; i < n; i++)",
            "            if (a[i] < a[min_idx]) min_idx = i;",
            "        int t = a[min_idx];",
            "        a[min_idx] = a[step];",
            "        a[step] = t;",
            "    }",
            "}",
        ],
        "Selection Sort Highlights:",
        [
            [("Idea: ", "blue"), "Scan unsorted suffix, pick ", ("smallest item", "green"), ", swap into front."],
            [("Best = Worst = O(n²): ", "red"), "Always performs n(n-1)/2 comparisons."],
            [("Killer Feature: ", "teal"), "Does only ", ("O(n) memory writes", "green"), " — great for flash/EEPROM memory!"],
            [("Stability: ", "amber"), "Not stable (swapping skips duplicates)."],
        ],
        verified["prac05_selection_sort"],
        code_pt=12.4,
        notes="Mention flash/EEPROM low-write advantage directly from UNIT-3 S37.",
    )
    d3.add_code(
        "Insertion Sort: Playing-Card Shift Strategy", "SORTING • INSERTION",
        "C  •  Insertion Sort (Adaptive for Nearly Sorted Arrays)",
        [
            "#include <stdio.h>",
            "void insertionSort(int a[], int n) {",
            "    for (int i = 1; i < n; i++) {",
            "        int key = a[i];",
            "        int j = i - 1;",
            "        while (j >= 0 && a[j] > key) {",
            "            a[j + 1] = a[j]; // shift larger card right",
            "            j--;",
            "        }",
            "        a[j + 1] = key;",
            "    }",
            "}",
        ],
        "Playing Cards Analogy (Mod 3):",
        [
            [("Card Analogy: ", "amber"), "Pick card key, slide bigger sorted cards right, drop into slot!"],
            [("Best Case O(n): ", "green"), "Blazing fast when array is ", ("already or nearly sorted", "green"), "."],
            [("Stable & In-Place: ", "teal"), "O(1) extra space; used inside hybrid Timsort/Introsort!"],
        ],
        verified["prac06_insertion_sort"],
        code_pt=12.4, mark="InsRad",
        notes="Trace {9, 5, 1, 4, 3} -> Pass 1: 5 9 1 4 3 -> ... -> 1 3 4 5 9.",
    )
    d3.add_split(
        "Radix Sort: Digit-by-Digit Non-Comparative Sort", "SORTING • RADIX SORT",
        "How Radix Sort Works (LSD → MSD):",
        [
            [("Zero Comparisons: ", "red"), "Never compares a[i] < a[j]! Sorts ", ("digit by digit", "teal"), "."],
            [("Subroutine: ", "blue"), "Uses stable ", ("Counting Sort (0–9 buckets)", "blue"), " per digit place."],
            [("Step 1–3: ", "green"), "Sort Units (1s) → Tens (10s) → Hundreds (100s)."],
            [("Time Complexity: ", "navy"), "O(d × (n + b)) ≈ ", ("O(n × k)", "green"), " where k = digits in max key."],
        ],
        "Verified Trace: [170, 45, 75, 90, 802, 24, 2, 66]",
        [
            [("Original: ", "navy"), "[170, 45, 75, 90, 802, 24, 2, 66]"],
            [("Pass 1 (1s digit): ", "blue"), "[170, 90, 802, 2, 24, 45, 75, 66]"],
            [("Pass 2 (10s digit): ", "teal"), "[802, 2, 24, 45, 66, 170, 75, 90]"],
            [("Pass 3 (100s digit): ", "green"), "[2, 24, 45, 66, 75, 90, 170, 802] ✓"],
        ],
        notes="Verify every pass from our Python mod03_radix run.",
    )
    d3.add_code(
        "C Implementation of LSD Radix Sort (Base 10)", "C CODE • RADIX SORT",
        "C  •  Counting Sort Digit Helper + Radix Sort Driver",
        [
            "void countSort(int a[], int n, int exp) {",
            "    int out[n], cnt[10] = {0};",
            "    for (int i=0; i<n; i++) cnt[(a[i]/exp) % 10]++;",
            "    for (int i=1; i<10; i++) cnt[i] += cnt[i-1];",
            "    for (int i=n-1; i>=0; i--) { // reverse preserves stability!",
            "        int d = (a[i]/exp) % 10;",
            "        out[cnt[d] - 1] = a[i]; cnt[d]--;",
            "    }",
            "    for (int i=0; i<n; i++) a[i] = out[i];",
            "}",
            "void radixSort(int a[], int n) {",
            "    int mx = a[0]; for(int i=1;i<n;i++) if(a[i]>mx) mx=a[i];",
            "    for (int exp=1; mx/exp > 0; exp *= 10) countSort(a, n, exp);",
            "}",
        ],
        "Why Reverse Loop in Counting Sort?",
        [
            [("Stability Crucial! ", "red"), "Iterating ", ("n-1 down to 0", "red"), " keeps relative order from previous digit pass!"],
            [("Space Cost: ", "blue"), "Requires O(n + 10) extra output buffer."],
        ],
        "Input:  170 45 75 90 802 24 2 66\nSorted: 2 24 45 66 75 90 170 802",
        code_pt=11.4,
        notes="Highlight why reverse loop in countSort is mandatory for Radix Sort correctness.",
    )
    d3.add_table_slide(
        "Master Comparison: Searching & Sorting Complexity", "COMPLEXITY MATRIX",
        [
            ["Algorithm", "Best Case", "Average", "Worst Case", "Space", "Stable?"],
            ["Linear Search", "O(1)", "O(n)", "O(n)", "O(1)", "N/A"],
            ["Binary Search (Sorted)", [("O(1)", 14.0, True, HL_GREEN)], "O(log n)", [("O(log n)", 14.0, True, HL_GREEN)], "O(1)", "N/A"],
            ["Bubble Sort (Flagged)", [("O(n)", 14.0, True, HL_GREEN)], "O(n²)", "O(n²)", "O(1)", [("Yes", 14.0, True, HL_GREEN)]],
            ["Selection Sort", "O(n²)", "O(n²)", "O(n²)", "O(1)", [("No", 14.0, True, HL_RED)]],
            ["Insertion Sort", [("O(n)", 14.0, True, HL_GREEN)], "O(n²)", "O(n²)", "O(1)", [("Yes", 14.0, True, HL_GREEN)]],
            ["Radix Sort (k digits)", "O(n·k)", "O(n·k)", "O(n·k)", "O(n + 10)", [("Yes", 14.0, True, HL_GREEN)]],
        ],
        [2.75, 1.80, 1.90, 2.00, 1.85, 1.93],
        [("Exam Gold Rule: ", "red"), "Insertion & Bubble hit ", ("O(n) best case", "green"), " on sorted inputs; Selection guarantees ", ("O(n) swaps", "blue"), "; Radix beats Ω(n log n) only for bounded-digit keys!"],
        mark="Wrap",
        notes="Complete complexity comparison chart across all algorithms in Module 3.",
    )
    d3.add_split(
        "Stability, Adaptiveness & Viva Preparation", "REVISION & VIVA",
        "Key Concepts for Exams:",
        [
            [("What Is Stability? ", "blue"), "Equal elements preserve original relative order — essential when sorting multi-field records (Name then Marks)."],
            [("In-Place Sort: ", "teal"), "Uses only O(1) extra memory (Bubble, Selection, Insertion); Radix needs ", ("O(n) buffer", "red"), "."],
            [("CO3 Outcome: ", "green"), "Choose right search/sort based on sortedness, writes & RAM."],
        ],
        "Top 3 Viva Questions:",
        [
            [("Q1. Can Binary Search run on Linked Lists efficiently? ", "red"), "No! Finding mid takes O(n), degrading overall time to O(n)."],
            [("Q2. Best O(n²) sort for nearly sorted arrays? ", "green"), "Insertion Sort (~O(n))."],
            [("Q3. Why does Radix not break O(n log n) bound? ", "blue"), "It does NOT use element-to-element comparisons!"],
        ],
        notes="Review key exam viva distinctions cleanly.",
    )
    d3.add_thank_you("MODULE 3 COMPLETE", "Next: Module 4 — Stacks, Polish Notations, Recursion & Queues")
    d3.save()

    build_ds_notes_pdf({
        "mod_num": "Module 3", "title": "Searching and Sorting",
        "subtitle": "Linear Search, Binary Search, Bubble Sort, Selection Sort, Insertion Sort & Radix Sort",
        "weightage": "04 Hours | 10% Weightage",
        "sections": [
            {"badge": "Searching", "title": "Linear Search vs Binary Search",
             "bullets": [
                 '<span class="kb">Linear Search O(n):</span> Scans left to right; works on unsorted data &amp; linked lists.',
                 '<span class="kg">Binary Search O(log n):</span> Halves sorted array via <code>mid = low + (high-low)/2</code>.',
             ],
             "diagram": diag["m3_search"],
             "code": {"title": "Iterative Binary Search in C",
                      "body": "int binarySearch(int a[], int n, int key){\n  int l=0, h=n-1;\n  while(l<=h){ int m=l+(h-l)/2; if(a[m]==key)return m; else if(a[m]<key)l=m+1; else h=m-1; }\n  return -1;\n}",
                      "output": "Binary Search 80 in {10,20,30,50,60,80,110} -> Index 5"}},
            {"badge": "Sorting", "title": "Comparison Sorts vs Radix Sort",
             "bullets": [
                 '<span class="kw">Bubble Sort:</span> Swaps adjacent out-of-order pairs; flagged version runs in O(n) best case.',
                 '<span class="kb">Selection Sort:</span> Finds minimum in suffix; always O(n²) comparisons but only O(n) swaps.',
                 '<span class="kg">Insertion Sort:</span> Playing-card shift insertion; best O(n) for nearly sorted arrays.',
                 '<span class="kb">Radix Sort O(n·k):</span> Non-comparative LSD→MSD digit sort using stable Counting Sort.',
             ],
             "table": {"headers": ["Algorithm", "Best", "Worst", "Space", "Stable?"],
                       "rows": [["Bubble Sort", "O(n)", "O(n²)", "O(1)", "Yes"],
                                ["Selection Sort", "O(n²)", "O(n²)", "O(1)", "No"],
                                ["Insertion Sort", "O(n)", "O(n²)", "O(1)", "Yes"],
                                ["Radix Sort", "O(n·k)", "O(n·k)", "O(n+10)", "Yes"]]}},
        ],
        "quiz": [
            ("Why must an array be sorted for Binary Search?", "Only sorted order guarantees eliminating half of elements safely when comparing key against arr[mid]."),
            ("Why is Selection Sort preferred when flash-memory writes are costly?", "It makes at most n-1 swaps total, whereas Bubble/Insertion may shift up to O(n²) times."),
            ("Trace [170, 45, 75, 90, 802, 24, 2, 66] after Pass 1 (units) of Radix Sort.", "[170, 90, 802, 2, 24, 45, 75, 66]."),
        ],
    }, os.path.join(p_dir, "MOD-03 - Searching and Sorting Notes.pdf"), tmp)

    # =========================================================================
    # MODULE 4: STACK AND QUEUE (07 Hrs | 15%)
    # =========================================================================
    d4 = DSDeck("Module 4", os.path.join(s_dir, "MOD-04 - Stack and Queue - Slides.pptx"), 16)
    d4.add_cover(
        "SECE2221  •  SECTION I  •  MODULE 4",
        "Module 4: Stack and Queue",
        [("LIFO Stack", "red"), " & ", ("Polish Notations (Infix/Prefix/Postfix)", "blue"), ", Recursion / Tower of Hanoi + ", ("Circular & Priority Queues", "green")],
        [("Syllabus Ref", "SECE2221 • Mod 04 (07 Hrs, 15%)"), ("Stack vs Queue", "LIFO (Top) vs FIFO (Front/Rear)"), ("Key Algorithms", "Infix→Postfix, Hanoi, Modulo Ring")],
        "Welcome to Module 4 — the highest weightage Section-I module (7 hours, 15%) covering Stack, Polish expressions, Recursion, and Queues.",
    )
    d4.add_roadmap("Module 4 Lecture Roadmap", "MOD-04 OUTLINE", [
        ("Stack Concepts & Array Code (Slides 3–5)", "LIFO principle, Overflow/Underflow, push/pop/peek C functions", "Stack"),
        ("Polish Notations & Traces (Slides 6–8)", "Infix, Prefix & Postfix conversion trace + expression evaluation", "Polish"),
        ("Recursion & Tower of Hanoi (Slides 9–10)", "Call stack frames, base case, Factorial C & 2ⁿ-1 Tower of Hanoi", "Recursion"),
        ("Queue, Circular Ring & Apps (Slides 11–16)", "Linear Queue, Circular/Priority/Deque variants, Stack vs Queue apps & Viva", "Queue"),
    ], "Module 4 roadmap.")
    d4.add_diagram_slide(
        "Visual: LIFO Stack vs Circular Queue Wrap-Around", "CORE VISUAL",
        diag["m4_stack_queue"],
        [("Core Difference: ", "red"), "Stack opens at ", ("one end (TOP)", "blue"), " for LIFO Push/Pop; Queue opens at ", ("two ends (REAR insert, FRONT delete)", "teal"), " and Circular Ring reuses empty slots via ", ("modulo % MAX", "green"), "."],
        mark="Stack",
        notes="Keep this dual diagram in mind as we build array C implementations for both.",
    )
    d4.add_code(
        "Stack Using Array in C: Push, Pop & Peek", "C CODE • STACK",
        "C  •  Fixed-Size Stack Implementation (top = -1)",
        [
            "#include <stdio.h>",
            "#define MAX 5",
            "int stack[MAX], top = -1;",
            "int isEmpty() { return top == -1; }",
            "int isFull()  { return top == MAX - 1; }",
            "void push(int data) {",
            '    if (isFull()) printf("Stack Overflow!\\n");',
            "    else { stack[++top] = data; printf(\"Push %d | top=%d\\n\", data, top); }",
            "}",
            "int pop() {",
            '    if (isEmpty()) { printf("Stack Underflow!\\n"); return -1; }',
            "    return stack[top--];",
            "}",
            "int peek() { return isEmpty() ? -1 : stack[top]; }",
        ],
        "O(1) Stack Operations:",
        [
            [("Overflow Guard: ", "red"), "top == MAX - 1 rejects pushes cleanly."],
            [("Underflow Guard: ", "blue"), "top == -1 rejects pops cleanly."],
            [("All 5 Ops O(1): ", "green"), "push, pop, peek, isEmpty, isFull run in 1 step!"],
        ],
        verified["prac07_stack_array"],
        code_pt=11.6,
        notes="Note difference: UNIT-4 S10 had MAXSIZE without -1; in 0-indexed C arrays, full is MAX - 1!",
    )
    d4.add_table_slide(
        "Expression Notations: Infix vs Prefix vs Postfix", "POLISH NOTATIONS",
        [
            ["Notation", "Operator Position", "Example: A * (B + C) / D", "Why Used in Computing?"],
            [[("Infix", 14.5, True, HL_BLUE)], "Between operands", "A * (B + C) / D", "Human-readable; needs precedence + ()"],
            [[("Prefix (Polish)", 14.5, True, HL_TEAL)], "Before operands", "/ * A + B C D", "Used in LISP & AST prefix walks"],
            [[("Postfix (RPN)", 14.5, True, HL_GREEN)], "After operands", "A B C + * D /", "Zero parentheses; 1-pass stack eval in compilers!"],
        ],
        [2.35, 2.40, 3.30, 4.18],
        [("Key Advantage of Prefix/Postfix: ", "red"), "Eliminates parentheses, operator precedence ambiguity, and left/right associativity rules during machine parsing!"],
        mark="Polish",
        notes="Recall A+B-C -> Prefix -+ABC and Postfix AB+C- from UNIT-4 S15.",
    )
    d4.add_table_slide(
        "Worked Trace: Infix A * B - (C + D) to Postfix", "CONVERSION TRACE",
        [
            ["Char", "Action Taken", "Operator Stack", "Postfix Output"],
            ["A, *, B", "Output operands; Push '*'", "*", "AB"],
            ["-", "'-' < '*': Pop '*', Push '-'", "-", "AB*"],
            ["(", "Push '(' delimiter", "-(", "AB*"],
            ["C, +, D", "Output C, Push '+', Output D", "-(+", "AB*CD"],
            [")", "Pop until '('; discard '()'", "-", "AB*CD+"],
            ["END", "Pop remaining operator '-'", "Empty", [("AB*CD+-", 14.5, True, HL_GREEN)]],
        ],
        [1.50, 4.70, 2.50, 3.53],
        [("Precedence Order: ", "blue"), "^ (Right-to-Left, highest) > ", ("* / %", "teal"), " > ", ("+ -", "red"), " (Left-to-Right). To evaluate Postfix like ", ("2 3 + 4 *", "green"), ": push operands, pop 2 on operator → 20!"],
        notes="Step through every character of A*B-(C+D) matching Module 4 digest cleanly.",
    )
    d4.add_split(
        "Prefix & Postfix: Evaluation Rules & Precedence", "EVALUATION",
        "Algorithm: Evaluate Postfix (Left → Right):",
        [
            [("1. Scan Character: ", "blue"), "If operand (digit), ", ("push onto value stack", "teal"), "."],
            [("2. On Operator op: ", "red"), "Pop top two: ", ("B = pop(), A = pop()", "red"), " (order matters for − and /!)."],
            [("3. Compute & Push: ", "green"), "Push result ", ("A op B", "green"), " back onto stack."],
            [("4. Final Answer: ", "navy"), "Single value left at top of stack!"],
        ],
        "Evaluate Postfix:  5 3 + 2 * 4 /",
        [
            [("Read 5, 3: ", "blue"), "Stack = [5, 3]"],
            [("Read '+': ", "teal"), "Pop 3, 5 → push 5+3 = 8 → Stack = [8]"],
            [("Read 2, '*': ", "green"), "Pop 2, 8 → push 8×2 = 16 → Stack = [16]"],
            [("Read 4, '/': ", "red"), "Pop 4, 16 → push 16/4 = ", ("4", "green"), " ✓"],
        ],
        notes="Remind students A is popped second so A - B and A / B keep correct operand order!",
    )
    d4.add_code(
        "Recursion: Call Stack, Base Case & Factorial in C", "RECURSION",
        "C  •  Recursive Factorial & Recursive Strategy",
        [
            "#include <stdio.h>",
            "int factorial(int n) {",
            "    if (n == 0 || n == 1)  // Base case prevents infinite recursion!",
            "        return 1;",
            "    return n * factorial(n - 1); // Smaller subproblem",
            "}",
            "int main() {",
            '    printf("Factorial of 5 = %d\\n", factorial(5));',
            "    return 0;",
            "}",
        ],
        "How Call Stack Executes factorial(5):",
        [
            [("1. Stack Frames: ", "blue"), "Each call pushes local n & return address onto system ", ("Call Stack", "red"), "."],
            [("2. Unwinding: ", "teal"), "factorial(1)=1 returns up: 2×1 → 3×2 → 4×6 → 5×24 = ", ("120", "green"), "."],
            [("3. Missing Base Case: ", "amber"), "Causes ", ("Stack Overflow", "red"), " crash!"],
        ],
        "Factorial of 5 = 120",
        code_pt=12.4, mark="Recursion",
        notes="Link function call frames directly back to Stack LIFO behavior!",
    )
    d4.add_split(
        "Tower of Hanoi: Recursive Algorithm & 2ⁿ − 1 Moves", "TOWER OF HANOI",
        "Rules & Recursive Strategy (N Disks, Rods A→C via B):",
        [
            [("Rules: ", "red"), "Move 1 top disk at a time; never place larger disk atop smaller."],
            [("Step 1: ", "blue"), "Move ", ("n - 1 disks from A → B", "blue"), " using C as helper."],
            [("Step 2: ", "green"), "Move largest disk n directly from ", ("A → C", "green"), "."],
            [("Step 3: ", "teal"), "Move ", ("n - 1 disks from B → C", "teal"), " using A as helper."],
        ],
        "Moves for N = 3 (2³ − 1 = 7 Moves):",
        [
            [("1–3: ", "blue"), "A→C, A→B, C→B (top 2 disks cleared onto B)"],
            [("4: ", "red"), "A→C (largest Disk 3 reaches destination!)"],
            [("5–7: ", "green"), "B→A, B→C, A→C (all 3 stacked cleanly on C)"],
            [("Complexity: ", "amber"), "Time = ", ("O(2ⁿ)", "red"), ", Recursion Stack Space = ", ("O(n)", "teal"), "."],
        ],
        notes="Show exact 7-step move sequence for 3 disks.",
    )
    d4.add_code(
        "Linear Queue Using Array in C: Enqueue & Dequeue", "C CODE • QUEUE",
        "C  •  Array Linear Queue (front, rear initialized to -1)",
        [
            "#include <stdio.h>",
            "#define MAX 5",
            "int q[MAX], front = -1, rear = -1;",
            "void enqueue(int x) {",
            '    if (rear == MAX - 1) { printf("Queue Overflow\\n"); return; }',
            "    if (front == -1) front = 0;",
            "    q[++rear] = x;",
            "}",
            "int dequeue() {",
            '    if (front == -1 || front > rear) { printf("Underflow\\n"); return -1; }',
            "    return q[front++];",
            "}",
            "void traverse() { for(int i=front; i<=rear; i++) printf(\"%d \", q[i]); }",
        ],
        "Linear Queue Limitation:",
        [
            [("O(1) Ops: ", "green"), "enqueue() increments rear; dequeue() increments front."],
            [("False Overflow Bug: ", "red"), "Once ", ("rear == MAX-1", "red"), ", freed front slots [0, 1] cannot be reused!"],
            [("Solution: ", "teal"), "Use a ", ("Circular Queue (% MAX)", "teal"), " to reclaim freed slots!"],
        ],
        verified["prac08_linear_queue"],
        code_pt=11.6, mark="Queue",
        notes="Explain clearly why front > rear means empty after dequeuing all elements.",
    )
    d4.add_code(
        "Circular Queue in C: Modulo Arithmetic Solution", "CIRCULAR QUEUE",
        "C  •  Circular Queue Solving Wasted Front Memory",
        [
            "#define MAX 5",
            "int cq[MAX], front = -1, rear = -1;",
            "void enqueue(int x) {",
            "    if ((rear + 1) % MAX == front) { printf(\"Full\\n\"); return; }",
            "    if (front == -1) front = 0;",
            "    rear = (rear + 1) % MAX;",
            "    cq[rear] = x;",
            "}",
            "int dequeue() {",
            "    if (front == -1) return -1;",
            "    int val = cq[front];",
            "    if (front == rear) front = rear = -1; // Last item removed",
            "    else front = (front + 1) % MAX;",
            "    return val;",
            "}",
        ],
        "Why Modulo % MAX Works:",
        [
            [("Full Condition: ", "red"), "(rear + 1) % MAX == front", " stops 1 slot before colliding."],
            [("Wrap Around: ", "green"), "When rear = 4 & MAX = 5 → ", ("(4+1) % 5 = 0", "green"), "!"],
            [("Single Item Reset: ", "teal"), "Reset front = rear = -1 when emptying last item."],
        ],
        "No wasted indices! Reuses slots 0..4 continuously.",
        code_pt=11.4,
        notes="Highlight (rear+1)%MAX == front as the #1 exam condition for Circular Queues.",
    )
    d4.add_quad_slide(
        "Four Types of Queues & Real-Life Applications", "TYPES OF QUEUE",
        [
            ("1. Simple / Linear Queue", [
                [("Rule: ", "blue"), "FIFO — insert at Rear, delete from Front."],
                [("Ex: ", "amber"), "Cinema ticket line, print job spooling."],
            ]),
            ("2. Circular Queue", [
                [("Rule: ", "teal"), "Last index loops back to index 0 via % MAX."],
                [("Ex: ", "green"), "OS Round-Robin CPU scheduling & ring I/O buffers."],
            ]),
            ("3. Priority Queue", [
                [("Rule: ", "red"), "Highest priority item served first (ties use FIFO)."],
                [("Ex: ", "amber"), "Hospital Emergency Ward & Dijkstra / A* open heap."],
            ]),
            ("4. Deque (Double-Ended Queue)", [
                [("Rule: ", "blue"), "Insert/delete at BOTH Front & Rear (Input/Output restricted variants)."],
                [("Ex: ", "green"), "Browser tabs / sliding-window maximums / palindromes."],
            ]),
        ],
        notes="Cover all 4 queue types cleanly with real-world examples from Module4.docx.",
    )
    d4.add_table_slide(
        "Applications of Stack vs Queue Across Computer Science", "APPLICATIONS",
        [
            ["Domain", "Stack Applications (LIFO)", "Queue Applications (FIFO)"],
            ["Compilers / OS", "Function call stack, Parenthesis balancing", "CPU Round-Robin & Disk scheduling"],
            ["Expressions / Search", "Infix → Postfix conversion & RPN eval", "Breadth-First Search (BFS) level order"],
            ["User Software", "MS Word Undo/Redo, Browser Back button", "Printer spooling & Keyboard key buffers"],
            ["Algorithms & AI", "DFS & Maze Backtracking (Prac 3)", "Streaming buffers (YouTube) & Call centers"],
        ],
        [2.30, 4.95, 4.98],
        [("Comparison Rule: ", "teal"), "Stacks reverse/backtrack recent state (", ("LIFO", "red"), "); Queues preserve fair arrival order (", ("FIFO", "green"), ") in O(1) per op!"],
        notes="Compare Stack vs Queue real-world use cases cleanly.",
    )
    d4.add_split(
        "Module 4 Summary & Viva Questions", "REVISION & VIVA",
        "Must-Know Formulae & Conditions:",
        [
            [("Stack Empty / Full: ", "blue"), "top == -1  |  top == MAX - 1."],
            [("Circular Queue Full: ", "teal"), "(rear + 1) % MAX == front."],
            [("Tower of Hanoi Moves: ", "red"), "2ⁿ − 1 moves for n disks."],
        ],
        "Top 3 Exam / Viva Questions:",
        [
            [("Q1. Why convert Infix to Postfix? ", "blue"), "Removes brackets & precedence rules for single-pass stack eval."],
            [("Q2. What fixes Linear Queue false overflow? ", "green"), "Circular Queue reusing slots modulo MAX."],
            [("Q3. Input vs Output-restricted Deque? ", "teal"), "Input-restricted allows insert at 1 end only; Output-restricted deletes at 1 end only."],
        ],
        notes="Quick exam checklist for Module 4.",
    )
    d4.add_thank_you("MODULE 4 COMPLETE", "Next: Module 5 — Dynamic Memory Allocation, Structs & Linked Lists Part I")
    d4.save()

    build_ds_notes_pdf({
        "mod_num": "Module 4", "title": "Stack and Queue",
        "subtitle": "LIFO Stack, Polish Notations, Recursion, Tower of Hanoi, Linear/Circular/Priority/Deque Queues",
        "weightage": "07 Hours | 15% Weightage",
        "sections": [
            {"badge": "Stack & Queue", "title": "LIFO Stack vs Circular Queue",
             "bullets": [
                 '<span class="kb">Stack (LIFO):</span> Push/Pop/Peek at <code>top</code> in O(1). Empty: <code>top == -1</code>; Full: <code>top == MAX-1</code>.',
                 '<span class="kg">Circular Queue (FIFO):</span> Uses <code>(rear+1)%MAX == front</code> to reclaim freed front array slots.',
             ],
             "diagram": diag["m4_stack_queue"]},
            {"badge": "Expressions & Hanoi", "title": "Polish Notations, Recursion & Tower of Hanoi",
             "bullets": [
                 '<span class="kw">Infix → Postfix:</span> E.g., <code>A*B-(C+D)</code> becomes <code>AB*CD+-</code> using operator stack precedence.',
                 '<span class="kb">Recursion &amp; Call Stack:</span> Needs a base case to avoid stack overflow (<code>fact(5) = 120</code>).',
                 '<span class="kg">Tower of Hanoi:</span> Move <code>n-1</code> disks A→B, disk n A→C, <code>n-1</code> B→C in <code>2ⁿ - 1</code> moves.',
             ]},
            {"badge": "Variants", "title": "4 Queue Types & Real-World Applications",
             "table": {"headers": ["Queue Variant", "Insert At", "Delete At", "Key Use Case"],
                       "rows": [["Linear Queue", "Rear", "Front", "Printer spooler, BFS"],
                                ["Circular Queue", "Rear % MAX", "Front % MAX", "CPU Round-Robin, Audio buffer"],
                                ["Priority Queue", "Priority order", "Highest priority", "Emergency triage, Dijkstra/A*"],
                                ["Deque", "Front & Rear", "Front & Rear", "Sliding window, Palindrome"]]}},
        ],
        "quiz": [
            ("Convert (A + B) * C - D to Prefix and Postfix.", "Prefix: -*+ABCD | Postfix: AB+C*D-."),
            ("How many moves does Tower of Hanoi take for 4 disks?", "2^4 - 1 = 15 moves."),
            ("What distinguishes Stack Undo from Queue Print Spooling?", "Undo reverses the most recent action (LIFO), whereas print spooling serves oldest jobs first (FIFO)."),
        ],
    }, os.path.join(p_dir, "MOD-04 - Stack and Queue Notes.pdf"), tmp)

    # =========================================================================
    # MODULE 5: LINKED LIST - PART I (03 Hrs | 05%)
    # =========================================================================
    d5 = DSDeck("Module 5", os.path.join(s_dir, "MOD-05 - Linked List-Part I - Slides.pptx"), 13)
    d5.add_cover(
        "SECE2221  •  SECTION I  •  MODULE 5",
        "Module 5: Linked List — Part I",
        [("Dynamic Memory Allocation", "red"), " (malloc/calloc/realloc/free), ", ("C Structures (->)", "blue"), " + ", ("Singly, Doubly & Circular Lists", "green")],
        [("Syllabus Ref", "SECE2221 • Mod 05 (03 Hrs, 5%)"), ("Course Outcome", "CO2: Dynamic Memory Management"), ("Pointer Chain", "Non-Contiguous Heap Nodes")],
        "Welcome to Module 5 covering C Dynamic Memory Allocation, self-referential structs, and Singly, Doubly & Circular Linked Lists.",
    )
    d5.add_roadmap("Module 5 Lecture Roadmap", "MOD-05 OUTLINE", [
        ("Dynamic Memory in C (Slides 3–5)", "Runtime heap allocation: malloc, calloc, realloc, free & memory safety", "DMA"),
        ("Structures & Arrow (->) (Slides 6–7)", "Grouping mixed fields, struct pointers & self-referential node syntax", "Struct"),
        ("SLL, DLL & CLL Concepts (Slides 8–10)", "Pointer chain visual + Singly vs Doubly vs Circular node definitions", "Lists"),
        ("Full C Operations & Recap (Slides 11–13)", "Insert/Delete/Traverse C code, Array vs Linked List & CO2 Viva", "Wrap"),
    ], "Module 5 roadmap.")
    d5.add_table_slide(
        "Dynamic Memory Allocation Functions in C (<stdlib.h>)", "HEAP MEMORY • DMA",
        [
            ["Function", "Syntax Signature", "Initial Value?", "Core Purpose in Data Structures"],
            [[("malloc()", 14.5, True, HL_BLUE)], "void* malloc(size_t bytes)", [("Garbage (uninitialized)", 14.0, True, HL_RED)], "Allocate exact bytes for 1 new Linked List node"],
            [[("calloc()", 14.5, True, HL_TEAL)], "void* calloc(n, size)", [("All zeros (0)", 14.0, True, HL_GREEN)], "Allocate n contiguous blocks initialized cleanly to 0"],
            [[("realloc()", 14.5, True, HL_GREEN)], "void* realloc(ptr, new_sz)", "Keeps old bytes", "Grow/shrink an existing dynamic heap array safely"],
            [[("free()", 14.5, True, HL_RED)], "void free(void* ptr)", "Releases heap", "Return deleted node RAM to OS — prevents memory leaks!"],
        ],
        [1.65, 3.30, 2.50, 4.78],
        [("CO2 Core Takeaway: ", "red"), "Static arrays fix size at compile time; ", ("DMA allocates Heap memory at runtime", "teal"), " so Linked Lists, Trees & Graphs grow on demand!"],
        mark="DMA",
        notes="Contrast Stack (automatic fixed vars) vs Heap (malloc/free lifetime) clearly.",
    )
    d5.add_code(
        "Using malloc(), calloc(), realloc() & free() in C", "C CODE • DMA",
        "C  •  Runtime Memory Management Example",
        [
            "#include <stdio.h>",
            "#include <stdlib.h>",
            "int main() {",
            "    int *p = (int*)malloc(3 * sizeof(int));   // Garbage values",
            "    int *z = (int*)calloc(3, sizeof(int));    // {0, 0, 0}",
            "    if (!p || !z) return 1; // Always check NULL!",
            "    p[0] = 10; p[1] = 20; p[2] = 30;",
            "    p = (int*)realloc(p, 5 * sizeof(int));    // Expand to 5 ints",
            "    p[3] = 40; p[4] = 50;",
            '    printf("p[4]=%d, calloc[1]=%d\\n", p[4], z[1]);',
            "    free(p); free(z); p = z = NULL; // Avoid dangling pointers!",
            "    return 0;",
            "}",
        ],
        "Best Practices in Heap Allocation:",
        [
            [("1. NULL Check: ", "red"), "Check if malloc returns NULL when RAM is exhausted."],
            [("2. free() Deleted Nodes: ", "green"), "Always pair every malloc with free()."],
            [("3. Avoid Dangling Ptr: ", "blue"), "Set ", ("ptr = NULL", "teal"), " right after free(ptr)!"],
        ],
        "p[4]=50, calloc[1]=0",
        code_pt=11.8,
        notes="Mention NULL guard and dangling pointer safety explicitly.",
    )
    d5.add_code(
        "Structures in C & Self-Referential Node Pointer (->)", "STRUCT IN C",
        "C  •  Student Record vs Linked List Node Struct",
        [
            "#include <stdio.h>",
            "#include <stdlib.h>",
            "struct Student { int roll; float marks; };",
            "",
            "// Self-referential struct: points to same type!",
            "struct Node {",
            "    int data;",
            "    struct Node *next; // Address of next heap node",
            "};",
            "int main() {",
            "    struct Node *n = (struct Node*)malloc(sizeof(struct Node));",
            "    n->data = 10;    // Arrow operator (->) via pointer",
            "    n->next = NULL;",
            '    printf("Node Data = %d\\n", n->data);',
            "    free(n); return 0;",
            "}",
        ],
        "Dot (.) vs Arrow (->) Operator:",
        [
            [("Dot s1.roll: ", "blue"), "Access member on a ", ("direct struct variable", "blue"), "."],
            [("Arrow ptr->data: ", "teal"), "Dereference pointer + access field ", ("(*ptr).data", "teal"), "."],
            [("Self-Referential: ", "green"), "A struct holding ", ("struct Node *next", "red"), " forms Linked Lists!"],
        ],
        "Node Data = 10",
        code_pt=11.8, mark="Struct",
        notes="Show why struct Node *next works even though full Node isn't finished yet (pointers have fixed size).",
    )
    d5.add_diagram_slide(
        "Visual: Singly, Doubly & Circular Linked Lists", "POINTER CHAINS",
        diag["m5_linked_lists"],
        [("3 Linked List Types: ", "blue"), "SLL links ", ("1 way (next→NULL)", "blue"), "; DLL links ", ("2 ways (prev & next)", "teal"), "; CLL connects ", ("last→next back to head", "green"), " forming a continuous cycle!"],
        mark="Lists",
        notes="Show all 3 pointer layouts cleanly side-by-side.",
    )
    d5.add_split(
        "Singly Linked List (SLL) vs Doubly Linked List (DLL)", "SLL vs DLL",
        "Singly Linked List (SLL):",
        [
            [("2 Fields per Node: ", "blue"), "int data + struct Node *next."],
            [("Unidirectional: ", "teal"), "Traverses forward only starting from ", ("head", "green"), " until ", ("NULL", "red"), "."],
            [("Insert at Front: ", "green"), "newNode->next = head; head = newNode; → ", ("O(1) time", "green"), "!"],
            [("RAM Overhead: ", "navy"), "Smallest per-node footprint (only 1 pointer)."],
        ],
        "Doubly Linked List (DLL):",
        [
            [("3 Fields per Node: ", "teal"), "struct Node *prev + int data + struct Node *next."],
            [("Bidirectional: ", "blue"), "Walk forward OR backward; easy O(1) delete given node pointer!"],
            [("Boundary Rule: ", "red"), "head->prev = NULL  |  tail->next = NULL."],
            [("Real Examples: ", "amber"), "Browser Back/Forward history, Undo/Redo, Music playlist."],
        ],
        notes="Remind students why DLL makes deleting a known node O(1) without searching for its predecessor.",
    )
    d5.add_code(
        "Singly Linked List: Create, Insert Beginning & Traverse", "C CODE • SLL",
        "C  •  SLL Head Insertion & Forward Display",
        [
            "#include <stdio.h>",
            "#include <stdlib.h>",
            "struct Node { int data; struct Node *next; };",
            "struct Node* insertBegin(struct Node *head, int val) {",
            "    struct Node *n = (struct Node*)malloc(sizeof(struct Node));",
            "    n->data = val;",
            "    n->next = head; // Point new node to old first node",
            "    return n;       // New node becomes head!",
            "}",
            "void display(struct Node *head) {",
            "    struct Node *t = head;",
            '    while (t != NULL) { printf("%d -> ", t->data); t = t->next; }',
            '    printf("NULL\\n");',
            "}",
        ],
        "Order Matters When Linking!",
        [
            [("Always Link First: ", "red"), "Set ", ("n->next = head", "red"), " BEFORE moving ", ("head = n", "green"), ", otherwise the entire rest of the list is lost!"],
            [("Insert Front Time: ", "teal"), "O(1) — zero element shifting unlike arrays!"],
        ],
        "InsertBegin 30, 20, 10 -> 10 -> 20 -> 30 -> NULL",
        code_pt=12.0,
        notes="Warn against overwriting head before linking n->next!",
    )
    d5.add_split(
        "Circular Linked List (CLL) & Loop Traversal", "CIRCULAR LINKED LIST",
        "Circular Linked List Structure:",
        [
            [("No Trailing NULL: ", "red"), "Last node's next points directly back to ", ("head", "green"), " (last->next = head)."],
            [("Two Forms: ", "blue"), "Singly Circular (next loop) or Doubly Circular (both prev & next loop)."],
            [("Stop Condition: ", "teal"), "Use a ", ("do { ... } while (t != head);", "red"), " loop so traversal doesn't spin forever!"],
        ],
        "Why Circular Linked Lists Shine:",
        [
            [("Reach Any Node: ", "green"), "Can traverse the entire circle starting from any node."],
            [("Round-Robin Scheduling: ", "amber"), "OS switches CPU turns cyclically across active processes."],
            [("Queue With 1 Pointer: ", "blue"), "Keeping only tail gives O(1) insert at both ends via tail->next!"],
        ],
        notes="Note the do-while loop requirement so printing starts at head and stops when returning to head.",
    )
    d5.add_table_slide(
        "Arrays vs Linked Lists: Engineering Comparison", "ARRAY VS LINKED LIST",
        [
            ["Dimension", "Array (Static)", "Linked List (Dynamic)"],
            ["Memory Allocation", "Compile time (Contiguous Stack/Static)", [("Runtime Heap via malloc() / free()", 14.0, True, HL_GREEN)]],
            ["Size Flexibility", "Fixed capacity (can overflow/waste)", "Grows/shrinks dynamically per node"],
            ["Random Access [i]", [("O(1) Direct offset calculation", 14.0, True, HL_GREEN)], [("O(n) Sequential walk from head", 14.0, True, HL_RED)]],
            ["Insert / Delete at Head", [("O(n) Requires shifting items", 14.0, True, HL_RED)], [("O(1) Just update 1–2 pointers", 14.0, True, HL_GREEN)]],
            ["Extra RAM per Item", "0 bytes overhead", "4–8 bytes pointer per node"],
        ],
        [2.75, 4.65, 4.83],
        [("Decision Guide: ", "blue"), "Pick ", ("Arrays", "blue"), " for fast index reads & Binary Search; pick ", ("Linked Lists", "teal"), " for unknown sizes & frequent head/mid insertions!"],
        mark="Wrap",
        notes="Classic university 5-mark exam comparison question.",
    )
    d5.add_split(
        "Module 5 Summary & CO2 Viva Preparation", "REVISION & VIVA",
        "Key Takeaways (Module 5):",
        [
            [("DMA Quartet: ", "blue"), "malloc (raw), calloc (zeroed), realloc (resize), free (release)."],
            [("Structs & Arrow: ", "teal"), "struct Node { int data; struct Node *next; }; accessed via ptr->data."],
            [("Three Lists: ", "green"), "SLL (1 link), DLL (prev+next), CLL (ring, no NULL)."],
        ],
        "Top 3 Viva Questions:",
        [
            [("Q1. malloc vs calloc? ", "blue"), "malloc takes 1 byte-size arg (uninitialized); calloc takes (count, size) and zeroes bits."],
            [("Q2. What is a Memory Leak? ", "red"), "Dropping the last pointer to malloc'd heap memory without calling free()."],
            [("Q3. How do we detect end of a Circular List? ", "green"), "Check t->next == head (instead of NULL)."],
        ],
        notes="Finish Module 5 cleanly leading into Module 6.",
    )
    d5.add_thank_you("MODULE 5 COMPLETE", "Next: Module 6 — Linked Stack, Linked Queue & Linked List Applications")
    d5.save()

    build_ds_notes_pdf({
        "mod_num": "Module 5", "title": "Linked List — Part I",
        "subtitle": "Dynamic Memory Allocation (malloc/calloc/realloc/free), Struct Pointers, Singly, Doubly & Circular Linked Lists",
        "weightage": "03 Hours | 05% Weightage",
        "sections": [
            {"badge": "Dynamic Memory", "title": "malloc, calloc, realloc, free & Struct Pointers",
             "bullets": [
                 '<span class="kb">malloc(size):</span> Allocates runtime heap block (uninitialized). <span class="kg">calloc(n, sz):</span> Allocates &amp; zeroes memory.',
                 '<span class="kb">realloc(ptr, new_sz):</span> Resizes dynamic memory. <span class="kw">free(ptr):</span> Frees heap RAM to stop memory leaks.',
                 '<span class="kg">Arrow Operator (-&gt;):</span> <code>ptr-&gt;data</code> dereferences a pointer to a self-referential struct <code>struct Node</code>.',
             ]},
            {"badge": "Pointer Chains", "title": "Singly, Doubly & Circular Linked Lists",
             "bullets": [
                 '<span class="kb">Singly (SLL):</span> Node has <code>data + next</code>; last node points to <code>NULL</code>. O(1) head insert.',
                 '<span class="kg">Doubly (DLL):</span> Node has <code>prev + data + next</code>; supports bidirectional traversal.',
                 '<span class="kw">Circular (CLL):</span> Last node points back to <code>head</code> — no <code>NULL</code>; ideal for round-robin OS scheduling.',
             ],
             "diagram": diag["m5_linked_lists"]},
            {"badge": "Comparison", "title": "Array vs Linked List",
             "table": {"headers": ["Feature", "Static Array", "Linked List"],
                       "rows": [["Random Access", "O(1)", "O(n)"],
                                ["Insert at Beginning", "O(n) shift", "O(1) pointer update"],
                                ["Memory Flexibility", "Fixed compile size", "Dynamic via malloc/free"]]}},
        ],
        "quiz": [
            ("Why must we link newNode->next = head before updating head = newNode?", "Updating head first loses the address of the existing chain (memory leak)."),
            ("Differentiate between dot (.) and arrow (->) operators in C.", "Dot accesses members of a regular struct variable; arrow accesses members through a struct pointer."),
            ("What extra memory cost does a Doubly Linked List pay over Singly?", "One additional prev pointer per node (plus updating both prev and next on insert/delete)."),
        ],
    }, os.path.join(p_dir, "MOD-05 - Linked List-Part I Notes.pdf"), tmp)


if __name__ == "__main__":
    run_modules_1_to_5()
