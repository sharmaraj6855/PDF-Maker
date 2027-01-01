"""
Build & Audit All 5 Practice Model Papers for BPSC TRE 4.0 Part III (Computer Science-80).
Output folder:
  f:/PDF Maker/BPSC TRE 4.0/Part III (Computer Science-80)/Model_Paper/Model_Paper_01..05.pdf
"""
from __future__ import annotations

import os
import re
import sys

import fitz

ROOT = r"f:\PDF Maker"
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

from gs_model_paper_engine import render_model_paper_pdf
from cs_models_data_1_2 import (
    D_OPT,
    E_OPT,
    _sec,
    build_paper_01,
    build_paper_02,
    make_cs_paper,
)
from cs_models_data_3_4 import build_paper_03, build_paper_04

OUT_DIR = os.path.join(ROOT, "BPSC TRE 4.0", "Part III (Computer Science-80)", "Model_Paper", "Part III")
VERIFY_DIR = os.path.join(ROOT, "temp", "verify_cs_models")


def build_paper_05(out_dir: str) -> dict:
    sections = [
        _sec("A", "Programming (C, C++, Java, Python) & OOP", "Sec A: Prog/OOP (Q1-14)", "MIMP",
             "Grand Revision: Pointers, Switch, C++/Java Semantics & Pythonic Idioms", [
                 (1, "MIMP", "C Double Pointer",
                  "What is the output of C code: <span class='expr'>int x = 5, *p = &amp;x, **q = &amp;p; **q = 20; printf(\"%d\", x);</span>?",
                  ["5", "20", "Compile error", D_OPT, E_OPT], 1,
                  "q points to p, which points to x; dereferencing twice (**q = 20) directly modifies x to 20."),
                 (2, "MIMP", "C Switch Case",
                  "What does <span class='expr'>int x = 2; switch(x){ case 1: x+=1; case 2: x+=2; case 3: x+=3; break; default: x+=10; } printf(\"%d\", x);</span> print?",
                  ["4", "7", "17", D_OPT, E_OPT], 1,
                  "Execution jumps to case 2 (x = 4), falls through without break into case 3 (x = 7), and exits at break."),
                 (3, "IMP", "C typedef & enum",
                  "By default, if an <span class='expr'>enum Status { FAIL, PASS = 5, WAIT };</span> is declared in C, what integer value does <span class='expr'>WAIT</span> receive?",
                  ["1", "6", "5", D_OPT, E_OPT], 1,
                  "Unassigned first enumerator FAIL is 0; PASS is explicitly 5; subsequent unassigned WAIT increments by 1 -> 6."),
                 (4, "MIMP", "C++ this Pointer",
                  "Which C++ member functions do NOT receive an implicit <span class='expr'>this</span> pointer?",
                  ["Virtual member functions", "Static member functions", "Const member functions", D_OPT, E_OPT], 1,
                  "Static member functions belong to the class as a whole rather than any object instance, so they have no 'this' pointer."),
                 (5, "MIMP", "C++ Copy Constructor",
                  "When is a C++ Copy Constructor automatically invoked?",
                  ["Passing an object by value to a function", "Initializing a new object from an existing object of same type", "Returning a local object by value (pre-elision semantics)", D_OPT, E_OPT], 3,
                  "All three contexts logically invoke the copy constructor (and passing/initializing certainly do) -> (D) More than one of the above!"),
                 (6, "IMP", "Java Access Specifiers",
                  "Which Java access modifier permits visibility inside the SAME class, SAME package, AND subclasses in OTHER packages?",
                  ["private", "default (package-private)", "protected", D_OPT, E_OPT], 2,
                  "protected exposes members to same package plus external subclasses; private is class-only; default is package-only."),
                 (7, "MIMP", "Overloading vs Overriding",
                  "Method Overriding in Java/C++ requires:",
                  ["Different method name and static binding", "Same signature in subclass and runtime dynamic dispatch", "Different return type only without inheritance", D_OPT, E_OPT], 1,
                  "Overriding redefines an inherited superclass method using the identical signature and resolves dynamically at runtime."),
                 (8, "IMP", "Java Garbage Collection",
                  "In Java, which JVM subsystem automatically reclaims heap memory occupied by unreachable objects?",
                  ["Manual free() call", "Garbage Collector (GC)", "Destructor ~Class()", D_OPT, E_OPT], 1,
                  "Java's JVM Garbage Collector tracks object reachability from GC roots and automatically frees unreachable heap objects."),
                 (9, "MIMP", "Python Lambda",
                  "What is the output of <span class='expr'>list(map(lambda x: x*2, [1, 3, 5]))</span> in Python 3?",
                  ["[1, 3, 5, 1, 3, 5]", "[2, 6, 10]", "(2, 6, 10)", D_OPT, E_OPT], 1,
                  "map applies lambda x: x*2 element-wise to [1, 3, 5], producing [2, 6, 10] when materialized via list()."),
                 (10, "MIMP", "Python Sets",
                  "What does set intersection <span class='expr'>{1, 2, 3} &amp; {2, 3, 4}</span> evaluate to in Python?",
                  ["{1, 2, 3, 4}", "{2, 3}", "{1, 4}", D_OPT, E_OPT], 1,
                  "& computes set intersection of common elements: {2, 3}."),
                 (11, "IMP", "Python Unpacking",
                  "Given <span class='expr'>x, *y, z = [10, 20, 30, 40, 50]</span>, what value is assigned to <span class='expr'>y</span>?",
                  ["20", "[20, 30, 40]", "(20, 30, 40)", D_OPT, E_OPT], 1,
                  "Extended iterable unpacking *y captures all middle elements into a list: [20, 30, 40]."),
                 (12, "IMP", "Python Shallow Copy",
                  "Using <span class='expr'>b = a.copy()</span> on nested list <span class='expr'>a = [[1, 2], [3, 4]]</span> creates a:",
                  ["Deep copy duplicating inner lists", "Shallow copy sharing inner list references", "Syntax error", D_OPT, E_OPT], 1,
                  "list.copy() copies only the outer container; inner mutable objects remain shared unless copy.deepcopy() is used."),
                 (13, "MIMP", "Exception Handling",
                  "In Python/Java/C++, catching a specific derived exception BEFORE a general base exception ensures:",
                  ["Compilation fails", "Specific handler executes instead of being shadowed by base handler", "Memory leaks", D_OPT, E_OPT], 1,
                  "Catch blocks match top-to-bottom; putting specific exception classes first avoids unreachable specialized catch blocks."),
                 (14, "IMP", "Linker & Loader",
                  "Which system software combines multiple compiled object files and library routines into a single executable binary?",
                  ["Assembler", "Linker", "Interpreter", D_OPT, E_OPT], 1,
                  "The Linker resolves external symbol references across object modules and static libraries; the Loader maps the executable into RAM."),
             ]),
        _sec("B", "Data Structures & Algorithms", "Sec B: DSA (Q15-26)", "MIMP",
             "Row-Major Offset, BST Skew, Prefix Eval, Graph Edges, Tries & NP", [
                 (15, "MIMP", "BST Worst Case",
                  "If <span class='expr'>n</span> keys are inserted into an initially empty Binary Search Tree (unbalanced) in strictly ASCENDING order, search complexity becomes:",
                  ["O(log n)", "O(n)", "O(1)", D_OPT, E_OPT], 1,
                  "Sorted insertions degenerate an unbalanced BST into a right-skewed chain of height n - 1 -> O(n) worst-case search."),
                 (16, "MIMP", "Binary Search Precond.",
                  "To apply Binary Search on an array of elements directly, the array MUST be:",
                  ["Stored in a linked list", "Sorted in monotonic order with O(1) random access", "Strictly balanced tree", D_OPT, E_OPT], 1,
                  "Binary Search requires sorted order and constant-time midpoint indexing (array), failing on singly linked lists in O(log n)."),
                 (17, "MIMP", "Prefix Evaluation",
                  "Evaluate the prefix arithmetic expression: <span class='expr'>+ * 2 3 - 8 4</span>.",
                  ["9", "10", "12", D_OPT, E_OPT], 1,
                  "Right-to-left scan: 8 - 4 = 4; 2 * 3 = 6; finally 6 + 4 = 10."),
                 (18, "MIMP", "Array Addressing",
                  "A 0-indexed integer array <span class='expr'>A[5][4]</span> starts at base address <span class='expr'>1000</span> (each int = <span class='expr'>4 bytes</span>). In Row-Major order, address of <span class='expr'>A[2][3]</span> is:",
                  ["1032", "1044", "1056", D_OPT, E_OPT], 1,
                  "Row-Major offset = Base + ((i * cols) + j) * size = 1000 + (2*4 + 3)*4 = 1000 + 11*4 = 1044."),
                 (19, "IMP", "Circular Linked List",
                  "What distinguishes a Circular Linked List from a standard linear Singly Linked List?",
                  ["Every node has three pointers", "The last node's next pointer refers back to the head node instead of NULL", "It cannot be traversed", D_OPT, E_OPT], 1,
                  "In a circular linked list, tail->next == head, simplifying round-robin traversal with no NULL sentinel at the end."),
                 (20, "MIMP", "Priority Queue",
                  "Which data structure is most commonly used in standard libraries to implement an efficient Priority Queue with O(log n) insert and extract-max/min?",
                  ["Unsorted array", "Binary Heap", "Doubly linked list", D_OPT, E_OPT], 1,
                  "Binary Heap supports O(log n) push/pop and O(1) peek using compact array indexing."),
                 (21, "IMP", "In-place Stability",
                  "Which comparison-based sorting algorithm is BOTH In-Place (O(1) extra space) AND Stable?",
                  ["Heap Sort", "Insertion Sort", "Quick Sort", D_OPT, E_OPT], 1,
                  "Insertion Sort shifts strictly larger elements right, preserving equal-key order using O(1) auxiliary space (Heap & standard QuickSort are unstable)."),
                 (22, "MIMP", "Linear Probing Trace",
                  "A hash table has <span class='expr'>10</span> slots (0..9) using <span class='expr'>h(k) = k mod 10</span> and Linear Probing. Inserting keys <span class='expr'>12, 22, 32</span> sequentially places <span class='expr'>32</span> at index:",
                  ["2", "3", "4", D_OPT, E_OPT], 2,
                  "12 -> slot 2; 22 hashes to 2 (occupied) -> slot 3; 32 hashes to 2 (occupied), checks 3 (occupied), lands at slot 4."),
                 (23, "IMP", "DFS & Applications",
                  "Depth-First Search (DFS) naturally uses which auxiliary structure (explicitly or via recursion) and is ideal for cycle detection / topological sort?",
                  ["Queue", "Stack", "Hash Set only", D_OPT, E_OPT], 1,
                  "DFS tracks frontier depth via a Stack (or call stack), tracking back-edges for cycle detection and finish times for topological ordering."),
                 (24, "MIMP", "Complete Graph",
                  "How many edges does a simple undirected Complete Graph <span class='expr'>K_6</span> with 6 vertices contain?",
                  ["12", "15", "30", D_OPT, E_OPT], 1,
                  "A simple complete graph on n vertices has n(n - 1)/2 edges: 6 * 5 / 2 = 15."),
                 (25, "IMP", "Connected Graph",
                  "What is the MINIMUM number of edges required for an undirected graph with <span class='expr'>V</span> vertices to be connected?",
                  ["V", "V - 1", "V / 2", D_OPT, E_OPT], 1,
                  "A minimally connected graph without cycles is a spanning tree having exactly V - 1 edges."),
                 (26, "IMP", "Dynamic Programming",
                  "Which algorithmic paradigm stores solutions to overlapping subproblems (memoization or tabulation) to avoid redundant recomputation?",
                  ["Divide and Conquer", "Dynamic Programming", "Randomized Search", D_OPT, E_OPT], 1,
                  "Dynamic Programming applies when a problem exhibits Optimal Substructure AND Overlapping Subproblems."),
             ]),
        _sec("C", "Operating Systems", "Sec C: OS (Q27-36)", "MIMP",
             "LRU Trace, Convoy Effect, Round Robin, Deadlock Recovery, RAID & Kernel", [
                 (27, "MIMP", "LRU Trace",
                  "Given page reference string <span class='expr'>7, 0, 1, 2, 0, 3, 0, 4</span> with <span class='expr'>3</span> frames (initially empty), how many page faults occur under LRU?",
                  ["5", "6", "7", D_OPT, E_OPT], 1,
                  "Misses occur on 7, 0, 1, 2 (evicts 7), 3 (evicts 1), and 4 (evicts 2); both 0 references are hits -> 6 page faults."),
                 (28, "MIMP", "Kernel Architecture",
                  "In a Monolithic Kernel (e.g., traditional Unix/Linux) compared to a Microkernel, where do file systems and device drivers execute?",
                  ["User space via IPC messages", "Kernel address space", "BIOS ROM", D_OPT, E_OPT], 1,
                  "Monolithic kernels run core services, file systems, and drivers in privileged kernel space for speed; microkernels push drivers to user space."),
                 (29, "MIMP", "FCFS Convoy Effect",
                  "When short CPU-bound processes get stuck waiting behind one huge CPU-bound job in First-Come First-Served (FCFS) scheduling, this phenomenon is called:",
                  ["Belady's anomaly", "Convoy effect", "Deadlock", D_OPT, E_OPT], 1,
                  "Convoy effect degrades average waiting time dramatically under non-preemptive FCFS."),
                 (30, "MIMP", "Round Robin Numerical",
                  "Two processes arrive at t=0: P1(Burst=4 ms), P2(Burst=2 ms). Under Round Robin with Time Quantum <span class='expr'>q = 2 ms</span>, what is the AVERAGE Waiting Time?",
                  ["1.0 ms", "2.0 ms", "3.0 ms", D_OPT, E_OPT], 1,
                  "Gantt: P1(0-2), P2(2-4 -> done, WT=2), P1(4-6 -> done, CT=6, WT=6-4=2). Average WT = (2 + 2) / 2 = 2.0 ms."),
                 (31, "IMP", "Dispatcher Latency",
                  "The time taken by the OS Dispatcher to stop one process and start running another process is specifically called:",
                  ["Turnaround time", "Dispatch latency", "Seek time", D_OPT, E_OPT], 1,
                  "Dispatch latency covers context switch saving/loading plus switching to user mode and jumping to restart location."),
                 (32, "MIMP", "Mutex vs Semaphore",
                  "Which key property distinguishes a Mutex lock from a general Binary Semaphore?",
                  ["Mutex supports 10 simultaneous threads", "Mutex has strict Ownership—only the thread that locked it can unlock it", "Semaphore cannot be initialized to 1", D_OPT, E_OPT], 1,
                  "A Mutex enforces ownership (lock/unlock by same thread), whereas any thread/ISR can signal V() on a semaphore."),
                 (33, "IMP", "Segmentation + Paging",
                  "Why does Segmentation naturally match a programmer's view of memory while Paging matches hardware physical frames?",
                  ["Segmentation uses fixed 1 KB blocks", "Segmentation divides logical code/stack/heap modules; Paging breaks physical memory into fixed-size frames", "Paging requires variable blocks", D_OPT, E_OPT], 1,
                  "Segments match logical variable-sized program units; fixed-size pages eliminate external fragmentation in physical RAM."),
                 (34, "IMP", "Spooling",
                  "Allowing multiple slow printer jobs to be queued simultaneously onto fast disk buffers before printing one-by-one is called:",
                  ["Paging", "SPOOLing (Simultaneous Peripheral Operations On-Line)", "Thrashing", D_OPT, E_OPT], 1,
                  "Spooling overlaps CPU/disk I/O with slow peripheral devices using intermediate disk buffers."),
                 (35, "IMP", "RAID Levels",
                  "Which RAID level provides Disk Mirroring (100% redundancy, high read performance) using at least 2 drives without parity computation?",
                  ["RAID 0 (Striping)", "RAID 1 (Mirroring)", "RAID 5 (Distributed Parity)", D_OPT, E_OPT], 1,
                  "RAID 1 writes identical copies onto mirrored pairs; RAID 0 stripes with zero fault tolerance; RAID 5 distributes parity across >=3 disks."),
                 (36, "IMP", "Booting & BIOS/UEFI",
                  "What is the immediate role of the Bootstrap Loader stored in ROM/firmware during cold boot?",
                  ["Compile C programs", "Initialize hardware (POST) and load the OS kernel into main memory", "Defragment SSD sectors", D_OPT, E_OPT], 1,
                  "Firmware runs POST and launches the bootloader (e.g., GRUB) which loads the OS kernel into RAM."),
             ]),
        _sec("D", "Computer Networks", "Sec D: Networks (Q37-46)", "MIMP",
             "IPv4 Classes, Subnet Carving, Congestion, DNS Hierarchy, Protocols & Security", [
                 (37, "MIMP", "IPv4 Class Ranges",
                  "What is the first-octet decimal range and default subnet mask of a Class B IPv4 address?",
                  ["1–126 and 255.0.0.0", "128–191 and 255.255.0.0", "192–223 and 255.255.255.0", D_OPT, E_OPT], 1,
                  "Class A: 1–126 (/8); Class B: 128–191 (/16 -> 255.255.0.0); Class C: 192–223 (/24)."),
                 (38, "MIMP", "Subnet Carving",
                  "How many equal <span class='expr'>/27</span> subnets can be created from one <span class='expr'>192.168.5.0/24</span> Class C network, and how many usable hosts are per subnet?",
                  ["4 subnets, 62 hosts each", "8 subnets, 30 hosts each", "16 subnets, 14 hosts each", D_OPT, E_OPT], 1,
                  "3 borrowed bits (27 - 24 = 3) create 2^3 = 8 subnets; 5 remaining host bits give 2^5 - 2 = 30 usable hosts per subnet."),
                 (39, "MIMP", "Loopback IPv4",
                  "Which IPv4 address range is reserved for local Loopback self-testing (e.g., ping 127.0.0.1)?",
                  ["192.168.0.0/16", "127.0.0.0/8", "169.254.0.0/16", D_OPT, E_OPT], 1,
                  "127.0.0.0/8 is reserved for loopback (169.254.0.0/16 is APIPA link-local auto-configuration)."),
                 (40, "IMP", "NAT & PAT",
                  "Which mechanism enables thousands of private LAN devices to share a single public IPv4 address by tracking TCP/UDP port numbers?",
                  ["ARP", "NAT / PAT (Port Address Translation)", "ICMP", D_OPT, E_OPT], 1,
                  "NAPT/PAT maps private (IP, port) pairs onto unique ports of the router's public IP address."),
                 (41, "MIMP", "Transport Protocols",
                  "Which applications typically prefer UDP over TCP because minimal latency outweighs guaranteed retransmission?",
                  ["Live VoIP audio / video conferencing", "DNS queries", "Online multiplayer fast-twitch telemetry", D_OPT, E_OPT], 3,
                  "VoIP, DNS lookups, and real-time gaming telemetry all leverage UDP's low overhead -> (D) More than one of the above!"),
                 (42, "IMP", "ICMP Protocol",
                  "Diagnostic network utilities <span class='expr'>ping</span> and <span class='expr'>traceroute</span> rely primarily on which Network-layer control protocol?",
                  ["SNMP", "ICMP", "FTP", D_OPT, E_OPT], 1,
                  "ping sends ICMP Echo Request/Reply; traceroute elicits ICMP Time Exceeded messages by incrementing TTL."),
                 (43, "IMP", "DHCP DORA",
                  "In DHCP dynamic IP assignment, what are the 4 standard broadcast/unicast steps in chronological order?",
                  ["Accept -> Offer -> Request -> Discover", "Discover -> Offer -> Request -> Acknowledge (DORA)", "SYN -> SYN-ACK -> ACK -> FIN", D_OPT, E_OPT], 1,
                  "DORA: Client broadcasts DHCPDISCOVER, server responds DHCPOFFER, client sends DHCPREQUEST, server confirms DHCPACK."),
                 (44, "MIMP", "Error Detection",
                  "To guarantee DETECTION of up to <span class='expr'>d</span> single-bit errors in a codeword block, the minimum Hamming Distance <span class='expr'>d_min</span> must be at least:",
                  ["d", "d + 1", "2d + 1", D_OPT, E_OPT], 1,
                  "Detection of up to d errors needs d_min >= d + 1; CORRECTION of up to t errors requires d_min >= 2t + 1."),
                 (45, "IMP", "Firewall & VPN",
                  "Which technology creates an encrypted secure tunnel over an untrusted public network such as the Internet?",
                  ["Hub", "VPN (Virtual Private Network)", "Repeater", D_OPT, E_OPT], 1,
                  "VPN protocols (IPsec, WireGuard, OpenVPN) encapsulate and encrypt packets across public networks."),
                 (46, "IMP", "Nyquist vs Shannon",
                  "Given a noiseless channel of bandwidth <span class='expr'>B = 3000 Hz</span> carrying <span class='expr'>L = 4</span> signal levels, Nyquist's maximum data rate is:",
                  ["6000 bps", "12000 bps", "24000 bps", D_OPT, E_OPT], 1,
                  "Nyquist capacity = 2 * B * log2(L) = 2 * 3000 * log2(4) = 6000 * 2 = 12000 bps."),
             ]),
        _sec("E", "Database Management System & SQL", "Sec E: DBMS & SQL (Q47-58)", "MIMP",
             "Candidate Keys, Joins, Group By, Triggers, Recovery Logs & Concurrency", [
                 (47, "MIMP", "Normal Form Guarantee",
                  "If a relation in 1NF has ONLY single-attribute candidate keys (no composite candidate key exists), it is guaranteed to be in at least:",
                  ["1NF only (may fail 2NF)", "2NF (Second Normal Form)", "BCNF", D_OPT, E_OPT], 1,
                  "Partial dependency can only occur on a proper subset of a composite key; with single-attribute keys, 2NF is automatically satisfied."),
                 (48, "MIMP", "SQL Outer Join",
                  "Which SQL join returns ALL rows from the LEFT table plus matching rows from the RIGHT table, filling unmatched right columns with <span class='expr'>NULL</span>?",
                  ["INNER JOIN", "LEFT OUTER JOIN", "CROSS JOIN", D_OPT, E_OPT], 1,
                  "LEFT OUTER JOIN preserves every row of the left relation and inserts NULLs where no right match exists."),
                 (49, "MIMP", "SQL Aggregation",
                  "Which clause executes FIRST logically in an SQL SELECT evaluation pipeline?",
                  ["ORDER BY", "FROM / JOIN", "SELECT", D_OPT, E_OPT], 1,
                  "Logical SQL evaluation order: FROM/JOIN -> WHERE -> GROUP BY -> HAVING -> SELECT -> DISTINCT -> ORDER BY -> LIMIT."),
                 (50, "MIMP", "Primary vs Unique Key",
                  "In standard SQL, how do a <span class='expr'>PRIMARY KEY</span> constraint and a <span class='expr'>UNIQUE</span> constraint differ?",
                  ["PRIMARY KEY allows multiple NULLs; UNIQUE rejects NULLs", "A table allows only ONE PRIMARY KEY (disallowing NULLs), whereas multiple UNIQUE constraints may exist (typically permitting NULL)", "Both disallow integer types", D_OPT, E_OPT], 1,
                  "Each table has at most one PRIMARY KEY (implicitly UNIQUE + NOT NULL), while multiple UNIQUE columns can enforce alternate keys."),
                 (51, "IMP", "SQL BETWEEN",
                  "In SQL, condition <span class='expr'>WHERE marks BETWEEN 60 AND 80</span> is equivalent to:",
                  ["marks > 60 AND marks < 80", "marks >= 60 AND marks <= 80", "marks = 60 OR marks = 80", D_OPT, E_OPT], 1,
                  "SQL BETWEEN is closed-interval inclusive of both lower and upper boundaries."),
                 (52, "IMP", "SQL Triggers",
                  "A stored database program that fires AUTOMATICALLY in response to <span class='expr'>INSERT</span>, <span class='expr'>UPDATE</span>, or <span class='expr'>DELETE</span> events on a table is called a:",
                  ["Cursor", "Trigger", "Index", D_OPT, E_OPT], 1,
                  "Triggers enforce complex audit trails, derived updates, or integrity checks automatically upon DML events."),
                 (53, "MIMP", "Recovery WAL",
                  "Write-Ahead Logging (WAL) in DBMS recovery enforces which strict rule before dirty data pages reach disk?",
                  ["Delete old checkpoints first", "Log records describing the change must be flushed to stable log storage BEFORE updating the database page on disk", "Commit before acquiring locks", D_OPT, E_OPT], 1,
                  "WAL ensures UNDO (and REDO) records exist safely on disk before modified data pages overwrite stable storage."),
                 (54, "IMP", "Checkpoints",
                  "Why do DBMS recovery managers periodically write Checkpoints to the log?",
                  ["To remove all SQL tables", "To bound crash recovery scan time by flushing dirty buffers and recording active transactions", "To bypass ACID Atomicity", D_OPT, E_OPT], 1,
                  "Checkpoints flush dirty pages to disk so crash recovery only scans back to the latest completed checkpoint rather than the start of time."),
                 (55, "MIMP", "Phantom Read",
                  "A Phantom Read anomaly occurs when a transaction re-executes a range query and finds:",
                  ["Corrupted checksum bytes", "New rows inserted (or deleted) by another committed transaction matching the WHERE predicate", "Null primary key", D_OPT, E_OPT], 1,
                  "Serializable isolation (via index-range/predicate locking) prevents phantom rows; Repeatable Read alone locks existing rows only."),
                 (56, "IMP", "Dependency Preservation",
                  "While BCNF always guarantees a lossless-join decomposition, which normal form guarantees BOTH lossless join AND dependency preservation for any relation?",
                  ["1NF only", "3NF (Third Normal Form)", "5NF only", D_OPT, E_OPT], 1,
                  "Every relation has a 3NF decomposition that is both lossless-join and dependency-preserving; BCNF cannot always preserve all FDs."),
                 (57, "IMP", "Hashing & Indexing",
                  "Which type of database index stores the actual data rows on disk physically sorted according to the search key?",
                  ["Secondary non-clustered index", "Clustered index", "Bitmap index only", D_OPT, E_OPT], 1,
                  "A Clustered Index defines the physical sort order of table records (at most 1 per table), unlike secondary indexes."),
                 (58, "IMP", "NoSQL CAP Theorem",
                  "According to Eric Brewer's CAP Theorem, during a Network Partition (P), a distributed database must trade off between:",
                  ["Compression and Encryption", "Consistency (C) and Availability (A)", "SQL and Python", D_OPT, E_OPT], 1,
                  "When partition (P) occurs, distributed nodes must choose between returning linearizable consistent data (CP) or remaining available (AP)."),
             ]),
        _sec("F", "Digital Logic & Computer Organization", "Sec F: DL & COA (Q59-68)", "MIMP",
             "K-Maps, Decoders, Sequential Logic, Memory Hierarchy, DMA & Instructions", [
                 (59, "MIMP", "K-Map Reduction",
                  "For 3 boolean variables <span class='expr'>(A, B, C)</span>, what does the minterm sum <span class='expr'>Sigma m(0, 1, 2, 3)</span> simplify to?",
                  ["A", "A'", "B'", D_OPT, E_OPT], 1,
                  "Minterms 000, 001, 010, 011 cover all four states where A=0 regardless of B and C -> simplifies to A'."),
                 (60, "MIMP", "De Morgan's Law",
                  "By De Morgan's Laws, the Boolean expression <span class='expr'>(A + B')'</span> simplifies cleanly to:",
                  ["A' + B", "A' . B", "A . B'", D_OPT, E_OPT], 1,
                  "(A + B')' = A' . (B')' = A' . B."),
                 (61, "MIMP", "Signed Subtraction",
                  "What is the 4-bit 2's complement representation of decimal <span class='expr'>-6</span>?",
                  ["1001", "1010", "1110", D_OPT, E_OPT], 1,
                  "+6 in 4-bit binary is 0110 -> 1's complement = 1001 -> add 1 = 1010 (-8 + 2 = -6)."),
                 (62, "IMP", "Decoder Logic",
                  "How many output lines does a standard <span class='expr'>4-to-16</span> binary decoder drive active LOW/HIGH for each 4-bit input combination?",
                  ["4", "8", "16", D_OPT, E_OPT], 2,
                  "An n-to-2^n decoder maps n input lines to 2^n mutually exclusive minterm outputs (4 inputs -> 16 outputs)."),
                 (63, "IMP", "Shift Registers",
                  "Which shift register topology shifts bits serially into its input and exposes ALL stored bits simultaneously in parallel at its outputs?",
                  ["SISO", "SIPO (Serial-In Parallel-Out)", "PIPO", D_OPT, E_OPT], 1,
                  "SIPO converts serial bitstreams (e.g., UART/SPI receive line) into parallel byte/word outputs."),
                 (64, "MIMP", "Instruction Formats",
                  "Zero-address instructions (like <span class='expr'>PUSH</span>, <span class='expr'>ADD</span>, <span class='expr'>POP</span>) are characteristic of which CPU organization?",
                  ["General Register organization", "Stack organization", "Accumulator-only organization", D_OPT, E_OPT], 1,
                  "Stack architectures implicitly pop operands from Top-of-Stack (TOS) and push results back, needing zero address fields in ALU ops."),
                 (65, "MIMP", "Associative Memory",
                  "Which hardware memory searches ALL stored entries simultaneously by comparing data tags rather than accessing a numerical index address?",
                  ["Dynamic RAM (DRAM)", "Content Addressable Memory (CAM / Associative Memory)", "Magnetic Tape", D_OPT, E_OPT], 1,
                  "CAM performs parallel key comparison in 1 clock cycle and powers TLBs and fully-associative CPU caches."),
                 (66, "IMP", "Cache Write Policy",
                  "In Cache Write-Back policy compared to Write-Through, main memory is updated ONLY when:",
                  ["Every CPU store instruction executes", "A modified (dirty) cache block is evicted/replaced from cache", "A read hit occurs", D_OPT, E_OPT], 1,
                  "Write-Back tracks modifications via a 'dirty bit' and writes back to RAM only upon eviction, slashing memory bus traffic."),
                 (67, "MIMP", "Pipeline Hazards",
                  "A Data Hazard (Read-After-Write / RAW) in an instruction pipeline occurs when:",
                  ["Two instructions need the same ALU stage simultaneously", "An instruction depends on the computed result of a prior instruction still inside the pipeline", "A conditional branch changes PC", D_OPT, E_OPT], 1,
                  "RAW (true dependency) occurs when a later instruction reads a register before an earlier instruction writes it; solved by operand forwarding/stalls."),
                 (68, "IMP", "Interrupt Priority",
                  "Daisy-chaining multiple I/O interrupt request lines determines device priority based on:",
                  ["Alphabetical device driver names", "Physical electrical proximity along the grant line from CPU", "Random tie-breaking", D_OPT, E_OPT], 1,
                  "Hardware daisy-chaining passes Interrupt Acknowledge sequentially; the device physically closest to the CPU wins first."),
             ]),
        _sec("G", "Software Engineering, Web Tech & Pandas", "Sec G: SE, Web & Pandas (Q69-74)", "IMP",
             "Black-Box Testing, Maintenance, CSS Specificity, CORS/AJAX & Pandas GroupBy", [
                 (69, "MIMP", "Black-Box Testing",
                  "Which software testing methods verify program behavior strictly from external specifications WITHOUT inspecting internal source code?",
                  ["Equivalence Class Partitioning", "Boundary Value Analysis (BVA)", "Branch / Path coverage testing", D_OPT, E_OPT], 3,
                  "Both (A) Equivalence Partitioning and (B) Boundary Value Analysis are Black-Box techniques -> (D) More than one of the above!"),
                 (70, "IMP", "Software Maintenance",
                  "Modifying software to add new user-requested features or adjust to changed operating environments (OS/hardware upgrades) corresponds to:",
                  ["Corrective maintenance", "Perfective and Adaptive maintenance", "Emergency bug hotfix only", D_OPT, E_OPT], 1,
                  "Corrective fixes bugs; Adaptive adjusts to new environments/regulations; Perfective enhances performance/features."),
                 (71, "IMP", "Web / REST APIs",
                  "Which HTTP method is designed to be idempotent AND replaces an existing resource cleanly at a known URI?",
                  ["POST", "PUT", "PATCH", D_OPT, E_OPT], 1,
                  "PUT idempotently updates/replaces the target resource; repeating POST creates duplicate resources."),
                 (72, "IMP", "CSS Selectors",
                  "Among CSS selectors, which carries the HIGHEST specificity weight when styling the same HTML element?",
                  ["Element selector (p)", "Class selector (.card)", "ID selector (#header)", D_OPT, E_OPT], 2,
                  "Specificity hierarchy: Inline styles > ID (#header) > Class/Attribute (.card) > Element/Tag (p)."),
                 (73, "MIMP", "Pandas GroupBy",
                  "In Pandas, which expression computes total salary per department from DataFrame <span class='expr'>df</span>?",
                  ["df.sort_values('Dept')['Sal']", "df.groupby('Dept')['Sal'].sum()", "df['Dept'].drop_duplicates()", D_OPT, E_OPT], 1,
                  "groupby('Dept')['Sal'].sum() implements Split-Apply-Combine aggregation by department."),
                 (74, "IMP", "Pandas Series Index",
                  "Unlike a 1D NumPy ndarray that only uses implicit integer positions, a Pandas <span class='expr'>Series</span> attaches:",
                  ["GPU tensors", "An explicit customizable Index label array aligned during arithmetic", "Automatic SQL triggers", D_OPT, E_OPT], 1,
                  "Pandas Series pairs values with explicit Index labels, enabling label-based alignment across operations."),
             ]),
        _sec("H", "TOC, AI, IoT, Ethics, E-Commerce & Multimedia", "Sec H: Emerging & Core (Q75-80)", "IMP",
             "Regex, CNF, AI Knowledge Rep, IoT Layers, Digital Signatures & Vector Graphics", [
                 (75, "MIMP", "Regular Expressions",
                  "Which language is denoted by the Regular Expression <span class='expr'>(a + b)*</span> over alphabet <span class='expr'>{a, b}</span>?",
                  ["Only non-empty strings starting with a", "The set of ALL finite strings over {a, b} including the empty string epsilon", "Only strings of equal a and b", D_OPT, E_OPT], 1,
                  "Kleene star * permits 0 or more choices from {a, b}, generating Sigma* including the empty string epsilon."),
                 (76, "IMP", "Chomsky Normal Form",
                  "In Chomsky Normal Form (CNF), every non-epsilon Context-Free Grammar production must strictly follow form:",
                  ["A -> aB or A -> a", "A -> BC or A -> a (two non-terminals or one terminal)", "A -> ABC", D_OPT, E_OPT], 1,
                  "CNF productions are strictly binary non-terminals A -> BC or single terminal A -> a (allowing S -> epsilon only if S isn't on RHS)."),
                 (77, "MIMP", "AI Knowledge Rep.",
                  "In AI First-Order Logic and Automated Theorem Proving, which inference rule derives a new clause from two clauses containing complementary literals?",
                  ["Forward chaining only", "Resolution rule", "Hill climbing", D_OPT, E_OPT], 1,
                  "Robinson's Resolution principle combines (P v Q) and (~P v R) to infer (Q v R), forming a refutation-complete proof method."),
                 (78, "IMP", "IoT Security / Sensors",
                  "In the 3-layer IoT architecture, which layer houses physical temperature sensors, RFID tags, and actuators interacting with the real world?",
                  ["Application layer", "Perception (Sensing) layer", "Network layer", D_OPT, E_OPT], 1,
                  "The 3-layer IoT stack consists of Perception (sensors/actuators) -> Network (transmission) -> Application (smart services)."),
                 (79, "MIMP", "Digital Signatures",
                  "How does a sender create a Digital Signature to guarantee sender authentication, data integrity, and non-repudiation?",
                  ["Encrypts the message hash using the receiver's public key", "Encrypts/signs the message digest using the SENDER'S PRIVATE key", "Compresses text with ZIP", D_OPT, E_OPT], 1,
                  "Signing the hash with the sender's Private Key allows anyone to verify authenticity and integrity using the sender's Public Key."),
                 (80, "IMP", "Multimedia Graphics",
                  "Which key advantage distinguishes Vector Graphics (e.g., SVG) from Raster/Bitmap images (e.g., BMP/JPEG)?",
                  ["Vector stores raw camera pixel grids", "Vector graphics scale infinitely to any zoom resolution without pixelation blur", "Raster uses mathematical Bezier curves", D_OPT, E_OPT], 1,
                  "Vector graphics store mathematical paths/equations and remain razor-sharp at arbitrary scaling."),
             ]),
    ]
    return make_cs_paper(
        5,
        "80 Verified Exam-Grade MCQs • Grand Full-Syllabus TRE 4.0 Merit Simulation Test",
        "Full-Syllabus Mixed Merit Challenge & High-Yield PYQ Synthesis",
        sections,
        out_dir,
    )


def audit_part3_models() -> int:
    failures = 0
    seen_stems: dict[str, str] = {}

    for pno in range(1, 6):
        fpath = os.path.join(OUT_DIR, f"Model_Paper_{pno:02d}.pdf")
        if not os.path.exists(fpath):
            print(f"[FAIL] Missing file: {fpath}")
            failures += 1
            continue

        doc = fitz.open(fpath)
        pages = len(doc)
        toc = doc.get_toc()
        p1_links = len(doc[0].get_links())
        p1_ok = "SECTION A:" in doc[1].get_text() if pages > 1 else False

        non_camb = set()
        bt_count = 0
        ans_start = None
        min_chars = 10**9
        sparse = []
        bad_ftr = []

        for idx, page in enumerate(doc):
            txt = page.get_text()
            nchars = len(txt.strip())
            if nchars < min_chars:
                min_chars = nchars
            if nchars < 650:
                sparse.append((idx + 1, nchars))

            bt_count += txt.count("`")
            for f in page.get_fonts():
                fname = f[3]
                if "Cambria" not in fname:
                    non_camb.add(fname)

            if ans_start is None and "Quick Scoring Grid" in txt:
                ans_start = idx

            norm = txt.lower().replace("\xa0", " ")
            if "rajkumar sharma" not in norm or "complete notes" in norm or re.search(r"\brks\b", norm):
                bad_ftr.append(idx + 1)

        leak = False
        if ans_start is not None:
            for idx in range(ans_start):
                if "Quick Scoring Grid" in doc[idx].get_text():
                    leak = True
            ans_hdr_ok = "ANS KEY" in doc[ans_start].get_text().replace("\xa0", " ")
        else:
            ans_hdr_ok = False
            leak = True

        # Check duplicate question stems across all 5 papers (parse Qxx. markers)
        all_txt = "\n".join(doc[i].get_text() for i in range(1, ans_start or pages))
        for m in re.finditer(r"Q(\d+)\.\s+([^\n]+)", all_txt):
            qtag = f"MP{pno:02d}-Q{m.group(1)}"
            stem_key = re.sub(r"\s+", " ", m.group(2).strip().lower())
            if stem_key in seen_stems:
                print(f"[WARN] Similar opening stem: {qtag} vs {seen_stems[stem_key]} -> {stem_key[:70]}")
            else:
                seen_stems[stem_key] = qtag

        ok = (
            p1_ok
            and len(toc) >= 17
            and p1_links >= 9
            and bt_count == 0
            and len(non_camb) == 0
            and not leak
            and ans_hdr_ok
            and len(sparse) == 0
            and len(bad_ftr) == 0
        )
        status = "PASS" if ok else "FAIL"
        if not ok:
            failures += 1

        size_mb = round(os.path.getsize(fpath) / (1024 * 1024), 2)
        print(
            f"[{status}] Model_Paper_{pno:02d}.pdf | pages={pages} | toc={len(toc)} | p1_links={p1_links} "
            f"| p1_ok={p1_ok} | ans_p={ans_start+1 if ans_start is not None else '?'} | ans_hdr={ans_hdr_ok} "
            f"| leak={leak} | minC={min_chars} | sparse={sparse} | bt={bt_count} "
            f"| nonCamb={sorted(non_camb)} | badFtr={bad_ftr} | {size_mb}MB"
        )

        # Render representative verification PNGs
        os.makedirs(VERIFY_DIR, exist_ok=True)
        if pno == 1:
            doc[0].get_pixmap(dpi=140).save(os.path.join(VERIFY_DIR, "cs_mp01_p1.png"))
            doc[1].get_pixmap(dpi=140).save(os.path.join(VERIFY_DIR, "cs_mp01_p2_q.png"))
            if ans_start is not None:
                doc[ans_start].get_pixmap(dpi=140).save(os.path.join(VERIFY_DIR, "cs_mp01_ans.png"))
        elif pno == 5:
            doc[0].get_pixmap(dpi=140).save(os.path.join(VERIFY_DIR, "cs_mp05_p1.png"))
            doc[pages - 1].get_pixmap(dpi=140).save(os.path.join(VERIFY_DIR, "cs_mp05_last.png"))

        doc.close()

    print(f"Total unique question opening stems audited across 5 CS papers: {len(seen_stems)}")
    return failures


def main() -> int:
    os.makedirs(OUT_DIR, exist_ok=True)
    builders = [build_paper_01, build_paper_02, build_paper_03, build_paper_04, build_paper_05]
    for idx, fn in enumerate(builders, 1):
        spec = fn(OUT_DIR)
        # Verify structural integrity of all 80 questions & 5 options before rendering
        q_count = 0
        for sec in spec["sections"]:
            for q in sec["questions"]:
                q_no, prio, topic, stem, opts, ans_idx, exp = q
                assert len(opts) == 5, f"Paper {idx} Q{q_no} must have 5 options"
                assert 0 <= ans_idx < 5, f"Paper {idx} Q{q_no} invalid ans_idx={ans_idx}"
                assert "`" not in stem and "`" not in exp, f"Paper {idx} Q{q_no} has backtick"
                q_count += 1
        assert q_count == 80, f"Paper {idx} has {q_count} questions instead of 80"
        res = render_model_paper_pdf(spec)
        print(f"Built Paper {idx:02d}: {res}")

    print("\n--- RUNNING FINAL AUDIT ---")
    fails = audit_part3_models()
    print(f"Audit failures: {fails}")
    return fails


if __name__ == "__main__":
    raise SystemExit(main())
