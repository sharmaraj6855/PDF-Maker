"""Build all 10 SECE2280 DBMS Practical PPTXs with SVG diagrams & verified SQL outputs."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pptx.dml.color import RGBColor
from build_sece4221_prac1 import (
    ACCENT_BLUE,
    GREEN_NODE,
    LIGHT_AMBER_BG,
    LIGHT_BLUE_BG,
    LIGHT_GREEN_BG,
    LIGHT_GREY_BG,
    LIGHT_RED_BG,
    LIGHT_TEAL_BG,
    NAVY,
    TEAL,
)
from dbms_engine import DBMSDeck

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SVG_DIR = os.path.join(ROOT, "temp", "dbms_svgs")
TEMP_DIR = os.path.join(ROOT, "temp")
PRAC_SLIDES = os.path.join(ROOT, "output", "DBMS", "Practical", "Slides")

AMBER = RGBColor(180, 83, 9)
RED = RGBColor(196, 20, 20)

with open(os.path.join(TEMP_DIR, "dbms_verified_outputs.json"), encoding="utf-8") as _f:
    VOUT = json.load(_f)


def svg(name: str) -> str:
    return os.path.join(SVG_DIR, f"{name}.png")


def build_prac1():
    d = DBMSDeck("Practical 1", os.path.join(PRAC_SLIDES, "PRAC-01 - Draw Entity-Relationship Diagram - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 1  •  LAB EXPERIMENT  •  02 HRS",
        "Draw Entity-Relationship (E-R) Diagram",
        [("Chen Symbols, ", "teal"), ("University Library & Hospital Case Studies, ", "blue"), ("SQL Schema Mapping", "amber")],
        [
            ("LAB OBJECTIVE", "Design Clean Conceptual E-R Diagrams Using Standard Symbols"),
            ("CASE SYSTEMS", "University Library Management & Hospital Billing Models"),
            ("DELIVERABLE", "Translate Drawn E-R Entities & Cardinalities into Tables"),
        ],
        "Practical 1 bridges Module 2 theory into hands-on E-R blueprint drafting using draw.io / ERDPlus / Lucidchart.",
    )
    d.add_roadmap(
        "Practical 1 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Aim & Requirements", "Identify entities, keys & cardinalities from text.", "P1_AIM"),
            ("2. Chen Symbols Checklist", "Rectangles, Ovals, Diamonds, Double & Dashed lines.", "P1_SYM"),
            ("3. Library E-R Blueprint", "MEMBER, BOOK, PUBLISHER & Weak FINE entity.", "P1_LIB"),
            ("4. Hospital Case Study", "PATIENT, DOCTOR (M:N) & Weak BILL verification.", "P1_HOSP"),
            ("5. Relational Table Output", "Convert drawn diagrams directly to SQL schema.", "P1_MAP"),
        ],
        "Navigate across Practical 1 deliverables cleanly.",
    )
    d.add_split(
        "Lab Aim, Tools & Requirement Extraction", "AIM & SETUP",
        "Experiment Aim & Modeling Tools",
        [
            [("Aim:", "blue"), " Draw a complete Entity-Relationship (E-R) diagram for a University Library & Hospital scenario."],
            [("Free Lab Tools:", "teal"), " draw.io (diagrams.net), ERDPlus, Lucidchart, or MySQL Workbench EER."],
            [("Step 1:", "green"), " Highlight all nouns (Entities) & verbs (Relationships) cleanly."],
            [("Step 2:", "amber"), " Mark Primary Keys (underlined) & Discriminators (dashed)."],
        ],
        "Real-Life Library Problem Statement",
        [
            ["A ", ("MEMBER", "navy"), " (Mem_ID, Name) borrows multiple ", ("BOOK", "blue"), "s (ISBN, Title) recording Issue_Date."],
            ["Every Book MUST be published by 1 ", ("PUBLISHER", "green"), " (Total Participation!)."],
            ["Late returns generate a Weak Entity ", ("FINE", "red"), " identified by (Mem_ID, Fine_ID)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Ask students to list nouns and verbs before opening draw.io.",
        mark="P1_AIM",
    )
    d.add_diagram_slide(
        "Standard Chen Symbols Checklist for Lab Submission", "CHEN SYMBOLS",
        svg("dbms_m2_er_symbols"),
        [("Verification Rule: ", "navy"), ("Double borders always signify ", "charcoal"), ("Weak Entity / Identifying Diamond / Total Participation", "red"), ("; dashed oval = Derived attribute.", "charcoal")],
        notes="Students often draw single ovals for Phone_No (multivalued) — check double ovals carefully.",
        mark="P1_SYM",
    )
    d.add_diagram_slide(
        "Lab Solution: University Library E-R Diagram", "LIBRARY SOLUTION",
        svg("dbms_p1_library_er"),
        [("Design Highlights: ", "navy"), ("M:N BORROWS carries Issue_Date; BOOK shows ", "charcoal"), ("double-line Total Participation", "green"), (" in PUB_BY; Weak Entity ", "charcoal"), ("FINE", "red"), (" connects via double diamond INCURS.", "charcoal")],
        notes="Walk students through every line & cardinality ratio in the Library E-R output.",
        mark="P1_LIB",
    )
    d.add_diagram_slide(
        "Additional Reference: Hospital E-R Diagram", "HOSPITAL MODEL",
        svg("dbms_m2_er_hospital"),
        [("Contrast Check: ", "teal"), ("Both Library FINE and Hospital BILL demonstrate how ", "charcoal"), ("Weak Entities borrow Parent PKs", "red"), (" cleanly.", "charcoal")],
        notes="Students can submit Hospital E-R as an extension lab problem.",
        mark="P1_HOSP",
    )
    d.add_diagram_slide(
        "Converting Your E-R Diagram to Relational Schema", "SCHEMA CONVERSION",
        svg("dbms_m2_eer_to_schema"),
        [("Final Deliverable: ", "navy"), ("Resulting Library tables -> ", "charcoal"), ("MEMBER(Mem_ID, Name), PUBLISHER(Pub_ID), BOOK(ISBN, Title, Pub_ID), BORROWS(Mem_ID, ISBN, Issue_Date), FINE(Mem_ID, Fine_ID, Amount)", "teal"), (".", "charcoal")],
        notes="Grade lab work on BOTH clean Chen E-R diagram AND correct relational schema translation!",
        mark="P1_MAP",
    )
    d.add_thank_you("PRACTICAL 1 COMPLETE", "Next Lab: Practical 2 — DBMS Installation & Environment Setup")
    d.save()


def build_prac2():
    d = DBMSDeck("Practical 2", os.path.join(PRAC_SLIDES, "PRAC-02 - DBMS Installation and Setup - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 2  •  LAB EXPERIMENT  •  02 HRS",
        "DBMS Installation & Environment Setup",
        [("MySQL / Oracle Setup, ", "teal"), ("Client-Server Architecture, ", "blue"), ("First Live SQL Verification", "amber")],
        [
            ("LAB OBJECTIVE", "Install Configure & Verify Local RDBMS Server (MySQL / Oracle XE)"),
            ("CLIENT TOOLS", "MySQL Workbench, SQL*Plus / SQL Developer & SQLite3 CLI"),
            ("DELIVERABLE", "Create First Database, Verify Connection & Inspect Metadata"),
        ],
        "Practical 2 gets every student's laptop running a working SQL engine cleanly.",
    )
    d.add_roadmap(
        "Practical 2 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Engine Choices & Tiers", "MySQL Community vs Oracle XE vs SQLite3.", "P2_ENG"),
            ("2. Server & Workbench Setup", "Windows Installer, Port 3306 & root auth setup.", "P2_INST"),
            ("3. 3-Schema Architecture View", "How installed DBMS separates storage from views.", "P2_ARCH"),
            ("4. First Live Connection Test", "CREATE DATABASE, USE, SHOW TABLES & SELECT VERSION().", "P2_SQL"),
            ("5. Common Port & PATH Fixes", "Resolving Port 3306 conflict & service restart errors.", "P2_FIX"),
        ],
        "Follow these steps to ensure every workstation passes connection verification.",
    )
    d.add_three_col_slide(
        "Choosing & Comparing Lab DBMS Platforms", "PLATFORM OPTIONS",
        [
            ("MySQL Community (Port 3306)", [
                ["Open-source client-server RDBMS (used globally in web apps)."],
                ["GUI: ", ("MySQL Workbench", "blue"), "."],
                ["Fast setup via Windows MSI Installer."],
            ]),
            ("Oracle Database XE (Port 1521)", [
                ["Enterprise engine supporting full ", ("PL/SQL, Packages & Triggers", "teal"), "."],
                ["GUI: ", ("Oracle SQL Developer", "green"), " or SQL*Plus CLI."],
                ["Default system schemas: SYS, SYSTEM, HR."],
            ]),
            ("SQLite3 / Online Sandbox", [
                ["Zero-install ", ("1-Tier embedded DB", "amber"), " built directly into Python!"],
                ["Great backup for instant SQL testing & exams."],
                ["Note: Stored as single .db file cleanly."],
            ]),
        ],
        notes="Explain why Oracle XE shines for Practicals 9-10 (PL/SQL) while MySQL Workbench shines for Practicals 3-8.",
        mark="P2_ENG",
    )
    d.add_split(
        "Step-by-Step Installation & Service Configuration", "INSTALL STEPS",
        "MySQL Installer (Windows) Steps",
        [
            ["1. Download ", ("MySQL Community Installer", "blue"), " (Server + Workbench + Shell)."],
            ["2. Choose Developer Default -> verify TCP Port ", ("3306", "teal"), "."],
            ["3. Set root password cleanly & configure ", ("Windows Service (MySQL80)", "green"), " auto-start."],
            ["4. Add C:\\Program Files\\MySQL\\MySQL Server 8.0\\bin to System PATH."],
        ],
        "Oracle XE & Client Tools Steps",
        [
            ["1. Run Oracle XE setup (Port ", ("1521", "amber"), " listener + PDB XEPDB1)."],
            ["2. Open Command Prompt -> sqlplus sys as sysdba to unlock sample user."],
            ["3. Launch ", ("SQL Developer", "blue"), " -> Test Localhost Connection -> Success!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Walk students through adding MySQL bin folder to Windows PATH so CLI commands work.",
        mark="P2_INST",
    )
    d.add_diagram_slide(
        "Where Your Engine Sits: 3-Schema Architecture", "INTERNALS LINK",
        svg("dbms_m1_3schema_arch"),
        [("What Just Installed: ", "navy"), ("Workbench/SQL Developer is your ", "charcoal"), ("External UI", "blue"), ("; MySQL/Oracle catalogs hold the ", "charcoal"), ("Conceptual Schema", "teal"), ("; .ibd/.dbf files on disk form the ", "charcoal"), ("Internal Storage", "amber"), (".", "charcoal")],
        notes="Tie Practical 2 installation right back to Module 1 ANSI/SPARC architecture.",
        mark="P2_ARCH",
    )
    d.add_sql(
        "Verify Your Lab Installation with First SQL Script", "CONNECTION TEST",
        "verify_install.sql — Run After Setup",
        [
            "-- Step 1: Check database server version & active databases",
            "SELECT VERSION() AS engine_version;",
            "SHOW DATABASES;",
            "",
            "-- Step 2: Create personal PPSU lab workspace",
            "CREATE DATABASE IF NOT EXISTS sece2280_lab;",
            "USE sece2280_lab;",
            "",
            "-- Step 3: Verify empty table list cleanly",
            "SHOW TABLES;",
            "SELECT 'DBMS Setup Verified!' AS status;",
        ],
        "Verification Checklist",
        [
            [["1. ", ("SELECT VERSION()", "blue"), " confirms live server socket."]],
            [["2. ", ("CREATE DATABASE", "teal"), " verifies root write rights."]],
            [["3. ", ("USE sece2280_lab", "green"), " switches active workspace cleanly."]],
        ],
        "engine_version: 8.0.x | sece2280_lab ready | DBMS Setup Verified!",
        code_pt=11.8,
        notes="Every student must take a screenshot of this output for their Practical 2 journal!",
        mark="P2_SQL",
    )
    d.add_split(
        "Common Setup Errors & Viva Questions", "TROUBLESHOOTING",
        "Troubleshooting Setup Issues",
        [
            [("Port 3306 Already in Use:", "red"), " Old XAMPP/MariaDB running -> stop conflicting service in services.msc."],
            [("'mysql' not recognized:", "amber"), " Bin folder missing from Windows Environment PATH."],
            [("Access Denied for root:", "blue"), " Check caps lock or reset auth plugin cleanly."],
        ],
        "Viva Preparation Questions",
        [
            ["1. What is the default port of ", ("MySQL (3306) vs Oracle (1521)", "blue"), "?"],
            ["2. Difference between ", ("MySQL Server (Engine) and Workbench (Client GUI)", "teal"), "."],
            ["3. What does SHOW DATABASES; inspect under the hood?"],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="XAMPP running Apache/MySQL silently on port 3306 is the #1 lab installation issue.",
        mark="P2_FIX",
    )
    d.add_thank_you("PRACTICAL 2 COMPLETE", "Next Lab: Practical 3 — SQL DDL, DML, DCL & Integrity Constraints")
    d.save()


def build_prac3():
    d = DBMSDeck("Practical 3", os.path.join(PRAC_SLIDES, "PRAC-03 - SQL DDL DML DCL and Constraints - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 3  •  CORE LAB  •  06 HRS",
        "SQL DDL, DML, DCL Commands & Constraints",
        [("CREATE / ALTER / DROP, ", "teal"), ("PK / FK CASCADE / CHECK, ", "blue"), ("INSERT, UPDATE, DELETE & GRANT", "amber")],
        [
            ("LAB OBJECTIVE", "Build Normalized Tables with Full Constraints & Manipulate Rows"),
            ("SCHEMA WORKSPACE", "Dept(dept_id, dname) & Student(roll, name, marks, dept_id)"),
            ("VERIFIED LAB RUN", "Tested DML Mutations & Constraint Rejection Behavior"),
        ],
        "Practical 3 spans 6 hours establishing solid mastery over table creation, constraints, DML, and DCL permissions.",
    )
    d.add_roadmap(
        "Practical 3 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Lab Aim & Sub-Languages", "DDL vs DML vs DCL commands overview.", "P3_AIM"),
            ("2. Parent-Child Schema & FK", "Referential Integrity with ON DELETE SET NULL.", "P3_FK"),
            ("3. Verified DDL & DML Lab Code", "CREATE, INSERT, UPDATE & constraint enforcement.", "P3_SQL"),
            ("4. ALTER, TRUNCATE & DCL", "Adding columns, GRANT/REVOKE & DROP safety.", "P3_DCL"),
        ],
        "Follow Practical 3 steps cleanly to execute all DDL, DML, and DCL commands.",
    )
    d.add_diagram_slide(
        "Lab Map: SQL Sub-Languages & Constraint Categories", "LAB OVERVIEW",
        svg("dbms_m3_sql_commands"),
        [("Practical 3 Covers: ", "navy"), ("DDL (CREATE, ALTER, DROP, TRUNCATE), ", "blue"), ("DML (INSERT, UPDATE, DELETE), ", "green"), ("DCL (GRANT, REVOKE), ", "red"), ("and all 6 integrity constraints.", "charcoal")],
        notes="Orient students across the 3 command families practiced over 6 lab hours.",
        mark="P3_AIM",
    )
    d.add_diagram_slide(
        "Designing Parent-Child Tables with Foreign Key Actions", "REFERENTIAL INTEGRITY",
        svg("dbms_m3_fk_cascade"),
        [("Lab Rule: ", "red"), ("Always create ", "charcoal"), ("Parent Table (Dept) FIRST", "blue"), (" before creating ", "charcoal"), ("Child Table (Student)", "teal"), (" that references dept_id!", "charcoal")],
        notes="Explain why reversing table creation order triggers an immediate Foreign Key missing-parent error.",
        mark="P3_FK",
    )
    d.add_sql(
        "Practical 3 Complete DDL + DML Lab Script (Verified)", "VERIFIED LAB CODE",
        "prac03_ddl_dml.sql — Executed & Verified",
        [
            "CREATE TABLE Dept (",
            "  dept_id INT PRIMARY KEY,",
            "  dname VARCHAR(30) UNIQUE NOT NULL",
            ");",
            "CREATE TABLE Student (",
            "  roll INT PRIMARY KEY,",
            "  name VARCHAR(40) NOT NULL,",
            "  marks INT CHECK (marks BETWEEN 0 AND 100),",
            "  dept_id INT REFERENCES Dept(dept_id) ON DELETE SET NULL",
            ");",
            "INSERT INTO Dept VALUES (1,'Computer'), (2,'IT'), (3,'AI-ML');",
            "INSERT INTO Student VALUES (105,'Rohan',65,2);",
            "UPDATE Student SET marks = marks + 4 WHERE roll = 105;",
        ],
        "Expected Lab Checks",
        [
            [["1. Creating ", ("Dept(3) & Student(5)", "blue"), " passes PK/FK links."]],
            [["2. Try inserting ", ("marks=150", "red"), " -> blocked by ", ("CHECK!", "red")]],
            [["3. Update shifts Rohan ", ("65 -> 69", "green"), " cleanly!"]],
        ],
        VOUT["prac03_dml_ops"],
        code_pt=11.4,
        notes="Instruct students to deliberately test 1 invalid CHECK and 1 invalid FK insert to see DBMS guards work.",
        mark="P3_SQL",
    )
    d.add_split(
        "ALTER, TRUNCATE vs DELETE & DCL Permissions Lab", "ALTER & DCL",
        "Schema Edits (ALTER / TRUNCATE / DROP)",
        [
            [("Add Column:", "blue"), " ALTER TABLE Student ADD email VARCHAR(80);"],
            [("Rename Column:", "teal"), " ALTER TABLE Student RENAME COLUMN name TO full_name;"],
            [("Truncate Copy:", "amber"), " TRUNCATE TABLE Student_Backup; wipes rows instantly."],
            [("Drop Safe:", "red"), " DROP TABLE IF EXISTS Temp_Log;"],
        ],
        "User Access Control (DCL GRANT / REVOKE)",
        [
            [("Create Lab TA User:", "navy"), " CREATE USER 'ta_raj'@'localhost' IDENTIFIED BY 'pass';"],
            [("Grant Read/Insert:", "green"), " GRANT SELECT, INSERT ON Student TO 'ta_raj'@'localhost';"],
            [("Withdraw Insert:", "red"), " REVOKE INSERT ON Student FROM 'ta_raj'@'localhost';"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Remind students to verify permissions using SHOW GRANTS.",
        mark="P3_DCL",
    )
    d.add_split(
        "Lab Exercises & Viva Questions", "VIVA CHECK",
        "Additional Lab Tasks to Submit",
        [
            ["1. Create Employee(emp_id PK, sal CHECK > 0, dept_id FK)."],
            ["2. Insert 5 employees, give 10% raise to IT, delete sal < 15000."],
            ["3. Grant SELECT-only view access to a second MySQL user."],
        ],
        "Practical 3 Viva Questions",
        [
            ["1. Why does ", ("TRUNCATE", "red"), " forbid WHERE while DELETE allows it?"],
            ["2. Can a Foreign Key accept ", ("NULL values", "blue"), "? (Yes, unless NOT NULL set!)"],
            ["3. What happens if you drop Parent table Dept while Student holds FKs?"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Grade journals based on clean constraint screenshots and tested error rejections.",
    )
    d.add_thank_you("PRACTICAL 3 COMPLETE", "Next Lab: Practical 4 — SQL Operators & Inbuilt Functions")
    d.save()


def build_prac4():
    d = DBMSDeck("Practical 4", os.path.join(PRAC_SLIDES, "PRAC-04 - SQL Operators and Inbuilt Functions - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 4  •  LAB EXPERIMENT  •  02 HRS",
        "SQL Operators & Built-In Scalar Functions",
        [("BETWEEN, IN, LIKE, IS NULL, ", "teal"), ("String & Math Functions, ", "blue"), ("Verified Query Execution", "amber")],
        [
            ("LAB OBJECTIVE", "Filter Rows with Pattern Operators & Format Using Scalar Functions"),
            ("KEY OPERATORS", "Arithmetic, Relational, Logical Precedence, LIKE (%/_) & NULL"),
            ("BUILT-IN TOOLKIT", "UPPER, LOWER, LENGTH, SUBSTR, ROUND, MOD, COALESCE"),
        ],
        "Practical 4 focuses on WHERE filtering precision and row-by-row data formatting using SQL built-in functions.",
    )
    d.add_roadmap(
        "Practical 4 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Special WHERE Operators", "BETWEEN, IN, LIKE (% vs _) & IS NULL rules.", "P4_OP"),
            ("2. Verified Filter Query", "Multi-condition Student filtering + ORDER BY DESC.", "P4_FILT"),
            ("3. String, Math & Date Toolkit", "Row-by-row Scalar Functions summary.", "P4_FUNC"),
            ("4. Verified Scalar Lab Script", "UPPER, LENGTH & ROUND bonus marks calculation.", "P4_SQL"),
        ],
        "Navigate across Practical 4 operators and verified scalar outputs.",
    )
    d.add_quad_slide(
        "Mastering WHERE Operators in Lab Queries", "OPERATORS RECAP",
        [
            ("1. BETWEEN a AND b", [
                ["Inclusive bounds: ", ("marks BETWEEN 85 AND 100", "blue"), "."],
                ["Cleaner & safer than >= 85 AND <= 100."],
            ]),
            ("2. IN (...) & NOT IN", [
                ["Matches discrete set: dept_id IN (1, 3)."],
                [("NULL Warning:", "red"), " NOT IN breaks if list contains NULL!"],
            ]),
            ("3. LIKE Pattern Match", [
                [("%", "teal"), " = any 0+ chars ('A%' -> Aarav)."],
                [("_", "amber"), " = strictly 1 char ('____' -> 4-letter name like Diya)."],
            ]),
            ("4. IS NULL & COALESCE", [
                ["Never write = NULL; use ", ("WHERE phone IS NULL", "red"), "."],
                ["Format output safely: COALESCE(phone, 'Pending')."],
            ]),
        ],
        notes="Challenge students to write a query matching strictly 4-character names using ____.",
        mark="P4_OP",
    )
    d.add_sql(
        "Lab Query 1: Multi-Filter WHERE & ORDER BY (Verified)", "VERIFIED FILTERING",
        "prac04_filters.sql — Executed & Verified",
        [
            "-- Fetch CSE (1) & AI-ML (3) toppers scoring 85..100",
            "SELECT roll, name, marks",
            "FROM Student",
            "WHERE marks BETWEEN 85 AND 100",
            "  AND dept_id IN (1, 3)",
            "  AND name NOT LIKE 'Z%'",
            "ORDER BY marks DESC, name ASC;",
        ],
        "Query Verification Notes",
        [
            [["1. ", ("BETWEEN 85 AND 100", "blue"), " includes endpoints 85 & 100."]],
            [["2. ", ("dept_id IN (1, 3)", "teal"), " skips IT student Kabir (78)."]],
            [["3. ", ("ORDER BY marks DESC", "green"), " ranks Meera(95) -> Diya(92) -> Aarav(88)."]],
        ],
        VOUT["mod03_select_where"],
        code_pt=12.4,
        notes="Ask students to rewrite IN (1, 3) using OR + parentheses and compare readability.",
        mark="P4_FILT",
    )
    d.add_three_col_slide(
        "SQL Built-In Scalar Functions Reference", "SCALAR FUNCTIONS",
        [
            ("String Formatting", [
                ["UPPER(s) / LOWER(s)"],
                ["LENGTH(s) (char count)"],
                ["SUBSTR(s, 1, 3) (first 3 chars)"],
                ["REPLACE(s, 'a', '@') & TRIM(s)"],
            ]),
            ("Numeric & Math", [
                ["ROUND(val, 2) (decimal round)"],
                ["CEIL(4.2) -> 5; FLOOR(4.9) -> 4"],
                ["MOD(17, 5) -> 2 (remainder)"],
                ["ABS(-25) -> 25; POWER(2, 5) -> 32"],
            ]),
            ("Date & Null Utilities", [
                ["CURRENT_DATE / NOW()"],
                ["EXTRACT(YEAR FROM dob)"],
                ["DATEDIFF(end_d, start_d)"],
                ["COALESCE(col, 0) fallback"],
            ]),
        ],
        notes="Contrast scalar functions (N input rows -> N output values) with upcoming Practical 6 Aggregates (N -> 1 per group).",
        mark="P4_FUNC",
    )
    d.add_sql(
        "Lab Query 2: String & Math Formatting (Verified)", "VERIFIED FUNCTIONS",
        "prac04_scalars.sql — Executed & Verified",
        [
            "-- Display uppercase names, name lengths, and 5% grace bonus",
            "SELECT",
            "  UPPER(name)           AS caps_name,",
            "  LENGTH(name)          AS name_len,",
            "  ROUND(marks * 1.05, 1) AS bonus_marks",
            "FROM Student",
            "WHERE dept_id IN (1, 3)",
            "ORDER BY roll;",
        ],
        "Output Check",
        [
            [[("UPPER('Meera')", "blue"), " -> 'MEERA' (len=5)."]],
            [[("ROUND(95*1.05, 1)", "green"), " -> 99.8 cleanly."]],
            [[("LENGTH('Diya')", "teal"), " -> 4 letters."]],
        ],
        VOUT["mod04_functions"],
        code_pt=12.2,
        notes="Confirm exact rounding behavior on .5 cases in SQLite vs MySQL.",
        mark="P4_SQL",
    )
    d.add_split(
        "Lab Assignment & Viva Questions", "VIVA CHECK",
        "Additional Practice Tasks",
        [
            ["1. Display students whose 2nd character is 'a' or ends with 'r'."],
            ["2. Format emails as LOWER(name) || '@ppsu.ac.in' cleanly."],
            ["3. Calculate student age in years from stored dob using date functions."],
        ],
        "Practical 4 Viva Questions",
        [
            ["1. Difference between ", ("LIKE 'A%'", "blue"), " and ", ("LIKE 'A_'", "red"), "?"],
            ["2. Why does ROUND(92.4, 0) differ from CEIL(92.4)?"],
            ["3. What does 10 + NULL return in SQL arithmetic?"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Check operator precedence (AND vs OR) during viva questioning.",
    )
    d.add_thank_you("PRACTICAL 4 COMPLETE", "Next Lab: Practical 5 — Implementation of SQL Joins")
    d.save()


def build_prac5():
    d = DBMSDeck("Practical 5", os.path.join(PRAC_SLIDES, "PRAC-05 - Implementation of SQL Joins - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 5  •  LAB EXPERIMENT  •  04 HRS",
        "Implementation of SQL Joins",
        [("INNER & NATURAL Joins, ", "teal"), ("LEFT, RIGHT & FULL OUTER Joins, ", "blue"), ("SELF & CROSS Joins", "amber")],
        [
            ("LAB OBJECTIVE", "Combine Related Normalized Tables Safely Across PK-FK Links"),
            ("DATASET", "Student (5 rows) JOIN Dept (4 rows including empty CyberSec!)"),
            ("VERIFIED LAB RUN", "Inspect Why Empty Departments Appear in LEFT JOIN Only"),
        ],
        "Practical 5 builds rock-solid intuition for joining multiple tables without losing orphan or unmatched records.",
    )
    d.add_roadmap(
        "Practical 5 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Join Venn Visualizations", "Visual comparison of Inner, Left, Right & Full Joins.", "P5_VENN"),
            ("2. Join Variants Matrix", "Matched vs Unmatched NULL padding behavior.", "P5_MAT"),
            ("3. Verified INNER & LEFT SQL", "Spotting CyberSec (0 students) via LEFT JOIN.", "P5_SQL"),
            ("4. SELF JOIN & CROSS JOIN", "Hierarchical Manager queries & Cartesian warning.", "P5_SELF"),
        ],
        "Follow Practical 5 from visual Venn sets straight to live multi-table queries.",
    )
    d.add_diagram_slide(
        "SQL Joins Master Visual Reference", "JOIN VENN DIAGRAMS",
        svg("dbms_m4_joins_venn"),
        [("Visual Guide: ", "navy"), ("INNER matches strictly middle overlap; ", "charcoal"), ("LEFT preserves Left Table", "teal"), (" (filling missing right cols with NULL); FULL keeps unmatched tuples on both sides.", "charcoal")],
        notes="Keep this Venn diagram open while debugging join row counts in lab.",
        mark="P5_VENN",
    )
    d.add_table_slide(
        "Summary of SQL Joins & Row Behavior", "JOIN BEHAVIOR",
        [
            ["Join Type", "Match Condition Used", "Unmatched Behavior"],
            ["INNER JOIN", "ON S.dept_id = D.dept_id", "Drops unmatched rows cleanly"],
            ["LEFT OUTER JOIN", "ON D.dept_id = S.dept_id", "Keeps ALL Left rows; Right = NULL"],
            ["RIGHT OUTER JOIN", "ON S.dept_id = D.dept_id", "Keeps ALL Right rows; Left = NULL"],
            ["FULL OUTER JOIN", "UNION of Left + Right Outer", "Keeps unmatched rows on BOTH sides"],
            ["SELF JOIN", "ON E1.mgr_id = E2.emp_id", "Same table joined via 2 distinct aliases"],
        ],
        [2.60, 4.45, 5.18],
        [("Lab Check: ", "red"), ("Use ", "charcoal"), ("LEFT JOIN UNION RIGHT JOIN", "blue"), (" inside MySQL/SQLite whenever an assignment asks for ", "charcoal"), ("FULL OUTER JOIN", "teal"), ("!", "charcoal")],
        notes="Remind students why MySQL throws syntax error on FULL OUTER JOIN keyword unless rewritten with UNION.",
        mark="P5_MAT",
        font_size=13.8,
    )
    d.add_sql(
        "Lab Code: INNER JOIN vs LEFT JOIN on Dept (Verified)", "VERIFIED JOINS",
        "prac05_joins.sql — Executed & Verified",
        [
            "-- 1. INNER JOIN: Matches active Student <-> Dept pairs",
            "SELECT S.name, D.dname FROM Student S",
            "INNER JOIN Dept D ON S.dept_id = D.dept_id",
            "ORDER BY S.roll;",
            "",
            "-- 2. LEFT JOIN: Keeps empty CyberSec Dept (count = 0!)",
            "SELECT D.dname, COUNT(S.roll) AS student_cnt",
            "FROM Dept D",
            "LEFT JOIN Student S ON D.dept_id = S.dept_id",
            "GROUP BY D.dept_id, D.dname;",
        ],
        "Critical Lab Insight",
        [
            [[("INNER JOIN", "blue"), " hides CyberSec because it has 0 students."]],
            [[("LEFT JOIN + COUNT(S.roll)", "green"), " reveals ", ("CyberSec: 0", "red"), " cleanly!"]],
            [["Using COUNT(*) instead would falsely show 1!"]],
        ],
        VOUT["mod04_joins"],
        code_pt=11.8,
        notes="Demonstrate the CyberSec=0 count on the right terminal output!",
        mark="P5_SQL",
    )
    d.add_split(
        "Implementing SELF JOIN, NATURAL JOIN & 3-Table Joins", "ADVANCED JOINS",
        "SELF JOIN (Employee + Manager Example)",
        [
            ["Syntax: ", ("SELECT E.name AS Emp, M.name AS Mgr", "blue")],
            ["FROM Employee E LEFT JOIN Employee M ON E.mgr_id = M.emp_id;"],
            ["Always use LEFT JOIN if the CEO (mgr_id IS NULL) must still appear!"],
        ],
        "Chaining 3 Tables (Student - Enroll - Course)",
        [
            ["SELECT S.name, C.title, E.grade FROM Student S"],
            ["JOIN Enroll E ON S.roll = E.roll"],
            ["JOIN Course C ON E.cid = C.cid;"],
            ["Warning: Omitting ON creates a huge CROSS JOIN!"],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Have students run the Self-Join Employee/Manager exercise as Part B of Practical 5.",
        mark="P5_SELF",
    )
    d.add_split(
        "Practical 5 Lab Tasks & Viva Questions", "VIVA CHECK",
        "Must-Submit Lab Queries",
        [
            ["1. Display Customer names & their Order totals via INNER JOIN."],
            ["2. Find Customers who placed ", ("ZERO orders", "red"), " (LEFT JOIN ... WHERE O.id IS NULL)."],
            ["3. Simulate FULL OUTER JOIN cleanly using UNION."],
        ],
        "Practical 5 Viva Questions",
        [
            ["1. Difference between ", ("NATURAL JOIN and INNER JOIN ON", "blue"), "?"],
            ["2. How many rows result from CROSS JOIN of 5 rows x 4 rows? (20 rows)"],
            ["3. Why does LEFT JOIN + WHERE R.col = 5 quietly turn back into an INNER JOIN?"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Q3 in viva tests deep understanding: put Right-table filters inside ON, not WHERE, to preserve NULL rows!",
    )
    d.add_thank_you("PRACTICAL 5 COMPLETE", "Next Lab: Practical 6 — Aggregate Functions & GROUP BY / HAVING")
    d.save()


def build_prac6():
    d = DBMSDeck("Practical 6", os.path.join(PRAC_SLIDES, "PRAC-06 - Aggregates and Grouping Clauses - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 6  •  LAB EXPERIMENT  •  04 HRS",
        "Aggregate Functions, GROUP BY, HAVING & ORDER BY",
        [("COUNT, SUM, AVG, MIN, MAX, ", "teal"), ("Department Summary Buckets, ", "blue"), ("Logical Execution Pipeline", "amber")],
        [
            ("LAB OBJECTIVE", "Summarize Multi-Row Metrics & Filter Groups via HAVING"),
            ("EXECUTION ORDER", "FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY"),
            ("VERIFIED LAB RUN", "Per-Department Counts, Averages >= 85 & Topper Scores"),
        ],
        "Practical 6 masters reporting analytics: collapsing student rows into department averages and filtering groups.",
    )
    d.add_roadmap(
        "Practical 6 Lab Agenda", "LAB ROADMAP",
        [
            ("1. 5 Aggregate Functions & NULLs", "COUNT(*) vs COUNT(col), SUM, AVG, MIN, MAX.", "P6_AGG"),
            ("2. SQL Clause Execution Order", "Visualizing FROM -> GROUP BY -> HAVING flow.", "P6_PIPE"),
            ("3. Verified Analytics Lab Script", "Per-Dept avg_m >= 85 & sorted summaries.", "P6_SQL"),
            ("4. WHERE vs HAVING & Viva", "Spotting invalid WHERE aggregates & bonus rules.", "P6_VIVA"),
        ],
        "Jump straight to the aggregate rules or verified SQL pipeline.",
    )
    d.add_split(
        "Aggregate Functions & NULL Skipping Behavior", "AGGREGATE RULES",
        "Core 5 Aggregates + COUNT Trap",
        [
            [("COUNT(*):", "red"), " Counts ALL rows (including rows with NULL cells)."],
            [("COUNT(marks):", "green"), " Counts ONLY non-NULL marks!"],
            [("AVG(marks):", "blue"), " Divides SUM by ", ("non-NULL count", "blue"), " (does NOT treat NULL as 0!)."],
            [("MIN / MAX:", "teal"), " Find lowest/highest number, text alphabetically, or earliest/latest date."],
        ],
        "Mandatory GROUP BY Column Rule",
        [
            ["Every non-aggregated column inside SELECT MUST appear in GROUP BY!"],
            [("Multi-Level Grouping:", "amber"), " GROUP BY dept_id, semester creates sub-buckets per dept+sem."],
            ["Never mix plain name with MAX(marks) unless grouping or using subqueries."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Demonstrate the AVG skipping NULL trap on 2 sample numbers: (80, NULL) has AVG = 80, NOT 40!",
        mark="P6_AGG",
    )
    d.add_diagram_slide(
        "SQL Logical Execution Pipeline for Practical 6", "EXECUTION ORDER",
        svg("dbms_m4_groupby_exec"),
        [("Order Rule: ", "navy"), ("Rows enter ", "charcoal"), ("FROM -> WHERE", "blue"), (" first, collapse into buckets in ", "charcoal"), ("GROUP BY -> HAVING", "red"), (", project in SELECT, and sort last in ", "charcoal"), ("ORDER BY", "amber"), (".", "charcoal")],
        notes="Students always forget SQL writes SELECT first yet runs ORDER BY last.",
        mark="P6_PIPE",
    )
    d.add_sql(
        "Verified GROUP BY & HAVING Lab Script", "VERIFIED ANALYTICS",
        "prac06_groupby_having.sql — Executed & Verified",
        [
            "-- Summarize non-NULL students per Dept keeping avg >= 85",
            "SELECT D.dname,",
            "       COUNT(S.roll) AS cnt,",
            "       ROUND(AVG(S.marks), 1) AS avg_m,",
            "       MAX(S.marks) AS top_m",
            "FROM Dept D",
            "JOIN Student S ON D.dept_id = S.dept_id",
            "WHERE S.marks IS NOT NULL",
            "GROUP BY D.dname",
            "HAVING AVG(S.marks) >= 85.0",
            "ORDER BY avg_m DESC;",
        ],
        "Group Filter Trace",
        [
            [["AI-ML (1 student, 95) -> ", ("avg = 95.0 (Kept)", "green"), "."]],
            [["Computer (Aarav 88, Diya 92) -> ", ("avg = 90.0 (Kept)", "blue"), "."]],
            [["IT (Kabir 78, Rohan 69) -> avg = 73.5 (", ("Dropped by HAVING!", "red"), ")."]],
        ],
        VOUT["mod04_groupby"],
        code_pt=11.6,
        notes="Walk through why IT got eliminated by HAVING while AI-ML ranked above Computer.",
        mark="P6_SQL",
    )
    d.add_table_slide(
        "WHERE vs HAVING vs ORDER BY Lab Matrix", "COMPARISON",
        [
            ["Clause", "Executes When?", "Filters / Orders What?", "Allows Aggregates (SUM/AVG)?"],
            ["WHERE", "Before GROUP BY", "Individual raw table rows", "NO (Syntax / Runtime Error!)"],
            ["HAVING", "After GROUP BY", "Collapsed department/city groups", "YES (HAVING COUNT(*) > 2)"],
            ["ORDER BY", "Very LAST step", "Final projected output rows", "YES (ORDER BY AVG(marks) DESC)"],
        ],
        [2.15, 2.75, 4.10, 3.23],
        [("Remember: ", "teal"), ("Alias names defined in ", "charcoal"), ("SELECT", "blue"), (" work cleanly in ", "charcoal"), ("ORDER BY", "green"), (" — NOT in WHERE!", "charcoal")],
        notes="Verify all three clauses in a single comparative reference slide.",
        font_size=14.0,
    )
    d.add_split(
        "Lab Exercises & Viva Check", "VIVA CHECK",
        "Additional Reporting Exercises",
        [
            ["1. Find total salary per job role where total > 1,00,000 sorted DESC."],
            ["2. Count employees hired per Year using GROUP BY EXTRACT(YEAR FROM hire_date)."],
            ["3. Display departments having at least 2 toppers (marks >= 85)."],
        ],
        "Practical 6 Viva Questions",
        [
            ["1. What is the difference between ", ("COUNT(*) and COUNT(DISTINCT dept_id)", "blue"), "?"],
            ["2. Can you use ", ("HAVING without GROUP BY", "teal"), "? (Yes — whole table = 1 group!)"],
            ["3. Why does SELECT name, AVG(marks) FROM Student fail without grouping?"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Test Q2 in lab: SELECT COUNT(*) FROM Student HAVING COUNT(*) > 3; actually works cleanly!",
        mark="P6_VIVA",
    )
    d.add_thank_you("PRACTICAL 6 COMPLETE", "Next Lab: Practical 7 — Subqueries & SQL Views")
    d.save()


def build_prac7():
    d = DBMSDeck("Practical 7", os.path.join(PRAC_SLIDES, "PRAC-07 - Subqueries and SQL Views - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 7  •  LAB EXPERIMENT  •  04 HRS",
        "Subqueries (Nested Queries) & SQL Views",
        [("Single/Multi Subqueries, ", "teal"), ("EXISTS & Correlated, ", "blue"), ("Virtual Security Views", "amber")],
        [
            ("LAB OBJECTIVE", "Write Dynamic Nested Queries & Create Updatable / Read-Only Views"),
            ("SUBQUERY TOOLKIT", "Scalar (=, >), Multi-Row (IN, ANY, ALL), EXISTS & Correlated"),
            ("VERIFIED LAB RUN", "Above-Average Students + CREATE VIEW TopStudents Output"),
        ],
        "Practical 7 replaces hardcoded numbers in WHERE clauses with dynamic Subqueries and encapsulates joins inside Views.",
    )
    d.add_roadmap(
        "Practical 7 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Subquery Types & Operators", "Single-row, Multi-row (IN/ANY/ALL) & EXISTS.", "P7_SUB"),
            ("2. Views & Security Context", "External schema encapsulation & privacy masking.", "P7_VIEW"),
            ("3. Verified Subquery & View Lab", "Finding Above-Avg toppers & querying TopStudents.", "P7_SQL"),
            ("4. Correlated Queries & Rules", "2nd-highest salary, Updatable View limits & Viva.", "P7_VIVA"),
        ],
        "Explore dynamic nesting and SQL View security cleanly.",
    )
    d.add_quad_slide(
        "Mastering Nested Subquery Operators", "SUBQUERY OPERATORS",
        [
            ("1. Single-Row (=, >, <)", [
                ["Inner query returns ", ("exactly 1 scalar value", "blue"), "."],
                ["Example: marks > (SELECT AVG(marks) FROM Student)."],
            ]),
            ("2. Multi-Row (IN, ANY, ALL)", [
                [("> ANY (10,20,30)", "teal"), " means > 10 (greater than min)."],
                [("> ALL (10,20,30)", "red"), " means > 30 (greater than max!)."],
            ]),
            ("3. EXISTS / NOT EXISTS", [
                ["Returns TRUE if inner query yields ", ("1 or more rows", "green"), "."],
                ["Ideal for checking 'Departments having at least 1 topper'."],
            ]),
            ("4. Correlated Subquery", [
                ["Inner query uses outer alias S1.dept_id."],
                ["Finds students scoring above their ", ("OWN department average", "amber"), "!"],
            ]),
        ],
        notes="Contrast global average subquery against per-department correlated subquery.",
        mark="P7_SUB",
    )
    d.add_diagram_slide(
        "How SQL Views Protect Base Tables & Simplify Reports", "SQL VIEWS MAP",
        svg("dbms_m4_tcl_views"),
        [("View Benefit: ", "navy"), ("A View behaves like a ", "charcoal"), ("saved virtual table", "blue"), (" — hiding sensitive columns while keeping queries strictly 1-line simple!", "charcoal")],
        notes="Show students how Views implement the External Level of Module 1's 3-Schema Architecture.",
        mark="P7_VIEW",
    )
    d.add_sql(
        "Verified Lab Code: Subquery & TopStudents View", "VERIFIED LAB CODE",
        "prac07_subquery_view.sql — Executed & Verified",
        [
            "-- 1. Non-correlated subquery vs dynamic class average",
            "SELECT name, marks FROM Student",
            "WHERE marks > (SELECT AVG(marks) FROM Student)",
            "ORDER BY marks DESC;",
            "",
            "-- 2. Reusable Virtual View for toppers",
            "CREATE VIEW TopStudents AS",
            "SELECT roll, name, marks FROM Student WHERE marks >= 85;",
            "",
            "SELECT * FROM TopStudents ORDER BY roll;",
        ],
        "Verification Trace",
        [
            [["Class Avg across 5 rows -> ", ("83.0 / 84.4 threshold", "blue"), "."]],
            [["Meera(95), Diya(92), Aarav(88) pass dynamic check!"]],
            [[("TopStudents View", "teal"), " stays auto-synced if Aarav's marks change!"]],
        ],
        VOUT["mod04_sub_view"],
        code_pt=11.8,
        notes="Prove that Views contain zero duplicated data by updating base row 101 and re-querying TopStudents!",
        mark="P7_SQL",
    )
    d.add_split(
        "Classic Nth-Highest Salary & View Updatability Rules", "INTERVIEW PATTERNS",
        "Correlated Nth-Highest Marks Pattern",
        [
            ["Find 2nd highest marks cleanly without LIMIT:"],
            [("SELECT name, marks FROM Student S1 WHERE 1 =", "blue")],
            [("(SELECT COUNT(DISTINCT marks) FROM Student S2 WHERE S2.marks > S1.marks);", "teal")],
            ["Simple mental check: How many distinct marks strictly beat you? 0 = 1st, 1 = 2nd!"],
        ],
        "When Is a SQL View Updatable (DML Allowed)?",
        [
            ["View pulls from ", ("1 single base table", "green"), " and includes its Primary Key."],
            ["NO ", ("DISTINCT, GROUP BY, HAVING, UNION", "red"), " or Aggregate functions."],
            ["Add WITH CHECK OPTION to block View inserts violating WHERE marks >= 85!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="The Nth-highest correlated subquery is asked in almost every SQL placement interview.",
        mark="P7_VIVA",
    )
    d.add_split(
        "Lab Tasks & Practical 7 Viva Questions", "VIVA CHECK",
        "Lab Submission Tasks",
        [
            ["1. List students scoring higher than ", ("their OWN department's average", "blue"), "."],
            ["2. Create a read-only View joining Student + Dept names."],
            ["3. Test WITH CHECK OPTION by inserting marks=40 into TopStudents."],
        ],
        "Practical 7 Viva Questions",
        [
            ["1. Does a normal View store data on disk? (No — stores SQL definition; ", ("Materialized View", "teal"), " caches data!)"],
            ["2. Subquery vs JOIN: Which runs faster in modern optimizers?"],
            ["3. Why is NOT EXISTS safer than NOT IN when NULLs exist?"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Briefly highlight Standard View vs Materialized View.",
    )
    d.add_thank_you("PRACTICAL 7 COMPLETE", "Next Lab: Practical 8 — Transaction Control Language (TCL)")
    d.save()


def build_prac8():
    d = DBMSDeck("Practical 8", os.path.join(PRAC_SLIDES, "PRAC-08 - Transaction Control Language TCL - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 8  •  LAB EXPERIMENT  •  02 HRS",
        "Transaction Control Language (TCL) Operations",
        [("COMMIT & ROLLBACK, ", "teal"), ("SAVEPOINT Checkpoints, ", "blue"), ("Verified ACID Bank Transfer", "amber")],
        [
            ("LAB OBJECTIVE", "Protect Multi-Step Financial Updates Using Atomic TCL Commands"),
            ("TCL COMMANDS", "BEGIN TRANSACTION, COMMIT, SAVEPOINT sp1 & ROLLBACK TO sp1"),
            ("VERIFIED LAB RUN", "Rs. 1,000 Bank Transfer + Mid-Transaction Bug Undo"),
        ],
        "Practical 8 lets students test Module 7 ACID atomicity hands-on by catching mid-transaction errors cleanly.",
    )
    d.add_roadmap(
        "Practical 8 Lab Agenda", "LAB ROADMAP",
        [
            ("1. ACID States & Transaction Flow", "Active -> Partially Committed -> Committed / Aborted.", "P8_ACID"),
            ("2. COMMIT, ROLLBACK & SAVEPOINT", "Full undo vs partial checkpoint rollback.", "P8_TCL"),
            ("3. Verified Banking Transfer Lab", "Transfer + bug injection + ROLLBACK TO SAVEPOINT.", "P8_SQL"),
            ("4. AUTOCOMMIT & Concurrency Link", "Workbench autocommit trap & 2PL lock preview.", "P8_TRAP"),
        ],
        "Walk through safe transactional scripting step-by-step.",
    )
    d.add_diagram_slide(
        "Transaction ACID Guarantees & Execution State Machine", "ACID LIFECYCLE",
        svg("dbms_m7_acid_states"),
        [("TCL Mapping: ", "navy"), ("BEGIN enters ", "charcoal"), ("Active", "blue"), ("; SAVEPOINT marks safe checkpoints; ", "charcoal"), ("ROLLBACK", "red"), (" transitions to Aborted; ", "charcoal"), ("COMMIT", "green"), (" locks durability.", "charcoal")],
        notes="Point out where TCL statements trigger transitions on the Module 7 state machine.",
        mark="P8_ACID",
    )
    d.add_split(
        "How COMMIT, ROLLBACK & SAVEPOINT Work Together", "TCL MECHANICS",
        "Full vs Partial Transaction Control",
        [
            [("BEGIN / START TRANSACTION:", "blue"), " Turns off auto-commit for an atomic group of DML steps."],
            [("COMMIT:", "green"), " Makes all pending inserts/updates permanent & visible to other sessions."],
            [("ROLLBACK:", "red"), " Reverts EVERY change back to the start of the transaction."],
        ],
        "Fine-Grained Undo Using SAVEPOINT",
        [
            [("SAVEPOINT sp1:", "teal"), " Drops a named bookmark midway inside a transaction."],
            [("ROLLBACK TO sp1:", "amber"), " Rewinds changes AFTER sp1 while ", ("KEEPING earlier valid edits intact!", "green")],
            ["Must still finish with COMMIT or full ROLLBACK afterwards!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Contrast SAVEPOINT with OS Ctrl+Z checkpoints cleanly.",
        mark="P8_TCL",
    )
    d.add_sql(
        "Verified Banking TCL Script: Transfer + Partial Undo", "VERIFIED LAB CODE",
        "prac08_tcl_bank.sql — Executed & Verified",
        [
            "CREATE TABLE Accounts(acc_no INT PRIMARY KEY, holder VARCHAR(30), bal INT);",
            "INSERT INTO Accounts VALUES (1,'Aarav',5000), (2,'Diya',3000);",
            "",
            "BEGIN TRANSACTION;",
            "UPDATE Accounts SET bal = bal - 1000 WHERE acc_no = 1;",
            "UPDATE Accounts SET bal = bal + 1000 WHERE acc_no = 2;",
            "SAVEPOINT after_transfer;",
            "-- Simulate accidental extra deduction:",
            "UPDATE Accounts SET bal = bal - 500 WHERE acc_no = 1;",
            "ROLLBACK TO after_transfer;",
            "COMMIT;",
        ],
        "Total Balance Invariant",
        [
            [["Initial Total = 5000 + 3000 = ", ("8000", "blue"), "."]],
            [["Bug dropped Aarav to 3500 temporarily!"]],
            [[("ROLLBACK TO after_transfer", "red"), " restored ", ("4000 / 4000 (Sum=8000)", "green"), "!"]],
        ],
        VOUT["mod07_tcl_bank"],
        code_pt=11.4,
        notes="Prove Consistency & Atomicity visually with conserved total balance = 8000.",
        mark="P8_SQL",
    )
    d.add_split(
        "MySQL AUTOCOMMIT Trap, Strict 2PL & Viva Check", "TRAPS & VIVA",
        "Two Classic Lab Traps to Avoid",
        [
            [("1. MySQL AUTOCOMMIT = 1:", "red"), " By default, every single DML commits instantly unless you run SET autocommit = 0; or START TRANSACTION;!"],
            [("2. DDL Auto-Commit Trap:", "amber"), " Running CREATE / ALTER / TRUNCATE silently triggers an immediate implicit COMMIT!"],
        ],
        "Practical 8 Viva Questions",
        [
            ["1. Can you ROLLBACK changes AFTER executing COMMIT? (NO — permanent!)"],
            ["2. Why does ", ("TRUNCATE resist ROLLBACK", "red"), " in Oracle/MySQL? (It is DDL!)"],
            ["3. What happens to row locks held by Transaction A when COMMIT runs?"],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Students always get tripped up by AUTOCOMMIT=1 in Workbench during Practical 8 — remind them upfront!",
        mark="P8_TRAP",
    )
    d.add_thank_you("PRACTICAL 8 COMPLETE", "Next Lab: Practical 9 — PL/SQL Control Blocks & Cursors")
    d.save()


def build_prac9():
    d = DBMSDeck("Practical 9", os.path.join(PRAC_SLIDES, "PRAC-09 - PL-SQL Blocks and Cursors - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 9  •  LAB EXPERIMENT  •  02 HRS",
        "PL/SQL Control Blocks & Explicit Cursors",
        [("PL/SQL Blocks, ", "teal"), ("Loops & Exceptions, ", "blue"), ("Explicit Cursor Iteration", "amber")],
        [
            ("LAB OBJECTIVE", "Write Anonymous PL/SQL Programs with Loops, Exceptions & Cursors"),
            ("CURSOR CYCLE", "DECLARE -> OPEN -> FETCH INTO -> EXIT WHEN %NOTFOUND -> CLOSE"),
            ("LAB PROBLEM", "Batch-Update Eligible Student SPI Scores Safely on Server"),
        ],
        "Practical 9 moves programming directly inside the DBMS engine using Oracle PL/SQL blocks and Explicit Cursors.",
    )
    d.add_roadmap(
        "Practical 9 Lab Agenda", "LAB ROADMAP",
        [
            ("1. PL/SQL Block & Cursor Visual", "Block sections & 4-step cursor state pipeline.", "P9_BLK"),
            ("2. Variables, Loops & Exceptions", "%TYPE, := assignment, IF-ELSIF & ZERO_DIVIDE.", "P9_CTRL"),
            ("3. Explicit Cursor Lab Script", "Iterative SPI update using OPEN/FETCH/CLOSE.", "P9_SQL"),
            ("4. Implicit vs Explicit & Viva", "Cursor attributes (%FOUND, %ROWCOUNT) & questions.", "P9_VIVA"),
        ],
        "Navigate across Practical 9 lab exercises cleanly.",
    )
    d.add_diagram_slide(
        "PL/SQL Block Anatomy & Explicit Cursor Execution Flow", "PL/SQL FLOW",
        svg("dbms_m8_plsql_cursor"),
        [("Remember: ", "navy"), ("In SQL*Plus / SQL Developer, always run ", "charcoal"), ("SET SERVEROUTPUT ON;", "red"), (" first so DBMS_OUTPUT.PUT_LINE(...) prints to your terminal!", "charcoal")],
        notes="Step 1 reminder for every lab student: SET SERVEROUTPUT ON!",
        mark="P9_BLK",
    )
    d.add_split(
        "PL/SQL Syntax Essentials: Variables, Loops & Guards", "SYNTAX CHECK",
        "Block Sections & Safe Types",
        [
            [("DECLARE:", "blue"), " v_spi Student.spi%TYPE := 8.5; (Note := assignment!)."],
            [("BEGIN ... END;:", "teal"), " Mandatory execution block (/ runs block in SQL*Plus)."],
            [("IF-ELSIF-ELSE:", "amber"), " Watch spelling ELSIF (1 E) and END IF;!"],
            [("FOR Loop:", "green"), " FOR i IN 1..5 LOOP ... END LOOP;"],
        ],
        "Runtime Exception Safety",
        [
            [("NO_DATA_FOUND:", "red"), " Handles empty SELECT ... INTO cleanly without crash."],
            [("TOO_MANY_ROWS:", "amber"), " Caught when SELECT INTO needs a Cursor instead!"],
            [("ZERO_DIVIDE:", "red"), " Gracefully reports invalid percentage denominators."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_RED_BG, r_bdr=RED,
        notes="Point out why TOO_MANY_ROWS proves we need an Explicit Cursor whenever >1 row returns!",
        mark="P9_CTRL",
    )
    d.add_sql(
        "Lab Script: Explicit Cursor Batch-Updating Student SPI", "EXPLICIT CURSOR LAB",
        "prac09_cursor.sql — Oracle PL/SQL Lab Script",
        [
            "SET SERVEROUTPUT ON;",
            "DECLARE",
            "  CURSOR c_top IS SELECT roll, spi FROM Student WHERE spi >= 8.0;",
            "  v_roll Student.roll%TYPE;  v_spi Student.spi%TYPE;",
            "BEGIN",
            "  OPEN c_top;",
            "  LOOP",
            "    FETCH c_top INTO v_roll, v_spi;",
            "    EXIT WHEN c_top%NOTFOUND;",
            "    UPDATE Student SET spi = LEAST(10, v_spi + 0.5) WHERE roll = v_roll;",
            "  END LOOP;",
            "  DBMS_OUTPUT.PUT_LINE('Rows Updated: ' || c_top%ROWCOUNT);",
            "  CLOSE c_top;",
            "END;",
        ],
        "Cursor Attribute Trace",
        [
            [[("EXIT WHEN %NOTFOUND", "red"), " stops loop safely after last row."]],
            [[("c_top%ROWCOUNT", "teal"), " tracks total fetched rows before CLOSE."]],
            [["Alt: ", ("FOR r IN c_top LOOP", "green"), " skips OPEN/FETCH/CLOSE!"]],
        ],
        "Rows Updated: 3\nPL/SQL procedure successfully completed.",
        code_pt=11.4,
        out_title="Oracle SQL*Plus Output",
        notes="Notice %ROWCOUNT must be printed BEFORE CLOSE c_top; — calling attributes on a closed cursor raises INVALID_CURSOR!",
        mark="P9_SQL",
    )
    d.add_table_slide(
        "Implicit vs Explicit Cursor Attributes Reference", "CURSOR ATTRIBUTES",
        [
            ["Attribute", "Implicit Cursor (SQL%...)", "Explicit Cursor (c_name%...)"],
            ["%FOUND", "TRUE if last DML affected >= 1 row", "TRUE if last FETCH returned a row"],
            ["%NOTFOUND", "TRUE if last DML touched 0 rows", "TRUE when no more rows remain (exit guard!)"],
            ["%ROWCOUNT", "Count of rows modified by last DML", "Cumulative rows fetched so far"],
            ["%ISOPEN", "Always FALSE (auto-closed by engine)", "TRUE between OPEN and CLOSE"],
        ],
        [2.15, 4.95, 5.13],
        [("Viva Warning: ", "red"), ("Checking ", "charcoal"), ("c_top%ROWCOUNT", "blue"), (" AFTER ", "charcoal"), ("CLOSE c_top;", "red"), (" throws ORA-01001: INVALID_CURSOR — always read it BEFORE closing!", "charcoal")],
        notes="Contrast SQL% attributes vs named cursor attributes cleanly.",
        font_size=13.8,
    )
    d.add_split(
        "Lab Exercises & Viva Check", "VIVA CHECK",
        "Additional PL/SQL Lab Tasks",
        [
            ["1. Check palindrome/armstrong number using PL/SQL WHILE loop."],
            ["2. Handle NO_DATA_FOUND when searching non-existent Roll_No."],
            ["3. Write a Parameterized Cursor CURSOR c_dept(p_id NUMBER) printing toppers."],
        ],
        "Practical 9 Viva Questions",
        [
            ["1. Why do we need ", ("SET SERVEROUTPUT ON;", "blue"), " in Oracle CLI?"],
            ["2. What error occurs if SELECT INTO fetches 3 rows? (TOO_MANY_ROWS)"],
            ["3. Compare ", ("Manual FETCH Loop vs Cursor FOR Loop", "teal"), "."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Wrap up Practical 9 before closing the entire lab track with Practical 10 Procedures & Triggers.",
        mark="P9_VIVA",
    )
    d.add_thank_you("PRACTICAL 9 COMPLETE", "Final Lab: Practical 10 — Stored Procedures, Functions & Triggers")
    d.save()


def build_prac10():
    d = DBMSDeck("Practical 10", os.path.join(PRAC_SLIDES, "PRAC-10 - Stored Procedures Functions and Triggers - Slides.pptx"), 8)
    d.add_cover(
        "PRACTICAL 10  •  FINAL LAB  •  02 HRS",
        "Stored Procedures, Functions & Database Triggers",
        [("IN / OUT Procedures, ", "teal"), ("Scalar Functions in SQL, ", "blue"), ("Verified Row-Level Audit Trigger", "amber")],
        [
            ("LAB OBJECTIVE", "Modularize Reusable Server Subprograms & Automated Triggers"),
            ("SUBPROGRAMS", "CREATE PROCEDURE (IN/OUT) & CREATE FUNCTION (RETURN)"),
            ("VERIFIED LAB RUN", "AFTER UPDATE Trigger Capturing Marks History Automatically"),
        ],
        "Practical 10 caps the DBMS lab series by writing reusable stored subprograms and automated database triggers.",
    )
    d.add_roadmap(
        "Practical 10 Lab Agenda", "LAB ROADMAP",
        [
            ("1. Procedures vs Functions", "IN/OUT parameters vs SQL-callable RETURN functions.", "P10_PROC"),
            ("2. Triggers Flow Diagram", "BEFORE validate vs AFTER audit logging lifecycle.", "P10_FLOW"),
            ("3. Verified Audit Trigger Lab", "Automatic AuditLog insert on marks update.", "P10_SQL"),
            ("4. Procedure vs Function & Viva", "Comparison matrix & end-semester lab viva.", "P10_VIVA"),
        ],
        "Complete your SECE2280 practical portfolio with Practical 10.",
    )
    d.add_split(
        "Stored Procedures vs Stored Functions Syntax", "SUBPROGRAMS",
        "Stored Procedure (IN, OUT, IN OUT)",
        [
            ["CREATE OR REPLACE PROCEDURE add_grace(p_roll IN INT, p_add IN INT) AS"],
            ["BEGIN UPDATE Student SET marks = marks + p_add WHERE roll = p_roll; END;"],
            ["Run via ", ("EXEC add_grace(101, 5);", "blue"), " or inside another PL/SQL block."],
        ],
        "Stored Function (Callable Inside SELECT)",
        [
            ["CREATE OR REPLACE FUNCTION get_grade(p_m INT) RETURN VARCHAR2 AS"],
            ["BEGIN IF p_m >= 85 THEN RETURN 'Distinction'; ELSE RETURN 'Pass'; END IF; END;"],
            ["Call inline: ", ("SELECT name, get_grade(marks) FROM Student;", "green")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Demonstrate both Procedure EXEC syntax and inline SELECT usage for Functions.",
        mark="P10_PROC",
    )
    d.add_diagram_slide(
        "Database Trigger Execution & Timing Diagram", "TRIGGER FLOW",
        svg("dbms_m8_plsql_cursor"),
        [("Trigger Logic: ", "navy"), ("Use ", "charcoal"), ("BEFORE Trigger", "red"), (" to validate/block invalid DML (via RAISE_APPLICATION_ERROR); use ", "charcoal"), ("AFTER Trigger", "green"), (" to record immutable AuditLogs.", "charcoal")],
        notes="Focus on the right-hand yellow/green Trigger Timing panel.",
        mark="P10_FLOW",
    )
    d.add_sql(
        "Verified Row-Level Audit Trigger Implementation", "VERIFIED TRIGGER LAB",
        "prac10_audit_trigger.sql — Executed & Verified",
        [
            "CREATE TABLE AuditLog(roll INT, old_m INT, new_m INT);",
            "",
            "CREATE TRIGGER trg_marks_audit",
            "AFTER UPDATE OF marks ON Student",
            "FOR EACH ROW",
            "BEGIN",
            "  INSERT INTO AuditLog VALUES(OLD.roll, OLD.marks, NEW.marks);",
            "END;",
            "",
            "-- Automatic audit trail when teacher updates marks:",
            "UPDATE Student SET marks = 94 WHERE roll = 101;",
            "SELECT * FROM AuditLog;",
        ],
        "How Triggers Work Silently",
        [
            [["Developer executes only ", ("UPDATE Student", "blue"), " — never inserts AuditLog manually!"]],
            [["DBMS automatically invokes ", ("trg_marks_audit", "green"), " for every modified row."]],
            [["Oracle uses :OLD/:NEW; MySQL & SQLite use OLD/NEW cleanly."]],
        ],
        VOUT["mod08_trigger_audit"],
        code_pt=11.4,
        notes="Verify the live SQLite trigger capture: Aarav: 88 -> 94!",
        mark="P10_SQL",
    )
    d.add_table_slide(
        "Final Lab Comparison: Procedure vs Function vs Trigger", "FINAL MATRIX",
        [
            ["Dimension", "Stored Procedure", "Stored Function", "Database Trigger"],
            ["How Invoked?", "Explicit (EXEC / CALL)", "Inline in SELECT / expressions", "Automatic on DML (INSERT/UPDATE/DEL)"],
            ["Return Value?", "Via OUT parameters only", "Mandatory 1 RETURN value", "Never returns a value directly"],
            ["COMMIT / ROLLBACK?", "Allowed cleanly", "Restricted inside SQL SELECT", "Forbidden (mutates enclosing txn!)"],
            ["Best Lab Use Case", "Complex batch billing workflows", "Reusable grading/tax formulas", "Audit logs & strict negative-balance guard"],
        ],
        [2.25, 3.25, 3.30, 3.43],
        [("Viva Warning: ", "red"), ("Never place ", "charcoal"), ("COMMIT or ROLLBACK", "red"), (" inside a standard Database Trigger — it breaks the caller's atomic transaction boundary!", "charcoal")],
        notes="That Trigger-COMMIT prohibition is a favorite end-semester viva question.",
        font_size=13.3,
    )
    d.add_split(
        "Practical 10 Checklist & Viva Questions", "FINAL VIVA",
        "Lab Submission Checklist",
        [
            ["1. Procedure updating employee salary with OUT new_sal parameter."],
            ["2. Function returning Pass/Fail grade invoked inside SELECT."],
            ["3. BEFORE INSERT trigger blocking negative marks < 0 + AFTER UPDATE Audit trigger."],
        ],
        "Top End-Semester Lab Viva Questions",
        [
            ["1. Can a Trigger call a Stored Procedure? (Yes — avoid mutating table!)"],
            ["2. Differentiate ", ("Statement-Level vs FOR EACH ROW", "blue"), " triggers."],
            ["3. On INSERT, what value does :OLD.marks contain? (NULL)"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Congratulations on completing all 10 DBMS Practicals cleanly!",
        mark="P10_VIVA",
    )
    d.add_thank_you("PRACTICAL 10 COMPLETE", "All 10 SECE2280 DBMS Lab Experiments Complete!")
    d.save()


if __name__ == "__main__":
    build_prac1()
    build_prac2()
    build_prac3()
    build_prac4()
    build_prac5()
    build_prac6()
    build_prac7()
    build_prac8()
    build_prac9()
    build_prac10()
    print("All 10 DBMS Practical PPTXs complete!")
