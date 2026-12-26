"""Compact DSA-Style Rebuilder for OS_Notes.pdf, CN_Notes.pdf, and DBMS_Notes.pdf (+ subset_fonts on Cheat sheets).

Preserves 100% of Syllabus Chapters, Visual SVGs, Solved Numericals, SQL-150, Norm-50, Protocols/Ports,
Comparisons, PYQ Analysis, Formulas & Revision Notes, while converting the bloated single-column
1,250–2,080 Qs into crisp DSA-Style 2-column High-Yield Topic MCQs (4 x 25 = 100 Qs) and Mock Tests (2 x 25 = 50 Qs),
giving clean ~55–76 page PDFs (~2–4 MB) matching DSA_Notes.pdf (71 pages).
"""
from __future__ import annotations

import html
import os
import re
import sys
from collections import defaultdict

import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from os_notes_engine import render_batch as os_render, _find_chrome
from cn_notes_engine import render_batch as cn_render
from dbms_notes_engine import render_batch as dbms_render
from os_question_bank import generate_parameterized_questions
from cn_question_bank import generate_cn_mcq_bank
from dbms_question_bank import generate_dbms_mcq_bank

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BPSC = os.path.join(ROOT, "BPSC TRE 4.0")
TEMP = os.path.join(ROOT, "temp", "compact_rebuild")
LETTERS = ["A", "B", "C", "D"]


def _select_diverse_150(all_qs: list[tuple], bucket_groups: list[tuple[str, list[str], str]]) -> tuple[list[tuple[str, list[tuple]]], list[list[tuple]]]:
    """Select 100 diverse non-repetitive Topic MCQs (4 x 25) + 50 Mock MCQs (2 x 25)."""
    by_bkt: dict[str, list[tuple]] = defaultdict(list)
    for q in all_qs:
        by_bkt[q[0]].append(q)

    # First prioritize curated CONCEPTUAL / PYQ questions over identical parameterized template families
    prioritized_by_bkt: dict[str, list[tuple]] = {}
    for bkt, lst in by_bkt.items():
        conceptual = [x for x in lst if x[1] in ("Conceptual", "Code/CLI") or "PYQ" in x[4]]
        numerical = [x for x in lst if x not in conceptual]
        # Stride-sample numericals so different templates mix instead of Case #01..#25
        stride = max(1, len(numerical) // 10)
        sampled_num = numerical[::stride] + [x for i, x in enumerate(numerical) if i % stride != 0]
        # Interleave conceptual and diverse numericals cleanly
        merged: list[tuple] = []
        ci, ni = 0, 0
        while ci < len(conceptual) or ni < len(sampled_num):
            if ci < len(conceptual):
                merged.append(conceptual[ci]); ci += 1
            if ci < len(conceptual):
                merged.append(conceptual[ci]); ci += 1
            if ni < len(sampled_num):
                merged.append(sampled_num[ni]); ni += 1
        prioritized_by_bkt[bkt] = merged

    used_stems = set()
    topic_banks: list[tuple[str, list[tuple]]] = []
    for title, bkts, _sub in bucket_groups:
        bank: list[tuple] = []
        # Round-robin across buckets in this group until 25 Qs collected
        ptrs = {b: 0 for b in bkts}
        while len(bank) < 25:
            progressed = False
            for b in bkts:
                lst = prioritized_by_bkt.get(b, [])
                while ptrs[b] < len(lst) and lst[ptrs[b]][5] in used_stems:
                    ptrs[b] += 1
                if ptrs[b] < len(lst):
                    q = lst[ptrs[b]]
                    ptrs[b] += 1
                    used_stems.add(q[5])
                    bank.append(q)
                    progressed = True
                    if len(bank) == 25:
                        break
            if not progressed:
                break
        topic_banks.append((title, bank))

    # Remaining pool across all buckets for 2 x 25 = 50 Mock Qs
    rem: list[tuple] = []
    all_bkts = sorted(prioritized_by_bkt.keys())
    ptrs_m = {b: 0 for b in all_bkts}
    while len(rem) < 50:
        progressed = False
        for b in all_bkts:
            lst = prioritized_by_bkt[b]
            while ptrs_m[b] < len(lst) and lst[ptrs_m[b]][5] in used_stems:
                ptrs_m[b] += 1
            if ptrs_m[b] < len(lst):
                q = lst[ptrs_m[b]]
                ptrs_m[b] += 1
                used_stems.add(q[5])
                rem.append(q)
                progressed = True
                if len(rem) == 50:
                    break
        if not progressed:
            break

    return topic_banks, [rem[:25], rem[25:50]]


def _two_col_mcq_html(items: list[tuple]) -> str:
    """Render 25 MCQs in DSA_Notes compact 2-column exam density."""
    cards = []
    for idx, q in enumerate(items, 1):
        _, qtype, diff, prio, src, stem, opts, ans_i, expl = q
        # Clean tag badges compactly like DSA_Notes
        tag_cls = "tag-bpsc" if "BPSC" in src.upper() else ("tag-comp" if "COMP" in src.upper() else "tag-prac")
        pb_cls = "pb-imp" if prio.upper() in ("IMP", "VERY IMPORTANT", "HIGHEST") else ("pb-high" if prio.upper() == "HIGH" else "pb-med")
        opt_s = " &nbsp; ".join(f"<b>{LETTERS[k]})</b> {html.escape(str(opts[k]))}" for k in range(4))
        cards.append(
            f"<div style='border:1px solid #CBD5E1;border-left:3px solid #0F294A;border-radius:5px;"
            f"padding:4px 6.5px;margin-bottom:4.5px;break-inside:avoid;background:#FFF;font-size:7.65pt;line-height:1.22'>"
            f"<div style='margin-bottom:1.5px'><strong>Q{idx}.</strong> "
            f"<span class='pb {tag_cls}' style='padding:0.5px 4px;font-size:6.4pt'>[{html.escape(src)}]</span> "
            f"<span class='pb {pb_cls}' style='padding:0.5px 4px;font-size:6.4pt'>{html.escape(prio)}</span> "
            f"{html.escape(stem)}</div>"
            f"<div style='color:#1E293B;margin-bottom:1.5px'>{opt_s}</div>"
            f"<div style='color:#15803D;font-weight:700;font-size:7.4pt'>[OK] {LETTERS[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>— {html.escape(expl)}</span></div></div>"
        )
    return f"<div style='column-count:2;column-gap:9px'>{''.join(cards)}</div>"


def _compact_toc_and_merge(
    subject_label: str,
    footer_text: str,
    pdf_path: str,
    sections: list[tuple[str, str, int, str]],  # (title, prio, start_page_0, pdf_file_or_existing)
    slice_sources: list[tuple[str, str, str, int, int]],  # (sec_title, prio, src_pdf, start_0, end_0_excl)
    render_fn,
    subtitle: str,
) -> None:
    """Build single-page grouped TOC, merge core + compact MCQ/Mock slices, stamp CLICKABLE LINK_GOTO, subset fonts."""
    merged_body = pymupdf.open()
    entries: list[tuple[int, str, str, int, int]] = []
    cur_pg = 0
    for idx, (title, prio, spath, s0, e0) in enumerate(slice_sources, 1):
        with pymupdf.open(spath) as sd:
            cnt = e0 - s0
            merged_body.insert_pdf(sd, from_page=s0, to_page=e0 - 1)
        entries.append((idx, title, prio, cur_pg, cnt))
        cur_pg += cnt

    def _build_toc_html(toc_pages: int) -> str:
        trs = []
        for idx, title, prio, st, cnt in entries:
            pg_num = toc_pages + st + 1
            anchor = f"[{idx:02d}]"
            pcls = "pb-imp" if prio == "IMP" else ("pb-high" if prio == "HIGH" else ("pb-med" if prio == "MEDIUM" else "pb-low"))
            trs.append(
                f"<tr><td style='width:26px'><strong>{idx:02d}</strong></td>"
                f"<td><span style='color:#0F294A;font-weight:700'>{html.escape(anchor)} {html.escape(title)}</span></td>"
                f"<td style='width:54px'><span class='pb {pcls}'>{prio}</span></td>"
                f"<td style='width:34px;text-align:center'>{cnt}p</td>"
                f"<td style='width:44px;text-align:right;color:#0369A1;font-weight:700'>p. {pg_num}</td></tr>"
            )
        return (
            f"<div class='box box-navy' style='padding:4px 8px;margin-bottom:5px'>"
            f"<p style='font-size:8.0pt;margin:0'><strong>Consolidated Study Resource ({toc_pages + cur_pg} Pages):</strong> "
            f"{html.escape(subtitle)} Click any entry below (or open PDF Bookmarks) to jump directly.</p></div>"
            f"<div class='sec-card' style='break-inside:auto;padding:5px 8px'>"
            f"<table style='font-size:7.35pt;break-inside:auto;margin:0'>"
            f"<tr><th>#</th><th>Module / Study Section (Click to Jump)</th><th>Priority</th><th>Size</th><th>Page</th></tr>"
            f"{''.join(trs)}</table></div>"
        )

    cover_tmp = os.path.join(TEMP, f"_cover_{re.sub(r'[^A-Za-z]', '', subject_label)}.pdf")
    render_fn([{
        "out_pdf": cover_tmp,
        "module_label": "CONSOLIDATED STUDY NOTES",
        "pill": "COMPACT EDITION",
        "doc_title": f"{subject_label} — Complete Study Material",
        "subtitle": "Syllabus Notes, Visual Diagrams, Solved Numericals, PYQs, 100 Topic MCQs, 50 Mock Questions & Revision",
        "body_html": _build_toc_html(1),
    }], max_workers=1)
    with pymupdf.open(cover_tmp) as chk:
        toc_pages = len(chk)
    render_fn([{
        "out_pdf": cover_tmp,
        "module_label": "CONSOLIDATED STUDY NOTES",
        "pill": f"{toc_pages + cur_pg} PAGES",
        "doc_title": f"{subject_label} — Complete Study Material",
        "subtitle": "Syllabus Notes, Visual Diagrams, Solved Numericals, PYQs, 100 Topic MCQs, 50 Mock Questions & Revision",
        "body_html": _build_toc_html(toc_pages),
    }], max_workers=1)

    final_doc = pymupdf.open(cover_tmp)
    final_doc.insert_pdf(merged_body)
    merged_body.close()

    bookmarks = [[1, "Table of Contents & Study Guide", 1]]
    for idx, title, prio, st, cnt in entries:
        t0 = toc_pages + st
        bookmarks.append([1, f"{idx:02d}. {title} (p. {t0+1})", t0 + 1])
        anchor = f"[{idx:02d}]"
        for p_i in range(toc_pages):
            pg = final_doc[p_i]
            hits = pg.search_for(anchor)
            if hits:
                r = hits[0]
                pg.insert_link({"kind": pymupdf.LINK_GOTO, "from": pymupdf.Rect(30, r.y0 - 1.5, pg.rect.width - 30, r.y1 + 1.5), "page": t0, "to": pymupdf.Point(0, 0)})
                break
    final_doc.set_toc(bookmarks)

    tot = len(final_doc)
    reg_p = r"C:\Windows\Fonts\cambria.ttc"
    bld_p = r"C:\Windows\Fonts\cambriab.ttf"
    # Insert font ONCE per document if supported, or stamp cleanly then subset_fonts()!
    for pi, pg in enumerate(final_doc, 1):
        r = pg.rect
        if os.path.exists(reg_p):
            pg.insert_font(fontname="CambriaReg", fontfile=reg_p)
        if os.path.exists(bld_p):
            pg.insert_font(fontname="CambriaBold", fontfile=bld_p)
        fr = "CambriaReg" if os.path.exists(reg_p) else "helv"
        fb = "CambriaBold" if os.path.exists(bld_p) else "helv"
        pg.draw_rect(pymupdf.Rect(0, r.height - 27, r.width, r.height), color=None, fill=(1, 1, 1))
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        pg.insert_text((32, r.height - 14), footer_text, fontname=fr, fontsize=7.8, color=(0.30, 0.36, 0.46))
        pg.insert_text((r.width - 82, r.height - 14), f"Page {pi} of {tot}", fontname=fb, fontsize=7.8, color=(0.06, 0.16, 0.29))

    try:
        final_doc.subset_fonts()
    except Exception:
        pass
    tmp_out = pdf_path + ".compact.tmp.pdf"
    final_doc.save(tmp_out, garbage=4, deflate=True)
    final_doc.close()
    os.replace(tmp_out, pdf_path)
    if os.path.exists(cover_tmp):
        os.remove(cover_tmp)
    sz_mb = os.path.getsize(pdf_path) / (1024 * 1024)
    print(f"Rebuilt COMPACT {os.path.basename(pdf_path)}: {tot} pages, {sz_mb:.2f} MB ({len(bookmarks)-1} clickable sections)")


def _subset_cheat(cheat_path: str) -> None:
    d = pymupdf.open(cheat_path)
    try:
        d.subset_fonts()
    except Exception:
        pass
    tmp = cheat_path + ".sub.tmp.pdf"
    d.save(tmp, garbage=4, deflate=True)
    d.close()
    os.replace(tmp, cheat_path)
    print(f"Subsetted {os.path.basename(cheat_path)}: {os.path.getsize(cheat_path)/(1024*1024):.2f} MB")


def rebuild_all() -> None:
    os.makedirs(TEMP, exist_ok=True)

    # =========================================================================
    # 1. OPERATING SYSTEMS COMPACT EDITION (preserving all core p.3..57 & 236..240)
    # =========================================================================
    os_pdf = os.path.join(BPSC, "3.Operating_Systems", "OS_Notes.pdf")
    os_copy = os.path.join(TEMP, "OS_orig.pdf")
    pymupdf.open(os_pdf).save(os_copy)

    os_groups = [
        ("01. Intro, OS Types, Structure & Processes (25 Solved)", ["01", "02", "03", "04"], "Dual Mode, Kernel, PCB, States & fork()"),
        ("02. CPU Scheduling, Threads & IPC (25 Solved)", ["05", "06", "07"], "FCFS/SJF/SRTF/RR/HRRN, ULT/KLT & Pipes/Shm"),
        ("03. Synchronization, Deadlock & Memory Mgmt (25 Solved)", ["08", "09", "10", "11", "12"], "Semaphores, Banker's, Paging, TLB & Segmentation"),
        ("04. Virtual Memory, Files, Disk, RAID & Linux (25 Solved)", ["13", "14", "15", "16", "17", "18", "19", "20"], "Page Faults, Belady, Inodes, SCAN/RAID & CLI"),
    ]
    os_tb, os_mocks = _select_diverse_150(generate_parameterized_questions(2026), os_groups)
    os_jobs = []
    for i, ((t, bank), (_, _, sub)) in enumerate(zip(os_tb, os_groups), 1):
        os_jobs.append({
            "out_pdf": os.path.join(TEMP, f"os_mcq_{i}.pdf"),
            "module_label": f"24. TOPIC MCQs · BANK {i}/4", "pill": "25 SOLVED MCQs",
            "doc_title": t, "subtitle": sub, "body_html": _two_col_mcq_html(bank),
        })
    for m_i, mk in enumerate(os_mocks, 1):
        os_jobs.append({
            "out_pdf": os.path.join(TEMP, f"os_mock_{m_i}.pdf"),
            "module_label": f"25. MOCK TESTS · SET {m_i}/2", "pill": "25 EXAM MCQs",
            "doc_title": f"OS Mock Test {m_i:02d} — High-Yield Practice (25 MCQs)",
            "subtitle": "Balanced Conceptual, fork(), Scheduling, Banker's, Paging & Disk Practice with Verified Solutions",
            "body_html": _two_col_mcq_html(mk),
        })
    os_render(os_jobs, max_workers=4)

    os_slices = [
        ("01–04. Intro, OS Types, Structure & Process Mgmt", "IMP", os_copy, 2, 9),
        ("05. CPU Scheduling & 12 Verified Numericals (Gantt)", "IMP", os_copy, 9, 17),
        ("06–07. Threads, Multithreading & IPC", "HIGH", os_copy, 17, 19),
        ("08–09. Synchronization, Semaphores & Deadlock (Banker's)", "IMP", os_copy, 19, 25),
        ("10–13. Memory, Paging/TLB, Segmentation & Virtual Memory (35 Nums)", "IMP", os_copy, 25, 36),
        ("14–15. File Systems, Inodes, Disk Scheduling (15 Nums) & RAID", "IMP", os_copy, 36, 43),
        ("16–20. I/O, Security, Distributed, Virtualization & Linux CLI", "HIGH", os_copy, 43, 48),
        ("21. All 32 Essential OS Comparison Tables", "IMP", os_copy, 48, 50),
        ("22. 105 Solved + 100 Practice OS Numericals Compendium", "IMP", os_copy, 50, 56),
        ("23. BPSC TRE 1.0–3.0 OS PYQ Analysis & Priority Matrix", "IMP", os_copy, 56, 57),
        ("24A. Topic MCQs Bank 1/4: Intro, Types, Structure & Process", "IMP", os.path.join(TEMP, "os_mcq_1.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "os_mcq_1.pdf")))),
        ("24B. Topic MCQs Bank 2/4: Scheduling, Threads & IPC", "IMP", os.path.join(TEMP, "os_mcq_2.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "os_mcq_2.pdf")))),
        ("24C. Topic MCQs Bank 3/4: Sync, Deadlock, Memory & Paging", "IMP", os.path.join(TEMP, "os_mcq_3.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "os_mcq_3.pdf")))),
        ("24D. Topic MCQs Bank 4/4: VM, Files, Disk, RAID & Linux", "IMP", os.path.join(TEMP, "os_mcq_4.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "os_mcq_4.pdf")))),
        ("25A. OS Mock Test 01 — Foundation to Intermediate (25 Qs)", "IMP", os.path.join(TEMP, "os_mock_1.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "os_mock_1.pdf")))),
        ("25B. OS Mock Test 02 — BPSC TRE Exam Level (25 Qs)", "IMP", os.path.join(TEMP, "os_mock_2.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "os_mock_2.pdf")))),
        ("26–27. IMP Checklist, 1/3/7-Day Plans & Master Formula Handbook", "IMP", os_copy, 235, 237),
        ("28–29. All OS Visual Diagrams Compendium & Verified Sources", "HIGH", os_copy, 237, 240),
    ]
    _compact_toc_and_merge(
        "BPSC TRE 4.0 Operating Systems", "BPSC TRE 4.0 Computer Science  |  Exam Preparation  |  Rajkumar Sharma",
        os_pdf, [], os_slices, os_render,
        "All 21 Syllabus Units, 105+100 Solved/Practice Numericals, 32 Comparisons, 100 Topic MCQs, 50 Mock MCQs, Formulas & SVGs.",
    )

    # =========================================================================
    # 2. COMPUTER NETWORKS COMPACT EDITION (preserving all core p.3..38 & 195..202)
    # =========================================================================
    cn_pdf = os.path.join(BPSC, "4.Computer_Networks", "CN_Notes.pdf")
    cn_copy = os.path.join(TEMP, "CN_orig.pdf")
    pymupdf.open(cn_pdf).save(cn_copy)

    cn_groups = [
        ("01. Intro, Topologies, OSI, TCP/IP & Physical Layer (25 Solved)", ["01", "02", "03", "04", "05"], "Mesh Links, OSI 7-Layer, Line Coding, Nyquist & Shannon"),
        ("02. Data Link, CRC, Hamming, ARQ & MAC Protocols (25 Solved)", ["06", "07", "08"], "Bit Stuffing, CRC Mod-2, GBN/SR, ALOHA, CSMA & Ethernet"),
        ("03. Network Layer, Subnetting, CIDR & Routing (25 Solved)", ["09", "10", "11", "12"], "IPv4/IPv6, Subnetting, Fragmentation, Dijkstra, TCP & Congestion"),
        ("04. Application Ports, Security, Devices, SDN & CLI (25 Solved)", ["13", "14", "15", "16", "17", "18", "19", "20"], "HTTP/DNS/SMTP Ports, RSA/DH, Domains, 802.11, SDN & ping"),
    ]
    cn_tb, cn_mocks = _select_diverse_150(generate_cn_mcq_bank(2027), cn_groups)
    cn_jobs = []
    for i, ((t, bank), (_, _, sub)) in enumerate(zip(cn_tb, cn_groups), 1):
        cn_jobs.append({
            "out_pdf": os.path.join(TEMP, f"cn_mcq_{i}.pdf"),
            "module_label": f"24. TOPIC MCQs · BANK {i}/4", "pill": "25 SOLVED MCQs",
            "doc_title": t, "subtitle": sub, "body_html": _two_col_mcq_html(bank),
        })
    for m_i, mk in enumerate(cn_mocks, 1):
        cn_jobs.append({
            "out_pdf": os.path.join(TEMP, f"cn_mock_{m_i}.pdf"),
            "module_label": f"25. MOCK TESTS · SET {m_i}/2", "pill": "25 EXAM MCQs",
            "doc_title": f"CN Mock Test {m_i:02d} — BPSC TRE Practice (25 MCQs)",
            "subtitle": "Subnetting, Ports, OSI, CRC/Hamming, ALOHA, TCP/Congestion & Security with Solutions",
            "body_html": _two_col_mcq_html(mk),
        })
    cn_render(cn_jobs, max_workers=4)

    cn_slices = [
        ("01–04. Intro, Network Topologies (10 Nums), OSI & TCP/IP", "IMP", cn_copy, 2, 6),
        ("05–08. Physical (20 Nums), DLL/CRC/Hamming (25), MAC (15) & Ethernet", "IMP", cn_copy, 6, 12),
        ("09–10. IPv4/IPv6, Subnetting/Frag (40 Nums) & Routing (15 Nums)", "IMP", cn_copy, 12, 17),
        ("11–14. TCP/UDP (20), Congestion (15), App Layer & Security RSA/DH (10)", "IMP", cn_copy, 17, 24),
        ("15–20. Wireless, Devices/Domains (15), QoS (20), IEEE, SDN & CLI", "HIGH", cn_copy, 24, 29),
        ("21. All 40 Essential CN Comparison Tables", "IMP", cn_copy, 29, 31),
        ("22. 160 Solved + 100 Practice CN Numericals Compendium", "IMP", cn_copy, 31, 37),
        ("23. BPSC TRE 1.0–3.0 CN PYQ Analysis & Priority Matrix", "IMP", cn_copy, 37, 38),
        ("24A. Topic MCQs Bank 1/4: Intro, Topologies, OSI, TCP/IP & Physical", "IMP", os.path.join(TEMP, "cn_mcq_1.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "cn_mcq_1.pdf")))),
        ("24B. Topic MCQs Bank 2/4: Data Link, CRC, Hamming, MAC & Ethernet", "IMP", os.path.join(TEMP, "cn_mcq_2.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "cn_mcq_2.pdf")))),
        ("24C. Topic MCQs Bank 3/4: IPv4, Subnetting, Routing, TCP & Congestion", "IMP", os.path.join(TEMP, "cn_mcq_3.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "cn_mcq_3.pdf")))),
        ("24D. Topic MCQs Bank 4/4: Ports, Security, Wireless, Domains & CLI", "IMP", os.path.join(TEMP, "cn_mcq_4.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "cn_mcq_4.pdf")))),
        ("25A. CN Mock Test 01 — Foundation to Intermediate (25 Qs)", "IMP", os.path.join(TEMP, "cn_mock_1.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "cn_mock_1.pdf")))),
        ("25B. CN Mock Test 02 — BPSC TRE Exam Level (25 Qs)", "IMP", os.path.join(TEMP, "cn_mock_2.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "cn_mock_2.pdf")))),
        ("26–28. Revision Plans, Master Formulas & 25-Protocol Port Handbook", "IMP", cn_copy, 194, 198),
        ("29–30. All 28 Visual Diagrams Compendium & Verified Sources", "HIGH", cn_copy, 198, 202),
    ]
    _compact_toc_and_merge(
        "BPSC TRE 4.0 Computer Networks", "Computer Science  |  Exam Preparation  |  Rajkumar Sharma",
        cn_pdf, [], cn_slices, cn_render,
        "All 21 Syllabus Units, 160+100 Numericals, 25 Protocols/Ports, 40 Comparisons, 100 Topic MCQs, 50 Mock MCQs & 28 Diagrams.",
    )

    # =========================================================================
    # 3. DBMS COMPACT EDITION (down from 276 pages -> ~54 pages!)
    # =========================================================================
    dbms_pdf = os.path.join(BPSC, "5.Database_Management_System", "DBMS_Notes.pdf")
    dbms_copy = os.path.join(TEMP, "DBMS_orig.pdf")
    pymupdf.open(dbms_pdf).save(dbms_copy)

    dbms_groups = [
        ("01. Architecture, Data Models, ER & Relational Keys (25 Solved)", ["Intro_Arch", "Data_ER", "Rel_Keys"], "3-Schema, ER Mapping, Codd Rules & Super/Candidate Keys"),
        ("02. Relational Algebra, Calculus & SQL Queries (25 Solved)", ["RA_RC", "SQL"], "Division, Joins, WHERE/HAVING, TRUNCATE & Live SQLite Outputs"),
        ("03. FDs, Normalization, Transactions & Locking (25 Solved)", ["FD", "Norm", "Txn", "CC"], "Closures, 1NF–BCNF, ACID, Conflict Graph, Strict 2PL & Wait-Die"),
        ("04. Recovery, Blocking, B+ Trees, Hashing, Security & NoSQL (25 Solved)", ["Rec", "File", "Index_BTree", "Hash", "QP_Opt", "Sec_Dist_NoSQL"], "WAL UNDO/REDO, bfr, B+ Order, Extendible Hash & CAP/OLAP"),
    ]
    db_tb, db_mocks = _select_diverse_150(generate_dbms_mcq_bank(2028), dbms_groups)
    db_jobs = []
    for i, ((t, bank), (_, _, sub)) in enumerate(zip(db_tb, dbms_groups), 1):
        db_jobs.append({
            "out_pdf": os.path.join(TEMP, f"db_mcq_{i}.pdf"),
            "module_label": f"26. TOPIC MCQs · BANK {i}/4", "pill": "25 SOLVED MCQs",
            "doc_title": t, "subtitle": sub, "body_html": _two_col_mcq_html(bank),
        })
    for m_i, mk in enumerate(db_mocks, 1):
        db_jobs.append({
            "out_pdf": os.path.join(TEMP, f"db_mock_{m_i}.pdf"),
            "module_label": f"27. MOCK TESTS · SET {m_i}/2", "pill": "25 EXAM MCQs",
            "doc_title": f"DBMS Mock Test {m_i:02d} — BPSC TRE Practice (25 MCQs)",
            "subtitle": "Keys, ER Mapping, SQL, Normalization, Serializability, B+ Trees & NoSQL with Solutions",
            "body_html": _two_col_mcq_html(mk),
        })
    db_jobs.append({
        "out_pdf": os.path.join(TEMP, "db_refs.pdf"),
        "module_label": "30. VERIFIED SOURCES", "pill": "REFERENCES",
        "doc_title": "31. Verified DBMS Educational Platforms, Textbooks & Exam Sources",
        "subtitle": "Cross-Checked Standards, Official SQL Engines & Authoritative Academic References",
        "body_html": """<div class='sec-card'><div class='sec-hdr'><h2>Primary Educational &amp; Official DBMS References</h2></div>
        <table>
          <tr><th>Source Type</th><th>Platform / Textbook</th><th>URL / Scope</th></tr>
          <tr><td><strong>Tutorial Platforms</strong></td><td>GeeksforGeeks, W3Schools SQL, TutorialsPoint, Programiz, Gate Smashers</td><td><code>geeksforgeeks.org/dbms</code> · <code>w3schools.com/sql</code> · <code>tutorialspoint.com/dbms</code></td></tr>
          <tr><td><strong>Official DB Engines</strong></td><td>MySQL 8.0 · PostgreSQL · Oracle Database Documentation</td><td><code>dev.mysql.com/doc</code> · <code>postgresql.org/docs</code> · Verified SQLite3 live executions</td></tr>
          <tr><td><strong>Standard Textbooks</strong></td><td>Elmasri &amp; Navathe · Silberschatz, Korth &amp; Sudarshan</td><td>Canonical Normalization, B+ Tree Navathe Order, ARIES, Wait-Die &amp; Schedule theory</td></tr>
          <tr><td><strong>Official Exam</strong></td><td>BPSC TRE CS Syllabus &amp; Bihar STET Unit 6 (`Master_Syllabus.pdf`)</td><td>Aligned strictly to BPSC TRE Part III (`6/80` DBMS + `5/80` SQL) &amp; STET Unit 6</td></tr>
        </table></div>""",
    })
    dbms_render(db_jobs, max_workers=4)

    dbms_slices = [
        ("01–04. Syllabus Analysis, Intro to DBMS, 3-Schema & 9 Data Models", "IMP", dbms_copy, 2, 6),
        ("05–07. ER/EER Mapping (7 Systems), Relational Model, Codd Rules & Keys", "IMP", dbms_copy, 6, 9),
        ("08–09. Relational Algebra (Division/Joins) & Relational Calculus (TRC/DRC)", "IMP", dbms_copy, 9, 11),
        ("10. SQL Commands, Live SQLite Verified Outputs & 150 Solved SQL Queries", "IMP", dbms_copy, 11, 15),
        ("11–12. Functional Dependencies & Normalization + 50 Verified Problems", "IMP", dbms_copy, 15, 19),
        ("13–15. Transactions (ACID/Serializability), Concurrency (2PL) & WAL Recovery", "IMP", dbms_copy, 19, 22),
        ("16–19. File Org, B-Tree/B+ Tree (35 Nums), Hashing & Query Processing/Opt", "IMP", dbms_copy, 22, 26),
        ("20–23. DB Security, Distributed (2PC/CAP), NoSQL (BASE) & Data Warehouse OLAP", "MEDIUM", dbms_copy, 26, 30),
        ("24–25. 205 Verified Solved DBMS Numericals & BPSC TRE PYQ Analysis", "IMP", dbms_copy, 30, 35),
        ("26A. Topic MCQs Bank 1/4: Architecture, Models, ER & Database Keys", "IMP", os.path.join(TEMP, "db_mcq_1.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "db_mcq_1.pdf")))),
        ("26B. Topic MCQs Bank 2/4: Relational Algebra, Calculus & SQL", "IMP", os.path.join(TEMP, "db_mcq_2.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "db_mcq_2.pdf")))),
        ("26C. Topic MCQs Bank 3/4: FDs, Normalization, ACID & Concurrency", "IMP", os.path.join(TEMP, "db_mcq_3.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "db_mcq_3.pdf")))),
        ("26D. Topic MCQs Bank 4/4: Recovery, Blocking, B+ Tree, Hashing & NoSQL", "IMP", os.path.join(TEMP, "db_mcq_4.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "db_mcq_4.pdf")))),
        ("27A. DBMS Mock Test 01 — Foundation to Intermediate (25 Qs)", "IMP", os.path.join(TEMP, "db_mock_1.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "db_mock_1.pdf")))),
        ("27B. DBMS Mock Test 02 — BPSC TRE Exam Level (25 Qs)", "IMP", os.path.join(TEMP, "db_mock_2.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "db_mock_2.pdf")))),
        ("28–29. All 30 DBMS Comparison Tables, Last-Day Notes, Formulas & Diagrams", "IMP", dbms_copy, 272, 274),
        ("30–31. Top 100 High-Yield Important Questions & Verified References", "IMP", dbms_copy, 274, 276),
        ("32. Official Exam & Academic Reference Index", "LOW", os.path.join(TEMP, "db_refs.pdf"), 0, len(pymupdf.open(os.path.join(TEMP, "db_refs.pdf")))),
    ]
    _compact_toc_and_merge(
        "BPSC TRE 4.0 DBMS", "BPSC TRE 4.0 Computer Science  |  Exam Preparation  |  Rajkumar Sharma",
        dbms_pdf, [], dbms_slices, dbms_render,
        "All 23 Syllabus Chapters, 150 SQL Queries, 50 Norm Problems, 205 Numericals, 30 Comparisons, 100 Topic MCQs, 50 Mock MCQs & Top 100 Qs.",
    )

    # Subset Cheat Sheets too so file MB sizes stay sleek
    for ch in (
        os.path.join(BPSC, "3.Operating_Systems", "OS_Cheat.pdf"),
        os.path.join(BPSC, "4.Computer_Networks", "CN_Cheat.pdf"),
        os.path.join(BPSC, "5.Database_Management_System", "DBMS_Cheat.pdf"),
    ):
        _subset_cheat(ch)


if __name__ == "__main__":
    rebuild_all()
