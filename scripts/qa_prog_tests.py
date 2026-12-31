"""Comprehensive PyMuPDF & PNG visual QA audit for Revised 5-Option (A-E) BPSC TRE 4.0 PDFs."""
import os
import re
import pymupdf

BASE_DIR = r"f:\PDF Maker\BPSC TRE 4.0\Test\Part III\Topic_Wise\1.Prog_and_OOP"
Q_DIR = os.path.join(BASE_DIR, "Question")
A_DIR = os.path.join(BASE_DIR, "Answer")
OUT_PNG = r"f:\PDF Maker\temp\qa_prog_tests"
os.makedirs(OUT_PNG, exist_ok=True)

EXPECTED_CODES = [
    "E_Test1", "E_Test2", "E_Test3",
    "M_Test1", "M_Test2", "M_Test3", "M_Test4",
    "H_Test1", "H_Test2", "H_Test3",
]

q_files = sorted(os.listdir(Q_DIR))
a_files = sorted(os.listdir(A_DIR))
assert len(q_files) == 10 and len(a_files) == 10
for code in EXPECTED_CODES:
    assert f"{code}.pdf" in q_files
    assert f"A_{code}.pdf" in a_files

print("File inventory OK: 10 Question PDFs, 10 Answer PDFs.\n")


def audit_pdf(path: str, code: str, is_answer: bool) -> dict:
    doc = pymupdf.open(path)
    pages = len(doc)
    p1_links = [lk for lk in doc[0].get_links() if lk.get("kind") in (pymupdf.LINK_GOTO, pymupdf.LINK_NAMED)]
    toc = doc.get_toc()
    footer_ok = 0
    bad_ent = 0
    bad_bt = 0
    odd_fonts = set()
    full_text_parts = []
    for page in doc:
        txt = page.get_text("text").replace("\xa0", " ")
        full_text_parts.append(txt)
        if "Rajkumar Sharma" in txt:
            footer_ok += 1
        if re.search(r"&(?:lt|gt|amp|quot|nbsp);", txt):
            bad_ent += 1
        if "`" in txt:
            bad_bt += 1
        for f in page.get_fonts(full=True):
            if "Cambria" not in f[3]:
                odd_fonts.add(f[3])

    full_txt = "\n".join(full_text_parts)
    q_nums = {int(m) for m in re.findall(r"(?m)^Q(\d+)\.", full_txt)}
    missing_qs = [n for n in range(1, 41) if n not in q_nums]
    opt_e_cnt = len(re.findall(r"\(E\)\s+Question Not Attempted", full_txt))

    extra_err = []
    if opt_e_cnt < 40:
        extra_err.append(f"opt_e_cnt={opt_e_cnt}")

    if not is_answer:
        if any(bad in full_txt for bad in ("Syllabus", "Topic Distribution", "Clickable Navigation", "Correct Answer:")):
            extra_err.append("forbidden_section_or_leak")
        if re.search(r"\b(?:MIMP|IMP)\b", full_txt):
            extra_err.append("imp_mimp_in_question_paper")
        for req in ("BPSC TRE 4.0 (CS-80)", "Maximum Marks: 40", "Time Allowed: 40 Minutes", f"{code} — Programming & OOP Topic-Wise Test", "Instructions:"):
            if req not in full_txt:
                extra_err.append(f"missing:{req}")
        if not re.search(r"(?m)^Q1\.", doc[0].get_text("text")):
            extra_err.append("q1_not_on_page1")
    else:
        for req in ("Syllabus Coverage", "Topic Distribution", "Clickable Navigation", "Complete Quick Answer Key Table", "MIMP", "IMP"):
            if req not in full_txt:
                extra_err.append(f"missing:{req}")
        corr_cnt = full_txt.count("Correct Answer:")
        if corr_cnt != 40:
            extra_err.append(f"corr_cnt={corr_cnt}")

    return {
        "file": os.path.basename(path),
        "pages": pages,
        "p1_links": len(p1_links),
        "bookmarks": len(toc),
        "footers": footer_ok,
        "optE": opt_e_cnt,
        "bad_ent": bad_ent,
        "bad_bt": bad_bt,
        "odd_fonts": sorted(odd_fonts),
        "missing_qs": missing_qs,
        "extra_err": extra_err,
    }


issues = []
for code in EXPECTED_CODES:
    rq = audit_pdf(os.path.join(Q_DIR, f"{code}.pdf"), code, False)
    ra = audit_pdf(os.path.join(A_DIR, f"A_{code}.pdf"), code, True)
    for tag, res, is_ans in [("Q", rq, False), ("A", ra, True)]:
        print(
            f"[{tag}] {res['file']:<14} | {res['pages']:2d}p | "
            f"p1_links={res['p1_links']} | bm={res['bookmarks']} | "
            f"foot={res['footers']}/{res['pages']} | optE={res['optE']} | ent={res['bad_ent']} bt={res['bad_bt']} | "
            f"missQ={res['missing_qs']} | err={res['extra_err']} | odd={res['odd_fonts']}"
        )
        ok_links = (res["p1_links"] == 0) if not is_ans else (res["p1_links"] >= 7)
        ok_bm = (res["bookmarks"] >= 5) if not is_ans else (res["bookmarks"] >= 8)
        if (
            not ok_links or not ok_bm or res["footers"] != res["pages"]
            or res["bad_ent"] > 0 or res["bad_bt"] > 0
            or res["missing_qs"] or res["extra_err"] or res["odd_fonts"]
        ):
            issues.append(res)

SAMPLES = [
    (os.path.join(Q_DIR, "H_Test3.pdf"), [0, 1], "H_Test3"),
    (os.path.join(Q_DIR, "E_Test1.pdf"), [0], "E_Test1"),
    (os.path.join(A_DIR, "A_H_Test3.pdf"), [0, 1, 2], "A_H_Test3"),
]
for pdf_path, pnos, tag in SAMPLES:
    doc = pymupdf.open(pdf_path)
    for pno in pnos:
        if pno < len(doc):
            doc[pno].get_pixmap(dpi=130).save(os.path.join(OUT_PNG, f"{tag}_p{pno+1}.png"))

print(f"\nTotal issues flagged: {len(issues)}")
if issues:
    for it in issues:
        print("ISSUE:", it)
