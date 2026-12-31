#!/usr/bin/env python3
"""
Builds complete, classroom-readable SECE4221 Artificial Intelligence Module 3 deck (42 slides)
AND matching self-contained A4 Study Notes PDF booklet following SEML4212 Module 3's exact standard:
  - Slide 1 matches SEML4212 Module 3 clean introductory cover format
  - Natural, simple English explanations without artificial template labels
  - Every diagram paired cleanly with 3 short, easy-to-read bullets (17.8 pt)
  - Cardless open canvas everywhere EXCEPT crisp transparent borders on A vs B comparison tables/slides
  - Full SECE4221 Module 3 syllabus coverage + interactive Python code slides
  -> output/SECE4221_Artificial_Intelligence/Lecture/Slides/MOD-03 - Knowledge Representation - Slides.pptx
  -> output/SECE4221_Artificial_Intelligence/Lecture/PDFs/MOD-03 - Knowledge Representation.pdf
"""
from __future__ import annotations

import html as _html
import os
import subprocess
import sys

import pymupdf as fitz
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS = os.path.join(ROOT, "scripts")
sys.path.insert(0, SCRIPTS)

from ai_m3_svg_diagrams import generate_all as generate_ai_m3_svgs
from build_sece4221_prac1 import (
    ACCENT_BLUE,
    CHARCOAL,
    GREEN_NODE,
    HL_RED,
    MUTED,
    NAVY,
    TEAL,
    add_bullet_list,
    add_notes,
    add_text_box,
    prepare_faint_watermark,
)
from cardless_transparent_engine import AMBER, SLATE_LINE, CardlessDeck, _line
from ds_engine_notes import _find_chrome, _uri
from ds_engine_pptx import make_runs

OUT_DIR = os.path.join(ROOT, "output", "SECE4221_Artificial_Intelligence", "Lecture")
OUT_PPTX = os.path.join(OUT_DIR, "Slides", "MOD-03 - Knowledge Representation - Slides.pptx")
OUT_NOTES_PDF = os.path.join(OUT_DIR, "PDFs", "MOD-03 - Knowledge Representation.pdf")
TEMP_DIR = os.path.join(ROOT, "temp")

AI_COURSE = "SECE4221 – Artificial Intelligence"


def add_ai_module3_cover(d: CardlessDeck, hero_img_path: str, total_slides: int):
    """Build Slide 1 following SEML4212 Module 3's exact clean introductory layout."""
    s0 = d._new_slide()

    _line(s0, 0.00, 0.00, 0.42, 7.50, NAVY)
    _line(s0, 0.42, 0.00, 0.14, 7.50, TEAL)

    if os.path.exists(d.watermark):
        s0.shapes.add_picture(d.watermark, Inches(4.36), Inches(1.65), width=Inches(4.60), height=Inches(4.22))

    if os.path.exists(d.soelogo):
        s0.shapes.add_picture(
            d.soelogo, Inches(8.85), Inches(0.35),
            width=Inches(3.95), height=Inches(3.95 * 197.0 / 607.0),
        )

    add_text_box(
        s0, 0.95, 1.30, 7.60, 0.40,
        [("SECE4221  •  ARTIFICIAL INTELLIGENCE", 14.5, True, ACCENT_BLUE, 0)],
        margin_in=0.0,
    )

    add_text_box(
        s0, 0.95, 1.84, 11.80, 0.65,
        [{
            "space_after": 0,
            "runs": [
                ("Module 3: ", 36.0, True, NAVY),
                ("Knowledge Representation", 36.0, True, TEAL),
            ],
        }],
        margin_in=0.0,
    )

    add_text_box(
        s0, 0.95, 2.58, 11.80, 0.45,
        [(
            "Mappings, Logic, Resolution, Semantic Nets, Frames, Reasoning & Non-Monotonic Logic",
            18.0, True, TEAL, 0,
        )],
        margin_in=0.0,
    )

    _line(s0, 0.95, 3.16, 7.10, 0.03, TEAL)

    _line(s0, 0.95, 3.44, 0.07, 2.75, NAVY)
    meta_rows = [
        ("Course", "SECE4221 (Artificial Intelligence)  •  4 Credits (200 Marks)"),
        ("Department", "Computer Engineering / CSE (8th Semester)"),
        ("Module Metrics", "09 Hours  •  20% Weightage  •  CO2 (RBT 2, 3)"),
        ("Core Topics", "PL, FOPL, CNF Resolution, Semantic Nets, Frames & NMR"),
        ("Presented by", "Mr. Rajkumar Sharma"),
    ]
    y_m = 3.44
    for label, val in meta_rows:
        add_text_box(
            s0, 1.18, y_m, 6.95, 0.46,
            [{
                "space_after": 0,
                "runs": [
                    (f"{label}:  ", 15.5, True, NAVY),
                    (val, 15.5, False, CHARCOAL),
                ],
            }],
            valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
        )
        y_m += 0.56

    if os.path.exists(hero_img_path):
        with Image.open(hero_img_path) as im:
            iw, ih = im.size
        pw = 4.45
        ph = pw * (ih / iw)
        py = 3.30 + max(0.0, (3.25 - ph) / 2.0)
        s0.shapes.add_picture(hero_img_path, Inches(8.35), Inches(py), width=Inches(pw), height=Inches(ph))

    _line(s0, 0.95, 6.66, 11.83, 0.015, SLATE_LINE)
    add_text_box(
        s0, 0.95, 6.76, 8.20, 0.42,
        [("School of Engineering  |  P P Savani University  |  RKS", 13.5, True, MUTED, 0)],
        valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )
    add_text_box(
        s0, 10.75, 6.76, 2.03, 0.42,
        [(f"Slide 1 of {total_slides}", 13.5, True, NAVY, 0)],
        align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE, margin_in=0.0,
    )

    add_notes(
        s0,
        "Welcome to Module 3: Knowledge Representation (SECE4221). This unit covers how AI represents facts and rules "
        "in logic, graphs, and frames, and how it reasons forward, backward, and under non-monotonic uncertainty.",
    )


def add_diagram_bullets_slide(
    d: CardlessDeck,
    title: str,
    badge: str,
    img_path: str,
    bullets: list,
    notes: str = "",
    mark: str | None = None,
    bullet_pt: float = 17.8,
):
    """Display a clear, large 3D SVG diagram centered above 3 short, easy-to-read explanatory bullets."""
    sl = d._new_slide(title, badge, mark=mark)
    with Image.open(img_path) as im:
        iw, ih = im.size
    max_w, max_h = 10.65, 3.82
    sc = min(max_w / iw, max_h / ih)
    pw, ph = iw * sc, ih * sc
    px = (13.333 - pw) / 2.0
    py = 1.24 + (max_h - ph) / 2.0
    sl.shapes.add_picture(img_path, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))

    _line(sl, 0.55, 5.12, 12.23, 0.015, SLATE_LINE)
    bl = [{"runs": make_runs(b, bullet_pt)} if isinstance(b, list) else b for b in bullets]
    add_bullet_list(sl, 0.60, 5.20, 12.13, 1.66, bl, size_pt=bullet_pt, space_after=6)
    add_notes(sl, notes or f"Walk through the visual steps shown in {title} using the three summary points below.")


def build_slides(svgs: dict[str, str]):
    total_slides = 42
    d = CardlessDeck(AI_COURSE, "SECE4221", "Module 3", OUT_PPTX, total_slides)

    # 1. Cover Slide (Matches SEML4212 Module 3 Slide 1)
    add_ai_module3_cover(d, svgs["cover_ai_m3_hero"], total_slides)

    # 2. Clickable Module 3 Roadmap (Part A–F)
    d.add_roadmap(
        "Module 3 Roadmap & Syllabus Navigation",
        "MODULE 3 OVERVIEW",
        [
            ("Part A: KR Foundations (S4–S9)", "Mappings, four KR approaches, desirable properties & design issues.", "PartA"),
            ("Part B: PL & FOPL Logic (S10–S17)", "Propositional rules, quantifiers (∀, ∃) & English-to-FOPL.", "PartB"),
            ("Part C: CNF & Resolution (S18–S24)", "9-step CNF conversion, Skolemization, unification & Marcus proof.", "PartC"),
            ("Part D: Semantic Nets & Frames (S25–S30)", "Inheritance graphs, partitions, Minsky frames & active demons.", "PartD"),
            ("Part E: Inference Control (S31–S36)", "Procedural vs. declarative knowledge, forward & backward chaining.", "PartE"),
            ("Part F: Symbolic Uncertainty (S37–S42)", "Non-monotonic reasoning, default logic, CWA, TMS & exam Q&A.", "PartF"),
        ],
        notes="Click any section card on Slide 2 during class to jump directly to that part of Module 3.",
    )

    # 3. Syllabus Overview & Key Logic Symbols (Matches NNDL Slide 3)
    d.add_split(
        "Unit 3 Syllabus Overview & Key Symbols",
        "SYLLABUS & SYMBOLS",
        "Module 3 Coverage (CO2 • 09 Hours • 20%)",
        [
            ["Foundations: ", ("Representations, mappings, 4 approaches", "blue"), " & design issues."],
            ["Formal Logic: ", ("Propositional & Predicate Logic (FOPL)", "teal"), " with CNF Resolution."],
            ["Structured KR: ", ("Semantic Networks and Frame systems", "green"), " with inheritance."],
            ["Reasoning & Uncertainty: ", ("Forward/Backward chaining", "amber"), " & ", ("Non-Monotonic logics", "red"), "."],
        ],
        "Logic Symbols Used Throughout This Unit",
        [
            [("¬  ∧  ∨", "blue"), " represent ", ("NOT, AND, and OR", "navy"), " inside logical sentences."],
            [("→  and  ↔", "teal"), " mean ", ("IMPLIES (If-Then)", "red"), " and ", ("IF AND ONLY IF", "teal"), "."],
            [("∀  and  ∃", "green"), " denote ", ("For All (Universal)", "green"), " and ", ("There Exists (Existential)", "amber"), "."],
            [("NIL / {}", "red"), " marks the ", ("Empty Clause contradiction", "red"), " ending a Resolution proof."],
        ],
        l_accent=NAVY, r_accent=TEAL, framed=False,
        notes="Introduce every logical symbol on one clean slide before diving into formal definitions.",
    )

    # =========================================================================
    # PART A: KR FOUNDATIONS, MAPPINGS & APPROACHES (Slides 4–9)
    # =========================================================================
    # 4. Why AI Needs Knowledge Representation
    d.add_split(
        "Why AI Needs Knowledge Representation",
        "PART A • KR FOUNDATIONS",
        "From Raw Data to Usable Knowledge",
        [
            [("Knowledge Representation (KR)", "red"), " encodes facts and rules in symbols a computer can reason with."],
            ["Raw numbers alone (such as ", ("'103F'", "blue"), ") carry no action until linked to domain rules."],
            ["An intelligent agent splits into a ", ("Knowledge Base (facts)", "teal"), " and an ", ("Inference Engine", "green"), "."],
            ["Search methods (Module 2) explore states; KR decides ", ("what each state means", "navy"), "."],
        ],
        "Hospital Triage & Search Examples",
        [
            ["An ER nurse needs structured symptoms and rules, not an unorganized text log."],
            ["Rule: ", ("Fever AND Low Platelets → Test Dengue", "teal"), " derives an urgent next action."],
            ["Google Knowledge Graph links ", ("'PPSU → locatedIn → Surat'", "blue"), " to answer directly."],
            ["Good KR lets machines derive ", ("unwritten new truths", "green"), " cleanly without human hints."],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL, framed=False, mark="PartA",
        notes="Begin with simple words: raw text strings cannot make decisions; structured facts + rules let an inference engine deduce new answers.",
    )

    # 5. Five Core Types of Knowledge
    d.add_split(
        "Types of Knowledge in Intelligent Systems",
        "PART A • KR FOUNDATIONS",
        "Declarative & Procedural Types",
        [
            [("1. Declarative Knowledge: ", "blue"), "States ", ("WHAT is true", "blue"), " — facts, concepts, and definitions."],
            ["Example: ", ("'Python runs through an interpreter'", "teal"), " is a simple declared fact."],
            [("2. Procedural Knowledge: ", "amber"), "Explains ", ("HOW to solve a task", "amber"), " using step-by-step instructions."],
            ["Example: ", ("A sorting function or medical checklist", "navy"), " executed step by step."],
        ],
        "Meta, Heuristic & Structural Types",
        [
            [("3. Meta-Knowledge: ", "violet"), "Knowledge ", ("about other knowledge", "violet"), " — choosing which rule fits best."],
            [("4. Heuristic Knowledge: ", "green"), "Practical ", ("rules of thumb", "green"), " learned from expert experience."],
            [("5. Structural Knowledge: ", "teal"), "Captures links like ", ("IS-A", "blue"), " (Dog IS-A Animal) and ", ("PART-OF", "teal"), "."],
            ["Combining all five helps an AI explain answers, act fast, and scale cleanly."],
        ],
        l_accent=NAVY, r_accent=TEAL, framed=False,
        notes="Keep each type concrete with a short example students already recognize from earlier CS courses.",
    )

    # 6. Representations and Mappings in AI
    add_diagram_bullets_slide(
        d,
        "Representations and Mappings in AI",
        "PART A • KR FOUNDATIONS",
        svgs["ai_m3_rep_map"],
        [
            [("Forward Mapping", "blue"), " translates real-world facts (such as 'Spot is a dog') into internal symbols."],
            ["The AI runs symbolic deduction inside memory to derive ", ("hasTail(Spot)", "teal"), " automatically."],
            [("Backward Mapping", "green"), " decodes the derived symbol back into plain human meaning."],
        ],
        notes="Trace the rectangle loop carefully: Real World -> Forward Map -> Symbolic Logic -> Backward Map -> Real World.",
    )

    # 7. Four Approaches to Knowledge Representation
    d.add_quad_slide(
        "Four Approaches to Knowledge Representation",
        "PART A • KR APPROACHES",
        [
            ("1. Simple Relational Knowledge", [
                ["Stores facts in ", ("flat tables / rows", "blue"), " (Name, Roll, Weight)."],
                ["Best for ", ("fast lookup", "green"), ", but offers ", ("little inference power", "red"), " alone."],
            ]),
            ("2. Inheritable Knowledge", [
                ["Uses ", ("IS-A and INSTANCE trees", "teal"), " (Semantic Nets, Frames)."],
                ["Child nodes ", ("inherit parent traits", "green"), ", avoiding repeated storage."],
            ]),
            ("3. Inferential Knowledge", [
                ["Writes facts as ", ("formal logic formulas", "blue"), " (Predicate Logic)."],
                ["Guarantees ", ("sound mathematical proofs", "red"), " for new theorems."],
            ]),
            ("4. Procedural Knowledge", [
                ["Encodes rules directly as ", ("executable IF-THEN routines", "amber"), "."],
                ["Runs ", ("very fast", "green"), ", though hard to inspect or modify later."],
            ]),
        ],
        notes="Contrast the four classical approaches from Rich & Knight clearly.",
    )

    # 8. Four Desirable Properties of a KR System
    add_diagram_bullets_slide(
        d,
        "Four Desirable Properties of a KR System",
        "PART A • KR PROPERTIES",
        svgs["ai_m3_four_props"],
        [
            [("Representational & Inferential Adequacy", "blue"), " ensure the system can express and derive all true facts."],
            [("Inferential Efficiency", "green"), " adds heuristics so deduction finishes fast without search blowup."],
            [("Acquisitional Efficiency", "red"), " makes adding or updating new rules easy for human experts."],
        ],
        notes="Explain the natural trade-off: raw logic maximizes adequacy, whereas Frames and heuristics boost speed and acquisition.",
    )

    # 9. Key Design Issues in Knowledge Representation
    d.add_quad_slide(
        "Design Issues in Knowledge Representation",
        "PART A • KR DESIGN ISSUES",
        [
            ("1. Important Core Attributes", [
                ["Attributes like ", ("IS-A and INSTANCE", "blue"), " carry universal inheritance across domains."],
                ["Focus on reusable properties instead of ad-hoc tags."],
            ]),
            ("2. Constraints & Inverses", [
                ["Model ", ("inverses", "violet"), " (Parent ↔ Child) and single-valued limits (Age)."],
                ["Constraints catch invalid facts like negative student age early."],
            ]),
            ("3. Choosing Granularity", [
                ["Pick the right ", ("detail level", "amber"), " — high-level facts vs. tiny primitives."],
                ["Example: store ", ("spotted(John, Mary)", "teal"), " instead of eye-optic physics."],
            ]),
            ("4. Sets, Elements & Symbols", [
                ["Separate ", ("set rules", "green"), " ('Dogs bark') from individual facts ('Spot is 4 kg')."],
                ["Avoid ambiguity between words like ", ("Bank(river) vs. Bank(loan)", "red"), "."],
            ]),
        ],
        notes="Walk students through Rich & Knight's 4 KR representation design issues with simple examples.",
    )

    # =========================================================================
    # PART B: PROPOSITIONAL LOGIC & PREDICATE LOGIC (Slides 10–17)
    # =========================================================================
    # 10. Propositional Logic: From Everyday Clues to Symbols
    d.add_split(
        "Propositional Logic: From Clues to Symbols",
        "PART B • PROPOSITIONAL LOGIC",
        "What Is a Proposition?",
        [
            ["A ", ("proposition", "red"), " is a declarative sentence that is strictly ", ("TRUE or FALSE", "green"), "."],
            ["Questions ('Where are you?') and commands ('Sit down!') are ", ("NOT propositions", "red"), "."],
            ["Each atomic fact gets a clean symbol: ", ("P = 'It rains'", "blue"), ", ", ("Q = 'Ground is wet'", "teal"), "."],
            ["Connectives combine simple atoms into ", ("compound logic rules", "navy"), "."],
        ],
        "Everyday Weather Deduction",
        [
            ["Suppose we know: ", ("If it rains (P), the ground gets wet (Q)", "blue"), "."],
            ["Also: ", ("If ground is wet (Q), football practice cancels (R)", "teal"), "."],
            ["You look outside and observe ", ("P = True (rain falling)", "amber"), "."],
            ["Logic automatically proves ", ("Q = True and R = True (cancelled)", "green"), "!"],
        ],
        l_accent=NAVY, r_accent=TEAL, framed=False, mark="PartB",
        notes="Ground Propositional Logic in a crisp three-step P -> Q -> R everyday deduction before showing truth tables.",
    )

    # 11. Five Logical Connectives & Precedence
    d.add_split(
        "Logical Connectives & Operator Precedence",
        "PART B • PROPOSITIONAL LOGIC",
        "Five Building-Block Connectives",
        [
            [("¬P (NOT): ", "red"), "Flips truth value (", ("True → False", "navy"), ", False → True)."],
            [("P ∧ Q (AND): ", "green"), "True ONLY when ", ("BOTH P and Q", "green"), " hold True."],
            [("P ∨ Q (OR): ", "blue"), "True if ", ("at least ONE", "blue"), " of P or Q is True."],
            [("P → Q (Implies) & P ↔ Q (IFF): ", "amber"), "If-Then rule and mutual equivalence."],
        ],
        "Implication Rule & Precedence Order",
        [
            [("Key Implication Rule: ", "red"), "P → Q is ", ("FALSE ONLY when P=T and Q=F", "red"), "!"],
            ["Always remember the equivalence: ", ("P → Q  ≡  ¬P ∨ Q", "teal"), "."],
            [("Operator Precedence: ", "blue"), "Parentheses () → ¬ → ∧ → ∨ → → → ↔."],
            ["Example: ", ("¬P ∧ Q", "navy"), " applies ¬ to P first, then AND with Q."],
        ],
        l_accent=ACCENT_BLUE, r_accent=AMBER, framed=False,
        notes="Stress P -> Q === not P or Q, since CNF conversion in Part C depends directly on this equivalence.",
    )

    # 12. Truth Tables & Inference Laws (Bordered Comparison Table)
    d.add_table_slide(
        "Truth Tables, Laws & Valid Inference Rules",
        "PART B • PROPOSITIONAL LOGIC",
        [
            ["P", "Q", "¬P", "P ∧ Q", "P ∨ Q", "P → Q (¬P ∨ Q)", "P ↔ Q"],
            ["T", "T", "F", "T", "T", "T", "T"],
            ["T", "F", "F", "F", "T", "F  [ONLY FALSE!]", "F"],
            ["F", "T", "T", "F", "T", "T", "F"],
            ["F", "F", "T", "F", "F", "T", "T"],
        ],
        [1.1, 1.1, 1.1, 1.4, 1.4, 3.6, 2.53],
        [
            ("Laws: ", "red"),
            ("Tautology", "green"), (" = always True (P ∨ ¬P); ", ""),
            ("Modus Ponens", "blue"), (" = P, P→Q ⊢ Q; ", ""),
            ("De Morgan", "teal"), (" = ¬(P∧Q) ≡ ¬P∨¬Q.", ""),
        ],
        notes="Point to row 2 (T -> F = F) as the only false row of Implication.",
        font_size=16.5,
    )

    # 13. Propositional Logic vs Predicate Logic (Bordered A vs B Comparison)
    d.add_split(
        "Propositional Logic vs. Predicate Logic (FOPL)",
        "PART B • COMPARISON",
        "Limitations of Propositional Logic (PL)",
        [
            ["Cannot peek inside facts: ", ("'Ram likes AI'", "red"), " is treated as one blind letter P."],
            ["No variables or quantifiers: writing ", ("'All 500 students study'", "red"), " takes 500 rules!"],
            ["Cannot express relationships between arbitrary domain objects."],
            ["Hard to scale when entities number in the thousands."],
        ],
        "Strengths of Predicate Logic (FOPL)",
        [
            ["Separates objects and actions cleanly: ", ("Likes(Ram, AI)", "teal"), "."],
            ["One rule covers every entity: ", ("∀x Student(x) → Studies(x, AI)", "green"), "."],
            ["Supports ", ("Functions", "blue"), " like ", ("Father(Ram)", "blue"), " returning related objects."],
            ["Forms the direct foundation for ", ("Prolog and SQL logic", "navy"), "."],
        ],
        l_accent=HL_RED, r_accent=GREEN_NODE, framed=True,
        notes="This comparison motivates why AI upgrades from Propositional Logic to First-Order Predicate Logic.",
    )

    # 14. First-Order Predicate Logic (FOPL) Anatomy
    add_diagram_bullets_slide(
        d,
        "First-Order Predicate Logic (FOPL) Anatomy",
        "PART B • PREDICATE LOGIC",
        svgs["ai_m3_pl_vs_fol"],
        [
            [("Terms", "teal"), " refer to objects using constants (Ravi), variables (x), or functions (Exam(x))."],
            [("Predicates", "green"), " describe properties or relations and evaluate to True or False."],
            [("Quantifiers (∀, ∃)", "blue"), " and connectives bind variables into full expressible rules."],
        ],
        notes="Distinguish clearly between a Term (points to an object) and a Predicate (makes a True/False claim).",
    )

    # 15. Universal (∀) vs Existential (∃) Quantifiers (Bordered A vs B Comparison)
    d.add_split(
        "Universal (∀) vs. Existential (∃) Quantifiers",
        "PART B • PREDICATE LOGIC",
        "Correct Quantifier Pairing Rules",
        [
            [("Universal (∀x): ", "blue"), "Pair ", ("∀ with →", "green"), ": ", ("∀x Student(x) → Smart(x)", "green"), "."],
            ["Using ∧ claims EVERY object in the world (even rocks!) is a student."],
            [("Existential (∃x): ", "teal"), "Pair ", ("∃ with ∧", "green"), ": ", ("∃x Student(x) ∧ Smart(x)", "green"), "."],
            ["Using → turns trivially True if any non-student exists!"],
        ],
        "Negation & Quantifier Order Laws",
        [
            [("¬∀x P(x)  ≡  ∃x ¬P(x)", "blue"), "  ('Not all fly' = 'Some do not fly')."],
            [("¬∃x P(x)  ≡  ∀x ¬P(x)", "teal"), "  ('No one failed' = 'All did not fail')."],
            [("Order Changes Meaning!", "red"), " ", ("∀x ∃y Loves(x, y)", "navy"), " ≠ ", ("∃y ∀x Loves(x, y)", "red"), "."],
            ["'Everyone loves someone' vs. 'One person loved by everybody'!"],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL, framed=True,
        notes="Remind students: pair For-All with Implies, and pair There-Exists with AND.",
    )

    # 16. Translating English Sentences into FOPL
    d.add_split(
        "Translating English Sentences into FOPL",
        "PART B • ENGLISH TO FOPL",
        "Classic Marcus the Pompeian Facts",
        [
            ["1. Marcus was a man: ", ("Man(Marcus)", "blue"), "."],
            ["2. Marcus was a Pompeian: ", ("Pompeian(Marcus)", "teal"), "."],
            ["3. All Pompeians were Romans: ", ("∀x Pompeian(x) → Roman(x)", "green"), "."],
            ["4. All Romans were loyal or hated Caesar: ", ("∀x Roman(x) → LoyalTo(x,Caesar) ∨ Hate(x,Caesar)", "red"), "."],
        ],
        "Everyday & Campus Statements",
        [
            ["5. Everyone is loyal to someone: ", ("∀x ∃y LoyalTo(x, y)", "blue"), "."],
            ["6. Marcus tried to assassinate Caesar: ", ("Assassinate(Marcus, Caesar)", "teal"), "."],
            ["7. People only kill rulers not loyal to: ", ("∀x∀y Person(x)∧Ruler(y)∧Assassinate(x,y) → ¬LoyalTo(x,y)", "red"), "."],
            ["8. Every CSE student knows Python or Java: ", ("∀x CSE(x) → Knows(x,Python) ∨ Knows(x,Java)", "green"), "."],
        ],
        l_accent=NAVY, r_accent=TEAL, framed=False, size_pt=17.5,
        notes="Walk step by step through Rich & Knight's Marcus sentences used later in the Resolution proof.",
    )

    # 17. Computable Functions and Predicates
    d.add_split(
        "Computable Functions & Predicates in FOPL",
        "PART B • PREDICATE LOGIC",
        "Why Static Tables Cannot Store All Math",
        [
            ["Storing ", ("gt(2,1), gt(3,2), plus(1,1,2)...", "red"), " for all numbers is impossible."],
            ["Instead, AI attaches ", ("fast evaluation functions", "green"), " to numeric predicates."],
            ["Example: ", ("alive(x, now) ∧ gt(now − born(x), 150) → dead(x)", "teal"), "."],
            ["The engine computes subtraction and comparison ", ("directly at runtime", "blue"), "."],
        ],
        "Computable Functions vs. Predicates",
        [
            [("Computable Function: ", "blue"), "Returns a ", ("value or object", "blue"), " (e.g., minus(2026, 79) = 1947)."],
            [("Computable Predicate: ", "teal"), "Evaluates arguments and returns ", ("TRUE or FALSE", "teal"), "."],
            ["Example: ", ("gt(2026 − 79, 150) → TRUE", "green"), " proves Pompeii citizens passed away."],
            ["Used daily via Prolog's ", ("'is' and '<'", "amber"), " built-in operators."],
        ],
        l_accent=ACCENT_BLUE, r_accent=NAVY, framed=False,
        notes="Show how computable predicates avoid infinite databases of arithmetic facts.",
    )

    # =========================================================================
    # PART C: CLAUSAL FORM (CNF), UNIFICATION & RESOLUTION (Slides 18–24)
    # =========================================================================
    # 18. Resolution Principle & Proof by Contradiction
    d.add_split(
        "Resolution Principle & Proof by Contradiction",
        "PART C • RESOLUTION PRINCIPLE",
        "How Resolution Cancels Literals",
        [
            [("Resolution (Robinson, 1965)", "teal"), " combines two clauses containing ", ("opposite literals", "red"), " (B and ¬B)."],
            ["From ", ("(A ∨ B)", "blue"), " and ", ("(¬B ∨ C)", "blue"), ", infer ", ("(A ∨ C)", "green"), " directly."],
            ["Notice how complementary pairs cancel like ", ("+x and −x", "amber"), " in algebra."],
            ["It is ", ("sound and refutation-complete", "navy"), " as a single inference rule!"],
        ],
        "Three Steps of Proof by Refutation",
        [
            [("Step 1: ", "blue"), "Convert every Knowledge Base axiom into ", ("Clausal Form (CNF)", "blue"), "."],
            [("Step 2: ", "red"), ("Negate the Goal", "red"), " (assume ¬Goal) and add it to the clause list."],
            [("Step 3: ", "green"), "Resolve clause pairs until hitting the ", ("Empty Clause (NIL / {})", "green"), "."],
            ["A contradiction proves our assumed ¬Goal was false — so ", ("Goal MUST be true", "teal"), "!"],
        ],
        l_accent=TEAL, r_accent=HL_RED, framed=False, mark="PartC",
        notes="Explain proof by contradiction simply: assume the opposite of what you want to prove, and derive a contradiction.",
    )

    # 19. 9-Step Conversion to Clausal Form (CNF)
    add_diagram_bullets_slide(
        d,
        "Nine-Step Conversion to Clausal Form (CNF)",
        "PART C • CLAUSAL FORM (CNF)",
        svgs["ai_m3_cnf_flow"],
        [
            ["First remove ", ("→ and ↔", "blue"), ", push ", ("¬ inward", "teal"), " via De Morgan, and standardize variable names."],
            ["Next move quantifiers left (Prenex form), ", ("Skolemize ∃", "red"), ", and drop outer ∀ prefixes."],
            ["Finally distribute ", ("∨ over ∧", "green"), ", split clauses on ∧, and rename variables per clause."],
        ],
        notes="Walk across the 3x3 flowchart cleanly so students see the logical progression from raw FOPL to flat CNF clauses.",
    )

    # 20. Worked FOPL-to-CNF & Skolemization Rules
    d.add_split(
        "Worked FOPL → CNF & Skolemization Rules",
        "PART C • CLAUSAL FORM (CNF)",
        "Converting a Marcus Rule Step by Step",
        [
            ["Start: ", ("∀x [ Roman(x) → (LoyalTo(x,Caesar) ∨ Hate(x,Caesar)) ]", "navy")],
            ["Step 1 (Drop →): ", ("∀x [ ¬Roman(x) ∨ LoyalTo(x,Caesar) ∨ Hate(x,Caesar) ]", "teal")],
            ["Step 6 (Drop ∀): ", ("¬Roman(x) ∨ LoyalTo(x, Caesar) ∨ Hate(x, Caesar)", "green")],
            ["If ∧ appears inside: split ", ("P ∨ (Q ∧ R)", "amber"), " into two clauses ", ("(P∨Q)", "blue"), " and ", ("(P∨R)", "blue"), "."],
        ],
        "Mastering Skolemization (Step 5)",
        [
            [("Case A (No ∀ before ∃): ", "blue"), "∃y President(y) → ", ("President(S1)", "red"), " (constant S1)."],
            [("Case B (∀x precedes ∃y): ", "teal"), "∀x ∃y Mother(y, x) → ", ("∀x Mother(m(x), x)", "green"), "."],
            ["Every student x has a ", ("different mother m(x)", "amber"), ", not one shared person!"],
            [("Golden Rule: ", "red"), "Always include ", ("all preceding ∀ variables", "red"), " inside the Skolem function."],
        ],
        l_accent=NAVY, r_accent=AMBER, framed=False,
        notes="The Mother(m(x), x) example makes Skolem functions instantly memorable for exams.",
    )

    # 21. Unification Algorithm & MGU Explained
    d.add_split(
        "Unification Algorithm & MGU Explained",
        "PART C • UNIFICATION",
        "Matching FOPL Literals via Substitutions",
        [
            ["FOPL clauses ", ("Hate(x, Caesar)", "blue"), " and ", ("¬Hate(Marcus, Caesar)", "red"), " match if ", ("x = Marcus", "green"), "."],
            [("MGU (Most General Unifier)", "navy"), " is the smallest substitution making expressions identical."],
            ["Example 1: ", ("Knows(John, x)", "teal"), " & ", ("Knows(John, Jane)", "teal"), " → ", ("{ x / Jane }", "green"), "."],
            ["Example 2: ", ("Knows(John, x)", "teal"), " & ", ("Knows(y, Bill)", "teal"), " → ", ("{ y / John, x / Bill }", "green"), "."],
        ],
        "When Unification Must FAIL",
        [
            [("1. Different Predicate Names: ", "red"), "Knows(...) vs. Hates(...) → FAIL."],
            [("2. Different Arity (Arg Count): ", "red"), "P(x) vs. P(x, y) → FAIL."],
            [("3. Two Distinct Constants: ", "red"), "Marcus vs. Caesar → FAIL."],
            [("4. Occurs Check: ", "amber"), "Unifying ", ("x with f(x)", "red"), " fails to avoid an infinite loop f(f(f(...)))!"],
        ],
        l_accent=ACCENT_BLUE, r_accent=HL_RED, framed=False,
        notes="Emphasize standardizing variables apart before unifying and enforcing the Occurs Check.",
    )

    # 22. Worked Propositional Resolution Proof
    d.add_split(
        "Propositional Resolution (Worked Example)",
        "PART C • RESOLUTION PROOF",
        "Axioms, CNF Clauses & Negated Goal",
        [
            ["Facts/Rules: ", ("P", "blue"), " (Humid), ", ("(P ∧ Q) → R", "teal"), " (Rain), ", ("S → Q", "violet"), " (Summer→Hot), ", ("S", "amber"), "."],
            ["Convert to CNF: ", ("C1={P}", "navy"), ", ", ("C2={¬P, ¬Q, R}", "navy"), ", ", ("C3={¬S, Q}", "navy"), ", ", ("C4={S}", "navy"), "."],
            ["Goal to prove: ", ("R ('It rains')", "green"), "."],
            ["Negate Goal & add: ", ("C5 = { ¬R }", "red"), "."],
        ],
        "Step-by-Step Resolution Trace",
        [
            [("Step 1 (C3 + C4): ", "teal"), "Cancel S / ¬S → ", ("C6 = { Q }", "navy"), "."],
            [("Step 2 (C1 + C2): ", "blue"), "Cancel P / ¬P → ", ("C7 = { ¬Q, R }", "navy"), "."],
            [("Step 3 (C6 + C7): ", "amber"), "Cancel Q / ¬Q → ", ("C8 = { R }", "navy"), "."],
            [("Step 4 (C8 + C5): ", "green"), "Resolve {R} + {¬R} → ", ("NIL (Contradiction → R PROVED!)", "red"), "."],
        ],
        l_accent=NAVY, r_accent=GREEN_NODE, framed=False,
        notes="Trace every cancellation live on the whiteboard: S, P, Q, and finally R against negated goal ¬R.",
    )

    # 23. FOPL Resolution: Marcus Proof Tree
    add_diagram_bullets_slide(
        d,
        "FOPL Resolution Proof: Marcus Case Study",
        "PART C • RESOLUTION PROOF",
        svgs["ai_m3_resolution_tree"],
        [
            ["Assume the negated goal ", ("¬Hate(Marcus, Caesar)", "red"), " and unify ", ("x = Marcus", "teal"), " with Axiom C5."],
            ["Cancel known facts ", ("Ruler(Caesar)", "blue"), ", ", ("Roman(Marcus)", "green"), ", and ", ("¬LoyalTo(Marcus, Caesar)", "amber"), "."],
            ["Reaching the ", ("Empty Clause (NIL / {})", "green"), " proves Marcus hated Caesar mathematically!"],
        ],
        notes="Follow the tree top-down from Negated Goal to Empty Clause so students see MGU unification in action.",
    )

    # 24. Live Interactive Python Demo: FOPL Unifier
    d.add_code(
        "Interactive Python: FOPL Unification Solver",
        "PART C • PYTHON LAB DEMO",
        "fopl_unifier.py  —  Most General Unifier (MGU) with Occurs Check",
        [
            "def occurs(var, term):",
            "    if var == term: return True",
            "    if isinstance(term, tuple): return any(occurs(var, x) for x in term[1:])",
            "    return False",
            "",
            "def unify(x, y, sub=None):",
            "    sub = {} if sub is None else sub",
            "    if x == y: return sub",
            "    if isinstance(x, str) and x.islower():",
            "        return 'FAIL' if occurs(x, y) else {**sub, x: y}",
            "    if isinstance(y, str) and y.islower():",
            "        return 'FAIL' if occurs(y, x) else {**sub, y: x}",
            "    if isinstance(x, tuple) and isinstance(y, tuple):",
            "        if x[0] != y[0] or len(x) != len(y): return 'FAIL'",
            "        for a, b in zip(x[1:], y[1:]):",
            "            sub = unify(a, b, sub)",
            "            if sub == 'FAIL': return 'FAIL'",
            "        return sub",
            "    return 'FAIL'",
            "",
            'pred = input("Predicate (e.g. hates): ").strip() or "hates"',
            'val  = input("Constant for x (e.g. Marcus): ").strip() or "Marcus"',
            'print("MGU Theta:", unify((pred, "x", "Caesar"), (pred, val, "Caesar")))',
        ],
        "How the Code Works",
        [
            [("Interactive Inputs: ", "red"), "Reads custom predicate and constant from ", ("input()", "blue"), "."],
            [("Arity & Functor Guard: ", "teal"), "Checks ", ("x[0] == y[0]", "teal"), " and matching lengths before recursing."],
            [("Occurs Check: ", "green"), "Blocks infinite bindings like ", ("x = f(x)", "red"), " safely."],
        ],
        "Predicate (e.g. hates): hates\nConstant for x (e.g. Marcus): Marcus\nMGU Theta: {'x': 'Marcus'}",
        code_pt=11.4,
        notes="Demonstrate the Occurs Check safely preventing infinite recursion during unification.",
    )

    # =========================================================================
    # PART D: SEMANTIC NETWORKS & FRAME-BASED KNOWLEDGE (Slides 25–30)
    # =========================================================================
    # 25. Semantic Networks: Graph Representation & Inheritance
    add_diagram_bullets_slide(
        d,
        "Semantic Networks: Graphs & Inheritance",
        "PART D • SEMANTIC NETWORKS",
        svgs["ai_m3_semantic_net"],
        [
            [("Semantic Networks (Quillian, 1968)", "navy"), " store concepts as ", ("nodes", "blue"), " linked by labeled relationships."],
            ["Special edges ", ("IS-A and INSTANCE", "teal"), " pass parent traits down automatically to children."],
            ["Searching local edges answers questions like ", ("'Does Tweety have cells?'", "green"), " rapidly."],
        ],
        notes="Walk up from Tweety -> Bird -> Animal -> Cells/Life cleanly.",
        mark="PartD",
    )

    # 26. Inheritance Exceptions & Multiple Inheritance
    d.add_split(
        "Inheritance Exceptions & Nixon Diamond Conflict",
        "PART D • SEMANTIC NETWORKS",
        "Default Inheritance & Local Overrides",
        [
            ["Child nodes inherit ", ("parent defaults", "teal"), " automatically when no local value exists."],
            [("Exception Handling: ", "red"), "Penguin IS-A Bird, yet stores a local link ", ("CanFly = NO", "red"), "."],
            ["Local property checks ", ("stop immediately at Penguin", "green"), ", overriding Bird's default!"],
            ["Much faster than scanning thousands of unordered FOPL rules."],
        ],
        "Multiple Inheritance (Nixon Diamond)",
        [
            [("Conflict Problem: ", "amber"), "What if one node inherits conflicting values from two parents?"],
            ["Example: ", ("Quaker → Pacifist=YES", "green"), "  |  ", ("Republican → Pacifist=NO", "red"), "."],
            ["Richard Nixon was BOTH — so inherited value is ", ("ambiguous!", "red")],
            [("Solution: ", "blue"), "Use ", ("Inferential Distance", "blue"), " (closest specific ancestor wins) or explicit priority."],
        ],
        l_accent=TEAL, r_accent=HL_RED, framed=False,
        notes="Use Penguin (local override) and Nixon Diamond (multiple parents) to explain Semantic Net strengths and pitfalls.",
    )

    # 27. Partitioned Semantic Networks (Hendrix)
    d.add_split(
        "Partitioned Semantic Networks (Hendrix)",
        "PART D • SEMANTIC NETWORKS",
        "Why Plain Graphs Struggle With Quantifiers",
        [
            ["A plain graph handles ", ("fixed facts", "blue"), " ('Spot bit John') easily."],
            ["However, it cannot easily separate:"],
            ["• ", ("'Some dog bit some mailman'", "teal"), " (specific instances ∃d ∃m)."],
            ["• ", ("'Every dog bit a mailman'", "amber"), " (universal claim ∀d ∃m)."],
        ],
        "How Scope Partitions (GS Spaces) Help",
        [
            [("Partition Boundary: ", "teal"), "Group related nodes inside a dashed ", ("Scope Space GS", "teal"), "."],
            ["Link that space to a quantifier node (", ("∀ Dog", "green"), ") using a FORM link."],
            ["Supports nested spaces for ", ("implications and negations", "blue"), "."],
            ["Bridges visual graph clarity with full Predicate Logic expressiveness!"],
        ],
        l_accent=AMBER, r_accent=ACCENT_BLUE, framed=False,
        notes="Partitioned Semantic Networks (Hendrix, 1979) extend plain semantic nets with scope spaces for quantifiers.",
    )

    # 28. Frame-Based Knowledge Architecture (Minsky)
    add_diagram_bullets_slide(
        d,
        "Frame-Based Knowledge (Marvin Minsky, 1975)",
        "PART D • FRAME SYSTEMS",
        svgs["ai_m3_frame_struct"],
        [
            [("A Frame", "navy"), " acts like a software ", ("class or record", "blue"), " organizing stereotyped knowledge cleanly."],
            ["Inside each frame, named ", ("Slots", "teal"), " hold ", ("Fillers (values)", "green"), " and fallback class defaults."],
            ["Attached ", ("Demons", "red"), " run small procedures automatically whenever slots are read or updated."],
        ],
        notes="Relate Frames directly to OOP classes and objects so 8th-sem CSE students grasp Slots and Demons immediately.",
    )

    # 29. Frame Facets & Procedural Demons
    d.add_quad_slide(
        "Frame Facets & Procedural Demons",
        "PART D • FRAME SYSTEMS",
        [
            ("1. VALUE & DEFAULT Facets", [
                [("VALUE: ", "blue"), "Stores fixed facts such as ", ("Semester: 8", "navy"), "."],
                [("DEFAULT: ", "green"), "Assumed fallback (e.g., College: PPSU), cleanly overridden if needed."],
            ]),
            ("2. IF-NEEDED Demon", [
                ["Runs automatically when a ", ("slot is READ while empty", "teal"), "."],
                ["Example: reading CGPA calls ", ("compute_cgpa()", "blue"), " instead of storing stale values."],
            ]),
            ("3. IF-ADDED Demon", [
                ["Triggers immediately when a ", ("new value is WRITTEN", "green"), " into a slot."],
                ["Example: enrolling a subject updates ", ("total_credits()", "amber"), " automatically."],
            ]),
            ("4. IF-REMOVED & RANGE", [
                [("IF-REMOVED: ", "red"), "Runs cleanup code upon deletion (free hostel room)."],
                [("RANGE: ", "violet"), "Checks valid bounds (e.g., Marks must stay within ", ("0..100", "blue"), ")."],
            ]),
        ],
        notes="Walk through all four facets/demons using a university student record example.",
    )

    # 30. Semantic Networks vs Frame Systems vs FOPL (Bordered Comparison Table)
    d.add_table_slide(
        "Semantic Networks vs. Frames vs. Predicate Logic",
        "PART D • KR COMPARISON",
        [
            ["Dimension", "Semantic Network", "Frame System", "Predicate Logic (FOPL)"],
            ["Basic Unit", "Labeled Nodes & Edges", "Class/Instance Frame + Slots", "Predicates, Terms & ∀/∃"],
            ["Hierarchy", "IS-A / INSTANCE links", "Superclass Slots + Overrides", "Explicit ∀x A(x) → B(x) rules"],
            ["Procedural Code", "Minimal (external code)", "Built-in IF-NEEDED / IF-ADDED", "Weak without Prolog extensions"],
            ["Quantifiers (∀/∃)", "Needs Partitioned Nets", "Limited inside class slots", "Native & Exact (Complete)"],
            ["Best Real Use", "Google Knowledge Graph", "Schemas, Medical & UI Tools", "Theorem Proving & Verification"],
        ],
        [1.9, 3.2, 3.6, 3.53],
        [
            ("Selection Rule: ", "navy"),
            ("Semantic Nets shine at ", ""), ("visual relations", "blue"),
            (", Frames excel at ", ""), ("structured defaults & demons", "teal"),
            (", and FOPL excels at ", ""), ("formal proof", "green"), (".", ""),
        ],
        notes="Wrap up Part D with this clear comparison matrix across all three structural KR tools.",
        font_size=15.0,
    )

    # =========================================================================
    # PART E: PROCEDURAL vs DECLARATIVE & FORWARD vs BACKWARD (Slides 31–36)
    # =========================================================================
    # 31. Procedural vs Declarative Knowledge (Bordered A vs B Comparison)
    d.add_split(
        "Procedural vs. Declarative Knowledge",
        "PART E • KNOWLEDGE COMPARISON",
        "Declarative Knowledge (Know WHAT)",
        [
            ["Describes ", ("WHAT is true", "blue"), " — independent facts without step-by-step control."],
            ["Cooking parallel: a ", ("Nutrition Fact Card", "teal"), " ('Tomato is a fruit; Cheese adds calcium')."],
            [("High Modularity: ", "green"), "Add or remove one fact without breaking other rules."],
            ["Easier to explain, though slower at runtime due to rule search."],
        ],
        "Procedural Knowledge (Know HOW)",
        [
            ["Encodes ", ("HOW to perform steps", "amber"), " — control order sits inside the knowledge."],
            ["Cooking parallel: a ", ("Chef's Recipe", "amber"), " ('1. Knead dough, 2. Bake at 220°C')."],
            [("High Execution Speed: ", "green"), "Follows direct steps with minimal search overhead."],
            ["Harder to read, explain, or reuse in an unrelated task."],
        ],
        l_accent=ACCENT_BLUE, r_accent=AMBER, framed=True, mark="PartE",
        notes="Use the Nutrition Fact Card vs Chef Recipe contrast to make Declarative vs Procedural clear.",
    )

    # 32. Forward vs Backward Reasoning Flowchart
    add_diagram_bullets_slide(
        d,
        "Forward Reasoning vs. Backward Reasoning",
        "PART E • INFERENCE DIRECTION",
        svgs["ai_m3_fwd_bwd"],
        [
            [("Forward Reasoning (Data-Driven)", "blue"), " starts from known facts and fires matching rules toward new goals."],
            [("Backward Reasoning (Goal-Driven)", "teal"), " starts at a hypothesis and works backward to check supporting facts."],
            ["Both use the ", ("same knowledge rules", "navy"), ", differing only in search direction."],
        ],
        notes="Compare left-hand blue flow (symptoms -> flu) with right-hand teal flow (flu? -> verify fever & cough).",
    )

    # 33. Forward Reasoning (Data-Driven) Deep Dive
    d.add_split(
        "Forward Reasoning (Data-Driven) Explained",
        "PART E • FORWARD REASONING",
        "How the Match–Act Cycle Works",
        [
            [("Step 1 (Match): ", "blue"), "Find rules whose ", ("IF conditions", "blue"), " match current Working Memory facts."],
            [("Step 2 (Resolve Conflicts): ", "amber"), "Pick one winning rule using priority, specificity, or recency."],
            [("Step 3 (Act): ", "green"), "Add the rule's ", ("THEN conclusion", "green"), " to Working Memory and repeat."],
            ["Stops once the goal appears or no new conclusions can be added."],
        ],
        "Step-by-Step Medical Trace",
        [
            ["Rules: ", ("R1: Fever ∧ Cough → Flu", "navy"), "  |  ", ("R2: Flu → Rest", "navy"), "."],
            ["Initial Facts: ", ("{ Fever, Cough }", "teal"), "."],
            [("Cycle 1: ", "blue"), "R1 matches → adds ", ("Flu", "green"), " to facts."],
            [("Cycle 2: ", "blue"), "R2 matches → adds ", ("Rest", "green"), ". Best for live monitoring & planning!"],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL, framed=False,
        notes="Highlight Conflict Resolution so students understand what happens when two rules fire in the same cycle.",
    )

    # 34. Backward Reasoning (Goal-Driven) Deep Dive
    d.add_split(
        "Backward Reasoning (Goal-Driven) Explained",
        "PART E • BACKWARD REASONING",
        "Subgoal Search Algorithm",
        [
            [("Step 1: ", "red"), "Check whether the target ", ("Goal", "red"), " is already known in Working Memory."],
            [("Step 2: ", "teal"), "Otherwise, find rules whose ", ("THEN conclusion", "teal"), " matches Goal."],
            [("Step 3: ", "blue"), "Recursively prove every ", ("IF subgoal", "blue"), " (backtracking if any fails)."],
            ["Powers Prolog query execution and medical diagnostic bots!"],
        ],
        "Tracing Target Goal: 'Rest Needed?'",
        [
            ["Ask: ", ("Is 'Rest' in Facts?", "red"), " No — check rule R2 (", ("Flu → Rest", "teal"), ")."],
            ["New subgoal becomes: ", ("'Flu?'", "amber"), " — find rule R1 (", ("Fever ∧ Cough → Flu", "teal"), ")."],
            ["Check leaves: ", ("Fever in Facts (Yes)", "green"), " and ", ("Cough in Facts (Yes)", "green"), "."],
            ["Goal proved! Unrelated rules (like Allergy) are ", ("never even tested", "blue"), "!"],
        ],
        l_accent=TEAL, r_accent=NAVY, framed=False,
        notes="Show why backward chaining avoids wasting time on symptoms unrelated to the question being asked.",
    )

    # 35. Choosing Forward vs Backward vs Bidirectional (Bordered Comparison)
    d.add_split(
        "Choosing Forward vs. Backward Reasoning",
        "PART E • STRATEGY SELECTION",
        "When to Pick Forward vs. Backward",
        [
            ["Few goals & many facts → pick ", ("Backward Chaining", "teal"), " (Medical diagnosis)."],
            ["Few initial facts & open outcomes → pick ", ("Forward Chaining", "blue"), " (IoT sensors)."],
            [("Branching Factor Rule: ", "red"), "Always search from the side with ", ("smaller fan-out", "red"), "."],
            ["Backward chaining explains 'Why ask this?' naturally to users."],
        ],
        "Bidirectional Reasoning (Meet in Middle)",
        [
            ["Run ", ("Forward from facts", "blue"), " and ", ("Backward from goal", "teal"), " together."],
            ["Stop as soon as both frontiers meet at an intermediate fact."],
            ["Speech systems (like HEARSAY-II) match audio upward and grammar downward."],
            ["Reduces exponential O(bᵈ) search roughly to ", ("O(2 · b^(d/2))", "green"), "!"],
        ],
        l_accent=ACCENT_BLUE, r_accent=GREEN_NODE, framed=True,
        notes="Keep the Branching Factor Principle front and center: start from whichever end branches less.",
    )

    # 36. Interactive Python Program: Forward & Backward Chaining
    d.add_code(
        "Interactive Python: Forward & Backward Chaining",
        "PART E • PYTHON LAB DEMO",
        "chaining_engine.py  —  Data-Driven & Goal-Driven Rule Solver",
        [
            "rules = [({'fever', 'cough'}, 'flu'),",
            "         ({'flu'}, 'rest_needed'),",
            "         ({'fever', 'rash'}, 'allergy')]",
            "",
            "def forward_chain(facts):",
            "    known, changed = set(facts), True",
            "    while changed:",
            "        changed = False",
            "        for conds, concl in rules:",
            "            if conds.issubset(known) and concl not in known:",
            "                known.add(concl); changed = True",
            "    return sorted(known)",
            "",
            "def backward_chain(goal, facts):",
            "    if goal in facts: return True",
            "    return any(all(backward_chain(c, facts) for c in conds)",
            "               for conds, concl in rules if concl == goal)",
            "",
            'raw = input("Symptoms (e.g. fever, cough): ").lower().split(",")',
            "user_facts = {s.strip() for s in raw if s.strip()}",
            'goal = input("Goal to test (e.g. rest_needed): ").strip().lower()',
            'print("Forward KB :", forward_chain(user_facts))',
            'print(f"Backward({goal}) :", backward_chain(goal, user_facts))',
        ],
        "Algorithm Highlights",
        [
            [("Interactive Prompts: ", "red"), "Reads symptoms and goal directly via ", ("input()", "blue"), "."],
            [("Forward Loop: ", "teal"), "Repeats until fixpoint — adding 'flu' then 'rest_needed'."],
            [("Backward Recursion: ", "green"), "Evaluates only rules concluding ", ("goal", "green"), "."],
        ],
        "Symptoms: fever, cough\nGoal: rest_needed\nForward KB : ['cough', 'fever', 'flu', 'rest_needed']\nBackward(rest_needed) : True",
        code_pt=11.4,
        notes="Encourage students to test `fever, rash` -> `allergy` vs `fever, cough` -> `rest_needed`.",
    )

    # =========================================================================
    # PART F: SYMBOLIC REASONING UNDER UNCERTAINTY & EXAM PREP (Slides 37–42)
    # =========================================================================
    # 37. Symbolic Reasoning Under Uncertainty: Default Beliefs
    d.add_split(
        "Symbolic Reasoning Under Uncertainty",
        "PART F • SYMBOLIC UNCERTAINTY",
        "Why Classical Logic Breaks With Exceptions",
        [
            ["Suppose you learn: ", ("'Tweety is a bird.'", "blue"), " Naturally you assume ", ("Tweety can fly", "green"), "."],
            ["Later a new fact arrives: ", ("'Tweety is a Penguin!'", "red"), " Penguins cannot fly."],
            ["Classical logic ", ("cannot erase older conclusions", "red"), " and crashes into contradiction."],
            ["Real agents need ", ("defeasible assumptions", "teal"), " that update cleanly when facts change."],
        ],
        "Three Sources of Real-World Uncertainty",
        [
            [("1. Incomplete Information: ", "blue"), "Agents rarely see every sensor detail up front."],
            [("2. Changing Environments: ", "amber"), "Moving robots or traffic rules alter current world state."],
            [("3. Everyday Exceptions: ", "teal"), "'Birds fly' holds by default — except penguins & ostriches!"],
            [("Solution: ", "green"), "Use ", ("Non-Monotonic Reasoning (NMR)", "green"), " instead of rigid static rules."],
        ],
        l_accent=HL_RED, r_accent=TEAL, framed=False, mark="PartF",
        notes="Introduce Non-Monotonic Reasoning naturally with the Tweety Penguin exception.",
    )

    # 38. Monotonic Logic vs Non-Monotonic Reasoning (Bordered A vs B Comparison)
    d.add_split(
        "Monotonic Logic vs. Non-Monotonic Reasoning",
        "PART F • MONOTONIC VS NMR",
        "Classical Monotonic Logic",
        [
            [("Subset Rule: ", "blue"), "If ", ("KB1 ⊆ KB2", "blue"), ", then ", ("Conclusions(KB1) ⊆ Conclusions(KB2)", "blue"), "."],
            ["Adding new axioms can ", ("ONLY grow", "navy"), " the set of provable truths."],
            ["Never deletes an earlier derived conclusion."],
            ["Works well in pure mathematics, but ", ("fails on changing real-world facts", "red"), "."],
        ],
        "Non-Monotonic Reasoning (NMR)",
        [
            ["Adding a new fact CAN ", ("retract (shrink)", "red"), " earlier conclusions cleanly!"],
            ["Supports ", ("tentative default beliefs", "teal"), " held unless contradicted."],
            ["Learning ", ("Penguin(Tweety)", "amber"), " withdraws Flies(Tweety) without breaking the KB."],
            ["Crucial for autonomous driving, legal rules, and common sense."],
        ],
        l_accent=NAVY, r_accent=TEAL, framed=True,
        notes="Point out the formal KB1 <= KB2 property explicitly as examiners expect it in theory answers.",
    )

    # 39. Default Logic (Reiter) & Closed-World Assumption (CWA)
    d.add_split(
        "Default Logic (Reiter) & Closed-World Assumption",
        "PART F • LOGICS FOR NMR",
        "Reiter's Default Logic",
        [
            [("Rule Form: ", "red"), ("( A  :  M B )  /  C", "red")],
            ["Read as: if ", ("Prerequisite A", "blue"), " is known and ", ("B is consistent", "teal"), ", infer ", ("C", "green"), "."],
            ["Tweety Rule: ", ("( Bird(x) : M Flies(x) ) / Flies(x)", "navy"), "."],
            ["Once ¬Flies(Tweety) arrives, ", ("M Flies(x)", "amber"), " fails consistency and retracts cleanly."],
        ],
        "Closed-World Assumption (CWA)",
        [
            [("Core Idea: ", "teal"), "If fact P is ", ("NOT stored in the KB", "red"), ", assume ", ("¬P is TRUE", "red"), "!"],
            ["Everyday Example: checking a railway departure board — unlisted trains do NOT run."],
            ["Avoids storing millions of explicit negative facts like ", ("¬Flight(Surat, Tokyo)", "blue"), "."],
            ["Powers ", ("SQL databases", "green"), " and Prolog's ", ("Negation as Failure (not/1)", "green"), "."],
        ],
        l_accent=ACCENT_BLUE, r_accent=AMBER, framed=False,
        notes="Cover both Reiter Default Logic syntax and CWA clearly with the railway/flight board example.",
    )

    # 40. Circumscription & Truth Maintenance Systems (TMS)
    add_diagram_bullets_slide(
        d,
        "Circumscription & Truth Maintenance Systems (TMS)",
        "PART F • LOGICS FOR NMR",
        svgs["ai_m3_nmr_tms"],
        [
            [("Circumscription (McCarthy)", "blue"), " minimizes ", ("Abnormal(x)", "red"), " predicates so only known exceptions lose defaults."],
            [("JTMS", "teal"), " maintains one consistent world using ", ("IN-lists (support)", "green"), " and ", ("OUT-lists (defeaters)", "red"), " per belief."],
            [("ATMS", "amber"), " tracks multiple assumption sets together so switching hypotheses needs zero backtracking."],
        ],
        notes="Walk through the two-panel diagram: timeline update on the left and JTMS IN/OUT dependency node on the right.",
    )

    # 41. University Exam Practice & Quick Formula Review
    d.add_split(
        "Important University Exam Questions (2M & 5M)",
        "PART F • EXAM & VIVA PREP",
        "Short Questions & Key Formulas (2 Marks)",
        [
            [("1.", "blue"), " Define Forward and Backward Mapping in Knowledge Representation."],
            [("2.", "blue"), " State the 4 desirable properties of any KR system."],
            [("3.", "blue"), " Skolemize ", ("∀x ∃y ∀z P(x, y, z)", "teal"), " → replace ∃y with ", ("f(x)", "green"), " (preceding ∀x only!)."],
            [("4.", "blue"), " Write Reiter Default rule syntax and explain Closed-World Assumption (CWA)."],
        ],
        "Descriptive Questions (5 Marks Each)",
        [
            [("1.", "green"), " Convert Marcus axioms to CNF and prove Hate(Marcus, Caesar) via Resolution."],
            [("2.", "green"), " Explain Semantic Networks, Nixon Diamond conflict & Partitioned Nets."],
            [("3.", "green"), " Compare Procedural vs. Declarative Knowledge and Forward vs. Backward Reasoning."],
            [("4.", "green"), " Explain Non-Monotonic Reasoning and contrast JTMS vs. ATMS with examples."],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL, framed=False, size_pt=17.6,
        notes="Highlight Q3 Skolemization order (f depends ONLY on preceding universal quantifiers!) as a classic exam question.",
    )

    # 42. Thank You Slide
    d.add_thank_you(
        "MODULE 3 COMPLETE",
        "Next Module: Introduction to Prolog Programming (Module 4)",
        notes="Wrap up Knowledge Representation and preview how Module 4 turns FOPL directly into Prolog programs.",
    )

    d.save()


def build_notes_pdf(svgs: dict[str, str]):
    """Generate clean, self-contained A4 Study Notes PDF matching SEML4212 Module 3 style."""
    os.makedirs(os.path.dirname(OUT_NOTES_PDF), exist_ok=True)
    sections = [
        {
            "badge": "PART A • FOUNDATIONS",
            "title": "Representations, Mappings & Approaches to KR",
            "body": [
                "Knowledge Representation (KR) encodes facts, rules, and object relationships into symbols so an Inference Engine can reason automatically. An intelligent agent maps external real-world facts into internal symbols (Forward Mapping), applies logical deduction, and decodes results back into plain human facts (Backward Mapping).",
                "Rich and Knight identify four approaches to KR: Simple Relational (flat database tables), Inheritable (IS-A hierarchies in Semantic Nets and Frames), Inferential (formal Predicate Logic), and Procedural (executable IF-THEN routines). Any KR design balances four properties: Representational Adequacy, Inferential Adequacy, Inferential Efficiency, and Acquisitional Efficiency.",
            ],
            "diagram": svgs["ai_m3_rep_map"],
            "extra_diagram": svgs["ai_m3_four_props"],
        },
        {
            "badge": "PART B • LOGIC",
            "title": "Propositional Logic (PL) & First-Order Predicate Logic (FOPL)",
            "body": [
                "Propositional Logic represents declarative sentences using atomic letters (P, Q) joined by five connectives: Negation (¬), Conjunction (∧), Disjunction (∨), Implication (→), and Biconditional (↔). Implication P → Q is equivalent to ¬P ∨ Q and is False ONLY when P is True and Q is False.",
                "Because Propositional Logic cannot express internal relations or generalize across many objects, AI uses First-Order Predicate Logic (FOPL) built from Terms (constants, variables, functions), Predicates, Universal quantifiers (∀ paired with →), and Existential quantifiers (∃ paired with ∧). Computable predicates evaluate arithmetic relations directly at runtime.",
            ],
            "formula": "P → Q ≡ ¬P ∨ Q   |   ¬∀x P(x) ≡ ∃x ¬P(x)   |   ¬∃x P(x) ≡ ∀x ¬P(x)   |   Modus Ponens: (P ∧ (P → Q)) ⊢ Q",
            "diagram": svgs["ai_m3_pl_vs_fol"],
            "table": {
                "headers": ["P", "Q", "P ∧ Q", "P ∨ Q", "P → Q (¬P ∨ Q)", "P ↔ Q"],
                "rows": [
                    ["T", "T", "T", "T", "T", "T"],
                    ["T", "F", "F", "T", "F (Only False)", "F"],
                    ["F", "T", "F", "T", "T", "F"],
                    ["F", "F", "F", "F", "T", "T"],
                ],
            },
        },
        {
            "badge": "PART C • RESOLUTION",
            "title": "Clausal Form (CNF), Unification & Resolution Proof",
            "body": [
                "Resolution proves theorems by contradiction (refutation). Every Knowledge Base formula is converted via a 9-step pipeline into flat disjunctive clauses (CNF), the target Goal is negated (¬Goal) and added to the clauses, and pairs containing complementary literals are resolved until hitting the Empty Clause (NIL / {}).",
                "During Step 5 (Skolemization), an existentially quantified variable ∃y becomes a fresh constant S1 if no ∀ precedes it, or a Skolem function f(x) of all preceding universal variables. In FOPL Resolution, Unification finds the Most General Unifier (MGU) while enforcing the Occurs Check so variable x never binds inside f(x).",
            ],
            "diagram": svgs["ai_m3_cnf_flow"],
            "extra_diagram": svgs["ai_m3_resolution_tree"],
            "code": {
                "title": "Interactive Python: FOPL Unifier with Occurs Check",
                "body": (
                    "def occurs(var, term):\n"
                    "    if var == term: return True\n"
                    "    if isinstance(term, tuple): return any(occurs(var, x) for x in term[1:])\n"
                    "    return False\n\n"
                    "def unify(x, y, sub=None):\n"
                    "    sub = {} if sub is None else sub\n"
                    "    if x == y: return sub\n"
                    "    if isinstance(x, str) and x.islower():\n"
                    "        return 'FAIL' if occurs(x, y) else {**sub, x: y}\n"
                    "    if isinstance(x, tuple) and isinstance(y, tuple) and x[0] == y[0] and len(x) == len(y):\n"
                    "        for a, b in zip(x[1:], y[1:]): sub = unify(a, b, sub)\n"
                    "        return sub\n"
                    "    return 'FAIL'\n"
                    "print('MGU:', unify(('hates', 'x', 'Caesar'), ('hates', 'Marcus', 'Caesar')))"
                ),
                "output": "MGU: {'x': 'Marcus'}",
            },
        },
        {
            "badge": "PART D • STRUCTURED KR",
            "title": "Semantic Networks & Frame-Based Knowledge",
            "body": [
                "Semantic Networks organize knowledge as labeled graph nodes connected by directed links such as IS-A and INSTANCE. Child nodes inherit parent defaults automatically unless overridden locally (for example, Penguin IS-A Bird overrides CanFly = NO). Partitioned Semantic Networks wrap subgraphs inside nested scope spaces to represent ∀ and ∃ cleanly.",
                "Marvin Minsky's Frames structure object knowledge similarly to OOP classes using Slots, Fillers, Default Facets, and attached Procedural Demons (IF-NEEDED on empty reads, IF-ADDED on inserts, IF-REMOVED on deletes).",
            ],
            "diagram": svgs["ai_m3_semantic_net"],
            "extra_diagram": svgs["ai_m3_frame_struct"],
            "table": {
                "headers": ["Dimension", "Semantic Network", "Frame System", "Predicate Logic (FOPL)"],
                "rows": [
                    ["Basic Unit", "Labeled Nodes & Edges", "Class/Instance Frame + Slots", "Predicates, Terms & Quantifiers"],
                    ["Inheritance", "IS-A / INSTANCE traversal", "Superclass Slots + Overrides", "Explicit ∀x A(x) → B(x) rules"],
                    ["Procedural Code", "Minimal (external code)", "IF-NEEDED / IF-ADDED Demons", "Weak unless Prolog extensions"],
                    ["Quantifiers", "Needs Partitioned Nets", "Limited in class slots", "Native & Complete"],
                ],
            },
        },
        {
            "badge": "PART E & F • REASONING & NMR",
            "title": "Procedural vs. Declarative, Chaining & Non-Monotonic Reasoning",
            "body": [
                "Declarative knowledge describes WHAT is true (modular and easy to explain), whereas Procedural knowledge encodes HOW to run steps (very fast). Inference operates either via Forward Reasoning (data-driven Match-Resolve-Act from facts to conclusions) or Backward Reasoning (goal-driven subgoal verification back to facts). Always search from the side with the smaller branching factor.",
                "Classical logic is monotonic (KB1 ⊆ KB2 preserves all conclusions) and fails when exceptions occur. Non-Monotonic Reasoning (NMR) lets agents hold tentative defaults and retract invalidated beliefs cleanly when new exceptions arrive (e.g., Tweety is a Penguin). Formal tools include Reiter Default Logic ((A : M B) / C), Closed-World Assumption (CWA), McCarthy Circumscription, and Truth Maintenance Systems (JTMS single context IN/OUT lists vs. ATMS multi-context assumption labels).",
            ],
            "formula": "Reiter Default: (A : M B) / C   |   Monotonicity Broken: Bird(Tweety) ⊢ Flies(Tweety), +Penguin(Tweety) ⇒ Retract Flies",
            "diagram": svgs["ai_m3_fwd_bwd"],
            "extra_diagram": svgs["ai_m3_nmr_tms"],
            "code": {
                "title": "Interactive Python: Forward & Backward Chaining Engine",
                "body": (
                    "rules = [({'fever', 'cough'}, 'flu'), ({'flu'}, 'rest_needed')]\n"
                    "facts = {'fever', 'cough'}\n"
                    "def backward_chain(goal, facts):\n"
                    "    if goal in facts: return True\n"
                    "    return any(all(backward_chain(c, facts) for c in conds)\n"
                    "               for conds, concl in rules if concl == goal)\n"
                    "print('Backward(rest_needed):', backward_chain('rest_needed', facts))"
                ),
                "output": "Backward(rest_needed): True",
            },
        },
    ]

    qa = [
        ("2M-1: State the difference between Forward Mapping and Backward Mapping.",
         "Forward Mapping converts external real-world facts into internal AI symbols; Backward Mapping decodes derived internal symbols back into human-meaningful conclusions."),
        ("2M-2: Why must ∀x Student(x) → Smart(x) use → instead of ∧?",
         "Using ∧ asserts that every object in the universe (cars, rocks, students) is a student, which is false!"),
        ("2M-3: How do you Skolemize ∀x ∃y ∀z P(x, y, z)?",
         "Replace ∃y with Skolem function f(x) depending ONLY on the preceding universal variable ∀x (not ∀z): ∀x ∀z P(x, f(x), z)."),
        ("2M-4: Distinguish JTMS and ATMS in one sentence.",
         "JTMS tracks one consistent worldview using IN/OUT lists for fast dependency backtracking, whereas ATMS labels facts with multiple assumption sets simultaneously."),
        ("5M-1: Convert Marcus rule ∀x Roman(x) → LoyalTo(x,Caesar) ∨ Hate(x,Caesar) into CNF.",
         "Eliminate →: ∀x ¬Roman(x) ∨ LoyalTo(x,Caesar) ∨ Hate(x,Caesar). Drop ∀: ¬Roman(x) ∨ LoyalTo(x,Caesar) ∨ Hate(x,Caesar)."),
        ("5M-2: Contrast Forward Reasoning vs. Backward Reasoning with suitable applications.",
         "Forward starts from data/sensors to infer consequences (monitoring, planning); Backward starts from a goal hypothesis to verify supporting facts (Prolog, medical diagnosis)."),
    ]

    toc_html = "".join(
        f'<a href="#sec{i+1}" class="toc-item"><span class="toc-n">{i+1}</span> {_html.escape(s["title"])}</a>'
        for i, s in enumerate(sections)
    )
    sec_html = ""
    for i, s in enumerate(sections, start=1):
        paras = "".join(f"<p>{_html.escape(p)}</p>" for p in s["body"])
        formula_html = f'<div class="formula-box"><strong>Key Rules &amp; Formulas:</strong> {_html.escape(s["formula"])}</div>' if s.get("formula") else ""
        tbl_html = ""
        if s.get("table"):
            t = s["table"]
            ths = "".join(f"<th>{_html.escape(str(h))}</th>" for h in t["headers"])
            trs = "".join("<tr>" + "".join(f"<td>{_html.escape(str(c))}</td>" for c in row) + "</tr>" for row in t["rows"])
            tbl_html = f'<table class="tbl"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>'
        diag_html = f'<div class="diag-box"><img src="{_uri(s["diagram"])}" alt="Diagram"/></div>' if s.get("diagram") else ""
        extra_diag_html = f'<div class="diag-box"><img src="{_uri(s["extra_diagram"])}" alt="Diagram 2"/></div>' if s.get("extra_diagram") else ""
        code_html = ""
        if s.get("code"):
            cd = s["code"]
            code_html = f'''
            <div class="code-card">
              <div class="code-hdr">{_html.escape(cd["title"])}</div>
              <pre>{_html.escape(cd["body"])}</pre>
              <div class="code-out"><strong>Verified Output:</strong> {_html.escape(cd["output"])}</div>
            </div>'''
        sec_html += f'''
        <section id="sec{i}" class="sec-card">
          <div class="sec-hdr">
            <span class="sec-badge">{_html.escape(s["badge"])}</span>
            <h2>{i}. {_html.escape(s["title"])}</h2>
          </div>
          {paras}
          {formula_html}{diag_html}{extra_diag_html}{tbl_html}{code_html}
        </section>'''

    qa_html = "".join(
        f'<div class="q-item"><div class="q-q">Q{qi}. {_html.escape(q)}</div><div class="q-a"><strong>Answer:</strong> {_html.escape(a)}</div></div>'
        for qi, (q, a) in enumerate(qa, start=1)
    )

    doc_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<style>
  @page {{ size: A4; margin: 17mm 14mm 17mm 14mm; }}
  * {{ box-sizing: border-box; font-family: Cambria, Georgia, serif; }}
  body {{ margin: 0; color: #1e293b; font-size: 10.3pt; line-height: 1.44; }}
  .hero {{ background: linear-gradient(135deg, #0f294a 0%, #0d7377 100%); color: #fff; padding: 16px 20px; border-radius: 10px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }}
  .hero h1 {{ margin: 2px 0 4px 0; font-size: 18.5pt; color: #fff; }}
  .hero .sub {{ color: #ccfbf1; font-size: 10.0pt; }}
  .hero .meta {{ color: #fde68a; font-size: 9.0pt; margin-top: 6px; font-weight: bold; }}
  .hero img.logo {{ height: 46px; background: #fff; padding: 4px 8px; border-radius: 6px; }}
  .toc-box {{ border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 10px 14px; background: #f8fafc; margin-bottom: 12px; }}
  .toc-title {{ font-size: 11.8pt; font-weight: bold; color: #0f294a; margin-bottom: 6px; border-bottom: 2px solid #0d7377; padding-bottom: 3px; }}
  .toc-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 5px 14px; }}
  .toc-item {{ text-decoration: none; color: #0f294a; font-size: 9.3pt; font-weight: bold; display: block; }}
  .toc-n {{ display: inline-block; width: 17px; height: 17px; line-height: 17px; text-align: center; background: #0d7377; color: #fff; border-radius: 50%; font-size: 8pt; margin-right: 4px; }}
  .sec-card {{ border: 1.4px solid #cbd5e1; border-radius: 9px; padding: 11px 14px; margin-bottom: 12px; }}
  .sec-hdr {{ display: flex; align-items: center; gap: 8px; border-bottom: 1.5px solid #e2e8f0; padding-bottom: 5px; margin-bottom: 8px; page-break-after: avoid; break-after: avoid; }}
  .sec-badge {{ background: #0f294a; color: #fff; font-size: 7.7pt; font-weight: bold; padding: 2px 8px; border-radius: 999px; }}
  .sec-hdr h2 {{ margin: 0; font-size: 12.2pt; color: #0f294a; }}
  p {{ margin: 0 0 6.5px 0; text-align: justify; }}
  .formula-box {{ background: #eef2ff; border-left: 4px solid #0369a1; padding: 6px 10px; border-radius: 5px; margin: 6px 0; color: #0f294a; font-size: 9.5pt; }}
  .diag-box {{ text-align: center; margin: 7px 0; border: 1.2px solid #cbd5e1; border-radius: 8px; padding: 5px; background: transparent; page-break-inside: avoid; }}
  .diag-box img {{ max-width: 96%; max-height: 205px; object-fit: contain; }}
  .tbl {{ width: 100%; border-collapse: collapse; margin: 7px 0; font-size: 9.1pt; page-break-inside: avoid; }}
  .tbl th {{ background: #0f294a; color: #fff; padding: 5px 7px; text-align: left; border: 1px solid #cbd5e1; }}
  .tbl td {{ padding: 5px 7px; border: 1px solid #cbd5e1; vertical-align: top; }}
  .tbl tr:nth-child(even) td {{ background: #f8fafc; }}
  .code-card {{ border: 1.5px solid #0d7377; border-radius: 8px; overflow: hidden; margin-top: 7px; page-break-inside: avoid; }}
  .code-hdr {{ background: #0f294a; color: #5eead4; font-weight: bold; padding: 5px 10px; font-size: 9.1pt; }}
  pre {{ margin: 0; padding: 8px 10px; background: #f8fafc; font-size: 8.5pt; line-height: 1.3; white-space: pre-wrap; color: #0f294a; }}
  .code-out {{ background: #dcfce7; padding: 5px 10px; border-top: 1px solid #cbd5e1; font-size: 8.7pt; color: #15803d; }}
  .qa-box {{ border: 1.5px solid #0f294a; border-radius: 9px; padding: 11px 14px; page-break-inside: avoid; }}
  .qa-title {{ font-size: 12.6pt; font-weight: bold; color: #c41414; margin-bottom: 8px; border-bottom: 2px solid #c41414; padding-bottom: 4px; }}
  .q-item {{ margin-bottom: 7px; padding-bottom: 6px; border-bottom: 1px dashed #cbd5e1; }}
  .q-q {{ font-weight: bold; color: #0f294a; }}
  .q-a {{ color: #15803d; margin-top: 2px; }}
</style></head><body>
  <div class="hero">
    <div>
      <div style="font-size:8.6pt;letter-spacing:1.2px;color:#5eead4;font-weight:bold;">SECE4221 • ARTIFICIAL INTELLIGENCE • MODULE 3 STUDY NOTES</div>
      <h1>Knowledge Representation — Study Notes</h1>
      <div class="sub">Mappings, KR Approaches, PL &amp; FOPL, CNF Resolution, Semantic Nets, Frames, Chaining &amp; Non-Monotonic Logic</div>
      <div class="meta">Prepared by: Mr. Rajkumar Sharma &nbsp;|&nbsp; School of Engineering, P P Savani University &nbsp;|&nbsp; 09 Hrs • 20% Weightage • CO2</div>
    </div>
    <img class="logo" src="{_uri(os.path.join(ROOT, 'soelogo.png'))}" alt="SOE"/>
  </div>
  <div class="toc-box">
    <div class="toc-title">Table of Contents (Clickable Navigation)</div>
    <div class="toc-grid">{toc_html}</div>
  </div>
  {sec_html}
  <div class="qa-box">
    <div class="qa-title">Examination Practice: Short Questions &amp; Solved Answers</div>
    {qa_html}
  </div>
</body></html>"""

    html_p = os.path.join(TEMP_DIR, "_notes_ai_m3.html")
    raw_pdf = os.path.join(TEMP_DIR, "_notes_ai_m3_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(doc_html)

    chrome = _find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
         f"--print-to-pdf={raw_pdf}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    wm_path = prepare_faint_watermark(
        os.path.join(ROOT, "watermark.png"),
        os.path.join(TEMP_DIR, "watermark_notes_faint.png"),
        0.07,
    )
    cambria_ttf = r"C:\Windows\Fonts\cambria.ttf"
    use_ttf = os.path.exists(cambria_ttf)
    doc = fitz.open(raw_pdf)
    tot = len(doc)
    for pi, page in enumerate(doc, start=1):
        pw, ph = page.rect.width, page.rect.height
        if os.path.exists(wm_path):
            w_rect = fitz.Rect((pw - 260) / 2, (ph - 238) / 2, (pw + 260) / 2, (ph + 238) / 2)
            page.insert_image(w_rect, filename=wm_path, overlay=False)
        fn = "CambriaCustom" if use_ttf else "Times-Roman"
        ff = cambria_ttf if use_ttf else None
        page.draw_line(fitz.Point(36, 26), fitz.Point(pw - 36, 26), color=(0.80, 0.84, 0.88), width=0.6)
        page.insert_text(fitz.Point(36, 22), "SECE4221 – Artificial Intelligence", fontsize=8.0, fontname=fn, fontfile=ff, color=(0.06, 0.16, 0.29))
        page.insert_text(fitz.Point(pw - 135, 22), "Module 3 • Study Notes", fontsize=8.0, fontname=fn, fontfile=ff, color=(0.05, 0.45, 0.47))
        page.draw_line(fitz.Point(36, ph - 28), fitz.Point(pw - 36, ph - 28), color=(0.80, 0.84, 0.88), width=0.6)
        page.insert_text(fitz.Point(36, ph - 16), "RKS | School of Engineering, PPSU", fontsize=8.0, fontname=fn, fontfile=ff, color=(0.28, 0.33, 0.41))
        page.insert_text(fitz.Point(pw - 78, ph - 16), f"Page {pi} of {tot}", fontsize=8.0, fontname=fn, fontfile=ff, color=(0.06, 0.16, 0.29))
    os.makedirs(os.path.dirname(OUT_NOTES_PDF), exist_ok=True)
    doc.save(OUT_NOTES_PDF)
    doc.close()
    for p in (html_p, raw_pdf):
        if os.path.exists(p):
            os.remove(p)
    print(f"Saved AI MOD-03 Notes PDF ({tot} A4 pages) -> {OUT_NOTES_PDF}")


def main():
    svgs = generate_ai_m3_svgs(ROOT)
    build_slides(svgs)
    build_notes_pdf(svgs)


if __name__ == "__main__":
    main()
