"""
Builds f:\\PDF Maker\\BPSC TRE 4.0\\SQL\\SQL_Notes.pdf and SQL_Cheat.pdf
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from bpsc_tre4_engine import build_cheat_pdf, build_marks_analysis_pdf

BASE_OUT = r"f:\PDF Maker\BPSC TRE 4.0"


def main():
    d_sql = os.path.join(BASE_OUT, "6.SQL")
    os.makedirs(d_sql, exist_ok=True)

    # 1. SQL_Notes.pdf (Marks Analysis + Topic Depth + Exam Strategy Notes)
    build_marks_analysis_pdf(
        os.path.join(d_sql, "SQL_Notes.pdf"),
        "SQL",
        "Structured Query Language (SQL)",
        "Scope: DDL/DML/DCL/TCL, Constraints, ALTER TABLE, SELECT Clauses (WHERE/GROUP BY/HAVING/ORDER BY), Joins, Nested Subqueries, Math/Text/Date/Aggregate MySQL Functions & Python–SQL",
        (5, 6, 5, 5),
        "Consistent 5–6 Qs/year (~6.2%–7.5% of Part III Core CS + 5M in STET)! Every BPSC paper strictly tests SQL execution order (`FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY`), `COUNT(*)` vs `COUNT(col)` NULL handling, 1-indexed MySQL `SUBSTR`/`INSTR`, `ROUND` with negative decimals, Join row/column math, and `mysql.connector` cursor fetching.",
        [
            ("SELECT Clauses, GROUP BY, HAVING & ORDER BY", 2, 3, 2, 2, "High", "WHERE vs HAVING, DISTINCT, IN/BETWEEN/LIKE (% _), IS NULL, Aliasing"),
            ("MySQL Functions: Math, Text, Date & Aggregate", 1, 2, 2, 2, "High", "POWER/ROUND/MOD, SUBSTR/MID/INSTR/TRIM, NOW/MONTHNAME, COUNT(*) vs COUNT(col)"),
            ("DDL, DML, DCL, TCL, Constraints & ALTER", 1, 1, 0, 1, "High", "CREATE/ALTER/DROP/TRUNCATE, DELETE vs TRUNCATE, CHECK/UNIQUE/PK/FK"),
            ("SQL Joins, Subqueries & Python–SQL Connector", 1, 0, 1, 0, "Medium", "Cartesian/Equi/Natural/Outer Joins, IN/EXISTS, fetchone/fetchall/rowcount/commit"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "5 Qs — `DELETE` vs `TRUNCATE` vs `DROP`, `CHAR(n)` vs `VARCHAR(n)`, `LIKE` wildcard matching (`%` vs `_`)."),
            ("TRE 2.0 (Dec 2023)", "5 Qs — `WHERE` vs `HAVING` with `GROUP BY`, `Natural Join` column elimination, and `ROUND(456.78, -2)` negative rounding."),
            ("TRE 3.0 & STET", "5 Qs (TRE) / ~5M (STET) — MySQL 1-indexed `SUBSTR`/`INSTR` tracing, `COUNT(*)` counting NULLs vs `AVG(col)` ignoring NULLs, and `conn.commit()` requirement!"),
        ],
        [
            "<strong><code>NULL</code> Arithmetic &amp; Comparisons:</strong> Any arithmetic with `NULL` yields `NULL` (`10 + NULL = NULL`); `NULL = NULL` is Unknown (FALSE in `WHERE`!) — MUST write <code>col IS NULL</code> or <code>col IS NOT NULL</code>.",
            "<strong>1-Indexed MySQL String Rule:</strong> In <code>MID(s, pos, len)</code> / <code>SUBSTR(s, pos, len)</code> / <code>INSTR(s, sub)</code>, position counting ALWAYS starts from <strong>1</strong> (`INSTR('COMPUTER','UT') = 5`)!",
            "<strong><code>Aggregate</code> + <code>GROUP BY</code> Rule:</strong> Any non-aggregated column in `SELECT` MUST appear in `GROUP BY`; `WHERE` CANNOT contain aggregates like `AVG()` or `COUNT()` — use `HAVING`!",
        ],
        [
            "Verify Join output shape fast: Cartesian `m×n` rows (`c1+c2` cols); Equi-Join keeps both duplicate join columns; Natural Join removes 1 duplicate join column!",
            "Watch `TRUNCATE` vs `DELETE`: `DELETE` is DML (uses `WHERE`, can `ROLLBACK`, triggers fire); `TRUNCATE` is auto-commit DDL (wipes all rows instantly, resets `AUTO_INCREMENT`).",
            "Remember `AVG(col)` = `SUM(col) / COUNT(col)` (divides ONLY by non-NULL count, NOT total rows!).",
        ],
    )

    # 2. SQL_Cheat.pdf (Complete Concise SQL Cheat Sheet)
    c_sql = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. SQL Sublanguages &amp; Table Schema / Constraints</h2>
        <ul class="pts">
          <li><strong>DDL (Auto-Commit Schema):</strong> <code>CREATE, ALTER, DROP, TRUNCATE, RENAME</code>.</li>
          <li><strong>DML (Data, Rollbackable):</strong> <code>INSERT, UPDATE, DELETE</code> | <strong>DQL:</strong> <code>SELECT</code>.</li>
          <li><strong>DCL (Security):</strong> <code>GRANT, REVOKE</code> | <strong>TCL (Txn):</strong> <code>COMMIT, ROLLBACK, SAVEPOINT</code>.</li>
          <li><strong><code>CHAR(n)</code> vs <code>VARCHAR(n)</code>:</strong> `CHAR(10)` fixed length (right-padded spaces, fast); `VARCHAR(10)` variable length (saves disk/RAM).</li>
          <li><strong>Key Constraints:</strong> <code>PRIMARY KEY</code> (Unique + NOT NULL, 1/table), <code>UNIQUE</code> (allows NULLs), <code>FOREIGN KEY</code> (Referential Integrity, `ON DELETE CASCADE`), <code>CHECK (age>=18)</code>, <code>DEFAULT</code>.</li>
        </ul>
        <pre class="code">ALTER TABLE emp ADD salary INT DEFAULT 30000;
ALTER TABLE emp MODIFY name VARCHAR(50);
ALTER TABLE emp DROP COLUMN temp_col;</pre>
      </div>
      <div class="card cheat-sec">
        <h2>2. Query Clauses, Operators &amp; Joins</h2>
        <ul class="pts">
          <li><strong>Execution Order:</strong> <code>FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT</code>.</li>
          <li><strong><code>WHERE</code> vs <code>HAVING</code>:</strong> <code>WHERE</code> filters individual rows BEFORE grouping (no agg fns); <code>HAVING</code> filters grouped buckets AFTER `GROUP BY`.</li>
          <li><strong>Operators:</strong> <code>BETWEEN 10 AND 20</code> (<strong>both inclusive!</strong>) · <code>IN ('CS','IT')</code> · <code>IS NULL</code> · <code>LIKE 'A_c%'</code> (`_` = 1 char, `%` = 0+ chars).</li>
          <li><strong>Join Types:</strong> <strong>CROSS</strong> (`m×n` rows) · <strong>EQUI</strong> (`=` keeps dup cols) · <strong>NATURAL</strong> (drops dup col) · <strong>LEFT OUTER</strong> (all left rows + NULLs) · <strong>SELF JOIN</strong> (table aliases `e1, e2`).</li>
          <li><strong>Set Ops:</strong> <code>UNION</code> (distinct) vs <code>UNION ALL</code> (keeps dups, faster!) vs <code>INTERSECT</code>.</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. MySQL Built-In Functions (1-Indexed Strings!)</h2>
        <table class="cheat-tbl">
          <tr><th>Group</th><th>Functions &amp; Exact Exam Outputs</th></tr>
          <tr><td><strong>Math</strong></td><td><code>POWER(2,3)→8</code> · <code>MOD(17,5)→2</code> · <code>SQRT(16)→4</code><br><code>ROUND(15.768, 1)→15.8</code> · <strong><code>ROUND(456.78, -2)→500</code></strong></td></tr>
          <tr><td><strong>String</strong></td><td><code>UCASE/UPPER('ai')→'AI'</code> · <code>LENGTH('SQL ')→4</code><br><code>SUBSTR/MID('PYTHON', 3, 2)→'TH'</code> · <code>INSTR('PROGRAM','OG')→3</code><br><code>LEFT('BPSC',2)→'BP'</code> · <code>RIGHT('BPSC',2)→'SC'</code> · <code>TRIM(' hi ')→'hi'</code></td></tr>
          <tr><td><strong>Date</strong></td><td><code>NOW()</code> (datetime) · <code>CURDATE()</code> · <code>YEAR('2024-07-19')→2024</code><br><code>MONTH('2024-07-19')→7</code> · <code>MONTHNAME(...)→'July'</code> · <code>DAYNAME(...)→'Friday'</code></td></tr>
          <tr><td><strong>Aggregate</strong></td><td><code>MAX, MIN, SUM, AVG, COUNT(col)</code> <strong>ignore NULLs!</strong><br><strong><code>COUNT(*)</code> counts ALL rows INCLUDING NULL rows!</strong></td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>4. Subqueries, Views &amp; Python–MySQL</h2>
        <ul class="pts">
          <li><strong>Subqueries:</strong> Inner query runs first (`WHERE sal &gt; (SELECT AVG(sal) FROM emp)`). Multi-row ops: `IN`, `ANY`, `ALL`, `EXISTS`.</li>
          <li><strong>Views:</strong> Virtual table defined by a stored `SELECT` query (`CREATE VIEW v AS SELECT ...`) — occupies no physical row storage!</li>
        </ul>
        <pre class="code">import mysql.connector as mc
con = mc.connect(host="localhost", user="root", passwd="pw", database="db")
cur = con.cursor()
cur.execute("SELECT name FROM emp WHERE sal &gt;= %s", (50000,))
one = cur.fetchone()        # Single tuple or None
all_rows = cur.fetchall()   # List of tuples [(...), (...)]
cur.execute("UPDATE emp SET sal = sal + 5000")
con.commit()                # Mandatory for INSERT/UPDATE/DELETE!
con.close()</pre>
      </div>
    </div>"""

    build_cheat_pdf(
        os.path.join(d_sql, "SQL_Cheat.pdf"),
        "SQL",
        "Structured Query Language (SQL)",
        "Cheat Sheet: DDL/DML/Constraints, Clauses, Joins, MySQL 1-Indexed Functions, NULL Traps & Python Connector",
        c_sql,
        [
            ("Column x = [10, NULL, 30, NULL]: COUNT(*) vs COUNT(x) vs AVG(x)?", "COUNT(*) = 4 | COUNT(x) = 2 | AVG(x) = (10+30)/2 = 20!"),
            ("Output of ROUND(748.56, -1) and ROUND(748.56, -2)?", "750 and 700 (negative 2nd arg rounds left of decimal point!)"),
            ("Output of INSTR('DATABASE', 'BASE') vs MID('DATABASE', 5, 3)?", "INSTR = 5 | MID = 'BAS' (1-indexed!)"),
            ("Does SELECT ... BETWEEN 5 AND 10 include 5 and 10?", "YES — SQL BETWEEN is INCLUSIVE of both boundary endpoints!"),
            ("DELETE vs TRUNCATE vs DROP?", "DELETE = DML (filtered, rollbackable); TRUNCATE = DDL (all rows, resets auto_inc); DROP = destroys table schema!"),
        ],
    )
    print("Built SQL/SQL_Notes.pdf and SQL/SQL_Cheat.pdf cleanly.")


if __name__ == "__main__":
    main()
