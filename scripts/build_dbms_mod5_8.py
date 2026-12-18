"""Build SECE2280 DBMS Lecture PPTXs + A4 Notes PDFs for Modules 5 to 8."""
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
# MODULE 5: RELATIONAL MODEL & RELATIONAL ALGEBRA (05 Hrs | 12%)
# ==============================================================================
def build_mod5():
    d = DBMSDeck(
        "Module 5",
        os.path.join(LEC_SLIDES, "MOD-05 - Relational Model - Slides.pptx"),
        18,
    )
    d.add_cover(
        "MODULE 5  •  RELATIONAL CORE  •  05 HRS | 12%",
        "Relational Model & Relational Algebra Foundations",
        [("Tuples, Degree & Keys, ", "teal"), ("Codd Integrity Rules, ", "blue"), ("Algebra Operators (σ, π, ⋈, ÷)", "amber")],
        [
            ("RELATIONAL DATA MODEL", "Relation, Attribute, Domain, Degree & Cardinality"),
            ("FUNDAMENTAL ALGEBRA", "Selection, Projection, Union, Difference, Product, Rename"),
            ("DERIVED & JOINS", "Intersection, Natural Join, Outer Joins & Division"),
        ],
        "Module 5 formalizes how SQL queries work mathematically under the hood using Codd's Relational Model and Relational Algebra.",
    )
    d.add_roadmap(
        "Module 5 Learning Roadmap", "MODULE 5 OUTLINE",
        [
            ("1. Relational Terminology", "Relation, Tuple, Attribute, Domain, Degree & Cardinality.", "M5_TERM"),
            ("2. Keys & Integrity Rules", "Super, Candidate, Primary, Foreign & Entity Integrity.", "M5_KEYS"),
            ("3. Unary Algebra (σ, π, ρ)", "Horizontal row filtering, vertical projection & renaming.", "M5_UNARY"),
            ("4. Set Operations (∪, ∩, −)", "Union-compatibility, Cartesian Product (×) & Division.", "M5_SET"),
            ("5. Joins in Algebra (⋈, ⟕)", "Theta, Equi, Natural, Left, Right & Full Outer Joins.", "M5_JOIN"),
            ("6. Solved Numerical Queries", "University exam queries + Algebra vs SQL comparison.", "M5_SOLVE"),
        ],
        "Navigate cleanly across Relational Model terms, integrity rules, and algebraic query operators.",
    )
    d.add_story_hero_slide(
        "How E. F. Codd Replaced Tangled Pointer DBs", "INTUITION FIRST",
        "Before 1970: Chasing Hard-Coded Disk Pointers Like a Maze!",
        [
            "In 1960s Hierarchical/Network databases, developers had to write ", ("nested pointer loops", "red"),
            " manually to navigate parent-child disk links. ", ("Dr. E. F. Codd (1970)", "teal"),
            " proved that simple ", ("2D Mathematical Relations (Sets of Tuples)", "blue"),
            " paired with algebraic operators let query optimizers find optimal paths automatically!",
        ],
        [
            ("1. Simple Table Grid", [["Data modeled cleanly as ", ("Rows (Tuples)", "teal"), " and Columns."]]),
            ("2. Closure Property", [["Every Algebra operator takes Relations and outputs a ", ("Relation", "green"), "."]]),
            ("3. Engine Blueprint", [["SQL compiles directly into ", ("Algebra Trees", "blue"), " inside DBMS!"]]),
        ],
        notes="Explain why Closure is crucial: it lets us nest operators like π_name(σ_spi>8(Student)) cleanly.",
        mark="M5_TERM",
    )
    d.add_quad_slide(
        "Core Relational Model Vocabulary", "RELATIONAL TERMS",
        [
            ("1. Relation & Tuple", [
                [("Relation:", "navy"), " A 2D table having a header schema & data body."],
                [("Tuple:", "teal"), " A single row/record representing one entity instance."],
                ["No two tuples in a mathematical Relation can be identical!"],
            ]),
            ("2. Attribute & Domain", [
                [("Attribute:", "blue"), " Named column of a relation (RollNo, Name, SPI)."],
                [("Domain:", "amber"), " Set of permitted atomic values (e.g., SPI in 0.0..10.0)."],
                ["Attribute values must be atomic (First Normal Form)."],
            ]),
            ("3. Degree vs Cardinality", [
                [("Degree (Arity):", "red"), " Total number of ", ("COLUMNS / Attributes", "red"), "."],
                [("Cardinality:", "green"), " Total number of ", ("ROWS / Tuples", "green"), " at an instant."],
                ["Degree is fixed by schema; Cardinality fluctuates daily."],
            ]),
            ("4. NULL & Schema Notation", [
                [("Relation Schema:", "teal"), " R(A1, A2, ..., An) e.g. Student(RollNo, Name, SPI)."],
                [("NULL:", "red"), " Special marker meaning Unknown or Not Applicable."],
            ]),
        ],
        notes="Students frequently confuse Degree vs Cardinality in 1-mark MCQs — remind: D=Degree/Cols, C=Cardinality/Count of Rows.",
    )
    d.add_split(
        "Properties of a Relation & Schema vs Instance", "RELATION RULES",
        "Six Mathematical Properties of Relations",
        [
            ["1. Relation name is distinct from all other tables in DB."],
            ["2. Every cell holds strictly ", ("ONE atomic value", "teal"), " (no lists)."],
            ["3. Attribute names within a table must be unique."],
            ["4. ", ("Column order does NOT matter", "blue"), "; column meaning comes from name."],
            ["5. ", ("Row order does NOT matter", "blue"), " (it is a Set, not an array!)."],
            ["6. ", ("No duplicate tuples", "red"), " allowed cleanly in strict Relational Model."],
        ],
        "Schema R vs Instance r(R)",
        [
            [("Relation Schema (Intension):", "navy"), " Student(RollNo: int, Name: str, Branch: str, SPI: float)."],
            ["Time-invariant structural design defined via DDL."],
            [("Relation Instance (Extension):", "green"), " Actual set of tuples loaded right now ({101 Raju, 102 Meet})."],
            ["Changes continuously via INSERT, UPDATE, DELETE."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Note the subtle gap: pure Relational Model forbids duplicate rows, whereas SQL SELECT keeps duplicates unless DISTINCT is used.",
    )
    d.add_three_col_slide(
        "Keys & Codd Integrity Constraints", "INTEGRITY RULES",
        [
            ("Super, Candidate & Primary", [
                [("Super Key:", "navy"), " Uniquely identifies rows (may include redundant cols)."],
                [("Candidate Key:", "teal"), " ", ("Minimal", "red"), " Super Key (no proper subset is a SK)."],
                [("Primary Key:", "blue"), " Designated CK; Alternate = remaining CKs."],
            ]),
            ("Entity & Domain Integrity", [
                [("Domain Integrity:", "green"), " Column value must belong to its Domain (e.g., age >= 0)."],
                [("Entity Integrity:", "red"), " NO part of a ", ("Primary Key may be NULL", "red"), " — else row becomes unidentifiable!"],
            ]),
            ("Referential Integrity", [
                ["Foreign Key (FK) in Table R1 references Primary Key in R2."],
                ["Rule: FK value must ", ("match an existing R2 PK OR be NULL", "teal"), "."],
                ["Prevents dangling orphan pointers forever."],
            ]),
        ],
        notes="Emphasize Entity Integrity (PK != NULL) and Referential Integrity (FK must exist in Parent).",
        mark="M5_KEYS",
    )
    d.add_diagram_slide(
        "Relational Algebra: Anatomy, σ & π Operators", "ALGEBRA ENGINE",
        svg("dbms_m5_rel_model"),
        [("Geometric Mnemonic: ", "navy"), ("Selection σ_cond(R) ", "blue"), ("slices HORIZONTALLY (filters rows) without altering columns; ", "charcoal"), ("Projection π_cols(R) ", "red"), ("slices VERTICALLY (picks columns) and auto-eliminates duplicates!", "charcoal")],
        notes="Highlight the duplicate-removal difference: π automatically deduplicates, whereas SQL SELECT requires DISTINCT.",
        mark="M5_UNARY",
    )
    d.add_split(
        "Unary Relational Algebra Operators (σ, π, ρ)", "UNARY OPERATORS",
        "Selection (σ) & Projection (π)",
        [
            [("Selection σ_p(R):", "blue"), " Picks subset of rows satisfying predicate p."],
            ["Connectives: ^ (AND), v (OR), ¬ (NOT). Degree stays same; Cardinality shrinks."],
            [("Projection π_L(R):", "red"), " Extracts column list L; automatically ", ("drops duplicates", "red"), "."],
            [("Composition:", "teal"), " π_Name(σ_SPI>8.5 AND Branch='CE'(Student))"],
        ],
        "Rename Operator ρ (Rho)",
        [
            ["Renames a relation and/or its column attributes."],
            [("Syntax:", "amber"), " ρ_S(B1, B2, ..., Bn)(R) or ρ_NewName(R)."],
            [("Why Essential:", "green"), " Needed before ", ("Self-Joins", "green"), " (e.g., comparing Student S1 vs Student S2 for highest SPI) or naming computed outputs cleanly."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Show how composition nests Projection outside Selection cleanly.",
    )
    d.add_three_col_slide(
        "Binary Set Operators: Union, Intersection & Difference", "SET OPERATORS",
        [
            ("Union Compatibility Rules", [
                ["Before computing R ∪ S, R ∩ S, or R − S:"],
                ["1. Both must have the ", ("SAME Degree (columns)", "red"), "."],
                ["2. Domain(Ri) must equal ", ("Domain(Si)", "blue"), " column by column."],
            ]),
            ("Union (∪) & Difference (−)", [
                [("R ∪ S:", "teal"), " All tuples in R or S (duplicates removed)."],
                [("R − S:", "red"), " Tuples in R that are ", ("NOT in S", "red"), " (order matters: R−S != S−R!)."],
                ["Example: Students in Sports − NSS."],
            ]),
            ("Intersection (∩) Derivation", [
                [("R ∩ S:", "green"), " Tuples in BOTH R and S."],
                ["Derived Operator Identity:"],
                [("R ∩ S  ==  R − (R − S)", "amber"), "."],
                ["Commutative & Associative."],
            ]),
        ],
        notes="Remind students which operators are Fundamental (σ, π, ∪, −, ×, ρ) vs Derived (∩, ⋈, ÷).",
        mark="M5_SET",
    )
    d.add_split(
        "Cartesian Product (×) & Derived Join Operators (⋈)", "JOINS IN ALGEBRA",
        "Cartesian Product (R × S)",
        [
            ["Cross-pairs EVERY row of R with EVERY row of S."],
            ["If R has r rows, deg p and S has s rows, deg q:"],
            ["Result size = ", ("r x s rows", "red"), " and ", ("p + q columns", "blue"), "."],
            ["Disambiguate duplicate names via R.col and S.col."],
        ],
        "Theta Join (⋈_θ), Equijoin & Natural Join (⋈)",
        [
            [("Theta Join:", "teal"), " R ⋈_θ S  =  σ_θ(R × S) (filters arbitrary condition θ)."],
            [("Equijoin:", "blue"), " Special Theta Join using equality = only."],
            [("Natural Join (R ⋈ S):", "green"), " Equijoin on ALL common attribute names, automatically ", ("dropping duplicate join columns", "green"), "!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Trace how Natural Join = Cartesian Product -> Equi-Filter -> Project unique columns.",
        mark="M5_JOIN",
    )
    d.add_diagram_slide(
        "Complete Algebra Map: Set Ops, Joins & Division", "COMPLETE REFERENCE",
        svg("dbms_m5_alg_ops"),
        [("Key Symbols: ", "navy"), ("Natural Join ⋈ matches common names; ", "charcoal"), ("Left Outer ⟕ / Right ⟖ / Full ⟗", "red"), (" preserve unmatched tuples padded with NULL; ", "charcoal"), ("Division ÷", "amber"), (" solves 'FOR ALL' queries cleanly.", "charcoal")],
        notes="Check all 6 cards on this diagram carefully — students can keep it as their 1-page Relational Algebra cheat sheet.",
    )
    d.add_split(
        "Understanding Division (R ÷ S) & Outer Joins", "SPECIALIZED OPS",
        "Division (R ÷ S) for Universal Queries",
        [
            [("Goal:", "amber"), " Find X values in R(X, Y) paired with ", ("EVERY Y value in S(Y)", "red"), "."],
            [("Example:", "blue"), " Enrolled(RollNo, Sub) ÷ CoreSubjects(Sub) -> finds students taking ALL core subjects!"],
            [("Formula Identity:", "teal"), " π_X(R) − π_X((π_X(R) × S) − R)."],
        ],
        "Outer Joins (⟕, ⟖, ⟗) Preventing Data Loss",
        [
            ["Inner Join ⋈ silently drops unmatched students/departments."],
            [("Left Outer (R ⟕ S):", "blue"), " Keeps all R rows; unmatched S cols = NULL."],
            [("Right Outer (R ⟖ S):", "teal"), " Keeps all S rows; unmatched R cols = NULL."],
            [("Full Outer (R ⟗ S):", "green"), " Keeps unmatched tuples from BOTH relations!"],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Division is one of the trickiest algebra operators — break down (π_X(R)×S)−R step-by-step using a 3-row whiteboard trace.",
    )
    d.add_split(
        "Solved University Exam Queries: Student & Bank Schemas", "WORKED NUMERICALS",
        "Schema: Student(RollNo, Name, Branch, SPI)",
        [
            ["1. List CE students with SPI > 8.5:"],
            [("σ_(Branch='CE' ^ SPI>8.5)(Student)", "blue")],
            ["2. Names & SPI of CE students sorted? Project first:"],
            [("π_(Name, SPI)(σ_(Branch='CE')(Student))", "teal")],
            ["3. Students NOT in IT branch:"],
            [("π_Name(σ_(Branch!='IT')(Student))", "green")],
        ],
        "Banking Schema: Account & Depositor",
        [
            ["Schema: Depositor(C_Name, Acc_No), Borrower(C_Name, Loan_No)"],
            ["4. Customers with BOTH Account & Loan:"],
            [("π_C_Name(Depositor) ∩ π_C_Name(Borrower)", "teal")],
            ["5. Customers with Loan ONLY (no Account):"],
            [("π_C_Name(Borrower) − π_C_Name(Depositor)", "red")],
            ["6. Branches with balance > 10000: π_BName(σ_Bal>10000(Account))"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Walk through all 6 GTU/PPSU past exam queries carefully.",
        mark="M5_SOLVE",
    )
    d.add_split(
        "Extended Algebra (Grouping G) & Relational Calculus", "EXTENDED & CALCULUS",
        "Extended Projection & Grouping (G)",
        [
            [("Arithmetic Projection:", "blue"), " π_(Name, Marks*1.05)(Student) computes derived cols."],
            [("Grouping Operator (G):", "teal"), " _(Branch) G _(AVG(SPI), COUNT(RollNo))(Student)."],
            ["Computes per-branch aggregates mathematically like SQL GROUP BY!"],
        ],
        "Relational Calculus (Non-Procedural)",
        [
            ["Specifies ", ("WHAT properties", "amber"), " the answer must satisfy (no step order!)."],
            [("Tuple Relational Calculus (TRC):", "navy"), " { t | t in Student ^ t.SPI > 8.5 }."],
            [("Domain Relational Calculus (DRC):", "green"), " { <r,n> | <r,n,b,s> in Student ^ s > 8.5 }."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Clarify: Relational Algebra = Procedural (HOW); Relational Calculus = Declarative (WHAT).",
    )
    d.add_table_slide(
        "Relational Algebra vs SQL: Side-by-Side Mapping", "CONCEPT BRIDGE",
        [
            ["Operation Concept", "Relational Algebra Expression", "Equivalent SQL Statement"],
            ["Row Filter (Horizontal)", "σ_(SPI >= 8.0)(Student)", "SELECT * FROM Student WHERE SPI >= 8.0;"],
            ["Column Pick (Vertical)", "π_(Name, Branch)(Student)", "SELECT DISTINCT Name, Branch FROM Student;"],
            ["Natural Join", "Student ⋈ Result", "SELECT * FROM Student NATURAL JOIN Result;"],
            ["Theta / Condition Join", "Student ⋈_(S.did=D.did) Dept", "SELECT * FROM Student S JOIN Dept D ON S.did=D.did;"],
            ["Set Difference", "π_id(Cust) − π_id(Borrow)", "SELECT id FROM Cust MINUS/EXCEPT SELECT id FROM Borrow;"],
        ],
        [2.75, 4.10, 5.38],
        [("Key Contrast: ", "red"), ("Algebra is ", "charcoal"), ("Procedural & Set-based (auto-deduplicates π)", "blue"), ("; SQL is ", "charcoal"), ("Declarative & Multiset/Bag-based (keeps duplicates by default)", "teal"), (".", "charcoal")],
        notes="Bridge Modules 3-4 directly onto Module 5 mathematical notation.",
        font_size=13.5,
    )
    d.add_split(
        "Worked Rename (ρ) Max-CPI & Aggregate (G) Queries", "WORKED QUERIES",
        "Find Maximum CPI Using Cross Product & Rename (P203)",
        [
            ["Relation Student(Rno, Name, CPI). Problem: Find Max CPI WITHOUT Aggregate!"],
            ["Step 1: Self-join non-max rows: π A.CPI (σ A.CPI < B.CPI (ρA(Student) x ρB(Student)))."],
            ["Step 2: Subtract non-max from ALL CPIs: ", ("π CPI(Student) − NonMax!", "green"), " Leaves strictly Max CPI!"],
        ],
        "Grouping & Aggregate Operator G / γ (P207–P208)",
        [
            ["Syntax:  ", ("Branch G avg(CPI), max(CPI), count(Rno) (Student)", "blue")],
            ["Groups tuples by Branch (CE, EC, ME), computing count/sum/avg/min/max per bucket cleanly!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Classic tricky GTU/University Relational Algebra problem using ρ Rename minus non-max values!",
    )
    d.add_split(
        "Module 5 Key Takeaways & Exam Checklist", "SUMMARY",
        "Must-Remember Exam Points",
        [
            [("6 Fundamental Operators:", "blue"), " σ, π, ∪, −, ×, ρ (all others derive from these!)."],
            [("Degree vs Cardinality:", "teal"), " Columns count vs Rows count."],
            [("Entity Integrity:", "red"), " Primary Key can NEVER contain NULL."],
            [("Division (÷):", "amber"), " Handles universal 'all items' matching cleanly."],
        ],
        "Top University Exam Questions",
        [
            ["1. Define ", ("Super, Candidate, Primary & Foreign Keys", "blue"), " with example."],
            ["2. Explain Selection, Projection, Natural Join & Division with tables."],
            ["3. Write Relational Algebra expressions for ", ("5 given English queries", "teal"), "."],
            ["4. Compare ", ("Inner Join vs Left/Right/Full Outer Join", "red"), " cleanly."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Wrap up Module 5 before diving into Module 6: Database Normalization.",
    )
    d.add_thank_you("MODULE 5 COMPLETE", "Next Up: Module 6 — Normalization (FDs, 1NF to BCNF & 4NF)")
    d.save()

    build_dbms_notes_pdf(
        {
            "mod_num": "Module 5",
            "title": "Relational Model & Relational Algebra",
            "subtitle": "SECE2280 DBMS — Relations, Keys, Codd Integrity Constraints & Algebraic Operators",
            "weightage": "05 Hrs | 12%",
            "sections": [
                {
                    "badge": "Relational Basics",
                    "title": "Relation, Tuple, Attribute, Domain, Degree, Cardinality & Integrity",
                    "bullets": [
                        '<span class="kb">Degree (Arity) vs Cardinality:</span> Degree = number of columns; Cardinality = number of rows (tuples).',
                        '<span class="kt">Keys:</span> Super Key -> Candidate Key (minimal) -> Primary Key (chosen CK) + Alternate Keys + Foreign Keys.',
                        '<span class="kw">Entity & Referential Integrity:</span> Primary Key can NEVER be NULL; Foreign Key must either match a valid Parent PK or be NULL.',
                    ],
                    "diagram": svg("dbms_m5_rel_model"),
                },
                {
                    "badge": "Operators",
                    "title": "Fundamental & Derived Relational Algebra Operators",
                    "bullets": [
                        '<span class="kb">6 Fundamental Operators:</span> Selection (σ), Projection (π), Union (∪), Set Difference (−), Cartesian Product (×), Rename (ρ).',
                        '<span class="kt">Derived Operators:</span> Intersection (R ∩ S = R − (R − S)), Theta/Equi/Natural Join (⋈), Division (÷) and Outer Joins (⟕, ⟖, ⟗).',
                        '<span class="kw">Union Compatibility:</span> Both relations must share identical Degree and compatible column Domains before ∪, ∩, or −.',
                    ],
                    "diagram": svg("dbms_m5_alg_ops"),
                },
                {
                    "badge": "Worked Queries",
                    "title": "Solved Relational Algebra Queries (Student & Bank)",
                    "table": {
                        "headers": ["English Query", "Relational Algebra Expression"],
                        "rows": [
                            ["CE students with SPI > 8.5", "σ_(Branch='CE' ^ SPI>8.5)(Student)"],
                            ["Names of CE toppers (SPI >= 9)", "π_Name(σ_(Branch='CE' ^ SPI>=9)(Student))"],
                            ["Customers with Loan ONLY", "π_CName(Borrower) − π_CName(Depositor)"],
                            ["Customers with BOTH Account & Loan", "π_CName(Depositor) ∩ π_CName(Borrower)"],
                            ["Students in ALL core courses", "π_(Roll, Course)(Enrolled) ÷ CoreCourses"],
                        ],
                    },
                    "tip": "Unlike SQL SELECT, Algebra Projection π automatically removes duplicate rows without needing DISTINCT!",
                },
            ],
            "quiz": [
                ("What are the 6 fundamental operators in Relational Algebra?", "Selection (σ), Projection (π), Union (∪), Set Difference (−), Cartesian Product (×), and Rename (ρ)."),
                ("How is Intersection expressed using fundamental operators?", "R ∩ S = R − (R − S)."),
                ("Distinguish Degree vs Cardinality if a Student table has 5 columns and 120 rows.", "Degree = 5 (columns/attributes), Cardinality = 120 (rows/tuples)."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-05 - Relational Model Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 6: NORMALIZATION (07 Hrs | 15%)
# ==============================================================================
def build_mod6():
    d = DBMSDeck(
        "Module 6",
        os.path.join(LEC_SLIDES, "MOD-06 - Normalization - Slides.pptx"),
        20,
    )
    d.add_cover(
        "MODULE 6  •  NORMALIZATION  •  07 HRS | 15%",
        "Functional Dependencies & Database Normalization",
        [("FDs & Closure X+, ", "teal"), ("Canonical Cover Fc, ", "blue"), ("1NF, 2NF, 3NF, BCNF & 4NF", "amber")],
        [
            ("DEPENDENCY THEORY", "FDs, Trivial vs Non-Trivial, Closure X+ & Canonical Cover"),
            ("DECOMPOSITION THEORY", "Lossless-Join Property & Dependency Preservation"),
            ("NORMAL FORMS", "Step-by-Step 1NF -> 2NF -> 3NF -> BCNF -> 4NF Proofs"),
        ],
        "Module 6 teaches mathematical schema refinement to eliminate redundancy, update anomalies, and lossy joins.",
    )
    d.add_roadmap(
        "Module 6 Learning Roadmap", "MODULE 6 OUTLINE",
        [
            ("1. Redundancy & 3 Anomalies", "Insertion, Update & Deletion anomalies in bad tables.", "M6_ANOM"),
            ("2. Functional Dependencies (FD)", "Trivial vs Non-Trivial FDs & Armstrong Axioms.", "M6_FD"),
            ("3. Closure X+ & Keys Algorithm", "Computing (AG)+ on R(A,B,C,G,H,I) & Candidate Keys.", "M6_CLOS"),
            ("4. Canonical Cover & Lossless", "Extraneous attributes, Fc steps & Lossless-Join tests.", "M6_CAN"),
            ("5. Normal Forms: 1NF, 2NF, 3NF", "Atomic cells, killing Partial & Transitive FDs.", "M6_NF13"),
            ("6. BCNF, MVD (4NF) & Case Study", "BCNF strict rule, 3NF vs BCNF & Contract Case Study.", "M6_BCNF"),
        ],
        "Navigate across FDs, Closure numericals, and every Normal Form using Slide 2 links.",
    )
    d.add_story_hero_slide(
        "Why One Giant Excel Sheet Corrupts a College Database", "INTUITION FIRST",
        "The Unnormalized Student_Dept Spreadsheet Disaster",
        [
            "Suppose PPSU dumps ", ("Roll, StudentName, Dept, HOD_Name, HOD_Cabin", "red"),
            " into ONE massive flat table. Every time ", ("500 CSE students", "blue"),
            " register, 'Dr. Mehta — Block B' gets typed ", ("500 times!", "red"),
            " Worse, you cannot store a brand-new AI-ML department until a student enrolls. ",
            ("Normalization", "green"), " decomposes messy mega-tables into clean linked schemas.",
        ],
        [
            ("1. Store Each Fact ONCE", [["Separate Student & Dept tables stop ", ("500x repetition", "teal"), "."]]),
            ("2. Zero Contradictions", [["Updating HOD once updates all students automatically."]]),
            ("3. Lossless Reconstruction", [["SQL Joins recover every original row with ", ("zero spurious junk", "green"), "."]]),
        ],
        notes="Connect spreadsheets students know well to why flat unnormalized tables break in multi-user databases.",
        mark="M6_ANOM",
    )
    d.add_diagram_slide(
        "Update Anomalies: Insertion, Modification & Deletion", "WHY NORMALIZE?",
        svg("dbms_m6_anomalies"),
        [("3 Anomalies in Unnormalized Tables: ", "navy"), ("1. Cannot add empty Dept (Insertion); ", "blue"), ("2. Partial edit leaves mismatched HODs (Update); ", "amber"), ("3. Deleting last student erases Dept metadata (Deletion)!", "red")],
        notes="Trace all three anomalies directly against the Student_Dept rows shown at the top.",
    )
    d.add_three_col_slide(
        "Functional Dependencies (FD) & Armstrong's Axioms", "FD THEORY",
        [
            ("FD Definition & Types", [
                [("X -> Y:", "navy"), " Knowing X uniquely determines Y (RollNo -> Name)."],
                [("Trivial FD:", "green"), " Y is a subset of X ({Roll, Name} -> Name) — ALWAYS true."],
                [("Non-Trivial FD:", "red"), " Y is NOT subset of X (Roll -> Dept)."],
                [("Completely Non-Trivial:", "blue"), " X ∩ Y = Empty."],
            ]),
            ("3 Primary Armstrong Axioms", [
                [("1. Reflexivity:", "blue"), " If Y ⊆ X, then X -> Y."],
                [("2. Augmentation:", "teal"), " If X -> Y, then XZ -> YZ."],
                [("3. Transitivity:", "red"), " If X -> Y & Y -> Z, then X -> Z."],
                ["Sound & Complete for finding F+!"],
            ]),
            ("3 Useful Secondary Rules", [
                [("4. Union:", "green"), " If X -> Y and X -> Z, then X -> YZ."],
                [("5. Decomposition:", "amber"), " If X -> YZ, then X -> Y and X -> Z."],
                [("6. Pseudotransitivity:", "navy"), " X -> Y and WY -> Z implies WX -> Z."],
            ]),
        ],
        notes="Students must know how to prove Union/Decomposition quickly from Reflexivity, Augmentation, and Transitivity.",
        mark="M6_FD",
    )
    d.add_diagram_slide(
        "Computing Attribute Closure (X+) & Candidate Keys", "CLOSURE ALGORITHM",
        svg("dbms_m6_fd_closure"),
        [("Speed Formula: ", "red"), ("Never enumerate giant F+! Compute ", "charcoal"), ("X+ (Attribute Closure)", "teal"), (" by iterating through FDs: if X+ covers ALL attributes R, then X is a ", "charcoal"), ("Superkey!", "green")],
        notes="Walk through the exact Korth R(A,B,C,G,H,I) worked example for (AG)+ = ABCGHI!",
        mark="M6_CLOS",
    )
    d.add_split(
        "Finding Candidate Keys & Canonical Cover (Fc)", "KEY & COVER ALGO",
        "4-Step Shortcut to Find All Candidate Keys",
        [
            ["1. Group attributes into ", ("L-only, M (Both sides), R-only", "blue"), ", Neither."],
            ["2. Attributes ", ("NEVER on RHS", "red"), " (Essential) MUST belong to EVERY Candidate Key!"],
            ["3. Test Essential+ closure. If it equals R -> ONLY 1 Candidate Key!"],
            ["4. Else add middle-set attributes one by one until minimal closure = R."],
        ],
        "Canonical Cover (Fc) Simplification Steps",
        [
            ["Minimal equivalent set of FDs with ", ("no redundant FDs/attrs", "teal"), ":"],
            ["Step 1: Combine same LHS (A->B, A->C -> A->BC) via Union."],
            ["Step 2: Drop ", ("Extraneous LHS attributes", "red"), " (e.g. if B in (A)+, B is extra in AB->C)."],
            ["Step 3: Drop ", ("Extraneous RHS attributes", "amber"), " (deducible from remaining FDs)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Demonstrate the Essential-attribute shortcut (L-only) — it cuts 5-minute Candidate Key problems down to 20 seconds!",
        mark="M6_CAN",
    )
    d.add_quad_slide(
        "Good Decomposition: Lossless & Preserving", "DECOMPOSITION TESTS",
        [
            ("1. What Is Decomposition?", [
                ["Splitting relation R into smaller sub-relations R1, R2."],
                ["Bad split causes ", ("Lossy Join (spurious fake tuples!)", "red"), "."],
                ["Rule 1: R1 ∪ R2 must equal ALL attributes of R."],
            ]),
            ("2. Lossless-Join Condition (Mandatory!)", [
                ["For binary split R into (R1, R2) to be ", ("LOSSLESS", "green"), ":"],
                [("Either (R1 ∩ R2) -> R1  OR  (R1 ∩ R2) -> R2", "red"), " in F+!"],
                ["i.e., Common attribute(s) MUST be a Superkey of R1 or R2!"],
            ]),
            ("3. Lossy Counterexample", [
                ["Splitting Emp(ID, Name, City) on non-key City -> duplicates!"],
                ["Re-joining R1 ⋈ R2 generates false rows not in R!"],
            ]),
            ("4. Dependency Preservation", [
                ["Every FD in F can be checked inside ", ("one single decomposed table", "teal"), "."],
                ["Avoids expensive multi-table joins on every INSERT/UPDATE."],
            ]),
        ],
        notes="Stress: Lossless Join is NON-NEGOTIABLE; Dependency Preservation is highly desirable (always possible in 3NF, not always in BCNF).",
    )
    d.add_diagram_slide(
        "Normalization Staircase: 1NF to 4NF Overview", "NORMAL FORMS MAP",
        svg("dbms_m6_norm_ladder"),
        [("Progression Rule: ", "navy"), ("Each higher form ", "charcoal"), ("eliminates a stricter anomaly", "teal"), (" (Atomic cells -> No Partial FD -> No Transitive FD -> Every LHS = Superkey -> No MVD).", "charcoal")],
        notes="Trace each stair carefully so students memorize the one-line check for every Normal Form.",
        mark="M6_NF13",
    )
    d.add_split(
        "First Normal Form (1NF) & Second Normal Form (2NF)", "1NF & 2NF",
        "1NF: Atomic Values Only (No Repeating Groups)",
        [
            [("Violation:", "red"), " Student(Roll=101, Subjects='DBMS, OS') holds list in 1 cell."],
            [("Fix:", "green"), " Flatten into atomic rows (101, DBMS) and (101, OS) OR split into Student(Roll) + Student_Subjects(Roll, Sub)."],
            ["Every column has single scalar domain value; no nested tables."],
        ],
        "2NF: 1NF + No Partial Functional Dependency",
        [
            [("Partial FD Definition:", "red"), " Non-prime attribute depends on ONLY a ", ("PROPER SUBSET of a Candidate Key", "red"), "."],
            [("Classic Example:", "amber"), " Enroll(Roll, CourseID, StudentName, Grade) where CK=(Roll, CourseID) & Roll -> StudentName."],
            [("Fix:", "teal"), " Split out Student(Roll, StudentName) + Enroll(Roll, CourseID, Grade)!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Note: If every Candidate Key has only ONE attribute, 1NF is AUTOMATICALLY in 2NF!",
    )
    d.add_split(
        "Third Normal Form (3NF): No Transitive Dependency", "3NF RULES",
        "When Is a Relation in 3NF?",
        [
            ["Relation R is in ", ("3NF", "green"), " if it is in 2NF AND for every non-trivial FD X -> Y:"],
            [("Condition A:", "blue"), " X is a ", ("Superkey", "blue"), " of R,  OR"],
            [("Condition B:", "teal"), " Y is a ", ("Prime attribute", "teal"), " (part of some Candidate Key)."],
            [("Kills Transitive FD:", "red"), " Non-Key -> Non-Key (BranchID -> City)."],
        ],
        "Worked 3NF Example: Account_Branch",
        [
            ["Unrefined: Account(AccNo, Bal, BName, BCity). CK = {AccNo}."],
            ["FDs: AccNo -> BName, Bal AND ", ("BName -> BCity", "red"), " (Transitive!)."],
            ["Fix into 2 Lossless & Dependency-Preserving 3NF Tables:"],
            [("R1: Account(AccNo, Bal, BName)  |  R2: Branch(BName, BCity)", "green")],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Always teach BOTH conditions of 3NF (Superkey LHS OR Prime RHS) cleanly!",
    )
    d.add_split(
        "Boyce-Codd Normal Form (BCNF) Superkey Rule", "BCNF RULES",
        "BCNF Definition & Strictness",
        [
            ["Relation R is in ", ("BCNF", "amber"), " if for EVERY non-trivial FD X -> Y:"],
            [("X MUST be a Superkey of R!", "red"), " (No prime-RHS escape hatch!)"],
            ["Every BCNF relation is guaranteed to be in 3NF, but NOT vice versa."],
            ["Kills remaining overlap anomalies when tables have ", ("multiple overlapping Candidate Keys", "blue"), "."],
        ],
        "Counterexample: Student_Subject_Faculty",
        [
            ["R(Roll, Subject, Faculty). Rules: {Roll, Subject} -> Faculty AND ", ("Faculty -> Subject", "red"), "."],
            ["CKs: {Roll, Subject} & {Roll, Faculty}. Is R in 3NF? ", ("YES!", "green"), " (Subject is Prime!)"],
            ["Is R in BCNF? ", ("NO!", "red"), " Because Faculty is NOT a Superkey!"],
            [("Fix:", "teal"), " Split into Teach(Faculty, Subject) & Assigned(Roll, Faculty)."],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_RED_BG, r_bdr=RED,
        notes="Walk through why Student_Subject_Faculty passes 3NF yet still suffers redundancy if Faculty teaches 1 subject exclusively.",
        mark="M6_BCNF",
    )
    d.add_table_slide(
        "3NF vs BCNF: Complete Theoretical Comparison", "3NF VS BCNF",
        [
            ["Comparison Point", "Third Normal Form (3NF)", "Boyce-Codd Normal Form (BCNF)"],
            ["Formal Rule (X -> Y)", "X is Superkey OR Y is Prime attribute", "X MUST be a Superkey (Zero exceptions)"],
            ["Redundancy Level", "May leave tiny prime-key overlap redundancy", "Eliminates ALL FD-based redundancy"],
            ["Lossless Decomposition?", "ALWAYS achievable", "ALWAYS achievable"],
            ["Dependency Preservation?", "ALWAYS achievable cleanly!", "NOT always guaranteed (may break FDs)"],
            ["Industry Choice", "Balanced default if FD check speed critical", "Preferred when strict FD purity is needed"],
        ],
        [2.75, 4.70, 4.78],
        [("Exam Distinction: ", "red"), ("Every schema has a ", "charcoal"), ("Lossless + Dependency-Preserving 3NF", "green"), (" decomposition; BCNF always preserves Lossless Join but may sacrifice Dependency Preservation.", "charcoal")],
        notes="Compare 3NF and BCNF across preservation and lossless guarantees cleanly.",
        font_size=13.5,
    )
    d.add_three_col_slide(
        "Higher Forms: Multi-Valued Dependency (4NF) & 5NF", "4NF & 5NF",
        [
            ("Multi-Valued Dep (X ->> Y)", [
                ["Arises when one key associates independently with ", ("TWO unrelated lists", "red"), "."],
                ["Example: Student ->-> Hobby and Student ->-> Skill."],
                ["Storing Cartesian combinations creates 4NF redundancy."],
            ]),
            ("Fourth Normal Form (4NF)", [
                ["Requires BCNF PLUS ", ("no non-trivial MVD X ->> Y", "teal"), " unless X is a Superkey."],
                ["Fix: Split into two tables:"],
                [("Student_Hobby(Roll, Hobby)", "blue")],
                [("Student_Skill(Roll, Skill)", "green")],
            ]),
            ("Fifth Normal Form (5NF / PJNF)", [
                ["Handles ", ("Join Dependencies (JD)", "amber"), " across 3+ projections."],
                ["Table is 5NF if it cannot be losslessly broken into smaller tables without losing business cycles."],
                ["Applies to strict ternary Agent-Company-Product rules."],
            ]),
        ],
        notes="Give students the Student-Hobby-Skill example so 4NF makes intuitive sense immediately.",
    )
    d.add_split(
        "Worked Case Study: Normalizing a Consultancy Database", "CASE STUDY",
        "Contract(CID, EID, Name, Hrs, Skill, Rate)",
        [
            ["Candidate Key: ", ("{CID, EID, Skill}", "blue"), "."],
            ["FDs: EID -> EName; {CID, EID} -> Hours; Skill -> Rate."],
            ["1NF: Already atomic cells. Any Partial FDs? ", ("YES!", "red")],
            ["All 3 FDs violate 2NF because LHS is only part of CK!"],
        ],
        "Final Clean BCNF Decomposed Schema",
        [
            [("1. Employee(EID, EName)", "teal"), " — EID is PK."],
            [("2. Skill_Pay(Skill, Rate)", "blue"), " — Skill is PK."],
            [("3. Assignment(CID, EID, Hours)", "amber"), " — PK = (CID, EID)."],
            [("4. Work_Skills(CID, EID, Skill)", "green"), " — Connects Assignment + Skill cleanly!"],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Adapted directly from the Software Contract & Consultancy exercise in DBMSold_merged.pdf.",
    )
    d.add_split(
        "Normalization Synthesis vs Denormalization Tradeoffs", "PRACTICAL ENGINEERING",
        "When Strict BCNF Slows Analytics Down",
        [
            ["Too many normalized tables require ", ("5 to 8 SQL JOINs", "red"), " per report."],
            ["Read-heavy Data Warehouses & OLAP dashboards suffer join latency."],
            ["Example: Storing Order_Total pre-computed alongside Invoice_Lines."],
        ],
        "Controlled Denormalization Best Practices",
        [
            ["Always normalize up to ", ("3NF / BCNF FIRST", "green"), " during design."],
            ["Denormalize selectively ONLY after benchmarking slow read queries."],
            ["Protect redundant copies using ", ("Views or Triggers", "teal"), " (Module 8!) so consistency never breaks."],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Bridge academic normalization theory to real production OLTP vs OLAP engineering tradeoffs.",
    )
    d.add_split(
        "Solved Canonical Cover, Keys & 3NF vs BCNF Traces", "WORKED EXAMPLES",
        "Solved Canonical Cover & Candidate Key (P322, P365)",
        [
            ["Given F = {A->BC, B->C, AB->C}: Remove extraneous ", ("A in AB->C", "red"), " cleanly since B already gives C -> Cover Fc = ", ("{A->B, B->C}", "green"), "!"],
            ["Keys for R(A,B,C,D) with C->A, B->C: Neither B nor D on RHS -> Core B gives ", ("B->C->A; add D -> Candidate Key BD!", "blue")],
        ],
        "3NF vs BCNF Worked Table: (RNO, Subject, Faculty)",
        [
            ["Suppose (RNO, Subject)->Faculty & Faculty->Subject (each Prof teaches 1 subject!)."],
            ["Faculty->Subject fails ", ("BCNF", "red"), " since Faculty is NOT a superkey (violates strict left-superkey law!), yet passes 3NF cleanly!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Worked Canonical Cover, Key Discovery & 3NF-vs-BCNF counterexample directly from DBMS_old!",
    )
    d.add_split(
        "Module 6 Key Takeaways & Exam Checklist", "SUMMARY",
        "Quick Normal Form Diagnostic Rules",
        [
            [("1NF:", "blue"), " No multi-valued / repeating cell lists."],
            [("2NF:", "teal"), " No Partial FD (Part of CK -> Non-Prime)."],
            [("3NF:", "green"), " No Transitive FD (Non-Prime -> Non-Prime)."],
            [("BCNF:", "red"), " Left side of EVERY non-trivial FD MUST be Superkey."],
        ],
        "Must-Practice University Exam Questions",
        [
            ["1. Compute ", ("(AG)+ closure & Candidate Keys", "blue"), " for given R & F."],
            ["2. Find ", ("Canonical Cover Fc", "teal"), " showing extraneous attribute drops."],
            ["3. Test whether decomposition R -> (R1, R2) is ", ("Lossless", "red"), "."],
            ["4. Normalize a messy table cleanly step-by-step to 3NF / BCNF."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Wrap up Module 6 before moving to Module 7: Transaction Management & Recovery.",
    )
    d.add_thank_you("MODULE 6 COMPLETE", "Next Up: Module 7 — Transaction Management, Locks & Recovery")
    d.save()

    build_dbms_notes_pdf(
        {
            "mod_num": "Module 6",
            "title": "Functional Dependencies & Normalization",
            "subtitle": "SECE2280 DBMS — Anomalies, Armstrong Axioms, Closure, Canonical Cover & 1NF to BCNF/4NF",
            "weightage": "07 Hrs | 15%",
            "sections": [
                {
                    "badge": "Anomalies & FDs",
                    "title": "Update Anomalies, Functional Dependencies & Armstrong's Axioms",
                    "bullets": [
                        '<span class="kw">Anomalies:</span> Unnormalized designs suffer Insertion, Update, and Deletion anomalies.',
                        '<span class="kb">Armstrong Axioms:</span> Reflexivity (Y ⊆ X => X->Y), Augmentation (X->Y => XZ->YZ), Transitivity (X->Y, Y->Z => X->Z).',
                        '<span class="kt">Canonical Cover (Fc):</span> Minimal equivalent FD set obtained by combining same LHS and eliminating extraneous LHS/RHS attributes.',
                    ],
                    "diagram": svg("dbms_m6_anomalies"),
                },
                {
                    "badge": "Closure & Lossless",
                    "title": "Attribute Closure (X+), Candidate Keys & Lossless Decomposition",
                    "bullets": [
                        '<span class="kb">Candidate Key Shortcut:</span> Attributes NEVER appearing on any RHS MUST be in every Candidate Key!',
                        '<span class="kw">Lossless Binary Test:</span> Split R -> (R1, R2) is lossless iff (R1 ∩ R2) -> R1  OR  (R1 ∩ R2) -> R2 holds in F+.',
                    ],
                    "diagram": svg("dbms_m6_fd_closure"),
                },
                {
                    "badge": "Normal Forms",
                    "title": "Normalization Staircase: 1NF -> 2NF -> 3NF -> BCNF -> 4NF",
                    "table": {
                        "headers": ["Form", "Requirement Eliminated", "Key Guarantees"],
                        "rows": [
                            ["1NF", "Atomic scalar cell values only", "No repeating lists/arrays"],
                            ["2NF", "Kills Partial Dependency (Part-CK -> Non-prime)", "Clean composite-key tables"],
                            ["3NF", "Kills Transitive FD (Non-prime -> Non-prime)", "ALWAYS Lossless & Dep-Preserving"],
                            ["BCNF", "For every X -> Y, LHS X MUST be a Superkey", "Zero FD redundancy; may drop Dep-Pres"],
                            ["4NF", "Kills Multi-Valued Dependencies (X ->> Y)", "Splits independent multi-lists cleanly"],
                        ],
                    },
                    "diagram": svg("dbms_m6_norm_ladder"),
                },
            ],
            "quiz": [
                ("In R(A,B,C,D) with F={A->B, B->C, C->D}, find the Candidate Key.", "Only A never appears on RHS -> A+ = ABCD, so {A} is the sole Candidate Key!"),
                ("Can a table in 3NF fail BCNF? Give an example.", "Yes! R(Roll, Subject, Faculty) with {Roll,Subject}->Faculty & Faculty->Subject is in 3NF (Subject is prime) but fails BCNF (Faculty is not Superkey)."),
                ("When is a 1NF table guaranteed to already be in 2NF?", "Whenever every Candidate Key consists of only ONE single attribute (cannot have partial subset!)."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-06 - Normalization Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 7: TRANSACTION MANAGEMENT (07 Hrs | 15%)
# ==============================================================================
def build_mod7():
    d = DBMSDeck(
        "Module 7",
        os.path.join(LEC_SLIDES, "MOD-07 - Transaction Management - Slides.pptx"),
        20,
    )
    d.add_cover(
        "MODULE 7  •  TRANSACTIONS  •  07 HRS | 15%",
        "Transaction Management, Concurrency & Crash Recovery",
        [("ACID & States, ", "teal"), ("Serializability & 2PL, ", "blue"), ("Deadlocks, Logs & 2PC", "amber")],
        [
            ("TRANSACTION CORE", "ACID Guarantees & Active -> Committed / Aborted States"),
            ("CONCURRENCY SAFETY", "Conflict/View Serializability, Strict 2PL & Deadlock Control"),
            ("CRASH & DISTRIBUTED", "Undo/Redo WAL Logs, Checkpoints, Shadow Paging & 2PC"),
        ],
        "Module 7 reveals how modern databases guarantee 100% money safety despite concurrent requests and sudden server crashes.",
    )
    d.add_roadmap(
        "Module 7 Learning Roadmap", "MODULE 7 OUTLINE",
        [
            ("1. ACID & Transaction States", "Atomicity, Consistency, Isolation, Durability & FSM.", "M7_ACID"),
            ("2. Anomalies & Serializability", "Dirty Read, Lost Update & Precedence Graph checks.", "M7_SER"),
            ("3. Lock Protocols & 2PL", "Shared/Exclusive locks, Growing/Shrinking & Strict 2PL.", "M7_2PL"),
            ("4. Deadlock Control", "Wait-Die, Wound-Wait prevention & Wait-For Graph.", "M7_DEAD"),
            ("5. Database Crash Recovery", "Immediate vs Deferred WAL Logs, Checkpoints & Shadow.", "M7_REC"),
            ("6. 2-Phase Commit & Live Demo", "Distributed 2PC coordinator + verified TCL bank transfer.", "M7_2PC"),
        ],
        "Click Slide 2 modules to jump between ACID theory, 2PL locking, recovery logs, and distributed 2PC.",
    )
    d.add_story_hero_slide(
        "UPI Rs. 1,000 Transfer Mid-Blackout (ACID Rescue)", "INTUITION FIRST",
        "Debit Succeeded, Power Died Before Credit — Where Did Rs. 1,000 Go?",
        [
            "Suppose Aarav sends ", ("Rs. 1,000", "red"), " to Diya. Step 1 deducts Rs. 1,000 from Aarav's account; ",
            ("millisecond before Step 2", "red"), ", the server loses power! Without ", ("Atomicity + WAL Logs", "teal"),
            ", Aarav loses money out of thin air. A ", ("DBMS Transaction", "green"),
            " treats both steps as ONE indivisible unit — either ", ("BOTH succeed", "green"), " or ", ("NEITHER happens!", "blue"),
        ],
        [
            ("1. All-or-Nothing Unit", [[("ROLLBACK", "red"), " restores Aarav's 5,000 if credit fails."]]),
            ("2. Concurrent Shielding", [[("Isolation", "teal"), " hides half-baked balances from ATM checks."]]),
            ("3. Crash Persistence", [[("COMMIT", "green"), " survives instant power cuts via disk logs."]]),
        ],
        notes="Every student relates immediately to a failed UPI transfer where money debits and auto-reverses.",
        mark="M7_ACID",
    )
    d.add_diagram_slide(
        "ACID Properties & Transaction Lifecycle State Diagram", "ACID & STATES",
        svg("dbms_m7_acid_states"),
        [("Key Rule: ", "red"), ("Once ", "charcoal"), ("Partially Committed", "amber"), (" writes all Write-Ahead Log records safely to disk, the transaction enters ", "charcoal"), ("Committed", "green"), (" — after that it CANNOT be rolled back via ROLLBACK!", "red")],
        notes="Trace Active -> Partially Committed -> Committed vs Failed -> Aborted clearly.",
    )
    d.add_split(
        "Schedules: Serial vs Concurrent Interleaving", "SCHEDULES",
        "Serial Schedule (Safe, Slow)",
        [
            ["Transactions execute strictly ", ("one after another", "blue"), " (T1 finishes completely before T2 starts)."],
            ["Zero concurrency bugs — ALWAYS consistent."],
            [("Drawback:", "red"), " Wastes CPU/Disk waiting (1 user locks whole server)."],
        ],
        "Concurrent Interleaved Schedule (Fast)",
        [
            ["DBMS interleaves Read/Write steps of T1 and T2 for ", ("high throughput", "green"), "."],
            ["Goal: Interleaved schedule must remain ", ("Serializable", "teal"), " — producing the exact same final DB state as SOME serial schedule (T1->T2 or T2->T1)!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Clarify why interleaved execution is fast yet dangerous without serializability protocols.",
    )
    d.add_quad_slide(
        "4 Classic Concurrency Problems (Anomalies)", "CONCURRENCY BUGS",
        [
            ("1. Dirty Read (Write-Read)", [
                ["T2 reads uncommitted value written by T1."],
                ["T1 then rolls back — leaving T2 holding ", ("phantom invalid data", "red"), "!"],
            ]),
            ("2. Lost Update (Write-Write)", [
                ["T1 and T2 both read Bal=1000 simultaneously."],
                ["T1 writes 900, T2 overwrites 1200 -> ", ("T1 deduction vanishes!", "red"), "."],
            ]),
            ("3. Unrepeatable Read", [
                ["T1 reads Bal=1000, T2 updates & commits Bal=500."],
                ["T1 re-reads Bal inside same txn and gets ", ("two different answers", "amber"), "."],
            ]),
            ("4. Phantom Read", [
                ["T1 queries WHERE dept='CS' (5 rows)."],
                ["T2 inserts a new CS student; T1 re-queries and sees ", ("6th 'phantom' row", "blue"), "."],
            ]),
        ],
        notes="Connect these 4 anomalies to SQL Isolation Levels (Read Uncommitted -> Serializable).",
        mark="M7_SER",
    )
    d.add_three_col_slide(
        "Conflict Serializability & Precedence Graph Test", "SERIALIZABILITY",
        [
            ("Conflicting Operations Rules", [
                ["Two steps I & J conflict ONLY if:"],
                ["1. From ", ("DIFFERENT transactions", "blue"), " (Ti != Tj)."],
                ["2. Access ", ("SAME data item Q", "teal"), "."],
                ["3. At least ONE is a ", ("WRITE(Q)", "red"), " (R-W, W-R, W-W)."],
            ]),
            ("Precedence Graph Construction", [
                ["Nodes = Transactions (T1, T2, ..., Tn)."],
                ["Draw directed edge ", ("Ti -> Tj", "amber"), " if Ti executes a conflicting step BEFORE Tj on item Q."],
                ["Repeat for every shared variable A, B, ...."],
            ]),
            ("Cycle Test & Topological Order", [
                [("NO CYCLE (DAG):", "green"), " Conflict Serializable! Topological sort gives valid serial order."],
                [("HAS CYCLE (T1 <-> T2):", "red"), " NOT Conflict Serializable! Reject or check View Serializability."],
            ]),
        ],
        notes="Students love Precedence Graphs — emphasize that Read-Read never conflicts!",
    )
    d.add_table_slide(
        "Conflict Serializability vs View Serializability", "EXAM COMPARISON",
        [
            ["Dimension", "Conflict Serializability", "View Serializability"],
            ["Equivalence Test", "Swapping non-conflicting adjacent operations", "Same Initial Reads, Updated Reads & Final Writes"],
            ["Testing Speed", "Fast polynomial O(V + E) via Precedence Graph", "NP-Complete in general (harder to test!)"],
            ["Subset Relation", "Every Conflict Serializable is View Serializable", "Strict superset (includes Blind Writes!)"],
            ["Blind Write Support", "Rejects schedules with conflicting cycles", "Can pass cycles IF Blind Write overwrites safely"],
        ],
        [2.45, 4.85, 4.93],
        [("Shortcut: ", "red"), ("If a schedule has a cycle in its Precedence Graph AND ", "charcoal"), ("NO Blind Writes", "blue"), (" (Write(Q) without prior Read(Q)), it is ", "charcoal"), ("NEITHER Conflict NOR View Serializable", "red"), ("!", "charcoal")],
        notes="Teach the Blind Write shortcut — it saves massive time on university serializability questions.",
        font_size=13.5,
    )
    d.add_diagram_slide(
        "Concurrency Anomalies & Two-Phase Locking", "LOCKING & 2PL",
        svg("dbms_m7_concurrency_2pl"),
        [("2PL Guarantee: ", "navy"), ("Every transaction acquires all S/X locks in ", "charcoal"), ("Growing Phase", "blue"), (" and releases only in ", "charcoal"), ("Shrinking Phase", "red"), (" — proving Conflict Serializability; ", "charcoal"), ("Strict 2PL holds X-locks until COMMIT!", "green")],
        notes="Clarify why Strict 2PL kills Cascading Rollbacks cleanly alongside Serializability.",
        mark="M7_2PL",
    )
    d.add_three_col_slide(
        "Deadlock Handling: Conditions, Prevention & Detection", "DEADLOCKS",
        [
            ("Deadlock & Lock Compatibility", [
                ["Occurs when T1 waits for T2 while T2 waits for T1."],
                ["Lock Matrix: Shared(S) matches S cleanly."],
                [("Exclusive(X)", "red"), " conflicts with BOTH S and X!"],
            ]),
            ("Timestamps (No Cycle Needed)", [
                ["Uses transaction start timestamp TS(T):"],
                [("Wait-Die (Non-Preemptive):", "blue"), " Older waits; Younger aborts ('dies')."],
                [("Wound-Wait (Preemptive):", "amber"), " Older aborts ('wounds') younger; Younger waits."],
            ]),
            ("Detection & Victim Recovery", [
                ["Maintain periodic ", ("Wait-For Graph", "teal"), " (Ti -> Tj)."],
                ["Cycle found -> Pick cheapest ", ("Victim", "red"), " (fewest writes/locks)."],
                ["Rollback victim cleanly (Starvation guard via rollback count!)."],
            ]),
        ],
        notes="Mnemonic: Wait-Die = Old Waits, Young Dies; Wound-Wait = Old Wounds Young cleanly.",
        mark="M7_DEAD",
    )
    d.add_sql(
        "Live SQL TCL Transfer & Rollback (Verified)", "HANDS-ON TCL",
        "tcl_bank_transfer.sql — Verified via SQLite",
        [
            "CREATE TABLE Accounts(acc_no INT PRIMARY KEY, holder VARCHAR(30), bal INT);",
            "INSERT INTO Accounts VALUES (1,'Aarav',5000), (2,'Diya',3000);",
            "",
            "BEGIN TRANSACTION;",
            "UPDATE Accounts SET bal = bal - 1000 WHERE acc_no = 1;",
            "UPDATE Accounts SET bal = bal + 1000 WHERE acc_no = 2;",
            "SAVEPOINT after_transfer;",
            "-- Simulated UI bug deducting 500 from wrong row:",
            "UPDATE Accounts SET bal = bal - 500 WHERE acc_no = 1;",
            "ROLLBACK TO after_transfer;  -- Undo ONLY the bug!",
            "COMMIT;                      -- Lock in valid 4000 / 4000",
        ],
        "Verified Bank Balances",
        [
            [["Step 1: Transfer shifts ", ("5000->4000", "blue"), " and ", ("3000->4000", "green"), "."]],
            [["Step 2: ", ("SAVEPOINT", "teal"), " isolates the erroneous extra deduction."]],
            [["Step 3: ", ("ROLLBACK TO", "red"), " + ", ("COMMIT", "green"), " saves exact 8000 sum!"]],
        ],
        VOUT["mod07_tcl_bank"],
        code_pt=11.4,
        notes="Verify invariant conservation: Aarav(4000) + Diya(4000) = 8000 before & after transfer.",
    )
    d.add_split(
        "Failure Classification, Recoverability & Storage Media", "RECOVERY BASICS",
        "Types of System Failures & Storage",
        [
            [("Transaction Failure:", "amber"), " Logical error (divide by 0) or Deadlock abort."],
            [("System Crash:", "red"), " Power outage wipes volatile RAM while disk survives."],
            [("Disk Failure:", "red"), " Head crash requires off-site Archive Tape / Cloud backup."],
            [("WAL Rule (Write-Ahead Logging):", "green"), " Log record <Ti, X, old, new> hits disk BEFORE data page does!"],
        ],
        "Recoverable vs Cascadeless Schedules",
        [
            [("Recoverable:", "blue"), " If Tj reads dirty data written by Ti, Ti MUST commit BEFORE Tj commits."],
            [("Cascading Rollback:", "red"), " T1 abort triggers T2 abort -> T3 abort (catastrophic chain!)."],
            [("Cascadeless (ACR):", "teal"), " Allow reading ONLY committed writes — prevents cascade aborts cleanly!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Contrast Recoverable vs Cascadeless schedules cleanly.",
        mark="M7_REC",
    )
    d.add_table_slide(
        "Log-Based Recovery: Deferred vs Immediate Modification", "WAL RECOVERY",
        [
            ["Dimension", "Deferred Database Modification", "Immediate Database Modification"],
            ["When Disk Writes Happen", "ONLY AFTER transaction reaches COMMIT", "May flush uncommitted edits to disk BEFORE commit"],
            ["Log Record Fields Stored", "<Ti, X, New_Value> (No Old needed!)", "<Ti, X, Old_Value, New_Value> (Both needed!)"],
            ["Recovery Action on Crash", "REDO committed txns ONLY (Skip UNDO!)", "UNDO uncommitted txns + REDO committed txns"],
            ["RAM Buffer Requirement", "Higher — must buffer all changes until commit", "Lower — buffer manager can flush freely anytime"],
        ],
        [2.50, 4.85, 4.88],
        [("Exam Gold Rule: ", "teal"), ("Deferred needs ", "charcoal"), ("REDO only", "green"), (" (no dirty disk pages); Immediate needs ", "charcoal"), ("UNDO (uncommitted) + REDO (committed)", "red"), (".", "charcoal")],
        notes="Students should memorize which transactions get UNDO (started, never committed) vs REDO (committed after last checkpoint).",
        font_size=13.5,
    )
    d.add_diagram_slide(
        "Checkpoints, Log Replay & Two-Phase Commit", "RECOVERY & 2PC",
        svg("dbms_m7_recovery_2pc"),
        [("Speed & Consensus: ", "navy"), ("Checkpoints avoid scanning year-old logs on reboot; ", "charcoal"), ("2PC Coordinator", "amber"), (" asks every node to Vote Ready before global COMMIT across distributed servers.", "charcoal")],
        notes="Walk left (Crash Log Replay with T1..T4) then right (2PC Prepare & Commit phases).",
        mark="M7_2PC",
    )
    d.add_split(
        "Shadow Paging & Distributed Two-Phase Commit (2PC)", "SHADOW & 2PC",
        "Shadow Paging (No-Log Alternative)",
        [
            ["Maintains TWO page tables: ", ("Current Page Table", "blue"), " & immutable ", ("Shadow Page Table", "teal"), "."],
            ["Writes go only to new shadow copy pages; original pages stay untouched!"],
            ["Atomic Commit = flip 1 root pointer! Zero Undo/Redo needed (though causes disk fragmentation)."],
        ],
        "Two-Phase Commit Protocol (2PC)",
        [
            [("Phase 1 (Prepare):", "amber"), " Coordinator sends PREPARE; sites flush logs and vote READY or ABORT."],
            [("Phase 2 (Commit):", "green"), " If ALL vote READY, Coordinator writes COMMIT and tells sites to finalize; if even ONE votes ABORT, ALL abort cleanly!"],
            [("Limitation:", "red"), " Blocking protocol if Coordinator crashes mid-Phase 2."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Compare how Shadow Paging flips a page pointer vs 2PC coordinating distributed nodes.",
    )
    d.add_split(
        "Worked Recovery & Precedence Graph Numerical", "EXAM PRACTICE",
        "1. Precedence Graph Problem",
        [
            ["Schedule S: R1(A), R2(A), W1(A), W2(A)."],
            ["Conflicts: R2(A) before W1(A) -> edge ", ("T2 -> T1", "blue"), "."],
            ["AND W1(A) before W2(A) -> edge ", ("T1 -> T2", "red"), "."],
            ["Cycle T1 <-> T2 exists -> ", ("NOT Conflict Serializable!", "red")],
        ],
        "2. Checkpoint Recovery Trace (Immediate WAL)",
        [
            ["Log tail: <T1 start>, <T1,A,10,20>, <T1 commit>, <CHKPT(T2)>, <T2,B,5,8>, [CRASH]."],
            ["T1 committed BEFORE checkpoint -> ", ("Ignore (Already safe!)", "green"), "."],
            ["T2 started before checkpoint & NEVER committed -> ", ("UNDO T2 (Restore B = 5)!", "red")],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Walk through these 2 crisp exam numericals line by line.",
    )
    d.add_split(
        "Solved Checkpoint Log Replay & Wait-Die / Wound-Wait", "WORKED RECOVERY",
        "Checkpoint Replay Exercise (T1, T4, T5, T6 P428)",
        [
            ["Crash hits after Checkpoint Tc with committed T1 before Tc, active T4/T5 across crash, & T6 finishing before Tf:"],
            [("Ignore T1", "green"), " (flushed at Tc!), ", ("REDO T4 & T6", "blue"), " (committed before crash), ", ("UNDO T5", "red"), " (never committed!)."],
        ],
        "Deadlock Timestamps: Wait-Die vs Wound-Wait (P452)",
        [
            [("Wait-Die (Non-Preemptive):", "amber"), " Older Ti waits for Younger Tj; Younger asking for Older DIES & restarts with same TS!"],
            [("Wound-Wait (Preemptive):", "teal"), " Older Ti preempts/wounds Younger Tj directly; Younger waits patiently!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Includes exact Checkpoint Log Replay & Timestamp Deadlock Prevention rules!",
    )
    d.add_split(
        "Module 7 Key Takeaways & Exam Checklist", "SUMMARY",
        "Core Safety Mechanisms",
        [
            [("ACID:", "teal"), " Atomicity (Logs), Consistency (Constraints), Isolation (2PL), Durability (Stable Storage)."],
            [("Serializability:", "blue"), " Acyclic Precedence Graph = Conflict Serializable."],
            [("Strict 2PL:", "green"), " Hold all X-locks until COMMIT (eliminates cascades)."],
            [("2PC:", "amber"), " Distributed Prepare + Commit consensus across nodes."],
        ],
        "Likely University Exam Questions",
        [
            ["1. Explain ", ("ACID properties & State Diagram", "blue"), " with banking example."],
            ["2. Test given schedule for ", ("Conflict & View Serializability", "red"), "."],
            ["3. Compare ", ("Immediate vs Deferred Modification", "teal"), " recovery."],
            ["4. Explain ", ("Strict 2PL, Wait-Die/Wound-Wait & 2PC", "amber"), "."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Bridge cleanly into Module 8: PL/SQL Procedural Programming inside Oracle/DBMS.",
    )
    d.add_thank_you("MODULE 7 COMPLETE", "Next Up: Module 8 — Basics of PL/SQL (Blocks, Cursors, Procedures & Triggers)")
    d.save()

    build_dbms_notes_pdf(
        {
            "mod_num": "Module 7",
            "title": "Transaction Management, Concurrency & Crash Recovery",
            "subtitle": "SECE2280 DBMS — ACID, Serializability, Strict 2PL, Deadlocks, WAL Logs, Checkpoints & 2PC",
            "weightage": "07 Hrs | 15%",
            "sections": [
                {
                    "badge": "ACID & Schedules",
                    "title": "Transaction Properties, States, Anomalies & Serializability",
                    "bullets": [
                        '<span class="kb">ACID:</span> Atomicity (All/Nothing via Recovery Mgr), Consistency (Valid states), Isolation (Concurrency Control), Durability (Logs).',
                        '<span class="kw">Anomalies:</span> Dirty Read (W-R uncommitted), Lost Update (W-W overwrite), Unrepeatable Read, Phantom Read.',
                        '<span class="kt">Precedence Graph:</span> Directed edge Ti -> Tj for conflicting R-W, W-R, or W-W on same item; acyclic graph guarantees Conflict Serializability.',
                    ],
                    "diagram": svg("dbms_m7_acid_states"),
                },
                {
                    "badge": "2PL & Deadlocks",
                    "title": "Locking Protocols (Strict 2PL) & Deadlock Prevention",
                    "bullets": [
                        '<span class="kb">Two-Phase Locking (2PL):</span> Growing phase (acquire S/X locks) then Shrinking phase (release locks). <span class="kg">Strict 2PL</span> holds X-locks until COMMIT.',
                        '<span class="kw">Deadlock Prevention:</span> Wait-Die (Old waits, Young aborts) vs Wound-Wait (Old aborts Young, Young waits). Detection scans Wait-For Graph cycles.',
                    ],
                    "diagram": svg("dbms_m7_concurrency_2pl"),
                },
                {
                    "badge": "Recovery & 2PC",
                    "title": "Log-Based Recovery, Checkpoints, Shadow Paging & Two-Phase Commit",
                    "bullets": [
                        '<span class="kb">Deferred Modification:</span> Buffers writes until COMMIT (REDO only). <span class="kt">Immediate Modification:</span> Logs Old & New values (UNDO uncommitted + REDO committed).',
                        '<span class="kg">Checkpoints & 2PC:</span> Checkpoints bound log replay depth; Two-Phase Commit coordinates atomic Prepare + Commit votes across distributed nodes.',
                    ],
                    "diagram": svg("dbms_m7_recovery_2pc"),
                    "code": {
                        "title": "Verified TCL SAVEPOINT & ROLLBACK Transaction",
                        "body": "BEGIN TRANSACTION;\nUPDATE Accounts SET bal = bal - 1000 WHERE acc_no = 1;\nUPDATE Accounts SET bal = bal + 1000 WHERE acc_no = 2;\nSAVEPOINT after_transfer;\nUPDATE Accounts SET bal = bal - 500 WHERE acc_no = 1;\nROLLBACK TO after_transfer;\nCOMMIT;",
                        "output": VOUT["mod07_tcl_bank"].replace("\n", "  |  "),
                    },
                },
            ],
            "quiz": [
                ("Why is Strict 2PL preferred over Basic 2PL in commercial RDBMS?", "Because holding Exclusive (X) locks until COMMIT prevents Dirty Reads and eliminates Cascading Rollbacks."),
                ("If T1 commits BEFORE Checkpoint and T2 is active during crash, what does Immediate Recovery do?", "Ignore T1 (already flushed at Checkpoint) and UNDO T2 using Old values in the WAL log."),
                ("Which pairs of operations on item Q do NOT conflict?", "Read-Read (Ri(Q) and Rj(Q)) never conflict cleanly and can execute in any order."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-07 - Transaction Management Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 8: BASICS OF PL/SQL (03 Hrs | 08%)
# ==============================================================================
def build_mod8():
    d = DBMSDeck(
        "Module 8",
        os.path.join(LEC_SLIDES, "MOD-08 - Basics of PL-SQL - Slides.pptx"),
        18,
    )
    d.add_cover(
        "MODULE 8  •  PROCEDURAL DBMS  •  03 HRS | 08%",
        "Basics of PL/SQL: Blocks, Cursors, Procedures & Triggers",
        [("PL/SQL Blocks, ", "teal"), ("Explicit Cursors & Exceptions, ", "blue"), ("Procedures & Triggers", "amber")],
        [
            ("PROCEDURAL POWER", "Adding Loops, Variables & Error Handling Around SQL"),
            ("ROW ITERATION", "Implicit vs Explicit Cursors (OPEN, FETCH, CLOSE)"),
            ("DB AUTOMATION", "Stored Procedures, Functions & Event Triggers (:OLD/:NEW)"),
        ],
        "Module 8 brings procedural control right inside the database server via Oracle-style PL/SQL blocks, cursors, subprograms, and triggers.",
    )
    d.add_roadmap(
        "Module 8 Learning Roadmap", "MODULE 8 OUTLINE",
        [
            ("1. Why PL/SQL & Block Structure", "DECLARE-BEGIN-EXCEPTION-END & server performance.", "M8_BLK"),
            ("2. Variables & Control Flow", "%TYPE, %ROWTYPE, IF-ELSE, FOR & WHILE loops.", "M8_CTRL"),
            ("3. Exception Handling", "NO_DATA_FOUND, ZERO_DIVIDE & user-defined RAISE.", "M8_EXC"),
            ("4. Implicit & Explicit Cursors", "Row-by-row processing, %FOUND, %ROWCOUNT & loops.", "M8_CUR"),
            ("5. Procedures vs Functions", "IN/OUT/IN OUT parameters, CALL vs SQL invocation.", "M8_PROC"),
            ("6. Database Triggers & Audit", "BEFORE/AFTER Triggers, :OLD/:NEW & Live Audit Run.", "M8_TRIG"),
        ],
        "Jump smoothly across every Module 8 topic from anonymous PL/SQL blocks up to automated audit triggers.",
    )
    d.add_story_hero_slide(
        "Why Move Business Logic Inside the Database? (PL/SQL)", "INTUITION FIRST",
        "Sending 10,000 Individual Queries Over Wi-Fi vs Running 1 Block Inside DB!",
        [
            "Plain SQL has ", ("NO loops, NO IF/ELSE branching, NO try/catch", "red"), " across multi-row payroll! If Python loops 10,000 times calling UPDATE over a network, ",
            ("10,000 round-trips", "red"), " bottleneck performance. ", ("PL/SQL (Procedural Language / SQL)", "teal"),
            " bundles variables, loops, error guards, and SQL inside ", ("1 fast compiled server block!", "green"),
        ],
        [
            ("1. Tight SQL Integration", [["Embed SELECT/DML directly inside loops & IF conditions."]]),
            ("2. Zero Network Chatter", [["Send ", ("1 PL/SQL block", "blue"), " instead of 10,000 queries!"]]),
            ("3. Built-In Guardrails", [[("EXCEPTION & TRIGGER", "amber"), " enforce audit rules automatically."]]),
        ],
        notes="Contrast declarative single-query SQL against procedural multi-step PL/SQL server automation.",
        mark="M8_BLK",
    )
    d.add_split(
        "SQL vs PL/SQL: Advantages & Architecture", "FOUNDATIONS",
        "Limitations of Standard SQL",
        [
            ["Non-procedural — executes one declarative command at a time."],
            ["Lacks local variables, IF-ELSIF branching & FOR/WHILE loops."],
            ["No structured error handling (try-catch) when zero rows match."],
            ["Requires external host language (Python/Java) for multi-step flow."],
        ],
        "Key Advantages of PL/SQL Engine",
        [
            [("Block-Structured & Modular:", "teal"), " Reusable Procedures, Functions & Packages."],
            [("Pre-Compiled Performance:", "green"), " Parsed once and cached inside Oracle Shared Pool."],
            [("Portable & Secure:", "blue"), " Same code runs across any Oracle DB; hides base table schema behind clean Procedure APIs."],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Note that MySQL uses Stored Routines with similar concepts while Oracle uses PL/SQL syntax (covered in PPSU Syllabus).",
    )
    d.add_diagram_slide(
        "PL/SQL Block Anatomy & Explicit Cursors", "ARCHITECTURE VISUAL",
        svg("dbms_m8_plsql_cursor"),
        [("3-Part Lifecycle Map: ", "navy"), ("DECLARE (vars/cursors) -> BEGIN (SQL logic) -> EXCEPTION (error safety) -> END;  |  ", "charcoal"), ("Triggers", "amber"), (" fire automatically BEFORE or AFTER INSERT/UPDATE using :OLD & :NEW!", "charcoal")],
        notes="Trace all three visual panels: Block structure, 4-step Cursor cycle, and Trigger timing.",
    )
    d.add_quad_slide(
        "PL/SQL Variables, Anchored Types (%TYPE, %ROWTYPE)", "DATATYPES & VARS",
        [
            ("1. Scalar Variables & Constants", [
                [("Syntax:", "blue"), " v_marks NUMBER(5,2) := 88.5;"],
                [("Constants:", "red"), " c_pass CONSTANT INT := 40; (immutable!)."],
                ["Assignment uses Pascal-style ", (":=", "amber"), ", NOT single =!"],
            ]),
            ("2. Anchored %TYPE (Recommended!)", [
                ["Links variable type dynamically to a table column:"],
                [("v_name Student.name%TYPE;", "teal")],
                ["If column widens from VARCHAR(30) to (80), code ", ("never breaks!", "green")],
            ]),
            ("3. Record Anchored %ROWTYPE", [
                ["Creates a struct holding ", ("one COMPLETE row", "blue"), " of a table!"],
                [("v_stu Student%ROWTYPE;", "teal"), " then access v_stu.name, v_stu.marks."],
            ]),
            ("4. Console & SELECT INTO", [
                ["Print via ", ("DBMS_OUTPUT.PUT_LINE('Val: ' || v_x);", "amber"), "."],
                ["Fetch 1 row directly: SELECT marks INTO v_m FROM Student WHERE roll=101;"],
            ]),
        ],
        notes="Explain why %TYPE and %ROWTYPE provide instant Logical Data Independence in PL/SQL code!",
        mark="M8_CTRL",
    )
    d.add_three_col_slide(
        "PL/SQL Control Flow: Branching & Iterative Loops", "CONTROL STRUCTURES",
        [
            ("Conditional Branching", [
                ["IF marks >= 90 THEN grade := 'A+';"],
                ["ELSIF marks >= 75 THEN grade := 'A'; (Note spelling: ", ("ELSIF", "red"), "!)."],
                ["ELSE grade := 'B'; END IF;"],
                ["Also supports CASE WHEN ... END CASE; cleanly."],
            ]),
            ("Basic LOOP & WHILE LOOP", [
                [("Basic Loop:", "blue"), " LOOP ... EXIT WHEN i > 10; END LOOP;"],
                [("WHILE Loop:", "teal"), " WHILE i <= 5 LOOP ... i := i + 1; END LOOP;"],
                ["Checks entry condition before every iteration."],
            ]),
            ("Numeric FOR Loop", [
                [("Syntax:", "green"), " FOR i IN 1..5 LOOP ... END LOOP;"],
                ["Loop index i is auto-declared (no DECLARE needed!)."],
                ["Add ", ("REVERSE", "amber"), " (FOR i IN REVERSE 1..5) to count down!"],
            ]),
        ],
        notes="Point out syntax details students miss in lab exams: ELSIF (not ELSEIF), := assignment, and END IF; semicolon.",
    )
    d.add_split(
        "Exception Handling: Runtime Error Safety", "EXCEPTIONS",
        "Predefined System Exceptions (Auto-Raised)",
        [
            [("NO_DATA_FOUND:", "red"), " SELECT ... INTO matches 0 rows."],
            [("TOO_MANY_ROWS:", "amber"), " SELECT ... INTO returns 2+ rows into a scalar variable!"],
            [("ZERO_DIVIDE:", "red"), " Attempting marks / 0 division."],
            [("DUP_VAL_ON_INDEX:", "blue"), " Inserting duplicate Primary/Unique Key value."],
            [("WHEN OTHERS THEN:", "navy"), " Catch-all fallback using SQLERRM."],
        ],
        "User-Defined Custom Exceptions",
        [
            ["1. Declare in DECLARE block: ", ("e_neg_bal EXCEPTION;", "teal")],
            ["2. Trigger explicitly inside logic: IF v_bal < 0 THEN RAISE e_neg_bal; END IF;"],
            ["3. Handle gracefully in EXCEPTION block:"],
            [("WHEN e_neg_bal THEN DBMS_OUTPUT.PUT_LINE('Insufficient funds!');", "green")],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Remind students why SELECT INTO throws NO_DATA_FOUND or TOO_MANY_ROWS if not guarded cleanly.",
        mark="M8_EXC",
    )
    d.add_table_slide(
        "Implicit vs Explicit Cursors & Cursor Attributes", "CURSOR LIFECYCLE",
        [
            ["Feature", "Implicit Cursor (SQL)", "Explicit Cursor (User-Named)"],
            ["Created By", "DBMS automatically for DML / single-row SELECT", "Programmer manually inside DECLARE section"],
            ["Name Used", "Always referenced via SQL%... (SQL%ROWCOUNT)", "Custom name e.g. CURSOR c_stu IS SELECT ..."],
            ["Lifecycle Control", "Automatic (DBMS opens, fetches, closes)", "4 Manual Steps: DECLARE -> OPEN -> FETCH -> CLOSE"],
            ["Best Use Case", "Checking how many rows an UPDATE/DELETE touched", "Processing multi-row queries 1 tuple at a time"],
            ["Core Attributes", "%FOUND, %NOTFOUND, %ROWCOUNT, %ISOPEN", "c_stu%FOUND, c_stu%NOTFOUND, c_stu%ROWCOUNT, c_stu%ISOPEN"],
        ],
        [2.15, 4.95, 5.13],
        [("Shortcut Tip: ", "teal"), ("A ", "charcoal"), ("Cursor FOR Loop (FOR rec IN c_stu LOOP)", "blue"), (" automatically handles OPEN, FETCH, EXIT & CLOSE in 1 line!", "charcoal")],
        notes="Always teach BOTH manual 4-step Explicit Cursor syntax AND the modern Cursor FOR Loop.",
        mark="M8_CUR",
        font_size=13.3,
    )
    d.add_sql(
        "Explicit Cursor Example: Updating Low-SPI Students", "HANDS-ON PL/SQL",
        "cursor_spi_update.sql — Classic PL/SQL Pattern",
        [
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
            "  DBMS_OUTPUT.PUT_LINE('Updated: ' || c_top%ROWCOUNT);",
            "  CLOSE c_top;",
            "END;",
        ],
        "4-Step Explicit Cursor Trace",
        [
            [["1. ", ("DECLARE CURSOR", "blue"), " attaches SELECT query (active set)."]],
            [["2. ", ("OPEN", "teal"), " runs query & points before row 1."]],
            [["3. ", ("FETCH ... EXIT WHEN %NOTFOUND", "red"), " reads rows safely."]],
            [["4. ", ("CLOSE", "green"), " frees server cursor memory cleanly!"]],
        ],
        "Updated: 3",
        code_pt=11.4,
        out_title="PL/SQL DBMS_OUTPUT Result",
        notes="Trace all 4 cursor steps line-by-line (matches the SPI cursor example from DBMSold_merged.pdf).",
    )
    d.add_split(
        "Stored Procedures vs User-Defined Functions", "SUBPROGRAMS",
        "Stored Procedures (CREATE PROCEDURE)",
        [
            ["Named subprogram performing an ", ("action / transaction", "blue"), "."],
            ["Three Parameter Modes: ", ("IN", "blue"), " (read-only), ", ("OUT", "red"), " (return value), ", ("IN OUT", "amber"), " (modify & pass back)."],
            ["Called from PL/SQL block (add_bonus(101, 5);) or EXEC — ", ("CANNOT use inside SELECT", "red"), "!"],
            ["Can run full DML (INSERT/UPDATE) and COMMIT/ROLLBACK."],
        ],
        "Stored Functions (CREATE FUNCTION)",
        [
            ["Named subprogram that ", ("MUST return 1 value", "green"), " via RETURN clause."],
            ["Can be called directly inside ", ("SQL Queries", "teal"), " (SELECT name, calc_grade(marks) FROM Student;)!"],
            ["Best suited for reusable computations, formatting, and validation checks."],
            ["Should remain side-effect free (no DML) when called inside SQL."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Clear distinction: Procedures perform actions; Functions compute and return a single expression value.",
        mark="M8_PROC",
    )
    d.add_table_slide(
        "Stored Procedure vs Function: Quick Exam Matrix", "EXAM COMPARISON",
        [
            ["Parameter", "Stored Procedure", "Stored Function"],
            ["Primary Purpose", "Perform a business task / DML workflow", "Compute & return a single value"],
            ["RETURN Clause", "Optional (never returns value to SQL directly)", "MANDATORY (RETURN dtype + RETURN val;)"],
            ["Parameter Modes", "Supports IN, OUT, and IN OUT parameters", "Typically IN parameters cleanly"],
            ["Callable in SELECT?", "NO (called standalone via EXEC / CALL)", "YES (SELECT calc_tax(sal) FROM Emp)"],
            ["DML / TCL Inside?", "Allowed (INSERT, UPDATE, COMMIT)", "Restricted if invoked inside SQL SELECT"],
        ],
        [2.45, 4.90, 4.88],
        [("Rule of Thumb: ", "teal"), ("Need multiple OUT outputs or DML updates? Use a ", "charcoal"), ("PROCEDURE", "blue"), (". Need inline formula inside SELECT? Use a ", "charcoal"), ("FUNCTION", "green"), (".", "charcoal")],
        notes="One of the top 3 PL/SQL comparison questions asked in end-semester papers & viva.",
        font_size=13.5,
    )
    d.add_split(
        "Database Triggers: Automated Event Hooks", "DATABASE TRIGGERS",
        "Trigger Timing & Granularity",
        [
            [("BEFORE Trigger:", "red"), " Runs BEFORE DML saves — ideal to ", ("validate or block invalid edits", "red"), " (RAISE_APPLICATION_ERROR)."],
            [("AFTER Trigger:", "green"), " Runs AFTER DML commits to row — ideal for ", ("audit logging & sync", "green"), "!"],
            [("Row-Level (FOR EACH ROW):", "blue"), " Fires once per affected row (accesses :OLD & :NEW)."],
            [("Statement-Level (Default):", "amber"), " Fires ONCE per SQL statement regardless of row count."],
        ],
        ":OLD vs :NEW Pseudo-Records",
        [
            [("On INSERT:", "teal"), " :NEW holds incoming row; :OLD is NULL."],
            [("On UPDATE:", "blue"), " :OLD holds prior values; :NEW holds modified values."],
            [("On DELETE:", "red"), " :OLD holds deleted row; :NEW is NULL."],
            ["Real Use Case: Track every Salary or Marks edit inside an immutable Audit_Log table!"],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Explain BEFORE vs AFTER and why :OLD/:NEW only work on FOR EACH ROW triggers.",
        mark="M8_TRIG",
    )
    d.add_sql(
        "Live Audit Trigger Implementation (Verified)", "HANDS-ON TRIGGER",
        "audit_trigger.sql — Verified via SQLite Trigger",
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
            "-- Trigger fires automatically when teacher updates Aarav:",
            "UPDATE Student SET marks = 94 WHERE roll = 101;",
            "SELECT * FROM AuditLog;",
        ],
        "How Triggers Guard Integrity",
        [
            [["Apps NEVER call the trigger manually — ", ("DBMS fires it automatically", "green"), "!"]],
            [["Captures exact ", ("old_m=88 -> new_m=94", "blue"), " trail cleanly."]],
            [["Note: Oracle uses :OLD / :NEW; MySQL & SQLite use OLD / NEW."]],
        ],
        VOUT["mod08_trigger_audit"],
        code_pt=11.6,
        notes="Point out the minor syntax nuance between Oracle (:OLD/:NEW) and MySQL/SQLite (OLD/NEW).",
    )
    d.add_split(
        "PL/SQL Packages & Full SECE2280 Integration Map", "BIG PICTURE",
        "PL/SQL Packages & Security",
        [
            [("Package:", "navy"), " Groups related Procedures, Functions, Cursors & Exceptions cleanly."],
            ["Has two parts: ", ("Specification (Public Interface)", "blue"), " + ", ("Body (Hidden Logic)", "teal"), "."],
            ["Loaded into RAM once on first call — speeds enterprise apps cleanly."],
        ],
        "How All 8 SECE2280 Modules Connect",
        [
            ["Mod 1-2: Architect problem via ", ("3-Schema & E-R Diagram", "teal"), "."],
            ["Mod 5-6: Refine keys cleanly to ", ("3NF / BCNF", "green"), "."],
            ["Mod 3-4: Implement DDL, Joins, Views & Analytics in ", ("SQL", "blue"), "."],
            ["Mod 7-8: Guard with ", ("ACID, 2PL, Triggers & Cursors", "amber"), "!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Show students how all 8 modules fit together into one cohesive database engineering pipeline.",
    )
    d.add_split(
        "Module 8 Key Takeaways & Viva Check", "SUMMARY",
        "Must-Know PL/SQL Highlights",
        [
            [("4 Sections:", "navy"), " DECLARE -> BEGIN -> EXCEPTION -> END;"],
            [("Variables:", "teal"), " %TYPE (col) and %ROWTYPE (full row) avoid schema breaks."],
            [("Explicit Cursor:", "blue"), " DECLARE -> OPEN -> FETCH -> EXIT WHEN %NOTFOUND -> CLOSE."],
            [("Triggers:", "red"), " BEFORE/AFTER DML hooks accessing :OLD and :NEW cleanly."],
        ],
        "Top University Exam & Viva Questions",
        [
            ["1. Draw PL/SQL Block Structure & explain advantages over plain SQL."],
            ["2. Differentiate ", ("Implicit vs Explicit Cursors", "blue"), " with code."],
            ["3. Compare ", ("Stored Procedure vs Function", "teal"), " across 5 parameters."],
            ["4. Write a ", ("Row-Level AFTER UPDATE Trigger", "red"), " for audit logging."],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Congratulations on completing all 8 Lecture Modules of SECE2280 DBMS!",
    )
    d.add_thank_you("MODULE 8 COMPLETE", "Full SECE2280 DBMS Lecture Series Complete — Ready for Lab Practicals!")
    d.save()

    build_dbms_notes_pdf(
        {
            "mod_num": "Module 8",
            "title": "Basics of PL/SQL (Blocks, Cursors, Procedures & Triggers)",
            "subtitle": "SECE2280 DBMS — Procedural Extensions, Anchored Types, Exceptions, Cursors & Event Triggers",
            "weightage": "03 Hrs | 08%",
            "sections": [
                {
                    "badge": "PL/SQL Blocks",
                    "title": "Block Structure, %TYPE / %ROWTYPE, Loops & Exceptions",
                    "bullets": [
                        '<span class="kb">Block Structure:</span> DECLARE (optional variables/cursors) -> BEGIN (mandatory executable SQL + logic) -> EXCEPTION (optional error handlers) -> END;',
                        '<span class="kt">Anchored Datatypes:</span> v_name Student.name%TYPE adapts automatically to column width edits; %ROWTYPE holds a full table record.',
                        '<span class="kw">Exceptions:</span> Built-in NO_DATA_FOUND, TOO_MANY_ROWS, ZERO_DIVIDE, plus custom RAISE e_err handlers.',
                    ],
                    "diagram": svg("dbms_m8_plsql_cursor"),
                },
                {
                    "badge": "Cursors & Subprograms",
                    "title": "Implicit vs Explicit Cursors, Stored Procedures & Functions",
                    "bullets": [
                        '<span class="kb">Explicit Cursor Cycle:</span> DECLARE -> OPEN -> FETCH INTO -> EXIT WHEN c%NOTFOUND -> CLOSE (or use Cursor FOR Loop).',
                        '<span class="kt">Procedure vs Function:</span> Procedures accept IN/OUT/IN OUT modes and perform tasks (cannot run inside SELECT); Functions MUST RETURN 1 value and run inside SQL SELECT.',
                    ],
                    "code": {
                        "title": "Explicit Cursor Row-by-Row Update Block",
                        "body": "DECLARE CURSOR c_top IS SELECT roll, spi FROM Student WHERE spi >= 8.0;\nBEGIN OPEN c_top; LOOP FETCH c_top INTO v_r, v_s; EXIT WHEN c_top%NOTFOUND;\n  UPDATE Student SET spi = LEAST(10, v_s + 0.5) WHERE roll = v_r;\nEND LOOP; CLOSE c_top; END;",
                        "output": "Updated: 3 rows cleanly processed inside DB engine",
                    },
                },
                {
                    "badge": "Triggers",
                    "title": "Database Triggers: BEFORE/AFTER & Audit Logging",
                    "bullets": [
                        '<span class="kb">BEFORE vs AFTER:</span> BEFORE validates/modifies :NEW before writing to disk; AFTER logs finalized changes cleanly to Audit tables.',
                        '<span class="kw">:OLD vs :NEW:</span> Available on FOR EACH ROW triggers (INSERT has :NEW; DELETE has :OLD; UPDATE has both).',
                    ],
                    "code": {
                        "title": "Verified Row-Level Audit Trigger",
                        "body": "CREATE TRIGGER trg_marks_audit AFTER UPDATE OF marks ON Student\nFOR EACH ROW BEGIN\n  INSERT INTO AuditLog VALUES(OLD.roll, OLD.marks, NEW.marks);\nEND;",
                        "output": VOUT["mod08_trigger_audit"],
                    },
                },
            ],
            "quiz": [
                ("Why use %TYPE instead of hardcoding VARCHAR2(30) in PL/SQL variables?", "It binds the variable directly to the table column type, preventing runtime errors when the column size expands later."),
                ("What is the difference between NO_DATA_FOUND and TOO_MANY_ROWS?", "SELECT INTO throws NO_DATA_FOUND on 0 rows and TOO_MANY_ROWS when a query returns 2 or more rows into a single variable."),
                ("Which pseudo-records exist during a row-level DELETE trigger?", "Only :OLD holds values (the row being removed); :NEW is NULL."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-08 - Basics of PL-SQL Notes.pdf"),
        TEMP_DIR,
    )


if __name__ == "__main__":
    build_mod5()
    build_mod6()
    build_mod7()
    build_mod8()
    print("Modules 5-8 PPTXs & A4 Notes PDFs complete!")
