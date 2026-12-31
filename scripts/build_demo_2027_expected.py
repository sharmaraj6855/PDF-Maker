"""
Build & Audit: f:/PDF Maker/DEMO/MP_Board_Class12_2027_Most_Expected_Questions.pdf
"""
from __future__ import annotations

import os
import sys

import pymupdf

ROOT = r"f:\PDF Maker"
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

from mpbse_pyq_engine import DEMO_DIR, assemble_2027_expected_pdf
from mpbse_2027_expected_data import get_2027_subjects

OUT_2027 = os.path.join(DEMO_DIR, "MP_Board_Class12_2027_Most_Expected_Questions.pdf")
VERIFY_DIR = os.path.join(ROOT, "temp", "verify_2027_demo")


def audit_2027_pdf(path: str = OUT_2027) -> int:
    doc = pymupdf.open(path)
    pages = len(doc)
    toc = doc.get_toc()
    p1_links = len(doc[0].get_links())
    p1_ok = "2027 MOST EXPECTED QUESTIONS" in doc[1].get_text() if pages > 1 else False

    bt = 0
    bad_fonts = set()
    sparse = []
    bad_ftr = []
    min_c = 10**9
    seq_ok = True
    phy_ans_pg = None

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

        if idx >= 1 and "2027 MOST EXPECTED QUESTIONS" in txt and "2027 ANSWERS & DETAILED EXPLANATIONS" in txt:
            seq_ok = False
        if phy_ans_pg is None and "CH 02. Physics" in txt and "2027 ANSWERS" in txt:
            phy_ans_pg = idx

    os.makedirs(VERIFY_DIR, exist_ok=True)
    doc[0].get_pixmap(dpi=140).save(os.path.join(VERIFY_DIR, "e27_p1_cover.png"))
    if pages > 1:
        doc[1].get_pixmap(dpi=140).save(os.path.join(VERIFY_DIR, "e27_math_q.png"))
    if phy_ans_pg is not None:
        doc[phy_ans_pg].get_pixmap(dpi=140).save(os.path.join(VERIFY_DIR, "e27_phy_ans.png"))

    doc.close()

    ok = (
        p1_ok
        and len(toc) >= 15
        and p1_links >= 11
        and bt == 0
        and len(bad_fonts) == 0
        and seq_ok
        and len(sparse) == 0
        and len(bad_ftr) == 0
    )
    print(
        f"[{'PASS' if ok else 'FAIL'}] {os.path.basename(path)} | pages={pages} | toc={len(toc)} "
        f"| p1_links={p1_links} | p1_ok={p1_ok} | seq={seq_ok} | minC={min_c} "
        f"| sparse={sparse} | bt={bt} | badFonts={sorted(bad_fonts)} | badFtr={bad_ftr}"
    )
    return 0 if ok else 1


def main() -> int:
    subjects = get_2027_subjects()
    res = assemble_2027_expected_pdf(subjects, OUT_2027)
    print("BUILT 2027 FORECAST PDF:", res)
    return audit_2027_pdf(OUT_2027)


if __name__ == "__main__":
    raise SystemExit(main())
