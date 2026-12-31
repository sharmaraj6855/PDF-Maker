"""
Build & Audit All 6 MP Board Class 12 PYQ PDFs inside f:/PDF Maker/DEMO/:
  - 5 Standalone Subject-Wise PDFs:
      * MP_Board_Class12_Mathematics_PYQs.pdf
      * MP_Board_Class12_Physics_PYQs.pdf
      * MP_Board_Class12_Chemistry_PYQs.pdf
      * MP_Board_Class12_Hindi_PYQs.pdf
      * MP_Board_Class12_English_PYQs.pdf
  - 1 Combined 5-Subject PDF:
      * MP_Board_Class12_ALL_PYQs_With_Answers.pdf
"""
from __future__ import annotations

import os
import sys

import pymupdf

ROOT = r"f:\PDF Maker"
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

from mpbse_pyq_engine import (
    DEMO_DIR,
    OUT_PDF,
    assemble_master_pdf,
    assemble_single_subject_pdf,
)
from mpbse_data_math import get_math_subject
from mpbse_data_physics import get_physics_subject
from mpbse_data_chemistry import get_chemistry_subject
from mpbse_data_hindi import get_hindi_subject
from mpbse_data_english import get_english_subject

VERIFY_DIR = os.path.join(ROOT, "temp", "verify_demo_mpboard")


def audit_pdf(path: str, expected_ch: int | None, all_subjects: list[dict]) -> int:
    doc = pymupdf.open(path)
    pages = len(doc)
    toc = doc.get_toc()
    p1_links = len(doc[0].get_links())
    p1_ok = "QUESTION PAPER" in doc[1].get_text() if pages > 1 else False

    bt = 0
    bad_fonts = set()
    sparse = []
    bad_ftr = []
    min_c = 10**9
    seq_ok = True
    isolation_ok = True

    other_chs = [f"CH {s['id']:02d}." for s in all_subjects if expected_ch is not None and s["id"] != expected_ch]

    for idx, pg in enumerate(doc):
        txt = pg.get_text()
        nchars = len(txt.strip())
        if nchars < min_c:
            min_c = nchars
        if nchars < 400:
            sparse.append((idx + 1, nchars))
        bt += txt.count("`")

        for f in pg.get_fonts():
            fn = f[3]
            if fn and not ("Cambria" in fn or "Nirmala" in fn):
                bad_fonts.add(fn)

        norm = txt.lower().replace("\xa0", " ")
        if "rajkumar sharma" not in norm:
            bad_ftr.append(idx + 1)

        if idx >= 1 and "QUESTION PAPER" in txt and "VERIFIED ANSWERS" in txt:
            seq_ok = False

        if expected_ch is not None:
            for och in other_chs:
                if och in txt:
                    isolation_ok = False

    os.makedirs(VERIFY_DIR, exist_ok=True)
    if expected_ch == 1:
        doc[0].get_pixmap(dpi=140).save(os.path.join(VERIFY_DIR, "sub_math_p1.png"))
    elif expected_ch == 2:
        doc[0].get_pixmap(dpi=140).save(os.path.join(VERIFY_DIR, "sub_phy_p1.png"))
    elif expected_ch is None:
        doc[0].get_pixmap(dpi=140).save(os.path.join(VERIFY_DIR, "all_p1.png"))

    doc.close()

    min_toc = 9 if expected_ch is not None else 45
    min_links = 6 if expected_ch is not None else 35
    ok = (
        p1_ok
        and len(toc) >= min_toc
        and p1_links >= min_links
        and bt == 0
        and len(bad_fonts) == 0
        and seq_ok
        and isolation_ok
        and len(sparse) == 0
        and len(bad_ftr) == 0
    )
    print(
        f"[{'PASS' if ok else 'FAIL'}] {os.path.basename(path)} | pages={pages} | toc={len(toc)} "
        f"| p1_links={p1_links} | p1_ok={p1_ok} | iso={isolation_ok} | seq={seq_ok} "
        f"| minC={min_c} | sparse={sparse} | bt={bt} | badFonts={sorted(bad_fonts)} | badFtr={bad_ftr}"
    )
    return 0 if ok else 1


def main() -> int:
    subjects = [
        get_math_subject(),
        get_physics_subject(),
        get_chemistry_subject(),
        get_hindi_subject(),
        get_english_subject(),
    ]

    fails = 0
    # 1. Build 5 separate subject-wise PDFs inside DEMO/
    for sub in subjects:
        out_p = os.path.join(DEMO_DIR, f"MP_Board_Class12_{sub['short']}_PYQs.pdf")
        res = assemble_single_subject_pdf(sub, out_p)
        print("BUILT SUBJECT PDF:", res)
        fails += audit_pdf(out_p, expected_ch=sub["id"], all_subjects=subjects)

    # 2. Build 1 combined PDF containing all 5 subjects inside DEMO/
    res_all = assemble_master_pdf(subjects, OUT_PDF)
    print("BUILT COMBINED PDF:", res_all)
    fails += audit_pdf(OUT_PDF, expected_ch=None, all_subjects=subjects)

    print(f"\nTotal Audit Failures across 6 PDFs: {fails}")
    return fails


if __name__ == "__main__":
    raise SystemExit(main())
