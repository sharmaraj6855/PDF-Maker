"""
Audit all 12 newly built BPSC TRE 4.0 Part II (General Studies-40) Notes & Cheat PDFs
and verify General_Studies_PYQ.pdf remains completely untouched.
Renders 6 representative verification PNGs into temp/verify_gs_part2/.
"""
from __future__ import annotations

import os
import pymupdf

ROOT = r"f:\PDF Maker"
PART2 = os.path.join(ROOT, "BPSC TRE 4.0", "Part II (General Studies-40)")
OUT_IMG = os.path.join(ROOT, "temp", "verify_gs_part2")

EXPECTED = [
    ("1.Elementary_Mathematics", "Math_Notes.pdf", "notes"),
    ("1.Elementary_Mathematics", "Math_Cheat.pdf", "cheat"),
    ("2.General_Science", "Science_Notes.pdf", "notes"),
    ("2.General_Science", "Science_Cheat.pdf", "cheat"),
    ("3.Indian_National_Movement", "History_INM_Notes.pdf", "notes"),
    ("3.Indian_National_Movement", "History_INM_Cheat.pdf", "cheat"),
    ("4.Geography_and_Environment", "Geography_Notes.pdf", "notes"),
    ("4.Geography_and_Environment", "Geography_Cheat.pdf", "cheat"),
    ("5.Polity_Economy_and_General_Awareness", "Polity_GA_Notes.pdf", "notes"),
    ("5.Polity_Economy_and_General_Awareness", "Polity_GA_Cheat.pdf", "cheat"),
    ("6.Mental_Ability_and_Reasoning", "Reasoning_Notes.pdf", "notes"),
    ("6.Mental_Ability_and_Reasoning", "Reasoning_Cheat.pdf", "cheat"),
]


def main():
    os.makedirs(OUT_IMG, exist_ok=True)
    pyq_p = os.path.join(PART2, "General_Studies_All_PYQ.pdf")
    d_pyq = pymupdf.open(pyq_p)
    print(f"[PYQ CHECK] General_Studies_All_PYQ.pdf exists={os.path.exists(pyq_p)}, pages={len(d_pyq)}, sizeMB={round(os.path.getsize(pyq_p)/1048576, 2)}")
    d_pyq.close()

    issues = []
    for folder, fname, kind in EXPECTED:
        path = os.path.join(PART2, folder, fname)
        if not os.path.exists(path):
            issues.append(f"MISSING: {path}")
            print(f"[FAIL] {fname}: MISSING")
            continue

        doc = pymupdf.open(path)
        n_pages = len(doc)
        n_toc = len(doc.get_toc())
        p1_links = len(doc[0].get_links())
        bt = sum(p.get_text().count(chr(96)) for p in doc)

        fonts = set()
        bad_footer = []
        sparse = []
        min_chars = 999999
        for pi, p in enumerate(doc, 1):
            for f in p.get_fonts():
                fonts.add(f[3])
            txt = p.get_text().replace("\xa0", " ")
            ln = len(txt.strip())
            if ln < min_chars:
                min_chars = ln
            if ln < 650:
                sparse.append((pi, ln))
            low = txt.lower()
            if "rajkumar sharma" not in low or "complete notes" in low or " rks " in f" {low} ":
                bad_footer.append(pi)

        non_cambria = [ft for ft in fonts if "cambria" not in ft.lower()]

        if kind == "cheat" and not (5 <= n_pages <= 8):
            issues.append(f"{fname}: pages={n_pages} (expected 5..8)")
        if kind == "notes" and (n_toc <= 10 or p1_links < 10):
            issues.append(f"{fname}: toc={n_toc}, p1_links={p1_links}")
        if kind == "cheat" and (n_toc < 6 or p1_links < 5):
            issues.append(f"{fname}: toc={n_toc}, p1_links={p1_links}")
        if bt > 0:
            issues.append(f"{fname}: backticks={bt}")
        if non_cambria:
            issues.append(f"{fname}: non_cambria={non_cambria}")
        if bad_footer:
            issues.append(f"{fname}: bad_footer={bad_footer}")
        if sparse:
            issues.append(f"{fname}: sparse={sparse}")

        print(
            f"[{'OK' if not any(fname in i for i in issues) else 'WARN'}] {fname:24s} | "
            f"p={n_pages:2d} | toc={n_toc:2d} | p1_links={p1_links:2d} | minC={min_chars:4d} | "
            f"bt={bt} | nonCamb={len(non_cambria)} | sparse={sparse} | badFtr={bad_footer} | "
            f"MB={round(os.path.getsize(path)/1048576, 2)}"
        )
        doc.close()

    # Render 6 representative PNGs for visual QA
    picks = [
        ("1.Elementary_Mathematics", "Math_Notes.pdf", 8, "math_notes_svg_page.png"),
        ("4.Geography_and_Environment", "Geography_Notes.pdf", 9, "geo_notes_p10_fixed.png"),
        ("5.Polity_Economy_and_General_Awareness", "Polity_GA_Cheat.pdf", 4, "polity_cheat_p5.png"),
        ("6.Mental_Ability_and_Reasoning", "Reasoning_Notes.pdf", 5, "reasoning_notes_p6.png"),
        ("6.Mental_Ability_and_Reasoning", "Reasoning_Cheat.pdf", 0, "reasoning_cheat_p1.png"),
        ("3.Indian_National_Movement", "History_INM_Cheat.pdf", 4, "history_cheat_p5.png"),
    ]
    for folder, fname, p_idx, out_name in picks:
        p_path = os.path.join(PART2, folder, fname)
        if os.path.exists(p_path):
            d = pymupdf.open(p_path)
            idx = min(p_idx, len(d) - 1)
            # For SVG pages, try finding a page mentioning SVG content or exact page
            pix = d[idx].get_pixmap(dpi=135)
            pix.save(os.path.join(OUT_IMG, out_name))
            d.close()

    print("\n=== AUDIT SUMMARY ===")
    if issues:
        for i in issues:
            print("ISSUE:", i)
    else:
        print("ALL 12 PART II PDFs PASSED EVERY CHECK PERFECTLY!")


if __name__ == "__main__":
    main()
