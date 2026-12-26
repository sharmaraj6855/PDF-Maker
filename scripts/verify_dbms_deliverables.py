"""Comprehensive PyMuPDF & Structural Verifier + Visual PNG Renderer for BPSC TRE 4.0 DBMS."""
from __future__ import annotations

import os
import re
from urllib.parse import unquote, urlparse

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DBMS_ROOT = os.path.join(ROOT, "BPSC TRE 4.0", "5.Database_Management_System")
NOTES_ROOT = os.path.join(DBMS_ROOT, "Notes")
VERIFY_PNG_DIR = os.path.join(ROOT, "temp", "dbms_verify_pngs")


def main() -> int:
    os.makedirs(VERIFY_PNG_DIR, exist_ok=True)
    folders = sorted(d for d in os.listdir(NOTES_ROOT) if os.path.isdir(os.path.join(NOTES_ROOT, d)))
    print(f"Folders inside Notes/: {len(folders)}")
    assert len(folders) == 30, f"Expected 30 folders, found {len(folders)}: {folders}"

    for req_file in [
        os.path.join(NOTES_ROOT, "MASTER_INDEX.pdf"),
        os.path.join(NOTES_ROOT, "PROJECT_PROGRESS.md"),
        os.path.join(NOTES_ROOT, "DBMS_References.md"),
        os.path.join(DBMS_ROOT, "DBMS_Notes.pdf"),
        os.path.join(DBMS_ROOT, "DBMS_Cheat.pdf"),
    ]:
        assert os.path.exists(req_file), f"Missing required file: {req_file}"

    all_pdfs: list[str] = []
    for dp, _, fns in os.walk(DBMS_ROOT):
        for fn in sorted(fns):
            if fn.lower().endswith(".pdf"):
                all_pdfs.append(os.path.join(dp, fn))
    all_pdfs.sort()
    print(f"Total PDFs under 5.Database_Management_System/: {len(all_pdfs)}")

    non_cambria: list[tuple[str, set[str]]] = []
    rks_hits: list[str] = []
    complete_notes_hits: list[str] = []
    raw_md_hits: list[str] = []
    total_pages = 0

    for p in all_pdfs:
        rel = os.path.relpath(p, DBMS_ROOT)
        with pymupdf.open(p) as doc:
            total_pages += len(doc)
            bad_fonts = set()
            for pi, pg in enumerate(doc):
                for f in pg.get_fonts():
                    fname = (f[3] or "").split("+")[-1]
                    if fname and "cambria" not in fname.lower():
                        bad_fonts.add(fname)
                txt = pg.get_text("text")
                if re.search(r"\bRKS\b", txt):
                    rks_hits.append(f"{rel} p.{pi+1}")
                if re.search(r"Complete\s+Notes", txt, re.I):
                    complete_notes_hits.append(f"{rel} p.{pi+1}")
                if "`" in txt or "**" in txt:
                    raw_md_hits.append(f"{rel} p.{pi+1}")
            if bad_fonts:
                non_cambria.append((rel, bad_fonts))

    # MASTER_INDEX.pdf links
    mi_path = os.path.join(NOTES_ROOT, "MASTER_INDEX.pdf")
    mi_total_links = 0
    mi_broken: list[str] = []
    with pymupdf.open(mi_path) as mi:
        for pi, pg in enumerate(mi):
            for lk in pg.get_links():
                target = lk.get("uri") or lk.get("file")
                if target:
                    mi_total_links += 1
                    local_p = unquote(urlparse(target).path if target.startswith("file:") else target)
                    if local_p.startswith("/") and len(local_p) > 2 and local_p[2] == ":":
                        local_p = local_p[1:]
                    if not os.path.exists(local_p):
                        mi_broken.append(f"p.{pi+1}: {target} -> {local_p}")

    # DBMS_Notes.pdf LINK_GOTO & bookmarks
    notes_path = os.path.join(DBMS_ROOT, "DBMS_Notes.pdf")
    notes_links = 0
    notes_broken: list[str] = []
    with pymupdf.open(notes_path) as nd:
        n_pages = len(nd)
        toc_entries = nd.get_toc()
        for pi, pg in enumerate(nd):
            for lk in pg.get_links():
                if lk.get("kind") == pymupdf.LINK_GOTO:
                    notes_links += 1
                    tp = lk.get("page", -1)
                    if not (0 <= tp < n_pages):
                        notes_broken.append(f"p.{pi+1}: invalid page {tp}")

    # Mock Tests & Topic MCQs
    mock_dir = os.path.join(NOTES_ROOT, "27_Mock_Tests")
    mock_files = sorted(f for f in os.listdir(mock_dir) if f.endswith(".pdf"))
    mock_ok = 0
    for mf in mock_files:
        with pymupdf.open(os.path.join(mock_dir, mf)) as md:
            full_t = "\n".join(pg.get_text("text") for pg in md)
            if "Q100." in full_t and "Separate Answer Key" in full_t:
                mock_ok += 1

    mcq_dir = os.path.join(NOTES_ROOT, "26_Practice_MCQs")
    mcq_topic_q = 0
    for fn in sorted(os.listdir(mcq_dir)):
        if fn.endswith(".pdf"):
            with pymupdf.open(os.path.join(mcq_dir, fn)) as qd:
                txt = "\n".join(pg.get_text("text") for pg in qd)
                mcq_topic_q += len(re.findall(r"(?m)^Q\d+\.", txt))

    print(f"Total Pages across all PDFs: {total_pages}")
    print(f"Non-Cambria fonts: {len(non_cambria)} -> {non_cambria[:5]}")
    print(f"RKS hits: {len(rks_hits)} | Complete Notes hits: {len(complete_notes_hits)} | Raw MD hits: {len(raw_md_hits)}")
    print(f"MASTER_INDEX.pdf links checked: {mi_total_links}, broken: {len(mi_broken)}")
    print(f"DBMS_Notes.pdf LINK_GOTO links: {notes_links}, broken: {len(notes_broken)}, bookmarks: {len(toc_entries)}")
    print(f"Mock Tests valid (100 Qs + Separate Key): {mock_ok}/{len(mock_files)}")
    print(f"Topic-Wise Solved MCQs: {mcq_topic_q}")

    sample_renders = [
        (os.path.join(NOTES_ROOT, "MASTER_INDEX.pdf"), [0], "01_DBMS_MASTER_INDEX_p1.png"),
        (os.path.join(NOTES_ROOT, "10_SQL", "02_SQL_150_Solved_Queries_Handbook.pdf"), [0], "02_DBMS_SQL150_p1.png"),
        (os.path.join(NOTES_ROOT, "12_Normalization", "02_Normalization_50_Solved_Problems_Handbook.pdf"), [0], "03_DBMS_Norm50_p1.png"),
        (os.path.join(NOTES_ROOT, "24_Solved_Numericals", "01_205_Solved_DBMS_Numericals_Compendium.pdf"), [0], "04_DBMS_205_Num_p1.png"),
        (os.path.join(NOTES_ROOT, "27_Mock_Tests", "Mock_Test_01_100_Questions.pdf"), [0], "05_DBMS_Mock01_p1.png"),
        (os.path.join(DBMS_ROOT, "DBMS_Notes.pdf"), [0], "06_DBMS_Notes_p1.png"),
        (os.path.join(DBMS_ROOT, "DBMS_Cheat.pdf"), [0, 1], "07_DBMS_Cheat"),
    ]
    for pdf_p, pages, label in sample_renders:
        with pymupdf.open(pdf_p) as sd:
            for pi in pages:
                idx = pi if pi >= 0 else len(sd) + pi
                if 0 <= idx < len(sd):
                    pix = sd[idx].get_pixmap(dpi=130)
                    out_png = os.path.join(VERIFY_PNG_DIR, f"{label}_p{idx+1}.png" if not label.endswith(".png") else label)
                    pix.save(out_png)
    print(f"Rendered DBMS verification PNGs into: {VERIFY_PNG_DIR}")

    issues = len(non_cambria) + len(rks_hits) + len(complete_notes_hits) + len(raw_md_hits) + len(mi_broken) + len(notes_broken)
    if mock_ok != 10 or mcq_topic_q < 1000 or notes_links == 0 or mi_total_links < 30:
        issues += 1
    return 0 if issues == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
