"""Verifier for BPSC TRE 4.0 6.SQL/SQLNotes and Cheat (23 files, flat folder, Cambria + Consolas, SQLite3, DOCX)."""
from __future__ import annotations

import os
import re
import sqlite3
import xml.etree.ElementTree as ET
import zipfile

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SQL_DIR = os.path.join(ROOT, "BPSC TRE 4.0", "6.SQL")
OUT_DIR = os.path.join(SQL_DIR, "SQLNotes and Cheat")
PNG_DIR = os.path.join(ROOT, "temp", "sql_verify_pngs")

EXPECTED_23 = [
    "SQL_Complete_Notes.docx",
    "SQL_Complete_Notes.pdf",
    "SQL_Chapter_Wise_Notes.pdf",
    "SQL_500_Solved_Queries.pdf",
    "SQL_1000_Practice_MCQs.pdf",
    "SQL_300_Query_Output_Questions.pdf",
    "SQL_Verified_PYQs.pdf",
    "SQL_10_Mock_Tests.pdf",
    "SQL_Important_Questions.pdf",
    "SQL_Advanced_Queries.pdf",
    "SQL_Joins_Handbook.pdf",
    "SQL_Subqueries_Handbook.pdf",
    "SQL_Window_Functions_Handbook.pdf",
    "SQL_Practical_Projects.pdf",
    "SQL_Quick_Revision.pdf",
    "SQL_Cheatsheet.pdf",
    "SQL_Last_Day_Revision.pdf",
    "SQL_Database_Setup.sql",
    "SQL_Solved_Queries.sql",
    "SQL_Practice_Questions.sql",
    "SQL_Answer_Queries.sql",
    "SQL_References.md",
    "SQL_Progress_Tracker.md",
]


def main() -> int:
    os.makedirs(PNG_DIR, exist_ok=True)
    # 1. Confirm ZERO subfolders inside SQLNotes and Cheat
    subdirs = [d for d in os.listdir(OUT_DIR) if os.path.isdir(os.path.join(OUT_DIR, d))]
    print("Subfolders inside SQLNotes and Cheat:", subdirs)
    assert len(subdirs) == 0, f"Forbidden subfolders found: {subdirs}"

    # 2. Confirm all 23 expected files exist + untouched top-level SQL_Notes.pdf / SQL_Cheat.pdf
    missing = [f for f in EXPECTED_23 if not os.path.exists(os.path.join(OUT_DIR, f))]
    print("Missing from expected 23 files:", missing)
    assert not missing
    assert os.path.exists(os.path.join(SQL_DIR, "SQL_Notes.pdf"))
    assert os.path.exists(os.path.join(SQL_DIR, "SQL_Cheat.pdf"))

    # 3. Execute Setup + Answer SQL scripts cleanly in SQLite 3.49.1
    con = sqlite3.connect(":memory:")
    with open(os.path.join(OUT_DIR, "SQL_Database_Setup.sql"), encoding="utf-8") as f:
        con.executescript(f.read())
    with open(os.path.join(OUT_DIR, "SQL_Answer_Queries.sql"), encoding="utf-8") as f:
        con.executescript(f.read())
    con.close()
    print("SQLite execution of SQL_Database_Setup.sql & SQL_Answer_Queries.sql: PASS")

    # 4. Validate SQL_Complete_Notes.docx ZIP/OOXML
    docx_p = os.path.join(OUT_DIR, "SQL_Complete_Notes.docx")
    with zipfile.ZipFile(docx_p, "r") as zf:
        ET.fromstring(zf.read("word/document.xml"))
        ET.fromstring(zf.read("word/styles.xml"))
    print("SQL_Complete_Notes.docx OOXML structure check: PASS")

    # 5. Audit all 16 PDFs inside OUT_DIR
    pdfs = sorted(f for f in os.listdir(OUT_DIR) if f.lower().endswith(".pdf"))
    bad_fonts_list = []
    rks_hits, cn_hits, md_hits = [], [], []
    total_pages = 0
    for fn in pdfs:
        p = os.path.join(OUT_DIR, fn)
        with pymupdf.open(p) as d:
            total_pages += len(d)
            bad = set()
            for pi, pg in enumerate(d):
                for f in pg.get_fonts():
                    name = (f[3] or "").split("+")[-1]
                    if name and ("cambria" not in name.lower() and "consola" not in name.lower()):
                        bad.add(name)
                txt = pg.get_text("text")
                if re.search(r"\bRKS\b", txt):
                    rks_hits.append(f"{fn} p.{pi+1}")
                if re.search(r"Complete\s+Notes", txt, re.I):
                    cn_hits.append(f"{fn} p.{pi+1}")
                if "`" in txt or "**" in txt:
                    md_hits.append(f"{fn} p.{pi+1}")
            if bad:
                bad_fonts_list.append((fn, bad))

    # Check SQL_Complete_Notes.pdf links & bookmarks
    with pymupdf.open(os.path.join(OUT_DIR, "SQL_Complete_Notes.pdf")) as md:
        m_links = sum(len(pg.get_links()) for pg in md)
        m_broken = sum(1 for pg in md for lk in pg.get_links() if lk.get("kind") == pymupdf.LINK_GOTO and not (0 <= lk.get("page", -1) < len(md)))
        m_toc = len(md.get_toc())

    # Check counts
    with pymupdf.open(os.path.join(OUT_DIR, "SQL_10_Mock_Tests.pdf")) as mk:
        mk_txt = "\n".join(pg.get_text("text") for pg in mk)
        mock_hdrs = len(re.findall(r"SQL Mock Test \d+/10", mk_txt))
    with pymupdf.open(os.path.join(OUT_DIR, "SQL_1000_Practice_MCQs.pdf")) as qd:
        mcq_cnt = len(re.findall(r"(?m)^Q\d+\.", "\n".join(pg.get_text("text") for pg in qd)))
    with pymupdf.open(os.path.join(OUT_DIR, "SQL_300_Query_Output_Questions.pdf")) as q3d:
        q300_cnt = len(re.findall(r"(?m)^Q\d+\.", "\n".join(pg.get_text("text") for pg in q3d)))

    print(f"Total SQL PDFs: {len(pdfs)}, Total Pages: {total_pages}")
    print(f"Non-(Cambria/Consolas) fonts: {len(bad_fonts_list)} -> {bad_fonts_list}")
    print(f"RKS hits: {len(rks_hits)} | Footer 'Complete Notes' hits: {len(cn_hits)} | Raw MD hits: {len(md_hits)}")
    print(f"SQL_Complete_Notes.pdf links: {m_links}, broken: {m_broken}, toc bookmarks: {m_toc}")
    print(f"SQL_1000_Practice_MCQs count: {mcq_cnt} | SQL_300_Query_Output count: {q300_cnt} | Mock headers: {mock_hdrs}/10")

    for fn in ["SQL_Complete_Notes.pdf", "SQL_Chapter_Wise_Notes.pdf", "SQL_Cheatsheet.pdf", "SQL_1000_Practice_MCQs.pdf"]:
        with pymupdf.open(os.path.join(OUT_DIR, fn)) as sd:
            sd[0].get_pixmap(dpi=130).save(os.path.join(PNG_DIR, fn.replace(".pdf", "_p1.png")))
    print(f"Rendered SQL verification PNGs into: {PNG_DIR}")

    issues = len(bad_fonts_list) + len(rks_hits) + len(cn_hits) + len(md_hits) + m_broken
    if mcq_cnt < 1000 or q300_cnt < 300 or mock_hdrs < 10 or m_links == 0:
        issues += 1
    return 0 if issues == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
