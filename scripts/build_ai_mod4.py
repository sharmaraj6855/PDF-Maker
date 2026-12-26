"""Build Cardless, Transparent 3D AI Module 4 PPTX (26 slides) & A4 Notes PDF for SECE4221."""
from __future__ import annotations

import os
import subprocess
import sys

import fitz
from pptx.dml.color import RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ai_nndl_new_svgs import render_all_new_svgs
from cardless_transparent_engine import ACCENT_BLUE, GREEN_NODE, NAVY, TEAL, CardlessDeck
from ds_engine_notes import _find_chrome, _uri

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_PPTX = os.path.join(ROOT, "output", "SECE4221_Artificial_Intelligence", "Lecture", "Slides", "MOD-04 - Introduction to Prolog - Slides.pptx")
OUT_NOTES_PDF = os.path.join(ROOT, "output", "SECE4221_Artificial_Intelligence", "Lecture", "PDFs", "MOD-04 - Introduction to Prolog.pdf")
TEMP_DIR = os.path.join(ROOT, "temp")
WATERMARK_SRC = os.path.join(ROOT, "watermark.png")
SOELOGO = os.path.join(ROOT, "soelogo.png")

RED = RGBColor(196, 20, 20)
AMBER = RGBColor(180, 83, 9)


def build_slides(svgs: dict[str, str]):
    d = CardlessDeck(
        course_label="SECE4221 – Artificial Intelligence",
        short_code="SECE4221",
        footer_tag="Module 4",
        out_pptx=OUT_PPTX,
        total_slides=26,
    )

    # 1 Cover
    d.add_cover(
        eyebrow="SECE4221  •  ARTIFICIAL INTELLIGENCE  •  MOD 4",
        title="Introduction to Prolog Programming",
        subtitle_runs=[
            ("Facts & Rules, Goals, Unification, Backtracking, Control & Arithmetic", "charcoal"),
        ],
        meta_items=[
            ("Target Audience", "8th Semester B.Tech CSE  |  CO3"),
            ("Syllabus Scope", "04 Lecture Hours  |  05% Weightage"),
            ("Interactive Format", "SWI-Prolog Code + 3D Trace Diagrams"),
        ],
        hero_png=svgs["cover_ai_m4_hero"],
        notes="Welcome students to Module 4: Introduction to Prolog (CO3). Emphasize how Prolog executes Predicate Logic directly!",
    )

    # 2 Roadmap
    d.add_roadmap(
        "Module 4 Roadmap & Learning Path", "TABLE OF CONTENTS",
        [
            ("Part A: Prolog Foundations & Syntax (Slides 3–7)", "Declarative vs Imperative, Atoms, Variables, Functors, Arity, Facts, Rules & Goals.", "PartA"),
            ("Part B: English to Prolog & Unification (Slides 8–11)", "Translating natural rules cleanly, Closed-World Assumption (CWA) & Matching rules.", "PartB"),
            ("Part C: Variables & Backtracking Tree (Slides 12–14)", "Clause scope, Anonymous variable '_' & SLD Resolution tree trace.", "PartC"),
            ("Part D: Control Structures & Cut (!) (Slides 15–18)", "Conjunction, Disjunction, Green vs Red Cut, Negation (\\+), fail/0 & Recursion.", "PartD"),
            ("Part E: Arithmetic, Summary & Exam Prep (Slides 19–26)", "Math with 'is', =:= vs =, syntax pitfalls checklist, summary & viva questions.", "PartE"),
        ],
        notes="Click any section strip in Slideshow mode to jump straight to that Part.",
    )

    # 3 Story Warm-up
    d.add_story_hero_slide(
        "Story Warm-Up: Detective Clue Notebook vs Orders", "PART A: WHY PROLOG?",
        "Real-Life Analogy: Giving Clues Instead of Writing Loops",
        [
            ("In Python or C, you act like a strict chef writing ", ""),
            ("exact step-by-step loops & if-else orders", "blue"),
            (" ('How' to cook). In ", ""),
            ("Prolog (PROgramming in LOGic)", "red"),
            (", you act like a detective handing over ", ""),
            ("verified Facts & Rules", "green"),
            (" — then asking a question! Prolog automatically searches & connects the clues for you!", "teal"),
        ],
        [
            ("1. Facts (Evidence)", [[("parent(ram, luv).", "blue")], [("True assertions ending with '.'", "")]]),
            ("2. Rules (Logic Laws)", [[("grandparent(X,Z) :- ...", "teal")], [("Concludes new truths cleanly!", "")]]),
            ("3. Goal (Question)", [[("?- grandparent(ram, W).", "green")], [("Prolog finds all matches!", "red")]]),
        ],
        notes="Use the Detective Clue Notebook analogy: tell Prolog WHAT is true, not HOW to write nested loops.",
        mark="PartA",
    )

    # 4 What is Prolog & Key Features
    d.add_split(
        "What Is Prolog & Declarative Programming?", "PART A: INTRODUCTION",
        "Origin & Core Philosophy of Prolog",
        [
            [("Meaning: ", "red"), ("Prolog = ", ""), ("PROgramming in LOGic", "red"), (" — invented in 1972 by Alain Colmerauer & Robert Kowalski (France/UK).", "")],
            [("Logic Foundations: ", "teal"), ("Built directly upon ", ""), ("First-Order Predicate Logic (FOPL) Horn Clauses", "blue"), (" studied in Module 3!", "")],
            [("Non-Procedural Style: ", "green"), ("Programmers describe the problem domain cleanly; the ", ""), ("Prolog Inference Engine", "teal"), (" handles searching.", "")],
            [("Popular Runtime: ", "amber"), ("SWI-Prolog", "amber"), (" (swipl / SWISH online) — used in Expert Systems, NLP & Symbolic AI.", "")],
        ],
        "Famous Real-World Uses of Prolog",
        [
            [("1. IBM Watson Question Answering: ", "blue"), ("Used Prolog pattern matching over syntax parse trees for Jeopardy!", "")],
            [("2. Medical & Legal Expert Systems: ", "teal"), ("Encodes hospital triage guidelines & tax compliance rules transparently.", "")],
            [("3. NLP & Grammar Parsing: ", "green"), ("Definite Clause Grammars (DCGs) validate natural sentences effortlessly.", "")],
            [("4. Constraint Scheduling: ", "violet"), ("Airlines, university exam timetables & circuit verification!", "")],
        ],
        l_accent=NAVY, r_accent=TEAL,
        notes="Connect Module 3's Horn clauses directly to Prolog: every Prolog rule is literally a Horn clause executed via SLD resolution.",
    )

    # 5 Comparison: Procedural vs Declarative (BORDERED)
    d.add_split(
        "Imperative (Python/C) vs Declarative (Prolog)", "PART A: PARADIGM COMPARISON",
        "Procedural / Imperative (Python, C, Java)",
        [
            [("Primary Focus: ", "red"), ("Focuses on ", ""), ("HOW", "red"), (" to compute step-by-step commands.", "")],
            [("Control Flow: ", "blue"), ("Explicit loops (", ""), ("for, while", "blue"), ("), mutable variables & manual indexing.", "")],
            [("Execution Engine: ", "amber"), ("Sequential state mutation line by line.", "")],
            [("Best For: ", "teal"), ("OS kernels, GUIs, numerical loops & matrix math.", "")],
        ],
        "Logic / Declarative (Prolog)",
        [
            [("Primary Focus: ", "green"), ("Focuses on ", ""), ("WHAT", "green"), (" relationships hold true logically.", "")],
            [("Control Flow: ", "teal"), ("Built-in ", ""), ("Unification + Automatic Backtracking", "teal"), (" search!", "")],
            [("Variables: ", "violet"), ("Single-assignment logical bindings (cannot mutate X = X + 1!).", "")],
            [("Best For: ", "navy"), ("Knowledge graphs, theorem proving & rule engines.", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=GREEN_NODE, framed=True,
        notes="Point out why Prolog feels strange at first: you cannot reassign X = X + 1 because logical variables are mathematical unknowns, not RAM buckets.",
    )

    # 6 Prolog Terminology (4 quadrants on open canvas)
    d.add_quad_slide(
        "Prolog Terminology: Atoms, Numbers & Functors", "PART A: DATA OBJECTS & SYNTAX",
        [
            ("1. Atoms (Constants)", [
                [("Lowercase names: ", "blue"), ("ram, mango, x_1, ai_lab", "teal"), (" — represent fixed entities.", "")],
                [("Quoted atoms: ", "amber"), ("'New Delhi', 'P.P. Savani'", "amber"), (" allow capitals & spaces.", "")],
            ]),
            ("2. Numbers & Variables", [
                [("Numbers: ", "green"), ("42, -7, 3.14", "green"), (" used in arithmetic formulas.", "")],
                [("Variables START with Capital / _ : ", "red"), ("X, Student, Result, _", "red"), (" (lowercase = Atom!).", "")],
            ]),
            ("3. Compound Terms (Structures)", [
                [("Syntax: ", "violet"), ("functor(arg1, arg2, ...)", "violet"), (" wraps data cleanly.", "")],
                [("Arity Notation: ", "navy"), ("likes/2", "blue"), (" means functor 'likes' taking ", ""), ("2 arguments", "red"), (".", "")],
            ]),
            ("4. Lists in Prolog", [
                [("Ordered collection: ", "teal"), ("[ai, ml, nlp]", "teal"), (" or empty list ", ""), ("[]", "red"), (".", "")],
                [("Head-Tail Split: ", "amber"), ("[Head | Tail]", "blue"), (" separates 1st element cleanly!", "")],
            ]),
        ],
        notes="Drill the #1 beginner syntax rule: lowercase = Atom (constant), UPPERCASE or _ = Variable, every clause ends with a period '.'.",
    )

    # 7 Facts, Rules & Queries
    d.add_three_col_slide(
        "Core Building Blocks: Facts, Rules & Goals", "PART A: PROLOG PROGRAMS",
        [
            ("1. Facts (Always True)", [
                [("Unconditional truths stored in the ", ""), ("Knowledge Base (KB)", "blue"), (".", "")],
                [("Syntax: ", "teal"), ("predicate(c1, c2).", "teal")],
                [("Example: ", "green"), ("likes(raj, python).", "navy"), (" — 'Raj likes Python.'", "")],
                [("Note: ", "red"), ("No spaces between functor & '(' !", "red")],
            ]),
            ("2. Rules (Conditional IF)", [
                [("Define when a Head holds true from Body goals.", "")],
                [("Syntax: ", "violet"), ("Head :- Body.", "violet"), (" where ", ""), (":-", "red"), (" reads ", ""), ("'IF'", "red"), (".", "")],
                [("And / Or: ", "teal"), ("Comma ',' = AND", "green"), ("; Semicolon ';' = OR.", "")],
                [("Example: ", "amber"), ("pass(S) :- marks(S, M), M >= 40.", "navy")],
            ]),
            ("3. Queries / Goals (?-)", [
                [("Questions typed at prompt ", ""), ("?-", "blue"), (" to ask the KB.", "")],
                [("Ground Goal: ", "green"), ("?- likes(raj, python).", "navy"), (" → ", ""), ("true.", "green")],
                [("Variable Goal: ", "amber"), ("?- likes(raj, What).", "navy"), (" → binds What!", "")],
                [("Press ", "teal"), ("';'", "red"), (" to demand alternate answers.", "")],
            ]),
        ],
        notes="Write these three pillars side by side on the board: Period ends every statement, :- means IF, comma means AND.",
    )

    # 8 Converting English to Prolog Part B
    d.add_split(
        "Converting English into Prolog Facts & Rules", "PART B: KNOWLEDGE ENGINEERING",
        "4-Step English → Prolog Recipe",
        [
            [("Step 1 — Pick Predicates & Entities: ", "blue"), ("Nouns become lowercase ", ""), ("atoms", "teal"), (" or ", ""), ("Variables", "red"), ("; verbs/relations become functors.", "")],
            [("Step 2 — Put Conclusion on LEFT of :- : ", "green"), ("'If A then B' flips to ", ""), ("B :- A.", "red"), (" (Head :- Body!).", "")],
            [("Step 3 — Universal Quantifiers (All / Every): ", "amber"), ("Turn into shared Capital Variables: 'All birds fly' → ", ""), ("flies(X) :- bird(X).", "teal")],
            [("Step 4 — Check Order & Dot '.' : ", "violet"), ("Put base facts first, rules below, end EVERY clause with '.'!", "")],
        ],
        "Common English Traps to Avoid!",
        [
            [("Trap 1 ('If P then Q'): ", "red"), ("Students wrongly write P :- Q! Remember ", ""), (":-", "red"), (" points RIGHT-to-LEFT (", ""), ("Q :- P", "green"), (").", "")],
            [("Trap 2 ('Nobody / Not'): ", "amber"), ("'Penguins do not fly' → handle exceptions explicitly via ", ""), ("\\+ penguin(X)", "blue"), (".", "")],
            [("Trap 3 ('And' vs 'Or'): ", "teal"), ("'Rains AND Cold' uses ',' ; 'Bus OR Train' splits into TWO clauses or ';'.", "")],
            [("Trap 4 ('Same Name = Same Entity'): ", "navy"), ("Keep predicate spelling identical everywhere (dog vs dogs fails!).", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=RED,
        notes="Emphasize Trap 1 strongly! In English we say 'IF rain THEN wet'; in Prolog you MUST write 'wet :- rain.' because Head comes first.",
        mark="PartB",
    )

    # 9 Worked English -> Prolog Table
    d.add_table_slide(
        "Worked English to Prolog Translation Table", "PART B: ENGLISH CONVERSION",
        [
            ["English Statement", "Prolog Fact / Rule", "Logic Note"],
            ["Priya likes reading books.", "likes(priya, reading).", "Simple 2-arg Fact (lowercase atoms)"],
            ["Ram and Shyam are friends if both play cricket.", "friends(ram, shyam) :- plays(ram, cricket), plays(shyam, cricket).", "Comma ',' joins two AND conditions"],
            ["Every student in CSE studies Artificial Intelligence.", "studies(X, ai) :- student(X, cse).", "'Every' → uppercase variable X on both sides"],
            ["Someone is happy if they pass OR win a scholarship.", "happy(X) :- pass(X).\nhappy(X) :- scholarship(X).", "Two rules represent logical OR cleanly"],
            ["A grand-uncle is a brother of a grandparent.", "grand_uncle(U, C) :- grandparent(G, C), brother(U, G).", "Chained relational predicates"],
        ],
        [4.1, 4.9, 3.23],
        [("Key Rule: ", "red"), ("Separate ", ""), ("OR", "amber"), (" cleanly into ", ""), ("multiple rules sharing the same Head", "green"), (" — Prolog tries them top to bottom automatically!", "")],
        notes="Walk students through row 4 carefully: splitting OR into two clauses is much cleaner and safer than nesting semicolons.",
        font_size=15.0,
    )

    # 10 Goals & CWA
    d.add_split(
        "Prolog Goals, Queries & Closed-World Assumption", "PART B: QUERIES & CWA",
        "How Prolog Answers Any Goal (Query)",
        [
            [("Single Goal: ", "blue"), ("?- mammal(dog).", "navy"), (" — searches KB sequentially from Clause 1 downward.", "")],
            [("Compound Goal: ", "teal"), ("?- student(X, cse), cgpa(X, G), G >= 8.0.", "navy"), (" — proves left-to-right!", "")],
            [("Succeeds (true): ", "green"), ("If a matching fact OR a rule whose body succeeds is found.", "")],
            [("Interactive ';': ", "amber"), ("Pressing ';' forces Prolog to fail the current solution & hunt for the next!", "")],
        ],
        "Closed-World Assumption (CWA)",
        [
            [("Golden Rule: ", "red"), ("Whatever is ", ""), ("NOT provable", "red"), (" from the current KB is assumed ", ""), ("FALSE!", "red")],
            [("Example: ", "blue"), ("If ", ""), ("capital(gujarat, mumbai)", "navy"), (" is NOT in the KB, Prolog answers ", ""), ("false.", "red"), (" (not 'I don't know').", "")],
            [("Negation as Failure (\\+): ", "teal"), ("\\+ Goal", "blue"), (" succeeds ONLY when Prolog tries Goal and fails completely.", "")],
            [("Real-Life Analogy: ", "amber"), ("Train board: if a train isn't listed on the board, you assume it doesn't run!", "")],
        ],
        l_accent=NAVY, r_accent=AMBER,
        notes="Explain why Prolog answers 'false.' instead of 'unknown': under CWA, an unstored fact cannot be proved, so Prolog treats it as false.",
    )

    # 11 Unification Table
    d.add_table_slide(
        "Unification (=): Rules & 5 Worked Matching Cases", "PART B: PATTERN MATCHING",
        [
            ["Term 1", "Term 2", "Unifies?", "Resulting Variable Binding (MGU)"],
            ["student(ram, 8)", "student(ram, 8)", "YES ✓", "Identical constants & functors match (true)"],
            ["likes(raj, X)", "likes(raj, prolog)", "YES ✓", "X = prolog  (Unbound var matches atom)"],
            ["pair(X, 10)", "pair(20, Y)", "YES ✓", "X = 20,  Y = 10  (Bidirectional binding!)"],
            ["date(D, May, Y)", "date(15, M, 2026)", "YES ✓", "D = 15,  M = May? No -> fails if May uppercase!"],
            ["point(1, 2)", "point(1, 2, 3)", "NO ✗", "Same functor, DIFFERENT arity (2 ≠ 3)!"],
        ],
        [2.6, 2.6, 1.5, 5.53],
        [("3 Unification Laws: ", "red"), ("(1) Same constant, (2) Unbound var binds to any term, (3) Compound terms need ", ""), ("same functor + same arity + recursive match", "blue"), ("! Note Row 4 trap: ", ""), ("May = Var", "red"), (" vs ", ""), ("may = Atom!", "green")],
        notes="Highlight Row 4 & Row 5! Row 4 checks whether students spot capital 'May' (variable) vs 'may' (atom), and Row 5 proves arity mismatch prevents unification.",
        font_size=15.0,
    )

    # 12 Variables & Scope
    d.add_split(
        "Variables, Anonymous '_' & Scope Rules", "PART C: PROLOG VARIABLES",
        "Named Logical Variables & Clause Scope",
        [
            [("Syntax: ", "blue"), ("Starts with ", ""), ("A–Z", "blue"), (" or ", ""), ("_name", "teal"), (" (e.g., X, Marks, _Temp).", "")],
            [("Local Scope ONLY: ", "red"), ("Variable X in Rule 1 has ", ""), ("ZERO connection", "red"), (" to X in Rule 2!", "")],
            [("Instantiation: ", "teal"), ("An unbound variable becomes ", ""), ("bound (instantiated)", "green"), (" during matching, and ", ""), ("un-bound", "amber"), (" upon backtracking!", "")],
        ],
        "Anonymous Variable '_' (Don't-Care)",
        [
            [("Purpose: ", "green"), ("Used when an argument MUST exist, yet its value is irrelevant.", "")],
            [("Example: ", "blue"), ("is_parent(X) :- parent(X, _).", "navy"), (" — we don't care WHICH child!", "")],
            [("Every '_' Is Distinct: ", "red"), ("In ", ""), ("parent(_, _)", "teal"), (", the two underscores do NOT have to match each other!", "")],
            [("Compiler Bonus: ", "amber"), ("Avoids 'Singleton Variable' warnings in SWI-Prolog cleanly!", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL,
        notes="Students love the singleton variable warning fix: whenever SWI-Prolog warns 'Singleton variables: [Y]', replace unused Y with '_'.",
        mark="PartC",
    )

    # 13 SLD Resolution SVG Diagram
    d.add_diagram_slide(
        "Backtracking & SLD Resolution Search Tree", "PART C: EXECUTION ENGINE",
        svgs["ai_m4_sld_tree"],
        [("Top-to-Bottom, Left-to-Right: ", "navy"), ("Prolog acts like ", ""), ("Depth-First Search (DFS)", "blue"), ("! It expands the first matching clause ", ""), ("(Y = ram)", "green"), (", succeeds with ", ""), ("luv & kush", "green"), (", and automatically ", ""), ("backtracks", "amber"), (" on ';' to test Y = bharat!", "")],
        notes="Point at each arrow on the 3D tree: Prolog binds X=dashrath, finds ram first, yields luv & kush, then backtracks cleanly to bharat.",
    )

    # 14 Code Walkthrough 1: Facts, Rules & Interactive Query
    d.add_code(
        "Prolog Program 1: Interactive Course Eligibility KB", "PART C: LIVE KB TRACE",
        "SWI-Prolog  •  university_kb.pl (Facts, Rules & read/1 Prompt)",
        [
            "% --- 1. Base Facts: student/2, enrolled/2, score/3 ---",
            "student(aarav, cse).        student(diya, cse).",
            "enrolled(aarav, sece4221).  enrolled(diya, sece4221).",
            "score(aarav, sece4221, 88). score(diya, sece4221, 76).",
            "",
            "% --- 2. Rules with Guard (A \\= B prevents self-match!) ---",
            "classmates(A, B, Course) :-",
            "    enrolled(A, Course), enrolled(B, Course), A \\= B.",
            "honors_ai(S) :-",
            "    enrolled(S, sece4221), score(S, sece4221, M), M >= 80.",
            "",
            "% --- 3. Interactive Query Prompt (end input with '.'!) ---",
            "check_student :-",
            "    write('Enter student atom (e.g. aarav.): '), read(S),",
            "    (honors_ai(S) -> format('~w qualifies for AI Honors!~n', [S])",
            "                  ;  format('~w needs >= 80 marks for Honors.~n', [S])).",
        ],
        "Interactive I/O & Logic Highlights:",
        [
            [("Interactive read(S): ", "red"), ("Prompts user at SWI-Prolog console (note period ", ""), (".", "red"), (" after atom!).", "")],
            [("If-Then-Else '(C -> T ; E)': ", "teal"), ("Prints friendly Honors eligibility message cleanly.", "")],
            [("Self-Match Guard: ", "green"), ("classmates(aarav, B, sece4221) excludes aarav safely.", "")],
        ],
        "?- check_student.\nEnter student atom (e.g. aarav.): aarav.\naarav qualifies for AI Honors!\ntrue.",
        code_pt=12.0,
        notes="Demonstrate typing `?- check_student.` and entering `diya.` vs `aarav.` live in class.",
    )

    # 15 Control Structures Overview
    d.add_split(
        "Control Structures: Conjunction, Disjunction & Order", "PART D: CONTROL STRUCTURES",
        "Compound Goal Connectives",
        [
            [("Conjunction ( , ) — AND: ", "green"), ("Goal1, Goal2", "blue"), (" succeeds ONLY if BOTH Goal1 and Goal2 succeed.", "")],
            [("Disjunction ( ; ) — OR: ", "amber"), ("Goal1 ; Goal2", "amber"), (" succeeds if Goal1 OR Goal2 succeeds.", "")],
            [("Operator Precedence Trap: ", "red"), ("Comma ',' binds ", ""), ("TIGHTER", "red"), (" than semicolon ';' — always wrap ", ""), ("(A ; B)", "blue"), (" in parentheses!", "")],
            [("Rule Ordering Matters: ", "teal"), ("Put base cases BEFORE recursive rules to avoid infinite left-recursion!", "")],
        ],
        "Control Flow Inside Prolog Execution",
        [
            [("1. Top-Down Clause Selection: ", "blue"), ("Scans KB rules in the exact order written in the file.", "")],
            [("2. Left-to-Right Goal Evaluation: ", "teal"), ("Solves body subgoals from left to right via DFS.", "")],
            [("3. Automatic Backtracking: ", "amber"), ("When a subgoal fails, jumps back to the most recent choice point!", "")],
            [("4. Explicit Control Predicates: ", "violet"), ("Use Cut ", ""), ("!", "red"), (", ", ""), ("fail", "red"), (", and ", ""), ("\\+", "red"), (" to steer search!", "")],
        ],
        l_accent=NAVY, r_accent=TEAL,
        notes="Warn students on precedence: write `A, (B ; C).` with parentheses — without parens `A, B ; C` means `(A AND B) OR C`!",
        mark="PartD",
    )

    # 16 Cut & Negation SVG Diagram
    d.add_diagram_slide(
        "Cut (!) & Negation as Failure (\\+) Explained", "PART D: SEARCH PRUNING",
        svgs["ai_m4_control_cut"],
        [("Two Powerful Control Tools: ", "navy"), ("The Cut ", ""), ("(!)", "red"), (" freezes every variable choice made left of it and ", ""), ("discards alternate clauses", "red"), ("; Negation ", ""), ("(\\+ Goal)", "teal"), (" proves 'not Goal' using ", ""), ("Goal, !, fail", "blue"), (" under Closed-World Assumption!", "")],
        notes="Show side-by-side in the diagram how Cut turns a multi-branch search into deterministic fast if-else-if execution.",
    )

    # 17 Green Cut vs Red Cut + fail/repeat (BORDERED)
    d.add_split(
        "Green Cut vs Red Cut, fail/0 & repeat/0", "PART D: CUT COMPARISON",
        "Green Cut vs Red Cut (Declarative Impact)",
        [
            [("Green Cut (Safe Optimization): ", "green"), ("Removes useless backtracking without changing the ", ""), ("logical meaning", "green"), (" of answers.", "")],
            [("Example: ", "teal"), ("max(X,Y,X) :- X >= Y, !.\nmax(X,Y,Y) :- X < Y.", "navy")],
            [("Red Cut (Order-Dependent!): ", "red"), ("Alters logical answers if cut is deleted — relies strictly on clause order!", "")],
            [("Warning: ", "amber"), ("max(X,Y,X) :- X >= Y, !.\nmax(_,Y,Y).", "red"), (" — removing '!' breaks min/max if X >= Y!", "")],
        ],
        "Control Built-Ins: fail/0, true/0 & repeat/0",
        [
            [("fail/0 (Always Fails): ", "red"), ("Forces immediate backtracking! Great for ", ""), ("failure-driven loops", "blue"), (" printing all KB items.", "")],
            [("Example Print-All Loop: ", "teal"), ("show :- student(N, _), write(N), nl, fail.\nshow.", "navy")],
            [("true/0 (Always Succeeds): ", "green"), ("Base fallback rule after a failure loop finishes cleanly.", "")],
            [("repeat/0 (Infinite Choice Point): ", "amber"), ("Succeeds endlessly on backtrack until user exits with ", ""), ("!", "red"), (".", "")],
        ],
        l_accent=GREEN_NODE, r_accent=RED, framed=True,
        notes="Explain why examiners test 'Green Cut vs Red Cut': in max(X,Y,Y) without X<Y guard, deleting '!' returns TWO conflicting answers for max(5,2,Y)!",
    )

    # 18 Code Walkthrough 2: Cut, Recursion & Interactive Factorial
    d.add_code(
        "Prolog Program 2: Interactive Factorial Cut & Lists", "PART D: CONTROL & RECURSION",
        "SWI-Prolog  •  control_recursion.pl",
        [
            "% --- 1. Factorial with Base-Case Green Cut (!) ---",
            "fact(0, 1) :- !.",
            "fact(N, F) :-",
            "    N > 0, N1 is N - 1,",
            "    fact(N1, F1),",
            "    F is N * F1.",
            "",
            "% --- 2. Recursive List Length using Anonymous '_' ---",
            "list_len([], 0).",
            "list_len([_ | T], L) :- list_len(T, L1), L is L1 + 1.",
            "",
            "% --- 3. Interactive Factorial Prompt With Validation ---",
            "run_fact :-",
            "    write('Enter non-negative N (e.g. 5.): '), read(N),",
            "    (integer(N), N >= 0 ->",
            "        fact(N, F), format('~w! = ~w~n', [N, F])",
            "    ;   writeln('Error: Please enter an integer >= 0.')).",
        ],
        "How Recursion, Cut & Guards Work:",
        [
            [("Safe Input Check: ", "red"), ("integer(N), N >= 0", "blue"), (" rejects negative inputs before infinite decrement!", "")],
            [("Green Cut (!): ", "green"), ("fact(0, 1) :- !.", "teal"), (" locks base answer cleanly with zero wasted retries.", "")],
            [("List Unpacking [ _ | T ]: ", "amber"), ("Anonymous head discards item value while counting Tail.", "")],
        ],
        "?- run_fact.\nEnter non-negative N (e.g. 5.): 5.\n5! = 120   |   ?- list_len([ai, ml, nlp], L). -> L = 3",
        code_pt=12.0,
        notes="Highlight why checking `integer(N), N >= 0` avoids infinite recursion on accidental negative user input.",
    )

    # 19 Arithmetic Operators Intro
    d.add_table_slide(
        "Arithmetic Operators in Prolog (+, -, *, //, mod)", "PART E: ARITHMETIC",
        [
            ["Operator", "Meaning", "Example Query", "Evaluated Value"],
            ["+  ,  -", "Addition / Subtraction", "?- X is 10 + 5 - 3.", "X = 12"],
            ["*  ,  /", "Multiplication / Float Division", "?- X is 7 / 2.", "X = 3.5"],
            ["//  ,  div", "Integer Floor Division", "?- X is 7 // 2.", "X = 3"],
            ["mod  ,  rem", "Modulo Remainder (integer)", "?- X is 17 mod 5.", "X = 2"],
            ["**  or  ^", "Power / Exponentiation", "?- X is 2 ^ 5.", "X = 32"],
            ["abs(X), sqrt(X)", "Built-in Math Functions", "?- X is abs(-9) + sqrt(16).", "X = 13.0"],
        ],
        [2.2, 3.3, 3.6, 3.13],
        [("Remember: ", "red"), ("Arithmetic expressions like ", ""), ("2 + 3", "blue"), (" are NOT evaluated automatically unless triggered by ", ""), ("'is'", "green"), (" or ", ""), ("'=:= / < / >='!", "teal")],
        notes="Compare 7 / 2 (3.5 float) vs 7 // 2 (3 integer quotient) and highlight mod for even/odd checks.",
        font_size=15.5,
        mark="PartE",
    )

    # 20 SVG Diagram: is vs = vs =:=
    d.add_diagram_slide(
        "The #1 Exam Trap: Unification '=' vs 'is' vs '=:='", "PART E: EVALUATION OPERATORS",
        svgs["ai_m4_arith_flow"],
        [("Critical Distinction: ", "red"), ("'='", "red"), (" performs purely structural matching (leaves 2+3 unevaluated!); ", ""), ("'is'", "green"), (" evaluates the RIGHT side into a number & binds the left variable; ", ""), ("'=:= / =\\='", "blue"), (" evaluates BOTH sides to compare numerical equality!", "")],
        notes="Draw this 3-column contrast on the whiteboard! Every Prolog viva asks 'What is the difference between X = 2+3, X is 2+3, and 2+3 =:= 5?'",
    )

    # 21 Comparison & Relational Operators Table
    d.add_table_slide(
        "Arithmetic Relational Operators Comparison Table", "PART E: NUMERIC COMPARISONS",
        [
            ["Operator", "Meaning & Behavior", "Example Query", "Output"],
            ["=:=", "Arithmetic Equal (evaluates BOTH sides)", "?- 3 + 2 =:= 10 // 2.", "true ✓"],
            ["=\\=", "Arithmetic NOT Equal (note backslash '\\'!)", "?- 3 + 2 =\\= 6.", "true ✓"],
            ["<  ,  >", "Strictly Less Than / Greater Than", "?- 10 > 4 + 5.", "true ✓"],
            ["=<", "Less Than OR Equal (NOT '<=' !!)", "?- 5 =< 2 + 3.", "true ✓"],
            [">=", "Greater Than OR Equal", "?- 8 >= 4 * 2.", "true ✓"],
            ["=  vs  ==", "Unifies terms vs Structural identical check", "?- X == a. (unbound X)", "false ✗"],
        ],
        [1.8, 4.7, 3.8, 1.93],
        [("Syntax Alert: ", "red"), ("Prolog writes Less-or-Equal as ", ""), ("=<", "red"), (" (never <=, which looks like an implication arrow!) and Not-Equal as ", ""), ("=\\=", "blue"), ("!", "")],
        notes="Highlight '=<' (not '<=') and '=\\=' (not '!=') — writing <= or != is the most common Prolog syntax error in practical exams.",
        font_size=15.2,
    )

    # 22 Code Walkthrough 3: Interactive Arithmetic Program
    d.add_code(
        "Prolog Program 3: Interactive Grade & Parity Solver", "PART E: ARITHMETIC CODE",
        "SWI-Prolog  •  arithmetic_demo.pl",
        [
            "% --- 1. Even / Odd Check using Arithmetic '=:= ' ---",
            "parity(N, 'Even') :- 0 =:= N mod 2, !.",
            "parity(_, 'Odd').",
            "",
            "% --- 2. Deterministic Grade Tiers with Green Cuts (!) ---",
            "grade(M, 'A+') :- M >= 90, !.   grade(M, 'A')    :- M >= 80, !.",
            "grade(M, 'B')  :- M >= 60, !.   grade(M, 'Pass') :- M >= 40, !.",
            "grade(_, 'Fail').",
            "",
            "% --- 3. Interactive Student Marks Evaluation Menu ---",
            "evaluate_marks :-",
            "    write('Enter marks (0-100, end with .): '), read(M),",
            "    (number(M), M >= 0, M =< 100 ->",
            "        grade(M, G), parity(M, P),",
            "        format('Marks: ~w | Parity: ~w | Grade: ~w~n', [M, P, G])",
            "    ;   writeln('Invalid marks! Must be between 0 and 100.')).",
        ],
        "Execution Highlights:",
        [
            [("Range Guard M =< 100: ", "red"), ("Uses Prolog ", ""), ("=<", "red"), (" (NOT <=) to validate score cleanly.", "")],
            [("Single-Assignment: ", "blue"), ("Fresh variables ", ""), ("G, P", "teal"), (" receive output cleanly from predicates.", "")],
            [("Deterministic Cuts: ", "green"), ("Locks first matching tier without falling through to Fail!", "")],
        ],
        "?- evaluate_marks.\nEnter marks (0-100, end with .): 84.\nMarks: 84 | Parity: Even | Grade: A",
        code_pt=12.0,
        notes="Demonstrate invalid input `105.` vs `84.` to show validation + =< operator in action.",
    )

    # 23 Common Student Mistakes vs Correct Fixes (BORDERED A vs B)
    d.add_split(
        "Common Syntax Pitfalls vs Clean Prolog Fixes", "PART E: DEBUGGING TIPS",
        "Mistakes Students Make Often (Avoid!)",
        [
            [("1. Missing Period '.': ", "red"), ("Forgetting '.' at the end causes multi-line parser hang.", "")],
            [("2. Uppercase Constants: ", "red"), ("Writing ", ""), ("likes(Ram, Tea).", "red"), (" makes Ram & Tea variables!", "")],
            [("3. Mutable Counter Trap: ", "amber"), ("Writing ", ""), ("N is N - 1", "red"), (" instead of fresh ", ""), ("N1 is N - 1", "green"), (".", "")],
            [("4. Using '=' for Math: ", "amber"), ("Writing ", ""), ("X = 3 + 4", "red"), (" stores unevaluated tree ", ""), ("+(3,4)", "red"), ("!", "")],
        ],
        "Clean Fixes & SWI-Prolog Best Practices",
        [
            [("1. End Every Clause Properly: ", "green"), ("Always finish Facts, Rules & Queries with ", ""), (".", "green")],
            [("2. Lowercase Atoms: ", "green"), ("Write ", ""), ("likes(ram, tea).", "teal"), (" or quote ", ""), ("'Ram'", "blue"), (".", "")],
            [("3. Bind Fresh Output Variables: ", "teal"), ("Use ", ""), ("N1 is N - 1", "green"), (" then pass ", ""), ("N1", "blue"), (" recursively!", "")],
            [("4. Use 'is' / '=:=' / '=<' : ", "blue"), ("Evaluate RHS with ", ""), ("is", "green"), (" and check numbers with ", ""), ("=:= / =<", "teal"), ("!", "")],
        ],
        l_accent=RED, r_accent=GREEN_NODE, framed=True,
        notes="Keep this 4-item debugging checklist handy in the lab before starting Practical 5 and Practical 6!",
    )

    # 24 Module 4 Summary Table
    d.add_table_slide(
        "Module 4 Summary & Quick Reference Sheet", "MODULE 4 SUMMARY",
        [
            ["Topic", "Syntax / Key Operator", "Essential Takeaway"],
            ["Facts & Rules", "p(a, b).   |   head :- g1, g2.", "Unconditional truths vs IF-conditions ending with '.'"],
            ["Terms & Arity", "atom, Number, Var, func/2, [H|T]", "Uppercase/underscore = Variable; lowercase = Atom"],
            ["Unification", "Term1 = Term2", "Matches functor/arity & binds vars (no arithmetic!)"],
            ["Backtracking", "?- g(X).   press ';'", "DFS search through KB; CWA marks unprovable as false"],
            ["Control Flow", ", (AND)  ; (OR)  ! (Cut)  \\+ (Not)", "! freezes choices; fail loops all; \\+ proves CWA negation"],
            ["Arithmetic", "is, + - * / // mod, =:= =\\= =< >=", "RHS of 'is' must be ground; NEVER write '<=' or 'N is N-1'"],
        ],
        [2.2, 4.4, 5.63],
        [("Module 4 Goal Met (CO3): ", "green"), ("Students can model real-world rules in Prolog cleanly and verify logic with ", ""), ("SWI-Prolog queries", "blue"), (" — ready for ", ""), ("Practical 5 & Practical 6!", "red")],
        notes="Summarize Module 4 cleanly in 60 seconds and preview how Practical 5 (Animals) and Practical 6 (Family Tree) directly apply these constructs.",
        font_size=15.0,
    )

    # 25 Practice & Viva Questions
    d.add_split(
        "Exam & Viva Practice Questions (Module 4)", "PRACTICE & VIVA PREP",
        "Short & Viva Questions (2–3 Marks)",
        [
            [("Q1: ", "red"), ("Differentiate Fact, Rule, and Query in Prolog with one example each.", "")],
            [("Q2: ", "blue"), ("Why does ", ""), ("? - X = 2 + 3", "navy"), (" NOT give X = 5? Contrast ", ""), ("'='", "red"), (" vs ", ""), ("'is'", "green"), (" vs ", ""), ("'=:='", "teal"), (".", "")],
            [("Q3: ", "amber"), ("What is the Anonymous Variable ", ""), ("'_' ", "blue"), ("and how does ", ""), ("parent(_, _)", "teal"), (" behave?", "")],
            [("Q4: ", "violet"), ("Explain Closed-World Assumption (CWA) & Negation as Failure (\\+).", "")],
        ],
        "Long & Coding Questions (5–7 Marks)",
        [
            [("Q5: ", "teal"), ("Translate 5 English rules into Prolog (e.g., grandparent, cousin, eligible, mammal).", "")],
            [("Q6: ", "green"), ("Explain Cut (!) with its Search Tree; distinguish Green Cut vs Red Cut.", "")],
            [("Q7: ", "blue"), ("Trace SLD Backtracking step-by-step on a multi-clause Knowledge Base.", "")],
            [("Q8: ", "red"), ("Write recursive Prolog predicates for ", ""), ("factorial(N, F)", "navy"), (" and ", ""), ("sum_list(L, S)", "navy"), (".", "")],
        ],
        l_accent=NAVY, r_accent=TEAL,
        notes="Assign Q2, Q5, and Q8 as homework practice before the next tutorial.",
    )

    # 26 Thank You
    d.add_thank_you(
        "MODULE 4 COMPLETE",
        "Next Up: Practical 5 (Animals KB) & Practical 6 (Family Tree) + Module 5: Uncertain Reasoning",
        notes="Thank the class and transition smoothly to Practical 5 & 6 lab implementation.",
    )

    d.save()


def build_notes_pdf(svgs: dict[str, str]):
    os.makedirs(os.path.dirname(OUT_NOTES_PDF), exist_ok=True)
    soelogo = _uri(SOELOGO)
    wm_uri = _uri(os.path.join(ROOT, "temp", "watermark_faint.png"))
    diag_sld = _uri(svgs["ai_m4_sld_tree"])
    diag_cut = _uri(svgs["ai_m4_control_cut"])
    diag_arith = _uri(svgs["ai_m4_arith_flow"])

    sections = [
        ("sec1", "Part A", "1. Introduction to Prolog & Logic Terminology", f"""
        <ul class="bul">
          <li><span class="kw">Prolog (PROgramming in LOGic):</span> A declarative logic programming language built directly on <span class="kb">First-Order Predicate Logic (FOPL)</span> Horn Clauses. You specify <em>what</em> facts and rules hold true; Prolog's engine derives <em>how</em> to satisfy your goal.</li>
          <li><span class="kg">4 Term Types:</span> <strong>Atoms</strong> (lowercase: <code>ram</code>, <code>'New Delhi'</code>), <strong>Numbers</strong> (<code>42, 3.14</code>), <strong>Variables</strong> (start with <code>A-Z</code> or <code>_</code>: <code>X, Result, _</code>), and <strong>Compound Terms</strong> (<code>likes/2</code> = functor <code>likes</code> with arity 2).</li>
          <li><strong>Facts vs Rules vs Queries:</strong> Facts assert base truths (<code>parent(ram, luv).</code>). Rules use <code>:-</code> meaning <strong>IF</strong> (<code>grandparent(X,Z) :- parent(X,Y), parent(Y,Z).</code>). Queries start with <code>?-</code> and press <code>;</code> for alternative matches.</li>
        </ul>
        <div class="analogy"><strong>Real-Life Detective Analogy:</strong> Writing Prolog is like giving a detective verified clues (Facts) and legal rules (Rules), then asking <em>"Who is the suspect?"</em> (Goal) instead of micromanaging step-by-step Python <code>for</code> loops!</div>
        """),
        ("sec2", "Part B", "2. English to Prolog Conversion, Goals & Unification", f"""
        <ul class="bul">
          <li><span class="kw">IF-Direction Trap:</span> English <em>"If it rains, the road gets wet"</em> flips in Prolog so Conclusion sits on the LEFT: <code>wet(road) :- rains.</code></li>
          <li><span class="kb">Universal Quantifiers:</span> <em>"Every CSE student studies AI"</em> becomes <code>studies(X, ai) :- student(X, cse).</code></li>
          <li><span class="kg">Closed-World Assumption (CWA):</span> Anything not provable from the Knowledge Base is assumed <code>false.</code> Under CWA, Negation as Failure <code>\\+ Goal</code> succeeds when <code>Goal</code> fails completely.</li>
          <li><strong>Unification (<code>=</code>):</strong> Two terms unify iff constants match, an unbound variable binds to the other term, or compound functors share identical name + arity with recursively unifying arguments.</li>
        </ul>
        """),
        ("sec3", "Part C", "3. Variables, Anonymous '_' & Backtracking Tree", f"""
        <ul class="bul">
          <li><span class="kw">Clause-Local Scope:</span> Variable <code>X</code> in one rule is completely separate from <code>X</code> in another rule.</li>
          <li><span class="kb">Anonymous Variable <code>_</code>:</span> Represents a don't-care placeholder; multiple <code>_</code> tokens in the same clause (<code>parent(_, _)</code>) remain independent.</li>
          <li><span class="kg">SLD Execution Tree:</span> Searches top-to-bottom across clauses and left-to-right across subgoals (DFS), automatically undoing variable bindings on backtrack.</li>
        </ul>
        <div class="diag-box"><img src="{diag_sld}" alt="SLD Backtracking Tree"/></div>
        """),
        ("sec4", "Part D", "4. Control Structures: Comma, Semicolon, Cut (!) & Fail", f"""
        <ul class="bul">
          <li><strong>Conjunction (<code>,</code>) vs Disjunction (<code>;</code>):</strong> Comma = AND (binds tighter); Semicolon = OR (use parentheses cleanly or write two clauses).</li>
          <li><span class="kw">Cut (<code>!</code>):</span> Always succeeds once, freezes bindings made to its left, and prunes alternate clauses below. <strong>Green Cut</strong> preserves exact answers (speed boost); <strong>Red Cut</strong> changes outputs if removed!</li>
          <li><span class="kb"><code>fail/0</code> & Failure Loops:</span> Forces backtracking cleanly to process/print all KB records.</li>
        </ul>
        <div class="diag-box"><img src="{diag_cut}" alt="Cut and Negation Control"/></div>
        """),
        ("sec5", "Part E", "5. Arithmetic Operators, Code & Master Summary", f"""
        <div class="formula-box"><strong>Arithmetic Evaluation Rule:</strong> <code>X = 2 + 3</code> binds term <code>+(2,3)</code> (NO math); <code>X is 2 + 3</code> evaluates RHS → <code>5</code>; <code>2+3 =:= 5</code> evaluates BOTH sides! Less-or-equal is <code>=&lt;</code> (never <code>&lt;=</code>), Not-Equal is <code>=\\=</code>.</div>
        <div class="diag-box"><img src="{diag_arith}" alt="Prolog Arithmetic Operators"/></div>
        <div class="code-card">
          <div class="code-hdr">Verified SWI-Prolog Example: Factorial Cut + List Sum</div>
          <pre>fact(0, 1) :- !.
fact(N, F) :- N &gt; 0, N1 is N - 1, fact(N1, F1), F is N * F1.

sum_list([], 0).
sum_list([H|T], S) :- sum_list(T, S1), S is H + S1.</pre>
          <div class="code-out">?- fact(5, F). → F = 120.   |   ?- sum_list([10, 20, 30], S). → S = 60.</div>
        </div>
        <table class="tbl">
          <tr><th>Operator</th><th>Category</th><th>Behavior &amp; Example</th></tr>
          <tr><td><code>=</code></td><td>Unification</td><td>Matches structure only: <code>X = 2+3</code> binds unevaluated tree</td></tr>
          <tr><td><code>is</code></td><td>Arithmetic Bind</td><td>Evaluates ground RHS into LHS: <code>Y is 7 // 2</code> → <code>3</code></td></tr>
          <tr><td><code>=:= , =\\= , =&lt; , &gt;=</code></td><td>Numeric Compare</td><td>Evaluates both sides: <code>17 mod 5 =:= 2</code> → <code>true</code></td></tr>
        </table>
        """),
    ]

    sec_blocks = []
    toc_links = []
    for i, (sid, badge, title, body) in enumerate(sections, 1):
        toc_links.append(f'<a class="toc-item" href="#{sid}"><span class="toc-n">{i}</span><span>{title}</span></a>')
        sec_blocks.append(
            f'<section id="{sid}" class="sec-card"><div class="sec-hdr"><span class="sec-badge">{badge}</span><h2>{title}</h2></div>{body}</section>'
        )

    quiz_items = "".join([
        '<div class="q-item"><span class="q-q">Q1.</span> Why does <code>X = 2 + 3</code> differ from <code>X is 2 + 3</code>? What happens on <code>X is Y + 1</code> if Y is unbound? <em>(Answer: <code>=</code> only unifies syntax trees; <code>is</code> evaluates RHS arithmetic and raises Instantiation Error if Y is unbound.)</em></div>',
        '<div class="q-item"><span class="q-q">Q2.</span> Contrast Green Cut vs Red Cut in Prolog. <em>(Answer: Green Cut only prunes redundant branches without altering answers; Red Cut changes output truth if deleted.)</em></div>',
        '<div class="q-item"><span class="q-q">Q3.</span> Convert "Every animal that barks and is warm-blooded is a dog" into a Prolog rule. <em>(Answer: <code>dog(X) :- animal(X), barks(X), warm_blooded(X).</code>)</em></div>',
    ])

    doc_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
  @page {{ size: A4; margin: 12mm 13mm 15mm 13mm; }}
  body {{ font-family: 'Cambria', Georgia, serif; color: #1e293b; font-size: 9.6pt; line-height: 1.42; margin: 0; padding: 0; }}
  .wm-bg {{ position: fixed; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 340px; opacity: 0.08; z-index: -1; pointer-events: none; }}
  .hero {{ background: linear-gradient(135deg, #0f294a 0%, #0d7377 100%); color: #ffffff; border-radius: 10px; padding: 13px 16px; margin-bottom: 10px; }}
  .hero-top {{ display: flex; justify-content: space-between; font-size: 8pt; font-weight: 700; margin-bottom: 4px; color: #99f6e4; }}
  .uni-pill {{ letter-spacing: 0.4px; }}
  .wt-pill {{ background: rgba(255,255,255,0.16); padding: 2px 8px; border-radius: 99px; color: #ffffff; }}
  .hero h1 {{ margin: 0 0 3px; font-size: 17.5pt; line-height: 1.18; }}
  .hero p {{ margin: 0; font-size: 9.6pt; color: #e0f2fe; }}
  .meta-bar {{ display: flex; justify-content: space-between; align-items: center; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 6px 12px; margin-bottom: 10px; font-size: 8.8pt; }}
  .meta-bar img {{ height: 24px; }}
  .toc-box {{ background: #eff6ff; border: 1.2px solid #0284c7; border-radius: 10px; padding: 9px 13px; margin-bottom: 12px; }}
  .toc-title {{ font-weight: 800; color: #0f294a; font-size: 10.5pt; margin-bottom: 5px; }}
  .toc-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 4px 14px; }}
  .toc-item {{ text-decoration: none; color: #0f294a; font-size: 9pt; display: flex; align-items: center; gap: 6px; }}
  .toc-n {{ background: #0f294a; color: #fff; font-weight: 700; font-size: 7.5pt; padding: 1px 6px; border-radius: 99px; }}
  .sec-card {{ background: #ffffff; border: 1.2px solid #cbd5e1; border-top: 3.5px solid #0d7377; border-radius: 10px; padding: 10px 13px; margin-bottom: 10px; }}
  .sec-hdr {{ display: flex; align-items: center; gap: 8px; margin-bottom: 5px; page-break-after: avoid; }}
  .sec-badge {{ background: #e0f2fe; color: #0369a1; border: 1px solid #7dd3fc; border-radius: 99px; padding: 1px 8px; font-size: 7.8pt; font-weight: 700; text-transform: uppercase; }}
  .sec-hdr h2 {{ margin: 0; font-size: 12pt; color: #0f294a; }}
  ul.bul {{ margin: 4px 0 6px 18px; padding: 0; }}
  ul.bul li {{ margin-bottom: 3.5px; }}
  .kw {{ color: #c41414; font-weight: 700; }}
  .kb {{ color: #0369a1; font-weight: 700; }}
  .kg {{ color: #15803d; font-weight: 700; }}
  .analogy {{ background: #fef3c7; border-left: 4px solid #b45309; padding: 6px 10px; border-radius: 6px; font-size: 9.2pt; margin: 6px 0; page-break-inside: avoid; }}
  .formula-box {{ background: #eff6ff; border-left: 4px solid #0369a1; padding: 6px 10px; border-radius: 6px; font-size: 9.2pt; margin: 6px 0; page-break-inside: avoid; }}
  .diag-box {{ text-align: center; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 6px; margin: 6px 0; page-break-inside: avoid; }}
  .diag-box img {{ max-width: 100%; max-height: 220px; }}
  .tbl {{ width: 100%; border-collapse: collapse; margin: 6px 0; font-size: 8.8pt; page-break-inside: avoid; }}
  .tbl th {{ background: #0f294a; color: #fff; padding: 5px 7px; text-align: left; border: 1px solid #0f294a; }}
  .tbl td {{ padding: 4px 7px; border: 1px solid #cbd5e1; }}
  .tbl tr:nth-child(even) td {{ background: #f8fafc; }}
  .code-card {{ background: #0f1f38; color: #e2e8f0; border: 1.5px solid #0d9488; border-radius: 8px; margin: 6px 0; overflow: hidden; page-break-inside: avoid; }}
  .code-hdr {{ background: #16325c; color: #7dd3fc; padding: 4px 10px; font-size: 8.4pt; font-weight: 700; border-bottom: 1px solid #38bdf8; }}
  .code-card pre {{ margin: 0; padding: 7px 10px; font-family: 'Cambria', monospace; font-size: 8.4pt; line-height: 1.35; white-space: pre-wrap; }}
  .code-out {{ background: #134e4a; color: #ccfbf1; padding: 4px 10px; font-size: 8.3pt; border-top: 1px solid #0d9488; }}
  .quiz-card {{ background: #f0fdf4; border: 1.3px solid #15803d; border-radius: 10px; padding: 10px 13px; page-break-inside: avoid; }}
  .quiz-card h2 {{ margin: 0 0 6px; color: #15803d; font-size: 12pt; }}
  .q-item {{ background: #ffffff; border: 1px solid #bbf7d0; border-radius: 6px; padding: 5px 9px; margin-bottom: 5px; font-size: 9pt; }}
  .q-q {{ font-weight: 700; color: #0f294a; }}
</style></head><body>
  <img src="{wm_uri}" class="wm-bg" alt=""/>
  <div class="hero">
    <div class="hero-top">
      <span class="uni-pill">P. P. SAVANI UNIVERSITY • SECE4221 ARTIFICIAL INTELLIGENCE</span>
      <span class="wt-pill">Module 4 • 04 Hrs | 05% Weightage | CO3</span>
    </div>
    <h1>Module 4: Introduction to Prolog</h1>
    <p>Declarative Logic Programming, English to Facts &amp; Rules, Goals, Unification, Backtracking, Control Structures &amp; Arithmetic Operators</p>
  </div>
  <div class="meta-bar">
    <span><strong>Presented by:</strong> Mr. Rajkumar Sharma (RKS) &nbsp;|&nbsp; <strong>8th Sem B.Tech CSE</strong> &nbsp;|&nbsp; Ivan Bratko (SWI-Prolog)</span>
    <img src="{soelogo}" alt="PPSU SOE"/>
  </div>
  <div class="toc-box">
    <div class="toc-title">Table of Contents (Quick Navigation)</div>
    <div class="toc-grid">{''.join(toc_links)}</div>
  </div>
  {''.join(sec_blocks)}
  <section id="quiz" class="quiz-card">
    <h2>Quick Revision &amp; Exam Viva Questions</h2>
    {quiz_items}
  </section>
</body></html>"""

    html_p = os.path.join(TEMP_DIR, "_notes_ai_m4.html")
    raw_pdf = os.path.join(TEMP_DIR, "_notes_ai_m4_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(doc_html)

    chrome = _find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
         f"--print-to-pdf={raw_pdf}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    doc = fitz.open(raw_pdf)
    tot = len(doc)
    for pi, page in enumerate(doc, 1):
        rect = page.rect
        page.draw_line((36, rect.height - 28), (rect.width - 36, rect.height - 28), color=(0.8, 0.84, 0.88), width=0.7)
        page.insert_text((36, rect.height - 15),
                         "School of Engineering, P P Savani University  |  SECE4221 – Artificial Intelligence (Module 4)  |  RKS",
                         fontsize=8.2, color=(0.28, 0.33, 0.41))
        page.insert_text((rect.width - 92, rect.height - 15), f"Page {pi} of {tot}", fontsize=8.2, color=(0.06, 0.16, 0.29))
    doc.save(OUT_NOTES_PDF)
    doc.close()
    for p in (html_p, raw_pdf):
        if os.path.exists(p):
            os.remove(p)
    print(f"Saved Notes PDF ({tot} A4 pages) -> {OUT_NOTES_PDF}")


def main():
    svgs = render_all_new_svgs()
    build_slides(svgs)
    build_notes_pdf(svgs)


if __name__ == "__main__":
    main()
