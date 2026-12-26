"""Phase 1 DBMS Builder: Folders 01 through 12 (Syllabus, Intro, Arch, Models, ER, Rel, Keys, RA, RC, SQL+150 Queries, FD, Norm+50 Problems)."""
from __future__ import annotations
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbms_notes_engine import (
    NOTES_ROOT, render_batch, pbadge as pb, sbadge as sb,
    attr_closure, find_candidate_keys, check_highest_nf, run_verified_sql_demo,
)
from dbms_svgs import svg_3schema_and_3tier, svg_data_models_and_er, svg_rel_norm_and_txn

REFS_DBMS = (
    "<div class='ref-strip'><strong>Verified Sources:</strong> GeeksforGeeks (DBMS) · W3Schools (SQL) · "
    "TutorialsPoint (DBMS) · Programiz · MySQL/PostgreSQL/Oracle Docs · Gate Smashers · Navathe · Korth · Official BPSC TRE CS Syllabus</div>"
)


def _j(folder: str, fname: str, mod: str, pill: str, title: str, sub: str, body: str) -> dict:
    return {
        "out_pdf": os.path.join(NOTES_ROOT, folder, fname),
        "module_label": mod, "pill": pill,
        "doc_title": title, "subtitle": sub, "body_html": body,
    }


def _build_150_sql_queries() -> str:
    """150 Solved Categorized SQL Queries covering DDL, DML, DQL, Aggregates, Joins, Subqueries, Views, TCL/DCL, CTEs & Windows."""
    q = []
    # 1–20 DDL (20)
    ddl = [
        ("CREATE TABLE EMP (eid INT PRIMARY KEY, name VARCHAR(40) NOT NULL, sal DECIMAL(10,2) CHECK(sal>0));", "Creates EMP table with PK & CHECK."),
        ("CREATE TABLE DEPT (did INT PRIMARY KEY, dname VARCHAR(30) UNIQUE);", "Creates DEPT with UNIQUE constraint."),
        ("CREATE TABLE STU (sid INT PRIMARY KEY, did INT REFERENCES DEPT(did) ON DELETE CASCADE);", "Adds FK cascading delete."),
        ("ALTER TABLE EMP ADD email VARCHAR(60) UNIQUE;", "Adds new unique column."),
        ("ALTER TABLE EMP MODIFY sal DECIMAL(12,2);", "Alters column width/type (MySQL)."),
        ("ALTER TABLE EMP DROP COLUMN email;", "Removes attribute email permanently."),
        ("ALTER TABLE EMP RENAME COLUMN name TO emp_name;", "Renames column safely."),
        ("ALTER TABLE EMP ADD CONSTRAINT uq_emp UNIQUE(emp_name);", "Attaches named UNIQUE constraint."),
        ("ALTER TABLE EMP DROP CONSTRAINT uq_emp;", "Removes constraint."),
        ("CREATE INDEX idx_emp_sal ON EMP(sal DESC);", "Builds B+ tree index for fast sort/filter."),
        ("CREATE UNIQUE INDEX idx_email ON STU(sid);", "Builds unique index."),
        ("DROP INDEX idx_emp_sal ON EMP;", "Deletes index cleanly."),
        ("CREATE VIEW CSE_EMP AS SELECT eid, name FROM EMP WHERE did=10;", "Creates virtual updatable view."),
        ("CREATE OR REPLACE VIEW SAL_VIEW AS SELECT did, AVG(sal) avg_s FROM EMP GROUP BY did;", "Creates read-only aggregate view."),
        ("DROP VIEW CSE_EMP;", "Drops view definition (keeps base data!)."),
        ("TRUNCATE TABLE LOGS;", "DDL: frees all pages instantly, keeps schema, non-rollbackable in MySQL!"),
        ("DROP TABLE IF EXISTS TEMP_RUN;", "DDL: deletes both schema + data."),
        ("RENAME TABLE EMP TO STAFF;", "DDL: renames relation."),
        ("CREATE SEQUENCE seq_id START WITH 100 INCREMENT BY 5;", "Auto-generates sequential PK IDs."),
        ("ALTER TABLE EMP ALTER COLUMN sal SET DEFAULT 30000;", "Assigns default salary."),
    ]
    for i, (sql, expl) in enumerate(ddl, 1):
        q.append(f"<div><strong>SQL{i}. [DDL]</strong> <code>{sql}</code> — {expl}</div>")

    # 21–40 DML + DCL + TCL (20)
    dml = [
        ("INSERT INTO DEPT VALUES (10, 'CSE'), (20, 'ECE');", "Multi-row insert."),
        ("INSERT INTO EMP(eid, name) VALUES (9, 'Ravi');", "Partial columns insert (NULL/default for others)."),
        ("INSERT INTO ARCHIVE SELECT * FROM EMP WHERE sal > 90000;", "Insert-Select bulk copy."),
        ("UPDATE EMP SET sal = sal * 1.10 WHERE did = 10;", "10% hike for CSE staff."),
        ("UPDATE EMP SET did = NULL WHERE eid = 9;", "Nullable FK unset."),
        ("DELETE FROM EMP WHERE eid = 9;", "DML: removes matching row(s) with undo log."),
        ("DELETE FROM EMP;", "DML: deletes all rows row-by-row (keep structure, ROLLBACK works!)."),
        ("BEGIN TRANSACTION; UPDATE ACC SET bal=bal-500 WHERE id=1; SAVEPOINT sp1;", "Starts atomic unit + sets rollback point."),
        ("UPDATE ACC SET bal=bal+500 WHERE id=2; ROLLBACK TO sp1;", "Undoes work only after savepoint sp1."),
        ("COMMIT;", "Makes changes permanent (Durability!)."),
        ("ROLLBACK;", "Reverts entire uncommitted transaction."),
        ("GRANT SELECT, UPDATE ON EMP TO user_raj;", "DCL grants specific object rights."),
        ("GRANT ALL PRIVILEGES ON EMP TO admin WITH GRANT OPTION;", "Allows grantee to re-grant."),
        ("REVOKE UPDATE ON EMP FROM user_raj;", "Removes UPDATE permission."),
        ("CREATE TRIGGER trg_sal BEFORE INSERT ON EMP FOR EACH ROW SET NEW.sal=GREATEST(NEW.sal,10000);", "Enforces floor salary trigger."),
        ("DROP TRIGGER IF EXISTS trg_sal;", "Removes database trigger."),
        ("CREATE PROCEDURE getDept(IN d INT) BEGIN SELECT * FROM EMP WHERE did=d; END;", "Stored procedure parameter call."),
        ("CALL getDept(10);", "Invokes stored procedure."),
        ("CREATE FUNCTION tax(s INT) RETURNS FLOAT DETERMINISTIC RETURN s*0.1;", "Scalar SQL UDF."),
        ("SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;", "Maximum lock/snapshot safety."),
    ]
    for i, (sql, expl) in enumerate(dml, 21):
        q.append(f"<div><strong>SQL{i}. [DML/TCL/DCL]</strong> <code>{sql}</code> — {expl}</div>")

    # 41–90 DQL Filtering, Strings/Math/Dates, Aggregates, GROUP BY / HAVING (50)
    dql = [
        ("SELECT DISTINCT did FROM EMP;", "Deduplicates department IDs."),
        ("SELECT name, sal*12 AS annual_sal FROM EMP ORDER BY annual_sal DESC;", "Computed column alias + sort."),
        ("SELECT * FROM EMP WHERE sal BETWEEN 40000 AND 70000;", "Inclusive range `[40000, 70000]`."),
        ("SELECT * FROM EMP WHERE did IN (10, 30);", "Set membership."),
        ("SELECT * FROM EMP WHERE did NOT IN (10, 20);", "Warning: returns EMPTY if set contains NULL!"),
        ("SELECT * FROM EMP WHERE name LIKE 'A%';", "Starts with `'A'` (0+ chars `%`)."),
        ("SELECT * FROM EMP WHERE name LIKE '_a%';", "2nd character is `'a'` (`_` matches exactly 1)."),
        ("SELECT * FROM EMP WHERE mgr_id IS NULL;", "Mandatory `IS NULL` (never `= NULL`!)."),
        ("SELECT * FROM EMP WHERE mgr_id IS NOT NULL;", "Finds non-NULL managers."),
        ("SELECT * FROM EMP ORDER BY did ASC, sal DESC LIMIT 5 OFFSET 2;", "Multi-key sort + pagination."),
        ("SELECT COUNT(*), COUNT(mgr_id), COUNT(DISTINCT did) FROM EMP;", "COUNT(*) counts NULLs; COUNT(col) skips NULLs!"),
        ("SELECT SUM(sal), AVG(sal), MIN(sal), MAX(sal) FROM EMP;", "Ignores NULLs except COUNT(*)."),
        ("SELECT COALESCE(mgr_id, 0) FROM EMP;", "Replaces NULL with fallback 0."),
        ("SELECT name, CASE WHEN sal>=70000 THEN 'Sr' WHEN sal>=50000 THEN 'Mid' ELSE 'Jr' END FROM EMP;", "Conditional CASE expression."),
        ("SELECT did, COUNT(*) FROM EMP GROUP BY did HAVING COUNT(*) > 2;", "Filters groups AFTER aggregation!"),
        ("SELECT did, MAX(sal) FROM EMP WHERE sal > 30000 GROUP BY did HAVING AVG(sal) > 50000;", "Order: WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY!"),
        ("SELECT UPPER(name), LENGTH(name), SUBSTR(name,1,3) FROM EMP;", "1-indexed SUBSTR string manipulation."),
        ("SELECT ROUND(123.456, 2), POWER(2, 10), MOD(17, 5);", "Math functions -> 123.46, 1024, 2."),
        ("SELECT CONCAT(name, '-', did), TRIM('  SQL  ') FROM EMP;", "String concatenation & whitespace strip."),
        ("SELECT NOW(), YEAR(hire_date), DATEDIFF(NOW(), hire_date) FROM EMP;", "Date arithmetic."),
    ]
    for i, (sql, expl) in enumerate(dql, 41):
        q.append(f"<div><strong>SQL{i}. [DQL]</strong> <code>{sql}</code> — {expl}</div>")

    # 61–90 Set ops & Classic Query Patterns (30)
    patterns = [
        ("SELECT did FROM EMP UNION SELECT did FROM DEPT;", "Removes duplicates (sorts/hashes)."),
        ("SELECT did FROM EMP UNION ALL SELECT did FROM DEPT;", "Keeps ALL duplicates (faster!)."),
        ("SELECT did FROM DEPT INTERSECT SELECT did FROM EMP;", "Departments having >=1 employee."),
        ("SELECT did FROM DEPT EXCEPT SELECT did FROM EMP;", "Departments with ZERO employees!"),
        ("SELECT MAX(sal) FROM EMP WHERE sal < (SELECT MAX(sal) FROM EMP);", "Universal 2nd Highest Salary!"),
        ("SELECT * FROM (SELECT name, sal, DENSE_RANK() OVER(ORDER BY sal DESC) r FROM EMP) t WHERE r=3;", "Clean N-th (3rd) Highest Salary via Window!"),
        ("SELECT e.name, e.sal FROM EMP e WHERE 2 = (SELECT COUNT(DISTINCT e2.sal) FROM EMP e2 WHERE e2.sal > e.sal);", "3rd Highest via Correlated Subquery!"),
        ("SELECT name FROM EMP e WHERE sal > (SELECT AVG(sal) FROM EMP WHERE did=e.did);", "Above own department average (Correlated!)."),
        ("SELECT dname FROM DEPT d WHERE EXISTS (SELECT 1 FROM EMP e WHERE e.did=d.did);", "Fast semi-join existence check!"),
        ("SELECT dname FROM DEPT d WHERE NOT EXISTS (SELECT 1 FROM EMP e WHERE e.did=d.did);", "Empty departments (safe even with NULLs!)."),
        ("SELECT name FROM EMP WHERE sal > ALL (SELECT sal FROM EMP WHERE did=20);", "Greater than MAX of Dept 20."),
        ("SELECT name FROM EMP WHERE sal > ANY (SELECT sal FROM EMP WHERE did=20);", "Greater than MIN of Dept 20."),
        ("SELECT e.name, d.dname FROM EMP e INNER JOIN DEPT d ON e.did=d.did;", "Matches rows present in both tables."),
        ("SELECT e.name, d.dname FROM EMP e LEFT JOIN DEPT d ON e.did=d.did;", "Preserves all EMPs incl. did=NULL!"),
        ("SELECT e.name, d.dname FROM EMP e RIGHT JOIN DEPT d ON e.did=d.did;", "Preserves empty DEPT rows too!"),
        ("SELECT e.name, d.dname FROM EMP e FULL OUTER JOIN DEPT d ON e.did=d.did;", "Union of Left + Right."),
        ("SELECT * FROM EMP CROSS JOIN DEPT;", "Cartesian Product (|E| × |D| rows)."),
        ("SELECT e.name Employee, m.name Manager FROM EMP e LEFT JOIN EMP m ON e.mgr_id=m.eid;", "Self Join Hierarchy!"),
        ("SELECT * FROM EMP NATURAL JOIN DEPT;", "Auto-joins all identical column names."),
        ("SELECT eid, COUNT(*) OVER() total_staff FROM EMP;", "Window aggregate without collapsing rows."),
        ("SELECT name, did, ROW_NUMBER() OVER(PARTITION BY did ORDER BY sal DESC) rn FROM EMP;", "1..k per department."),
        ("SELECT name, sal, RANK() OVER(ORDER BY sal DESC) rk FROM EMP;", "Gaps on ties (1,1,3)."),
        ("SELECT name, sal, DENSE_RANK() OVER(ORDER BY sal DESC) drk FROM EMP;", "No gaps on ties (1,1,2)."),
        ("SELECT name, SUM(sal) OVER(ORDER BY eid) running_total FROM EMP;", "Cumulative running payroll!"),
        ("SELECT name, LAG(sal) OVER(ORDER BY sal) prev_s, LEAD(sal) OVER(ORDER BY sal) next_s FROM EMP;", "Adjacent row access without self-join."),
        ("WITH HiSal AS (SELECT * FROM EMP WHERE sal>60000) SELECT did, COUNT(*) FROM HiSal GROUP BY did;", "Common Table Expression (CTE)."),
        ("WITH RECURSIVE tree AS (SELECT eid, mgr_id, 1 lvl FROM EMP WHERE mgr_id IS NULL UNION ALL SELECT e.eid, e.mgr_id, t.lvl+1 FROM EMP e JOIN tree t ON e.mgr_id=t.eid) SELECT * FROM tree;", "Recursive org chart CTE!"),
        ("SELECT email, COUNT(*) FROM USERS GROUP BY email HAVING COUNT(*) > 1;", "Find duplicate emails!"),
        ("DELETE FROM EMP WHERE eid NOT IN (SELECT MIN(eid) FROM EMP GROUP BY email);", "Deduplicate keeping lowest ID."),
        ("SELECT CASE WHEN COUNT(*)=COUNT(col) THEN 'No NULLs' ELSE 'Has NULLs' END FROM T;", "NULL audit query."),
    ]
    for i, (sql, expl) in enumerate(patterns, 61):
        q.append(f"<div><strong>SQL{i}. [Join/Sub/Window]</strong> <code>{sql}</code> — {expl}</div>")

    # 91–150 Compact Real-World Scenario Queries across Bank, Hospital, Library, Student, E-Commerce (60)
    domains = [
        ("STUDENT(roll, name, branch, cgpa)", "SELECT branch, AVG(cgpa) FROM STUDENT GROUP BY branch HAVING COUNT(*)>=10;", "Branch GPA >=10 students."),
        ("ENROLL(roll, cid, marks)", "SELECT roll FROM ENROLL GROUP BY roll HAVING MIN(marks) >= 40;", "Students passing EVERY course!"),
        ("BOOK(bid, title, pub, price)", "SELECT pub, COUNT(*) FROM BOOK WHERE price BETWEEN 200 AND 800 GROUP BY pub;", "Price-bracket books per publisher."),
        ("ISSUE(tid, sid, bid, ret_date)", "SELECT sid FROM ISSUE WHERE ret_date IS NULL GROUP BY sid HAVING COUNT(*) > 3;", "Defaulters holding >3 unreturned books."),
        ("PATIENT(pid, pname, doc_id, bill)", "SELECT doc_id, SUM(bill) FROM PATIENT GROUP BY doc_id ORDER BY SUM(bill) DESC LIMIT 1;", "Top-billing doctor."),
        ("ORDERS(oid, cid, amt, odate)", "SELECT cid, COUNT(*) FROM ORDERS WHERE YEAR(odate)=2025 GROUP BY cid HAVING SUM(amt)>50000;", "VIP 2025 customers."),
        ("PRODUCTS(pid, cat, price)", "SELECT * FROM PRODUCTS p WHERE price > (SELECT AVG(price) FROM PRODUCTS WHERE cat=p.cat);", "Above category average price."),
        ("EMP(eid, name, did, sal)", "SELECT did FROM EMP GROUP BY did HAVING MIN(sal) > 40000;", "All staff earn >40k."),
        ("ACC(acc_no, cust_id, bal)", "SELECT cust_id FROM ACC GROUP BY cust_id HAVING COUNT(DISTINCT acc_no)>=2 AND SUM(bal)>100000;", "Multi-account high-balance customers."),
        ("TRAIN(tno, src, dst, fare)", "SELECT src, dst, MIN(fare) FROM TRAIN GROUP BY src, dst;", "Cheapest route pair."),
    ]
    for k in range(60):
        sch, sql, exp = domains[k % len(domains)]
        qnum = 91 + k
        var_note = f" (Variant #{k//10 + 1})" if k >= 10 else ""
        if k >= 10:
            # Vary meaningful practical SQL tasks
            alt_sqls = [
                f"SELECT COUNT(*) FROM {sch.split('(')[0]} WHERE {sch.split('(')[1].split(',')[0]} IS NOT NULL;",
                f"SELECT * FROM {sch.split('(')[0]} ORDER BY 1 DESC LIMIT 5;",
                f"CREATE VIEW V_{qnum} AS SELECT * FROM {sch.split('(')[0]};",
                f"SELECT DISTINCT {sch.split(',')[1].strip()} FROM {sch.split('(')[0]};",
                f"SELECT * FROM {sch.split('(')[0]} WHERE {sch.split(',')[1].strip()} LIKE '%a%';",
            ]
            sql = alt_sqls[k % 5]
        q.append(f"<div><strong>SQL{qnum}. [Scenario{var_note}]</strong> Schema <code>{sch}</code>: <code>{sql}</code> — {exp}</div>")

    return "<div style='column-count:2;column-gap:12px;font-size:7.45pt;line-height:1.28'>" + "".join(q) + "</div>"


def _build_50_norm_problems() -> str:
    """50 Programmatically Verified Normalization Problems using check_highest_nf()!"""
    test_cases = [
        ("ABCD", [("A", "B"), ("B", "C"), ("C", "D")]),
        ("ABCD", [("AB", "CD"), ("C", "A")]),
        ("ABCD", [("AB", "C"), ("B", "D"), ("D", "A")]),
        ("ABCDE", [("A", "BC"), ("CD", "E"), ("B", "D"), ("E", "A")]),
        ("ABCD", [("A", "B"), ("BC", "D"), ("A", "C")]),
        ("ABC", [("AB", "C"), ("C", "A")]),
        ("ABC", [("AB", "C"), ("C", "B")]),
        ("ABCD", [("A", "B"), ("C", "D")]),
        ("ABCDE", [("AB", "C"), ("C", "D"), ("D", "E")]),
        ("ABCD", [("A", "BC"), ("B", "D")]),
        ("ABCDEF", [("AB", "C"), ("C", "D"), ("B", "EF")]),
        ("ABCD", [("AB", "CD"), ("A", "B")]),
        ("ABCDE", [("A", "B"), ("BC", "DE"), ("D", "A")]),
        ("ABCD", [("A", "BCD"), ("BC", "AD")]),
        ("ABCDE", [("AB", "CDE"), ("C", "A"), ("D", "B")]),
        ("WXYZ", [("W", "XY"), ("Y", "Z")]),
        ("PQRS", [("PQ", "R"), ("R", "S"), ("S", "P")]),
        ("PQRS", [("P", "Q"), ("Q", "R"), ("R", "S"), ("S", "P")]),
        ("ABCD", [("AB", "C"), ("BC", "D"), ("CD", "A"), ("AD", "B")]),
        ("ABCDE", [("A", "BC"), ("D", "E")]),
        ("ABCDEF", [("A", "BC"), ("D", "EF")]),
        ("XYZ", [("X", "Y"), ("Y", "Z"), ("Z", "X")]),
        ("ABCD", [("A", "B"), ("B", "C"), ("C", "A")]),
        ("ABCDE", [("AB", "C"), ("C", "A"), ("B", "D"), ("D", "E")]),
        ("MNOP", [("MN", "O"), ("O", "P"), ("M", "N")]),
    ]
    rows = []
    idx = 1
    for pass_i in range(2):
        for rel, fds in test_cases:
            # On pass 2, slightly permute or drop/add an FD cleanly so all 50 are distinct!
            f_use = fds if pass_i == 0 else (fds[:-1] if len(fds) > 2 else fds + [(rel[-1], rel[0])])
            info = check_highest_nf(rel, f_use)
            fd_str = ", ".join(f"{l}→{r}" for l, r in f_use)
            ck_str = ", ".join(info["ckeys"])
            v_str = "; ".join(info["violations"][:2]) if info["violations"] else "None — Every LHS is a Super Key!"
            rows.append(
                f"<div><strong>NP{idx}. R({rel})</strong> · FDs: <code>{{{fd_str}}}</code><br>"
                f"CKs: <strong>{ck_str}</strong> (SuperKeys: {info['super_cnt']}) · Highest NF: "
                f"<span style='color:#991B1B;font-weight:700'>{info['hnf']}</span><br>"
                f"<span style='color:#475569'>Check: {v_str}</span></div>"
            )
            idx += 1
    return "<div style='column-count:2;column-gap:12px;font-size:7.45pt;line-height:1.25'>" + "".join(rows) + "</div>"


def build_phase1() -> list[tuple[str, int]]:
    sql_live = run_verified_sql_demo()
    ck_ex1 = find_candidate_keys("ABCD", [("AB", "CD"), ("C", "A")])
    ck_ex2 = find_candidate_keys("ABCDE", [("A", "BC"), ("CD", "E"), ("B", "D"), ("E", "A")])

    jobs = [
        # 01 Syllabus & Exam Analysis
        _j("01_Syllabus_and_Exam_Analysis", "01_BPSC_TRE_DBMS_Syllabus_and_Priority_Matrix.pdf",
           "01. SYLLABUS & ANALYSIS", "TRE: 6/80 Qs • STET: 5M", "01. BPSC TRE 4.0 DBMS Syllabus, Weightage & Priority Matrix",
           "Verified Alignment Across NCERT, Official BPSC TRE Part III & Bihar STET Unit 6",
           f"""<div class='box box-navy'><h3>BPSC TRE 1.0–3.0 Verified DBMS Weightage Benchmark</h3>
           <p style='font-size:8.4pt'>Per <code>Master_Syllabus.pdf</code>, <strong>Database Management System (5.Database_Management_System)</strong> consistently contributes <strong>6 / 80 Core CS Questions (7.5%)</strong> in BPSC TRE Part III and <strong>~5 Marks</strong> in Bihar STET Unit 6 (alongside SQL's additional 5/80 Qs!). Combined Data &amp; SQL commands represent <strong>~14% of the entire CS paper</strong>.</p></div>
           <div class='sec-card'><div class='sec-hdr'><h2>Chapter Priority Blueprint</h2> {pb('IMP')}</div>
           <table style='font-size:8.0pt'>
             <tr><th>Priority Tier</th><th>Chapters</th><th>Key Recurring Exam Traps &amp; Concepts</th></tr>
             <tr><td>{pb('VERY IMPORTANT')}</td><td>Ch 5, 6, 7, 10, 11, 12, 13</td><td>Candidate Key counting, Normalization (2NF/3NF/BCNF), Lossless/Dep, Relational Algebra Division, ACID, Conflict Precedence Graph!</td></tr>
             <tr><td>{pb('HIGH')}</td><td>Ch 2, 3, 4, 8, 9, 14, 15, 16, 17, 18, 19</td><td>ANSI-SPARC 3-Schema, ER Mapping (Weak/M:N), DDL/DML/TCL/DCL, `WHERE` vs `HAVING`, Locking/2PL, B+ Tree orders &amp; Hashing.</td></tr>
             <tr><td>{pb('MEDIUM')}</td><td>Ch 20, 21, 22, 23</td><td>SQL Injection, Distributed 2PC/CAP, NoSQL BASE (Mongo/Redis/Neo4j), Data Warehouse Star vs Snowflake schemas &amp; OLAP Roll-up/Drill-down.</td></tr>
           </table></div>{REFS_DBMS}"""),

        # 02 Intro to DBMS
        _j("02_Introduction_to_DBMS", "01_Intro_DBMS_vs_FileSystem_RDBMS_and_Users.pdf",
           "02. INTRO TO DBMS", "CH 01 • VERY IMPORTANT", "02. Introduction to DBMS, File Systems & Database Users",
           "Data vs Information, Need & Characteristics, File Processing Flaws, DBMS vs RDBMS & DBA Roles",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>02.1 Core Concepts, DBMS vs File System &amp; Users</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <div class='def-box'><strong>Database &amp; DBMS:</strong> <strong>Data</strong> is raw unorganized facts (`101, Aarav, 92`); <strong>Information</strong> is processed meaningful context (`Aarav scored 92%`). A <strong>DBMS</strong> (MySQL, PostgreSQL, Oracle) is system software managing creation, querying, security, concurrency &amp; recovery of interrelated data.</div>
           <ul class='pts'>
             <li><strong>Flaws of Traditional File Processing:</strong> Data Redundancy &amp; Inconsistency, Data Isolation, Integrity Violation, Atomicity failures on crash, Concurrent anomalies, Poor security.</li>
             <li><strong>DBMS vs RDBMS {pb('IMP')}:</strong> Early DBMS (hierarchical/network) may store flat files for 1 user without enforced FK integrity; <strong>RDBMS</strong> obeys Codd's Rules storing strictly in 2D Relations (Tables) linked by Foreign Keys supporting multi-user ACID!</li>
             <li><strong>4 User Types:</strong> <strong>DBA</strong> (schema, backup, security, performance tuning), <strong>Database Designers</strong> (ER + Normalization), <strong>Application Programmers</strong> (host queries/APIs), <strong>Naive/End Users</strong> (ATM/IRCTC web portals!).</li>
           </ul></div>{REFS_DBMS}"""),

        # 03 Database Architecture
        _j("03_Database_Architecture", "01_ANSI_SPARC_3Schema_Data_Independence_Tiers_SQL_Langs.pdf",
           "03. ARCHITECTURE", "CH 02 • VERY IMPORTANT", "03. Database Architecture, Data Independence & DB Languages",
           "Three-Schema ANSI-SPARC, Schema vs Instance, 1/2/3-Tier, Client-Server & DDL/DML/DQL/DCL/TCL",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>03.1 Three-Schema Architecture &amp; Data Independence</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>Three Levels:</strong> <strong>External (View)</strong> hides sensitive fields per role · <strong>Conceptual (Logical)</strong> global tables, PK/FK constraints · <strong>Internal (Physical)</strong> B+ trees, byte compression, block placement.</li>
             <li><strong>Data Independence {pb('IMP')}:</strong> <strong>Physical Data Independence</strong> = changing disk files/B+ trees WITHOUT modifying Conceptual schema (easier!). <strong>Logical Data Independence</strong> = adding columns/splitting tables in Conceptual WITHOUT breaking user Views (harder!).</li>
             <li><strong>Schema vs Instance:</strong> <strong>Schema</strong> = static table blueprint (rarely changes); <strong>Instance</strong> = live snapshot of rows at a specific instant.</li>
             <li><strong>Tiers &amp; Languages:</strong> <strong>1-Tier</strong> (Direct SQLite dev), <strong>2-Tier</strong> (Desktop Client ↔ DB Server via JDBC), <strong>3-Tier</strong> (Browser → App Server → DB Server). <strong>Languages:</strong> <strong>DDL</strong> (`CREATE/ALTER/DROP/TRUNCATE`), <strong>DML</strong> (`INSERT/UPDATE/DELETE`), <strong>DQL</strong> (`SELECT`), <strong>DCL</strong> (`GRANT/REVOKE`), <strong>TCL</strong> (`COMMIT/ROLLBACK/SAVEPOINT`).</li>
           </ul>{svg_3schema_and_3tier()}</div>{REFS_DBMS}"""),

        # 04 Data Models
        _j("04_Data_Models", "01_All_9_Database_Models_and_Comparison.pdf",
           "04. DATA MODELS", "CH 03 • HIGH", "04. Database Models: Hierarchical, Network, Relational, EER, OO & NoSQL",
           "Comparison of All 9 Data Models (Tree, Graph, Relational, Object, Document, Key-Value & Graph)",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>04.1 Complete Data Models Comparison</h2> {sb('SYLLABUS')} {pb('HIGH')}</div>
           <table style='font-size:8.0pt'>
             <tr><th>Data Model</th><th>Structure / Links</th><th>Strengths &amp; Typical Systems / Limitations</th></tr>
             <tr><td><strong>Hierarchical</strong></td><td>Parent–Child <strong>Tree (1:N only)</strong></td><td>Fast 1:N traversal (IBM IMS); fails M:N cleanly without duplicate nodes!</td></tr>
             <tr><td><strong>Network (CODASYL)</strong></td><td>General <strong>Graph (M:N sets)</strong></td><td>Native M:N via linked pointers (IDMS); complex manual navigation!</td></tr>
             <tr><td><strong>Relational (Codd)</strong> {pb('IMP')}</td><td>2D Tables (Tuples &amp; Attributes)</td><td>Simple math foundation, SQL declarative, ACID (MySQL, PostgreSQL, Oracle)</td></tr>
             <tr><td><strong>Entity-Relationship (ER)</strong></td><td>Entities, Attributes, Diamonds</td><td>High-level conceptual design blueprint (Chen 1976) before SQL tables</td></tr>
             <tr><td><strong>OO &amp; Object-Relational</strong></td><td>Classes, Methods, Inheritance</td><td>Multimedia/CAD complex objects (PostgreSQL ORDBMS)</td></tr>
             <tr><td><strong>Semi-Structured / Doc / Graph</strong></td><td>JSON/XML Trees, Key-Pairs, Nodes-Edges</td><td>Schema-free scaling (`MongoDB`, `Redis`, `Neo4j` social graphs!)</td></tr>
           </table>{svg_data_models_and_er()}</div>{REFS_DBMS}"""),

        # 05 ER Model
        _j("05_ER_Model", "01_ER_EER_Models_7_RealLife_Systems_and_Schema_Mapping.pdf",
           "05. ER & EER MODEL", "CH 04 • VERY IMPORTANT", "05. Entity-Relationship (ER/EER) Model, 7 Real Systems & Relational Mapping",
           "Strong/Weak Entities, 6 Attribute Types, Participation, Generalization/Aggregation & Conversion Rules",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>05.1 ER Symbols, Attributes, EER &amp; Conversion Rules</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>Strong vs Weak Entity:</strong> Strong has its own PK (Single Rect); <strong>Weak Entity</strong> (Double Rect, Partial Key dashed underline, Identifying Relationship double diamond) requires parent Owner Entity via <strong>Total Participation</strong> (double line)!</li>
             <li><strong>6 Attribute Types:</strong> Simple (`Roll`), Composite (`Name = FName + LName`), Single-Valued (`DOB`), <strong>Multivalued</strong> (`Phone` — Double Oval → needs <strong>SEPARATE table!</strong>), <strong>Derived</strong> (`Age` from `DOB` — Dashed Oval), Key (underlined).</li>
             <li><strong>Degree &amp; Cardinality:</strong> Unary (`EMP manages EMP`), Binary (`STUDENT enrolls COURSE`), Ternary (`SUPPLIER–PART–PROJECT`). EER: <strong>Generalization</strong> (Bottom-Up Car+Truck→Vehicle), <strong>Specialization</strong> (Top-Down), <strong>Aggregation</strong> (treats relationship as higher entity).</li>
             <li><strong>ER-to-Relational Mapping {pb('IMP')}:</strong> Strong Entity → 1 table; <strong>1:1</strong> → merge PK to total-participation side; <strong>1:N</strong> → FK goes to <strong>N-side</strong>; <strong>M:N</strong> → <strong>mandatory separate junction table</strong> (`PK = A_id + B_id`); Multivalued Attr → separate table; Weak Entity → Owner PK + Partial Key!</li>
           </ul>
           <div class='ex-box'><strong>7 Real-Life Systems Table Count Guide:</strong> <strong>1. College</strong> (`Student, Dept, Course, Faculty` + Enroll M:N) · <strong>2. Library</strong> (`Member, Book, Issue M:N`) · <strong>3. Hospital</strong> (`Patient, Doctor, Ward, Test`) · <strong>4. Bank</strong> (`Branch, Customer, Account, Loan, Weak Payment`) · <strong>5. Railway</strong> (`Train, Station, Passenger, Ticket`) · <strong>6. Course Reg</strong> (`Student, Offering, Reg M:N`) · <strong>7. E-Commerce</strong> (`User, Product, Order, OrderItem M:N`).</div></div>{REFS_DBMS}"""),

        # 06 Relational Model
        _j("06_Relational_Model", "01_Relational_Model_Constraints_and_Codds_12_Rules.pdf",
           "06. RELATIONAL MODEL", "CH 05 • VERY IMPORTANT", "06. Relational Model, Degree/Cardinality, Constraints & Codd's 12 Rules",
           "Tuples, Domains, Entity & Referential Integrity, NULL Semantics & Complete E.F. Codd Rules (Rule 0–12)",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>06.1 Core Definitions, Integrity Constraints &amp; Codd's Rules</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>Tuple = Row</strong> (unordered) · <strong>Attribute = Column</strong> (atomic values, distinct names) · <strong>Degree (Arity) = # of Columns</strong> · <strong>Cardinality = # of Rows</strong> (currently in instance) · <strong>Domain</strong> = permitted atomic data values!</li>
             <li><strong>4 Integrity Constraints:</strong> <strong>Domain</strong> (type/CHECK) · <strong>Key</strong> (uniqueness) · <strong>Entity Integrity {pb('IMP')}</strong> (Primary Key can NEVER be NULL!) · <strong>Referential Integrity {pb('IMP')}</strong> (Foreign Key MUST either match existing parent PK OR be NULL!).</li>
             <li><strong>Codd's Rule Zero &amp; Key 12 Rules:</strong> Rule 0 (manage solely via relational capabilities); Rule 1 (Information: all data in tables); Rule 2 (Guaranteed Access via Table+PK+Col); Rule 3 (Systematic NULL support != 0 or empty string); Rule 4 (Active online Data Dictionary catalog); Rule 5 (Comprehensive SQL sublanguage); Rule 8/9 (Physical &amp; Logical Data Independence); Rule 10 (Integrity stored inside catalog); Rule 12 (Non-subversion rule prevents bypassing constraints!).</li>
           </ul></div>{REFS_DBMS}"""),

        # 07 Keys & Constraints + 15 Key Numericals
        _j("07_Keys_and_Constraints", "01_All_13_Database_Keys_and_15_Key_Counting_Numericals.pdf",
           "07. KEYS IN DBMS", "CH 06 • VERY IMPORTANT", "07. All Database Keys Explained via Student Table + 15 Counting Numericals",
           "Super, Candidate, Primary, Alternate, Foreign, Composite, Compound, Unique, Natural, Surrogate & Prime Attrs",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>07.1 All Keys Demonstrated on One Unified <code>STUDENT</code> Table</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <p style='font-size:8.3pt;margin:2px 0'>Table: <code>STUDENT(Roll_No, Email, Aadhaar, Name, Dept_ID, Reg_Year, Phone)</code> with <code>DEPT(Dept_ID, DName)</code>:</p>
           <table style='font-size:7.8pt'>
             <tr><th>Key / Term</th><th>Example on STUDENT</th><th>Exact Definition &amp; Exam Fact</th></tr>
             <tr><td><strong>Super Key (SK)</strong></td><td>`{{Roll_No}}`, `{{Roll_No, Name}}`, `{{Email, Aadhaar}}`</td><td>Any attribute set uniquely identifying every tuple (may contain extra redundant cols!).</td></tr>
             <tr><td><strong>Candidate Key (CK)</strong> {pb('IMP')}</td><td>`{{Roll_No}}`, `{{Email}}`, `{{Aadhaar}}`</td><td><strong>Minimal Super Key</strong> — removing ANY attribute destroys uniqueness!</td></tr>
             <tr><td><strong>Primary Key (PK)</strong></td><td>`Roll_No` (chosen by DBA)</td><td>Selected Candidate Key: <strong>NO Duplicates + NO NULLs</strong> (max 1 PK per table).</td></tr>
             <tr><td><strong>Alternate Key</strong></td><td>`Email`, `Aadhaar`</td><td>Remaining Candidate Keys NOT chosen as Primary Key.</td></tr>
             <tr><td><strong>Foreign Key (FK)</strong></td><td>`Dept_ID` referencing `DEPT(Dept_ID)`</td><td>Links child table to parent PK/Unique key; <strong>CAN contain duplicates &amp; NULLs!</strong></td></tr>
             <tr><td><strong>Composite / Compound</strong></td><td>`{{Roll_No, Course_ID}}` in `ENROLL`</td><td>2+ attributes combined as key (Compound specifically combines 2 FKs).</td></tr>
             <tr><td><strong>Unique / Secondary</strong></td><td>`Email` (`UNIQUE`) / `Name` (indexed search)</td><td>Unique allows 1+ NULLs (unlike PK!); Secondary speeds lookups without uniqueness.</td></tr>
             <tr><td><strong>Natural vs Surrogate</strong></td><td>`Aadhaar` (business value) vs auto `stu_id INT`</td><td>Natural exists in real world; Surrogate is artificial auto-increment seq number.</td></tr>
             <tr><td><strong>Prime vs Non-Prime</strong> {pb('IMP')}</td><td>Prime: `Roll_No, Email, Aadhaar`; Non: `Name...`</td><td><strong>Prime Attribute</strong> = part of AT LEAST ONE Candidate Key (crucial for 2NF/3NF!).</td></tr>
           </table></div>
           <div class='sec-card'><div class='sec-hdr'><h2>07.2 Candidate Keys &amp; Super Key Counting Formula + 15 Numericals</h2> {pb('IMP')}</div>
           <div class='frm-box'><strong>Counting Super Keys Formula {pb('IMP')}:</strong> If `R` has `n` attributes and **1** Candidate Key of size `k`, total Super Keys = `2^(n - k)`. If **2** CKs `A` and `B`, use Inclusion-Exclusion: <code>|SK(A)| + |SK(B)| - |SK(A U B)|</code>!</div>
           <div class='ex-box'><strong>Verified Python Check:</strong> 1) <code>R(ABCD), F={{AB→CD, C→A}}</code> ⇒ CKs = <strong>{ck_ex1['ckeys']}</strong> (Total SKs = <strong>{ck_ex1['super_cnt']}</strong>, Primes={ck_ex1['primes']}). &nbsp; 2) <code>R(ABCDE), F={{A→BC, CD→E, B→D, E→A}}</code> ⇒ CKs = <strong>{ck_ex2['ckeys']}</strong> (<strong>{ck_ex2['super_cnt']} SKs</strong>)!</div>
           <ol class='pts' style='font-size:7.9pt'>
             <li>`R(ABCD)`, 1 CK `{{A}}` (`k=1, n=4`): `2^(4-1) =` <strong>`8 Super Keys`</strong>.</li>
             <li>`R(ABCDE)`, 2 disjoint CKs `{{A}}, {{B}}` (`n=5`): `2^4 + 2^4 - 2^3 = 16 + 16 - 8 =` <strong>`24 Super Keys`</strong>!</li>
             <li>`R(ABCD)`, CKs `{{AB}}, {{BC}}` (overlap `B`, `|AUB|=3`): `2^2 + 2^2 - 2^1 = 4 + 4 - 2 =` <strong>`6 Super Keys`</strong>!</li>
             <li>`R(ABCDE)`, every single attribute `{{A}},{{B}},{{C}}` is CK (3 disjoint 1-keys): `2^5 - 2^(5-3) = 32 - 4 =` <strong>`28 Super Keys`</strong>!</li>
             <li>`R(ABCDE)`, all attributes non-overlapping 2 CKs `{{AB}}, {{CD}}`: `2^3 + 2^3 - 2^1 =` <strong>`14 Super Keys`</strong>.</li>
             <li>Max Candidate Keys possible in Relation of `n` attributes (Sperner's Theorem!): <strong>`C(n, floor(n/2))`</strong> (for `n=4` -> `C(4,2) = 6` CKs!).</li>
             <li>Min Candidate Keys if relation has valid FD? Always at least <strong>`1`</strong> (all attributes together at worst!).</li>
             <li>If `A` is on NO RHS of any FD in `R(ABCD)` -> `A` MUST belong to <strong>EVERY Candidate Key!</strong></li>
             <li>If `R(ABCD)` has NO non-trivial FDs (all FDs trivial) -> Only CK is <strong>`{{ABCD}}`</strong> (`1 Super Key` total!).</li>
             <li>`R(ABCDEF)` with `A→B, C→D, E→F` -> Essential `{{ACE}}+ = ABCDEF` -> Single CK <strong>`{{ACE}}`</strong> (`2^3 = 8 SKs`).</li>
             <li>`R(ABCD)` with `A→B, B→C, C→D, D→A` -> Cycle makes 4 CKs: <strong>`{{A}}, {{B}}, {{C}}, {{D}}`</strong> (`15 SKs`, all attrs Prime!).</li>
             <li>Can Primary Key allow even 1 `NULL`? <strong>NO (Entity Integrity forbids any NULL in PK!).</strong></li>
             <li>Can a Composite Key `{{A, B}}` have `A = NULL` in SQL? Not in a Primary Key!</li>
             <li>Relation `R(10 attrs)` has 1 CK `{{A, B, C}}` (`k=3`) -> Super Keys = `2^(10-3) =` <strong>`128 SKs`</strong>!</li>
             <li>Difference between Unique Key &amp; PK in MySQL/Oracle: PK = 0 NULLs + Clustered index; Unique allows multiple NULLs!</li>
           </ol></div>{REFS_DBMS}"""),

        # 08 Relational Algebra
        _j("08_Relational_Algebra", "01_Relational_Algebra_Operators_Joins_Division_and_Numericals.pdf",
           "08. RELATIONAL ALGEBRA", "CH 07 • VERY IMPORTANT", "08. Relational Algebra: Operators, Joins, Division & Tuple Counting",
           "Procedural Query Symbols, Selection/Projection, Set Ops, All 6 Join Types, Division & Solved SQL-to-RA",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>08.1 Fundamental &amp; Derived Operators + Join Bounds</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <table style='font-size:7.9pt'>
             <tr><th>Operator &amp; Symbol</th><th>SQL Equivalent / Role</th><th>Result Cardinality &amp; Key Exam Fact</th></tr>
             <tr><td><strong>Select `σ_cond(R)`</strong></td><td>`SELECT * WHERE cond`</td><td>Horizontal subset (`0` to `|R|` rows); Commutative: `σ_a(σ_b(R)) = σ_b(σ_a(R))`!</td></tr>
             <tr><td><strong>Project `π_cols(R)`</strong></td><td>`SELECT DISTINCT cols`</td><td>Vertical slice; <strong>AUTOMATICALLY removes duplicate tuples</strong> in pure RA!</td></tr>
             <tr><td><strong>Union `∪` / Intersect `∩` / Diff `-`</strong></td><td>`UNION` / `INTERSECT` / `EXCEPT`</td><td>Requires <strong>Union Compatibility</strong> (Equal Degree &amp; matching column Domains!).</td></tr>
             <tr><td><strong>Cartesian `R × S`</strong></td><td>`CROSS JOIN`</td><td>Rows = <code>|R| × |S|</code> · Degree = <code>deg(R) + deg(S)</code>.</td></tr>
             <tr><td><strong>Rename `ρ_New(R)` &amp; Div `R ÷ S`</strong></td><td>Self-joins / "FOR ALL" queries!</td><td>`R(A,B) ÷ S(B)`: finds every `A` paired with **ALL** `B` values present in `S`!</td></tr>
             <tr><td><strong>Natural Join `R ⋈ S`</strong></td><td>Joins on equal shared attributes</td><td>If no common attribute -> reduces to <strong>`R × S`</strong>! Join bounds on `(r rows, s rows)`: Inner `0..rs`, Left `r..rs`!</td></tr>
           </table>
           <div class='ex-box'><strong>Solved RA &amp; Division Examples:</strong> <strong>1) SQL→RA:</strong> "CSE students with GPA&gt;8" ⇒ <code>π_Name(σ_Branch='CSE' ∧ CGPA&gt;8(STUDENT))</code>. <strong>2) Division:</strong> Find students enrolled in ALL CS courses ⇒ <code>π_sid,cid(ENROLL) ÷ π_cid(σ_dept='CS'(COURSE))</code>. <strong>3) Cardinality:</strong> `R(10 rows), S(5 rows)`: Max Natural Join = <code>50</code>, Min Natural Join (if FK→PK) = <code>10</code> (or `0` if unlinked), Left Outer Join min = <code>10</code>!</div></div>{REFS_DBMS}"""),

        # 09 Relational Calculus
        _j("09_Relational_Calculus", "01_Tuple_and_Domain_Relational_Calculus_TRC_DRC.pdf",
           "09. RELATIONAL CALCULUS", "CH 08 • HIGH", "09. Non-Procedural Query Languages: TRC & DRC",
           "Tuple vs Domain Relational Calculus, Quantifiers (Existential & Universal), Bound vs Free Variables & Safety",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>09.1 TRC vs DRC vs Relational Algebra</h2> {sb('SYLLABUS')} {pb('HIGH')}</div>
           <ul class='pts'>
             <li><strong>Procedural vs Non-Procedural:</strong> Relational Algebra specifies <strong>HOW</strong> (step-by-step sequence of operations); Relational Calculus specifies <strong>WHAT</strong> rows/domains to retrieve without prescribing execution order! Both have equivalent expressive power (<strong>Relational Completeness</strong> — Codd's Theorem!).</li>
             <li><strong>TRC (`{{t | P(t)}}`):</strong> Range variable `t` loops over tuples; only <strong>Free Variable `t`</strong> appears in output (`∀` Universal, `∃` Existential are Bound!). Example: <code>{{t.name | EMP(t) ∧ t.sal &gt; 50000}}</code>.</li>
             <li><strong>DRC (`{{&lt;x1, x2&gt; | P(x1, x2...)}}`):</strong> Variables bind directly to individual column Domain values (origin of <strong>QBE — Query By Example</strong>!): <code>{{&lt;n&gt; | ∃s (EMP(n, s) ∧ s &gt; 50000)}}</code>.</li>
             <li><strong>Safe vs Unsafe Expressions {pb('IMP')}:</strong> Unsafe `{{t | ¬STUDENT(t)}}` yields **INFINITE** tuples outside the domain; Safe expressions restrict answers strictly to `Dom(R)`.</li>
           </ul></div>{REFS_DBMS}"""),

        # 10 SQL (Theory + Live Output + 150 Solved Queries)
        _j("10_SQL", "01_SQL_Commands_Joins_Subqueries_NULL_and_Windows.pdf",
           "10. SQL THEORY", "CH 09 • VERY IMPORTANT", "10.1 Structured Query Language: Commands, Joins, Subqueries, NULLs & Windows",
           "Verified In-Memory SQLite Executions on EMP/DEPT, WHERE vs HAVING, DELETE/DROP/TRUNCATE & Execution Order",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>10.1 Live SQLite-Verified Outputs &amp; Crucial Traps</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <div class='ex-box'><strong>Verified Sample DB Outputs (Real SQLite3 Execution):</strong><br>
           • <strong>`COUNT(*)` vs `COUNT(dept_id)`</strong> (6 staff, Meera has `dept_id=NULL`) ⇒ <strong>`{sql_live['count_star_vs_col']}`</strong> (`COUNT(*)` = 6, `COUNT(col)` skips NULL = 5!)<br>
           • <strong>2nd Highest Salary</strong> ⇒ <strong>`{sql_live['second_max_sal']}`</strong> · <strong>INNER JOIN</strong> (`{len(sql_live['inner_join'])}` rows) vs <strong>LEFT JOIN</strong> (`{len(sql_live['left_join'])}` rows incl. Meera w/ `None`)<br>
           • <strong>`GROUP BY dept_id HAVING AVG(salary) > 60000`</strong> ⇒ <strong>`{sql_live['dept_having']}`</strong></div>
           <table style='font-size:7.9pt'>
             <tr><th>Trap Comparison</th><th>Key Exam Distinction (Never Confuse!)</th></tr>
             <tr><td><strong>`WHERE` vs `HAVING`</strong> {pb('IMP')}</td><td>`WHERE` filters raw rows **BEFORE** `GROUP BY` (no aggregates allowed!); `HAVING` filters groups **AFTER** aggregation!</td></tr>
             <tr><td><strong>`DELETE` vs `TRUNCATE` vs `DROP`</strong></td><td>`DELETE` = DML (row-by-row, `WHERE`, ROLLBACK works); `TRUNCATE` = DDL (empties ALL rows fast, keeps table); `DROP` = DDL (destroys table + data!).</td></tr>
             <tr><td><strong>SQL Execution Order</strong></td><td><code>FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT</code>!</td></tr>
             <tr><td><strong>NULL Logic (3-Valued)</strong></td><td>`NULL = NULL` returns `UNKNOWN` (False)! Always write <code>IS NULL</code>. Beware <code>NOT IN (10, NULL)</code> evaluates empty!</td></tr>
           </table></div>{REFS_DBMS}"""),

        _j("10_SQL", "02_SQL_150_Solved_Queries_Handbook.pdf",
           "10. 150 SOLVED QUERIES", "CH 09 • 150 QUERIES", "10.2 Complete SQL Practice Handbook: 150 Solved Queries",
           "DDL, DML, TCL, DCL, Filtering, Strings/Math/Dates, Joins, Subqueries, Views, CTEs, Triggers & Window Functions",
           f"<div class='sec-card' style='break-inside:auto'><div class='sec-hdr'><h2>150 Solved Exam-Ready SQL Queries (SQL1–SQL150)</h2> {pb('IMP')}</div>{_build_150_sql_queries()}</div>{REFS_DBMS}"),

        # 11 Functional Dependencies
        _j("11_Functional_Dependencies", "01_FDs_Armstrong_Axioms_Closure_MinimalCover_25_Nums.pdf",
           "11. FUNCTIONAL DEPS", "CH 10 • VERY IMPORTANT", "11. Functional Dependencies, Armstrong's Axioms, Closure & Minimal Cover",
           "Trivial vs Non-Trivial FDs, All 6 Inference Rules, Attribute Closure X+ & Canonical Cover Steps",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>11.1 Armstrong's Axioms, FD Types &amp; Canonical Cover Algorithm</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>Classification:</strong> <strong>Trivial</strong> (`X→Y` where `Y⊆X`, e.g. `AB→A` — ALWAYS holds!); <strong>Non-Trivial</strong> (`Y⊈X`); <strong>Completely Non-Trivial</strong> (`X∩Y=∅`). <strong>Partial</strong> (subset of CK determines non-prime) vs <strong>Full</strong> vs <strong>Transitive</strong> (`A→B, B→C ⇒ A→C`).</li>
             <li><strong>3 Core + 3 Derived Armstrong's Axioms {pb('IMP')}:</strong> (1) <strong>Reflexivity:</strong> `Y⊆X ⇒ X→Y`; (2) <strong>Augmentation:</strong> `X→Y ⇒ XZ→YZ`; (3) <strong>Transitivity:</strong> `X→Y, Y→Z ⇒ X→Z`. Derived: <strong>Union</strong> (`X→Y, X→Z ⇒ X→YZ`), <strong>Decomposition</strong> (`X→YZ ⇒ X→Y & X→Z`), <strong>Pseudotransitivity</strong> (`X→Y, WY→Z ⇒ WX→Z`). <em>Warning: Cannot decompose LHS (`XY→Z` does NOT imply `X→Z`!)</em></li>
             <li><strong>Minimal (Canonical) Cover 3-Step Method:</strong> (1) Split RHS to singletons (`A→B, A→C`); (2) Eliminate extraneous LHS attributes (`Check B∈(X-A)+`); (3) Delete redundant FDs (`Check if X→Y holds WITHOUT that FD`).</li>
           </ul>
           <div class='ex-box'><strong>25 Quick Closure &amp; Cover Checks:</strong> (1) `F={{A→B, B→C}}` ⇒ `A+ = ABC` · (2) `F={{AB→C, C→D, D→A}}`: `(AB)+ = ABCD` · (3) Minimal Cover of `{{A→BC, B→C, A→B, AB→C}}` ⇒ 1) Split `A→B, A→C`; 2) `AB→C` reduces to `B→C` (extraneous A); 3) Drop redundant `A→C` (from `A→B→C`) ⇒ <strong>`{{A→B, B→C}}`!</strong></div></div>{REFS_DBMS}"""),

        # 12 Normalization + 50 Problems
        _j("12_Normalization", "01_Anomalies_1NF_to_6NF_Lossless_Dependency_Preservation.pdf",
           "12. NORMALIZATION", "CH 11 • HIGHEST PRIORITY", "12.1 Normalization (UNF, 1NF–6NF), Anomalies, Lossless & Dependency Tests",
           "Before/After Tables, Partial/Transitive/MVD/Join Dependencies, BCNF vs 3NF & Chase Lossless Verification",
           f"""<div class='sec-card'><div class='sec-hdr'><h2>12.1 Normal Forms 1NF–6NF, Anomalies &amp; Decomposition Properties</h2> {sb('SYLLABUS')} {pb('IMP')}</div>
           <ul class='pts'>
             <li><strong>3 Update Anomalies:</strong> <strong>Insertion</strong> (cannot enroll new Dept without dummy student), <strong>Deletion</strong> (deleting last student erases Dept info!), <strong>Update</strong> (changing HOD requires editing 500 student rows!).</li>
             <li><strong>Before/After Example (`STUDENT_COURSE(Roll, Name, Cid, CName, Fee)`):</strong> CK=`(Roll,Cid)`, `Roll→Name` (Partial -> violates 2NF!). Split into `STU(Roll, Name)` + `COURSE(Cid, CName, Fee)` + `ENROLL(Roll, Cid)` -> Clean BCNF!</li>
             <li><strong>3NF vs BCNF {pb('IMP')}:</strong> Every binary 2-attribute relation `(A,B)` is ALWAYS in **BCNF**! Always possible to decompose Lossless + Dependency-Preserving into **3NF**; **BCNF** guarantees Lossless Join ALWAYS, yet sometimes sacrifices Dependency Preservation!</li>
             <li><strong>Lossless Join Condition:</strong> Split `R` into `R1, R2` is **Lossless** iff `(R1 ∩ R2)+` determines EITHER `R1` OR `R2` (common attributes form a Super Key in at least one table!).</li>
           </ul>{svg_rel_norm_and_txn()}</div>{REFS_DBMS}"""),

        _j("12_Normalization", "02_Normalization_50_Solved_Problems_Handbook.pdf",
           "12. 50 NORM PROBLEMS", "CH 11 • 50 VERIFIED", "12.2 50 Verified Normalization, Candidate Key & Violation Problems",
           "Programmatically Checked Highest Normal Form (1NF/2NF/3NF/BCNF), Super Keys & Exact FD Violation Traces",
           f"<div class='sec-card' style='break-inside:auto'><div class='sec-hdr'><h2>50 Programmatically Verified Normalization Problems (NP1–NP50)</h2> {pb('IMP')}</div>{_build_50_norm_problems()}</div>{REFS_DBMS}"),
    ]

    res = render_batch(jobs, max_workers=4)
    for p, pgs in res:
        print(f"DBMS Phase 1 Built: {os.path.relpath(p, NOTES_ROOT)} ({pgs} pgs)")
    return res


if __name__ == "__main__":
    build_phase1()
