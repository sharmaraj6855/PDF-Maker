# -*- coding: utf-8 -*-
"""
Evidence-Based Forensic Mapping of ALL 240 Verified BPSC TRE Computer Science PYQs
(TRE 1.0: Q41-120 | TRE 2.0: Q71-150 | TRE 3.0: Q71-150)
against Official NCERT Class XI (kecs101-111) & XII (lecs101-113) Textbooks
and Bihar SCERT / BSEB Class XI (Units 1-4) & XII (Units 1-5) Curriculum.

ZERO DOUBLE-COUNTING GUARANTEE:
Every question belongs to EXACTLY ONE mutually exclusive source bucket:
  - NCERT_ONLY : Covered in official NCERT XI/XII CS, absent from SCERT XI/XII CS
  - SCERT_ONLY : Covered in Bihar SCERT/BSEB XI/XII CS, absent from NCERT XI/XII CS
  - BOTH       : Covered in BOTH NCERT XI/XII CS and SCERT XI/XII CS
  - NVTM       : No Verified Textbook Match (UG/PG/B.Tech level beyond Class XI-XII books)
And EXACTLY ONE match depth:
  - EQM  : Exact Question / Direct Fact / Definition Match
  - CBM  : Concept-Based Match (new code snippet, expression, or applied problem)
  - NVTM : No Verified Textbook Match (co-extensive with source bucket NVTM)
"""
from __future__ import annotations


def _r(
    idx: int, exam: str, qno: int, subj_pyq: int, subj_true: int,
    src_bucket: str, match_depth: str,
    ncert_cls: str, ncert_ref: str,
    scert_cls: str, scert_ref: str,
    topic: str,
) -> dict:
    return {
        "idx": idx, "exam": exam, "qno": qno,
        "subj_pyq": subj_pyq, "subj_true": subj_true,
        "src": src_bucket, "depth": match_depth,
        "n_cls": ncert_cls, "n_ref": ncert_ref,
        "s_cls": scert_cls, "s_ref": scert_ref,
        "topic": topic,
    }


RECORDS_240 = [
    # ==================== CH 01. PROGRAMMING & OOP (1..40) ====================
    _r(1, "TRE 1.0", 42, 1, 1, "NVTM", "NVTM", "", "", "", "", "Structured Language (Pascal history)"),
    _r(2, "TRE 1.0", 46, 1, 1, "BOTH", "CBM", "XI", "NCERT XI Ch 5 (kecs105) p.91", "XI", "SCERT XI U3 Ch 5 (SCERT_11th p.6)", "Identifier Naming Rules"),
    _r(3, "TRE 1.0", 48, 1, 1, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U3 Ch 3/5 (SCERT_11th pp.4,6)", "C++ Semicolon Syntax Error"),
    _r(4, "TRE 1.0", 49, 1, 1, "NVTM", "NVTM", "", "", "", "", "2D Graphics Package Library"),
    _r(5, "TRE 1.0", 50, 1, 1, "NVTM", "NVTM", "", "", "", "", "Turbo C++ IDE Shortcut (Ctrl+F9)"),
    _r(6, "TRE 1.0", 52, 1, 1, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U3 Ch 5 (SCERT_11th p.6)", "C++ User Header (.h)"),
    _r(7, "TRE 1.0", 54, 1, 1, "SCERT_ONLY", "CBM", "", "", "XII", "SCERT XII U1 Ch 5 (SCERT_12th p.6)", "C++ delete NULL Pointer Safety"),
    _r(8, "TRE 1.0", 59, 1, 1, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U3 Ch 9 (SCERT_11th p.10)", "C++ Array Declaration"),
    _r(9, "TRE 1.0", 62, 1, 1, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U3 Ch 9 (SCERT_11th p.10)", "C++ C-String char[] Concatenation"),
    _r(10, "TRE 1.0", 103, 1, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 1 (SCERT_12th p.2)", "C++ struct vs class Default Access"),
    _r(11, "TRE 1.0", 108, 1, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 6 (SCERT_12th p.7)", "C++ fstream ios::in/out Modes"),
    _r(12, "TRE 1.0", 110, 1, 1, "SCERT_ONLY", "CBM", "", "", "XII", "SCERT XII U1 Ch 5 (SCERT_12th p.6)", "C++ Double Pointer Function Signature"),
    _r(13, "TRE 1.0", 113, 1, 1, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U2 Ch 4 (SCERT_11th p.5)", "Pure OOP Pillars"),
    _r(14, "TRE 1.0", 114, 1, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 4 (SCERT_12th p.5)", "C++ Inheritance Declaration Syntax"),
    _r(15, "TRE 1.0", 115, 1, 1, "NVTM", "NVTM", "", "", "", "", "C++11 <type_traits> std::is_array"),
    _r(16, "TRE 1.0", 116, 1, 1, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U2 Ch 4 / XII Ch 2", "Object as Class Instance"),
    _r(17, "TRE 1.0", 117, 1, 1, "SCERT_ONLY", "CBM", "", "", "XII", "SCERT XII U1 Ch 4 (SCERT_12th p.5)", "Abstract Class / Pure Virtual"),
    _r(18, "TRE 1.0", 118, 1, 1, "NVTM", "NVTM", "", "", "", "", "C++ Static/Dynamic Typing & const Methods"),
    _r(19, "TRE 1.0", 119, 1, 1, "SCERT_ONLY", "CBM", "", "", "XII", "SCERT XII U1 Ch 2,4 (SCERT_12th pp.3,5)", "C++ Code OOP Identification"),
    _r(20, "TRE 2.0", 79, 1, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.18", "XI", "SCERT XI U1 Ch 2 (SCERT_11th p.3)", "Assembler Definition"),
    _r(21, "TRE 2.0", 80, 1, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.18", "XI", "SCERT XI U1 Ch 2 (SCERT_11th p.3)", "Compiler Definition"),
    _r(22, "TRE 2.0", 81, 1, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.18", "XI", "SCERT XI U1 Ch 2 (SCERT_11th p.3)", "Interpreter Definition"),
    _r(23, "TRE 2.0", 96, 1, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 3 (SCERT_12th p.4)", "Constructor Invocation Timing"),
    _r(24, "TRE 2.0", 97, 1, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 1 (SCERT_12th p.2)", "struct Default Public Access"),
    _r(25, "TRE 2.0", 98, 1, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 2 (SCERT_12th p.3)", "class Default Private Access"),
    _r(26, "TRE 2.0", 99, 1, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 2 (SCERT_12th p.3)", "Class Members (Data, Functions, Array)"),
    _r(27, "TRE 2.0", 100, 1, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 2 (SCERT_12th p.3)", "C++ 3 Access Specifiers"),
    _r(28, "TRE 2.0", 101, 1, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 2 (SCERT_12th p.3)", "Scope Resolution :: External Method"),
    _r(29, "TRE 2.0", 102, 1, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 4 (SCERT_12th p.5)", "Code Reusability via Inheritance"),
    _r(30, "TRE 2.0", 103, 1, 1, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U3 Ch 5 (SCERT_11th p.6)", "Global ::i Scope Resolution Output"),
    _r(31, "TRE 2.0", 104, 1, 1, "SCERT_ONLY", "CBM", "", "", "XII", "SCERT XII U1 Ch 2 (SCERT_12th p.3)", "Inline Function Behavior (Deleted)"),
    _r(32, "TRE 2.0", 105, 1, 1, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U3 Ch 5,6 (SCERT_11th pp.6,7)", "C++ Bitwise Left-Shift Output Trap"),
    _r(33, "TRE 2.0", 106, 1, 1, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U3 Ch 5 (SCERT_11th p.6)", "cout Full Form (character output)"),
    _r(34, "TRE 2.0", 107, 1, 1, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.1", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "Computer Program Definition"),
    _r(35, "TRE 3.0", 93, 1, 1, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U3 Ch 9 (SCERT_11th p.10)", "C++ Array/Pointer Syntax Error"),
    _r(36, "TRE 3.0", 98, 1, 1, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U3 Ch 6 (SCERT_11th p.7)", "C sizeof() Unevaluated Operand Trap"),
    _r(37, "TRE 3.0", 136, 1, 1, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U2 Ch 4 (SCERT_11th p.5)", "Pillars of OOP"),
    _r(38, "TRE 3.0", 137, 1, 1, "NVTM", "NVTM", "", "", "", "", "Java extends Keyword"),
    _r(39, "TRE 3.0", 138, 1, 1, "NVTM", "NVTM", "", "", "", "", "Java Package-Private Specifier"),
    _r(40, "TRE 3.0", 139, 1, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 4 (SCERT_12th p.5)", "Inheritance Definition in OOP"),

    # ==================== CH 02. DATA STRUCTURES & ALGORITHMS (41..78) ====================
    _r(41, "TRE 1.0", 72, 2, 2, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U2 Ch 7 (SCERT_12th p.8)", "Sparse Matrix Definition"),
    _r(42, "TRE 1.0", 75, 2, 2, "NVTM", "NVTM", "", "", "", "", "Infix-to-Postfix Time Complexity O(N)"),
    _r(43, "TRE 1.0", 76, 2, 2, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U3 Ch 9 / XII Ch 7 (p.8)", "Array Direct Index Access Advantage"),
    _r(44, "TRE 1.0", 77, 2, 2, "BOTH", "CBM", "XII", "NCERT XII Ch 3 (lecs103) p.40", "XII", "SCERT XII U2 Ch 8 (SCERT_12th p.9)", "Stack Used for Recursion"),
    _r(45, "TRE 1.0", 78, 2, 2, "BOTH", "CBM", "XII", "NCERT XII Ch 3 (lecs103) pp.46-48", "XII", "SCERT XII U2 Ch 8 (SCERT_12th p.9)", "Infix to Postfix Expression"),
    _r(46, "TRE 1.0", 79, 2, 2, "BOTH", "EQM", "XII", "NCERT XII Ch 4 (lecs104) pp.53-56", "XII", "SCERT XII U2 Ch 9 (SCERT_12th p.10)", "Queue Types (Linear/Circular/Deque)"),
    _r(47, "TRE 1.0", 80, 2, 2, "BOTH", "EQM", "XII", "NCERT XII Ch 4 (lecs104) p.54", "XII", "SCERT XII U2 Ch 9 (SCERT_12th p.10)", "Queue Underflow Check on Delete"),
    _r(48, "TRE 1.0", 81, 2, 2, "BOTH", "CBM", "XII", "NCERT XII Ch 4 (lecs104) pp.56-61", "XII", "SCERT XII U2 Ch 9 (SCERT_12th p.10)", "Deque Operations Dry Run"),
    _r(49, "TRE 1.0", 82, 2, 2, "BOTH", "EQM", "XII", "NCERT XII Ch 4 (lecs104) p.55", "XII", "SCERT XII U2 Ch 9 (SCERT_12th p.10)", "Deque Dual-End Definition"),
    _r(50, "TRE 1.0", 83, 2, 2, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U2 Ch 9 (SCERT_12th p.10)", "Circular Queue Empty Front=Rear=-1"),
    _r(51, "TRE 1.0", 84, 2, 2, "NVTM", "NVTM", "", "", "", "", "Stack via Java Queue q1.offer (Del)"),
    _r(52, "TRE 1.0", 85, 2, 2, "NVTM", "NVTM", "", "", "", "", "Binary Tree Traversals (Non-standard)"),
    _r(53, "TRE 1.0", 87, 2, 2, "NVTM", "NVTM", "", "", "", "", "Doubly Linked List Properties"),
    _r(54, "TRE 1.0", 89, 2, 2, "NVTM", "NVTM", "", "", "", "", "BST Left/Right Subtree Property"),
    _r(55, "TRE 1.0", 107, 2, 4, "NVTM", "NVTM", "", "", "", "", "TCP/IP Host-to-Host vs OSI Transport"),
    _r(56, "TRE 2.0", 91, 2, 2, "BOTH", "CBM", "XII", "NCERT XII Ch 3 (lecs103) pp.46-48", "XII", "SCERT XII U2 Ch 8 (SCERT_12th p.9)", "Prefix *+ab-cd to Postfix"),
    _r(57, "TRE 2.0", 92, 2, 2, "BOTH", "EQM", "XII", "NCERT XII Ch 3 (lecs103) p.47", "XII", "SCERT XII U2 Ch 8 (SCERT_12th p.9)", "DS for Infix-to-Postfix (Stack)"),
    _r(58, "TRE 2.0", 93, 2, 2, "BOTH", "EQM", "XII", "NCERT XII Ch 4 (lecs104) p.53", "XII", "SCERT XII U2 Ch 9 (SCERT_12th p.10)", "Insert Rear / Delete Front (Queue)"),
    _r(59, "TRE 2.0", 94, 2, 2, "BOTH", "EQM", "XII", "NCERT XII Ch 4 (lecs104) p.53", "XII", "SCERT XII U2 Ch 9 (SCERT_12th p.10)", "Queue Uses FIFO & LILO"),
    _r(60, "TRE 2.0", 95, 2, 2, "BOTH", "EQM", "XII", "NCERT XII Ch 3 (lecs103) p.39", "XII", "SCERT XII U2 Ch 8 (SCERT_12th p.9)", "Stack Uses LIFO"),
    _r(61, "TRE 3.0", 88, 2, 2, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U2 Ch 7,8 (SCERT_12th p.8)", "Linear vs Non-Linear Data Structures"),
    _r(62, "TRE 3.0", 89, 2, 2, "NCERT_ONLY", "CBM", "XII", "NCERT XII Ch 6 (lecs106) pp.90-92", "", "", "Hash Table Efficient Search/Insert"),
    _r(63, "TRE 3.0", 90, 2, 2, "NVTM", "NVTM", "", "", "", "", "BST Greater Values Right Subtree"),
    _r(64, "TRE 3.0", 91, 2, 2, "BOTH", "CBM", "XII", "NCERT XII Ch 3 (lecs103) pp.48-50", "XII", "SCERT XII U2 Ch 8 (SCERT_12th p.9)", "Postfix Evaluation Extra Operand Trap"),
    _r(65, "TRE 3.0", 92, 2, 2, "NVTM", "NVTM", "", "", "", "", "AVL Balanced Binary Tree Height Diff"),
    _r(66, "TRE 3.0", 94, 2, 2, "BOTH", "CBM", "XII", "NCERT XII Ch 4 (lecs104) pp.53-55", "XII", "SCERT XII U2 Ch 9 (SCERT_12th p.10)", "Queue Reverse Operations Count"),
    _r(67, "TRE 3.0", 95, 2, 2, "BOTH", "CBM", "XII", "NCERT XII Ch 6 (lecs106) pp.85-88", "XII", "SCERT XII U2 Ch 7 (SCERT_12th p.8)", "Binary Search O(log n) Order"),
    _r(68, "TRE 3.0", 96, 2, 2, "NVTM", "NVTM", "", "", "", "", "BST Preorder -> Postorder Trace"),
    _r(69, "TRE 3.0", 97, 2, 2, "NVTM", "NVTM", "", "", "", "", "Distinct BSTs on 4 Keys (Catalan 14)"),
    _r(70, "TRE 3.0", 99, 2, 2, "NVTM", "NVTM", "", "", "", "", "Big-O Asymptotic Upper Bound"),
    _r(71, "TRE 3.0", 100, 2, 2, "NVTM", "NVTM", "", "", "", "", "Divide & Conquer 3 Steps"),
    _r(72, "TRE 3.0", 101, 2, 2, "NVTM", "NVTM", "", "", "", "", "Merge Sort Paradigm"),
    _r(73, "TRE 3.0", 102, 2, 2, "NVTM", "NVTM", "", "", "", "", "Spanning Tree Edges (N - 1)"),
    _r(74, "TRE 3.0", 103, 2, 2, "NVTM", "NVTM", "", "", "", "", "Algorithm Paradigms vs Graph Traversal"),
    _r(75, "TRE 3.0", 104, 2, 2, "NVTM", "NVTM", "", "", "", "", "NP-Complete vs Shortest Path"),
    _r(76, "TRE 3.0", 105, 2, 2, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U3 Ch 9 / XII Ch 7 (p.8)", "Array Random Access Advantage"),
    _r(77, "TRE 3.0", 106, 2, 2, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U2 Ch 7 (SCERT_12th p.8)", "Basic Data Structure Operations"),
    _r(78, "TRE 3.0", 118, 2, 3, "NVTM", "NVTM", "", "", "", "", "Disk Scheduling FCFS Total Seek (640)"),

    # ==================== CH 03. OPERATING SYSTEMS (79..98) ====================
    _r(79, "TRE 1.0", 41, 3, 3, "NVTM", "NVTM", "", "", "", "", "Time Sharing History"),
    _r(80, "TRE 1.0", 45, 3, 3, "NVTM", "NVTM", "", "", "", "", "Memory Compaction Definition"),
    _r(81, "TRE 1.0", 112, 3, 1, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U3 Ch 8 (SCERT_11th p.9)", "C++ Infinite Recursion Stack Overflow"),
    _r(82, "TRE 2.0", 82, 3, 3, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) pp.15,20", "XI", "SCERT XI U1 Ch 2 (SCERT_11th p.3)", "Identify Operating System (Oracle != OS)"),
    _r(83, "TRE 2.0", 83, 3, 3, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) pp.16,20", "XI", "SCERT XI U1 Ch 2 (SCERT_11th p.3)", "OS Platform Definition"),
    _r(84, "TRE 2.0", 84, 3, 3, "BOTH", "CBM", "XI", "NCERT XI Ch 1 (kecs101) p.16", "XI", "SCERT XI U1 Ch 2 (SCERT_11th p.3)", "System Utilities vs Folder"),
    _r(85, "TRE 2.0", 85, 3, 3, "NVTM", "NVTM", "", "", "", "", "Windows Shift+Delete Shortcut"),
    _r(86, "TRE 2.0", 90, 3, 3, "NVTM", "NVTM", "", "", "", "", "Loader Memory-Resident System SW"),
    _r(87, "TRE 3.0", 107, 3, 3, "NVTM", "NVTM", "", "", "", "", "OS Types (RTOS / Embedded / Network OS)"),
    _r(88, "TRE 3.0", 108, 3, 3, "NVTM", "NVTM", "", "", "", "", "Paging/Segmentation vs Fragmentation"),
    _r(89, "TRE 3.0", 109, 3, 3, "NVTM", "NVTM", "", "", "", "", "OS File Systems (NTFS/FAT32/HFS+)"),
    _r(90, "TRE 3.0", 110, 3, 3, "NVTM", "NVTM", "", "", "", "", "OS Interrupt Types"),
    _r(91, "TRE 3.0", 111, 3, 3, "NVTM", "NVTM", "", "", "", "", "Paging Virtual Memory Block (Page)"),
    _r(92, "TRE 3.0", 112, 3, 3, "NVTM", "NVTM", "", "", "", "", "4 KB Page Offset Bits (12 bits)"),
    _r(93, "TRE 3.0", 113, 3, 3, "NVTM", "NVTM", "", "", "", "", "Segmentation Segment Base Register"),
    _r(94, "TRE 3.0", 114, 3, 3, "NVTM", "NVTM", "", "", "", "", "Thrashing Cause (Excessive Paging)"),
    _r(95, "TRE 3.0", 115, 3, 3, "NVTM", "NVTM", "", "", "", "", "Virtual Memory Swap Size Calc"),
    _r(96, "TRE 3.0", 116, 3, 3, "NVTM", "NVTM", "", "", "", "", "TLB Associative Cache Organization"),
    _r(97, "TRE 3.0", 117, 3, 3, "BOTH", "CBM", "XI", "NCERT XI Ch 1 (kecs101) p.22", "XI", "SCERT XI U1 Ch 2 (SCERT_11th p.3)", "Common OS File Operations"),
    _r(98, "TRE 3.0", 119, 3, 3, "NVTM", "NVTM", "", "", "", "", "Shared Thread Process Sections"),

    # ==================== CH 04. COMPUTER NETWORKS (99..119) ====================
    _r(99, "TRE 1.0", 96, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 11 (lecs111) p.212", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "Optical Fiber EMI Immunity"),
    _r(100, "TRE 1.0", 97, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.193", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "Star Topology Central Hub"),
    _r(101, "TRE 1.0", 99, 4, 4, "NVTM", "NVTM", "", "", "", "", "IPv6-to-IPv4 Header Translation"),
    _r(102, "TRE 1.0", 101, 4, 4, "NVTM", "NVTM", "", "", "", "", "MAC Sublayer of Data Link Layer"),
    _r(103, "TRE 1.0", 102, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) pp.191-194", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "Network Topology vs Peer-to-Peer"),
    _r(104, "TRE 1.0", 104, 4, 4, "NVTM", "NVTM", "", "", "", "", "SMTP Mail Server as Client Relay"),
    _r(105, "TRE 1.0", 105, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.195", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "IPv6 Address Length (128 bits)"),
    _r(106, "TRE 1.0", 109, 4, 4, "NVTM", "NVTM", "", "", "", "", "ICMP ping Loss & RTT Summary"),
    _r(107, "TRE 1.0", 111, 4, 4, "NCERT_ONLY", "CBM", "XII", "NCERT XII Ch 12 (lecs112) p.236", "", "", "Asymmetric Private Key Ownership"),
    _r(108, "TRE 2.0", 109, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.192", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "Mesh Topology Highest Reliability"),
    _r(109, "TRE 2.0", 110, 4, 4, "NVTM", "NVTM", "", "", "", "", "OSI Transport Layer End-to-End"),
    _r(110, "TRE 2.0", 111, 4, 4, "NVTM", "NVTM", "", "", "", "", "Transport QoS Residual Error Rate"),
    _r(111, "TRE 2.0", 112, 4, 4, "NVTM", "NVTM", "", "", "", "", "E-mail Speed vs Bulk LAN Transfer"),
    _r(112, "TRE 2.0", 113, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.192", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "Bus Topology Shared Backbone"),
    _r(113, "TRE 2.0", 114, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.185", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "LAN Geographic Scope"),
    _r(114, "TRE 2.0", 115, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.195", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "IPv4 Size (32 bits)"),
    _r(115, "TRE 2.0", 116, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.194", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "MAC Address Size (48 bits)"),
    _r(116, "TRE 3.0", 125, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.190", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "Router Inter-Network Function"),
    _r(117, "TRE 3.0", 126, 4, 4, "NVTM", "NVTM", "", "", "", "", "OSI Network Layer Routing"),
    _r(118, "TRE 3.0", 127, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.189", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "Switch Intra-LAN Device"),
    _r(119, "TRE 3.0", 128, 4, 4, "BOTH", "EQM", "XII", "NCERT XII Ch 11 (lecs111) p.219", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "SMTP Email Sending Protocol"),

    # ==================== CH 05. DBMS (120..132) ====================
    _r(120, "TRE 1.0", 61, 5, 5, "BOTH", "EQM", "XII", "NCERT XII Ch 8 (lecs108) p.125", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "Single Primary Key per Table"),
    _r(121, "TRE 1.0", 86, 5, 5, "BOTH", "CBM", "XII", "NCERT XII Ch 8 (lecs108) pp.114-116", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "DBMS Multi-User Features"),
    _r(122, "TRE 1.0", 88, 5, 5, "BOTH", "EQM", "XII", "NCERT XII Ch 8 (lecs108) p.125", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "Referential Integrity Constraint"),
    _r(123, "TRE 2.0", 121, 5, 5, "BOTH", "EQM", "XII", "NCERT XII Ch 8 (lecs108) p.125", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "Foreign Key Definition"),
    _r(124, "TRE 2.0", 122, 5, 5, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "Second Normal Form (2NF) Rule"),
    _r(125, "TRE 2.0", 123, 5, 5, "BOTH", "EQM", "XII", "NCERT XII Ch 8 (lecs108) p.122", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "Relational Domain Definition"),
    _r(126, "TRE 2.0", 124, 5, 5, "BOTH", "EQM", "XII", "NCERT XII Ch 8 (lecs108) p.122", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "Relational Degree (Attributes)"),
    _r(127, "TRE 2.0", 129, 5, 5, "BOTH", "CBM", "XII", "NCERT XII Ch 8 (lecs108) p.122", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "Degree & Cardinality Addition Calc"),
    _r(128, "TRE 3.0", 120, 5, 5, "NVTM", "NVTM", "", "", "", "", "DBMS Models (Rel/OO vs Sequential)"),
    _r(129, "TRE 3.0", 121, 5, 5, "BOTH", "EQM", "XII", "NCERT XII Ch 8 (lecs108) pp.124-125", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "Primary Key Unique Identification"),
    _r(130, "TRE 3.0", 122, 5, 5, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "2NF Full Functional Dependency"),
    _r(131, "TRE 3.0", 124, 5, 5, "NVTM", "NVTM", "", "", "", "", "Distributed DBMS Data Inconsistency"),
    _r(132, "TRE 3.0", 129, 5, 4, "NVTM", "NVTM", "", "", "", "", "TCP/IP Subnet Mask Function"),

    # ==================== CH 06. SQL (133..150) ====================
    _r(133, "TRE 1.0", 44, 6, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.18", "XI", "SCERT XI U1 Ch 2 (SCERT_11th p.3)", "Compiler Characteristics"),
    _r(134, "TRE 1.0", 60, 6, 6, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U3 Ch 10 (SQL Views)", "SQL Views = Virtual Tables"),
    _r(135, "TRE 1.0", 63, 6, 6, "BOTH", "CBM", "XII", "NCERT XII Ch 9 (lecs109) pp.134,169", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "SQL Constraints vs UNION"),
    _r(136, "TRE 1.0", 64, 6, 6, "BOTH", "EQM", "XII", "NCERT XII Ch 9 (lecs109) p.165", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "SQL Aggregate Functions"),
    _r(137, "TRE 1.0", 66, 6, 6, "BOTH", "EQM", "XII", "NCERT XII Ch 9 (lecs109) p.151", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "ORDER BY Default ASC"),
    _r(138, "TRE 1.0", 68, 6, 6, "BOTH", "EQM", "XII", "NCERT XII Ch 9 (lecs109) p.168", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "HAVING Clause Filters Groups"),
    _r(139, "TRE 1.0", 70, 6, 6, "NVTM", "NVTM", "", "", "", "", "SQL WITH Clause (CTE)"),
    _r(140, "TRE 1.0", 71, 6, 6, "NCERT_ONLY", "CBM", "XII", "NCERT XII Ch 9 (lecs109) pp.158-159", "", "", "SQL ROUND(65.726, -1) Math Func"),
    _r(141, "TRE 1.0", 73, 6, 6, "NVTM", "NVTM", "", "", "", "", "SQL TCL COMMIT Transaction"),
    _r(142, "TRE 1.0", 74, 6, 6, "BOTH", "CBM", "XII", "NCERT XII Ch 9 (lecs109) pp.174-175", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "SQL Joins & Subqueries"),
    _r(143, "TRE 1.0", 106, 6, 1, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U1 Ch 6 (SCERT_12th p.7)", "C++ ios::trunc File Open Mode"),
    _r(144, "TRE 2.0", 125, 6, 6, "BOTH", "EQM", "XII", "NCERT XII Ch 9 (lecs109) p.154", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "SQL UPDATE Command"),
    _r(145, "TRE 2.0", 126, 6, 6, "BOTH", "EQM", "XII", "NCERT XII Ch 9 (lecs109) p.143", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "SQL SELECT Retrieval"),
    _r(146, "TRE 2.0", 127, 6, 6, "BOTH", "EQM", "XII", "NCERT XII Ch 9 (lecs109) pp.137-139", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "SQL ALTER Table Structure"),
    _r(147, "TRE 2.0", 128, 6, 6, "BOTH", "EQM", "XII", "NCERT XII Ch 9 (lecs109) p.152", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "SQL LIKE Pattern Wildcard"),
    _r(148, "TRE 2.0", 130, 6, 6, "BOTH", "EQM", "XII", "NCERT XII Ch 9 (lecs109) p.141", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "SQL DROP Table Removal"),
    _r(149, "TRE 3.0", 80, 6, 7, "NVTM", "NVTM", "", "", "", "", "8-to-1 Multiplexer Select Lines (3)"),
    _r(150, "TRE 3.0", 123, 6, 6, "BOTH", "EQM", "XII", "NCERT XII Ch 9 (lecs109) p.141", "XII", "SCERT XII U3 Ch 10 (SCERT_12th p.11)", "SQL INSERT INTO Add Rows"),

    # ==================== CH 07. DIGITAL LOGIC & NUMBER SYSTEMS (151..185) ====================
    _r(151, "TRE 1.0", 90, 7, 7, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "SOP Form Expression"),
    _r(152, "TRE 1.0", 91, 7, 7, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "Canonical Forms (SOM & POM)"),
    _r(153, "TRE 1.0", 92, 7, 7, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U4 Ch 10 / XII Ch 11", "Logic Gate Circuit C(A+B)DE"),
    _r(154, "TRE 1.0", 93, 7, 7, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "Boolean Algebra Applications"),
    _r(155, "TRE 1.0", 95, 7, 7, "NVTM", "NVTM", "", "", "", "", "Seven-Segment Decoder Display"),
    _r(156, "TRE 2.0", 136, 7, 7, "BOTH", "CBM", "XI", "NCERT XI Ch 2 (kecs102) pp.32-34", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "Octal Unknown Digit Addition"),
    _r(157, "TRE 2.0", 137, 7, 7, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "8-bit 2's Complement Range"),
    _r(158, "TRE 2.0", 138, 7, 7, "BOTH", "CBM", "XI", "NCERT XI Ch 2 (kecs102) pp.37-38", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "Octal-to-Hex Conversion Puzzle"),
    _r(159, "TRE 2.0", 139, 7, 7, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "4-bit Self 2's Complement (1000)"),
    _r(160, "TRE 2.0", 140, 7, 7, "BOTH", "CBM", "XI", "NCERT XI Ch 2 (kecs102) pp.33,37", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "Hex Expansion Binary 1s Count"),
    _r(161, "TRE 2.0", 141, 7, 7, "SCERT_ONLY", "CBM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "Boolean Redundancy x+x'y = x+y"),
    _r(162, "TRE 2.0", 142, 7, 7, "SCERT_ONLY", "CBM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "Boolean Simplification Independent B"),
    _r(163, "TRE 2.0", 143, 7, 7, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "Boolean Distributive A+BC=(A+B)(A+C)"),
    _r(164, "TRE 2.0", 144, 7, 7, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "Boolean Absorption x+xy = x"),
    _r(165, "TRE 2.0", 145, 7, 7, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "Boolean Dual Absorption x(x+y) = x"),
    _r(166, "TRE 2.0", 146, 7, 7, "SCERT_ONLY", "CBM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "Involution Law 4 Complements"),
    _r(167, "TRE 2.0", 147, 7, 7, "SCERT_ONLY", "CBM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "2-Variable Boolean Functions (16)"),
    _r(168, "TRE 2.0", 148, 7, 7, "SCERT_ONLY", "CBM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "K-Map / Boolean Reduction F=C+A'B"),
    _r(169, "TRE 2.0", 149, 7, 7, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "Universal Gate (NAND)"),
    _r(170, "TRE 2.0", 150, 7, 7, "NVTM", "NVTM", "", "", "", "", "Minimum 4 NAND Gates for XOR"),
    _r(171, "TRE 3.0", 71, 7, 7, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "Digital Circuits via NAND/NOR"),
    _r(172, "TRE 3.0", 72, 7, 7, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "Digital Discrete Signals Property"),
    _r(173, "TRE 3.0", 73, 7, 7, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U1,4 Ch 10 (SCERT_11th p.11)", "Digital Electronics Examples"),
    _r(174, "TRE 3.0", 74, 7, 7, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "4-Input OR Truth Table Rows (16)"),
    _r(175, "TRE 3.0", 75, 7, 7, "NVTM", "NVTM", "", "", "", "", "Negative Level-Triggered Flip-Flop"),
    _r(176, "TRE 3.0", 76, 7, 7, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "Bitwise Binary AND (1010 & 1100)"),
    _r(177, "TRE 3.0", 77, 7, 7, "NVTM", "NVTM", "", "", "", "", "Half-Adder Outputs (Sum & Carry)"),
    _r(178, "TRE 3.0", 79, 7, 7, "NVTM", "NVTM", "", "", "", "", "PLA (Programmable Logic Array)"),
    _r(179, "TRE 3.0", 81, 7, 7, "BOTH", "CBM", "XI", "NCERT XI Ch 2 (kecs102) pp.34-36", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "Decimal 1234 to Bin/Oct/Hex"),
    _r(180, "TRE 3.0", 82, 7, 7, "NVTM", "NVTM", "", "", "", "", "Booth's Signed Multiplication"),
    _r(181, "TRE 3.0", 83, 7, 7, "NVTM", "NVTM", "", "", "", "", "Error Detection (Hamming/CRC/Chk)"),
    _r(182, "TRE 3.0", 84, 7, 7, "NVTM", "NVTM", "", "", "", "", "BCD Single Digit Maximum (9)"),
    _r(183, "TRE 3.0", 85, 7, 7, "BOTH", "CBM", "XI", "NCERT XI Ch 2 (kecs102) pp.38-39", "XI", "SCERT XI U4 Ch 10 (SCERT_11th p.11)", "Fractional Binary 1011.1101 -> Dec"),
    _r(184, "TRE 3.0", 86, 7, 7, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "De Morgan's Theorem Uses"),
    _r(185, "TRE 3.0", 87, 7, 7, "SCERT_ONLY", "EQM", "", "", "XII", "SCERT XII U4 Ch 11 (SCERT_12th p.12)", "Don't Care Condition in K-Maps"),

    # ==================== CH 08. COA & COMPUTER SYSTEM (186..215) ====================
    _r(186, "TRE 1.0", 47, 8, 8, "NVTM", "NVTM", "", "", "", "", "Physical Memory Hierarchy Org"),
    _r(187, "TRE 1.0", 51, 8, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) pp.1-2", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "Control Unit Generates Control Signals"),
    _r(188, "TRE 1.0", 53, 8, 8, "NVTM", "NVTM", "", "", "", "", "CPU Addressing Techniques"),
    _r(189, "TRE 1.0", 55, 8, 8, "NVTM", "NVTM", "", "", "", "", "I/O Speed Matching Buffer Registers"),
    _r(190, "TRE 1.0", 56, 8, 8, "NVTM", "NVTM", "", "", "", "", "PCI Bus Processor Extension"),
    _r(191, "TRE 1.0", 57, 8, 8, "NVTM", "NVTM", "", "", "", "", "Memory-Mapped I/O Shared Space"),
    _r(192, "TRE 1.0", 58, 8, 8, "NVTM", "NVTM", "", "", "", "", "ADD X Y Absolute Addressing"),
    _r(193, "TRE 1.0", 65, 8, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.3", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "Charles Babbage Father of Computer"),
    _r(194, "TRE 1.0", 67, 8, 8, "NVTM", "NVTM", "", "", "", "", "IA-32 EFLAGS Conditional Flags"),
    _r(195, "TRE 1.0", 69, 8, 8, "NVTM", "NVTM", "", "", "", "", "Program-Controlled I/O Polling"),
    _r(196, "TRE 1.0", 94, 8, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) pp.1-2", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "Control Unit Control Signals (Repeat)"),
    _r(197, "TRE 1.0", 120, 8, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.3", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "Silicon in Computer Chips"),
    _r(198, "TRE 2.0", 71, 8, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.1", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "CPU Brain of Computer"),
    _r(199, "TRE 2.0", 72, 8, 8, "NCERT_ONLY", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.9 Table 1.2", "", "", "Intel 8085 = 2nd Gen Microprocessor"),
    _r(200, "TRE 2.0", 73, 8, 8, "NCERT_ONLY", "CBM", "XI", "NCERT XI Ch 1 (kecs101) p.9 Table 1.2", "", "", "32-bit / 3rd-Gen Max Memory 4 GB"),
    _r(201, "TRE 2.0", 74, 8, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) pp.8-9", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "Microprocessor = CPU on Single Chip"),
    _r(202, "TRE 2.0", 75, 8, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.10", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "Microcontroller = Computer on Chip"),
    _r(203, "TRE 2.0", 76, 8, 8, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "Input Controllers (Mouse/Trackball/Joy)"),
    _r(204, "TRE 2.0", 77, 8, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.5", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "ROM Non-Updating Firmware Store"),
    _r(205, "TRE 2.0", 78, 8, 8, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "CD Drive Optical Laser Reader"),
    _r(206, "TRE 2.0", 86, 8, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) pp.1-2", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "3 Main Components (Memory, CPU, I/O)"),
    _r(207, "TRE 2.0", 87, 8, 8, "NVTM", "NVTM", "", "", "", "", "FFFF Last Hex Address -> 64K"),
    _r(208, "TRE 2.0", 88, 8, 8, "SCERT_ONLY", "CBM", "", "", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "Minimum Bit Cost (Magnetic Tape)"),
    _r(209, "TRE 2.0", 89, 8, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.8", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "Tera = 2^40 Binary Scale"),
    _r(210, "TRE 2.0", 131, 8, 8, "NVTM", "NVTM", "", "", "", "", "Program Counter (PC) Next Address"),
    _r(211, "TRE 2.0", 132, 8, 8, "NVTM", "NVTM", "", "", "", "", "Instruction Register (IR) Executing"),
    _r(212, "TRE 2.0", 133, 8, 8, "NVTM", "NVTM", "", "", "", "", "Memory Address Register (MAR)"),
    _r(213, "TRE 2.0", 134, 8, 8, "NVTM", "NVTM", "", "", "", "", "Data Rate Buffering Device"),
    _r(214, "TRE 2.0", 135, 8, 8, "BOTH", "EQM", "XI", "NCERT XI Ch 1 (kecs101) p.5", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "RAM Fixed Access Time"),
    _r(215, "TRE 3.0", 78, 8, 8, "SCERT_ONLY", "EQM", "", "", "XI", "SCERT XI U1 Ch 1 (SCERT_11th p.2)", "ROM Types (PROM, EPROM, MROM)"),

    # ==================== CH 09..17 SPECIALIZED & MODERN TOPICS (216..240) ====================
    _r(216, "TRE 2.0", 108, 9, 1, "BOTH", "EQM", "XI", "NCERT XI Ch 4 (kecs104) pp.61-62", "XI", "SCERT XI U1 Ch 3 (SCERT_11th p.4)", "Program = Algorithm in Computer Lang"),
    _r(217, "TRE 3.0", 131, 9, 9, "NVTM", "NVTM", "", "", "", "", "SDLC Models (Waterfall/Agile/Spiral)"),
    _r(218, "TRE 3.0", 132, 9, 9, "NVTM", "NVTM", "", "", "", "", "Software Requirements Classification"),
    _r(219, "TRE 3.0", 133, 9, 9, "NVTM", "NVTM", "", "", "", "", "Verification vs Validation Testing"),
    _r(220, "TRE 3.0", 134, 9, 9, "NVTM", "NVTM", "", "", "", "", "Software Prototyping Purpose"),
    _r(221, "TRE 3.0", 135, 9, 9, "NVTM", "NVTM", "", "", "", "", "Primary Goal of Software Engineering"),
    _r(222, "TRE 3.0", 142, 11, 11, "NVTM", "NVTM", "", "", "", "", "Halting Problem Undecidability"),
    _r(223, "TRE 3.0", 143, 11, 11, "NVTM", "NVTM", "", "", "", "", "Turing Machine Components"),
    _r(224, "TRE 1.0", 100, 12, 12, "BOTH", "CBM", "XI", "NCERT XI Ch 11 p.239 / XII Ch 12 p.223", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "Data Integrity Access Breach"),
    _r(225, "TRE 2.0", 117, 12, 12, "BOTH", "EQM", "XI", "NCERT XI Ch 11 (kecs111) p.239", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "Hacking Illegal Remote Entry"),
    _r(226, "TRE 2.0", 118, 12, 12, "BOTH", "EQM", "XI", "NCERT XI Ch 11 (kecs111) p.239", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "Virus Self-Replication & Damage"),
    _r(227, "TRE 2.0", 119, 12, 12, "BOTH", "EQM", "XI", "NCERT XI Ch 11 (kecs111) p.238", "XII", "SCERT XII U5 Ch 12 (SCERT_12th p.13)", "Software Piracy Definition"),
    _r(228, "TRE 2.0", 120, 12, 12, "NVTM", "NVTM", "", "", "", "", "Virus Partition Table Corruption"),
    _r(229, "TRE 1.0", 43, 13, 13, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.196", "XII", "SCERT XII U5 Ch 12", "Browser Displays Web via HTML"),
    _r(230, "TRE 1.0", 98, 13, 13, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.196", "XII", "SCERT XII U5 Ch 12", "World Wide Web Hyperlinked Docs"),
    _r(231, "TRE 3.0", 140, 13, 13, "BOTH", "EQM", "XII", "NCERT XII Ch 10 (lecs110) p.196", "XII", "SCERT XII U5 Ch 12", "HTML Page Structure Purpose"),
    _r(232, "TRE 3.0", 141, 13, 13, "NVTM", "NVTM", "", "", "", "", "Server-Side Scripting Language"),
    _r(233, "TRE 3.0", 130, 14, 14, "NVTM", "NVTM", "", "", "", "", "Bluetooth 5.0 Max Rate (2 Mbps)"),
    _r(234, "TRE 3.0", 144, 14, 14, "NCERT_ONLY", "CBM", "XI", "NCERT XI Ch 3 (kecs103) pp.49-50", "", "", "Short-Range IoT Wireless (Bluetooth)"),
    _r(235, "TRE 3.0", 145, 14, 14, "NVTM", "NVTM", "", "", "", "", "IoT Messaging Protocol (MQTT)"),
    _r(236, "TRE 3.0", 146, 15, 15, "NCERT_ONLY", "EQM", "XI", "NCERT XI Ch 3 (kecs103) pp.45-48", "", "", "AI Subfields (ML, Robotics, NLP)"),
    _r(237, "TRE 3.0", 147, 15, 15, "NVTM", "NVTM", "", "", "", "", "Supervised Learning (Decision Tree)"),
    _r(238, "TRE 3.0", 148, 16, 16, "NVTM", "NVTM", "", "", "", "", "E-Commerce Models (B2C/C2B/C2C)"),
    _r(239, "TRE 3.0", 149, 16, 16, "NVTM", "NVTM", "", "", "", "", "B2C Example (Amazon vs Alibaba)"),
    _r(240, "TRE 3.0", 150, 17, 17, "NVTM", "NVTM", "", "", "", "", "Multimedia Authoring (Adobe Flash)"),
]


def compute_metrics():
    assert len(RECORDS_240) == 240, len(RECORDS_240)
    seen = set()
    for r in RECORDS_240:
        key = (r["exam"], r["qno"])
        assert key not in seen, f"Duplicate {key}"
        seen.add(key)
        assert r["src"] in ("NCERT_ONLY", "SCERT_ONLY", "BOTH", "NVTM")
        assert r["depth"] in ("EQM", "CBM", "NVTM")
        if r["src"] == "NVTM":
            assert r["depth"] == "NVTM"
        else:
            assert r["depth"] in ("EQM", "CBM")
        if r["src"] in ("NCERT_ONLY", "BOTH"):
            assert r["n_cls"] in ("XI", "XII") and r["n_ref"], r
        if r["src"] in ("SCERT_ONLY", "BOTH"):
            assert r["s_cls"] in ("XI", "XII") and r["s_ref"], r

    exams = ["TRE 1.0", "TRE 2.0", "TRE 3.0"]
    summary = {}
    for ex in exams:
        sub = [r for r in RECORDS_240 if r["exam"] == ex]
        assert len(sub) == 80, (ex, len(sub))
        summary[ex] = {
            "total": len(sub),
            "NCERT_ONLY": sum(1 for r in sub if r["src"] == "NCERT_ONLY"),
            "SCERT_ONLY": sum(1 for r in sub if r["src"] == "SCERT_ONLY"),
            "BOTH": sum(1 for r in sub if r["src"] == "BOTH"),
            "NVTM": sum(1 for r in sub if r["src"] == "NVTM"),
            "EQM": sum(1 for r in sub if r["depth"] == "EQM"),
            "CBM": sum(1 for r in sub if r["depth"] == "CBM"),
            "NCERT_REACH": sum(1 for r in sub if r["src"] in ("NCERT_ONLY", "BOTH")),
            "SCERT_REACH": sum(1 for r in sub if r["src"] in ("SCERT_ONLY", "BOTH")),
            "NCERT_XI": sum(1 for r in sub if r["n_cls"] == "XI"),
            "NCERT_XII": sum(1 for r in sub if r["n_cls"] == "XII"),
            "SCERT_XI": sum(1 for r in sub if r["s_cls"] == "XI"),
            "SCERT_XII": sum(1 for r in sub if r["s_cls"] == "XII"),
        }
    summary["ALL"] = {k: sum(summary[ex][k] for ex in exams) for k in summary["TRE 1.0"]}
    return summary


if __name__ == "__main__":
    import pprint
    pprint.pprint(compute_metrics())
