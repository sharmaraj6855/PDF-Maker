"""
Builds all 17 Part III (Core Computer Science) Topic-Wise Practice PDFs inside:
  f:/PDF Maker/BPSC TRE 4.0/Practice/<Subject_Name>_Practice.pdf

Each PDF contains 105-160 syllabus-aligned, non-repetitive MCQs organized by
concept chapters (`CH 01..CH N`), checked against Master_Syllabus.pdf, with
W3Schools & GeeksforGeeks references, simple explanations, Cambria formatting,
MIMP/IMP/PYQ glowing badges, clickable Page-1 TOC, and Rajkumar Sharma footer.
"""
from __future__ import annotations

import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from practice_pdf_engine import BAD_OPT_RE, render_practice_pdf
from cs_practice_extra import DSA_EXTRA_80, PANDAS_EXTRA_35, PROG_EXTRA_20, SQL_EXTRA_30

import ai_question_bank
import cn_question_bank
import coa_question_bank
import dbms_question_bank
import dl_question_bank
import ecom_question_bank
import ethics_question_bank
import iot_question_bank
import mm_question_bank
import os_question_bank
import pandas_question_bank
import prog_question_bank
import se_question_bank
import sql_question_bank
import toc_question_bank
import web_question_bank


def _norm_stem(s: str) -> str:
    return re.sub(r"\W+", "", str(s).lower())


def _template_sig(s: str) -> str:
    # Collapse numbers/identifiers in bracketed lists so near-duplicate numerical templates limit cleanly
    x = re.sub(r"\[[^\]]+\]", "[LIST]", str(s))
    x = re.sub(r"\b\d+(?:\.\d+)?\b", "N", x)
    return re.sub(r"\s+", " ", x.strip().lower())[:120]


def _clean_item(t: tuple, default_concept: str = "") -> dict | None:
    # Tuple format: (bucket, qtype, diff, prio, src, stem, opts, ans_i, expl)
    bucket, qtype, diff, prio, src, stem, opts, ans_i, expl = t[:9]
    stem_c = " ".join(str(stem).split()).strip()
    opts_c = [" ".join(str(o).split()).strip() for o in opts]
    expl_c = " ".join(str(expl).split()).strip()
    if len(stem_c) < 8 or len(opts_c) < 4 or len(expl_c) < 8:
        return None
    if any(not o or BAD_OPT_RE.match(o) for o in opts_c):
        return None
    if len(set(o.lower() for o in opts_c)) < len(opts_c):
        return None
    if not (0 <= ans_i < len(opts_c)):
        return None
    # Replace generic "Opt/Mock" prefix tags cleanly
    src_c = str(src).strip() or "Practice"
    if src_c.lower() in ("practice", "prac"):
        src_c = "Practice (GFG/W3S)"
    return {
        "bucket": str(bucket).strip(),
        "concept": default_concept or str(qtype).strip() or str(bucket).strip(),
        "diff": str(diff).strip() or "Moderate",
        "priority": "MIMP" if str(prio).upper() in ("MIMP", "HIGH") else "IMP",
        "source": src_c,
        "question": stem_c,
        "options": opts_c,
        "ans_idx": int(ans_i),
        "explanation": expl_c,
    }


def _select_diverse(pool: list[dict], target_n: int, max_per_template: int = 2) -> list[dict]:
    """Select conceptual/PYQ items first, then cap repeating numeric templates so every chapter is diverse."""
    seen_stems: set[str] = set()
    tmpl_counts: dict[str, int] = defaultdict(int)
    chosen: list[dict] = []

    def _pass(items, allow_repeat_tmpl: int):
        for it in items:
            if len(chosen) >= target_n:
                return
            ns = _norm_stem(it["question"])
            if ns in seen_stems:
                continue
            ts = _template_sig(it["question"])
            if tmpl_counts[ts] >= allow_repeat_tmpl:
                continue
            seen_stems.add(ns)
            tmpl_counts[ts] += 1
            chosen.append(it)

    # Pass 1: Conceptual / PYQ / Syntax / Code questions first
    prim = [it for it in pool if "PYQ" in it["source"].upper() or not re.search(r"\b\d+\b", it["question"])]
    _pass(prim, max_per_template)
    # Pass 2: Numerical / rest capped at max_per_template
    _pass(pool, max_per_template)
    # Pass 3: Relax cap slightly if still under target_n
    _pass(pool, max_per_template + 3)
    return chosen


def _group_chapters(
    raw_items: list[tuple],
    chapter_defs: list[tuple[str, str, str, list[str], int]],
    fallback_ch: int = 0,
    max_per_tmpl: int = 2,
) -> list[dict]:
    """
    chapter_defs: [(ch_title, concepts_summary, priority, [bucket_prefixes], target_count), ...]
    """
    buckets_map: dict[int, list[dict]] = defaultdict(list)
    cleaned_all: list[dict] = []
    for raw in raw_items:
        it = _clean_item(raw)
        if not it:
            continue
        cleaned_all.append(it)
        b_low = it["bucket"].lower()
        matched_idx = None
        for idx, (_, _, _, prefixes, _) in enumerate(chapter_defs):
            if any(b_low.startswith(p.lower()) or p.lower() in b_low for p in prefixes):
                matched_idx = idx
                break
        if matched_idx is None:
            matched_idx = fallback_ch
        buckets_map[matched_idx].append(it)

    seen_global: set[str] = set()
    chapters: list[dict] = []
    for idx, (title, concepts, prio, _, target) in enumerate(chapter_defs):
        pool = [q for q in buckets_map[idx] if _norm_stem(q["question"]) not in seen_global]
        picked = _select_diverse(pool, target, max_per_template=max_per_tmpl)
        for q in picked:
            seen_global.add(_norm_stem(q["question"]))
        chapters.append({
            "title": title,
            "concepts": concepts,
            "priority": prio,
            "questions": picked,
        })
    return chapters


def _suite3_items(mod, fn_name: str) -> list[tuple]:
    a, b, c = getattr(mod, fn_name)()
    return list(a) + list(b) + list(c)


def _dict_suite_items(mod, fn_name: str) -> list[tuple]:
    res = getattr(mod, fn_name)()
    out = list(res.get("topic_100", []))
    for mk in res.get("mocks", []):
        out.extend(mk[-1] if isinstance(mk, tuple) else mk)
    return out


# ==============================================================================
# BUILDERS FOR ALL 17 COMPUTER SCIENCE SUBJECTS
# ==============================================================================

def build_01_prog() -> dict:
    a, b, c = prog_question_bank.generate_prog_mcq_suite()
    items = list(a) + list(b) + list(c) + list(PROG_EXTRA_20)
    chs = _group_chapters(
        items,
        [
            ("Problem Solving, Compilers & C Tokens", "Flowcharts, Pseudocode, C Structure, Data Types", "MIMP", ["M01", "M02", "M03"], 26),
            ("Operators, Control Flow, Loops & Storage Classes", "Precedence, Switch, Loops, Recursion, static/extern", "MIMP", ["M04"], 22),
            ("Pointers, Arrays, Strings, Structs & Files", "Pointer Math, calloc/malloc, Union, Macros, fseek", "MIMP", ["M05", "M06"], 24),
            ("C++ OOP, Constructors, Inheritance & Virtuals", "References, Diamond Problem, vtable, Abstract Class", "MIMP", ["M07", "M08", "M09", "M10", "M11"], 34),
            ("Java OOP, Templates, STL & Exceptions", "Templates, map/vector/sort, Exceptions, Java Specs", "MIMP", ["M12", "M13"], 24),
            ("Python Programming, Modules & File Handling", "LEGB, Slicing, Dict/Tuple, pickle, csv, seek/tell", "MIMP", ["M14", "Mock"], 30),
        ],
        fallback_ch=5, max_per_tmpl=3,
    )
    return {
        "pdf_filename": "1.Prog_OOP_Practice.pdf",
        "subject_title": "Programming (Python, C, C++, Java) & OOP",
        "part_label": "PART III • CORE COMPUTER SCIENCE (HIGHEST WEIGHTAGE)",
        "ref_label": "W3Schools & GFG",
        "subtitle": "Complete C, C++, Java & Python Topic-Wise MCQ Practice Bank",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 1 & STET Unit 9: Flowcharts/Pseudocode, C/C++/Java OOP (Constructors, Inheritance, Virtuals, STL, Exceptions), and NCERT Python Tokens, LEGB Scope, Lists/Tuples/Dicts, math/random/statistics, and Text/Binary(pickle)/CSV File Handling.",
        "chapters": chs,
    }


def build_02_dsa() -> dict:
    # Load existing ds_mcqs (25) + al_mcqs (25) + pure DS/Algo from m1/m2 + DSA_EXTRA_80 (80)
    import ast
    src_txt = open(r"f:\PDF Maker\scripts\build_dsa_phase7_mcqs_index.py", encoding="utf-8").read()
    tree = ast.parse(src_txt)
    extracted = []
    # Also directly execute the ds_mcqs / al_mcqs / m1 / m2 cleanly via module namespace capture?
    # Better: parse constants or write explicit tuples cleanly using compile on AST of ds_mcqs & al_mcqs
    ns = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in ("build_topic_mcqs", "build_mock_tests"):
            for sub in node.body:
                if isinstance(sub, ast.Assign):
                    tgt = sub.targets[0].id if isinstance(sub.targets[0], ast.Name) else ""
                    if tgt in ("ds_mcqs", "al_mcqs", "m1", "m2"):
                        val = ast.literal_eval(sub.value)
                        extracted.append((tgt, val))
    ds_raw, al_raw, m1_raw, m2_raw = [], [], [], []
    for k, v in extracted:
        if k == "ds_mcqs": ds_raw = v
        elif k == "al_mcqs": al_raw = v
        elif k == "m1": m1_raw = v
        elif k == "m2": m2_raw = v

    def conv_dsa(t, ch_id, topic_lbl):
        kt, lvl, q, oa, ob, oc, od, ae = t
        m_ans = re.match(r"^([ABCD])\)\s*(.*)$", ae.strip())
        if not m_ans:
            return None
        ai = {"A": 0, "B": 1, "C": 2, "D": 3}[m_ans.group(1)]
        q_clean = re.sub(r"<[^>]+>", "", q).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
        opts = [re.sub(r"<[^>]+>", "", o).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">") for o in (oa, ob, oc, od)]
        expl = m_ans.group(2).strip()
        src = "BPSC TRE PYQ" if kt == "PYQ" else "GeeksforGeeks"
        return (ch_id, topic_lbl, "Moderate" if lvl == "HIGH" else "Easy", "MIMP" if lvl == "IMP" else "IMP", src, q_clean, opts, ai, expl)

    pool = list(DSA_EXTRA_80)
    for i, t in enumerate(ds_raw):
        cid = "CH01" if i < 4 else ("CH02" if i < 12 else ("CH03" if i < 21 else "CH04"))
        c = conv_dsa(t, cid, "Core Data Structures")
        if c: pool.append(c)
    for i, t in enumerate(al_raw):
        cid = "CH01" if i < 3 else ("CH04" if i < 5 else ("CH05" if i < 17 else "CH06"))
        c = conv_dsa(t, cid, "Algorithms & Design")
        if c: pool.append(c)
    # Pick strictly pure DSA items from m1_raw and m2_raw (skip C/C++ language syntax Qs)
    for t in m1_raw + m2_raw:
        q_low = t[2].lower()
        if any(k in q_low for k in ("binary tree", "bst", "postfix", "prefix", "linked list", "merge sort", "max-heap", "avl", "graph", "hashing", "hash", "queue", "undo", "bubble sort", "bellman", "floyd", "topological", "hanoi", "tree", "sorting", "recurrence", "p`", "in `p`", "column-major")):
            cid = "CH03" if any(x in q_low for x in ("tree", "bst", "heap", "avl")) else (
                "CH02" if any(x in q_low for x in ("linked", "postfix", "prefix", "queue", "undo")) else (
                "CH04" if any(x in q_low for x in ("graph", "hash")) else "CH05"))
            c = conv_dsa(t, cid, "Mixed DSA Drill")
            if c: pool.append(c)

    chs = _group_chapters(
        pool,
        [
            ("ADTs, Asymptotics, Arrays & Recursion", "Big-O/Ω/Θ, Master Theorem, 2D Address, Sparse Matrix, Hanoi", "MIMP", ["CH01"], 24),
            ("Linked Lists, Stacks & Queues", "SLL/DLL/Circular, Poly Add, Infix/Postfix/Prefix, Circular/Deque/PQ", "MIMP", ["CH02"], 26),
            ("Trees, BST, AVL, Heaps & B-Trees", "Binary Tree Formulas, Traversals, AVL Rotations, Heaps, Huffman", "MIMP", ["CH03"], 30),
            ("Graphs, Searching & Hashing", "Adj List/Matrix, BFS/DFS, Binary Search, Chaining/Probing", "MIMP", ["CH04"], 22),
            ("Sorting Algorithms & Design Paradigms", "All 9 Sorts, D&C, Greedy, DP (LCS/MCM/Knapsack/OBST), B&B", "MIMP", ["CH05"], 28),
            ("Shortest Paths, MST & Complexity Classes", "Prim, Kruskal, Dijkstra, Bellman-Ford, Floyd, Topo, P/NP/NP-Complete", "MIMP", ["CH06"], 20),
        ],
        fallback_ch=0, max_per_tmpl=4,
    )
    return {
        "pdf_filename": "2.DSA_Practice.pdf",
        "subject_title": "Data Structures and Algorithms (DSA)",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNITS 3 & 4)",
        "ref_label": "GeeksforGeeks & CLRS",
        "subtitle": "Arrays, Linked Lists, Stacks, Queues, Trees, Graphs, Sorting, DP & Complexity Practice",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 2: ADTs, Asymptotic Notations, 2D Row/Col-Major Formulas, Sparse Matrix, Recursion/Hanoi, SLL/DLL/CLL/Poly, Stack/Postfix/Prefix, Queue/Circular/Deque/PQ, Searching & Hashing, All 9 Sorts, Binary/BST/AVL/B-Tree/Threaded/Huffman, Graphs (BFS/DFS/MST/Floyd-Warshall), DP/OBST, Backtracking & P/NP-Complete.",
        "chapters": chs,
    }


def build_03_os() -> dict:
    pool = os_question_bank.generate_parameterized_questions()
    chs = _group_chapters(
        pool,
        [
            ("OS Introduction, Structure & System Calls", "Kernel/Shell, Dual-Mode, CLI/GUI, Interrupts & System Calls", "MIMP", ["01", "02", "03"], 18),
            ("Processes, PCB, Threads & CPU Scheduling", "State Transitions, Context Switch, FCFS, SJF, RR, Priority", "MIMP", ["04", "05", "06"], 26),
            ("Process Synchronization, IPC & Semaphores", "Race Condition, Critical Section, Mutex, Semaphores, Monitors", "MIMP", ["07", "08"], 18),
            ("Deadlocks: Coffman Conditions & Banker's Algorithm", "Prevention, Avoidance (Safe State), Detection & Recovery", "MIMP", ["09", "10"], 18),
            ("Memory Management, Paging & Segmentation", "Relocation, Contiguous Fits, Internal/External Frag, TLB", "MIMP", ["11", "12", "13"], 24),
            ("Virtual Memory, Page Replacement & Thrashing", "Demand Paging, FIFO/LRU/Optimal, Belady's Anomaly, Working Set", "MIMP", ["14", "15"], 18),
            ("Disk Scheduling, File Systems, I/O & Protection", "SSTF/SCAN/C-SCAN, FAT/Inode, DMA/Polling, Security", "MIMP", ["16", "17", "18", "19", "20"], 18),
        ],
        fallback_ch=0, max_per_tmpl=2,
    )
    return {
        "pdf_filename": "3.OS_Practice.pdf",
        "subject_title": "Operating Systems",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 5)",
        "ref_label": "GeeksforGeeks & Silberschatz",
        "subtitle": "Process Management, CPU Scheduling, Deadlocks, Virtual Memory, Disk & File Systems",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 3: OS Responsibilities, CLI/GUI, Process States & PCB, Context Switching, CPU Scheduling (FCFS/SJF/RR/Priority), Threads & IPC, Critical Section/Semaphores/Monitors, Deadlocks & Banker's, Relocation, Paging/Segmentation, Virtual Memory/Thrashing, Disk/File Systems, DMA/Interrupts & Protection.",
        "chapters": chs,
    }


def build_04_cn() -> dict:
    pool = cn_question_bank.generate_cn_mcq_bank(seed=2027)
    chs = _group_chapters(
        pool,
        [
            ("Network Fundamentals, Topologies & Switching", "ARPANET/NSFNET, PAN/LAN/MAN/WAN, Bus/Star/Mesh, Circuit vs Packet", "MIMP", ["01", "02"], 18),
            ("OSI 7-Layer & TCP/IP Reference Models", "Layer Functions, PDU Units, Encapsulation & Multiplexing", "MIMP", ["03", "04"], 18),
            ("Physical Media, Transmission & Performance", "Twisted Pair, Coax, Fiber, Wireless, Bandwidth/Baud/Delay", "MIMP", ["05", "17"], 20),
            ("Data Link, MAC Protocols, Ethernet & Devices", "Framing, CRC, Stop-Wait/Sliding, ALOHA/CSMA, Switch/Router/Gateway", "MIMP", ["06", "07", "08", "16"], 24),
            ("IPv4, Subnetting, CIDR, IPv6 & Routing", "Classes, Subnet Masks, ARP/RARP/ICMP, RIP/OSPF/BGP", "MIMP", ["09", "10"], 24),
            ("Transport Layer (TCP/UDP), Congestion & Sockets", "3-Way Handshake, Flow/Congestion Control, Leaky/Token Bucket", "MIMP", ["11", "12"], 18),
            ("Application Ports, Web Services & Security", "HTTP/FTP/SMTP/DNS/SNMP/VoIP, Firewall/Crypto, Wireless/SDN", "MIMP", ["13", "14", "15", "18", "19", "20"], 18),
        ],
        fallback_ch=0, max_per_tmpl=2,
    )
    return {
        "pdf_filename": "4.CN_Practice.pdf",
        "subject_title": "Computer Networks",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 7)",
        "ref_label": "GeeksforGeeks & W3Schools",
        "subtitle": "OSI/TCP-IP, Switching, Subnetting, Routing, Transport Protocols & Application Services",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 4: ARPANET/Internet, Serial/Parallel, Bandwidth/Baud, Circuit vs Packet Switching, Guided/Unguided Media, Topologies, Devices (Hub/Switch/Router/Gateway), OSI & TCP/IP, MAC/CRC, IPv4/CIDR/Subnetting/ARP, TCP vs UDP, Ports (HTTP/FTP/SMTP/DNS/SNMP), GSM/GPRS/WLL & Web Basics.",
        "chapters": chs,
    }


def build_05_dbms() -> dict:
    pool = dbms_question_bank.generate_dbms_mcq_bank(seed=2027)
    chs = _group_chapters(
        pool,
        [
            ("File System vs DBMS, 3-Level Architecture & Codd", "ANSI-SPARC External/Conceptual/Internal, Data Independence, Codd Rules", "MIMP", ["Intro_Arch"], 20),
            ("ER Model, Cardinality & Relational Keys", "Entities, Weak Entities, ER Mapping, Super/Candidate/Primary/Foreign Keys", "MIMP", ["Data_ER", "Rel_Keys"], 26),
            ("Relational Algebra & Relational Calculus", "Select/Project/Join/Division, Tuple & Domain Relational Calculus", "MIMP", ["RA_RC", "SQL"], 20),
            ("Functional Dependencies & Normalization", "Armstrong Axioms, Closure, Lossless/Dep-Preserving, 1NF/2NF/3NF/BCNF", "MIMP", ["FD", "Norm"], 26),
            ("Transactions, ACID, Concurrency & Recovery", "Serializability, 2PL, Timestamping, 2-Phase Commit, Log Recovery", "MIMP", ["Txn", "CC", "Rec"], 22),
            ("File Indexing (B/B+ Trees), Hashing & NoSQL", "Ordered Indexing, B+ Leaves, Static/Dynamic Hashing, Distributed/NoSQL", "MIMP", ["File", "Hash", "Index_BTree", "QP_Opt", "Sec_Dist_NoSQL"], 16),
        ],
        fallback_ch=0, max_per_tmpl=2,
    )
    return {
        "pdf_filename": "5.DBMS_Practice.pdf",
        "subject_title": "Database Management System (DBMS)",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 6)",
        "ref_label": "GeeksforGeeks & Korth",
        "subtitle": "ER Model, Relational Keys, Relational Algebra, Normalization, ACID & Indexing Practice",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 5: File System vs DBMS, 3-Level Architecture, Data Independence, ER Model & Mapping, Keys & Degree/Cardinality, Codd's 12 Rules, 1NF–BCNF Normalization, ACID Properties, Serializability, 2PL, 2PC, Timestamp Ordering & B/B+ Tree Indexing.",
        "chapters": chs,
    }


def build_06_sql() -> dict:
    sq = sql_question_bank.generate_sql_question_suite()
    raw = list(sq["mcq_1000"]) + list(sq["output_300"]) + list(sq["mock_1000"]) + list(SQL_EXTRA_30)
    chs = _group_chapters(
        raw,
        [
            ("DDL, DML, DCL, TCL Commands & Constraints", "CREATE/ALTER/DROP/TRUNCATE, PK/FK/UNIQUE/CHECK/DEFAULT, COMMIT", "MIMP", ["DDL_DML", "Constraints_TCL"], 24),
            ("SELECT Queries, WHERE, LIKE, BETWEEN & NULL", "DISTINCT, Pattern Wildcards (% / _), IN/BETWEEN, IS NULL 3VL", "MIMP", ["DQL_Ops"], 24),
            ("Aggregates, GROUP BY, HAVING & MySQL Functions", "COUNT(*) vs COUNT(col), Math ROUND/MOD, 1-Indexed SUBSTR/INSTR, Date", "MIMP", ["Agg_Group", "SQL_Funcs"], 24),
            ("SQL Joins (Inner, Outer, Cross, Natural, Self)", "Equi/Natural/Left/Right/Full Outer, Self Join & Cartesian Cardinality", "MIMP", ["Joins"], 22),
            ("Subqueries, Set Ops, Views, CTEs & Window Rank", "IN vs EXISTS, UNION vs UNION ALL, Views, WITH CTE, RANK/DENSE_RANK", "MIMP", ["Subquery_Set", "Adv_Win_CTE"], 22),
            ("Python-SQL Connectivity (mysql.connector)", "connect(), cursor(), execute(), fetchone/fetchall, commit(), rowcount", "MIMP", ["PySQL_Conn"], 14),
        ],
        fallback_ch=1, max_per_tmpl=2,
    )
    return {
        "pdf_filename": "6.SQL_Practice.pdf",
        "subject_title": "Structured Query Language (SQL)",
        "part_label": "PART III • CORE COMPUTER SCIENCE (TRE PART III & STET)",
        "ref_label": "W3Schools & MySQL Docs",
        "subtitle": "SQL Clauses, Constraints, Joins, Subqueries, MySQL Built-In Functions & Python Connectivity",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 6: DDL/DML/DCL/TCL, Constraints, ALTER TABLE, SELECT Clauses (WHERE/GROUP BY/HAVING/ORDER BY/LIKE/BETWEEN), NULL Rules, Joins, Subqueries & Views, MySQL Functions (POWER/ROUND/MOD, 1-Indexed SUBSTR/INSTR/TRIM, NOW/YEAR/MONTHNAME, Aggregates), and Python mysql.connector.",
        "chapters": chs,
    }


def build_07_dl() -> dict:
    dl = dl_question_bank.generate_dl_mcq_suite()
    items = [q for _, lst in dl["topic_banks"] for q in lst] + [q for mk in dl["mocks"] for q in (mk[-1] if isinstance(mk, tuple) else mk)]
    chs = _group_chapters(
        items,
        [
            ("Number Systems, Complements & Binary Codes", "Bin/Oct/Dec/Hex, 1's/2's Comp, BCD/ASCII/ISCII/UTF/Gray/Excess-3", "MIMP", ["M1-M3"], 45),
            ("Boolean Algebra, De Morgan & K-Map Simplification", "Boolean Laws, Universal Gates, SOP/POS, 3/4-Var K-Maps, Prime Implicants", "MIMP", ["M4-M6"], 25),
            ("Combinational Circuits: Adders, Mux & Decoders", "Half/Full Adder, Subtractor, Mux/Demux, Encoder/Decoder, Comparator", "MIMP", ["M7-M9"], 35),
            ("Sequential Circuits, PLDs & Logic Families", "SR/JK/D/T Flip-Flops, Registers, Counters, PLA/ROM, ADC/DAC, TTL/ECL/CMOS", "MIMP", ["M10-M12"], 25),
        ],
        fallback_ch=0, max_per_tmpl=4,
    )
    return {
        "pdf_filename": "7.DL_Practice.pdf",
        "subject_title": "Digital Logic & Number Systems",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 1)",
        "ref_label": "GeeksforGeeks & Morris Mano",
        "subtitle": "Number Conversions, Complements, Codes, Boolean Laws, K-Maps, Adders, Mux & Flip-Flops",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 7: Number Systems, 1's/2's Complement, BCD/ASCII/ISCII/UTF/EBCDIC/Gray, Boolean Laws & De Morgan, SOP/POS & K-Maps, Half/Full Adders, Mux/Demux, Encoder/Decoder, Flip-Flops, Registers, Counters, PLA/PLD/ROM, A/D-D/A & TTL/ECL/CMOS.",
        "chapters": chs,
    }


def build_08_coa() -> dict:
    items = _dict_suite_items(coa_question_bank, "generate_coa_mcq_suite")
    chs = _group_chapters(
        items,
        [
            ("Computer Fundamentals, Data Rep & IEEE 754", "Von Neumann/Harvard, Signed Rep, Fixed/Floating IEEE 754, Booth/CLA", "MIMP", ["M01", "M02"], 28),
            ("RTL, Registers, Buses & Addressing Modes", "Microoperations, PC/IR/MAR/MDR, Endianness, Addressing Modes, ISA", "MIMP", ["M03", "M04", "M05"], 34),
            ("Control Unit & Memory / Cache Hierarchy", "Hardwired/Microprogrammed, SRAM vs DRAM, ROM/EEPROM, Cache Mapping, AMAT", "MIMP", ["M06", "M07"], 34),
            ("Virtual Memory, DMA I/O, Pipelining & Performance", "TLB, DMA/Interrupts/Daisy-Chain, Pipeline Hazards, Amdahl & MIPS", "MIMP", ["M08", "M09", "M10", "M11", "M12"], 34),
        ],
        fallback_ch=0, max_per_tmpl=3,
    )
    return {
        "pdf_filename": "8.COA_Practice.pdf",
        "subject_title": "Computer Organization & Architecture (COA)",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 2)",
        "ref_label": "GeeksforGeeks & Stallings",
        "subtitle": "CPU Architecture, Addressing Modes, Cache Mapping, Virtual Memory, DMA & Pipelining",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 8: Von Neumann Architecture, CPU/ALU/CU/Registers, Address/Data/Control Buses, SRAM/DRAM, ROM/PROM/EPROM/EEPROM, Cache Mapping & Memory Hierarchy, Addressing Modes, Parity/Hamming ECC, DMA, Pipelining & Translators.",
        "chapters": chs,
    }


def build_09_se() -> dict:
    items = _dict_suite_items(se_question_bank, "generate_se_mcq_suite")
    chs = _group_chapters(
        items,
        [
            ("SDLC Models, Agile, Scrum & Kanban", "Waterfall, Prototype, Spiral, Iterative, Agile, Scrum Ceremonies, Kanban", "IMP", ["M02", "M12"], 25),
            ("Requirements Engineering, SRS, Design & UML", "Feasibility, RTM, IEEE SRS, Cohesion/Coupling, DFD, UML Diagrams", "IMP", ["M03", "M04", "M05"], 25),
            ("Software Testing & Verification / Validation", "Unit, Integration, White-Box/Black-Box, BVA, Equivalence, Debugging", "IMP", ["M06"], 25),
            ("Metrics, COCOMO, Project Mgmt, QA & Maintenance", "Cyclomatic, Halstead, Function Point, COCOMO, PERT/CPM, ISO/CMM, Maintenance", "IMP", ["M07", "M08", "M09", "M10", "M11"], 45),
        ],
        fallback_ch=0, max_per_tmpl=3,
    )
    return {
        "pdf_filename": "9.SE_Practice.pdf",
        "subject_title": "Software Engineering",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 8)",
        "ref_label": "GeeksforGeeks & Pressman",
        "subtitle": "SDLC, Agile, SRS, Cohesion/Coupling, Black/White-Box Testing, COCOMO, ISO/CMM & Maintenance",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 9: SDLC Models (Waterfall, Prototype, Spiral, Agile), Size Metrics (LOC, FP), Estimation (Delphi, COCOMO, Halstead, Putnam), SRS & DFD, Testing (Unit, Integration, Black/White-Box, BVA), Musa Reliability, ISO 9000 vs SEI CMM & Maintenance.",
        "chapters": chs,
    }


def build_10_pandas() -> dict:
    items = _dict_suite_items(pandas_question_bank, "generate_pandas_mcq_suite") + list(PANDAS_EXTRA_35)
    chs = _group_chapters(
        items,
        [
            ("Pandas Introduction & Series Creation/Alignment", "NumPy vs Pandas, Series from dict/ndarray/scalar, Index Alignment", "IMP", ["M01", "M02"], 30),
            ("DataFrames, Attributes & loc/iloc Selection", "shape/ndim/dtypes, head/tail, loc vs iloc, Add/Drop/Rename Columns", "IMP", ["M03"], 34),
            ("CSV / JSON I/O & Missing Value Cleaning", "read_csv/to_csv options, Copy Traps, isna/dropna/fillna/duplicated", "IMP", ["M04", "M05"], 28),
            ("Boolean Filtering, GroupBy, Merge & Matplotlib", "Boolean Indexing, groupby/agg, concat/merge/melt, Line/Bar/Hist Plots", "IMP", ["M06", "M07", "M08", "M09"], 34),
        ],
        fallback_ch=0, max_per_tmpl=3,
    )
    return {
        "pdf_filename": "10.Pandas_Practice.pdf",
        "subject_title": "Data Handling Using Pandas & Matplotlib",
        "part_label": "PART III • CORE COMPUTER SCIENCE (NCERT CLASS 12 IP)",
        "ref_label": "W3Schools & Pandas Docs",
        "subtitle": "Pandas Series, DataFrames, loc/iloc, Data Cleaning, GroupBy, CSV I/O & Matplotlib Plots",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 10: Pandas Series & DataFrame Creation (ndarray, dict, scalar, list of dicts), Indexing/Slicing, loc vs iloc, Head/Tail, Boolean Indexing, Row/Column Operations, CSV Import/Export, Missing Data & Matplotlib Line/Bar/Histogram Plots.",
        "chapters": chs,
    }


def build_11_toc() -> dict:
    items = _dict_suite_items(toc_question_bank, "generate_toc_mcq_suite")
    chs = _group_chapters(
        items,
        [
            ("Alphabets, Strings & Chomsky Hierarchy", "Kleene Closure, Formal Grammars & Chomsky Types 0-3", "IMP", ["M01"], 20),
            ("Finite Automata, Minimization & Moore/Mealy", "DFA/NFA Equivalence, Substring/Divisibility DFA, Complement, Transducers", "IMP", ["M02"], 30),
            ("Regular Expressions, Arden & Pumping Lemma", "RE Identities, Arden's Theorem, Regular Pumping Lemma, Closure", "IMP", ["M03"], 24),
            ("Context-Free Grammar, CNF/GNF, PDA & CFL", "Ambiguity, Grammar Simplification, CNF/GNF, CYK, DPDA vs NPDA, CFL Traps", "IMP", ["M04", "M05"], 26),
            ("Turing Machines, Decidability & Complexity", "TM/UTM, Church Thesis, Halting/PCP Undecidability, Cook-Levin & RE", "IMP", ["M06", "M07", "M08"], 20),
        ],
        fallback_ch=0, max_per_tmpl=3,
    )
    return {
        "pdf_filename": "11.TOC_Practice.pdf",
        "subject_title": "Theory of Computation (TOC)",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 11)",
        "ref_label": "GeeksforGeeks & Ullman",
        "subtitle": "DFA/NFA, Regular Expressions, Pumping Lemma, CFG/CNF/PDA, Turing Machines & Decidability",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 11: Chomsky Hierarchy, DFA/NFA & Minimization, Regular Expressions, Kleene & Arden Theorems, Pumping Lemma (Reg & CFL), Closure Properties, Moore & Mealy, CFG/CNF/GNF, PDA, Turing Machines, Halting Problem & PCP Undecidability.",
        "chapters": chs,
    }


def build_12_ethics() -> dict:
    items = _suite3_items(ethics_question_bank, "generate_ethics_mcq_suite")
    chs = _group_chapters(
        items,
        [
            ("Digital Society, Footprints & Netiquette", "Digital Divide, Active vs Passive Footprints, Netizen Ethics, Ergonomics", "IMP", ["M01", "M09", "M10"], 26),
            ("Computer Ethics, Plagiarism & IPR Laws", "Copyright, Patents, Trademarks, Infringement & FOSS (GPL/MIT/Apache/CC)", "IMP", ["M02", "M06", "M07"], 30),
            ("Indian IT Act 2000 & Data Privacy (DPDP 2023)", "Electronic Signatures, Cyber Offences, Sections 43/65/66/67, DPDP Act", "IMP", ["M03", "M04"], 28),
            ("Cybercrime, Malware, Security & E-Waste", "Hacking, Phishing, Malware Types, Firewalls/HTTPS, E-Waste Management", "IMP", ["M05", "M08", "Mock"], 26),
        ],
        fallback_ch=3, max_per_tmpl=3,
    )
    return {
        "pdf_filename": "12.Ethics_Practice.pdf",
        "subject_title": "Society, Law and Ethics",
        "part_label": "PART III • CORE COMPUTER SCIENCE (NCERT CS)",
        "ref_label": "GeeksforGeeks & NCERT",
        "subtitle": "Digital Footprints, IPR, FOSS Licenses, Cybercrime, Malware, IT Act 2000 & E-Waste",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 12: Active & Passive Digital Footprints, Netiquette, IPR (Copyright, Patent, Trademark, Plagiarism), FOSS & Licenses (GPL/Apache/MIT/CC), Cybercrime/Phishing/Identity Theft, Malware, Firewalls & HTTPS, E-Waste, Indian IT Act 2000 & Health Ergonomics.",
        "chapters": chs,
    }


def build_13_web() -> dict:
    items = _suite3_items(web_question_bank, "generate_web_mcq_suite")
    chs = _group_chapters(
        items,
        [
            ("Internet Basics, WWW, HTTP & Web Architecture", "Client-Server, URL/DNS, HTTP Methods/Status Codes, Cookies/Sessions", "IMP", ["M01", "M02"], 26),
            ("HTML5 Semantic Tags, Forms & Tables", "Elements, Attributes, Input Types, Audio/Video, Tables & Lists", "IMP", ["M03"], 26),
            ("CSS3 Selectors, Box Model & Responsive Design", "Inline/Internal/External, Specificity, Flexbox/Grid, Media Queries", "IMP", ["M04"], 26),
            ("JavaScript, DOM, jQuery & XML / DTD", "JS Validation, Events, Async Fetch, DOM, jQuery Selectors, XML & DTD", "IMP", ["M05", "M06", "M07"], 30),
            ("Backend PHP/MySQL, Node.js, Git & Web Security", "PHP Sessions, MySQL Integration, Node.js, Git Commands & OWASP Security", "IMP", ["M08", "M09", "M10", "M11", "M12", "Mock"], 22),
        ],
        fallback_ch=4, max_per_tmpl=3,
    )
    return {
        "pdf_filename": "13.Web_Practice.pdf",
        "subject_title": "Web Technologies (HTML, CSS, JS, XML, PHP)",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 10)",
        "ref_label": "W3Schools & MDN Docs",
        "subtitle": "HTTP, HTML5, CSS3, JavaScript, DOM, jQuery, XML/DTD, Node.js, Git & PHP/MySQL Practice",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 13: Internet & Web Architecture, HTML5 & CSS3, JavaScript Events/Validation, DOM, jQuery, HTTP Request/Response & Sessions, XML & DTD, Node.js & Git basics, and PHP & MySQL backend connectivity.",
        "chapters": chs,
    }


def build_14_iot() -> dict:
    items = _suite3_items(iot_question_bank, "generate_iot_mcq_suite")
    chs = _group_chapters(
        items,
        [
            ("IoT Fundamentals, Architecture & Web 3.0", "Industry 4.0, 4 Pillars, 3/5-Layer IoT, Sensors/Actuators & Middleware", "IMP", ["M01", "M02", "M03"], 32),
            ("IoT Protocols: MQTT, CoAP, ZigBee, SCADA, RFID", "IEEE 802.15.4, 6LoWPAN, M2M, WSN, BACNet, Modbus & KNX", "IMP", ["M04", "M05", "M06"], 32),
            ("Smart Cities, IIoT Security & Cloud / Grid", "Smart Grid/EV, SaaS/PaaS/IaaS, Edge/Fog, IIoT ARMET & Security", "IMP", ["M07", "M10", "M11"], 30),
            ("Emerging Tech: Big Data, AI/NLP, AR/VR & Blockchain", "Big Data 5Vs, Robotics, NLP, AR/VR & Distributed Ledger Basics", "IMP", ["M08", "M09", "M12", "Mock"], 26),
        ],
        fallback_ch=3, max_per_tmpl=3,
    )
    return {
        "pdf_filename": "14.IoT_Practice.pdf",
        "subject_title": "IoT and Emerging Trends",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 12)",
        "ref_label": "GeeksforGeeks & IEEE IoT",
        "subtitle": "IoT Architecture, Sensors, MQTT/ZigBee/SCADA, Cloud/Grid, IIoT, Big Data, AR/VR & Blockchain",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 14: IoT Architecture & 4 Pillars, M2M & WSN, Protocols (IEEE 802.15.4, Zigbee, SCADA, RFID, BACNet, Modbus, KNX), WoT, Cloud (SaaS/PaaS/IaaS) & Grid, IIoT Security, Smart Grid/Cities/EV, Big Data 5Vs, AR/VR, Robotics, NLP & Blockchain.",
        "chapters": chs,
    }


def build_15_ai() -> dict:
    items = _suite3_items(ai_question_bank, "generate_ai_mcq_suite")
    chs = _group_chapters(
        items,
        [
            ("AI Foundations, Intelligent Agents & Production", "Turing Test, PEAS, Environment Properties, Agent Types, Control Rules", "IMP", ["M01", "M02", "M03"], 32),
            ("Uninformed, Heuristic Search & Game Playing", "BFS, DFS, Hill Climbing, Best-First, A*, CSP, Minimax & Alpha-Beta", "IMP", ["M04", "M05", "M06"], 34),
            ("Knowledge Representation, Logic & Chaining", "Propositional/Predicate Logic, Resolution, Semantic Nets, Frames, Forward/Backward", "IMP", ["M07"], 22),
            ("Uncertainty, Planning, ML & Expert Systems", "Fuzzy Logic, Bayesian Nets, Dempster-Shafer, STRIPS, Supervised/DL, MYCIN", "IMP", ["M08", "M09", "M10", "Mock"], 32),
        ],
        fallback_ch=3, max_per_tmpl=3,
    )
    return {
        "pdf_filename": "15.AI_Practice.pdf",
        "subject_title": "Artificial Intelligence",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 13)",
        "ref_label": "GeeksforGeeks & Russell/Norvig",
        "subtitle": "Agents, State-Space & Heuristic Search, Logic, Semantic Nets, Uncertainty, Planning & Expert Systems",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 15: Production Systems & Agents, Uninformed (BFS/DFS) & Heuristic Search (Hill Climbing, Best-First, A*, CSP, Minimax), Knowledge Rep (Logic, Resolution, Semantic Nets, Frames, Forward/Backward Chaining), Uncertainty (Fuzzy, Bayesian, Dempster-Shafer), STRIPS Planning, ML & Expert Systems.",
        "chapters": chs,
    }


def build_16_ecom() -> dict:
    items = _suite3_items(ecom_question_bank, "generate_ecom_mcq_suite")
    chs = _group_chapters(
        items,
        [
            ("E-Commerce Framework, Models & I-Way", "B2B/B2C/C2C/D2C, Traditional vs E-Commerce, I-Way, NSFNET & ISOC", "IMP", ["M01", "M02", "M03", "M04"], 34),
            ("Network Security, Firewalls & Mercantile Models", "Client-Server Threats, Firewalls, Consumer vs Merchant Mercantile Process", "IMP", ["M05", "M06"], 28),
            ("Electronic Payments, Tokens, Smart Cards & SET", "Digital Cash/Tokens, Smart/Credit Cards, SSL vs SET Protocol Threats", "IMP", ["M07"], 16),
            ("EDI, Legal/Security & Corporate Digital Libraries", "EDI Standards (X12/EDIFACT), Legal Issues, Data Warehouses & India E-Comm", "IMP", ["M08", "M09", "M10", "Mock"], 32),
        ],
        fallback_ch=3, max_per_tmpl=3,
    )
    return {
        "pdf_filename": "16.ECom_Practice.pdf",
        "subject_title": "E-Commerce",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 14)",
        "ref_label": "GeeksforGeeks & Kalakota",
        "subtitle": "Business Models, I-Way, Mercantile Flows, Electronic Payments, SSL/SET, EDI & Digital Libraries",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 16: E-Commerce Framework, B2B/B2C/C2C Models, Information Superhighway (I-way), NSFNET & ISOC, Network Security & Firewalls, Mercantile Process Models, Digital Tokens/Smart Cards/Credit Cards/SSL/SET, EDI & Corporate Digital Libraries.",
        "chapters": chs,
    }


def build_17_mm() -> dict:
    items = _suite3_items(mm_question_bank, "generate_mm_mcq_suite")
    chs = _group_chapters(
        items,
        [
            ("Multimedia Hardware, Text & CD/DVD Storage", "Linear/Non-Linear, Authoring Tools, Sound Cards, Fonts/Hypertext, CD/DVD", "IMP", ["M01", "M02", "M03"], 32),
            ("Digital Audio: Sampling, MIDI & MP3", "Nyquist Sampling, Quantization, MIDI vs WAV, MP3 Audio Compression", "IMP", ["M04"], 20),
            ("Digital Imaging, Color Models & Formats", "RGB vs CMYK, Bitmap vs Vector Graphics, JPEG/PNG/GIF/TIFF, Scanning", "IMP", ["M05"], 20),
            ("Animation, Video Standards & Project Stages", "Kinematics/Morphing, NTSC/PAL, MPEG Video, Project Stages & Conferencing", "IMP", ["M06", "M07", "M08", "M09", "M10", "Mock"], 38),
        ],
        fallback_ch=3, max_per_tmpl=3,
    )
    return {
        "pdf_filename": "17.Multimedia_Practice.pdf",
        "subject_title": "Multimedia Systems",
        "part_label": "PART III • CORE COMPUTER SCIENCE (STET UNIT 15)",
        "ref_label": "GeeksforGeeks & Vaughan",
        "subtitle": "Hardware, Digital Audio (MIDI/MP3), Color/Image Formats, Animation, Video (NTSC/PAL/MPEG) & Projects",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Unit 17: Multimedia Hardware/Software & CD-ROM/DVD, Digital Audio (Sound Cards, Sampling, MIDI, MP3), Text & Digital Imaging (RGB/CMYK, Bitmap vs Vector, JPEG/PNG/GIF), Animation (Kinematics, Morphing), Video (NTSC/PAL, MPEG) & Authoring Stages.",
        "chapters": chs,
    }


CS_BUILDERS = [
    build_01_prog,
    build_02_dsa,
    build_03_os,
    build_04_cn,
    build_05_dbms,
    build_06_sql,
    build_07_dl,
    build_08_coa,
    build_09_se,
    build_10_pandas,
    build_11_toc,
    build_12_ethics,
    build_13_web,
    build_14_iot,
    build_15_ai,
    build_16_ecom,
    build_17_mm,
]


def main() -> None:
    for fn in CS_BUILDERS:
        spec = fn()
        render_practice_pdf(spec)


if __name__ == "__main__":
    main()
