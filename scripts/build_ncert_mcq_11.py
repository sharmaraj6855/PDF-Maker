"""
Build: f:\\PDF Maker\\BPSC TRE 4.0\\NCERT\\NCERT11thMCQ.pdf
250 Chapter-Wise & Topic-Wise NCERT Class 11 Computer Science MCQs matching the
exact design & layout of BPSC_ALL_PYQs_With_Answers.pdf.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncert_pdf_engine import render_mcq_pdf
from ncert11_mcq_bank_a import QUESTIONS_11_A
from ncert11_mcq_bank_b import QUESTIONS_11_B

CHAPTERS_11 = [
    {"cid": 1, "title": "Computer System", "ncert_code": "NCERT XI Ch 1 (kecs101)", "topics_short": "CPU, Memory Units, Bus, Translators, OS, Logic Gates", "priority": "MIMP"},
    {"cid": 2, "title": "Encoding Schemes and Number System", "ncert_code": "NCERT XI Ch 2 (kecs102)", "topics_short": "ASCII, ISCII, Unicode, Bin/Oct/Dec/Hex Conversions", "priority": "MIMP"},
    {"cid": 3, "title": "Emerging Trends", "ncert_code": "NCERT XI Ch 3 (kecs103)", "topics_short": "AI, ML, NLP, AR/VR, Robotics, Big Data, IoT, Cloud, Blockchain", "priority": "MIMP"},
    {"cid": 4, "title": "Introduction to Problem Solving", "ncert_code": "NCERT XI Ch 4 (kecs104)", "topics_short": "4-Step Process, Algorithm, Flowchart Shapes, Pseudocode, Dry Run", "priority": "MIMP"},
    {"cid": 5, "title": "Getting Started with Python", "ncert_code": "NCERT XI Ch 5 (kecs105)", "topics_short": "Tokens, Mutable/Immutable, // vs /, **, Typecasting, Errors", "priority": "MIMP"},
    {"cid": 6, "title": "Flow of Control", "ncert_code": "NCERT XI Ch 6 (kecs106)", "topics_short": "if-elif-else, range(), for/while, Loop else, break/continue", "priority": "MIMP"},
    {"cid": 7, "title": "Functions", "ncert_code": "NCERT XI Ch 7 (kecs107)", "topics_short": "def, Args, Global/LEGB, math, random, statistics Modules", "priority": "MIMP"},
    {"cid": 8, "title": "Strings", "ncert_code": "NCERT XI Ch 8 (kecs108)", "topics_short": "Indexing, Slicing, Immutability, Table 8.1 Built-in Methods", "priority": "MIMP"},
    {"cid": 9, "title": "Lists", "ncert_code": "NCERT XI Ch 9 (kecs109)", "topics_short": "Mutability, Aliasing vs Copy, append/extend/pop/sort Methods", "priority": "MIMP"},
    {"cid": 10, "title": "Tuples and Dictionaries", "ncert_code": "NCERT XI Ch 10 (kecs110)", "topics_short": "1-Elem Tuple, Packing, Dict Keys, get/items/update/pop", "priority": "MIMP"},
    {"cid": 11, "title": "Societal Impact", "ncert_code": "NCERT XI Ch 11 (kecs111)", "topics_short": "Digital Footprint, IPR, GPL/CC, Phishing, IT Act, E-Waste", "priority": "IMP"},
]


def main() -> None:
    all_q = QUESTIONS_11_A + QUESTIONS_11_B
    spec = {
        "pdf_filename": "NCERT11thMCQ.pdf",
        "class_short": "Class XI",
        "banner_top_left": "BPSC TRE 4.0 (PGT CS) & BSEB BIHAR BOARD  |  NCERT CLASS XI SOLVED MCQ BANK",
        "banner_pill": f"{len(all_q)} SOLVED MCQs • 11 OFFICIAL CHAPTERS",
        "title": "NCERT Class 11 Computer Science — Chapter-Wise Solved MCQs",
        "subtitle": "Questions & Four Options First, Followed by Verified Answer Key & Easy Explanations • BPSC_ALL_PYQs_With_Answers.pdf Format",
        "header_label": f"BPSC TRE 4.0  |  NCERT Class 11 Computer Science MCQ Bank ({len(all_q)} Chapter-Wise Solved MCQs)",
        "footer_label": "BPSC TRE 4.0 & BSEB Computer Science  |  NCERT Class 11th MCQ Bank  |  Rajkumar Sharma",
        "toc_root_title": f"NCERT Class 11 CS MCQ Bank ({len(all_q)} Qs)",
        "chapters": CHAPTERS_11,
        "questions": all_q,
    }
    out_p, pages, toc_n = render_mcq_pdf(spec)
    print(f"BUILT: {out_p} | qs={len(all_q)} | pages={pages} | toc={toc_n}")


if __name__ == "__main__":
    main()
