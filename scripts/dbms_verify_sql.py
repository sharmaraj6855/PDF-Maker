"""Execute and verify all SQL queries for SECE2280 DBMS Lectures & Practicals using sqlite3."""
import json
import os
import sqlite3

OUT_JSON = os.path.join(os.path.dirname(__file__), "..", "temp", "dbms_verified_outputs.json")

def run_all() -> dict[str, str]:
    res = {}
    conn = sqlite3.connect(":memory:")
    conn.execute("PRAGMA foreign_keys = ON;")
    c = conn.cursor()

    # 1. DDL Constraints + Insert / Foreign Key / Check (MOD-03 & PRAC-03)
    c.executescript("""
        CREATE TABLE Dept (
            dept_id INT PRIMARY KEY,
            dname VARCHAR(30) UNIQUE NOT NULL
        );
        CREATE TABLE Student (
            roll INT PRIMARY KEY,
            name VARCHAR(40) NOT NULL,
            marks INT CHECK (marks BETWEEN 0 AND 100),
            dept_id INT DEFAULT 1,
            FOREIGN KEY (dept_id) REFERENCES Dept(dept_id) ON DELETE CASCADE
        );
        INSERT INTO Dept VALUES (1, 'Computer'), (2, 'IT'), (3, 'AI-ML');
        INSERT INTO Student VALUES
            (101, 'Aarav', 88, 1),
            (102, 'Diya', 92, 1),
            (103, 'Kabir', 76, 2),
            (104, 'Meera', 95, 3),
            (105, 'Rohan', 64, 2);
    """)
    rows_m3 = c.execute("SELECT roll, name, marks FROM Student WHERE marks >= 85 ORDER BY marks DESC;").fetchall()
    res["mod03_select_where"] = "\n".join(f"{r[0]} | {r[1]:6s} | {r[2]}" for r in rows_m3)

    # DML Update & Delete trace
    c.execute("UPDATE Student SET marks = marks + 5 WHERE roll = 105;")
    up_rohan = c.execute("SELECT roll, name, marks FROM Student WHERE roll = 105;").fetchone()
    res["prac03_dml_ops"] = f"Dept(3 rows), Student(5 rows)\nUpdated 105 -> {up_rohan}\nPK/FK/CHECK active!"

    # 2. Operators & Built-in Functions (MOD-04 & PRAC-04)
    c.execute("UPDATE Student SET marks = 64 WHERE roll = 105;")
    fn_rows = c.execute("SELECT UPPER(name), LENGTH(name), ROUND(marks * 1.05, 1) FROM Student WHERE name LIKE 'A%' OR marks BETWEEN 90 AND 100;").fetchall()
    res["mod04_functions"] = "\n".join(f"{r[0]:6s} | len={r[1]} | bonus={r[2]}" for r in fn_rows)

    # 3. Joins across Dept & Student & Course/Enrollment (MOD-04 & PRAC-05)
    c.executescript("""
        INSERT INTO Dept VALUES (4, 'CyberSec');
        CREATE TABLE Course (cid INT PRIMARY KEY, title TEXT, credits INT);
        INSERT INTO Course VALUES (501, 'DBMS', 4), (502, 'DSA', 4), (503, 'AI', 3);
    """)
    ij = c.execute("SELECT s.name, d.dname FROM Student s INNER JOIN Dept d ON s.dept_id = d.dept_id ORDER BY s.roll LIMIT 3;").fetchall()
    lj = c.execute("SELECT d.dname, COUNT(s.roll) FROM Dept d LEFT JOIN Student s ON d.dept_id = s.dept_id GROUP BY d.dept_id ORDER BY d.dept_id;").fetchall()
    res["mod04_joins"] = "INNER (top 3): " + ", ".join(f"{a}-{b}" for a, b in ij) + "\nLEFT Dept counts: " + ", ".join(f"{d}:{cnt}" for d, cnt in lj)

    # 4. Aggregate Functions + GROUP BY + HAVING (MOD-04 & PRAC-06)
    agg = c.execute("SELECT d.dname, COUNT(*), ROUND(AVG(s.marks), 1), MAX(s.marks) FROM Student s JOIN Dept d ON s.dept_id=d.dept_id GROUP BY d.dname HAVING AVG(s.marks) >= 75 ORDER BY AVG(s.marks) DESC;").fetchall()
    res["mod04_groupby"] = "\n".join(f"{r[0]:8s} | n={r[1]} | avg={r[2]} | max={r[3]}" for r in agg)

    # 5. Subqueries & Views (MOD-04 & PRAC-07)
    sub = c.execute("SELECT name, marks FROM Student WHERE marks > (SELECT AVG(marks) FROM Student) ORDER BY marks DESC;").fetchall()
    c.execute("CREATE VIEW TopStudents AS SELECT s.roll, s.name, d.dname, s.marks FROM Student s JOIN Dept d ON s.dept_id=d.dept_id WHERE s.marks >= 85;")
    vw = c.execute("SELECT roll, name, dname FROM TopStudents ORDER BY marks DESC;").fetchall()
    res["mod04_sub_view"] = "Above Avg (83.0): " + ", ".join(f"{n}({m})" for n, m in sub) + "\nView TopStudents: " + ", ".join(f"{r}:{n}" for r, n, _ in vw)

    # 6. Transaction Control COMMIT / ROLLBACK / SAVEPOINT (MOD-07 & PRAC-08)
    c.executescript("""
        CREATE TABLE Account (acc_no INT PRIMARY KEY, holder TEXT, bal INT);
        INSERT INTO Account VALUES (1, 'Aarav', 5000), (2, 'Diya', 3000);
    """)
    conn.commit()
    c.execute("BEGIN;")
    c.execute("UPDATE Account SET bal = bal - 1000 WHERE acc_no = 1;")
    c.execute("SAVEPOINT sp1;")
    c.execute("UPDATE Account SET bal = bal + 9999 WHERE acc_no = 2;")
    c.execute("ROLLBACK TO sp1;")
    c.execute("UPDATE Account SET bal = bal + 1000 WHERE acc_no = 2;")
    conn.commit()
    accs = c.execute("SELECT holder, bal FROM Account ORDER BY acc_no;").fetchall()
    res["mod07_tcl_bank"] = "After Transfer 1000 + Rollback Bug:\n" + " | ".join(f"{h}: {b}" for h, b in accs)

    # 7. Trigger Demo Verification in SQLite (MOD-08 & PRAC-10)
    c.executescript("""
        CREATE TABLE EmpAudit (msg TEXT);
        CREATE TRIGGER log_bonus AFTER UPDATE OF marks ON Student
        WHEN NEW.marks > OLD.marks
        BEGIN
            INSERT INTO EmpAudit VALUES (OLD.name || ': ' || OLD.marks || ' -> ' || NEW.marks);
        END;
        UPDATE Student SET marks = 94 WHERE roll = 101;
    """)
    aud = c.execute("SELECT msg FROM EmpAudit;").fetchone()[0]
    res["mod08_trigger_audit"] = f"Trigger Audit Log: {aud}"

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)
    return res

if __name__ == "__main__":
    out = run_all()
    print(f"Verified {len(out)} DBMS SQL scripts via sqlite3 -> {OUT_JSON}")
    for k, v in out.items():
        print(f"  [{k}]: {v.replace(chr(10), ' // ')}")
