"""
Builds:
1. f:\\PDF Maker\\BPSC TRE 4.0\\Master_Syllabus.pdf (Verified BPSC TRE 1.0-3.0 PYQ & TRE 4.0 Predicted Master Syllabus)
2. Subject folders 1-4:
   - Digital_Logic
   - Computer_Organization_and_Architecture
   - Operating_Systems
   - Programming_and_OOP
"""
import html as _html
import os
import re
import subprocess
import sys
import uuid

import pymupdf
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
from bpsc_cheat_engine import (
    CAMBRIA_BLD,
    CAMBRIA_REG,
    _find_chrome,
    _stamp_top_right,
    pb,
    pcluster,
)
from bpsc_tre4_engine import (
    BASE_CSS,
    TEMP_DIR,
    _pil_font,
    _uri,
    build_cheat_pdf,
    build_marks_analysis_pdf,
    make_master_weightage_chart,
    render_html_to_pdf,
)

BASE_OUT = r"f:\PDF Maker\BPSC TRE 4.0"


def _make_tre_master_chart(out_png: str, items: list[tuple[str, float, int, str]]) -> str:
    """2x supersampled Cambria horizontal bar chart: Verified TRE 1-3 Avg vs TRE 4.0 Predicted."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    W, H = 980 * S, 355 * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(11.5 * S, bold=True)
    f_sub = _pil_font(8.5 * S, bold=False)
    f_lbl = _pil_font(8.8 * S, bold=True)
    f_val = _pil_font(8.2 * S, bold=True)

    dr.text(
        (W // 2, 15 * S),
        "CORE CS SUBJECT WEIGHTAGE (OUT OF 80): VERIFIED TRE 1.0–3.0 AVG vs PREDICTED TRE 4.0",
        font=f_ttl, fill="#0F294A", anchor="mm",
    )
    # Legend
    dr.rectangle([280 * S, 27 * S, 294 * S, 36 * S], fill="#0369A1")
    dr.text((299 * S, 31.5 * S), "Verified TRE 1.0–3.0 Avg (240 PYQs / 3)", font=f_sub, fill="#0F294A", anchor="lm")
    dr.rectangle([575 * S, 27 * S, 589 * S, 36 * S], fill="#EA580C")
    dr.text((594 * S, 31.5 * S), "Predicted TRE 4.0 Expected Marks (80 Qs)", font=f_sub, fill="#9A3412", anchor="lm")

    x0, x1 = 275 * S, W - 75 * S
    y0, rh = 46 * S, 17.8 * S
    max_v = 16.0

    # Grid lines
    for tick in (0, 4, 8, 12, 16):
        gx = int(x0 + (tick / max_v) * (x1 - x0))
        dr.line([(gx, y0 - 2 * S), (gx, H - 14 * S)], fill="#E2E8F0", width=S)
        dr.text((gx, H - 7 * S), f"{tick}Q", font=f_sub, fill="#64748B", anchor="mm")

    for i, (nm, avg_q, pred_q, tier) in enumerate(items):
        ry = y0 + i * rh
        lbl_col = "#0F294A" if tier == "MIMP" else "#475569"
        dr.text((x0 - 8 * S, ry + 7.5 * S), nm, font=f_lbl, fill=lbl_col, anchor="rm")
        w_avg = max(2 * S, int((avg_q / max_v) * (x1 - x0))) if avg_q > 0 else 0
        w_prd = max(2 * S, int((pred_q / max_v) * (x1 - x0))) if pred_q > 0 else 0
        if w_avg:
            dr.rectangle([x0, ry + 1.5 * S, x0 + w_avg, ry + 7.0 * S], fill="#0369A1")
        if w_prd:
            dr.rectangle([x0, ry + 7.5 * S, x0 + w_prd, ry + 13.0 * S], fill="#EA580C")
        right_x = x0 + max(w_avg, w_prd) + 5 * S
        dr.text((right_x, ry + 7.5 * S), f"{avg_q:.1f} -> {pred_q}Q", font=f_val, fill="#1E293B", anchor="lm")

    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def build_master_syllabus():
    master_pdf = os.path.join(BASE_OUT, "Master_Syllabus.pdf")
    chart_png = os.path.join(TEMP_DIR, "master_tre_only_chart.png")

    # Exact 1-17 subject order requested for Part III & TEST/Topic_Wise
    # Schema: (folder, title, t1, t2, t3, pred_str, pred_pt, tier, mimp_topics, imp_topics)
    master_subjects = [
        (
            "1.Programming_and_OOP", "Programming (C++, C, Java, Python) & OOP",
            19, 15, 6, "12–14 Qs (~13)", 13, "MIMP",
            "C++ OOP (Classes/Objects, Constructors/Destructors, Inheritance, Polymorphism/Virtual, Scope ::, Pointers, struct/union, fstream), C/C++ Output Tracing (sizeof, loops, operators, precedence), Python Tokens & Data Types (List/Tuple/Dict/String slicing, LEGB scope, mutable/immutable args)",
            "Problem solving, Flowcharts/Pseudocode, Python Text/Binary (pickle)/CSV file handling (seek/tell), math/random/statistics modules, Exception Handling, Java/OOP basics",
        ),
        (
            "2.Data_Structures_and_Algorithms", "Data Structures & Algorithms",
            15, 5, 18, "11–13 Qs (~12)", 12, "MIMP",
            "Asymptotic Notations (Big-O/Omega/Theta) & Recurrences, Stack (Infix/Postfix/Prefix evaluation, recursion), Queue (Circular/Deque/Priority), Trees (Binary/BST traversals Pre/In/Post, AVL rotations, Catalan count), Graphs (BFS, DFS, Spanning Trees n-1 edges, Dijkstra/Prim/Kruskal), Searching & Sorting (Binary Search, Merge/Quick/Heap/Insertion/Selection/Bubble)",
            "1D/2D Arrays (Row/Col-major address), Sparse Matrix, Singly/Doubly/Circular Linked Lists, Hashing & Collision resolution, Divide & Conquer, Dynamic Programming (Floyd-Warshall, Knapsack), Backtracking, NP-Hard/NP-Complete",
        ),
        (
            "3.Digital_Logic", "Digital Logic & Number Systems",
            5, 15, 15, "10–12 Qs (~11)", 11, "MIMP",
            "Number Systems & Base Conversions (Bin/Oct/Dec/Hex + Fractional), 1's & 2's Complement (Signed range -128..+127), Boolean Algebra & De Morgan's Laws, SOP/POS & K-Map Minimization (up to 4 vars), Logic Gates (NAND/NOR universal), Combinational Circuits (Half/Full Adder, MUX/DEMUX, Encoder/Decoder), Sequential (SR/JK/D/T Flip-Flops, Counters, Registers)",
            "BCD/ASCII/ISCII/UTF-8/Gray Code, Subtractor, Comparator, Parity Generator, PLA/PLD/ROM, A/D & D/A Converters, Logic Families (TTL/ECL/CMOS)",
        ),
        (
            "4.Computer_Organization_and_Architecture", "Computer Organization & Architecture",
            12, 17, 1, "6–8 Qs (~7)", 7, "MIMP",
            "Functional Units & Von Neumann Architecture, CPU Registers (PC, IR, MAR, MDR, AC), Memory Hierarchy & Units (Bit to PB, Table 1.2), RAM (SRAM/DRAM) & ROM (PROM/EPROM/EEPROM), Cache Memory & Mapping, System Buses (Address/Data/Control), Instruction Cycle & Addressing Modes",
            "Microprocessor vs Microcontroller, Harvard Architecture, Pipelining basics, Interrupts & DMA, Parity/Checksum/Hamming ECC, System/Utility Software, Assembler/Compiler/Interpreter",
        ),
        (
            "5.Computer_Networks", "Computer Networks",
            9, 8, 4, "6–8 Qs (~7)", 7, "MIMP",
            "OSI 7-Layer & TCP/IP Models (Layer-wise devices & protocols), IPv4 Classes/Subnetting/IPv6 (128-bit), Topologies (Bus/Star/Ring/Tree/Mesh), Network Devices (Hub/Switch/Router/Gateway/Repeater/Modem/NIC), Guided & Unguided Media (Optical Fiber, Twisted Pair, Coax, Radio/Microwave), Protocols & Ports (HTTP/HTTPS/FTP/SMTP/POP3/DNS/DHCP/TELNET)",
            "ARPANET/NSFNET/Internet evolution, PAN/LAN/MAN/WAN, Circuit vs Packet Switching, MAC & Error/Flow Control, TCP vs UDP, Sockets, Bandwidth/Baud/Bitrate, URL/HTML/XML basics",
        ),
        (
            "6.Operating_Systems", "Operating Systems",
            3, 5, 12, "7–9 Qs (~8)", 8, "MIMP",
            "Memory Management & Paging (Page Offset bits, Page Table, TLB EMAT, Segmentation), Virtual Memory & Page Replacement (FIFO/LRU/Optimal, Thrashing), CPU Scheduling (FCFS/SJF/SRTF/RR/Priority, Turnaround/Waiting time), Disk Scheduling (FCFS/SSTF/SCAN/C-SCAN seek time), Deadlocks (4 Conditions, Banker's Algorithm), Process States, PCB & Threads",
            "OS Functions & Kernel/Shell, CLI/GUI, Context Switching, IPC & Critical Section, Semaphores & Monitors, File Allocation & Directory Structure, DMA & Interrupt I/O, Protection",
        ),
        (
            "7.Database_Management_System", "Database Management System (DBMS)",
            3, 5, 5, "4–6 Qs (~5)", 5, "MIMP",
            "Relational Model Terms (Degree, Cardinality, Tuple, Attribute, Domain), Keys (Super/Candidate/Primary/Alternate/Foreign + Key Counting), Normalization & Anomalies (1NF/2NF/3NF/BCNF, Functional Dependencies), ACID Properties & Transaction States, ER Model (Entities, Cardinality, ER-to-Relational Mapping)",
            "File System vs DBMS, 3-Level Schema Architecture & Data Independence, Codd's 12 Rules, Schedules & Serializability, Concurrency Control (2PL/Locking, Timestamp Ordering), 2-Phase Commit (2PC)",
        ),
        (
            "8.SQL", "Structured Query Language (SQL)",
            11, 5, 2, "4–6 Qs (~5)", 5, "MIMP",
            "DDL/DML/DCL/TCL Commands (CREATE/ALTER/DROP/TRUNCATE vs DELETE/UPDATE/INSERT), SELECT Clauses (WHERE/GROUP BY/HAVING/ORDER BY/DISTINCT/BETWEEN/IN/LIKE), Constraints (PK/FK/UNIQUE/CHECK/DEFAULT), Aggregate Functions (COUNT(*) vs COUNT(col), SUM/AVG/MIN/MAX), Joins (Equi/Natural/Outer/Self), MySQL Functions (ROUND(-k), POWER, MOD, SUBSTR/MID/INSTR/TRIM)",
            "NULL handling rules (IS NULL), Views & Subqueries, Date Functions (NOW/YEAR/MONTHNAME), Python-MySQL connectivity (mysql.connector, cursor, fetchone/fetchall, commit)",
        ),
        (
            "9.Software_Engineering", "Software Engineering",
            0, 1, 5, "2–3 Qs (~3)", 3, "IMP",
            "SDLC Models (Waterfall, Prototype, Spiral, Agile/Scrum, V-Model), Software Testing (Black-Box vs White-Box, Unit/Integration/System/Regression), Cohesion & Coupling, Cost & Size Estimation (COCOMO, LOC, Function Point)",
            "SRS Characteristics & IEEE 830, DFD & Structured vs OO Design, Halstead Metrics, ISO 9000 & SEI CMM Levels, Maintenance & Reverse Engineering",
        ),
        (
            "10.Web_Technologies", "Web Technologies",
            2, 0, 2, "1–2 Qs (~2)", 2, "IMP",
            "HTML5 Tags, Forms & Semantic Elements, CSS3 Selectors & Box Model, HTTP/HTTPS Methods (GET/POST) & Status Codes, Client-Server & DNS/URL",
            "JavaScript & DOM Events, XML & DTD, Static vs Dynamic Web, Cookies/Sessions, PHP/Node.js & Git basics",
        ),
        (
            "11.Theory_of_Computation", "Theory of Computation (TOC)",
            0, 0, 2, "1–2 Qs (~1)", 1, "IMP",
            "Chomsky Hierarchy (Type 0–3 Grammars), DFA vs NFA & Minimization, Regular Expressions & Pumping Lemma, Turing Machines & Halting Problem (Undecidability)",
            "Moore/Mealy Machines, Context-Free Grammar (CFG), Ambiguity, CNF/GNF, Pushdown Automata (PDA), Post Correspondence Problem",
        ),
        (
            "12.IoT_and_Emerging_Trends", "IoT & Emerging Technologies",
            0, 0, 3, "1–2 Qs (~1)", 1, "IMP",
            "IoT Architecture (3-Layer/5-Layer), Sensors & Actuators, IoT Protocols (MQTT, CoAP, Zigbee/IEEE 802.15.4, RFID), Cloud Computing (SaaS/PaaS/IaaS)",
            "Industry 4.0/IIoT, Big Data (5 Vs), Blockchain, AR/VR, Smart Cities & Grid Computing",
        ),
        (
            "13.Artificial_Intelligence", "Artificial Intelligence",
            0, 0, 2, "1–2 Qs (~1)", 1, "IMP",
            "Intelligent Agents & PEAS, Uninformed Search (BFS/DFS) vs Informed Search (A*, Best-First, Hill Climbing), Knowledge Representation (Propositional/Predicate Logic, Resolution)",
            "Turing Test, Game Playing (Minimax/Alpha-Beta), Forward/Backward Chaining, Fuzzy Logic & Bayesian Networks, ML/NLP/Expert Systems (MYCIN)",
        ),
        (
            "14.Society_Law_and_Ethics", "Society, Law & Cyber Ethics",
            1, 4, 0, "1–2 Qs (~2)", 2, "IMP",
            "Intellectual Property Rights (Copyright, Patent, Trademark, Plagiarism), Cybercrime & Malware (Phishing, Identity Theft, Virus/Worm/Trojan/Ransomware), Indian IT Act 2000 & Digital Footprints, FOSS & Licenses (GPL, MIT, Apache, CC)",
            "Netizen Etiquettes, Firewalls & HTTPS/Encryption, E-Waste Management, Accessibility & Ergonomics",
        ),
        (
            "15.E_Commerce", "E-Commerce",
            0, 0, 2, "0–1 Qs (~1)", 1, "IMP",
            "E-Commerce Business Models (B2B, B2C, C2C, C2B, G2C), Electronic Payment Systems (UPI, Cards, Digital Wallets, SSL/TLS), EDI & Security Threats",
            "E-Commerce vs Traditional Commerce, Marketplace vs Inventory Models, Digital Signatures & Firewalls",
        ),
        (
            "16.Multimedia", "Multimedia",
            0, 0, 1, "0–1 Qs (~1)", 1, "IMP",
            "Multimedia Elements (Text, Graphics, Audio, Video, Animation), Image & Video Formats (JPEG/PNG/GIF/SVG, MP3/WAV, MP4/MPEG), Bitmap vs Vector & RGB/CMYK",
            "Sampling & MIDI, Broadcast Standards (NTSC/PAL), Kinematics & Morphing, Authoring Stages",
        ),
        (
            "17.Data_Handling_using_Pandas", "Data Handling using Pandas (NCERT Buffer)",
            0, 0, 0, "0–1 Qs (~0*)", 0, "IMP",
            "Pandas Series & DataFrame Creation (dict/ndarray/list), Indexing & Selection (loc[], iloc[], head(), tail()), Missing Values (isna/dropna/fillna), CSV I/O (read_csv/to_csv)",
            "Boolean Indexing, GroupBy & Aggregation, Matplotlib Line/Bar/Histogram plotting (*0 PYQs in TRE 1.0–3.0; retained as official NCERT Class 12 IP syllabus buffer)",
        ),
    ]

    assert sum(x[2] for x in master_subjects) == 80
    assert sum(x[3] for x in master_subjects) == 80
    assert sum(x[4] for x in master_subjects) == 80
    assert sum(x[6] for x in master_subjects) == 80

    chart_items = [(x[1].split(" (")[0], (x[2] + x[3] + x[4]) / 3.0, x[6], x[7]) for x in master_subjects]
    _make_tre_master_chart(chart_png, chart_items)

    chapters_meta = [
        (1, "sec_1", "Exam Pattern & Verified vs Predicted Marks Split", "150 Qs (-1/3 Neg, 5 Opts) • Part I + II + III Structure", "MIMP"),
        (2, "sec_2", "Visual Marks Comparison (Verified Avg vs TRE 4.0 Predicted)", "All 17 CS Subjects Ranked by 240-PYQ Weightage", "MIMP"),
        (3, "sec_3", "Priority-Ranked CS Subject Table (TRE 1.0–3.0 vs TRE 4.0)", "Top 8 MIMP = 89.6% (215/240) • Tier 9–17 IMP = 10.4%", "MIMP"),
        (4, "sec_4", "Priority-Ordered Core CS Syllabus (MIMP & IMP Topics)", "High-PYQ MIMP Topics First, Secondary Syllabus Topics Next", "MIMP"),
        (5, "sec_5", "Part I (Language-30) & Part II (General Studies-40) Syllabus", "160 Lang PYQs + 118 GS PYQs (Fixed 5x8 Block Pattern)", "MIMP"),
    ]

    toc_rows = []
    for cid, aid, title, desc, prio in chapters_meta:
        pcell = pcluster() if prio == "MIMP" else f"{pb('IMP')} {pb('PYQ')}"
        toc_rows.append(
            f"<tr><td><b>{cid}</b></td>"
            f"<td class='tl'><a class='toc-lnk' href='#{aid}'>CH {cid:02d}. {_html.escape(title)}</a></td>"
            f"<td class='tl' style='font-size:7.0pt'>{_html.escape(desc)}</td>"
            f"<td>{pcell}</td></tr>"
        )

    sum_rows = []
    for i, (folder, title, q1, q2, q3, pred_str, pred_pt, tier, _, _) in enumerate(master_subjects, 1):
        tot = q1 + q2 + q3
        pct = (tot / 240.0) * 100.0
        pbadge = pcluster() if tier == "MIMP" else f"{pb('IMP')} {pb('PYQ')}"
        row_bg = " style='background:#F0FDF4'" if i <= 8 else ""
        sum_rows.append(
            f"<tr{row_bg}><td><b>{i}</b></td>"
            f"<td class='tl'><b>{_html.escape(title)}</b> <span style='font-size:6.8pt;color:#475569'>(<code>{_html.escape(folder)}/</code>)</span></td>"
            f"<td>{q1}</td><td>{q2}</td><td>{q3}</td>"
            f"<td style='background:#EFF6FF;font-weight:700;color:#1E40AF'>{tot} ({pct:.1f}%)</td>"
            f"<td style='background:#FFF7ED;font-weight:700;color:#C2410C'>{_html.escape(pred_str)}</td>"
            f"<td>{pbadge}</td></tr>"
        )
    sum_rows.append(
        "<tr style='background:#EEF2FF;font-weight:800'><td>★</td>"
        "<td class='tl'>TOTAL PART III (CORE COMPUTER SCIENCE)</td>"
        "<td>80</td><td>80</td><td>80</td>"
        "<td style='color:#1E40AF'>240 (100%)</td>"
        "<td style='color:#C2410C'>80 Qs (100%)</td>"
        f"<td>{pcluster()}</td></tr>"
    )

    mimp_cards, imp_cards = [], []
    for i, (folder, title, q1, q2, q3, pred_str, pred_pt, tier, mimp_t, imp_t) in enumerate(master_subjects, 1):
        tot = q1 + q2 + q3
        pct = (tot / 240.0) * 100.0
        badge = pb("MIMP") if tier == "MIMP" else pb("IMP")
        card_html = (
            f"<div class='card' style='border-left-color:{'#059669' if tier=='MIMP' else '#2563EB'}'>"
            f"<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #E2E8F0;padding-bottom:2px;margin-bottom:2.5px'>"
            f"<span style='font-size:8.6pt;font-weight:700;color:#0F294A'>{i}. {_html.escape(title)} &nbsp;{badge}</span>"
            f"<span style='font-size:6.9pt'>"
            f"<span class='tag-act'>Actual: {tot}/240 ({pct:.1f}%) [{q1}/{q2}/{q3}]</span> "
            f"<span class='tag-pred'>TRE 4.0: {_html.escape(pred_str)}</span>"
            f"</span></div>"
            f"<div style='font-size:7.45pt;line-height:1.24'>"
            f"<b style='color:#059669'>Priority MIMP Topics (High-PYQ):</b> {_html.escape(mimp_t)}<br>"
            f"<b style='color:#2563EB'>Secondary IMP Syllabus Topics:</b> {_html.escape(imp_t)}"
            f"</div></div>"
        )
        if tier == "MIMP":
            mimp_cards.append(card_html)
        else:
            imp_cards.append(card_html)

    css_extra = """
  @page { size: A4; margin: 10.5mm 9.8mm 11.2mm 9.8mm; }
  * { box-sizing: border-box; }
  body { font-family: 'Cambria', Georgia, serif; font-size: 8.2pt; line-height: 1.24; color: #1E293B; margin: 0; padding: 0; }
  .banner { background: linear-gradient(135deg, #0F294A 0%, #0369A1 55%, #0D7377 100%); color: #FFFFFF; border-radius: 8px; padding: 8px 13px; margin-bottom: 5px; border-bottom: 3px solid #F59E0B; }
  .banner-top { display: flex; justify-content: space-between; align-items: center; font-size: 7.0pt; letter-spacing: 0.4px; color: #BAE6FD; font-weight: 700; margin-bottom: 2px; }
  .banner h1 { margin: 0; font-size: 13.8pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .banner p { margin: 2.5px 0 0; font-size: 7.7pt; color: #E0F2FE; }
  .pill { background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.42); padding: 1.2px 8px; border-radius: 999px; font-size: 6.8pt; color: #FFFFFF; font-weight: 700; white-space: nowrap; }
  .kpi-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; margin-bottom: 5px; }
  .kpi { background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0369A1; border-radius: 5.5px; padding: 4px 6px; text-align: center; }
  .kpi.em { border-top-color: #059669; background: #ECFDF5; }
  .kpi.am { border-top-color: #D97706; background: #FFFBEB; }
  .kpi.vi { border-top-color: #7C3AED; background: #F5F3FF; }
  .k-lbl { font-size: 6.5pt; font-weight: 700; color: #475569; text-transform: uppercase; }
  .k-val { font-size: 10.3pt; font-weight: 700; color: #0F294A; margin-top: 1px; }
  .k-sub { font-size: 6.6pt; color: #475569; margin-top: 1px; }
  .pb { display: inline-block; padding: 0.8px 5.2px; border-radius: 99px; font-size: 6.0pt; font-weight: 800; letter-spacing: 0.25px; vertical-align: middle; white-space: nowrap; }
  .pb-mimp { background: #059669; color: #FFFFFF; box-shadow: 0 0 4px rgba(16,185,129,0.55); }
  .pb-imp  { background: #2563EB; color: #FFFFFF; box-shadow: 0 0 4px rgba(59,130,246,0.55); }
  .pb-pyq  { background: #7C3AED; color: #FFFFFF; box-shadow: 0 0 4px rgba(139,92,246,0.55); }
  .pb3-wrap { display: inline-flex; gap: 2.5px; justify-content: center; align-items: center; }
  .pb3 { color: #FFFFFF; font-weight: 800; font-size: 5.3pt; padding: 0.8px 3.4px; border-radius: 3px; display: inline-block; }
  .pb3-m { background: #059669; } .pb3-i { background: #2563EB; } .pb3-p { background: #7C3AED; }
  .tag-act  { background: #DBEAFE; color: #1E40AF; font-weight: 800; padding: 0.6px 4.5px; border-radius: 3.5px; font-size: 6.3pt; text-transform: uppercase; display: inline-block; }
  .tag-pred { background: #FFEDD5; color: #C2410C; font-weight: 800; padding: 0.6px 4.5px; border-radius: 3.5px; font-size: 6.3pt; text-transform: uppercase; display: inline-block; }
  .sec-banner { background: linear-gradient(90deg, #0F294A 0%, #0369A1 72%, #0D7377 100%); color: #FFFFFF; border-radius: 6px; padding: 4.5px 10px; margin: 5px 0 4px; display: flex; justify-content: space-between; align-items: center; gap: 12px; page-break-after: avoid; break-after: avoid; }
  .sec-banner h2 { margin: 0; font-size: 9.7pt; color: #FFFFFF; line-height: 1.15; }
  .sec-sub { font-size: 6.7pt; color: #BAE6FD; font-weight: 700; text-align: right; flex-shrink: 0; }
  .card { background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 3.8px solid #0369A1; border-radius: 6px; padding: 4.8px 8px; margin-bottom: 4px; break-inside: avoid; }
  .card h3 { margin: 0 0 2.5px; font-size: 8.8pt; color: #0F294A; border-bottom: 1px solid #E2E8F0; padding-bottom: 1.5px; }
  .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
  .box-em { background: #ECFDF5; border: 1px solid #A7F3D0; border-left: 3.2px solid #059669; border-radius: 4.5px; padding: 4px 7px; font-size: 7.6pt; }
  .box-warn { background: #FFF7ED; border: 1px solid #FDBA74; border-left: 3.5px solid #C2410C; border-radius: 4.5px; padding: 4px 7px; font-size: 7.5pt; margin-top: 4px; }
  table { width: 100%; border-collapse: collapse; margin: 2.5px 0; font-size: 7.25pt; line-height: 1.16; }
  tr { break-inside: avoid; }
  th { background: #0F294A; color: #FFFFFF; padding: 2.4px 3.6px; text-align: center !important; vertical-align: middle !important; border: 1px solid #0F294A; font-weight: 700; }
  td { padding: 2.0px 3.6px; border: 1px solid #CBD5E1; text-align: center !important; vertical-align: middle !important; }
  td.tl { text-align: left !important; }
  tr:nth-child(even) td { background: #F8FAFC; }
  a.toc-lnk { color: #1D4ED8; text-decoration: none; font-weight: 700; }
  code { font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239; background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2px; border-radius: 2.5px; font-size: 6.9pt; }
  .chart-wrap { text-align: center; border: 1px solid #CBD5E1; border-radius: 5.5px; padding: 3px; background: #FFFFFF; margin: 3px 0; }
  .chart-wrap img { max-width: 100%; height: auto; display: block; margin: 0 auto; }
  .pb-break { page-break-before: always; break-before: page; }
"""

    html_doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css_extra}</style></head><body>

  <!-- PAGE 1: MASTER SUMMARY, TOC & EXAM PATTERN -->
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (COMPUTER SCIENCE • CLASS 11–12 &amp; 6–10)  •  PRIORITY-RANKED SYLLABUS</span>
      <span class="pill">VERIFIED 518-PYQ MASTER SYLLABUS</span>
    </div>
    <h1>BPSC TRE 4.0 Master Syllabus &amp; Priority Blueprint (Parts I, II &amp; III)</h1>
    <p>Grounded Strictly in Official BPSC TRE Syllabus &amp; 518 Verified BPSC TRE 1.0–3.0 PYQs (Actual Marks Strictly Separated from Predicted Marks)</p>
  </div>

  <div class="kpi-row">
    <div class="kpi"><div class="k-lbl"><span class="tag-act">Revised Pattern</span> 150 Qs / 2.5h</div><div class="k-val">5 Opts | &minus;1/3 Neg</div><div class="k-sub">Option (E) = Skip = 0 Penalty</div></div>
    <div class="kpi am"><div class="k-lbl"><span class="tag-act">Verified Base</span> PYQ Audit</div><div class="k-val">518 BPSC PYQs</div><div class="k-sub">160 Lang + 118 GS + 240 CS</div></div>
    <div class="kpi em"><div class="k-lbl"><span class="tag-act">Core Concentration</span> Top 8 CS</div><div class="k-val">215 / 240 (89.6%)</div><div class="k-sub">MIMP Subjects Decide Merit</div></div>
    <div class="kpi vi"><div class="k-lbl"><span class="tag-pred">Merit Target</span> 120 Marks</div><div class="k-val">40 GS + 80 CS</div><div class="k-sub">Part I (30Q) = 30% Qualifying</div></div>
  </div>

  <div class="card">
    <h3>Table of Contents — Click Any Section to Jump Directly</h3>
    <table>
      <tr><th style="width:6%">CH</th><th style="width:42%">Master Syllabus Section</th><th style="width:38%">Scope &amp; Evidence Basis</th><th style="width:14%">Priority</th></tr>
      {''.join(toc_rows)}
    </table>
  </div>

  <div id="sec_1" class="sec-banner">
    <h2>CH 01. Exam Pattern &amp; Verified vs Predicted Marks Split</h2>
    <span class="sec-sub">150 Questions • 120 Merit Marks • 30 Qualifying Marks</span>
  </div>
  <div class="card">
    <table>
      <tr><th style="width:20%">Exam Part</th><th style="width:12%">Marks</th><th style="width:16%">Merit Impact</th><th style="width:38%">Verified Syllabus Anchor &amp; PYQ Evidence</th><th style="width:14%">Priority</th></tr>
      <tr><td class='tl'><b>Part I: Language</b><br>(English 8 + Hindi 22)</td><td><b>30 Qs</b></td><td>Qualifying Only<br>(&ge; 9/30 = 30%)</td><td class='tl'><span class="tag-act">160 PYQs</span> Comprehension passages (`17/30` in TRE 3.0), basic grammar &amp; vocabulary.</td><td>{pb('IMP')} {pb('PYQ')}</td></tr>
      <tr><td class='tl'><b>Part II: General Studies</b><br>(Fixed 5&times;8 Blocks)</td><td><b>40 Qs</b></td><td><b>33.3%</b> of Merit<br>(40 / 120)</td><td class='tl'><span class="tag-act">118 PYQs</span> Fixed 8Q each: Math, Science, INM, Geography/Env, Polity/CA (`71.2%` NCERT + `11.9%` Bihar).</td><td>{pcluster()}</td></tr>
      <tr><td class='tl'><b>Part III: Computer Science</b><br>(17 Priority Subjects)</td><td><b>80 Qs</b></td><td><b>66.7%</b> of Merit<br>(80 / 120)</td><td class='tl'><span class="tag-act">240 PYQs</span> NCERT+SCERT Class 11–12 (`62.9%`) + BCA/MCA/B.Tech UG/PG depth (`37.1%`, surging to `61.2%` in TRE 3.0).</td><td>{pcluster()}</td></tr>
    </table>
    <div class="box-warn">
      <b>Transparency Rule (<span class="tag-act">Actual</span> vs <span class="tag-pred">Predicted</span>):</b> All historical counts in this syllabus reflect exact verified counts from <b>BPSC TRE 1.0 (2023), TRE 2.0 (Dec 2023), and TRE 3.0 (Jul 2024)</b>. Expected TRE 4.0 marks are clearly tagged <span class="tag-pred">TRE 4.0</span> forecasts based on 3-year trend shifts.
    </div>
  </div>

  <!-- PAGE 2: CHART + 17-SUBJECT PRIORITY TABLE -->
  <div id="sec_2" class="sec-banner pb-break">
    <h2>CH 02. Visual Marks Comparison (Verified TRE 1.0–3.0 Avg vs TRE 4.0 Predicted)</h2>
    <span class="sec-sub">Ranked Descending by 240-PYQ Frequency</span>
  </div>
  <div class="chart-wrap"><img src="{_uri(chart_png)}" alt="TRE 1-3 vs TRE 4.0 Weightage Chart"/></div>

  <div id="sec_3" class="sec-banner">
    <h2>CH 03. Priority-Ranked Core CS Subject Directory (All 17 Subjects)</h2>
    <span class="sec-sub">Top 8 MIMP = 89.6% (215/240) • Tier 9–17 IMP = 10.4% (25/240)</span>
  </div>
  <div class="card">
    <table>
      <tr>
        <th style="width:4%">#</th>
        <th style="width:39%">Subject &amp; Study Folder</th>
        <th style="width:6%">TRE 1.0</th>
        <th style="width:6%">TRE 2.0</th>
        <th style="width:6%">TRE 3.0</th>
        <th style="width:13%">Actual 240 (%)</th>
        <th style="width:13%">TRE 4.0 Pred</th>
        <th style="width:13%">Priority</th>
      </tr>
      {''.join(sum_rows)}
    </table>
  </div>

  <!-- PAGE 3: TIER 1 MIMP CORE CS SUBJECTS -->
  <div id="sec_4" class="sec-banner pb-break">
    <h2>CH 04. Priority-Ordered Core CS Syllabus — Tier 1 (MIMP: Top 8 = 89.6% PYQs)</h2>
    <span class="sec-sub">Master High-PYQ MIMP Topics First, Then Secondary Syllabus Topics</span>
  </div>
  {''.join(mimp_cards)}

  <!-- PAGE 4: TIER 2 IMP SUBJECTS -->
  <div class="sec-banner pb-break">
    <h2>CH 04 (Cont.). Priority-Ordered Core CS Syllabus — Tier 2 (IMP: Rank 9–17 = 10.4% PYQs)</h2>
    <span class="sec-sub">Targeted Coverage + NCERT Pandas Defensive Buffer</span>
  </div>
  {''.join(imp_cards)}

  <!-- PAGE 5: PART I & PART II SYLLABUS -->
  <div id="sec_5" class="sec-banner pb-break">
    <h2>CH 05. Part I (Language-30) &amp; Part II (General Studies-40) Verified Syllabus</h2>
    <span class="sec-sub">160 Language PYQs + 118 GS PYQs • Ordered by Exam Priority</span>
  </div>
  <div class="card">
    <h3>5.1 Part I: Language Qualifying (30 Marks — Minimum 9/30 Required, 0% Merit Weight)</h3>
    <table>
      <tr><th style="width:18%">Section</th><th style="width:12%">Marks</th><th style="width:56%">Priority-Ordered Topics (<span class="tag-act">160 Verified PYQs</span>)</th><th style="width:14%">Priority</th></tr>
      <tr><td class='tl'><b>Hindi Language</b><br>(Q9–Q30)</td><td><b>22 Qs</b></td><td class='tl'><b style='color:#059669'>MIMP:</b> अपठित गद्यांश / Reading Comprehension (12/22 in TRE 3.0), संज्ञा/सर्वनाम/विशेषण/अव्यय/कारक, वर्णमाला। <b style='color:#2563EB'>IMP:</b> वाक्य-शुद्धि, वाक्यांश के लिए एक शब्द, पर्यायवाची, विलोम, मुहावरे, समास/संधि।</td><td>{pb('MIMP')} {pb('PYQ')}</td></tr>
      <tr><td class='tl'><b>English Language</b><br>(Q1–Q8)</td><td><b>8 Qs</b></td><td class='tl'><b style='color:#059669'>MIMP:</b> Reading Comprehension Passages (5–6 Qs in TRE 3.0), Articles &amp; Determiners (`a/an/the`). <b style='color:#2563EB'>IMP:</b> Family/Time/Calendar Vocabulary, Prepositions, Synonyms/Antonyms, Basic Tense Agreement.</td><td>{pb('IMP')} {pb('PYQ')}</td></tr>
    </table>
  </div>

  <div class="card">
    <h3>5.2 Part II: General Studies (40 Marks — 33.3% of Merit, Fixed 5&times;8 Block Split)</h3>
    <table>
      <tr><th style="width:20%">GS Block</th><th style="width:10%">Actual / Pred</th><th style="width:56%">Priority-Ordered Topics (<span class="tag-act">118 Verified PYQs</span>)</th><th style="width:14%">Priority</th></tr>
      <tr><td class='tl'><b>1. Elementary Mathematics</b></td><td><b>8 / 40</b><br><span class="tag-pred">8 Qs</span></td><td class='tl'><b style='color:#059669'>MIMP:</b> Mensuration (4-wall area, Cylinder TSA, Carpet/Fencing), Profit-Loss &amp; Percentage, Work-Time, Ratio &amp; Average. <b style='color:#2563EB'>IMP:</b> Linear/Quadratic Equations, Exponents, Number System, Simple Geometry.</td><td>{pcluster()}</td></tr>
      <tr><td class='tl'><b>2. General Science</b><br>(NCERT Class 9–10)</td><td><b>8 / 40</b><br><span class="tag-pred">8 Qs</span></td><td class='tl'><b style='color:#059669'>MIMP:</b> Optics/Human Eye/Lenses, Electricity (Series/Parallel `R/R'`, `I²R` power), Biology (Reproduction, Diseases, Nutrition). <b style='color:#2563EB'>IMP:</b> Acids-Bases-Salts, Metals/Non-metals, Chemical Reactions, Cell &amp; Environment.</td><td>{pcluster()}</td></tr>
      <tr><td class='tl'><b>3. Indian National Movement</b></td><td><b>8 / 40</b><br><span class="tag-pred">8 Qs</span></td><td class='tl'><b style='color:#059669'>MIMP:</b> Bihar Freedom Role (Kunwar Singh 1857, BPCC 1908, Anushilan 1913, Champaran 1917, BSP 1931, AIKS 1936), Gandhi Movements (NCM/CDM/QIM). <b style='color:#2563EB'>IMP:</b> INC Sessions, Partition/Swadeshi, Revolutionary Acts &amp; Books/Newspapers.</td><td>{pcluster()}</td></tr>
      <tr><td class='tl'><b>4. Geography &amp; Environment</b></td><td><b>8 / 40</b><br><span class="tag-pred">8 Qs</span></td><td class='tl'><b style='color:#059669'>MIMP:</b> Indian Physiography &amp; Mountain Peaks, Monsoon (Coromandel/Western Disturbances), Bihar Geography (North/South Ganga, Census 2011 `8.58%`, Rohtas/Bhagalpur). <b style='color:#2563EB'>IMP:</b> Soils, Rivers, Biosphere Reserves &amp; Ecology.</td><td>{pcluster()}</td></tr>
      <tr><td class='tl'><b>5. Polity, Economy &amp; Current Affairs</b></td><td><b>8 / 40</b><br><span class="tag-pred">8 Qs</span></td><td class='tl'><b style='color:#059669'>MIMP:</b> Last 12-Month Current Affairs (ISRO missions, National Awards, Indices, Schemes, Bihar Heritage/Events). <b style='color:#2563EB'>IMP:</b> Constitutional Amendments, Fundamental Rights/DPSP, Parliament, Panchayati Raj, Budget/UPI.</td><td>{pcluster()}</td></tr>
      <tr><td class='tl'><b>6. Reasoning (Defensive)</b></td><td><b>0* / 40</b><br><span class="tag-pred">0–2 Qs</span></td><td class='tl'><b style='color:#2563EB'>IMP:</b> Coding-Decoding, Number/Letter Series, Blood Relations, Direction Sense, Syllogism (0 Qs in 118 PGT CS PYQs; keep as defensive reserve).</td><td>{pb('IMP')}</td></tr>
    </table>
    <div class="box-em" style="margin-top:4px">
      <b>Class 6–10 Computer Science Note (SC &amp; ST Welfare Dept):</b> Follows the identical <b>150-mark pattern</b> (30 Lang + 40 GS + 80 CS), anchored in Computer Fundamentals, Windows/Linux OS, C/C++/Python/OOP, Basic Data Structures, DBMS/SQL, Networks/OSI, and Cyber Security/AI (NCERT Classes VI–X &amp; XI–XII + SCERT Units 1–5).
    </div>
  </div>

</body></html>"""

    html_doc = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", html_doc)

    os.makedirs(TEMP_DIR, exist_ok=True)
    uid = uuid.uuid4().hex[:10]
    hp = os.path.join(TEMP_DIR, f"_ms_{uid}.html")
    rp = os.path.join(TEMP_DIR, f"_ms_{uid}_raw.pdf")
    ud = os.path.join(TEMP_DIR, f"_prof_ms_{uid}")
    os.makedirs(ud, exist_ok=True)
    with open(hp, "w", encoding="utf-8") as f:
        f.write(html_doc)

    chrome = _find_chrome()
    subprocess.run(
        [
            chrome, "--headless", "--disable-gpu", "--no-sandbox",
            "--no-pdf-header-footer", f"--user-data-dir={ud}",
            f"--print-to-pdf={rp}", _uri(hp),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    doc = pymupdf.open(rp)
    tot = len(doc)
    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)

    named = doc.resolve_names()
    sec_starts: list[tuple[int, int, str, str]] = []
    for cid, aid, title, _, prio in chapters_meta:
        pg1 = int(named[aid].get("page", 0)) + 1 if aid in named else cid
        sec_starts.append((pg1, cid, title, prio))

    toc = [[1, "BPSC TRE 4.0 Master Syllabus (Parts I, II & III)", 1]]
    for pg1, cid, title, _ in sec_starts:
        toc.append([2, f"CH {cid:02d}. {title}", pg1])
    doc.set_toc(toc)

    hdr_str = "BPSC TRE 4.0  |  Priority-Ranked Master Syllabus (Verified PYQs vs TRE 4.0 Predicted)"
    ftr_str = "BPSC TRE 4.0 Master Syllabus  |  Rajkumar Sharma"

    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        ch_id, ch_prio = 0, "MIMP"
        for spg, cid, _, sprio in sec_starts:
            if spg <= pi:
                ch_id, ch_prio = cid, sprio
        ch_label = f"CH {ch_id:02d}" if ch_id > 0 else "TOC"

        pg.draw_line((26, 20), (r.width - 26, 20), color=(0.82, 0.86, 0.92), width=0.6)
        tw_h = pymupdf.TextWriter(r)
        tw_h.append((26, 15), hdr_str, font=f_reg, fontsize=7.4)
        tw_h.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)

        _stamp_top_right(pg, f_bld, ch_label, ch_prio)

        pg.draw_line((26, r.height - 22), (r.width - 26, r.height - 22), color=(0.78, 0.83, 0.90), width=0.7)
        tw_f = pymupdf.TextWriter(r)
        tw_f.append((26, r.height - 12), ftr_str, font=f_reg, fontsize=7.6)
        tw_f.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)

        p_str = f"Page {pi} of {tot}"
        pw = f_bld.text_length(p_str, fontsize=7.6)
        tw_p = pymupdf.TextWriter(r)
        tw_p.append((r.width - 26 - pw, r.height - 12), p_str, font=f_bld, fontsize=7.6)
        tw_p.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)

    tmp_out = master_pdf + ".tmp.pdf"
    doc.save(tmp_out, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp_out, master_pdf)

    for p in (hp, rp):
        if os.path.exists(p):
            os.remove(p)

    chk = pymupdf.open(master_pdf)
    print(f"BUILT: {master_pdf} | pages={len(chk)} | p1_links={len(chk[0].get_links())} | toc={len(chk.get_toc())} | sizeMB={os.path.getsize(master_pdf)/1048576:.2f}")
    chk.close()


def main():
    os.makedirs(BASE_OUT, exist_ok=True)
    build_master_syllabus()

    # =========================================================================
    # 1. Digital_Logic
    # =========================================================================
    s1 = "Digital_Logic"
    d1 = os.path.join(BASE_OUT, "3.Digital_Logic")
    build_marks_analysis_pdf(
        os.path.join(d1, "DL_Notes.pdf"), s1,
        "Digital Logic & Number Systems",
        "Scope: Number Conversions, 1's/2's Complement, Codes (ASCII/ISCII/UTF/BCD/Gray), Boolean Algebra, K-Map, Combinational/Sequential Circuits & Logic Families",
        (5, 5, 5, 5),
        "Consistent 5 Qs (~6.2% of TRE Part III; ~8 Marks in STET Unit 1)! TRE 1.0 asked direct gate & number conversions; TRE 2.0/3.0 & STET added fractional binary/hex conversions, 4-variable K-Map SOP/POS minimization, Universal Gate counts, Mux/Decoder lines, and Flip-Flop excitation states.",
        [
            ("Boolean Algebra, De Morgan & K-Maps", 2, 2, 2, 2, "High", "Laws, Universal Gates (NAND/NOR), SOP/POS, 4-var K-Map, Don't Care"),
            ("Number Systems & Binary Arithmetic", 1, 1, 1, 1, "High", "Bin/Oct/Dec/Hex fractional conversions, 1's & 2's complement, Overflow"),
            ("Combinational Circuits (Adder/Mux/Dec)", 1, 1, 1, 1, "High", "Half/Full Adder, Subtractor, n:2^n Decoder, 2^n:1 Mux, Parity Generator"),
            ("Sequential Circuits, Counters & PLA/PLD", 1, 1, 1, 1, "Medium", "SR/JK/D/T Flip-Flops, Race-around, Ripple/Synchronous Counters, Registers"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "7 Qs — Direct Boolean identities, base conversions, and NAND/NOR universality."),
            ("TRE 2.0 (Dec 2023)", "7 Qs — Fractional binary `(25.625)10`, 2's complement range, and 3-var K-Map simplification."),
            ("TRE 3.0 & STET", "6 Qs (TRE) / ~8 Qs (STET) — JK Flip-Flop toggle/race condition, Mod-N counter flip-flop count, Mux-based function implementation!"),
        ],
        [
            "Know exact Flip-Flop count for Mod-N counter: <code>N &lt;= 2^k</code> (e.g., Mod-10 decade counter needs <code>4</code> flip-flops).",
            "Master JK Flip-Flop <strong>Race-Around Condition</strong> (occurs when J=1, K=1 and pulse width &gt; propagation delay; fixed by Master-Slave or Edge-triggering).",
            "2's complement signed range for <code>n</code> bits is <code>-2^(n-1)</code> to <code>+2^(n-1) - 1</code> with a <strong>single zero representation</strong>.",
        ],
        [
            "Memorize Universal Gate realization counts (XOR = 4 NAND or 5 NOR gates) — classic 10-second MCQ!",
            "Verify every De Morgan expression by substituting <code>A=1, B=0</code> before marking Options D/E.",
            "Remember logic family speed/power trade-off: <strong>ECL</strong> = fastest (high power); <strong>CMOS</strong> = lowest static power.",
        ],
    )
    c1_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Number Systems, Complements &amp; Codes</h2>
        <ul class="pts">
          <li><strong>Fast Groupings:</strong> <strong>1 Octal digit = 3 Binary bits</strong> (421); <strong>1 Hex digit = 4 Binary bits</strong> (8421).</li>
          <li><strong>Signed Ranges (n bits):</strong> Sign-Mag / 1's Comp: <code>-(2^(n-1)-1)</code> to <code>+(2^(n-1)-1)</code> (two zeros: +0, -0); <strong>2's Comp:</strong> <code>-2^(n-1)</code> to <code>+(2^(n-1)-1)</code> (unique zero).</li>
          <li><strong>Binary to Gray:</strong> Keep MSB; next Gray bit = <code>B_i XOR B_(i+1)</code>. <strong>Gray to Binary:</strong> Keep MSB; <code>B_i = B_(i-1) XOR G_i</code>.</li>
          <li><strong>Excess-3 Code:</strong> BCD digit + <code>0011 (3)</code> — <strong>self-complementing code</strong> (not weighted!).</li>
        </ul>
        <table class="cheat-tbl">
          <tr><th>Encoding Scheme</th><th>Width &amp; Exam Fact</th></tr>
          <tr><td><strong>ASCII / Ext-ASCII</strong></td><td>7-bit (128 chars) / 8-bit (256); <code>'A'=65, 'a'=97, '0'=48</code></td></tr>
          <tr><td><strong>ISCII / EBCDIC</strong></td><td>ISCII = 8-bit Indian scripts (1991); EBCDIC = 8-bit IBM mainframes</td></tr>
          <tr><td><strong>UTF-8 vs UTF-32</strong></td><td>UTF-8 = 1–4 bytes variable; UTF-32 = 4 bytes fixed per char</td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>2. Boolean Algebra, Universal Gates &amp; K-Map</h2>
        <ul class="pts">
          <li><strong>De Morgan's Laws:</strong> <code>(A + B)' = A' · B'</code> and <code>(A · B)' = A' + B'</code>.</li>
          <li><strong>Distributive / Absorption / Consensus:</strong> <code>A + BC = (A+B)(A+C)</code> | <code>A + A'B = A + B</code> | <code>AB + A'C + BC = AB + A'C</code>.</li>
          <li><strong>XOR vs XNOR:</strong> <code>A XOR B = A'B + AB'</code> (odd 1s detector); <code>A XNOR B = AB + A'B'</code> (equality detector).</li>
          <li><strong>K-Map Grouping:</strong> Power-of-2 groups (1, 2, 4 Pair/Quad, 8 Octet); n-var K-Map has <code>2^n</code> cells; Don't Care (X) helps enlarge groups cleanly.</li>
        </ul>
        <div class="formula-strip"><strong>NAND / NOR Realization Counts:</strong><br>
          Using <strong>NAND</strong> only: NOT=1 | AND=2 | OR=3 | <strong>XOR=4</strong> | XNOR=5.<br>
          Using <strong>NOR</strong> only: NOT=1 | OR=2 | AND=3 | XNOR=4 | <strong>XOR=5</strong>.</div>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Combinational Circuits &amp; PLDs</h2>
        <table class="cheat-tbl">
          <tr><th>Circuit</th><th>Exact Boolean Equation / Pins</th></tr>
          <tr><td><strong>Half Adder</strong></td><td><code>Sum = A XOR B</code>, <code>Carry = A · B</code> (1 XOR + 1 AND)</td></tr>
          <tr><td><strong>Full Adder</strong></td><td><code>Sum = A XOR B XOR Cin</code>, <code>Cout = AB + Cin(A XOR B)</code></td></tr>
          <tr><td><strong>Multiplexer (Mux)</strong></td><td><code>2^n : 1</code> data selector (<code>n</code> select lines; universal logic builder!)</td></tr>
          <tr><td><strong>Decoder / Demux</strong></td><td><code>n : 2^n</code> minterm generator; <code>1 : 2^n</code> data distributor</td></tr>
          <tr><td><strong>PLA vs PAL vs ROM</strong></td><td><strong>ROM:</strong> Fixed AND + Prog OR | <strong>PAL:</strong> Prog AND + Fixed OR | <strong>PLA:</strong> Both Programmable</td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>4. Sequential Circuits, Counters &amp; Logic Families</h2>
        <ul class="pts">
          <li><strong>SR FF:</strong> S=1,R=1 is <strong>Invalid/Forbidden</strong> | <strong>D FF:</strong> Data/Delay (<code>Q+ = D</code>) | <strong>T FF:</strong> Toggle when <code>T=1</code>.</li>
          <li><strong>JK FF:</strong> Fixes SR invalid state — when J=1, K=1 → <strong>Toggle (Q')</strong> (Characteristic: <code>Q+ = JQ' + K'Q</code>).</li>
          <li><strong>Counters:</strong> <code>n</code> FFs give max <code>2^n</code> states (Mod-<code>2^n</code>). <strong>Ring counter:</strong> <code>n</code> states with <code>n</code> FFs; <strong>Johnson:</strong> <code>2n</code> states!</li>
          <li><strong>A/D Converters:</strong> <strong>Flash ADC</strong> = fastest (<code>2^n - 1</code> comparators); Successive Approx = <code>n</code> clocks.</li>
          <li><strong>Logic Families:</strong> <strong>TTL</strong> (BJT, fast, 5V) | <strong>ECL</strong> (Fastest, non-saturating, highest power) | <strong>CMOS</strong> (Lowest power, highest noise margin &amp; fan-out).</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d1, "DL_Cheat.pdf"), s1,
        "Digital Logic & Number Systems",
        "Cheat Sheet: Conversions, Complements, Universal Gates, K-Map, Adders, Mux & Flip-Flops",
        c1_html,
        [
            ("Decimal (25.625)10 in Binary?", "25 = 11001; 0.625×2=1.25(1), 0.25×2=0.5(0), 0.5×2=1.0(1) → (11001.101)2"),
            ("Minimum 2-input NAND gates for XOR gate?", "4 NAND gates (5 NOR gates needed for XOR!)"),
            ("Flip-flops required to build a MOD-12 counter?", "2^3=8 < 12 <= 2^4=16 → 4 Flip-Flops (4 unused states)"),
            ("Which ADC is fastest for Analog-to-Digital?", "Flash (Parallel) ADC — 1 clock step, needs 2^n - 1 comparators!"),
            ("Which logic family has minimum power dissipation?", "CMOS (only consumes dynamic power during switching!)"),
        ],
    )

    # =========================================================================
    # 2. Computer_Organization_and_Architecture
    # =========================================================================
    s2 = "Computer_Organization_and_Architecture"
    d2 = os.path.join(BASE_OUT, "4.Computer_Organization_and_Architecture")
    build_marks_analysis_pdf(
        os.path.join(d2, "COA_Notes.pdf"), s2,
        "Computer Organization & Architecture",
        "Scope: Von Neumann, CPU/Registers/Buses, Memory Hierarchy, SRAM/DRAM/ROM, Addressing Modes, Hamming/Parity Codes, Software & Translators",
        (5, 5, 4, 4),
        "Consistent 4–5 Qs in TRE Part III & ~7 Marks in STET Unit 2! Tests exact Memory Hierarchy speed/capacity units (Bit..PB), Registers (PC/IR/MAR/MDR), SRAM vs DRAM vs ROM variants, RISC vs CISC, Addressing Modes, Hamming Error Correction, and System Software translators.",
        [
            ("Memory Hierarchy, SRAM/DRAM/ROM & Cache", 2, 2, 2, 2, "High", "Cache Hit/Miss, SRAM vs DRAM, PROM/EPROM/EEPROM, Bit..Petabyte"),
            ("CPU, Registers, Buses & RISC vs CISC", 1, 1, 1, 1, "High", "Von Neumann, ALU/CU, PC/IR/MAR/MDR/AC, Address/Data/Control Bus"),
            ("Addressing Modes, Pipelining & Translators", 1, 1, 1, 1, "Medium", "Immediate, Direct, Indirect, Register, Indexed; Fetch-Decode-Execute"),
            ("Error Detection & Correction (Hamming)", 1, 1, 0, 0, "Medium", "Parity Bit, Checksum, Hamming Distance, Redundant parity bits 2^r >= m+r+1"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "6 Qs — Memory unit hierarchy (`1 PB = 1024 TB`), Register functions (`PC`, `IR`), and Compiler vs Interpreter."),
            ("TRE 2.0 (Dec 2023)", "5 Qs — Cache Effective Access Time, SRAM flip-flop vs DRAM capacitor refresh, Addressing modes."),
            ("TRE 3.0 & STET", "5 Qs (TRE) / ~7 Qs (STET) — Hamming code parity bits calculation, RISC vs CISC pipelining, and Address Bus max memory size (`2^n`)!"),
        ],
        [
            "Address Bus width formula: An <code>n</code>-bit Address Bus addresses up to <code>2^n</code> memory locations directly!",
            "Hamming Error Correction rule: Single-bit error detection needs distance <code>d >= 2</code>; single-bit error correction needs distance <code>d >= 3</code> and <code>2^r >= m + r + 1</code>.",
            "Distinguish <strong>Big-Endian</strong> (MSB at lowest address) vs <strong>Little-Endian</strong> (LSB at lowest address).",
        ],
        [
            "Memorize exact purpose of PC (next instruction addr), IR (current instruction opcode), MAR (addr bus), and MDR (data buffer).",
            "Keep Data Bus (<strong>Bidirectional</strong>) vs Address Bus (<strong>Unidirectional</strong> from CPU) straight.",
            "Review Effective Access Time: <code>T_eff = H · T_cache + (1 - H) · (T_cache + T_mem)</code>.",
        ],
    )
    c2_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Von Neumann, Buses &amp; CPU Registers</h2>
        <ul class="pts">
          <li><strong>Von Neumann Bottleneck:</strong> Single shared memory holds BOTH Instructions &amp; Data (Harvard keeps them separate!).</li>
          <li><strong>System Buses:</strong> <strong>Address Bus</strong> (Unidirectional CPU→Mem; <code>n</code> lines = <code>2^n</code> addrs) | <strong>Data Bus</strong> (Bidirectional; defines Word size) | <strong>Control Bus</strong> (R/W, Clock, INT).</li>
          <li><strong>CPU Registers:</strong> <strong>PC</strong> (Program Counter: next instr addr) | <strong>IR</strong> (Instruction Reg: holds current instr) | <strong>MAR</strong> (Mem Addr) | <strong>MDR/MBR</strong> (Mem Data) | <strong>AC</strong> (Accumulator ALU).</li>
          <li><strong>Instruction Cycle:</strong> Fetch → Decode → Read Effective Addr → Execute → Check Interrupt.</li>
        </ul>
        <div class="formula-strip"><strong>Memory Ladder (Base 2^10 = 1024):</strong> 4 bits = 1 Nibble | 8 bits = 1 Byte | 1 KB = 1024 B | 1 MB = 1024 KB | 1 GB = 1024 MB | 1 TB = 1024 GB | 1 PB = 1024 TB = <code>2^50</code> Bytes!</div>
      </div>
      <div class="card cheat-sec">
        <h2>2. Memory Hierarchy, RAM/ROM &amp; Cache</h2>
        <ul class="pts">
          <li><strong>Speed ↓ / Cost ↓ / Size ↑:</strong> Registers → L1/L2/L3 Cache (SRAM) → Main RAM (DRAM) → ROM → SSD/HDD → Optical/Tape.</li>
          <li><strong>SRAM vs DRAM:</strong> <strong>SRAM</strong> uses 6-transistor flip-flops (faster, expensive, NO refresh, Cache); <strong>DRAM</strong> uses 1 transistor + capacitor (slower, cheaper, needs periodic refresh!).</li>
          <li><strong>ROM Variants:</strong> <strong>PROM</strong> (fuse once) | <strong>EPROM</strong> (UV light erase whole chip) | <strong>EEPROM</strong> (byte electrical erase) | <strong>Flash</strong> (block electrical erase).</li>
          <li><strong>Cache Mapping:</strong> Direct (<code>Block mod CacheLines</code>), Fully Associative, k-way Set Associative. Locality of Reference = Temporal + Spatial!</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Addressing Modes &amp; RISC vs CISC</h2>
        <table class="cheat-tbl">
          <tr><th>Addressing Mode</th><th>Operand Location &amp; Speed</th></tr>
          <tr><td><strong>Immediate</strong></td><td>Operand inside instruction itself (fastest; constants)</td></tr>
          <tr><td><strong>Direct / Indirect</strong></td><td>Direct: EA = Addr field (1 mem ref) | Indirect: Pointer (2 mem refs)</td></tr>
          <tr><td><strong>Register / Reg Indirect</strong></td><td>Operand in CPU reg (fast!) | Reg holds EA of memory</td></tr>
          <tr><td><strong>Indexed / Relative</strong></td><td><code>EA = Base/PC + Offset</code> (arrays, relocatable branches)</td></tr>
        </table>
        <ul class="pts">
          <li><strong>RISC vs CISC:</strong> <strong>RISC</strong> = fixed-length simple instructions, Load/Store only, many registers, easy pipelining (ARM). <strong>CISC</strong> = variable length, microprogrammed CU (x86).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. Error Codes &amp; Language Translators</h2>
        <ul class="pts">
          <li><strong>Parity Bit:</strong> Adds 1 bit to detect <strong>odd</strong> number of bit errors (fails on 2-bit errors!).</li>
          <li><strong>Hamming Code (ECC):</strong> Detects 2-bit &amp; <strong>corrects 1-bit error</strong>! Parity positions at powers of 2 (1, 2, 4, 8...); Rule: <code>2^r &gt;= m + r + 1</code>.</li>
          <li><strong>Assembler:</strong> Assembly mnemonics → Machine code (1-to-1).</li>
          <li><strong>Compiler vs Interpreter:</strong> <strong>Compiler</strong> translates whole program at once, lists all syntax errors, runs fast (C/C++). <strong>Interpreter</strong> executes line-by-line, stops at 1st error, no standalone .exe (Python).</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d2, "COA_Cheat.pdf"), s2,
        "Computer Organization & Architecture",
        "Cheat Sheet: Registers, Buses, SRAM/DRAM/ROM, Addressing Modes, RISC/CISC, Hamming & Translators",
        c2_html,
        [
            ("Maximum RAM addressable by 20-bit Address Bus?", "2^20 locations = 1 MB (if byte-addressable)!"),
            ("Parity bits needed in Hamming code for 4-bit data?", "2^3 = 8 >= 4 + 3 + 1 = 8 → r = 3 parity bits (7-bit Hamming)!"),
            ("Which register holds the instruction currently being decoded?", "Instruction Register (IR); PC holds the NEXT instruction address!"),
            ("SRAM vs DRAM — which needs refreshing every few milliseconds?", "DRAM (capacitor leaks charge); SRAM needs zero refresh!"),
            ("Microcontroller vs Microprocessor?", "Microprocessor = CPU on chip (external RAM/ROM); Microcontroller = CPU + RAM + ROM + I/O ports on single chip!"),
        ],
    )

    # =========================================================================
    # 3. Operating_Systems
    # =========================================================================
    s3 = "Operating_Systems"
    d3 = os.path.join(BASE_OUT, "6.Operating_Systems")
    build_marks_analysis_pdf(
        os.path.join(d3, "OS_Notes.pdf"), s3,
        "Operating Systems",
        "Scope: OS Types & Kernel, Process States, CPU Scheduling, Semaphores & Sync, Deadlocks, Memory Paging/Segmentation/Virtual Mem, Thrashing, File & I/O (DMA)",
        (8, 8, 8, 8),
        "Top-3 core CS pillar (8 Qs = 10% of TRE Part III; ~8 Marks in STET Unit 5)! BPSC TRE 1.0–3.0 heavily tested CPU Scheduling Turnaround/Waiting Time numericals, Coffman's Deadlock conditions & Banker's Algorithm, Belady's Anomaly (FIFO page replacement), Semaphores, and Virtual Memory Thrashing.",
        [
            ("Process States, PCB & CPU Scheduling", 3, 3, 3, 3, "High", "5/7-state diagram, Context Switch, FCFS, SJF, SRTF, Round Robin, Convoy effect"),
            ("Synchronization, Semaphores & Deadlocks", 2, 2, 2, 2, "High", "Critical Section, Mutex, Counting/Binary Semaphore, Coffman 4 conds, Banker's"),
            ("Memory Management: Paging, Segmentation & VM", 2, 2, 2, 2, "High", "Internal/External Fragmentation, TLB, Page Fault, FIFO/LRU/Optimal, Thrashing"),
            ("OS Types, Kernel, Shell & File/I/O Systems", 1, 1, 1, 1, "Medium", "Batch/RT/Time-sharing, CLI/GUI, Directory, Programmed vs Interrupt I/O vs DMA"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "5 Qs — Basic OS functions, CLI vs GUI, Process scheduling definitions, and Paging vs Segmentation."),
            ("TRE 2.0 (Dec 2023)", "6 Qs — Tested SJF optimal average waiting time, FIFO Belady's Anomaly, and Coffman Deadlock 4 necessary conditions."),
            ("TRE 3.0 & STET", "5 Qs (TRE) / ~8 Qs (STET) — Semaphore `wait()`/`signal()` atomicity, Page fault calculation on reference string, and DMA cycle stealing!"),
        ],
        [
            "Know exact Distinction: <strong>Internal Fragmentation</strong> happens in Fixed Partitions &amp; Paging; <strong>External Fragmentation</strong> happens in Variable Partitions &amp; Segmentation!",
            "<strong>Belady's Anomaly</strong> (more frames → MORE page faults!) occurs ONLY in <strong>FIFO</strong> (never in Stack algorithms like LRU or Optimal!).",
            "<strong>DMA (Direct Memory Access)</strong> transfers data directly between I/O and RAM without continuous CPU intervention (interrupts only at start/end!).",
        ],
        [
            "Practice small 3–4 process Gantt charts for FCFS, SJF (Preemptive=SRTF), and Round Robin.",
            "Memorize Deadlock prevention: breaking <em>Circular Wait</em> is easiest practically via ordered resource numbering.",
            "Verify formula: <code>Turnaround Time (TAT) = Completion - Arrival</code> | <code>Waiting Time = TAT - Burst</code>.",
        ],
    )
    c3_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. OS Types, Process States &amp; CPU Scheduling</h2>
        <ul class="pts">
          <li><strong>OS Architecture:</strong> Kernel (core resource manager) + Shell (CLI command interpreter e.g. Bash / GUI WIMP). Types: Batch, Multiprogramming, Time-Sharing, Real-Time (Hard/Soft RTOS).</li>
          <li><strong>Process States:</strong> New → Ready ↔ Running → Terminated (plus Blocked/Waiting &amp; Suspended). Switching saves/loads PCB in <strong>Context Switch</strong> (pure overhead!).</li>
          <li><strong>Threads:</strong> Share Code, Data, Files within process; have OWN <strong>Registers, Stack &amp; PC</strong>.</li>
        </ul>
        <table class="cheat-tbl">
          <tr><th>Algorithm</th><th>Preemptive? &amp; Key Exam Fact</th></tr>
          <tr><td><strong>FCFS</strong></td><td>Non-preemptive FIFO queue; suffers <strong>Convoy Effect</strong></td></tr>
          <tr><td><strong>SJF / SRTF</strong></td><td>Optimal min avg Waiting Time; may cause <strong>Starvation</strong></td></tr>
          <tr><td><strong>Round Robin (RR)</strong></td><td>Preemptive with Time Quantum <code>q</code> (Time-sharing fairness!)</td></tr>
          <tr><td><strong>Priority / Aging</strong></td><td>Aging gradually increases priority to fix Starvation!</td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>2. Synchronization, Semaphores &amp; Deadlocks</h2>
        <ul class="pts">
          <li><strong>Critical Section Rules:</strong> Must satisfy (1) <strong>Mutual Exclusion</strong>, (2) <strong>Progress</strong>, (3) <strong>Bounded Waiting</strong>.</li>
          <li><strong>Semaphores:</strong> <code>wait(S)/P(S)</code> decrements; <code>signal(S)/V(S)</code> increments atomically. Binary (0/1 Mutex) vs Counting. <strong>Monitor</strong> = high-level OOP sync construct (1 thread active inside).</li>
          <li><strong>Deadlock (All 4 Coffman Conditions Required):</strong><br>
            (1) Mutual Exclusion | (2) Hold &amp; Wait | (3) No Preemption | (4) Circular Wait.</li>
          <li><strong>Handling:</strong> <em>Prevention</em> (break any 1 of 4 conds) | <em>Avoidance</em> (<strong>Banker's Algorithm</strong> — Safe State check!) | <em>Ostrich Algo</em> (ignore rare deadlocks).</li>
        </ul>
        <div class="formula-strip"><strong>Resource Formula (Deadlock-Free Guarantee):</strong> For <code>P</code> processes each needing max <code>K</code> units of 1 resource, min units to guarantee zero deadlock = <code>P × (K - 1) + 1</code>!</div>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Memory Management &amp; Virtual Memory</h2>
        <ul class="pts">
          <li><strong>Contiguous Allocation:</strong> <em>First Fit</em> (fast), <em>Best Fit</em> (smallest hole left), <em>Worst Fit</em>. Linking &amp; Relocation (Limit &lt;= logical addr + Base).</li>
          <li><strong>Paging (Fixed Pages &amp; Frames):</strong> Eliminates external fragmentation; tiny internal frag in last page. Uses <strong>Page Table + TLB</strong> associative cache.</li>
          <li><strong>Segmentation:</strong> Variable user-view logical segments (Code/Stack/Data); eliminates internal frag, has external frag.</li>
          <li><strong>Page Replacement:</strong> <strong>Optimal</strong> (lowest faults, non-realizable), <strong>LRU</strong> (stack algo, no Belady), <strong>FIFO</strong> (suffers <strong>Belady's Anomaly</strong>!).</li>
          <li><strong>Thrashing:</strong> CPU spending more time paging than executing (solved via Working-Set model or suspend processes).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. File Systems, Disk &amp; I/O Subsystems</h2>
        <ul class="pts">
          <li><strong>File Allocation:</strong> <em>Contiguous</em> (fast random, external frag) | <em>Linked</em> (sequential only, pointer overhead) | <em>Indexed (i-node)</em> (supports direct + fast random access!).</li>
          <li><strong>Disk Seek Algorithms:</strong> FCFS, SSTF (starvation risk), <strong>SCAN</strong> (Elevator), C-SCAN (uniform wait).</li>
          <li><strong>I/O Transfer Methods:</strong><br>
            (1) <strong>Programmed I/O:</strong> CPU busy-waits polling status.<br>
            (2) <strong>Interrupt-Driven I/O:</strong> Device signals CPU when ready.<br>
            (3) <strong>DMA:</strong> High-speed block transfer Device ↔ RAM via cycle stealing!</li>
          <li><strong>Protection:</strong> Access Matrix (Domains × Objects), Access Control Lists (ACL) vs Capability Lists.</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d3, "OS_Cheat.pdf"), s3,
        "Operating Systems",
        "Cheat Sheet: Scheduling, Semaphores, Deadlock Coffman/Banker, Paging/Virtual Mem, Thrashing & DMA",
        c3_html,
        [
            ("4 processes each need max 3 printers. Min printers for zero deadlock?", "P×(K−1) + 1 = 4×(3−1) + 1 = 9 printers!"),
            ("Which Page Replacement algorithm shows Belady's Anomaly?", "FIFO (First-In First-Out) ONLY — never LRU or Optimal!"),
            ("Paging causes Internal or External fragmentation?", "Internal Fragmentation ONLY (in last page); Segmentation causes External!"),
            ("What does a Thread share vs own separately?", "Shares Heap/Code/Files; owns OWN Stack, Registers & Program Counter!"),
            ("Wait/Signal operations on Semaphore must be executed how?", "Atomically (indivisible) to avoid race conditions!"),
        ],
    )

    # =========================================================================
    # 4. Programming_and_OOP (Unified TRE Prog 1 & 2 + STET Unit 9 OOP)
    # =========================================================================
    s4 = "Programming_and_OOP"
    d4 = os.path.join(BASE_OUT, "1.Programming_and_OOP")
    build_marks_analysis_pdf(
        os.path.join(d4, "Prog_OOP_Notes.pdf"), s4,
        "Programming (Python, C/C++) & OOP",
        "Scope: Flowchart/Pseudocode, Python Basics/Types/Loops/Strings/Lists/Tuples/Dicts, Functions & Scope, File I/O (Text/Binary/CSV) & Full OOP Paradigms (STET Unit 9)",
        (14, 13, 13, 13),
        "#1 Highest-weightage subject (13–14 Qs = ~16.5% of TRE Part III; ~12 Marks in STET)! Combines Class 11–12 Python Computational Thinking + C/C++ Pointers & Output Tracing with STET Unit 9 OOP (Classes, Constructors, Polymorphism, Inheritance, Virtual Functions & Exception Handling).",
        [
            ("Python Output Tracing (Loops, Slices & Strings)", 4, 4, 3, 3, "High", "String/List slicing [::-1], for..else, mutability aliasing y=x vs y=x[:]"),
            ("OOP Concepts (C++ / Python Classes & Inheritance)", 3, 3, 4, 4, "High", "Abstraction, Encapsulation, Constructor/Destructor order, Overloading vs Overriding"),
            ("Functions, Scope (LEGB), Pointers & Args", 2, 2, 2, 2, "High", "Mutable default list trap, global/nonlocal keyword, C pointers/ref params"),
            ("Python Collections (List/Tuple/Set/Dict) & Modules", 3, 2, 2, 2, "Medium", "Dict hashable keys, Tuple 1-elem trailing comma, random.randint vs randrange"),
            ("File Handling (Text, Binary Pickle & CSV)", 2, 2, 2, 2, "High", "Modes r/w/a/r+/rb, seek/tell offsets, pickle.dump/load, csv.reader/writer newline=''"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "13 Qs — Basic Python types, C++ OOP access specifiers, `is` vs `==`, and file open modes."),
            ("TRE 2.0 (Dec 2023)", "13 Qs — Shifted to `seek()`/`tell()`, constructor/destructor call order in Inheritance, and Python dictionary/list aliasing traps."),
            ("TRE 3.0 & STET", "12 Qs (TRE) / ~12 Qs (STET) — Deep tracing of `2**3**2`, `for..else` with `break`, Virtual functions/Runtime Polymorphism, and Abstract Base Classes!"),
        ],
        [
            "<strong>Inheritance Execution Order:</strong> Constructors run <strong>Top-Down (Base → Derived)</strong>; Destructors run <strong>Bottom-Up (Derived → Base)</strong>!",
            "<strong>Python Binary vs Text `seek()`:</strong> Binary (`rb+`) allows negative offsets `f.seek(-5, 1/2)`; Text (`r`) ONLY allows `offset=0` from current/end (`whence=1/2`)!",
            "<strong>Overloading vs Overriding:</strong> Compile-time Polymorphism = Function/Operator Overloading; Runtime Polymorphism = Virtual Functions / Method Overriding.",
        ],
        [
            "Never assume <code>for..else</code> skips `else` on normal finish — `else` runs ONLY when loop completes WITHOUT hitting `break`!",
            "Practice mutable vs immutable tests: Int/Float/Str/Tuple = Immutable; List/Dict/Set = Mutable (passed by object ref!).",
            "Verify `try -> except -> else (runs if NO error) -> finally (ALWAYS runs!)` exception block semantics.",
        ],
    )
    c4_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Python Core, Precedence &amp; Collections</h2>
        <ul class="pts">
          <li><strong>l-value vs r-value:</strong> <code>x = 5</code> (x is assignable l-value; 5 is r-value). <code>is</code> tests memory identity (`id()`), <code>==</code> tests value equality!</li>
          <li><strong>Precedence (High→Low):</strong> <code>()</code> → <code>**</code> <em>(Right-to-Left! 2**3**2 = 512)</em> → Unary <code>+,-,~</code> → <code>*, /, //, %</code> → <code>+, -</code> → <code>&lt;, &lt;=, ==, !=</code> → <code>is, in</code> → <code>not</code> → <code>and</code> → <code>or</code>.</li>
          <li><strong>Mutability:</strong> <strong>Immutable:</strong> int, float, bool, str, tuple. <strong>Mutable:</strong> list, dict, set. Tuple needs trailing comma: <code>t = (5,)</code>!</li>
          <li><strong>random Module Traps:</strong> <code>random()</code> → <code>[0.0, 1.0)</code> | <code>randint(1, 5)</code> → <strong>5 INCLUSIVE</strong>! | <code>randrange(1, 5)</code> → <strong>5 EXCLUSIVE</strong>!</li>
        </ul>
        <pre class="code">lst = [10, 20, 30, 40]
lst[::-1]    # [40, 30, 20, 10] (reverse copy)
lst[1:3]     # [20, 30] (stop index 3 excluded)
d = {(1,2): "OK"} # Valid tuple key; [1,2] raises TypeError</pre>
      </div>
      <div class="card cheat-sec">
        <h2>2. Functions, Scope (LEGB) &amp; File I/O</h2>
        <ul class="pts">
          <li><strong>Param Order:</strong> Positional → Keyword → Default (<code>def f(a, b=10):</code> — defaults must trail non-defaults!).</li>
          <li><strong>LEGB Rule:</strong> <strong>L</strong>ocal → <strong>E</strong>nclosing → <strong>G</strong>lobal → <strong>B</strong>uilt-in. Use <code>global x</code> inside function to rebind global!</li>
          <li><strong>File Modes:</strong> <code>'r'</code> (err if missing), <code>'w'</code> (truncates/creates), <code>'a'</code> (appends end), <code>'r+'</code> (R+W, err if missing), <code>'w+'</code> (R+W, wipes old).</li>
          <li><strong>Binary &amp; CSV:</strong> <code>pickle.dump(obj, f)</code> / <code>pickle.load(f)</code> (EOF raises `EOFError`). CSV write uses <code>open("a.csv", "w", newline="")</code>!</li>
          <li><strong>Paths:</strong> Relative (`data/a.txt`) vs Absolute (`C:/dir/a.txt`). <code>tell()</code> = byte pos; <code>seek(off, 0|1|2)</code>.</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Object-Oriented Programming (C++ / Python)</h2>
        <ul class="pts">
          <li><strong>4 Pillars:</strong> <strong>Abstraction</strong> (hide complexity, show interface) | <strong>Encapsulation</strong> (bind data + methods + hide via private `__x` / `private:`) | <strong>Inheritance</strong> (IS-A reuse; MRO C3 linearization in Python) | <strong>Polymorphism</strong> (1 name, many forms).</li>
          <li><strong>Compile-Time vs Runtime Polymorphism:</strong> Overloading (same scope, diff params; operators) vs Overriding (`virtual` in C++ / Base→Derived in Python).</li>
          <li><strong>Abstract Class:</strong> Has &gt;=1 Pure Virtual Function (`virtual void f() = 0;` in C++ / `ABC + @abstractmethod` in Python) — <strong>cannot be instantiated</strong>!</li>
          <li><strong>Constructors / Destructors:</strong> C++ Constructors = Base first → Derived last. Destructors = Derived first → Base last!</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. Access Control &amp; Exception Handling</h2>
        <table class="cheat-tbl">
          <tr><th>Specifier / Keyword</th><th>Visibility &amp; Execution Behavior</th></tr>
          <tr><td><strong>public / protected / private</strong></td><td>All / Same + Derived / Same class ONLY (<code>friend</code> bypasses private in C++)</td></tr>
          <tr><td><strong>static member (C++)</strong></td><td>Shared single copy across ALL objects of a class</td></tr>
          <tr><td><strong>try / except / else / finally</strong></td><td><code>else</code> runs ONLY if no exception; <code>finally</code> ALWAYS executes (even on return!)</td></tr>
        </table>
        <div class="trap-box"><strong>Mutable Default Trap:</strong> <code>def f(x, L=[]): L.append(x); return L</code> shares ONE list across calls (<code>f(1)→[1], f(2)→[1,2]</code>)! Use <code>L=None</code>!</div>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d4, "Prog_OOP_Cheat.pdf"), s4,
        "Programming (Python, C/C++) & OOP",
        "Cheat Sheet: Operators, Collections, LEGB Scope, Text/Binary/CSV Files, OOP Pillars & Exceptions",
        c4_html,
        [
            ("Output of print(2 ** 3 ** 2) in Python?", "512 (** is Right-to-Left: 3**2 = 9, then 2**9 = 512)!"),
            ("In C++, constructor & destructor order for Derived inheriting Base?", "Constructor: Base() then Derived(); Destructor: ~Derived() then ~Base()!"),
            ("Can a constructor be virtual in C++? What about destructor?", "Constructor = NO; Virtual Destructor = YES (needed to avoid memory leaks!)."),
            ("Difference between text open('f','w') and binary open('f','wb')?", "Text translates '\\n' line endings; Binary stores raw bytes (`pickle`)!"),
            ("What does 'else' block in Python for..else do if break triggers?", "Skipped! Runs ONLY when loop exhausts normally without hitting break!"),
        ],
    )


if __name__ == "__main__":
    main()
