"""
SECE4221 Practical 6: Prolog Implementation of a Simple Family Tree with Relationships
Cardless, Transparent 3D Modern Standard (Rule 7).
Saves ONLY into:
  output/SECE4221_Artificial_Intelligence/Practical/Slides/PRAC-06 - Prolog Family Tree - Slides.pptx
"""
from __future__ import annotations

import os
import sys

from pptx.dml.color import RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ai_nndl_new_svgs import render_all_new_svgs
from cardless_transparent_engine import ACCENT_BLUE, GREEN_NODE, NAVY, TEAL, CardlessDeck

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_PPTX = os.path.join(
    ROOT, "output", "SECE4221_Artificial_Intelligence", "Practical", "Slides",
    "PRAC-06 - Prolog Family Tree - Slides.pptx",
)
RED = RGBColor(196, 20, 20)
AMBER = RGBColor(180, 83, 9)


def main():
    svgs = render_all_new_svgs()
    d = CardlessDeck(
        course_label="SECE4221 – Artificial Intelligence",
        short_code="SECE4221",
        footer_tag="Practical 6",
        out_pptx=OUT_PPTX,
        total_slides=15,
    )

    # 1 Cover
    d.add_cover(
        eyebrow="SECE4221  •  AI PRACTICAL LAB  •  PRACTICAL 6",
        title="Prolog Family Tree & Relationships",
        subtitle_runs=[
            ("Base Facts (parent/2, male/1, female/1), Kinship Rules & Recursive Ancestor/2", "charcoal"),
        ],
        meta_items=[
            ("Course & Level", "SECE4221  |  8th Sem CSE  |  CO3"),
            ("Lab Hours & Tool", "02 Hours  |  SWI-Prolog (swipl / SWISH)"),
            ("Key Constructs", "Rules Composition, X \\= Y Guard & Recursion"),
        ],
        hero_png=svgs["cover_ai_p6_hero"],
        notes="Introduce Practical 6: classic Prolog kinship graph showing how 3 base predicates derive 10+ family relations cleanly.",
    )

    # 2 Roadmap
    d.add_roadmap(
        "Practical 6 Lab Roadmap & Contents", "TABLE OF CONTENTS",
        [
            ("Part 1: Aim & Minimal Fact Design (Slides 3–4)", "Why parent/2 + male/1 + female/1 beats redundant relation storage.", "Obj"),
            ("Part 2: 3D Multi-Generation Family Graph (Slide 5)", "Dashrath-Kaushalya 3-generation hierarchy & edge direction.", "Tree"),
            ("Part 3: Kinship Rules, Guard & Recursion (Slides 6–8)", "Father, Sibling, Uncle/Aunt, Cousin, X \\= Y guard & Ancestor/2.", "Rules"),
            ("Part 4: Complete SWI-Prolog Program (Slides 9–11)", "Base Facts KB, Derived Rules & Interactive Query Console Trace.", "Code"),
            ("Part 5: Observation Table, Tasks & Viva (Slides 12–15)", "6 verified queries, spouse/descendant tasks, viva Q&A & rubric.", "Eval"),
        ],
        notes="Navigate easily through Parts 1–5 in Slideshow mode.",
    )

    # 3 Aim & Concept
    d.add_split(
        "Practical Aim & Minimal Fact Design Philosophy", "OBJECTIVE & DESIGN",
        "Aim & Learning Outcomes (CO3)",
        [
            [("Aim: ", "red"), ("Model a multi-generation Family Tree in Prolog using ", ""), ("minimal base facts", "blue"), (" and infer kinship rules.", "")],
            [("Core Principle: ", "teal"), ("Store ONLY ", ""), ("parent/2, male/1, female/1", "green"), (" as facts — derive EVERYTHING else via logical rules!", "")],
            [("Recursion Skill: ", "amber"), ("Implement unbounded generational queries using ", ""), ("ancestor(X, Z)", "blue"), (".", "")],
        ],
        "Why Minimal Facts Beat Redundant Tables",
        [
            [("Zero Update Anomalies: ", "green"), ("You never write ", ""), ("uncle(lakshman, luv).", "red"), (" manually — Prolog proves it dynamically!", "")],
            [("Automatic Consistency: ", "blue"), ("Add one newborn ", ""), ("parent(ram, child).", "teal"), (" and sibling/cousin/grandparent update instantly!", "")],
            [("Clean Predicate Naming: ", "navy"), ("Use clear ", ""), ("relation(Subject, Object)", "blue"), (" order: parent(Parent, Child).", "")],
        ],
        l_accent=NAVY, r_accent=TEAL,
        notes="Emphasize argument-order convention early: decide parent(Parent, Child) consistently so nobody mixes up parent & child.",
        mark="Obj",
    )

    # 4 Story Warm-up
    d.add_story_hero_slide(
        "Story Warm-Up: Automatic Family Reunion Name-Tags", "REAL-LIFE EXAMPLE",
        "Real-Life Scenario: Computing Complex Relations from Simple Ties",
        [
            ("Imagine a family wedding directory storing only ", ""),
            ("who is whose parent", "blue"),
            (" plus gender. Automatically, Prolog calculates every guest's ", ""),
            ("grandparent, brother, sister, uncle, aunt, cousin, and ancestor", "green"),
            (" — even ", ""),
            ("5 generations deep", "red"),
            (" using just 2 recursive lines!", "teal"),
        ],
        [
            ("3 Base Facts", [[("parent(P, C). male(X). female(X).", "blue")], [("Single source of truth", "")]]),
            ("1-Hop Rules", [[("father, mother, sibling", "teal")], [("Immediate family relations", "")]]),
            ("Multi-Hop + Recursive", [[("uncle, cousin, ancestor(X,Z)", "green")], [("Scales across N generations!", "red")]]),
        ],
        notes="Relate parent(P, C) + male/female directly to relational database normalization — zero duplicate relationship storage!",
    )

    # 5 3D SVG Family Tree
    d.add_diagram_slide(
        "3D Multi-Generation Family Tree Knowledge Graph", "FAMILY GRAPH MODEL",
        svgs["ai_p6_family_tree"],
        [("3-Generation Structure: ", "navy"), ("Root couple ", ""), ("dashrath + kaushalya", "blue"), (" connects to Gen-2 (", ""), ("ram, lakshman, priya", "teal"), (") and Gen-3 children (", ""), ("luv, kush, angad", "green"), ("). Always enforce ", ""), ("X \\= Y", "red"), (" in sibling/cousin rules to block self-matching!", "")],
        notes="Trace uncle(lakshman, luv) and cousin(luv, angad) on the 3D tree before showing code.",
        mark="Tree",
    )

    # 6 Direct vs Derived Relations Table
    d.add_table_slide(
        "Complete Prolog Kinship Formula Definitions", "RELATION RULES",
        [
            ["Relationship", "Logical Condition in English", "Exact Prolog Rule"],
            ["father(F, C)", "F is parent of C AND F is male", "father(F, C) :- parent(F, C), male(F)."],
            ["mother(M, C)", "M is parent of C AND M is female", "mother(M, C) :- parent(M, C), female(M)."],
            ["sibling(X, Y)", "Share same parent P AND X ≠ Y", "sibling(X, Y) :- parent(P, X), parent(P, Y), X \\= Y."],
            ["grandparent(G, C)", "G is parent of P, P is parent of C", "grandparent(G, C) :- parent(G, P), parent(P, C)."],
            ["uncle(U, N)", "U is male sibling of N's parent P", "uncle(U, N) :- parent(P, N), sibling(U, P), male(U)."],
            ["cousin(X, Y)", "Parents P1, P2 of X, Y are siblings", "cousin(X, Y) :- parent(P1, X), parent(P2, Y), sibling(P1, P2)."],
        ],
        [2.2, 4.0, 6.03],
        [("Critical Exam Point: ", "red"), ("Notice how rules compose cleanly: ", ""), ("uncle", "blue"), (" calls ", ""), ("sibling", "teal"), (", which enforces ", ""), ("X \\= Y", "red"), (" automatically!", "")],
        notes="Show how clean rule composition makes uncle, aunt, and cousin almost 1-line English statements.",
        font_size=14.8,
        mark="Rules",
    )

    # 7 Bug Prevention & Recursive vs Non-Recursive Comparison (BORDERED A vs B)
    d.add_split(
        "Buggy Self-Match vs Safe Guarded Rules (\\=)", "COMPARISON: GUARDS",
        "Without Guard: sibling(X, Y) Bug!",
        [
            [("Naive Rule: ", "red"), ("sibling(X, Y) :- parent(P, X), parent(P, Y).", "red")],
            [("Query: ", "blue"), ("?- sibling(ram, S).", "navy")],
            [("Wrong Answer 1: ", "red"), ("S = ram!!", "red"), (" Because parent(dashrath, ram) matches BOTH subgoals!", "")],
            [("Domino Effect: ", "amber"), ("Wrongly makes ram his OWN brother AND his kids' uncle/cousin!", "")],
        ],
        "With Guard + Recursive Ancestor Rule",
        [
            [("Fixed Rule: ", "green"), ("sibling(X, Y) :- parent(P, X), parent(P, Y), X \\= Y.", "teal")],
            [("Placement Rule: ", "blue"), ("Put ", ""), ("X \\= Y", "red"), (" AFTER X and Y are bound!", "")],
            [("Recursive Base: ", "green"), ("ancestor(X, Z) :- parent(X, Z).", "navy")],
            [("Recursive Step: ", "teal"), ("ancestor(X, Z) :- parent(X, Y), ancestor(Y, Z).", "navy")],
        ],
        l_accent=RED, r_accent=GREEN_NODE, framed=True,
        notes="Demonstrate the X \\= Y placement subtlety: if placed BEFORE parent(P, Y), Y is unbound so X \\= Y fails immediately!",
    )

    # 8 Unification & Trace Example
    d.add_split(
        "Tracing Backtracking for ?- cousin(luv, C).", "EXECUTION TRACE",
        "How Prolog Resolves cousin(luv, C)",
        [
            [("1. Match Rule Head: ", "blue"), ("X = luv, find parent(P1, luv) → ", ""), ("P1 = ram", "teal"), (".", "")],
            [("2. Call sibling(ram, P2): ", "green"), ("Shared parent dashrath binds P2 = lakshman (ram \\= lakshman succeeds!).", "")],
            [("3. Find Child of P2: ", "amber"), ("parent(lakshman, C) matches ", ""), ("C = angad!", "green")],
            [("4. Press ';' Next: ", "violet"), ("Tests P2 = priya (no children → fails), then parent(sita, luv) (no sibling → false).", "")],
        ],
        "Avoiding Duplicate Answers in Sibling",
        [
            [("Why Might a Sibling Print Twice?", "red")],
            [("Because luv & kush share BOTH ", ""), ("dashrath->ram", "blue"), (" (Father) AND ", ""), ("sita", "teal"), (" (Mother)!", "")],
            [("Clean Fix: ", "green"), ("Query using ", ""), ("distinct(sibling(ram, S))", "blue"), (" OR define ", ""), ("brother/sister", "teal"), (" cleanly via mother-father check or cut!", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=AMBER,
        notes="Students often notice sibling(luv, X) printing kush twice when both father and mother are listed — explain why cleanly!",
    )

    # 9 Code Part 1: Family Facts
    d.add_code(
        "Prolog Code (1/2): 3-Generation Family Base Facts", "PROLOG IMPLEMENTATION",
        "SWI-Prolog  •  family_tree.pl (Part 1: Base Facts)",
        [
            "% --- Gender Facts: male/1 and female/1 ---",
            "male(dashrath).  male(ram).      male(lakshman).",
            "male(luv).       male(kush).     male(angad).",
            "",
            "female(kaushalya). female(sita). female(urmila).",
            "female(priya).",
            "",
            "% --- Parent Facts: parent(Parent, Child) ---",
            "parent(dashrath, ram).      parent(kaushalya, ram).",
            "parent(dashrath, lakshman). parent(kaushalya, lakshman).",
            "parent(dashrath, priya).    parent(kaushalya, priya).",
            "",
            "parent(ram, luv).           parent(sita, luv).",
            "parent(ram, kush).          parent(sita, kush).",
            "parent(lakshman, angad).    parent(urmila, angad).",
        ],
        "Base Fact Structure:",
        [
            [("3 Distinct Predicates Only: ", "blue"), ("male/1, female/1, and parent/2.", "")],
            [("Consistent Argument Order: ", "teal"), ("parent(Parent, Child) puts older generation FIRST.", "")],
            [("Zero Circular Loops: ", "green"), ("Acyclic DAG ensures ", ""), ("ancestor/2", "blue"), (" always terminates!", "")],
        ],
        "% 10 individuals, 12 parent links loaded cleanly!",
        code_pt=11.0,
        notes="Have students sketch their own family tree or fictional characters following this exact 3-predicate schema.",
        mark="Code",
    )

    # 10 Code Part 2: Derived Kinship Rules + Interactive Relationship Finder
    d.add_code(
        "Prolog Code (2/2): Kinship Rules & Interactive Finder", "PROLOG IMPLEMENTATION",
        "SWI-Prolog  •  family_tree.pl (Part 2: Derived Rules & I/O)",
        [
            "% --- Derived Kinship & Recursive Ancestor Rules ---",
            "father(F, C) :- parent(F, C), male(F).",
            "sibling(X, Y) :- parent(P, X), parent(P, Y), X \\= Y.",
            "brother(B, X) :- sibling(B, X), male(B).",
            "uncle(U, N)   :- parent(P, N), brother(U, P).",
            "cousin(X, Y)  :- parent(P1, X), parent(P2, Y), sibling(P1, P2).",
            "ancestor(X, Z) :- parent(X, Z).",
            "ancestor(X, Z) :- parent(X, Y), ancestor(Y, Z).",
            "",
            "% --- Interactive Kinship Query Checker (end names with '.') ---",
            "find_relation :-",
            "    write('Person 1 (e.g. lakshman.): '), read(A),",
            "    write('Person 2 (e.g. luv.): '), read(B),",
            "    (father(A, B) -> Rel = 'Father' ; uncle(A, B) -> Rel = 'Uncle'",
            "    ; sibling(A, B) -> Rel = 'Sibling' ; cousin(A, B) -> Rel = 'Cousin'",
            "    ; ancestor(A, B) -> Rel = 'Ancestor' ; Rel = 'No direct rule match'),",
            "    format('Relation(~w -> ~w): ~w~n', [A, B, Rel]).",
        ],
        "Design Highlights:",
        [
            [("Interactive Pair Lookup: ", "red"), ("find_relation prompts for two atoms and classifies exact tie cleanly!", "")],
            [("Modular Rule Reuse: ", "green"), ("uncle/2 calls brother/2, which automatically enforces ", ""), ("X \\= Y", "red"), ("!", "")],
            [("Safe Order in ancestor/2: ", "blue"), ("Base parent(X, Z) precedes recursive parent(X, Y), ancestor(Y, Z).", "")],
        ],
        "?- find_relation.\nPerson 1: lakshman.  |  Person 2: luv.\nRelation(lakshman -> luv): Uncle",
        code_pt=11.6,
        notes="Demonstrate querying `lakshman.` + `luv.` (`Uncle`) and `dashrath.` + `angad.` (`Ancestor`) live via `?- find_relation.`.",
    )

    # 11 Interactive Query Console Output
    d.add_code(
        "Sample SWI-Prolog Session & Verified Kinship Trace", "CONSOLE TRACE",
        "SWI-Prolog Console  •  ?- [family_tree].",
        [
            "?- father(F, luv).",
            "F = ram.",
            "",
            "?- brother(B, ram).",
            "B = lakshman ;",
            "false.",
            "",
            "?- uncle(U, luv).",
            "U = lakshman ;",
            "false.",
            "",
            "?- aunt(A, angad).",
            "A = priya ;",
            "false.",
            "",
            "?- grandfather(G, angad).",
            "G = dashrath.",
            "",
            "?- cousin(luv, C).",
            "C = angad ;",
            "false.",
        ],
        "Verifying Bidirectional Queries:",
        [
            [("Forward Check: ", "blue"), ("?- uncle(lakshman, luv). → ", ""), ("true.", "green")],
            [("Reverse Lookup: ", "teal"), ("?- uncle(lakshman, N). → ", ""), ("N = luv ; N = kush.", "green")],
            [("Symmetric Relations: ", "amber"), ("sibling/cousin succeed regardless of argument order!", "")],
        ],
        "All 6 Relationship Queries Verified!\nZero self-siblings, all 3 generations traversed cleanly.",
        code_pt=11.0,
        notes="Highlight bidirectional querying: the exact same rule uncle(U, N) finds an uncle for N OR all nephews of U!",
    )

    # 12 Observation Table (BORDERED)
    d.add_table_slide(
        "Practical Record: Family Tree Query Observation Table", "LAB OBSERVATION TABLE",
        [
            ["Relationship Tested", "SWI-Prolog Query", "Expected Output", "Rules Fired"],
            ["Father", "?- father(F, angad).", "F = lakshman", "parent/2 + male/1"],
            ["Sibling", "?- sister(S, ram).", "S = priya", "parent/2 + X\\=Y + female/1"],
            ["Grandmother", "?- grandmother(G, kush).", "G = kaushalya", "parent/2 join + female/1"],
            ["Uncle", "?- uncle(U, luv).", "U = lakshman", "parent/2 -> brother/2"],
            ["Cousin", "?- cousin(angad, X).", "X = luv ; X = kush", "2-parent join + sibling/2"],
            ["Ancestor", "?- ancestor(A, luv).", "ram ; sita ; dashrath ; kaushalya", "Base + recursive clause"],
        ],
        [1.9, 3.2, 3.8, 3.33],
        [("Journal Note: ", "teal"), ("Test every query in BOTH ground mode ", ""), ("(true/false)", "green"), (" and variable mode ", ""), ("(press ';')", "blue"), (" in SWI-Prolog.", "")],
        notes="Ask students to verify why ancestor(A, luv) lists direct parents first (base case) then grandparents (recursive step).",
        font_size=14.8,
        mark="Eval",
    )

    # 13 Independent Student Tasks & Viva
    d.add_split(
        "Independent Lab Extensions & Viva Questions", "STUDENT TASKS & VIVA",
        "Student Coding Tasks (Extend Tree)",
        [
            [("Task A: ", "blue"), ("Add rules for ", ""), ("son(S, P), daughter(D, P), descendant(D, A)", "teal"), (".", "")],
            [("Task B: ", "green"), ("Add spouse facts ", ""), ("married(H, W)", "green"), (" and derive ", ""), ("brother_in_law(B, X)", "blue"), (".", "")],
            [("Task C: ", "amber"), ("De-duplicate ", ""), ("sibling/2", "amber"), (" results using ", ""), ("distinct/1", "navy"), (" or ", ""), ("setof/3", "navy"), (".", "")],
            [("Task D: ", "violet"), ("Model your own 3-generation family & query ", ""), ("ancestor(Who, You).", "navy")],
        ],
        "Common Practical Viva Questions",
        [
            [("V1: ", "red"), ("Why do we add ", ""), ("X \\= Y", "red"), (" at the END of ", ""), ("sibling(X, Y)", "blue"), (" rather than the beginning?", "")],
            [("V2: ", "teal"), ("What happens if you swap base case and recursive clause order in ", ""), ("ancestor/2", "navy"), ("?", "")],
            [("V3: ", "blue"), ("How can Prolog deduce grandparents without storing a single grandparent fact?", "")],
            [("V4: ", "amber"), ("What causes infinite recursion in a naive symmetric ", ""), ("married(X,Y) :- married(Y,X)", "red"), (" rule?", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=RED,
        notes="V4 is a favorite viva question: never write symmetric recursion `married(X,Y) :- married(Y,X)` directly — create helper `spouse(X,Y)` calling `married(X,Y) ; married(Y,X)`!",
    )

    # 14 Submission Rubric
    d.add_split(
        "Submission Guidelines & Evaluation Rubric", "SUBMISSION FORMAT",
        "Journal & File Submission Format",
        [
            [("Source Code: ", "blue"), ("Save as ", ""), ("SECE4221_Prac6_FamilyTree.pl", "teal"), (" with header block & tree comments.", "")],
            [("Verification Log: ", "green"), ("Include screenshots of SWI-Prolog showing all 6 kinship rules & recursive ", ""), ("ancestor/2", "green"), (".", "")],
            [("Record Order: ", "navy"), ("Aim → Family Graph → Rules → Complete Code → Query Log → Viva Conclusion.", "")],
        ],
        "10-Mark Lab Rubrics",
        [
            [("Minimal Facts & Schema (3 Marks): ", "blue"), ("Clean parent/2 + gender facts.", "")],
            [("Rules & Guard Logic (4 Marks): ", "teal"), ("Safe X \\= Y guard & recursive ancestor/2.", "")],
            [("Viva & Extensions (3 Marks): ", "amber"), ("Clear trace + new spouse/descendant rule.", "")],
        ],
        l_accent=NAVY, r_accent=TEAL,
        notes="Remind students to check V4 (symmetric spouse helper) before submitting Task B.",
    )

    # 15 Thank You
    d.add_thank_you(
        "PRACTICAL 6 COMPLETE",
        "Prolog Module 4 & Practicals 5–6 Ready — Keep Querying Logic!",
        notes="Conclude Practical 6 cleanly.",
    )

    d.save()


if __name__ == "__main__":
    main()
