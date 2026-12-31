# -*- coding: utf-8 -*-
"""Build SCERT12thMCQ.pdf (252 SCERT Bihar Class XII CS MCQs) matching BPSC_ALL_PYQs_With_Answers.pdf."""
from __future__ import annotations

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from ncert_pdf_engine import render_mcq_pdf
from scert12_mcq_bank_a import QUESTIONS_S12_A
from scert12_mcq_bank_b import QUESTIONS_S12_B

SCERT_DIR = os.path.join(ROOT, "BPSC TRE 4.0", "SCERT")

CHAPTERS_S12 = [
    {"cid": 1, "title": "C++ Review, typedef, #define & Structures (struct)", "ncert_code": "Unit 1 • Ch 1",
     "topics_short": "C++ revision, typedef, #define macros, enum, nested struct, pass by reference", "priority": "IMP"},
    {"cid": 2, "title": "OOP Concepts, Classes, static & friend Functions", "ncert_code": "Unit 1 • Ch 2",
     "topics_short": "Encapsulation, private/public, :: scope resolution, static members, friend functions", "priority": "MIMP"},
    {"cid": 3, "title": "Constructors, Destructors & Function Overloading", "ncert_code": "Unit 1 • Ch 3",
     "topics_short": "Default, parameterized, copy constructor (shallow vs deep), destructor ~, overloading", "priority": "MIMP"},
    {"cid": 4, "title": "Inheritance & Visibility Modes in C++", "ncert_code": "Unit 1 • Ch 4",
     "topics_short": "Single, multilevel, multiple, hierarchical, hybrid, public/protected/private, virtual base", "priority": "MIMP"},
    {"cid": 5, "title": "Pointers, Dynamic Memory (new/delete) & this Pointer", "ncert_code": "Unit 1 • Ch 5",
     "topics_short": "Pointer arithmetic, -> arrow operator, dynamic allocation new/delete, memory leak, this", "priority": "MIMP"},
    {"cid": 6, "title": "Data File Handling in C++ (<fstream>)", "ncert_code": "Unit 1 • Ch 6",
     "topics_short": "ifstream, ofstream, fstream, ios::app/binary, get/getline/read/write, seekg/tellg", "priority": "MIMP"},
    {"cid": 7, "title": "Arrays (Row/Col Major), Searching & Sorting", "ncert_code": "Unit 2 • Ch 7",
     "topics_short": "1D/2D address calculation, Linear & Binary search, Selection, Bubble, Insertion sort", "priority": "MIMP"},
    {"cid": 8, "title": "Stacks (LIFO, Array/Linked Stack & Postfix)", "ncert_code": "Unit 2 • Ch 8",
     "topics_short": "Push/Pop overflow/underflow, infix-to-postfix/prefix conversion, postfix evaluation", "priority": "MIMP"},
    {"cid": 9, "title": "Queues & Circular Queues in C++", "ncert_code": "Unit 2 • Ch 9",
     "topics_short": "FIFO, linear queue limits, circular queue modulo arithmetic, deque, priority queue, BFS", "priority": "MIMP"},
    {"cid": 10, "title": "Relational DB, Keys, Normalization (1NF-3NF) & SQL", "ncert_code": "Unit 3 • Ch 10",
     "topics_short": "Degree/cardinality, keys, 1NF/2NF/3NF/BCNF, DDL/DML, WHERE vs HAVING, NULL, aggregates", "priority": "MIMP"},
    {"cid": 11, "title": "Boolean Algebra, Duality, De Morgan & K-Maps", "ncert_code": "Unit 4 • Ch 11",
     "topics_short": "Boolean laws, duality principle, De Morgan, SOP/POS minterms/maxterms, K-Map groups", "priority": "MIMP"},
    {"cid": 12, "title": "Communication, Networks, Protocols & Security", "ncert_code": "Unit 5 • Ch 12",
     "topics_short": "Switching, fiber/IR media, topologies, Hub/Switch/Router/Gateway, TCP ports, IT Act 2000", "priority": "MIMP"},
]


def main() -> None:
    qs = QUESTIONS_S12_A + QUESTIONS_S12_B
    spec = {
        "out_dir": SCERT_DIR,
        "book_series": "SCERT BSEB",
        "pdf_filename": "SCERT12thMCQ.pdf",
        "class_short": "Class XII",
        "banner_top_left": "BPSC TRE 4.0 • COMPUTER SCIENCE • BSEB SCERT CLASS XII QUESTION BANK",
        "banner_pill": "252 MCQs • VERIFIED",
        "title": "SCERT Class 12 CS — Complete MCQ Bank",
        "subtitle": "252 Chapter-wise & Topic-wise MCQs (C++, OOP, DS, SQL, K-Maps & Networks) with Verified Answers & Explanations",
        "header_label": "SCERT Class XII • MCQ Bank",
        "footer_label": "BPSC TRE 4.0 • SCERT Class XII CS MCQ Bank | Rajkumar Sharma",
        "toc_root_title": "SCERT Class XII Computer Science MCQ Bank",
        "chapters": CHAPTERS_S12,
        "questions": qs,
    }
    out_path, pages, toc_n = render_mcq_pdf(spec)
    print(f"BUILT: {out_path} | qs={len(qs)} | pages={pages} | toc={toc_n}")


if __name__ == "__main__":
    main()
