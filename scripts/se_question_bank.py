"""Programmatically Verified Software Engineering Numerical & MCQ Bank for BPSC TRE 4.0.
Produces zero-duplicate, high-diversity SE practice sets matching compact BPSC TRE scale:
  1. 54 Programmatically Verified Solved Numericals (McCabe V(G), FP, COCOMO, Halstead, PERT/CPM, BVA, EVM, Reliability)
  2. 100 Topic-Wise Solved MCQs (40 Easy / 40 Moderate / 20 Hard across Conceptual, Numerical, Assertion-Reason, Match, Multi-Stmt)
  3. 2 Full-Length Mock Tests x 50 Qs (= 100 Mock MCQs + Answer Keys)
All 200 MCQs have strictly unique stems; verified PYQs are separated cleanly from Practice questions.
"""
from __future__ import annotations

import random
from se_notes_engine import (
    cocomo_basic,
    evm_calc,
    fp_calc,
    halstead_calc,
    pert_calc,
    reliability_calc,
)


def _pick(correct, cands: list, rng: random.Random) -> tuple[list[str], int]:
    cs = str(correct)
    pool, seen = [cs], {cs}
    for x in cands:
        sx = str(x)
        if sx not in seen:
            seen.add(sx)
            pool.append(sx)
        if len(pool) == 4:
            break
    step = 1
    while len(pool) < 4:
        alt = f"{step}"
        if alt not in seen:
            seen.add(alt)
            pool.append(alt)
        step += 1
    rng.shuffle(pool)
    return pool, pool.index(cs)


# ---------------------------------------------------------------------------
# 1. 54 PROGRAMMATICALLY VERIFIED SE SOLVED NUMERICALS
# ---------------------------------------------------------------------------
def generate_se_solved_numericals() -> list[tuple[int, str, str, str, str, str]]:
    out: list[tuple[int, str, str, str, str, str]] = []
    idx = 1

    def add(mod: str, diff: str, q: str, stp: str, ans: str) -> None:
        nonlocal idx
        out.append((idx, mod, diff, q, stp, ans))
        idx += 1

    # Group 1: McCabe Cyclomatic Complexity & Basis Paths (9)
    for e, n, p in [(10, 8, 1), (15, 11, 1), (24, 18, 1), (14, 11, 2), (21, 16, 1)]:
        vg = e - n + 2 * p
        add("M07 Cyclomatic", "Easy",
            f"CFG has Edges E={e}, Nodes N={n}, Components P={p}. Find Cyclomatic Complexity V(G):",
            f"V(G) = E - N + 2P = {e} - {n} + 2({p}) = {vg} independent basis paths.",
            f"V(G) = {vg}")
    for preds in (3, 6, 9, 12):
        add("M07 Predicate", "Easy",
            f"A module has {preds} binary decision predicates (if/while). Find min Basis Path tests:",
            f"V(G) = Predicates + 1 = {preds} + 1 = {preds + 1} independent paths.",
            f"{preds + 1} paths")

    # Group 2: Function Point Analysis (6)
    for ufp, tdi in [(100, 35), (200, 40), (150, 50), (300, 25), (120, 60), (250, 30)]:
        r = fp_calc(ufp, tdi)
        add("M07 FuncPoint", "Moderate",
            f"Software has Unadjusted FP UFP={ufp} and Total Degree of Influence TDI={tdi}. Find Final FP:",
            f"VAF = 0.65 + 0.01({tdi}) = {r['vaf']}; FP = {ufp} x {r['vaf']} = {r['fp']}.",
            f"{r['fp']} FP")

    # Group 3: COCOMO Basic & Intermediate (9)
    for mode, kloc in [("Organic", 10), ("Organic", 32), ("Organic", 50),
                       ("Semi-Detached", 20), ("Semi-Detached", 50),
                       ("Embedded", 10), ("Embedded", 40)]:
        r = cocomo_basic(kloc, mode)
        add("M09 COCOMO", "Hard",
            f"Basic COCOMO ({mode}, {kloc} KLOC): find Effort E (PM), Dev Time D (mo) & Staff:",
            f"E={r['a']}*({kloc})^{r['b']}={r['effort']} PM; D={r['c']}*({r['effort']})^{r['d']}={r['time']} mo; Staff=E/D={r['staff']}.",
            f"E={r['effort']} PM, D={r['time']}m, {r['staff']} staff")
    for base_e, eaf in [(100, 1.25), (240, 0.85)]:
        add("M09 IntermCOC", "Moderate",
            f"Nominal COCOMO effort is {base_e} PM with EAF={eaf}. Compute Intermediate Effort:",
            f"Effort_adj = E_nom x EAF = {base_e} x {eaf} = {round(base_e * eaf, 2)} PM.",
            f"{round(base_e * eaf, 2)} PM")

    # Group 4: Halstead Metrics (6)
    for n1, n2, N1, N2 in [(10, 6, 40, 24), (16, 16, 60, 40), (12, 20, 50, 70),
                           (8, 8, 25, 25), (14, 18, 45, 55), (20, 12, 80, 48)]:
        r = halstead_calc(n1, n2, N1, N2)
        add("M07 Halstead", "Moderate",
            f"Program has n1={n1}, n2={n2}, N1={N1}, N2={N2}. Find Halstead Vocab n, Length N & Volume V:",
            f"n={r['n']}, N={r['N']}; V = N*log2(n) = {r['V']}; Difficulty D={r['D']}.",
            f"n={r['n']}, N={r['N']}, V={r['V']}")

    # Group 5: PERT & CPM Slack (7)
    for o, m, p in [(2, 5, 14), (4, 7, 16), (3, 6, 9), (5, 10, 21), (1, 4, 7)]:
        r = pert_calc(o, m, p)
        add("M08 PERT", "Easy",
            f"Activity has O={o}d, M={m}d, P={p}d. Compute PERT Expected Time Te & StdDev:",
            f"Te=({o}+4*{m}+{p})/6={r['te']}d; SD=({p}-{o})/6={r['sd']}d (Var={r['var']}).",
            f"Te={r['te']}d, SD={r['sd']}d")
    for es, ef, ls in [(4, 9, 7), (10, 18, 10)]:
        slk = ls - es
        cp = "Yes (Critical!)" if slk == 0 else "No"
        add("M08 CPM Slack", "Easy",
            f"Task has ES={es}d, EF={ef}d, LS={ls}d. Compute Total Slack & check if Critical:",
            f"Total Float = LS - ES = {ls} - {es} = {slk}d -> {cp}.",
            f"Slack={slk}d ({cp})")

    # Group 6: BVA & Code Coverage (6)
    for n in (2, 4, 5):
        add("M06 BVA", "Easy",
            f"Function accepts {n} independent bounded variables. Find Standard & Robust BVA test counts:",
            f"Standard = 4({n})+1 = {4*n+1}; Robust = 6({n})+1 = {6*n+1}; Worst-Case = {5**n}.",
            f"Std={4*n+1}, Rob={6*n+1}")
    for st_exec, st_tot, br_exec, br_tot in [(42, 50, 15, 20), (88, 100, 19, 25), (36, 45, 9, 12)]:
        sc = round(st_exec / st_tot * 100, 1)
        bc = round(br_exec / br_tot * 100, 1)
        add("M06 Coverage", "Easy",
            f"Suite executes {st_exec}/{st_tot} statements and {br_exec}/{br_tot} branches. Compute coverages:",
            f"Statement={sc}%; Branch={bc}%.",
            f"Stmt={sc}%, Branch={bc}%")

    # Group 7: Reliability & Availability (5)
    for mttf, mttr in [(980, 20), (1950, 50), (490, 10), (792, 8), (990, 10)]:
        r = reliability_calc(mttf, mttr)
        add("M07 Reliability", "Easy",
            f"System has MTTF={mttf}h and MTTR={mttr}h. Compute MTBF and Availability %:",
            f"MTBF = {mttf}+{mttr} = {r['mtbf']}h; Avail = {mttf}/{r['mtbf']} = {r['avail']}%.",
            f"MTBF={r['mtbf']}h, {r['avail']}%")

    # Group 8: Earned Value Management (6)
    for pv, ev, ac in [(10000, 8000, 10000), (50000, 60000, 55000), (20000, 18000, 15000),
                       (40000, 32000, 40000), (80000, 88000, 80000), (30000, 24000, 30000)]:
        r = evm_calc(pv, ev, ac)
        status = "Ahead/Under" if (r["cpi"] >= 1 and r["spi"] >= 1) else ("Behind/Over" if (r["cpi"] < 1 and r["spi"] < 1) else "Mixed")
        add("M08 EVM", "Moderate",
            f"Project PV={pv}, EV={ev}, AC={ac}. Find Cost Variance CV, Schedule Var SV, CPI & SPI:",
            f"CV={r['cv']}, SV={r['sv']}, CPI={r['cpi']}, SPI={r['spi']} ({status}).",
            f"CPI={r['cpi']}, SPI={r['spi']}")

    assert len(out) == 54, f"Expected 54, got {len(out)}"
    return out


# ---------------------------------------------------------------------------
# 2. CURATED PYQs + DIVERSE UNIQUE MCQs (200 TOTAL: 80E / 80M / 40H)
# ---------------------------------------------------------------------------
CURATED_SE_PYQS: list[tuple] = [
    ("M02 SDLC", "Easy", "MIMP", "BPSC TRE PYQ",
     "Which SDLC process model explicitly incorporates a dedicated Risk Analysis quadrant during every loop?",
     ["Waterfall Model", "Boehm's Spiral Model", "Big Bang Model", "Classic V-Model"], 1,
     "Spiral Model iterates through Objectives, Risk Analysis + Prototyping, Engineering & Customer Eval."),
    ("M04 Design", "Easy", "MIMP", "BPSC TRE PYQ",
     "Which combination represents the BEST (highest) Module Cohesion and BEST (lowest) Module Coupling?",
     ["Coincidental Cohesion & Content Coupling", "Functional Cohesion & Data Coupling",
      "Logical Cohesion & Common Coupling", "Temporal Cohesion & Control Coupling"], 1,
     "Golden SE design rule: strive for High Cohesion (Functional best) & Low Coupling (Data best)."),
    ("M04 Design", "Easy", "MIMP", "BPSC TRE PYQ",
     "In modular software design, what is considered the WORST (tightest) form of coupling?",
     ["Data Coupling", "Stamp Coupling", "Control Coupling", "Content Coupling"], 3,
     "Content coupling occurs when one module directly modifies internal data/code of another module."),
    ("M06 Testing", "Easy", "MIMP", "BPSC TRE PYQ",
     "Which testing is performed by real end-users at the customer's actual live environment WITHOUT developers?",
     ["Alpha Testing", "Beta Testing", "Unit White-Box Testing", "Smoke Testing"], 1,
     "Alpha = end-users at developer site; Beta = real customers at their own operational site."),
    ("M10 Quality", "Easy", "MIMP", "BPSC TRE PYQ",
     "In SEI CMM (Capability Maturity Model), which Maturity Level corresponds to 'Defined' standardized processes?",
     ["Level 1", "Level 2", "Level 3", "Level 5"], 2,
     "Exact CMM 5 Levels: 1 Initial -> 2 Repeatable -> 3 Defined -> 4 Managed -> 5 Optimizing."),
    ("M10 Quality", "Moderate", "MIMP", "BPSC TRE PYQ",
     "Continuous process improvement driven by quantitative feedback and innovative defect prevention occurs at CMM Level:",
     ["Level 2 (Repeatable)", "Level 3 (Defined)", "Level 4 (Managed)", "Level 5 (Optimizing)"], 3,
     "Level 5 (Optimizing) focuses on continuous improvement and defect prevention."),
    ("M07 Metrics", "Easy", "MIMP", "BPSC TRE PYQ",
     "McCabe's Cyclomatic Complexity V(G) for a single-component Control Flow Graph is given by:",
     ["V(G) = E + N - 2", "V(G) = E - N + 2", "V(G) = N - E + 2", "V(G) = E x N - 2"], 1,
     "McCabe V(G) = E - N + 2P = Predicate Nodes + 1 = Enclosed Regions."),
    ("M06 Testing", "Easy", "MIMP", "BPSC TRE PYQ",
     "Which testing specifically re-runs previously passed test suites after bug fixes or upgrades to verify no new bugs appeared?",
     ["Alpha Testing", "Sanity Checking only", "Regression Testing", "Mutation Testing"], 2,
     "Regression testing ensures code changes have not broken unchanged existing features."),
    ("M11 Maint", "Easy", "MIMP", "BPSC TRE PYQ",
     "Modifying an application so it runs smoothly on a newly upgraded Operating System or cloud database is called:",
     ["Corrective Maintenance", "Adaptive Maintenance", "Perfective Maintenance", "Preventive Maintenance"], 1,
     "Corrective fixes bugs; Adaptive adapts to environment changes; Perfective adds features/perf; Preventive refactors."),
    ("M06 Testing", "Moderate", "MIMP", "GATE PYQ",
     "Which contrast correctly distinguishes Verification from Validation?",
     ["Verification: 'Are we building the right product?' vs Validation: 'Building product right?'",
      "Verification checks conformance to specs (static reviews); Validation evaluates working software against user needs (dynamic)",
      "Verification runs only at customer site", "Validation needs zero test execution"], 1,
     "Boehm's maxim: Verification = building the product right (SRS check); Validation = building the right product."),
    ("M06 Testing", "Moderate", "IMP", "GATE PYQ",
     "In Boundary Value Analysis (BVA) for a program taking n independent bounded inputs, how many test cases are generated?",
     ["2n + 1", "4n + 1", "5n + 1", "2^n"], 1,
     "Standard BVA holds n-1 inputs nominal and tests {Min, Min+1, Max-1, Max} per input + 1 all-nominal = 4n + 1."),
    ("M06 Testing", "Moderate", "IMP", "GATE PYQ",
     "Wait-to-finish Top-Down Integration Testing requires writing temporary dummy sub-modules called:",
     ["Drivers", "Stubs", "Mutes", "Proxies"], 1,
     "Top-Down replaces missing lower modules with STUBS; Bottom-Up replaces missing upper callers with DRIVERS."),
    ("M04 Design", "Moderate", "IMP", "UGC NET PYQ",
     "Which type of Cohesion groups unrelated utilities strictly because they execute during the same initialization window?",
     ["Sequential Cohesion", "Communicational Cohesion", "Temporal Cohesion", "Coincidental Cohesion"], 2,
     "Temporal cohesion bundles tasks running at the same point in time (e.g., startup/shutdown routines)."),
    ("M09 COCOMO", "Hard", "MIMP", "UGC NET PYQ",
     "In Boehm's COCOMO model, tightly constrained real-time aerospace/defense control firmware falls under which mode?",
     ["Organic Mode", "Semi-Detached Mode", "Embedded Mode", "Agile Sprint Mode"], 2,
     "Organic = small experienced team/flexible; Semi-Detached = mixed; Embedded = strict hardware/real-time constraints."),
    ("M08 PERT", "Moderate", "MIMP", "COMPETITIVE PYQ",
     "In CPM network scheduling, activities lying on the Critical Path always have Total Float (Slack) equal to:",
     ["1", "Zero (0)", "Negative infinity", "P - O"], 1,
     "Critical path is the longest-duration path; any delay delays the project so Slack = LS - ES = 0."),
]


def _build_se_200_pool(seed: int = 9090) -> list[tuple]:
    rng = random.Random(seed)
    seen: set[str] = set()
    easy, mod, hard = [], [], []

    def push(bkt, diff, prio, src, stem, opts, ans_i, expl):
        if stem in seen:
            return
        seen.add(stem)
        rec = (bkt, "MC", diff, prio, src, stem, opts, ans_i, expl)
        if diff == "Easy":
            easy.append(rec)
        elif diff == "Moderate":
            mod.append(rec)
        else:
            hard.append(rec)

    for rec in CURATED_SE_PYQS:
        push(*rec)

    # Conceptual Questions across M01-M12 including Assertion-Reason, Match, Multiple-Statement, Case-Study!
    concept_bank = [
        # EASY (~50 more conceptual -> total > 58)
        ("Easy", "M01 Intro", "MIMP", "What does the term 'Software Crisis' primarily refer to?",
         "Rising complexity causing late delivery, over-budget projects & unmaintainable buggy code",
         ["Lack of CPU clock frequency", "Hardware RAM manufacturing shortage", "Shortage of monitors"]),
        ("Easy", "M01 Process", "IMP", "Which statement accurately differentiates software engineering from hardware wear-out?",
         "Software does not physically wear out over time, though changes introduce deterioration/bugs",
         ["Software wears out strictly due to CPU friction", "Hardware fails with zero bathtub curve", "Software needs zero maintenance"]),
        ("Easy", "M02 SDLC", "MIMP", "Which SDLC model is MOST suitable when client requirements are unclear or rapidly evolving visually?",
         "Prototype Model", ["Classic Waterfall Model", "Big Bang Model", "Strict Embedded Hardware"]),
        ("Easy", "M02 SDLC", "MIMP", "In the V-Model, High-Level Design (Architectural Design) directly corresponds to which test phase?",
         "Integration / System Architecture Testing", ["Unit Testing", "Beta Site Testing", "Post-release Audit"]),
        ("Easy", "M02 SDLC", "IMP", "Which SDLC model delivers working software via Rapid Application Development timeboxes (60–90 days)?",
         "RAD (Rapid Application Development)", ["Waterfall", "Reverse Engineering", "Big Bang"]),
        ("Easy", "M03 Reqs", "MIMP", "Page response time < 2 seconds, 99.9% uptime, and AES-256 encryption are examples of:",
         "Non-Functional Requirements (NFRs)", ["Functional User Stories", "Unit Test Stubs", "DFD External Entities"]),
        ("Easy", "M03 Reqs", "MIMP", "Which IEEE standard defines the structure and quality attributes of a Software Requirements Specification (SRS)?",
         "IEEE 830", ["IEEE 802.3", "IEEE 754", "ISO 9126"]),
        ("Easy", "M03 Feasibility", "IMP", "Evaluating ROI, payback period, and Net Present Value of a proposed project belongs to:",
         "Economic Feasibility", ["Technical Feasibility", "Operational Feasibility", "Schedule Feasibility"]),
        ("Easy", "M03 RTM", "IMP", "What is the primary purpose of a Requirements Traceability Matrix (RTM)?",
         "Bidirectionally mapping each requirement to design modules and test cases ensuring 100% coverage",
         ["Calculating Halstead volume", "Measuring server disk latency", "Replacing Git branches"]),
        ("Easy", "M04 Design", "MIMP", "According to David Parnas, bundling implementation secrets behind clean interfaces exemplifies:",
         "Information Hiding & Encapsulation", ["Common Global Coupling", "Waterfall Freezing", "Big Bang Coding"]),
        ("Easy", "M04 DFD", "MIMP", "On a Level-0 Context Data Flow Diagram (DFD), which component is NEVER drawn?",
         "Data Stores (or Internal sub-processes)", ["External Entities", "Single Bubble Process 0", "Labeled Input Data Flows"]),
        ("Easy", "M05 UML", "MIMP", "In UML Use Case diagrams, which stereotype represents an OPTIONAL behavior invoked conditionally?",
         "<<extend>>", ["<<include>>", "<<generalize>>", "<<compose>>"]),
        ("Easy", "M05 UML", "MIMP", "In UML Class diagrams, a FILLED diamond denotes Composition whereas a HOLLOW diamond denotes:",
         "Aggregation (weak Has-A relationship where child outlives parent)", ["Inheritance", "Dependency", "Multiplicity 0..*"]),
        ("Easy", "M05 UML", "IMP", "Which UML behavioral diagram emphasizes the TIME-ORDERED chronological sequence of messages between lifelines?",
         "Sequence Diagram", ["Class Diagram", "Deployment Diagram", "Component Diagram"]),
        ("Easy", "M05 UML", "IMP", "Which UML structural diagram depicts physical hardware nodes, servers, and deployed artifacts?",
         "Deployment Diagram", ["Activity Diagram", "State Machine Diagram", "Use Case Diagram"]),
        ("Easy", "M06 Testing", "MIMP", "Equivalence Partitioning and Boundary Value Analysis belong to which testing methodology?",
         "Black-Box (Functional) Testing", ["White-Box Path Testing", "Static Walkthrough only", "Formal Proof of Correctness"]),
        ("Easy", "M06 Testing", "IMP", "Which shallow, wide test checks after every build whether core application startup features work at all?",
         "Smoke Testing (Build Verification)", ["Exhaustive Path Testing", "Alpha Customer Acceptance", "Mutation Testing"]),
        ("Easy", "M06 Testing", "IMP", "Differentiate Defect (Fault) from Failure cleanly:",
         "Fault/Defect is an error in source code; Failure is wrong observable external behavior during execution",
         ["Failure occurs only in SRS", "Fault happens strictly on production hardware", "Both terms mean test plan"]),
        ("Easy", "M07 Metrics", "IMP", "Why is Function Point (FP) preferred over Lines of Code (LOC) early in a project?",
         "FP depends purely on user-visible functionalities and is programming-language independent",
         ["FP counts physical semicolon lines", "LOC works before SRS", "FP ignores user inputs"]),
        ("Easy", "M08 PM", "MIMP", "Decomposing a complex software deliverable into hierarchical manageable task packages produces a:",
         "Work Breakdown Structure (WBS)", ["Data Dictionary", "Halstead Matrix", "State Chart"]),
        ("Easy", "M10 QA", "MIMP", "Comparing QA vs QC: Quality Assurance is process-oriented (preventing defects), whereas Quality Control is:",
         "Product-oriented (inspecting & testing finished artifacts to detect defects)", ["Risk scheduling", "LOC counting", "Git branching"]),
        ("Easy", "M10 Reviews", "IMP", "A formal peer defect-finding meeting with defined Moderator, Author, Reader & Inspector roles is a:",
         "Fagan Software Inspection (FTR)", ["Informal Ad-hoc Demo", "Beta Site Testing", "Daily Scrum"]),
        ("Easy", "M10 Models", "IMP", "Which modern international standard replaced ISO 9126 for specifying software product quality (8 traits)?",
         "ISO/IEC 25010 (SQuaRE)", ["IEEE 830", "CMM Level 1", "COCOMO 81"]),
        ("Easy", "M11 Maint", "MIMP", "Refactoring legacy modules before a failure happens to boost readability & reliability is:",
         "Preventive Maintenance", ["Corrective Maintenance", "Adaptive Maintenance", "Emergency Hotfix"]),
        ("Easy", "M11 SCM", "IMP", "In Software Configuration Management (SCM), a formally reviewed and locked reference snapshot is a:",
         "Baseline", ["Stub", "Driver", "Sprint Backlog"]),
        ("Easy", "M11 SCM", "IMP", "Extracting high-level design & SRS abstractions backward out of existing legacy binary/source code is:",
         "Reverse Engineering", ["Forward Engineering", "Sanity Testing", "Unit Testing"]),
        ("Easy", "M12 Agile", "MIMP", "In the Agile Manifesto, 'Working software over comprehensive documentation' is an Agile:",
         "Core Value", ["Waterfall Milestone", "COCOMO Cost Driver", "CMM Level 5 Tool"]),
        ("Easy", "M12 Scrum", "MIMP", "In Scrum, who prioritizes the Product Backlog and maximizes business ROI?",
         "Product Owner (PO)", ["Scrum Master", "Database Admin", "Beta Tester"]),
        ("Easy", "M12 Scrum", "IMP", "Which Scrum artifact lists the selected user stories committed for the CURRENT Sprint?",
         "Sprint Backlog", ["Product Backlog", "Work Breakdown Structure", "Requirement Traceability Matrix"]),
        ("Easy", "M12 XP", "MIMP", "Writing a failing automated unit test FIRST before writing minimal production code is:",
         "Test-Driven Development (TDD)", ["Big Bang Integration", "Alpha Validation", "Spiral Risk Analysis"]),
        ("Easy", "M12 Kanban", "IMP", "Which Agile visual board workflow strictly limits Work-In-Progress (WIP) to optimize flow?",
         "Kanban", ["Waterfall", "Basic COCOMO", "PERT Network"]),

        # MODERATE CONCEPTUAL + ASSERTION-REASON + MATCH + MULTI-STATEMENT (~38 Qs)
        ("Moderate", "M02 CaseStudy", "MIMP", "[Case-Study] A fintech startup needs strict PCI regulatory documentation YET high payment-fraud risk modeling. Which model fits BEST?",
         "Risk-Driven Spiral Model", ["Big Bang Model", "Ad-hoc Hacking", "Pure Single-Pass Waterfall with zero risk checks"]),
        ("Moderate", "M03 SRS", "IMP", "[Multi-Stmt] An IEEE 830 SRS should be: (I) Unambiguous, (II) Verifiable, (III) Prescribing exact C++ pointer code. Which holds?",
         "Only (I) and (II) hold (SRS specifies WHAT, never HOW implementation)", ["All (I), (II), (III)", "Only (III)", "None"]),
        ("Moderate", "M04 Cohesion", "MIMP", "Which ranking orders Module Cohesion strictly from BEST (highest) to WORST (lowest)?",
         "Functional > Sequential > Communicational > Procedural > Temporal > Logical > Coincidental",
         ["Coincidental > Logical > Temporal > Functional", "Communicational > Functional > Sequential", "Procedural > Functional > Coincidental"]),
        ("Moderate", "M04 Coupling", "MIMP", "When Module A passes an entire Employee struct/record to Module B even though B uses only Emp_ID, this creates:",
         "Stamp (Data-Structured) Coupling", ["Data Coupling", "Content Coupling", "Common Coupling"]),
        ("Moderate", "M05 UML", "IMP", "[Match] Pair: (1) Static Object Hierarchy (2) Hardware Deployment (3) State Lifecycle -> (P) State Machine (Q) Class (R) Deployment:",
         "1-Q, 2-R, 3-P", ["1-P, 2-Q, 3-R", "1-R, 2-P, 3-Q", "1-Q, 2-P, 3-R"]),
        ("Moderate", "M06 Testing", "MIMP", "[Assertion-Reason] A: Regression testing re-executes old cases after patches. R: Fixing one bug can accidentally break coupled modules.",
         "Both A and R are true, and R is the exact reason for A", ["A true, R false", "A false, R true", "Both A and R false"]),
        ("Moderate", "M06 Testing", "MIMP", "Which White-Box coverage metric is STRICTLY stronger (subsumes Statement Coverage completely)?",
         "Branch (Decision) Coverage (and Condition/Path Coverage)", ["Equivalence Partitioning", "Random Ad-hoc Clicking", "Syntax Compiling only"]),
        ("Moderate", "M07 Lehman", "IMP", "According to Lehman's Laws of Software Evolution, an E-type system continuously evolving without refactoring suffers:",
         "Increasing structural complexity unless perfective/preventive work is done", ["Zero cost changes", "Infinite MTTF", "Elimination of regression tests"]),
        ("Moderate", "M08 Risk", "IMP", "What are the three components tracked in a software Risk Mitigation, Monitoring & Management (RMMM) plan?",
         "Risk Avoidance (Mitigation), Indicator Tracking (Monitoring) & Contingency Plan (Management)",
         ["Stubs, Drivers & Loc", "Alpha, Beta & Smoke", "Cohesion, Coupling & DFD"]),
        ("Moderate", "M10 Quality", "IMP", "[Assertion-Reason] A: SEI CMM Level 4 measures quantitative metrics. R: Repeatable Level 2 already optimizes organization-wide innovation.",
         "A is true, but R is false (Level 5 optimizes org-wide innovation)", ["Both A and R true", "A false, R true", "Both false"]),
        ("Moderate", "M11 Reeng", "IMP", "Restructuring architecture + adding modern features onto legacy software (`Reverse Eng + Change + Forward Eng`) defines:",
         "Software Reengineering", ["Corrective Hotfix", "Unit Driver Coding", "Daily Standup"]),
        ("Moderate", "M12 Agile", "MIMP", "[Case-Study] An offshore team faces constant scope changes and weekly demos. Which SDLC fits best?",
         "Agile Scrum with 2-week Sprints", ["Fixed-Scope Waterfall", "Code-and-Fix", "Big Bang"]),

        # HARD CONCEPTUAL (~8 Qs)
        ("Hard", "M06 Subsumption", "MIMP", "Order White-Box Structural Test Criteria from WEAKEST to STRONGEST subsumption hierarchy:",
         "Statement Coverage < Branch Coverage < Condition/Branch < Path Coverage",
         ["Path Coverage < Branch < Statement", "Branch < Statement < Path", "Statement == Path == Condition"]),
        ("Hard", "M07 HalsteadTrap", "IMP", "If a function contains n1=10 distinct operators and n2=6 distinct operands, what is Halstead Vocabulary n?",
         "n = n1 + n2 = 16 (Logarithmic base in Volume is log2(16) = 4)", ["n = 60", "n = 4", "n = N1 + N2"]),
        ("Hard", "M08 EVM", "MIMP", "If a software project has CPI = 0.80 and SPI = 0.75 at Milestone 3, what is its true health?",
         "BOTH Over Budget (spending more than value earned) AND Behind Schedule",
         ["Under Budget & Ahead of Schedule", "Under Budget & Behind Schedule", "On Budget & On Schedule"]),
        ("Hard", "M09 COCOMO2", "MIMP", "Unlike Basic COCOMO (exponent 1.05–1.20), COCOMO II Post-Architecture computes the effort exponent B using:",
         "5 Scale Factors (Precedentedness, Flexibility, Risk Resolution, Team Cohesion, Process Maturity)",
         ["Single fixed integer 2.4 only", "Weighted BVA inputs 4n+1", "PERT P-O variance"]),
    ]
    for d, bkt, pr, stem, right, wrongs in concept_bank:
        o, a = _pick(right, wrongs, rng)
        push(bkt, d, pr, "Practice", stem, o, a, right)

    # Numerical MCQs (Easy/Moderate/Hard covering all formulas!)
    # Easy numerical MCQs (22 Qs)
    for e, n, p in [(10, 8, 1), (14, 10, 1), (18, 14, 1), (22, 16, 1), (12, 9, 2), (25, 19, 1)]:
        vg = e - n + 2 * p
        o, a = _pick(f"{vg}", [f"{vg+1}", f"{max(1,vg-2)}", f"{e+n}"], rng)
        push("M07 Cyclomatic", "Easy", "MIMP", "Practice",
             f"A CFG has E={e} edges, N={n} nodes & P={p} component(s). Calculate McCabe Cyclomatic Complexity V(G):",
             o, a, f"V(G) = {e} - {n} + 2({p}) = {vg}.")

    for o_t, m_t, p_t in [(2, 5, 14), (4, 7, 16), (3, 6, 9), (5, 8, 17), (1, 4, 7), (6, 9, 18)]:
        r = pert_calc(o_t, m_t, p_t)
        o, a = _pick(f"{r['te']} days", [f"{r['te']+1} days", f"{round((o_t+m_t+p_t)/3,2)} days", f"{m_t} days"], rng)
        push("M08 PERT", "Easy", "MIMP", "Practice",
             f"A task has Optimistic={o_t}d, Most Likely={m_t}d, Pessimistic={p_t}d. Find PERT Expected Duration:",
             o, a, f"Te = ({o_t} + 4*{m_t} + {p_t}) / 6 = {r['te']} days.")

    for mttf, mttr in [(950, 50), (1900, 100), (490, 10), (792, 8), (990, 10), (390, 10)]:
        r = reliability_calc(mttf, mttr)
        ans = f"MTBF={int(r['mtbf'])}h, {r['avail']}%"
        o, a = _pick(ans, [f"MTBF={mttf}h, {r['avail']}%", f"MTBF={int(r['mtbf'])}h, 100.0%", f"MTBF={mttf-mttr}h, {r['avail']}%"], rng)
        push("M07 Reliability", "Easy", "IMP", "Practice",
             f"System reliability shows MTTF={mttf}h and MTTR={mttr}h. Compute MTBF and Availability:",
             o, a, f"MTBF = {mttf}+{mttr} = {int(r['mtbf'])}h; Avail = {mttf}/{int(r['mtbf'])} = {r['avail']}%.")

    for n in (2, 3, 4, 5, 6):
        ans = f"{4*n+1} tests"
        o, a = _pick(ans, [f"{6*n+1} tests", f"{5**n} tests", f"{2*n+1} tests"], rng)
        push("M06 BVA", "Easy", "IMP", "Practice",
             f"For a function with {n} independent input variables, Standard BVA produces how many test cases?",
             o, a, f"Standard BVA = 4n + 1 = 4({n}) + 1 = {4*n+1} tests.")

    # Moderate numerical MCQs (FP, Halstead, EVM, Slack, Intermediate COCOMO) (36 Qs)
    for ufp, tdi in [(100, 35), (150, 40), (200, 45), (250, 30), (300, 50), (120, 60), (400, 25), (180, 55), (220, 35), (160, 45)]:
        r = fp_calc(ufp, tdi)
        o, a = _pick(f"{r['fp']} FP", [f"{ufp} FP", f"{round(ufp*(0.65+0.02*tdi),2)} FP", f"{round(r['fp']+15,2)} FP"], rng)
        push("M07 FuncPoint", "Moderate", "MIMP", "Practice",
             f"Given UFP={ufp} and TDI={tdi} across 14 factors, compute adjusted Function Points (FP):",
             o, a, f"VAF = 0.65 + 0.01({tdi}) = {r['vaf']}; FP = {ufp} * {r['vaf']} = {r['fp']}.")

    for pv, ev, ac in [(10000, 8000, 10000), (50000, 60000, 50000), (40000, 30000, 40000),
                       (80000, 100000, 80000), (25000, 20000, 25000), (60000, 48000, 60000), (90000, 90000, 75000), (30000, 24000, 20000)]:
        r = evm_calc(pv, ev, ac)
        ans = f"CPI={r['cpi']}, SPI={r['spi']}"
        o, a = _pick(ans, [f"CPI={r['spi']}, SPI={r['cpi']}", f"CPI={round(ac/ev,3)}, SPI={r['spi']}", f"CPI=1.000, SPI=1.000"], rng)
        push("M08 EVM", "Moderate", "IMP", "Practice",
             f"In EVM tracking: PV={pv}, EV={ev}, AC={ac}. Compute Cost Performance (CPI) & Schedule Performance (SPI):",
             o, a, f"CPI = EV/AC = {r['cpi']}; SPI = EV/PV = {r['spi']}.")

    for n1, n2, N1, N2 in [(8, 8, 30, 34), (10, 6, 40, 40), (16, 16, 50, 46), (4, 4, 15, 25), (12, 20, 60, 68), (6, 10, 35, 45)]:
        r = halstead_calc(n1, n2, N1, N2)
        ans = f"N={r['N']}, V={r['V']}"
        o, a = _pick(ans, [f"N={r['n']}, V={r['V']}", f"N={r['N']}, V={r['n']*r['N']}", f"N={N1}, V={round(r['V']/2,2)}"], rng)
        push("M07 Halstead", "Moderate", "MIMP", "Practice",
             f"Compute Halstead Program Length N and Volume V for n1={n1}, n2={n2}, N1={N1}, N2={N2}:",
             o, a, f"n={r['n']}, N={N1}+{N2}={r['N']}; V = {r['N']}*log2({r['n']}) = {r['V']}.")

    for base_e, eaf in [(100, 1.25), (200, 1.15), (150, 0.90), (80, 1.30), (300, 0.80), (120, 1.10)]:
        val = round(base_e * eaf, 2)
        o, a = _pick(f"{val} PM", [f"{base_e} PM", f"{round(base_e/eaf,2)} PM", f"{round(val+20,2)} PM"], rng)
        push("M09 COCOMO", "Moderate", "MIMP", "Practice",
             f"Nominal COCOMO effort is {base_e} PM and product EAF={eaf}. Find Intermediate COCOMO Effort:",
             o, a, f"E_adj = {base_e} x {eaf} = {val} Person-Months.")

    # More Moderate Case/Diagram/PERT Slack (8 Qs)
    for es, ls in [(0, 4), (2, 7), (5, 11), (8, 8), (12, 18), (6, 15)]:
        slk = ls - es
        o, a = _pick(f"{slk} days", [f"{slk+2} days", f"{es+ls} days", f"{max(0,slk-1)} days"], rng)
        push("M08 CPM", "Moderate", "IMP", "Practice",
             f"An activity has Earliest Start ES={es}d and Latest Start LS={ls}d. Compute its Total Float/Slack:",
             o, a, f"Slack = LS - ES = {ls} - {es} = {slk} days.")

    # Hard Numerical MCQs (Basic COCOMO + Halstead Effort + Worst-Case BVA) (28 Qs)
    for mode, kloc in [("Organic", 10), ("Organic", 25), ("Organic", 32), ("Organic", 50), ("Organic", 100),
                       ("Semi-Detached", 10), ("Semi-Detached", 20), ("Semi-Detached", 40), ("Semi-Detached", 60),
                       ("Embedded", 10), ("Embedded", 25), ("Embedded", 40), ("Embedded", 80)]:
        r = cocomo_basic(kloc, mode)
        ans = f"E={r['effort']} PM, D={r['time']}m"
        o, a = _pick(ans, [f"E={round(r['effort']*1.3,2)} PM, D={r['time']}m",
                           f"E={r['effort']} PM, D={round(r['time']*1.5,2)}m",
                           f"E={round(r['a']*kloc,2)} PM, D={round(r['c']*kloc,2)}m"], rng)
        push("M09 COCOMO", "Hard", "MIMP", "Practice",
             f"Compute Basic COCOMO Effort & Dev Time for a {kloc} KLOC {mode} project:",
             o, a, f"E={r['a']}*({kloc})^{r['b']}={r['effort']} PM; D={r['c']}*({r['effort']})^{r['d']}={r['time']} mo.")

    for preds, comps in [(7, 2), (10, 3), (5, 2), (8, 2), (6, 3)]:
        vg = preds + comps  # wait: per component V(G)_total = sum(preds_i + 1) = total_preds + P
        o, a = _pick(f"{vg}", [f"{preds+1}", f"{vg+2}", f"{preds}"], rng)
        push("M07 Cyclomatic", "Hard", "MIMP", "Practice",
             f"A program has P={comps} disconnected components containing {preds} total binary predicates. Total V(G)?",
             o, a, f"Total V(G) across P components = Sum(Pred_i + 1) = {preds} + {comps} = {vg}.")

    for n_v in (3, 4):
        ans = f"{5**n_v} tests"
        o, a = _pick(ans, [f"{4*n_v+1} tests", f"{6*n_v+1} tests", f"{2**n_v} tests"], rng)
        push("M06 BVA", "Hard", "IMP", "Practice",
             f"How many test cases are generated under Worst-Case Boundary Value Analysis for {n_v} variables?",
             o, a, f"Worst-Case BVA tests all 5^n combinations = 5^{n_v} = {5**n_v} test cases.")

    for o_t, p_t in [(4, 22), (3, 21), (2, 26), (5, 29)]:
        var = round(((p_t - o_t) / 6.0) ** 2, 2)
        o, a = _pick(f"{var}", [f"{round((p_t-o_t)/6.0,2)}", f"{var*2}", f"{p_t-o_t}"], rng)
        push("M08 PERT", "Hard", "IMP", "Practice",
             f"If a PERT task has O={o_t}w and P={p_t}w, what is its Activity Variance (sigma^2)?",
             o, a, f"SD = ({p_t}-{o_t})/6 = {(p_t-o_t)/6:.1f}; Variance = SD^2 = {var}.")

    # Additional Easy (24), Moderate (30) & Hard (15) SE Qs for full 80E / 80M / 40H pool
    extra_defs = [
        ("Easy", "M01 Myths", "IMP", "Which statement exposes a classic 'Management Software Myth'?",
         "Adding more programmers to an already late software project delays it further (Brooks' Law)",
         ["Adding extra devs linearly halves delivery time", "Manual testing needs zero planning", "Waterfall tolerates daily scope pivots"]),
        ("Easy", "M02 SDLC", "IMP", "In incremental SDLC delivery, the very first delivered slice is known as the:",
         "Core Product (essential baseline functions)", ["Beta Hotfix", "Reverse Prototype", "Defect Audit"]),
        ("Easy", "M03 Reqs", "IMP", "Checking whether an SRS requirement statement has more than one valid interpretation verifies:",
         "Unambiguity", ["Portability", "Throughput", "Halstead Effort"]),
        ("Easy", "M04 Design", "IMP", "Breaking down high-level modules iteratively into finer detailed sub-steps is called:",
         "Stepwise Refinement (Top-Down Decomposition)", ["Code Obfuscation", "Big Bang Integration", "Beta Deployment"]),
        ("Easy", "M04 Struct", "IMP", "Which tabular design tool systematically maps multiple conditions cleanly to resulting actions?",
         "Decision Table", ["Gantt Bar Chart", "State Diagram", "Deployment Topology"]),
        ("Easy", "M05 UML", "MIMP", "Which UML behavioral diagram models parallel/forked workflows and swimlanes across roles?",
         "Activity Diagram", ["Class Diagram", "Object Diagram", "Component Diagram"]),
        ("Easy", "M05 UML", "IMP", "Which UML structural diagram captures an exact snapshot of concrete class instances at runtime?",
         "Object Diagram", ["Use Case Diagram", "Sequence Diagram", "Communication Diagram"]),
        ("Easy", "M06 Testing", "IMP", "Focused verification checking ONLY newly patched functionality without running the full suite is:",
         "Sanity Testing (narrow & deep subset of Regression)", ["Full Regression Suite", "Alpha Site Testing", "Worst-Case BVA"]),
        ("Easy", "M06 Testing", "IMP", "Which testing combines knowledge of internal code structure with functional input-output checks?",
         "Grey-Box Testing", ["Pure Alpha Testing", "CMM Auditing", "Delphi Estimation"]),
        ("Easy", "M10 Quality", "IMP", "Which McCall Quality Factor Group evaluates Adaptability, Reusability & Interoperability?",
         "Product Transition", ["Product Operation", "Product Revision", "CMM Level 1"]),
        ("Easy", "M11 SCM", "IMP", "In Git version control, which command records staged snapshots permanently into local repository history?",
         "git commit", ["git status", "git branch --list", "git diff"]),
        ("Easy", "M12 Agile", "MIMP", "Who acts as the servant-leader removing Sprint blockers and guarding Scrum rules?",
         "Scrum Master", ["Product Owner", "QA Beta Client", "Chief Architect"]),
        ("Easy", "M12 Agile", "IMP", "In Extreme Programming (XP), two engineers sharing one workstation as Driver and Navigator practice:",
         "Pair Programming", ["Big Bang Integration", "Delphi Survey", "Fagan Walkthrough"]),
    ]
    for d, bkt, pr, stem, right, wrongs in extra_defs:
        o, a = _pick(right, wrongs, rng)
        push(bkt, d, pr, "Practice", stem, o, a, right)

    for pred in (4, 5, 7, 8, 10, 11, 13, 14, 15, 16, 18):
        o, a = _pick(f"{pred+1} basis paths", [f"{pred} basis paths", f"{pred+2} basis paths", f"{pred*2} basis paths"], rng)
        push("M07 Cyclomatic", "Easy", "MIMP", "Practice",
             f"A function contains {pred} binary predicate nodes in its flow graph. Independent paths count:",
             o, a, f"V(G) = Predicates + 1 = {pred} + 1 = {pred+1}.")

    # 30 Moderate: Defect Density, Productivity, Statement/Branch Coverage, Robust BVA, Delphi/Scope
    for defects, kloc in [(12, 4), (30, 10), (45, 15), (24, 6), (50, 20), (18, 9), (60, 12), (36, 18)]:
        dd = round(defects / kloc, 2)
        o, a = _pick(f"{dd} defects/KLOC", [f"{dd*2} defects/KLOC", f"{kloc} defects/KLOC", f"{defects} defects/KLOC"], rng)
        push("M07 Metrics", "Moderate", "IMP", "Practice",
             f"A {kloc} KLOC subsystem logged {defects} defects during testing. Compute Defect Density:",
             o, a, f"Defect Density = Defects / KLOC = {defects} / {kloc} = {dd} defects/KLOC.")

    for fp_cnt, pm in [(120, 6), (200, 10), (180, 12), (240, 8), (300, 15), (150, 5), (210, 7), (320, 16)]:
        pr_val = round(fp_cnt / pm, 1)
        o, a = _pick(f"{pr_val} FP/PM", [f"{pr_val*2} FP/PM", f"{fp_cnt} FP/PM", f"{pm} FP/PM"], rng)
        push("M07 Metrics", "Moderate", "IMP", "Practice",
             f"A team delivered {fp_cnt} Function Points across {pm} Person-Months. Find Productivity rate:",
             o, a, f"Productivity = Size / Effort = {fp_cnt} / {pm} = {pr_val} FP/PM.")

    for n in (2, 3, 4, 5, 6, 7):
        o, a = _pick(f"{6*n+1} tests", [f"{4*n+1} tests", f"{5**n} tests", f"{2*n+1} tests"], rng)
        push("M06 BVA", "Moderate", "MIMP", "Practice",
             f"How many test cases does ROBUST Boundary Value Analysis generate for {n} independent inputs?",
             o, a, f"Robust BVA adds Min-1 & Max+1 per variable = 6n + 1 = {6*n+1} tests.")

    for cv, ev, ac in [(-2000, 8000, 10000), (5000, 55000, 50000), (-4000, 16000, 20000),
                       (6000, 46000, 40000), (-5000, 25000, 30000), (3000, 33000, 30000), (-1500, 8500, 10000), (4000, 24000, 20000)]:
        o, a = _pick(f"CV = {cv}", [f"CV = {ac-ev+500}", f"CV = {ev+ac}", f"CV = {abs(cv)*2}"], rng)
        push("M08 EVM", "Moderate", "IMP", "Practice",
             f"Project tracks Earned Value EV={ev} and Actual Cost AC={ac}. Compute Cost Variance (CV):",
             o, a, f"CV = EV - AC = {ev} - {ac} = {cv} ({'Over' if cv<0 else 'Under'} budget).")

    # 16 Hard: COCOMO Average Staffing (E/D) & Halstead Effort / Maintainability / Cost Variance Trap
    for mode, kloc in [("Organic", 15), ("Organic", 40), ("Organic", 75), ("Semi-Detached", 15),
                       ("Semi-Detached", 30), ("Semi-Detached", 50), ("Embedded", 15), ("Embedded", 30), ("Embedded", 60)]:
        r = cocomo_basic(kloc, mode)
        ans = f"{r['staff']} persons"
        o, a = _pick(ans, [f"{round(r['staff']*2,2)} persons", f"{r['effort']} persons", f"{r['time']} persons"], rng)
        push("M09 COCOMO", "Hard", "MIMP", "Practice",
             f"For a {kloc} KLOC {mode} Basic COCOMO project, compute average project Staffing (persons):",
             o, a, f"E={r['effort']} PM, D={r['time']}m -> Avg Staff = E / D = {r['staff']} persons.")

    for n1, n2, N1, N2 in [(10, 6, 40, 24), (8, 8, 25, 25), (12, 20, 50, 70), (16, 16, 60, 40), (14, 18, 45, 55), (20, 12, 80, 48)]:
        r = halstead_calc(n1, n2, N1, N2)
        ans = f"D={r['D']}, E={r['E']}"
        o, a = _pick(ans, [f"D={r['D']}, E={r['V']}", f"D={round(r['D']*2,2)}, E={r['E']}", f"D={n1/2}, E={r['N']}"], rng)
        push("M07 Halstead", "Hard", "IMP", "Practice",
             f"Find Halstead Program Difficulty D and Effort E when n1={n1}, n2={n2}, N1={N1}, N2={N2}:",
             o, a, f"D=(n1/2)*(N2/n2)={r['D']}; Volume={r['V']} -> Effort E=D*V={r['E']}.")

    return easy + mod + hard


def generate_se_mcq_suite(seed: int = 9090) -> dict:
    all_q = _build_se_200_pool(seed=seed)
    rng = random.Random(seed + 13)
    easy = [q for q in all_q if q[2] == "Easy"]
    mod = [q for q in all_q if q[2] == "Moderate"]
    hard = [q for q in all_q if q[2] == "Hard"]
    rng.shuffle(easy)
    rng.shuffle(mod)
    rng.shuffle(hard)

    assert len(easy) >= 80 and len(mod) >= 80 and len(hard) >= 40, (
        f"Need 80E/80M/40H, got {len(easy)}E/{len(mod)}M/{len(hard)}H"
    )
    topic_100 = easy[:40] + mod[:40] + hard[:20]
    rng.shuffle(topic_100)
    mock1 = easy[40:60] + mod[40:60] + hard[20:30]
    mock2 = easy[60:80] + mod[60:80] + hard[30:40]
    rng.shuffle(mock1)
    rng.shuffle(mock2)

    stems = [q[5] for q in topic_100 + mock1 + mock2]
    assert len(stems) == 200 and len(set(stems)) == 200
    return {"topic_100": topic_100, "mocks": [mock1, mock2]}
