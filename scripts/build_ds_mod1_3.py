"""Build detailed beginner-to-advanced Lecture PPTXs and A4 Notes PDFs for DS Modules 1, 2, and 3."""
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
# MODULE 1: INTRODUCTION TO DATA STRUCTURES (~24 SLIDES)
# ==============================================================================
def build_mod1(svgs: dict[str, str]):
    out_pptx = os.path.join(OUT_DS, "Slides", "MOD-01 - Introduction to Data Structures - Slides.pptx")
    out_pdf = os.path.join(OUT_DS, "PDFs", "MOD-01 - Introduction to Data Structures Notes.pdf")
    d = DSDeck("Module 1", out_pptx, 24)

    # S1: Cover
    d.add_cover(
        "MODULE 1  |  04 HRS  |  10% WEIGHT",
        "Introduction to Data Structures",
        [
            "From ", ("Basic Memory Intuition", "blue"), " to ",
            ("Abstract Data Types", "teal"), " and ", ("Asymptotic Complexity", "red"),
        ],
        [
            ("Core Foundations", "Data, Entities, Linear vs Non-Linear"),
            ("Algorithm Analysis", "Big-O, Omega, Theta & Space Cost"),
            ("Engineering Focus", "Choosing Optimal Structures in C"),
        ],
        "Welcome students to Module 1 of SECE2221 Data Structures. Explain why software speed depends far more on data organization than raw CPU speed.",
    )

    # S2: Roadmap
    d.add_roadmap(
        "Module 1 Lecture Roadmap",
        "NAVIGATION",
        [
            ("1. Data & Memory Foundations", "Data vs Information, Entities, Records & Static vs Dynamic RAM", "SEC1"),
            ("2. Classification & Hierarchy", "Primitive vs Non-Primitive, Linear vs Non-Linear taxonomy", "SEC2"),
            ("3. Six Core Operations", "Traverse, Search, Insert, Delete, Sort, Merge & Overflow traps", "SEC3"),
            ("4. Abstract Data Types (ADT)", "Separating Logical Interface (What) from Implementation (How)", "SEC4"),
            ("5. Asymptotic Complexity", "Space/Time cost, Big-O, Omega, Theta & Real-Time Scale", "SEC5"),
            ("6. Synthesis, C Demo & Viva", "Cheat sheet comparisons, C timing example & university exam prep", "SEC6"),
        ],
        "Walk students through all six parts of Module 1. Any roadmap card jumps straight to that topic during slideshow mode.",
    )

    # S3: Story Hero
    d.add_story_hero_slide(
        "Why Data Structures Matter: Library Story",
        "INTUITION BUILDER",
        "Real-Life Story: Finding 1 Book in 1,00,000 Volumes",
        [
            "Imagine dumping 1,00,000 books into a giant unsorted room vs arranging them by ",
            ("Subject -> Shelf -> Alphabet", "teal"), ". In the messy room, finding your DS textbook takes hours (",
            ("O(n)", "red"), "). Using a cataloged index shelf, you walk directly to the book in 20 seconds (",
            ("O(log n) / O(1)", "green"), "). A ", ("Data Structure", "blue"), " is simply a smart shelf inside computer RAM!",
        ],
        [
            ("Instagram & Contacts", [
                ["Autocomplete names in ", ("milliseconds", "green"), " among 2,000 contacts."],
                ["Powered by ", ("Tries & Hash Tables", "blue"), "."],
            ]),
            ("Google Maps Routing", [
                ["Shortest city path across ", ("millions of roads", "teal"), "."],
                ["Powered by ", ("Graphs & Min-Heaps", "blue"), "."],
            ]),
            ("Browser Back / Undo", [
                ["Instant Ctrl+Z or Back button history."],
                ["Powered by ", ("LIFO Stacks & Lists", "red"), "."],
            ]),
        ],
        "Start Module 1 with this library vs organized-shelf story so complete beginners grasp why organizing data changes performance by 10,000x.",
        mark="SEC1",
    )

    # S4: Data Terminology Hierarchy
    d.add_split(
        "Data, Entities, Records & Files Hierarchy",
        "BASIC TERMINOLOGY",
        "From Raw Bits to Meaningful Information",
        [
            [("Data:", "red"), " Raw unprocessed values (e.g., ", ("21, 'Riya', 89.5", "blue"), ") without context."],
            [("Information:", "teal"), " Processed data carrying meaning: 'Riya scored 89.5% at age 21'."],
            [("Data Item (Field):", "blue"), " Single elementary unit such as RollNo or Marks."],
            [("Elementary vs Group Item:", "navy"), " PinCode is elementary (not split); FullName splits into First+Middle+Last."],
        ],
        "Database Building Blocks (Bottom-Up)",
        [
            [("Entity:", "red"), " Real-world object with attributes (Student, Book, Flight)."],
            [("Entity Set:", "teal"), " Collection of similar entities (all 300 CSE students)."],
            [("Record:", "green"), " All attribute values for one entity (1 row in a table)."],
            [("File & Key:", "blue"), " Collection of records; ", ("Primary Key", "red"), " uniquely identifies 1 record."],
        ],
        notes="Contrast elementary vs group items using Name vs Age, and connect Entity->Record->File directly to C structs and SQL rows.",
    )

    # S5: Primitive vs Non-Primitive
    d.add_split(
        "Primitive vs Non-Primitive Data Types",
        "CLASSIFICATION",
        "Primitive Data Types (Hardware Atomic)",
        [
            ["Pre-defined directly inside ", ("C / CPU hardware", "blue"), " instructions."],
            ["Stores ", ("exactly ONE single value", "red"), " at a fixed memory size."],
            ["Examples: ", ("int (4B)", "teal"), ", ", ("float (4B)", "teal"), ", ", ("char (1B)", "teal"), ", ", ("double (8B)", "teal"), ", pointer."],
            ["Supports direct machine operations: ", ("+, -, *, /, <, ==", "green"), "."],
        ],
        "Non-Primitive Structures (Compound)",
        [
            ["Built by combining primitives to model ", ("complex relationships", "teal"), "."],
            ["Linear (1-to-1 neighbor): ", ("Arrays, Linked Lists, Stacks, Queues", "green"), "."],
            ["Non-Linear (1-to-Many / Network): ", ("Trees, Graphs, Tries, Heaps", "red"), "."],
            ["Requires custom operations: ", ("Insert, Delete, Search, Sort, Merge", "blue"), "."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Highlight that primitive types are bricks, whereas non-primitive data structures are the full building blueprints.",
        mark="SEC2",
    )

    # S6: SVG Classification Tree
    d.add_diagram_slide(
        "Complete Taxonomy of Data Structures",
        "VISUAL DIAGRAM",
        svgs["m1_classify"],
        [
            ("Big Picture: ", "navy"), "Every C/Python data structure branches from ",
            ("Primitive Atomic Types", "blue"), " or ", ("Non-Primitive Structures", "teal"),
            ", split strictly into ", ("Linear Sequential", "green"), " and ", ("Non-Linear Network", "red"), " families.",
        ],
        notes="Trace all three branches in the SVG diagram and point out which modules cover each structure in this semester.",
    )

    # S7: Linear vs Non-Linear Comparison
    d.add_split(
        "Linear vs Non-Linear Data Structures",
        "CORE DISTINCTION",
        "Linear Data Structures (Sequential Order)",
        [
            ["Every element sits in a single flat sequence with ", ("one predecessor & one successor", "teal"), "."],
            ["Traversed completely in ", ("a single run (O(n))", "green"), " from start to end."],
            ["Easy to implement via arrays or pointers: ", ("Array, SLL, Stack, Queue", "blue"), "."],
            ["Memory utilization can suffer if fixed array capacity is ", ("over-allocated", "red"), "."],
        ],
        "Non-Linear Data Structures (Hierarchical)",
        [
            ["An item connects to ", ("zero, one, or many neighbors", "red"), " across levels/edges."],
            ["Needs ", ("multiple traversal paths", "teal"), " (Inorder, BFS, DFS) rather than 1 loop."],
            ["Matches real hierarchies cleanly: ", ("Folder Trees, Org Charts, Road Maps", "green"), "."],
            ["Examples: ", ("BST, AVL, B+ Tree, Heap, Graph, Trie", "blue"), "."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_RED_BG, r_bdr=HL_RED,
        notes="Contrast a straight metro line (Linear) with an airline route map (Non-Linear).",
    )

    # S8: Static vs Dynamic Memory Allocation
    d.add_split(
        "Static vs Dynamic Memory Allocation",
        "MEMORY MODEL",
        "Static Allocation (Compile-Time Fixed)",
        [
            ["Size decided at ", ("compile time", "red"), ": e.g., ", ("int marks[100];", "blue"), "."],
            ["Placed in contiguous Stack or static Data segment for ultra-fast ", ("O(1) indexing", "green"), "."],
            ["Cannot grow or shrink while the program runs -> ", ("Overflow or wasted RAM", "red"), "."],
            ["Real-Life Analogy: Booking a ", ("fixed 60-seat auditorium", "amber"), " regardless of attendance."],
        ],
        "Dynamic Allocation (Runtime Heap)",
        [
            ["Size decided at ", ("runtime", "teal"), " via ", ("malloc(), calloc(), realloc()", "blue"), "."],
            ["Allocated on the ", ("Heap", "green"), " using non-contiguous pointer-linked blocks."],
            ["Released explicitly with ", ("free(ptr)", "red"), " so memory never stagnates."],
            ["Real-Life Analogy: Adding ", ("extra train coaches", "amber"), " whenever passengers arrive."],
        ],
        notes="Students often confuse where arrays live vs linked lists. Emphasize compile-time Stack/Data vs runtime Heap.",
    )

    # S9: Flowchart Operations & Memory SVG
    d.add_diagram_slide(
        "Six Core Operations & Memory Allocation",
        "FLOWCHART DIAGRAM",
        svgs["m1_ops_flow"],
        [
            ("Every Data Structure", "navy"), " exposes these ", ("6 fundamental operations", "teal"),
            ", while your memory choice balances ", ("Static O(1) Cache Speed", "blue"), " against ",
            ("Dynamic Heap Flexibility", "green"), ".",
        ],
        notes="Discuss each of the six operations shown in the flowchart and point out their complexity ranges.",
        mark="SEC3",
    )

    # S10: Operations Deep Dive Part 1
    d.add_quad_slide(
        "Core Operations: Traverse, Search, Insert, Delete",
        "OPERATIONS PART 1",
        [
            ("1. Traversing — O(n)", [
                ["Visiting every element ", ("exactly once", "blue"), " to print, sum, or validate."],
                ["Example: Printing all student grades or checking inventory."],
            ]),
            ("2. Searching — O(log n) to O(n)", [
                ["Locating the index or pointer of a ", ("target key", "teal"), "."],
                ["Returns index if found, or ", ("-1 / NULL", "red"), " on miss."],
            ]),
            ("3. Insertion — Watch OVERFLOW!", [
                ["Adding a new element at ", ("start, middle, or end", "green"), "."],
                ["If fixed storage is full -> triggers ", ("Overflow Error", "red"), "."],
            ]),
            ("4. Deletion — Watch UNDERFLOW!", [
                ["Removing an existing item and ", ("freeing its slot/pointer", "blue"), "."],
                ["Deleting from an empty structure -> ", ("Underflow Error", "red"), "."],
            ]),
        ],
        notes="Always highlight Overflow on Insertion and Underflow on Deletion — two classic viva questions.",
    )

    # S11: Operations Deep Dive Part 2 + Selection Criteria
    d.add_split(
        "Sorting, Merging & Structure Selection",
        "OPERATIONS PART 2",
        "Sorting & Merging Operations",
        [
            [("Sorting:", "blue"), " Arranging keys in ascending/descending order (", ("Bubble, Insertion, Radix, Merge", "teal"), ")."],
            [("Why Sort First?", "green"), " Unlocks ", ("O(log n) Binary Search", "green"), ", duplicate detection & fast reporting."],
            [("Merging:", "red"), " Combining two already-sorted lists into one sorted list in ", ("O(n + m)", "teal"), " time."],
            ["Analogy: Merging two alphabetically sorted attendance sheets into one master sheet."],
        ],
        "How Engineers Choose a Data Structure",
        [
            [("Step 1 (Access Pattern):", "navy"), " Random index lookups? Pick ", ("Array / Hash Table", "blue"), "."],
            [("Step 2 (Edit Rate):", "teal"), " Frequent middle inserts/deletes? Pick ", ("Linked List", "green"), "."],
            [("Step 3 (Ordering/Hierarchy):", "red"), " Range queries & sorted order? Pick ", ("BST / AVL / B+ Tree", "teal"), "."],
            [("Step 4 (Constraints):", "amber"), " Low RAM? Prefer compact arrays over pointer-heavy nodes."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Show that NO single structure wins every scenario; engineering is always matching operations to tradeoffs.",
    )

    # S12: ADT Concept
    d.add_split(
        "Abstract Data Type (ADT) Explained Simply",
        "ABSTRACTION",
        "What is an Abstract Data Type (ADT)?",
        [
            ["Mathematical model defining ", ("WHAT operations", "red"), " are allowed, hiding ", ("HOW they run internally", "teal"), "."],
            ["Consists of two parts: ", ("Data Specification + Function Signatures", "blue"), "."],
            ["Callers use ", ("push(), pop(), isEmpty()", "green"), " without caring whether Stack uses an Array or Linked List!"],
            ["Enables ", ("Modularity & Swappable Backends", "navy"), " without breaking application code."],
        ],
        "Real-Life Analogy: Driving a Car",
        [
            [("Public Interface (ADT):", "blue"), " Steering wheel, accelerator, brake pedal, gear stick."],
            [("Hidden Implementation:", "teal"), " Petrol engine vs Electric motor vs Hybrid drivetrain."],
            ["Because the driver's interface stays identical, ", ("upgrading the engine", "green"), " breaks zero driving skills!"],
            ["In C: Header file (", (".h", "red"), ") = ADT contract; Source (", (".c", "teal"), ") = hidden code."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_AMBER_BG, r_bdr=NAVY,
        notes="Use the car dashboard analogy — it guarantees every student understands ADT vs concrete implementation.",
        mark="SEC4",
    )

    # S13: Example ADTs in C
    d.add_three_col_slide(
        "Common ADTs: Spec vs Implementation Choices",
        "ADT IN PRACTICE",
        [
            ("List ADT", [
                [("Ops:", "blue"), " get(i), insert(i,x), remove(i), size()."],
                [("Option A:", "teal"), " Dynamic Array -> Fast O(1) get(i)."],
                [("Option B:", "green"), " Linked List -> Fast O(1) front insert."],
            ]),
            ("Stack ADT (LIFO)", [
                [("Ops:", "red"), " push(x), pop(), peek(), isFull()."],
                [("Option A:", "teal"), " Fixed C Array + top index."],
                [("Option B:", "green"), " Singly Linked List Head as top."],
            ]),
            ("Queue & Dictionary ADT", [
                [("Queue:", "blue"), " enqueue(x), dequeue(), front()."],
                [("Dictionary:", "teal"), " put(k,v), get(k), erase(k)."],
                [("Backends:", "green"), " Circular Array, Hash Table or AVL."],
            ]),
        ],
        notes="Highlight that multiple C implementations satisfy the exact same ADT specification with different Big-O tradeoffs.",
    )

    # S14: Algorithm & 5 Properties
    d.add_split(
        "Algorithm Basics & Five Mandatory Criteria",
        "ALGORITHMS",
        "What Makes a Valid Algorithm?",
        [
            ["Step-by-step finite procedure to transform ", ("valid Inputs into exact Outputs", "teal"), "."],
            [("Independent of Language:", "blue"), " Written as Pseudocode/Flowchart before coding in C or Python."],
            ["Can solve the same problem multiple ways (e.g., Linear vs Binary Search)."],
        ],
        "5 Mandatory Properties (Horowitz-Sahni)",
        [
            [("1. Input:", "blue"), " Zero or more clearly specified external inputs."],
            [("2. Output:", "green"), " At least ONE well-defined observable output."],
            [("3. Definiteness:", "teal"), " Zero ambiguity — each step means one exact thing."],
            [("4. Finiteness:", "red"), " Must terminate after a finite count of steps (no infinite loops!)."],
            [("5. Effectiveness:", "amber"), " Every instruction is basic enough to trace with pen & paper."],
        ],
        notes="Explain why infinite server loops are useful programs but fail the formal 'Finiteness' property of an algorithm.",
    )

    # S15: Space Complexity
    d.add_split(
        "Space Complexity & Auxiliary Memory",
        "COMPLEXITY ANALYSIS",
        "Formula: S(P) = Fixed (c) + Variable Sₚ(n)",
        [
            [("Fixed Space (c):", "blue"), " Code size, fixed scalars, constants — independent of input size n."],
            [("Variable Space Sₚ(n):", "red"), " Dynamic arrays, extra buffers & ", ("Recursion Call Stack frames", "red"), "."],
            [("Auxiliary Space:", "teal"), " Extra temporary RAM used BEYOND the input array itself."],
            [("In-Place Algorithm:", "green"), " Uses ", ("O(1) auxiliary space", "green"), " (e.g., Bubble/Insertion Sort)."],
        ],
        "Space Examples (Iterative vs Recursive)",
        [
            ["Array Sum loop uses only i, sum -> ", ("O(1) auxiliary space", "green"), "."],
            ["Factorial loop uses 2 integers -> ", ("O(1) space", "green"), "."],
            ["Recursive Factorial(n) pushes n stack frames -> ", ("O(n) stack space", "red"), "!"],
            ["Duplicate array copy / Merge Sort buffer -> ", ("O(n) auxiliary space", "amber"), "."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Students often miss recursion stack space in exams. Emphasize why recursive Factorial is O(n) space.",
        mark="SEC5",
    )

    # S16: Time Complexity & Asymptotic Notations
    d.add_three_col_slide(
        "Asymptotic Notations: Big-O, Omega & Theta",
        "ASYMPTOTIC ANALYSIS",
        [
            ("Big-O: O(g(n)) — Upper Bound", [
                [("Meaning:", "red"), " Worst-case growth ceiling ('at most')."],
                [("Formula:", "navy"), " f(n) <= c * g(n) for n >= n0."],
                [("Why #1:", "green"), " Guarantees latency never exceeds SLA!"],
            ]),
            ("Big-Omega Ω(g(n)): Lower Bound", [
                [("Meaning:", "teal"), " Best-case floor ('at least')."],
                [("Formula:", "navy"), " f(n) >= c * g(n) for n >= n0."],
                [("Example:", "blue"), " Comparison sorting takes at least Ω(n log n)."],
            ]),
            ("Big-Theta Θ(g): Tight Bound", [
                [("Meaning:", "green"), " Exact asymptotic rate (both ceiling & floor)."],
                [("Formula:", "navy"), " c1*g(n) <= f(n) <= c2*g(n)."],
                [("Example:", "amber"), " Printing an array is always Θ(n)."],
            ]),
        ],
        notes="Draw quick intuition: Big-O = Speed limit (<=), Omega = Minimum speed (>=), Theta = Exact cruise speed (==).",
    )

    # S17: SVG Big-O Growth Curves
    d.add_diagram_slide(
        "Big-O Time Complexity Growth & Real Scale",
        "VISUAL COMPLEXITY",
        svgs["m1_bigo"],
        [
            ("Rule of Thumb: ", "navy"), "On ", ("n = 1,000,000 items", "red"),
            ", ", ("O(log n)", "green"), " needs only ~20 steps, ", ("O(n)", "blue"),
            " takes ~1 millisecond, whereas ", ("O(n²)", "red"), " stalls for hours!",
        ],
        notes="Point to the O(n^2) curve shooting vertically upward vs O(log n) staying virtually flat.",
    )

    # S18: Best, Average & Worst Case Analysis
    d.add_table_slide(
        "Case Analysis: Best vs Average vs Worst Case",
        "CASE ANALYSIS",
        [
            ["Algorithm / Scenario", "Best Case (Lucky)", "Average Case", "Worst Case (SLA)", "Why It Matters"],
            ["Linear Search (Unsorted)", "O(1) — Found at index 0", "O(n/2) = O(n)", "O(n) — Last or missing", "Defines worst search lag"],
            ["Binary Search (Sorted)", "O(1) — Found at mid", "O(log n)", "O(log n) — Log halving", "Predictable ultra-fast lookup"],
            ["Bubble Sort (Optimized)", "O(n) — Already sorted", "O(n²)", "O(n²) — Reverse sorted", "Adaptive swaps save time"],
            ["Array End Insert / Index", "O(1)", "O(1)", "O(1)", "Instant base + offset math"],
        ],
        [2.70, 2.30, 2.00, 2.40, 2.83],
        [
            ("Key Exam Rule: ", "red"), "Always analyze ", ("Worst Case Big-O", "red"),
            " unless asked otherwise — engineers drop constants (", ("5n² + 20n -> O(n²)", "teal"),
            ") and keep only the dominant term as ", ("n → ∞", "blue"), ".",
        ],
        notes="Show students how dropping constants works: 3n + 100 behaves linearly like n when n = 1,000,000.",
    )

    # S19: C Code Demo Complexity Patterns
    d.add_code(
        "Counting Loop Steps in C: O(1), O(n), O(n²)",
        "C COMPLEXITY TRACE",
        "complexity_patterns.c",
        [
            "#include <stdio.h>",
            "int main() {",
            "    int a[] = {10, 20, 30, 40, 50}, n = 5, sum = 0;",
            "    // 1. Constant O(1): direct RAM offset",
            "    printf(\"O(1) item: %d\\n\", a[2]);",
            "    // 2. Linear O(n): single loop over n items",
            "    for(int i = 0; i < n; i++) sum += a[i];",
            "    printf(\"Sum = %d\\n\", sum);",
            "    // 3. Nested Loops O(n^2): n*n pairs",
            "    int pairs = 0;",
            "    for(int i=0;i<n;i++) for(int j=0;j<n;j++) pairs++;",
            "    printf(\"O(n^2) pairs for n=5: %d\\n\", pairs);",
            "    return 0;",
            "}",
        ],
        "Trace Rules for Loop Counting",
        [
            [("No loop:", "green"), " Single indexing a[2] runs in ", ("O(1)", "green"), " constant time."],
            [("Single loop (0..n-1):", "blue"), " Executes n times -> ", ("O(n)", "blue"), " (verified Sum = 150)."],
            [("Nested loop (n x n):", "red"), " 5 x 5 = 25 pairs -> ", ("O(n²)", "red"), " quadratic growth."],
            [("Halving loop (i /= 2):", "teal"), " Stops in log₂n steps -> ", ("O(log n)", "teal"), "!"],
        ],
        "O(1) item: 30\nSum = 150\nO(n^2) pairs for n=5: 25",
        code_pt=11.4,
        notes="Walk students through identifying O(1), O(n), and O(n^2) instantly just by reading C loop headers.",
        mark="SEC6",
    )

    # S20: Beginner -> Intermediate -> Advanced Progression
    d.add_three_col_slide(
        "Progression: Beginner to Advanced Thinking",
        "LEARNING LADDER",
        [
            ("Beginner Level", [
                ["Master ", ("Data vs Info", "blue"), " and primitive sizes in RAM."],
                ["Identify ", ("Linear vs Non-Linear", "teal"), " structures cleanly."],
                ["Avoid ", ("Overflow & Underflow", "red"), " boundary crashes."],
            ]),
            ("Intermediate Level", [
                ["Write clean ", ("ADT interfaces", "blue"), " separated from code."],
                ["Count nested & halving loops to derive ", ("Big-O", "red"), "."],
                ["Analyze ", ("Recursion Call Stack", "teal"), " space overhead."],
            ]),
            ("Advanced Engineering Level", [
                ["Compare ", ("Cache Locality", "green"), " (Array vs Pointer jumps)."],
                ["Balance ", ("Time-Memory Tradeoffs", "amber"), " for 10M+ records."],
                ["Prove ", ("Θ / Ω bounds", "red"), " cleanly in exams & interviews."],
            ]),
        ],
        notes="Summarize how Module 1 scales from basic terminology all the way to system-level performance reasoning.",
    )

    # S21: Master Complexity Table
    d.add_table_slide(
        "Semester Preview: Complexity Cheat Sheet",
        "MASTER COMPARISON",
        [
            ["Data Structure", "Access / Search", "Insert", "Delete", "Best Real-World Use Case"],
            ["Unsorted Array", "O(1) idx / O(n) srch", "O(n) shift", "O(n) shift", "Fixed lookup tables, matrices"],
            ["Singly Linked List", "O(n) linear scan", "O(1) at Head", "O(1) at Head", "Dynamic lists, OS free pools"],
            ["Stack / Queue", "O(n) non-end", "O(1) Push/Enq", "O(1) Pop/Deq", "Undo, recursion, printer queues"],
            ["Balanced BST (AVL)", "O(log n)", "O(log n)", "O(log n)", "Sorted dictionaries, range ranges"],
            ["Hash Table", "O(1) average", "O(1) average", "O(1) average", "Compiler symbol tables, caches"],
        ],
        [2.35, 2.30, 1.85, 1.85, 3.88],
        [
            ("Semester Roadmap Insight: ", "navy"), "We will build ", ("every single row", "teal"),
            " in Modules 2 through 9 from scratch in C and learn ", ("why Hash = O(1) vs AVL = O(log n)", "red"), "!",
        ],
        notes="Give students an exciting preview of how every module connects back to this single complexity table.",
    )

    # S22: Summary & Common Mistakes
    d.add_split(
        "Module 1 Key Takeaways & Beginner Traps",
        "SUMMARY",
        "Key Formulas & Concepts to Remember",
        [
            [("Data Structure:", "blue"), " Way of organizing & relating data in RAM for fast access."],
            [("ADT:", "teal"), " Logical specification (WHAT) decoupled from coding details (HOW)."],
            [("Dominance Order:", "red"), " O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ)."],
            [("Space Cost:", "green"), " S(P) = Fixed Compile Cost + Variable Heap/Stack Cost."],
        ],
        "Common Mistakes to Avoid in Exams",
        [
            ["Confusing ", ("Program (never ends, e.g. OS)", "red"), " with ", ("Algorithm (must be finite)", "green"), "."],
            ["Forgetting ", ("Recursion stack frames", "red"), " when computing Space Complexity."],
            ["Keeping constants like ", ("O(2n + 5)", "red"), " instead of writing ", ("O(n)", "green"), "."],
            ["Assuming Big-O always means Best Case (it bounds ", ("Worst Case", "red"), "!)."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_RED_BG, r_bdr=HL_RED,
        notes="Review the four common exam errors explicitly before closing Module 1.",
    )

    # S23: Practice & Viva Questions
    d.add_quad_slide(
        "Module 1 Exam & Viva Practice Questions",
        "SELF CHECK",
        [
            ("Q1. Primitive vs Non-Primitive (4 Marks)", [
                ["Differentiate with RAM size & C examples."],
                [("Hint:", "blue"), " Atomic single value vs Linear/Non-Linear compound."],
            ]),
            ("Q2. Why Need ADTs? (3 Marks)", [
                ["Explain List ADT using Array vs Linked List backends."],
                [("Hint:", "teal"), " Abstraction lets implementation change safely."],
            ]),
            ("Q3. Rank Asymptotic Growth Rates", [
                ["Order: n², 2ⁿ, log₂n, n log₂n, 1000, n."],
                [("Ans:", "green"), " 1000 < log₂n < n < n log₂n < n² < 2ⁿ."],
            ]),
            ("Q4. Analyze Nested Halving Loop", [
                ["Outer runs n times; inner divides j by 2 each step."],
                [("Ans:", "red"), " O(n log n) — n outer * log₂n inner steps."],
            ]),
        ],
        notes="Discuss each viva question quickly; full worked solutions are inside the Module 1 Notes PDF.",
    )

    # S24: Thank You
    d.add_thank_you("Module 1", "Next: Module 2 — Arrays, 2D Address Math & Sparse Matrices", "Conclude Module 1 and preview Module 2 Arrays & Strings.")
    d.save()

    build_ds_notes_pdf({
        "mod_num": "Module 1",
        "title": "Introduction to Data Structures & Complexity Analysis",
        "subtitle": "Syllabus Topic: Terminology, Classification, Core Operations, ADTs & Big-O / Omega / Theta Analysis",
        "weightage": "04 Hrs | 10% Weightage",
        "sections": [
            {
                "badge": "1.1 Terminology",
                "title": "Data, Information, Entities, Records & Files",
                "bullets": [
                    "<span class='kw'>Data</span> consists of raw unprocessed values (21, 'Riya', 89.5); <span class='kb'>Information</span> adds meaningful context.",
                    "<span class='kg'>Elementary Item</span> cannot be divided (Age, PinCode); <span class='kb'>Group Item</span> splits into sub-items (FullName -> First, Middle, Last).",
                    "<span class='kw'>Entity -> Record -> File:</span> A Student is an Entity, one row of Student values is a Record, and all rows form a File indexed by a Primary Key.",
                ],
                "analogy": "Think of a college admission register: each student is an Entity, every column (RollNo, Name, Branch) is a Field, and one complete row is a Record.",
            },
            {
                "badge": "1.2 Classification",
                "title": "Primitive vs Non-Primitive, Linear vs Non-Linear & Memory Model",
                "bullets": [
                    "<span class='kb'>Primitive Types</span> (int, float, char, double, pointer) store a single atomic value directly supported by CPU instructions.",
                    "<span class='kg'>Linear Structures</span> (Arrays, Linked Lists, Stacks, Queues) arrange elements in a flat sequential 1-to-1 line.",
                    "<span class='kw'>Non-Linear Structures</span> (Trees, Graphs, Heaps, Tries) connect items hierarchically or in arbitrary networks.",
                    "<span class='kb'>Static RAM</span> uses fixed compile-time arrays; <span class='kg'>Dynamic RAM</span> grows/shrinks via Heap <code>malloc()/free()</code>.",
                ],
                "diagram": svgs["m1_classify"],
                "analogy": "Primitive types are bricks; Linear structures are a train of coaches; Non-Linear structures are city road networks or family trees.",
            },
            {
                "badge": "1.3 Operations",
                "title": "Six Fundamental Operations & Structure Selection",
                "bullets": [
                    "<span class='kb'>Traversing:</span> Visit every item exactly once (O(n)). <span class='kb'>Searching:</span> Locate matching key (-1 if absent).",
                    "<span class='kg'>Insertion:</span> Add element (triggers <span class='kw'>Overflow</span> if fixed buffer full). <span class='kg'>Deletion:</span> Remove element (triggers <span class='kw'>Underflow</span> if empty).",
                    "<span class='kb'>Sorting</span> enables faster searching & duplicate removal; <span class='kg'>Merging</span> combines two sorted files into one in O(n + m).",
                ],
                "diagram": svgs["m1_ops_flow"],
                "tip": "Exam favorite: Always define Overflow (inserting into a FULL static structure) and Underflow (deleting from an EMPTY structure).",
            },
            {
                "badge": "1.4 ADT",
                "title": "Abstract Data Type (ADT) & Algorithm Properties",
                "bullets": [
                    "An <span class='kw'>ADT</span> specifies WHAT operations exist and their rules while hiding HOW memory/pointers implement them.",
                    "Example: Stack ADT supports <code>push, pop, peek</code> whether backed by an Array or a Linked List.",
                    "<span class='kb'>Five Algorithm Properties:</span> Input (>=0), Output (>=1), Definiteness (unambiguous), Finiteness (always halts), Effectiveness (basic steps).",
                ],
                "analogy": "A car dashboard (steering, brakes, pedals) is the ADT; swapping a petrol engine for an electric motor leaves the driver interface identical.",
            },
            {
                "badge": "1.5 Complexity",
                "title": "Space Complexity, Big-O, Big-Omega & Big-Theta",
                "bullets": [
                    "<span class='kb'>Space Cost S(P) = c + S_p(n):</span> Fixed constants + Variable space (arrays, extra buffers & recursive call stack frames).",
                    "<span class='kw'>Big-O O(g(n)):</span> Upper bound (worst-case guarantee). <span class='kb'>Omega:</span> Lower bound (best case floor). <span class='kg'>Theta:</span> Tight bound.",
                    "Scale intuition at n = 10^6: O(log n) ≈ 20 steps, O(n) ≈ 1 ms, whereas O(n^2) ≈ 10^12 steps!",
                ],
                "formula": "O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(2^n)  |  Recursive Factorial Space = O(n), Loop Sum Space = O(1)",
                "diagram": svgs["m1_bigo"],
            },
            {
                "badge": "1.6 C Demo",
                "title": "Loop Complexity Verification in C & Cheat Sheet",
                "code": {
                    "title": "loop_complexity_demo.c",
                    "body": '#include <stdio.h>\nint main() {\n    int a[] = {10,20,30,40,50}, n = 5, sum = 0, pairs = 0;\n    printf("O(1) item: %d\\n", a[2]);\n    for(int i = 0; i < n; i++) sum += a[i];        // O(n)\n    for(int i=0;i<n;i++) for(int j=0;j<n;j++) pairs++; // O(n^2)\n    printf("Sum = %d | Pairs = %d\\n", sum, pairs);\n    return 0;\n}',
                    "output": "O(1) item: 30 | Sum = 150 | Pairs = 25",
                },
                "table": {
                    "headers": ["Structure", "Search", "Insert", "Delete", "Prime Real-World Use"],
                    "rows": [
                        ["Array", "O(1) idx / O(n) scan", "O(n)", "O(n)", "Matrices, pixel buffers"],
                        ["Linked List", "O(n)", "O(1) head", "O(1) head", "Dynamic pools, playlists"],
                        ["Balanced BST", "O(log n)", "O(log n)", "O(log n)", "Ordered sets, DB indexes"],
                        ["Hash Table", "O(1) avg", "O(1) avg", "O(1) avg", "Symbol tables, caches"],
                    ],
                },
            },
        ],
        "quiz": [
            ("Distinguish Data from Information with one example.", "Data is raw uncontextualized values like '89.5'; Information gives meaning: 'Student Riya scored 89.5% in DS'."),
            ("Why is Big-O preferred over Big-Omega in system design?", "Big-O bounds the worst-case runtime ceiling so engineers guarantee performance does not collapse on hard inputs."),
            ("Does a non-recursive array sum algorithm take O(1) or O(n) auxiliary space?", "O(1) auxiliary space, because it only allocates fixed scalar variables (sum, i) regardless of n."),
            ("What is the difference between Static and Dynamic data structures?", "Static structures (arrays) allocate fixed memory at compile time; Dynamic structures (linked lists, trees) allocate Heap nodes on demand at runtime."),
            ("Give the Space Complexity of recursive Factorial(n).", "O(n), because n activation frames accumulate on the runtime Call Stack before reaching n == 0."),
            ("State the 5 mandatory properties of an algorithm.", "Input, Output, Definiteness, Finiteness, and Effectiveness."),
        ],
    }, out_pdf, TEMP_DIR)


# ==============================================================================
# MODULE 2: ARRAYS AND STRINGS (~24 SLIDES)
# ==============================================================================
def build_mod2(svgs: dict[str, str]):
    out_pptx = os.path.join(OUT_DS, "Slides", "MOD-02 - Arrays and Strings - Slides.pptx")
    out_pdf = os.path.join(OUT_DS, "PDFs", "MOD-02 - Arrays and Strings Notes.pdf")
    d = DSDeck("Module 2", out_pptx, 24)

    # S1: Cover
    d.add_cover(
        "MODULE 2  |  04 HRS  |  10% WEIGHT",
        "Arrays, Memory Mapping & Sparse Matrices",
        [
            "From ", ("1D Indexing", "blue"), " to ",
            ("Row/Column Address Formulas", "red"), " and ", ("Sparse Matrix Triplets", "teal"),
        ],
        [
            ("Memory Geometry", "O(1) Base + Offset RAM Access"),
            ("2D Matrix Formulas", "Row-Major & Column-Major Numericals"),
            ("Strings & Sparse", "C char[] Utilities & 3-Tuple Triplet"),
        ],
        "Introduce Module 2. Highlight that arrays underpin hash tables, heaps, strings, and 2D matrices.",
    )

    # S2: Roadmap
    d.add_roadmap(
        "Module 2 Lecture Roadmap",
        "NAVIGATION",
        [
            ("1. 1D Arrays & Indexing", "Contiguous RAM intuition, ADT & zero-based pointer arithmetic", "SEC1"),
            ("2. Insert & Delete Shifts", "Visual backward/forward shift flowcharts + verified C code", "SEC2"),
            ("3. 2D Matrices & Addressing", "Row-Major vs Column-Major storage & numerical address problems", "SEC3"),
            ("4. C Matrix Applications", "Addition, Transpose & real-world grids (Images, Excel, Maps)", "SEC4"),
            ("5. C Strings ('\\0' Arrays)", "Null terminator, <string.h> & manual in-place reverse/palindrome", "SEC5"),
            ("6. Sparse Matrices & Summary", "Array Triplet <Row,Col,Val>, Linked Nodes & Exam Numericals", "SEC6"),
        ],
        "Review Module 2 sections. Clicking any card jumps to that topic.",
    )

    # S3: Story Hero
    d.add_story_hero_slide(
        "Real-Life Intuition: Train Coaches & Cinema Rows",
        "INTUITION BUILDER",
        "Story: Finding Seat #47 Instantly Without Walking Past 1–46",
        [
            "In a numbered cinema row starting at Seat 0, every seat is ", ("1 meter wide", "blue"),
            ". You calculate ", ("Start + 47 * 1m", "red"), " and walk straight to Seat 47 in ",
            ("O(1) constant time", "green"), "! That exact arithmetic is why C arrays start at index ",
            ("0", "teal"), " and why ", ("arr[i]", "blue"), " runs in one single CPU add instruction.",
        ],
        [
            ("RGB Camera Images", [
                ["Every HD photo is a ", ("1080 x 1920", "blue"), " 2D pixel grid."],
                ["Fast row-by-row GPU scanning needs contiguous RAM."],
            ]),
            ("Train Coupled Coaches", [
                ["Adding/removing a middle coach breaks alignment."],
                ["Neighbors must ", ("shift right/left", "red"), " (O(n))."],
            ]),
            ("Spreadsheet Grids", [
                ["Excel sheets mix rows & cols — mostly ", ("empty cells", "teal"), "."],
                ["Stored efficiently using ", ("Sparse Triplets", "green"), "!"],
            ]),
        ],
        "Use the cinema seat offset story to demystify why zero-based indexing exists and why middle insert costs O(n).",
        mark="SEC1",
    )

    # S4: 1D Array Fundamentals & ADT
    d.add_split(
        "1D Array Fundamentals & Abstract Data Type",
        "1D ARRAYS",
        "Core Properties of a 1D Array",
        [
            [("Homogeneous:", "blue"), " Every slot stores the EXACT same data type (e.g., all int = 4 bytes)."],
            [("Contiguous RAM:", "teal"), " Elements sit back-to-back without gaps in physical memory."],
            [("Zero-Based Offset:", "red"), " a[i] compiles directly to *(a + i) = Base + i * sizeof(type)."],
            [("Static Capacity:", "amber"), " Size N declared upfront (int a[100]); cannot auto-resize in C."],
        ],
        "Array ADT Specification",
        [
            [("Create(size):", "navy"), " Reserve N contiguous slots of width w bytes."],
            [("Get(i) / Set(i, x):", "green"), " Random read/write in ", ("O(1)", "green"), " time."],
            [("Insert(pos, x) / Delete(pos):", "red"), " Shifts neighbors in ", ("O(n)", "red"), " worst case."],
            [("Bounds Warning:", "red"), " C does NOT auto-check a[999] -> Buffer Overflow!"],
        ],
        notes="Explain why accessing a[0] and a[999999] takes identical O(1) time via direct pointer math.",
    )

    # S5: Visual Flowchart Insert & Delete
    d.add_diagram_slide(
        "Flowchart: 1D Array Insertion vs Deletion Shifts",
        "VISUAL FLOWCHART",
        svgs["m2_insert_delete_flow"],
        [
            ("Shift Direction Rule: ", "red"), "Insertion shifts ", ("BACKWARD (n-1 down to pos)", "green"),
            " so right values aren't overwritten; Deletion shifts ", ("FORWARD (pos up to n-2)", "red"),
            " to close the hole cleanly.",
        ],
        notes="Ask students what happens if insertion shifts forward: index 2 overwrites index 3, erasing the rest of the array!",
        mark="SEC2",
    )

    # S6: Verified C Code 1D Insert/Delete
    d.add_code(
        "C Implementation: 1D Array Sum, Insert & Delete",
        "VERIFIED C CODE",
        "array_1d_ops.c",
        [
            "#include <stdio.h>",
            "int main() {",
            "    int a[10] = {10, 20, 30, 40, 50}, n = 5, sum = 0;",
            "    for(int i = 0; i < n; i++) sum += a[i];",
            "    // Insert 25 at pos = 2 (shift backward n-1 -> pos)",
            "    int pos = 2, val = 25;",
            "    for(int i = n - 1; i >= pos; i--) a[i + 1] = a[i];",
            "    a[pos] = val; n++;",
            "    // Delete at pos = 2 (shift forward pos -> n-2)",
            "    for(int i = pos; i < n - 1; i++) a[i] = a[i + 1];",
            "    n--;",
            "    printf(\"Sum = %d\\nFinal: \", sum);",
            "    for(int i = 0; i < n; i++) printf(\"%d \", a[i]);",
            "    return 0;",
            "}",
        ],
        "Walk-Through of Verified Output",
        [
            [("Traversal Sum:", "blue"), " 10+20+30+40+50 = ", ("150", "green"), "."],
            [("After Insert(25@2):", "teal"), " 10 20 ", ("25", "green"), " 30 40 50 (n becomes 6)."],
            [("After Delete(@2):", "red"), " Restores ", ("10 20 30 40 50", "navy"), " cleanly."],
            ["Guard needed in production: Check n < MAX before insert!"],
        ],
        VERIFIED["prac01_arrays"].splitlines()[0] + "\n" + VERIFIED["prac01_arrays"].splitlines()[1] + "\n" + VERIFIED["prac01_arrays"].splitlines()[2],
        code_pt=11.0,
        notes="Trace indices i=4,3,2 during insert and i=2,3,4 during delete.",
    )

    # S7: 2D Arrays Concept
    d.add_split(
        "2D Arrays (Matrices) & Physical RAM Reality",
        "2D MATRICES",
        "Logical Matrix vs Linear Hardware RAM",
        [
            ["Programmers think of int M[R][C] as a ", ("2D grid of R rows & C columns", "blue"), "."],
            ["Computer RAM is ", ("strictly 1D linear bytes", "red"), " — there are NO 2D hardware wires!"],
            ["So compilers flatten a 2D array into 1D RAM using one of two layouts:"],
            ["1. ", ("Row-Major Order", "teal"), " (C, C++, Python, Java) or 2. ", ("Column-Major Order", "green"), " (Fortran, MATLAB)."],
        ],
        "2D Array Traversal & Cache Locality",
        [
            ["Row-major scanning (for r -> for c) reads ", ("adjacent RAM bytes", "green"), " -> CPU Cache hits!"],
            ["Column-major scanning in C (for c -> for r) jumps C * 4 bytes per step -> ", ("cache misses", "red"), "."],
            ["Total memory allocated = ", ("R * C * sizeof(element)", "blue"), " bytes."],
        ],
        notes="Explain why loop order i-then-j runs dramatically faster than j-then-i on huge C matrices.",
        mark="SEC3",
    )

    # S8: SVG Address Diagram
    d.add_diagram_slide(
        "Row-Major vs Column-Major Physical Memory Layout",
        "VISUAL MEMORY MAP",
        svgs["m2_address"],
        [
            ("Exam Formula Rule: ", "navy"), "C stores rows sequentially (", ("Row-Major", "blue"),
            ": skip i * Cols items first), whereas MATLAB/Fortran store columns sequentially (",
            ("Column-Major", "teal"), ": skip j * Rows items first).",
        ],
        notes="Walk across the linear block diagrams at the bottom of the SVG so students visualize how M[1][0] sits at index 3 in row-major vs index 1 in column-major.",
    )

    # S9: Address Math + Numerical Exam Problem
    d.add_split(
        "2D Address Formulas & University Exam Numerical",
        "NUMERICAL FORMULA",
        "General Lower-Bound Address Formulas",
        [
            ["Given Matrix A[Lr..Ur][Lc..Uc], Base B, width w:"],
            ["Rows M = Ur - Lr + 1, Cols N = Uc - Lc + 1."],
            [("Row-Major Address:", "red"), "\nB + w * [ (i - Lr)*N + (j - Lc) ]"],
            [("Column-Major Address:", "teal"), "\nB + w * [ (j - Lc)*M + (i - Lr) ]"],
        ],
        "Solved Exam Problem (Step-by-Step)",
        [
            ["Find ", ("A[2][1]", "blue"), " in int A[4][3] (B=1000, w=4, Lr=Lc=0):"],
            [("Row-Major (N=3):", "red"), " 1000 + 4 * (2*3 + 1) = 1000 + 28 = ", ("1028", "green"), "."],
            [("Column-Major (M=4):", "teal"), " 1000 + 4 * (1*4 + 2) = 1000 + 24 = ", ("1024", "green"), "."],
            [("Shortcut Tip:", "amber"), " Zero-based Row-Major simplifies cleanly to B + w*(i*N + j)!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=NAVY,
        notes="Practice both 0-based (C) and non-zero lower-bound (Lr=1) exam questions; students lose marks swapping M and N.",
    )

    # S10: C Matrix Code & Apps
    d.add_code(
        "C Implementation: 2D Matrix Addition & Applications",
        "VERIFIED C CODE",
        "matrix_add_transpose.c",
        [
            "#include <stdio.h>",
            "int main() {",
            "    int A[2][2]={{1,2},{3,4}}, B[2][2]={{5,6},{7,8}}, C[2][2];",
            "    for(int r = 0; r < 2; r++)",
            "        for(int c = 0; c < 2; c++)",
            "            C[r][c] = A[r][c] + B[r][c];",
            "    printf(\"A+B: [%d, %d] [%d, %d]\\n\", C[0][0],C[0][1],C[1][0],C[1][1]);",
            "    // Transpose swaps A[r][c] into T[c][r]",
            "    return 0;",
            "}",
        ],
        "Real-World 2D Array Applications",
        [
            [("Matrix Algebra:", "blue"), " Addition/Multiplication O(N³) in 3D graphics & ML weights."],
            [("Image Processing:", "teal"), " Blur/Edge filters convolve 3x3 kernels across pixel[r][c]."],
            [("Board Games:", "green"), " Chess 8x8, Sudoku 9x9, Battleship grids."],
            [("Graph Matrices:", "red"), " adj[u][v] = weight models road distances (Module 7)."],
        ],
        VERIFIED["prac01_arrays"].splitlines()[3],
        code_pt=11.4,
        notes="Connect 2D arrays directly to Machine Learning tensors and Graph Adjacency Matrices coming later.",
        mark="SEC4",
    )

    # S11: Strings in C
    d.add_split(
        "Strings in C: Null-Terminated char Arrays",
        "C STRINGS",
        "How C Represents Strings in Memory",
        [
            ["C has NO dedicated string keyword — strings are ", ("1D char arrays", "blue"), " ending in ", ("'\\0' (ASCII 0)", "red"), "."],
            ["Memory for \"DATA\" requires ", ("5 bytes", "teal"), ": ['D','A','T','A','\\0']!"],
            [("Forgetting '\\0':", "red"), " Causes printf(\"%s\") to keep reading garbage memory until a random zero byte."],
        ],
        "Essential <string.h> Library Functions",
        [
            [("strlen(s):", "blue"), " Counts chars BEFORE '\\0' in O(n)."],
            [("strcpy(dst, src):", "teal"), " Copies characters + '\\0' (prefer strncpy for safety)."],
            [("strcat(s1, s2):", "green"), " Appends s2 starting right on top of s1's '\\0'."],
            [("strcmp(s1, s2):", "red"), " Returns ", ("0", "green"), " if equal, <0 if s1 < s2, >0 if s1 > s2."],
        ],
        notes="Emphasize that strcmp() returns 0 on equality, which beginners often treat as false in an if statement!",
        mark="SEC5",
    )

    # S12: Manual String Ops in C
    d.add_code(
        "String Concatenation & Two-Pointer Palindrome in C",
        "VERIFIED C CODE",
        "string_ops.c",
        [
            "#include <stdio.h>",
            "int main() {",
            "    char s1[30] = \"Data \", s2[] = \"Structures\";",
            "    int i = 0, j = 0;",
            "    while(s1[i] != '\\0') i++;          // locate null terminator",
            "    while(s2[j] != '\\0') s1[i++] = s2[j++];",
            "    s1[i] = '\\0';                      // terminate cleanly!",
            "    printf(\"Concat: %s\\n\", s1);",
            "    // Two-pointer palindrome check: O(n) time, O(1) space",
            "    char w[] = \"radar\"; int l = 0, r = 4, ok = 1;",
            "    while(l < r) if(w[l++] != w[r--]) { ok = 0; break; }",
            "    printf(\"radar palindrome: %s\\n\", ok ? \"YES\" : \"NO\");",
            "    return 0;",
            "}",
        ],
        "Key String Programming Insights",
        [
            ["Manual strcat demonstrates scanning for '\\0' and copying in O(len1 + len2)."],
            ["Calling strlen(s) INSIDE a for loop condition turns O(n) into ", ("hidden O(n²)", "red"), "!"],
            ["Two-pointer scan (l++, r--) solves reverse & palindrome in ", ("O(1) extra space", "green"), "."],
        ],
        VERIFIED["prac01_arrays"].splitlines()[4] + "\nradar palindrome: YES",
        code_pt=11.0,
        notes="Point out the classic O(n^2) trap of calling strlen(s) inside a loop condition on long strings.",
    )

    # S13: Sparse Matrix Motivation
    d.add_split(
        "Sparse Matrices: Why Standard 2D Arrays Fail",
        "SPARSE MATRICES",
        "Dense vs Sparse Matrix Intuition",
        [
            ["A matrix where ", ("most elements (>65–70%) are ZERO", "red"), " is a ", ("Sparse Matrix", "teal"), "."],
            ["Dense Storage wastes massive RAM & CPU cycles multiplying 0 * x = 0."],
            ["Real-Life Examples: Netflix user-movie rating matrix (99% blank), Road Maps, Finite Element meshes."],
        ],
        "Scale Impact Calculation (RAM Saved)",
        [
            ["Suppose a ", ("10,000 x 10,000", "blue"), " matrix has only ", ("5,000 non-zero entries", "green"), "."],
            ["Dense int[10000][10000] needs 10⁸ x 4B = ", ("400 MB", "red"), "!"],
            ["Storing only the 5,000 non-zero triplets needs 5001 x 12B = ", ("60 KB", "green"), " -> ", ("99.98% RAM saved", "teal"), "!"],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=HL_RED, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="That 400 MB vs 60 KB calculation instantly convinces students why Sparse Representations are mandatory.",
        mark="SEC6",
    )

    # S14: Visual SVG Sparse Matrix
    d.add_diagram_slide(
        "Sparse Matrix: Array Triplet vs Linked Representation",
        "VISUAL DIAGRAM",
        svgs["m2_sparse"],
        [
            ("Two Representations: ", "navy"), "Option 1 (", ("Array 3-Tuple <Row, Col, Val>", "blue"),
            ") uses Row 0 as metadata <Rows, Cols, Count>; Option 2 (", ("Linked Nodes", "teal"),
            ") allows dynamic non-zero inserts without shifting arrays.",
        ],
        notes="Walk carefully through Row 0 of the Triplet table: <4, 5, 4> tells readers the original dimensions and exact count of non-zero items.",
    )

    # S15: Triplet vs Linked Sparse Comparison
    d.add_split(
        "Sparse Matrix Representations & Trade-offs",
        "COMPARISON",
        "1. Array Triplet (3-Tuple) Representation",
        [
            ["Compact T[k+1][3] storing only non-zero entries sorted row-by-row."],
            [("Advantages:", "green"), " Zero pointer memory overhead; ultra-fast cache scanning; tiny file size."],
            [("Disadvantage:", "red"), " Inserting a new non-zero entry mid-matrix forces O(k) array shifts."],
            ["Also note ", ("CSR (Compressed Sparse Row)", "blue"), " used in SciPy/PyTorch."],
        ],
        "2. Linked List Representation",
        [
            ["Each node holds ", ("row, col, val, next_row, next_col", "teal"), " pointers."],
            [("Advantages:", "green"), " Instant O(1) local insertion/deletion when matrix entries change dynamically."],
            [("Disadvantages:", "red"), " Pointer bytes add 8–16B per item; slower sequential CPU cache access."],
            ["Useful in evolving CAD physics & real-time graph updates."],
        ],
        notes="Contrast Array 3-Tuple (static/read-heavy) vs Linked Sparse (write-heavy/dynamic).",
    )

    # S16: C Triplet Conversion Code
    d.add_code(
        "C Program: Compress Dense Matrix to Sparse Triplet",
        "VERIFIED C CODE",
        "sparse_triplet.c",
        [
            "#include <stdio.h>",
            "int main() {",
            "    int M[3][3]={{0,0,7},{0,5,0},{9,0,0}}, T[10][3], k=1;",
            "    for(int r=0; r<3; r++) for(int c=0; c<3; c++)",
            "        if(M[r][c] != 0) { T[k][0]=r; T[k][1]=c; T[k][2]=M[r][c]; k++; }",
            "    T[0][0]=3; T[0][1]=3; T[0][2]=k-1; // Header row <R, C, nz>",
            "    for(int i=0; i<k; i++)",
            "        printf(\"<%d, %d, %d>\\n\", T[i][0], T[i][1], T[i][2]);",
            "    return 0;",
            "}",
        ],
        "3-Tuple Compression Logic",
        [
            ["Start k = 1 so Row 0 stays free for metadata <3, 3, 3>."],
            ["Skip every 0 cell; only non-zero (r, c, val) fills row k++."],
            ["Works whenever 3 * (k + 1) < R * C -> shrinks memory significantly!"],
        ],
        "<3, 3, 3>\n<0, 2, 7>\n<1, 1, 5>\n<2, 0, 9>",
        code_pt=11.4,
        notes="Trace every output line and verify <0,2,7> matches M[0][2] == 7.",
    )

    # S17: Specialized Matrices + Diagonal / Lower Triangular
    d.add_three_col_slide(
        "Beginner to Advanced: Matrix Storage Variants",
        "ADVANCED INSIGHT",
        [
            ("Diagonal & Triangular (1D Map)", [
                ["Diagonal M[i][i] needs only ", ("N slots", "green"), " instead of N²."],
                ["Lower Triangular stores r >= c in ", ("N(N+1)/2", "teal"), " 1D array."],
                ["Mapping formula: idx = r*(r+1)/2 + c."],
            ]),
            ("Dynamic 2D Arrays in C Heap", [
                ["Allocate int **A = malloc(R * sizeof(int*))."],
                ["Each A[r] = malloc(C * sizeof(int)) creates a jagged/dynamic grid."],
                ["Free every row FIRST, then free(A)!"],
            ]),
            ("Cache & SIMD Performance", [
                ["Contiguous 1D flattened A[r*C + c] beats int **A in speed."],
                ["Hardware prefetcher loads 64B cache lines linearly."],
                ["Why Matrix Transpose boosts C = A x B speed!"],
            ]),
        ],
        notes="Briefly touch on Triangular 1D mapping and dynamic int** allocation for advanced students.",
    )

    # S18: Master Comparison Table
    d.add_table_slide(
        "Module 2 Complete Complexity & Formula Table",
        "MASTER SUMMARY",
        [
            ["Concept / Operation", "Formula or Complexity", "Key Requirement / Condition", "Watch Out For"],
            ["1D Array Access a[i]", "O(1) = B + i * w", "Contiguous homogeneous RAM", "Out-of-bounds undefined behavior"],
            ["1D Insert / Delete", "End O(1), Start/Mid O(n)", "Shift loop direction carefully", "Overflow (n==MAX) / Underflow (n==0)"],
            ["2D Row-Major Address", "B + w * ((i-Lr)*N + (j-Lc))", "C / Python / Java default", "Swapping Rows M vs Cols N"],
            ["2D Column-Major Address", "B + w * ((j-Lc)*M + (i-Lr))", "Fortran / MATLAB default", "Cache misses if scanned row-first in MATLAB"],
            ["Sparse 3-Tuple vs Linked", "Array O(nz) / Linked dynamic", "Break-even when zeros > 67%", "Forgetting header row <R, C, nz>"],
        ],
        [2.50, 2.95, 3.25, 3.53],
        [
            ("Golden Rule: ", "navy"), "Use ", ("Row/Col-Major", "blue"), " formulas directly for dense 2D RAM math, and switch to ",
            ("Sparse Triplets / Linked Nodes", "teal"), " whenever > 2/3 of matrix entries are zero!",
        ],
        notes="Have students copy this summary table into their quick-revision sheet.",
    )

    # S19..S22: Wait let's keep exact 24 slides? Let's verify exact count! Right now we have 18 slides above + let's add 5 focused slides (Beginner->Advanced Summary, Exam Numericals, Real-World Case Study, Viva Q&A, Thank You) -> wait let's count carefully (S1..S18 + S19..S24 = 24)! Let's add S19, S20, S21, S22, S23, S24!
    # S19: Common Bug Traps in Arrays & Strings
    d.add_split(
        "Common Bugs in C Arrays, Matrices & Strings",
        "DEBUGGING",
        "Classic Array & Matrix Mistakes",
        [
            [("Off-by-One Loop:", "red"), " Writing i <= n instead of i < n reads garbage past array end."],
            [("Wrong Shift Direction:", "red"), " Shifting pos -> n-1 during insertion overwrites data!"],
            [("Matrix Function Param:", "blue"), " In void f(int M[][5]), inner ", ("column count MUST be fixed", "teal"), "."],
            [("2D Formula Swap:", "amber"), " Multiplying i by total rows M instead of columns N in Row-Major."],
        ],
        "Classic String & Sparse Mistakes",
        [
            [("Missing '\\0' Space:", "red"), " char s[4] = \"DATA\" leaves zero room for null terminator!"],
            [("== on Strings:", "red"), " s1 == s2 compares ", ("RAM addresses", "red"), ", NEVER characters -> use strcmp()."],
            [("gets() Overflow:", "amber"), " Never use deprecated gets(); always use ", ("fgets()", "green"), "."],
            [("Sparse Breakeven:", "blue"), " Dense wins if non-zeros > R*C / 3."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=HL_RED, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Explicitly warn against comparing strings with == in C!",
    )

    # S20: Step-by-Step Numerical Practice (Non-Zero Lower Bound)
    d.add_split(
        "Solved Exam Numerical: Custom Bounds Matrix",
        "EXAM PRACTICE",
        "Problem Statement (University Pattern)",
        [
            ["Array X[-5..10][1..8] has integer elements (w = 4 bytes)."],
            ["Base Address B = 2000. Calculate the address of ", ("X[2][5]", "red"), " in both Row-Major and Column-Major order!"],
            [("Dimensions:", "blue"), "\nRows M = 10 - (-5) + 1 = ", ("16", "teal"), "\nCols N = 8 - 1 + 1 = ", ("8", "teal"), "."],
        ],
        "Clean Arithmetic Solution",
        [
            ["Offsets: (i - Lr) = 2 - (-5) = ", ("7", "blue"), ";  (j - Lc) = 5 - 1 = ", ("4", "blue"), "."],
            [("Row-Major:", "red"), " 2000 + 4 * (7*8 + 4) = 2000 + 4*60 = ", ("2240", "green"), "."],
            [("Column-Major:", "teal"), " 2000 + 4 * (4*16 + 7) = 2000 + 4*71 = ", ("2284", "green"), "."],
            ["Double-check: Notice 7*8 uses N=8, while 4*16 uses M=16!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Walking through negative lower bound (-5..10) eliminates 90% of exam arithmetic errors.",
    )

    # S21: String Pattern & Memory Layout Trace
    d.add_split(
        "Deep Dive: String Memory & Pointer Arithmetic",
        "INTERMEDIATE C",
        "How char s[] vs char *p Behaves",
        [
            [("Mutable Array:", "green"), " char s[] = \"PPSU\"; lives on Stack — s[0] = 'X' is SAFE."],
            [("Read-Only Literal:", "red"), " char *p = \"PPSU\"; points to Read-Only segment — modifying p[0] CRASHES!"],
            [("sizeof(s) vs strlen(s):", "blue"), " sizeof(\"PPSU\") = 5 (includes '\\0'), whereas strlen = 4."],
        ],
        "Fast Pointer String Length in C",
        [
            ["int my_strlen(const char *p) {"],
            ["    const char *start = p;"],
            ["    while(*p) p++; return p - start;"],
            [("Benefit:", "teal"), " Zero counter variable; pointer subtraction returns exact byte count!"],
        ],
        notes="Explain the segmentation fault trap when trying to mutate a char* string literal.",
    )

    # S22: Module 2 Key Summary
    d.add_split(
        "Module 2 Key Summary & Industry Connections",
        "SUMMARY",
        "What You Mastered in Module 2",
        [
            ["1D arrays deliver ", ("O(1) random indexing", "green"), " via contiguous offsets, at the cost of ", ("O(n) shifts", "red"), "."],
            ["2D grids flatten into RAM by ", ("Row-Major (C)", "blue"), " or ", ("Column-Major (MATLAB)", "teal"), "."],
            ["C strings end strictly at '\\0'; never skip null-terminator space."],
            ["Sparse matrices compress ", ("99% RAM waste", "green"), " via Array Triplets or Linked Nodes."],
        ],
        "Where Module 2 Connects Next",
        [
            [("Module 3:", "blue"), " Searching & Sorting directly over 1D arrays."],
            [("Module 4:", "teal"), " Implementing Stacks & Circular Queues inside arrays."],
            [("Module 5:", "green"), " Solving array fixed-size limits with Dynamic Linked Lists."],
            [("AI / ML:", "amber"), " NumPy tensors & PyTorch sparse weights rely on Row-Major strides!"],
        ],
        notes="Bridge Arrays into Module 3 Searching & Sorting.",
    )

    # S23: Viva & Practice Questions
    d.add_quad_slide(
        "Module 2 Exam & Viva Practice Questions",
        "SELF CHECK",
        [
            ("Q1. Why Backward Shift on Insert?", [
                ["Forward shift from pos overwrites a[pos+1] before copying it."],
                [("Ans:", "green"), " Must loop i = n-1 down to pos!"],
            ]),
            ("Q2. Transpose Sparse Triplet", [
                ["How do you transpose <R, C, nz> triplet quickly?"],
                [("Ans:", "teal"), " Swap <row, col> and group by new row (O(Cols + nz))."],
            ]),
            ("Q3. C Matrix Address Math", [
                ["float M[5][6] at B=500. Find M[3][4] (w=4)."],
                [("Ans:", "blue"), " 500 + 4*(3*6 + 4) = 500 + 88 = 588."],
            ]),
            ("Q4. Linked vs Array Sparse", [
                ["When do Linked Sparse Nodes beat Triplets?"],
                [("Ans:", "red"), " Frequent non-zero insertions/deletions at runtime."],
            ]),
        ],
        notes="Discuss each question; solutions are printed in Module 2 Notes PDF.",
    )

    # S24: Thank You
    d.add_thank_you("Module 2", "Next: Module 3 — Linear/Binary Search & Sorting Algorithms", "Conclude Module 2.")
    d.save()

    build_ds_notes_pdf({
        "mod_num": "Module 2",
        "title": "Arrays, 2D Memory Addressing, Strings & Sparse Matrices",
        "subtitle": "Syllabus Topic: 1D/2D Arrays, Row/Column-Major Mapping, C Strings & Sparse Matrix Representations",
        "weightage": "04 Hrs | 10% Weightage",
        "sections": [
            {
                "badge": "2.1 1D Arrays",
                "title": "Contiguous Memory, Array ADT & Insert/Delete Shifts",
                "bullets": [
                    "<span class='kb'>1D Array:</span> Fixed-capacity homogeneous container stored in contiguous RAM so <code>a[i] = Base + i * w</code> takes <span class='kg'>O(1)</span>.",
                    "<span class='kg'>Insertion at pos:</span> Must shift backward (<code>i = n-1</code> down to <code>pos</code>) in <span class='kw'>O(n)</span> so no values are lost.",
                    "<span class='kw'>Deletion at pos:</span> Shifts forward (<code>i = pos</code> up to <code>n-2</code>) and decrements <code>n--</code>.",
                ],
                "diagram": svgs["m2_insert_delete_flow"],
                "analogy": "Like numbered cinema seats in one row: jumping to Seat #47 is instant, but squeezing a friend into Seat #3 makes everyone behind shift right.",
            },
            {
                "badge": "2.2 2D Addressing",
                "title": "Row-Major vs Column-Major Storage & Exam Formulas",
                "bullets": [
                    "C, C++, Python and Java store 2D matrices in <span class='kb'>Row-Major Order</span> (row by row).",
                    "Fortran and MATLAB store 2D matrices in <span class='kg'>Column-Major Order</span> (column by column).",
                    "Given <code>A[Lr..Ur][Lc..Uc]</code>, <code>M = Ur-Lr+1</code> rows, <code>N = Uc-Lc+1</code> cols, width <code>w</code>:",
                ],
                "formula": "Row-Major: B + w * [ (i - Lr) * N + (j - Lc) ]   |   Column-Major: B + w * [ (j - Lc) * M + (i - Lr) ]",
                "diagram": svgs["m2_address"],
                "tip": "Worked Exam Case: X[-5..10][1..8] (M=16, N=8), B=2000, w=4 -> X[2][5] Row-Major = 2000 + 4*(7*8 + 4) = 2240; Col-Major = 2000 + 4*(4*16 + 7) = 2284.",
            },
            {
                "badge": "2.3 C Strings",
                "title": "Null-Terminated char Arrays & Safe String Logic",
                "bullets": [
                    "Strings in C end strictly with <code>'\\0'</code> (ASCII 0); storing <code>\"DATA\"</code> needs 5 bytes.",
                    "Never use <code>s1 == s2</code> (compares addresses); always use <span class='kb'>strcmp(s1, s2) == 0</span>.",
                    "Two-pointer scan (<code>l=0, r=len-1</code>) checks palindromes or reverses strings in <span class='kg'>O(n) time and O(1) space</span>.",
                ],
            },
            {
                "badge": "2.4 Sparse Matrices",
                "title": "Sparse Matrix: Array Triplet vs Linked Representation",
                "bullets": [
                    "A matrix with >67% zero entries wastes gigabytes in 2D arrays (e.g., 10k x 10k dense = 400 MB vs 5k entries = 60 KB!).",
                    "<span class='kb'>Array 3-Tuple:</span> Row 0 stores <code>&lt;Rows, Cols, NonZeroCount&gt;</code>; remaining rows store <code>&lt;r, c, val&gt;</code>.",
                    "<span class='kg'>Linked Representation:</span> Stores <code>&lt;r, c, val, next_row, next_col&gt;</code> for fast dynamic insertion/deletion.",
                ],
                "diagram": svgs["m2_sparse"],
                "code": {
                    "title": "array_ops_and_sparse.c",
                    "body": 'for(int i = n - 1; i >= pos; i--) a[i + 1] = a[i];\na[pos] = val; n++;  // Backward insert shift\n// Sparse compression header: T[0]={R, C, nz}',
                    "output": "Sum = 150 | After Insert(25@2): 10 20 25 30 40 50 | Dense->Triplet: <3,3,3> <0,2,7> <1,1,5> <2,0,9>",
                },
            },
        ],
        "quiz": [
            ("Why must C 1D array insertion shift from n-1 down to pos?", "Shifting from pos upward overwrites a[pos+1] before saving it, destroying data."),
            ("Compute A[3][4] in Row-Major for float A[5][6], B=500, w=4 (0-based).", "500 + 4 * (3*6 + 4) = 500 + 88 = 588."),
            ("How many bytes does char s[] = \"PPSU\"; occupy?", "5 bytes: 'P', 'P', 'S', 'U', and '\\0'."),
            ("When is Array 3-Tuple Sparse representation better than a 2D array?", "When non-zero count k satisfies 3*(k + 1) < R*C (roughly >67% zeros)."),
            ("Compare Array Triplet vs Linked Sparse Matrix.", "Triplets save pointer memory and scan faster; Linked Nodes allow O(1) dynamic inserts/deletes without array shifting."),
            ("Which language uses Column-Major storage by default?", "Fortran and MATLAB use Column-Major; C, C++, Python and Java use Row-Major."),
        ],
    }, out_pdf, TEMP_DIR)


# ==============================================================================
# MODULE 3: SEARCHING AND SORTING ALGORITHMS (~26 SLIDES)
# ==============================================================================
def build_mod3(svgs: dict[str, str]):
    out_pptx = os.path.join(OUT_DS, "Slides", "MOD-03 - Searching and Sorting Algorithms - Slides.pptx")
    out_pdf = os.path.join(OUT_DS, "PDFs", "MOD-03 - Searching and Sorting Algorithms Notes.pdf")
    d = DSDeck("Module 3", out_pptx, 26)

    # S1: Cover
    d.add_cover(
        "MODULE 3  |  04 HRS  |  10% WEIGHT",
        "Searching & Sorting Algorithms",
        [
            "From ", ("Linear & Binary Search", "blue"), " to ",
            ("Bubble, Selection, Insertion", "teal"), " and ", ("Radix Sort", "red"),
        ],
        [
            ("Searching", "Linear Scan vs Divide-and-Conquer Binary"),
            ("Quadratic Sorts", "Bubble, Selection & Insertion Pass Traces"),
            ("Non-Comparison", "LSD Radix Sort O(n·k) + Stability"),
        ],
        "Introduce Module 3. Connect searching efficiency directly to why we sort data first.",
    )

    # S2: Roadmap
    d.add_roadmap(
        "Module 3 Lecture Roadmap",
        "NAVIGATION",
        [
            ("1. Searching Story & Linear", "Unsorted scanning, Sentinel optimization & Recursive Linear Search", "SEC1"),
            ("2. Binary Search Deep Dive", "Halving Sorted Space, Overflow-safe midpoint & Recursive C code", "SEC2"),
            ("3. Sorting Core Properties", "Stability, In-Place, Adaptiveness & Playing-Cards intuition", "SEC3"),
            ("4. Bubble & Selection Sorts", "Adjacent swaps with early-exit flag vs Minimal-Write Selection", "SEC4"),
            ("5. Insertion & Radix Sorts", "Adaptive card insertion vs Digit-by-Digit Counting/Radix Sort", "SEC5"),
            ("6. Master Matrix & Viva Q&A", "All complexities, best-use rules & university exam traces", "SEC6"),
        ],
        "Review Module 3's progression from simple scans up to Radix Sort.",
    )

    # S3: Story Hero
    d.add_story_hero_slide(
        "Story: Shuffled Attendance Sheet vs Dictionary",
        "INTUITION BUILDER",
        "Real-Life Story: Finding 'Sharma' in 1,000 Pages",
        [
            "If attendance sheets are ", ("completely shuffled", "red"), ", you must check page 1, page 2, page 3... up to 1,000 (",
            ("Linear Search O(n)", "red"), "). In a sorted Oxford Dictionary, you open the middle page, throw away half, and find ANY word in 1,000 pages in just ",
            ("10 flips (log₂1024 = 10)", "green"), "! Sorting is the investment that unlocks ", ("exponential search speed", "teal"), ".",
        ],
        [
            ("Guess the Number Game", [
                ["Pick 1..1000: 'Higher/Lower' guarantees victory in ", ("<= 10 guesses", "green"), "."],
                ["Exact Binary Search halving intuition."],
            ]),
            ("Card Player's Left Hand", [
                ["Slide each new dealt card into place among sorted cards."],
                ["That IS ", ("Insertion Sort", "blue"), " (O(n) when almost sorted!)."],
            ]),
            ("Pin-Code / Date Sorting", [
                ["Post office sorts letters by last digit -> tens -> region."],
                ["No pair comparisons -> ", ("Radix Sort", "teal"), "!"],
            ]),
        ],
        "Use the dictionary-flip vs shuffled-pages story to motivate BOTH Binary Search and why Sorting matters.",
        mark="SEC1",
    )

    # S4: Linear Search Basics
    d.add_split(
        "Linear (Sequential) Search: Iterative & Recursive",
        "LINEAR SEARCH",
        "How Linear Search Works",
        [
            ["Inspects a[0], a[1], ..., a[n-1] one by one until a[i] == key."],
            [("Big Advantage:", "green"), " Works on ", ("UNSORTED arrays AND Linked Lists", "green"), " (no sorting needed!)."],
            [("Complexities:", "blue"), " Best O(1) (first slot), Avg/Worst O(n), Space O(1) iterative."],
            [("Recursive Space:", "amber"), " O(n) call stack frames when written recursively."],
        ],
        "Sentinel Linear Search Trick",
        [
            ["Normal loop tests TWO checks every iteration: i < n AND a[i] != key."],
            ["Put key temporarily at a[n-1] as a ", ("Sentinel", "teal"), " (saving old last value)!"],
            ["Loop simply runs while(a[i] != key) i++; -> ", ("cuts loop comparisons in HALF", "green"), "!"],
            ["Used in low-level embedded C loops for small unsorted buffers."],
        ],
        notes="Mention Recursive Linear Search + Sentinel trick so syllabus coverage exceeds expectations.",
    )

    # S5: Visual Flowchart Linear vs Binary
    d.add_diagram_slide(
        "Flowchart: Linear Search Loop vs Binary Halving",
        "VISUAL FLOWCHART",
        svgs["m3_search_flow"],
        [
            ("Contrast: ", "navy"), "Linear Search checks every box sequentially (", ("O(n)", "red"),
            "), whereas Binary Search eliminates HALF the array per comparison (", ("O(log n)", "green"),
            ") — strictly requiring a ", ("sorted array", "blue"), "!",
        ],
        notes="Point carefully to the diamond condition checks in Linear Search and how Binary Search jumps directly from index 3 to 5 in Pass 2.",
        mark="SEC2",
    )

    # S6: Linear Search C Code
    d.add_code(
        "C Implementation: Iterative & Recursive Linear Search",
        "VERIFIED C CODE",
        "linear_search.c",
        [
            "#include <stdio.h>",
            "int linearSearch(int a[], int n, int key) {",
            "    for(int i = 0; i < n; i++)",
            "        if(a[i] == key) return i;   // O(1) best, O(n) worst",
            "    return -1;",
            "}",
            "int linearRec(int a[], int i, int n, int key) {",
            "    if(i >= n) return -1;",
            "    return (a[i] == key) ? i : linearRec(a, i + 1, n, key);",
            "}",
            "int main() {",
            "    int a[] = {25, 10, 80, 30, 50, 60, 110};",
            "    printf(\"Search 110 -> Index: %d\\n\", linearSearch(a, 7, 110));",
            "    printf(\"Search 99  -> Index: %d\\n\", linearRec(a, 0, 7, 99));",
            "    return 0;",
            "}",
        ],
        "C Implementation Takeaways",
        [
            ["Returns ", ("index i >= 0", "green"), " on match; returns ", ("-1", "red"), " when missing."],
            ["Never assumes sorted input — ideal when n < 20 or data is unsorted."],
            ["Iterative version beats recursive version on memory (O(1) vs O(n) stack)."],
        ],
        VERIFIED["prac02_linear_search"],
        code_pt=11.0,
        notes="Trace index 6 match for 110 and miss -1 for 99.",
    )

    # S7: Binary Search Theory & Overflow Bug
    d.add_split(
        "Binary Search: Divide-and-Conquer Theory",
        "BINARY SEARCH",
        "Mandatory Conditions & Halving Logic",
        [
            [("Precondition:", "red"), " Input array MUST be sorted AND allow ", ("O(1) random indexing", "blue"), "."],
            ["Compute mid. If a[mid] == key, return mid."],
            ["If key < a[mid], discard right half -> high = mid - 1."],
            ["If key > a[mid], discard left half -> low = mid + 1."],
        ],
        "Famous Overflow Bug Fix & Complexity",
        [
            [("Danger:", "red"), " (low + high) / 2 can OVERFLOW 32-bit int when low + high > 2³¹-1!"],
            [("Industry Standard Fix:", "green"), " mid = low + (high - low) / 2; (Java/C++ bug fixed in 2006!)."],
            [("Time:", "teal"), " Best O(1), Avg & Worst O(log₂ n) (1B items -> <= 30 checks!)."],
            [("Space:", "blue"), " Iterative O(1) vs Recursive O(log n) stack frames."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Students love hearing the real story of the 2006 JDK Arrays.binarySearch overflow bug!",
    )

    # S8: Binary Search C Code
    d.add_code(
        "C Implementation: Iterative & Recursive Binary Search",
        "VERIFIED C CODE",
        "binary_search.c",
        [
            "#include <stdio.h>",
            "int binSearch(int a[], int n, int key) {",
            "    int low = 0, high = n - 1;",
            "    while(low <= high) {",
            "        int mid = low + (high - low) / 2;",
            "        if(a[mid] == key) return mid;",
            "        if(key < a[mid]) high = mid - 1;",
            "        else low = mid + 1;",
            "    }",
            "    return -1;",
            "}",
            "int binRec(int a[], int low, int high, int key) {",
            "    if(low > high) return -1;",
            "    int mid = low + (high - low) / 2;",
            "    if(a[mid] == key) return mid;",
            "    return (key < a[mid]) ? binRec(a,low,mid-1,key) : binRec(a,mid+1,high,key);",
            "}",
        ],
        "Verified Binary Search Trace",
        [
            [("Key = 80:", "green"), " (low=0, high=6, mid=3 -> 50) -> (4, 6, 5 -> 80) -> ", ("Index 5", "green"), "!"],
            [("Key = 45:", "red"), " (0,6,3->50) -> (0,2,1->20) -> (2,2,2->30) -> low>high -> ", ("-1", "red"), "!"],
            ["Notice loop condition MUST be low <= high (strict < misses 1-element intervals!)."],
        ],
        VERIFIED["prac03_binary_search"],
        code_pt=10.8,
        notes="Walk through Key=45 halting when low=2, high=2 narrows further to low=3, high=2.",
    )

    # S9: Search Comparison Table
    d.add_table_slide(
        "Searching Algorithms: Linear vs Binary Comparison",
        "SEARCH COMPARISON",
        [
            ["Dimension", "Linear Search", "Iterative Binary Search", "Recursive Binary Search"],
            ["Input Ordering Required?", "NO (Works on unsorted data)", "YES (Must be sorted)", "YES (Must be sorted)"],
            ["Works on Linked Lists?", "YES — natural sequential scan", "NO — no O(1) middle jump", "NO — no O(1) middle jump"],
            ["Best / Worst Time", "O(1) / O(n)", "O(1) / O(log n)", "O(1) / O(log n)"],
            ["Auxiliary Space", "O(1)", "O(1)", "O(log n) call stack"],
            ["When to Choose", "Small or unsorted data; 1 query", "Sorted static arrays; many queries", "Clean divide-conquer style"],
        ],
        [2.50, 3.30, 3.20, 3.23],
        [
            ("Interview Rule: ", "red"), "Never pay ", ("O(n log n)", "red"), " to sort an array just to search ONCE — one Linear Search (",
            ("O(n)", "green"), ") beats sorting + searching unless you will query ", ("many times", "teal"), "!",
        ],
        notes="Explain the amortized break-even point between sorting once vs searching multiple times.",
    )

    # S10: Sorting Terminology
    d.add_three_col_slide(
        "Sorting Pillars: Stability, In-Place & Adaptive",
        "SORTING FUNDAMENTALS",
        [
            ("1. Stable Sorting", [
                ["Preserves ", ("relative order of equal keys", "green"), "."],
                ["Example: Sort [Roll1: 85, Roll2: 85] by marks -> Roll1 stays before Roll2!"],
                [("Stable:", "blue"), " Bubble, Insertion, Radix, Merge."],
            ]),
            ("2. In-Place Sorting", [
                ["Uses only ", ("O(1) extra memory", "teal"), " (swaps inside original array)."],
                [("In-Place:", "green"), " Bubble, Selection, Insertion."],
                [("Not In-Place:", "red"), " Standard Radix / Merge Sort need O(n) buffer."],
            ]),
            ("3. Adaptive Sorting", [
                ["Runs faster (up to ", ("O(n)", "green"), ") when data is ALREADY mostly sorted."],
                [("Adaptive:", "blue"), " Insertion Sort & Flagged Bubble Sort."],
                [("Non-Adaptive:", "red"), " Selection Sort ALWAYS scans O(n²)!"],
            ]),
        ],
        notes="Students remember Stability instantly with the Marks + RollNo tie-breaker example.",
        mark="SEC3",
    )

    # S11: Visual SVG Three Sorts Pass 1
    d.add_diagram_slide(
        "Pass-1 Sort Trace: Bubble, Selection & Insertion",
        "VISUAL COMPARISON",
        svgs["m3_sort_visual"],
        [
            ("Three Strategies: ", "navy"), ("Bubble", "blue"), " pushes MAX right via many swaps; ",
            ("Selection", "green"), " picks MIN once (<= n-1 writes); ",
            ("Insertion", "amber"), " slides each new element leftward into a sorted prefix.",
        ],
        notes="Contrast the three boxes visually before examining each algorithm's code.",
        mark="SEC4",
    )

    # S12: Bubble Sort Theory + Dry Run
    d.add_split(
        "Bubble Sort: Heavy Bubbles & Early-Exit Flag",
        "BUBBLE SORT",
        "Step-by-Step Mechanism",
        [
            ["Pass p compares adjacent a[j] vs a[j+1] for j = 0 .. n-p-2."],
            ["Out-of-order pair swaps -> largest unsorted item ", ("bubbles to its final right end", "blue"), "."],
            ["Optimization: Track int swapped = 0;. If a whole pass makes ", ("0 swaps", "green"), ", array is sorted -> break;!"],
        ],
        "Dry Run on [-2, 45, 0, 11, -9]",
        [
            [("Pass 1:", "blue"), " -2  0  11  -9  [45]  (45 locked)."],
            [("Pass 2:", "teal"), " -2  0  -9  [11  45] (11 locked)."],
            [("Pass 3:", "amber"), " -2  -9  [0  11  45]. "],
            [("Pass 4:", "green"), " [-9  -2  0  11  45] — Sorted!"],
            ["Best O(n) (with flag), Avg/Worst O(n²), ", ("Stable", "green"), "."],
        ],
        notes="Point out why the inner loop stops at n - 1 - p: the last p elements are already locked.",
    )

    # S13: Bubble Sort C Code
    d.add_code(
        "C Implementation: Optimized Flagged Bubble Sort",
        "VERIFIED C CODE",
        "bubble_sort.c",
        [
            "#include <stdio.h>",
            "void bubbleSort(int a[], int n) {",
            "    for(int p = 0; p < n - 1; p++) {",
            "        int swapped = 0;",
            "        for(int j = 0; j < n - 1 - p; j++)",
            "            if(a[j] > a[j + 1]) {",
            "                int t=a[j]; a[j]=a[j+1]; a[j+1]=t; swapped=1;",
            "            }",
            "        if(!swapped) break; // Already sorted -> Best Case O(n)!",
            "    }",
            "}",
            "int main() {",
            "    int a[] = {-2, 45, 0, 11, -9}; bubbleSort(a, 5);",
            "    for(int i=0;i<5;i++) printf(\"%d \", a[i]); return 0;",
            "}",
        ],
        "Code Analysis & Complexity",
        [
            [("Comparisons Worst:", "red"), " (n-1)+(n-2)+...+1 = n(n-1)/2 = O(n²)."],
            [("Best Case (swapped==0):", "green"), " Only n-1 comparisons = O(n)."],
            [("Strict a[j] > a[j+1]:", "teal"), " Never swaps equal items -> guarantees ", ("Stability", "green"), "!"],
        ],
        VERIFIED["prac04_bubble_sort"],
        code_pt=11.0,
        notes="Emphasize strict '>' vs '>=': using '>=' would break stability!",
    )

    # S14: Selection Sort Theory
    d.add_split(
        "Selection Sort: Minimum-Write Strategy",
        "SELECTION SORT",
        "Mechanism & Why Swaps Are Minimal",
        [
            ["Partition array into [Sorted Left | Unsorted Right]."],
            ["Find index minIdx of the smallest value in i .. n-1."],
            ["Perform ", ("ONLY ONE swap", "green"), " per outer pass: swap(a[i], a[minIdx])."],
            ["Writes at most ", ("(n - 1) total swaps", "teal"), " -> ideal when Flash / EEPROM writes wear out!"],
        ],
        "Why Selection Sort Is Unstable",
        [
            [("Instability Proof:", "red"), " Sort [4a, 4b, 2] -> Pass 1 swaps 4a with 2 -> [2, 4b, 4a]! (4a jumped behind 4b!)."],
            [("Non-Adaptive:", "red"), " Even on [1, 2, 3, 4, 5], inner loop still scans all pairs -> ", ("Best = Avg = Worst = Θ(n²)", "amber"), "."],
            ["Auxiliary Space = O(1) in-place."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_RED_BG, r_bdr=HL_RED,
        notes="Walk students through [4a, 4b, 2] to prove why default Selection Sort is unstable.",
    )

    # S15: Selection Sort C Code
    d.add_code(
        "C Implementation: Selection Sort Pass Trace",
        "VERIFIED C CODE",
        "selection_sort.c",
        [
            "#include <stdio.h>",
            "void selectionSort(int a[], int n) {",
            "    for(int i = 0; i < n - 1; i++) {",
            "        int minIdx = i;",
            "        for(int j = i + 1; j < n; j++)",
            "            if(a[j] < a[minIdx]) minIdx = j;",
            "        if(minIdx != i) {",
            "            int t = a[i]; a[i] = a[minIdx]; a[minIdx] = t;",
            "        }",
            "    }",
            "}",
            "int main() {",
            "    int a[] = {20, 12, 10, 15, 2}; selectionSort(a, 5);",
            "    for(int i=0;i<5;i++) printf(\"%d \", a[i]); return 0;",
            "}",
        ],
        "Pass-by-Pass Verified Progression",
        [
            ["Start: [20, 12, 10, 15, 2] -> Pass 1 finds 2, swaps with 20."],
            ["Notice Pass 2 swaps 12 with 10 -> 2, 10, 12, 15, 20."],
            ["Passes 3 & 4 find minIdx == i -> ", ("0 swaps needed", "green"), "!"],
        ],
        VERIFIED["prac05_selection_sort"],
        code_pt=11.0,
        notes="Show that Selection Sort always makes n(n-1)/2 comparisons, regardless of input order.",
    )

    # S16: Insertion Sort Theory
    d.add_split(
        "Insertion Sort: Adaptive Card-Hand Shifting",
        "INSERTION SORT",
        "How Card-Hand Insertion Works",
        [
            ["Treat a[0] as a 1-element sorted hand."],
            ["Pick key = a[i]; shift larger items a[j] > key rightwards without swapping."],
            ["Drop key directly into a[j + 1] once a[j] <= key or j < 0."],
        ],
        "Why Modern Libraries Use Insertion Sort",
        [
            [("Fastest for Small Arrays:", "green"), " Beats QuickSort/MergeSort when n <= 32 (low overhead)."],
            [("Adaptive O(n):", "teal"), " Runs in linear time on almost-sorted streams."],
            [("Online & Stable:", "blue"), " Sorts items as they arrive; used inside ", ("Python/Java Timsort", "navy"), "!"],
        ],
        notes="Mention Timsort and Introsort — students love seeing how a 'simple O(n^2) sort' powers modern Python/C++!",
        mark="SEC5",
    )

    # S17: Insertion Sort C Code
    d.add_code(
        "C Implementation: Insertion Sort & Shift Trace",
        "VERIFIED C CODE",
        "insertion_sort.c",
        [
            "#include <stdio.h>",
            "void insertionSort(int a[], int n) {",
            "    for(int i = 1; i < n; i++) {",
            "        int key = a[i], j = i - 1;",
            "        while(j >= 0 && a[j] > key) {",
            "            a[j + 1] = a[j]; // shift right (1 assignment, not 3!)",
            "            j--;",
            "        }",
            "        a[j + 1] = key;",
            "    }",
            "}",
            "int main() {",
            "    int a[] = {9, 5, 1, 4, 3}; insertionSort(a, 5);",
            "    for(int i=0;i<5;i++) printf(\"%d \", a[i]); return 0;",
            "}",
        ],
        "Trace Summary on [9, 5, 1, 4, 3]",
        [
            ["Pass 1 (key=5): shifts 9 -> 5 9 1 4 3."],
            ["Pass 2 (key=1): shifts 9, 5 -> 1 5 9 4 3."],
            ["Pass 3 (key=4): 1 4 5 9 3; Pass 4 (key=3): ", ("1 3 4 5 9", "green"), "."],
        ],
        VERIFIED["prac06_insertion_sort"],
        code_pt=11.0,
        notes="Point out why shifting a[j+1] = a[j] takes 1/3 the assignments of Bubble Sort swaps.",
    )

    # S18: Non-Comparison Sorting & Radix Theory
    d.add_split(
        "Breaking the Ω(n log n) Barrier: Radix Sort",
        "RADIX SORT",
        "Why Comparison Sorts Hit a Speed Limit",
        [
            ["Any sort relying purely on a[i] < a[j] cannot beat ", ("Ω(n log n)", "red"), " worst-case time."],
            ["Can we sort faster WITHOUT comparing elements to each other?"],
            [("YES! Non-Comparison Sorting:", "green"), " Group keys directly by digits/characters into buckets (0..9)."],
        ],
        "LSD Radix Sort Algorithm Steps",
        [
            ["1. Find maxVal to know number of digits d (e.g., 802 -> 3 passes)."],
            ["2. For exp = 1, 10, 100...: sort array by (a[i] / exp) % 10."],
            ["3. Inner digit pass MUST use ", ("Stable Counting Sort", "red"), " (scans right-to-left) so earlier digits stay sorted!"],
            ["Time: ", ("O(d * (n + b))", "teal"), " (where base b = 10)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Explain mathematically why LSD Radix Sort breaks if the inner digit sort is unstable!",
    )

    # S19: SVG Radix Sort Trace
    d.add_diagram_slide(
        "Radix Sort Digit-by-Digit Trace (LSD → MSD)",
        "VISUAL DIAGRAM",
        svgs["m3_radix"],
        [
            ("Pass Trace: ", "navy"), "Pass 1 orders units digit (0..6), Pass 2 orders tens digit (02,24..90) while preserving Pass-1 order on ties (802 before 02? Wait: both end 0 tens, so 802 before 2? Look: 802 stays before 02 only if stable — in verified output [802, 2]!), Pass 3 yields sorted ", ("O(n·k)", "green"), "!",
        ],
        notes="Trace 802 vs 02 at Pass 2 (10s place = 0): because Counting Sort is stable and Pass 1 had 802 then 2 (both unit=2, 802 came before 2 originally!), Pass 2 preserves 802 then 2 until Pass 3 separates 002 from 802!",
    )

    # S20: Radix Sort C Code
    d.add_code(
        "C Implementation: Counting Pass for LSD Radix Sort",
        "VERIFIED C CODE",
        "radix_sort.c",
        [
            "#include <stdio.h>",
            "void countSort(int a[], int n, int exp) {",
            "    int out[20], cnt[10] = {0};",
            "    for(int i = 0; i < n; i++) cnt[(a[i] / exp) % 10]++;",
            "    for(int i = 1; i < 10; i++) cnt[i] += cnt[i - 1]; // prefix sum",
            "    for(int i = n - 1; i >= 0; i--) { // reverse keeps STABILITY!",
            "        int d = (a[i] / exp) % 10;",
            "        out[--cnt[d]] = a[i];",
            "    }",
            "    for(int i = 0; i < n; i++) a[i] = out[i];",
            "}",
            "void radixSort(int a[], int n) {",
            "    int mx = a[0]; for(int i=1;i<n;i++) if(a[i]>mx) mx=a[i];",
            "    for(int exp = 1; mx / exp > 0; exp *= 10) countSort(a, n, exp);",
            "}",
        ],
        "Critical Line Analysis",
        [
            [("Prefix Sums:", "blue"), " cnt[i] += cnt[i-1] maps digit d to its final end slot."],
            [("Reverse Output Loop:", "red"), " for(i = n-1; i >= 0; i--) guarantees ", ("Stability", "green"), "."],
            ["Limitation: Needs O(n + b) extra memory & extra logic for negative integers."],
        ],
        VERIFIED["mod03_radix"],
        code_pt=10.8,
        notes="Verify each pass of mod03_radix matches the exact output in ds_verified_outputs.json!",
    )

    # S21: Algorithm Selection Guide
    d.add_three_col_slide(
        "Beginner to Advanced: Picking the Right Sort",
        "SYNTHESIS",
        [
            ("Small or Nearly Sorted", [
                ["Pick ", ("Insertion Sort", "green"), "."],
                ["Why: ", ("O(n) adaptive", "teal"), ", zero extra memory, tiny constant factor."],
                ["Beats QuickSort when n <= 32."],
            ]),
            ("Minimal Memory Writes", [
                ["Pick ", ("Selection Sort", "blue"), "."],
                ["Why: Maximum ", ("n - 1 writes", "amber"), " total."],
                ["Protects slow Flash / EEPROM hardware."],
            ]),
            ("Huge Fixed-Width Keys", [
                ["Pick ", ("Radix Sort", "red"), "."],
                ["Why: ", ("O(n·k) linear time", "green"), " for 32-bit IDs or phone numbers."],
                ["Beats O(n log n) comparisons!"],
            ]),
        ],
        notes="Tie every algorithm in Module 3 back to concrete hardware and data engineering decisions.",
        mark="SEC6",
    )

    # S22: Master Comparison Table
    d.add_table_slide(
        "Complete Sorting Algorithms Complexity Table",
        "MASTER COMPARISON",
        [
            ["Sort Algorithm", "Best Case", "Average Case", "Worst Case", "Extra Space", "Stable?"],
            ["Bubble Sort (Flagged)", "O(n)", "O(n²)", "O(n²)", "O(1) In-Place", "Yes"],
            ["Selection Sort", "O(n²)", "O(n²)", "O(n²)", "O(1) In-Place", "No"],
            ["Insertion Sort", "O(n)", "O(n²)", "O(n²)", "O(1) In-Place", "Yes"],
            ["Radix Sort (base b, d digits)", "O(d(n+b))", "O(d(n+b))", "O(d(n+b))", "O(n + b)", "Yes (Counting)"],
        ],
        [3.10, 1.75, 1.85, 1.85, 2.00, 1.68],
        [
            ("Exam Check: ", "red"), "Only ", ("Selection Sort", "red"), " is Unstable among standard quadratic sorts, and only ",
            ("Bubble (flagged) & Insertion", "green"), " achieve ", ("O(n)", "teal"), " on already-sorted input!",
        ],
        notes="Pause on this table — it is one of the highest-yield exam tables in all of Data Structures.",
    )

    # S23: Dry-Run Exam Strategy & Bug Traps
    d.add_split(
        "Exam Dry-Run Rules & Common Implementation Traps",
        "EXAM STRATEGY",
        "How to Trace Sorts Without Silly Errors",
        [
            ["Underline the sorted boundary ( | ) after every pass."],
            [("Bubble:", "blue"), " Largest element reaches right end each pass."],
            [("Selection:", "green"), " Smallest element locks at left end via 1 swap."],
            [("Insertion:", "amber"), " Prefix 0..i grows sorted left-to-right by shifting."],
            [("Radix:", "teal"), " Preserve left-to-right relative tie order each pass!"],
        ],
        "Top Implementation Mistakes to Avoid",
        [
            ["Using Binary Search on an ", ("unsorted array", "red"), " or ", ("Linked List", "red"), "."],
            ["Writing (low + high) / 2 instead of low + (high - low) / 2."],
            ["Bubble inner loop scanning up to n - 1 instead of n - 1 - p."],
            ["Radix inner output loop going 0 -> n-1 (destroys ", ("stability", "red"), "!)."],
        ],
        notes="Share these exam dry-run checklist rules with students.",
    )

    # S24: Summary
    d.add_split(
        "Module 3 Complete Summary",
        "SUMMARY",
        "Core Searching & Sorting Takeaways",
        [
            ["Linear Search works anywhere (O(n)); Binary Search halves sorted RAM (O(log n))."],
            ["Bubble (swapped flag) and Insertion adapt to ", ("O(n)", "green"), " on sorted data."],
            ["Selection guarantees minimal ", ("O(n) swaps", "teal"), " at the cost of instability."],
            ["Radix Sort skips comparisons to achieve ", ("O(n·k)", "red"), " via stable digit buckets."],
        ],
        "Bridge to Module 4: Stacks & Queues",
        [
            ["Notice Recursive Binary Search pushed frames onto an implicit Stack!"],
            ["Module 4 unlocks ", ("explicit Stacks, Infix/Postfix math, Hanoi & Circular Queues", "blue"), "."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Connect Recursive Binary Search to the explicit Call Stack covered in Module 4.",
    )

    # S25: Viva Q&A
    d.add_quad_slide(
        "Module 3 Exam & Viva Practice Questions",
        "SELF CHECK",
        [
            ("Q1. Why Binary Search Fails on Linked Lists?", [
                ["Jumping to mid needs O(1) address math (B + mid*w)."],
                [("Ans:", "red"), " Linked list midpoint scan costs O(n), killing O(log n)!"],
            ]),
            ("Q2. Prove Selection Sort Unstable", [
                ["Trace [5a, 5b, 1] -> swaps 5a with 1."],
                [("Ans:", "teal"), " Result [1, 5b, 5a] flipped relative order!"],
            ]),
            ("Q3. When Is Bubble Better Than Selection?", [
                ["Input is already sorted (1, 2, 3, 4, 5)."],
                [("Ans:", "green"), " Flagged Bubble finishes in O(n) vs Selection O(n²). "],
            ]),
            ("Q4. Why Reverse Loop in Radix Counting Sort?", [
                ["for(int i = n-1; i >= 0; i--) places duplicate digits cleanly."],
                [("Ans:", "blue"), " Preserves relative order of earlier digit passes (Stability)!"],
            ]),
        ],
        notes="Discuss each viva question quickly; complete traces appear in Module 3 Notes PDF.",
    )

    # S26: Thank You
    d.add_thank_you("Module 3", "Next: Module 4 — Stacks, Expressions, Recursion & Queues", "Conclude Module 3.")
    d.save()

    build_ds_notes_pdf({
        "mod_num": "Module 3",
        "title": "Searching & Sorting Algorithms (Linear, Binary, Quadratic & Radix)",
        "subtitle": "Syllabus Topic: Linear/Binary Search, Bubble, Selection, Insertion & Non-Comparison Radix Sort",
        "weightage": "04 Hrs | 10% Weightage",
        "sections": [
            {
                "badge": "3.1 Searching",
                "title": "Linear Search vs Divide-and-Conquer Binary Search",
                "bullets": [
                    "<span class='kb'>Linear Search:</span> Scans <code>0..n-1</code> sequentially. Works on unsorted arrays & linked lists. Time: Best <span class='kg'>O(1)</span>, Worst <span class='kw'>O(n)</span>. Sentinel variant puts key at <code>a[n-1]</code> to halve loop checks.",
                    "<span class='kb'>Binary Search:</span> Halves sorted array space per step using <code>mid = low + (high - low) / 2</code> (avoids 32-bit integer overflow!). Time: <span class='kg'>O(log n)</span>; Space: <code>O(1)</code> iterative / <code>O(log n)</code> recursive.",
                ],
                "diagram": svgs["m3_search_flow"],
                "analogy": "Linear Search = reading an unindexed textbook page by page; Binary Search = flipping straight to the middle of an alphabetically ordered dictionary.",
            },
            {
                "badge": "3.2 Quadratic Sorts",
                "title": "Bubble Sort, Selection Sort & Insertion Sort",
                "bullets": [
                    "<span class='kb'>Bubble Sort (Flagged):</span> Swaps adjacent out-of-order pairs so max bubbles right. Using <code>swapped</code> flag yields <span class='kg'>O(n)</span> best case; <span class='kg'>Stable</span>.",
                    "<span class='kb'>Selection Sort:</span> Finds minimum in unsorted tail and performs 1 swap per pass (max <span class='kg'>n-1 swaps</span>). Always Θ(n^2) and <span class='kw'>Unstable</span> (e.g., [4a, 4b, 2]).",
                    "<span class='kg'>Insertion Sort:</span> Shifts sorted left items right to drop each new key into position. <span class='kg'>Adaptive O(n)</span>, Stable, fastest for small (n <= 32) / nearly sorted data (used in Timsort).",
                ],
                "diagram": svgs["m3_sort_visual"],
            },
            {
                "badge": "3.3 Radix Sort",
                "title": "Breaking Ω(n log n) with LSD Radix Sort & Counting Sort",
                "bullets": [
                    "Comparison sorts face a mathematical lower bound of <span class='kw'>Omega(n log n)</span>.",
                    "<span class='kb'>LSD Radix Sort:</span> Sorts integers digit by digit (1s -> 10s -> 100s) using <span class='kg'>Stable Counting Sort</span> (reverse output loop preserves prior passes!). Time: <span class='kg'>O(d * (n + b))</span>.",
                ],
                "diagram": svgs["m3_radix"],
                "code": {
                    "title": "counting_and_insertion_core.c",
                    "body": 'for(int i=n-1; i>=0; i--) out[--cnt[(a[i]/exp)%10]] = a[i]; // Radix stable\nwhile(j>=0 && a[j] > key) { a[j+1] = a[j]; j--; } a[j+1]=key; // Insertion',
                    "output": "Radix [170,45,75,90,802,24,2,66] -> [2,24,45,66,75,90,170,802]",
                },
                "table": {
                    "headers": ["Algorithm", "Best", "Avg", "Worst", "Space", "Stable?", "Adaptive?"],
                    "rows": [
                        ["Linear Search", "O(1)", "O(n)", "O(n)", "O(1)", "N/A", "No"],
                        ["Binary Search", "O(1)", "O(log n)", "O(log n)", "O(1) iter", "N/A", "No"],
                        ["Bubble (Flagged)", "O(n)", "O(n^2)", "O(n^2)", "O(1)", "Yes", "Yes"],
                        ["Selection Sort", "O(n^2)", "O(n^2)", "O(n^2)", "O(1)", "No", "No"],
                        ["Insertion Sort", "O(n)", "O(n^2)", "O(n^2)", "O(1)", "Yes", "Yes"],
                        ["Radix Sort", "O(d(n+b))", "O(d(n+b))", "O(d(n+b))", "O(n+b)", "Yes", "No"],
                    ],
                },
            },
        ],
        "quiz": [
            ("Why can't Binary Search achieve O(log n) on a Singly Linked List?", "Finding the middle node requires O(n) pointer traversal, destroying O(log n) efficiency."),
            ("Why is mid = low + (high - low) / 2 safer than (low + high) / 2?", "When low and high are large integers, low + high can overflow signed 32-bit INT_MAX."),
            ("Prove Selection Sort is unstable with an example.", "On [5a, 5b, 1], Pass 1 swaps 5a with 1 -> [1, 5b, 5a], reversing the equal keys."),
            ("Why must Radix Sort's inner digit sort be stable?", "Otherwise an outer tens/hundreds pass scrambles the previously sorted units digits."),
            ("Which quadratic sort performs best on an almost-sorted stream of 500 records?", "Insertion Sort (or Flagged Bubble Sort), running in O(n) linear time."),
            ("How many passes does LSD Radix Sort take for array max element = 9054?", "4 passes (1s, 10s, 100s, 1000s), equal to the number of decimal digits d = 4."),
        ],
    }, out_pdf, TEMP_DIR)


if __name__ == "__main__":
    all_svgs = build_all_svgs()
    build_mod1(all_svgs)
    build_mod2(all_svgs)
    build_mod3(all_svgs)
    print("Modules 1-3 Lectures & Notes built cleanly!")
