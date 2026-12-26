"""
Losslessly rebuild `BPSC TRE 4.0/5.Database_Management_System/DBMS_Notes.pdf` (51 pages)
directly from Phase 1 + Phase 2 + Compact Topic MCQs/Mocks HTML builders inside `temp/dbms_rebuild/`:
  - Preserves 100% of dark Navy-Cobalt-Teal banners and crisp SVG diagrams.
  - Inside-banner oval pills are natively rendered as translucent frosted-glass pills
    (`rgba(255,255,255,0.16)` with thin border) -> NO opaque dark-yellow pill overlay!
  - Top-right margin shows ONLY the clean transparent underlined `CH XX • MIMP` / `IMP`
    label on every page (1..51) -> NO extra yellow oval!
  - Applies `upgrade_bpsc_priority_badges` ONLY to body badges (y >= 62, skipping banner pills),
    then runs `format_bpsc_tables_badges_headers` (graphics=0), and attaches the 44-link
    2-column clickable Page-1 Syllabus Portal TOC + 68 nested bookmarks (`upgrade_dbms`).
"""
from __future__ import annotations

import os
import re
import shutil
import sys
import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REBUILD_ROOT = os.path.join(ROOT, "temp", "dbms_rebuild")
REBUILD_NOTES = os.path.join(REBUILD_ROOT, "Notes")
REBUILD_TEMP = os.path.join(REBUILD_ROOT, "tmp")
FINAL_DBMS = os.path.join(ROOT, "BPSC TRE 4.0", "5.Database_Management_System", "DBMS_Notes.pdf")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dbms_notes_engine as dne
import build_dbms_phase1_core_sql_norm as p1
import build_dbms_phase2_txn_storage_adv_num as p2
from dbms_question_bank import generate_dbms_mcq_bank
import rebuild_compact_os_cn_dbms as compact
import upgrade_bpsc_priority_badges as up_badges
import format_bpsc_tables_badges_headers as fmt_tbl
import upgrade_bpsc_notes_navigation as up_nav

CAMBRIA_REG = r"C:\Windows\Fonts\cambria.ttc"
CAMBRIA_BLD = r"C:\Windows\Fonts\cambriab.ttf"
F_REG = pymupdf.Font(fontfile=CAMBRIA_REG)
F_BLD = pymupdf.Font(fontfile=CAMBRIA_BLD)


def _norm_pill_text(pill: str) -> str:
    s = pill.replace("VERY IMPORTANT", "MIMP").replace("HIGH", "IMP").replace("MEDIUM", "IMP")
    if "HIGHEST" in pill:
        return pill  # e.g. CH 11 • HIGHEST PRIORITY stays clean frosted glass
    return s


def _pathed_render_batch(orig_fn):
    def _wrapped(jobs: list[dict], max_workers: int = 4):
        fixed_jobs = []
        for j in jobs:
            nj = dict(j)
            old_p = nj["out_pdf"]
            if old_p.startswith(REBUILD_NOTES):
                rel = os.path.relpath(old_p, REBUILD_NOTES)
            elif old_p.startswith(dne.NOTES_ROOT):
                rel = os.path.relpath(old_p, dne.NOTES_ROOT)
            else:
                rel = os.path.basename(old_p)
            nj["out_pdf"] = os.path.join(REBUILD_NOTES, rel)
            nj["pill"] = _norm_pill_text(nj.get("pill", ""))
            fixed_jobs.append(nj)
        return orig_fn(fixed_jobs, max_workers=max_workers)
    return _wrapped


def build_clean_dbms_pdf() -> None:
    if os.path.exists(REBUILD_ROOT):
        shutil.rmtree(REBUILD_ROOT, ignore_errors=True)
    os.makedirs(REBUILD_NOTES, exist_ok=True)
    os.makedirs(REBUILD_TEMP, exist_ok=True)

    # Redirect engines cleanly to REBUILD_ROOT
    orig_notes = dne.NOTES_ROOT
    dne.TEMP_DIR = REBUILD_TEMP
    wrapped_rb = _pathed_render_batch(dne.render_batch)
    p1.render_batch = wrapped_rb
    p2.render_batch = wrapped_rb
    compact.dbms_render = wrapped_rb

    # Redirect Phase 2 DBMS_References.md write path cleanly
    p2.NOTES_ROOT = REBUILD_NOTES

    print("1/5 Rendering Phase 1 (Ch 01-12)...")
    res1 = p1.build_phase1()
    print("2/5 Rendering Phase 2 (Ch 13-25, 28-30)...")
    res2 = p2.build_phase2()

    print("3/5 Rendering Compact MCQs (4x25), Mocks (2x25) & References...")
    dbms_groups = [
        ("01. Architecture, Data Models, ER & Relational Keys (25 Solved)", ["Intro_Arch", "Data_ER", "Rel_Keys"], "3-Schema, ER Mapping, Codd Rules & Super/Candidate Keys"),
        ("02. Relational Algebra, Calculus & SQL Queries (25 Solved)", ["RA_RC", "SQL"], "Division, Joins, WHERE/HAVING, TRUNCATE & Live SQLite Outputs"),
        ("03. FDs, Normalization, Transactions & Locking (25 Solved)", ["FD", "Norm", "Txn", "CC"], "Closures, 1NF–BCNF, ACID, Conflict Graph, Strict 2PL & Wait-Die"),
        ("04. Recovery, Blocking, B+ Trees, Hashing, Security & NoSQL (25 Solved)", ["Rec", "File", "Index_BTree", "Hash", "QP_Opt", "Sec_Dist_NoSQL"], "WAL UNDO/REDO, bfr, B+ Order, Extendible Hash & CAP/OLAP"),
    ]
    db_tb, db_mocks = compact._select_diverse_150(generate_dbms_mcq_bank(2028), dbms_groups)
    compact_jobs = []
    for i, ((t, bank), (_, _, sub)) in enumerate(zip(db_tb, dbms_groups), 1):
        compact_jobs.append({
            "out_pdf": os.path.join(REBUILD_NOTES, f"db_mcq_{i}.pdf"),
            "module_label": f"26. TOPIC MCQs · BANK {i}/4", "pill": "25 SOLVED MCQs",
            "doc_title": t, "subtitle": sub, "body_html": compact._two_col_mcq_html(bank),
        })
    for m_i, mk in enumerate(db_mocks, 1):
        compact_jobs.append({
            "out_pdf": os.path.join(REBUILD_NOTES, f"db_mock_{m_i}.pdf"),
            "module_label": f"27. MOCK TESTS · SET {m_i}/2", "pill": "25 EXAM MCQs",
            "doc_title": f"DBMS Mock Test {m_i:02d} — BPSC TRE Practice (25 MCQs)",
            "subtitle": "Keys, ER Mapping, SQL, Normalization, Serializability, B+ Trees & NoSQL with Solutions",
            "body_html": compact._two_col_mcq_html(mk),
        })
    compact_jobs.append({
        "out_pdf": os.path.join(REBUILD_NOTES, "db_refs.pdf"),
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
    compact_res = compact.dbms_render(compact_jobs, max_workers=4)

    # Assemble 51 pages in exact order:
    # placeholder p1 (will be replaced by Page-1 Portal TOC), then Phase 1 (01..12), Phase 2 (13..25),
    # 4 MCQ banks, 2 Mock tests, Phase 2 (28..30), and db_refs.
    p1_paths = [p for p, _ in res1]
    p2_ch13_25 = [p for p, _ in res2 if os.path.basename(os.path.dirname(p))[:2].isdigit() and int(os.path.basename(os.path.dirname(p))[:2]) <= 25]
    p2_ch28_30 = [p for p, _ in res2 if os.path.basename(os.path.dirname(p))[:2].isdigit() and int(os.path.basename(os.path.dirname(p))[:2]) >= 28]
    c_paths = [p for p, _ in compact_res]  # db_mcq_1..4, db_mock_1..2, db_refs

    ordered_files = p1_paths + p2_ch13_25 + c_paths[:-1] + p2_ch28_30 + [c_paths[-1]]

    merged = pymupdf.open()
    merged.new_page(width=594.96, height=841.92)  # Temp placeholder p1
    for fp in ordered_files:
        with pymupdf.open(fp) as sd:
            merged.insert_pdf(sd)

    tot = len(merged)
    print(f"4/5 Merged body count = {tot} pages (expected 51).")

    # Stamp consistent Page X of tot footer on pages 2..tot using clean white bottom cover strip
    for pno in range(2, tot + 1):
        pg = merged[pno - 1]
        r = pg.rect
        sh_f = pg.new_shape()
        sh_f.draw_rect(pymupdf.Rect(0, r.height - 27.5, r.width, r.height))
        sh_f.finish(fill=(1.0, 1.0, 1.0), color=None)
        sh_f.commit(overlay=True)
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        tw_l = pymupdf.TextWriter(r)
        tw_l.append((32, r.height - 14), "BPSC TRE 4.0 Computer Science  |  Exam Preparation  |  Rajkumar Sharma", font=F_REG, fontsize=7.8)
        tw_l.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)
        ptxt = f"Page {pno} of {tot}"
        pw = F_BLD.text_length(ptxt, fontsize=7.8)
        tw_r = pymupdf.TextWriter(r)
        tw_r.append((r.width - 33 - pw, r.height - 14), ptxt, font=F_BLD, fontsize=7.8)
        tw_r.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)

    stage1 = os.path.join(REBUILD_ROOT, "DBMS_stage1.pdf")
    merged.save(stage1, garbage=4, deflate=True)
    merged.close()

    # Apply Priority Badges ONLY to body badges (never touching transparent inside-banner ovals!)
    doc = pymupdf.open(stage1)
    g0 = getattr(pymupdf, "PDF_REDACT_LINE_ART_NONE", 0)
    im0 = getattr(pymupdf, "PDF_REDACT_IMAGE_NONE", 0)
    for pg in doc:
        drawings = pg.get_drawings()
        td = pg.get_text("dict")
        line_spans_list = [l["spans"] for b in td.get("blocks", []) for l in b.get("lines", []) if l.get("spans")]
        targets = []
        for sp_list in line_spans_list:
            i = 0
            while i < len(sp_list):
                s = sp_list[i]
                if s["bbox"][1] < 62.0:
                    i += 1
                    continue  # Preserve Chrome native frosted-glass oval pills inside banner!
                t_strip = s["text"].strip()
                merged_rects = [pymupdf.Rect(s["bbox"])]
                merged_txt = t_strip
                step = 1
                if t_strip == "★" and i + 1 < len(sp_list) and sp_list[i + 1]["text"].strip().upper() == "IMP":
                    s2 = sp_list[i + 1]
                    merged_rects.append(pymupdf.Rect(s2["bbox"]))
                    merged_txt = "IMP"
                    s_use = s2
                    step = 2
                else:
                    s_use = s
                lbl = up_badges.classify_badge(merged_txt, s_use["color"], s_use["size"])
                if lbl is not None:
                    union_r = pymupdf.Rect(merged_rects[0])
                    for mr in merged_rects[1:]:
                        union_r |= mr
                    pill_r, bg_f = up_badges.find_enclosing_bg_and_pill(drawings, union_r)
                    prev_x1 = sp_list[i - 1]["bbox"][2] if i > 0 and sp_list[i - 1]["text"].strip() else 28.0
                    next_x0 = sp_list[i + step]["bbox"][0] if (i + step) < len(sp_list) and sp_list[i + step]["text"].strip() else pg.rect.width - 28.0
                    targets.append((lbl, merged_rects, union_r, pill_r, bg_f, prev_x1, next_x0, s_use["size"]))
                    i += step
                    continue
                i += 1
        if targets:
            for _, t_rects, _, _, _, _, _, _ in targets:
                for tr in t_rects:
                    shrink = pymupdf.Rect(tr.x0 + 0.3, tr.y0 + 0.8, tr.x1 - 0.3, tr.y1 - 0.8)
                    if shrink.width > 0.5 and shrink.height > 0.5:
                        pg.add_redact_annot(shrink, fill=None)
            pg.apply_redactions(images=im0, graphics=g0)
            pg.insert_font(fontname="CamBadgeB", fontfile=CAMBRIA_BLD)
            for lbl, _, union_r, pill_r, bg_f, prev_x1, next_x0, orig_sz in targets:
                base_r = pill_r if pill_r is not None else pymupdf.Rect(union_r.x0 - 3, union_r.y0 - 1.5, union_r.x1 + 3, union_r.y1 + 1.5)
                sh_clr = pg.new_shape()
                sh_clr.draw_rect(pymupdf.Rect(base_r.x0 - 0.6, base_r.y0 - 0.6, base_r.x1 + 0.6, base_r.y1 + 0.6))
                sh_clr.finish(fill=bg_f, color=None)
                sh_clr.commit()
                fs = max(6.2, min(7.1, orig_sz * 0.96))
                tw = F_BLD.text_length(lbl, fontsize=fs)
                pw = tw + 8.4
                max_avail = (next_x0 - 1.5) - (prev_x1 + 1.5)
                if pw > max_avail and max_avail > 12:
                    fs = max(5.2, fs * ((max_avail - 4.0) / max(1.0, tw)))
                    tw = F_BLD.text_length(lbl, fontsize=fs)
                    pw = min(max_avail, tw + 4.0)
                cx = (base_r.x0 + base_r.x1) / 2.0
                x0, x1 = cx - pw / 2.0, cx + pw / 2.0
                if x0 < prev_x1 + 1.2:
                    sft = (prev_x1 + 1.2) - x0; x0 += sft; x1 += sft
                if x1 > next_x0 - 1.2:
                    sft = x1 - (next_x0 - 1.2); x0 -= sft; x1 -= sft
                cy = (base_r.y0 + base_r.y1) / 2.0
                ph = max(10.8, min(13.0, base_r.height))
                new_r = pymupdf.Rect(x0, cy - ph / 2.0, x1, cy + ph / 2.0)
                fc = up_badges.EMERALD_FILL if lbl == "MIMP" else up_badges.BLUE_FILL
                gc = up_badges.EMERALD_GLOW if lbl == "MIMP" else up_badges.BLUE_GLOW
                for ex, ey, op in [(2.1, 1.7, 0.16), (1.0, 0.85, 0.28)]:
                    sh_g = pg.new_shape()
                    sh_g.draw_rect(pymupdf.Rect(new_r.x0 - ex, new_r.y0 - ey, new_r.x1 + ex, new_r.y1 + ey), radius=0.40)
                    sh_g.finish(fill=gc, fill_opacity=op, color=None)
                    sh_g.commit()
                sh_p = pg.new_shape()
                sh_p.draw_rect(new_r, radius=0.38)
                sh_p.finish(fill=fc, color=gc, width=0.5)
                sh_p.commit()
                pg.insert_text(((new_r.x0 + new_r.x1 - tw) / 2.0, cy + fs * 0.34), lbl, fontname="CamBadgeB", fontsize=fs, color=(1, 1, 1))
    stage2 = os.path.join(REBUILD_ROOT, "DBMS_stage2.pdf")
    doc.save(stage2, garbage=4, deflate=True)
    doc.close()

    print("5/5 Applying MIMP IMP PYQ tables, transparent top-right CH XX labels & Page-1 Portal TOC...")
    fmt_tbl.process_pdf(stage2, FINAL_DBMS)

    # Replace fmt_tbl's dark top-right capsule pill on Pages 2..51 with the clean transparent
    # underlined CH XX • MIMP / IMP label (matching Page 1, Turn 79, and all other subjects)
    doc_tr = pymupdf.open(FINAL_DBMS)
    for pno in range(2, len(doc_tr) + 1):
        pg = doc_tr[pno - 1]
        # Extract what fmt_tbl placed in top-right (CH XX + MIMP/IMP) OR read banner .pill for exact CH XX
        tr_raw = " ".join(
            s["text"].replace("\xa0", " ").strip()
            for b in pg.get_text("dict").get("blocks", []) if b.get("type") == 0
            for l in b.get("lines", []) if l["bbox"][1] < 25.0 and l["bbox"][0] >= 440.0
            for s in l.get("spans", [])
        )
        ch_m = re.search(r"(CH\s*\d+)", tr_raw, re.I)
        pr_m = re.search(r"\b(MIMP|IMP)\b", tr_raw, re.I)
        ch_str = re.sub(r"\s+", " ", ch_m.group(1).upper()) if ch_m else f"CH {min(pno, 31):02d}"
        prio_str = pr_m.group(1).upper() if pr_m else "MIMP"

        # Prefer exact CH/priority inside banner pill if present (e.g. p10 has CH 08 • IMP)
        banner_pill = " ".join(
            s["text"].replace("\xa0", " ").strip()
            for b in pg.get_text("dict").get("blocks", []) if b.get("type") == 0
            for l in b.get("lines", []) if 40.0 <= l["bbox"][1] <= 58.0 and l["bbox"][0] > 400.0
            for s in l.get("spans", [])
        )
        bp_m = re.search(r"(CH\s*\d+)\s*[•·]\s*(MIMP|IMP)", banner_pill, re.I)
        if bp_m:
            ch_str = re.sub(r"\s+", " ", bp_m.group(1).upper())
            prio_str = bp_m.group(2).upper()

        # Paint clean white margin over old dark capsule (zero apply_redactions near SVGs!)
        sh_cov = pg.new_shape()
        sh_cov.draw_rect(pymupdf.Rect(485.0, 3.0, 575.0, 25.5))
        sh_cov.finish(fill=(1.0, 1.0, 1.0), color=None)
        sh_cov.commit(overlay=True)

        fs = 8.4
        dot_str = " • "
        w_ch = F_BLD.text_length(ch_str, fontsize=fs)
        w_dot = F_BLD.text_length(dot_str, fontsize=fs)
        w_pr = F_BLD.text_length(prio_str, fontsize=fs)
        x1 = 562.0
        x0 = x1 - (w_ch + w_dot + w_pr)
        cy = 18.8

        t1 = pymupdf.TextWriter(pg.rect); t1.append((x0, cy), ch_str, font=F_BLD, fontsize=fs)
        t1.write_text(pg, color=(15/255, 41/255, 74/255), overlay=True)
        t2 = pymupdf.TextWriter(pg.rect); t2.append((x0 + w_ch, cy), dot_str, font=F_BLD, fontsize=fs)
        t2.write_text(pg, color=(13/255, 148/255, 136/255), overlay=True)
        pcol = (5/255, 150/255, 105/255) if prio_str == "MIMP" else (37/255, 99/255, 235/255)
        t3 = pymupdf.TextWriter(pg.rect); t3.append((x0 + w_ch + w_dot, cy), prio_str, font=F_BLD, fontsize=fs)
        t3.write_text(pg, color=pcol, overlay=True)

        spx = x0 + w_ch + w_dot * 0.5
        pg.draw_line((x0, 21.8), (spx - 0.5, 21.8), color=(3/255, 105/255, 161/255), width=0.8)
        pg.draw_line((spx + 0.5, 21.8), (x1, 21.8), color=pcol, width=0.8)

    tr_tmp = FINAL_DBMS + ".tr_tmp.pdf"
    doc_tr.save(tr_tmp, garbage=4, deflate=True)
    doc_tr.close()
    os.replace(tr_tmp, FINAL_DBMS)

    st = up_nav.upgrade_dbms()
    print(f"DONE DBMS_Notes.pdf -> pages={st['pages']}, p1_links={st['p1_links']}, toc={st['toc']}")

    dne.NOTES_ROOT = orig_notes
    shutil.rmtree(REBUILD_ROOT, ignore_errors=True)


if __name__ == "__main__":
    build_clean_dbms_pdf()
