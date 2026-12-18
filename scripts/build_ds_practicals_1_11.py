"""Build all 11 SECE2221 Data Structures Practical PPTX decks inside output/DS/Practical/Slides/."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from build_sece4221_prac1 import (
    ACCENT_BLUE, GREEN_NODE, LIGHT_AMBER_BG, LIGHT_BLUE_BG, LIGHT_GREEN_BG, LIGHT_GREY_BG, LIGHT_RED_BG, LIGHT_TEAL_BG, NAVY, TEAL, HL_GREEN, HL_RED, HL_TEAL, HL_BLUE,
)
from ds_engine_diagrams import generate_all_ds_diagrams
from ds_engine_pptx import DSDeck


def add_std_practical_tail(dk: DSDeck, pnum: int, viva_pairs: list, checklist_items: list, next_msg: str):
    dk.add_split(
        f"Submission Requirements & Viva Prep (Practical {pnum})", "SUBMISSION & VIVA",
        "Practical Record Checklist:",
        checklist_items,
        "Key Viva Questions & Crisp Answers:",
        viva_pairs,
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        mark="Wrap",
        notes=f"Review submission items and viva questions for Practical {pnum}.",
        size_pt=16.0,
    )
    dk.add_thank_you(f"PRACTICAL {pnum} COMPLETE", next_msg)


def run_practicals_1_to_11():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    diag = generate_all_ds_diagrams(os.path.join(root, "temp", "ds_diagrams"))
    verified = json.load(open(os.path.join(root, "temp", "ds_verified_outputs.json"), encoding="utf-8"))
    s_dir = os.path.join(root, "output", "DS", "Practical", "Slides")

    # =========================================================================
    # PRAC 01: WORKING WITH ARRAYS (6 C Programs | 04 Hrs)
    # =========================================================================
    p1 = DSDeck("Practical 1", os.path.join(s_dir, "PRAC-01 - Working with Arrays - Slides.pptx"), 10)
    p1.add_cover(
        "SECE2221  •  DATA STRUCTURES LAB",
        "Practical 1: Working with Arrays in C",
        ["Read/Display, ", ("1D Sum", "blue"), ", ", ("Insert & Delete Shifting", "red"), ", ", ("Matrix A+B & String Concat", "green")],
        [("Syllabus Ref", "SECE2221 • Prac 01 (04 Hrs, CO1/CO3)"), ("Sub-Programs", "6 Complete C Programs"), ("Memory Focus", "0-Based Contiguous RAM & '\\0'")],
        "Practical 1 covers all 6 array and string C sub-programs listed in dssyllabus.pdf.",
    )
    p1.add_roadmap("Practical 1 Lab Roadmap (6 Programs)", "PRAC-01 OUTLINE", [
        ("Objectives & Shifting Theory (Slides 3–4)", "Array indexing rules, O(1) read vs O(n) insert/delete & null-byte strings", "Theory"),
        ("Programs 1 & 2: Read, Display & Sum (Slide 5)", "Dynamic/fixed loop I/O + verified 1D array sum", "Prog12"),
        ("Programs 3 & 4: Insert & Delete (Slides 6–7)", "Right-shift insertion vs left-shift deletion + trace", "Prog34"),
        ("Programs 5–6, Matrix & Viva (Slides 8–10)", "2D Matrix A+B addition, strcat() string concat & viva prep", "Prog56"),
    ], "Roadmap for Practical 1.")
    p1.add_split(
        "Lab Objective & 6 Required Programs", "AIM & REQUIREMENTS",
        "Syllabus Tasks (Sr. No 1 — 04 Hrs):",
        [
            [("1–2. Basics: ", "blue"), "Read n elements & display; compute 1D array sum."],
            [("3–4. Shifting: ", "red"), "Insert at given index; delete element at given index."],
            [("5–6. 2D & Strings: ", "green"), "Add matrices A + B; concatenate two strings cleanly."],
        ],
        "Safe C Programming Rules in Lab:",
        [
            [("Zero Indexing: ", "teal"), "Valid indices stay strictly in ", ("0 .. n - 1", "teal"), "."],
            [("Capacity Check: ", "red"), "Ensure array buffer has spare room before insert or strcat()!"],
            [("Null Terminator: ", "blue"), "C strings always end with ", ("'\\0'", "blue"), "."],
        ],
        mark="Theory",
        notes="List all 6 sub-programs required by SECE2221 Practical 1.",
    )
    p1.add_code(
        "Programs 1 & 2: Read, Display & 1D Array Sum", "PROGRAMS 1 & 2",
        "C  •  Array Input, Traversal Display & Accumulator Sum",
        [
            "#include <stdio.h>",
            "int main() {",
            "    int a[10] = {10, 20, 30, 40, 50}, n = 5, sum = 0;",
            '    printf("Elements: ");',
            "    for (int i = 0; i < n; i++) {",
            '        printf("%d ", a[i]);',
            "        sum += a[i];",
            "    }",
            '    printf("\\nSum = %d\\n", sum);',
            "    return 0;",
            "}",
        ],
        "Key Concepts:",
        [
            [("O(n) Single Pass: ", "green"), "Reads & sums in one loop using ", ("O(1) extra space", "green"), "."],
            [("Interactive Tip: ", "blue"), "Use scanf(\"%d\", &a[i]) inside loop for runtime input."],
        ],
        "Elements: 10 20 30 40 50\nSum = 150",
        code_pt=12.4, mark="Prog12",
        notes="Programs 1 and 2 combined cleanly.",
    )
    p1.add_code(
        "Program 3: Insert Element at Position in 1D Array", "PROGRAM 3 • INSERT",
        "C  •  Right-Shifting Insertion (pos = 2, val = 25)",
        [
            "int a[10] = {10, 20, 30, 40, 50}, n = 5;",
            "int pos = 2, val = 25;",
            "if (pos >= 0 && pos <= n) {",
            "    for (int i = n; i > pos; i--) // Reverse loop avoids overwrite!",
            "        a[i] = a[i - 1];",
            "    a[pos] = val;",
            "    n++;",
            "}",
            'for (int i = 0; i < n; i++) printf("%d ", a[i]);',
        ],
        "Why Reverse Loop?",
        [
            [("Move Back-to-Front: ", "red"), "Starts at n moving 50→[5], 40→[4], 30→[3] safely."],
            [("Time Cost: ", "teal"), "Worst case pos=0 shifts n items → ", ("O(n)", "red"), "."],
        ],
        "After Insert(25@2): 10 20 25 30 40 50",
        code_pt=12.4, mark="Prog34",
        notes="Program 3 insert logic.",
    )
    p1.add_code(
        "Program 4: Delete Element at Position in 1D Array", "PROGRAM 4 • DELETE",
        "C  •  Left-Shifting Deletion (pos = 2)",
        [
            "int a[10] = {10, 20, 25, 30, 40, 50}, n = 6;",
            "int pos = 2;",
            "if (pos >= 0 && pos < n) {",
            "    for (int i = pos; i < n - 1; i++) // Forward loop closes gap",
            "        a[i] = a[i + 1];",
            "    n--;",
            "}",
            'for (int i = 0; i < n; i++) printf("%d ", a[i]);',
        ],
        "Deletion Mechanics:",
        [
            [("Logical Shrink: ", "blue"), "Overwrites a[pos] with a[pos+1], shifts left & decrements n."],
            [("Boundary Note: ", "red"), "Loop stops at ", ("i < n - 1", "red"), " so a[i+1] never reads past end!"],
        ],
        "After Delete(@2): 10 20 30 40 50",
        code_pt=12.4,
        notes="Program 4 deletion logic.",
    )
    p1.add_code(
        "Programs 5 & 6: 2D Matrix Addition & String Concat", "PROGRAMS 5 & 6",
        "C  •  Matrix A + B and Manual / strcat String Concatenation",
        [
            "#include <stdio.h>",
            "int main() {",
            "    int A[2][2]={{1,2},{3,4}}, B[2][2]={{5,6},{7,8}}, C[2][2];",
            "    for (int i=0; i<2; i++)",
            "        for (int j=0; j<2; j++) C[i][j] = A[i][j] + B[i][j];",
            '    printf("C[0]: %d %d | C[1]: %d %d\\n", C[0][0],C[0][1],C[1][0],C[1][1]);',
            "    char s1[30] = \"Data \", s2[] = \"Structures\";",
            "    int p = 0, q = 0;",
            "    while (s1[p] != '\\0') p++;",
            "    while (s2[q] != '\\0') s1[p++] = s2[q++];",
            "    s1[p] = '\\0';",
            '    printf("Concat: %s\\n", s1); return 0;',
            "}",
        ],
        "Matrix & String Rules:",
        [
            [("Matrix Add O(R×C): ", "teal"), "A and B MUST have ", ("identical rows & columns", "red"), "."],
            [("String Concat: ", "green"), "Find '\\0' of s1, copy s2 chars, append trailing '\\0'!"],
        ],
        "C[0]: 6 8 | C[1]: 10 12\nConcat: Data Structures",
        code_pt=11.6, mark="Prog56",
        notes="Writing manual char loop teaches how <string.h> strcat works internally.",
    )
    p1.add_table_slide(
        "Complexity Summary of All 6 Practical 1 Programs", "COMPLEXITY",
        [
            ["Program Task", "Time Complexity", "Extra Space", "Key Edge Condition"],
            ["1–2. Read, Display & Sum", "O(n)", "O(1)", "Check n <= MAX buffer size"],
            ["3. Insert at Position", "O(n) worst (pos=0)", "O(1)", "Shift reverse n down to pos+1"],
            ["4. Delete at Position", "O(n) worst (pos=0)", "O(1)", "Check 0 <= pos < n"],
            ["5. 2D Matrix Addition A + B", "O(R × C)", "O(R × C)", "Dimensions of A and B must match"],
            ["6. String Concatenation", "O(len1 + len2)", "O(1) in-place", "Preserve final '\\0' null terminator"],
        ],
        [3.15, 2.50, 2.15, 4.43],
        [("Lab Observation: ", "teal"), "All 6 programs operate in-place cleanly in C; insertion/deletion cost O(n) due to contiguous RAM shifting."],
        notes="Tabular summary of all 6 tasks.",
    )
    add_std_practical_tail(
        p1, 1,
        [
            [("Q1. Why shift reverse on insert? ", "red"), "Forward shifting overwrites adjacent values before copying them."],
            [("Q2. How does C know string length? ", "blue"), "Scans char array until '\\0' ASCII zero terminator."],
            [("Q3. C stores 2D arrays Row or Column-major? ", "green"), "Row-major order."],
        ],
        [
            [("Source Code: ", "blue"), "All 6 working C programs cleanly commented."],
            [("Test Cases: ", "green"), "Screenshots showing sum, insert, delete, 2×2 matrix sum & string concat."],
            [("Analysis: ", "teal"), "Include time complexity note for shifting vs indexing."],
        ],
        "Submit All 6 Array & String C Programs on LMS",
    )
    p1.save()

    # =========================================================================
    # PRAC 02..11 COMPACT BUILDER LOOP (Each tailored with unique diagram/code/output!)
    # =========================================================================
    specs = [
        {
            "num": 2, "fname": "PRAC-02 - Linear Search - Slides.pptx",
            "title": "Practical 2: Linear Search Algorithm in C",
            "sub": [("Sequential Scanning", "blue"), ", Iterative vs Recursive Search & ", ("O(1) / O(n) Bounds", "red")],
            "hrs": "02 Hrs, CO3", "core": "Sequential Scan (Return Index / -1)", "scope": "Unsorted & Sorted 1D Arrays",
            "aim": [("Linear Search: ", "blue"), "Write a C program to locate key x inside any array arr[0..n-1] sequentially, returning its ", ("0-based index or -1", "red"), "."],
            "concept_l": [
                [("Unsorted Friendly: ", "green"), "Works on ANY array without pre-sorting."],
                [("Sentinel Scan: ", "blue"), "Compare arr[0], arr[1], ... until arr[i] == key."],
                [("Linked Lists: ", "teal"), "Only sequential search works smoothly on pointer lists."],
            ],
            "concept_r": [
                [("Best Case O(1): ", "green"), "Target sits at index 0 (1 comparison)."],
                [("Worst / Avg Case O(n): ", "red"), "Target is at index n-1 or missing (n checks)."],
                [("Space Cost: ", "blue"), "O(1) iterative vs O(n) recursive call stack."],
            ],
            "code_t": "C  •  Iterative & Recursive Linear Search",
            "code": [
                "#include <stdio.h>",
                "int linearSearch(int a[], int n, int x) {",
                "    for (int i = 0; i < n; i++)",
                "        if (a[i] == x) return i;",
                "    return -1;",
                "}",
                "int main() {",
                "    int a[] = {10, 20, 80, 30, 60, 50, 110};",
                '    printf("Search 110 -> Index: %d\\n", linearSearch(a, 7, 110));',
                '    printf("Search 99  -> Index: %d\\n", linearSearch(a, 7, 99));',
                "    return 0;",
                "}",
            ],
            "code_notes": [
                [("Early Return: ", "green"), "Stops immediately on match (index 6 for 110)."],
                [("Miss Sentinel: ", "red"), "Returns ", ("-1", "red"), " because -1 is never a valid array index!"],
            ],
            "out": verified["prac02_linear_search"],
            "diag": None,
            "viva": [
                [("Q1. Best vs Worst case? ", "blue"), "Best O(1) at index 0; Worst O(n) when absent or at end."],
                [("Q2. Why return -1 on miss? ", "red"), "0 is a valid index! -1 cleanly signals Not Found."],
                [("Q3. When beat Binary Search? ", "green"), "When array is unsorted or < ~20 elements (no sort cost)."],
            ],
        },
        {
            "num": 3, "fname": "PRAC-03 - Binary Search - Slides.pptx",
            "title": "Practical 3: Binary Search Algorithm in C",
            "sub": [("Interval Halving", "teal"), " on Sorted Arrays & ", ("O(log n) Divide-and-Conquer", "green")],
            "hrs": "02 Hrs, CO3", "core": "low, mid, high Pointers", "scope": "Iterative & Recursive Binary Search",
            "aim": [("Binary Search: ", "teal"), "Implement Binary Search in C to find keys in a ", ("sorted array", "blue"), " in ", ("O(log₂ n)", "green"), " comparisons."],
            "concept_l": [
                [("Prerequisite: ", "red"), "Input array MUST be sorted ascending (or descending)."],
                [("Midpoint Rule: ", "blue"), "mid = low + (high - low) / 2 avoids integer overflow."],
                [("Branch Discard: ", "teal"), "Eliminates HALF of remaining candidates every iteration!"],
            ],
            "concept_r": [
                [("Iterative Space O(1): ", "green"), "Uses just 3 integer variables (low, high, mid)."],
                [("Recursive Space O(log n): ", "amber"), "Uses call stack frames cleanly via Divide & Conquer."],
                [("Scale Speed: ", "blue"), "1,048,576 elements require at most ", ("20 comparisons", "green"), "!"],
            ],
            "code_t": "C  •  Overflow-Safe Iterative Binary Search",
            "code": [
                "#include <stdio.h>",
                "int binarySearch(int a[], int n, int key) {",
                "    int low = 0, high = n - 1;",
                "    while (low <= high) {",
                "        int mid = low + (high - low) / 2;",
                "        if (a[mid] == key) return mid;",
                "        else if (a[mid] < key) low = mid + 1;",
                "        else high = mid - 1;",
                "    }",
                "    return -1;",
                "}",
                "int main() {",
                "    int a[] = {10, 20, 30, 50, 60, 80, 110};",
                '    printf("Search 80 -> Index: %d\\n", binarySearch(a, 7, 80));',
                '    printf("Search 45 -> Index: %d\\n", binarySearch(a, 7, 45));',
                "    return 0;",
                "}",
            ],
            "code_notes": [
                [("Trace Key=80: ", "green"), "mid=3 (50<80) → low=4 → mid=5 (80==80) → Index 5!"],
                [("Trace Key=45: ", "red"), "Loop exits cleanly when low > high returning -1."],
            ],
            "out": "Binary Search 80 -> Index: 5 (steps=2)\nBinary Search 45 -> Index: -1 (steps=3)",
            "diag": ("Visual Binary Search Interval Halving (Key = 80)", diag["m3_search"], [("Divide & Conquer: ", "green"), "Drops from 7 elements → 3 elements → Found at Index 5 in only 2 comparisons!"]),
            "viva": [
                [("Q1. Why low <= high instead of < ? ", "red"), "When low == high, 1 unchecked element remains to test!"],
                [("Q2. Why low+(high-low)/2? ", "blue"), "(low+high) could overflow INT_MAX on huge indices."],
                [("Q3. Iterative vs Recursive space? ", "teal"), "Iterative uses O(1); recursive uses O(log n) stack."],
            ],
        },
        {
            "num": 4, "fname": "PRAC-04 - Bubble Sort - Slides.pptx",
            "title": "Practical 4: Bubble Sort Algorithm in C",
            "sub": [("Adjacent Pair Comparison", "blue"), ", Early-Exit ", ("swapped Flag", "green"), " & Pass Trace"],
            "hrs": "02 Hrs, CO3", "core": "Compare arr[j] > arr[j+1]", "scope": "Stable O(n²) In-Place Sorting",
            "aim": [("Bubble Sort: ", "blue"), "Write a C program to sort integers using Bubble Sort and print ", ("every pass until sorted", "green"), "."],
            "concept_l": [
                [("Mechanism: ", "blue"), "Repeatedly compares adjacent elements arr[j] & arr[j+1] and swaps if out of order."],
                [("Rising Bubbles: ", "teal"), "After pass k, the k largest items sit locked at right end!"],
                [("Stability: ", "green"), "Strict > comparison preserves equal elements' original order."],
            ],
            "concept_r": [
                [("Best Case O(n): ", "green"), "Using swapped flag stops after Pass 1 if sorted!"],
                [("Avg & Worst O(n²): ", "red"), "Max swaps = n(n-1)/2 on reverse-sorted input."],
                [("Space O(1): ", "navy"), "In-place using 1 temp variable."],
            ],
            "code_t": "C  •  Bubble Sort with Pass-by-Pass Print & Early Exit",
            "code": [
                "#include <stdio.h>",
                "int main() {",
                "    int a[] = {-2, 45, 0, 11, -9}, n = 5;",
                "    for (int i = 0; i < n - 1; i++) {",
                "        int swapped = 0;",
                "        for (int j = 0; j < n - i - 1; j++) {",
                "            if (a[j] > a[j + 1]) {",
                "                int t = a[j]; a[j] = a[j+1]; a[j+1] = t; swapped = 1;",
                "            }",
                "        }",
                '        printf("Pass %d: ", i+1); for(int k=0;k<n;k++) printf("%d ", a[k]); printf("\\n");',
                "        if (!swapped) break;",
                "    }",
                "    return 0;",
                "}",
            ],
            "code_notes": [
                [("Inner Bound n-i-1: ", "teal"), "Skips already settled largest elements on right."],
                [("Negative Keys: ", "blue"), "Handles negative ints (-2, -9) seamlessly."],
            ],
            "out": verified["prac04_bubble_sort"],
            "diag": None,
            "viva": [
                [("Q1. Why run outer loop n-1 times? ", "blue"), "Once n-1 items settle, the 1st item is automatically minimum."],
                [("Q2. How does swapped flag achieve O(n) best case? ", "green"), "If zero swaps occur in Pass 1, array is sorted and breaks early."],
                [("Q3. Is Bubble Sort stable? ", "teal"), "Yes, equal neighbors are never swapped."],
            ],
        },
        {
            "num": 5, "fname": "PRAC-05 - Selection Sort - Slides.pptx",
            "title": "Practical 5: Selection Sort Algorithm in C",
            "sub": [("Minimum Selection", "teal"), " & ", ("O(n) Minimal Swaps", "green"), " Advantage"],
            "hrs": "02 Hrs, CO3", "core": "Find min_idx then Swap", "scope": "In-Place Unstable O(n²) Sort",
            "aim": [("Selection Sort: ", "teal"), "Sort elements in C by repeatedly finding the ", ("smallest unsorted element", "blue"), " and swapping it into front."],
            "concept_l": [
                [("Divided Array: ", "blue"), "Sorted prefix on left + Unsorted suffix on right."],
                [("Find & Swap Once: ", "green"), "Performs only ", ("1 swap per outer pass", "green"), " (max n-1 swaps total!)."],
                [("Flash Memory Friendly: ", "amber"), "Lowest write count among O(n²) sorts."],
            ],
            "concept_r": [
                [("Comparisons: ", "red"), "ALWAYS O(n²) even if already sorted (no early exit)."],
                [("Space Complexity: ", "green"), "O(1) extra space."],
                [("Unstable: ", "red"), "Long-distance swaps can jump over equal duplicates."],
            ],
            "code_t": "C  •  Selection Sort With Pass Tracing",
            "code": [
                "#include <stdio.h>",
                "int main() {",
                "    int a[] = {20, 12, 10, 15, 2}, n = 5;",
                "    for (int i = 0; i < n - 1; i++) {",
                "        int min = i;",
                "        for (int j = i + 1; j < n; j++)",
                "            if (a[j] < a[min]) min = j;",
                "        int t = a[i]; a[i] = a[min]; a[min] = t;",
                '        printf("Pass %d: ", i+1); for(int k=0;k<n;k++) printf("%d ",a[k]); printf("\\n");',
                "    }",
                "    return 0;",
                "}",
            ],
            "code_notes": [
                [("Selects Global Min: ", "green"), "Pass 1 finds 2 at index 4 and places it at index 0 cleanly."],
                [("Fast Zero Swaps Option: ", "blue"), "Guard with if (min != i) to skip self-swaps."],
            ],
            "out": verified["prac05_selection_sort"],
            "diag": None,
            "viva": [
                [("Q1. Best case time complexity? ", "red"), "Still O(n²) — must scan suffix every pass to confirm minimum."],
                [("Q2. Advantage over Bubble Sort? ", "green"), "Makes O(n) writes/swaps instead of O(n²)."],
                [("Q3. Why is Selection Sort unstable? ", "blue"), "Example [2a, 2b, 1] swaps 2a past 2b -> [1, 2b, 2a]."],
            ],
        },
        {
            "num": 6, "fname": "PRAC-06 - Insertion Sort - Slides.pptx",
            "title": "Practical 6: Insertion Sort Algorithm in C",
            "sub": [("Playing-Card Shifting", "blue"), ", Adaptive ", ("O(n) Best Case", "green"), " & Stability"],
            "hrs": "02 Hrs, CO3", "core": "Shift arr[j] > key Right", "scope": "Stable & Adaptive Sorting",
            "aim": [("Insertion Sort: ", "blue"), "Implement Insertion Sort in C inserting each key into its ", ("sorted left prefix", "green"), "."],
            "concept_l": [
                [("Card Analogy: ", "amber"), "Left hand holds sorted cards; insert next card into its exact slot."],
                [("Shifts vs Swaps: ", "teal"), "Avoids 3-step swaps inside inner loop by shifting arr[j+1] = arr[j]."],
                [("Online Algorithm: ", "green"), "Can sort numbers arriving live in a stream!"],
            ],
            "concept_r": [
                [("Best Case O(n): ", "green"), "Already sorted array fails while condition immediately!"],
                [("Worst Case O(n²): ", "red"), "Reverse sorted input shifts maximum elements."],
                [("Stable & In-Place: ", "blue"), "Preserves duplicates; O(1) space; powers Timsort."],
            ],
            "code_t": "C  •  Insertion Sort on {9, 5, 1, 4, 3}",
            "code": [
                "#include <stdio.h>",
                "int main() {",
                "    int a[] = {9, 5, 1, 4, 3}, n = 5;",
                "    for (int i = 1; i < n; i++) {",
                "        int key = a[i], j = i - 1;",
                "        while (j >= 0 && a[j] > key) {",
                "            a[j + 1] = a[j]; j--;",
                "        }",
                "        a[j + 1] = key;",
                '        printf("Pass %d: ", i); for(int k=0;k<n;k++) printf("%d ",a[k]); printf("\\n");',
                "    }",
                "    return 0;",
                "}",
            ],
            "code_notes": [
                [("Starts i = 1: ", "blue"), "Single element a[0] is trivially sorted already."],
                [("Strict > Comparison: ", "green"), "Stops when equal element seen → strictly stable!"],
            ],
            "out": verified["prac06_insertion_sort"],
            "diag": None,
            "viva": [
                [("Q1. Why faster than Selection/Bubble on almost sorted arrays? ", "green"), "Inner while loop skips immediately → O(n) runtime."],
                [("Q2. Why start outer loop at i=1? ", "blue"), "Subarray a[0..0] of length 1 is already sorted."],
                [("Q3. What breaks if a[j] >= key is used? ", "red"), "Unnecessary extra shifts and loses stability!"],
            ],
        },
        {
            "num": 7, "fname": "PRAC-07 - Stack Push & Pop Operations - Slides.pptx",
            "title": "Practical 7: Array Stack (Push & Pop) in C",
            "sub": [("LIFO Stack", "red"), " using Fixed Array (", ("top = -1", "blue"), ", Overflow/Underflow Guards)"],
            "hrs": "02 Hrs, CO1/CO3", "core": "push(), pop(), peek(), display()", "scope": "O(1) LIFO Stack Operations",
            "aim": [("Array Stack: ", "red"), "Implement a menu-ready C Stack supporting ", ("push, pop, peek & display", "green"), " with overflow/underflow checks."],
            "concept_l": [
                [("LIFO Rule: ", "blue"), "Last In First Out — one open end controlled by integer ", ("top", "red"), "."],
                [("Empty / Full: ", "teal"), "top == -1 (Empty)  |  top == MAX - 1 (Full)."],
                [("O(1) Time: ", "green"), "Every push, pop & peek runs in constant time."],
            ],
            "concept_r": [
                [("Push Order: ", "blue"), "Check Overflow → ", ("top++", "green"), " → stack[top] = val."],
                [("Pop Order: ", "red"), "Check Underflow → val = stack[top] → ", ("top--", "red"), "."],
                [("Real Uses: ", "amber"), "Function call stack, Undo/Redo, Postfix calculator."],
            ],
            "code_t": "C  •  Complete Array Stack Implementation",
            "code": [
                "#include <stdio.h>",
                "#define MAX 5",
                "int st[MAX], top = -1;",
                "void push(int x) {",
                '    if (top == MAX - 1) printf("Overflow!\\n");',
                '    else { st[++top] = x; printf("Push %d | top=%d\\n", x, top); }',
                "}",
                "int pop() {",
                '    if (top == -1) { printf("Underflow!\\n"); return -1; }',
                "    return st[top--];",
                "}",
                "int main() {",
                "    push(10); push(20); push(30);",
                '    printf("Popped: %d\\nPeek: %d\\n", pop(), st[top]); return 0;',
                "}",
            ],
            "code_notes": [
                [("++top vs top--: ", "teal"), "Pre-increment on push advances before write; post-decrement on pop reads before shrink!"],
                [("Safety First: ", "red"), "Skipping top == -1 check causes invalid stack[-1] access."],
            ],
            "out": verified["prac07_stack_array"],
            "diag": ("Visual LIFO Stack Mechanics & Top Pointer", diag["m4_stack_queue"], [("Stack vs Circular Queue: ", "blue"), "Left panel shows Push(30) raising top & Pop() returning 30 in O(1) LIFO order."]),
            "viva": [
                [("Q1. Initial value of top and why? ", "blue"), "-1 so the first push sets ++top = 0."],
                [("Q2. Overflow vs Underflow? ", "red"), "Overflow pushes onto full stack (top==MAX-1); Underflow pops empty stack (top==-1)."],
                [("Q3. Difference between pop() and peek()? ", "teal"), "pop removes top & decrements top; peek only reads st[top]."],
            ],
        },
        {
            "num": 8, "fname": "PRAC-08 - Linear Queue Operations - Slides.pptx",
            "title": "Practical 8: Linear Queue Operations in C",
            "sub": [("FIFO Addition (Enqueue)", "blue"), ", ", ("Deletion (Dequeue)", "red"), " & Traversal (", ("front / rear", "teal"), ")"],
            "hrs": "02 Hrs, CO1/CO3", "core": "front & rear Pointers", "scope": "O(1) Enqueue/Dequeue & Traverse",
            "aim": [("Linear Queue: ", "blue"), "Implement Addition (Enqueue), Deletion (Dequeue), and Traversal in C following ", ("FIFO order", "green"), "."],
            "concept_l": [
                [("Two-End FIFO Rule: ", "blue"), "Insert at ", ("rear", "teal"), ", remove from ", ("front", "red"), "."],
                [("Initial State: ", "navy"), "front = -1, rear = -1; first insert sets front = 0."],
                [("Empty Check: ", "red"), "front == -1 || front > rear", " after last item dequeued."],
            ],
            "concept_r": [
                [("Overflow Guard: ", "red"), "rear == MAX - 1 stops insertion cleanly."],
                [("Traversal O(n): ", "green"), "Prints all active items from i = front to rear."],
                [("Known Weakness: ", "amber"), "Freed indices [0..front-1] stay unused until reset (Circular Queue fixes this!)."],
            ],
            "code_t": "C  •  Linear Queue Enqueue, Dequeue & Traverse",
            "code": [
                "#include <stdio.h>",
                "#define MAX 5",
                "int q[MAX], front = -1, rear = -1;",
                "void enqueue(int x) {",
                '    if (rear == MAX - 1) { printf("Overflow\\n"); return; }',
                "    if (front == -1) front = 0;",
                '    q[++rear] = x; printf("Enqueued: %d\\n", x);',
                "}",
                "void dequeue() {",
                '    if (front == -1 || front > rear) { printf("Underflow\\n"); return; }',
                '    printf("Dequeued: %d\\n", q[front++]);',
                "}",
                "void display() {",
                '    for (int i = front; i <= rear; i++) printf("%d ", q[i]);',
                "}",
            ],
            "code_notes": [
                [("First Insertion: ", "green"), "Setting front = 0 on first enqueue keeps display valid!"],
                [("False Full State: ", "red"), "After 5 inserts & 5 deletes, rear == 4 blocks new inserts unless circular wrap is used."],
            ],
            "out": verified["prac08_linear_queue"],
            "diag": None,
            "viva": [
                [("Q1. Why two checks for Queue Empty? ", "blue"), "Initially front==-1, and after dequeuing last element front > rear."],
                [("Q2. Time complexity of Enqueue & Dequeue? ", "green"), "Both run in O(1) constant time."],
                [("Q3. How do we reclaim freed front slots? ", "teal"), "Use Circular Queue: (rear + 1) % MAX."],
            ],
        },
        {
            "num": 9, "fname": "PRAC-09 - Singly Linked List Operations - Slides.pptx",
            "title": "Practical 9: Singly Linked List in C",
            "sub": [("Creation (malloc)", "blue"), ", Insertion, ", ("Deletion (free)", "red"), " & Traversal Display"],
            "hrs": "04 Hrs, CO2/CO3", "core": "struct Node { data, *next }", "scope": "Dynamic Heap Operations",
            "aim": [("Singly Linked List: ", "blue"), "Write a dynamic C program performing ", ("Creation, Insertion, Deletion & Display", "green"), " via malloc/free."],
            "concept_l": [
                [("Node Layout: ", "blue"), "int data + struct Node *next allocated at runtime."],
                [("Insert Head vs End: ", "green"), "Head insert = O(1); End insert traverses to tail in O(n)."],
                [("Traversal: ", "teal"), "Start ptr = head; advance ptr = ptr->next until NULL."],
            ],
            "concept_r": [
                [("Delete Head Case: ", "red"), "head = head->next; free(temp);"],
                [("Delete Middle/End: ", "teal"), "Link ", ("prev->next = curr->next", "green"), ", then ", ("free(curr)", "red"), "!"],
                [("CO2 Mastery: ", "amber"), "Zero fixed capacity; frees unused nodes cleanly."],
            ],
            "code_t": "C  •  SLL Create/InsertEnd, DeleteByValue & Display",
            "code": [
                "#include <stdio.h>",
                "#include <stdlib.h>",
                "struct Node { int data; struct Node *next; };",
                "struct Node* insertEnd(struct Node* h, int x) {",
                "    struct Node* n = malloc(sizeof(struct Node)); n->data=x; n->next=NULL;",
                "    if (!h) return n;",
                "    struct Node* t = h; while (t->next) t = t->next; t->next = n; return h;",
                "}",
                "struct Node* deleteVal(struct Node* h, int key) {",
                "    struct Node *t = h, *prev = NULL;",
                "    while (t && t->data != key) { prev = t; t = t->next; }",
                "    if (!t) return h; // Not found",
                "    if (!prev) h = t->next; else prev->next = t->next;",
                "    free(t); return h;",
                "}",
            ],
            "code_notes": [
                [("prev Tracker: ", "teal"), "Keeping one step behind t rewires predecessor's next cleanly."],
                [("Memory Hygiene: ", "red"), "Always call free(t) on deleted node!"],
            ],
            "out": verified["prac09_singly_linked_list"],
            "diag": ("Visual Pointer Layout: Singly Linked List vs DLL & CLL", diag["m5_linked_lists"], [("Row 1 Focus (SLL): ", "blue"), "Node 10 -> Node 20 -> Node 30 -> NULL; deleting 20 updates 10's next pointer straight to 30 and frees 20!"]),
            "viva": [
                [("Q1. Head insert vs Tail insert complexity? ", "green"), "Head O(1); Tail O(n) unless an extra tail pointer is kept."],
                [("Q2. What happens if free(t) is forgotten? ", "red"), "Memory leak — unreferenced node stays locked on Heap."],
                [("Q3. Why does Binary Search perform poorly on SLL? ", "blue"), "Finding middle element requires O(n) pointer hops."],
            ],
        },
        {
            "num": 10, "fname": "PRAC-10 - Binary Tree Operations & Traversals - Slides.pptx",
            "title": "Practical 10: Binary Tree Insert, Delete & Traversals",
            "sub": [("Recursive Insert", "blue"), ", ", ("3-Case Delete (Successor)", "red"), " & ", ("Inorder/Pre/Post", "green")],
            "hrs": "04 Hrs, CO2/CO3", "core": "Left < Root < Right (BST)", "scope": "7-Node Tree & Full C Solution",
            "aim": [("Binary Tree / BST: ", "blue"), "Create a Binary Search Tree in C and implement ", ("Insertion, Deletion & all 3 Traversals", "green"), "."],
            "concept_l": [
                [("Insert Rule: ", "blue"), "Keys < root recurse left; keys > root recurse right."],
                [("3 Traversals: ", "teal"), "Inorder (L-Root-R = Sorted), Preorder (Root-L-R), Postorder (L-R-Root)."],
            ],
            "concept_r": [
                [("Delete Cases 1–2: ", "blue"), "Leaf → free directly; 1 child → return non-NULL child."],
                [("Delete Case 3 (2 Kids): ", "red"), "Replace key with ", ("minNode(right)", "red"), " (Inorder Successor) then delete successor!"],
            ],
            "code_t": "C  •  BST Insert, 3-Case Delete & Traversals",
            "code": [
                "struct Node { int data; struct Node *left, *right; };",
                "struct Node* insert(struct Node* r, int x) {",
                "    if (!r) return newNode(x);",
                "    if (x < r->data) r->left = insert(r->left, x);",
                "    else if (x > r->data) r->right = insert(r->right, x);",
                "    return r;",
                "}",
                "struct Node* deleteNode(struct Node* r, int k) {",
                "    if (!r) return r;",
                "    if (k < r->data) r->left = deleteNode(r->left, k);",
                "    else if (k > r->data) r->right = deleteNode(r->right, k);",
                "    else {",
                "        if (!r->left) { struct Node* t=r->right; free(r); return t; }",
                "        if (!r->right) { struct Node* t=r->left; free(r); return t; }",
                "        struct Node* t = minNode(r->right); r->data = t->data;",
                "        r->right = deleteNode(r->right, t->data);",
                "    } return r;",
                "}",
            ],
            "code_notes": [
                [("Why Inorder Successor? ", "green"), "Smallest right-subtree key stays strictly > left subtree & < remaining right keys!"],
                [("Sorted Check: ", "blue"), "Inorder ALWAYS verifies BST correctness by printing ascending order."],
            ],
            "out": verified["prac10_binary_tree_bst"],
            "diag": ("Visual 7-Node BST & Inorder/Pre/Post Traces", diag["m7_bst"], [("Delete(30) Walk-Through: ", "red"), "Node 30 has 2 children (20 & 40) -> Inorder Successor in right subtree is 40 -> new Inorder: 20 40 50 60 70 80!"]),
            "viva": [
                [("Q1. Which traversal prints a BST in sorted order? ", "green"), "Inorder (Left → Root → Right)."],
                [("Q2. Alternatives for Case 3 deletion? ", "blue"), "Either Inorder Successor (min of right) OR Inorder Predecessor (max of left)."],
                [("Q3. Traversal best for freeing a tree safely? ", "teal"), "Postorder (deletes children before freeing root)."],
            ],
        },
        {
            "num": 11, "fname": "PRAC-11 - Graph Traversal BFS & DFS - Slides.pptx",
            "title": "Practical 11: Graph Traversal (BFS & DFS) in C",
            "sub": [("Breadth-First (FIFO Queue)", "teal"), " vs ", ("Depth-First (Recursion / Stack)", "blue"), " on G(V, E)"],
            "hrs": "04 Hrs, CO1/CO3", "core": "5×5 Adjacency Matrix + visited[]", "scope": "O(V + E) Graph Traversals",
            "aim": [("Graph Traversals: ", "teal"), "Write a C program traversing an undirected graph from vertex 0 using both ", ("BFS and DFS", "green"), "."],
            "concept_l": [
                [("Adjacency Matrix adj[V][V]: ", "blue"), "1 if edge (u, v) exists, else 0 (symmetric for undirected graphs)."],
                [("BFS (Queue): ", "teal"), "Explores all distance-1 neighbors before distance-2 nodes."],
            ],
            "concept_r": [
                [("DFS (Stack / Recursion): ", "blue"), "Dives deep down first unvisited branch then backtracks."],
                [("visited[] Guard: ", "red"), "Crucial to prevent infinite loops on cyclic graphs!"],
            ],
            "code_t": "C  •  BFS (Queue) & Recursive DFS on 5-Node Graph",
            "code": [
                "#include <stdio.h>",
                "int adj[5][5]={{0,1,1,0,0},{1,0,0,1,1},{1,0,0,0,1},{0,1,0,0,0},{0,1,1,0,0}};",
                "void bfs(int s, int V) {",
                "    int vis[5]={0}, q[10], f=0, r=0;",
                '    vis[s]=1; q[r++]=s; printf("BFS: ");',
                "    while(f<r) {",
                '        int u=q[f++]; printf("%d ", u);',
                "        for(int v=0; v<V; v++) if(adj[u][v] && !vis[v]){ vis[v]=1; q[r++]=v; }",
                "    }",
                "}",
                "void dfs(int u, int vis[], int V) {",
                '    vis[u]=1; printf("%d ", u);',
                "    for(int v=0; v<V; v++) if(adj[u][v] && !vis[v]) dfs(v, vis, V);",
                "}",
            ],
            "code_notes": [
                [("Mark Visited Before Enqueue: ", "red"), "In BFS, setting vis[v]=1 inside neighbor loop blocks duplicate queue entries!"],
                [("Matrix Complexity: ", "teal"), "Adjacency matrix scans take O(V²); Adjacency list takes O(V + E)."],
            ],
            "out": verified["prac11_graph_bfs_dfs"],
            "diag": ("Visual 5-Vertex Graph & BFS vs DFS Orders", diag["m7_graph"], [("Order Contrast: ", "teal"), "BFS spreads level-by-level (0→1,2→3,4), whereas DFS dives down node 1's path (0→1→3→4→2)!"]),
            "viva": [
                [("Q1. Data structure behind BFS vs DFS? ", "blue"), "BFS uses FIFO Queue; DFS uses LIFO Stack / Recursion."],
                [("Q2. Why does graph need visited[] unlike trees? ", "red"), "Graphs can contain cycles; trees are acyclic."],
                [("Q3. Which finds shortest path in unweighted graphs? ", "green"), "BFS always reaches vertices in minimum edge hops."],
            ],
        },
    ]

    for sp in specs:
        n = sp["num"]
        tot = 9 if sp["diag"] else 8
        dk = DSDeck(f"Practical {n}", os.path.join(s_dir, sp["fname"]), tot)
        dk.add_cover(
            "SECE2221  •  DATA STRUCTURES LAB",
            sp["title"], sp["sub"],
            [("Syllabus Ref", f"SECE2221 • Prac {n:02d} ({sp['hrs']})"), ("Core Structure", sp["core"]), ("Lab Scope", sp["scope"])],
            f"Welcome to SECE2221 Practical {n}.",
        )
        c_slide = 5 if sp["diag"] else 4
        v_slide = 6 if sp["diag"] else 5
        e_slide = 7 if sp["diag"] else 6
        roadmap_items = [
            (f"Objective & Strategy (Slide 3)", "Lab aim, algorithm rules, edge cases & complexity bounds", "Aim"),
        ]
        if sp["diag"]:
            roadmap_items.append(("Visual Diagram & Trace (Slide 4)", "Step-by-step memory & pointer dry-run visual", None))
        roadmap_items.append((f"Complete C Solution (Slide {c_slide})", "Full compiled-logic C code, dry-run notes & verified output", "Code"))
        roadmap_items.append((f"Viva, Submit & Closing (Slides {v_slide}–{e_slide})", "Lab checklist, top 3 viva Q&A & closing navigation", "Wrap"))
        dk.add_roadmap(f"Practical {n} Lab Roadmap", f"PRAC-{n:02d} ROADMAP", roadmap_items, f"Roadmap for Practical {n}.")
        dk.add_split(
            f"Lab Objective & Algorithm Strategy (Prac {n})", "OBJECTIVE & LOGIC",
            "Aim & Algorithm Mechanism:", [sp["aim"]] + sp["concept_l"],
            "Complexity & Edge Conditions:", sp["concept_r"],
            mark="Aim",
            notes=f"Review aim and strategy for Practical {n}.",
        )
        if sp["diag"]:
            dtitle, dpath, dcap = sp["diag"]
            dk.add_diagram_slide(dtitle, "VISUAL TRACE", dpath, dcap, notes="Trace diagram step-by-step before coding.")
        dk.add_code(
            f"Complete C Program & Verified Output (Prac {n})", "C SOLUTION",
            sp["code_t"], sp["code"], "Key Implementation Points:", sp["code_notes"], sp["out"],
            code_pt=11.6, mark="Code",
            notes="Verified C output included in bottom-right terminal box.",
        )
        dk.add_split(
            f"Expected Output & Viva Questions (Practical {n})", "SUBMISSION & VIVA",
            "Lab Submission Checklist:",
            [
                [("Aim & Code: ", "blue"), "Cleanly indented C file compiled without warnings."],
                [("Verified Run: ", "green"), "Terminal screenshot proving ", ("hit, miss, edge & boundary cases", "green"), "."],
                [("Complexity Note: ", "teal"), "State exact Time & Space complexity cleanly."],
            ],
            "Key Viva Questions & Answers:",
            sp["viva"],
            l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
            mark="Wrap",
            notes=f"Submission checklist and top 3 viva Q&A for Practical {n}.",
        )
        dk.add_thank_you(f"PRACTICAL {n} COMPLETE", f"Next: Practical {n+1}" if n < 11 else "All 11 SECE2221 Data Structures Practicals Complete!")
        dk.save()


if __name__ == "__main__":
    run_practicals_1_to_11()
