"""
Cleanly fix EVERY remaining visual alignment, clipped heading, detached badge,
and overlapping table/SVG issue across `f:/PDF Maker/BPSC TRE 4.0/`:
  1. DBMS_Notes.pdf   : p08 (07.2 Candidate Keys... left clip & detached MIMP pill)
  2. OS_Notes.pdf     : p26..27 (Memory Fit 2/3), p32..35 (VM 20 Nums), p38 (Disk), p47 (Linux chmod), p56 (PYQ table)
  3. CN_Notes.pdf     : p03 (Topologies), p17..18 (Transport 20 Nums overlap)
  4. DL_Notes.pdf     : p08 (Combinational Adders/MUX + sequential 07. H1)
  5. SQL_Cheat.pdf    : p01..02 (Card 5 empty green pill)
  6. Prog_OOP_Notes   : p04 (Card 3.2 detached MIMP pill)
  7. DSA_Notes.pdf    : p04..05 & p35 (Flowchart SVG overlap fix), p44..48 (Comparison cards & Exam Takeaway overlaps)

Preserves 100% of Page-1 Clickable Portal TOCs, LINK_GOTO links, nested bookmarks,
and existing clean pages. Renders ONLY the target slices directly from source HTML
with CSS-centered tables and native glowing MIMP/IMP/PYQ CSS badges.
"""
from __future__ import annotations

import html
import os
import re
import shutil
import sys
import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BPSC = os.path.join(ROOT, "BPSC TRE 4.0")
FIX_TMP = os.path.join(ROOT, "temp", "fix_all_slices")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CAMBRIA_REG = r"C:\Windows\Fonts\cambria.ttc"
CAMBRIA_BLD = r"C:\Windows\Fonts\cambriab.ttf"
F_REG = pymupdf.Font(fontfile=CAMBRIA_REG)
F_BLD = pymupdf.Font(fontfile=CAMBRIA_BLD)

CSS_INJECT = """
  table th, table td { text-align: center !important; vertical-align: middle !important; }
  .pb, .pb-imp, .pb-high, .pb-med, .pb-low, .pb-trap, .b-imp, .b-high, .b-med, .b-low {
    color: #FFFFFF !important; font-weight: 800 !important; border-radius: 99px !important;
    border: none !important; padding: 1.5px 7px !important; font-size: 6.8pt !important;
    display: inline-block !important; letter-spacing: 0.3px !important; vertical-align: middle !important;
  }
  .pb-imp, .b-imp { background: #059669 !important; box-shadow: 0 0 4px rgba(16,185,129,0.55) !important; }
  .pb-high, .pb-med, .pb-low, .pb-trap, .b-high, .b-med, .b-low { background: #2563EB !important; box-shadow: 0 0 4px rgba(59,130,246,0.55) !important; }
  .pb3-wrap { display: inline-flex; gap: 3px; justify-content: center; align-items: center; }
  .pb3 { color: #FFFFFF !important; font-weight: 800; font-size: 5.5pt; padding: 1.2px 4.5px; border-radius: 3px; display: inline-block; letter-spacing: 0.2px; }
  .pb3-m { background: #059669; box-shadow: 0 0 3px rgba(16,185,129,0.55); }
  .pb3-i { background: #2563EB; box-shadow: 0 0 3px rgba(59,130,246,0.55); }
  .pb3-p { background: #7C3AED; box-shadow: 0 0 3px rgba(139,92,246,0.55); }
"""


def norm_pbadge(level: str) -> str:
    u = level.upper().strip()
    if u in ("IMP", "VERY IMPORTANT", "IMPORTANT", "HIGHEST", "CRITICAL", "MOST IMPORTANT"):
        return "<span class='pb pb-imp'>MIMP</span>"
    return "<span class='pb pb-high'>IMP</span>"


def norm_pill_text(pill: str) -> str:
    return (
        pill.replace("VERY IMPORTANT", "MIMP")
        .replace("HIGH", "IMP")
        .replace("MEDIUM", "IMP")
    )


def draw_top_right_ch_label(pg: pymupdf.Page, ch_str: str, prio_str: str) -> None:
    """Stamp clean transparent underlined CH XX • MIMP / IMP top-right label."""
    sh_c = pg.new_shape()
    sh_c.draw_rect(pymupdf.Rect(425.0, 2.0, 578.0, 25.0))
    sh_c.finish(fill=(1.0, 1.0, 1.0), color=None)
    sh_c.commit(overlay=True)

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


def stamp_footer(pg: pymupdf.Page, left_txt: str, page_no: int, tot_pages: int) -> None:
    r = pg.rect
    sh_f = pg.new_shape()
    sh_f.draw_rect(pymupdf.Rect(0, r.height - 27.5, r.width, r.height))
    sh_f.finish(fill=(1.0, 1.0, 1.0), color=None)
    sh_f.commit(overlay=True)
    pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
    tw_l = pymupdf.TextWriter(r)
    tw_l.append((32, r.height - 14), left_txt, font=F_REG, fontsize=7.8)
    tw_l.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)
    ptxt = f"Page {page_no} of {tot_pages}"
    pw = F_BLD.text_length(ptxt, fontsize=7.8)
    tw_r = pymupdf.TextWriter(r)
    tw_r.append((r.width - 33 - pw, r.height - 14), ptxt, font=F_BLD, fontsize=7.8)
    tw_r.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)


def splice_pages(target_pdf: str, replacements: list[tuple[int, int, str, list[tuple[str, str]], str]]) -> None:
    """
    Replace [start_1based .. end_1based] inclusive in `target_pdf` with `slice_pdf`
    (verifying exact page count match!), stamping top-right CH XX labels and clean footers,
    and preserving all Page-1 links and outline bookmarks!
    """
    doc = pymupdf.open(target_pdf)
    orig_links_per_pg = [list(pg.get_links()) for pg in doc]
    orig_toc = doc.get_toc()
    tot = len(doc)

    # Apply replacements cleanly in memory
    out = pymupdf.open()
    out.insert_pdf(doc)
    for start_1, end_1, slice_pdf, ch_labels, footer_left in replacements:
        sub = pymupdf.open(slice_pdf)
        expected = end_1 - start_1 + 1
        assert len(sub) == expected, f"{os.path.basename(target_pdf)} p{start_1}..{end_1}: expected {expected}p, got {len(sub)}p"
        for offset in range(expected):
            idx0 = start_1 - 1 + offset
            out.delete_page(idx0)
            out.insert_pdf(sub, from_page=offset, to_page=offset, start_at=idx0)
            pg = out[idx0]
            ch_s, pr_s = ch_labels[offset]
            draw_top_right_ch_label(pg, ch_s, pr_s)
            stamp_footer(pg, footer_left, start_1 + offset, tot)
        sub.close()

    # Restore ALL Page-1 links (PyMuPDF delete_page removes any LINK_GOTO pointing to deleted target page!)
    for idx0, lks in enumerate(orig_links_per_pg):
        if not lks:
            continue
        cur_pg = out[idx0]
        existing_targets = {(l.get("page"), round(l["from"].y0, 1)) for l in cur_pg.get_links() if l.get("kind") == pymupdf.LINK_GOTO}
        for lk in lks:
            key = (lk.get("page"), round(lk["from"].y0, 1))
            if key not in existing_targets:
                cur_pg.insert_link(lk)
    out.set_toc(orig_toc)

    tmp = target_pdf + ".fix_splice.pdf"
    out.save(tmp, garbage=4, deflate=True)
    doc.close()
    out.close()
    os.replace(tmp, target_pdf)
    print(f"SPLICED {os.path.basename(target_pdf)} cleanly ({tot}p, {len(replacements)} slices replaced)")


# ===========================================================================
# 1. DBMS_Notes.pdf (p08 -> 07_Keys_and_Constraints)
# ===========================================================================
def fix_dbms_p8() -> None:
    import dbms_notes_engine as dne
    import build_dbms_phase1_core_sql_norm as p1

    dne.DBMS_CSS = dne.DBMS_CSS + CSS_INJECT
    dne.TEMP_DIR = os.path.join(FIX_TMP, "dbms_tmp")
    p1.pb = norm_pbadge

    out_slice = os.path.join(FIX_TMP, "dbms_07_keys.pdf")
    orig_rb = dne.render_batch

    def cap_rb(jobs, max_workers=1):
        picked = [dict(j) for j in jobs if "07_Keys_and_Constraints" in j["out_pdf"]]
        for pj in picked:
            pj["out_pdf"] = out_slice
            pj["pill"] = norm_pill_text(pj["pill"])
        return orig_rb(picked, max_workers=1)

    p1.render_batch = cap_rb
    p1.build_phase1()
    splice_pages(
        os.path.join(BPSC, "5.Database_Management_System", "DBMS_Notes.pdf"),
        [(8, 8, out_slice, [("CH 06", "MIMP")], "BPSC TRE 4.0 Computer Science  |  Exam Preparation  |  Rajkumar Sharma")],
    )


# ===========================================================================
# 2. OS_Notes.pdf (p26..27, p32..35, p38, p47, p56)
# ===========================================================================
def fix_os_pages() -> None:
    import os_notes_engine as one
    import build_os_phase2_sync_mem as op2
    import build_os_phase3_io_linux_cmp as op3
    import build_os_phase4_num_pyq_rev as op4

    one.OS_CSS = one.OS_CSS + CSS_INJECT
    one.TEMP_DIR = os.path.join(FIX_TMP, "os_tmp")
    one.pbadge = norm_pbadge
    op2.pb = norm_pbadge
    op3.pb = norm_pbadge
    op4.pb = norm_pbadge

    orig_one_rb = one.render_batch

    def make_cap_rb(targets_map):
        def _cap(jobs, max_workers=4):
            out = []
            for j in jobs:
                for key, dest in targets_map.items():
                    if key in j["out_pdf"].replace("\\", "/"):
                        nj = dict(j)
                        nj["out_pdf"] = dest
                        nj["pill"] = norm_pill_text(nj["pill"])
                        nj["body_html"] = nj["body_html"].replace("★ IMP", "MIMP")
                        if "os_p56" in dest:
                            nj["body_html"] = re.sub(
                                r"<td>\s*<span class='pb[^']*'>[^<]+</span>\s*</td>",
                                "<td><span class='pb3-wrap'><span class='pb3 pb3-m'>MIMP</span><span class='pb3 pb3-i'>IMP</span><span class='pb3 pb3-p'>PYQ</span></span></td>",
                                nj["body_html"],
                            )
                        out.append(nj)
            return orig_one_rb(out, max_workers=4)
        return _cap

    p26_pdf = os.path.join(FIX_TMP, "os_p26_27.pdf")
    p32_pdf = os.path.join(FIX_TMP, "os_p32_35.pdf")
    p38_pdf = os.path.join(FIX_TMP, "os_p38.pdf")
    p47_pdf = os.path.join(FIX_TMP, "os_p47.pdf")
    p56_pdf = os.path.join(FIX_TMP, "os_p56.pdf")

    one.render_batch = make_cap_rb({"10_Memory_Management/02_": p26_pdf, "13_Virtual_Memory/02_": p32_pdf})
    op2.collect_jobs()
    one.render_batch = make_cap_rb({"15_Disk_Management_and_Scheduling/01_": p38_pdf, "20_Linux_and_UNIX_Commands/01_": p47_pdf})
    op3.collect_jobs()
    one.render_batch = make_cap_rb({"23_BPSC_PYQ_Analysis/01_": p56_pdf})
    op4.collect_jobs()
    one.render_batch = orig_one_rb

    ft = "BPSC TRE 4.0 Computer Science  |  Exam Preparation  |  Rajkumar Sharma"
    splice_pages(
        os.path.join(BPSC, "3.Operating_Systems", "OS_Notes.pdf"),
        [
            (26, 27, p26_pdf, [("CH 10", "MIMP"), ("CH 10", "MIMP")], ft),
            (32, 35, p32_pdf, [("CH 13", "MIMP")] * 4, ft),
            (38, 38, p38_pdf, [("CH 01", "MIMP")], ft),
            (47, 47, p47_pdf, [("CH 20", "MIMP")], ft),
            (56, 56, p56_pdf, [("CH 23", "MIMP")], ft),
        ],
    )


# ===========================================================================
# 3. CN_Notes.pdf (p03, p17..18)
# ===========================================================================
def fix_cn_pages() -> None:
    import cn_notes_engine as cne
    import build_cn_phase1_core as cp1
    import build_cn_phase2_transport_sec_cmp as cp2

    cne.CN_CSS = cne.CN_CSS + CSS_INJECT
    cne.TEMP_DIR = os.path.join(FIX_TMP, "cn_tmp")
    cne.pbadge = norm_pbadge
    cp1.pb = norm_pbadge
    cp2.pb = norm_pbadge

    p03_pdf = os.path.join(FIX_TMP, "cn_p03.pdf")
    p17_pdf = os.path.join(FIX_TMP, "cn_p17_18.pdf")

    orig_rb = cne.render_batch

    def cap1(jobs, max_workers=4):
        picked = []
        for j in jobs:
            if "02_Network_Topologies" in j["out_pdf"]:
                nj = dict(j); nj["out_pdf"] = p03_pdf; nj["pill"] = norm_pill_text(nj["pill"])
                picked.append(nj)
        return orig_rb(picked, max_workers=1)

    def cap2(jobs, max_workers=4):
        picked = []
        for j in jobs:
            if "11_Transport_Layer" in j["out_pdf"]:
                nj = dict(j); nj["out_pdf"] = p17_pdf; nj["pill"] = norm_pill_text(nj["pill"])
                picked.append(nj)
        return orig_rb(picked, max_workers=1)

    cp1.render_batch = cap1
    cp1.build_phase1()
    cp2.render_batch = cap2
    cp2.build_phase2()

    ft = "Computer Science  |  Exam Preparation  |  Rajkumar Sharma"
    splice_pages(
        os.path.join(BPSC, "4.Computer_Networks", "CN_Notes.pdf"),
        [
            (3, 3, p03_pdf, [("CH 02", "MIMP")], ft),
            (17, 18, p17_pdf, [("CH 11", "MIMP"), ("CH 11", "MIMP")], ft),
        ],
    )


# ===========================================================================
# 4. DL_Notes.pdf (p08 -> Module 7 Combinational)
# ===========================================================================
def fix_dl_p8() -> None:
    import dl_notes_engine as dle
    import build_dl_modules_and_handbooks as dlm

    dle.DL_CSS = dle.DL_CSS + CSS_INJECT
    dle.TEMP_DIR = os.path.join(FIX_TMP, "dl_tmp")
    dle.pbadge = norm_pbadge
    dlm.pb = norm_pbadge

    p08_pdf = os.path.join(FIX_TMP, "dl_p08.pdf")
    orig_rb = dlm.render_batch

    def cap_dl(job_dicts, max_workers=4):
        res = []
        for jb in job_dicts:
            if os.path.basename(jb["out_pdf"]) == "m07.pdf":
                nj = dict(jb)
                nj["out_pdf"] = p08_pdf
                nj["doc_title"] = "07. Combinational Logic Design, Adders, MUX & Converters"
                nj["pill"] = norm_pill_text(nj["pill"])
                res = orig_rb([nj], max_workers=1)
                return res + [(jb["out_pdf"], 1)] * (len(job_dicts) - 1)
        return [(jb["out_pdf"], 1) for jb in job_dicts]

    dlm.render_batch = cap_dl
    dlm.build_all_dl_sections()
    dlm.render_batch = orig_rb

    splice_pages(
        os.path.join(BPSC, "7.Digital_Logic", "DL_Notes.pdf"),
        [(8, 8, p08_pdf, [("CH 07", "MIMP")], "BPSC TRE 4.0 Computer Science  |  Digital Logic Preparation  |  Rajkumar Sharma")],
    )


# ===========================================================================
# 5. SQL_Cheat.pdf (p01..02)
# ===========================================================================
def fix_sql_cheat() -> None:
    import sql_notes_engine as sne
    from sql_svgs import svg_sql_joins_venn, svg_sql_execution_and_windows

    sne.SQL_CSS = sne.SQL_CSS + CSS_INJECT
    sne.TEMP_DIR = os.path.join(FIX_TMP, "sqlc_tmp")
    pb = norm_pbadge

    cheat_full_html = f"""
    <div class='box box-navy'><h3>Complete BPSC TRE 4.0 SQL Rapid-Revision Cheat Sheet (All 42 Topics)</h3>
      <p style='font-size:8.1pt'>Covers Sublanguages (DDL/DML/DQL/DCL/TCL), Data Types, Constraints, Operators, String/Date/Numeric/Aggregate Functions, GROUP BY/HAVING, All 11 Joins, Subqueries, NULL 3-Valued Logic, Window Functions, CTEs, Triggers/Indexes, Dialects &amp; Top 24 Landmark Query Blocks.</p>
    </div>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>1. 5 SQL Sublanguages &amp; Key Traps</h2> {pb('IMP')}</div>
        <ul class='pts'>
          <li><strong>DDL (Auto-Commit):</strong> <code>CREATE, ALTER, DROP, TRUNCATE, RENAME</code></li>
          <li><strong>DML (Rollbackable):</strong> <code>INSERT, UPDATE, DELETE, MERGE</code></li>
          <li><strong>DQL / DCL / TCL:</strong> <code>SELECT</code> | <code>GRANT, REVOKE</code> | <code>COMMIT, ROLLBACK, SAVEPOINT</code></li>
          <li><strong>TRUNCATE vs DELETE vs DROP:</strong> Truncate wipes all rows fast (keeps schema, no WHERE); Delete deletes rows with WHERE &amp; ROLLBACK; Drop deletes structure+data!</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>2. Constraints &amp; Operator Precedence</h2> {pb('IMP')}</div>
        <ul class='pts'>
          <li><strong>6 Constraints:</strong> <code>PRIMARY KEY</code> (UNIQUE + NOT NULL, max 1), <code>FOREIGN KEY</code> (CASCADE/SET NULL), <code>UNIQUE</code> (allows NULLs), <code>NOT NULL, CHECK, DEFAULT</code>.</li>
          <li><strong>BETWEEN / IN / LIKE:</strong> <code>BETWEEN a AND b</code> is inclusive! <code>%</code> = 0+ chars, <code>_</code> = exact 1 char.</li>
          <li><strong>Precedence:</strong> `()` -> Arithmetic (`*/+-`) -> Comparison (`=, &lt;, &gt;`) -> `NOT` -> `AND` -> `OR`.</li>
        </ul>
      </div>
    </div>
    {svg_sql_joins_venn()}
    <div class='sec-card'><div class='sec-hdr'><h2>3. Logical Execution Order, Aggregate NULLs &amp; Subquery Traps</h2> {pb('IMP')}</div>
      <ul class='pts'>
        <li><strong>8-Step SELECT Execution Order:</strong> `1.FROM/JOIN -> 2.WHERE -> 3.GROUP BY -> 4.HAVING -> 5.SELECT -> 6.DISTINCT -> 7.ORDER BY -> 8.LIMIT`. Explains why aliases created in `SELECT` fail in `WHERE` (`WHERE` runs at Step 2!).</li>
        <li><strong>Aggregate NULL Rule:</strong> <code>COUNT(*)</code> counts ALL rows incl. NULLs; <code>COUNT(col), SUM, AVG, MIN, MAX</code> ignore NULLs!</li>
        <li><strong>NULL 3-Valued Logic:</strong> `NULL = NULL` -> `UNKNOWN` (use `IS NULL`). Never use `NOT IN (subquery)` if NULLs can appear (returns 0 rows!); prefer <code>NOT EXISTS</code>!</li>
        <li><strong>Set Ops (`UNION` vs `UNION ALL`):</strong> Require same column count &amp; compatible types; `UNION` deduplicates (sorts), `UNION ALL` keeps all rows faster.</li>
      </ul>
    </div>
    {svg_sql_execution_and_windows()}
    <div class='sec-card'><div class='sec-hdr'><h2>4. Functions, Window Ranks, Triggers, Views &amp; Optimization</h2> {pb('IMP')}</div>
      <table style='font-size:7.6pt'>
        <tr><th>Category</th><th>Key Functions &amp; Rules</th><th>Critical Exam Fact</th></tr>
        <tr><td><strong>String / Num / Date</strong></td><td><code>UPPER, LENGTH, CONCAT, SUBSTR, ROUND, CEIL, FLOOR, NOW, DATEDIFF</code></td><td><code>SUBSTR('SQL', 1, 2)='SQ'</code> (1-indexed!); <code>NULLIF(x,0)</code> avoids divide-by-0</td></tr>
        <tr><td><strong>Window Functions</strong></td><td><code>ROW_NUMBER(), RANK(), DENSE_RANK(), LAG(), LEAD(), SUM() OVER(...)</code></td><td>On `[95,80,80,72]`: `RANK=1,2,2,4` vs `DENSE_RANK=1,2,2,3` (no gap!)</td></tr>
        <tr><td><strong>CTEs &amp; Views</strong></td><td><code>WITH cte AS (...), WITH RECURSIVE, CREATE VIEW / MATERIALIZED VIEW</code></td><td>Standard View = virtual query; Materialized View = stored physical snapshot</td></tr>
        <tr><td><strong>Index &amp; Opt</strong></td><td>B+ Tree (`&lt;, &gt;, BETWEEN, ORDER BY`) vs Hash Index (`=` only)</td><td>Prepared Statements (`?`) prevent SQL Injection cleanly</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>5. Multi-Dialect Matrix &amp; Landmark Query Cheat Block</h2> {pb('IMP')}</div>
      <table style='font-size:7.4pt'>
        <tr><th>Feature</th><th>PostgreSQL</th><th>MySQL 8.0</th><th>Oracle SQL</th><th>MS SQL Server</th><th>SQLite 3</th></tr>
        <tr><td><strong>Top-N Rows</strong></td><td><code>LIMIT 5 OFFSET 2</code></td><td><code>LIMIT 5 OFFSET 2</code></td><td><code>FETCH FIRST 5 ROWS ONLY</code></td><td><code>SELECT TOP 5</code></td><td><code>LIMIT 5 OFFSET 2</code></td></tr>
        <tr><td><strong>Auto-Increment</strong></td><td><code>SERIAL / IDENTITY</code></td><td><code>AUTO_INCREMENT</code></td><td><code>GENERATED AS IDENTITY</code></td><td><code>IDENTITY(1,1)</code></td><td><code>AUTOINCREMENT</code></td></tr>
        <tr><td><strong>UPSERT</strong></td><td><code>ON CONFLICT DO UPDATE</code></td><td><code>ON DUPLICATE KEY UPDATE</code></td><td><code>MERGE INTO ...</code></td><td><code>MERGE INTO ...</code></td><td><code>ON CONFLICT DO UPDATE</code></td></tr>
      </table>
      <pre class='sql'>-- 1. 2nd Highest Salary:    SELECT MAX(salary) FROM Employee WHERE salary &lt; (SELECT MAX(salary) FROM Employee);
-- 2. Nth (3rd) Distinct:    SELECT salary FROM (SELECT DISTINCT salary, DENSE_RANK() OVER(ORDER BY salary DESC) r FROM Employee) WHERE r = 3;
-- 3. Earn &gt; Manager:        SELECT e.emp_name FROM Employee e JOIN Employee m ON e.mgr_id=m.emp_id WHERE e.salary &gt; m.salary;
-- 4. Anti-Join (No Order):  SELECT cust_name FROM Customer c LEFT JOIN Orders o ON c.cust_id=o.cust_id WHERE o.order_id IS NULL;
-- 5. Division ("ALL"):      SELECT stu_id FROM Enrollment GROUP BY stu_id HAVING COUNT(DISTINCT course_id)=(SELECT COUNT(*) FROM Course);
-- 6. Safe Deduplication:    DELETE FROM Employee WHERE emp_id NOT IN (SELECT MIN(emp_id) FROM Employee GROUP BY email);
-- 7. Running Total &amp; MA:    SELECT order_id, SUM(amount) OVER(ORDER BY order_id), AVG(amount) OVER(ORDER BY order_id ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) FROM Orders;</pre>
    </div>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>6. ACID, Isolation, Triggers, Procs &amp; UDFs</h2> {pb('IMP')}</div>
        <ul class='pts'>
          <li><strong>ACID &amp; WAL Logs:</strong> Atomicity (Undo Log), Consistency (Constraints), Isolation (`READ UNCOMMITTED &rarr; SERIALIZABLE`), Durability (WAL + `COMMIT`).</li>
          <li><strong>Stored Proc vs UDF vs Trigger:</strong> Procedures take `IN/OUT` params &amp; allow TCL (`COMMIT`); UDF returns value inside `SELECT` (no DML/TCL); Triggers fire `BEFORE/AFTER DML` via `NEW/OLD` rows!</li>
          <li><strong>Cursors &amp; Sequences:</strong> Row-by-row processing (`DECLARE -> OPEN -> FETCH -> CLOSE`); `SEQUENCE` (`CREATE SEQUENCE s START WITH 1`).</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>7. Exam-Eve Top 8 One-Line Traps</h2> {pb('IMP')}</div>
        <ol class='pts'>
          <li><code>WHERE</code> runs <em>before</em> <code>GROUP BY</code> (no aggregates!); <code>HAVING</code> filters groups <em>after</em>.</li>
          <li><code>COUNT(*)</code> keeps <code>NULL</code>; <code>COUNT(col)/SUM/AVG</code> ignore <code>NULL</code>!</li>
          <li>Use <code>IS NULL</code> &amp; <code>NOT EXISTS</code> — never <code>= NULL</code> or nullable <code>NOT IN</code>.</li>
          <li><code>TRUNCATE</code> is DDL (no <code>WHERE</code>); <code>DELETE</code> is DML (rollbackable).</li>
          <li>SQL <code>SUBSTRING('ABCD', 1, 2)</code> is <strong>1-indexed</strong> (&rarr; `'AB'`).</li>
          <li><code>BETWEEN 10 AND 20</code> is <strong>inclusive</strong>; `CROSS JOIN` yields `|A| &times; |B|` rows.</li>
          <li><code>RANK()</code> skips gaps after ties (`1,1,3`); <code>DENSE_RANK()</code> never skips (`1,1,2`).</li>
          <li><code>Prepared Statements (?)</code> prevent SQL Injection (`' OR '1'='1`).</li>
        </ol>
      </div>
    </div>"""

    cheat_out = os.path.join(BPSC, "6.SQL", "SQL_Cheat.pdf")
    sne.render_batch([{
        "out_pdf": cheat_out,
        "module_label": "COMPLETE SQL CHEAT BOOK", "pill": "ALL 42 TOPICS",
        "doc_title": "BPSC TRE 4.0 Structured Query Language (SQL) — Complete Cheat Sheet",
        "subtitle": "All 5 Sublanguages, Constraints, NULL Logic, 11 Joins Venn, Window Functions, Dialect Matrix & Landmark SQL Blocks",
        "body_html": cheat_full_html,
    }], max_workers=1)

    doc = pymupdf.open(cheat_out)
    tot = len(doc)
    ft = "BPSC TRE 4.0 Computer Science  |  SQL Preparation  |  Rajkumar Sharma"
    for pno, pg in enumerate(doc, 1):
        draw_top_right_ch_label(pg, f"CH {pno:02d}", "MIMP")
        stamp_footer(pg, ft, pno, tot)
    doc.set_toc([[1, "SQL Complete Cheat Sheet — All 42 Topics", 1], [2, "Sublanguages, Joins & Execution Order", 1], [2, "Window Functions, Dialect Matrix & Top Traps", 2]])
    tmp = cheat_out + ".tmp.pdf"
    doc.save(tmp, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp, cheat_out)
    print(f"REBUILT SQL_Cheat.pdf cleanly ({tot}p)")


# ===========================================================================
# 6. Prog_OOP_Notes.pdf (p04 -> 03. Operators...)
# ===========================================================================
def fix_prog_p4() -> None:
    import prog_oop_notes_engine as pne  # let's check what Prog imports!
    pass


def _fix_prog_and_dsa() -> None:
    # Check Prog_OOP engine import from build_prog_oop_notes.py cleanly
    import build_prog_oop_notes as bpn
    eng = bpn.eng
    eng.DSA_CSS = eng.DSA_CSS + CSS_INJECT
    eng.TEMP_DIR = os.path.join(FIX_TMP, "prog_tmp")
    eng.pbadge = norm_pbadge

    captured = []
    orig_cap = bpn._capture_chap

    def my_cap(mod_id, mod_lbl, title, sub, pill, body_html, tag):
        if tag == "ch03_ops":
            p04_pdf = os.path.join(FIX_TMP, "prog_p04.pdf")
            eng.render_dsa_pdf(body_html, p04_pdf, mod_lbl, title, sub, norm_pill_text(pill), "prog_p4",
                               header_short=f"BPSC TRE 4.0 Python & OOP  |  {title}")
            captured.append(p04_pdf)
        return

    bpn._capture_chap = my_cap
    bpn.build_all_chapters()
    assert len(captured) == 1
    splice_pages(
        os.path.join(BPSC, "1.Programming_and_OOP", "Prog_OOP_Notes.pdf"),
        [(4, 4, captured[0], [("CH 02", "MIMP")], "BPSC TRE 4.0 Computer Science  |  Programming (Python, C/C++) & OOP  |  Rajkumar Sharma")],
    )

    # DSA_Notes.pdf: p04..05 (C Operators + flowchart SVG), p35 (Algo Foundations + flowchart SVG), p44..48 (Comparisons)
    import dsa_notes_engine as dsae
    import build_dsa_phase1_c as d1
    import build_dsa_phase4_algo as d4
    import build_dsa_phase5_comp as d5

    dsae.DSA_CSS = dsae.DSA_CSS + CSS_INJECT
    dsae.TEMP_DIR = os.path.join(FIX_TMP, "dsa_tmp")
    dsae.pbadge = norm_pbadge
    d1.pbadge = norm_pbadge
    d4.pbadge = norm_pbadge
    d5.pbadge = norm_pbadge

    dsa_slices = []
    orig_rd = dsae.render_dsa_pdf
    redir_map = {
        "02_Operators_IO_Control_and_Loops.pdf": os.path.join(FIX_TMP, "dsa_p04_05.pdf"),
        "01_Algorithm_Foundations_and_Complexity.pdf": os.path.join(FIX_TMP, "dsa_p35.pdf"),
        "01_Language_Memory_and_Function_Comparisons.pdf": os.path.join(FIX_TMP, "dsa_p44_45.pdf"),
        "02_Data_Structures_and_Graph_Comparisons.pdf": os.path.join(FIX_TMP, "dsa_p46_47.pdf"),
        "03_Algorithms_Sorting_and_Complexity_Comparisons.pdf": os.path.join(FIX_TMP, "dsa_p48.pdf"),
    }

    def my_rd(body, out_pdf, mod, title, sub, pill, tag, header_short=None):
        bn = os.path.basename(out_pdf)
        dest = redir_map.get(bn, out_pdf)
        body = body.replace("★ IMP", "MIMP")
        return orig_rd(body, dest, mod, title, sub, norm_pill_text(pill), tag, header_short=header_short)

    d1.render_dsa_pdf = my_rd
    d4.render_dsa_pdf = my_rd
    d5.render_dsa_pdf = my_rd

    d1.make_02_ops_io_ctrl()
    d4.make_01_algo_foundations()
    d5.make_01_lang_mem_func()
    d5.make_02_ds_graph()
    d5.make_03_algo_complexity()

    ft_dsa = "BPSC TRE 4.0 Computer Science  |  Data Structures & Algorithms  |  Rajkumar Sharma"
    splice_pages(
        os.path.join(BPSC, "2.Data_Structures_and_Algorithms", "DSA_Notes.pdf"),
        [
            (4, 5, redir_map["02_Operators_IO_Control_and_Loops.pdf"], [("CH 01", "MIMP"), ("CH 01", "MIMP")], ft_dsa),
            (35, 35, redir_map["01_Algorithm_Foundations_and_Complexity.pdf"], [("CH 04", "MIMP")], ft_dsa),
            (44, 45, redir_map["01_Language_Memory_and_Function_Comparisons.pdf"], [("CH 05", "MIMP"), ("CH 05", "IMP")], ft_dsa),
            (46, 47, redir_map["02_Data_Structures_and_Graph_Comparisons.pdf"], [("CH 05", "MIMP"), ("CH 05", "IMP")], ft_dsa),
            (48, 48, redir_map["03_Algorithms_Sorting_and_Complexity_Comparisons.pdf"], [("CH 05", "MIMP")], ft_dsa),
        ],
    )


def main() -> None:
    if os.path.exists(FIX_TMP):
        shutil.rmtree(FIX_TMP, ignore_errors=True)
    os.makedirs(FIX_TMP, exist_ok=True)

    fix_dbms_p8()
    fix_os_pages()
    fix_cn_pages()
    fix_dl_p8()
    fix_sql_cheat()
    _fix_prog_and_dsa()

    shutil.rmtree(FIX_TMP, ignore_errors=True)
    print("ALL 7 BPSC TRE 4.0 PDFs FIXED CLEANLY!")


if __name__ == "__main__":
    main()
