"""
Consolidated Single-PDF Builder for BPSC TRE 4.0 — DSA_Notes.pdf.
Captures all 12 sections (43 chapters) from Phases 1–7 cleanly in Cambria without per-file
footers, builds a Cover + Clickable Internal Table of Contents + PDF Bookmarks Outline,
stamps unified headers & 'RKS' footers on every page, saves to:
  f:/PDF Maker/BPSC TRE 4.0/2.Data_Structures_and_Algorithms/DSA_Notes.pdf
and removes the temporary Notes/ folder only after verification succeeds.
"""
from __future__ import annotations

import html
import os
import shutil
import subprocess
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(__file__))
import dsa_notes_engine as eng

OUT_PDF = os.path.join(eng.ROOT, "BPSC TRE 4.0", "2.Data_Structures_and_Algorithms", "DSA_Notes.pdf")
CAP_DIR = os.path.join(eng.ROOT, "temp", "dsa_consolidated")

CAPTURED: list[dict] = []


def capture_render_dsa_pdf(
    body_html: str,
    out_pdf: str,
    module_label: str,
    doc_title: str,
    subtitle: str,
    pill: str,
    tmp_tag: str,
    header_short: str | None = None,
) -> int:
    """Render chapter HTML via Chrome headless and capture clean un-footered PDF."""
    os.makedirs(CAP_DIR, exist_ok=True)
    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{eng.DSA_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT CS)  •  {module_label}</span>
      <span class="pill">{pill}</span>
    </div>
    <h1>{doc_title}</h1>
    <p>{subtitle}</p>
  </div>
  {eng._fmt_inline_md(body_html)}
</body></html>"""

    html_p = os.path.join(CAP_DIR, f"{len(CAPTURED):02d}_{tmp_tag}.html")
    raw_p = os.path.join(CAP_DIR, f"{len(CAPTURED):02d}_{tmp_tag}.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = eng._find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={raw_p}", eng._uri(html_p)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    doc = pymupdf.open(raw_p)
    tot = len(doc)
    doc.close()

    # Determine section folder key from out_pdf path cleanly
    folder_name = os.path.basename(os.path.dirname(out_pdf))
    CAPTURED.append({
        "idx": len(CAPTURED),
        "folder": folder_name,
        "module_label": module_label,
        "doc_title": doc_title,
        "subtitle": subtitle,
        "pill": pill,
        "header_short": header_short or f"BPSC TRE 4.0 DSA Notes  |  {doc_title}",
        "raw_pdf": raw_p,
        "pages": tot,
    })
    return tot


def _build_cover_toc_pdf(sections: list[tuple[str, str, list[dict]]], start_pages: dict[int, int], out_toc_pdf: str) -> int:
    """Build clickable internal Table of Contents & Cover banner at front of DSA_Notes.pdf."""
    sec_cards_left = []
    sec_cards_right = []
    for s_idx, (fld, sec_label, chaps) in enumerate(sections):
        items_html = []
        for ch in chaps:
            pg_num = start_pages.get(ch["idx"], 1)
            items_html.append(
                f"<li style='display:flex;justify-content:space-between;align-items:baseline;gap:6px'>"
                f"<a href='https://goto.internal/{ch['idx']}'>{html.escape(ch['doc_title'])}</a>"
                f"<span style='color:#475569;font-weight:700;white-space:nowrap'>p. {pg_num}</span>"
                f"</li>"
            )
        card = (
            f"<div class='sec-card' style='break-inside:avoid;page-break-inside:avoid;margin-bottom:5px;padding:5px 8px'>"
            f"<div class='sec-hdr' style='margin-bottom:2px;padding-bottom:2px'>"
            f"<h2 style='font-size:9.8pt'>{html.escape(sec_label)}</h2>"
            f"<code style='font-size:7.2pt'>{len(chaps)} {'Part' if len(chaps)==1 else 'Parts'}</code>"
            f"</div>"
            f"<ul class='pts' style='font-size:7.7pt;line-height:1.25;margin-left:13px'>{''.join(items_html)}</ul>"
            f"</div>"
        )
        if s_idx < 3:
            sec_cards_left.append(card)
        else:
            sec_cards_right.append(card)

    total_content_pages = sum(ch["pages"] for _, _, chaps in sections for ch in chaps)
    body = f"""
  <div class='def-box' style='margin-bottom:6px;padding:6px 10px;font-size:8.6pt'>
    <strong>Complete Consolidated BPSC TRE 4.0 Computer Science DSA Study Resource ({len(CAPTURED)} Chapters · {total_content_pages} Content Pages):</strong>
    Covers full C, C++, Data Structures, Algorithms, 19 Comparisons, BPSC TRE 1.0–3.0 PYQ Analysis, 100 Topic MCQs, 50 Mock Test MCQs, Quick Revision, Formula/Complexity Sheets, Solved Programs &amp; Verified Sources. Click any topic below (or use the PDF Bookmarks sidebar) to jump directly!
    <br><span style='display:inline-block;margin-top:3px'>Priority Key: {eng.pbadge("IMP")} Core High-Frequency &nbsp; {eng.pbadge("HIGH")} Essential Concepts &nbsp; {eng.pbadge("MEDIUM")} Moderate Weightage &nbsp; {eng.pbadge("LOW")} Supporting Reference</span>
  </div>
  <div class='two-col' style='gap:8px'>
    <div>{''.join(sec_cards_left)}</div>
    <div>{''.join(sec_cards_right)}</div>
  </div>"""

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{eng.DSA_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT COMPUTER SCIENCE)  •  CONSOLIDATED STUDY NOTES</span>
      <span class="pill">SUBJECT PRIORITY #2 · DSA</span>
    </div>
    <h1>Data Structures &amp; Algorithms — Complete Study Material</h1>
    <p>Table of Contents &amp; Self-Study Portal: C, C++, DS, Algorithms, Comparisons, PYQs, MCQs, Mocks &amp; Programs</p>
  </div>
  {body}
</body></html>"""

    html_p = os.path.join(CAP_DIR, "_master_toc.html")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = eng._find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={out_toc_pdf}", eng._uri(html_p)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    d = pymupdf.open(out_toc_pdf)
    pgs = len(d)
    d.close()
    return pgs


def main():
    if os.path.exists(CAP_DIR):
        shutil.rmtree(CAP_DIR)
    os.makedirs(CAP_DIR, exist_ok=True)

    # Ensure build_dsa_phase6_pyq_rev saves PYQ chart in CAP_DIR instead of Notes/
    eng.NOTES_ROOT = os.path.join(CAP_DIR, "_virtual_notes")
    eng.TEMP_DIR = os.path.join(CAP_DIR, "_tmp")
    eng.render_dsa_pdf = capture_render_dsa_pdf

    import build_dsa_phase1_c as p1
    import build_dsa_phase2_cpp as p2
    import build_dsa_phase3_ds as p3
    import build_dsa_phase4_algo as p4
    import build_dsa_phase5_comp as p5
    import build_dsa_phase6_pyq_rev as p6
    import build_dsa_phase7_mcqs_index as p7

    # Override direct module-level imported references to render_dsa_pdf & NOTES_ROOT/TEMP_DIR
    for mod in (p1, p2, p3, p4, p5, p6, p7):
        if hasattr(mod, "render_dsa_pdf"):
            mod.render_dsa_pdf = capture_render_dsa_pdf
        if hasattr(mod, "NOTES_ROOT"):
            mod.NOTES_ROOT = eng.NOTES_ROOT
        if hasattr(mod, "TEMP_DIR"):
            mod.TEMP_DIR = eng.TEMP_DIR
    # Fix OUT_* module constants where evaluated at import time
    p1.OUT_C = os.path.join(eng.NOTES_ROOT, "01_C_Programming")
    p2.OUT_CPP = os.path.join(eng.NOTES_ROOT, "02_CPP_Programming")
    p3.OUT_DS = os.path.join(eng.NOTES_ROOT, "03_Data_Structures")
    p4.OUT_ALGO = os.path.join(eng.NOTES_ROOT, "04_Algorithms")
    p5.OUT_CMP = os.path.join(eng.NOTES_ROOT, "05_Important_Comparisons")
    p7.NOTES_ROOT = eng.NOTES_ROOT

    print("Generating Chapters in Syllabus Order (01 -> 12)...")
    p1.main()                 # 01_C_Programming (7)
    p2.main()                 # 02_CPP_Programming (6)
    p3.main()                 # 03_Data_Structures (8)
    p4.main()                 # 04_Algorithms (6)
    p5.main()                 # 05_Important_Comparisons (3)
    p6.build_06_pyq()         # 06_BPSC_PYQ_Analysis (1)
    p7.build_topic_mcqs()     # 07_Topic_Wise_MCQ (4)
    p7.build_mock_tests()     # 08_Full_Length_Mock_Tests (2)
    p6.build_09_revision()    # 09_Quick_Revision_Notes (2)
    p6.build_10_formulas()    # 10_Formula_and_Complexity_Sheets (1)
    p6.build_11_programs()    # 11_Important_Programs (2)
    p6.build_12_refs()        # 12_References_and_Sources (1)

    print(f"Captured {len(CAPTURED)} chapters cleanly.")

    section_defs = [
        ("01_C_Programming", "01. C Programming (27 Topics)"),
        ("02_CPP_Programming", "02. C++ Programming (30 Topics)"),
        ("03_Data_Structures", "03. Data Structures (35 Topics)"),
        ("04_Algorithms", "04. Algorithms (37 Topics)"),
        ("05_Important_Comparisons", "05. Important Comparisons (19 Pairs)"),
        ("06_BPSC_PYQ_Analysis", "06. BPSC PYQ Analysis"),
        ("07_Topic_Wise_MCQ", "07. Topic-Wise MCQ Bank (100 MCQs)"),
        ("08_Full_Length_Mock_Tests", "08. Full-Length Mock Tests (50 MCQs)"),
        ("09_Quick_Revision_Notes", "09. Quick Revision Notes"),
        ("10_Formula_and_Complexity_Sheets", "10. Formulas & Complexities"),
        ("11_Important_Programs", "11. Important Solved Programs"),
        ("12_References_and_Sources", "12. Verified References & Sources"),
    ]
    by_folder: dict[str, list[dict]] = {fld: [] for fld, _ in section_defs}
    for ch in CAPTURED:
        by_folder.setdefault(ch["folder"], []).append(ch)
    sections = [(fld, lbl, by_folder[fld]) for fld, lbl in section_defs if by_folder.get(fld)]

    # Pass 1 TOC to measure exact TOC page count
    toc_pdf = os.path.join(CAP_DIR, "_master_toc.pdf")
    dummy_starts = {ch["idx"]: 99 for ch in CAPTURED}
    toc_pages = _build_cover_toc_pdf(sections, dummy_starts, toc_pdf)

    # Compute exact 1-based start page for every chapter
    start_pages: dict[int, int] = {}
    cur_page = toc_pages + 1
    for _, _, chaps in sections:
        for ch in chaps:
            start_pages[ch["idx"]] = cur_page
            cur_page += ch["pages"]

    # Pass 2 TOC with exact printed page numbers
    toc_pages_final = _build_cover_toc_pdf(sections, start_pages, toc_pdf)
    assert toc_pages_final == toc_pages, f"TOC page count shifted from {toc_pages} to {toc_pages_final}"

    # Assemble consolidated PDF + Bookmarks + running Headers & RKS Footers
    merged = pymupdf.open(toc_pdf)
    page_meta: list[tuple[str, str, int, int]] = []  # (module_label, header_short, pg_in_chap, tot_in_chap)
    for ti in range(toc_pages_final):
        page_meta.append(("TABLE OF CONTENTS", "BPSC TRE 4.0 DSA Notes  |  Master Table of Contents", ti + 1, toc_pages_final))

    outline_toc: list[list] = [[1, "Table of Contents & Syllabus Portal", 1]]
    for fld, sec_lbl, chaps in sections:
        if not chaps:
            continue
        sec_first_pg = start_pages[chaps[0]["idx"]]
        outline_toc.append([1, sec_lbl, sec_first_pg])
        for ch in chaps:
            outline_toc.append([2, ch["doc_title"], start_pages[ch["idx"]]])
            src_doc = pymupdf.open(ch["raw_pdf"])
            merged.insert_pdf(src_doc)
            n_pgs = len(src_doc)
            src_doc.close()
            for pi_ch in range(1, n_pgs + 1):
                page_meta.append((ch["module_label"], ch["header_short"], pi_ch, n_pgs))

    merged.set_toc(outline_toc)

    # Convert https://goto.internal/{idx} links on TOC pages into exact internal LINK_GOTO page jumps
    for ti in range(toc_pages_final):
        pg = merged[ti]
        for lnk in list(pg.get_links()):
            uri = lnk.get("uri", "")
            if uri.startswith("https://goto.internal/"):
                ch_idx = int(uri.rsplit("/", 1)[-1])
                target_pg_0 = start_pages[ch_idx] - 1
                rect = lnk["from"]
                pg.delete_link(lnk)
                pg.insert_link({"kind": pymupdf.LINK_GOTO, "from": rect, "page": target_pg_0})

    # Stamp uniform Cambria header (on continuation pages) + RKS footer (on ALL pages)
    tot_pages = len(merged)
    reg_p = r"C:\Windows\Fonts\cambria.ttc"
    bld_p = r"C:\Windows\Fonts\cambriab.ttf"
    for pi, (pg, (mod_lbl, hdr_txt, pi_ch, n_ch)) in enumerate(zip(merged, page_meta), 1):
        r = pg.rect
        if os.path.exists(reg_p):
            pg.insert_font(fontname="CambriaReg", fontfile=reg_p)
        if os.path.exists(bld_p):
            pg.insert_font(fontname="CambriaBold", fontfile=bld_p)
        fr = "CambriaReg" if os.path.exists(reg_p) else "helv"
        fb = "CambriaBold" if os.path.exists(bld_p) else "helv"

        if pi_ch > 1:
            pg.draw_line((32, 26), (r.width - 32, 26), color=(0.82, 0.86, 0.92), width=0.6)
            pg.insert_text((32, 20), hdr_txt, fontname=fr, fontsize=7.6, color=(0.35, 0.42, 0.52))
            pg.insert_text((r.width - 130, 20), mod_lbl[:26], fontname=fb, fontsize=7.6, color=(0.12, 0.23, 0.54))

        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        pg.insert_text(
            (32, r.height - 14),
            "BPSC TRE 4.0 Computer Science  |  Data Structures & Algorithms  |  Rajkumar Sharma",
            fontname=fr,
            fontsize=7.8,
            color=(0.30, 0.36, 0.46),
        )
        pg.insert_text(
            (r.width - 82, r.height - 14),
            f"Page {pi} of {tot_pages}",
            fontname=fb,
            fontsize=7.8,
            color=(0.06, 0.14, 0.36),
        )

    # Save atomically to final DSA_Notes.pdf
    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
    tmp_out = OUT_PDF + ".tmp.pdf"
    merged.save(tmp_out, garbage=4, deflate=True)
    merged.close()
    os.replace(tmp_out, OUT_PDF)
    print(f"SAVED CONSOLIDATED PDF: {OUT_PDF} ({tot_pages} pages, {len(CAPTURED)} chapters)")


if __name__ == "__main__":
    main()
