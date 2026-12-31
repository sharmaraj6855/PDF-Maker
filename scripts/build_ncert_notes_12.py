"""
Build: f:\\PDF Maker\\BPSC TRE 4.0\\NCERT\\NCERT_12th.pdf
Complete NCERT Class 12 Computer Science Notes (lecs101-lecs113, BSEB aligned).
Simple English, highlighted key terms (.kw), daily-life examples (.ex-box),
MIMP / IMP markings, SVG diagrams, clickable Page-1 TOC, Cambria typography,
and Rajkumar Sharma footer.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncert_pdf_engine import codeblk, kw, pb, render_notes_pdf
from ncert_svgs import (
    svg_12_exception_flow,
    svg_12_stack_queue,
    svg_12_topologies,
)


def build_class12_notes() -> None:
    chapters = [
        # ---------------- CH 01 ----------------
        {
            "cid": 1,
            "title": "Exception Handling in Python",
            "ncert_code": "NCERT XII Ch 1 (lecs101)",
            "subtitle": "Syntax vs Runtime Errors, Built-in Exceptions, try-except-else-finally, raise & assert",
            "summary_topics": "Syntax vs Exception, Built-in Table, raise/assert, try-except-else-finally",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "1.1 Syntax Errors vs Exceptions & Built-in Exceptions Table",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>An {kw('Exception')} is a runtime Python object representing an unexpected error that disrupts normal program execution, even when syntax is completely valid.</div>"
                        "<table>"
                        "<tr><th>Built-in Exception</th><th>When Python Raises It (Exact NCERT Cause)</th><th>Example Trigger</th></tr>"
                        "<tr><td><code>SyntaxError</code></td><td>Code violates Python grammar rules (caught before execution)</td><td>Missing <code>:</code> or unmatched bracket</td></tr>"
                        "<tr><td><code>ValueError</code></td><td>Right data type, inappropriate value passed</td><td><code>int('abc')</code></td></tr>"
                        "<tr><td><code>TypeError</code></td><td>Operation applied to incompatible data types</td><td><code>'5' + 2</code> or <code>s[0] = 'a'</code></td></tr>"
                        "<tr><td><code>ZeroDivisionError</code></td><td>Denominator becomes zero in <code>/</code>, <code>//</code>, or <code>%</code></td><td><code>10 / 0</code></td></tr>"
                        "<tr><td><code>IndexError / KeyError</code></td><td>Sequence index out of range / Missing dictionary key</td><td><code>[1,2][5]</code> / <code>{{}}['x']</code></td></tr>"
                        "<tr><td><code>NameError / IOError</code></td><td>Undefined variable name / File missing or cannot open</td><td><code>print(undeclared)</code> / <code>open('no.txt')</code></td></tr>"
                        "<tr><td><code>EOFError / OverflowError</code></td><td><code>input()</code> or <code>pickle.load()</code> hits end-of-file / Calc too large</td><td>End of binary file during loop read</td></tr>"
                        "</table>"
                    ),
                },
                {
                    "name": "1.2 Raising & Handling Exceptions (try-except-else-finally)",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('raise')} &amp; {kw('assert')}:</b> `raise ValueError('msg')` manually throws an exception; `assert cond, 'msg'` raises `AssertionError` if `cond` is `False` (used during testing!).</li>"
                        f"<li><b>{kw('try ... except')}:</b> Risky statements go inside `try`; matching error handler runs inside `except`. A generic `except:` (without name) must be placed LAST.</li>"
                        f"<li><b>{kw('else')} Clause:</b> Runs ONLY if ZERO exceptions occurred inside `try`.</li>"
                        f"<li><b>{kw('finally')} Clause:</b> <b>ALWAYS executes</b> whether an exception happened or not (even if unhandled!) — ideal for closing files/DB connections cleanly.</li>"
                        "</ul>"
                        + codeblk("try:\n    n = int(input('Divisor: '))\n    ans = 100 / n\nexcept ZeroDivisionError:\n    print('Cannot divide by zero!')\nelse:\n    print('Result =', ans)\nfinally:\n    print('Cleanup done always!')", "Result = 20.0 / Cleanup done always!")
                        + "<div class='ex-box'><b>Daily-Life Example:</b> While withdrawing cash at an ATM (`try`), if balance is low you see a polite alert (`except`), if valid you get cash (`else`), and the ATM <b>always</b> ejects your card safely at the end (`finally`).</div>"
                    ),
                    "svg": svg_12_exception_flow(),
                },
            ],
        },
        # ---------------- CH 02 ----------------
        {
            "cid": 2,
            "title": "File Handling in Python",
            "ncert_code": "NCERT XII Ch 2 (lecs102)",
            "subtitle": "Text vs Binary Files, Access Modes, read/readline/readlines, seek/tell, pickle & csv",
            "summary_topics": "Text vs Binary, File Modes, with open(), seek()/tell(), pickle dump/load, csv",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "2.1 Text Files vs Binary Files & Access Modes",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Text File')} (`.txt`, `.py`, `.csv`):</b> Stores human-readable ASCII/Unicode characters; lines end with {kw('EOL')} (`\\n`).</li>"
                        f"<li><b>{kw('Binary File')} (`.dat`, `.bin`, images):</b> Stores raw bytes (`0s and 1s`) matching exact memory layout; faster, compact, NO character translation or EOL markers.</li>"
                        "</ul>"
                        "<table>"
                        "<tr><th>Mode</th><th>Meaning</th><th>File Missing?</th><th>Pointer Start &amp; Existing Data</th></tr>"
                        "<tr><td><code>r</code> / <code>rb</code></td><td>Read-only (Default text)</td><td><code>FileNotFoundError</code></td><td>Offset 0; preserves data</td></tr>"
                        "<tr><td><code>w</code> / <code>wb</code></td><td>Write-only</td><td>Creates new file</td><td>Offset 0; <b>Truncates (erases!) old data</b></td></tr>"
                        "<tr><td><code>a</code> / <code>ab</code></td><td>Append-only</td><td>Creates new file</td><td><b>End of file</b>; preserves old data</td></tr>"
                        "<tr><td><code>r+</code> / <code>w+</code></td><td>Read+Write / Write+Read</td><td><code>r+</code> fails; <code>w+</code> creates</td><td><code>r+</code> keeps data; <code>w+</code> erases old data!</td></tr>"
                        "</table>"
                    ),
                },
                {
                    "name": "2.2 Reading, Writing, with Statement & seek()/tell()",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>`with open('f.txt','r') as f:`</b> Automatically calls `f.close()` even if a runtime crash occurs!</li>"
                        f"<li><b>3 Read Methods:</b> `read(n)` returns <b>string</b> (`n` chars or whole file); `readline()` returns <b>one line string</b>; `readlines()` returns <b>list of all lines</b>.</li>"
                        f"<li><b>`{kw('tell()')}`:</b> Returns current byte offset (integer) of file pointer from start.</li>"
                        f"<li><b>`{kw('seek(offset, ref_point)')}`:</b> Moves pointer! `ref_point` values: `0` = Beginning (default), `1` = Current position, `2` = End of file (Note: `1` and `2` only work in binary `'b'` mode in Python 3!).</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "2.3 Binary Serialization (pickle) & CSV Files",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Pickling (Serialization)')}:</b> Converts Python objects (`list`, `dict`, etc.) into a byte stream to save in `.dat` binary files using `pickle.dump(obj, file)`.</li>"
                        f"<li><b>{kw('Unpickling (Deserialization)')}:</b> Reads Python object back using `pickle.load(file)` inside a `while True:` / `try ... except EOFError:` loop!</li>"
                        f"<li><b>{kw('CSV Module')}:</b> Use `open('data.csv', 'w', newline='')` (prevents blank extra rows on Windows!), `csv.writer(f).writerow(L)`, and `csv.reader(f)` to read rows as lists.</li>"
                        "</ul>"
                        + codeblk("import pickle\nwith open('rec.dat', 'wb') as f:\n    pickle.dump([101, 'Asha', 94.5], f)\nwith open('rec.dat', 'rb') as f:\n    print(pickle.load(f))", "[101, 'Asha', 94.5]")
                        + "<div class='ex-box'><b>Daily-Life Example:</b> Writing a notebook in Hindi/English is a <b>Text File</b>; vacuum-sealing winter clothes compactly into a suitcase for storage is <b>Pickling (Binary File)</b>.</div>"
                    ),
                },
            ],
        },
        # ---------------- CH 03 ----------------
        {
            "cid": 3,
            "title": "Stack",
            "ncert_code": "NCERT XII Ch 3 (lecs103)",
            "subtitle": "LIFO Principle, Push/Pop/Peek/isEmpty, Underflow/Overflow & Postfix Evaluation",
            "summary_topics": "LIFO Stack ADT, List Implementation, Infix-to-Postfix & Evaluation Rules",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "3.1 Stack Definition, LIFO Principle & Operations",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>A {kw('Stack')} is a linear data structure following the {kw('LIFO (Last-In First-Out)')} principle, where insertion and deletion happen strictly at ONE end called {kw('TOP')}.</div>"
                        "<ul class='pts'>"
                        f"<li><b>{kw('PUSH')}:</b> Adds a new item at TOP (`L.append(x)` in Python list — `O(1)` time).</li>"
                        f"<li><b>{kw('POP')}:</b> Removes &amp; returns TOP item (`L.pop()`). Trying to pop an empty stack triggers {kw('Underflow')}. Pushing onto a full fixed-size stack triggers {kw('Overflow')}.</li>"
                        f"<li><b>{kw('PEEK / TOP')}:</b> Reads TOP item (`L[-1]`) without deleting it.</li>"
                        f"<li><b>Applications:</b> Browser Back button, Undo/Redo (`Ctrl+Z`), Function Call Stack (Recursion), String Reversal, Balanced Parentheses &amp; Expression Evaluation.</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> A vertical stack of clean dinner plates in a canteen — the plate placed last on top is ALWAYS the first plate picked up by the next student!</div>"
                    ),
                    "svg": svg_12_stack_queue(),
                },
                {
                    "name": "3.2 Polish Notations (Infix, Prefix, Postfix) & Evaluation",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Notation</th><th>Operator Position</th><th>Example for <code>A + B * C</code></th><th>Stack Advantage</th></tr>"
                        "<tr><td><b>Infix</b></td><td>Between operands</td><td><code>A + (B * C)</code></td><td>Needs parentheses &amp; precedence rules</td></tr>"
                        "<tr><td><b>Prefix (Polish)</b></td><td>Before operands</td><td><code>+ A * B C</code></td><td>Invented by Jan Lukasiewicz; parenthesis-free</td></tr>"
                        "<tr><td><b>Postfix (Reverse Polish)</b></td><td>After operands</td><td><code>A B C * +</code></td><td>Single left-to-right Stack scan!</td></tr>"
                        "</table>"
                        "<ul class='pts'>"
                        f"<li><b>Postfix Evaluation Algorithm (MIMP):</b> Scan left-to-right &rarr; if operand, {kw('PUSH')} to stack; if operator `op`, {kw('POP y')} (right) then {kw('POP x')} (left), compute `x op y`, and PUSH result back! Careful: order matters for `-`, `/`, `^`!</li>"
                        "</ul>"
                        + codeblk("S = []\ndef push(S, val): S.append(val)\ndef pop(S): return 'Underflow' if not S else S.pop()\npush(S, 10); push(S, 20); print(pop(S), S[-1])", "20 10")
                    ),
                },
            ],
        },
        # ---------------- CH 04 ----------------
        {
            "cid": 4,
            "title": "Queue",
            "ncert_code": "NCERT XII Ch 4 (lecs104)",
            "subtitle": "FIFO Principle, Front/Rear, Enqueue/Dequeue & Double-Ended Queue (Deque)",
            "summary_topics": "FIFO Queue ADT, Enqueue/Dequeue, Applications, Deque (Palindrome Checker)",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "4.1 Queue FIFO Operations & Python List Implementation",
                    "priority": "MIMP",
                    "body_html": (
                        f"<div class='def-box'>A {kw('Queue')} is an ordered linear list working on {kw('FIFO (First-In First-Out)')} — elements enter at the {kw('REAR')} end and leave from the {kw('FRONT')} end.</div>"
                        "<ul class='pts'>"
                        f"<li><b>{kw('Enqueue')}:</b> Inserts item at Rear (`Q.append(x)`).</li>"
                        f"<li><b>{kw('Dequeue')}:</b> Deletes &amp; returns item from Front (`Q.pop(0)`). Checking `if not Q:` prevents {kw('Underflow')}.</li>"
                        f"<li><b>Real Applications:</b> Printer print-spooler, CPU Round-Robin scheduling, IVR Call-Center waiting lines, Railway booking queues.</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> Passengers standing in line at a Patna Junction railway ticket counter — the person who arrived first gets the ticket and leaves first!</div>"
                    ),
                },
                {
                    "name": "4.2 Deque (Double-Ended Queue) & Palindrome Testing",
                    "priority": "IMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Deque')}:</b> Allows insertion AND deletion from <b>BOTH Front and Rear ends</b> (`insertFront`, `insertRear`, `deleteFront`, `deleteRear`). Can behave as both a Stack and a Queue!</li>"
                        f"<li><b>NCERT Classic Use Case:</b> Checking if a string is a {kw('Palindrome')} (like `'madam'`) by popping from Front (`pop(0)`) and Rear (`pop()`) together and verifying equality.</li>"
                        "</ul>"
                        + codeblk("def is_pal(word):\n    dq = list(word)\n    while len(dq) > 1:\n        if dq.pop(0) != dq.pop():\n            return False\n    return True\nprint(is_pal('madam'), is_pal('python'))", "True False")
                    ),
                },
            ],
        },
        # ---------------- CH 05 ----------------
        {
            "cid": 5,
            "title": "Sorting",
            "ncert_code": "NCERT XII Ch 5 (lecs105)",
            "subtitle": "Bubble Sort, Selection Sort, Insertion Sort, Passes & Time Complexity",
            "summary_topics": "Bubble vs Selection vs Insertion Sort, Pass Traces, O(n^2) vs O(n) Best Case",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "5.1 Three Core NCERT Sorting Algorithms Compared",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Algorithm</th><th>Core Working Idea</th><th>Passes (Size n)</th><th>Best / Worst Time</th><th>Key NCERT Detail</th></tr>"
                        "<tr><td><b>Bubble Sort</b></td><td>Compares adjacent pairs &amp; swaps; largest bubbles to end per pass</td><td><code>n - 1</code> passes</td><td><code>O(n)</code> / <code>O(n<sup>2</sup>)</code></td><td>Early exit with <code>swapped=False</code> flag</td></tr>"
                        "<tr><td><b>Selection Sort</b></td><td>Finds minimum in unsorted tail &amp; swaps once per pass</td><td><code>n - 1</code> passes</td><td><code>O(n<sup>2</sup>)</code> / <code>O(n<sup>2</sup>)</code></td><td><b>Minimum number of swaps</b> (at most <code>n-1</code>!)</td></tr>"
                        "<tr><td><b>Insertion Sort</b></td><td>Builds sorted prefix left-to-right, shifting larger items right</td><td><code>n - 1</code> passes</td><td><code>O(n)</code> / <code>O(n<sup>2</sup>)</code></td><td>Fastest on nearly-sorted / small arrays!</td></tr>"
                        "</table>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> Sorting a hand of playing cards one card at a time into its exact place is <b>Insertion Sort</b>; picking the shortest student first each round for morning assembly is <b>Selection Sort</b>.</div>"
                    ),
                },
                {
                    "name": "5.2 Python Implementation of Insertion Sort & Time Complexity Classes",
                    "priority": "IMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Constant Time `{kw('O(1)')}`:</b> Single operation, no loop depending on `n`.</li>"
                        f"<li><b>Linear Time `{kw('O(n)')}`:</b> Single loop over `n` items (e.g., finding max, Linear Search).</li>"
                        f"<li><b>Quadratic Time `{kw('O(n^2)')}`:</b> Nested loops `for i ... for j` (Bubble, Selection, Insertion worst case).</li>"
                        "</ul>"
                        + codeblk("def insertion_sort(L):\n    for i in range(1, len(L)):\n        key, j = L[i], i - 1\n        while j >= 0 and L[j] > key:\n            L[j + 1] = L[j]; j -= 1\n        L[j + 1] = key\n    return L", "Sorts in-place in ascending order")
                    ),
                },
            ],
        },
        # ---------------- CH 06 ----------------
        {
            "cid": 6,
            "title": "Searching",
            "ncert_code": "NCERT XII Ch 6 (lecs106)",
            "subtitle": "Linear Search, Binary Search, Divide & Conquer & Search by Hashing",
            "summary_topics": "Linear O(n), Binary O(log n), Sorted Requirement, Hashing h(x) = x % size & Collision",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "6.1 Linear Search vs Binary Search",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Feature</th><th>Linear (Sequential) Search</th><th>Binary Search</th></tr>"
                        "<tr><td><b>Input Prerequisite</b></td><td>Works on <b>BOTH sorted &amp; unsorted</b> lists</td><td>Requires <b>STRICTLY SORTED</b> list</td></tr>"
                        "<tr><td><b>Strategy</b></td><td>Checks element-by-element from index 0</td><td>Halves search space (`mid = (low + high)//2`)</td></tr>"
                        "<tr><td><b>Comparisons (1024 items)</b></td><td>Up to <b>1024</b> comparisons (`O(n)`)</td><td>At most <b>10</b> comparisons (`O(log<sub>2</sub> n)`)!</td></tr>"
                        "</table>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> Checking names one by one down a jumbled attendance register is <b>Linear Search</b>; opening a thick English Dictionary right in the middle to look up 'Python' is <b>Binary Search</b>!</div>"
                    ),
                },
                {
                    "name": "6.2 Search by Hashing, Hash Function & Collision",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Hashing')}:</b> Maps key directly to table index in near {kw('O(1)')} constant time!</li>"
                        f"<li><b>{kw('Modulo Division Hash Function')}:</b> `h(element) = element % table_size` (e.g., if size = 10, key `34` maps to slot `34 % 10 = 4`).</li>"
                        f"<li><b>{kw('Collision')}:</b> Occurs when two different keys produce the same hash index (e.g., `34 % 10 == 14 % 10 == 4`). Resolved via Chaining or Linear Probing. A {kw('Perfect Hash Function')} guarantees zero collisions.</li>"
                        "</ul>"
                        + codeblk("def binary_search(L, key):\n    low, high = 0, len(L) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if L[mid] == key: return mid\n        elif key < L[mid]: high = mid - 1\n        else: low = mid + 1\n    return -1", "Returns index if found, else -1")
                    ),
                },
            ],
        },
        # ---------------- CH 07 ----------------
        {
            "cid": 7,
            "title": "Understanding Data",
            "ncert_code": "NCERT XII Ch 7 (lecs107)",
            "subtitle": "Structured/Unstructured Data, Collection, Storage & Statistical Measures (Mean/Median/Mode/SD)",
            "summary_topics": "Quantitative vs Qualitative, Mean/Median/Mode, Range & Standard Deviation (SD)",
            "priority": "IMP",
            "topics": [
                {
                    "name": "7.1 Data Types, Collection & Processing Pipeline",
                    "priority": "IMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Structured Data')}:</b> Organized strictly in rows &amp; columns (School fee table, SQL DB, Excel).</li>"
                        f"<li><b>{kw('Unstructured Data')}:</b> No rigid row-column schema (Audio clips, YouTube videos, Tweets, Scanned PDFs).</li>"
                        f"<li><b>{kw('Metadata')}:</b> Data describing other data (e.g., image resolution, author, camera timestamp).</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "7.2 Central Tendency & Measures of Variability (NCERT Formulas)",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Measure</th><th>Formula / Definition</th><th>When to Prefer (NCERT Rule)</th></tr>"
                        "<tr><td><b>Mean (x&#772;)</b></td><td><code>Sum of values / N</code></td><td>Balanced numeric data; sensitive to extreme outliers!</td></tr>"
                        "<tr><td><b>Median</b></td><td>Middle value after <b>sorting</b> ascending</td><td>Best when extreme outliers exist (e.g., house prices)</td></tr>"
                        "<tr><td><b>Mode</b></td><td>Most frequently occurring value</td><td>Categorical &amp; numeric data (popular shoe size)</td></tr>"
                        "<tr><td><b>Range</b></td><td><code>Maximum - Minimum</code></td><td>Quickest spread estimate (affected by extremes)</td></tr>"
                        "<tr><td><b>Standard Deviation (&sigma;)</b></td><td><code>&radic;[ &Sigma;(x<sub>i</sub> - x&#772;)<sup>2</sup> / N ]</code></td><td>Exact average spread around the Mean</td></tr>"
                        "</table>"
                    ),
                },
            ],
        },
        # ---------------- CH 08 ----------------
        {
            "cid": 8,
            "title": "Database Concepts",
            "ncert_code": "NCERT XII Ch 8 (lecs108)",
            "subtitle": "File System Limitations, DBMS Advantages, Relational Model Terms & Keys",
            "summary_topics": "File System Limits, Schema vs Instance, Tuple/Attribute/Degree/Cardinality, All 4 Keys",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "8.1 Limitations of File Systems & DBMS Advantages",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Five File-System Problems Solved by DBMS:</b> (1) {kw('Data Redundancy')} (unnecessary duplicates), (2) {kw('Data Inconsistency')} (mismatch when one copy is updated and another isn't), (3) {kw('Data Isolation')} (hard to combine scattered files), (4) {kw('Data Dependence')} (program breaks if file layout changes), (5) {kw('Controlled Sharing')} &amp; Security.</li>"
                        f"<li><b>{kw('Database Schema vs Instance')}:</b> Schema is the permanent table blueprint/structure (skeleton); Instance (State) is the actual data snapshot stored at a specific moment.</li>"
                        f"<li><b>{kw('Data Dictionary (Catalog)')}:</b> Stores metadata (column names, types, constraints).</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "8.2 Relational Data Model Terminology & Key Types (Very High Yield)",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Relational Term</th><th>Exact Meaning</th><th>Mnemonic / Exam Fact</th></tr>"
                        "<tr><td><b>Relation / Tuple / Attribute</b></td><td>Table / Row (Record) / Column (Field)</td><td>A table has rows &amp; columns; order of rows doesn't matter</td></tr>"
                        "<tr><td><b>Degree vs Cardinality</b></td><td><b>Degree</b> = No. of Columns; <b>Cardinality</b> = No. of Rows</td><td><b>C</b>ardinality = <b>R</b>ows, <b>D</b>egree = Columns!</td></tr>"
                        "<tr><td><b>Domain</b></td><td>Set of permitted atomic values for a column</td><td>e.g., Marks domain: integers `0..100`</td></tr>"
                        "<tr><td><b>Candidate / Primary / Alternate Key</b></td><td>Candidate = minimal unique identifiers; <b>Primary</b> = chosen 1 PK (no NULL/dupes); <b>Alternate</b> = leftover Candidate keys</td><td><code>Alternate Keys = Candidate Keys - 1</code></td></tr>"
                        "<tr><td><b>Foreign Key</b></td><td>Column referencing Primary Key of another relation</td><td>Enforces <b>Referential Integrity</b>; CAN hold NULL/dupes</td></tr>"
                        "</table>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> In a College Register, both <b>Aadhaar No.</b> and <b>College Roll No.</b> uniquely identify a student (<b>Candidate Keys</b>). We pick Roll No. as <b>Primary Key</b>, so Aadhaar becomes an <b>Alternate Key</b>.</div>"
                    ),
                },
            ],
        },
        # ---------------- CH 09 ----------------
        {
            "cid": 9,
            "title": "Structured Query Language (SQL)",
            "ncert_code": "NCERT XII Ch 9 (lecs109)",
            "subtitle": "DDL/DML, Constraints, SELECT Clauses, Single-Row/Aggregate Functions, Joins & Python-SQL",
            "summary_topics": "DDL/DML, CHAR vs VARCHAR, Functions, GROUP BY/HAVING, Joins, mysql.connector",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "9.1 SQL Types, Constraints, DDL & DML Commands",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('CHAR(n) vs VARCHAR(n)')}:</b> `CHAR(10)` always reserves fixed 10 bytes (right-padded); `VARCHAR(10)` uses variable length + 1–2 overhead bytes saving space!</li>"
                        f"<li><b>{kw('DDL (Structure)')}:</b> `CREATE`, `ALTER` (ADD/MODIFY/DROP column), `DROP` (deletes structure + data permanently).</li>"
                        f"<li><b>{kw('DML (Records)')}:</b> `INSERT INTO`, `SELECT`, `UPDATE ... SET`, `DELETE FROM` (removes rows; keeps table structure).</li>"
                        f"<li><b>Key Clauses:</b> `DISTINCT` removes duplicates; `WHERE` filters rows (`IS NULL`, `BETWEEN a AND b` inclusive, `IN`, `LIKE '%a_'` where `%` = 0+ chars, `_` = exact 1 char); `ORDER BY` sorts rows (`ASC` default).</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "9.2 Aggregate Functions, Single-Row Functions, GROUP BY & Joins",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Category</th><th>Key MySQL / NCERT Functions</th><th>MIMP Output Trap</th></tr>"
                        "<tr><td><b>Math (Single-row)</b></td><td><code>POWER(x,y)</code>, <code>ROUND(x,d)</code>, <code>MOD(a,b)</code></td><td><code>ROUND(2912.564, -2) -> 2900</code></td></tr>"
                        "<tr><td><b>String (1-Indexed!)</b></td><td><code>UCASE/LCASE</code>, <code>MID/SUBSTRING(s,pos,len)</code>, <code>LENGTH(s)</code>, <code>INSTR(s,sub)</code>, <code>LEFT/RIGHT/TRIM</code></td><td>SQL strings start at index <b>1</b>: <code>MID('PATNA',2,3) -> 'ATN'</code></td></tr>"
                        "<tr><td><b>Date (YYYY-MM-DD)</b></td><td><code>NOW()</code>, <code>DATE()</code>, <code>MONTHNAME()</code>, <code>YEAR()</code>, <code>DAYNAME()</code></td><td><code>YEAR('2026-08-15') -> 2026</code></td></tr>"
                        "<tr><td><b>Aggregate (Multi-row)</b></td><td><code>MAX()</code>, <code>MIN()</code>, <code>AVG()</code>, <code>SUM()</code>, <code>COUNT(*)</code>, <code>COUNT(col)</code></td><td><b><code>COUNT(*)</code> counts NULLs</b>; <code>COUNT(col)/AVG/SUM</code> <b>IGNORE NULLs!</b></td></tr>"
                        "</table>"
                        "<ul class='pts'>"
                        f"<li><b>{kw('WHERE vs HAVING')}:</b> `WHERE` filters individual rows BEFORE grouping (cannot use `SUM/COUNT`); `HAVING` filters groups AFTER `GROUP BY`!</li>"
                        f"<li><b>{kw('Cartesian Product (R × S)')}:</b> Degree = `deg(R) + deg(S)`; Cardinality = `card(R) &times; card(S)`!</li>"
                        f"<li><b>{kw('Equi-Join vs Natural Join')}:</b> Equi-join keeps duplicate join columns; Natural join keeps only ONE copy.</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "9.3 Python–MySQL Connectivity (mysql.connector)",
                    "priority": "IMP",
                    "body_html": codeblk("import mysql.connector as mc\ncon = mc.connect(host='localhost', user='root', passwd='pwd', database='school')\ncur = con.cursor()\ncur.execute('SELECT * FROM student WHERE marks > 80')\nrows = cur.fetchall()   # also fetchone(), fetchmany(n), cur.rowcount\ncon.commit()            # Mandatory for INSERT / UPDATE / DELETE!\ncon.close()", "Fetches matching student tuples cleanly"),
                },
            ],
        },
        # ---------------- CH 10 ----------------
        {
            "cid": 10,
            "title": "Computer Networks",
            "ncert_code": "NCERT XII Ch 10 (lecs110)",
            "subtitle": "ARPANET/NSFNET, PAN/LAN/MAN/WAN, Network Devices, Topologies, MAC, IP & DNS",
            "summary_topics": "Network Types, Modem/Hub/Switch/Router/Gateway, Bus/Star/Tree/Mesh, MAC vs IP, DNS",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "10.1 Evolution & Types of Networks (PAN, LAN, MAN, WAN)",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Evolution:</b> {kw('ARPANET (1969)')} (first military network) &rarr; TCP/IP (1982) &rarr; {kw('NSFNET (1986)')} &rarr; Internet &rarr; {kw('WWW (1989–90)')} invented by {kw('Tim Berners-Lee')} (HTML, HTTP, URL).</li>"
                        f"<li><b>PAN (~10 m):</b> Personal devices around one person (Bluetooth earphones + phone).</li>"
                        f"<li><b>LAN (~1 km):</b> Private high-speed network inside a building/campus (Ethernet, Wi-Fi).</li>"
                        f"<li><b>MAN (~30–40 km):</b> City-wide network (Cable TV broadband network).</li>"
                        f"<li><b>WAN (Global):</b> Spans countries/continents linking LANs/MANs (Internet, Banking ATMs).</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "10.2 Network Devices & Topologies (Very High Yield)",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Device</th><th>Layer / Job (NCERT Exam Definition)</th><th>Key Distinction</th></tr>"
                        "<tr><td><b>Modem</b></td><td>MOdulator-DEModulator (Digital &harr; Analog)</td><td>Converts digital bits to analog telephone signals &amp; back</td></tr>"
                        "<tr><td><b>NIC / RJ45</b></td><td>Ethernet Adapter holding unique <b>48-bit MAC</b> / 8-pin connector</td><td>Hardware interface connecting PC to LAN cable</td></tr>"
                        "<tr><td><b>Repeater / Hub</b></td><td>Regenerates weak signal (100m) / Broadcasts frame to ALL ports</td><td>Hub causes collisions (dumb); Switch is intelligent!</td></tr>"
                        "<tr><td><b>Switch</b></td><td>Reads destination <b>MAC address</b> &amp; forwards ONLY to target port</td><td>Creates smart collision-free LAN</td></tr>"
                        "<tr><td><b>Router</b></td><td>Forwards IP packets between different networks (best path)</td><td>Can connect wired LAN to wireless Wi-Fi &amp; Internet</td></tr>"
                        "<tr><td><b>Gateway</b></td><td>Entry/exit door connecting <b>two dissimilar protocol networks</b></td><td>Protocol translator at network boundary</td></tr>"
                        "</table>"
                    ),
                    "svg": svg_12_topologies(),
                },
                {
                    "name": "10.3 MAC Address, IPv4/IPv6 & Domain Name System (DNS)",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('MAC Address')}:</b> Permanent physical address burned into NIC (<b>48 bits / 6 Hex pairs</b> like `00:1A:2B:3C:4D:5E` — first 3 bytes = OUI manufacturer, last 3 = device ID).</li>"
                        f"<li><b>{kw('IPv4 vs IPv6')}:</b> IPv4 is <b>32-bit</b> (`192.168.1.1`, 4 dotted octets `0–255`); IPv6 is <b>128-bit</b> hex separated by colons (`2001:db8::1`).</li>"
                        f"<li><b>{kw('DNS (Domain Name System)')}:</b> Phonebook of the Internet converting human URLs (`www.ncert.nic.in`) into numerical IP addresses using 13 root servers globally.</li>"
                        "</ul>"
                    ),
                },
            ],
        },
        # ---------------- CH 11 ----------------
        {
            "cid": 11,
            "title": "Data Communication",
            "ncert_code": "NCERT XII Ch 11 (lecs111)",
            "subtitle": "5 Components, Bandwidth/Baud, Simplex/Duplex, Guided/Unguided Media, Switching & Protocols",
            "summary_topics": "Simplex/Duplex, Twisted Pair/Coax/Fiber, Radio/Microwave/IR, Circuit vs Packet, HTTP/FTP/TCP",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "11.1 Data Communication Concepts & Transmission Modes",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>5 Components:</b> Sender, Receiver, Message, Transmission Medium, and {kw('Protocol')} (communication rules).</li>"
                        f"<li><b>Capacity Metrics:</b> {kw('Bandwidth')} (frequency range in Hz/kHz/MHz/GHz) vs {kw('Data Transfer Rate / Bit Rate')} (bits/sec — bps, Kbps, Mbps, Gbps).</li>"
                        f"<li><b>3 Transmission Modes:</b> {kw('Simplex')} (1-way only: TV broadcast, Keyboard), {kw('Half-Duplex')} (2-way, ONE at a time: Walkie-Talkie), {kw('Full-Duplex')} (2-way SIMULTANEOUSLY: Telephone call).</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "11.2 Guided vs Unguided Transmission Media & Switching",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Media Type</th><th>Examples</th><th>Key Features &amp; Exam Fact</th></tr>"
                        "<tr><td><b>Guided (Wired)</b></td><td>Twisted Pair (UTP/STP), Coaxial, <b>Optical Fiber</b></td><td>Optical fiber sends <b>light pulses</b> via total internal reflection — immune to EMI noise, fastest long-haul!</td></tr>"
                        "<tr><td><b>Unguided (Wireless)</b></td><td>Radio (Omni), Microwave (Line-of-sight), Infrared (Short)</td><td>Radio (`3KHz–1GHz`) penetrates walls; Microwave &amp; IR cannot penetrate solid walls (TV remote = IR)</td></tr>"
                        "</table>"
                        "<ul class='pts'>"
                        f"<li><b>{kw('Circuit Switching vs Packet Switching')}:</b> Circuit Switching reserves a dedicated physical path end-to-end before talk (landline telephone); Packet Switching splits message into independent routed packets (Internet — shares links efficiently!).</li>"
                        f"<li><b>Mobile Generations:</b> 1G (Analog voice) &rarr; 2G (Digital SMS) &rarr; 3G (Mobile Data) &rarr; 4G (LTE Broadband) &rarr; 5G (Ultra-low latency IoT Gbps).</li>"
                        f"<li><b>Protocols:</b> {kw('HTTP')} (Web pages), {kw('FTP')} (File upload/download), {kw('PPP')} (Direct point-to-point link), {kw('SMTP')} (Send email), {kw('TCP/IP')} (Reliable packet delivery &amp; IP routing).</li>"
                        "</ul>"
                    ),
                },
            ],
        },
        # ---------------- CH 12 ----------------
        {
            "cid": 12,
            "title": "Security Aspects",
            "ncert_code": "NCERT XII Ch 12 (lecs112)",
            "subtitle": "Malware (Virus/Worm/Trojan/Ransomware/Spyware), Antivirus, Spam, Cookies, HTTP/HTTPS & Firewall",
            "summary_topics": "All 6 Malwares, Antivirus Scans, HTTP vs HTTPS, Firewall Types, Hackers, DoS/Snooping",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "12.1 Threats & Malware Classification (High BPSC Frequency)",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Malware</th><th>Needs Host File?</th><th>Self-Replicates?</th><th>Core Behavior / Famous Example</th></tr>"
                        "<tr><td><b>Virus</b></td><td><b>YES</b></td><td>Yes (when host runs)</td><td>Infects executable files &amp; damages data (CryptoLocker, Brain)</td></tr>"
                        "<tr><td><b>Worm</b></td><td><b>NO</b> (Standalone!)</td><td><b>Yes (over network)</b></td><td>Spreads automatically consuming bandwidth without user click</td></tr>"
                        "<tr><td><b>Trojan Horse</b></td><td>Disguised as safe app</td><td><b>NO</b></td><td>Looks like useful software/game but opens secret backdoor</td></tr>"
                        "<tr><td><b>Ransomware</b></td><td>Standalone/payload</td><td>Varied</td><td>Encrypts user files or blocks access demanding money (WannaCry)</td></tr>"
                        "<tr><td><b>Spyware / Keylogger</b></td><td>Hidden</td><td>No</td><td>Secretly records keystrokes, passwords &amp; browsing habits</td></tr>"
                        "<tr><td><b>Adware</b></td><td>Bundled</td><td>No</td><td>Forces unwanted pop-up ads to generate click revenue</td></tr>"
                        "</table>"
                    ),
                },
                {
                    "name": "12.2 Prevention: Antivirus, HTTPS, Cookies, Firewall & Network Attacks",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Antivirus Detection Methods')}:</b> Signature-based (matches known virus database), Sandbox (runs inside safe isolated box), Heuristics (scans suspicious behavior).</li>"
                        f"<li><b>{kw('HTTP vs HTTPS')}:</b> HTTP sends plain unencrypted data (`Port 80`); HTTPS encrypts traffic using SSL/TLS (`Port 443`) — mandatory for banking/login!</li>"
                        f"<li><b>{kw('Cookies')}:</b> Small text files stored on your browser by websites to remember login/cart/preferences (Session vs Persistent; Third-party tracking risk).</li>"
                        f"<li><b>{kw('Firewall')}:</b> Network barrier inspecting incoming/outgoing packets against security rules ({kw('Network Firewall')} vs {kw('Host-based Firewall')}).</li>"
                        f"<li><b>{kw('Hackers vs Crackers')}:</b> White-Hat (ethical penetration testers) vs Black-Hat / Crackers (malicious intruders) vs Grey-Hat (breaks in for fun/curiosity).</li>"
                        f"<li><b>Attacks:</b> {kw('DoS / DDoS')} (floods server with fake traffic from botnets so real users are denied service); {kw('Eavesdropping / Snooping')} (secretly listening to live network packets).</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Daily-Life Example:</b> A <b>Firewall</b> is the gated apartment watchman checking ID cards of every visitor; <b>HTTPS</b> is locking your postcard inside an opaque sealed envelope instead of writing your PIN openly!</div>"
                    ),
                },
            ],
        },
        # ---------------- CH 13 ----------------
        {
            "cid": 13,
            "title": "Project Based Learning & BSEB C++/OOP Bridge",
            "ncert_code": "NCERT XII Ch 13 (lecs113) + BSEB",
            "subtitle": "SDLC Problem Solving, Modular Design, Teamwork & Quick OOP/C++ Revision Bridge",
            "summary_topics": "Modular Approach, Problem Analysis-Design-Coding-Testing, Documentation, OOP Pillars",
            "priority": "IMP",
            "topics": [
                {
                    "name": "13.1 Modular Software Project Lifecycle (NCERT Ch 13)",
                    "priority": "IMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Four Project Development Phases:</b> (1) {kw('Identification & Requirement Analysis')} &rarr; (2) {kw('Modular Design')} (split into small focused modules, e.g., DB Helper, Menu UI, Report Writer) &rarr; (3) {kw('Coding & Unit Testing')} &rarr; (4) {kw('Integration, Documentation & Viva Presentation')}.</li>"
                        f"<li><b>Team Collaboration Rules:</b> Assign clear ownership (UI, Backend SQL, File I/O, QA Testing), keep meaningful variable names, use inline comments, and avoid spaghetti code.</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "13.2 BSEB Exam Bridge: Four Pillars of OOP (Encapsulation, Abstraction, Inheritance, Polymorphism)",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Encapsulation')}:</b> Bundling data (attributes) and methods inside a single class with access control (`private`/`protected`/`public` in C++; `_` / `__` naming in Python).</li>"
                        f"<li><b>{kw('Data Abstraction')}:</b> Showing only essential features while hiding internal implementation details (driving a car via steering/pedals without seeing engine pistons).</li>"
                        f"<li><b>{kw('Inheritance')}:</b> Derived/Child class acquires properties of Base/Parent class — promotes code reusability (`Single`, `Multiple`, `Multilevel`, `Hierarchical`, `Hybrid`).</li>"
                        f"<li><b>{kw('Polymorphism')}:</b> Same function/operator behaving differently by context (Compile-time function/operator overloading in C++; Runtime method overriding).</li>"
                        "</ul>"
                    ),
                },
            ],
        },
    ]

    spec = {
        "pdf_filename": "NCERT_12th.pdf",
        "class_label": "Class XII",
        "banner_top_left": "BPSC TRE 4.0 (PGT CS) & BSEB BIHAR BOARD  •  NCERT CLASS XII COMPLETE NOTES",
        "banner_pill": "13 OFFICIAL CHAPTERS (lecs101–lecs113) • MIMP & IMP MARKED",
        "title": "NCERT Class 12 Computer Science — Complete Chapter-Wise Notes",
        "subtitle": "Aligned with BSEB Curriculum • Exception/File Handling, Stack/Queue, Sorting/Searching, SQL, Networks & Security",
        "kpi1": "NCERT Class XII (lecs1)",
        "kpi4": "Python DS + SQL + CN",
        "header_label": "BPSC TRE 4.0  |  NCERT Class 12 Computer Science Notes (lecs101–lecs113)",
        "footer_label": "BPSC TRE 4.0 & BSEB Computer Science  |  NCERT Class 12th Notes  |  Rajkumar Sharma",
        "toc_root_title": "NCERT Class 12 Computer Science — Complete Notes",
        "chapters": chapters,
    }
    out_p, pages, toc_n = render_notes_pdf(spec)
    print(f"BUILT: {out_p} | pages={pages} | toc={toc_n}")


if __name__ == "__main__":
    build_class12_notes()
