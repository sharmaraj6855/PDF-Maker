"""
Build: f:\\PDF Maker\\BPSC TRE 4.0\\NCERT\\NCERT12thMCQ.pdf
260 Chapter-Wise & Topic-Wise NCERT Class 12 Computer Science MCQs matching the
exact design & layout of BPSC_ALL_PYQs_With_Answers.pdf.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncert_pdf_engine import render_mcq_pdf
from ncert12_mcq_bank_a import QUESTIONS_12_A
from ncert12_mcq_bank_b import QUESTIONS_12_B

CHAPTERS_12 = [
    {"cid": 1, "title": "Exception Handling in Python", "ncert_code": "NCERT XII Ch 1 (lecs101)", "topics_short": "Built-in Exceptions, raise/assert, try-except-else-finally", "priority": "MIMP"},
    {"cid": 2, "title": "File Handling in Python", "ncert_code": "NCERT XII Ch 2 (lecs102)", "topics_short": "Text/Binary, Modes, read/readlines, seek/tell, pickle & csv", "priority": "MIMP"},
    {"cid": 3, "title": "Stack", "ncert_code": "NCERT XII Ch 3 (lecs103)", "topics_short": "LIFO, Push/Pop/Peek, Underflow, Postfix/Prefix Evaluation", "priority": "MIMP"},
    {"cid": 4, "title": "Queue", "ncert_code": "NCERT XII Ch 4 (lecs104)", "topics_short": "FIFO, Front/Rear, Enqueue/Dequeue, Deque & Palindromes", "priority": "MIMP"},
    {"cid": 5, "title": "Sorting", "ncert_code": "NCERT XII Ch 5 (lecs105)", "topics_short": "Bubble, Selection, Insertion Sort Passes & Time Complexity", "priority": "MIMP"},
    {"cid": 6, "title": "Searching", "ncert_code": "NCERT XII Ch 6 (lecs106)", "topics_short": "Linear O(n), Binary O(log n), Hashing & Collisions", "priority": "MIMP"},
    {"cid": 7, "title": "Understanding Data", "ncert_code": "NCERT XII Ch 7 (lecs107)", "topics_short": "Structured/Unstructured, Mean/Median/Mode, Range & SD", "priority": "IMP"},
    {"cid": 8, "title": "Database Concepts", "ncert_code": "NCERT XII Ch 8 (lecs108)", "topics_short": "Schema/Instance, Degree/Cardinality, Candidate/PK/FK", "priority": "MIMP"},
    {"cid": 9, "title": "Structured Query Language (SQL)", "ncert_code": "NCERT XII Ch 9 (lecs109)", "topics_short": "DDL/DML, LIKE/NULL, Functions, GROUP BY/HAVING, Joins, Python-SQL", "priority": "MIMP"},
    {"cid": 10, "title": "Computer Networks", "ncert_code": "NCERT XII Ch 10 (lecs110)", "topics_short": "PAN/LAN/MAN/WAN, Switch/Router/Gateway, Topologies, MAC/IP/DNS", "priority": "MIMP"},
    {"cid": 11, "title": "Data Communication", "ncert_code": "NCERT XII Ch 11 (lecs111)", "topics_short": "Simplex/Duplex, Guided/Wireless Media, Switching, Protocols", "priority": "MIMP"},
    {"cid": 12, "title": "Security Aspects", "ncert_code": "NCERT XII Ch 12 (lecs112)", "topics_short": "Virus/Worm/Trojan/Ransomware, HTTPS, Firewall, Cookies, DDoS", "priority": "MIMP"},
    {"cid": 13, "title": "Project Based Learning & BSEB OOP Bridge", "ncert_code": "NCERT XII Ch 13 (lecs113) + BSEB", "topics_short": "SDLC Modular Design, Testing, OOP Pillars & Constructors", "priority": "IMP"},
]


def main() -> None:
    all_q = QUESTIONS_12_A + QUESTIONS_12_B
    spec = {
        "pdf_filename": "NCERT12thMCQ.pdf",
        "class_short": "Class XII",
        "banner_top_left": "BPSC TRE 4.0 (PGT CS) & BSEB BIHAR BOARD  |  NCERT CLASS XII SOLVED MCQ BANK",
        "banner_pill": f"{len(all_q)} SOLVED MCQs • 13 OFFICIAL CHAPTERS",
        "title": "NCERT Class 12 Computer Science — Chapter-Wise Solved MCQs",
        "subtitle": "Questions & Four Options First, Followed by Verified Answer Key & Easy Explanations • BPSC_ALL_PYQs_With_Answers.pdf Format",
        "header_label": f"BPSC TRE 4.0  |  NCERT Class 12 Computer Science MCQ Bank ({len(all_q)} Chapter-Wise Solved MCQs)",
        "footer_label": "BPSC TRE 4.0 & BSEB Computer Science  |  NCERT Class 12th MCQ Bank  |  Rajkumar Sharma",
        "toc_root_title": f"NCERT Class 12 CS MCQ Bank ({len(all_q)} Qs)",
        "chapters": CHAPTERS_12,
        "questions": all_q,
    }
    out_p, pages, toc_n = render_mcq_pdf(spec)
    print(f"BUILT: {out_p} | qs={len(all_q)} | pages={pages} | toc={toc_n}")


if __name__ == "__main__":
    main()
