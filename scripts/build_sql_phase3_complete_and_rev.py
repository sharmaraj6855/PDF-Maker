"""Phase 3 SQL Builder: Complete Notes (.pdf + .docx), Quick Revision, Cheatsheet, Last-Day Revision,
SQL_References.md, and SQL_Progress_Tracker.md inside 6.SQL/SQLNotes and Cheat/.
"""
from __future__ import annotations
import html
import os
import sys
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sql_notes_engine import OUT_DIR, TEMP_DIR, render_batch, write_docx_from_sections, pbadge as pb
from sql_svgs import svg_sql_joins_venn, svg_sql_execution_and_windows


def build_phase3() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)

    # 1. SQL_Cheatsheet.pdf, SQL_Quick_Revision.pdf, SQL_Last_Day_Revision.pdf
    cheat_html = f"""
    <div class='box box-navy'><h3>SQL Complete Quick-Revision Cheatsheet (PostgreSQL · MySQL · Oracle · MSSQL · SQLite)</h3>
      <p style='font-size:8.2pt'>Focus revision on {pb('IMP')} command classifications, NULL rules, logical execution order, joins &amp; window ranking differences.</p>
    </div>
    <div class='grid2'>
      <div class='sec-card'><div class='sec-hdr'><h2>1. 5 SQL Sublanguages &amp; Clauses</h2> {pb('IMP')}</div>
        <ul class='pts'>
          <li><strong>DDL (Auto-Commit):</strong> <code>CREATE, ALTER, DROP, TRUNCATE, RENAME</code></li>
          <li><strong>DML (Rollbackable):</strong> <code>INSERT, UPDATE, DELETE, MERGE</code></li>
          <li><strong>DQL / DCL / TCL:</strong> <code>SELECT</code> / <code>GRANT, REVOKE</code> / <code>COMMIT, ROLLBACK, SAVEPOINT</code></li>
          <li><strong>Exec Order:</strong> <code>FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT</code></li>
        </ul>
      </div>
      <div class='sec-card'><div class='sec-hdr'><h2>2. Exam Traps &amp; NULL Rules</h2> {pb('IMP')}</div>
        <ul class='pts'>
          <li><code>COUNT(*)</code> keeps NULLs; <code>COUNT(col), SUM, AVG, MIN, MAX</code> ignore NULLs!</li>
          <li><code>WHERE</code> runs before grouping (no aggregates); <code>HAVING</code> filters post-GROUP groups!</li>
          <li><code>NULL = NULL</code> -> UNKNOWN! Use <code>IS NULL</code> &amp; <code>NOT EXISTS</code> (avoid <code>NOT IN</code> if NULL possible!).</li>
          <li><code>UNION</code> removes duplicates (slow); <code>UNION ALL</code> keeps all rows (fast).</li>
        </ul>
      </div>
    </div>
    {svg_sql_joins_venn()}
    <div class='sec-card'><div class='sec-hdr'><h2>3. Core Query Patterns Cheat Block</h2> {pb('IMP')}</div>
    <pre class='sql'>-- 2nd Highest Sal:   SELECT MAX(salary) FROM Employee WHERE salary &lt; (SELECT MAX(salary) FROM Employee);
-- Nth Rank Distinct: SELECT * FROM (SELECT emp_name, salary, DENSE_RANK() OVER(ORDER BY salary DESC) r FROM Employee) WHERE r = 3;
-- Running Sum:       SELECT order_id, SUM(amount) OVER(ORDER BY order_id) FROM Orders;
-- Division ("ALL"):  SELECT stu_id FROM Enrollment GROUP BY stu_id HAVING COUNT(DISTINCT course_id)=(SELECT COUNT(*) FROM Course);</pre></div>"""

    qrev_html = f"""{svg_sql_execution_and_windows()}
    <div class='sec-card'><div class='sec-hdr'><h2>SQL Functions &amp; Dialect Quick Revision Matrix</h2> {pb('IMP')}</div>
      <table style='font-size:7.8pt'>
        <tr><th>Category</th><th>Key Functions / Syntax</th><th>Crucial Exam Note</th></tr>
        <tr><td><strong>String</strong></td><td><code>UPPER, LOWER, LENGTH, CONCAT, SUBSTRING, TRIM</code></td><td>1-based indexing in SQL `SUBSTR('SQL', 1, 2)` = `'SQ'`!</td></tr>
        <tr><td><strong>Numeric &amp; Date</strong></td><td><code>ROUND, CEIL, FLOOR, ABS, NOW, DATEDIFF</code></td><td><code>ROUND(12.345, 2) = 12.35</code>; `CEIL(4.1) = 5`</td></tr>
        <tr><td><strong>NULL Helpers</strong></td><td><code>COALESCE(a, b, 0)</code> · <code>NULLIF(a, b)</code></td><td><code>NULLIF(x, 0)</code> prevents divide-by-zero (`NULL` if x==0)!</td></tr>
        <tr><td><strong>Window</strong></td><td><code>ROW_NUMBER, RANK, DENSE_RANK, LAG, LEAD, NTILE</code></td><td>Does NOT collapse rows like `GROUP BY`!</td></tr>
      </table>
    </div>"""

    last_day_html = """<div class='box box-amber'><h3>Last-Day Exam-Eve 10-Point SQL Memory Check</h3>
    <ol class='pts' style='font-size:8.4pt'>
      <li><strong>TRUNCATE vs DELETE vs DROP:</strong> Truncate = DDL fast wipe (keeps structure); Delete = DML row delete (supports WHERE &amp; ROLLBACK); Drop = removes schema+data!</li>
      <li><strong>PRIMARY KEY vs UNIQUE:</strong> PK = 0 NULLs + unique; UNIQUE permits NULL(s).</li>
      <li><strong>WHERE vs HAVING:</strong> WHERE filters tuples pre-group; HAVING filters groups post-aggregation.</li>
      <li><strong>Aggregates &amp; NULL:</strong> Only `COUNT(*)` counts NULL rows; all others skip NULLs!</li>
      <li><strong>EXISTS vs IN:</strong> Use `NOT EXISTS` whenever NULLs can exist inside subquery columns!</li>
      <li><strong>RANK vs DENSE_RANK:</strong> `[100,100,80]` -> `RANK=1,1,3` vs `DENSE_RANK=1,1,2`!</li>
      <li><strong>BETWEEN:</strong> Inclusive on BOTH endpoints (`BETWEEN 10 AND 20` includes 10 &amp; 20).</li>
      <li><strong>LIKE Wildcards:</strong> `%` = 0+ chars, `_` = exact 1 char.</li>
      <li><strong>CROSS JOIN Size:</strong> `|A| × |B|` rows always!</li>
      <li><strong>SQL Injection Defense:</strong> Always bind parameters via Prepared Statements!</li>
    </ol></div>"""

    res = render_batch([
        {
            "out_pdf": os.path.join(OUT_DIR, "SQL_Cheatsheet.pdf"),
            "module_label": "SQL CHEATSHEET", "pill": "RAPID REVISION",
            "doc_title": "BPSC TRE 4.0 SQL Complete Cheatsheet",
            "subtitle": "Sublanguages, NULL Logic, Execution Order, Joins Venn, Window Functions & Landmark Query Blocks",
            "body_html": cheat_html,
        },
        {
            "out_pdf": os.path.join(OUT_DIR, "SQL_Quick_Revision.pdf"),
            "module_label": "QUICK REVISION", "pill": "FUNCTIONS & DIALECTS",
            "doc_title": "SQL Quick Revision Handbook (Functions, Window Frames & Dialects)",
            "subtitle": "PostgreSQL, MySQL, Oracle, SQL Server & SQLite Syntax Highlights",
            "body_html": qrev_html,
        },
        {
            "out_pdf": os.path.join(OUT_DIR, "SQL_Last_Day_Revision.pdf"),
            "module_label": "LAST-DAY REVISION", "pill": "TOP 10 EXAM TRAPS",
            "doc_title": "SQL Last-Day Exam-Eve Rapid Revision Sheet",
            "subtitle": "Critical Confused Pairs, Output Traps & Mandatory One-Liners",
            "body_html": last_day_html,
        },
    ], max_workers=3)
    for p, pgs in res:
        print(f"SQL Revision PDF Built: {os.path.basename(p)} ({pgs} pgs)")

    # 2. Build SQL_Complete_Notes.pdf by consolidating core non-duplicate handbooks (with Clickable Page-1 LINK_GOTO TOC!)
    # Include: Chapter_Wise_Notes, Joins, Subqueries, Window Functions, Advanced, Practical Projects, Important Questions, Verified PYQs, Quick Rev, Last Day!
    merge_list = [
        ("SQL_Chapter_Wise_Notes.pdf", "01. Complete SQL Chapters 01–42 (Syntax, Types, Ops, Dialects)", "IMP"),
        ("SQL_Joins_Handbook.pdf", "02. Master SQL Joins Handbook (All 11 Join Types + Venn)", "IMP"),
        ("SQL_Subqueries_Handbook.pdf", "03. Subqueries, Correlated Queries, EXISTS, ANY & ALL", "IMP"),
        ("SQL_Window_Functions_Handbook.pdf", "04. Window Functions (RANK, DENSE_RANK, LAG/LEAD & Frames)", "IMP"),
        ("SQL_Advanced_Queries.pdf", "05. Recursive CTEs, MERGE/UPSERT, Triggers, JSON & Opt", "HIGH"),
        ("SQL_Practical_Projects.pdf", "06. 5 Complete Real-World SQL Mini Projects", "HIGH"),
        ("SQL_Important_Questions.pdf", "07. Top 24 Landmark Query Patterns (Salaries, Division, Gaps)", "IMP"),
        ("SQL_Verified_PYQs.pdf", "08. Verified BPSC TRE, GATE & UGC NET PYQ Concepts", "IMP"),
        ("SQL_Quick_Revision.pdf", "09. SQL Functions, Execution Order & Dialect Matrix", "IMP"),
        ("SQL_Last_Day_Revision.pdf", "10. Last-Day Exam-Eve Rapid Revision Traps", "IMP"),
    ]
    merged_body = pymupdf.open()
    entries = []
    cur_pg = 0
    for idx, (fn, title, prio) in enumerate(merge_list, 1):
        with pymupdf.open(os.path.join(OUT_DIR, fn)) as sd:
            cnt = len(sd)
            merged_body.insert_pdf(sd)
        entries.append((idx, title, prio, cur_pg, cnt))
        cur_pg += cnt

    def _toc_html(toc_pages: int) -> str:
        trs = "".join(
            f"<tr><td><strong>{idx:02d}</strong></td>"
            f"<td><span style='color:#0F294A;font-weight:700'>[{idx:02d}] {html.escape(title)}</span></td>"
            f"<td>{pb(prio)}</td><td style='text-align:center'>{cnt}p</td>"
            f"<td style='text-align:right;color:#0369A1;font-weight:700'>p. {toc_pages + st + 1}</td></tr>"
            for idx, title, prio, st, cnt in entries
        )
        return (
            f"<div class='box box-navy'><p style='font-size:8.4pt;margin:0'><strong>Consolidated Master SQL Book ({toc_pages + cur_pg} Pages):</strong> "
            f"Unifies all 42 SQL chapters, Joins, Subqueries, Windows, Advanced CTEs, 5 Projects, Important Queries, PYQs &amp; Revision Guides. "
            f"<em>Companion banks (`SQL_500_Solved_Queries.pdf`, `SQL_300_Query_Output_Questions.pdf`, `SQL_1000_Practice_MCQs.pdf`, `SQL_10_Mock_Tests.pdf`, and `.sql` scripts) reside alongside in this same folder.</em></p></div>"
            f"<div class='sec-card' style='break-inside:auto'><table style='font-size:7.9pt;break-inside:auto'><tr><th>#</th><th>Module / Handbook Title (Click to Jump)</th><th>Priority</th><th>Size</th><th>Page</th></tr>{trs}</table></div>"
        )

    cover_tmp = os.path.join(TEMP_DIR, "_sql_notes_cover.pdf")
    render_batch([{
        "out_pdf": cover_tmp,
        "module_label": "SQL MASTER COMPILATION", "pill": "ALL HANDBOOKS",
        "doc_title": "BPSC TRE 4.0 Structured Query Language (SQL) — Master Notes",
        "subtitle": "Beginner to Advanced SQL (Cambria Text + Consolas SQL Code) · Verified Live on SQLite 3.49.1",
        "body_html": _toc_html(1),
    }], max_workers=1)
    with pymupdf.open(cover_tmp) as cd_chk:
        toc_cnt = len(cd_chk)
    render_batch([{
        "out_pdf": cover_tmp,
        "module_label": "SQL MASTER COMPILATION", "pill": f"{toc_cnt + cur_pg} PAGES",
        "doc_title": "BPSC TRE 4.0 Structured Query Language (SQL) — Master Notes",
        "subtitle": "Beginner to Advanced SQL (Cambria Text + Consolas SQL Code) · Verified Live on SQLite 3.49.1",
        "body_html": _toc_html(toc_cnt),
    }], max_workers=1)

    final_doc = pymupdf.open(cover_tmp)
    final_doc.insert_pdf(merged_body)
    merged_body.close()

    bookmarks = [[1, "Table of Contents", 1]]
    for idx, title, prio, st, cnt in entries:
        t0 = toc_cnt + st
        bookmarks.append([1, f"{title} (p. {t0+1})", t0 + 1])
        for p_i in range(toc_cnt):
            pg = final_doc[p_i]
            hits = pg.search_for(f"[{idx:02d}]")
            if hits:
                r = hits[0]
                pg.insert_link({"kind": pymupdf.LINK_GOTO, "from": pymupdf.Rect(30, r.y0 - 2, pg.rect.width - 30, r.y1 + 2), "page": t0, "to": pymupdf.Point(0, 0)})
                break
    final_doc.set_toc(bookmarks)

    tot = len(final_doc)
    reg_p = r"C:\Windows\Fonts\cambria.ttc"
    bld_p = r"C:\Windows\Fonts\cambriab.ttf"
    for pi, pg in enumerate(final_doc, 1):
        r = pg.rect
        if os.path.exists(reg_p):
            pg.insert_font(fontname="CambriaFooterR", fontfile=reg_p)
        if os.path.exists(bld_p):
            pg.insert_font(fontname="CambriaFooterB", fontfile=bld_p)
        fr = "CambriaFooterR" if os.path.exists(reg_p) else "helv"
        fb = "CambriaFooterB" if os.path.exists(bld_p) else "helv"
        pg.draw_rect(pymupdf.Rect(0, r.height - 27, r.width, r.height), color=None, fill=(1, 1, 1))
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        pg.insert_text((32, r.height - 14), "BPSC TRE 4.0 Computer Science  |  SQL Preparation  |  Rajkumar Sharma", fontname=fr, fontsize=7.8, color=(0.30, 0.36, 0.46))
        pg.insert_text((r.width - 82, r.height - 14), f"Page {pi} of {tot}", fontname=fb, fontsize=7.8, color=(0.06, 0.16, 0.29))

    out_master_pdf = os.path.join(OUT_DIR, "SQL_Complete_Notes.pdf")
    tmp_p = out_master_pdf + ".tmp.pdf"
    final_doc.save(tmp_p, garbage=4, deflate=True)
    final_doc.close()
    os.replace(tmp_p, out_master_pdf)
    if os.path.exists(cover_tmp):
        os.remove(cover_tmp)
    print(f"Built SQL_Complete_Notes.pdf ({tot} pages, {os.path.getsize(out_master_pdf)/1048576:.2f} MB)")

    # 3. Build SQL_Complete_Notes.docx (OOXML Word Doc: Cambria Prose + Consolas SQL!)
    docx_sections = [
        ("1. SQL Fundamentals & Sublanguages (DDL, DML, DQL, DCL, TCL)",
         "SQL is a declarative non-procedural relational query language.",
         ["DDL: CREATE, ALTER, DROP, TRUNCATE, RENAME (auto-commits schema changes).",
          "DML: INSERT, UPDATE, DELETE, MERGE (rollbackable inside transactions).",
          "DQL: SELECT (Execution Order: FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY -> LIMIT)."],
         "CREATE TABLE Student (stu_id INT PRIMARY KEY, stu_name VARCHAR(50) NOT NULL, marks INT CHECK(marks BETWEEN 0 AND 100));"),
        ("2. SQL Joins Architecture (All 11 Types)",
         "Combine normalized tables cleanly without redundancy.",
         ["INNER JOIN returns strictly matched pairs; LEFT/RIGHT/FULL retain unmatched NULL-padded rows.",
          "ANTI JOIN (LEFT JOIN ... WHERE right.pk IS NULL) finds missing links like Customers without Orders."],
         "SELECT c.cust_name FROM Customer c LEFT JOIN Orders o ON c.cust_id = o.cust_id WHERE o.order_id IS NULL;"),
        ("3. Subqueries, Correlated Queries & 3-Valued NULL Traps",
         "Avoid silent empty outputs from NULL in NOT IN subqueries.",
         ["Use IS NULL / IS NOT NULL instead of = NULL.",
          "COUNT(*) counts NULL rows; COUNT(col), SUM, AVG, MIN, MAX ignore NULLs.",
          "Prefer NOT EXISTS over NOT IN whenever NULL values may appear."],
         "SELECT emp_name, dept_id, salary FROM Employee e WHERE salary > (SELECT AVG(salary) FROM Employee WHERE dept_id = e.dept_id);"),
        ("4. Window Functions, Recursive CTEs & ACID Transactions",
         "Compute analytics across row frames without collapsing output rows.",
         ["ROW_NUMBER (1,2,3,4), RANK (1,2,2,4 gaps), DENSE_RANK (1,2,2,3 no gaps).",
          "LAG/LEAD access adjacent rows; SUM() OVER(ORDER BY ...) yields cumulative running totals."],
         "WITH RECURSIVE Org AS (SELECT emp_id, emp_name, mgr_id, 1 lvl FROM Employee WHERE mgr_id IS NULL UNION ALL SELECT e.emp_id, e.emp_name, e.mgr_id, o.lvl+1 FROM Employee e JOIN Org o ON e.mgr_id=o.emp_id) SELECT * FROM Org;"),
        ("5. SQL Dialect Quick Comparison (PostgreSQL, MySQL, Oracle, MSSQL, SQLite)",
         "Know standard ANSI vs vendor-specific equivalents.",
         ["Limit rows: LIMIT n (Pg/My/SQLite) vs TOP n (MSSQL) vs FETCH FIRST n ROWS ONLY (ANSI/Oracle 12c+).",
          "Concat: || (Pg/Oracle/SQLite) vs CONCAT() (All) vs + (MSSQL)."],
         "INSERT INTO Department VALUES (50,'BioTech','Block-E',300000) ON CONFLICT(dept_id) DO UPDATE SET budget = excluded.budget;"),
    ]
    write_docx_from_sections(os.path.join(OUT_DIR, "SQL_Complete_Notes.docx"), "BPSC TRE 4.0 — SQL Master Study Notes", docx_sections)
    print("Built SQL_Complete_Notes.docx cleanly (Cambria + Consolas)!")

    # 4. Write SQL_References.md & SQL_Progress_Tracker.md inside OUT_DIR
    with open(os.path.join(OUT_DIR, "SQL_References.md"), "w", encoding="utf-8") as f:
        f.write(
            "# BPSC TRE 4.0 SQL Study Material — Verified References\n\n"
            "- W3Schools SQL: https://www.w3schools.com/sql/\n"
            "- GeeksforGeeks SQL Tutorial: https://www.geeksforgeeks.org/sql-tutorial/\n"
            "- TutorialsPoint SQL: https://www.tutorialspoint.com/sql/\n"
            "- Programiz SQL: https://www.programiz.com/sql\n"
            "- SQLBolt Interactive Lessons: https://sqlbolt.com/\n"
            "- PostgreSQL Docs: https://www.postgresql.org/docs/\n"
            "- MySQL Docs: https://dev.mysql.com/doc/\n"
            "- Microsoft T-SQL Docs: https://learn.microsoft.com/en-us/sql/\n"
            "- Oracle SQL Docs: https://docs.oracle.com/\n"
            "- NPTEL DBMS/SQL: https://nptel.ac.in/\n"
            "- Official BPSC Portal: https://bpsc.bihar.gov.in/\n"
        )
    all_files = sorted(fn for fn in os.listdir(OUT_DIR) if os.path.isfile(os.path.join(OUT_DIR, fn)))
    with open(os.path.join(OUT_DIR, "SQL_Progress_Tracker.md"), "w", encoding="utf-8") as f:
        f.write(
            "# BPSC TRE 4.0 SQL Project Progress Tracker\n\n"
            f"- **Target Folder (Flat, Zero Subfolders):** `f:\\PDF Maker\\BPSC TRE 4.0\\6.SQL\\SQLNotes and Cheat\\`\n"
            f"- **Typography:** `Cambria` for prose/headings/tables + `Consolas` for all SQL code blocks.\n"
            f"- **Verification Engine:** Live `SQLite 3.49.1` against all 10 reusable sample tables.\n"
            f"- **Total Deliverables Present:** {len(all_files)} files (plus this tracker)\n\n"
            "| # | Deliverable File | Status |\n|---|---|---|\n" +
            "\n".join(f"| {i:02d} | `{fn}` | Completed |" for i, fn in enumerate(all_files, 1)) + "\n"
        )
    print("Built SQL_References.md & SQL_Progress_Tracker.md!")


if __name__ == "__main__":
    build_phase3()
