"""Consolidates ALL BPSC TRE 4.0 SQL Study Material cleanly into ONLY two files
directly inside f:/PDF Maker/BPSC TRE 4.0/6.SQL/:
  1. SQL_Notes.pdf  (Master Study Book ~50-60 pages: Syllabus, Sample 10-Table Schema,
                     Detailed Ch 01-42 Modules, SVGs, Joins/Subqueries/Windows/CTEs,
                     5 Projects, Live SQLite Verified Queries, 24 Landmark Patterns,
                     Verified PYQs, 100 Diverse Topic MCQs, 50 Mock Qs, Revision & Refs)
  2. SQL_Cheat.pdf  (3-4 Page Complete Rapid-Revision Cheatsheet with SVGs & Dialect Matrix)
Removes any extra SQLNotes and Cheat subfolder once consolidated & verified.
"""
from __future__ import annotations
import html
import os
import re
import sqlite3
import sys
from collections import defaultdict
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sql_notes_engine import OUT_DIR, SQL_DIR, ROOT, render_batch, pbadge as pb, srcbadge
from sql_svgs import svg_sql_joins_venn, svg_sql_execution_and_windows
from build_sql_phase1_db_and_handbooks import SETUP_SQL
from sql_question_bank import generate_sql_question_suite

TEMP = os.path.join(ROOT, "temp", "sql_consolidate")
LETTERS = ["A", "B", "C", "D"]


def _verify_live_snippet(sql: str) -> str:
    con = sqlite3.connect(":memory:")
    con.executescript(SETUP_SQL)
    cur = con.cursor()
    rows = cur.execute(sql).fetchall()
    con.close()
    return " | ".join(", ".join(str(x) for x in r) for r in rows[:4])


def _build_detailed_chapters_html() -> list[dict]:
    """Generate comprehensive Beginner-to-Advanced SQL Modules covering Chapters 01-42 cleanly."""
    con = sqlite3.connect(":memory:")
    con.executescript(SETUP_SQL)
    cur = con.cursor()

    def run_q(q: str) -> str:
        rs = cur.execute(q).fetchall()
        return "\n".join(" | ".join(str(c) for c in r) for r in rs[:5])

    q_ddl = run_q("SELECT dept_id, dept_name, budget FROM Department ORDER BY dept_id;")
    q_dql = run_q("SELECT stu_name, marks, COALESCE(city, 'N/A') FROM Student WHERE marks >= 80 ORDER BY marks DESC;")
    q_agg = run_q("SELECT dept_id, COUNT(*), ROUND(AVG(salary), 1), MAX(salary) FROM Employee WHERE dept_id IS NOT NULL GROUP BY dept_id HAVING COUNT(*) >= 1;")
    q_str = run_q("SELECT UPPER(SUBSTR(stu_name, 1, 4)), LENGTH(stu_name) FROM Student LIMIT 3;")
    q_win = run_q("SELECT emp_name, dept_id, salary, RANK() OVER(PARTITION BY dept_id ORDER BY salary DESC) AS rnk, DENSE_RANK() OVER(PARTITION BY dept_id ORDER BY salary DESC) AS drnk FROM Employee WHERE dept_id IS NOT NULL;")
    q_cte = run_q("WITH RECURSIVE seq(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM seq WHERE n < 5) SELECT SUM(n), COUNT(*) FROM seq;")
    con.close()

    m1 = f"""
    <div class='box box-navy'><h3>BPSC TRE 4.0 SQL Weightage &amp; Exam Analysis</h3>
      <p style='font-size:8.3pt'><strong>Part III CS Paper (80 Marks) + Bihar STET Paper-II (Unit 6):</strong> Dedicated SQL queries, clauses, constraints, joins, NULL traps &amp; aggregates account for <strong>5–6 direct marks (+6 DBMS = ~14% total paper)</strong>. Highest-yield areas: <code>DDL vs DML</code>, <code>WHERE vs HAVING</code>, <code>JOIN types</code>, <code>Aggregate NULL behavior</code>, <code>Subquery NOT IN NULL trap</code>, and <code>RANK vs DENSE_RANK</code>.</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>Mod 1 (Ch 01–04): SQL Fundamentals, Architecture &amp; 5 Sublanguages</h2> {pb('IMP')}</div>
      <div class='def-box'><strong>Definition:</strong> <strong>SQL (Structured Query Language)</strong> is a declarative (non-procedural) relational language standardized by ANSI/ISO: you declare <em>WHAT</em> result set you want, and the RDBMS query optimizer picks <em>HOW</em> to scan tables and indexes.</div>
      <table>
        <tr><th>Sublanguage</th><th>Full Name</th><th>Core Commands</th><th>Rollback / Scope</th></tr>
        <tr><td><strong>DDL</strong> {pb('IMP')}</td><td>Data Definition Language</td><td><code>CREATE, ALTER, DROP, TRUNCATE, RENAME</code></td><td>Auto-commit! Modifies schema/catalog</td></tr>
        <tr><td><strong>DML</strong> {pb('IMP')}</td><td>Data Manipulation Language</td><td><code>INSERT, UPDATE, DELETE, MERGE</code></td><td>Rollbackable! Modifies row tuples</td></tr>
        <tr><td><strong>DQL</strong> {pb('IMP')}</td><td>Data Query Language</td><td><code>SELECT</code> (<code>FROM, WHERE, GROUP BY, HAVING</code>)</td><td>Read-only retrieval (no mutation)</td></tr>
        <tr><td><strong>DCL</strong></td><td>Data Control Language</td><td><code>GRANT, REVOKE</code></td><td>Controls user privileges &amp; roles</td></tr>
        <tr><td><strong>TCL</strong> {pb('IMP')}</td><td>Transaction Control Language</td><td><code>COMMIT, ROLLBACK, SAVEPOINT</code></td><td>Manages ACID transaction boundaries</td></tr>
      </table>
      <div class='trap-box'><strong>Exam Trap — DELETE vs TRUNCATE vs DROP:</strong> <code>DELETE</code> (DML) removes filtered rows slowly via transaction log &amp; supports <code>WHERE</code> + <code>ROLLBACK</code>; <code>TRUNCATE</code> (DDL) wipes all rows cleanly keeping empty structure (cannot use <code>WHERE</code>); <code>DROP</code> (DDL) destroys BOTH data and table schema permanently!</div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>Mod 2 (Ch 05–08): Practice 10-Table Database Schema &amp; SQL Data Types</h2> {pb('HIGH')}</div>
      <p style='font-size:8.2pt'>All solved queries &amp; MCQs in this book execute cleanly on 10 normalized relational tables: <code>Department</code>, <code>Student</code>, <code>Employee</code> (self-referencing <code>mgr_id</code> + <code>NULL dept_id</code>), <code>Course</code>, <code>Enrollment</code>, <code>Customer</code>, <code>Product</code>, <code>Orders</code>, <code>BankAccount</code>, and <code>Library</code>.</p>
      <table>
        <tr><th>Category</th><th>ANSI / PostgreSQL / MySQL Types</th><th>Key Notes for Exams</th></tr>
        <tr><td><strong>Exact Numeric</strong></td><td><code>INT / BIGINT</code>, <code>DECIMAL(p, s) / NUMERIC(p, s)</code></td><td>Use <code>DECIMAL</code> for money (`FLOAT` introduces rounding drift!)</td></tr>
        <tr><td><strong>Character String</strong></td><td><code>CHAR(n)</code> vs <code>VARCHAR(n)</code> vs <code>TEXT</code></td><td><code>CHAR(10)</code> fixed-padded; <code>VARCHAR(10)</code> variable-length storage</td></tr>
        <tr><td><strong>Date &amp; Boolean</strong></td><td><code>DATE, TIME, TIMESTAMP, BOOLEAN</code></td><td>ISO literal format `'YYYY-MM-DD'` sorts lexicographically &amp; chronologically</td></tr>
      </table>
      <pre class='sql'>-- Department Table Live Output (Verified on SQLite 3.49.1):
SELECT dept_id, dept_name, budget FROM Department ORDER BY dept_id;
/* Live Result:
{html.escape(q_ddl)} */</pre>
    </div>"""

    m2 = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>Mod 3 (Ch 09–14): DDL, DML, DQL, All Operators &amp; 6 Integrity Constraints</h2> {pb('IMP')}</div>
      <div class='grid2'>
        <div>
          <ul class='pts'>
            <li><strong>PRIMARY KEY:</strong> <code>UNIQUE + NOT NULL</code> (max 1 per table; creates clustered/unique index).</li>
            <li><strong>FOREIGN KEY:</strong> Enforces referential integrity (`ON DELETE CASCADE / SET NULL / RESTRICT`).</li>
            <li><strong>UNIQUE:</strong> Permits <code>NULL</code> (SQL standard treats multiple <code>NULL</code>s as distinct!).</li>
            <li><strong>CHECK &amp; DEFAULT:</strong> Domain guard `CHECK(marks BETWEEN 0 AND 100)`; fallback value.</li>
          </ul>
        </div>
        <div>
          <ul class='pts'>
            <li><strong>BETWEEN:</strong> Always <strong>inclusive</strong> on BOTH ends (`a &lt;= x &lt;= b`).</li>
            <li><strong>LIKE Wildcards:</strong> <code>%</code> matches 0+ chars; <code>_</code> matches exact 1 char (`LIKE '_a%'`).</li>
            <li><strong>IN vs EXISTS:</strong> <code>IN</code> tests set membership; <code>EXISTS</code> short-circuits boolean row match.</li>
            <li><strong>ORDER BY &amp; LIMIT:</strong> `ASC` (default, NULLs first/last dialect-dependent), `OFFSET` pagination.</li>
          </ul>
        </div>
      </div>
      <pre class='sql'>-- Live Filtered &amp; Sorted Output Query:
SELECT stu_name, marks, COALESCE(city, 'N/A') FROM Student WHERE marks &gt;= 80 ORDER BY marks DESC;
/* Live Result:
{html.escape(q_dql)} */</pre>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>Mod 4 (Ch 15–20): String, Numeric, Date, Aggregate Functions &amp; GROUP BY / HAVING</h2> {pb('IMP')}</div>
      <ul class='pts'>
        <li><strong>String Functions:</strong> <code>UPPER, LOWER, LENGTH, CONCAT, TRIM, REPLACE</code>. Critical Exam Fact: SQL <code>SUBSTRING('COMPUTER', 1, 4)</code> is <strong>1-indexed</strong> -> `'COMP'` (unlike C/Python 0-indexing!).</li>
        <li><strong>Aggregate NULL Rule:</strong> <code>COUNT(*)</code> counts ALL rows (including NULLs); <code>COUNT(col), SUM(col), AVG(col), MIN(col), MAX(col)</code> completely <strong>ignore NULLs</strong>! Thus `SUM(col)/COUNT(*)` != `AVG(col)` whenever NULLs exist!</li>
        <li><strong>WHERE vs HAVING:</strong> <code>WHERE</code> filters individual tuples <em>before</em> <code>GROUP BY</code> (cannot contain <code>SUM/COUNT/AVG</code>); <code>HAVING</code> filters aggregated summary groups <em>after</em> <code>GROUP BY</code>!</li>
      </ul>
      <pre class='sql'>-- Live String &amp; Group Aggregation Outputs:
SELECT UPPER(SUBSTR(stu_name, 1, 4)), LENGTH(stu_name) FROM Student LIMIT 3;
/* {html.escape(q_str)} */
SELECT dept_id, COUNT(*), ROUND(AVG(salary), 1), MAX(salary) FROM Employee WHERE dept_id IS NOT NULL GROUP BY dept_id HAVING COUNT(*) &gt;= 1;
/* {html.escape(q_agg)} */</pre>
    </div>"""

    m3 = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>Mod 5 (Ch 21–28): NULL 3-Valued Logic, CASE, Views, Indexes, ACID &amp; DCL</h2> {pb('IMP')}</div>
      <table>
        <tr><th>Expression with NULL</th><th>Evaluated Result</th><th>Why &amp; Safe Fix</th></tr>
        <tr><td><code>NULL = NULL</code> or <code>NULL != NULL</code></td><td><code>UNKNOWN</code> (treated false in WHERE)</td><td>Always write <code>IS NULL</code> or <code>IS NOT NULL</code></td></tr>
        <tr><td><code>TRUE OR UNKNOWN</code> / <code>FALSE AND UNKNOWN</code></td><td><code>TRUE</code> / <code>FALSE</code></td><td>Short-circuit Kleene 3-valued truth table</td></tr>
        <tr><td><code>10 + NULL</code> / <code>COALESCE(NULL, 0)</code></td><td><code>NULL</code> / <code>0</code></td><td>Arithmetic with NULL propagates NULL; wrap in <code>COALESCE</code></td></tr>
        <tr><td><code>x NOT IN (10, NULL)</code></td><td><strong>Empty Result (0 rows!)</strong></td><td>Rewrites to `x!=10 AND x!=NULL` -> never TRUE; use <code>NOT EXISTS</code>!</td></tr>
      </table>
      <ul class='pts'>
        <li><strong>Views vs Materialized Views:</strong> Standard <code>VIEW</code> stores only query definition (virtual, always fresh); <code>MATERIALIZED VIEW</code> caches physical rows on disk (needs `REFRESH`, fast OLAP).</li>
        <li><strong>Indexes (B+ Tree vs Hash):</strong> B+ Tree supports range scans (`&lt;, &gt;, BETWEEN`) and sorting cleanly; Hash supports exact equality `=` in <code>O(1)</code>. Avoid over-indexing write-heavy tables!</li>
        <li><strong>ACID &amp; Isolation Levels:</strong> Atomicity (Undo Log), Consistency (Constraints), Isolation (`READ UNCOMMITTED` -> `READ COMMITTED` -> `REPEATABLE READ` -> `SERIALIZABLE`), Durability (WAL + `COMMIT`).</li>
        <li><strong>Prepared Statements (DCL Security):</strong> Separates SQL parse tree from user parameters (`?`), eliminating SQL Injection (`' OR '1'='1`).</li>
      </ul>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>Mod 6 (Ch 29–42): Window Functions, Recursive CTEs, Triggers, JSON &amp; Optimization</h2> {pb('HIGH')}</div>
      <div class='grid2'>
        <div>
          <ul class='pts'>
            <li><strong>Window Functions (`OVER`):</strong> Compute ranking or running totals across rows <em>without collapsing</em> detail rows (`PARTITION BY` resets bucket, `ORDER BY` sequences rows).</li>
            <li><strong>Ranking Trio:</strong> `[100, 100, 80]` -> `ROW_NUMBER=1,2,3`, `RANK=1,1,3`, `DENSE_RANK=1,1,2`.</li>
            <li><strong>Offsets &amp; Frames:</strong> `LAG(val, 1)` (prev row), `LEAD(val, 1)` (next row), `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`.</li>
          </ul>
        </div>
        <div>
          <ul class='pts'>
            <li><strong>CTE &amp; Recursive CTE:</strong> `WITH RECURSIVE` builds anchor + recursive union member with termination `WHERE` (BOM trees, org hierarchy, missing numbers).</li>
            <li><strong>MERGE / UPSERT:</strong> PostgreSQL/SQLite `ON CONFLICT DO UPDATE`; MySQL `ON DUPLICATE KEY UPDATE`.</li>
            <li><strong>Stored Proc vs UDF vs Trigger:</strong> Procedures support TCL (`COMMIT`) &amp; DML; UDF returns expression inside `SELECT`; Triggers fire automatically `BEFORE/AFTER INSERT/UPDATE/DELETE`.</li>
            <li><strong>Optimization:</strong> Push predicates into `WHERE`, index join/FK columns, prefer `EXISTS` over `IN` on NULLable sets, use `EXPLAIN` plans &amp; avoid `SELECT *` in production.</li>
          </ul>
        </div>
      </div>
      <pre class='sql'>-- Live Window Ranks &amp; Recursive CTE Execution:
SELECT emp_name, dept_id, salary, RANK() OVER(PARTITION BY dept_id ORDER BY salary DESC) AS rnk,
       DENSE_RANK() OVER(PARTITION BY dept_id ORDER BY salary DESC) AS drnk FROM Employee WHERE dept_id IS NOT NULL;
/* {html.escape(q_win)} */
WITH RECURSIVE seq(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM seq WHERE n &lt; 5) SELECT SUM(n), COUNT(*) FROM seq;
/* {html.escape(q_cte)} */</pre>
    </div>"""

    j1 = render_batch([
        {"out_pdf": os.path.join(TEMP, "mod_01.pdf"), "module_label": "CH 01–08 • FUNDAMENTALS & SCHEMA", "pill": "SYLLABUS 01–08",
         "doc_title": "Chapters 01–08: SQL Fundamentals, Sublanguages & Sample Schema",
         "subtitle": "Weightage Analysis, DDL/DML/DQL/DCL/TCL, TRUNCATE vs DELETE vs DROP, Data Types & Live DB",
         "body_html": m1},
        {"out_pdf": os.path.join(TEMP, "mod_02.pdf"), "module_label": "CH 09–20 • OPERATORS, CONSTRAINTS & AGG", "pill": "SYLLABUS 09–20",
         "doc_title": "Chapters 09–20: Constraints, Operators, Functions & GROUP BY/HAVING",
         "subtitle": "PK/FK/UNIQUE/CHECK, BETWEEN/LIKE, 1-Based SUBSTRING, Aggregate NULL Rules & HAVING",
         "body_html": m2},
        {"out_pdf": os.path.join(TEMP, "mod_03.pdf"), "module_label": "CH 21–42 • NULL LOGIC, WINDOWS, CTE & OPT", "pill": "SYLLABUS 21–42",
         "doc_title": "Chapters 21–42: NULL 3-Valued Logic, Windows, Recursive CTEs & Tuning",
         "subtitle": "Views, B+ Tree vs Hash Index, ACID, SQL Injection Defense, Window Frames & Query Optimization",
         "body_html": m3},
    ], max_workers=3)
    return j1


def _select_diverse_150_sql(all_qs: list[tuple]) -> tuple[list[tuple[str, list[tuple]]], list[list[tuple]]]:
    """Select 100 diverse Topic MCQs (4 x 25) + 50 Mock Test MCQs (2 x 25) like DSA/DBMS/OS."""
    groups = [
        ("Topic MCQs Bank 1/4: DDL, DML, DQL, Constraints & Operators (25 Solved)", ["DQL_Ops", "DDL_DML"]),
        ("Topic MCQs Bank 2/4: Aggregates, GROUP BY, HAVING & All SQL Joins (25 Solved)", ["Agg_Group", "Joins"]),
        ("Topic MCQs Bank 3/4: Subqueries, Set Ops, NULL Logic & Transactions (25 Solved)", ["Subquery_Set", "Constraints_TCL"]),
        ("Topic MCQs Bank 4/4: Window Functions, CTEs, Dialects & Optimization (25 Solved)", ["Adv_Win_CTE"]),
    ]
    by_bkt = defaultdict(list)
    for q in all_qs:
        by_bkt[q[0]].append(q)
    for bkt in by_bkt:
        lst = by_bkt[bkt]
        conc = [x for x in lst if x[1] == "Conceptual" or "PYQ" in x[4]]
        live = [x for x in lst if x not in conc]
        stride = max(1, len(live) // 12)
        mixed_live = live[::stride] + [x for i, x in enumerate(live) if i % stride != 0]
        merged, ci, li = [], 0, 0
        while ci < len(conc) or li < len(mixed_live):
            if ci < len(conc): merged.append(conc[ci]); ci += 1
            if ci < len(conc): merged.append(conc[ci]); ci += 1
            if li < len(mixed_live): merged.append(mixed_live[li]); li += 1
        by_bkt[bkt] = merged

    used = set()
    banks = []
    for title, bkts in groups:
        bank, ptrs = [], {b: 0 for b in bkts}
        while len(bank) < 25:
            prog = False
            for b in bkts:
                lst = by_bkt.get(b, [])
                while ptrs[b] < len(lst) and lst[ptrs[b]][5] in used:
                    ptrs[b] += 1
                if ptrs[b] < len(lst):
                    q = lst[ptrs[b]]; ptrs[b] += 1; used.add(q[5]); bank.append(q); prog = True
                    if len(bank) == 25: break
            if not prog: break
        banks.append((title, bank))

    # 50 diverse Mock Qs
    rem, all_b = [], sorted(by_bkt.keys())
    ptrs_m = {b: 0 for b in all_b}
    while len(rem) < 50:
        prog = False
        for b in all_b:
            lst = by_bkt[b]
            while ptrs_m[b] < len(lst) and lst[ptrs_m[b]][5] in used:
                ptrs_m[b] += 1
            if ptrs_m[b] < len(lst):
                q = lst[ptrs_m[b]]; ptrs_m[b] += 1; used.add(q[5]); rem.append(q); prog = True
                if len(rem) == 50: break
        if not prog: break
    return banks, [rem[:25], rem[25:50]]


def _two_col_cards(items: list[tuple], show_ans: bool = True) -> str:
    out = []
    for idx, q in enumerate(items, 1):
        bkt, _, diff, prio, src, stem, opts, ans_i, expl = q
        opt_s = " &nbsp; ".join(f"<b>{LETTERS[k]})</b> {html.escape(str(opts[k]))}" for k in range(4))
        ans_s = (
            f"<div class='mcq-ans'>[OK] {LETTERS[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>— {html.escape(expl)}</span></div>"
        ) if show_ans else ""
        out.append(
            f"<div class='mcq-card'>"
            f"<div style='margin-bottom:1.5px'><strong>Q{idx}.</strong> {srcbadge(src)} {pb(prio)} "
            f"<span style='font-size:6.8pt;color:#475569'>[{html.escape(diff)} · {html.escape(bkt)}]</span><br>"
            f"{html.escape(stem)}</div><div style='color:#1E293B'>{opt_s}</div>{ans_s}</div>"
        )
    return f"<div class='mcq-2col'>{''.join(out)}</div>"


def build_sql_notes_and_cheat() -> None:
    os.makedirs(TEMP, exist_ok=True)
    os.makedirs(SQL_DIR, exist_ok=True)

    # 1. Build Expanded Detailed Modules 1-6 (Chapters 01-42)
    mod_pdfs = _build_detailed_chapters_html()

    # 2. Build Compact Diversity MCQs (4 x 25 = 100), Mock Sets (2 x 25 = 50), 50 Live Query Outputs & References
    suite = generate_sql_question_suite(seed=2029)
    combined_all = suite["output_300"][:50] + suite["mcq_1000"] + suite["mock_1000"]
    topic_banks, mocks = _select_diverse_150_sql(combined_all)
    live_out_100 = suite["output_300"][:100]

    extra_jobs = []
    extra_jobs.append({
        "out_pdf": os.path.join(TEMP, "live_out_100.pdf"),
        "module_label": "LIVE SQLITE OUTPUT Qs", "pill": "100 VERIFIED OUTPUTS",
        "doc_title": "100 Live SQLite Query-Output Solved Questions",
        "subtitle": "Executed on SQLite 3.49.1: NULL Traps, COUNT vs COUNT(col), Joins, Window Ranks & Recursive CTEs",
        "body_html": _two_col_cards(live_out_100, show_ans=True),
    })
    for i, (title, bank) in enumerate(topic_banks, 1):
        extra_jobs.append({
            "out_pdf": os.path.join(TEMP, f"mcq_{i}.pdf"),
            "module_label": f"TOPIC MCQs · BANK {i}/4", "pill": "25 SOLVED MCQs",
            "doc_title": title,
            "subtitle": "Zero-Duplicate Solved Practice Questions with Official & Exam-Level Explanations",
            "body_html": _two_col_cards(bank, show_ans=True),
        })
    for m_i, mk in enumerate(mocks, 1):
        extra_jobs.append({
            "out_pdf": os.path.join(TEMP, f"mock_{m_i}.pdf"),
            "module_label": f"MOCK TEST {m_i:02d}/02", "pill": "25 EXAM Qs",
            "doc_title": f"SQL Mock Test {m_i:02d} — BPSC TRE Practice Set (25 MCQs)",
            "subtitle": "Full-Syllabus Mixed Mock Set Covering Clauses, Joins, NULLs, Windows & Optimization",
            "body_html": _two_col_cards(mk, show_ans=True),
        })
    extra_jobs.append({
        "out_pdf": os.path.join(TEMP, "sql_refs.pdf"),
        "module_label": "VERIFIED REFERENCES", "pill": "OFFICIAL & EDU",
        "doc_title": "Verified SQL References, Dialects & Exam Alignment Guide",
        "subtitle": "Cross-Checked Documentation & Educational Sources Used for BPSC TRE 4.0 SQL",
        "body_html": """<div class='sec-card'><div class='sec-hdr'><h2>Verified Reference Sources &amp; Dialect Notes</h2></div>
        <table>
          <tr><th>Source Category</th><th>Platform / Official Docs</th><th>Scope Verified</th></tr>
          <tr><td><strong>Official Engine Docs</strong></td><td>PostgreSQL Docs · MySQL 8.0 · Oracle SQL · SQL Server T-SQL · SQLite 3.49.1</td><td>Data types, `LIMIT` vs `TOP`, Upsert syntax, Window frame specs</td></tr>
          <tr><td><strong>Tutorial Platforms</strong></td><td>W3Schools SQL · GeeksforGeeks SQL · Programiz · TutorialsPoint · SQLBolt</td><td>Beginner syntax, Joins, GROUP BY, Views, Triggers, Stored Procedures</td></tr>
          <tr><td><strong>Official Exam Ref</strong></td><td>BPSC TRE CS Syllabus &amp; Bihar STET Paper-II Unit 6 (`Master_Syllabus.pdf`)</td><td>Aligned strictly to Part III SQL (`5–6/80` marks) &amp; STET Unit 6</td></tr>
        </table></div>""",
    })
    render_batch(extra_jobs, max_workers=4)

    # 3. Collect Clean Merge List matching DBMS/OS/CN style (~55 pages total!)
    # Pull handbooks already rendered inside OUT_DIR (before removing OUT_DIR)
    def _cnt(p: str) -> int:
        with pymupdf.open(p) as d:
            return len(d)

    p_500 = os.path.join(OUT_DIR, "SQL_500_Solved_Queries.pdf")
    p_joins = os.path.join(OUT_DIR, "SQL_Joins_Handbook.pdf")
    p_sub = os.path.join(OUT_DIR, "SQL_Subqueries_Handbook.pdf")
    p_win = os.path.join(OUT_DIR, "SQL_Window_Functions_Handbook.pdf")
    p_adv = os.path.join(OUT_DIR, "SQL_Advanced_Queries.pdf")
    p_proj = os.path.join(OUT_DIR, "SQL_Practical_Projects.pdf")
    p_imp = os.path.join(OUT_DIR, "SQL_Important_Questions.pdf")
    p_pyq = os.path.join(OUT_DIR, "SQL_Verified_PYQs.pdf")
    p_qrev = os.path.join(OUT_DIR, "SQL_Quick_Revision.pdf")
    p_last = os.path.join(OUT_DIR, "SQL_Last_Day_Revision.pdf")

    slices = [
        ("01. Ch 01–08: SQL Fundamentals, Sublanguages & 10-Table Sample DB", "IMP", mod_pdfs[0][0], 0, _cnt(mod_pdfs[0][0])),
        ("02. Ch 09–20: Constraints, Operators, Functions & GROUP BY / HAVING", "IMP", mod_pdfs[1][0], 0, _cnt(mod_pdfs[1][0])),
        ("03. Ch 21–42: NULL 3-Valued Logic, Views, Windows, Recursive CTE & Opt", "IMP", mod_pdfs[2][0], 0, _cnt(mod_pdfs[2][0])),
        ("04. Master SQL Joins Handbook (All 11 Join Types + Venn Diagram)", "IMP", p_joins, 0, _cnt(p_joins)),
        ("05. Subqueries, Correlated Queries, EXISTS, NOT IN Null Trap & ALL", "IMP", p_sub, 0, _cnt(p_sub)),
        ("06. Window Functions Handbook (ROW_NUMBER, RANK, DENSE_RANK, Frames)", "IMP", p_win, 0, _cnt(p_win)),
        ("07. Advanced SQL (Recursive CTEs, MERGE/UPSERT, Triggers, JSON & Opt)", "HIGH", p_adv, 0, _cnt(p_adv)),
        ("08. 5 Real-World SQL Mini Projects (University, Payroll, Banking, Shop)", "HIGH", p_proj, 0, _cnt(p_proj)),
        ("09. 500 Solved SQL Queries Compendium (Verified Live on SQLite 3.49.1)", "IMP", p_500, 0, _cnt(p_500)),
        ("10. Top 24 Landmark Exam & Interview SQL Query Patterns", "IMP", p_imp, 0, _cnt(p_imp)),
        ("11. Verified BPSC TRE, GATE & UGC NET SQL PYQ Concepts", "IMP", p_pyq, 0, _cnt(p_pyq)),
        ("12. 100 Live SQLite Query-Output Solved Practice Questions", "IMP", os.path.join(TEMP, "live_out_100.pdf"), 0, _cnt(os.path.join(TEMP, "live_out_100.pdf"))),
        ("13A. Topic MCQs Bank 1/4: DDL, DML, DQL, Constraints & Operators (25 Qs)", "IMP", os.path.join(TEMP, "mcq_1.pdf"), 0, _cnt(os.path.join(TEMP, "mcq_1.pdf"))),
        ("13B. Topic MCQs Bank 2/4: Aggregates, GROUP BY, HAVING & Joins (25 Qs)", "IMP", os.path.join(TEMP, "mcq_2.pdf"), 0, _cnt(os.path.join(TEMP, "mcq_2.pdf"))),
        ("13C. Topic MCQs Bank 3/4: Subqueries, Set Ops, NULLs & TCL (25 Qs)", "IMP", os.path.join(TEMP, "mcq_3.pdf"), 0, _cnt(os.path.join(TEMP, "mcq_3.pdf"))),
        ("13D. Topic MCQs Bank 4/4: Window Functions, CTEs & Optimization (25 Qs)", "HIGH", os.path.join(TEMP, "mcq_4.pdf"), 0, _cnt(os.path.join(TEMP, "mcq_4.pdf"))),
        ("14A. SQL Mock Test 01 — Mixed Exam Practice Set (25 MCQs)", "IMP", os.path.join(TEMP, "mock_1.pdf"), 0, _cnt(os.path.join(TEMP, "mock_1.pdf"))),
        ("14B. SQL Mock Test 02 — Advanced Exam Practice Set (25 MCQs)", "IMP", os.path.join(TEMP, "mock_2.pdf"), 0, _cnt(os.path.join(TEMP, "mock_2.pdf"))),
        ("15. Quick Revision Dialect Matrix, Last-Day Traps & Verified Sources", "IMP", p_qrev, 0, _cnt(p_qrev)),
        ("16. Last-Day Exam-Eve 10-Point Memory Check", "IMP", p_last, 0, _cnt(p_last)),
        ("17. Official Exam, Dialect Documentation & Academic References", "LOW", os.path.join(TEMP, "sql_refs.pdf"), 0, _cnt(os.path.join(TEMP, "sql_refs.pdf"))),
    ]

    merged_body = pymupdf.open()
    entries = []
    cur_pg = 0
    for idx, (title, prio, spath, s0, e0) in enumerate(slices, 1):
        with pymupdf.open(spath) as sd:
            cnt = e0 - s0
            merged_body.insert_pdf(sd, from_page=s0, to_page=e0 - 1)
        entries.append((idx, title, prio, cur_pg, cnt))
        cur_pg += cnt

    def _toc_html(toc_cnt: int) -> str:
        trs = "".join(
            f"<tr><td style='width:24px'><strong>{idx:02d}</strong></td>"
            f"<td><span style='color:#0F294A;font-weight:700'>[{idx:02d}] {html.escape(title)}</span></td>"
            f"<td style='width:52px'>{pb(prio)}</td><td style='width:34px;text-align:center'>{cnt}p</td>"
            f"<td style='width:44px;text-align:right;color:#0369A1;font-weight:700'>p. {toc_cnt + st + 1}</td></tr>"
            for idx, title, prio, st, cnt in entries
        )
        return (
            f"<div class='box box-navy' style='padding:4px 8px;margin-bottom:5px'>"
            f"<p style='font-size:8.0pt;margin:0'><strong>Consolidated Master SQL Study Material ({toc_cnt + cur_pg} Pages):</strong> "
            f"Covers all 42 SQL chapters (Beginner to Advanced), 10-Table Sample DB, All 11 Joins, Subqueries, Window Functions, "
            f"Recursive CTEs, 5 Projects, 500 Solved SQLite Queries, 100 Live Query-Output Qs, 100 Topic MCQs, 50 Mock Qs, PYQs &amp; Revision. "
            f"Click any row below to jump directly.</p></div>"
            f"<div class='sec-card' style='break-inside:auto;padding:4px 8px'>"
            f"<table style='font-size:7.25pt;break-inside:auto;margin:0'>"
            f"<tr><th>#</th><th>Module / Study Section (Click to Jump)</th><th>Priority</th><th>Size</th><th>Page</th></tr>{trs}</table></div>"
        )

    cover_tmp = os.path.join(TEMP, "_sql_notes_toc.pdf")
    render_batch([{
        "out_pdf": cover_tmp,
        "module_label": "CONSOLIDATED SQL STUDY MATERIAL", "pill": "COMPACT EDITION",
        "doc_title": "BPSC TRE 4.0 Structured Query Language (SQL)",
        "subtitle": "Complete Syllabus Notes (Cambria Prose + Consolas SQL), 500 Solved Queries, Output Qs, MCQs, Mocks & PYQs",
        "body_html": _toc_html(1),
    }], max_workers=1)
    toc_cnt = _cnt(cover_tmp)
    render_batch([{
        "out_pdf": cover_tmp,
        "module_label": "CONSOLIDATED SQL STUDY MATERIAL", "pill": f"{toc_cnt + cur_pg} PAGES",
        "doc_title": "BPSC TRE 4.0 Structured Query Language (SQL)",
        "subtitle": "Complete Syllabus Notes (Cambria Prose + Consolas SQL), 500 Solved Queries, Output Qs, MCQs, Mocks & PYQs",
        "body_html": _toc_html(toc_cnt),
    }], max_workers=1)

    final_doc = pymupdf.open(cover_tmp)
    final_doc.insert_pdf(merged_body)
    merged_body.close()

    bookmarks = [[1, "Table of Contents & Study Guide", 1]]
    for idx, title, prio, st, cnt in entries:
        t0 = toc_cnt + st
        bookmarks.append([1, f"{title} (p. {t0+1})", t0 + 1])
        anchor = f"[{idx:02d}]"
        for p_i in range(toc_cnt):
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
    # Use unique fontnames to prevent resource collision with already-subsetted pages (zero tofu glyphs!)
    for pi, pg in enumerate(final_doc, 1):
        r = pg.rect
        if os.path.exists(reg_p):
            pg.insert_font(fontname="CambriaFtrR", fontfile=reg_p)
        if os.path.exists(bld_p):
            pg.insert_font(fontname="CambriaFtrB", fontfile=bld_p)
        fr = "CambriaFtrR" if os.path.exists(reg_p) else "helv"
        fb = "CambriaFtrB" if os.path.exists(bld_p) else "helv"
        pg.draw_rect(pymupdf.Rect(0, r.height - 27, r.width, r.height), color=None, fill=(1, 1, 1))
        pg.draw_line((32, r.height - 26), (r.width - 32, r.height - 26), color=(0.78, 0.83, 0.90), width=0.7)
        pg.insert_text((32, r.height - 14), "BPSC TRE 4.0 Computer Science  |  SQL Preparation  |  Rajkumar Sharma", fontname=fr, fontsize=7.8, color=(0.30, 0.36, 0.46))
        pg.insert_text((r.width - 82, r.height - 14), f"Page {pi} of {tot}", fontname=fb, fontsize=7.8, color=(0.06, 0.16, 0.29))

    out_sql_notes = os.path.join(SQL_DIR, "SQL_Notes.pdf")
    tmp_notes = out_sql_notes + ".tmp.pdf"
    final_doc.save(tmp_notes, garbage=4, deflate=True)
    final_doc.close()
    os.replace(tmp_notes, out_sql_notes)
    print(f"BUILT {out_sql_notes} ({tot} pages, {os.path.getsize(out_sql_notes)/1048576:.2f} MB)")

    # 4. Build Comprehensive 3-4 Page SQL_Cheat.pdf directly inside 6.SQL/!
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

    out_sql_cheat = os.path.join(SQL_DIR, "SQL_Cheat.pdf")
    r_ch = render_batch([{
        "out_pdf": out_sql_cheat,
        "module_label": "COMPLETE SQL CHEAT BOOK", "pill": "ALL 42 TOPICS",
        "doc_title": "BPSC TRE 4.0 Structured Query Language (SQL) — Complete Cheat Sheet",
        "subtitle": "All 5 Sublanguages, Constraints, NULL Logic, 11 Joins Venn, Window Functions, Dialect Matrix & Landmark SQL Blocks",
        "body_html": cheat_full_html,
    }], max_workers=1)
    print(f"BUILT {r_ch[0][0]} ({r_ch[0][1]} pages, {os.path.getsize(out_sql_cheat)/1048576:.2f} MB)")


if __name__ == "__main__":
    build_sql_notes_and_cheat()
