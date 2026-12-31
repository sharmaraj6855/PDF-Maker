"""Build script for BPSC TRE 4.0 -> Test -> Part III -> Topic_Wise -> 1.Prog_and_OOP (10 Question + 10 Answer PDFs)."""
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from test_series_engine import render_all_tests
from prog_test_bank_easy import E_TEST1, E_TEST2, E_TEST3
from prog_test_bank_mod import M_TEST1, M_TEST2, M_TEST3, M_TEST4
from prog_test_bank_tough import T_TEST1, T_TEST2, T_TEST3

BASE_DIR = r"f:\PDF Maker\BPSC TRE 4.0\Test\Part III\Topic_Wise\1.Prog_and_OOP"
Q_DIR = os.path.join(BASE_DIR, "Question")
A_DIR = os.path.join(BASE_DIR, "Answer")

SECTIONS = [
    (1, "Programming Fundamentals & Problem Solving", "MIMP"),
    (2, "C Programming, Pointers & File I/O", "MIMP"),
    (3, "C++ & Object-Oriented Programming", "MIMP"),
    (4, "Java Core, OOP & Exception Handling", "IMP"),
    (5, "Python Fundamentals, Collections & OOP", "MIMP"),
]

TEST_SPECS = [
    {
        "test_code": "E_Test1",
        "tier": "Easy",
        "subtitle": "Foundations, Translators, Core C/C++/Java/Python Syntax & Basic OOP",
        "sections": SECTIONS,
        "questions": E_TEST1,
    },
    {
        "test_code": "E_Test2",
        "tier": "Easy",
        "subtitle": "Control Flow, Arrays, Strings, Constructors, Python Sequences & Core Rules",
        "sections": SECTIONS,
        "questions": E_TEST2,
    },
    {
        "test_code": "E_Test3",
        "tier": "Easy",
        "subtitle": "Storage Classes, File Modes, Inheritance Pillars, Loops & Built-in Methods",
        "sections": SECTIONS,
        "questions": E_TEST3,
    },
    {
        "test_code": "M_Test1",
        "tier": "Moderate",
        "subtitle": "Recursion Tracing, Pointer Arithmetic, Virtual Dispatch, String Pool & LEGB",
        "sections": SECTIONS,
        "questions": M_TEST1,
    },
    {
        "test_code": "M_Test2",
        "tier": "Moderate",
        "subtitle": "Bitwise Logic, Dangling Pointers, Virtual Destructors, Autoboxing & Closures",
        "sections": SECTIONS,
        "questions": M_TEST2,
    },
    {
        "test_code": "M_Test3",
        "tier": "Moderate",
        "subtitle": "Name Hiding, Stack Unwinding, Shallow vs Deep Copy & Constructor Chaining",
        "sections": SECTIONS,
        "questions": M_TEST3,
    },
    {
        "test_code": "M_Test4",
        "tier": "Moderate",
        "subtitle": "Operator Precedence, Array Decay, Smart Pointers, C3 MRO & Generator Streams",
        "sections": SECTIONS,
        "questions": M_TEST4,
    },
    {
        "test_code": "H_Test1",
        "tier": "Hard",
        "subtitle": "Sequence Points, Struct Alignment, Vtable Overhead, Virtual Bases & Internals",
        "sections": SECTIONS,
        "questions": T_TEST1,
    },
    {
        "test_code": "H_Test2",
        "tier": "Hard",
        "subtitle": "Pointer Math Traps, Macro Side Effects, Type Erasure, MRO Errors & Binding",
        "sections": SECTIONS,
        "questions": T_TEST2,
    },
    {
        "test_code": "H_Test3",
        "tier": "Hard",
        "subtitle": "Complex Declarations, Initialization Order, RVO, Covariance & Python Internals",
        "sections": SECTIONS,
        "questions": T_TEST3,
    },
]


if __name__ == "__main__":
    print(f"Validating and building 10 tests (400 MCQs) into:\n  Q: {Q_DIR}\n  A: {A_DIR}")
    for ts in TEST_SPECS:
        qs = ts["questions"]
        sec_counts = {s: sum(1 for q in qs if q["sec"] == s) for s in range(1, 6)}
        diff_counts = {d: sum(1 for q in qs if q["diff"] == d) for d in ("Easy", "Moderate", "Hard")}
        print(f"  {ts['test_code']:<8} | total={len(qs)} | secs={sec_counts} | diff={diff_counts}")
    results = render_all_tests(TEST_SPECS, Q_DIR, A_DIR, max_workers=3)
    print("\nBuild complete:")
    for r in results:
        print(
            f"  {r['code']:<8} -> "
            f"Q={r['code']}.pdf ({r['q'][0]}p, {r['q'][1]} links) | "
            f"A=A_{r['code']}.pdf ({r['a'][0]}p, {r['a'][1]} links)"
        )
