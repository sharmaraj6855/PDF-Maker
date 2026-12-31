"""
Build: f:\\PDF Maker\\BPSC TRE 4.0\\SCERT\\SCERT_12th.pdf
Complete BSEB / SCERT Bihar Class 12 Computer Science Notes (Units 1-5:
C++ OOP, Inheritance, Pointers, fstream Files, Stacks/Queues/Arrays/Sort/Search,
DBMS/1NF-3NF/SQL, Boolean Algebra & K-Maps, and Computer Networks).
Simple English, highlighted key terms (.kw), daily-life examples (.ex-box), MIMP/IMP badges,
Cambria typography, SVG diagrams, clickable Page-1 TOC, and Rajkumar Sharma footer.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncert_pdf_engine import ROOT, codeblk, kw, render_notes_pdf
from ncert_svgs import svg_12_stack_queue, svg_12_topologies
from scert_svgs import svg_scert12_inheritance, svg_scert12_kmap_3var

SCERT_DIR = os.path.join(ROOT, "BPSC TRE 4.0", "SCERT")


def build_scert12_notes() -> None:
    chapters = [
        # ---------------- CH 01 ----------------
        {
            "cid": 1,
            "title": "C++ Review, typedef, #define & Structures",
            "ncert_code": "SCERT XII Unit 1 (C++ Base)",
            "subtitle": "typedef Aliases, #define Macros, struct Definitions, Nested Structs & Passing Structs",
            "summary_topics": "typedef, #define vs const, struct Dot vs Arrow (->), Array of Structures",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "1.1 typedef, #define Macros & Structures (struct)",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('typedef')}:</b> Creates a clean readable alias for an existing data type (`typedef unsigned long ulong;`).</li>"
                        f"<li><b>{kw('#define Macro vs const')}:</b> `#define MAX 100` does textual preprocessor substitution (no type check, no semicolon); `const int MAX = 100;` enforces type checking and scoping cleanly.</li>"
                        f"<li><b>{kw('Structure (`struct`)')}:</b> Groups variables of <b>different data types</b> together under one name (`roll`, `name`, `marks`). Default access in C++ `struct` is <b>`public`</b> (in `class`, default access is <b>`private`</b>!).</li>"
                        f"<li><b>Member Access:</b> Use Dot operator (`.`) with structure variable (`s.roll`) and Arrow operator (`->`) with structure pointer (`ptr->roll`).</li>"
                        "</ul>"
                        + codeblk("struct Student { int roll; float marks; };\nStudent s1 = {101, 92.5}, *ptr = &s1;\ncout << ptr->roll << ' ' << s1.marks;", "101 92.5", lang="C++")
                    ),
                },
            ],
        },
        # ---------------- CH 02 ----------------
        {
            "cid": 2,
            "title": "OOP Concepts, Classes, static & friend Functions",
            "ncert_code": "SCERT XII Unit 1 (30 Marks OOP)",
            "subtitle": "Data Hiding, private/public/protected, Scope Resolution (::), static & friend",
            "summary_topics": "Access Specifiers, Inline vs :: Definition, Array of Objects, static Members, friend",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "2.1 Classes, Access Specifiers & Member Functions",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Class vs Object')}:</b> A Class uses `private:` (hidden from outside — {kw('Data Hiding')}), `protected:` (accessible inside class &amp; derived classes), and `public:` (open interface).</li>"
                        f"<li><b>Inline vs Out-of-Line (`::`):</b> Functions defined INSIDE class body are automatically `inline`; functions declared inside and defined outside use `ReturnType ClassName::funcName()`.</li>"
                        f"<li><b>{kw('static Data Member')}:</b> Only ONE shared copy exists for the ENTIRE class regardless of how many objects (`s1, s2, s3`) exist! Must be defined once outside the class (`int Student::count = 0;`).</li>"
                        f"<li><b>{kw('friend Function')}:</b> A non-member helper granted special permission (`friend void show(Box);`) to read a class's `private` data cleanly without violating general encapsulation.</li>"
                        "</ul>"
                        + "<div class='ex-box'><b>Daily-Life Example:</b> Each student has their own notebook (<b>instance variable</b>), while the classroom blackboard is shared by all students (<b>static member</b>)!</div>"
                    ),
                },
            ],
        },
        # ---------------- CH 03 ----------------
        {
            "cid": 3,
            "title": "Constructors, Destructors & Function Overloading",
            "ncert_code": "SCERT XII Unit 1 (OOP)",
            "subtitle": "Default, Parameterized & Copy Constructors, Destructors (~) & Compile-Time Polymorphism",
            "summary_topics": "Constructor Rules, Copy Constructor (Class &), Destructor (~), Function Overloading",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "3.1 Constructors & Destructors Execution Rules",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Constructor')}:</b> Special `public` function having the <b>EXACT same name as its class</b> and <b>NO return type (not even `void`)</b>! Runs automatically upon object creation.</li>"
                        f"<li><b>Three Types:</b> Default (`Demo()`), Parameterized (`Demo(int x)`), and {kw('Copy Constructor')} (`Demo(const Demo &obj)` — takes reference `&` to prevent infinite copy recursion!).</li>"
                        f"<li><b>{kw('Destructor (`~ClassName()`)')}:</b> Runs automatically when an object goes out of scope to release RAM (`delete`); takes NO arguments, cannot be overloaded, and executes in <b>REVERSE order</b> of constructors!</li>"
                        f"<li><b>{kw('Function Overloading')}:</b> Two functions share the same name with DIFFERENT parameter count or types (Compile-time Polymorphism). Return type alone CANNOT overload!</li>"
                        "</ul>"
                    ),
                },
            ],
        },
        # ---------------- CH 04 ----------------
        {
            "cid": 4,
            "title": "Inheritance & Visibility Modes in C++",
            "ncert_code": "SCERT XII Unit 1 (Inheritance)",
            "subtitle": "Single, Multilevel, Multiple, Hierarchical, Hybrid, Visibility Modes & Virtual Base Class",
            "summary_topics": "public/private/protected Derivation, Private Never Inherited, Diamond Virtual Base",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "4.1 Inheritance Forms, Visibility Table & Virtual Base Class",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Base Member Access</th><th><code>public</code> Derivation</th><th><code>protected</code> Derivation</th><th><code>private</code> Derivation</th></tr>"
                        "<tr><td><b><code>private</code></b></td><td>NOT inherited directly</td><td>NOT inherited directly</td><td>NOT inherited directly</td></tr>"
                        "<tr><td><b><code>protected</code></b></td><td>Stays <code>protected</code></td><td>Stays <code>protected</code></td><td>Becomes <code>private</code></td></tr>"
                        "<tr><td><b><code>public</code></b></td><td>Stays <code>public</code></td><td>Becomes <code>protected</code></td><td>Becomes <code>private</code></td></tr>"
                        "</table>"
                        "<ul class='pts'>"
                        f"<li><b>Golden Rule:</b> `private` members of a Base class are NEVER accessible directly inside Derived classes — access them via `protected` or `public` methods!</li>"
                        f"<li><b>Order of Execution:</b> In derived objects, Base Constructor runs FIRST &rarr; Derived Constructor SECOND; Destructors run in reverse (Derived &rarr; Base).</li>"
                        f"<li><b>{kw('Diamond Problem Fix')}:</b> Inheriting `B` and `C` via `class B : virtual public A` prevents duplicate copies of `A` inside `D`!</li>"
                        "</ul>"
                    ),
                    "svg": svg_scert12_inheritance(),
                },
            ],
        },
        # ---------------- CH 05 ----------------
        {
            "cid": 5,
            "title": "Pointers, Dynamic Memory (new/delete) & this Pointer",
            "ncert_code": "SCERT XII Unit 1 (Pointers)",
            "subtitle": "Address-of (&), Dereference (*), Pointer Math, Objects Pointers, this & Memory Leaks",
            "summary_topics": "& vs *, Pointer Arithmetic, Array Decay, new/delete, -> Arrow, this Pointer",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "5.1 Pointers, Array Equivalence, new/delete & this",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Pointer')} (`int *p = &a;`):</b> Stores the memory address of another variable. `*p` ({kw('Dereference')}) accesses the value at that address.</li>"
                        f"<li><b>Pointer Arithmetic:</b> Incrementing `p++` advances by `sizeof(data_type)` bytes (for `int*`, `+4` bytes), NOT just +1 byte!</li>"
                        f"<li><b>Dynamic Memory (`{kw('new')}` & `{kw('delete')}`):</b> Allocates heap memory at runtime (`int *arr = new int[n];`) and releases it cleanly (`delete[] arr;`) to prevent memory leaks!</li>"
                        f"<li><b>{kw('this Pointer')}:</b> Implicit pointer inside non-static member functions holding the address of the calling object.</li>"
                        "</ul>"
                        + codeblk("int a[] = {10, 20, 30};\nint *p = a;          // Array name decays to &a[0]\ncout << *(p + 2);    // Prints 30!\nint *d = new int(5); delete d;", "30", lang="C++")
                    ),
                },
            ],
        },
        # ---------------- CH 06 ----------------
        {
            "cid": 6,
            "title": "Data File Handling in C++ (<fstream>)",
            "ncert_code": "SCERT XII Unit 1 (File I/O)",
            "subtitle": "ifstream / ofstream / fstream, File Modes, Binary read/write & seekg / tellg",
            "summary_topics": "Stream Hierarchy, ios::app/binary/ate, get/put, read/write, seekg/seekp/tellg/tellp",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "6.1 File Streams, Modes & Random Pointer Navigation",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Three `#include <fstream>` Classes:</b> {kw('ifstream')} (Read input from file), {kw('ofstream')} (Write output to file), {kw('fstream')} (Both read & write).</li>"
                        f"<li><b>Key File Modes:</b> `ios::in`, `ios::out`, `ios::app` (append only at EOF), `ios::ate` (open at EOF, can seek anywhere), `ios::trunc` (erase old), `ios::binary`.</li>"
                        f"<li><b>Text vs Binary I/O:</b> `get()/put()` (single char), `getline()` (text line); `f.read((char*)&obj, sizeof(obj))` and `f.write((char*)&obj, sizeof(obj))` transfer exact object bytes!</li>"
                        f"<li><b>Get vs Put Pointers:</b> {kw('seekg() / tellg()')} control input read pointer; {kw('seekp() / tellp()')} control output write pointer (`ios::beg`, `ios::cur`, `ios::end`).</li>"
                        "</ul>"
                        + codeblk("ofstream fout(\"rec.dat\", ios::binary);\nfout.write((char*)&s1, sizeof(s1));\nfout.close();\n// Byte count: fout.tellp() gives total bytes written!", "Writes binary struct cleanly", lang="C++")
                    ),
                },
            ],
        },
        # ---------------- CH 07 ----------------
        {
            "cid": 7,
            "title": "Arrays (Row/Column Major), Searching & Sorting",
            "ncert_code": "SCERT XII Unit 2 (16 Marks DS)",
            "subtitle": "2D Address Calculation Formulas, Linear/Binary Search & Bubble/Selection/Insertion Sort",
            "summary_topics": "Row-Major vs Col-Major Formulas, Linear O(n), Binary O(log n), 3 Basic Sorts",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "7.1 2D Array Memory Address Formulas (MIMP SCERT Numericals)",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li>For `A[r][c]` with base address `B`, element size `W`, lower bounds `Lr, Lc`, rows `M`, columns `N`:</li>"
                        f"<li><b>{kw('Row-Major Order (C/C++ Default)')}:</b> `Addr(A[i][j]) = B + W * [ N * (i - Lr) + (j - Lc) ]`</li>"
                        f"<li><b>{kw('Column-Major Order (Fortran/MATLAB)')}:</b> `Addr(A[i][j]) = B + W * [ (i - Lr) + M * (j - Lc) ]`</li>"
                        "</ul>"
                        "<div class='ex-box'><b>Numerical Example:</b> `int A[10][20]` (0-indexed), `B = 1000`, `W = 4`. Row-Major `A[2][3] = 1000 + 4 * [20*2 + 3] = 1000 + 172 = <b>1172</b>`.</div>"
                    ),
                },
                {
                    "name": "7.2 Searching & Sorting Summary",
                    "priority": "MIMP",
                    "body_html": (
                        "<table>"
                        "<tr><th>Algorithm</th><th>Prerequisite &amp; Method</th><th>Worst Complexity</th><th>Exam Highlight</th></tr>"
                        "<tr><td><b>Linear Search</b></td><td>Sorted OR Unsorted; checks sequentially</td><td><code>O(n)</code></td><td>Simple; no sorting needed</td></tr>"
                        "<tr><td><b>Binary Search</b></td><td><b>STRICTLY SORTED</b>; halves using `mid = (low+high)/2`</td><td><code>O(log<sub>2</sub> n)</code></td><td>1024 items checked in &le;10 steps</td></tr>"
                        "<tr><td><b>Bubble / Selection / Insertion Sort</b></td><td>Adjacent swap / Min pick / Card shift (`n-1` passes)</td><td><code>O(n<sup>2</sup>)</code></td><td>Selection = min swaps (`n-1`); Insertion best on nearly sorted</td></tr>"
                        "</table>"
                    ),
                },
            ],
        },
        # ---------------- CH 08 ----------------
        {
            "cid": 8,
            "title": "Stacks (LIFO, Array/Linked Stack & Postfix)",
            "ncert_code": "SCERT XII Unit 2 (Data Structures)",
            "subtitle": "Static & Dynamic Stack, PUSH/POP, Overflow/Underflow & Infix-to-Postfix Conversion",
            "summary_topics": "LIFO TOP=-1, Array vs Linked Stack, Underflow/Overflow, Infix->Postfix & Eval",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "8.1 Stack Implementation & Postfix Conversion Rules",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Stack (LIFO)')}:</b> Both `PUSH` and `POP` occur at `TOP`. Initialize array `TOP = -1`. Empty check: `TOP == -1` (Underflow if popping); Full check: `TOP == SIZE - 1` (Overflow).</li>"
                        f"<li><b>Linked Stack:</b> Insert &amp; delete at `TOP` head pointer in `O(1)` using `new Node` — grows dynamically!</li>"
                        f"<li><b>{kw('Postfix Conversion & Eval')}:</b> No parentheses needed! Evaluate left-to-right: push operands; on operator `op`, pop `B` (top) then `A`, push `A op B`!</li>"
                        "</ul>"
                    ),
                    "svg": svg_12_stack_queue(),
                },
            ],
        },
        # ---------------- CH 09 ----------------
        {
            "cid": 9,
            "title": "Queues & Circular Queues in C++",
            "ncert_code": "SCERT XII Unit 2 (Data Structures)",
            "subtitle": "FIFO Front/Rear, Linear Queue Limitation & Circular Queue Modulo Wrap-Around",
            "summary_topics": "FIFO Front/Rear, Enqueue/Dequeue, Circular (rear+1)%N, Deque",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "9.1 Linear Queue vs Circular Queue & Linked Queue",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Queue (FIFO)')}:</b> Insert (`Enqueue`) at `REAR`; delete (`Dequeue`) from `FRONT`. Empty when `front == -1` or `front > rear`.</li>"
                        f"<li><b>Linear Array Problem:</b> After several deletions, front slots sit empty while `rear == SIZE - 1` falsely blocks inserts!</li>"
                        f"<li><b>{kw('Circular Queue Fix')}:</b> Advance pointers using modulo: `rear = (rear + 1) % SIZE` and `front = (front + 1) % SIZE`. Queue Full when `(rear + 1) % SIZE == front`!</li>"
                        "</ul>"
                        + "<div class='ex-box'><b>Daily-Life Example:</b> Cars driving around a circular roundabout reuse vacated lanes continuously (<b>Circular Queue</b>), unlike a dead-end street (<b>Linear Array Queue</b>)!</div>"
                    ),
                },
            ],
        },
        # ---------------- CH 10 ----------------
        {
            "cid": 10,
            "title": "Relational Database, Keys, Normalization & SQL",
            "ncert_code": "SCERT XII Unit 3 (08 Marks)",
            "subtitle": "Relational Model, Keys, 1NF / 2NF / 3NF Normalization & Full MySQL/SQL Queries",
            "summary_topics": "Degree/Cardinality, Candidate/PK/FK, 1NF/2NF/3NF, DDL/DML, GROUP BY/HAVING/Joins",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "10.1 Relational Model, Keys & Normalization (1NF, 2NF, 3NF)",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Relational Terms:</b> Relation = Table, Tuple = Row, Attribute = Column, {kw('Degree')} = No. of Columns, {kw('Cardinality')} = No. of Rows.</li>"
                        f"<li><b>Database Keys:</b> {kw('Primary Key')} (Unique + NOT NULL), {kw('Candidate Key')} (all minimal unique sets), {kw('Alternate Key')} (`Candidate - 1`), {kw('Foreign Key')} (enforces Referential Integrity).</li>"
                        "</ul>"
                        "<table>"
                        "<tr><th>Normal Form</th><th>Rule / Dependency Eliminated</th><th>Simple Condition Check</th></tr>"
                        "<tr><td><b>1NF</b></td><td><b>Atomic values only</b> (no multi-valued cells)</td><td>Every cell holds 1 single value</td></tr>"
                        "<tr><td><b>2NF</b></td><td>1NF + <b>No Partial Dependency</b></td><td>Non-key attributes depend on FULL Candidate Key</td></tr>"
                        "<tr><td><b>3NF</b></td><td>2NF + <b>No Transitive Dependency</b></td><td>No non-key attribute determines another non-key attribute!</td></tr>"
                        "</table>"
                    ),
                },
                {
                    "name": "10.2 SQL Commands, Wildcards, Aggregates & Joins",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('DDL vs DML')}:</b> DDL (`CREATE`, `ALTER`, `DROP`) changes table schema; DML (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) edits data rows (`DELETE` keeps structure; `DROP` deletes everything).</li>"
                        f"<li><b>Key Filters:</b> `WHERE Marks BETWEEN 60 AND 80` (inclusive), `LIKE '_a%'` (`_`=1 char, `%`=0+ chars), `IS NULL` (never `= NULL`!).</li>"
                        f"<li><b>{kw('GROUP BY & HAVING')}:</b> `COUNT(*)` counts NULLs while `COUNT(col)/AVG/SUM` ignore NULLs; `HAVING` filters groups AFTER `GROUP BY`.</li>"
                        "</ul>"
                        + codeblk("SELECT Dept, COUNT(*), AVG(Salary) FROM Emp\nWHERE Salary > 20000 GROUP BY Dept HAVING COUNT(*) >= 3;", "Groups qualifying high-salary employees by dept", lang="SQL")
                    ),
                },
            ],
        },
        # ---------------- CH 11 ----------------
        {
            "cid": 11,
            "title": "Boolean Algebra, Duality, De Morgan & K-Maps",
            "ncert_code": "SCERT XII Unit 4 (08 Marks)",
            "subtitle": "Postulates, Principle of Duality, SOP/POS, 2/3/4-Var K-Map Grouping & Universal Gates",
            "summary_topics": "Duality Principle, Absorption/Consensus, Minterm/Maxterm, 3/4-Var K-Map Reduction",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "11.1 Laws of Boolean Algebra, Principle of Duality & Canonical Forms",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>{kw('Principle of Duality')}:</b> Swap every `+` &harr; `·` and `0` &harr; `1` cleanly (e.g., `X + 0 = X` dual is `X · 1 = X`; `X + X' = 1` dual is `X · X' = 0`).</li>"
                        f"<li><b>Key Reduction Laws:</b> {kw('Absorption')}: `A + A·B = A` and `A·(A + B) = A`; {kw('Distributive')}: `A + B·C = (A+B)(A+C)`; {kw('Redundancy')}: `A + A'B = A + B`.</li>"
                        f"<li><b>{kw('SOP (Sum of Products) vs POS (Product of Sums)')}:</b> SOP sums Minterms (`m`, output `1`, unprimed=1, primed=0); POS multiplies Maxterms (`M`, output `0`, unprimed=0, primed=1)!</li>"
                        f"<li><b>Minterm + Maxterm:</b> For `n` Boolean variables, there are `2<sup>n</sup>` rows; Maxterm `M<sub>i</sub> = (m<sub>i</sub>)'`.</li>"
                        "</ul>"
                    ),
                },
                {
                    "name": "11.2 Karnaugh Map (K-Map) Simplification Rules",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li>Label rows/columns strictly in {kw('Gray Code (`00, 01, 11, 10`)')} so adjacent cells differ by ONLY 1 bit!</li>"
                        f"<li>Always form the LARGEST valid rectangular groups of powers of 2 (`8` Octet &gt; `4` Quad &gt; `2` Pair &gt; `1` isolated). Edges wrap around!</li>"
                        f"<li>In `F = &Sigma;(1, 3, 5, 7)`: `m1, m3, m5, m7` form a 4-cell Quad simplifying straight to <b>`C`</b>!</li>"
                        "</ul>"
                    ),
                    "svg": svg_scert12_kmap_3var(),
                },
            ],
        },
        # ---------------- CH 12 ----------------
        {
            "cid": 12,
            "title": "Communication, Networks, Protocols & Security",
            "ncert_code": "SCERT XII Unit 5 (08 Marks)",
            "subtitle": "LAN/MAN/WAN, Guided/Wireless Media, Devices, Topologies, Protocols & Cyber Security",
            "summary_topics": "Switching, Fiber/Radio/Microwave, Switch/Router/Gateway, Topologies, HTTP/FTP/Virus",
            "priority": "MIMP",
            "topics": [
                {
                    "name": "12.1 Networks, Switching, Transmission Media & Devices",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Types &amp; Switching:</b> PAN (~10m), LAN (Campus), MAN (City), WAN (Internet). {kw('Packet Switching')} shares bandwidth dynamically vs dedicated Circuit Switching.</li>"
                        f"<li><b>Media:</b> Optical Fiber (fastest, EMI-immune light total internal reflection) vs Twisted Pair/Coax; Wireless Radio (wall-penetrating) vs Microwave/IR (line-of-sight).</li>"
                        f"<li><b>Devices:</b> {kw('Switch')} (smart MAC forwarding per port — beats dumb Hub), {kw('Repeater')} (signal boost &gt;100m), {kw('Router')} (IP path selection across LANs/WAN), {kw('Gateway')} (dissimilar protocol translator).</li>"
                        "</ul>"
                    ),
                    "svg": svg_12_topologies(),
                },
                {
                    "name": "12.2 Web Protocols, Addressing & Cyber Security",
                    "priority": "MIMP",
                    "body_html": (
                        "<ul class='pts'>"
                        f"<li><b>Addresses:</b> MAC = 48-bit physical NIC hardware hex; IPv4 = 32-bit (`0–255` octets); DNS resolves domains to IP addresses.</li>"
                        f"<li><b>Protocols:</b> `TCP/IP`, `HTTP`/`HTTPS` (SSL encrypted), `FTP` (file transfer), `PPP`, `SMTP` (send email), `POP3` (receive email), `VoIP` (voice calls over IP).</li>"
                        f"<li><b>Security:</b> {kw('Virus')} (needs host) vs {kw('Worm')} (standalone network replicator) vs {kw('Trojan')} (disguised app); {kw('Firewall')} filters unsafe traffic; {kw('Indian IT Act 2000')} governs cyber offences.</li>"
                        "</ul>"
                    ),
                },
            ],
        },
    ]

    spec = {
        "out_dir": SCERT_DIR,
        "book_series": "SCERT",
        "pdf_filename": "SCERT_12th.pdf",
        "class_label": "Class XII",
        "banner_top_left": "BPSC TRE 4.0 (PGT CS) & BSEB BIHAR BOARD  •  SCERT CLASS XII COMPLETE NOTES",
        "banner_pill": "12 OFFICIAL SCERT CHAPTERS (UNITS 1–5) • MIMP & IMP MARKED",
        "title": "SCERT Bihar (BSEB) Class 12 Computer Science — Complete Notes",
        "subtitle": "C++ OOP, Inheritance, Pointers, fstream Files, Stacks/Queues/Sorting, DBMS/Normalization/SQL, K-Maps & Networks",
        "kpi1": "SCERT BSEB Class XII",
        "kpi4": "OOP + DS + K-Map + SQL",
        "header_label": "BPSC TRE 4.0  |  BSEB SCERT Class 12 Computer Science Notes (Units 1–5)",
        "footer_label": "BPSC TRE 4.0 & BSEB Computer Science  |  SCERT Class 12th Notes  |  Rajkumar Sharma",
        "toc_root_title": "SCERT Class 12 Computer Science — Complete Notes",
        "chapters": chapters,
    }
    out_p, pages, toc_n = render_notes_pdf(spec)
    print(f"BUILT: {out_p} | pages={pages} | toc={toc_n}")


if __name__ == "__main__":
    build_scert12_notes()
