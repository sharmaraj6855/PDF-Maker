"""
SECE4221 Practical 5: Prolog Representation of Animals, Mammals & Behavioral Characteristics
Cardless, Transparent 3D Modern Standard (Rule 7).
Saves ONLY into:
  output/SECE4221_Artificial_Intelligence/Practical/Slides/PRAC-05 - Prolog Animals and Mammals - Slides.pptx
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
    "PRAC-05 - Prolog Animals and Mammals - Slides.pptx",
)
RED = RGBColor(196, 20, 20)
AMBER = RGBColor(180, 83, 9)


def main():
    svgs = render_all_new_svgs()
    d = CardlessDeck(
        course_label="SECE4221 – Artificial Intelligence",
        short_code="SECE4221",
        footer_tag="Practical 5",
        out_pptx=OUT_PPTX,
        total_slides=15,
    )

    # 1 Cover
    d.add_cover(
        eyebrow="SECE4221  •  AI PRACTICAL LAB  •  PRACTICAL 5",
        title="Prolog KB: Animals, Mammals & Traits",
        subtitle_runs=[
            ("Facts, Behavioral Rules, Exceptions (Whale/Bat/Penguin) & SWI-Prolog Queries", "charcoal"),
        ],
        meta_items=[
            ("Course & Level", "SECE4221  |  8th Sem CSE  |  CO3"),
            ("Lab Hours & Tool", "02 Hours  |  SWI-Prolog (swipl / SWISH)"),
            ("Key Constructs", "Facts, Rules, Inheritance & Negation (\\+)"),
        ],
        hero_png=svgs["cover_ai_p5_hero"],
        notes="Introduce Practical 5: representing biological classification and animal behavior declaratively in SWI-Prolog.",
    )

    # 2 Roadmap
    d.add_roadmap(
        "Practical 5 Lab Roadmap & Contents", "TABLE OF CONTENTS",
        [
            ("Part 1: Aim, Objectives & Setup (Slides 3–4)", "SWI-Prolog / SWISH environment, naming rules & smart zoo scenario.", "Obj"),
            ("Part 2: 3D Animal Taxonomy & Schema (Slides 5–6)", "Biological classification tree, trait facts & behavioral rules.", "Tax"),
            ("Part 3: Inheritance & Exceptions (Slides 7–8)", "Explicit facts vs Inheritance rules + Bat, Whale & Penguin edge cases.", "Comp"),
            ("Part 4: Complete SWI-Prolog Code & Trace (Slides 9–11)", "Part 1 Base Facts, Part 2 Behavioral Rules & Interactive Query Outputs.", "Code"),
            ("Part 5: Observation Table, Tasks & Viva (Slides 12–15)", "5 verified observations, 4 student tasks, viva Q&A & rubric.", "Eval"),
        ],
        notes="Click any strip in Slide Show mode to jump directly to code or viva questions.",
    )

    # 3 Aim & Lab Guidelines
    d.add_split(
        "Practical Aim, Outcomes & Lab Setup", "OBJECTIVE & GUIDELINES",
        "Aim & Learning Outcomes (CO3)",
        [
            [("Aim: ", "red"), ("Represent Animals, Mammals, Birds, Fish & Behavioral Traits using ", ""), ("Prolog Facts and Rules", "blue"), (".", "")],
            [("Design Skill: ", "teal"), ("Separate base attributes (habitat, diet, body covering) from derived logical rules.", "")],
            [("Inference Skill: ", "green"), ("Query categories, diets & biological exceptions using variables & ", ""), ("\\+ Negation", "red"), (".", "")],
        ],
        "Environment & Naming Rules",
        [
            [("Tool Option 1: ", "blue"), ("SWI-Prolog Desktop (", ""), ("swipl", "teal"), (") — consult file via ", ""), ("?- [animals].", "navy"), ("", "")],
            [("Tool Option 2: ", "green"), ("SWISH Online IDE (", ""), ("swish.swi-prolog.org", "blue"), (") — zero local install needed!", "")],
            [("Strict Atom Rule: ", "red"), ("All animal names (", ""), ("dog, whale, penguin", "teal"), (") MUST start lowercase & end with ", ""), ("'.'", "red"), ("!", "")],
        ],
        l_accent=NAVY, r_accent=TEAL,
        notes="Remind students to run ?- [animals]. (with quotes if file path has spaces) and keep predicate arity consistent.",
        mark="Obj",
    )

    # 4 Concept Story
    d.add_story_hero_slide(
        "Story Warm-Up: Designing a Smart Zoo Guidebook", "DOMAIN DESIGN",
        "Real-Life Scenario: Turning Zoo Facts into Queryable Logic",
        [
            ("Imagine visitors at a Wildlife Sanctuary asking a smart kiosk: ", ""),
            ("'Which mammals live in water?'", "blue"),
            (" or ", ""),
            ("'Show all carnivores that can fly!'", "green"),
            (" Instead of searching flat tables manually, Prolog stores clean animal attributes & deduces answers via ", ""),
            ("logical inheritance + behavioral rules", "red"),
            ("!", "")],
        [
            ("Base Properties", [[("has_fur(dog).  swims(whale).", "blue")], [("Direct observable traits", "")]]),
            ("Taxonomy Rules", [[("mammal(X) :- warm_blooded(X), ...", "teal")], [("Automatic category inference!", "")]]),
            ("Behavioral Queries", [[("?- bird(B), \\+ can_fly(B).", "green")], [("Finds B = penguin instantly!", "red")]]),
        ],
        notes="Students quickly relate to the Whale (mammal in water), Bat (flying mammal), and Penguin (flightless bird) edge cases.",
    )

    # 5 3D SVG Taxonomy Diagram
    d.add_diagram_slide(
        "3D Animal Taxonomy & Behavioral Inference Graph", "KNOWLEDGE HIERARCHY",
        svgs["ai_p5_animal_tax"],
        [("Layered Knowledge Design: ", "navy"), ("Shared biological traits (", ""), ("warm_blooded, lays_eggs, lives_in", "teal"), (") classify creatures automatically, while rule exceptions isolate ", ""), ("bat (flying mammal)", "blue"), (", ", ""), ("whale (aquatic mammal)", "red"), (", and ", ""), ("penguin (flightless bird)", "violet"), ("!", "")],
        notes="Point out how bottom rule aquatic_mammal(X) combines classification mammal(X) with behavioral habitat lives_in(X, water).",
        mark="Tax",
    )

    # 6 Predicate Schema
    d.add_split(
        "Fact Schema & Predicate Design Decisions", "KB ARCHITECTURE",
        "Core Base Facts (Arity 1 & Arity 2)",
        [
            [("Class Predicates (/1): ", "blue"), ("mammal(X), bird(X), fish(X), reptile(X).", "navy")],
            [("Covering & Physiology (/1): ", "teal"), ("warm_blooded(X), has_fur(X), has_feathers(X), has_gills(X).", "navy")],
            [("Behavioral Abilities (/1): ", "green"), ("can_fly(X), can_swim(X), walks(X).", "navy")],
            [("Habitat & Diet (/2): ", "amber"), ("lives_in(X, land|water|air),  eats(X, meat|plants|both).", "navy")],
        ],
        "Derived Behavioral Rules (:-)",
        [
            [("Diet Classifiers: ", "red"), ("carnivore(X) :- eats(X, meat).", "teal"), ("  |  ", ""), ("herbivore(X) :- eats(X, plants).", "green")],
            [("Omnivore Rule: ", "violet"), ("omnivore(X) :- eats(X, both).", "navy"), (" (e.g., bear, crow).", "")],
            [("Aquatic Mammal Rule: ", "blue"), ("aquatic_mammal(X) :- mammal(X), lives_in(X, water).", "navy")],
            [("Flightless Bird Rule: ", "amber"), ("flightless_bird(X) :- bird(X), \\+ can_fly(X).", "navy")],
        ],
        l_accent=ACCENT_BLUE, r_accent=TEAL,
        notes="Explain why storing lives_in(whale, water) once lets multiple high-level rules reuse that exact fact.",
    )

    # 7 Inheritance vs Direct Facts Comparison (BORDERED A vs B)
    d.add_split(
        "Rule Inheritance vs Explicit Facts Comparison", "DESIGN COMPARISON",
        "Explicit Fact Listing (Flat Style)",
        [
            [("Approach: ", "amber"), ("Write every single property manually per animal:", "")],
            [("warm_blooded(dog). warm_blooded(cat). warm_blooded(lion)...", "navy")],
            [("Pros: ", "green"), ("Simple O(1) instant lookup with zero recursion.", "")],
            [("Cons: ", "red"), ("Huge duplication — adding 50 mammals repeats 50 warm_blooded facts!", "")],
        ],
        "Rule-Based Inheritance (Smart Style)",
        [
            [("Approach: ", "green"), ("Define general biological law ONCE:", "")],
            [("warm_blooded(X) :- mammal(X).\nwarm_blooded(X) :- bird(X).", "teal")],
            [("Pros: ", "green"), ("DRY (zero repetition) & scales automatically to new species!", "")],
            [("Cons: ", "amber"), ("Needs explicit guards (", ""), ("\\+", "red"), (") when exceptions break the default rule!", "")],
        ],
        l_accent=AMBER, r_accent=GREEN_NODE, framed=True,
        notes="Compare this explicitly with Semantic Net IS-A inheritance from Module 3 — Prolog rules implement inheritance naturally!",
        mark="Comp",
    )

    # 8 Exception Handling Table
    d.add_table_slide(
        "Handling Biological Exceptions in Prolog", "EXCEPTIONS & NEGATION",
        [
            ["Animal", "Class", "Surprising Trait", "Prolog Query / Rule Check"],
            ["bat", "mammal", "Flies despite being a mammal!", "flying_mammal(X) :- mammal(X), can_fly(X)."],
            ["whale", "mammal", "Lives in ocean & swims (no gills!)", "aquatic_mammal(X) :- mammal(X), can_swim(X)."],
            ["penguin", "bird", "Has feathers yet CANNOT fly!", "flightless_bird(X) :- bird(X), \\+ can_fly(X)."],
            ["platypus", "mammal", "Mammal that lays eggs (not live birth!)", "egg_mammal(X) :- mammal(X), lays_eggs(X)."],
        ],
        [1.5, 1.4, 3.6, 5.73],
        [("Key Lesson: ", "red"), ("Never over-generalize blindly! Combining ", ""), ("positive classification + explicit trait predicates + \\+ negation", "blue"), (" prevents false deductions cleanly!", "")],
        notes="Students often assume every bird can_fly; penguin highlights why Closed-World Negation (\\+ can_fly(penguin)) is essential.",
        font_size=15.0,
    )

    # 9 Code Part 1: Facts KB
    d.add_code(
        "Prolog Code (1/2): Animal & Mammal Facts KB", "PROLOG IMPLEMENTATION",
        "SWI-Prolog  •  animals_kb.pl (Part 1: Facts Database)",
        [
            "% Discontiguous declarations allow clean grouping if split",
            "% --- Mammals, Birds & Fish Classification ---",
            "mammal(dog).    mammal(lion).   mammal(cow).",
            "mammal(whale).  mammal(bat).",
            "bird(eagle).    bird(sparrow).  bird(penguin).",
            "fish(shark).    fish(salmon).",
            "",
            "% --- Physical & Behavioral Traits ---",
            "has_fur(dog).   has_fur(lion).  has_fur(cow).   has_fur(bat).",
            "has_feathers(eagle). has_feathers(sparrow). has_feathers(penguin).",
            "gives_birth(X) :- mammal(X), X \\= platypus.",
            "warm_blooded(X) :- mammal(X) ; bird(X).",
            "",
            "% --- Habitat, Movement & Diet ---",
            "lives_in(dog, land).   lives_in(whale, water). lives_in(bat, air).",
            "lives_in(eagle, air).  lives_in(penguin, land). lives_in(shark, water).",
            "can_fly(bat).          can_fly(eagle).         can_fly(sparrow).",
            "can_swim(whale).       can_swim(penguin).      can_swim(shark).",
            "eats(dog, both). eats(lion, meat). eats(cow, plants). eats(eagle, meat).",
        ],
        "How Facts Are Organized:",
        [
            [("Base Categories: ", "blue"), ("mammal/1, bird/1, fish/1 group core species cleanly.", "")],
            [("Shared Laws: ", "teal"), ("warm_blooded(X) uses ';' OR so both mammals and birds inherit warm blood!", "")],
            [("Penguin Omission: ", "red"), ("can_fly(penguin) is omitted deliberately → CWA yields false!", "")],
        ],
        "File loaded: true.\n% 10 animals, 6 predicate groups ready!",
        code_pt=10.8,
        notes="Walk students through why omitting can_fly(penguin) lets \\+ can_fly(penguin) prove true automatically.",
        mark="Code",
    )

    # 10 Code Part 2: Behavioral Rules & Interactive Query Menu
    d.add_code(
        "Prolog Code (2/2): Behavioral Rules & Interactive Menu", "PROLOG IMPLEMENTATION",
        "SWI-Prolog  •  animals_kb.pl (Part 2: Rules & User Prompt)",
        [
            "% --- Derived Diet & Habitat Behavioral Rules ---",
            "carnivore(X) :- eats(X, meat).  herbivore(X) :- eats(X, plants).",
            "aquatic_mammal(X)  :- mammal(X), lives_in(X, water).",
            "flying_mammal(X)   :- mammal(X), can_fly(X).",
            "flightless_bird(X) :- bird(X), \\+ can_fly(X).",
            "same_habitat(X, Y) :- lives_in(X, H), lives_in(Y, H), X \\= Y.",
            "",
            "% --- Interactive Animal Lookup Menu (end input with '.') ---",
            "inspect_animal :-",
            "    write('Enter animal atom (e.g. whale.): '), read(A),",
            "    (lives_in(A, Hab) ->",
            "        (warm_blooded(A) -> WB = yes ; WB = no),",
            "        (can_fly(A)      -> FL = yes ; FL = no),",
            "        format('~w -> Warm-blooded: ~w | Flies: ~w | Habitat: ~w~n', [A, WB, FL, Hab])",
            "    ;   format('~w is not registered in animals_kb!~n', [A])).",
        ],
        "How Interactive Rules Execute:",
        [
            [("User Atom Prompt: ", "red"), ("inspect_animal reads animal atom cleanly via ", ""), ("read(A)", "blue"), (" & validates existence.", "")],
            [("If-Then-Else Flags: ", "teal"), ("Evaluates warm_blooded and can_fly safely without failing.", "")],
            [("Guard X \\= Y: ", "green"), ("same_habitat(whale, Y) excludes whale paired with itself!", "")],
        ],
        "?- inspect_animal.\nEnter animal atom (e.g. whale.): penguin.\npenguin -> Warm-blooded: yes | Flies: no | Habitat: land",
        code_pt=11.6,
        notes="Have students run `?- inspect_animal.` for `whale.`, `bat.`, and `penguin.` cleanly in SWI-Prolog.",
    )

    # 11 Expected Console Query Trace
    d.add_code(
        "Sample Interactive Query Session & Verified Outputs", "CONSOLE OUTPUT TRACE",
        "SWI-Prolog Console  •  ?- [animals_kb].",
        [
            "?- mammal(whale), warm_blooded(whale).",
            "true.",
            "",
            "?- flying_mammal(Who).",
            "Who = bat ;",
            "false.",
            "",
            "?- flightless_bird(B).",
            "B = penguin ;",
            "false.",
            "",
            "?- same_habitat(whale, Partner).",
            "Partner = shark ;",
            "false.",
            "",
            "?- warm_blooded(X), eats(X, meat).",
            "X = lion ;",
            "X = eagle ;",
            "false.",
        ],
        "Reading SWI-Prolog Outputs:",
        [
            [("true. vs Variable Binding: ", "green"), ("Ground queries return true/false; variable queries unify X = value.", "")],
            [("';' Next Match Key: ", "blue"), ("Typing ';' forces backtracking to list lion AND eagle!", "")],
            [("Trailing 'false.': ", "amber"), ("Normal confirmation that NO more answers remain in the KB!", "")],
        ],
        "All 5 Behavioral Queries Verified!\nLion (mammal) & Eagle (bird) returned for warm_blooded carnivores.",
        code_pt=11.0,
        notes="Remind students: seeing 'false.' AFTER hitting ';' on the final answer does NOT mean an error — it simply means search exhausted.",
    )

    # 12 Observation Table (BORDERED)
    d.add_table_slide(
        "Practical Record: Expected Observation Table", "LAB OBSERVATION TABLE",
        [
            ["Query Typed in SWI-Prolog", "Expected Output", "Rule / Concept Verified"],
            ["?- mammal(X).", "dog ; lion ; cow ; whale ; bat", "Base class unification & backtracking"],
            ["?- warm_blooded(eagle).", "true", "Inheritance from bird(eagle) rule"],
            ["?- aquatic_mammal(X).", "whale", "Conjunction: mammal(X) AND lives_in(X, water)"],
            ["?- flightless_bird(X).", "penguin", "Negation as Failure (\\+ can_fly(penguin))"],
            ["?- same_habitat(dog, Y).", "Y = penguin (land)", "2-arg join with inequality guard X \\= Y"],
        ],
        [3.6, 3.8, 4.83],
        [("Record Tip: ", "teal"), ("Paste both the ", ""), ("KB file (animals_kb.pl)", "blue"), (" and these ", ""), ("5 query traces", "green"), (" cleanly into your practical journal!", "")],
        notes="Have students verify all 5 queries inside SWI-Prolog / SWISH and record any extra species they add.",
        font_size=15.0,
        mark="Eval",
    )

    # 13 Independent Student Tasks
    d.add_split(
        "Independent Lab Extensions & Viva Questions", "STUDENT TASKS & VIVA",
        "Student Coding Tasks (Add 4 Species)",
        [
            [("Task A: ", "blue"), ("Add reptiles (", ""), ("crocodile, snake, turtle", "teal"), (") with ", ""), ("cold_blooded(X)", "navy"), (" inheritance rule.", "")],
            [("Task B: ", "green"), ("Write rule ", ""), ("amphibious(X)", "green"), (" for animals that both walk AND swim.", "")],
            [("Task C: ", "amber"), ("Write rule ", ""), ("herbivore_mammal(X)", "amber"), (" and test backtracking with ';'.", "")],
            [("Task D: ", "violet"), ("Count total mammals using built-in ", ""), ("findall(X, mammal(X), L), length(L, N).", "navy")],
        ],
        "Common Practical Viva Questions",
        [
            [("V1: ", "red"), ("Why does Prolog fail if you write ", ""), ("mammal(Dog).", "red"), (" instead of ", ""), ("mammal(dog).", "green"), ("?", "")],
            [("V2: ", "teal"), ("How does ", ""), ("\\+ can_fly(penguin)", "blue"), (" work under Closed-World Assumption?", "")],
            [("V3: ", "blue"), ("What error happens if you omit ", ""), ("X \\= Y", "red"), (" inside same_habitat(X, Y)?", "")],
            [("V4: ", "amber"), ("Why does SWI-Prolog print 'false.' at the end of multiple ';' outputs?", "")],
        ],
        l_accent=ACCENT_BLUE, r_accent=RED,
        notes="Check Task A & B live during lab grading — especially verifying X \\= Y guard and cold_blooded inheritance.",
    )

    # 14 Submission Checklist
    d.add_split(
        "Submission Guidelines & Evaluation Rubric", "SUBMISSION FORMAT",
        "Journal & File Submission Format",
        [
            [("Source Code: ", "blue"), ("Save as ", ""), ("SECE4221_Prac5_Animals.pl", "teal"), (" with header comments & Name/Roll No.", "")],
            [("Screenshots / Log: ", "green"), ("Attach terminal output showing ", ""), ("all 5 mandatory queries + 4 student rules", "green"), (".", "")],
            [("Write-Up Order: ", "navy"), ("Aim → Taxonomy Diagram → Rules Logic → Program → Query Outputs → Conclusion.", "")],
        ],
        "10-Mark Lab Rubrics",
        [
            [("Knowledge Base Completeness (3 Marks): ", "blue"), ("Clean atoms, facts & zero syntax warnings.", "")],
            [("Rules & Negation Logic (4 Marks): ", "teal"), ("Correct inheritance, exceptions & guards.", "")],
            [("Viva & Output Verification (3 Marks): ", "amber"), ("Clear trace explanation during viva.", "")],
        ],
        l_accent=NAVY, r_accent=TEAL,
        notes="Remind students to fix any singleton variable warnings before submission.",
    )

    # 15 Thank You
    d.add_thank_you(
        "PRACTICAL 5 COMPLETE",
        "Next Up: Practical 6 — Prolog Family Tree with Relationships",
        notes="Conclude Practical 5 cleanly and preview Family Tree practical.",
    )

    d.save()


if __name__ == "__main__":
    main()
