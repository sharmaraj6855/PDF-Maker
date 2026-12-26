"""
Upgrade Module/Study Section, Clickable Page-1 Portal TOCs (Topics + Subtopics),
Nested Level 1/2/3 PDF Bookmarks, Consistent Sequential Topic Headers & Visual Fixes
across ALL Study Notes PDFs strictly inside `f:/PDF Maker/BPSC TRE 4.0/`.

Primary Focus:
  - 5.Database_Management_System/DBMS_Notes.pdf (51p)
  - 6.SQL/SQL_Notes.pdf (52p)  [also fixes p2 DDL/DML/DQL/TCL [MIMP] cell overlap & unnumbered banners]
  - 4.Computer_Networks/CN_Notes.pdf (57p)
  - 3.Operating_Systems/OS_Notes.pdf (73p)
  - 7.Digital_Logic/DL_Notes.pdf (30p) [also standardizes 01..21 sequential headers]
  - Plus clean Level 1/2 bookmarks on 8..17 `*_Notes.pdf`.

Leaves `1.Programming_and_OOP/Prog_OOP_Notes.pdf` and `2.Data_Structures_and_Algorithms/DSA_Notes.pdf`
untouched (they serve as the golden reference standard).
"""
from __future__ import annotations

import os
import sys
import pymupdf

sys.path.insert(0, os.path.dirname(__file__))
from bpsc_notes_standard import (
    CAMBRIA_BLD,
    CAMBRIA_REG,
    TocLink,
    TocModule,
    TocSpec,
    build_portal_toc_pdf,
    splice_portal_and_bookmarks,
)

BPSC_ROOT = os.path.join(os.path.dirname(os.path.dirname(__file__)), "BPSC TRE 4.0")
TEMP_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "temp", "bpsc_std")
G0 = getattr(pymupdf, "PDF_REDACT_LINE_ART_NONE", 0)
IM0 = getattr(pymupdf, "PDF_REDACT_IMAGE_NONE", 0)

F_BLD = pymupdf.Font(fontfile=CAMBRIA_BLD)
F_REG = pymupdf.Font(fontfile=CAMBRIA_REG)


# ---------------------------------------------------------------------------
# Helpers: Exact Y-coord finder, Seamless Banner Re-numbering, SQL p2 fix
# ---------------------------------------------------------------------------
def find_y(doc: pymupdf.Document, page_1based: int, *needles: str, fallback: float = 0.0) -> float:
    """Locate the vertical y_pt just above a subtopic heading on `page_1based`."""
    pg = doc[page_1based - 1]
    lowered = [n.lower() for n in needles]
    for blk in pg.get_text("dict").get("blocks", []):
        if blk.get("type") != 0:
            continue
        for ln in blk.get("lines", []):
            y0 = ln["bbox"][1]
            if y0 < 105.0:
                continue
            txt = "".join(s["text"] for s in ln["spans"]).strip().lower()
            if any(n in txt for n in lowered):
                return max(0.0, round(y0 - 16.0, 1))
    return fallback


def renumber_banner_on_page(pg: pymupdf.Page, new_h1: str) -> None:
    """
    Seamlessly replace the H1 title inside an existing Chrome gradient banner
    with a crisp single-line Cambria-Bold title while preserving gradient,
    top breadcrumb, top-right pill, subtitle, and bottom gold border.
    """
    imgs = [
        im["bbox"] for im in pg.get_image_info()
        if im["bbox"][1] < 130 and (im["bbox"][2] - im["bbox"][0]) > 400
    ]
    if not imgs:
        return
    bx0, by0, bx1, by1 = imgs[0]
    h1_spans_y = []
    sub_lines = []
    for blk in pg.get_text("dict").get("blocks", []):
        if blk.get("type") != 0:
            continue
        for ln in blk.get("lines", []):
            y0 = ln["bbox"][1]
            if by0 <= y0 <= by1:
                sz = max(s["size"] for s in ln["spans"])
                txt = "".join(s["text"] for s in ln["spans"]).strip()
                if sz >= 12.5:
                    h1_spans_y.append((ln["bbox"][1], ln["bbox"][3]))
                elif sz >= 8.2 and y0 > 65.0 and txt:
                    sub_lines.append((ln["bbox"][0], ln["bbox"][1], ln["bbox"][3], sz, txt))
    if not h1_spans_y:
        return

    hy0 = min(t[0] for t in h1_spans_y) - 1.5
    hy1 = max(t[1] for t in h1_spans_y) + 1.5
    pg.add_redact_annot(pymupdf.Rect(bx0 + 6.0, hy0, bx1 - 6.0, hy1), fill=None)
    pg.apply_redactions(images=IM0, graphics=G0)

    avail_w = (bx1 - 14.0) - (bx0 + 11.0)
    raw_w = F_BLD.text_length(new_h1, fontsize=15.2)
    fs = 15.2 if raw_w <= avail_w else max(12.2, 15.2 * (avail_w / raw_w))

    # Vertically center single-line H1 inside the vacated [hy0..hy1] band
    cy = (hy0 + hy1) * 0.5 + fs * 0.34
    tw = pymupdf.TextWriter(pg.rect)
    tw.append((bx0 + 11.0, cy), new_h1, font=F_BLD, fontsize=fs)
    tw.write_text(pg, color=(1.0, 1.0, 1.0))


def update_running_header(pg: pymupdf.Page, new_hdr_text: str) -> None:
    """Replace the top-left continuation running header cleanly without touching CH XX • MIMP."""
    target_rects = []
    y_baseline = 19.6
    for blk in pg.get_text("dict").get("blocks", []):
        if blk.get("type") != 0:
            continue
        for ln in blk.get("lines", []):
            y0 = ln["bbox"][1]
            x0 = ln["bbox"][0]
            if 6.0 <= y0 <= 24.0 and x0 < 120.0:
                txt = "".join(s["text"] for s in ln["spans"]).strip()
                if "BPSC" in txt and "|" in txt:
                    target_rects.append(pymupdf.Rect(ln["bbox"]))
                    y_baseline = ln["spans"][0]["origin"][1]
    if not target_rects:
        return
    for r in target_rects:
        pg.add_redact_annot(pymupdf.Rect(r.x0 - 1, r.y0 - 1, min(r.x1 + 2, 480.0), r.y1 + 1), fill=None)
    pg.apply_redactions(images=IM0, graphics=G0)

    tw = pymupdf.TextWriter(pg.rect)
    tw.append((32.0, y_baseline), new_hdr_text, font=F_REG, fontsize=7.6)
    tw.write_text(pg, color=(0.35, 0.42, 0.52))


def fix_sql_p2_table1_overlap(pg: pymupdf.Page) -> None:
    """
    Fix DDL / DML / DQL / TCL [MIMP] pill-vs-text overlap in SQL_Notes.pdf Page 2 Table 1
    (column 0: x=42.8..101.2, rows at y~265..382).
    """
    row_specs = [
        ("DDL", 265.4, 291.2, (248/255, 250/255, 252/255)),
        ("DML", 292.4, 309.2, (1.0, 1.0, 1.0)),
        ("DQL", 310.4, 337.6, (248/255, 250/255, 252/255)),
        ("TCL", 355.4, 381.2, (248/255, 250/255, 252/255)),
    ]
    x0, x1 = 43.2, 100.8
    for _, ry0, ry1, _ in row_specs:
        pg.add_redact_annot(pymupdf.Rect(x0, ry0, x1, ry1), fill=None)
    pg.apply_redactions(images=IM0, graphics=G0)

    em_fill = (5/255, 150/255, 105/255)
    em_glow = (16/255, 185/255, 129/255)

    for kw, ry0, ry1, bg in row_specs:
        # Cleanly repaint cell interior inside gridlines
        sh_bg = pg.new_shape()
        sh_bg.draw_rect(pymupdf.Rect(43.2, ry0, 100.8, ry1))
        sh_bg.finish(fill=bg, color=None)
        sh_bg.commit()

        # Layout: centered [KW] (gap 4.5pt) [MIMP glow pill]
        kw_w = F_BLD.text_length(kw, fontsize=8.2)
        badge_fs = 5.6
        badge_txt = "MIMP"
        bw = F_BLD.text_length(badge_txt, fontsize=badge_fs) + 5.6
        bh = 10.6
        gap = 4.5
        tot_w = kw_w + gap + bw
        start_x = (42.8 + 101.2 - tot_w) * 0.5
        cy = (ry0 + ry1) * 0.5

        # Keyword text
        tw_k = pymupdf.TextWriter(pg.rect)
        tw_k.append((start_x, cy + 8.2 * 0.34), kw, font=F_BLD, fontsize=8.2)
        tw_k.write_text(pg, color=(30/255, 41/255, 59/255))

        # Glowing Emerald MIMP pill
        bx = start_x + kw_w + gap
        pr = pymupdf.Rect(bx, cy - bh * 0.5, bx + bw, cy + bh * 0.5)
        for dlt, op in ((1.8, 0.22), (0.9, 0.42)):
            sh_g = pg.new_shape()
            sh_g.draw_rect(pymupdf.Rect(pr.x0 - dlt, pr.y0 - dlt, pr.x1 + dlt, pr.y1 + dlt), radius=0.35)
            sh_g.finish(fill=em_glow, fill_opacity=op, color=None)
            sh_g.commit()
        sh_p = pg.new_shape()
        sh_p.draw_rect(pr, radius=0.32)
        sh_p.finish(fill=em_fill, color=None)
        sh_p.commit()

        btw = F_BLD.text_length(badge_txt, fontsize=badge_fs)
        tw_b = pymupdf.TextWriter(pg.rect)
        tw_b.append((pr.x0 + (bw - btw) * 0.5, cy + badge_fs * 0.35), badge_txt, font=F_BLD, fontsize=badge_fs)
        tw_b.write_text(pg, color=(1.0, 1.0, 1.0))


# ---------------------------------------------------------------------------
# Pre-Passes: SQL & DL Header Standardization
# ---------------------------------------------------------------------------
def preprocess_sql() -> str:
    fp = os.path.join(BPSC_ROOT, "6.SQL", "SQL_Notes.pdf")
    doc = pymupdf.open(fp)

    # 1. Fix p2 Table 1 overlapping MIMP pills
    fix_sql_p2_table1_overlap(doc[1])

    # 2. Sequential 01..21 single-line banner titles across p2..p52
    sql_banners = {
        2:  "01. SQL Fundamentals, Sublanguages & 10-Table Sample Schema (Ch 01–08)",
        3:  "02. Constraints, Operators, Functions & GROUP BY/HAVING (Ch 09–20)",
        4:  "03. NULL 3-Valued Logic, Views, Windows & Tuning (Ch 21–42)",
        5:  "04. Master SQL Joins Handbook (All 11 Join Types with Input/Output)",
        6:  "05. Master SQL Subqueries, Correlated Queries, EXISTS, ANY & ALL",
        7:  "06. SQL Window Functions Handbook (Ranking, Running Totals & Frames)",
        8:  "07. Advanced SQL: Recursive CTEs, Triggers, JSON & Optimization",
        9:  "08. 5 Complete End-to-End SQL Mini Projects on 10 Sample Tables",
        10: "09. SQL 505 Verified Solved Queries Handbook",
        30: "10. Most Important SQL Exam & Interview Questions (24 Patterns)",
        31: "11. Verified BPSC TRE, GATE & UGC NET SQL Previous-Year Concepts",
        32: "12. 100 Live SQLite Query-Output Solved Questions",
        38: "13. Topic MCQs Bank 1/4: DDL, DML, DQL & Constraints (25 Solved)",
        40: "14. Topic MCQs Bank 2/4: Aggregates, GROUP BY & All Joins (25 Solved)",
        42: "15. Topic MCQs Bank 3/4: Subqueries, Set Ops & NULL Logic (25 Solved)",
        44: "16. Topic MCQs Bank 4/4: Window Functions, CTEs & Tuning (25 Solved)",
        46: "17. SQL Mock Test 01 — BPSC TRE Exam Practice Set (25 MCQs)",
        48: "18. SQL Mock Test 02 — BPSC TRE Exam Practice Set (25 MCQs)",
        50: "19. SQL Quick Revision Handbook (Functions, Window Frames & Dialects)",
        51: "20. SQL Last-Day Exam-Eve Rapid Revision Sheet",
        52: "21. Verified SQL References, Dialects & Exam Alignment Guide",
    }
    for p1, title in sql_banners.items():
        renumber_banner_on_page(doc[p1 - 1], title)

    # 3. Continuation running headers match sequential numbers
    for p1 in range(11, 30):
        update_running_header(doc[p1 - 1], "BPSC TRE 4.0  |  SQL  |  09. SQL 505 Verified Solved Queries Handbook")
    for p1 in range(33, 38):
        update_running_header(doc[p1 - 1], "BPSC TRE 4.0  |  SQL  |  12. 100 Live SQLite Query-Output Solved Questions")
    for p1, hdr in [
        (39, "BPSC TRE 4.0  |  SQL  |  13. Topic MCQs Bank 1/4 (25 Solved)"),
        (41, "BPSC TRE 4.0  |  SQL  |  14. Topic MCQs Bank 2/4 (25 Solved)"),
        (43, "BPSC TRE 4.0  |  SQL  |  15. Topic MCQs Bank 3/4 (25 Solved)"),
        (45, "BPSC TRE 4.0  |  SQL  |  16. Topic MCQs Bank 4/4 (25 Solved)"),
        (47, "BPSC TRE 4.0  |  SQL  |  17. SQL Mock Test 01 (25 MCQs)"),
        (49, "BPSC TRE 4.0  |  SQL  |  18. SQL Mock Test 02 (25 MCQs)"),
    ]:
        update_running_header(doc[p1 - 1], hdr)

    tmp = fp + ".pre_tmp.pdf"
    doc.save(tmp, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp, fp)
    return fp


def preprocess_dl() -> str:
    fp = os.path.join(BPSC_ROOT, "7.Digital_Logic", "DL_Notes.pdf")
    doc = pymupdf.open(fp)

    dl_banners = {
        2:  "01. Introduction to Digital Logic, Signals & Logic Levels",
        3:  "02. Number Systems, Conversions, 1's/2's Complement & IEEE 754",
        4:  "03. Binary Codes, Character Encodings & Error Correction",
        5:  "04. Logic Gates, Truth Tables & Universal Gate Circuits",
        6:  "05. Boolean Algebra Laws, De Morgan's Theorems & Duality",
        7:  "06. Canonical Forms, Karnaugh Maps (2–5 Var) & Quine-McCluskey",
        8:  "07. Combinational Logic Design, Adders, MUX & Converters",
        9:  "08. Latches, Flip-Flops, Race-Around Condition & Timing Diagrams",
        10: "09. Asynchronous/Synchronous Counters & Shift Registers",
        11: "10. Finite State Machines, Sequence Detectors & State Reduction",
        12: "11. Semiconductor Memory, Expansion & Programmable Logic (PLDs)",
        13: "12. A/D & D/A Converters, Sampling & Digital Logic Families",
        14: "13. Complete Digital Logic Formula Sheet & Short-Trick Reference",
        15: "14. 45 Step-by-Step Solved Digital Logic Numericals",
        18: "15. Verified Digital Logic PYQs & Authoritative Reference Index",
        19: "16. Topic MCQs Bank 1/4: Signals, Numbers, Codes & Error Control (25)",
        21: "17. Topic MCQs Bank 2/4: Logic Gates, Boolean Laws & K-Maps (25)",
        23: "18. Topic MCQs Bank 3/4: Combinational, Flip-Flops & Counters (25)",
        25: "19. Topic MCQs Bank 4/4: FSMs, Memory/PLDs, ADC/DAC & Families (25)",
        27: "20. Digital Logic Mock Test 01 — BPSC TRE Exam Level (25 Qs)",
        29: "21. Digital Logic Mock Test 02 — BPSC TRE Exam Level (25 Qs)",
    }
    for p1, title in dl_banners.items():
        renumber_banner_on_page(doc[p1 - 1], title)

    for p1 in (16, 17):
        update_running_header(doc[p1 - 1], "BPSC TRE 4.0  |  Digital Logic  |  14. 45 Step-by-Step Solved Numericals")
    for p1, hdr in [
        (20, "BPSC TRE 4.0  |  Digital Logic  |  16. Topic MCQs Bank 1/4 (25 Solved)"),
        (22, "BPSC TRE 4.0  |  Digital Logic  |  17. Topic MCQs Bank 2/4 (25 Solved)"),
        (24, "BPSC TRE 4.0  |  Digital Logic  |  18. Topic MCQs Bank 3/4 (25 Solved)"),
        (26, "BPSC TRE 4.0  |  Digital Logic  |  19. Topic MCQs Bank 4/4 (25 Solved)"),
        (28, "BPSC TRE 4.0  |  Digital Logic  |  20. Digital Logic Mock Test 01 (25 Qs)"),
        (30, "BPSC TRE 4.0  |  Digital Logic  |  21. Digital Logic Mock Test 02 (25 Qs)"),
    ]:
        update_running_header(doc[p1 - 1], hdr)

    tmp = fp + ".pre_tmp.pdf"
    doc.save(tmp, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp, fp)
    return fp


# ---------------------------------------------------------------------------
# Builders: 2-Column Clickable TOC Specs (Topics + Subtopics) + Nested Bookmarks
# ---------------------------------------------------------------------------
def upgrade_dbms() -> dict:
    fp = os.path.join(BPSC_ROOT, "5.Database_Management_System", "DBMS_Notes.pdf")
    doc = pymupdf.open(fp)
    tot = len(doc)

    # Exact subtopic coordinates resolved from live PDF
    y_bp = find_y(doc, 2, "Chapter Priority Blueprint")
    y_41 = find_y(doc, 5, "04.1 Complete Data Models")
    y_51 = find_y(doc, 6, "05.1 ER Symbols")
    y_61 = find_y(doc, 7, "06.1 Core Definitions")
    y_71 = find_y(doc, 8, "07.1 All Keys Demonstrated")
    y_72 = find_y(doc, 8, "07.2 Candidate Keys")
    y_101 = find_y(doc, 11, "10.1 Live SQLite")
    y_102 = find_y(doc, 12, "150 Solved Exam-Ready")
    y_111 = find_y(doc, 15, "11.1 Armstrong")
    y_121 = find_y(doc, 16, "12.1 Normal Forms")
    y_122 = find_y(doc, 17, "50 Programmatically Verified")
    y_131 = find_y(doc, 19, "13.1 ACID Properties")
    y_141 = find_y(doc, 20, "14.1 Concurrency Problems")
    y_151 = find_y(doc, 21, "15.1 Log-Based Recovery")
    y_161 = find_y(doc, 22, "16.1 Record Storage")
    y_171 = find_y(doc, 23, "17.1 Index Taxonomy")
    y_211 = find_y(doc, 27, "21.1 Fragmentation")
    y_231 = find_y(doc, 29, "23.1 Data Warehouse")
    y_rev_rem = find_y(doc, 47, "Last-Day Exam-Eve Rapid Reminders")

    left = [
        TocModule("01. Foundations, Architecture & Models", "5 Parts", [
            TocLink("01. Syllabus, BPSC TRE Weightage & Priority Blueprint", 2, 0.0),
            TocLink("Priority Matrix: TRE 6/80 Qs & STET 5M Blueprint", 2, y_bp, is_subtopic=True),
            TocLink("02. Intro to DBMS, File Systems & Database Users", 3, 0.0),
            TocLink("03. 3-Schema Architecture, Data Independence & Languages", 4, 0.0),
            TocLink("04. Database Models: Hierarchical, Network, EER, OO & NoSQL", 5, 0.0),
            TocLink("04.1 Complete 9-Model Comparison Matrix", 5, y_41, is_subtopic=True),
        ]),
        TocModule("02. ER Model, Relational Model & Keys", "5 Parts", [
            TocLink("05. ER/EER Model, 7 Real Systems & Relational Mapping", 6, 0.0),
            TocLink("05.1 ER Symbols, Attributes, EER & Conversion Rules", 6, y_51, is_subtopic=True),
            TocLink("06. Relational Model, Degree/Cardinality, Constraints & Codd", 7, 0.0),
            TocLink("07. All Database Keys + 15 Candidate/Super Key Numericals", 8, 0.0),
            TocLink("07.1 Unified STUDENT Table Demonstration", 8, y_71, is_subtopic=True),
            TocLink("07.2 Candidate Keys & Super Key Counting Formulas", 8, y_72, is_subtopic=True),
        ]),
        TocModule("03. Relational Algebra, Calculus & SQL", "4 Parts", [
            TocLink("08. Relational Algebra: Operators, Joins & Division", 9, 0.0),
            TocLink("09. Non-Procedural Query Languages: TRC & DRC", 10, 0.0),
            TocLink("10.1 SQL Commands, Joins, Subqueries, NULLs & Windows", 11, 0.0),
            TocLink("10.2 SQL Practice Handbook: 150 Solved Queries", 12, 0.0),
        ]),
        TocModule("04. FDs & Normalization (1NF–6NF)", "4 Parts", [
            TocLink("11. Functional Dependencies, Armstrong Axioms & Minimal Cover", 15, 0.0),
            TocLink("11.1 Armstrong's Axioms & Canonical Cover 3-Step Algo", 15, y_111, is_subtopic=True),
            TocLink("12.1 Normalization (UNF, 1NF–6NF), Anomalies & Lossless Join", 16, 0.0),
            TocLink("12.2 50 Verified Normalization & Key Violation Problems", 17, 0.0),
        ]),
        TocModule("05. Transactions, Concurrency & Recovery", "3 Parts", [
            TocLink("13. Transaction Management: ACID, States & Serializability", 19, 0.0),
            TocLink("14. Concurrency Control: 2PL, Timestamps, Thomas & MVCC", 20, 0.0),
            TocLink("15. Database Recovery: WAL Logs, UNDO/REDO & ARIES", 21, 0.0),
        ]),
    ]
    right = [
        TocModule("06. Storage, B+ Trees, Hashing & Optimization", "4 Parts", [
            TocLink("16. File Organization, Blocking Factor & Disk Access Time", 22, 0.0),
            TocLink("17. Indexing, B-Tree/B+ Tree (35 Nums) & Dynamic Hashing", 23, 0.0),
            TocLink("18. Query Processing: External Merge Sort & Join I/O Costs", 24, 0.0),
            TocLink("19. Query Optimization: Query Trees & Heuristic Pushdown", 25, 0.0),
        ]),
        TocModule("07. Security, Distributed, NoSQL & OLAP", "4 Parts", [
            TocLink("20. Database Security: DAC/MAC/RBAC & SQL Injection", 26, 0.0),
            TocLink("21. Distributed DBMS: Fragmentation, 2PC/3PC & CAP Theorem", 27, 0.0),
            TocLink("22. NoSQL Databases: Key-Value, Document, Column, Graph & BASE", 28, 0.0),
            TocLink("23. Advanced DBMS: Data Warehousing, Star/Snowflake & OLAP", 29, 0.0),
        ]),
        TocModule("08. 205 Numericals & BPSC PYQ Analysis", "2 Parts", [
            TocLink("24. Complete DBMS 205 Verified Solved Numericals Compendium", 30, 0.0),
            TocLink("25. BPSC TRE 1.0–3.0 & STET DBMS PYQ Trend Matrix", 34, 0.0),
        ]),
        TocModule("09. Topic-Wise MCQ Bank (100 Solved)", "4 Parts", [
            TocLink("26A. Architecture, Data Models, ER & Keys (25 Solved)", 35, 0.0),
            TocLink("26B. Relational Algebra, Calculus & SQL Queries (25 Solved)", 37, 0.0),
            TocLink("26C. FDs, Normalization, Transactions & Locking (25 Solved)", 39, 0.0),
            TocLink("26D. Recovery, Indexing, Security & NoSQL (25 Solved)", 41, 0.0),
        ]),
        TocModule("10. Full-Length Mock Tests (50 Qs)", "2 Parts", [
            TocLink("27A. DBMS Mock Test 01 — Foundation to Intermediate (25 MCQs)", 43, 0.0),
            TocLink("27B. DBMS Mock Test 02 — BPSC TRE Exam Level (25 MCQs)", 45, 0.0),
        ]),
        TocModule("11. Comparisons, Formulas, Top 100 Qs & Refs", "5 Parts", [
            TocLink("28. Master 30 DBMS Comparison Tables & Last-Day Revision", 47, 0.0),
            TocLink("Last-Day Exam-Eve Rapid Reminders Checklist", 47, y_rev_rem, is_subtopic=True),
            TocLink("29. DBMS Master Formula Sheet & Visual Architectures", 48, 0.0),
            TocLink("30. Top 100 High-Yield BPSC TRE DBMS Questions & Answers", 49, 0.0),
            TocLink("31. Verified DBMS Platforms, Textbooks & Exam Sources", 51, 0.0),
        ]),
    ]

    bookmarks = [
        [1, "Table of Contents & Syllabus Portal", 1],
        [1, "01. Foundations, Architecture & Data Models (Ch 01–04)", 2],
        [2, "01. BPSC TRE 4.0 DBMS Syllabus, Weightage & Priority Matrix", 2],
        [3, "Chapter Priority Blueprint", 2],
        [2, "02. Introduction to DBMS, File Systems & Database Users", 3],
        [3, "02.1 Core Concepts, DBMS vs File System & Users", 3],
        [2, "03. Database Architecture, Data Independence & DB Languages", 4],
        [3, "03.1 Three-Schema Architecture & Data Independence", 4],
        [2, "04. Database Models: Hierarchical, Network, Relational, EER & NoSQL", 5],
        [3, "04.1 Complete Data Models Comparison", 5],
        [1, "02. ER Model, Relational Model & Database Keys (Ch 05–07)", 6],
        [2, "05. Entity-Relationship (ER/EER) Model & Relational Mapping", 6],
        [3, "05.1 ER Symbols, Attributes, EER & Conversion Rules", 6],
        [2, "06. Relational Model, Integrity Constraints & Codd's 12 Rules", 7],
        [3, "06.1 Core Definitions, Integrity Constraints & Codd's Rules", 7],
        [2, "07. All Database Keys Explained + 15 Counting Numericals", 8],
        [3, "07.1 All Keys Demonstrated on One Unified STUDENT Table", 8],
        [3, "07.2 Candidate Keys & Super Key Counting Formula + 15 Numericals", 8],
        [1, "03. Relational Algebra, Calculus & SQL (Ch 08–10)", 9],
        [2, "08. Relational Algebra: Operators, Joins, Division & Tuple Counting", 9],
        [3, "08.1 Fundamental & Derived Operators + Join Bounds", 9],
        [2, "09. Non-Procedural Query Languages: TRC & DRC", 10],
        [3, "09.1 TRC vs DRC vs Relational Algebra", 10],
        [2, "10.1 Structured Query Language: Commands, Joins, Subqueries & NULLs", 11],
        [3, "10.1 Live SQLite-Verified Outputs & Crucial Traps", 11],
        [2, "10.2 Complete SQL Practice Handbook: 150 Solved Queries", 12],
        [1, "04. Functional Dependencies & Normalization (Ch 11–12)", 15],
        [2, "11. Functional Dependencies, Armstrong Axioms & Minimal Cover", 15],
        [3, "11.1 Armstrong's Axioms, FD Types & Canonical Cover Algorithm", 15],
        [2, "12.1 Normalization (UNF, 1NF–6NF), Anomalies & Lossless Join", 16],
        [3, "12.1 Normal Forms 1NF–6NF & Decomposition Properties", 16],
        [2, "12.2 50 Verified Normalization & Key Violation Problems", 17],
        [1, "05. Transactions, Concurrency & Recovery (Ch 13–15)", 19],
        [2, "13. Transaction Management: ACID, States & Serializability", 19],
        [3, "13.1 ACID Properties, 5 States & Schedule Classifications", 19],
        [2, "14. Concurrency Control: 2PL, Timestamps, Thomas Rule & MVCC", 20],
        [3, "14.1 Concurrency Problems, Locking (2PL) & Isolation", 20],
        [2, "15. Database Recovery: WAL Logs, UNDO/REDO & ARIES", 21],
        [3, "15.1 Log-Based Recovery, WAL, Deferred/Immediate & ARIES", 21],
        [1, "06. Storage, Indexing & Query Optimization (Ch 16–19)", 22],
        [2, "16. File Organization, Blocking Factor & Disk Access Time", 22],
        [3, "16.1 Record Storage, Blocking Factor & File Types", 22],
        [2, "17. Indexing, B-Tree, B+ Tree (35 Nums) & Dynamic Hashing", 23],
        [3, "17.1 Index Taxonomy, B-Tree vs B+ Tree & Dynamic Hashing", 23],
        [2, "18. Query Processing: External Merge Sort & Join I/O Cost", 24],
        [2, "19. Query Optimization: Query Trees & Heuristic Pushdown", 25],
        [1, "07. Security, Distributed DB, NoSQL & OLAP (Ch 20–23)", 26],
        [2, "20. Database Security: DAC/MAC/RBAC & SQL Injection", 26],
        [2, "21. Distributed DBMS: Fragmentation, 2PC/3PC & CAP Theorem", 27],
        [2, "22. NoSQL Databases: Key-Value, Document, Column, Graph & BASE", 28],
        [2, "23. Advanced DBMS: Data Warehousing, Star/Snowflake & OLAP", 29],
        [1, "08. 205 Solved Numericals & BPSC TRE PYQ Analysis", 30],
        [2, "24. Complete DBMS 205 Solved Numericals Compendium", 30],
        [2, "25. BPSC TRE 1.0–3.0 & STET DBMS PYQ Analysis", 34],
        [1, "09. Topic-Wise MCQ Bank (100 Solved MCQs)", 35],
        [2, "Bank 1/4: Architecture, Data Models, ER & Keys (25 Solved)", 35],
        [2, "Bank 2/4: Relational Algebra, Calculus & SQL (25 Solved)", 37],
        [2, "Bank 3/4: FDs, Normalization, Transactions & Locking (25 Solved)", 39],
        [2, "Bank 4/4: Recovery, Indexing, Security & NoSQL (25 Solved)", 41],
        [1, "10. Full-Length DBMS Mock Tests (50 MCQs)", 43],
        [2, "DBMS Mock Test 01 — BPSC TRE Practice (25 MCQs)", 43],
        [2, "DBMS Mock Test 02 — BPSC TRE Practice (25 MCQs)", 45],
        [1, "11. Comparisons, Formulas, Top 100 Qs & References", 47],
        [2, "28. Master 30 DBMS Comparison Tables & Last-Day Revision", 47],
        [3, "Last-Day Exam-Eve Rapid Reminders", 47],
        [2, "29. DBMS Master Formula Sheet & Visual Architectures", 48],
        [2, "30. Top 100 High-Yield BPSC TRE DBMS Important Questions", 49],
        [2, "31. Verified DBMS Educational Platforms & Exam Sources", 51],
    ]

    spec = TocSpec(
        subject_tag="DBMS",
        priority_label="SUBJECT PRIORITY #5 • DBMS",
        doc_title="Database Management System — Complete Study Material",
        subtitle="Table of Contents & Self-Study Portal: 23 Chapters, 150 SQL Queries, 50 Norm Problems, 205 Numericals, PYQs & MCQs",
        summary_title="Consolidated BPSC TRE 4.0 DBMS Resource (31 Sections • 50 Content Pages):",
        summary_body="Covers DBMS Architecture, ER/EER Mapping, Relational Keys & Algebra, 150 SQLite-Verified Queries, Normalization (1NF–6NF), ACID & 2PL, B+ Trees, Distributed/NoSQL, 205 Numericals, 100 Topic MCQs & 50 Mock MCQs.",
        footer_subject="Database Management System",
        left_modules=left,
        right_modules=right,
        compact=True,
    )
    toc_pdf = os.path.join(TEMP_DIR, "_portal_dbms.pdf")
    build_portal_toc_pdf(spec, tot, toc_pdf, top_right_tag="CH 01 • MIMP")
    doc.close()
    return splice_portal_and_bookmarks(fp, toc_pdf, bookmarks)


def upgrade_sql() -> dict:
    fp = preprocess_sql()
    doc = pymupdf.open(fp)
    tot = len(doc)

    y_m1 = find_y(doc, 2, "Mod 1 (Ch 01")
    y_m2 = find_y(doc, 2, "Mod 2 (Ch 05")
    y_m3 = find_y(doc, 3, "Mod 3 (Ch 09")
    y_m4 = find_y(doc, 3, "Mod 4 (Ch 15")
    y_m5 = find_y(doc, 4, "Mod 5 (Ch 21")
    y_m6 = find_y(doc, 4, "Mod 6 (Ch 29")
    y_joins = find_y(doc, 5, "All 11 Joins Syntax")
    y_win = find_y(doc, 7, "Window Function Complete")

    left = [
        TocModule("01. Core SQL Syllabus (Chapters 01–42)", "9 Parts", [
            TocLink("01. SQL Fundamentals, Architecture & Sample Schema (Ch 01–08)", 2, 0.0),
            TocLink("Mod 1 (Ch 01–04): Sublanguages DDL/DML/DQL/DCL/TCL", 2, y_m1, is_subtopic=True),
            TocLink("Mod 2 (Ch 05–08): 10-Table Sample DB & SQL Data Types", 2, y_m2, is_subtopic=True),
            TocLink("02. Constraints, Operators, Functions & GROUP BY (Ch 09–20)", 3, 0.0),
            TocLink("Mod 3 (Ch 09–14): DDL/DML/DQL, Operators & 6 Constraints", 3, y_m3, is_subtopic=True),
            TocLink("Mod 4 (Ch 15–20): String, Numeric, Date, Agg & HAVING", 3, y_m4, is_subtopic=True),
            TocLink("03. NULL 3-Valued Logic, Views, Windows & Tuning (Ch 21–42)", 4, 0.0),
            TocLink("Mod 5 (Ch 21–28): NULL Logic, CASE, Views, Indexes & ACID", 4, y_m5, is_subtopic=True),
            TocLink("Mod 6 (Ch 29–42): Window Frames, CTEs, Triggers & Opt", 4, y_m6, is_subtopic=True),
        ]),
        TocModule("02. Deep-Dive Handbooks & Mini Projects", "5 Parts", [
            TocLink("04. Master SQL Joins Handbook (All 11 Join Types + Venn)", 5, 0.0),
            TocLink("All 11 Joins Syntax & Exam Distinctions", 5, y_joins, is_subtopic=True),
            TocLink("05. Master SQL Subqueries, Correlated, EXISTS, ANY & ALL", 6, 0.0),
            TocLink("06. SQL Window Functions (ROW_NUMBER, RANK, LAG & Frames)", 7, 0.0),
            TocLink("07. Advanced SQL: Recursive CTEs, MERGE, Triggers & JSON", 8, 0.0),
            TocLink("08. 5 Complete End-to-End SQL Mini Projects (10 Tables)", 9, 0.0),
        ]),
        TocModule("03. 505 Live-Verified SQLite Query Compendium", "1 Part", [
            TocLink("09. SQL 505 Verified Solved Queries Handbook (Q1–Q505)", 10, 0.0),
        ]),
    ]
    right = [
        TocModule("04. Exam Patterns, PYQs & Output Questions", "3 Parts", [
            TocLink("10. Top 24 Landmark SQL Exam & Interview Query Patterns", 30, 0.0),
            TocLink("11. Verified BPSC TRE, GATE & UGC NET SQL PYQ Concepts", 31, 0.0),
            TocLink("12. 100 Live SQLite Query-Output Solved Questions", 32, 0.0),
        ]),
        TocModule("05. Topic-Wise MCQ Bank (100 Solved)", "4 Parts", [
            TocLink("13. Bank 1/4: DDL, DML, DQL, Constraints & Operators (25 Qs)", 38, 0.0),
            TocLink("14. Bank 2/4: Aggregates, GROUP BY, HAVING & All Joins (25 Qs)", 40, 0.0),
            TocLink("15. Bank 3/4: Subqueries, Set Ops, NULL Logic & ACID (25 Qs)", 42, 0.0),
            TocLink("16. Bank 4/4: Window Functions, CTEs, Dialects & Tuning (25)", 44, 0.0),
        ]),
        TocModule("06. Full-Length Mock Tests (50 Qs)", "2 Parts", [
            TocLink("17. SQL Mock Test 01 — Mixed Exam Practice Set (25 MCQs)", 46, 0.0),
            TocLink("18. SQL Mock Test 02 — Advanced Exam Practice Set (25 MCQs)", 48, 0.0),
        ]),
        TocModule("07. Quick Revision, Exam Traps & References", "3 Parts", [
            TocLink("19. SQL Quick Revision Handbook (Functions, Frames & Dialects)", 50, 0.0),
            TocLink("20. SQL Last-Day Exam-Eve Rapid Revision Sheet (Top 10 Traps)", 51, 0.0),
            TocLink("21. Verified SQL References, Dialects & Exam Alignment Guide", 52, 0.0),
        ]),
    ]

    bookmarks = [
        [1, "Table of Contents & Syllabus Portal", 1],
        [1, "01. Complete Core SQL Syllabus (Chapters 01–42)", 2],
        [2, "01. SQL Fundamentals, Sublanguages & 10-Table Sample Schema (Ch 01–08)", 2],
        [3, "Mod 1 (Ch 01–04): SQL Fundamentals, Architecture & 5 Sublanguages", 2],
        [3, "Mod 2 (Ch 05–08): Practice 10-Table Database Schema & Data Types", 2],
        [2, "02. Constraints, Operators, Functions & GROUP BY/HAVING (Ch 09–20)", 3],
        [3, "Mod 3 (Ch 09–14): DDL, DML, DQL, Operators & 6 Integrity Constraints", 3],
        [3, "Mod 4 (Ch 15–20): String, Numeric, Date, Aggregate & GROUP BY/HAVING", 3],
        [2, "03. NULL 3-Valued Logic, Views, Windows & Tuning (Ch 21–42)", 4],
        [3, "Mod 5 (Ch 21–28): NULL Logic, CASE, Views, Indexes, ACID & DCL", 4],
        [3, "Mod 6 (Ch 29–42): Window Functions, Recursive CTEs, Triggers & Opt", 4],
        [1, "02. Deep-Dive Handbooks & 5 Real SQL Mini Projects", 5],
        [2, "04. Master SQL Joins Handbook (All 11 Join Types with Input/Output)", 5],
        [3, "All 11 Joins Syntax & Exam Distinctions", 5],
        [2, "05. Master SQL Subqueries, Correlated Queries, EXISTS, ANY & ALL", 6],
        [2, "06. SQL Window Functions Handbook (Ranking, Running Totals & Frames)", 7],
        [3, "Window Function Complete Patterns", 7],
        [2, "07. Advanced SQL: Recursive CTEs, Triggers, JSON & Optimization", 8],
        [2, "08. 5 Complete End-to-End SQL Mini Projects on 10 Sample Tables", 9],
        [1, "03. 505 Live-Verified SQLite Query Compendium", 10],
        [2, "09. SQL 505 Verified Solved Queries Handbook (Q1–Q505)", 10],
        [1, "04. Landmark Exam Patterns, PYQs & 100 Output Questions", 30],
        [2, "10. Most Important SQL Exam & Interview Questions (24 Patterns)", 30],
        [2, "11. Verified BPSC TRE, GATE & UGC NET SQL PYQ Concepts", 31],
        [2, "12. 100 Live SQLite Query-Output Solved Questions", 32],
        [1, "05. Topic-Wise MCQ Bank (100 Solved MCQs)", 38],
        [2, "13. Topic MCQs Bank 1/4: DDL, DML, DQL & Constraints (25 Solved)", 38],
        [2, "14. Topic MCQs Bank 2/4: Aggregates, GROUP BY & All Joins (25 Solved)", 40],
        [2, "15. Topic MCQs Bank 3/4: Subqueries, Set Ops & NULL Logic (25 Solved)", 42],
        [2, "16. Topic MCQs Bank 4/4: Window Functions, CTEs & Tuning (25 Solved)", 44],
        [1, "06. Full-Length SQL Mock Tests (50 MCQs)", 46],
        [2, "17. SQL Mock Test 01 — BPSC TRE Exam Practice Set (25 MCQs)", 46],
        [2, "18. SQL Mock Test 02 — BPSC TRE Exam Practice Set (25 MCQs)", 48],
        [1, "07. Quick Revision, Last-Day Sheet & References", 50],
        [2, "19. SQL Quick Revision Handbook (Functions, Window Frames & Dialects)", 50],
        [2, "20. SQL Last-Day Exam-Eve Rapid Revision Sheet", 51],
        [2, "21. Verified SQL References, Dialects & Exam Alignment Guide", 52],
    ]

    spec = TocSpec(
        subject_tag="SQL",
        priority_label="SUBJECT PRIORITY #6 • SQL",
        doc_title="Structured Query Language (SQL) — Study Material",
        subtitle="Table of Contents & Self-Study Portal: All 42 Chapters, 11 Joins, Window Functions, 505 Live SQLite Queries & PYQs",
        summary_title="Consolidated BPSC TRE 4.0 SQL Resource (21 Sections • 51 Content Pages):",
        summary_body="Covers DDL/DML/DQL/DCL/TCL, Constraints, All 11 Joins, Correlated Subqueries, Window Frames, Recursive CTEs, 5 Mini Projects, 505 SQLite-Executed Queries, 100 Live Output Qs, 100 Topic MCQs & 50 Mock Qs.",
        footer_subject="Structured Query Language (SQL)",
        left_modules=left,
        right_modules=right,
        compact=False,
    )
    toc_pdf = os.path.join(TEMP_DIR, "_portal_sql.pdf")
    build_portal_toc_pdf(spec, tot, toc_pdf, top_right_tag="CH 01 • MIMP")
    doc.close()
    return splice_portal_and_bookmarks(fp, toc_pdf, bookmarks)


def upgrade_cn() -> dict:
    fp = os.path.join(BPSC_ROOT, "4.Computer_Networks", "CN_Notes.pdf")
    doc = pymupdf.open(fp)
    tot = len(doc)

    y_012 = find_y(doc, 2, "01.2 Bandwidth")
    y_022 = find_y(doc, 3, "02.2 Topologies: 10 Solved")
    y_052 = find_y(doc, 7, "05.2 Physical Layer: 20")
    y_062 = find_y(doc, 9, "06.2 Data Link Layer: 25")
    y_072 = find_y(doc, 10, "07.2 MAC Sublayer: 15")
    y_082 = find_y(doc, 11, "08.2 Switching Techniques")
    y_093 = find_y(doc, 14, "09.3 Network Layer: 25+")
    y_094 = find_y(doc, 15, "09.4 Additional 15 Quick")
    y_102 = find_y(doc, 16, "10.2 Routing: 15 Verified")
    y_112 = find_y(doc, 18, "11.2 Transport Layer: 20")
    y_122 = find_y(doc, 20, "12.2 Congestion Control")
    y_142 = find_y(doc, 22, "14.2 Network Security: 10")
    y_162 = find_y(doc, 24, "16.2 Collision & Broadcast")
    y_172 = find_y(doc, 25, "17.2 Network Performance: 20")
    y_26_chk = find_y(doc, 50, "Mandatory 12-Point High-Yield")

    left = [
        TocModule("01. Foundations, OSI & TCP/IP Models", "5 Parts", [
            TocLink("01. Intro to Networks, Modes, Scale & Delays", 2, 0.0),
            TocLink("01.2 Bandwidth, Throughput & 4 Sources of Delay", 2, y_012, is_subtopic=True),
            TocLink("02. Network Topologies + 10 Solved Numericals", 3, 0.0),
            TocLink("02.2 Mesh Links/Ports: 10 Solved Numericals", 3, y_022, is_subtopic=True),
            TocLink("03. OSI 7-Layer Model, Protocols, Devices & PDUs", 4, 0.0),
            TocLink("04. TCP/IP 4/5-Layer Reference Model & OSI Mapping", 5, 0.0),
        ]),
        TocModule("02. Physical, Data Link, MAC & Ethernet", "8 Parts", [
            TocLink("05. Physical Layer: Signals, Encoding, Nyquist/Shannon", 6, 0.0),
            TocLink("05.2 Physical Layer: 20 Verified Numericals", 7, y_052, is_subtopic=True),
            TocLink("06. Data Link Layer: Framing, CRC/Hamming & ARQ", 8, 0.0),
            TocLink("06.2 CRC, Hamming & ARQ: 25 Verified Numericals", 9, y_062, is_subtopic=True),
            TocLink("07. MAC Sublayer: ALOHA, CSMA/CD, CSMA/CA + 15 Nums", 10, 0.0),
            TocLink("07.2 ALOHA/CSMA Efficiency: 15 Numericals", 10, y_072, is_subtopic=True),
            TocLink("08. Ethernet (IEEE 802.3), Switching & VLANs / STP", 11, 0.0),
            TocLink("08.2 Switching Techniques & 802.1Q VLANs", 11, y_082, is_subtopic=True),
        ]),
        TocModule("03. Network Layer, Subnetting & Routing", "6 Parts", [
            TocLink("09.1 IPv4 Classes, ARP, ICMP, DHCP, NAT & IPv6", 12, 0.0),
            TocLink("09.2 Subnetting, VLSM, CIDR & Fragmentation Guide", 13, 0.0),
            TocLink("09.3 & 09.4: 40+ IPv4/CIDR/VLSM Solved Numericals", 14, y_093, is_subtopic=True),
            TocLink("10. Routing: Bellman-Ford, Dijkstra, RIP, OSPF & BGP", 16, 0.0),
            TocLink("10.2 Routing: 15 Verified Shortest-Path Traces", 16, y_102, is_subtopic=True),
        ]),
        TocModule("04. Transport, Congestion & App Layer", "5 Parts", [
            TocLink("11. Transport Layer: TCP, UDP, Ports & 3-Way Handshake", 17, 0.0),
            TocLink("11.2 TCP Sequence/Window: 20 Verified Numericals", 18, y_112, is_subtopic=True),
            TocLink("12. Congestion Control: Buckets & TCP Reno/Tahoe + 15 Nums", 19, 0.0),
            TocLink("12.2 Leaky/Token Bucket & AIMD: 15 Numericals", 20, y_122, is_subtopic=True),
            TocLink("13. Application Layer: HTTP, DNS, FTP, SMTP, SSH & Ports", 21, 0.0),
        ]),
    ]
    right = [
        TocModule("05. Security, Wireless, Devices & Performance", "8 Parts", [
            TocLink("14. Network Security: CIA, AES, RSA, TLS & Firewalls", 22, 0.0),
            TocLink("14.2 RSA & Diffie-Hellman: 10 Verified Numericals", 22, y_142, is_subtopic=True),
            TocLink("15. Wireless & Mobile: Wi-Fi 802.11, BT, 1G–5G & Satellites", 23, 0.0),
            TocLink("16. Network Devices & Collision/Broadcast Domains + 15 Nums", 24, 0.0),
            TocLink("16.2 Collision/Broadcast Domain: 15 Numericals", 24, y_162, is_subtopic=True),
            TocLink("17. Network Performance, End-to-End Delay & QoS + 20 Nums", 25, 0.0),
            TocLink("18. Network Standards (ISO/IEEE 802/RFC) & Header Sizes", 26, 0.0),
            TocLink("19. Emerging Tech (SDN, NFV, IoT, Zero Trust) & 20. CLI", 27, 0.0),
        ]),
        TocModule("06. Comparisons, 260 Numericals & PYQs", "5 Parts", [
            TocLink("21.1 Master CN Comparison Tables (Pairs 1 to 20)", 29, 0.0),
            TocLink("21.2 Master CN Comparison Tables (Pairs 21 to 40)", 30, 0.0),
            TocLink("22.1 160 Programmatically Verified CN Numericals", 31, 0.0),
            TocLink("22.2 100 Practice Numericals + Answer Key", 34, 0.0),
            TocLink("23. BPSC TRE 1.0–3.0 CN PYQ Forensic Analysis", 37, 0.0),
        ]),
        TocModule("07. Topic MCQs (100 Qs) & Mock Tests (50 Qs)", "6 Parts", [
            TocLink("24A. Intro, Topologies, OSI, TCP/IP & Physical (25 Solved)", 38, 0.0),
            TocLink("24B. Data Link, CRC, Hamming, ARQ & MAC (25 Solved)", 40, 0.0),
            TocLink("24C. Network Layer, Subnetting, CIDR & Routing (25 Solved)", 42, 0.0),
            TocLink("24D. App Ports, Security, Devices, SDN & CLI (25 Solved)", 44, 0.0),
            TocLink("25A. CN Mock Test 01 — BPSC TRE Practice (25 MCQs)", 46, 0.0),
            TocLink("25B. CN Mock Test 02 — BPSC TRE Practice (25 MCQs)", 48, 0.0),
        ]),
        TocModule("08. Revision, Formulas, Protocols, SVGs & Refs", "5 Parts", [
            TocLink("26. IMP Checklist & 1-Day / 3-Day / 7-Day Revision Plans", 50, 0.0),
            TocLink("Mandatory 12-Point High-Yield Exam Checklist", 50, y_26_chk, is_subtopic=True),
            TocLink("27. Computer Networks Master Formula & Shortcut Handbook", 51, 0.0),
            TocLink("28. Master Protocol & Port Number Reference (25 Protocols)", 52, 0.0),
            TocLink("29. Visual Diagrams (28 SVGs) & 30. Verified References", 54, 0.0),
        ]),
    ]

    bookmarks = [
        [1, "Table of Contents & Syllabus Portal", 1],
        [1, "01. Foundations, Topologies, OSI & TCP/IP (Units 01–04)", 2],
        [2, "01. Introduction to Computer Networks & Data Communication", 2],
        [3, "01.2 Bandwidth, Throughput & 4 Sources of Delay", 2],
        [2, "02. Physical & Logical Topologies + 10 Solved Numericals", 3],
        [3, "02.2 Topologies: 10 Solved Numerical Problems", 3],
        [2, "03. OSI 7-Layer Reference Model, Protocols, Devices & PDUs", 4],
        [2, "04. TCP/IP Reference Model & Suite Mapping", 5],
        [1, "02. Physical Layer, Data Link, MAC & Ethernet (Units 05–08)", 6],
        [2, "05. Physical Layer: Signals, Media, Encoding & Nyquist/Shannon", 6],
        [3, "05.2 Physical Layer: 20 Verified Numericals", 7],
        [2, "06. Data Link Layer: Framing, Error/Flow Control & ARQ", 8],
        [3, "06.2 Data Link Layer: 25 Verified Numericals", 9],
        [2, "07. Medium Access Control: ALOHA, CSMA/CD & CSMA/CA", 10],
        [3, "07.2 MAC Sublayer: 15 Verified Numerical Problems", 10],
        [2, "08. Ethernet (IEEE 802.3), LAN Standards, Switching & VLANs", 11],
        [3, "08.2 Switching Techniques & VLAN / STP", 11],
        [1, "03. Network Layer, Subnetting & Routing (Units 09–10)", 12],
        [2, "09.1 IPv4 Classes, ARP, ICMP, IGMP, DHCP & NAT", 12],
        [2, "09.2 Solved IPv4, Subnetting, VLSM, CIDR & Fragmentation", 13],
        [3, "09.3 Network Layer: 25+ IPv4, CIDR & VLSM Numericals", 14],
        [3, "09.4 Additional 15 Quick Subnetting & CIDR Numericals", 15],
        [2, "10. Routing Algorithms & Protocols: Bellman-Ford, Dijkstra & BGP", 16],
        [3, "10.2 Routing: 15 Verified Dijkstra & Bellman-Ford Traces", 16],
        [1, "04. Transport, Congestion & Application Layer (Units 11–13)", 17],
        [2, "11. Transport Layer: TCP, UDP, Ports & 3-Way Handshake", 17],
        [3, "11.2 Transport Layer: 20 Verified TCP/UDP Numericals", 18],
        [2, "12. Congestion Control: Open/Closed Loop, Buckets & TCP Reno", 19],
        [3, "12.2 Congestion Control & Shaping: 15 Verified Numericals", 20],
        [2, "13. Application Layer: HTTP/HTTPS, DNS, FTP, SMTP, SSH & SNMP", 21],
        [1, "05. Security, Wireless, Devices, QoS, Emerging & CLI (Units 14–20)", 22],
        [2, "14. Network Security: CIA, DES/AES, RSA, TLS & Firewalls", 22],
        [3, "14.2 Network Security: 10 Verified RSA & Diffie-Hellman Numericals", 22],
        [2, "15. Wireless & Mobile Networks: Wi-Fi, Bluetooth, 1G–5G & Satellites", 23],
        [2, "16. Network Devices: NIC, Hub, Bridge, Switch & Router", 24],
        [3, "16.2 Collision & Broadcast Domain: 15 Solved Numericals", 24],
        [2, "17. Network Performance, End-to-End Delay & QoS", 25],
        [3, "17.2 Network Performance: 20 Solved Delay Numericals", 25],
        [2, "18. Network Standards (ISO, IEEE 802, IETF) & Protocol Header Sizes", 26],
        [2, "19. Emerging Technologies: SDN, NFV, IoT, Edge/Fog, CDN & Zero Trust", 27],
        [2, "20. Network Troubleshooting CLI Commands & Wireshark Analysis", 28],
        [1, "06. Master Comparisons, 260 Numericals & PYQ Analysis (Units 21–23)", 29],
        [2, "21.1 Master CN Comparison Tables (1 to 20)", 29],
        [2, "21.2 Master CN Comparison Tables (21 to 40)", 30],
        [2, "22.1 160 Verified Solved CN Numericals Compendium", 31],
        [2, "22.2 100 Unsolved CN Practice Numericals + Answer Key", 34],
        [2, "23. BPSC TRE 1.0–3.0 CN PYQ Forensic Analysis & Priority Matrix", 37],
        [1, "07. Topic-Wise MCQs (100 Solved) & Mock Tests (50 Qs)", 38],
        [2, "24A. Intro, Topologies, OSI, TCP/IP & Physical (25 Solved)", 38],
        [2, "24B. Data Link, CRC, Hamming, ARQ & MAC Protocols (25 Solved)", 40],
        [2, "24C. Network Layer, Subnetting, CIDR & Routing (25 Solved)", 42],
        [2, "24D. Application Ports, Security, Devices, SDN & CLI (25 Solved)", 44],
        [2, "25A. CN Mock Test 01 — BPSC TRE Practice (25 MCQs)", 46],
        [2, "25B. CN Mock Test 02 — BPSC TRE Practice (25 MCQs)", 48],
        [1, "08. Revision Plans, Formulas, Protocols, Diagrams & Refs (Units 26–30)", 50],
        [2, "26. IMP Checklist & 1-Day / 3-Day / 7-Day Revision Plans", 50],
        [3, "Mandatory 12-Point High-Yield Exam Checklist", 50],
        [2, "27. Computer Networks Master Formula & Shortcut Handbook", 51],
        [2, "28. Master Protocol & Port Number Reference (25 Protocols)", 52],
        [2, "29. Complete Computer Networks 28 Visual Diagrams Compendium", 54],
        [2, "30. Verified Educational References, Textbooks & Exam Sources", 57],
    ]

    spec = TocSpec(
        subject_tag="CN",
        priority_label="SUBJECT PRIORITY #4 • COMPUTER NETWORKS",
        doc_title="Computer Networks — Complete Study Material",
        subtitle="Table of Contents & Self-Study Portal: All 20 Technical Units, 260 Numericals, 40 Comparisons, PYQs & MCQs",
        summary_title="Consolidated BPSC TRE 4.0 Computer Networks Resource (30 Units • 56 Content Pages):",
        summary_body="Covers OSI & TCP/IP Layers, Physical Line Coding/Nyquist/Shannon, CRC/Hamming/ARQ, Subnetting/VLSM/CIDR, Dijkstra/Bellman-Ford, TCP/Congestion Control, Security/RSA, 260 Numericals, 100 Topic MCQs & 50 Mock Qs.",
        footer_subject="Computer Networks",
        left_modules=left,
        right_modules=right,
        compact=True,
    )
    toc_pdf = os.path.join(TEMP_DIR, "_portal_cn.pdf")
    build_portal_toc_pdf(spec, tot, toc_pdf, top_right_tag="CH 01 • MIMP")
    doc.close()
    return splice_portal_and_bookmarks(fp, toc_pdf, bookmarks)


def upgrade_os() -> dict:
    fp = os.path.join(BPSC_ROOT, "3.Operating_Systems", "OS_Notes.pdf")
    doc = pymupdf.open(fp)
    tot = len(doc)

    y_12 = find_y(doc, 2, "1.2 Computer System")
    y_22 = find_y(doc, 4, "2.2 Multiprocessing")
    y_42 = find_y(doc, 7, "4.2 Process Control Block")
    y_44 = find_y(doc, 8, "4.4 UNIX Process Creation")
    y_53 = find_y(doc, 10, "5.3 Real-Time Scheduling")
    y_83 = find_y(doc, 20, "8.3 Four Classical")
    y_84 = find_y(doc, 20, "8.4 Solved Semaphore")
    y_92 = find_y(doc, 21, "9.2 Handling Strategies")
    y_102 = find_y(doc, 25, "10.2 Contiguous Partitions")
    y_132 = find_y(doc, 31, "13.2 Page Replacement")
    y_152 = find_y(doc, 38, "15.2 Formatting, Bad Blocks")
    y_202 = find_y(doc, 47, "20.2")
    y_ans = find_y(doc, 54, "Verified Answer Key (PQ1")

    left = [
        TocModule("01. Intro, Types, Structure & Processes", "8 Parts", [
            TocLink("01. OS Fundamentals, Dual-Mode, Interrupts & Syscalls", 2, 0.0),
            TocLink("1.2 Kernel vs Shell, Mode Bit & Booting Process", 2, y_12, is_subtopic=True),
            TocLink("02. OS Types: Batch, Multiprogramming, RTOS & SMP/AMP", 4, 0.0),
            TocLink("03. OS Architectures: Monolithic, Microkernel & Syscall API", 6, 0.0),
            TocLink("04. Processes: 7-State Lifecycle, PCB, Schedulers & fork()", 7, 0.0),
            TocLink("4.2 PCB & Memory Segments (Text/Data/Heap/Stack)", 7, y_42, is_subtopic=True),
            TocLink("4.4 UNIX fork(), exec(), wait() & Zombie/Orphan", 8, y_44, is_subtopic=True),
        ]),
        TocModule("02. CPU Scheduling, Threads & IPC", "5 Parts", [
            TocLink("05.1–05.2 CPU Metrics, FCFS, SJF, SRTF, RR, MLQ & RTOS", 9, 0.0),
            TocLink("5.3 Real-Time Scheduling (RMS/EDF) & Aging", 10, y_53, is_subtopic=True),
            TocLink("05.3 CPU Scheduling: 12 Step-by-Step Solved Numericals", 11, 0.0),
            TocLink("06. Threads: Models (M:1/1:1/M:N), Pthreads & Concurrency", 17, 0.0),
            TocLink("07. Interprocess Communication: Shared Mem, Pipes & RPC", 18, 0.0),
        ]),
        TocModule("03. Synchronization & Deadlocks", "4 Parts", [
            TocLink("08.1–08.2 Race Conditions, Peterson, Semaphores & Monitors", 19, 0.0),
            TocLink("8.3–8.4 Classical Problems & 6 Semaphore Traces", 20, 0.0),
            TocLink("09.1 Deadlock Coffman Conditions, RAG & Recovery", 21, 0.0),
            TocLink("09.2 Banker's Algorithm: 10 Verified Solved Numericals", 22, 0.0),
        ]),
        TocModule("04. Memory, Paging, Segm & Virtual Mem", "7 Parts", [
            TocLink("10. Address Binding, MMU & First/Best/Worst Fit Nums", 25, 0.0),
            TocLink("11. Paging Hardware, TLB EAT & 15 Paging Numericals", 28, 0.0),
            TocLink("12. Segmentation, Segmented Paging & 6 Numericals", 30, 0.0),
            TocLink("13.1 Demand Paging, Page Replacement, Belady & Thrashing", 31, 0.0),
            TocLink("13.2 Page Replacement (FIFO/LRU/Opt): 20 Numericals", 32, 0.0),
        ]),
    ]
    right = [
        TocModule("05. Storage, Disk, I/O, Security & Linux", "7 Parts", [
            TocLink("14. File Systems, Directories, Allocation & UNIX Inodes", 36, 0.0),
            TocLink("15.1 Disk Geometry, SSD vs HDD & RAID Levels (0–10)", 38, 0.0),
            TocLink("15.2 Disk Scheduling (FCFS/SSTF/SCAN/LOOK): 15 Nums", 39, 0.0),
            TocLink("16. I/O Management: Polling, Interrupts, DMA & Spooling", 43, 0.0),
            TocLink("17. Protection, Access Matrix, DAC/MAC/RBAC & Threats", 44, 0.0),
            TocLink("18–19. Distributed OS, Lamport Clocks, Hypervisors & Docker", 45, 0.0),
            TocLink("20. Linux/UNIX Commands, chmod Permissions & Pipes", 47, 0.0),
        ]),
        TocModule("06. Comparisons, 205 Numericals & PYQs", "5 Parts", [
            TocLink("21.1–21.2 Master 32 Operating System Comparisons Matrix", 48, 0.0),
            TocLink("22.1 105 Verified Step-by-Step Solved OS Numericals", 50, 0.0),
            TocLink("22.2 100 Unsolved OS Practice Numericals + Answer Key", 53, 0.0),
            TocLink("Verified Answer Key (PQ1–PQ100)", 54, y_ans, is_subtopic=True),
            TocLink("23. BPSC TRE 1.0–3.0 & STET Unit-5 OS PYQ Analysis", 56, 0.0),
        ]),
        TocModule("07. Topic MCQs (100 Qs) & Mock Tests (50 Qs)", "6 Parts", [
            TocLink("24A. Intro, Types, Structure & Processes (25 Solved)", 57, 0.0),
            TocLink("24B. CPU Scheduling, Threads & IPC (25 Solved)", 59, 0.0),
            TocLink("24C. Synchronization, Deadlock & Memory Mgmt (25 Solved)", 61, 0.0),
            TocLink("24D. Virtual Memory, Files, Disk, RAID & Linux (25 Solved)", 63, 0.0),
            TocLink("25A. OS Mock Test 01 — High-Yield Practice (25 MCQs)", 65, 0.0),
            TocLink("25B. OS Mock Test 02 — High-Yield Practice (25 MCQs)", 67, 0.0),
        ]),
        TocModule("08. Revision, Formulas, Diagrams & Refs", "4 Parts", [
            TocLink("26. IMP Priority Checklist & 1/3/7-Day Revision Plans", 69, 0.0),
            TocLink("27. Operating System Master Formula & Shortcut Handbook", 70, 0.0),
            TocLink("28. Complete OS Diagrams & Flowcharts Compendium", 71, 0.0),
            TocLink("29. Verified OS Portals, Textbooks & Official Docs", 73, 0.0),
        ]),
    ]

    bookmarks = [
        [1, "Table of Contents & Syllabus Portal", 1],
        [1, "01. Intro, Types, Structure & Process Management (Units 01–04)", 2],
        [2, "01. OS Fundamentals, Dual-Mode, Interrupts & System Calls", 2],
        [3, "1.1–1.2 Kernel vs Shell, Dual Mode & Booting Process", 2],
        [3, "1.3–1.4 Interrupts vs Traps & 5 System Call Categories", 3],
        [2, "02. Types of OS: Batch, Multiprogramming, Time-Sharing & RTOS", 4],
        [3, "2.1–2.2 Batch, Multiprocessing & Hard/Soft RTOS", 4],
        [3, "2.3–2.4 Distributed, Embedded & SMP vs AMP Systems", 5],
        [2, "03. OS Architectures: Simple, Monolithic, Microkernel & VMs", 6],
        [2, "04. Process Management, 7-State Lifecycle, PCB & UNIX fork()", 7],
        [3, "4.1–4.2 PCB & Memory Segments (Text/Data/Heap/Stack)", 7],
        [3, "4.3–4.4 Schedulers (LTS/STS/MTS), Context Switch & fork()", 8],
        [1, "02. CPU Scheduling, Threads & IPC (Units 05–07)", 9],
        [2, "05.1 CPU Scheduling Metrics & Non-Preemptive Algorithms", 9],
        [2, "05.2 Preemptive Scheduling, RR, MLQ, MLFQ & RTOS (RMS/EDF)", 10],
        [2, "05.3 CPU Scheduling: 12 Verified Solved Numericals", 11],
        [2, "06. Threads & Multithreading Models (Many-to-One / 1:1 / M:N)", 17],
        [2, "07. Interprocess Communication: Shared Memory, Pipes & RPC", 18],
        [1, "03. Synchronization & Deadlocks (Units 08–09)", 19],
        [2, "08.1–08.2 Critical Section, Peterson, Semaphores & Monitors", 19],
        [2, "08.3–08.4 Classical Sync Problems & 6 Semaphore Traces", 20],
        [2, "09.1 Deadlock Coffman Conditions, RAG & Recovery", 21],
        [2, "09.2 Banker's Algorithm: 10 Verified Solved Numericals", 22],
        [1, "04. Memory, Paging, Segmentation & Virtual Memory (Units 10–13)", 25],
        [2, "10. Memory Management: Binding, MMU & First/Best/Worst Fit", 25],
        [2, "11. Paging Hardware, TLB EAT & 15 Paging Numericals", 28],
        [2, "12. Segmentation, Segmented Paging & 6 Numericals", 30],
        [2, "13.1 Virtual Memory, Demand Paging, Belady & Thrashing", 31],
        [2, "13.2 Page Replacement Policies (FIFO/LRU/Opt): 20 Numericals", 32],
        [1, "05. File Systems, Disk/RAID, I/O, Security, VMs & Linux (Units 14–20)", 36],
        [2, "14. File Systems, Directories, Allocation & UNIX Inodes", 36],
        [2, "15.1 Disk Geometry, Formatting, SSD vs HDD & RAID (0–10)", 38],
        [2, "15.2 Disk Scheduling & RAID: 15 Verified Numericals", 39],
        [2, "16. I/O Management: Polling, Interrupts, DMA & Spooling", 43],
        [2, "17. OS Protection, Access Matrix, DAC/MAC/RBAC & Threats", 44],
        [2, "18. Distributed OS, Lamport Logical Clocks & Fault Tolerance", 45],
        [2, "19. Virtualization, Type 1/2 Hypervisors & Docker Containers", 46],
        [2, "20. Linux/UNIX Commands, chmod Permissions & Shell Pipes", 47],
        [1, "06. Master Comparisons, 205 Numericals & PYQ Analysis (Units 21–23)", 48],
        [2, "21. Operating System Comparisons Matrix (32 Pairs)", 48],
        [2, "22.1 105 Verified Step-by-Step Solved OS Numericals", 50],
        [2, "22.2 100 Unsolved OS Practice Numericals + Answer Key", 53],
        [2, "23. BPSC TRE 1.0–3.0 & STET Unit-5 OS PYQ Analysis", 56],
        [1, "07. Topic-Wise MCQs (100 Qs) & Mock Tests (50 Qs)", 57],
        [2, "24A. Intro, Types, Structure & Processes (25 Solved)", 57],
        [2, "24B. CPU Scheduling, Threads & IPC (25 Solved)", 59],
        [2, "24C. Synchronization, Deadlock & Memory Mgmt (25 Solved)", 61],
        [2, "24D. Virtual Memory, Files, Disk, RAID & Linux (25 Solved)", 63],
        [2, "25A. OS Mock Test 01 — High-Yield Practice (25 MCQs)", 65],
        [2, "25B. OS Mock Test 02 — High-Yield Practice (25 MCQs)", 67],
        [1, "08. Revision Plans, Formulas, Diagrams & References (Units 26–29)", 69],
        [2, "26. IMP Priority Checklist & 1/3/7-Day OS Revision Plans", 69],
        [2, "27. Operating System Master Formula & Shortcut Handbook", 70],
        [2, "28. Complete Operating System Diagrams Compendium", 71],
        [2, "29. Verified OS Reference Portals, Official Docs & Textbooks", 73],
    ]

    spec = TocSpec(
        subject_tag="OS",
        priority_label="SUBJECT PRIORITY #3 • OPERATING SYSTEMS",
        doc_title="Operating Systems — Complete Study Material",
        subtitle="Table of Contents & Self-Study Portal: All 20 Syllabus Modules, 205 Numericals, 32 Comparisons, PYQs & MCQs",
        summary_title="Consolidated BPSC TRE 4.0 Operating System Resource (29 Units • 72 Content Pages):",
        summary_body="Covers Processes, Threads, CPU Scheduling, Synchronization, Deadlocks/Banker's, Paging/TLB, Virtual Memory, Disk/RAID, Linux chmod, 105+100 Numericals, 100 Topic MCQs, 50 Mock Qs & Formulas.",
        footer_subject="Operating Systems",
        left_modules=left,
        right_modules=right,
        compact=True,
    )
    toc_pdf = os.path.join(TEMP_DIR, "_portal_os.pdf")
    build_portal_toc_pdf(spec, tot, toc_pdf, top_right_tag="CH 01 • MIMP")
    doc.close()
    return splice_portal_and_bookmarks(fp, toc_pdf, bookmarks)


def upgrade_dl() -> dict:
    fp = preprocess_dl()
    doc = pymupdf.open(fp)
    tot = len(doc)

    y_12 = find_y(doc, 2, "1.2 Logic Levels")
    y_22 = find_y(doc, 3, "2.2 Signed Representations")
    y_32 = find_y(doc, 4, "3.2 Error Detection")
    y_42 = find_y(doc, 5, "4.2 Universal Gate")
    y_62 = find_y(doc, 7, "6.2 Karnaugh Maps")
    y_72 = find_y(doc, 8, "7.2 MUX, DEMUX")
    y_92 = find_y(doc, 10, "9.2 Shift Registers")
    y_112 = find_y(doc, 12, "11.2 Programmable Logic")
    y_122 = find_y(doc, 13, "12.2 Logic Families")
    y_ref = find_y(doc, 18, "Verified Reference Sources")

    left = [
        TocModule("01. Foundations, Number Systems & Codes", "6 Parts", [
            TocLink("01. Intro to Digital Logic, Analog/Digital & Logic Levels", 2, 0.0),
            TocLink("1.2 Logic Levels, Positive & Negative Logic", 2, y_12, is_subtopic=True),
            TocLink("02. Number Systems, 1's/2's Complement & IEEE 754", 3, 0.0),
            TocLink("2.2 Signed Representations, Overflow & IEEE 754", 3, y_22, is_subtopic=True),
            TocLink("03. Binary Codes (BCD/Gray/ASCII) & Error Correction", 4, 0.0),
            TocLink("3.2 Parity, Hamming Code, Checksum & CRC", 4, y_32, is_subtopic=True),
        ]),
        TocModule("02. Gates, Boolean Algebra & K-Maps", "5 Parts", [
            TocLink("04. Logic Gates, Truth Tables & Universal NAND/NOR", 5, 0.0),
            TocLink("4.2 Universal Gate Constructions & Minimum Gate Counts", 5, y_42, is_subtopic=True),
            TocLink("05. Boolean Algebra Laws, De Morgan & Duality", 6, 0.0),
            TocLink("06. Canonical SOP/POS, K-Maps (2–5 Var) & Quine-McCluskey", 7, 0.0),
            TocLink("6.2 Karnaugh Maps, PI / EPI & Quine-McCluskey", 7, y_62, is_subtopic=True),
        ]),
        TocModule("03. Combinational & Sequential Logic", "6 Parts", [
            TocLink("07. Adders, Subtractors, CLA, MUX, Encoders & Comparators", 8, 0.0),
            TocLink("7.2 MUX/DEMUX, Encoders, Decoders & Code Converters", 8, y_72, is_subtopic=True),
            TocLink("08. Latches, Flip-Flops (SR/JK/D/T), Race-Around & Timing", 9, 0.0),
            TocLink("09. Asynchronous/Synchronous Counters & Shift Registers", 10, 0.0),
            TocLink("9.2 Shift Registers: SISO, SIPO, PISO, PIPO & Universal", 10, y_92, is_subtopic=True),
            TocLink("10. Finite State Machines (Moore/Mealy) & Sequence Detectors", 11, 0.0),
        ]),
    ]
    right = [
        TocModule("04. Memory, PLDs, Converters & Logic Families", "4 Parts", [
            TocLink("11. Semiconductor Memory (RAM/ROM), Expansion & PLDs", 12, 0.0),
            TocLink("11.2 PROM vs PAL vs PLA, CPLD & FPGA", 12, y_112, is_subtopic=True),
            TocLink("12. A/D & D/A Converters, Sampling & Logic Families", 13, 0.0),
            TocLink("12.2 TTL, ECL, CMOS, Noise Margin, Fan-Out & Tri-State", 13, y_122, is_subtopic=True),
        ]),
        TocModule("05. Formulas, 45 Numericals & PYQs", "4 Parts", [
            TocLink("13. Complete Digital Logic Formula Sheet & Short Tricks", 14, 0.0),
            TocLink("14. 45 Step-by-Step Solved Digital Logic Numericals", 15, 0.0),
            TocLink("15. Verified Digital Logic PYQs (BPSC TRE/GATE/NET)", 18, 0.0),
            TocLink("Verified Reference Sources & Study Links", 18, y_ref, is_subtopic=True),
        ]),
        TocModule("06. Topic-Wise MCQ Bank (100 Solved)", "4 Parts", [
            TocLink("16. Bank 1/4: Signals, Number Systems, Codes & Error Control", 19, 0.0),
            TocLink("17. Bank 2/4: Logic Gates, Boolean Laws & K-Maps (25)", 21, 0.0),
            TocLink("18. Bank 3/4: Combinational, Flip-Flops & Counters (25)", 23, 0.0),
            TocLink("19. Bank 4/4: FSMs, Memory/PLDs, ADC/DAC & Families (25)", 25, 0.0),
        ]),
        TocModule("07. Full-Length Mock Tests (50 Qs)", "2 Parts", [
            TocLink("20. Digital Logic Mock Test 01 — BPSC TRE Exam Level (25 Qs)", 27, 0.0),
            TocLink("21. Digital Logic Mock Test 02 — BPSC TRE Exam Level (25 Qs)", 29, 0.0),
        ]),
    ]

    bookmarks = [
        [1, "Table of Contents & Syllabus Portal", 1],
        [1, "01. Foundations, Number Systems & Binary Codes (01–03)", 2],
        [2, "01. Introduction to Digital Logic, Signals & Logic Levels", 2],
        [3, "1.1 Analog vs Digital Signals & Systems", 2],
        [3, "1.2 Logic Levels, Positive & Negative Logic", 2],
        [2, "02. Number Systems, 1's/2's Complement & IEEE 754", 3],
        [3, "2.1 Decimal, Binary, Octal & Hexadecimal Systems", 3],
        [3, "2.2 Signed Representations, Overflow & IEEE 754", 3],
        [2, "03. Binary Codes, Character Encodings & Error Correction", 4],
        [3, "3.1 Weighted vs Non-Weighted Codes (BCD, Excess-3, Gray)", 4],
        [3, "3.2 Error Detection & Correction: Parity, Hamming & CRC", 4],
        [1, "02. Logic Gates, Boolean Algebra & K-Maps (04–06)", 5],
        [2, "04. Logic Gates, Truth Tables & Universal Gate Circuits", 5],
        [3, "4.1 All 8 Logic Gates & ANSI Symbols", 5],
        [3, "4.2 Universal Gate Constructions (NAND / NOR)", 5],
        [2, "05. Boolean Algebra Laws, De Morgan's Theorems & Duality", 6],
        [2, "06. Canonical Forms, Karnaugh Maps (2–5 Var) & QMC", 7],
        [3, "6.1 Minterms, Maxterms & Canonical SOP / POS", 7],
        [3, "6.2 Karnaugh Maps (2–5 Var), PI / EPI & Quine-McCluskey", 7],
        [1, "03. Combinational Circuits, Flip-Flops, Counters & FSMs (07–10)", 8],
        [2, "07. Adders, Subtractors, CLA, MUX, Encoders & Comparators", 8],
        [3, "7.1 Arithmetic Circuits: HA/FA, HS/FS, CLA & BCD Adder", 8],
        [3, "7.2 MUX, DEMUX, Encoders, Decoders & Code Converters", 8],
        [2, "08. Latches, Flip-Flops, Race-Around Condition & Timing", 9],
        [2, "09. Asynchronous/Synchronous Counters & Shift Registers", 10],
        [3, "9.1 Counters (Ripple, Sync, Mod-N, Ring & Johnson)", 10],
        [3, "9.2 Shift Registers (SISO, SIPO, PISO, PIPO & Universal)", 10],
        [2, "10. Finite State Machines (Moore vs Mealy) & Sequence Detectors", 11],
        [1, "04. Memory, Programmable Logic, ADC/DAC & Families (11–12)", 12],
        [2, "11. Semiconductor Memory, Expansion & Programmable Logic (PLDs)", 12],
        [3, "11.1 RAM (SRAM vs DRAM), ROM Variants & Expansion", 12],
        [3, "11.2 Programmable Logic Devices (PROM, PAL, PLA, CPLD, FPGA)", 12],
        [2, "12. A/D & D/A Converters, Sampling & Logic Families", 13],
        [3, "12.1 DAC (Weighted / R-2R) & ADC (Flash / SAR / Counter)", 13],
        [3, "12.2 Logic Families (TTL, ECL, CMOS), Noise Margin & Fan-Out", 13],
        [1, "05. Formula Sheet, 45 Numericals & Verified PYQs (13–15)", 14],
        [2, "13. Complete Digital Logic Formula Sheet & Short Tricks", 14],
        [2, "14. 45 Step-by-Step Solved Digital Logic Numericals", 15],
        [2, "15. Verified Digital Logic PYQs & Authoritative Reference Index", 18],
        [1, "06. Topic-Wise MCQ Bank (100 Solved MCQs)", 19],
        [2, "16. Bank 1/4: Signals, Number Systems, Codes & Error Control", 19],
        [2, "17. Bank 2/4: Logic Gates, Boolean Laws & K-Maps (25)", 21],
        [2, "18. Bank 3/4: Combinational, Flip-Flops & Counters (25)", 23],
        [2, "19. Bank 4/4: FSMs, Memory/PLDs, ADC/DAC & Families (25)", 25],
        [1, "07. Full-Length Digital Logic Mock Tests (50 Qs)", 27],
        [2, "20. Digital Logic Mock Test 01 — BPSC TRE Exam Level (25 Qs)", 27],
        [2, "21. Digital Logic Mock Test 02 — BPSC TRE Exam Level (25 Qs)", 29],
    ]

    spec = TocSpec(
        subject_tag="DL",
        priority_label="SUBJECT PRIORITY #7 • DIGITAL LOGIC",
        doc_title="Digital Logic — Complete Study Material",
        subtitle="Table of Contents & Self-Study Portal: All 12 Syllabus Modules, Formulas, 45 Numericals, PYQs & MCQs",
        summary_title="Consolidated BPSC TRE 4.0 Digital Logic Resource (21 Sections • 29 Content Pages):",
        summary_body="Covers Number Systems & IEEE 754, Codes & Hamming/CRC, Gates, Boolean Laws & K-Maps, Adders/MUX, Flip-Flops, Counters, Moore/Mealy FSMs, Memory/PLDs, ADC/DAC, 45 Numericals & 150 MCQs.",
        footer_subject="Digital Logic",
        left_modules=left,
        right_modules=right,
        compact=False,
    )
    toc_pdf = os.path.join(TEMP_DIR, "_portal_dl.pdf")
    build_portal_toc_pdf(spec, tot, toc_pdf, top_right_tag="CH 01 • MIMP")
    doc.close()
    return splice_portal_and_bookmarks(fp, toc_pdf, bookmarks)


def add_bookmarks_to_remaining_subjects() -> list[tuple[str, int]]:
    """Ensure Priorities 8..17 `*_Notes.pdf` files (2p each) also have clean Level 1/2 PDF Bookmarks."""
    rest = [
        ("8.Computer_Organization_and_Architecture", "COA_Notes.pdf", "Computer Organization & Architecture"),
        ("9.Software_Engineering", "SE_Notes.pdf", "Software Engineering"),
        ("10.Data_Handling_using_Pandas", "Pandas_Notes.pdf", "Data Handling using Pandas"),
        ("11.Theory_of_Computation", "TOC_Notes.pdf", "Theory of Computation"),
        ("12.Society_Law_and_Ethics", "Ethics_Notes.pdf", "Society, Law & Ethics"),
        ("13.Web_Technologies", "Web_Notes.pdf", "Web Technologies"),
        ("14.IoT_and_Emerging_Trends", "IoT_Notes.pdf", "IoT & Emerging Trends"),
        ("15.Artificial_Intelligence", "AI_Notes.pdf", "Artificial Intelligence"),
        ("16.E_Commerce", "ECom_Notes.pdf", "E-Commerce"),
        ("17.Multimedia", "Multimedia_Notes.pdf", "Multimedia"),
    ]
    res = []
    for folder, fname, label in rest:
        fp = os.path.join(BPSC_ROOT, folder, fname)
        if not os.path.exists(fp):
            continue
        doc = pymupdf.open(fp)
        toc = [
            [1, f"{label} — Exam Weightage & Analysis", 1],
            [2, "01. BPSC TRE 1.0–3.0 PYQ Trend & Expected TRE 4.0 Marks", 1],
        ]
        if len(doc) >= 2:
            toc.append([2, "02. Core Exam Topics, Key Concepts & Preparation Strategy", 2])
        doc.set_toc(toc)
        tmp = fp + ".bm_tmp.pdf"
        doc.save(tmp, garbage=4, deflate=True)
        doc.close()
        os.replace(tmp, fp)
        res.append((fname, len(toc)))
    return res


def main() -> None:
    os.makedirs(TEMP_DIR, exist_ok=True)
    for name, fn in [
        ("DBMS_Notes.pdf", upgrade_dbms),
        ("SQL_Notes.pdf", upgrade_sql),
        ("CN_Notes.pdf", upgrade_cn),
        ("OS_Notes.pdf", upgrade_os),
        ("DL_Notes.pdf", upgrade_dl),
    ]:
        st = fn()
        print(f"OK {name:16s} | pages={st['pages']:2d} | p1_links={st['p1_links']:2d} | converted={st['converted']:2d} | toc_bookmarks={st['toc']:2d}")

    small = add_bookmarks_to_remaining_subjects()
    print(f"OK 8..17 Bookmarks added: {len(small)} files ({small})")


if __name__ == "__main__":
    main()
