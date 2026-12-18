"""Build SECE2280 DBMS Lecture PPTXs + A4 Notes PDFs for Modules 1 to 4."""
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
from dbms_engine import DBMSDeck, build_dbms_notes_pdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SVG_DIR = os.path.join(ROOT, "temp", "dbms_svgs")
TEMP_DIR = os.path.join(ROOT, "temp")
LEC_SLIDES = os.path.join(ROOT, "output", "DBMS", "Lecture", "Slides")
LEC_NOTES = os.path.join(ROOT, "output", "DBMS", "Lecture", "PDFs")

AMBER = RGBColor(180, 83, 9)
RED = RGBColor(196, 20, 20)

with open(os.path.join(TEMP_DIR, "dbms_verified_outputs.json"), encoding="utf-8") as _f:
    VOUT = json.load(_f)


def svg(name: str) -> str:
    return os.path.join(SVG_DIR, f"{name}.png")


# ==============================================================================
# MODULE 1: INTRODUCTION TO DBMS (04 Hrs | 10%)
# ==============================================================================
def build_mod1():
    d = DBMSDeck(
        "Module 1",
        os.path.join(LEC_SLIDES, "MOD-01 - Introduction to DBMS - Slides.pptx"),
        19,
    )
    d.add_cover(
        "MODULE 1  •  FOUNDATIONS  •  04 HRS | 10%",
        "Introduction to Database Management Systems",
        [("Data to DBMS, ", "teal"), ("File System vs DBMS, ", "blue"), ("3-Schema & Users", "amber")],
        [
            ("COURSE & SYLLABUS", "SECE2280 – Database Management System (Mod 1)"),
            ("CORE ARCHITECTURE", "1/2/3-Tier Stack, 3-Schema & Data Independence"),
            ("OUTCOME TARGET", "Compare File Systems vs DBMS & Map User/DBA Roles"),
        ],
        "Welcome to Module 1 of DBMS. We start from real-world data bottlenecks and build up to enterprise 3-schema architecture.",
    )
    d.add_roadmap(
        "Module 1 Learning Roadmap", "MODULE 1 OUTLINE",
        [
            ("1. Data, Info & DBMS Apps", "Why modern banking, UPI, and university portals run on DBMS.", "M1_INTRO"),
            ("2. File System vs DBMS", "Overcoming redundancy, inconsistency, and security gaps.", "M1_FS"),
            ("3. DBMS System Internals", "Query Processor, Storage Manager, and buffer pipelines.", "M1_ARCH"),
            ("4. 1/2/3-Tier & 3-Schema", "External, Conceptual, Internal levels & Data Independence.", "M1_TIER"),
            ("5. Data Models & Schemas", "Instances vs Schemas across Relational, E-R & NoSQL.", "M1_MODELS"),
            ("6. Database Users & DBA", "Naive, Application, Sophisticated users & DBA duties.", "M1_USERS"),
        ],
        "Use this clickable roadmap to jump directly to any Module 1 topic during lectures or revision.",
    )
    d.add_story_hero_slide(
        "Why UPI & IRCTC Need a DBMS (Real-Life Hook)", "INTUITION FIRST",
        "The Last-Seat Dilemma: Why Plain Files Collapse at Scale",
        [
            "Imagine ", ("60,000 passengers", "red"), " trying to book ", ("Seat 42A", "teal"),
            " on the same train at 10:00 AM. If two booking clerks open a shared ", ("Excel or text file", "blue"),
            " simultaneously, both see Seat 42A free and sell the ", ("same seat twice!", "red"),
            " A ", ("DBMS", "green"), " enforces locks, ACID transactions, and instant crash recovery so zero tickets collide.",
        ],
        [
            ("1. Concurrency Control", [[("Locks", "teal"), " ensure only one user modifies a seat at a time."]]),
            ("2. Zero Redundancy", [[("Single source of truth", "blue"), " links user, train, and payment IDs."]]),
            ("3. 24x7 Crash Safety", [[("Write-Ahead Logs", "green"), " recover unpaid states after power loss."]]),
        ],
        notes="Open the lecture with the IRCTC 10 AM Tatkal booking scenario so every student instantly grasps concurrency and integrity.",
        mark="M1_INTRO",
    )
    d.add_quad_slide(
        "Data, Information, Database & DBMS Basics", "CORE CONCEPTS",
        [
            ("1. Data vs Information", [
                [("Data:", "red"), " Raw unorganized facts (e.g., 88, 92, 'CSE')."],
                [("Information:", "teal"), " Processed data with meaning (Avg = 90.0)."],
                ["Every dashboard converts raw ", ("data", "blue"), " into actionable ", ("information", "green"), "."],
            ]),
            ("2. Database", [
                ["An ", ("organized collection", "blue"), " of interrelated data stored electronically."],
                ["Models real-world entities (Students, Courses, Orders) cleanly."],
                ["Can be accessed, managed, and updated systematically."],
            ]),
            ("3. DBMS Software", [
                ["Software system to ", ("Define, Create, Query & Control", "teal"), " a database."],
                ["Acts as an ", ("intelligent interface", "navy"), " between apps and raw disk files."],
                ["Examples: ", ("MySQL, Oracle, PostgreSQL, SQL Server", "amber"), "."],
            ]),
            ("4. Schema vs Instance", [
                [("Schema:", "red"), " Overall logical design/blueprint (rarely changes)."],
                [("Instance:", "green"), " Snapshot of actual rows at a ", ("specific moment", "green"), "."],
                ["Analogy: Schema = class declaration; Instance = runtime object."],
            ]),
        ],
        notes="Clarify the classic exam distinction between Schema (blueprint) and Instance (current snapshot of data).",
    )
    d.add_three_col_slide(
        "Real-World Applications of DBMS", "INDUSTRY USE CASES",
        [
            ("Banking & FinTech (UPI)", [
                ["Tracks ", ("millions of accounts", "blue"), ", loans & NEFT/UPI transfers."],
                ["Guarantees ", ("ACID atomicity", "red"), " so debits & credits never diverge."],
                ["Instant fraud detection and audit compliance logs."],
            ]),
            ("Airlines, Rail & E-Commerce", [
                ["IRCTC, Amazon & Flipkart manage ", ("real-time inventory", "teal"), "."],
                ["Matches dynamic pricing, seat maps, and order history."],
                ["Handles ", ("concurrent shoppers", "teal"), " during flash sales safely."],
            ]),
            ("Universities & Hospitals", [
                ["PPSU ERP stores ", ("attendance, grades, fees", "amber"), " & timetables."],
                ["Hospitals maintain patient EHR, lab reports & billing."],
                ["Telecom operators bill billions of call/data CDR records."],
            ]),
        ],
        notes="Give concrete PPSU ERP and UPI examples that engineering students interact with every day.",
    )
    d.add_split(
        "Purpose of DBMS & Problems in File Systems", "MOTIVATION",
        "Drawbacks of Traditional File Systems",
        [
            [("Data Redundancy:", "red"), " Same student address duplicated across Hostel, Exam & Library files."],
            [("Data Inconsistency:", "red"), " Updating one file leaves stale phone numbers in others."],
            [("Difficulty Accessing Data:", "blue"), " Every new report needs a brand-new C/Python parser."],
            [("Integrity & Atomicity Gaps:", "amber"), " No automatic rollback if crash happens mid-transfer."],
            [("Poor Concurrent Access & Security:", "red"), " Coarse OS file locks cannot protect column-level access."],
        ],
        "How DBMS Solves Every Drawback",
        [
            [("Centralized Repository:", "teal"), " Store each fact once and reference via Foreign Keys."],
            [("Declarative SQL Queries:", "blue"), " Ask WHAT you want without writing file loops."],
            [("Constraint Enforcement:", "green"), " Rejects negative balances or duplicate IDs automatically."],
            [("ACID & Recovery Logs:", "green"), " Guarantees All-or-Nothing updates under power failure."],
            [("Role-Based Security:", "teal"), " Fine-grained row/view privileges per user."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Connect each file-system failure directly to the DBMS feature engineered to fix it.",
        mark="M1_FS",
    )
    d.add_diagram_slide(
        "Visual Comparison: File System vs DBMS", "ARCHITECTURE VIEW",
        svg("dbms_m1_files_vs_dbms"),
        [("Key Takeaway: ", "navy"), ("File Systems tie every program directly to rigid physical files, whereas a ", "charcoal"), ("DBMS centralizes schema, concurrency locks, and security checks", "teal"), (" cleanly in one engine.", "charcoal")],
        notes="Trace how separate departmental files cause duplication, while the central DBMS coordinates multiple client apps safely.",
    )
    d.add_table_slide(
        "Head-to-Head: File System vs DBMS", "COMPARISON MATRIX",
        [
            ["Parameter", "Traditional File System", "Database Management System (DBMS)"],
            ["Data Redundancy", "High — same facts repeated across files", "Low — normalized & linked via keys"],
            ["Data Consistency", "Poor — partial updates leave mismatches", "High — single update reflects everywhere"],
            ["Concurrent Access", "Weak — entire file locked at once", "Strong — row/tuple-level locking & isolation"],
            ["Security & Views", "Basic OS folder permissions only", "Fine-grained SQL GRANT, Views & roles"],
            ["Crash Recovery", "No built-in undo/redo log mechanism", "Automated log-based ACID crash recovery"],
            ["Best Fit", "Small static config or single-user logs", "Multi-user banking, ERP, web & AI apps"],
        ],
        [2.40, 4.75, 5.08],
        [("Exam Tip: ", "red"), ("Always mention ", "charcoal"), ("Redundancy, Inconsistency, Concurrency & Crash Recovery", "blue"), (" when comparing File Systems vs DBMS.", "charcoal")],
        notes="Walk students through all 6 parameters commonly asked in 5-mark university exam questions.",
        font_size=14.0,
    )
    d.add_split(
        "Advantages & Limitations of DBMS", "TRADEOFFS",
        "Key Advantages of DBMS",
        [
            [("Controlled Redundancy:", "green"), " Saves disk space and stops contradictory duplicates."],
            [("Data Independence:", "teal"), " App code survives disk storage or column changes."],
            [("Faster App Development:", "blue"), " Built-in indexing, joins & query optimizer."],
            [("Backup & Recovery:", "green"), " Automated point-in-time recovery after disk faults."],
            [("Enforced Standards & Sharing:", "teal"), " Multi-user portals share consistent schemas."],
        ],
        "Practical Limitations (When to Think Twice)",
        [
            [("High Licensing & Hardware Cost:", "red"), " Enterprise Oracle/SQL Server needs strong RAM & CPU."],
            [("System Complexity:", "amber"), " Requires trained DBAs for tuning, backups & security."],
            [("Single Point of Failure Risk:", "red"), " Must configure replicas/clusters for high availability."],
            [("Higher Runtime Overhead:", "blue"), " Logging & locking slow tiny embedded sensor scripts."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Remind students that SQLite/JSON files fit tiny apps, while enterprise portals need full client-server DBMS.",
    )
    d.add_split(
        "Database System Architecture Internals", "ENGINE COMPONENTS",
        "1. Query Processor Components",
        [
            [("DDL Interpreter:", "blue"), " Translates CREATE/ALTER into Data Dictionary metadata."],
            [("DML Compiler:", "teal"), " Parses SQL into low-level relational algebra instructions."],
            [("Query Optimizer:", "red"), " Picks the fastest execution plan (index vs full scan)."],
            [("Evaluation Engine:", "green"), " Executes chosen physical plan step by step."],
        ],
        "2. Storage Manager Components",
        [
            [("Authorization & Integrity Mgr:", "blue"), " Checks user rights & CHECK/FK rules."],
            [("Transaction Manager:", "red"), " Ensures ACID atomicity & isolation locks."],
            [("File Manager:", "teal"), " Allocates disk blocks and B+ Tree index pages."],
            [("Buffer Manager:", "amber"), " Caches hot disk pages in RAM for microsecond reads."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Explain Korth's two-half engine: Query Processor (top brain) and Storage Manager (disk/memory muscle).",
        mark="M1_ARCH",
    )
    d.add_three_col_slide(
        "1-Tier, 2-Tier & 3-Tier DBMS Architectures", "DEPLOYMENT TIERS",
        [
            ("1-Tier Architecture", [
                ["Client, app logic & DBMS run on the ", ("same machine", "blue"), "."],
                ["Direct SQL access with zero network hop."],
                ["Use Case: ", ("Developer local SQLite/MySQL lab", "teal"), " testing."],
            ]),
            ("2-Tier (Client-Server)", [
                ["Client app sends SQL directly via ", ("ODBC / JDBC", "teal"), " to DB server."],
                ["Faster setup for small office/desktop tools."],
                ["Drawback: ", ("Poor scalability", "red"), " when 10,000 users connect directly."],
            ]),
            ("3-Tier (Web / Cloud Standard)", [
                ["Adds an ", ("Application Server", "amber"), " layer between browser & DB."],
                ["Client -> Web API -> DBMS (no raw DB exposure!)."],
                ["Powers ", ("IRCTC, Amazon, PPSU Portal", "green"), " securely."],
            ]),
        ],
        notes="Point out why modern web/mobile apps always use 3-tier architecture for security and connection pooling.",
        mark="M1_TIER",
    )
    d.add_diagram_slide(
        "ANSI/SPARC Three-Schema Architecture", "3-LEVEL ABSTRACTION",
        svg("dbms_m1_3schema_arch"),
        [("Memory Hook: ", "red"), ("External = ", "charcoal"), ("User Views (What You See)", "blue"), (" | Conceptual = ", "charcoal"), ("Logical Schema (Tables & Keys)", "teal"), (" | Internal = ", "charcoal"), ("Physical Disk Storage (B+ Trees & Bytes)", "amber"), (".", "charcoal")],
        notes="Walk carefully from top (External Views) through middle (Conceptual Schema) down to bottom (Internal Physical Storage).",
    )
    d.add_split(
        "Data Independence: Logical vs Physical", "EXAM FAVORITE",
        "Physical Data Independence (Easier)",
        [
            ["Ability to modify ", ("Internal Schema", "amber"), " without altering Conceptual Schema or apps."],
            [("Examples:", "teal"), " Switching SSD hardware, adding a B+ Tree index, compressing files, changing hashing algorithm."],
            [("Guarantee:", "green"), " Your SQL SELECT queries keep working untouched!"],
        ],
        "Logical Data Independence (Harder)",
        [
            ["Ability to modify ", ("Conceptual Schema", "blue"), " without breaking External Views or user code."],
            [("Examples:", "teal"), " Adding a new column linkedin_url, splitting one big table into two normalized tables."],
            [("Reason It Is Harder:", "red"), " Apps directly depend on logical table & column names (Views shield them!)."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Students often mix up Logical vs Physical Data Independence. Emphasize WHICH boundary sits between which two levels.",
    )
    d.add_three_col_slide(
        "Evolution of Database Data Models", "DATA MODELS",
        [
            ("Relational Model (RDBMS)", [
                ["Data stored in ", ("2D Tables (Relations)", "blue"), " of rows & columns."],
                ["Proposed by ", ("E. F. Codd (1970)", "teal"), "."],
                ["Backbone of banking, ERP & SQL systems."],
            ]),
            ("E-R & Object-Based Models", [
                ["Uses ", ("Entities, Attributes & Relationships", "teal"), " for blueprint design."],
                ["Object-Relational extends tables with complex media/GIS types."],
                ["Bridges business requirements to SQL tables cleanly."],
            ]),
            ("Semi-Structured & NoSQL", [
                ["Stores flexible ", ("JSON / Key-Value / Graph", "amber"), " documents."],
                ["Examples: ", ("MongoDB, Redis, Neo4j", "violet"), "."],
                ["Ideal for social feeds & variable IoT payloads."],
            ]),
        ],
        notes="Contrast structured Relational tables with E-R conceptual diagrams and modern JSON/NoSQL models.",
        mark="M1_MODELS",
    )
    d.add_quad_slide(
        "Types of Database Users", "USER PROFILES",
        [
            ("1. Naive / Parametric Users", [
                ["Interact via ", ("pre-built forms/apps", "blue"), " (ATM, IRCTC app, bank teller)."],
                ["Zero knowledge of SQL or table internals needed."],
            ]),
            ("2. Application Programmers", [
                ["Software engineers writing ", ("backend APIs (Python/Java/Node)", "teal"), "."],
                ["Embed SQL / ORM calls to connect UI to DBMS."],
            ]),
            ("3. Sophisticated Users", [
                ["Engineers & ", ("Data Analysts", "green"), " interacting via direct SQL / BI tools."],
                ["Run ad-hoc aggregations and analytical reports."],
            ]),
            ("4. Specialized Users", [
                ["Write ", ("custom non-traditional DB apps", "amber"), " (CAD, GIS, AI knowledge bases)."],
                ["Design complex stored spatial/multimedia engines."],
            ]),
        ],
        notes="Compare how an ATM user (Naive) differs from a Backend Developer (Programmer) and Data Scientist (Sophisticated).",
        mark="M1_USERS",
    )
    d.add_split(
        "Database Administrator (DBA) Responsibilities", "GOVERNANCE",
        "Schema, Security & Access Duties",
        [
            [("Schema Definition:", "navy"), " Creates initial Conceptual tables and storage definitions."],
            [("Authorization Control:", "teal"), " Issues GRANT / REVOKE privileges per team."],
            [("Integrity Policy:", "blue"), " Ensures audit trails and regulatory compliance (GDPR/PCI)."],
        ],
        "Performance, Backup & Recovery Duties",
        [
            [("Physical Tuning:", "amber"), " Builds optimal indexes and monitors slow queries."],
            [("Backup & Disaster Recovery:", "red"), " Schedules automated snapshots & repairs crashes."],
            [("Capacity Planning:", "green"), " Scales disk partitions, RAM buffers & read replicas."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Explain that the DBA holds the master keys to all three ANSI/SPARC levels.",
    )
    d.add_split(
        "DBMS Languages Overview (Quick Preview)", "SQL PREVIEW",
        "DDL & DCL (Structure & Control)",
        [
            [("DDL (Data Definition Language):", "blue"), " Defines table schemas (CREATE, ALTER, DROP). Saves metadata in the ", ("Data Dictionary", "teal"), "."],
            [("DCL (Data Control Language):", "red"), " Manages permissions (GRANT, REVOKE) handled by DBAs."],
            [("TCL (Transaction Control):", "amber"), " Controls COMMIT, ROLLBACK safety checkpoints."],
        ],
        "DML (Data Manipulation Language)",
        [
            [("Procedural DML:", "teal"), " Specifies WHAT data + HOW to fetch it step by step (Relational Algebra)."],
            [("Declarative (Non-Procedural) DML:", "green"), " Specifies WHAT data is needed cleanly via ", ("SQL SELECT / INSERT / UPDATE / DELETE", "blue"), "."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Bridge Module 1 cleanly into Module 2 (E-R Design) and Module 3 (SQL).",
    )
    d.add_split(
        "Module 1 Key Takeaways & Viva Check", "SUMMARY",
        "Must-Remember Definitions",
        [
            [("DBMS:", "teal"), " Software ensuring ", ("low redundancy, ACID consistency & security", "blue"), "."],
            [("3-Schema Levels:", "navy"), " External (Views) -> Conceptual (Logical) -> Internal (Disk)."],
            [("Physical Independence:", "green"), " Disk tuning leaves SQL & logical schema untouched."],
            [("3-Tier Stack:", "amber"), " Client -> App Server -> DBMS (modern cloud standard)."],
        ],
        "Likely University Exam Questions",
        [
            ["1. Differentiate ", ("File Processing System vs DBMS", "red"), " with 6 points."],
            ["2. Draw and explain ", ("ANSI/SPARC 3-Schema Architecture", "teal"), "."],
            ["3. Distinguish ", ("Logical vs Physical Data Independence", "blue"), " with examples."],
            ["4. List 5 core duties of a ", ("Database Administrator (DBA)", "amber"), "."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Recap all exam favorites before closing Module 1.",
    )
    d.add_thank_you("MODULE 1 COMPLETE", "Next Up: Module 2 — Entity-Relationship (E-R) Modeling")
    d.save()

    build_dbms_notes_pdf(
        {
            "mod_num": "Module 1",
            "title": "Introduction to Database Management Systems",
            "subtitle": "SECE2280 DBMS — File Systems vs DBMS, Architecture, 3-Schema, Data Models & Users",
            "weightage": "04 Hrs | 10%",
            "sections": [
                {
                    "badge": "Core Concepts",
                    "title": "Data, Information, Database & Purpose of DBMS",
                    "bullets": [
                        '<span class="kb">Data</span> = raw facts (88, 92); <span class="kt">Information</span> = processed meaningful output (Average = 90%).',
                        '<span class="kw">DBMS</span> is software that lets users define, create, query, and safely share databases while preventing <span class="kw">redundancy</span> and <span class="kw">inconsistency</span>.',
                        '<span class="kb">Schema vs Instance:</span> Schema is the permanent logical blueprint; Instance is the row snapshot at a specific moment.',
                    ],
                    "analogy": "Think of IRCTC at 10:00 AM: plain text/Excel files let two clerks sell Seat 42A twice, whereas a DBMS uses locks and ACID transactions to guarantee 1 seat = 1 ticket.",
                    "diagram": svg("dbms_m1_files_vs_dbms"),
                },
                {
                    "badge": "Comparison",
                    "title": "Traditional File System vs DBMS",
                    "table": {
                        "headers": ["Feature", "File System", "DBMS"],
                        "rows": [
                            ["Redundancy & Inconsistency", "High duplication across departments", "Normalized once; consistent everywhere"],
                            ["Concurrency Control", "Coarse file locking only", "Fine-grained row/tuple locking & isolation"],
                            ["Query Flexibility", "Custom C/Python code per report", "Declarative SQL queries in seconds"],
                            ["Security & Crash Recovery", "OS file rights only; manual recovery", "SQL GRANT/Views & automated Undo/Redo logs"],
                        ],
                    },
                    "tip": "In 5-mark exams, always highlight Data Redundancy, Inconsistency, Integrity Constraints, Atomicity, Concurrency & Security.",
                },
                {
                    "badge": "Architecture",
                    "title": "DBMS Internals, Tiers & 3-Schema Data Independence",
                    "bullets": [
                        '<span class="kb">Query Processor:</span> DDL Interpreter + DML Compiler + Query Optimizer + Evaluation Engine.',
                        '<span class="kt">Storage Manager:</span> Authorization Mgr + Transaction Mgr + File Mgr + Buffer Manager (caches disk blocks in RAM).',
                        '<span class="kg">3-Tier Architecture:</span> Client UI -> Application Server -> DBMS Server (standard for web/mobile security).',
                        '<span class="kw">3-Schema Levels:</span> External (User Views) -> Conceptual (Logical Tables) -> Internal (Physical Disk Storage).',
                    ],
                    "formula": '<span class="kt">Physical Data Independence</span> = changing disk/indexes without breaking Conceptual schema; <span class="kb">Logical Data Independence</span> = altering Conceptual schema without breaking External views.',
                    "diagram": svg("dbms_m1_3schema_arch"),
                },
                {
                    "badge": "Users & Governance",
                    "title": "Database Users, Data Models & DBA Duties",
                    "bullets": [
                        '<span class="kb">Database Users:</span> Naive/Parametric (ATM), Application Programmers (APIs), Sophisticated (Data Analysts), Specialized (GIS/CAD).',
                        '<span class="kw">DBA (Database Administrator):</span> Controls schema definition, security GRANT/REVOKE, index tuning, and disaster backup/recovery.',
                    ],
                },
            ],
            "quiz": [
                ("Why is Logical Data Independence harder to achieve than Physical Data Independence?", "Because applications directly reference logical table/column names, whereas physical storage formats are hidden under the DBMS Storage Manager."),
                ("What happens in 2-Tier vs 3-Tier DBMS architecture?", "2-Tier connects client directly to DBMS via ODBC/JDBC; 3-Tier places an Application Server in between for security and scalability."),
                ("Give two roles of a Buffer Manager.", "Allocates main memory buffer space and decides which disk blocks to cache or evict back to storage."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-01 - Introduction to DBMS Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 2: ENTITY-RELATIONSHIP MODEL (07 Hrs | 15%)
# ==============================================================================
def build_mod2():
    d = DBMSDeck(
        "Module 2",
        os.path.join(LEC_SLIDES, "MOD-02 - Entity-Relationship Model - Slides.pptx"),
        20,
    )
    d.add_cover(
        "MODULE 2  •  ER DESIGN  •  07 HRS | 15%",
        "Entity-Relationship (E-R) Modeling & Schema Design",
        [("Entities & Attributes, ", "teal"), ("Cardinality & Weak Sets, ", "blue"), ("Extended E-R & SQL Conversion", "amber")],
        [
            ("DESIGN BLUEPRINT", "Conceptual Modeling via Peter Chen E-R Notation"),
            ("ADVANCED E-R", "Weak Entities, ISA Specialization, Generalization & Aggregation"),
            ("KEY SKILL", "Convert Any Real-Life E-R Diagram into Normalized Tables"),
        ],
        "Module 2 covers Conceptual Database Design using E-R diagrams and exact rules to convert diagrams into SQL tables.",
    )
    d.add_roadmap(
        "Module 2 Learning Roadmap", "MODULE 2 OUTLINE",
        [
            ("1. E-R Concepts & Design Steps", "Entities, Entity Sets, Value Sets & blueprint phases.", "M2_INTRO"),
            ("2. Attribute Taxonomy & Chen UI", "Simple, Composite, Multivalued, Derived & Key icons.", "M2_ATTR"),
            ("3. Relationships & Degree", "Unary, Binary, Ternary & Descriptive Attributes.", "M2_REL"),
            ("4. Constraints & Weak Entities", "1:1, 1:M, M:N Cardinality, Total Participation & Discriminator.", "M2_CONST"),
            ("5. Extended E-R (EER) Features", "Specialization, Generalization (ISA) & Aggregation.", "M2_EER"),
            ("6. E-R to Relational Schema", "Exact conversion rules + Hospital & Library case studies.", "M2_CONV"),
        ],
        "Follow these 6 conceptual stages from gathering user requirements down to generating CREATE TABLE statements.",
    )
    d.add_story_hero_slide(
        "Why Build an E-R Diagram Before SQL? (House Blueprint)", "INTUITION FIRST",
        "You Never Pour Concrete Before Drawing the Architect Blueprint!",
        [
            "Imagine building a ", ("4-floor hospital", "blue"), " without an architect floorplan — moving an ICU wall after concrete sets costs lakhs! In DBMS, writing ", ("CREATE TABLE", "red"), " blindly creates duplicate columns and broken links. An ", ("E-R Diagram (Peter Chen, 1976)", "teal"), " is your visual blueprint.",
        ],
        [
            ("1. Entities = Nouns", [[("PATIENT, DOCTOR, BILL", "navy"), " become independent tables."]]),
            ("2. Attributes = Specs", [[("P_ID, Name, Age", "teal"), " define table columns cleanly."]]),
            ("3. Relationships = Verbs", [[("CONSULTS, BORROWS", "green"), " govern Foreign Keys!"]]),
        ],
        notes="Compare software E-R modeling to architectural blueprints so beginners understand why we design before coding SQL.",
        mark="M2_INTRO",
    )
    d.add_split(
        "E-R Design Process & Core Definitions", "FOUNDATIONS",
        "6 Steps of Conceptual Database Design",
        [
            [("1. Requirement Analysis:", "blue"), " Interview users to list data rules & workflows."],
            [("2. Identify Entities:", "teal"), " Spot core real-world objects (nouns)."],
            [("3. Define Attributes & Keys:", "navy"), " Assign properties and unique primary keys."],
            [("4. Map Relationships & Cardinality:", "amber"), " Connect entities (1:1, 1:M, M:N)."],
            [("5. Add Participation & EER:", "green"), " Mark Total/Partial & ISA hierarchies."],
            [("6. Convert to Relational Tables:", "red"), " Map E-R diagram cleanly to SQL DDL!"],
        ],
        "Entity vs Entity Set vs Value Set",
        [
            [("Entity:", "navy"), " A single distinguishable object (Student #101 'Aarav')."],
            [("Entity Set:", "teal"), " Collection of similar entities sharing attributes (All Students)."],
            [("Intangible Entities:", "blue"), " Can be abstract concepts like Bank Loan or Course."],
            [("Domain / Value Set:", "amber"), " Allowed range for an attribute (e.g., Age in 16..99)."],
            [("Attributes (Properties):", "green"), " Describe each member of the Entity Set."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Clarify the distinction between a single Entity (one row/person) and an Entity Set (the whole rectangle/table).",
    )
    d.add_diagram_slide(
        "Standard Chen Notation Symbols in E-R Diagrams", "VISUAL NOTATION",
        svg("dbms_m2_er_symbols"),
        [("Cheat Sheet: ", "navy"), ("Rectangles = Entities | Ovals = Attributes | Diamonds = Relationships | ", "charcoal"), ("Double Border = Weak / Total Participation | Dashed Oval = Derived", "red"), (".", "charcoal")],
        notes="Students must memorize every standard Chen icon cleanly: solid, double, dashed, and underlined.",
        mark="M2_ATTR",
    )
    d.add_three_col_slide(
        "Types of Attributes in Detail", "ATTRIBUTE TAXONOMY",
        [
            ("Simple vs Composite", [
                [("Simple (Atomic):", "blue"), " Cannot be divided further (e.g., Roll_No, Gender)."],
                [("Composite:", "teal"), " Splits into sub-parts (Name -> First, Middle, Last; Address -> Street, City, Pin)."],
                ["Stored as separate sub-columns in SQL tables."],
            ]),
            ("Single vs Multivalued", [
                [("Single-Valued:", "navy"), " Holds one value per entity (DOB, Aadhaar)."],
                [("Multivalued ({{Oval}}):", "amber"), " Multiple values for one entity (Phone_Nos, Skills)."],
                ["Converts into a ", ("separate child table", "red"), " in 1NF!"],
            ]),
            ("Stored vs Derived & Key", [
                [("Stored Attribute:", "green"), " Saved directly on disk (Birth_Date)."],
                [("Derived (Dashed Oval):", "amber"), " Computed at query time (Age = Today - DOB)."],
                [("Key (Underlined):", "red"), " Uniquely identifies every entity (Emp_ID)."],
            ]),
        ],
        notes="Highlight why Age is modeled as a Derived Attribute instead of storing a stale number on disk.",
    )
    d.add_split(
        "Strong vs Weak Entity Sets & Discriminator", "ENTITY TYPES",
        "Strong Entity Set (Independent)",
        [
            [("Key Attribute:", "green"), " Has its own Primary Key (Roll_No, P_ID)."],
            [("Independent Existence:", "teal"), " Can exist even without linking to another entity."],
            [("Symbol:", "blue"), " Single solid rectangle (PATIENT)."],
            ["Mapped directly to a table with its own simple PK."],
        ],
        "Weak Entity Set (Existence-Dependent)",
        [
            [("No Full Primary Key:", "red"), " Cannot be uniquely identified alone (BILL, LOAN_PAYMENT)."],
            [("Identifying Owner:", "navy"), " Must borrow PK from a Strong Entity via ", ("Identifying Relationship", "red"), " (<<Double Diamond>>)."],
            [("Discriminator (Partial Key):", "amber"), " Dashed underline (Payment_No, Bill_No) distinguishes weak siblings."],
            [("Composite PK:", "red"), " Owner_PK + Discriminator (P_ID, Bill_No)!"],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_RED_BG, r_bdr=RED,
        notes="Walk through why Bank Payment #1 needs Loan_ID to be unique globally — a classic Weak Entity exam favorite.",
    )
    d.add_three_col_slide(
        "Relationships & Degree of Relationship Sets", "RELATIONSHIPS",
        [
            ("Degree 1: Unary (Recursive)", [
                ["Single entity set relates to ", ("itself in two roles", "blue"), "."],
                ["Example: EMPLOYEE ", ("MANAGES", "teal"), " EMPLOYEE (Manager vs Subordinate)."],
                ["Needs role labels on lines (mgr_id, emp_id)."],
            ]),
            ("Degree 2: Binary (Most Common)", [
                ["Associates ", ("exactly TWO entity sets", "teal"), "."],
                ["Example: STUDENT ", ("ENROLLS_IN", "green"), " COURSE."],
                ["Descriptive attributes sit on diamond (Grade, Issue_Date)."],
            ]),
            ("Degree 3+: Ternary / N-ary", [
                ["Links ", ("THREE or more entity sets", "amber"), " simultaneously."],
                ["Example: SUPPLIER supplies PART to PROJECT."],
                ["Cannot always be replaced accurately by 3 binary links!"],
            ]),
        ],
        notes="Show how recursive/unary relationships add a self-referencing Foreign Key column inside the same table.",
        mark="M2_REL",
    )
    d.add_quad_slide(
        "Mapping Cardinalities (1:1, 1:M, M:1, M:N)", "CARDINALITY RATIOS",
        [
            ("1. One-to-One (1:1)", [
                ["Each entity in A maps to at most ", ("1 in B", "blue"), ", and vice versa."],
                ["Example: CITIZEN <-> PASSPORT; DEPT <-> HOD."],
                ["SQL Rule: Place FK on either side (usually total side)."],
            ]),
            ("2. One-to-Many (1:M)", [
                ["One entity in A links to ", ("multiple in B", "teal"), "; each B links to 1 A."],
                ["Example: DEPT (1) -> STUDENT (M); PUBLISHER -> BOOK."],
                ["SQL Rule: Put 1-side PK inside the ", ("M-side table", "red"), "."],
            ]),
            ("3. Many-to-One (M:1)", [
                ["Mirror view of 1:M (many employees -> 1 company)."],
                ["Example: Many ORDERS placed by 1 CUSTOMER."],
                ["SQL Rule: Customer_ID goes into ORDERS table."],
            ]),
            ("4. Many-to-Many (M:N)", [
                ["Entities on ", ("BOTH sides", "red"), " link to multiple counterparts."],
                ["Example: STUDENT <-> COURSE; DOCTOR <-> PATIENT."],
                ["SQL Rule: Must create a ", ("NEW Junction Table", "green"), "!"],
            ]),
        ],
        notes="Emphasize that cardinality dictates exact Foreign Key placement when generating SQL tables.",
        mark="M2_CONST",
    )
    d.add_split(
        "Participation Constraints & Keys Summary", "INTEGRITY & KEYS",
        "Total vs Partial Participation",
        [
            [("Total Participation (Double Line):", "red"), " Every entity MUST join at least once (BOOK -> PUB_BY; every FINE belongs to a MEMBER)."],
            [("Partial Participation (Single Line):", "blue"), " Only SOME entities participate (Not every PATIENT has a pending BILL; not every EMPLOYEE manages a department)."],
            [("Min..Max Notation:", "teal"), " Replaces 1:M/Total with (1, 1) or (0, N) pairs cleanly."],
        ],
        "Essential Database Keys at a Glance",
        [
            [("Super Key:", "navy"), " Any attribute set that uniquely identifies a row (may have extras)."],
            [("Candidate Key:", "teal"), " ", ("Minimal", "red"), " Super Key (no redundant attributes)."],
            [("Primary Key (PK):", "blue"), " Chosen Candidate Key (NOT NULL + UNIQUE)."],
            [("Alternate & Foreign Key:", "amber"), " Unchosen CKs = Alternate; FK links to another table's PK."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Connect Total Participation to NOT NULL Foreign Key constraints in SQL.",
    )
    d.add_diagram_slide(
        "Worked Case Study 1: Hospital Management E-R Diagram", "WORKED CASE STUDY",
        svg("dbms_m2_er_hospital"),
        [("Trace the Model: ", "navy"), ("PATIENT (Strong) consults DOCTOR via ", "charcoal"), ("M:N relationship CONSULTS(P_ID, D_ID)", "teal"), (" and owns Weak Entity ", "charcoal"), ("BILL(P_ID, Bill_No)", "red"), (" with double diamond + total participation.", "charcoal")],
        notes="Walk students through every line, double line, dashed Age oval, and resulting relational table schema.",
    )
    d.add_diagram_slide(
        "Worked Case Study 2: University Library E-R Diagram", "LIBRARY SYSTEM",
        svg("dbms_p1_library_er"),
        [("Design Check: ", "navy"), ("MEMBER borrows BOOK (M:N with descriptive ", "charcoal"), ("Issue_Date", "teal"), ("), BOOK has ", "charcoal"), ("Total Participation", "green"), (" in PUB_BY, and MEMBER incurs Weak Entity ", "charcoal"), ("FINE", "red"), (".", "charcoal")],
        notes="Point out that this exact University Library E-R blueprint drives Practical 1 and SQL Labs 3-5.",
    )
    d.add_split(
        "Extended E-R (EER): Specialization & Generalization", "EXTENDED E-R",
        "Specialization (Top-Down Design)",
        [
            ["Process of splitting a high-level entity into ", ("distinct sub-entities", "blue"), "."],
            [("Example:", "teal"), " PERSON -> STUDENT (GPA) and FACULTY (Salary)."],
            ["Lower entities ", ("inherit", "green"), " superclass attributes (Name, ID)."],
            ["Captures attributes that apply only to specific subgroups."],
        ],
        "Generalization (Bottom-Up Design)",
        [
            ["Process of combining multiple entity sets sharing common traits into a ", ("generalized superclass", "amber"), "."],
            [("Example:", "teal"), " SAVINGS_ACC + CURRENT_ACC -> ACCOUNT(Acc_No, Bal)."],
            ["Both use the ", ("ISA triangle", "red"), " in EER diagrams."],
            [("Constraints:", "navy"), " Disjoint (d) vs Overlapping (o); Total vs Partial."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Summarize: Top-Down = Specialization (one parent -> children); Bottom-Up = Generalization (children -> one parent).",
        mark="M2_EER",
    )
    d.add_split(
        "Extended E-R: Aggregation & E-R Limitations", "ADVANCED EER",
        "Aggregation (Abstraction Over Relationships)",
        [
            [("Problem:", "red"), " Basic E-R cannot draw a relationship directly touching another diamond!"],
            [("Solution:", "teal"), " Wrap (EMPLOYEE — WORKS_ON — PROJECT) in a box and treat it as a ", ("higher-level composite entity", "green"), "."],
            ["Now a MANAGER entity can MONITORS the entire aggregated WORKS_ON unit cleanly without duplicate edges."],
        ],
        "Limitations & Design Pitfalls in E-R Modeling",
        [
            [("Entity vs Attribute:", "blue"), " Store Phone as an Entity if it carries location/provider metadata, not a plain attribute."],
            [("No Procedural Behavior:", "red"), " E-R shows static structure, NOT triggers, loops, or user workflows."],
            [("Ternary vs Binary Trap:", "amber"), " Splitting a true ternary relationship loses which Supplier shipped which Part to which Project."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Aggregation solves the diamond-to-diamond limitation cleanly using a bounding rectangle.",
    )
    d.add_diagram_slide(
        "EER Hierarchy & E-R to Relational Schema Rules", "SCHEMA CONVERSION",
        svg("dbms_m2_eer_to_schema"),
        [("Core Conversion Principle: ", "navy"), ("1 table per Strong Entity; Weak Entity borrows Owner PK; ", "charcoal"), ("M:N becomes a Junction Table", "green"), ("; 1:N embeds 1-side PK inside N-side; Multivalued splits out.", "charcoal")],
        notes="Connect the left ISA visualization directly with the 5 mandatory conversion rules on the right.",
        mark="M2_CONV",
    )
    d.add_table_slide(
        "Complete E-R to SQL Table Conversion Matrix", "MAPPING CHEAT SHEET",
        [
            ["E-R Component", "Conversion Rule to Relational Table", "Resulting Primary / Foreign Keys"],
            ["Strong Entity Set", "Create 1 table with all simple attributes", "PK = Entity's underlined Key attribute"],
            ["Composite Attribute", "Flatten into separate atomic columns (First, City...)", "No standalone table needed"],
            ["Multivalued Attribute", "Create NEW table (Entity_PK, Attr_Value)", "PK = Composite (Entity_PK, Attr_Value)"],
            ["Weak Entity Set", "Create table with Owner PK + Partial Key", "PK = (Owner_PK, Discriminator)"],
            ["1:N / M:1 Relationship", "Embed 1-side PK inside N-side table as FK", "No extra table created!"],
            ["M:N Relationship", "Create NEW Junction table + descriptive attrs", "PK = Composite (PK_A, PK_B)"],
        ],
        [2.75, 5.20, 4.28],
        [("Exam Gold Rule: ", "red"), ("Never create a new table for ", "charcoal"), ("1:N", "blue"), ("; ALWAYS create a new Junction table for ", "charcoal"), ("M:N", "green"), (" and ", "charcoal"), ("Multivalued", "amber"), (" attributes.", "charcoal")],
        notes="Drill this table carefully; almost every university paper gives an E-R diagram and asks for relational schemas.",
        font_size=13.8,
    )
    d.add_split(
        "E-R Mapping Practice: University Exam & Banking", "CLASSROOM EXERCISE",
        "Problem 1: PPSU Examination System",
        [
            [("Entities:", "blue"), " STUDENT(Roll, Name, Sem), SUBJECT(Sub_Code, Title), EXAM_HALL(Hall_No, Cap)."],
            [("M:N APPEARS_IN:", "teal"), " Stores descriptive attributes Exam_Date & Marks."],
            [("Tables Needed:", "green"), " STUDENT, SUBJECT, HALL, and junction APPEARS_IN(Roll, Sub_Code, Hall_No, Date, Marks)."],
        ],
        "Problem 2: Banking System",
        [
            [("Strong Entities:", "navy"), " BRANCH(B_Code, City), CUSTOMER(C_ID, Name), ACCOUNT(Acc_No, Bal)."],
            [("ISA Specialization:", "amber"), " ACCOUNT -> SAVINGS(Rate) & CHECKING(Overdraft)."],
            [("Weak Entity:", "red"), " PAYMENT(Loan_No, Pay_No, Amt) depends on LOAN(Loan_No)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Matches the exact PPSU Examination System and Bank exercises from course material.",
    )
    d.add_split(
        "Converting Ternary & ISA Hierarchies to SQL", "ADVANCED MAPPING",
        "Mapping ISA Specialization (3 Choices)",
        [
            [("Method A (2 Tables Only):", "blue"), " Copy superclass attrs into STUDENT and FACULTY (good if Disjoint & Total)."],
            [("Method B (3 Tables + FK):", "teal"), " PERSON(ID, Name) + STUDENT(ID FK, GPA) + FACULTY(ID FK, Salary) (most normalized!)."],
            [("Method C (Single Wide Table):", "amber"), " PERSON(ID, Name, Role, GPA, Salary) with NULLs (fast queries)."],
        ],
        "Mapping Ternary Relationships cleanly",
        [
            ["SUPPLIER — PROJECT — PART via SUPPLIES(Qty)."],
            ["Create ", ("1 junction table", "green"), ": SUPPLIES(Supp_ID, Proj_ID, Part_ID, Qty)."],
            ["Composite PK = (Supp_ID, Proj_ID, Part_ID), with 3 separate FOREIGN KEY constraints."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Briefly contrast the 3 textbook ways to translate an ISA hierarchy into SQL tables.",
    )
    d.add_split(
        "Module 2 Key Takeaways & Viva Check", "SUMMARY",
        "Design Checklist Before Coding SQL",
        [
            ["1. Every entity needs a ", ("minimal Candidate/Primary Key", "teal"), "."],
            ["2. ", ("Weak Entities", "red"), " borrow Owner PK + Discriminator via Total Participation."],
            ["3. Check ", ("1:1 vs 1:M vs M:N", "blue"), " carefully — Junction tables resolve M:N cleanly."],
            ["4. Apply ", ("ISA / Aggregation", "amber"), " only when sub-roles or relationship links demand it."],
        ],
        "Top University Exam Questions",
        [
            ["1. Draw an E-R diagram for ", ("Hospital / Library / Bank", "blue"), " & convert to tables."],
            ["2. Explain ", ("Strong vs Weak Entity", "red"), " with Discriminator example."],
            ["3. Differentiate ", ("Specialization, Generalization & Aggregation", "teal"), "."],
            ["4. Explain Total vs Partial Participation with Chen symbols."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Conclude Module 2 and bridge into Module 3 where these schemas become real SQL tables.",
    )
    d.add_thank_you("MODULE 2 COMPLETE", "Next Up: Module 3 — SQL Concepts I (DDL, Constraints, DML & WHERE)")
    d.save()

    build_dbms_notes_pdf(
        {
            "mod_num": "Module 2",
            "title": "Entity-Relationship (E-R) Model",
            "subtitle": "SECE2280 DBMS — Chen Notation, Attributes, Constraints, Weak Entities, EER & Schema Conversion",
            "weightage": "07 Hrs | 15%",
            "sections": [
                {
                    "badge": "Notation",
                    "title": "E-R Basic Concepts, Chen Icons & Attribute Taxonomy",
                    "bullets": [
                        '<span class="kb">Entity Set:</span> Collection of similar objects (Rectangle); <span class="kt">Relationship Set:</span> Association between entities (Diamond).',
                        '<span class="kw">Attributes:</span> Simple (Atomic) vs Composite (Address -> City, Pin); Single vs Multivalued ({{Double Oval}}); Stored vs Derived (Dashed Oval like Age); Key (Underlined).',
                        '<span class="kg">Weak Entity (Double Rectangle):</span> Lacks its own PK; depends on Identifying Owner via Double Diamond and uses a Discriminator (partial key).',
                    ],
                    "analogy": "An E-R Diagram is an architect floorplan for software: spotting a Weak Entity or M:N relationship on paper avoids rewriting broken SQL schemas later.",
                    "diagram": svg("dbms_m2_er_symbols"),
                },
                {
                    "badge": "Constraints",
                    "title": "Degree, Cardinality Ratios & Participation Constraints",
                    "bullets": [
                        '<span class="kb">Degree:</span> Unary/Recursive (Emp manages Emp), Binary (Student enrolls Course), Ternary (Supplier-Part-Project).',
                        '<span class="kt">Cardinalities:</span> 1:1 (Citizen-Passport), 1:M (Dept-Student), M:1, M:N (Doctor-Patient).',
                        '<span class="kw">Participation:</span> Total (Double line = every entity MUST participate) vs Partial (Single line = optional).',
                    ],
                    "diagram": svg("dbms_m2_er_hospital"),
                },
                {
                    "badge": "Extended E-R & Mapping",
                    "title": "Specialization, Generalization, Aggregation & Table Rules",
                    "bullets": [
                        '<span class="kb">Specialization (Top-Down):</span> Person -> Student / Faculty; <span class="kt">Generalization (Bottom-Up):</span> Savings + Current -> Account via ISA triangle.',
                        '<span class="kw">Aggregation:</span> Treats a relationship box as an abstract higher-level entity so another entity can relate to it cleanly.',
                    ],
                    "table": {
                        "headers": ["E-R Structure", "Relational Schema Conversion Rule"],
                        "rows": [
                            ["Strong Entity", "1 Table (Atomic attrs + PK)"],
                            ["Weak Entity", "Table with Owner_PK + Discriminator as Composite PK"],
                            ["1:N Relationship", "Put 1-side PK as Foreign Key inside N-side table (NO new table)"],
                            ["M:N Relationship", "Create NEW Junction Table (PK = PK_A + PK_B)"],
                            ["Multivalued Attribute", "Create NEW Table (Entity_PK, Attr_Value)"],
                        ],
                    },
                    "diagram": svg("dbms_m2_eer_to_schema"),
                },
            ],
            "quiz": [
                ("Why does a Weak Entity always have Total Participation in its identifying relationship?", "Because it cannot exist or be uniquely identified without its Strong Owner entity."),
                ("How is an M:N relationship converted into SQL tables?", "By creating a separate Junction/Bridge table containing both Primary Keys as a composite PK and FKs."),
                ("Give an example of a Derived Attribute vs Stored Attribute.", "Age is derived from stored Date_of_Birth (DOB), keeping Age always current without manual updates."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-02 - Entity-Relationship Model Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 3: SQL CONCEPTS - I (06 Hrs | 13%)
# ==============================================================================
def build_mod3():
    d = DBMSDeck(
        "Module 3",
        os.path.join(LEC_SLIDES, "MOD-03 - SQL Concepts - I - Slides.pptx"),
        19,
    )
    d.add_cover(
        "MODULE 3  •  CORE SQL  •  06 HRS | 13%",
        "SQL Concepts - I: DDL, Constraints, DML & Querying",
        [("DDL & Integrity Keys, ", "teal"), ("INSERT / UPDATE / DELETE, ", "blue"), ("SELECT, WHERE & Pattern Search", "amber")],
        [
            ("SQL LANGUAGES", "DDL, DML, DQL, DCL & TCL Sub-Languages"),
            ("INTEGRITY RULES", "Primary, Foreign (CASCADE), Unique, Check & Not Null"),
            ("LIVE EXECUTION", "All SQL Queries Verified via Live SQLite/MySQL Runs"),
        ],
        "Module 3 turns conceptual E-R schemas into live relational tables using ANSI SQL DDL, Constraints, DML, and SELECT queries.",
    )
    d.add_roadmap(
        "Module 3 Learning Roadmap", "MODULE 3 OUTLINE",
        [
            ("1. SQL & 5 Sub-Languages", "Declarative SQL overview: DDL, DML, DQL, DCL, TCL.", "M3_INTRO"),
            ("2. Data Types & DDL Tables", "CREATE, ALTER, DROP, TRUNCATE & RENAME commands.", "M3_DDL"),
            ("3. Integrity Constraints", "PK, FK (CASCADE/SET NULL), UNIQUE, CHECK & NOT NULL.", "M3_CONST"),
            ("4. DML Row Manipulation", "INSERT, UPDATE & DELETE safely with WHERE clauses.", "M3_DML"),
            ("5. SELECT, DISTINCT & ORDER BY", "Projecting columns, aliases, and multi-column sorting.", "M3_SEL"),
            ("6. WHERE, Patterns & NULL", "BETWEEN, IN, LIKE (%/_), IS NULL & Live SQL runs.", "M3_WHERE"),
        ],
        "Click any card in Slide 2 to navigate straight to DDL, Constraints, DML, or WHERE filtering.",
    )
    d.add_story_hero_slide(
        "Talking to 10 Million Rows in Plain English (SQL)", "INTUITION FIRST",
        "Declarative Magic: Tell the DBMS WHAT You Want, Not HOW to Loop!",
        [
            "In C or Python, finding CSE students with marks > 85 requires opening files, parsing commas, looping row by row, and sorting manually. With ", ("SQL (Structured Query Language)", "teal"), ", you write ", ("one English-like query", "blue"), " (SELECT name FROM Student WHERE marks > 85) — the ", ("Query Optimizer", "green"), " handles all indexing automatically!",
        ],
        [
            ("1. Non-Procedural Power", [[("Specify target condition", "blue"), "; optimizer chooses fast B+ Tree path."]]),
            ("2. ANSI / ISO Standard", [[("Works across MySQL, Oracle, PostgreSQL", "teal"), " & SQL Server."]]),
            ("3. Safety Guards Built-In", [[("CHECK & FOREIGN KEY", "red"), " reject corrupt inserts at engine level!"]]),
        ],
        notes="Contrast 30 lines of C file-handling code against 3 readable lines of SQL.",
        mark="M3_INTRO",
    )
    d.add_diagram_slide(
        "Five SQL Sub-Languages & Constraints Overview", "SQL TAXONOMY",
        svg("dbms_m3_sql_commands"),
        [("Key Rule: ", "red"), ("DDL changes table metadata and ", "charcoal"), ("auto-commits", "red"), (" permanently; DML modifies row data inside transactions; DQL fetches read-only results safely.", "charcoal")],
        notes="Walk students through DDL, DML, DCL, TCL, and DQL plus all 6 constraints in one visual map.",
    )
    d.add_table_slide(
        "Essential SQL Data Types (MySQL / Oracle / ANSI)", "DATA TYPES",
        [
            ["Category", "SQL Type", "Oracle Variant", "Typical Classroom Usage"],
            ["Whole Numbers", "INT / INTEGER / BIGINT", "NUMBER(10)", "Roll_No, Dept_ID, Order_Count"],
            ["Exact Decimals", "DECIMAL(10, 2) / NUMERIC", "NUMBER(10, 2)", "Bank Balance, Salary, GPA (Never FLOAT for money!)"],
            ["Fixed Text", "CHAR(10)", "CHAR(10)", "Fixed-length codes: Gender ('M'/'F'), IFSC, Pincode"],
            ["Variable Text", "VARCHAR(100)", "VARCHAR2(100)", "Student Name, Email, City (saves unused space!)"],
            ["Date & Time", "DATE / DATETIME / TIMESTAMP", "DATE / TIMESTAMP", "DOB, Admission_Date, Payment_Timestamp"],
            ["True / False", "BOOLEAN / TINYINT(1)", "CHAR(1) / NUMBER(1)", "Is_Active, Fee_Paid flags"],
        ],
        [1.95, 3.05, 2.55, 4.68],
        [("Pro Tip: ", "teal"), ("Always use ", "charcoal"), ("DECIMAL(10,2)", "blue"), (" for currency (not FLOAT) and ", "charcoal"), ("VARCHAR", "green"), (" over CHAR for variable-length names.", "charcoal")],
        notes="Highlight why CHAR pads trailing spaces while VARCHAR stores exact string length.",
        font_size=13.5,
    )
    d.add_split(
        "DDL Commands: CREATE & ALTER TABLE", "DDL STRUCTURE",
        "CREATE TABLE Syntax & Blueprint",
        [
            ["Defines table name, columns, ", ("data types", "blue"), " & constraints."],
            ["Supports copying structure/data via ", ("CREATE TABLE New AS SELECT ...", "teal"), "."],
            ["Column-level constraints sit beside the column; ", ("table-level constraints", "amber"), " define multi-column composite keys at the bottom."],
        ],
        "ALTER TABLE Modifications",
        [
            [("ADD Column:", "green"), " ALTER TABLE Student ADD email VARCHAR(80);"],
            [("MODIFY / ALTER Type:", "blue"), " Increase size e.g. VARCHAR(50) -> VARCHAR(120)."],
            [("DROP / RENAME:", "red"), " Remove obsolete columns (DROP COLUMN) or rename table cleanly (RENAME TO)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Explain that ALTER modifies schema without erasing existing student rows.",
        mark="M3_DDL",
    )
    d.add_three_col_slide(
        "DDL vs DML: DROP vs TRUNCATE vs DELETE", "CLASSIC INTERVIEW Q",
        [
            ("DELETE FROM (DML)", [
                ["Deletes ", ("selected rows", "blue"), " using WHERE (or all rows)."],
                ["Fires row-level Triggers cleanly."],
                [("Rollback Possible:", "green"), " Yes! Logged row-by-row inside transaction."],
                ["Slowest for huge tables."],
            ]),
            ("TRUNCATE TABLE (DDL)", [
                ["Wipes ", ("ALL rows instantly", "amber"), "; keeps table columns intact!"],
                ["Resets AUTO_INCREMENT counter to 1."],
                [("No WHERE clause", "red"), " and typically ", ("cannot rollback", "red"), "."],
                ["Deallocates data pages in milliseconds."],
            ]),
            ("DROP TABLE (DDL)", [
                ["Destroys rows, table structure, indexes & constraints ", ("forever", "red"), "."],
                ["Table vanishes from Data Dictionary."],
                [("Auto-Committed:", "red"), " Zero undo without DB backup."],
                ["Use DROP TABLE IF EXISTS safely."],
            ]),
        ],
        notes="This exact 3-way comparison is asked in 80% of campus technical interviews.",
    )
    d.add_quad_slide(
        "SQL Constraints: Enforcing Clean Data Rules", "CONSTRAINTS",
        [
            ("1. PRIMARY KEY", [
                ["Uniquely identifies every row (UNIQUE + NOT NULL)."],
                ["Maximum ", ("1 Primary Key", "blue"), " per table (can be composite)."],
                ["Automatically creates a lookup index."],
            ]),
            ("2. UNIQUE & NOT NULL", [
                [("UNIQUE:", "teal"), " Blocks duplicate values (Email, Aadhaar) — allows NULLs."],
                [("NOT NULL:", "red"), " Rejects missing values (Name, Roll_No)."],
            ]),
            ("3. CHECK & DEFAULT", [
                [("CHECK:", "green"), " Validates range e.g. CHECK (marks BETWEEN 0 AND 100)."],
                [("DEFAULT:", "amber"), " Auto-fills value if omitted (city DEFAULT 'Surat')."],
            ]),
            ("4. FOREIGN KEY (Referential)", [
                ["Links Child column to Parent's ", ("Primary Key", "navy"), "."],
                ["Prevents ", ("orphan rows", "red"), " referencing non-existent Dept IDs!"],
            ]),
        ],
        notes="Explain how constraints move data validation inside the database engine rather than duplicating checks in every UI.",
        mark="M3_CONST",
    )
    d.add_diagram_slide(
        "Referential Integrity: FOREIGN KEY & CASCADE Actions", "REFERENTIAL INTEGRITY",
        svg("dbms_m3_fk_cascade"),
        [("Delete Rules: ", "navy"), ("RESTRICT/NO ACTION blocks deleting Dept 1 if students remain; ", "charcoal"), ("ON DELETE CASCADE removes children", "red"), ("; ", "charcoal"), ("ON DELETE SET NULL clears FK cleanly", "green"), (".", "charcoal")],
        notes="Demonstrate Parent (Department) and Child (Student) referential integrity visually.",
    )
    d.add_sql(
        "Live SQL DDL & Constraints Example (Verified Run)", "HANDS-ON DDL + DML",
        "schema_constraints.sql — Verified via SQLite",
        [
            "CREATE TABLE Dept (",
            "  dept_id INT PRIMARY KEY, dname VARCHAR(30) UNIQUE NOT NULL",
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
        "Constraint Guard Breakdown",
        [
            ["Duplicate ", ("dept_id", "blue"), " or ", ("NULL name", "red"), " throws immediate error."],
            [("CHECK", "green"), " blocks marks < 0 or > 100."],
            [("ON DELETE SET NULL", "teal"), " saves student row if dept is removed."],
        ],
        VOUT["prac03_dml_ops"],
        code_pt=11.6,
        notes="Walk students through creating Dept first (Parent) before Student (Child FK dependency).",
    )
    d.add_split(
        "DML Statements: INSERT, UPDATE & DELETE", "DML OPERATIONS",
        "Inserting Rows (INSERT INTO)",
        [
            [("Full Row Insert:", "blue"), " INSERT INTO Dept VALUES (1, 'Computer');"],
            [("Column-Specific Insert:", "teal"), " INSERT INTO Student(roll, name) VALUES (106, 'Neha'); (uses DEFAULT/NULL for omitted columns)."],
            [("Bulk Copy Insert:", "green"), " INSERT INTO Toppers SELECT * FROM Student WHERE marks >= 90;"],
        ],
        "Updating & Deleting Safely (WHERE Guard!)",
        [
            [("Update Multiple Cols:", "amber"), " UPDATE Student SET marks = 95, dept_id = 3 WHERE roll = 104;"],
            [("Selective Delete:", "red"), " DELETE FROM Student WHERE marks < 35;"],
            [("CRITICAL DANGER:", "red"), " Omitting WHERE in UPDATE or DELETE overwrites or wipes ", ("EVERY ROW", "red"), " in the table!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_RED_BG, r_bdr=RED,
        notes="Always tell students to run SELECT with the same WHERE condition before executing DELETE/UPDATE in production!",
        mark="M3_DML",
    )
    d.add_split(
        "DQL Querying: SELECT, DISTINCT, Aliases & ORDER BY", "QUERY ANATOMY",
        "SELECT, DISTINCT & Column Aliases",
        [
            [("All Columns:", "blue"), " SELECT * FROM Student; (avoid * in big production APIs)."],
            [("Specific Columns + Math:", "teal"), " SELECT name, marks * 1.05 AS bonus FROM Student;"],
            [("Remove Duplicates:", "green"), " SELECT DISTINCT dept_id FROM Student; eliminates repeated IDs."],
        ],
        "Sorting Output with ORDER BY",
        [
            [("Ascending (Default):", "navy"), " ORDER BY marks ASC sorts lowest to highest."],
            [("Descending:", "amber"), " ORDER BY marks DESC ranks toppers first."],
            [("Multi-Column Tie-Break:", "blue"), " ORDER BY dept_id ASC, marks DESC sorts per dept!"],
            [("Limit Top-N:", "teal"), " LIMIT 5 (MySQL) or FETCH FIRST 5 ROWS (Oracle)."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Explain AS aliases and multi-column sorting with practical student topper rankings.",
        mark="M3_SEL",
    )
    d.add_three_col_slide(
        "WHERE Clause: Relational & Logical Operators", "ROW FILTERING",
        [
            ("Relational Operators", [
                ["= (Equal), <> or != (Not equal)."],
                ["> , < , >= , <= compare numbers, strings & dates."],
                ["Strings & Dates stay inside ", ("single quotes 'AI-ML'", "blue"), "."],
            ]),
            ("Logical Connectives", [
                [("AND:", "green"), " True ONLY when BOTH conditions hold."],
                [("OR:", "teal"), " True if AT LEAST ONE condition holds."],
                [("NOT:", "red"), " Negates a boolean condition cleanly."],
            ]),
            ("Operator Precedence Trap!", [
                ["Priority: ", ("() -> NOT -> AND -> OR", "red"), "."],
                ["A OR B AND C evaluates B AND C FIRST!"],
                ["Always wrap mixed OR/AND inside ", ("parentheses ()", "blue"), "."],
            ]),
        ],
        notes="Warn beginners about the classic AND-before-OR bug when filtering across multiple departments.",
        mark="M3_WHERE",
    )
    d.add_quad_slide(
        "Special SQL Operators: BETWEEN, IN, LIKE & IS NULL", "SPECIAL FILTERS",
        [
            ("1. BETWEEN a AND b", [
                ["Inclusive range check: ", ("marks BETWEEN 75 AND 95", "blue"), "."],
                ["Equivalent to marks >= 75 AND marks <= 95."],
                ["Also works seamlessly on DATE ranges."],
            ]),
            ("2. IN (val1, val2, ...)", [
                ["Clean shorthand for multiple OR checks."],
                [("Example:", "teal"), " WHERE dept_id IN (1, 3)."],
                ["NOT IN excludes listed values (watch NULLs!)."],
            ]),
            ("3. LIKE Pattern Wildcards", [
                [("%", "red"), " matches ", ("0 or more", "red"), " chars ('A%' starts with A)."],
                [("_", "amber"), " matches ", ("exactly 1", "amber"), " char ('_a%' -> 2nd letter 'a')."],
            ]),
            ("4. IS NULL / IS NOT NULL", [
                [("NULL != 0 and NULL != ''", "red"), " (Unknown value!)."],
                ["Never write = NULL; ALWAYS use ", ("IS NULL", "green"), "."],
            ]),
        ],
        notes="Drill the two wildcard symbols % and _ plus why = NULL always evaluates to UNKNOWN.",
    )
    d.add_sql(
        "Live SQL Query: Filtering & Sorting (Verified)", "HANDS-ON SELECT",
        "query_students.sql — Verified via SQLite",
        [
            "-- Rank non-IT toppers scoring >= 85 descending",
            "SELECT roll, name, marks",
            "FROM Student",
            "WHERE marks BETWEEN 85 AND 100",
            "  AND dept_id IN (1, 3)",
            "  AND name NOT LIKE 'Z%'",
            "ORDER BY marks DESC, name ASC;",
            "",
            "-- Note: Column aliases work in ORDER BY,",
            "-- NOT inside the WHERE clause!",
        ],
        "Query Trace Breakdown",
        [
            [("FROM -> WHERE", "blue"), " filters rows 101, 102, 104."],
            [("BETWEEN", "teal"), " checks inclusive 85..100 bounds."],
            [("ORDER BY marks DESC", "green"), " ranks Meera (95) first!"],
        ],
        VOUT["mod03_select_where"],
        code_pt=12.0,
        notes="Demonstrate the verified SQLite output line by line to confirm Meera (95), Diya (92), Aarav (88).",
    )
    d.add_split(
        "Three-Valued Logic (NULL Semantics) & COALESCE", "NULL TRAPS",
        "How SQL Evaluates NULL",
        [
            ["SQL uses ", ("3-Valued Logic:", "red"), " TRUE, FALSE, and ", ("UNKNOWN", "amber"), "."],
            ["Any arithmetic (100 + NULL) returns ", ("NULL", "red"), "."],
            ["NULL = NULL returns UNKNOWN, so WHERE col = NULL returns 0 rows!"],
            ["NOT IN (1, NULL) unexpectedly returns ", ("EMPTY SET", "red"), "!"],
        ],
        "Safe NULL Handling Tools",
        [
            [("Test Missing Values:", "blue"), " WHERE phone IS NULL / IS NOT NULL."],
            [("Replace NULL cleanly:", "teal"), " COALESCE(phone, 'N/A') (ANSI SQL) or NVL(comm, 0) (Oracle) / IFNULL (MySQL)."],
            [("Safe Count:", "green"), " COUNT(*) counts NULL rows; COUNT(phone) skips NULLs!"],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Students frequently hit zero-row bugs with NULL in arithmetic or NOT IN — COALESCE fixes them cleanly.",
    )
    d.add_split(
        "Common SQL Beginner Pitfalls & Viva Check", "SUMMARY",
        "5 Mistakes to Avoid in Labs",
        [
            ["1. Forgetting WHERE in UPDATE / DELETE (wipes whole table!)."],
            ["2. Writing marks = NULL instead of marks IS NULL."],
            ["3. Creating Child rows before Parent row exists (FK error)."],
            ["4. Mixing OR & AND without parentheses ()."],
            ["5. Using FLOAT instead of DECIMAL for salaries/prices."],
        ],
        "Top University Exam & Viva Questions",
        [
            ["1. Differentiate ", ("DELETE vs TRUNCATE vs DROP", "red"), " cleanly."],
            ["2. Explain PRIMARY KEY vs UNIQUE + NOT NULL."],
            ["3. Compare ", ("ON DELETE CASCADE vs SET NULL", "teal"), "."],
            ["4. Write LIKE patterns (% vs _) & BETWEEN queries."],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Review all Module 3 SQL fundamentals before jumping into Joins, Aggregates, Subqueries, and Views.",
    )
    d.add_thank_you("MODULE 3 COMPLETE", "Next Up: Module 4 — SQL Concepts II (Functions, Joins, GROUP BY, Views)")
    d.save()

    build_dbms_notes_pdf(
        {
            "mod_num": "Module 3",
            "title": "SQL Concepts - I (DDL, Constraints, DML & Filtering)",
            "subtitle": "SECE2280 DBMS — SQL Sub-Languages, Integrity Keys, Data Manipulation & WHERE Operators",
            "weightage": "06 Hrs | 13%",
            "sections": [
                {
                    "badge": "Languages & DDL",
                    "title": "SQL Five Sub-Languages & DDL Commands",
                    "bullets": [
                        '<span class="kb">DDL (CREATE, ALTER, DROP, TRUNCATE, RENAME):</span> Manages schema metadata; changes auto-commit immediately.',
                        '<span class="kt">DML (INSERT, UPDATE, DELETE) & DQL (SELECT):</span> Manipulate and retrieve row tuples.',
                        '<span class="kw">DELETE vs TRUNCATE vs DROP:</span> DELETE is row-by-row DML (can use WHERE & ROLLBACK); TRUNCATE is fast DDL removing all rows; DROP destroys structure + data forever.',
                    ],
                    "diagram": svg("dbms_m3_sql_commands"),
                },
                {
                    "badge": "Constraints",
                    "title": "SQL Integrity Constraints & Referential Cascade Actions",
                    "bullets": [
                        '<span class="kb">PRIMARY KEY:</span> Unique + Not Null (1 per table). <span class="kt">UNIQUE:</span> Prevents duplicates while allowing NULLs.',
                        '<span class="kg">CHECK & DEFAULT:</span> Enforces domain rules (marks 0..100) and supplies fallback values.',
                        '<span class="kw">FOREIGN KEY:</span> Guarantees Parent exists; pair with ON DELETE CASCADE (deletes children) or ON DELETE SET NULL (preserves child with NULL FK).',
                    ],
                    "diagram": svg("dbms_m3_fk_cascade"),
                },
                {
                    "badge": "Querying",
                    "title": "SELECT, ORDER BY, Special WHERE Operators & NULL Rules",
                    "bullets": [
                        '<span class="kb">BETWEEN a AND b:</span> Inclusive numeric/date range. <span class="kt">IN (a, b):</span> Multi-value list match.',
                        '<span class="kw">LIKE Wildcards:</span> % matches zero or more characters; _ matches exactly one character.',
                        '<span class="kg">NULL Rules:</span> Always use IS NULL / IS NOT NULL and COALESCE(col, default) — never compare using = NULL!',
                    ],
                    "code": {
                        "title": "Verified Student Filtering & Ranking Query",
                        "body": "SELECT roll, name, marks FROM Student\nWHERE marks BETWEEN 85 AND 100 AND dept_id IN (1, 3)\nORDER BY marks DESC, name ASC;",
                        "output": VOUT["mod03_select_where"].replace("\n", "  |  "),
                    },
                },
            ],
            "quiz": [
                ("Can a table have multiple UNIQUE constraints and multiple PRIMARY KEYs?", "A table can have many UNIQUE constraints, but strictly ONE Primary Key (though that PK can span multiple columns)."),
                ("Why is TRUNCATE faster than DELETE without WHERE?", "TRUNCATE deallocates entire data pages with minimal logging, whereas DELETE scans and logs every single row."),
                ("What does WHERE name LIKE '_a%' match?", "Any name whose second character is literally 'a' (e.g., Aarav? No, 'a' lowercase matches 'Sam' or 'Raju'; first char _, second a, remaining %)."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-03 - SQL Concepts - I Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 4: SQL CONCEPTS - II (06 Hrs | 12%)
# ==============================================================================
def build_mod4():
    d = DBMSDeck(
        "Module 4",
        os.path.join(LEC_SLIDES, "MOD-04 - SQL Concepts - II - Slides.pptx"),
        20,
    )
    d.add_cover(
        "MODULE 4  •  ADVANCED SQL  •  06 HRS | 12%",
        "SQL Concepts - II: Joins, Aggregates, Subqueries & Views",
        [("Scalar Functions & Joins, ", "teal"), ("GROUP BY & HAVING, ", "blue"), ("Subqueries, Views, TCL & DCL", "amber")],
        [
            ("MULTI-TABLE QUERIES", "INNER, LEFT, RIGHT, FULL, NATURAL & SELF Joins"),
            ("ANALYTICS & NESTING", "Aggregates, GROUP BY, HAVING & Correlated Subqueries"),
            ("SECURITY & SAFETY", "SQL Views, TCL (COMMIT/ROLLBACK), DCL & Optimizer"),
        ],
        "Module 4 elevates student SQL fluency from single-table filters into multi-table joins, grouped analytics, views, and TCL/DCL.",
    )
    d.add_roadmap(
        "Module 4 Learning Roadmap", "MODULE 4 OUTLINE",
        [
            ("1. Scalar Built-In Functions", "Numeric, String, Date & NULL-conversion functions.", "M4_FUNC"),
            ("2. Multi-Table SQL Joins", "INNER, LEFT, RIGHT, FULL, SELF, NATURAL & CROSS.", "M4_JOIN"),
            ("3. Aggregates & GROUP BY", "COUNT, SUM, AVG, MIN, MAX + HAVING & Clause Order.", "M4_GRP"),
            ("4. Nested & Correlated Subqueries", "IN, ANY, ALL, EXISTS & row-by-row inner checks.", "M4_SUB"),
            ("5. Views, TCL & DCL", "Virtual security tables, COMMIT/ROLLBACK, GRANT/REVOKE.", "M4_VIEW"),
            ("6. Query Processing Pipeline", "SQL parsing, relational optimization & execution plans.", "M4_QP"),
        ],
        "Jump directly to any advanced SQL module using Slide 2 interactive navigation.",
    )
    d.add_story_hero_slide(
        "Joining Scattered Tables into Executive Dashboards", "INTUITION FIRST",
        "Amazon Checkout Page: 4 Normalized Tables Merged in 2 Milliseconds",
        [
            "In a normalized store, ", ("Customer Name", "blue"), " lives in CUSTOMERS, ", ("Cart Items", "teal"), " live in ORDERS, and ", ("UPI Status", "green"), " lives in PAYMENTS. Keeping them separate stops duplicate data — and ", ("SQL JOINs + GROUP BY", "red"), " stitch them back on the fly!",
        ],
        [
            ("1. JOIN = Stitch Tables", [[("Matches Primary <-> Foreign Keys", "teal"), " at query time."]]),
            ("2. GROUP BY = Summarize", [[("Totals revenue per city", "blue"), " or department in 1 query."]]),
            ("3. VIEW = Safe Lens", [[("Hides salary/card columns", "amber"), " from junior analysts."]]),
        ],
        notes="Show why Normalization splits tables cleanly while Joins & Views recombine them whenever needed.",
        mark="M4_FUNC",
    )
    d.add_three_col_slide(
        "Built-In Scalar Functions (Row-by-Row Outputs)", "SCALAR FUNCTIONS",
        [
            ("String Functions", [
                [("UPPER(s) / LOWER(s):", "blue"), " Uniform case conversion."],
                [("LENGTH(s):", "teal"), " Character length count."],
                ["SUBSTR(s, pos, len) & TRIM(s) slice/clean text."],
                ["CONCAT(a, b) or || merges strings."],
            ]),
            ("Numeric Functions", [
                [("ROUND(n, d):", "green"), " Rounds to d decimal places (92.46)."],
                [("CEIL(n) / FLOOR(n):", "amber"), " Nearest upper/lower integer."],
                ["MOD(a, b) gives remainder; ABS(x) removes sign."],
                ["POWER(x, y) & SQRT(x) for scientific formulas."],
            ]),
            ("Date & Conversion Functions", [
                [("CURRENT_DATE / SYSDATE:", "navy"), " Live server timestamp."],
                ["DATEDIFF(d1, d2) / MONTHS_BETWEEN age math."],
                ["EXTRACT(YEAR FROM dob) pulls year cleanly."],
                ["COALESCE(x, 0) replaces missing NULL values."],
            ]),
        ],
        notes="Highlight that Scalar Functions return 1 output value per input row (unlike Aggregates which collapse groups!).",
    )
    d.add_sql(
        "Live SQL Scalar Functions Demo (Verified)", "HANDS-ON FUNCTIONS",
        "scalar_functions.sql — Verified via SQLite",
        [
            "-- Format uppercase name, char length & 5% grace marks",
            "SELECT",
            "  UPPER(name)           AS caps_name,",
            "  LENGTH(name)          AS name_len,",
            "  ROUND(marks * 1.05, 1) AS bonus_marks",
            "FROM Student",
            "WHERE dept_id IN (1, 3)",
            "ORDER BY roll;",
        ],
        "Scalar Output Trace",
        [
            [("UPPER('Aarav')", "blue"), " returns 'AARAV'."],
            [("LENGTH('Diya')", "teal"), " returns 4."],
            [("ROUND(88 * 1.05, 1)", "green"), " computes exact 92.4."],
        ],
        VOUT["mod04_functions"],
        code_pt=12.4,
        notes="Verify each number against the live SQLite console output on the right.",
    )
    d.add_diagram_slide(
        "SQL Joins Master Visual (Inner, Left, Right, Full)", "SQL JOINS VENN",
        svg("dbms_m4_joins_venn"),
        [("Remember: ", "navy"), ("INNER matches intersections; ", "charcoal"), ("LEFT keeps every left row", "teal"), (" (even unmatched!); ", "charcoal"), ("RIGHT keeps every right row", "amber"), ("; FULL preserves both sides padded with NULL.", "charcoal")],
        notes="Use the shaded Venn circles to make unmatched NULL padding crystal clear.",
        mark="M4_JOIN",
    )
    d.add_quad_slide(
        "Specialized Join Variants You Must Know", "JOIN VARIANTS",
        [
            ("1. INNER JOIN (Default JOIN)", [
                ["Returns rows where ", ("join condition matches", "green"), " in BOTH tables."],
                ["Drops orphans with no match."],
                ["FROM Student S INNER JOIN Dept D ON S.dept_id = D.dept_id"],
            ]),
            ("2. NATURAL JOIN", [
                ["Auto-matches ALL columns sharing ", ("identical names", "teal"), "."],
                ["Removes duplicate join column from result."],
                ["Caution: Risky if unrelated columns share a name (id)."],
            ]),
            ("3. CROSS JOIN (Cartesian)", [
                ["Every row of Table A paired with every row of Table B."],
                ["Row count = ", ("|A| x |B|", "red"), " (1000 x 1000 = 1,000,000!)."],
                ["Occurs accidentally if you forget ON or WHERE."],
            ]),
            ("4. SELF JOIN", [
                ["Joins a ", ("table with itself", "amber"), " using two different aliases (E1, E2)."],
                ["Classic Use: Find every Employee alongside their Manager's name."],
            ]),
        ],
        notes="Warn against accidental Cartesian Cross Joins and show how Self Join handles hierarchical Emp->Manager trees.",
    )
    d.add_table_slide(
        "SQL Joins Comparison & NULL Matching Rules", "JOIN MATRIX",
        [
            ["Join Type", "Matched Rows?", "Unmatched Left Rows?", "Unmatched Right Rows?", "Typical Use Case"],
            ["INNER JOIN", "Yes", "Dropped", "Dropped", "Students enrolled in valid departments"],
            ["LEFT OUTER JOIN", "Yes", "Kept (Right = NULL)", "Dropped", "All Depts + count (shows 0-student CyberSec!)"],
            ["RIGHT OUTER JOIN", "Yes", "Dropped", "Kept (Left = NULL)", "Mirror of LEFT JOIN keeping all right rows"],
            ["FULL OUTER JOIN", "Yes", "Kept (Right = NULL)", "Kept (Left = NULL)", "Full reconciliation between Invoices & Payments"],
            ["CROSS JOIN", "All pairs |A|x|B|", "All paired", "All paired", "Color x Size product SKU combinations"],
        ],
        [2.30, 1.55, 2.35, 2.35, 3.68],
        [("Tip: ", "red"), ("Wait — MySQL/SQLite simulate ", "charcoal"), ("FULL OUTER JOIN", "blue"), (" cleanly by taking ", "charcoal"), ("LEFT JOIN UNION RIGHT JOIN", "teal"), ("!", "charcoal")],
        notes="Contrast LEFT JOIN vs INNER JOIN: CyberSec with 0 students vanishes in INNER JOIN but stays in LEFT JOIN.",
        font_size=13.5,
    )
    d.add_sql(
        "Live SQL Joins: Matching & Outer (Verified)", "HANDS-ON JOINS",
        "joins_demo.sql — Verified via SQLite",
        [
            "-- 1. INNER JOIN: Only matched students & depts",
            "SELECT S.name, D.dname FROM Student S",
            "INNER JOIN Dept D ON S.dept_id = D.dept_id",
            "ORDER BY S.roll;",
            "",
            "-- 2. LEFT JOIN: Keep ALL Depts (including CyberSec=0!)",
            "SELECT D.dname, COUNT(S.roll) AS student_cnt",
            "FROM Dept D",
            "LEFT JOIN Student S ON D.dept_id = S.dept_id",
            "GROUP BY D.dept_id, D.dname;",
        ],
        "Why COUNT(S.roll) Beats COUNT(*)",
        [
            [("COUNT(*)", "red"), " would return ", ("1", "red"), " for empty CyberSec NULL row!"],
            [("COUNT(S.roll)", "green"), " skips NULLs and correctly returns ", ("0", "green"), "!"],
        ],
        VOUT["mod04_joins"],
        code_pt=11.8,
        notes="That COUNT(S.roll) vs COUNT(*) subtlety inside LEFT JOIN is a classic interview trap!",
    )
    d.add_split(
        "SQL Set Operations: UNION, INTERSECT & EXCEPT/MINUS", "SET OPERATORS",
        "Combining Two Query Result Sets",
        [
            [("UNION:", "blue"), " Combines A and B and removes duplicates (slower sort)."],
            [("UNION ALL:", "green"), " Keeps ALL rows including duplicates (", ("much faster!", "green"), ")."],
            [("INTERSECT:", "teal"), " Returns rows present in BOTH queries."],
            [("MINUS (Oracle) / EXCEPT (Std):", "red"), " Rows in A NOT in B."],
        ],
        "2 Mandatory Union-Compatibility Rules",
        [
            ["1. Both SELECT lists must have the ", ("EXACT SAME number of columns", "red"), "."],
            ["2. Corresponding columns must have ", ("compatible data types", "blue"), "."],
            ["Column headers come from the ", ("first SELECT", "amber"), "; ORDER BY goes at the very bottom!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Remind students: Joins combine columns horizontally; Set Operators stack rows vertically.",
    )
    d.add_split(
        "Aggregate Functions: Collapsing Groups into Metrics", "AGGREGATES",
        "The 5 Essential Aggregate Functions",
        [
            [("COUNT(*) vs COUNT(col):", "blue"), " Counts all rows vs counts non-NULL values."],
            [("SUM(col) & AVG(col):", "teal"), " Work on numeric columns (auto-skip NULLs!)."],
            [("MIN(col) & MAX(col):", "green"), " Work on numbers, strings AND dates!"],
            [("Distinct Mode:", "amber"), " COUNT(DISTINCT dept_id) counts unique depts only."],
        ],
        "Strict Aggregate Grouping Rules",
        [
            ["Cannot mix normal column & aggregate in SELECT without ", ("GROUP BY", "red"), "!"],
            ["Invalid: SELECT name, MAX(marks) FROM Student;"],
            ["Valid: ", ("SELECT dept_id, MAX(marks) FROM Student GROUP BY dept_id;", "green")],
            ["Every non-aggregated column in SELECT MUST appear in GROUP BY."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Always clarify why SELECT name, MAX(marks) is illegal without grouping or subqueries.",
        mark="M4_GRP",
    )
    d.add_diagram_slide(
        "GROUP BY, HAVING & Logical SQL Execution Order", "EXECUTION PIPELINE",
        svg("dbms_m4_groupby_exec"),
        [("Golden Insight: ", "red"), ("SQL writes SELECT first, yet runs ", "charcoal"), ("FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY", "teal"), (" — explaining why aliases fail in WHERE!", "charcoal")],
        notes="Walk carefully through steps 1 to 6 so students understand WHERE vs HAVING forever.",
    )
    d.add_table_slide(
        "WHERE vs HAVING Clause Comparison", "EXAM FAVORITE",
        [
            ["Dimension", "WHERE Clause", "HAVING Clause"],
            ["When It Executes", "BEFORE GROUP BY (filters raw rows)", "AFTER GROUP BY (filters summary groups)"],
            ["Aggregate Functions Allowed?", "NO (WHERE AVG(marks) > 80 = ERROR!)", "YES (HAVING AVG(marks) >= 85)"],
            ["Target Unit", "Individual row tuples", "Collapsed aggregate groups"],
            ["Performance Tip", "Put non-aggregate filters in WHERE first!", "Keep HAVING strictly for aggregate tests"],
        ],
        [2.75, 4.70, 4.78],
        [("Rule of Thumb: ", "teal"), ("Filter individual rows early with ", "charcoal"), ("WHERE", "blue"), ("; filter grouped summaries afterwards with ", "charcoal"), ("HAVING", "red"), (".", "charcoal")],
        notes="Show how putting non-aggregate filters in WHERE shrinks the data BEFORE sorting/grouping.",
        font_size=14.0,
    )
    d.add_sql(
        "Live SQL Grouping & HAVING Analytics (Verified)", "HANDS-ON GROUP BY",
        "groupby_having.sql — Verified via SQLite",
        [
            "-- Per-dept stats where avg marks >= 85 (excluding NULLs)",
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
        "Execution Order Trace",
        [
            ["1. FROM/JOIN matches 5 student rows."],
            ["2. GROUP BY forms 3 dept buckets."],
            ["3. ", ("HAVING avg >= 85", "red"), " keeps AI-ML (95) & Computer (90); drops IT!"],
        ],
        VOUT["mod04_groupby"],
        code_pt=11.8,
        notes="Point out why IT department (Kabir=78, Rohan=69 -> avg 73.5) got filtered out by HAVING.",
    )
    d.add_quad_slide(
        "Subqueries (Nested Queries): Types & Operators", "SUBQUERIES",
        [
            ("1. Single-Row Subquery", [
                ["Inner query returns ", ("exactly 1 scalar value", "blue"), "."],
                ["Uses =, >, < (WHERE marks > (SELECT AVG(marks)...))."],
            ]),
            ("2. Multi-Row: IN / ANY / ALL", [
                ["Inner query returns a ", ("list of values", "teal"), "."],
                [("> ANY", "green"), " = greater than min; ", ("> ALL", "red"), " = greater than max!"],
            ]),
            ("3. Non-Correlated vs Correlated", [
                [("Non-Correlated:", "navy"), " Inner query runs ", ("ONCE", "navy"), " independently."],
                [("Correlated:", "amber"), " Inner query references outer alias — re-runs per outer row!"],
            ]),
            ("4. EXISTS / NOT EXISTS", [
                ["Boolean test: TRUE as soon as inner query finds ", ("1+ matching row", "green"), "."],
                ["Often faster & safer with NULLs than NOT IN!"],
            ]),
        ],
        notes="Contrast scalar subqueries against multi-row ANY/ALL and high-speed EXISTS checks.",
        mark="M4_SUB",
    )
    d.add_diagram_slide(
        "SQL Views, TCL (ACID) & DCL (Security) Architecture", "VIEWS, TCL & DCL",
        svg("dbms_m4_tcl_views"),
        [("3 Enterprise Pillars: ", "navy"), ("Views hide sensitive columns cleanly; ", "charcoal"), ("TCL commits or rolls back to savepoints", "teal"), ("; ", "charcoal"), ("DCL grants or revokes user access", "red"), (".", "charcoal")],
        notes="Connect SQL Views (External Schema in Mod 1!), TCL transaction checkpoints, and DBA security commands.",
        mark="M4_VIEW",
    )
    d.add_sql(
        "Live SQL Subquery & VIEW Example (Verified)", "HANDS-ON VIEWS",
        "subquery_and_view.sql — Verified via SQLite",
        [
            "-- 1. Subquery: Students scoring above global average",
            "SELECT name, marks FROM Student",
            "WHERE marks > (SELECT AVG(marks) FROM Student)",
            "ORDER BY marks DESC;",
            "",
            "-- 2. Virtual VIEW hiding sensitive columns",
            "CREATE VIEW TopStudents AS",
            "SELECT roll, name, marks FROM Student WHERE marks >= 85;",
            "",
            "SELECT * FROM TopStudents ORDER BY roll;",
        ],
        "Views in Production",
        [
            ["Views store the ", ("SQL query, NOT duplicate rows", "blue"), "."],
            [("Updatable", "teal"), " only if referencing 1 base table without GROUP BY/DISTINCT."],
            ["Security: Grant read on TopStudents instead of base table!"],
        ],
        VOUT["mod04_sub_view"],
        code_pt=11.8,
        notes="Global average of (88, 92, 78, 95, 69) is 84.4/83.0 verified — trace how Meera(95), Diya(92), Aarav(88) pass!",
    )
    d.add_split(
        "TCL (COMMIT/ROLLBACK) & DCL (GRANT/REVOKE)", "CONTROL COMMANDS",
        "Transaction Control Language (TCL)",
        [
            [("COMMIT:", "green"), " Saves all pending DML changes permanently to disk."],
            [("ROLLBACK:", "red"), " Undoes all uncommitted changes since last COMMIT."],
            [("SAVEPOINT sp1 + ROLLBACK TO sp1:", "blue"), " Partial undo to a named checkpoint!"],
            ["Note: DDL statements (CREATE/DROP) trigger auto-commit."],
        ],
        "Data Control Language (DCL)",
        [
            [("GRANT SELECT, INSERT ON Student TO raj;", "teal"), " Gives specific table rights."],
            [("WITH GRANT OPTION:", "amber"), " Lets recipient forward rights further."],
            [("REVOKE INSERT ON Student FROM raj;", "red"), " Withdraws assigned permission immediately."],
            ["Enforces Principle of Least Privilege in multi-user DBs."],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Preview how TCL commands guarantee atomicity before Module 7 dives deep into ACID transactions.",
    )
    d.add_three_col_slide(
        "How DBMS Processes & Optimizes a SQL Query", "QUERY PROCESSING",
        [
            ("Step 1: Parsing & Translation", [
                ["Checks SQL syntax & verifies column/table names in Data Dictionary."],
                ["Translates SQL into internal ", ("Relational Algebra tree", "blue"), "."],
            ]),
            ("Step 2: Cost Optimization", [
                ["Generates multiple equivalent algebra plans using heuristic rules."],
                ["Estimates I/O & CPU cost using table size & ", ("index histograms", "teal"), "."],
            ]),
            ("Step 3: Execution Plan Run", [
                ["Picks cheapest plan (e.g., ", ("Push σ Filter before Join", "green"), "!)."],
                ["Executes operators via pipelining or temporary buffers."],
            ]),
        ],
        notes="Close Module 4 by connecting SQL directly to Relational Algebra (Module 5) inside the query optimizer!",
        mark="M4_QP",
    )
    d.add_split(
        "Worked SQL Wildcards, Subqueries & Open-Source DBMS", "EXTRAS & RECAP",
        "Pattern Wildcards & Subquery Operators (IN / EXISTS)",
        [
            [("LIKE Wildcards:", "blue"), " % matches 0+ chars ('A%'), _ matches strictly 1 char ('_a%')."],
            [("BETWEEN & IN:", "teal"), " Inclusive range bounds & clean multi-value list tests cleanly."],
            [("IN vs EXISTS:", "green"), " IN compares value against subquery set; EXISTS short-circuits TRUE on first match!"],
        ],
        "Open-Source vs Commercial DBMS Engines (P210)",
        [
            [("Open-Source (Free/Community):", "green"), " MySQL, PostgreSQL, MariaDB, SQLite — massive cloud adoption!"],
            [("Commercial Enterprise:", "amber"), " Oracle DB, Microsoft SQL Server, IBM DB2 — dedicated vendor SLA, clustering & enterprise tooling!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Covers SQL Operators wildcards + Open-Source vs Commercial comparison cleanly.",
    )
    d.add_thank_you("MODULE 4 COMPLETE", "Next Up: Module 5 — Relational Model & Relational Algebra (σ, π, ⋈, ÷)")
    d.save()

    build_dbms_notes_pdf(
        {
            "mod_num": "Module 4",
            "title": "SQL Concepts - II (Functions, Joins, Grouping, Subqueries & Views)",
            "subtitle": "SECE2280 DBMS — Built-in Functions, Joins, GROUP BY/HAVING, Subqueries, Views, TCL & DCL",
            "weightage": "06 Hrs | 12%",
            "sections": [
                {
                    "badge": "Functions & Joins",
                    "title": "Built-In Scalar Functions & Multi-Table SQL Joins",
                    "bullets": [
                        '<span class="kb">Scalar Functions:</span> Return 1 value per row — UPPER(), LENGTH(), SUBSTR(), ROUND(), MOD(), COALESCE().',
                        '<span class="kt">INNER JOIN:</span> Only matching key pairs; <span class="kg">LEFT/RIGHT/FULL OUTER JOIN:</span> Keep unmatched rows padded with NULL.',
                        '<span class="kw">SELF JOIN:</span> Joins a table to itself via aliases (e.g., Employee-Manager hierarchy); <span class="kb">CROSS JOIN:</span> Full Cartesian product |A| x |B|.',
                    ],
                    "diagram": svg("dbms_m4_joins_venn"),
                },
                {
                    "badge": "Grouping",
                    "title": "Aggregate Functions, GROUP BY, HAVING & Execution Order",
                    "bullets": [
                        '<span class="kb">Aggregates:</span> COUNT(*), COUNT(col), SUM(), AVG(), MIN(), MAX(). COUNT(col) ignores NULLs!',
                        '<span class="kw">Logical Execution Order:</span> FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> DISTINCT -> ORDER BY -> LIMIT.',
                    ],
                    "tip": "WHERE filters raw rows BEFORE grouping (no aggregates allowed); HAVING filters summary groups AFTER grouping.",
                    "diagram": svg("dbms_m4_groupby_exec"),
                    "code": {
                        "title": "Verified Dept Analytics with GROUP BY & HAVING",
                        "body": "SELECT D.dname, COUNT(S.roll) AS cnt, ROUND(AVG(S.marks),1) AS avg_m, MAX(S.marks)\nFROM Dept D JOIN Student S ON D.dept_id = S.dept_id\nGROUP BY D.dname HAVING AVG(S.marks) >= 85.0;",
                        "output": VOUT["mod04_groupby"].replace("\n", "  |  "),
                    },
                },
                {
                    "badge": "Nesting & Control",
                    "title": "Subqueries, Views, TCL, DCL & Query Processing",
                    "bullets": [
                        '<span class="kb">Subqueries:</span> Single-row (=, >), Multi-row (IN, ANY, ALL), Correlated (references outer row), and fast boolean EXISTS.',
                        '<span class="kt">SQL Views:</span> Stored virtual query masking private columns and simplifying complex multi-join reports.',
                        '<span class="kg">TCL & DCL:</span> COMMIT / ROLLBACK / SAVEPOINT ensure safe transaction boundaries; GRANT / REVOKE control user privileges.',
                    ],
                    "diagram": svg("dbms_m4_tcl_views"),
                },
            ],
            "quiz": [
                ("Why can't you use a SELECT column alias inside a WHERE clause?", "Because SQL executes FROM and WHERE before evaluating SELECT expressions."),
                ("What is the difference between Correlated Subquery and EXISTS?", "EXISTS stops scanning inner rows as soon as ONE matching record is found, making it faster on large tables."),
                ("When is a SQL View NOT directly updatable?", "When the View contains joins, GROUP BY, HAVING, DISTINCT, or aggregate functions."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-04 - SQL Concepts - II Notes.pdf"),
        TEMP_DIR,
    )


if __name__ == "__main__":
    build_mod1()
    build_mod2()
    build_mod3()
    build_mod4()
    print("Modules 1-4 PPTXs & A4 Notes PDFs complete!")
