-- ============================================================================
-- BPSC TRE 4.0 COMPUTER SCIENCE — COMPLETE SQL PRACTICE DB & IMPORTANT QUERIES
-- Target File : BPSC TRE 4.0/6.SQL/SQL_Important_Queries.sql
-- Verified On : SQLite 3.49.1 (ANSI SQL compatible: PostgreSQL / MySQL / Oracle)
-- Prepared By : Rajkumar Sharma
-- Purpose     : Single-file executable SQL database setup + all high-yield queries,
--               exam traps, joins, subqueries, aggregates, window functions & CTEs.
-- ============================================================================

PRAGMA foreign_keys = OFF;
DROP TABLE IF EXISTS Library;
DROP TABLE IF EXISTS BankAccount;
DROP TABLE IF EXISTS Orders;
DROP TABLE IF EXISTS Product;
DROP TABLE IF EXISTS Customer;
DROP TABLE IF EXISTS Enrollment;
DROP TABLE IF EXISTS Course;
DROP TABLE IF EXISTS Employee;
DROP TABLE IF EXISTS Student;
DROP TABLE IF EXISTS Department;
PRAGMA foreign_keys = ON;

-- ============================================================================
-- PART 1: COMPLETE 10-TABLE PRACTICE DATABASE SETUP (WITH NULLS, DUPLICATES
--         AND UNMATCHED RECORDS FOR JOINS, RANKING & EXAM TRAP PRACTICE)
-- ============================================================================

CREATE TABLE Department (
    dept_id   INT PRIMARY KEY,
    dept_name VARCHAR(40) NOT NULL UNIQUE,
    building  VARCHAR(30) DEFAULT 'Main-Block',
    budget    DECIMAL(12,2) CHECK (budget >= 0)
);

CREATE TABLE Student (
    stu_id    INT PRIMARY KEY,
    stu_name  VARCHAR(50) NOT NULL,
    dept_id   INT REFERENCES Department(dept_id),
    marks     INT CHECK (marks BETWEEN 0 AND 100),
    city      VARCHAR(30),
    adm_date  DATE
);

CREATE TABLE Employee (
    emp_id    INT PRIMARY KEY,
    emp_name  VARCHAR(50) NOT NULL,
    dept_id   INT REFERENCES Department(dept_id),
    salary    DECIMAL(10,2) NOT NULL,
    mgr_id    INT REFERENCES Employee(emp_id),
    hire_date DATE,
    email     VARCHAR(60)
);

CREATE TABLE Course (
    course_id   INT PRIMARY KEY,
    course_name VARCHAR(50) NOT NULL,
    dept_id     INT REFERENCES Department(dept_id),
    credits     INT DEFAULT 4 CHECK (credits BETWEEN 1 AND 6)
);

CREATE TABLE Enrollment (
    enroll_id INT PRIMARY KEY,
    stu_id    INT REFERENCES Student(stu_id),
    course_id INT REFERENCES Course(course_id),
    grade     CHAR(2),
    score     INT
);

CREATE TABLE Customer (
    cust_id   INT PRIMARY KEY,
    cust_name VARCHAR(50) NOT NULL,
    city      VARCHAR(30),
    tier      VARCHAR(15) DEFAULT 'Standard'
);

CREATE TABLE Product (
    prod_id   INT PRIMARY KEY,
    prod_name VARCHAR(50) NOT NULL,
    category  VARCHAR(30),
    price     DECIMAL(10,2) CHECK (price > 0)
);

CREATE TABLE Orders (
    order_id   INT PRIMARY KEY,
    cust_id    INT REFERENCES Customer(cust_id),
    prod_id    INT REFERENCES Product(prod_id),
    qty        INT CHECK (qty > 0),
    order_date DATE,
    amount     DECIMAL(10,2)
);

CREATE TABLE BankAccount (
    acc_no    INT PRIMARY KEY,
    holder    VARCHAR(50) NOT NULL,
    acc_type  VARCHAR(20),
    balance   DECIMAL(12,2) CHECK (balance >= 0)
);

CREATE TABLE Library (
    book_id   INT PRIMARY KEY,
    title     VARCHAR(70) NOT NULL,
    author    VARCHAR(50),
    issued_to INT REFERENCES Student(stu_id),
    due_date  DATE
);

-- Seed Sample Data (intentionally includes NULLs, repeated salaries, duplicate email & unmatched rows)
INSERT INTO Department VALUES
(10, 'Computer Science', 'Block-A', 900000),
(20, 'Electronics',      'Block-B', 650000),
(30, 'Mechanical',       'Block-C', 500000),
(40, 'AI & Data Sci',    'Block-D', 750000);

INSERT INTO Student VALUES
(101, 'Aarav Kumar',   10, 92, 'Patna',       '2023-08-01'),
(102, 'Priya Sharma',  10, 88, 'Gaya',        '2023-08-02'),
(103, 'Rohan Verma',   20, 76, 'Patna',       '2023-08-03'),
(104, 'Neha Singh',    10, 92, 'Muzaffarpur', '2023-08-04'),
(105, 'Kabir Das',     30, 65, NULL,          '2023-08-05'),
(106, 'Ananya Roy',    NULL, 84, 'Bhagalpur', '2023-08-06'),
(107, 'Vikram Raj',    20, NULL, 'Patna',     '2023-08-07');

INSERT INTO Employee VALUES
(1, 'Rajesh Mishra',  10, 95000, NULL, '2019-01-15', 'rajesh@uni.in'),
(2, 'Suman Gupta',    10, 80000, 1,    '2020-03-10', 'suman@uni.in'),
(3, 'Amitabh Sen',    20, 80000, 1,    '2020-06-22', 'amitabh@uni.in'),
(4, 'Deepika Roy',    10, 72000, 2,    '2021-07-01', 'deepika@uni.in'),
(5, 'Karan Malhotra', 20, 65000, 3,    '2022-02-14', 'karan@uni.in'),
(6, 'Pooja Verma',    30, 60000, 1,    '2022-11-05', 'pooja@uni.in'),
(7, 'Nikhil Rao',     NULL, 55000, 2,  '2023-04-18', 'pooja@uni.in'), -- Duplicate email + NULL dept_id
(8, 'Tanvi Joshi',    20, 90000, 3,    '2023-09-01', NULL);           -- Earns > manager Amitabh (80000)

INSERT INTO Course VALUES
(201, 'DBMS Systems',      10, 4),
(202, 'Computer Networks', 10, 4),
(203, 'Digital Signals',   20, 3),
(204, 'Machine Learning',  40, 4);

INSERT INTO Enrollment VALUES
(1, 101, 201, 'A+', 95),
(2, 101, 202, 'A',  88),
(3, 101, 203, 'A',  85),
(4, 101, 204, 'A+', 94), -- Student 101 enrolled in ALL 4 courses (Relational Division!)
(5, 102, 201, 'A',  89),
(6, 102, 202, 'B+', 80),
(7, 103, 203, 'B',  75);

INSERT INTO Customer VALUES
(1, 'Ritu Kumari',  'Patna',  'Gold'),
(2, 'Saurabh Jha',  'Delhi',  'Silver'),
(3, 'Meera Nair',   'Ranchi', 'Gold'),
(4, 'Alok Tiwary',  'Patna',  'Standard'); -- Zero orders (Anti-Join test!)

INSERT INTO Product VALUES
(301, 'Laptop Pro',    'Electronics', 65000),
(302, 'SQL Handbook',  'Books',         550),
(303, 'Mechanical KB', 'Accessories',  3200),
(304, 'Webcam HD',     'Electronics',  2500);

INSERT INTO Orders VALUES
(5001, 1, 301, 1, '2025-01-10', 65000),
(5002, 1, 302, 2, '2025-01-11',  1100),
(5003, 2, 303, 1, '2025-01-11',  3200),
(5004, 1, 304, 1, '2025-01-12',  2500),
(5005, 3, 302, 3, '2025-02-05',  1650),
(5006, 2, 302, 1, '2025-02-06',   550),
(5007, 1, 303, 2, '2025-02-07',  6400);

INSERT INTO BankAccount VALUES
(9001, 'Rajesh Mishra', 'Savings', 120000),
(9002, 'Suman Gupta',   'Current',  45000),
(9003, 'Ritu Kumari',   'Savings',  82000);

INSERT INTO Library VALUES
(701, 'Database System Concepts', 'Silberschatz Korth', 101, '2025-03-01'),
(702, 'Computer Networking',      'Kurose & Ross',      102, '2025-03-05'),
(703, 'Operating System Concepts','Galvin',             NULL, NULL);


-- ============================================================================
-- PART 2: IMPORTANT BPSC TRE 4.0 SQL QUERIES (TOPIC-WISE & EXAM-ORIENTED)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- SECTION A [MIMP / PYQ]: DDL COMMANDS, ALTER, INDEX & VIEW
-- ----------------------------------------------------------------------------
-- Q1. Create a helper Log table + View + B-Tree Index cleanly
CREATE TABLE IF NOT EXISTS Exam_Audit_Log (
    log_id    INT PRIMARY KEY,
    action_by VARCHAR(40) NOT NULL,
    note      VARCHAR(100) DEFAULT 'Checked',
    score     INT CHECK (score BETWEEN 0 AND 100)
);

-- Q2. Add a column via ALTER TABLE (DDL - auto-commits schema change)
ALTER TABLE Exam_Audit_Log ADD COLUMN created_on DATE;

-- Q3. Create index on foreign key / lookup column (speeds up JOIN & WHERE)
CREATE INDEX IF NOT EXISTS idx_emp_dept ON Employee(dept_id);
CREATE INDEX IF NOT EXISTS idx_orders_cust ON Orders(cust_id);

-- Q4. Create a View hiding salary/email while exposing public directory
CREATE VIEW IF NOT EXISTS vw_emp_public AS
SELECT e.emp_id, e.emp_name, COALESCE(d.dept_name, 'Unassigned') AS dept_name
FROM Employee e LEFT JOIN Department d ON e.dept_id = d.dept_id;

SELECT * FROM vw_emp_public ORDER BY emp_id;

-- Exam Note on DELETE vs TRUNCATE vs DROP:
--   DELETE FROM tbl WHERE ... ;  -> DML (row-by-row log, supports WHERE & ROLLBACK)
--   TRUNCATE TABLE tbl ;         -> DDL (fast full-table wipe, no WHERE, keeps schema; PostgreSQL/MySQL/Oracle/MSSQL)
--   DROP TABLE tbl ;             -> DDL (destroys BOTH rows and table structure permanently)
DROP TABLE IF EXISTS Exam_Audit_Log;


-- ----------------------------------------------------------------------------
-- SECTION B [MIMP]: DML COMMANDS (INSERT, UPDATE, DELETE, UPSERT, COPY)
-- ----------------------------------------------------------------------------
-- Q5. Copy filtered rows from one table into another temporary work table
CREATE TEMP TABLE High_Scorers (stu_id INT PRIMARY KEY, stu_name VARCHAR(50), marks INT);
INSERT INTO High_Scorers (stu_id, stu_name, marks)
SELECT stu_id, stu_name, marks FROM Student WHERE marks >= 85;
SELECT * FROM High_Scorers;

-- Q6. Conditional UPDATE using CASE expression
UPDATE High_Scorers
SET marks = CASE WHEN marks < 90 THEN marks + 2 ELSE marks END;

-- Q7. Safe UPSERT (PostgreSQL / SQLite syntax; MySQL uses ON DUPLICATE KEY UPDATE)
INSERT INTO High_Scorers VALUES (101, 'Aarav Kumar', 96)
ON CONFLICT(stu_id) DO UPDATE SET marks = excluded.marks;
SELECT * FROM High_Scorers ORDER BY stu_id;

-- Q8. Conditional DELETE (always verify with SELECT first!)
DELETE FROM High_Scorers WHERE marks < 90;
DROP TABLE High_Scorers;


-- ----------------------------------------------------------------------------
-- SECTION C [MIMP / PYQ]: DQL FILTERING, DISTINCT, LIKE, BETWEEN, IN, CASE
-- ----------------------------------------------------------------------------
-- Q9. [BPSC TRE PYQ] Distinct non-NULL cities in Student table
SELECT DISTINCT city FROM Student WHERE city IS NOT NULL ORDER BY city;

-- Q10. [Exam Trap] BETWEEN is inclusive on BOTH bounds (includes 80 and 92)
SELECT stu_name, marks FROM Student WHERE marks BETWEEN 80 AND 92 ORDER BY marks DESC;

-- Q11. [BPSC TRE PYQ] Pattern matching with LIKE (% = 0+ chars, _ = exact 1 char)
SELECT emp_name FROM Employee WHERE emp_name LIKE '_a%'; -- 2nd letter is 'a' (Rajesh, Karan, Tanvi)

-- Q12. [Exam Trap] IS NULL test (NEVER write = NULL because it evaluates to UNKNOWN!)
SELECT stu_id, stu_name FROM Student WHERE city IS NULL OR marks IS NULL;

-- Q13. Pagination: 2nd highest page chunk via ORDER BY ... LIMIT OFFSET
-- (Oracle: FETCH FIRST 3 ROWS ONLY | MS SQL Server: SELECT TOP 3)
SELECT emp_name, salary FROM Employee ORDER BY salary DESC, emp_id ASC LIMIT 3 OFFSET 1;

-- Q14. Classify students into Grade slabs using CASE expression
SELECT stu_name, marks,
       CASE
           WHEN marks IS NULL THEN 'Absent'
           WHEN marks >= 90   THEN 'A+'
           WHEN marks >= 80   THEN 'A'
           ELSE 'B'
       END AS grade_band
FROM Student ORDER BY stu_id;


-- ----------------------------------------------------------------------------
-- SECTION D [MIMP / PYQ]: AGGREGATES, GROUP BY & HAVING VS WHERE
-- ----------------------------------------------------------------------------
-- Q15. [BPSC TRE PYQ] Aggregate NULL rule: COUNT(*) includes NULLs; COUNT(col) skips NULLs!
SELECT COUNT(*) AS total_rows,
       COUNT(dept_id) AS assigned_dept_rows,
       COUNT(email) AS non_null_emails,
       COUNT(DISTINCT dept_id) AS unique_depts
FROM Employee;

-- Q16. [Exam Trap] Sum vs Avg when NULL marks exist in Student (Vikram has NULL marks)
SELECT COUNT(*) AS total_stu,
       COUNT(marks) AS graded_stu,
       SUM(marks) AS sum_marks,
       ROUND(AVG(marks), 2) AS avg_ignores_null,
       ROUND(1.0 * SUM(marks) / COUNT(*), 2) AS avg_over_all_rows
FROM Student;

-- Q17. [BPSC TRE PYQ] WHERE filters BEFORE GROUP BY; HAVING filters aggregated groups AFTER!
SELECT dept_id, COUNT(*) AS emp_cnt, ROUND(AVG(salary), 2) AS avg_sal, MAX(salary) AS max_sal
FROM Employee
WHERE dept_id IS NOT NULL
GROUP BY dept_id
HAVING COUNT(*) >= 2 AND AVG(salary) >= 75000;

-- Q18. Total spend per Customer (descending) for customers spending > 3000
SELECT cust_id, COUNT(*) AS order_cnt, SUM(amount) AS total_spent
FROM Orders
GROUP BY cust_id
HAVING SUM(amount) > 3000
ORDER BY total_spent DESC;


-- ----------------------------------------------------------------------------
-- SECTION E [MIMP]: STRING, NUMERIC, DATE & NULL HANDLING FUNCTIONS
-- ----------------------------------------------------------------------------
-- Q19. [BPSC TRE PYQ] SUBSTR/SUBSTRING in SQL is 1-INDEXED!
SELECT UPPER(stu_name) AS upper_name,
       LOWER(stu_name) AS lower_name,
       LENGTH(stu_name) AS name_len,
       SUBSTR(stu_name, 1, 4) AS first_4_chars
FROM Student WHERE stu_id <= 103;

-- Q20. Replace NULL safely with COALESCE & avoid divide-by-zero with NULLIF
SELECT emp_name,
       COALESCE(email, 'no-email@uni.in') AS safe_email,
       ROUND(salary / NULLIF(dept_id, 0), 2) AS ratio_safe
FROM Employee ORDER BY emp_id;

-- Q21. Monthly sales summary using date formatting
SELECT strftime('%Y-%m', order_date) AS year_month,
       COUNT(*) AS num_orders,
       SUM(amount) AS monthly_revenue
FROM Orders
GROUP BY year_month
ORDER BY year_month;


-- ----------------------------------------------------------------------------
-- SECTION F [MIMP / PYQ]: ALL SQL JOINS (INNER, OUTER, CROSS, SELF, SEMI, ANTI)
-- ----------------------------------------------------------------------------
-- Q22. INNER JOIN: Only matching employees with assigned departments
SELECT e.emp_name, d.dept_name, e.salary
FROM Employee e INNER JOIN Department d ON e.dept_id = d.dept_id
ORDER BY e.salary DESC;

-- Q23. [BPSC TRE PYQ] LEFT OUTER JOIN: Keeps ALL employees even with NULL dept_id (Nikhil Rao)
SELECT e.emp_name, COALESCE(d.dept_name, 'NO DEPT') AS dept_name
FROM Employee e LEFT JOIN Department d ON e.dept_id = d.dept_id;

-- Q24. RIGHT OUTER JOIN: Keeps ALL departments even with zero employees (AI & Data Sci)
SELECT COALESCE(e.emp_name, 'VACANT') AS emp_name, d.dept_name
FROM Employee e RIGHT JOIN Department d ON e.dept_id = d.dept_id;

-- Q25. FULL OUTER JOIN: Retains BOTH unassigned employees AND vacant departments
SELECT e.emp_name, d.dept_name
FROM Employee e FULL OUTER JOIN Department d ON e.dept_id = d.dept_id;

-- Q26. [Competitive PYQ] CROSS JOIN: Cartesian product = |Department| x |Product| (4 x 4 = 16 rows)
SELECT COUNT(*) AS cross_join_rows FROM Department CROSS JOIN Product;

-- Q27. [Landmark] SELF JOIN: Employees earning strictly MORE than their direct manager
SELECT e.emp_name AS employee, e.salary AS emp_sal,
       m.emp_name AS manager,  m.salary AS mgr_sal
FROM Employee e
JOIN Employee m ON e.mgr_id = m.emp_id
WHERE e.salary > m.salary;

-- Q28. [Landmark] ANTI JOIN: Customers who placed ZERO orders (LEFT JOIN + WHERE right PK IS NULL)
SELECT c.cust_id, c.cust_name, c.city
FROM Customer c
LEFT JOIN Orders o ON c.cust_id = o.cust_id
WHERE o.order_id IS NULL;

-- Q29. SEMI JOIN (via EXISTS): Customers who have placed AT LEAST ONE order (no duplicate rows!)
SELECT c.cust_id, c.cust_name
FROM Customer c
WHERE EXISTS (SELECT 1 FROM Orders o WHERE o.cust_id = c.cust_id);

-- Q30. NON-EQUI JOIN: Match students to departments within budget ranges
SELECT s.stu_name, s.marks, d.dept_name
FROM Student s
JOIN Department d ON s.marks * 10000 >= d.budget
ORDER BY s.stu_id, d.dept_id;


-- ----------------------------------------------------------------------------
-- SECTION G [MIMP / PYQ]: SUBQUERIES, CORRELATED, NOT IN TRAP & SET OPS
-- ----------------------------------------------------------------------------
-- Q31. Single-row Subquery: Employees earning strictly above overall company average
SELECT emp_name, salary
FROM Employee
WHERE salary > (SELECT AVG(salary) FROM Employee)
ORDER BY salary DESC;

-- Q32. Correlated Subquery: Employees earning above their OWN department's average
SELECT e.emp_name, e.dept_id, e.salary
FROM Employee e
WHERE e.salary > (SELECT AVG(salary) FROM Employee e2 WHERE e2.dept_id = e.dept_id);

-- Q33. [CRITICAL EXAM TRAP] NOT IN with NULL returns 0 ROWS! Compare with NOT EXISTS!
-- Because Employee.dept_id contains NULL (emp_id 7), this returns ZERO departments:
SELECT dept_name FROM Department WHERE dept_id NOT IN (SELECT dept_id FROM Employee);
-- SAFE VERSION using NOT EXISTS (correctly returns 'AI & Data Sci'):
SELECT d.dept_name FROM Department d
WHERE NOT EXISTS (SELECT 1 FROM Employee e WHERE e.dept_id = d.dept_id);

-- Q34. [BPSC TRE PYQ] UNION (removes duplicates) vs UNION ALL (keeps duplicates faster)
SELECT dept_id FROM Student WHERE dept_id IS NOT NULL
UNION
SELECT dept_id FROM Employee WHERE dept_id IS NOT NULL;

SELECT dept_id FROM Student WHERE dept_id IS NOT NULL
UNION ALL
SELECT dept_id FROM Employee WHERE dept_id IS NOT NULL;

-- Q35. INTERSECT: Departments containing BOTH students and employees
SELECT dept_id FROM Student WHERE dept_id IS NOT NULL
INTERSECT
SELECT dept_id FROM Employee WHERE dept_id IS NOT NULL;

-- Q36. EXCEPT (MINUS in Oracle): Courses with ZERO enrollments
SELECT c.course_id, c.course_name FROM Course c
WHERE c.course_id IN (SELECT course_id FROM Course EXCEPT SELECT course_id FROM Enrollment);

-- Q37. [Competitive PYQ] Relational Division: Find students enrolled in EVERY course!
SELECT s.stu_id, s.stu_name
FROM Student s
JOIN Enrollment en ON s.stu_id = en.stu_id
GROUP BY s.stu_id, s.stu_name
HAVING COUNT(DISTINCT en.course_id) = (SELECT COUNT(*) FROM Course);


-- ----------------------------------------------------------------------------
-- SECTION H [MMIMP]: TOP LANDMARK BPSC TRE & INTERVIEW QUERIES
-- ----------------------------------------------------------------------------
-- Q38. Find Highest Salary
SELECT MAX(salary) AS highest_salary FROM Employee;

-- Q39. [Most Frequently Asked] Find 2nd Highest Distinct Salary (works across ALL SQL dialects!)
SELECT MAX(salary) AS second_highest_salary
FROM Employee
WHERE salary < (SELECT MAX(salary) FROM Employee);

-- Q40. Find Nth (e.g., 3rd) Highest Distinct Salary using DENSE_RANK()
SELECT DISTINCT salary AS third_highest_salary
FROM (SELECT salary, DENSE_RANK() OVER(ORDER BY salary DESC) AS drk FROM Employee)
WHERE drk = 3;

-- Q41. Top-2 Highest Paid Employees PER Department
SELECT dept_id, emp_name, salary
FROM (
    SELECT dept_id, emp_name, salary,
           DENSE_RANK() OVER(PARTITION BY dept_id ORDER BY salary DESC) AS rnk
    FROM Employee
    WHERE dept_id IS NOT NULL
)
WHERE rnk <= 2
ORDER BY dept_id, rnk;

-- Q42. Find Duplicate Emails in Employee
SELECT email, COUNT(*) AS occurrences
FROM Employee
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;

-- Q43. Safely Delete Duplicate Email Rows Keeping Lowest emp_id (demonstrated on temp copy)
CREATE TEMP TABLE Emp_Dedup AS SELECT * FROM Employee;
DELETE FROM Emp_Dedup
WHERE email IS NOT NULL
  AND emp_id NOT IN (SELECT MIN(emp_id) FROM Emp_Dedup WHERE email IS NOT NULL GROUP BY email);
SELECT emp_id, emp_name, email FROM Emp_Dedup ORDER BY emp_id;
DROP TABLE Emp_Dedup;

-- Q44. Find Employees Without Any Assigned Department
SELECT emp_id, emp_name FROM Employee WHERE dept_id IS NULL;

-- Q45. [Competitive PYQ] Compare ROW_NUMBER(), RANK() & DENSE_RANK() on ties (80000, 80000)
SELECT emp_name, salary,
       ROW_NUMBER() OVER(ORDER BY salary DESC, emp_id ASC) AS row_num,
       RANK()       OVER(ORDER BY salary DESC) AS rnk_with_gaps,
       DENSE_RANK() OVER(ORDER BY salary DESC) AS dense_rnk_no_gaps
FROM Employee;

-- Q46. Running Total (Cumulative Sum) of Orders
SELECT order_id, order_date, amount,
       SUM(amount) OVER(ORDER BY order_id) AS cumulative_sales
FROM Orders;

-- Q47. 3-Order Moving Average using Window Frame
SELECT order_id, amount,
       ROUND(AVG(amount) OVER(ORDER BY order_id ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg_3
FROM Orders;

-- Q48. Compare Previous & Next Order Amount using LAG() and LEAD()
SELECT order_id, amount,
       LAG(amount, 1, 0)  OVER(ORDER BY order_id) AS prev_order_amt,
       LEAD(amount, 1, 0) OVER(ORDER BY order_id) AS next_order_amt
FROM Orders;

-- Q49. Dynamic Pivot Table: Customer Tier Revenue Breakdown using CASE
SELECT SUM(CASE WHEN c.tier = 'Gold'     THEN o.amount ELSE 0 END) AS gold_revenue,
       SUM(CASE WHEN c.tier = 'Silver'   THEN o.amount ELSE 0 END) AS silver_revenue,
       SUM(CASE WHEN c.tier = 'Standard' THEN o.amount ELSE 0 END) AS standard_revenue
FROM Orders o
JOIN Customer c ON o.cust_id = c.cust_id;


-- ----------------------------------------------------------------------------
-- SECTION I [IMP]: CTEs, RECURSIVE HIERARCHY & MISSING SEQUENCE NUMBERS
-- ----------------------------------------------------------------------------
-- Q50. Multi-step CTE: Department Payroll Summary filtered above 1,50,000
WITH DeptPayroll AS (
    SELECT d.dept_name, SUM(e.salary) AS total_pay, COUNT(e.emp_id) AS headcount
    FROM Department d LEFT JOIN Employee e ON d.dept_id = e.dept_id
    GROUP BY d.dept_name
)
SELECT dept_name, headcount, COALESCE(total_pay, 0) AS total_pay
FROM DeptPayroll
WHERE COALESCE(total_pay, 0) > 100000
ORDER BY total_pay DESC;

-- Q51. Recursive CTE: Generate sequence 1..10
WITH RECURSIVE num_seq(n) AS (
    SELECT 1
    UNION ALL
    SELECT n + 1 FROM num_seq WHERE n < 10
)
SELECT n FROM num_seq;

-- Q52. Recursive CTE: Org Chart Hierarchy Level from CEO (mgr_id IS NULL)
WITH RECURSIVE org_tree AS (
    SELECT emp_id, emp_name, mgr_id, 1 AS level_no
    FROM Employee WHERE mgr_id IS NULL
    UNION ALL
    SELECT e.emp_id, e.emp_name, e.mgr_id, ot.level_no + 1
    FROM Employee e
    JOIN org_tree ot ON e.mgr_id = ot.emp_id
)
SELECT level_no, emp_id, emp_name FROM org_tree ORDER BY level_no, emp_id;

-- Q53. Find Missing Sequence Numbers cleanly using Recursive CTE + EXCEPT
WITH RECURSIVE seq(id) AS (
    SELECT 5001
    UNION ALL
    SELECT id + 1 FROM seq WHERE id < 5010
)
SELECT id AS missing_order_id FROM seq
EXCEPT
SELECT order_id FROM Orders;


-- ----------------------------------------------------------------------------
-- SECTION J [MIMP]: TCL TRANSACTIONS, SAVEPOINTS, TRIGGERS & SECURITY NOTES
-- ----------------------------------------------------------------------------
-- Q54. Safe Bank Transfer with SAVEPOINT & partial ROLLBACK TO SAVEPOINT
BEGIN TRANSACTION;
    UPDATE BankAccount SET balance = balance - 5000 WHERE acc_no = 9001;
    SAVEPOINT sp_after_debit;
    UPDATE BankAccount SET balance = balance + 5000 WHERE acc_no = 9002;
    -- Suppose business rule triggers partial undo back to savepoint:
    ROLLBACK TO SAVEPOINT sp_after_debit;
    -- Credit intended beneficiary instead:
    UPDATE BankAccount SET balance = balance + 5000 WHERE acc_no = 9003;
COMMIT;

SELECT acc_no, holder, balance FROM BankAccount ORDER BY acc_no;

-- Q55. Trigger Example: Audit Salary Raise automatically into an Audit table
CREATE TABLE IF NOT EXISTS Salary_Change_Log (emp_id INT, old_sal DECIMAL(10,2), new_sal DECIMAL(10,2));
CREATE TRIGGER IF NOT EXISTS trg_salary_audit
AFTER UPDATE OF salary ON Employee
FOR EACH ROW
WHEN NEW.salary <> OLD.salary
BEGIN
    INSERT INTO Salary_Change_Log VALUES (OLD.emp_id, OLD.salary, NEW.salary);
END;

-- Trigger fires on update, then inspect audit row & restore original salary cleanly
UPDATE Employee SET salary = 75000 WHERE emp_id = 4;
SELECT * FROM Salary_Change_Log;
DROP TRIGGER IF EXISTS trg_salary_audit;
UPDATE Employee SET salary = 72000 WHERE emp_id = 4;
DROP TABLE Salary_Change_Log;

-- Security Best Practice (SQL Injection Prevention):
-- NEVER concatenate raw user input: "SELECT * FROM Student WHERE stu_name = '" + user_input + "'";
-- ALWAYS use Prepared Statements / Bind Parameters:
--   SELECT stu_id, stu_name, marks FROM Student WHERE stu_name = ? AND dept_id = ?;

-- Quick Multi-Dialect Reference Summary:
--   1. Limit N rows : PostgreSQL/MySQL/SQLite -> LIMIT N | Oracle 12c+ -> FETCH FIRST N ROWS ONLY | MSSQL -> SELECT TOP N
--   2. Auto-ID      : MySQL -> AUTO_INCREMENT | PostgreSQL -> SERIAL / GENERATED ALWAYS AS IDENTITY | MSSQL -> IDENTITY(1,1)
--   3. Concatenation: ANSI/PgSQL/Oracle/SQLite -> || | MySQL/MSSQL -> CONCAT(a, b)
--   4. Date Diff    : MySQL -> DATEDIFF(d1, d2) | PostgreSQL -> (d1 - d2) | MSSQL -> DATEDIFF(day, d2, d1)
-- ============================================================================
