"""
Build: f:\\PDF Maker\\BPSC TRE 4.0\\SCERT\\SCERT11thMCQ.pdf
240 Chapter-Wise & Topic-Wise SCERT Bihar (BSEB) Class 11 CS MCQs matching
the exact layout of BPSC_ALL_PYQs_With_Answers.pdf.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncert_pdf_engine import ROOT, render_mcq_pdf
from scert11_mcq_bank_a import QUESTIONS_S11_A
from scert11_mcq_bank_b import QUESTIONS_S11_B

SCERT_DIR = os.path.join(ROOT, "BPSC TRE 4.0", "SCERT")

CHAPTERS_S11 = [
    {"cid": 1, "title": "Evolution & Functional Components of Computers", "ncert_code": "SCERT XI Unit 1", "topics_short": "Generations, CPU (ALU/CU/Reg), Memory Hierarchy, I/O Devices", "priority": "MIMP"},
    {"cid": 2, "title": "Booting, Operating Systems & Software Concepts", "ncert_code": "SCERT XI Unit 1", "topics_short": "Cold/Warm Boot, POST, OS Roles, Compiler/Interpreter/Linker", "priority": "MIMP"},
    {"cid": 3, "title": "Problem Solving, Algorithms, Flowcharts & Errors", "ncert_code": "SCERT XI Unit 2", "topics_short": "Algorithms, Flowchart Symbols, Pseudocode, Error Types", "priority": "MIMP"},
    {"cid": 4, "title": "Introduction to Object-Oriented Programming (OOP)", "ncert_code": "SCERT XI Unit 2", "topics_short": "Procedural vs OOP, Class/Object, Encapsulation, Inheritance, Poly", "priority": "MIMP"},
    {"cid": 5, "title": "Getting Started with C++: Tokens, Types & I/O", "ncert_code": "SCERT XI Unit 3", "topics_short": "Tokens, Identifiers, Types, cin/cout, const, Scope ::", "priority": "MIMP"},
    {"cid": 6, "title": "Operators, Expressions & Type Conversion in C++", "ncert_code": "SCERT XI Unit 3", "topics_short": "++/--, Int Division, ?: Ternary, Bitwise, Casting", "priority": "MIMP"},
    {"cid": 7, "title": "Flow of Control: Selection, Loops & Jump Statements", "ncert_code": "SCERT XI Unit 3", "topics_short": "switch-case, for/while vs do-while, break/continue/goto", "priority": "MIMP"},
    {"cid": 8, "title": "Functions, Recursion & Reference Passing in C++", "ncert_code": "SCERT XI Unit 3", "topics_short": "Prototypes, Call by Value/Ref &, Default Args, static, cmath", "priority": "MIMP"},
    {"cid": 9, "title": "Arrays (1D & 2D) and C-Style Strings in C++", "ncert_code": "SCERT XI Unit 3", "topics_short": "0-Based Indexing, Row-Major 2D, '\\0', strlen/strcpy/strcmp", "priority": "MIMP"},
    {"cid": 10, "title": "Number Systems, Complements, Encoding & Logic Gates", "ncert_code": "SCERT XI Unit 4", "topics_short": "Conversions, 1's/2's Comp, ASCII/Unicode, Universal Gates", "priority": "MIMP"},
]


def main() -> None:
    all_q = QUESTIONS_S11_A + QUESTIONS_S11_B
    spec = {
        "out_dir": SCERT_DIR,
        "book_series": "SCERT BSEB",
        "pdf_filename": "SCERT11thMCQ.pdf",
        "class_short": "Class XI",
        "banner_top_left": "BPSC TRE 4.0 (PGT CS) & BSEB BIHAR BOARD  |  SCERT CLASS XI SOLVED MCQ BANK",
        "banner_pill": f"{len(all_q)} SOLVED MCQs • 10 SCERT CHAPTERS (UNITS 1–4)",
        "title": "SCERT Bihar Class 11 Computer Science — Chapter-Wise Solved MCQs",
        "subtitle": "Questions & Options First, Followed by Answer Key & Easy Explanations • BPSC_ALL_PYQs_With_Answers.pdf Format",
        "header_label": f"BPSC TRE 4.0  |  BSEB SCERT Class 11 CS MCQ Bank ({len(all_q)} Chapter-Wise Solved MCQs)",
        "footer_label": "BPSC TRE 4.0 & BSEB Computer Science  |  SCERT Class 11th MCQ Bank  |  Rajkumar Sharma",
        "toc_root_title": f"SCERT Class 11 CS MCQ Bank ({len(all_q)} Qs)",
        "chapters": CHAPTERS_S11,
        "questions": all_q,
    }
    out_p, pages, toc_n = render_mcq_pdf(spec)
    print(f"BUILT: {out_p} | qs={len(all_q)} | pages={pages} | toc={toc_n}")


if __name__ == "__main__":
    main()
