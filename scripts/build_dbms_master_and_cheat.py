"""Master Consolidator for BPSC TRE 4.0 DBMS:
1. DBMS_Notes.pdf (consolidated master handbook with Page-1 clickable LINK_GOTO TOC + Outline Bookmarks)
2. DBMS_Cheat.pdf (concise rapid-revision handbook covering Ch 01–23, 30 comparisons, SQL cheats, Formulas & SVGs)
3. Notes/MASTER_INDEX.pdf (clickable links to all 30 folders & every PDF)
4. Notes/PROJECT_PROGRESS.md
"""
from __future__ import annotations
import html
import os
import sys
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbms_notes_engine import DBMS_ROOT, NOTES_ROOT, TEMP_DIR, render_batch, pbadge, _uri
from dbms_svgs import (
    svg_3schema_and_3tier,
    svg_data_models_and_er,
    svg_rel_norm_and_txn,
    svg_precedence_waitfor_2pl,
    svg_btree_and_extendible_hashing,
)

FOLDER_META = [
    ("01_Syllabus_and_Exam_Analysis", "TRE 6/80 Qs + STET 5M Weightage, Priority Matrix & 5-Option Strategy", "IMP"),
    ("02_Introduction_to_DBMS", "Data vs Info, DBMS vs File System, DBMS vs RDBMS & DB Users/DBA", "IMP"),
    ("03_Database_Architecture", "ANSI-SPARC 3-Schema, Physical/Logical Independence, 1/2/3-Tier, DDL/DML/TCL", "IMP"),
    ("04_Data_Models", "Hierarchical, Network, Relational, ER, OO, Object-Rel, Doc & Graph", "HIGH"),
    ("05_ER_Model", "Strong/Weak Entities, 6 Attributes, EER, 7 Real Systems & Relational Mapping", "IMP"),
    ("06_Relational_Model", "Tuples, Degree/Cardinality, NULLs, Integrity Rules & Codd's 12 Rules", "IMP"),
    ("07_Keys_and_Constraints", "All 13 Key Concepts on Student Table + 15 Key Counting Numericals", "IMP"),
    ("08_Relational_Algebra", "Operators, Joins, Division R/S, Cardinalities & SQL-to-RA", "IMP"),
    ("09_Relational_Calculus", "TRC & DRC, Bound/Free Variables, Existential/Universal & Safety", "HIGH"),
    ("10_SQL", "Live Verified Queries, Commands, Joins, Windows + 150 Solved SQL Queries", "IMP"),
    ("11_Functional_Dependencies", "Armstrong's 6 Axioms, Attribute Closure X+, Minimal Cover & Proofs", "IMP"),
    ("12_Normalization", "Anomalies, 1NF–6NF, Lossless & FD Preservation + 50 Verified Problems", "IMP"),
    ("13_Transaction_Management", "ACID, 5 States, Precedence Graph Conflict & View Serializability", "IMP"),
    ("14_Concurrency_Control", "Anomalies, S/X Locks, 2PL, Timestamps, Thomas Rule, Wait-Die/Wound-Wait & MVCC", "IMP"),
    ("15_Database_Recovery", "WAL Log, UNDO/REDO, Deferred vs Immediate, Checkpoints, Shadow Paging & ARIES", "HIGH"),
    ("16_File_Organization", "Disk Blocks, Blocking Factor (bfr), Spanned vs Unspanned & Access Time", "HIGH"),
    ("17_Indexing_and_Hashing", "Dense/Sparse, B-Tree & B+ Tree Orders/Heights & Extendible Hashing", "IMP"),
    ("18_Query_Processing", "External Merge Sort & Nested-Loop/Hash/Sort-Merge Join I/O Costs", "HIGH"),
    ("19_Query_Optimization", "Heuristic Selection/Projection Pushdown, Trees & Cost Selectivity", "HIGH"),
    ("20_Database_Security", "DAC/MAC/RBAC, GRANT/REVOKE, SQL Injection & Prepared Statements", "MEDIUM"),
    ("21_Distributed_Databases", "Horizontal/Vertical Fragmentation, 2PC vs 3PC & Brewer's CAP Theorem", "MEDIUM"),
    ("22_NoSQL_Databases", "Key-Value (Redis), Document (Mongo), Column (Cassandra), Graph (Neo4j) & BASE", "MEDIUM"),
    ("23_Advanced_DBMS", "Data Warehouse, OLTP vs OLAP, Star/Snowflake Schemas & 5 OLAP Operations", "MEDIUM"),
    ("24_Solved_Numericals", "205 Programmatically Verified DBMS Numerical & Analytical Problems", "IMP"),
    ("25_Previous_Year_Questions", "BPSC TRE 1.0–3.0 Concept Frequency, Competitive PYQs & 5-Option Traps", "IMP"),
    ("26_Practice_MCQs", "1,060 Unique Topic-Wise Solved MCQs Distributed Across All 15 Units", "IMP"),
    ("27_Mock_Tests", "10 Full-Length Mock Tests (1,000 Unique Qs, 90 Min, Separate Keys)", "IMP"),
    ("28_Quick_Revision", "All 30 Essential DBMS Comparison Tables & Last-Day Revision Checklist", "IMP"),
    ("29_Formula_Sheet", "Complete Formula Bounds Sheet & Visual Diagrams Compendium", "IMP"),
    ("30_Important_Questions", "Top 100 High-Yield BPSC TRE DBMS Questions & Reference List", "IMP"),
]


def _count_pages(pdf_path: str) -> int:
    try:
        with pymupdf.open(pdf_path) as d:
            return len(d)
    except Exception:
        return 0


def build_consolidated_dbms_notes() -> None:
    """Merge ALL 30 folders (01..30 incl. 1,080 MCQs & 10x100 Mocks) into DBMS_Notes.pdf."""
    source_docs: list[tuple[int, str, str, str]] = []
    sec_i = 1
    for folder, _, prio in FOLDER_META:
        fpath = os.path.join(NOTES_ROOT, folder)
        if not os.path.isdir(fpath):
            continue
        for fn in sorted(f for f in os.listdir(fpath) if f.lower().endswith(".pdf")):
            clean_name = fn.replace(".pdf", "").replace("_", " ")
            source_docs.append((sec_i, f"{folder[:2]}: {clean_name}", prio, os.path.join(fpath, fn)))
            sec_i += 1

    merged_body = pymupdf.open()
    entries: list[tuple[int, str, str, int, int]] = []
    cur_pg = 0
    for idx, label, prio, spath in source_docs:
        with pymupdf.open(spath) as sd:
            cnt = len(sd)
            merged_body.insert_pdf(sd)
        entries.append((idx, label, prio, cur_pg, cnt))
        cur_pg += cnt

    def _render_toc(toc_cnt: int) -> str:
        trs = []
        for idx, label, prio, st, cnt in entries:
            actual_pg = toc_cnt + st + 1
            anchor_id = f"[SEC-{idx:02d}]"
            trs.append(
                f"<tr><td style='width:34px'><strong>{idx:02d}</strong></td>"
                f"<td><span style='color:#0F294A;font-weight:700'>{html.escape(anchor_id)} {html.escape(label[:68])}</span></td>"
                f"<td style='width:54px'>{pbadge(prio)}</td>"
                f"<td style='width:42px;text-align:center'><strong>{cnt}p</strong></td>"
                f"<td style='width:50px;text-align:right;color:#0369A1;font-weight:700'>p. {actual_pg}</td></tr>"
            )
        return f"""
        <div class='box box-navy'>
          <h3>Master Consolidated Edition — How to Use This Handbook</h3>
          <p style='font-size:8.4pt'>Self-contained master book unifying all <strong>23 Syllabus Modules</strong>, <strong>150 Solved SQL Queries</strong>, <strong>50 Verified Normalization Problems</strong>, <strong>205 Solved Numericals</strong>, <strong>1,080 Topic-Wise Solved MCQs</strong>, <strong>10 Full-Length Mock Tests (1,000 Qs)</strong>, <strong>30 Comparison Tables</strong>, and <strong>Top 100 Important Questions</strong>. Click any row below to jump directly.</p>
        </div>
        <div class='sec-card' style='break-inside:auto'>
          <div class='sec-hdr'><h2>Table of Contents — Click Any Unit to Jump Directly</h2></div>
          <table style='font-size:7.6pt;break-inside:auto'>
            <tr><th>#</th><th>Module / Section Title (Click to Jump)</th><th>Priority</th><th>Pages</th><th>Page No.</th></tr>
            {"".join(trs)}
          </table>
        </div>"""

    cover_tmp = os.path.join(TEMP_DIR, "_dbms_notes_cover.pdf")
    render_batch([{
        "out_pdf": cover_tmp,
        "module_label": "CONSOLIDATED MASTER BOOK",
        "pill": "UNITS 01–30",
        "doc_title": "BPSC TRE 4.0 DBMS — Master Study Notes",
        "subtitle": "Complete Syllabus (01–23), 150 SQL Queries, 50 Norm Problems, 205 Solved Numericals, Formulas & PYQ Guide",
        "body_html": _render_toc(2),
    }], max_workers=1)
    with pymupdf.open(cover_tmp) as cd_chk:
        toc_cnt = len(cd_chk)

    render_batch([{
        "out_pdf": cover_tmp,
        "module_label": "CONSOLIDATED MASTER BOOK",
        "pill": f"{toc_cnt + cur_pg} PAGES",
        "doc_title": "BPSC TRE 4.0 DBMS — Master Study Notes",
        "subtitle": "Complete Syllabus (01–23), 150 SQL Queries, 50 Norm Problems, 205 Solved Numericals, Formulas & PYQ Guide",
        "body_html": _render_toc(toc_cnt),
    }], max_workers=1)

    final_doc = pymupdf.open(cover_tmp)
    final_doc.insert_pdf(merged_body)
    merged_body.close()

    bookmarks = [[1, "Table of Contents & Study Guide", 1]]
    for idx, label, prio, st, cnt in entries:
        target_0 = toc_cnt + st
        anchor_id = f"[SEC-{idx:02d}]"
        bookmarks.append([1, f"{label[:72]} (p. {target_0+1})", target_0 + 1])
        for p_i in range(toc_cnt):
            pg = final_doc[p_i]
            hits = pg.search_for(anchor_id)
            if hits:
                rect = hits[0]
                full_row_rect = pymupdf.Rect(30, rect.y0 - 2, pg.rect.width - 30, rect.y1 + 2)
                pg.insert_link({"kind": pymupdf.LINK_GOTO, "from": full_row_rect, "page": target_0, "to": pymupdf.Point(0, 0)})
                break

    final_doc.set_toc(bookmarks)

    tot = len(final_doc)
    reg_p = r"C:\Windows\Fonts\cambria.ttc"
    bld_p = r"C:\Windows\Fonts\cambriab.ttf"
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
        pg.insert_text((32, r.height - 14), "BPSC TRE 4.0 Computer Science  |  Exam Preparation  |  Rajkumar Sharma", fontname=fr, fontsize=7.8, color=(0.30, 0.36, 0.46))
        pg.insert_text((r.width - 85, r.height - 14), f"Page {pi} of {tot}", fontname=fb, fontsize=7.8, color=(0.06, 0.16, 0.29))

    out_notes = os.path.join(DBMS_ROOT, "DBMS_Notes.pdf")
    tmp_save = out_notes + ".tmp.pdf"
    final_doc.save(tmp_save, garbage=4, deflate=True)
    final_doc.close()
    os.replace(tmp_save, out_notes)
    if os.path.exists(cover_tmp):
        os.remove(cover_tmp)
    print(f"Consolidated DBMS_Notes.pdf -> {tot} pages ({len(bookmarks)} clickable TOC rows + bookmarks)")


def build_dbms_cheat_sheet() -> None:
    """Concise Rapid-Revision DBMS Cheat Sheet covering Chapters 01–23, Keys, SQL, 30 Comparisons, Formulas & SVGs."""
    cheat_html = f"""
    <div class='box box-navy'>
      <h3>BPSC TRE 4.0 DBMS Rapid-Revision Cheat Sheet (All 23 Chapters Covered)</h3>
      <p style='font-size:8.2pt'>Focus revision on {pbadge('IMP')} formulas, key counting, Normalization hierarchy, SQL execution/NULL rules, ACID/2PL &amp; B+ Tree rules.</p>
    </div>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>02–04. Intro, 3-Schema &amp; Models</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>DBMS vs RDBMS:</strong> Flat files/tree links vs 2D Tables + Codd 12 Rules + Foreign Keys + Multi-user ACID.</li>
          <li><strong>3 Levels:</strong> External (Views) · Conceptual (Logical tables) · Internal (B+ tree files). <strong>Physical Indep</strong> = storage changes safely; <strong>Logical Indep</strong> = conceptual change spares Views.</li>
          <li><strong>SQL Languages:</strong> <strong>DDL</strong> (`CREATE/ALTER/DROP/TRUNCATE`), <strong>DML</strong> (`INSERT/UPDATE/DELETE`), <strong>DQL</strong> (`SELECT`), <strong>DCL</strong> (`GRANT/REVOKE`), <strong>TCL</strong> (`COMMIT/ROLLBACK/SAVEPOINT`).</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>05–07. ER Model, Codd Rules &amp; Keys</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>ER Conversion:</strong> Strong=1 tbl; Weak (Double Rect)=Owner PK + Partial; M:N = <strong>Separate Table</strong>; Multivalued = <strong>Separate Table</strong>; 1:N merges into N-side FK!</li>
          <li><strong>Integrity Rules:</strong> Entity (NO NULL in PK!) · Referential (FK matches parent PK or is NULL!).</li>
          <li><strong>Keys &amp; Counting:</strong> Super Keys for `n` attrs &amp; 1 CK of size `k` = <strong><code>2^(n-k)</code></strong>. Prime Attr = in &gt;=1 CK.</li>
        </ul>
      </div>
    </div>
    <div class='svg-box'>{svg_3schema_and_3tier()}{svg_data_models_and_er()}</div>

    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>08–10. RA, Calculus &amp; SQL Traps</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>RA Ops:</strong> `σ` rows, `π` cols (auto-dedup!), `÷` FOR-ALL queries! `|R × S| = |R|·|S|`. Calculus (TRC/DRC) is declarative; must be <strong>Safe</strong>.</li>
          <li><strong>SQL Exec Order:</strong> <code>FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT</code>.</li>
          <li><strong>Traps:</strong> <code>COUNT(*)</code> includes NULLs, <code>COUNT(col)</code> skips NULLs! Use <code>IS NULL</code> (never `= NULL`). <code>TRUNCATE</code> DDL keeps empty schema; <code>DROP</code> kills schema; <code>DELETE</code> DML is rollbackable.</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>11–12. FDs &amp; Normalization (1NF–BCNF)</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>Armstrong:</strong> Reflexivity (`Y⊆X`), Augmentation (`XZ→YZ`), Transitivity. Closure `X+` finds all CKs!</li>
          <li><strong>Ladder:</strong> <strong>1NF</strong> (atomic) → <strong>2NF</strong> (no Partial Dep on proper CK subset) → <strong>3NF</strong> (LHS=SK OR RHS=Prime) → <strong>BCNF</strong> (ALL LHS = Super Key!) → <strong>4NF</strong> (MVD) → <strong>5NF</strong> (Join Dep).</li>
          <li><strong>Decomposition Theorems:</strong> 3NF ALWAYS achieves Lossless + Dep Preserving; BCNF ALWAYS guarantees Lossless but may drop FDs. 2-attr `R(AB)` = Always BCNF!</li>
        </ul>
      </div>
    </div>
    <div class='svg-box'>{svg_rel_norm_and_txn()}</div>

    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>13–15. ACID, 2PL, Wait-Die &amp; WAL</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>ACID &amp; Schedules:</strong> Strict ⊂ Cascadeless ⊂ Recoverable. Conflict Serializability = Acyclic Precedence Graph. Blind Write needed for extra View-Serializable schedules!</li>
          <li><strong>Concurrency &amp; Deadlock:</strong> <strong>Strict 2PL</strong> holds X-locks to Commit. <strong>Wait-Die</strong> (Older waits, Younger dies); <strong>Wound-Wait</strong> (Older wounds Younger). Isolation: Read Uncomm → Read Comm → Repeatable → Serializable.</li>
          <li><strong>WAL Recovery:</strong> Log before disk flush! Uncommitted crash ⇒ UNDO backward; Post-ckpt committed ⇒ REDO forward.</li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>16–23. Storage, B+ Tree, Hash, Security &amp; NoSQL</h2> {pbadge('IMP')}</div>
        <ul class='pts'>
          <li><strong>Storage &amp; B+ Trees:</strong> Unspanned <code>bfr = floor(B/R)</code>; Blocks `ceil(N/bfr)`. Max 1 Clustered Index/table; Secondary is always Dense. <strong>B+ Tree</strong> keeps record ptrs ONLY in linked leaves (`min ptrs = ceil(p/2)`).</li>
          <li><strong>Extendible Hash &amp; Joins:</strong> `2^GD` slots (doubles on `LD==GD`). Put smaller relation on outside of Nested-Loop!</li>
          <li><strong>Sec, Dist &amp; NoSQL:</strong> SQL Injection fixed via <strong>Parameterized Queries</strong>; <strong>CAP Theorem</strong> (`CP/AP`); <strong>BASE</strong>; OLTP (3NF) vs OLAP (Star/Snowflake: Roll-up, Drill-down, Slice, Dice, Pivot).</li>
        </ul>
      </div>
    </div>
    <div class='svg-box'>{svg_precedence_waitfor_2pl()}{svg_btree_and_extendible_hashing()}</div>

    <div class='sec-card' style='break-inside:auto'><div class='sec-hdr'><h2>All 30 Essential DBMS Comparison Cheat Matrix</h2> {pbadge('IMP')}</div>
      <table style='font-size:7.15pt;break-inside:auto'>
        <tr><th>#</th><th>Comparison Pair</th><th>Crucial Exam Difference</th><th>#</th><th>Comparison Pair</th><th>Crucial Exam Difference</th></tr>
        <tr><td>1</td><td><strong>DBMS vs RDBMS</strong></td><td>Navigational vs 2D Tables + Codd + FK</td><td>16</td><td><strong>1NF/2NF/3NF/BCNF</strong></td><td>Atomic / No Partial / No Trans / All LHS=SK</td></tr>
        <tr><td>2</td><td><strong>DBMS vs File Sys</strong></td><td>ACID concurrent vs Redundant flat files</td><td>17</td><td><strong>3NF vs BCNF</strong></td><td>Allows Prime RHS (FD Pres) vs Strict SK</td></tr>
        <tr><td>3</td><td><strong>Schema vs Instance</strong></td><td>Static blueprint vs Live row snapshot</td><td>18</td><td><strong>Lossless vs Lossy</strong></td><td>Exact join back vs Spurious tuples</td></tr>
        <tr><td>4</td><td><strong>Logical vs Phys</strong></td><td>Schema/Views vs Storage/Indexes</td><td>19</td><td><strong>Serial vs Serializ.</strong></td><td>Sequential vs Equivalent interleaved</td></tr>
        <tr><td>5</td><td><strong>DDL/DML/DQL/DCL/TCL</strong></td><td>Struct / Rows / Query / Auth / Commit</td><td>20</td><td><strong>Conflict vs View</strong></td><td>Precedence DAG vs Blind Write equiv</td></tr>
        <tr><td>6</td><td><strong>PK vs CK vs SK</strong></td><td>Chosen minimal vs Minimal vs Superset</td><td>21</td><td><strong>S-Lock vs X-Lock</strong></td><td>Multi-reader vs Exclusive 1 writer</td></tr>
        <tr><td>7</td><td><strong>PK vs Foreign Key</strong></td><td>Unique+NOT NULL vs References (allows NULL)</td><td>22</td><td><strong>Basic vs Strict 2PL</strong></td><td>Cascade risk vs Holds X to Commit</td></tr>
        <tr><td>8</td><td><strong>Strong vs Weak</strong></td><td>Own PK vs Owner PK + Total Partic.</td><td>23</td><td><strong>Deadlock vs Starve</strong></td><td>Circular wait vs Infinite prio skip</td></tr>
        <tr><td>9</td><td><strong>Gen vs Spec</strong></td><td>Bottom-up union vs Top-down split</td><td>24</td><td><strong>UNDO vs REDO</strong></td><td>Old val back vs New val forward</td></tr>
        <tr><td>10</td><td><strong>RA vs Calculus</strong></td><td>Procedural HOW vs Declarative WHAT</td><td>25</td><td><strong>Dense vs Sparse</strong></td><td>Every record vs 1 per ordered block</td></tr>
        <tr><td>11</td><td><strong>Select vs Project</strong></td><td>Rows σ vs Unique Columns π</td><td>26</td><td><strong>B-Tree vs B+ Tree</strong></td><td>Ptrs everywhere vs Leaves linked only</td></tr>
        <tr><td>12</td><td><strong>WHERE vs HAVING</strong></td><td>Pre-GROUP rows vs Post-GROUP filter</td><td>27</td><td><strong>Static vs Dynamic</strong></td><td>Overflow chains vs Extendible 2^GD split</td></tr>
        <tr><td>13</td><td><strong>DEL / DROP / TRUNC</strong></td><td>DML rows / Kill tbl / Wipe pages DDL</td><td>28</td><td><strong>Clustered vs Non</strong></td><td>Physical sort (max 1) vs Separate ptrs</td></tr>
        <tr><td>14</td><td><strong>UNION vs ALL</strong></td><td>Deduplicates vs Keeps duplicates fast</td><td>29</td><td><strong>OLTP vs OLAP</strong></td><td>3NF live CRUD vs Star analytics</td></tr>
        <tr><td>15</td><td><strong>Join vs Subquery</strong></td><td>Horizontal combine vs Nested filter</td><td>30</td><td><strong>SQL vs NoSQL</strong></td><td>Schema ACID vert vs Schema-free BASE horiz</td></tr>
      </table>
    </div>
    """
    render_batch([{
        "out_pdf": os.path.join(DBMS_ROOT, "DBMS_Cheat.pdf"),
        "module_label": "QUICK REVISION CHEAT SHEET",
        "pill": "23 CHAPTERS + 30 COMPARISONS",
        "doc_title": "BPSC TRE 4.0 DBMS — Quick Revision Cheat Sheet",
        "subtitle": "Complete Ch 01–23 Notes, Key Counting, SQL Traps, Normalization Ladder, B+ Tree/ACID Rules & 30 Comparisons",
        "body_html": cheat_html,
    }], max_workers=1)
    print("Built updated DBMS_Cheat.pdf!")


def build_master_index_and_progress() -> None:
    quick_jumps = [
        ("Consolidated DBMS Master Notes (DBMS_Notes.pdf)", os.path.join(DBMS_ROOT, "DBMS_Notes.pdf"), "All Core Chapters + 150 SQL + 50 Norm + 205 Nums"),
        ("Quick Revision Cheat Sheet (DBMS_Cheat.pdf)", os.path.join(DBMS_ROOT, "DBMS_Cheat.pdf"), "All 23 Chapters + 30 Comparisons + SVGs"),
        ("205 Solved DBMS Numericals Compendium", os.path.join(NOTES_ROOT, "24_Solved_Numericals", "01_205_Solved_DBMS_Numericals_Compendium.pdf"), "Keys, Norm, Precedence, B+ Tree, Blocking, Hash"),
        ("150 Solved SQL Queries Handbook", os.path.join(NOTES_ROOT, "10_SQL", "02_SQL_150_Solved_Queries_Handbook.pdf"), "DDL, DML, Joins, Subqueries, Windows & CTEs"),
        ("50 Verified Normalization Problems", os.path.join(NOTES_ROOT, "12_Normalization", "02_Normalization_50_Solved_Problems_Handbook.pdf"), "CKs, Super Keys & Highest NF Verification"),
        ("Top 100 Important Questions", os.path.join(NOTES_ROOT, "30_Important_Questions", "01_Top_100_High_Yield_DBMS_Important_Questions.pdf"), "High-Probability Exam Rapid Fire"),
        ("All 30 Comparisons & Last-Day Notes", os.path.join(NOTES_ROOT, "28_Quick_Revision", "01_All_30_DBMS_Comparisons_and_Last_Day_Revision.pdf"), "Side-by-Side Comparison Tables"),
        ("Master Formula Sheet & Diagrams", os.path.join(NOTES_ROOT, "29_Formula_Sheet", "01_DBMS_Master_Formula_Sheet_and_Diagrams.pdf"), "Equations, Order Conventions & Flowcharts"),
    ]
    qj_cards = "".join(
        f"<div style='border:1px solid #CBD5E1;border-left:3.5px solid #065F46;border-radius:6px;padding:5px 8px;background:#F8FAFC'>"
        f"<a href='{html.escape(_uri(p))}' style='font-weight:700;color:#0F294A;text-decoration:none'>{html.escape(lbl)}</a>"
        f"<div style='font-size:7.6pt;color:#475569'>{html.escape(desc)}</div></div>"
        for lbl, p, desc in quick_jumps
    )

    dir_rows, md_rows = [], []
    total_pdfs, total_pages = 0, 0
    for idx, (folder, desc, prio) in enumerate(FOLDER_META, 1):
        fpath = os.path.join(NOTES_ROOT, folder)
        pdfs = sorted(f for f in os.listdir(fpath) if f.lower().endswith(".pdf")) if os.path.isdir(fpath) else []
        f_pages = 0
        link_items = []
        for fn in pdfs:
            ap = os.path.join(fpath, fn)
            pg = _count_pages(ap)
            f_pages += pg
            total_pdfs += 1
            total_pages += pg
            link_items.append(
                f"<div><a href='{html.escape(_uri(ap))}' style='color:#0369A1;text-decoration:underline'>{html.escape(fn)}</a> "
                f"<span style='color:#64748B;font-size:7.5pt'>({pg}p)</span></div>"
            )
        dir_rows.append(
            f"<tr><td><strong>{idx:02d}</strong></td>"
            f"<td><strong><a href='{html.escape(_uri(fpath))}' style='color:#0F294A;text-decoration:none'>{html.escape(folder)}</a></strong>"
            f"<div style='font-size:7.3pt;color:#475569'>{html.escape(desc)}</div></td>"
            f"<td>{pbadge(prio)}</td><td><span class='badge b-syl'>Completed</span></td>"
            f"<td style='text-align:center'><strong>{len(pdfs)}</strong><br><span style='font-size:7.2pt'>({f_pages}p)</span></td>"
            f"<td>{''.join(link_items)}</td></tr>"
        )
        md_rows.append(f"| {idx:02d} | `{folder}` | {prio} | Completed | {len(pdfs)} PDFs ({f_pages} pgs) |")

    index_html = f"""
    <div class='box box-navy'>
      <h3>Recommended Study Order &amp; Priority Guide (BPSC TRE 4.0 DBMS)</h3>
      <p style='font-size:8.4pt'><strong>Step 1:</strong> Folders <code>01–07</code> (Architecture, ER Mapping, Codd, Keys) → <strong>Step 2:</strong> <code>08–12</code> (RA, 150 SQL Queries, FDs, 50 Normalization Problems) → <strong>Step 3:</strong> <code>13–17</code> (ACID, 2PL, Recovery, B+ Trees, Hashing) → <strong>Step 4:</strong> <code>24–30</code> (205 Numericals, 1,060 Topic MCQs, 10×100 Mock Tests, Formulas &amp; 30 Comparisons).</p>
    </div>
    <div class='sec-card'>
      <div class='sec-hdr'><h2>Quick Direct Jump Links</h2></div>
      <div style='display:grid;grid-template-columns:1fr 1fr;gap:6px'>{qj_cards}</div>
    </div>
    <div class='sec-card' style='break-inside:auto'>
      <div class='sec-hdr'><h2>Complete Directory Index — All 30 DBMS Folders ({total_pdfs} PDFs · {total_pages} Pages)</h2></div>
      <table style='break-inside:auto'>
        <tr><th style='width:24px'>#</th><th style='width:190px'>Folder &amp; Scope</th><th style='width:55px'>Priority</th><th style='width:62px'>Status</th><th style='width:46px'>Files</th><th>Clickable PDF Resources</th></tr>
        {"".join(dir_rows)}
      </table>
    </div>"""

    render_batch([{
        "out_pdf": os.path.join(NOTES_ROOT, "MASTER_INDEX.pdf"),
        "module_label": "MASTER NAVIGATION INDEX",
        "pill": f"30 FOLDERS • {total_pdfs} PDFs",
        "doc_title": "BPSC TRE 4.0 DBMS — MASTER INDEX",
        "subtitle": "Clickable Directory (01–30), 150 SQL Queries, 50 Norm Problems, 205 Numericals, 1,060 MCQs & 10 Mock Tests",
        "body_html": index_html,
    }], max_workers=1)

    with open(os.path.join(NOTES_ROOT, "PROJECT_PROGRESS.md"), "w", encoding="utf-8") as f:
        f.write(
            f"# BPSC TRE 4.0 — DBMS Master Project Progress\n\n"
            f"- **Target Directory:** `f:\\PDF Maker\\BPSC TRE 4.0\\5.Database_Management_System\\Notes\\`\n"
            f"- **Typography Standard:** Exclusive `Cambria` across all PDFs, SVGs, headers, and footers.\n"
            f"- **Total Folders:** 30 (`01_Syllabus_and_Exam_Analysis` through `30_Important_Questions`)\n"
            f"- **Modular PDFs:** {total_pdfs} PDFs ({total_pages} pages)\n"
            f"- **Solved Problems & Queries:** 150 Solved SQL Queries (`10_SQL`), 50 Normalization Problems (`12_Normalization`), and 205 Solved Numericals (`24_Solved_Numericals`)\n"
            f"- **MCQ & Mock Bank:** 1,060 Unique Topic-Wise Solved MCQs (`26_Practice_MCQs`) + 10 Full-Length Mock Tests × 100 Unique Qs = 1,000 Mock Qs (`27_Mock_Tests`)\n\n"
            f"| # | Folder Name | Priority | Status | Output Summary |\n|---|---|---|---|---|\n" + "\n".join(md_rows) + "\n"
        )
    print(f"Built MASTER_INDEX.pdf ({total_pdfs} modular PDFs, {total_pages} pages) & PROJECT_PROGRESS.md")


if __name__ == "__main__":
    build_consolidated_dbms_notes()
    build_dbms_cheat_sheet()
