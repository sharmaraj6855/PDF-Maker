#!/usr/bin/env python3
"""
Builds complete SECE4221 Artificial Intelligence Module 3 (Knowledge Representation):
  1. 45-slide Cambria-only PPTX with 10 crisp 3D SVG diagrams/flowcharts, semantic keyword
     highlighting, single-line headings/subheadings, real-life stories, worked numericals,
     verified Python code slides, and OOXML 3D bevels/elevation ->
       output/SECE4221_Artificial_Intelligence/Lecture/Slides/MOD-03 - Knowledge Representation - Slides.pptx
  2. Complete colorful A4 Study Notes PDF booklet with watermark, soelogo, TOC, diagrams,
     tables, live Python examples, and Practice Q&A ->
       output/SECE4221_Artificial_Intelligence/Lecture/PDFs/MOD-03 - Knowledge Representation.pdf
"""
from __future__ import annotations

import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS = os.path.join(ROOT, "scripts")
sys.path.insert(0, SCRIPTS)

from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
import pymupdf as fitz

from ai_m3_svg_diagrams import generate_all as generate_ai_m3_svgs
from cardless_transparent_engine import CardlessDeck
from ds_engine_pptx import (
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
from ds_engine_notes import _find_chrome, _uri

OUT_DIR = os.path.join(ROOT, "output", "SECE4221_Artificial_Intelligence", "Lecture")
OUT_PPTX = os.path.join(OUT_DIR, "Slides", "MOD-03 - Knowledge Representation - Slides.pptx")
OUT_NOTES_PDF = os.path.join(OUT_DIR, "PDFs", "MOD-03 - Knowledge Representation.pdf")
TEMP_DIR = os.path.join(ROOT, "temp")

AI_COURSE = "SECE4221 – Artificial Intelligence"


def build_slides(svgs: dict[str, str]):
    d = CardlessDeck(AI_COURSE, "SECE4221", "Module 3", OUT_PPTX, 45)

    # 1. Cover (Cardless Editorial + Transparent 3D Cover SVG)
    d.add_cover(
        "SECE4221  •  ARTIFICIAL INTELLIGENCE",
        "Module 3: Knowledge Representation",
        [("Logic, Resolution, ", "teal"), ("Semantic Nets, Frames ", "blue"), ("& Non-Monotonic Reasoning", "amber")],
        [
            ("Course & Audience", "Artificial Intelligence (SECE4221)  |  8th Sem CSE"),
            ("Duration & Syllabus Weightage", "09 Theory Hours  •  20% Weightage  •  CO2 (RBT 2, 3)"),
            ("Core Skills Built", "PL, FOPL, CNF Resolution, Semantic Nets, Chaining & TMS"),
        ],
        svgs["cover_ai_m3_hero"],
        "Welcome to Module 3 of SECE4221 Artificial Intelligence. While Module 2 focused on searching states, Module 3 shows how an AI stores, connects, and reasons with human knowledge cleanly.",
    )

    # 2. Roadmap
    d.add_roadmap(
        "Module 3 Roadmap & Syllabus Map", "MODULE 3 OVERVIEW",
        [
            ("Part A: KR & Mappings (S3–S8)", "Representations, Mappings, 4 KR Approaches, 4 Properties & Design Issues", "PartA"),
            ("Part B: PL & FOPL Logic (S9–S16)", "Propositional Logic, Truth Tables, Quantifiers (∀/∃) & English to FOPL", "PartB"),
            ("Part C: CNF & Resolution (S17–S23)", "9-Step Clausal Form, Skolemization, MGU Unification & Marcus Proof", "PartC"),
            ("Part D: Semantic Nets & Frames (S24–S29)", "Inheritance, Partitioned Nets, Minsky Frames & Procedural Demons", "PartD"),
            ("Part E: Inference Control (S30–S36)", "Procedural vs Declarative Knowledge, Forward vs Backward Chaining", "PartE"),
            ("Part F: Symbolic Uncertainty (S37–S45)", "Symbolic Reasoning Under Uncertainty: Non-Monotonic Logics, CWA, TMS & Q&A", "PartF"),
        ],
        "Walk students through all six parts of Module 3. Point out that each card is clickable during presentation for quick revision.",
    )

    # =========================================================================
    # PART A: REPRESENTATIONS, MAPPINGS & APPROACHES (Slides 3-8)
    # =========================================================================
    # 3
    d.add_story_hero_slide(
        "Story Warm-Up: Why AI Needs Structured KR", "PART A: KR FOUNDATIONS",
        "Real-Life Analogy: Emergency Doctor vs Raw Phonebook",
        [
            ("Imagine giving an emergency room doctor a 10,000-line raw text file instead of an organized chart. Data alone does ", ""),
            ("NOT create intelligence", "red"),
            (" — the doctor needs structured ", ""),
            ("facts, medical rules, and relationships", "teal"),
            (" (if Fever AND Low Platelets -> test Dengue!) to act within seconds!", ""),
        ],
        [
            ("Raw Data", [[("Numbers/words alone: ", "blue"), ("'103F', 'Marcus'", "amber")], [("No context or inference rule attached", "")]]),
            ("Represented Knowledge", [[("Meaningful symbols: ", "teal"), ("Temp(Pat, 103)", "blue")], [("Connects facts cleanly to actions", "green")]]),
            ("Automated Reasoning", [[("Derives NEW truths: ", "red"), ("Diagnose(Dengue)", "green")], [("Solves unseen situations reliably!", "")]]),
        ],
        notes="Start with the emergency room analogy so students instantly feel the difference between storing raw data strings and representing usable knowledge.",
        mark="PartA",
    )

    # 4
    d.add_split(
        "What Is Knowledge Representation (KR)?", "PART A: KR FOUNDATIONS",
        "Core Definition & Knowledge Ladder",
        [
            [("Knowledge Representation (KR) ", "red"), ("is the field of AI dedicated to encoding information about the world into symbols a computer can store and reason with.", "")],
            [("Data -> Information -> ", "blue"), ("Knowledge -> Wisdom:", "teal"), (" AI operates at the Knowledge level using structured facts & rules.", "")],
            [("Two Key Parts: ", "navy"), ("Knowledge Base (KB)", "red"), (" stores domain facts, while the ", ""), ("Inference Engine", "green"), (" derives new conclusions.", "")],
            [("Real-Life Example: ", "amber"), ("Google Knowledge Graph links ", ""), ("'PPSU -> locatedIn -> Surat'", "teal"), (" so Search answers directly!", "")],
        ],
        "Six Core Types of Knowledge",
        [
            [("1. Declarative Knowledge: ", "blue"), ("Know WHAT is true — facts, objects, definitions (e.g., 'Python is interpreted').", "")],
            [("2. Procedural Knowledge: ", "teal"), ("Know HOW to do a task — step-by-step code, recipes, or algorithms.", "")],
            [("3. Meta-Knowledge: ", "violet"), ("Knowledge ABOUT other knowledge — which rule to try first!", "")],
            [("4. Heuristic & Structural: ", "green"), ("Rules-of-thumb (Module 2) + part-whole / IS-A hierarchies between classes.", "")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Clarify the two-box architecture of any intelligent knowledge system: Knowledge Base + Inference Engine, plus Declarative vs Procedural.",
    )

    # 5
    d.add_diagram_slide(
        "Representations and Mappings in AI", "PART A: KR FOUNDATIONS",
        svgs["ai_m3_rep_map"],
        [("Key Concept: ", "navy"), ("Knowledge Representation requires a clean ", ""), ("Forward Mapping", "blue"), (" (Facts → Symbols), symbolic reasoning inside AI, and a ", ""), ("Backward Mapping", "green"), (" (New Symbols → Human Facts) so conclusions stay faithful to reality.", "")],
        notes="Trace the rectangle loop carefully: Real World -> Forward Map -> AI Internal Symbols -> Logic Deduction -> Backward Map back to Real World.",
    )

    # 6
    d.add_quad_slide(
        "Four Approaches to Knowledge Representation", "PART A: KR APPROACHES",
        [
            ("1. Simple Relational", [
                [("Stores facts cleanly as ", ""), ("database tables / rows", "blue"), (" (Name, Roll, Dept).", "")],
                [("Best for ", "green"), ("fast SQL lookup", "green"), ("; ", ""), ("weakness: NO inference", "red"), (" beyond stored rows!", "")],
            ]),
            ("2. Inheritable Knowledge", [
                [("Organizes objects in ", ""), ("IS-A / Instance hierarchies", "teal"), (" (Semantic Nets, Frames).", "")],
                [("Child nodes ", "green"), ("automatically inherit", "green"), (" parent traits — avoids duplicate storage!", "")],
            ]),
            ("3. Inferential Knowledge", [
                [("Encodes facts as ", ""), ("formal logic formulas", "blue"), (" (Predicate Logic / FOPL).", "")],
                [("Uses ", "red"), ("resolution & inference rules", "red"), (" to prove brand-new facts mathematically.", "")],
            ]),
            ("4. Procedural Knowledge", [
                [("Represents knowledge as ", ""), ("executable rules / IF-THEN code", "amber"), (" (do X when Y holds).", "")],
                [("Super ", "green"), ("fast execution", "green"), (", but ", ""), ("hard to read or modify", "red"), (" by non-programmers.", "")],
            ]),
        ],
        notes="Compare all four classical KR approaches from Rich & Knight. Students frequently get asked to list and give an example of each in university exams.",
    )

    # 7
    d.add_diagram_slide(
        "Four Desirable Properties of a KR System", "PART A: KR PROPERTIES",
        svgs["ai_m3_four_props"],
        [("Exam Rule: ", "red"), ("A strong KR system balances ", ""), ("Representational Adequacy", "blue"), (" (expressive power), ", ""), ("Inferential Adequacy", "teal"), (", ", ""), ("Inferential Efficiency", "green"), (" (fast search), and ", ""), ("Acquisitional Efficiency", "red"), (" (easy updates).", "")],
        notes="Emphasize that there is always an engineering trade-off: raw FOPL maximizes Representational Adequacy, whereas Frames & Rules improve Efficiency.",
    )

    # 8
    d.add_quad_slide(
        "Design Issues in Knowledge Representation", "PART A: KR ISSUES",
        [
            ("1. Important Attributes", [
                [("Which properties matter across domains? ", ""), ("IS-A", "blue"), (" and ", ""), ("INSTANCE-OF", "teal"), (" appear everywhere!", "")],
                [("Keep core attributes universal; avoid cluttering every object.", "")],
            ]),
            ("2. Relations Among Attributes", [
                [("Attributes can hold ", ""), ("inverses", "violet"), (" (Parent <-> Child), ", ""), ("single-valued", "red"), (" limits (Age), & ", ""), ("existence bounds", "teal"), (".", "")],
                [("Explicit rules prevent impossible values like negative height.", "")],
            ]),
            ("3. Choosing Granularity", [
                [("How ", ""), ("detailed (fine vs coarse)", "amber"), (" should primitives be? High-level facts vs atomic primitives.", "")],
                [("Example: 'John spotted Mary' vs breaking 'spot' into eye optics!", "")],
            ]),
            ("4. Set vs Elements & Object Choice", [
                [("Decide between ", ""), ("Set-level", "green"), (" traits ('All Dogs bark') vs ", ""), ("Individual", "blue"), (" traits ('Spot is 4kg').", "")],
                [("Also pick canonical names so 'Bank(river)' != 'Bank(finance)'!", "red")],
            ]),
        ],
        notes="Walk students through Rich & Knight's 4 KR representation issues, especially Granularity and Attribute Inverse/Existence.",
    )

    # =========================================================================
    # PART B: PROPOSITIONAL LOGIC & PREDICATE LOGIC (Slides 9-16)
    # =========================================================================
    # 9
    d.add_story_hero_slide(
        "Story Warm-Up: Campus Rain Detective", "PART B: PROPOSITIONAL & FOPL",
        "Real-Life Puzzle: Translating Everyday Clues into Symbols",
        [
            ("Suppose your friend tells you: ", ""),
            ("'If it rains (P), the ground gets wet (Q). If the ground is wet (Q), sports practice cancels (R).' ", "blue"),
            ("Now you look out the window and see rain (P = True)! Immediately your brain concludes ", ""),
            ("practice is cancelled (R = True)", "green"),
            (" — formal logic turns this exact human reasoning into algebra!", "teal"),
        ],
        [
            ("Symbols (Atoms)", [[("P = 'It rains'", "blue")], [("Q = 'Ground wet'  |  R = 'Cancelled'", "teal")]]),
            ("Rules (Implications)", [[("Rule 1: P → Q", "violet")], [("Rule 2: Q → R", "amber")]]),
            ("Logical Deduction", [[("Given P = True → Q = True", "green")], [("Q = True → R = True [PROVED!]", "red")]]),
        ],
        notes="This simple P -> Q -> R chain introduces Propositional Logic syntax, Modus Ponens, and why AI converts English into crisp Boolean statements.",
        mark="PartB",
    )

    # 10
    d.add_split(
        "Propositional Logic (PL): Syntax & Connectives", "PART B: PROPOSITIONAL LOGIC",
        "Core Concepts of Propositional Logic",
        [
            [("Proposition: ", "red"), ("A declarative statement that is strictly ", ""), ("TRUE or FALSE", "green"), (" (never both). Questions/commands are NOT propositions.", "")],
            [("Atomic Symbols: ", "blue"), ("Single indivisible letters like ", ""), ("P, Q, R", "blue"), (" (e.g., P = 'Today is Monday').", "")],
            [("Compound Formula: ", "teal"), ("Atomic propositions joined by ", ""), ("5 logical connectives", "teal"), (" (¬, ∧, ∨, →, ↔).", "")],
            [("Precedence Order: ", "amber"), ("Parentheses () → ¬ (NOT) → ∧ (AND) → ∨ (OR) → → (Implies) → ↔ (IFF).", "")],
        ],
        "Five Logical Connectives Explained",
        [
            [("¬P (Negation / NOT): ", "red"), ("Flips truth value (True → False).", "")],
            [("P ∧ Q (Conjunction / AND): ", "green"), ("True ONLY when BOTH P and Q are True.", "")],
            [("P ∨ Q (Disjunction / OR): ", "blue"), ("True when AT LEAST ONE of P, Q is True.", "")],
            [("P → Q (Implication): ", "amber"), ("'If P then Q' — False ONLY when P=T and Q=F! Equivalent to ", ""), ("¬P ∨ Q", "red"), (".", "")],
            [("P ↔ Q (Biconditional / IFF): ", "violet"), ("True when P and Q have the SAME truth value.", "")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Remind 8th-semester students of the crucial implication rule: (False -> True) is TRUE, and P -> Q is logically identical to (not P OR Q).",
    )

    # 11
    d.add_table_slide(
        "Truth Tables, Laws & Valid Inference Rules", "PART B: PROPOSITIONAL LOGIC",
        [
            ["P", "Q", "¬P", "P ∧ Q", "P ∨ Q", "P → Q (¬P ∨ Q)", "P ↔ Q"],
            ["T", "T", "F", "T", "T", "T", "T"],
            ["T", "F", "F", "F", "T", "F  [ONLY FALSE!]", "F"],
            ["F", "T", "T", "F", "T", "T", "F"],
            ["F", "F", "T", "F", "F", "T", "T"],
        ],
        [1.1, 1.1, 1.1, 1.4, 1.4, 3.6, 2.53],
        [("Key Laws: ", "red"), ("Tautology", "green"), (" = always True (P ∨ ¬P); ", ""), ("Contradiction", "red"), (" = always False (P ∧ ¬P).  ", ""), ("Modus Ponens:", "blue"), (" Given P and P→Q, conclude Q.  ", ""), ("De Morgan:", "teal"), (" ¬(P∧Q) ≡ ¬P∨¬Q.", "")],
        notes="Highlight row 2 (T -> F = F) as the single false row of Implication, plus Modus Ponens and De Morgan's Laws.",
        font_size=16.8,
    )

    # 12
    d.add_split(
        "Why Propositional Logic Is Not Enough", "PART B: LIMITATIONS OF PL",
        "Three Big Weaknesses of PL",
        [
            [("1. Cannot Represent Objects & Relations: ", "red"), ("PL sees 'Ram likes AI' as one atomic letter P — it cannot peek inside 'Ram' or 'AI'!", "")],
            [("2. No General Rules (No Variables!): ", "blue"), ("To say 'All 500 students study AI', PL needs ", ""), ("500 separate propositions P1..P500!", "red")],
            [("3. Weak Expressiveness: ", "amber"), ("Cannot represent 'Someone loves everyone' or 'Every node has a parent'.", "")],
        ],
        "How First-Order Logic (FOPL) Solves It",
        [
            [("Separates Objects & Predicates: ", "teal"), ("Likes(Ram, AI)", "teal"), (" exposes who likes what clearly!", "")],
            [("Uses Variables & Quantifiers: ", "green"), ("∀x Student(x) → Studies(x, AI)", "green"), (" replaces 500 lines with ONE rule!", "")],
            [("Supports Functions: ", "blue"), ("Father(Ram)", "blue"), (" returns an object directly inside formulas.", "")],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RGBColor(196, 20, 20), r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Bridge cleanly from PL to FOPL by showing why writing 500 separate rules for 500 students fails and why variables + quantifiers solve it.",
    )

    # 13
    d.add_diagram_slide(
        "First-Order Predicate Logic (FOPL) Anatomy", "PART B: PREDICATE LOGIC",
        svgs["ai_m3_pl_vs_fol"],
        [("FOPL Rule: ", "navy"), ("Combines ", ""), ("Quantifiers (∀, ∃)", "blue"), (", ", ""), ("Terms (Constants, Variables, Functions)", "teal"), (", ", ""), ("Predicates", "green"), (" (truth claims), and ", ""), ("Connectives", "amber"), (" to model rich real-world domains.", "")],
        notes="Point out the clean distinction between Terms (refer to objects, e.g., Exam(x)) and Predicates (evaluate to True/False, e.g., Passes(x, Exam(x))).",
    )

    # 14
    d.add_split(
        "Universal (∀) vs Existential (∃) Quantifiers", "PART B: PREDICATE LOGIC",
        "Classic Student Pitfall — Pair Wisely!",
        [
            [("Universal (∀x): ", "blue"), ("'All students are smart' → ", ""), ("∀x Student(x) → Smart(x)", "green"), ("  (PAIR ∀ with →!).", "")],
            [("WRONG Trap: ", "red"), ("∀x (Student(x) ∧ Smart(x))", "red"), (" claims EVERYTHING in the universe (rocks, cars!) is a student!", "")],
            [("Existential (∃x): ", "teal"), ("'Some student is smart' → ", ""), ("∃x Student(x) ∧ Smart(x)", "green"), ("  (PAIR ∃ with ∧!).", "")],
            [("WRONG Trap: ", "red"), ("∃x (Student(x) → Smart(x))", "red"), (" is trivially True if ANY rock exists (since Student(rock)=False!).", "")],
        ],
        "Quantifier Negation & Equivalence Laws",
        [
            [("Negate Universal: ", "violet"), ("¬∀x P(x)  ≡  ∃x ¬P(x)", "blue"), (" ('Not all birds fly' = 'Some bird doesn't fly').", "")],
            [("Negate Existential: ", "amber"), ("¬∃x P(x)  ≡  ∀x ¬P(x)", "teal"), (" ('No one failed' = 'Everyone did not fail').", "")],
            [("Quantifier Order Matters! ", "red"), ("∀x ∃y Loves(x, y)", "blue"), (" ('Everyone loves someone') != ", ""), ("∃y ∀x Loves(x, y)", "red"), (" ('One person loved by all!').", "")],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=RGBColor(180, 83, 9), r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Emphasize the golden exam rule: ALWAYS pair ∀ with → (implies) and ∃ with ∧ (and). Never swap them!",
    )

    # 15
    d.add_split(
        "Converting English to FOPL (Worked Examples)", "PART B: ENGLISH TO FOPL",
        "Classic Marcus the Pompeian Facts",
        [
            [("1. Marcus was a man: ", "blue"), ("Man(Marcus)", "navy")],
            [("2. Marcus was a Pompeian: ", "teal"), ("Pompeian(Marcus)", "navy")],
            [("3. All Pompeians were Romans: ", "green"), ("∀x Pompeian(x) → Roman(x)", "navy")],
            [("4. Caesar was a ruler: ", "amber"), ("Ruler(Caesar)", "navy")],
            [("5. All Romans were loyal or hated Caesar: ", "red"), ("∀x Roman(x) → LoyalTo(x, Caesar) ∨ Hate(x, Caesar)", "navy")],
        ],
        "Campus & Everyday English Sentences",
        [
            [("6. Everyone is loyal to someone: ", "blue"), ("∀x ∃y LoyalTo(x, y)", "navy")],
            [("7. People assassinate only rulers not loyal to: ", "red"), ("∀x ∀y Person(x) ∧ Ruler(y) ∧ Assassinate(x, y) → ¬LoyalTo(x, y)", "navy")],
            [("8. Marcus tried to assassinate Caesar: ", "teal"), ("Assassinate(Marcus, Caesar)", "navy")],
            [("9. Every CSE student knows Python or Java: ", "green"), ("∀x CSE(x) → Knows(x, Python) ∨ Knows(x, Java)", "navy")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL, size_pt=15.0,
        notes="Walk line by line through Rich & Knight's famous Marcus sentences so students are ready for Part C Resolution proof.",
    )

    # 16
    d.add_split(
        "Computable Functions & Predicates in FOPL", "PART B: PREDICATE LOGIC",
        "Why Static Facts Fail for Numbers",
        [
            [("Infinite Facts Problem: ", "red"), ("You CANNOT store infinitely many facts like ", ""), ("gt(2,1), gt(3,2), plus(1,1,2)...", "blue"), (" in a Knowledge Base!", "")],
            [("Solution — Computable Predicates: ", "green"), ("Attach a fast ", ""), ("built-in evaluation routine", "green"), (" directly to predicates like gt(x, y) or lt(x, y).", "")],
            [("Example: ", "amber"), ("alive(x, now) ∧ gt(now - born(x), 150) → dead(x)", "teal"), (" evaluates gt(...) mathematically!", "")],
        ],
        "Computable Functions vs Predicates",
        [
            [("Computable Function: ", "blue"), ("Takes constants & returns a ", ""), ("numeric/object value", "blue"), (" (e.g., minus(1990, 40) → 1950).", "")],
            [("Computable Predicate: ", "teal"), ("Evaluates arguments mathematically & returns ", ""), ("TRUE or FALSE", "teal"), (" (e.g., gt(2026 - 40, 150) → True!).", "")],
            [("Where Used: ", "violet"), ("Prolog 'is' / '<' operators, Pompeii volcano death proof (79 AD vs Now)!", "")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Explain how the Pompeii volcano death rule uses gt(now, 79) as a computable predicate rather than storing endless year comparisons.",
    )

    # =========================================================================
    # PART C: CLAUSAL FORM (CNF), UNIFICATION & RESOLUTION (Slides 17-23)
    # =========================================================================
    # 17
    d.add_split(
        "Resolution Principle & Proof by Contradiction", "PART C: RESOLUTION PRINCIPLE",
        "One Single Rule Rules All Logic!",
        [
            [("Core Idea (Robinson, 1965): ", "teal"), ("Resolution combines ", ""), ("two clauses containing complementary literals", "red"), (" (L and ¬L) and cancels them out!", "")],
            [("Propositional Rule: ", "blue"), ("From (A ∨ B) and (¬B ∨ C), infer ", ""), ("(A ∨ C)", "green"), (" directly — B and ¬B cancel!", "")],
            [("Why Sound & Complete: ", "navy"), ("One uniform algorithm proves ANY valid logical entailment automatically without guessing rules.", "")],
        ],
        "Proof by Refutation (Contradiction)",
        [
            [("Step 1: ", "blue"), ("Convert all KB axioms into ", ""), ("Clausal Form (CNF)", "blue"), (" — flat OR-clauses.", "")],
            [("Step 2: ", "red"), ("NEGATE the goal", "red"), (" (assume ¬Goal is true) and add ¬Goal to the KB clauses.", "")],
            [("Step 3: ", "green"), ("Repeatedly resolve pairs of clauses until you hit the ", ""), ("Empty Clause (□ / NIL)", "green"), (" — proving Goal MUST be true!", "")],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_RED_BG, r_bdr=RGBColor(196, 20, 20),
        notes="Explain clearly why we negate the goal: if KB + (not Goal) crashes into contradiction [], then KB genuinely entails Goal!",
        mark="PartC",
    )

    # 18
    d.add_diagram_slide(
        "9-Step Conversion to Clausal Form (CNF)", "PART C: CLAUSAL FORM (CNF)",
        svgs["ai_m3_cnf_flow"],
        [("Remember the Pipeline: ", "navy"), ("First eliminate arrows (", ""), ("→, ↔", "blue"), ("), push ", ""), ("¬ inward", "teal"), (", move quantifiers out, ", ""), ("Skolemize ∃", "red"), (", distribute ∨ over ∧, and split clauses so every clause is a simple disjunction.", "")],
        notes="Students should memorize the 9 steps in order, especially Step 5 (Skolemization: constants vs Skolem functions depending on preceding ∀ variables).",
    )

    # 19
    d.add_split(
        "Worked Example: FOPL → CNF & Skolemization", "PART C: CLAUSAL FORM (CNF)",
        "Converting Marcus Axioms Step-by-Step",
        [
            [("Original FOPL: ", "blue"), ("∀x [ Roman(x) → (LoyalTo(x,Caesar) ∨ Hate(x,Caesar)) ]", "")],
            [("Step 1 (Drop →): ", "teal"), ("∀x [ ¬Roman(x) ∨ LoyalTo(x,Caesar) ∨ Hate(x,Caesar) ]", "")],
            [("Steps 2–6 (Drop ∀): ", "green"), ("¬Roman(x) ∨ LoyalTo(x, Caesar) ∨ Hate(x, Caesar)", "green")],
            [("Rule #7 Distribution: ", "amber"), ("If P ∨ (Q ∧ R) occurs, rewrite as TWO clauses: ", ""), ("(P ∨ Q)", "navy"), (" and ", ""), ("(P ∨ R)", "navy"), (".", "")],
        ],
        "Mastering Step 5: Skolemization Rules",
        [
            [("Case A (No ∀ before ∃): ", "blue"), ("∃y President(y)  →  ", ""), ("President(S1)", "red"), (" (S1 = Skolem Constant!).", "")],
            [("Case B (∀x precedes ∃y): ", "teal"), ("∀x ∃y Mother(y, x)  →  ", ""), ("∀x Mother(m(x), x)", "green"), (" — because everyone has a DIFFERENT mother m(x)!", "")],
            [("Golden Warning: ", "red"), ("NEVER use a constant when ∀ precedes ∃; always make it a ", ""), ("function of ALL outer ∀ variables!", "red")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=RGBColor(180, 83, 9),
        notes="Use the Mother(m(x), x) example so students immediately see why Skolem functions depend on outer universal variables.",
    )

    # 20
    d.add_split(
        "Unification Algorithm & MGU Explained", "PART C: UNIFICATION",
        "Matching FOPL Literals via Substitutions",
        [
            [("Why Unification? ", "teal"), ("In FOPL, ", ""), ("Hate(x, Caesar)", "blue"), (" and ", ""), ("¬Hate(Marcus, Caesar)", "red"), (" look different unless we substitute ", ""), ("x = Marcus", "green"), ("!", "")],
            [("Most General Unifier (MGU): ", "navy"), ("The minimal variable substitution θ that makes two expressions identical without over-committing constants.", "")],
            [("Step-by-Step Traces:", "amber")],
            [("• Unify(Knows(John, x), Knows(John, Jane)) → ", ""), ("{ x / Jane }", "green")],
            [("• Unify(Knows(John, x), Knows(y, Bill)) → ", ""), ("{ y / John, x / Bill }", "green")],
        ],
        "Fail Conditions & Occurs Check Safety",
        [
            [("1. Predicate Name Mismatch: ", "red"), ("Knows(...) vs Hates(...) → FAIL.", "")],
            [("2. Arity Mismatch: ", "red"), ("P(x) vs P(x, y) → FAIL.", "")],
            [("3. Distinct Constants: ", "red"), ("Marcus vs Caesar → FAIL.", "")],
            [("4. Occurs Check: ", "amber"), ("Unify(x, f(x)) MUST ", ""), ("FAIL!", "red"), (" Otherwise x = f(f(f(...))) loops infinitely!", "")],
            [("Standardizing Apart: ", "teal"), ("Always rename x in Clause 1 vs x1 in Clause 2 before unifying.", "")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL, size_pt=15.5,
        notes="Highlight the Occurs Check rule (x cannot unify with f(x)) and remind students to standardize variable names apart across clauses.",
    )

    # 21
    d.add_split(
        "Propositional Resolution (Worked Example)", "PART C: RESOLUTION PROOF",
        "Problem Statement & CNF Conversion",
        [
            [("Given Axioms:", "navy")],
            [("• A1: ", "blue"), ("P  ('It is humid today')  →  Clause C1: ", ""), ("{ P }", "navy")],
            [("• A2: ", "teal"), ("(P ∧ Q) → R  ('Humid & Hot → Rain')", "")],
            [("• A3: ", "violet"), ("S → Q  ('Summer → Hot')   |   A4: ", ""), ("S  ('It is Summer')", "amber")],
            [("Goal to Prove: ", "red"), ("R ('It rains'). Convert & negate goal:", "")],
            [("C1={P},  C2={¬P, ¬Q, R},  C3={¬S, Q},  C4={S},  ", "blue"), ("C5={¬R}", "red")],
        ],
        "Step-by-Step Resolution Refutation",
        [
            [("Step 1 (C3 + C4): ", "teal"), ("Resolve {¬S, Q} & {S}  →  ", ""), ("C6 = { Q }", "navy")],
            [("Step 2 (C1 + C2): ", "blue"), ("Resolve {P} & {¬P, ¬Q, R}  →  ", ""), ("C7 = { ¬Q, R }", "navy")],
            [("Step 3 (C6 + C7): ", "amber"), ("Resolve {Q} & {¬Q, R}  →  ", ""), ("C8 = { R }", "navy")],
            [("Step 4 (C8 + C5): ", "green"), ("Resolve {R} & {¬R}  →  ", ""), ("□ (EMPTY CLAUSE!)", "red")],
            [("Conclusion: ", "green"), ("Contradiction reached → Goal R is PROVED!", "green")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE, size_pt=15.0,
        notes="Walk step-by-step through every cancellation: S/-S, P/-P, Q/-Q, and finally R/-R -> Empty Clause [].",
    )

    # 22
    d.add_diagram_slide(
        "FOPL Resolution: Marcus Proof Tree", "PART C: RESOLUTION PROOF",
        svgs["ai_m3_resolution_tree"],
        [("Marcus Proof Walkthrough: ", "navy"), ("Start from ", ""), ("Negated Goal ¬Hate(Marcus, Caesar)", "red"), (", unify x = Marcus with Axiom C5, cancel ", ""), ("Ruler(Caesar)", "blue"), (" & ", ""), ("Roman(Marcus) / LoyalTo", "teal"), (", hitting ", ""), ("Empty Clause □", "green"), ("!", "")],
        notes="Trace how MGU {x / Marcus} transforms the universal Roman rule C5 into the ground instance needed to derive contradiction [].",
    )

    # 23
    d.add_code(
        "Live Python: FOPL Unifier & PL Resolution", "PART C: LIVE PYTHON DEMO",
        "unify_and_resolve.py  —  Interactive MGU + CNF Solver",
        [
            "def unify(x, y, sub=None):",
            '    """Return Most General Unifier dict, or FAIL if incompatible."""',
            "    sub = {} if sub is None else sub",
            "    if x == y:",
            "        return sub                           # Identical constants/vars",
            "    if isinstance(x, str) and x.islower():",
            "        return {**sub, x: y}                 # Bind lowercase variable x",
            "    if isinstance(y, tuple) and isinstance(x, tuple):",
            "        if x[0] != y[0] or len(x) != len(y):",
            "            return 'FAIL'                    # Mismatch functor or arity",
            "        for a, b in zip(x[1:], y[1:]):",
            "            sub = unify(a, b, sub)",
            "            if sub == 'FAIL': return 'FAIL'",
            "        return sub",
            "    return 'FAIL'",
            "",
            "# Interactive user input for FOPL unification & CNF refutation",
            'pred = input("Predicate name (e.g. knows): ").strip() or "knows"',
            'val  = input("Constant for x (e.g. Marcus): ").strip() or "Marcus"',
            'print("MGU Theta :", unify((pred, "x", "Caesar"), (pred, val, "Caesar")))',
        ],
        "Algorithm Explanation",
        [
            [("Interactive Inputs: ", "red"), ("Student enters custom predicate + constant at runtime via ", ""), ("input()", "blue"), (".", "")],
            [("Structural Safety: ", "teal"), ("Checks functor name ", ""), ("x[0] == y[0]", "teal"), (" AND matching ", ""), ("arity len(x) == len(y)", "blue"), (" before binding!", "")],
            [("Clean Formatting: ", "green"), ("Proper indented blocks & docstring make tracing MGU effortless.", "")],
        ],
        "Predicate name (e.g. knows): knows\nConstant for x (e.g. Marcus): Marcus\nMGU Theta : {'x': 'Marcus'}",
        code_pt=12.0,
        notes="Ask students to test arity mismatch live (e.g. loves/2 vs loves/3) to watch unify() return FAIL.",
    )

    # =========================================================================
    # PART D: SEMANTIC NETWORKS & FRAME-BASED KNOWLEDGE (Slides 24-29)
    # =========================================================================
    # 24
    d.add_diagram_slide(
        "Semantic Networks: Graphs & Inheritance", "PART D: SEMANTIC NETWORKS",
        svgs["ai_m3_semantic_net"],
        [("Semantic Network (Quillian, 1968): ", "navy"), ("Represents concepts as ", ""), ("Nodes", "blue"), (" and relationships (", ""), ("IS-A, INSTANCE, HAS", "teal"), (") as directed labeled edges. Child nodes automatically inherit parent traits!", "")],
        notes="Point to Tweety inheriting 'Cells' up through Bird -> Animal automatically without duplicating links.",
        mark="PartD",
    )

    # 25
    d.add_split(
        "Inheritance, Overrides & Diamond Conflict", "PART D: SEMANTIC NETWORKS",
        "Property Lookup & Default Override",
        [
            [("Property Inheritance Algorithm: ", "teal"), ("To answer 'Does Tweety breathe?', check Tweety -> follow IS-A to Bird -> Animal -> ", ""), ("Breathes = YES!", "green")],
            [("Exception Handling: ", "red"), ("If ", ""), ("Penguin IS-A Bird", "blue"), (" but Penguin stores ", ""), ("CanFly = NO", "red"), (", local property overrides Bird's default!", "")],
            [("Why So Fast? ", "amber"), ("Lookup walks only relevant graph edges instead of scanning 10,000 logic clauses!", "")],
        ],
        "Multiple Inheritance (Nixon Diamond)",
        [
            [("When a Node Has 2 Parents: ", "violet"), ("Example: Bat IS-A Mammal (Wings=NO) AND Bat IS-A Flyer (Wings=YES).", "")],
            [("Classic Nixon Diamond: ", "red"), ("Quaker → Pacifist=YES  |  Republican → Pacifist=NO. Which inherits for Nixon?", "")],
            [("Resolution Fixes: ", "green"), ("Use ", ""), ("Shortest-Path Inferential Distance", "green"), (" (more specific subclass wins) or explicit priority rules.", "")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_RED_BG, r_bdr=RGBColor(196, 20, 20),
        notes="Explain the Nixon Diamond cleanly as the classic challenge of multiple inheritance in semantic nets and OOP languages.",
    )

    # 26
    d.add_split(
        "Partitioned Semantic Networks (Hendrix)", "PART D: SEMANTIC NETWORKS",
        "Limitation of Plain Semantic Nets",
        [
            [("The Quantifier Gap: ", "red"), ("Plain semantic nets express ", ""), ("fixed instances", "blue"), (" ('Spot bit John') cleanly, yet CANNOT distinguish:", "")],
            [("• 'Some dog bit some mailman'", "teal"), (" (∃d ∃m)", "navy")],
            [("• 'Every dog bit a mailman'", "amber"), (" (∀d ∃m)", "navy")],
            [("Without partitioning, nodes blur specific vs universal entities!", "")],
        ],
        "How Partitioned Spaces Solve It",
        [
            [("Space GS (Scope Boundary): ", "teal"), ("Draw a dashed box (Partition) around sub-graph nodes ", ""), ("d ──Bites──▶ m", "blue"), (".", "")],
            [("Connect to Quantifier Node: ", "green"), ("Link Space GS to class ", ""), ("∀ Dog", "green"), (" using a FORM / EXIST link!", "")],
            [("Benefit: ", "violet"), ("Allows nested logical scopes (∀ inside ∃, negation spaces) while staying fully visual!", "")],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=RGBColor(180, 83, 9), r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Partitioned Semantic Networks (Hendrix, 1979) are frequently asked in 8th-sem university exams as the bridge between graphs and FOPL quantifiers.",
    )

    # 27
    d.add_diagram_slide(
        "Frame-Based Knowledge (Marvin Minsky, 1975)", "PART D: FRAME SYSTEMS",
        svgs["ai_m3_frame_struct"],
        [("Frame Definition: ", "navy"), ("A Frame is a record-like data structure (similar to a ", ""), ("Class / Object", "blue"), (") grouping named ", ""), ("Slots (Attributes)", "teal"), (", ", ""), ("Fillers (Values)", "green"), (", ", ""), ("Defaults", "amber"), (", and active ", ""), ("Demons", "red"), (" for stereotyped situations.", "")],
        notes="Connect Frames directly to OOP classes in Python/Java — students understand Slots as attributes and Demons as property getters/setters.",
    )

    # 28
    d.add_quad_slide(
        "Frame Facets & Procedural Demons", "PART D: FRAME SYSTEMS",
        [
            ("1. VALUE & DEFAULT Facets", [
                [("VALUE: ", "blue"), ("Stores a known fixed filler (e.g., Semester: 8).", "")],
                [("DEFAULT: ", "green"), ("Assumed value if empty (e.g., College: 'PPSU SOE'), cleanly overridden if needed!", "")],
            ]),
            ("2. IF-NEEDED Demon", [
                [("Triggered automatically when a ", ""), ("slot is READ while empty!", "teal"), ("", "")],
                [("Example: Slot ", "navy"), ("CGPA", "blue"), (" runs compute_cgpa(marks) dynamically instead of storing stale values.", "")],
            ]),
            ("3. IF-ADDED Demon", [
                [("Triggered when a ", ""), ("new value is WRITTEN", "green"), (" into a slot!", "")],
                [("Example: Adding a new Subject triggers ", "navy"), ("update_total_credits()", "amber"), (" & checks prerequisites.", "")],
            ]),
            ("4. IF-REMOVED & RANGE Facet", [
                [("IF-REMOVED: ", "red"), ("Cleanup code triggered on delete (e.g., free lab seat).", "")],
                [("RANGE: ", "violet"), ("Validates domain bounds (Marks MUST be 0..100).", "")],
            ]),
        ],
        notes="Walk students through all four active facets/demons using a PPSU student record example.",
    )

    # 29
    d.add_table_slide(
        "Semantic Networks vs Frame Systems vs FOPL", "PART D: KR COMPARISON",
        [
            ["Dimension", "Semantic Network", "Frame System", "Predicate Logic (FOPL)"],
            ["Basic Unit", "Labeled Nodes & Edges", "Class / Instance Frame + Slots", "Predicates, Terms & Quantifiers"],
            ["Hierarchy", "IS-A / INSTANCE links", "Superclass Slots + Overrides", "Explicit ∀x A(x) → B(x) rules"],
            ["Procedural Code", "Very weak (needs external code)", "Built-in IF-NEEDED / IF-ADDED", "Weak (unless Prolog extensions)"],
            ["Quantifiers (∀/∃)", "Needs Partitioned Nets", "Limited inside class slots", "Native & Exact (Sound/Complete)"],
            ["Best Real Use", "Knowledge Graphs (Google)", "Config, UI, Medical/NLP Schemas", "Theorem Proving & Formal Rules"],
        ],
        [1.9, 3.2, 3.6, 3.53],
        [("Summary Tip: ", "navy"), ("Semantic Nets excel at ", ""), ("visual links", "blue"), (", Frames excel at ", ""), ("structured object defaults & demons", "teal"), (", and FOPL excels at ", ""), ("mathematical proof!", "green")],
        notes="Use this comparison table as the definitive summary before transitioning to Inference Control in Part E.",
        font_size=13.5,
    )

    # =========================================================================
    # PART E: PROCEDURAL vs DECLARATIVE & FORWARD vs BACKWARD (Slides 30-36)
    # =========================================================================
    # 30
    d.add_story_hero_slide(
        "Story Warm-Up: Recipe vs Ingredient Table", "PART E: KNOWLEDGE & REASONING",
        "Real-Life Example: Cookbook Steps vs Nutrition Fact Sheet",
        [
            ("Compare two ways to share knowledge about Pizza: ", ""),
            ("(1) A Nutrition Card says 'Cheese contains calcium; Tomato is a fruit' (WHAT is true = Declarative). ", "blue"),
            ("(2) A Chef Recipe says 'Step 1: Knead dough. Step 2: Bake at 220C' (HOW to do it = Procedural). ", "amber"),
            ("Similarly, AI picks ", ""),
            ("Data-Driven (Forward)", "teal"),
            (" when starting from ingredients, or ", ""),
            ("Goal-Driven (Backward)", "green"),
            (" when testing if Pizza can be made!", ""),
        ],
        [
            ("Declarative (WHAT)", [[("Pure facts/rules without step order", "blue")], [("Flexible — reuse in many ways!", "green")]]),
            ("Procedural (HOW)", [[("Fixed instruction sequence", "amber")], [("Blazing fast for known tasks!", "teal")]]),
            ("Search Direction", [[("Ingredients → Dish = Forward", "blue")], [("Dish → Need Dough? = Backward", "red")]]),
        ],
        notes="The kitchen analogy makes Procedural vs Declarative AND Forward vs Backward intuitive in under 60 seconds.",
        mark="PartE",
    )

    # 31
    d.add_split(
        "Procedural vs Declarative Knowledge", "PART E: PROCEDURAL VS DECLARATIVE",
        "Declarative Knowledge (Facts & Logic)",
        [
            [("Core Idea: ", "blue"), ("Describes ", ""), ("WHAT is true", "blue"), (" independent of how the system will use it.", "")],
            [("Modularity: ", "green"), ("Add/delete a single rule easily without breaking surrounding code!", "")],
            [("Transparency: ", "teal"), ("Easy to explain answers ('Triggered Rule 4 + Fact 2') and inspect.", "")],
            [("Downside: ", "red"), ("Slower at runtime because the inference engine must search rules.", "")],
            [("Examples: ", "amber"), ("FOPL formulas, Semantic Nets, SQL tables, Prolog facts.", "")],
        ],
        "Procedural Knowledge (Actions & Control)",
        [
            [("Core Idea: ", "amber"), ("Encodes ", ""), ("HOW to execute steps", "amber"), (" — control flow lives inside knowledge itself.", "")],
            [("Speed: ", "green"), ("Very FAST runtime execution with minimal search overhead!", "")],
            [("Heuristics Built-In: ", "teal"), ("Can specify exact branch order ('Check safety sensor first!').", "")],
            [("Downside: ", "red"), ("Hard to debug, explain, or adapt to slightly different tasks.", "")],
            [("Examples: ", "blue"), ("Python functions, Frame demons, heuristic C++ routines.", "")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=RGBColor(180, 83, 9),
        notes="Contrast modularity & explainability (Declarative) against speed & control (Procedural). Good AI systems combine both!",
    )

    # 32
    d.add_diagram_slide(
        "Forward vs Backward Reasoning Flowchart", "PART E: FORWARD & BACKWARD",
        svgs["ai_m3_fwd_bwd"],
        [("Direction Rule: ", "navy"), ("Forward Reasoning ", ""), ("pushes FROM Known Facts TO New Conclusions", "blue"), ("; Backward Reasoning ", ""), ("pulls FROM Goal Hypothesis BACK TO Supporting Facts", "teal"), (".", "")],
        notes="Compare the two flows visually: blue box flows top-to-bottom from Fever/Cough -> Flu; teal box starts at Flu? and asks whether Fever and Cough exist.",
    )

    # 33
    d.add_split(
        "Forward Reasoning (Data-Driven) Deep Dive", "PART E: FORWARD REASONING",
        "How Forward Chaining Works (Match-Act)",
        [
            [("Step 1 (Match): ", "blue"), ("Scan all IF-THEN rules whose LHS conditions match Working Memory facts.", "")],
            [("Step 2 (Conflict Resolution): ", "amber"), ("If multiple rules match, pick ONE (by priority, specificity, or recency).", "")],
            [("Step 3 (Act): ", "green"), ("Fire the rule, add its RHS conclusion to Working Memory, and repeat until Goal appears or no rules fire!", "")],
        ],
        "Worked Trace: Smart Home & Diagnosis",
        [
            [("Rules: ", "navy"), ("R1: Temp>38 ∧ Cough → Flu  |  R2: Flu → Rest  |  R3: Allergy → Rash.", "")],
            [("Initial Facts: ", "teal"), ("{ Temp=39, Cough=True }", "teal")],
            [("Cycle 1: ", "blue"), ("R1 matches → infer ", ""), ("Flu", "green"), (". Facts = {Temp=39, Cough, Flu}.", "")],
            [("Cycle 2: ", "blue"), ("R2 matches → infer ", ""), ("Rest", "green"), (". Final: Flu + Rest!", "red")],
            [("Ideal For: ", "violet"), ("Monitoring sensors, alerting, planning from current events.", "")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Explain Conflict Resolution clearly: Specificity (more conditions wins) or Priority prevents rule loops.",
    )

    # 34
    d.add_split(
        "Backward Reasoning (Goal-Driven) Deep Dive", "PART E: BACKWARD REASONING",
        "How Backward Chaining Works (Subgoals)",
        [
            [("Step 1 (Start at Goal): ", "red"), ("Check if Goal is ALREADY a known fact in Working Memory.", "")],
            [("Step 2 (Find Supporting Rules): ", "teal"), ("Collect rules whose RHS conclusion equals Goal.", "")],
            [("Step 3 (Recurse Subgoals): ", "blue"), ("Prove ALL LHS conditions recursively (AND-OR depth-first search). Backtrack if any branch fails!", "")],
        ],
        "Worked Trace: Prove Goal 'Rest?'",
        [
            [("Goal = 'Rest?': ", "red"), ("Not in Facts directly. R2 (Flu → Rest) concludes Rest!", "")],
            [("New Subgoal = 'Flu?': ", "amber"), ("R1 (Temp>38 ∧ Cough → Flu) concludes Flu!", "")],
            [("Check Leaves: ", "green"), ("Temp>38 in Facts [OK]! Cough in Facts [OK]!", "green")],
            [("Result: ", "green"), ("Goal 'Rest' is TRUE! Notice R3 (Allergy) was NEVER even touched!", "teal")],
            [("Ideal For: ", "violet"), ("Prolog engine, medical Q&A, theorem proving!", "")],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Highlight why Backward Chaining shines in diagnosis: instead of asking 100 random patient tests, it asks ONLY questions relevant to the hypothesis.",
    )

    # 35
    d.add_split(
        "Choosing Forward vs Backward Reasoning", "PART E: STRATEGY SELECTION",
        "Four Engineering Decision Rules",
        [
            [("1. Fewer Goals vs Many Facts → ", "teal"), ("Pick BACKWARD!", "teal"), (" (Medical diagnosis: 50 diseases, 1,000 symptoms).", "")],
            [("2. Fewer Initial Facts vs Open Outcomes → ", "blue"), ("Pick FORWARD!", "blue"), (" (Sensor telemetry monitoring).", "")],
            [("3. Narrow Branching Factor Rule: ", "red"), ("Search in the direction with the ", ""), ("SMALLER fan-out", "red"), (" to avoid state explosion!", "")],
            [("4. Question-Answering Cost: ", "amber"), ("Backward chaining justifies questions naturally to users!", "")],
        ],
        "Bidirectional Reasoning (Meet in Middle)",
        [
            [("Combined Approach: ", "green"), ("Run Forward from initial facts AND Backward from goal simultaneously until paths intersect!", "")],
            [("Classic Success: ", "violet"), ("Speech understanding (HEARSAY-II) merges acoustic signals forward with grammar words backward.", "")],
            [("Speedup: ", "green"), ("Cuts O(b^d) search roughly down to ", ""), ("O(2 × b^(d/2))!", "red")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Teach the Branching Factor Principle clearly: always search from the smaller side toward the larger side.",
    )

    # 36
    d.add_code(
        "Live Python: Forward & Backward Chaining", "PART E: LIVE PYTHON DEMO",
        "inference_chaining.py  —  Interactive Medical Rule Engine",
        [
            "rules = [({'fever','cough'}, 'flu'), ({'flu'}, 'rest_needed'),",
            "         ({'fever','rash'}, 'allergy')]   # Medical Rule Base",
            "def forward_chain(facts):",
            "    inferred, added = set(facts), True",
            "    while added:",
            "        added = False",
            "        for conds, concl in rules:",
            "            if conds.issubset(inferred) and concl not in inferred:",
            "                inferred.add(concl); added = True",
            "    return sorted(inferred)",
            "",
            "def backward_chain(goal, facts):",
            "    if goal in facts: return True          # Base fact holds!",
            "    return any(all(backward_chain(c, facts) for c in conds)",
            "               for conds, concl in rules if concl == goal)",
            "",
            "# Interactive symptoms & target goal prompt",
            'raw = input("Symptoms (e.g. fever, cough): ").lower().split(",")',
            "user_facts = {s.strip() for s in raw if s.strip()}",
            'goal = input("Goal to prove (e.g. rest_needed): ").strip().lower()',
            'print(f"KB={forward_chain(user_facts)} | Goal({goal})={backward_chain(goal, user_facts)}")',
        ],
        "Interactive Trace Walkthrough",
        [
            [("User Symptoms Input: ", "red"), ("Comma-separated clues convert cleanly into a trimmed Python ", ""), ("set", "blue"), (".", "")],
            [("Forward Loop: ", "teal"), ("Fixpoint pass deduces 'flu' → 'rest_needed' iteratively.", "")],
            [("Backward Goal Query: ", "green"), ("Checks user's custom goal cleanly against matching rule RHS!", "")],
        ],
        "Symptoms: fever, cough  |  Goal: rest_needed\nDerived KB: ['cough', 'fever', 'flu', 'rest_needed']\nBackward Goal (rest_needed): True",
        code_pt=12.0,
        notes="Walk students through running interactive symptoms like `fever, rash` -> `allergy` vs `fever, cough` -> `rest_needed`.",
    )

    # =========================================================================
    # PART F: NON-MONOTONIC REASONING, TMS & CAPSTONE (Slides 37-45)
    # =========================================================================
    # 37
    d.add_story_hero_slide(
        "Story Warm-Up: The Tweety Penguin Surprise", "PART F: SYMBOLIC UNCERTAINTY",
        "Symbolic Reasoning Under Uncertainty: Fixing Defeasible Beliefs",
        [
            ("Your roommate texts: ", ""),
            ("'We adopted a bird named Tweety!' Immediately you picture Tweety flying around ('Birds fly!'). ", "blue"),
            ("Ten minutes later, a second text arrives: ", ""),
            ("'Wait — Tweety is a Penguin!' ", "red"),
            ("Humans effortlessly ", ""),
            ("retract the assumption 'Tweety flies'", "teal"),
            (" without throwing away everything else they know. Classical FOPL CANNOT do that — welcome to Non-Monotonic Reasoning!", "green"),
        ],
        [
            ("Classical (Monotonic)", [[("Adding facts ONLY adds theorems", "blue")], [("Throws Contradiction crash on exception!", "red")]]),
            ("Human / NMR Logic", [[("Holds reasonable default beliefs", "teal")], [("Retracts invalidated beliefs cleanly!", "green")]]),
            ("Key Real Need", [[("Incomplete info & changing environments", "amber")], [("Autonomous robots, law & medical bots", "violet")]]),
        ],
        notes="Every 8th-semester student remembers Tweety the Penguin! Use it to motivate Monotonic vs Non-Monotonic Logic clearly.",
        mark="PartF",
    )

    # 38
    d.add_split(
        "Symbolic Uncertainty: Monotonic vs Non-Monotonic", "PART F: NON-MONOTONIC REASONING",
        "Classical Monotonic Logic",
        [
            [("Mathematical Property: ", "blue"), ("If KB1 ⊆ KB2, then ", ""), ("Conclusions(KB1) ⊆ Conclusions(KB2)", "blue"), (" — old truths NEVER vanish!", "")],
            [("Assumptions: ", "navy"), ("Assumes ", ""), ("complete, unchanging, contradiction-free", "teal"), (" axioms.", "")],
            [("Failure in Real Life: ", "red"), ("If Birds→Fly and Tweety=Bird AND Tweety=Penguin (¬Fly), KB explodes into FALSE (anything provable!).", "")],
        ],
        "Non-Monotonic Reasoning (NMR)",
        [
            [("Defeasible Property: ", "green"), ("Adding new facts CAN ", ""), ("REDUCE (invalidate)", "red"), (" previous conclusions!", "")],
            [("Tentative Beliefs: ", "teal"), ("Facts deduced via defaults stay valid ONLY unless a more specific exception arrives.", "")],
            [("Three Challenges Solved: ", "amber"), ("Incomplete information, evolving worlds (robot moves!), and default assumptions.", "")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Contrast the formal subset law KB1 <= KB2 cleanly — examiners love seeing that exact notation.",
    )

    # 39
    d.add_split(
        "Default Logic (Reiter) & Closed-World (CWA)", "PART F: LOGICS FOR NMR",
        "Reiter's Default Logic Rules",
        [
            [("Inference Rule Syntax: ", "red"), ("  ( A  :  M B )  /  C  ", "red")],
            [("Meaning: ", "blue"), ("If Prerequisite ", ""), ("A is proved", "blue"), (", and Justification ", ""), ("B is CONSISTENT", "teal"), (" (not contradicted), then conclude ", ""), ("C", "green"), ("!", "")],
            [("Tweety Example: ", "amber"), ("( Bird(x) : M Flies(x) ) / Flies(x)", "navy")],
            [("Once ¬Flies(Tweety) arrives from Penguin, M Flies fails Consistency → concludes ¬Flies safely!", "")],
        ],
        "Closed-World Assumption (CWA)",
        [
            [("Core Principle: ", "teal"), ("If a ground fact P is ", ""), ("NOT stored in the KB", "red"), (", assume ", ""), ("¬P is TRUE!", "red")],
            [("Real-Life Airline Example: ", "blue"), ("Look at an airport flight board: if 'Surat → Tokyo' is NOT listed, you conclude NO direct flight exists!", "")],
            [("Where Used: ", "green"), ("SQL Databases & Prolog ", ""), ("Negation as Failure (not/1 / \\+)", "green"), ("!", "")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_AMBER_BG, r_bdr=RGBColor(180, 83, 9),
        notes="Highlight the three parts of Reiter's Default Rule (Prerequisite A : Justification B / Consequent C) and CWA in airline timetables/SQL.",
    )

    # 40
    d.add_diagram_slide(
        "Circumscription & Truth Maintenance Systems", "PART F: LOGICS FOR NMR",
        svgs["ai_m3_nmr_tms"],
        [("Two Pillars: ", "navy"), ("Circumscription (McCarthy) minimizes ", ""), ("Abnormal(x)", "red"), (" predicates so only known penguins are exceptions; ", ""), ("TMS", "teal"), (" maintains an active ", ""), ("IN / OUT dependency graph", "blue"), (" to retract downstream beliefs automatically!", "")],
        notes="Trace how Bird(Tweety) sits on the IN-list and Penguin(Tweety) sits on the OUT-list of Flies(Tweety) in a JTMS node.",
    )

    # 41
    d.add_split(
        "JTMS vs ATMS & Dependency Backtracking", "PART F: TRUTH MAINTENANCE (TMS)",
        "JTMS (Justification-Based TMS)",
        [
            [("Tracks ONE Consistent Worldview: ", "blue"), ("Each belief node carries ", ""), ("IN-list (supporting beliefs)", "green"), (" & ", ""), ("OUT-list (defeaters)", "red"), (".", "")],
            [("Instant Belief Flip: ", "teal"), ("When Penguin becomes IN, Flies automatically flips to ", ""), ("OUT", "red"), (" + any dependent conclusions!", "")],
            [("Dependency-Directed Backtracking: ", "amber"), ("Jumps straight to the guilty assumption instead of chronological retry!", "")],
        ],
        "ATMS (Assumption-Based TMS)",
        [
            [("Tracks MULTIPLE Contexts Together: ", "violet"), ("Labels each fact with the ", ""), ("minimal assumption sets", "blue"), (" under which it holds.", "")],
            [("Zero Backtracking Needed: ", "green"), ("Switch hypotheses instantly by inspecting consistent environment labels!", "")],
            [("Best For: ", "navy"), ("Hardware circuit fault diagnosis & qualitative physics simulation.", "")],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Distinguish JTMS (single current context with IN/OUT lists) from ATMS (tracks multiple assumption sets simultaneously).",
    )

    # 42
    d.add_quad_slide(
        "Real-World Applications of Knowledge Representation", "CAPSTONE: INDUSTRY USE CASES",
        [
            ("1. Google Knowledge Graph (RDF/OWL)", [
                [("Billions of Semantic Net ", ""), ("Entity–Relation–Entity triples", "blue"), (" power instant Knowledge Panels.", "")],
                [("Answers complex queries directly without just keyword matching!", "green")],
            ]),
            ("2. Clinical Decision Systems (MYCIN/CDSS)", [
                [("Backward-chaining production rules + certainty checks guide ", ""), ("antibiotic & diagnostic support", "teal"), (".", "")],
                [("Provides full explainable reasoning trace to doctors!", "")],
            ]),
            ("3. Formal Verification & Z3 / Prolog", [
                [("SAT / SMT & Resolution provers verify ", ""), ("microchip circuits, cloud IAM policies, and smart contracts", "violet"), (".", "")],
                [("Mathematically proves zero security policy violations!", "red")],
            ]),
            ("4. Autonomous Vehicles & Robotics", [
                [("Frame-based object schemas + ", ""), ("Non-Monotonic beliefs", "amber"), (" track occluded pedestrians & traffic rules.", "")],
                [("Retracts safe-path assumptions instantly when obstacles appear!", "")],
            ]),
        ],
        notes="Connect classical AI KR directly to modern industry engineering: Google Knowledge Graph, Z3 formal verification, and self-driving compliance.",
    )

    # 43
    d.add_table_slide(
        "Module 3 Summary & Quick Formula Sheet", "MODULE 3 SUMMARY",
        [
            ["Topic", "Key Syntax / Formula / Algorithm", "Core Engineering Takeaway"],
            ["FOPL Quantifiers", "∀x (A(x) → B(x))  |  ∃x (A(x) ∧ B(x))", "Pair ∀ with → and ∃ with ∧; ¬∀ ≡ ∃¬"],
            ["Implication & CNF", "A → B ≡ ¬A ∨ B  |  9-Step Pipeline", "Skolemize ∃ with constant c or fn f(x)"],
            ["Resolution Refutation", "(A ∨ B), (¬B ∨ C) ⊢ (A ∨ C)  |  MGU θ", "Negate Goal & derive Empty Clause □"],
            ["Semantic Net & Frame", "Nodes + IS-A edges  |  Slots + Demons", "Fast default inheritance & IF-NEEDED code"],
            ["Inference Direction", "Forward (Data→Goal) vs Backward (Goal→Data)", "Search from side with smaller branching factor"],
            ["Non-Monotonic / TMS", "Default (A : M B)/C  |  JTMS IN/OUT lists", "Retracts invalid assumptions cleanly via CWA/TMS"],
        ],
        [2.3, 4.9, 5.03],
        [("Exam Revision Tip: ", "red"), ("Practice converting ", ""), ("5 English sentences → FOPL → CNF → Resolution Tree", "teal"), (" and know how to trace ", ""), ("Marcus & Tweety", "blue"), ("!", "")],
        notes="Give students 60 seconds to photograph or bookmark this master cheat sheet for Module 3 (20% of theory marks).",
        font_size=13.5,
    )

    # 44
    d.add_split(
        "Exam & Viva Practice Questions (8th Sem)", "MODULE 3 PRACTICE",
        "Test Yourself (CO2 — Understand & Apply)",
        [
            [("Q1: ", "red"), ("State the 4 desirable properties of a KR system with one limitation of Propositional Logic.", "")],
            [("Q2: ", "blue"), ("Skolemize: ∀x ∃y ∀z P(x, y, z) → Q(x, y). What depends on what?", "")],
            [("Q3: ", "teal"), ("Compute MGU of Knows(John, x) and Knows(y, Mother(y)). Why check Occurs Check?", "")],
            [("Q4: ", "amber"), ("Compare Forward vs Backward Reasoning and explain Reiter Default Logic with Tweety.", "")],
        ],
        "Quick Answer Keys for Revision",
        [
            [("A1: ", "green"), ("Rep Adequacy, Inf Adequacy, Inf Efficiency, Acq Efficiency. PL lacks variables & object quantification.", "")],
            [("A2: ", "blue"), ("Replace ∃y with Skolem fn f(x) (depends ONLY on preceding ∀x, NOT ∀z!): ∀x ∀z P(x,f(x),z)→Q(x,f(x)).", "")],
            [("A3: ", "teal"), ("MGU = { y / John, x / Mother(John) }. Occurs check stops infinite terms like x = f(x).", "")],
            [("A4: ", "violet"), ("Forward = data-driven (sensors); Backward = goal-driven (diagnosis). Default (Bird(x): M Flies(x))/Flies(x) drops Flies on Penguin!", "")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE, size_pt=14.8,
        notes="Ask students Q2 (Skolemization order!) orally in class — almost everyone gets whether f depends on z wrong until they trace left-to-right.",
    )

    # 45
    d.add_thank_you(
        "MODULE 3 COMPLETE",
        "Next Module: Introduction to Prolog Programming (Module 4)",
        notes="Thank students for engaging with Knowledge Representation! Mention Module 4 brings FOPL directly to life in Prolog.",
    )

    try:
        d.save()
        print("Built Cardless Transparent 3D AI MOD-03 PPTX ->", OUT_PPTX)
    except PermissionError:
        staged = os.path.join(TEMP_DIR, os.path.basename(OUT_PPTX))
        d.out_pptx = staged
        d.save()
        print("Target PPTX is locked (open in PowerPoint); staged cleanly at ->", staged)


def build_notes_pdf(svgs: dict[str, str]):
    os.makedirs(os.path.dirname(OUT_NOTES_PDF), exist_ok=True)
    soelogo = _uri(os.path.join(ROOT, "soelogo.png"))
    wm_uri = _uri(os.path.join(ROOT, "watermark.png"))

    sections = [
        {
            "badge": "Part A", "title": "Representations, Mappings & Approaches",
            "bullets": [
                '<span class="kw">Knowledge Representation (KR)</span> encodes real-world facts, objects, and rules into internal symbolic structures that an AI <span class="kb">Inference Engine</span> can manipulate.',
                '<span class="kb">Forward Mapping</span> translates external real-world facts into internal symbols; <span class="kg">Backward Mapping</span> decodes derived symbols back into human facts.',
                '<span class="kw">Four Approaches:</span> Simple Relational (tables), Inheritable (IS-A hierarchies), Inferential (FOPL logic), and Procedural (executable code).',
                '<span class="kb">Four Desirable Properties:</span> Representational Adequacy, Inferential Adequacy, Inferential Efficiency, and Acquisitional Efficiency.',
                '<span class="kw">Design Issues:</span> Choosing important universal attributes (IS-A), inverse/single-valued relations, level of granularity, and set vs element distinctions.',
            ],
            "analogy": "Emergency room chart vs raw unorganized text: structured facts + diagnostic rules enable rapid reasoning, whereas raw strings alone cannot infer outcomes.",
            "diagram": svgs["ai_m3_rep_map"],
        },
        {
            "badge": "Part B", "title": "Propositional Logic (PL) & First-Order Predicate Logic (FOPL)",
            "bullets": [
                '<span class="kb">Propositional Logic</span> uses atomic symbols (P, Q) and connectives (¬, ∧, ∨, →, ↔). Remember: <span class="kw">P → Q ≡ ¬P ∨ Q</span> (False ONLY when P=T, Q=F).',
                '<span class="kw">PL Limitation:</span> Cannot peek inside objects or express general statements over variables without creating hundreds of duplicate propositions.',
                '<span class="kb">FOPL Building Blocks:</span> Constants (Marcus), Variables (x, y), Functions (Father(x)), Predicates (Roman(x)), and Quantifiers (<span class="kw">∀</span> For All, <span class="kg">∃</span> There Exists).',
                '<span class="kw">Quantifier Pairing Rule:</span> Always pair ∀ with → (<span class="kb">∀x Student(x) → Smart(x)</span>) and pair ∃ with ∧ (<span class="kg">∃x Student(x) ∧ Smart(x)</span>).',
                '<span class="kb">Computable Predicates</span> evaluate mathematical relations like <span class="kw">gt(now - born(x), 150)</span> via procedures instead of infinite table entries.',
            ],
            "formula": "¬∀x P(x) ≡ ∃x ¬P(x)   |   ¬∃x P(x) ≡ ∀x ¬P(x)   |   Modus Ponens: (P ∧ (P → Q)) ⊢ Q",
            "diagram": svgs["ai_m3_pl_vs_fol"],
            "table": {
                "headers": ["P", "Q", "P ∧ Q", "P ∨ Q", "P → Q", "P ↔ Q"],
                "rows": [
                    ["T", "T", "T", "T", "T", "T"],
                    ["T", "F", "F", "T", "F (Only False)", "F"],
                    ["F", "T", "F", "T", "T", "F"],
                    ["F", "F", "F", "F", "T", "T"],
                ],
            },
        },
        {
            "badge": "Part C", "title": "Clausal Form (CNF), Unification & Resolution Proof",
            "bullets": [
                '<span class="kw">Resolution Principle:</span> Single sound & complete rule canceling complementary literals: (A ∨ B) and (¬B ∨ C) resolve cleanly to (A ∨ C).',
                '<span class="kb">Proof by Contradiction:</span> Convert KB to CNF, <span class="kw">negate the Goal (¬Goal)</span>, and resolve pairs until reaching the <span class="kg">Empty Clause (□ / NIL)</span>.',
                '<span class="kb">9-Step CNF Pipeline:</span> Drop →/↔, push ¬ inward (De Morgan), standardize variables, Prenex front quantifiers, <span class="kw">Skolemize ∃</span>, drop ∀, distribute ∨ over ∧, split clauses, rename.',
                '<span class="kw">Skolemization Warning:</span> Replace ∃y with constant c if NO ∀ precedes it, or with Skolem function <span class="kb">f(x)</span> depending on ALL preceding ∀ variables!',
                '<span class="kb">Unification (MGU):</span> Finds minimal substitution θ matching predicates (e.g., {x / Marcus}) while failing on arity mismatch, distinct constants, or <span class="kw">Occurs Check</span> (x inside f(x)).',
            ],
            "diagram": svgs["ai_m3_cnf_flow"],
            "code": {
                "title": "Verified Python: MGU Unifier & PL Resolution",
                "body": (
                    "def unify(x, y, s=None):\n"
                    "    if s is None: s = {}\n"
                    "    if x == y: return s\n"
                    "    if isinstance(x, str) and x.islower(): return {**s, x: y}\n"
                    "    if isinstance(y, str) and y.islower(): return {**s, y: x}\n"
                    "    if isinstance(x, tuple) and isinstance(y, tuple) and x[0] == y[0]:\n"
                    "        for a, b in zip(x[1:], y[1:]): s = unify(a, b, s)\n"
                    "        return s\n"
                    "    return 'FAIL'\n"
                    "print('MGU:', unify(('Hate','x','y'), ('Hate','Marcus','Caesar')))"
                ),
                "output": "MGU: {'x': 'Marcus', 'y': 'Caesar'}",
            },
        },
        {
            "badge": "Part D", "title": "Semantic Networks & Frame-Based Knowledge",
            "bullets": [
                '<span class="kb">Semantic Networks</span> represent concepts as graph nodes joined by <span class="kw">IS-A, INSTANCE, HAS</span> edges supporting fast default inheritance and exception overrides.',
                '<span class="kb">Multiple Inheritance Conflicts</span> (Nixon Diamond: Quaker vs Republican) are resolved using inferential distance or explicit priorities.',
                '<span class="kw">Partitioned Semantic Nets</span> (Hendrix) wrap sub-graphs in nested Scope Spaces (GS) to handle ∀ and ∃ quantifiers cleanly.',
                '<span class="kb">Frames</span> (Minsky) bundle Slots, Fillers, Default Facets, and active <span class="kg">Procedural Demons</span> (<span class="kw">IF-NEEDED, IF-ADDED, IF-REMOVED</span>).',
            ],
            "diagram": svgs["ai_m3_semantic_net"],
        },
        {
            "badge": "Part E", "title": "Procedural vs Declarative Knowledge & Forward / Backward Reasoning",
            "bullets": [
                '<span class="kb">Declarative Knowledge (WHAT):</span> Modular, transparent facts/logic rules; <span class="kw">Procedural Knowledge (HOW):</span> fast executable instruction steps.',
                '<span class="kb">Forward Reasoning (Data-Driven):</span> Match Working Memory facts against rule LHS, resolve conflicts, fire RHS toward goal (best for telemetry/monitoring).',
                '<span class="kg">Backward Reasoning (Goal-Driven):</span> Start from goal hypothesis RHS and recursively verify LHS subgoals (best for diagnosis & Prolog).',
                '<span class="kw">Engineering Rule:</span> Search from the side with the smaller branching factor, or meet in the middle via Bidirectional Chaining.',
            ],
            "diagram": svgs["ai_m3_fwd_bwd"],
            "code": {
                "title": "Verified Python: Forward & Backward Chaining Engine",
                "body": (
                    "rules = [({'fever', 'cough'}, 'flu'), ({'flu'}, 'rest_needed')]\n"
                    "facts = {'fever', 'cough'}\n"
                    "def backward_chain(goal, facts, rules):\n"
                    "    if goal in facts: return True\n"
                    "    return any(all(backward_chain(c, facts, rules) for c in conds)\n"
                    "               for conds, concl in rules if concl == goal)\n"
                    "print('Backward(rest_needed):', backward_chain('rest_needed', facts, rules))"
                ),
                "output": "Backward(rest_needed): True",
            },
        },
        {
            "badge": "Part F", "title": "Symbolic Reasoning Under Uncertainty: Non-Monotonic Logic & TMS",
            "bullets": [
                '<span class="kb">Monotonic Logic:</span> Adding facts can ONLY add conclusions (KB1 ⊆ KB2 ⇒ Th(KB1) ⊆ Th(KB2)); exceptions cause fatal contradictions.',
                '<span class="kw">Non-Monotonic Reasoning (NMR):</span> Allows beliefs to be <span class="kw">retracted</span> when exceptions arrive (e.g., Bird(Tweety) → Flies, then Penguin(Tweety) → ¬Flies!).',
                '<span class="kb">Reiter Default Logic:</span> Rule <span class="kw">(A : M B) / C</span> concludes C if A is proved and B is consistent with current beliefs.',
                '<span class="kg">Closed-World Assumption (CWA):</span> Anything not known to be true in the KB is assumed False (airline timetable & Prolog \\+).',
                '<span class="kb">Truth Maintenance Systems:</span> <span class="kw">JTMS</span> tracks a single worldview via IN-list & OUT-list justifications; <span class="kg">ATMS</span> tracks multiple assumption contexts simultaneously.',
            ],
            "diagram": svgs["ai_m3_nmr_tms"],
        },
    ]

    quiz = [
        ("Why must ∀x Student(x) → Smart(x) use → instead of ∧?", "Using ∧ asserts that EVERY object in the universe (cars, rocks) is a student, which is false!"),
        ("How do you Skolemize ∀x ∃y ∃z Loves(x, y, z)?", "Both y and z are existentially quantified inside ∀x, so replace them with Skolem functions f(x) and g(x): ∀x Loves(x, f(x), g(x))."),
        ("What makes Backward Reasoning more efficient than Forward Reasoning for medical diagnosis?", "Diagnosis has fewer disease goals compared to thousands of symptoms/sensor measurements, avoiding irrelevant rule firings."),
        ("How does JTMS update beliefs when Tweety is revealed to be a Penguin?", "Penguin(Tweety) enters the OUT-list of Flies(Tweety), immediately flipping Flies(Tweety) from IN to OUT without scanning all unrelated facts."),
        ("Compare Semantic Networks vs Frame Systems in one line.", "Semantic Nets emphasize graph relationships & IS-A links, while Frames group Slots, Default Facets, and active Procedural Demons (IF-NEEDED/IF-ADDED)."),
    ]

    import html as _html
    toc_html = "".join(
        f'<a href="#sec{i+1}" class="toc-item"><span class="toc-n">{i+1}</span> {_html.escape(s["title"])}</a>'
        for i, s in enumerate(sections)
    ) + '<a href="#quiz" class="toc-item"><span class="toc-n">Q</span> Quick Revision &amp; Viva Questions</a>'

    sec_blocks = []
    for i, s in enumerate(sections, 1):
        b_items = "".join(f"<li>{item}</li>" for item in s.get("bullets", []))
        analogy_html = f'<div class="analogy"><strong>Real-Life Analogy:</strong> {_html.escape(s["analogy"])}</div>' if s.get("analogy") else ""
        formula_html = f'<div class="formula-box"><strong>Key Logic Laws:</strong> {_html.escape(s["formula"])}</div>' if s.get("formula") else ""
        tbl_html = ""
        if s.get("table"):
            t = s["table"]
            ths = "".join(f"<th>{_html.escape(str(h))}</th>" for h in t["headers"])
            trs = "".join("<tr>" + "".join(f"<td>{_html.escape(str(c))}</td>" for c in row) + "</tr>" for row in t["rows"])
            tbl_html = f'<table class="tbl"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>'
        diag_html = f'<div class="diag-box"><img src="{_uri(s["diagram"])}" alt="Diagram"/></div>' if s.get("diagram") else ""
        code_html = ""
        if s.get("code"):
            cd = s["code"]
            code_html = f'''
            <div class="code-card">
              <div class="code-hdr">{_html.escape(cd["title"])}</div>
              <pre>{_html.escape(cd["body"])}</pre>
              <div class="code-out"><strong>Verified Output:</strong> {_html.escape(cd["output"])}</div>
            </div>'''

        sec_blocks.append(f'''
        <section id="sec{i}" class="sec-card">
          <div class="sec-hdr">
            <span class="sec-badge">{_html.escape(s["badge"])}</span>
            <h2>{i}. {_html.escape(s["title"])}</h2>
          </div>
          <ul class="bul">{b_items}</ul>
          {formula_html}{analogy_html}{diag_html}{tbl_html}{code_html}
        </section>''')

    quiz_items = "".join(
        f'<div class="q-item"><div class="q-q">Q{qi}. {_html.escape(q)}</div><div class="q-a"><strong>Ans:</strong> {_html.escape(a)}</div></div>'
        for qi, (q, a) in enumerate(quiz, 1)
    )

    doc_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<title>SECE4221 Module 3 - Knowledge Representation Notes</title>
<style>
  @page {{ size: A4 portrait; margin: 13mm 13mm 16mm 13mm; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: 'Cambria', Georgia, serif; color: #0f172a; font-size: 9.7pt; line-height: 1.45; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
  .wm-bg {{ position: fixed; top: 32%; left: 20%; width: 60%; opacity: 0.06; z-index: -1; pointer-events: none; }}
  .hero {{ background: linear-gradient(135deg, #0f294a 0%, #0369a1 58%, #0d7377 100%); color: #fff; border-radius: 12px; padding: 14px 18px; margin-bottom: 11px; }}
  .hero-top {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }}
  .uni-pill {{ background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.35); padding: 2px 10px; border-radius: 999px; font-size: 8.2pt; font-weight: 700; }}
  .wt-pill {{ background: #fde68a; color: #0f294a; padding: 2px 10px; border-radius: 999px; font-size: 8.2pt; font-weight: 800; }}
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
  .diag-box img {{ max-width: 100%; max-height: 225px; }}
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
      <span class="wt-pill">Module 3 • 09 Hrs | 20% Weightage | CO2</span>
    </div>
    <h1>Module 3: Knowledge Representation</h1>
    <p>Mappings, KR Approaches, PL &amp; FOPL, CNF &amp; Resolution, Semantic Nets, Frames, Chaining &amp; Non-Monotonic Logic</p>
  </div>
  <div class="meta-bar">
    <span><strong>Presented by:</strong> Mr. Rajkumar Sharma (RKS) &nbsp;|&nbsp; <strong>8th Sem B.Tech CSE</strong> &nbsp;|&nbsp; Rich &amp; Knight, Russell &amp; Norvig</span>
    <img src="{soelogo}" alt="PPSU SOE"/>
  </div>
  <div class="toc-box">
    <div class="toc-title">Table of Contents (Quick Navigation)</div>
    <div class="toc-grid">{toc_html}</div>
  </div>
  {''.join(sec_blocks)}
  <section id="quiz" class="quiz-card">
    <h2>Quick Revision &amp; Exam Viva Questions</h2>
    {quiz_items}
  </section>
</body></html>"""

    html_p = os.path.join(TEMP_DIR, "_notes_ai_m3.html")
    raw_pdf = os.path.join(TEMP_DIR, "_notes_ai_m3_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(doc_html)

    import subprocess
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
                         "School of Engineering, P P Savani University  |  SECE4221 – Artificial Intelligence (Module 3)  |  RKS",
                         fontsize=8.2, color=(0.28, 0.33, 0.41))
        page.insert_text((rect.width - 92, rect.height - 15), f"Page {pi} of {tot}", fontsize=8.2, color=(0.06, 0.16, 0.29))
    doc.save(OUT_NOTES_PDF)
    doc.close()
    for p in (html_p, raw_pdf):
        if os.path.exists(p):
            os.remove(p)
    print(f"Saved Notes PDF ({tot} A4 pages) -> {OUT_NOTES_PDF}")


def main():
    svgs = generate_ai_m3_svgs(ROOT)
    build_slides(svgs)
    build_notes_pdf(svgs)


if __name__ == "__main__":
    main()
