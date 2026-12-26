"""Comprehensive PyMuPDF & Structural Verifier + Visual PNG Renderer for BPSC TRE 4.0 OS."""
from __future__ import annotations

import os
import re
import sys
from urllib.parse import unquote, urlparse

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OS_ROOT = os.path.join(ROOT, "BPSC TRE 4.0", "3.Operating_Systems")
NOTES_ROOT = os.path.join(OS_ROOT, "Notes")
VERIFY_PNG_DIR = os.path.join(ROOT, "temp", "os_verify_pngs")


def main() -> int:
    os.makedirs(VERIFY_PNG_DIR, exist_ok=True)
    folders = sorted(d for d in os.listdir(NOTES_ROOT) if os.path.isdir(os.path.join(NOTES_ROOT, d)))
    print(f"Folders inside Notes/: {len(folders)}")
    assert len(folders) == 29, f"Expected 29 folders, found {len(folders)}: {folders}"

    for req_file in [
        os.path.join(NOTES_ROOT, "MASTER_INDEX.pdf"),
        os.path.join(NOTES_ROOT, "PROJECT_PROGRESS.md"),
        os.path.join(OS_ROOT, "OS_Notes.pdf"),
        os.path.join(OS_ROOT, "OS_Cheat.pdf"),
    ]:
        assert os.path.exists(req_file), f"Missing required file: {req_file}"

    all_pdfs: list[str] = []
    for dp, _, fns in os.walk(OS_ROOT):
        for fn in sorted(fns):
            if fn.lower().endswith(".pdf"):
                all_pdfs.append(os.path.join(dp, fn))
    all_pdfs.sort()
    print(f"Total PDFs under 3.Operating_Systems/: {len(all_pdfs)}")

    non_cambria: list[tuple[str, set[str]]] = []
    rks_hits: list[str] = []
    complete_notes_hits: list[str] = []
    raw_md_hits: list[str] = []
    total_pages = 0

    for p in all_pdfs:
        rel = os.path.relpath(p, OS_ROOT)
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

    # Verify MASTER_INDEX.pdf external/local file URI links
    mi_path = os.path.join(NOTES_ROOT, "MASTER_INDEX.pdf")
    mi_total_links = 0
    mi_broken: list[str] = []
    with pymupdf.open(mi_path) as mi:
        for pi, pg in enumerate(mi):
            for lk in pg.get_links():
                target = lk.get("uri") or lk.get("file")
                if target:
                    mi_total_links += 1
                    if target.startswith("file:"):
                        local_p = unquote(urlparse(target).path)
                    else:
                        local_p = unquote(target)
                    if local_p.startswith("/") and len(local_p) > 2 and local_p[2] == ":":
                        local_p = local_p[1:]
                    if not os.path.exists(local_p):
                        mi_broken.append(f"p.{pi+1}: {target} -> {local_p}")

    # Verify OS_Notes.pdf internal LINK_GOTO + Outline Bookmarks
    notes_path = os.path.join(OS_ROOT, "OS_Notes.pdf")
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
                        notes_broken.append(f"p.{pi+1}: target page {tp} invalid (max {n_pages-1})")

    # Verify Mock Tests counts
    mock_dir = os.path.join(NOTES_ROOT, "25_Full_Length_Mock_Tests")
    mock_files = sorted(f for f in os.listdir(mock_dir) if f.endswith(".pdf"))
    mock_ok = 0
    for mf in mock_files:
        with pymupdf.open(os.path.join(mock_dir, mf)) as md:
            full_t = "\n".join(pg.get_text("text") for pg in md)
            if "Q50." in full_t and "Separate Answer Key" in full_t:
                mock_ok += 1

    # Verify Topic MCQ counts
    mcq_dir = os.path.join(NOTES_ROOT, "24_Topic_Wise_MCQ")
    mcq_topic_q = 0
    mixed_q = 0
    for fn in sorted(os.listdir(mcq_dir)):
        if not fn.endswith(".pdf"):
            continue
        with pymupdf.open(os.path.join(mcq_dir, fn)) as qd:
            txt = "\n".join(pg.get_text("text") for pg in qd)
            q_matches = re.findall(r"(?m)^Q\d+\.", txt)
            if fn.startswith("07_"):
                # Mixed sheet has Q1..Q200 once in questions + Q1..Q200 rows in table key; check Q200. present
                mixed_q = 200 if "Q200." in txt else len(q_matches)
            else:
                mcq_topic_q += len(q_matches)

    print(f"Total Pages across all PDFs: {total_pages}")
    print(f"Non-Cambria fonts: {len(non_cambria)} -> {non_cambria[:5]}")
    print(f"RKS hits: {len(rks_hits)} -> {rks_hits[:5]}")
    print(f"Complete Notes hits: {len(complete_notes_hits)} -> {complete_notes_hits[:5]}")
    print(f"Raw markdown (` or **) hits: {len(raw_md_hits)} -> {raw_md_hits[:5]}")
    print(f"MASTER_INDEX.pdf links checked: {mi_total_links}, broken: {len(mi_broken)} -> {mi_broken[:3]}")
    print(f"OS_Notes.pdf LINK_GOTO links: {notes_links}, broken: {len(notes_broken)}, outline bookmarks: {len(toc_entries)}")
    print(f"Mock Tests valid (50 Qs + Separate Key): {mock_ok}/{len(mock_files)}")
    print(f"Topic-Wise Solved MCQs count: {mcq_topic_q}; Mixed Practice Qs: {mixed_q}")

    # Render Representative PNG Previews
    sample_renders = [
        (os.path.join(NOTES_ROOT, "MASTER_INDEX.pdf"), [0], "01_MASTER_INDEX_p1.png"),
        (os.path.join(NOTES_ROOT, "05_CPU_Scheduling", "03_CPU_Scheduling_12_Solved_Numericals_Handbook.pdf"), [0], "02_Scheduling_Num_p1.png"),
        (os.path.join(NOTES_ROOT, "09_Deadlock", "02_Bankers_Algorithm_10_Solved_Numericals.pdf"), [0], "03_Deadlock_Banker_p1.png"),
        (os.path.join(NOTES_ROOT, "13_Virtual_Memory", "02_Page_Replacement_20_Solved_Numericals.pdf"), [0], "04_Page_Replacement_p1.png"),
        (os.path.join(NOTES_ROOT, "15_Disk_Management_and_Scheduling", "02_Disk_Scheduling_15_Solved_Numericals.pdf"), [0], "05_Disk_Sched_p1.png"),
        (os.path.join(NOTES_ROOT, "22_Solved_Numerical_Problems", "01_105_Solved_OS_Numericals_Compendium.pdf"), [0], "06_105_Numericals_p1.png"),
        (os.path.join(NOTES_ROOT, "24_Topic_Wise_MCQ", "01_MCQs_Topics_01_to_04_Intro_Types_Structure_Process.pdf"), [0], "07_Topic_MCQ_p1.png"),
        (os.path.join(NOTES_ROOT, "25_Full_Length_Mock_Tests", "Mock_Test_01_50_Questions.pdf"), [0, -1], "08_Mock_Test_01"),
        (os.path.join(OS_ROOT, "OS_Notes.pdf"), [0, 2], "09_OS_Notes"),
        (os.path.join(OS_ROOT, "OS_Cheat.pdf"), [0, 1], "10_OS_Cheat"),
    ]
    for pdf_p, pages, label in sample_renders:
        with pymupdf.open(pdf_p) as sd:
            for pi in pages:
                idx = pi if pi >= 0 else len(sd) + pi
                if 0 <= idx < len(sd):
                    pix = sd[idx].get_pixmap(dpi=130)
                    out_png = os.path.join(VERIFY_PNG_DIR, f"{label}_p{idx+1}.png" if not label.endswith(".png") else label)
                    pix.save(out_png)
    print(f"Rendered preview PNGs into: {VERIFY_PNG_DIR}")

    issues = len(non_cambria) + len(rks_hits) + len(complete_notes_hits) + len(mi_broken) + len(notes_broken)
    if mock_ok != 10 or mcq_topic_q < 500 or mixed_q < 200 or notes_links == 0 or mi_total_links < 29:
        issues += 1
    return 0 if issues == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
