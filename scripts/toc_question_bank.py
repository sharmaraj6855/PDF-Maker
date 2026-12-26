"""Verified Theory of Computation Construction/Problem Drills & MCQ Bank for BPSC TRE 4.0.
Produces compact, high-diversity, zero-duplicate exam sets:
  1. 36 Step-by-Step Solved TOC Construction, Conversion & Theorem Problems
  2. 100 Unique Topic-Wise Solved MCQs (40 Easy / 40 Moderate / 20 Hard)
  3. 2 Full-Length Mock Tests x 50 Qs (= 100 Exam MCQs + Answer Keys)
"""
from __future__ import annotations

import random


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
        alt = f"Val-{step}"
        if alt not in seen:
            seen.add(alt)
            pool.append(alt)
        step += 1
    rng.shuffle(pool)
    return pool, pool.index(cs)


# ---------------------------------------------------------------------------
# 1. 36 SOLVED CONSTRUCTIONS, CONVERSIONS & PROOFS
# ---------------------------------------------------------------------------
def generate_toc_solved_problems() -> list[tuple[int, str, str, str, str, str]]:
    probs = [
        (1, "M01 Strings", "Easy",
         "For alphabet Sigma = {a, b}, count total strings of length <= 2 and differentiate eps vs {}:",
         "Len 0: 1 (eps), Len 1: 2, Len 2: 4 -> 7 strings; |{eps}|=1 whereas |{}|=0.", "7 strings"),
        (2, "M01 Chomsky", "MIMP",
         "Classify Grammar G: S -> aSb | eps vs G': S -> aB, B -> b:",
         "G has A -> gamma (Type 2 CFG); G' obeys A -> aB / a (Type 3 Right-Linear Regular).", "Type 2 & Type 3"),
        (3, "M02 MinDFA", "MIMP",
         "Min states in DFA over {0,1} accepting all binary numbers divisible by k=5:",
         "Mod-k remainders {0..k-1} require exact k states (q0 accept state).", "5 states"),
        (4, "M02 MinDFA", "MIMP",
         "Min DFA states for L = {w in {a,b}* : |w| mod 3 == 0}:",
         "States track length modulo 3 ({0, 1, 2}) -> 3 states with q0 final.", "3 states"),
        (5, "M02 Substring", "Moderate",
         "Min DFA states over {0,1} accepting strings containing substring '101':",
         "Track match prefix '', '1', '10', '101' -> length(|s|)+1 = 3+1 = 4 states.", "4 states"),
        (6, "M02 NthRight", "Hard",
         "Compare NFA vs min DFA states for {w in {0,1}* : 3rd symbol from RIGHT is '1'}:",
         "NFA guesses bit + shifts 2 steps = 4 states; min DFA remembers last 3 bits = 2^3 = 8 states!", "NFA=4, DFA=8"),
        (7, "M02 NFA->DFA", "Moderate",
         "Max possible DFA states when converting an n=6 state NFA via Subset Construction?",
         "Subset power-set P(Q) bounds worst-case DFA states at 2^n = 2^6 = 64.", "64 states"),
        (8, "M02 MooreMealy", "Easy",
         "For an input string of length 7, compare output lengths of Moore vs Mealy machines:",
         "Moore outputs initial state first (n+1 = 8 outputs); Mealy outputs on edges (n = 7).", "Moore=8, Mealy=7"),
        (9, "M03 Arden", "MIMP",
         "Solve regular equation R = 0 + R1 using Arden's Theorem:",
         "Matches R = Q + RP (Q=0, P=1, eps not in P) -> R = QP* = 0(1)*.", "01*"),
        (10, "M03 RE", "Easy",
         "Write RE over {a,b} for all strings starting with 'a' and ending with 'b':",
         "Mandatory prefix 'a', arbitrary middle (a+b)*, mandatory suffix 'b'.", "a(a+b)*b"),
        (11, "M03 RegId", "Moderate",
         "Simplify RE: (eps + a)* + a*(b + eps) using identities (x* = (eps+x)*):",
         "(eps+a)* = a*; thus expression simplifies cleanly to a*(b + eps) containing a*b + a*.", "a* + a*b = a*(eps+b)"),
        (12, "M03 PumpRL", "MIMP",
         "Show why L = {a^p : p is prime} is NOT regular:",
         "By Pumping Lemma for RL, pumping a^(p+k*m) yields composite lengths (e.g. m*(...)) breaking primality.", "Not Regular (CFL/CSL)"),
        (13, "M03 RegClos", "MIMP",
         "If L1 is Regular and L2 is Regular, is ~(L1 - L2)* guaranteed Regular?",
         "Regular languages are closed under Difference, Complement & Kleene Star -> Always Regular!", "Yes, Regular"),
        (14, "M04 Ambiguity", "MIMP",
         "Prove grammar S -> S + S | S * S | a is ambiguous on string 'a + a * a':",
         "Produces 2 distinct leftmost parse trees ((a+a)*a vs a+(a*a)) -> Ambiguous!", "2 Parse Trees"),
        (15, "M04 Simplify", "Moderate",
         "Remove unit production S -> A, A -> a | B, B -> b from CFG:",
         "Substitute reachable terminals directly: S -> a | b, A -> a | b, B -> b (drop B if unused).", "S -> a | b"),
        (16, "M04 CNF", "MIMP",
         "Convert A -> aBc into Chomsky Normal Form (CNF):",
         "Replace terminals by fresh vars X_a -> a, X_c -> c; binarize A -> X_a R1, R1 -> B X_c.", "A -> X_a R1, R1 -> B X_c"),
        (17, "M04 GNF", "Moderate",
         "Which form does S -> aSA | a belong to (CNF vs GNF)?",
         "RHS starts with exactly ONE terminal followed by 0+ non-terminals -> Greibach Normal Form!", "GNF"),
        (18, "M04 CNFSteps", "Moderate",
         "In CNF with N=|w|=5 terminal symbols, exact derivation steps needed in parse tree?",
         "Every CNF parse tree of string length n takes exactly 2n - 1 = 2(5) - 1 = 9 steps!", "2n - 1 = 9 steps"),
        (19, "M05 PDA", "MIMP",
         "Classify L1={wcw^R} vs L2={ww^R} over {a,b,c}: DPDA vs NPDA?",
         "L1 knows midpoint via marker 'c' (DCFL / DPDA); L2 must guess midpoint -> NPDA only!", "L1=DPDA, L2=NPDA"),
        (20, "M05 CFG->PDA", "Easy",
         "Construct 1-state empty-stack NPDA rule for CFG production A -> alpha:",
         "Pop variable A on stack and push alpha without consuming input: delta(q, eps, A) -> (q, alpha).", "(q, alpha)"),
        (21, "M05 NonCFL", "MIMP",
         "Classify L1 = {a^n b^n : n>=0} vs L2 = {a^n b^n c^n : n>=0} vs L3 = {ww}:",
         "L1 is DCFL (1 stack match); L2 & L3 copy-string fail CFL Pumping Lemma -> Type 1 CSL!", "L1=CFL, L2/L3=CSL"),
        (22, "M05 CFLClos", "MIMP",
         "If L1 is CFL and R is Regular, simplify class of (L1 intersect R) vs (L1 intersect L2):",
         "CFL intersect Regular is ALWAYS CFL; CFL intersect another CFL (e.g. a^n b^n c* cap a* b^n c^n) can fail CFL!", "CFL & Non-CFL"),
        (23, "M06 TM", "Moderate",
         "Minimum TM passes/concept to accept L = {a^n b^n c^n} over {a,b,c}:",
         "Scan Left->Right replacing one 'a' with X, one 'b' with Y, one 'c' with Z recursively until all marked.", "DTM Decides (CSL)"),
        (24, "M06 MultiTM", "Easy",
         "Does a 3-tape Nondeterministic TM recognize a larger language class than a 1-tape DTM?",
         "By Church-Turing & simulation theorem, 1-tape DTM simulates k-tape & NDTM -> Exact same RE class!", "Same Power (RE)"),
        (25, "M06 RecRE", "MIMP",
         "Suppose L is RE and its complement ~L is ALSO RE. What is L?",
         "Run both TMs in parallel dovetailing; one always halts accepting/rejecting -> L is Recursive!", "Recursive (Decidable)"),
        (26, "M07 Decide", "MIMP",
         "Are (1) Emptiness of DFA and (2) Equivalence of two CFGs Decidable?",
         "DFA emptiness = Graph BFS (Decidable); CFG Equivalence L1=L2 is Undecidable!", "(1) Yes, (2) No"),
        (27, "M07 Halt", "MIMP",
         "Exact classification of Halting Problem HALT_TM = {<M, w> : M halts on w}:",
         "UTM simulates M on w and accepts if M halts (RE), yet may loop forever -> RE but Undecidable!", "RE & Undecidable"),
        (28, "M07 Rice", "MIMP",
         "By Rice's Theorem, is 'Does TM M accept at least 10 strings?' Decidable?",
         "Depends purely on L(M) (non-trivial semantic property) -> Undecidable by Rice's Theorem!", "Undecidable"),
        (29, "M07 RiceTrap", "Hard",
         "Is 'Does TM M have <= 12 states?' Undecidable by Rice's Theorem?",
         "NO! State count is a SYNTACTIC property of M's encoding, inspectable directly -> Decidable!", "Decidable (Syntactic)"),
        (30, "M07 PCP", "Moderate",
         "Solve PCP lists A=(1, 10111, 10) and B=(111, 10, 0) for sequence indices:",
         "Try sequence (2,1,1,3): A=10111+1+1+10=10111110, B=10+111+111+0=10111110 -> Match! (General PCP undecidable).", "(2, 1, 1, 3) Match"),
        (31, "M08 Comp", "Easy",
         "Classify Minimum Spanning Tree (Kruskal) vs 0/1 Knapsack Decision problem:",
         "Kruskal O(E log E) in Class P; 0/1 Knapsack Decision is NP-Complete.", "P and NPC"),
        (32, "M08 Reduce", "Hard",
         "Suppose X <=_p Y (X reduces poly-time to Y). If Y is in P, what is guaranteed about X?",
         "Poly-time reduction maps X into Y solver -> X MUST also belong to P!", "X in P"),
        (33, "M08 Cook", "MIMP",
         "What landmark result did Stephen Cook (1971) prove for Boolean Satisfiability (SAT)?",
         "Every NP problem poly-reduces to SAT -> SAT was the FIRST proven NP-Complete problem!", "SAT is NP-Complete"),
        (34, "M04 InhAmb", "Hard",
         "Give classic example of Inherently Ambiguous CFL (NO unambiguous CFG exists):",
         "L = {a^i b^j c^k : i=j OR j=k} forces double trees for {a^n b^n c^n} under ANY CFG!", "{a^i b^j c^k: i=j or j=k}"),
        (35, "M03 Myhill", "Hard",
         "By Myhill-Nerode Theorem, minimum states in DFA for L equals:",
         "Exact number of equivalence classes of indistinguishability relation R_L (finite iff L Regular!).", "Index of R_L"),
        (36, "M08 PvsNP", "Moderate",
         "If any NP-Complete problem (e.g., 3-SAT) is solved in O(n^4) deterministic time, what follows?",
         "Since all NP reduces poly-time to 3-SAT, P = NP holds immediately!", "P = NP"),
    ]
    assert len(probs) == 36
    return probs


# ---------------------------------------------------------------------------
# 2. CURATED PYQs + DIVERSE 200-QUESTION BANK (80E / 80M / 40H)
# ---------------------------------------------------------------------------
CURATED_TOC_PYQS: list[tuple] = [
    ("M01 Chomsky", "Easy", "MIMP", "BPSC TRE PYQ",
     "In the Chomsky Hierarchy, Context-Free Grammars (Type-2) are recognized by which abstract machine?",
     ["Finite Automaton", "Pushdown Automaton (PDA)", "Linear Bounded Automaton (LBA)", "Turing Machine only"], 1,
     "Type-3 -> FA, Type-2 -> PDA, Type-1 -> LBA, Type-0 -> Turing Machine."),
    ("M05 CFLClos", "Moderate", "MIMP", "BPSC TRE PYQ",
     "Context-Free Languages (CFLs) are CLOSED under union, concatenation and Kleene star, but NOT closed under:",
     ["Reversal and Homomorphism", "Intersection and Complement", "Substitution", "Intersection with a Regular Language"], 1,
     "CFLs are NOT closed under intersection (of 2 CFLs), complement, or set difference."),
    ("M04 CNF", "Easy", "MIMP", "BPSC TRE PYQ",
     "In Chomsky Normal Form (CNF), every non-S -> eps production rule strictly takes the format:",
     ["A -> aB | a", "A -> BC or A -> a (2 non-terminals or 1 terminal)", "A -> B only", "aA -> Bb"], 1,
     "CNF strictly restricts rules to A -> BC (2 non-terminals) or A -> a (1 terminal)."),
    ("M07 Halt", "Moderate", "MIMP", "BPSC TRE PYQ",
     "What is the exact computability classification of the Halting Problem for Turing Machines?",
     ["Decidable (Recursive)", "Recursively Enumerable (Semi-decidable) but Undecidable",
      "Context-Free Language", "Regular Language"], 1,
     "Halting Problem HALT_TM is Turing-Recognizable (RE) yet provably Undecidable (not Recursive)."),
    ("M02 NFA/DFA", "Easy", "MIMP", "BPSC TRE PYQ",
     "Comparing computational power of Deterministic Finite Automata (DFA) vs Non-Deterministic (NFA):",
     ["NFA recognizes strictly more languages", "DFA and NFA recognize the EXACT same class (Regular Languages)",
      "DFA cannot handle loops", "NFA can recognize {a^n b^n}"], 1,
     "Subset construction proves every NFA has an equivalent DFA recognizing Regular Languages."),
    ("M03 Pump", "Moderate", "MIMP", "BPSC TRE PYQ",
     "What is the correct purpose and limitation of the Pumping Lemma for Regular Languages?",
     ["Proves a language IS definitely regular", "Necessary condition used strictly to prove a language is NOT regular (negative test)",
      "Minimizes DFA states", "Translates CFG to GNF"], 1,
     "Satisfying Pumping Lemma does NOT guarantee regularity; failing it proves non-regularity!"),
    ("M03 Arden", "Moderate", "IMP", "GATE PYQ",
     "Arden's Theorem states equation R = Q + RP (where eps not in P) has the unique solution:",
     ["R = P*Q", "R = QP*", "R = Q + P", "R = (QP)*"], 1,
     "Arden's solution to R = Q + RP is R = QP*; left-recursive form R = Q + PR yields R = P*Q."),
    ("M06 RecRE", "Moderate", "MIMP", "GATE PYQ",
     "If a language L is Recursively Enumerable (RE) AND its complement ~L is also RE, then L MUST be:",
     ["Regular", "Recursive (Decidable)", "Non-RE", "Ambiguous"], 1,
     "Dovetailing TMs for L and ~L guarantees one halts in finite time -> Recursive (Decidable)!"),
    ("M07 Rice", "Hard", "MIMP", "GATE PYQ",
     "Rice's Theorem proves that:",
     ["Every property of DFA states is undecidable", "Every non-trivial semantic property of the language accepted by a TM is Undecidable",
      "Every CFG problem is decidable", "PCP is solvable in polynomial time"], 1,
     "Any non-trivial property of L(M) (emptiness, finiteness, regularity) is Undecidable."),
    ("M05 PDA", "Moderate", "MIMP", "UGC NET PYQ",
     "Which statement accurately compares Deterministic PDA (DPDA) and Non-Deterministic PDA (NPDA)?",
     ["DPDA == NPDA in language power", "NPDA is STRICTLY MORE POWERFUL than DPDA (e.g. palindromes {ww^R})",
      "DPDA accepts all Type 1 CSLs", "NPDA accepts only Regular languages"], 1,
     "Unlike FA where DFA == NFA and TM where DTM == NTM, for PDAs NPDA strictly exceeds DPDA!"),
    ("M08 Cook", "Easy", "IMP", "UGC NET PYQ",
     "Which decision problem was proven by Stephen Cook's Theorem (1971) to be the FIRST NP-Complete problem?",
     ["Traveling Salesman Optimization", "Boolean Satisfiability (SAT)", "Dijkstra Shortest Path", "Halting Problem"], 1,
     "Cook-Levin proved every problem in NP reduces in poly-time to SAT."),
    ("M02 Moore", "Easy", "IMP", "UGC NET PYQ",
     "In Finite State Machines with Output, how do Moore Machines differ from Mealy Machines?",
     ["Moore output depends ONLY on current state (n+1 outputs for length n); Mealy depends on state + current input",
      "Mealy output depends only on state", "Moore has fewer states always", "Mealy needs a stack"], 0,
     "Moore binds outputs inside states; Mealy attaches outputs onto transition edges."),
]


def _build_toc_200_pool(seed: int = 1111) -> list[tuple]:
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

    for rec in CURATED_TOC_PYQS:
        push(*rec)

    # Curated Conceptual Questions across M01-M08
    concept_defs = [
        # EASY (~32)
        ("Easy", "M01 Basics", "MIMP", "What is the key difference between empty string (eps) and empty language ({} / phi)?",
         "eps has length 0 whereas {eps} has cardinality 1, and {} contains 0 strings",
         ["Both contain 1 string", "eps has length 1", "{} = {eps} always"]),
        ("Easy", "M01 Chomsky", "MIMP", "Which automaton recognizes Type-1 Context-Sensitive Languages (CSL) with rule |alpha| <= |beta|?",
         "Linear Bounded Automaton (LBA)", ["Deterministic Finite Automaton", "Pushdown Automaton", "Counter-free Circuit"]),
        ("Easy", "M01 Grammar", "IMP", "In Type-3 Right-Linear Regular Grammar, productions follow which restricted pattern?",
         "A -> aB or A -> a (at most one non-terminal on RIGHT)", ["aA -> Bb", "A -> BC", "AB -> a"]),
        ("Easy", "M02 DFA", "MIMP", "In formal DFA definition (Q, Sigma, delta, q0, F), the transition function delta maps:",
         "Q x Sigma -> Q (exact single next state per symbol)", ["Q x (Sigma U {eps}) -> 2^Q", "Q -> Q x Gamma", "Q x Tape -> Q"]),
        ("Easy", "M02 Min", "IMP", "Which theorem/algorithm yields the unique minimal DFA by merging indistinguishable state equivalence classes?",
         "Myhill-Nerode / Table-Filling Partition Refinement", ["CYK Algorithm", "Greibach Normalization", "Cook-Levin Reduction"]),
        ("Easy", "M03 RE", "IMP", "According to Kleene's Theorem, the class of languages denoted by Regular Expressions equals:",
         "Finite Automata Languages (Regular Languages)", ["Context-Free Languages", "Recursive Languages", "Context-Sensitive Languages"]),
        ("Easy", "M03 Closure", "MIMP", "Which operation are BOTH Regular Languages and Context-Free Languages CLOSED under?",
         "Union, Concatenation, Kleene Star & Reversal", ["Complement", "Intersection", "Set Difference"]),
        ("Easy", "M04 CFG", "IMP", "A Context-Free Grammar G is ambiguous if there exists at least one string in L(G) with:",
         "Two or more distinct Parse Trees (or 2+ leftmost derivations)", ["Only 1 parse tree", "Epsilon production", "Unit production"]),
        ("Easy", "M04 Simpl", "MIMP", "What is the mandatory safe order when simplifying a Context-Free Grammar?",
         "Remove Useless/Unreachable symbols or Null(eps) -> Unit -> Useless", ["Convert CNF before removing eps", "Remove terminals first", "Delete start symbol S"]),
        ("Easy", "M04 GNF", "IMP", "Every production in Greibach Normal Form (GNF) takes the clean top-down parsing format:",
         "A -> a alpha (single terminal followed by 0+ non-terminals)", ["A -> BC", "A -> aB | Ba", "AB -> C"]),
        ("Easy", "M05 PDA", "MIMP", "In a Pushdown Automaton, the two equivalent acceptance modes for NPDAs are:",
         "Acceptance by Final State and Acceptance by Empty Stack", ["Acceptance by Halting & Rejecting", "Acceptance by 2-Tape Match", "Deterministic only"]),
        ("Easy", "M06 TM", "MIMP", "Who proposed the Church-Turing Thesis equating intuitive computable functions with Turing Machines?",
         "Alonzo Church & Alan Turing (1936)", ["Noam Chomsky & Emil Post", "Stephen Cook & John Hopcroft", "George Mealy & Edward Moore"]),
        ("Easy", "M06 UTM", "IMP", "A Universal Turing Machine (UTM) models the theoretical ancestor of modern stored-program CPUs because:",
         "It simulates ANY arbitrary TM description <M, w> encoded on its own tape", ["It has 0 states", "It uses only a stack", "It solves the Halting Problem"]),
        ("Easy", "M07 PCP", "MIMP", "For alphabet |Sigma| >= 2, the Post Correspondence Problem (PCP) is:",
         "Undecidable (Semi-decidable / RE)", ["Decidable in O(n^2)", "Regular", "Deterministic Context-Free"]),
        ("Easy", "M07 Decide", "MIMP", "Which problem is DECIDABLE for both Regular Languages (DFA) and Context-Free Grammars (CFG)?",
         "Membership Problem (w in L?) and Emptiness Problem (L == empty?)", ["Equivalence L1 == L2", "Ambiguity check", "Whether L == Sigma*"]),
        ("Easy", "M08 Complex", "MIMP", "Class NP consists strictly of decision problems whose YES certificates can be:",
         "Verified in Polynomial Time by a deterministic TM (or solved by NDTM)", ["Solved in O(1)", "Proven undecidable", "Accepted by DFA only"]),
        ("Easy", "M08 Hard", "IMP", "By definition, NP-Complete problems are precisely the intersection:",
         "NP intersect NP-Hard", ["P intersect NP-Hard", "PSPACE minus NP", "Regular intersect CFL"]),

        # MODERATE (~28)
        ("Moderate", "M01 Closure", "IMP", "What is the exact relationship between Kleene Closure Sigma* and Positive Closure Sigma+?",
         "Sigma+ = Sigma* - {eps} (Sigma+ includes eps iff eps in base L)", ["Sigma+ = Sigma* U {eps}", "Both always forbid eps", "Sigma+ is finite"]),
        ("Moderate", "M03 Ident", "IMP", "Which Regular Expression identity is FALSE?",
         "(a + b)* == a* + b*", ["(a*)* == a*", "a*a* == a*", "(a*b*)* == (a + b)*"]),
        ("Moderate", "M04 Ambig", "MIMP", "If L = L1 U L2 is an Inherently Ambiguous CFL, which statement is true?",
         "EVERY CFG generating L is ambiguous (no unambiguous CFG exists for L)", ["Only one CFG is ambiguous", "L must be Regular", "L is undecidable"]),
        ("Moderate", "M05 CFLTrap", "MIMP", "If L1 is Context-Free and R is Regular, what is L1 intersect R?",
         "Always Context-Free (CFL closed under Regular Intersection!)", ["Never Context-Free", "Always Regular", "Undecidable"]),
        ("Moderate", "M05 DCFL", "IMP", "Unlike general CFLs, Deterministic Context-Free Languages (DCFLs accepted by DPDA) ARE closed under:",
         "Complement (via halting DPDA state swap!)", ["Union of any two DCFLs", "Intersection of two DCFLs", "Reversal"]),
        ("Moderate", "M06 TMVar", "MIMP", "Which Turing Machine extension actually INCREASES the set of recognizable languages?",
         "NONE of them (Multi-tape, Multi-track & NDTM all recognize exact same RE class!)", ["2-Tape TM", "Nondeterministic TM", "Stay-Option TM"]),
        ("Moderate", "M07 CFLUndec", "MIMP", "Which decision problem is DECIDABLE for DFAs yet UNDECIDABLE for Context-Free Grammars (CFGs)?",
         "Equivalence (L(G1) == L(G2)) and Universality (L(G) == Sigma*)", ["Membership (w in L)", "Emptiness (L == {})", "Finiteness (|L| < inf)"]),
        ("Moderate", "M07 RecProps", "IMP", "Recursive (Decidable) languages are closed under:",
         "Union, Intersection, Complement, Concatenation & Kleene Star (ALL standard ops!)", ["Union only, NOT Complement", "None", "Complement only"]),
        ("Moderate", "M08 Reduce", "MIMP", "How is polynomial-time mapping reduction A <=_p B used to prove problem B is NP-Hard?",
         "Reduce a KNOWN NP-Complete problem A into candidate B (Known -> Target!)", ["Reduce target B into 3-SAT", "Prove B is Regular", "Check B with Pumping Lemma"]),
        ("Moderate", "M08 Halting", "IMP", "Why is the Halting Problem classified as NP-Hard yet NOT NP-Complete?",
         "Every NP problem reduces to HALT, yet HALT is Undecidable and therefore NOT inside NP!", ["HALT is in Class P", "HALT takes O(n) space", "SAT reduces nothing"]),

        # HARD (~14)
        ("Hard", "M03 Mix", "MIMP", "Classify language L = {a^m b^n : m, n >= 1}: Regular, CFL-not-Reg, or CSL?",
         "Regular (RE = aa*bb* — m and n are independent, no matching needed!)", ["Context-Free NOT Regular", "Context-Sensitive only", "Undecidable"]),
        ("Hard", "M03 EvenOdd", "MIMP", "Classify L = {a^n b^(n+2) : n >= 0} vs L' = {a^n b^n c^n : n >= 0}:",
         "L is Deterministic Context-Free (DCFL), while L' is Context-Sensitive (non-CFL)", ["Both are Regular", "Both are CFL", "L is Regular"]),
        ("Hard", "M04 CYK", "IMP", "After converting a CFG to Chomsky Normal Form (CNF), the CYK membership algorithm runs in time:",
         "O(n^3) dynamic programming time for string length n", ["O(n) always", "O(2^n) minimum", "Undecidable"]),
        ("Hard", "M05 NonReg", "MIMP", "Wait trap: Is L = {a^p b^q c^r : p=q OR q=r} deterministic context-free?",
         "NO — it is Ambiguous Context-Free (NPDA), inherently ambiguous!", ["Yes, Regular", "Yes, DPDA", "Recursively Enumerable only"]),
        ("Hard", "M07 RiceApp", "MIMP", "Which question about an arbitrary Turing Machine M IS Decidable (fails Rice's non-trivial semantic condition)?",
         "'Does TM M move its tape head to the left within the first 5 steps on blank input?' (Bounded/Syntactic!)",
         ["'Is L(M) empty?'", "'Is L(M) Finite?'", "'Does L(M) equal Sigma*?'"]),
    ]
    for d, bkt, pr, stem, right, wrongs in concept_defs:
        o, a = _pick(right, wrongs, rng)
        push(bkt, d, pr, "Practice", stem, o, a, right)

    # Programmatic TOC Numericals & Language Classification MCQs (50 Easy, 52 Moderate, 26 Hard)
    # 1. Min DFA Modulo-k & Divisible-by-k (20 Easy)
    for k in range(2, 14):
        ans = f"{k} states"
        o, a = _pick(ans, [f"{k+1} states", f"{max(1, k-1)} states", f"{2**min(k,5)} states"], rng)
        push("M02 MinDFA", "Easy", "MIMP", "Practice",
             f"What is the minimum number of states in a DFA over {{0,1}} accepting binary numbers divisible by {k}?",
             o, a, f"DFA tracks remainders 0..{k-1} mod {k} -> strictly {k} states (q0 accept).")

    for m in range(2, 10):
        ans = f"{m} states"
        o, a = _pick(ans, [f"{m+1} states", f"{m*2} states", f"2^{m} states"], rng)
        push("M02 LengthMod", "Easy", "MIMP", "Practice",
             f"How many minimum states does a DFA over {{a,b}} need to accept strings whose length |w| is a multiple of {m}?",
             o, a, f"Counting length mod {m} requires exactly {m} cycle states.")

    # 2. Substring DFA + NFA worst-case + Moore/Mealy outputs + String power counts (30 Easy)
    for sub in ("01", "101", "001", "1101", "0101", "1001", "11100", "01010"):
        ans = f"{len(sub)+1} states"
        o, a = _pick(ans, [f"{len(sub)} states", f"{len(sub)+2} states", f"{2**len(sub)} states"], rng)
        push("M02 Substring", "Easy", "MIMP", "Practice",
             f"Minimum states required in a DFA over {{0,1}} accepting strings containing substring '{sub}':",
             o, a, f"DFA tracks {len(sub)}+1 matched prefix stages -> {len(sub)+1} states.")

    for wlen in (4, 5, 6, 8, 10, 12, 15, 20):
        ans = f"Moore={wlen+1}, Mealy={wlen}"
        o, a = _pick(ans, [f"Moore={wlen}, Mealy={wlen+1}", f"Moore={wlen}, Mealy={wlen}", f"Moore={wlen+2}, Mealy={wlen}"], rng)
        push("M02 MooreMealy", "Easy", "IMP", "Practice",
             f"For an input string of length {wlen}, what exact output lengths do Moore and Mealy machines produce?",
             o, a, f"Moore emits start state symbol + {wlen} transitions = {wlen+1}; Mealy emits {wlen}.")

    for n_st in (3, 4, 5, 7, 8, 9, 10):
        ans = f"2^{n_st} ({1<<n_st})"
        o, a = _pick(ans, [f"{n_st}^2 ({n_st*n_st})", f"2*{n_st} ({2*n_st})", f"{n_st}!"], rng)
        push("M02 Subset", "Easy", "MIMP", "Practice",
             f"In the worst case, converting a {n_st}-state NFA into an equivalent DFA yields up to how many states?",
             o, a, f"Subset construction takes power-set 2^{n_st} = {1<<n_st} maximum DFA states.")

    # Moderate: Arden's, CNF steps 2n-1, Closure pairs, Language counts (52 Mod)
    for wlen in (3, 4, 5, 6, 7, 8, 9, 10, 12, 15):
        steps = 2 * wlen - 1
        o, a = _pick(f"{steps} steps", [f"{wlen} steps", f"{2*wlen} steps", f"{wlen*wlen} steps"], rng)
        push("M04 CNF", "Moderate", "MIMP", "Practice",
             f"In Chomsky Normal Form (CNF), deriving a string of length n={wlen} requires strictly how many steps?",
             o, a, f"A full binary CNF parse tree has n-1 variable splits + n terminal rules = 2({wlen})-1 = {steps} steps.")

    for n_k in range(1, 10):
        ans = f"NFA={n_k+1}, DFA=2^{n_k} ({1<<n_k})"
        o, a = _pick(ans, [f"NFA={n_k}, DFA={1<<n_k}", f"NFA={1<<n_k}, DFA={n_k+1}", f"NFA={n_k+1}, DFA={n_k*2}"], rng)
        push("M02 NthRight", "Moderate", "MIMP", "Practice",
             f"Compare NFA vs min DFA states for strings over {{0,1}} whose {n_k}-th symbol from RIGHT is '1':",
             o, a, f"NFA guesses at '1' + {n_k-1} shifts = {n_k+1} states; DFA must buffer last {n_k} bits = 2^{n_k} states!")

    for q_lit, p_lit in [("a", "b"), ("0", "1"), ("ab", "ba"), ("10", "01"), ("a", "ab"), ("01", "11")]:
        ans = f"{q_lit}({p_lit})*"
        o, a = _pick(ans, [f"({p_lit})*{q_lit}", f"({q_lit}{p_lit})*", f"{q_lit} + {p_lit}*"], rng)
        push("M03 Arden", "Moderate", "MIMP", "Practice",
             f"By Arden's Theorem, solve the regular language equation R = {q_lit} + R({p_lit}):",
             o, a, f"R = Q + RP (eps not in P) resolves cleanly to R = QP* = {q_lit}({p_lit})*.")

    closure_cases = [
        ("Union", "Regular", "Yes (Closed)"), ("Intersection", "Regular", "Yes (Closed)"),
        ("Complement", "Regular", "Yes (Closed)"), ("Difference", "Regular", "Yes (Closed)"),
        ("Union", "Context-Free (CFL)", "Yes (Closed)"), ("Intersection", "Context-Free (CFL)", "No (NOT Closed)"),
        ("Complement", "Context-Free (CFL)", "No (NOT Closed)"), ("Difference", "Context-Free (CFL)", "No (NOT Closed)"),
        ("Kleene Star", "Context-Free (CFL)", "Yes (Closed)"), ("Intersection with Regular", "Context-Free (CFL)", "Yes (Closed)"),
        ("Complement", "Recursive (Decidable)", "Yes (Closed)"), ("Union", "Recursive (Decidable)", "Yes (Closed)"),
        ("Union", "Recursively Enumerable (RE)", "Yes (Closed)"), ("Intersection", "Recursively Enumerable (RE)", "Yes (Closed)"),
        ("Complement", "Recursively Enumerable (RE)", "No (NOT Closed)"), ("Difference", "Recursively Enumerable (RE)", "No (NOT Closed)"),
    ]
    for op, fam, verdict in closure_cases:
        other = "No (NOT Closed)" if verdict.startswith("Yes") else "Yes (Closed)"
        o, a = _pick(verdict, [other, "Closed ONLY for empty alphabet", "Undecidable even on finite sets"], rng)
        push("M05 Closure", "Moderate", "MIMP", "Practice",
             f"Under the set operation '{op}', is the class of {fam} languages closed?",
             o, a, f"Closure table: {fam} under {op} -> {verdict}.")

    # Additional Mod/Hard: Decidability classification & Alphabet string count (26 Hard)
    decide_cases = [
        ("Membership (w in L(DFA)?)", "Decidable"), ("Emptiness (L(DFA) == empty?)", "Decidable"),
        ("Equivalence (L(DFA1) == L(DFA2)?)", "Decidable"), ("Finiteness of CFL (|L(CFG)| < inf?)", "Decidable"),
        ("Ambiguity of arbitrary CFG", "Undecidable"), ("Equivalence of two CFGs (L(G1)==L(G2)?)", "Undecidable"),
        ("Universality of CFG (L(G) == Sigma*?)", "Undecidable"), ("Intersection Emptiness of two CFGs", "Undecidable"),
        ("Halting Problem for TM (<M, w>)", "Undecidable (RE)"), ("Total Emptiness L(TM) == empty?", "Undecidable"),
        ("Regularity of L(TM) (Rice's Theorem)", "Undecidable"), ("PCP with >= 2 alphabet symbols", "Undecidable (RE)"),
        ("Membership in LBA (Context-Sensitive)", "Decidable"), ("Empty stack Equivalence of two DPDAs", "Decidable (Senizergues)"),
    ]
    for prob, ans in decide_cases:
        o, a = _pick(ans, ["Decidable" if "Undecidable" in ans else "Undecidable", "Regular Language", "NP-Complete only"], rng)
        push("M07 Decide", "Hard", "MIMP", "Practice",
             f"Determine the exact decidability status of decision problem: '{prob}':",
             o, a, f"TOC Decidability Matrix: '{prob}' is {ans}.")

    for sig_sz in (2, 3):
        for exact_l in (3, 4, 5, 6, 7):
            cnt = sig_sz ** exact_l
            o, a = _pick(f"{cnt} strings", [f"{sig_sz * exact_l} strings", f"{cnt * sig_sz} strings", f"{cnt - 1} strings"], rng)
            push("M01 Strings", "Hard" if exact_l >= 6 else "Moderate", "IMP", "Practice",
                 f"Over alphabet |Sigma| = {sig_sz}, how many distinct strings have exact length {exact_l}?",
                 o, a, f"|Sigma^n| = {sig_sz}^{exact_l} = {cnt} strings.")

    # Extra 20 Easy, 22 Moderate & 20 Hard unique TOC questions
    for gtype, auth, mach in [
        ("Type-0 Unrestricted", "Grammar aB -> bBa", "Turing Machine (TM)"),
        ("Type-1 Context-Sensitive", "Non-contracting |alpha|<=|beta|", "Linear Bounded Automaton (LBA)"),
        ("Type-2 Context-Free", "Rules A -> gamma (single LHS var)", "Pushdown Automaton (PDA)"),
        ("Type-3 Regular", "Rules A -> aB | a (Right-linear)", "Deterministic/Nondet Finite Automaton"),
    ]:
        other_m = [x[2] for x in [("","", "Turing Machine (TM)"),("","", "Linear Bounded Automaton (LBA)"),("","", "Pushdown Automaton (PDA)"),("","", "Deterministic/Nondet Finite Automaton")] if x[2] != mach]
        o, a = _pick(mach, other_m, rng)
        push("M01 Chomsky", "Easy", "MIMP", "Practice",
             f"Which automaton model corresponds exactly to Chomsky {gtype} ({auth})?",
             o, a, f"{gtype} languages are accepted cleanly by {mach}.")
        o2, a2 = _pick(gtype, [x for x in ["Type-0 Unrestricted", "Type-1 Context-Sensitive", "Type-2 Context-Free", "Type-3 Regular"] if x != gtype], rng)
        push("M01 Chomsky", "Easy", "MIMP", "Practice",
             f"Languages recognized strictly by a {mach} fall at which Chomsky Grammar level?",
             o2, a2, f"{mach} recognizes {gtype} languages.")

    for sub in ("000", "111", "1010", "0110", "10010", "00110", "110011", "10101"):
        # Ending with sub uses len(sub)+1 states
        ans = f"{len(sub)+1} states"
        o, a = _pick(ans, [f"{len(sub)} states", f"{len(sub)+2} states", f"{2**len(sub)} states"], rng)
        push("M02 EndSub", "Easy", "MIMP", "Practice",
             f"Minimum states in a DFA over {{0,1}} accepting strings ENDING with '{sub}':",
             o, a, f"Suffix KMP match requires |sub|+1 = {len(sub)+1} states.")

    for l_max in (2, 3, 4, 5):
        tot2 = (1 << (l_max + 1)) - 1
        o, a = _pick(f"{tot2} strings", [f"{1 << l_max} strings", f"{tot2 - 1} strings", f"{2 * l_max} strings"], rng)
        push("M01 Strings", "Easy", "IMP", "Practice",
             f"For binary alphabet Sigma={{0,1}}, total strings of length <= {l_max} (including eps) equals:",
             o, a, f"1 + 2 + ... + 2^{l_max} = 2^{l_max+1} - 1 = {tot2}.")

    # 22 Moderate: Compl/Product DFA sizes, Arden left-recursive, Language classes
    for s1, s2 in [(3, 4), (3, 5), (4, 5), (2, 5), (4, 6), (5, 6), (3, 7), (2, 7)]:
        prod = s1 * s2
        o, a = _pick(f"{prod} states", [f"{s1 + s2} states", f"{max(s1, s2)} states", f"{2**(s1+s2)} states"], rng)
        push("M02 Product", "Moderate", "MIMP", "Practice",
             f"Two minimal DFAs have {s1} and {s2} states. Upper bound on states in Product DFA for L1 intersect L2?",
             o, a, f"Product construction pairs Q1 x Q2 -> at most {s1} x {s2} = {prod} states.")

    for n_st in (4, 5, 6, 8, 10, 12):
        o, a = _pick(f"{n_st} states", [f"{2**n_st} states", f"{n_st+1} states", f"{n_st*2} states"], rng)
        push("M02 CompDFA", "Moderate", "MIMP", "Practice",
             f"If minimal DFA for Regular language L has {n_st} states, how many states does minimal DFA for complement ~L have?",
             o, a, f"Complement flips Final <-> Non-Final states leaving state count exact ({n_st} states)!")

    for q_lit, p_lit in [("1", "0"), ("b", "a"), ("01", "10"), ("a", "ba"), ("11", "00"), ("ba", "ab"), ("x", "y"), ("00", "11")]:
        ans = f"({p_lit})*{q_lit}"
        o, a = _pick(ans, [f"{q_lit}({p_lit})*", f"({p_lit}{q_lit})*", f"{p_lit}* + {q_lit}"], rng)
        push("M03 ArdenLeft", "Moderate", "MIMP", "Practice",
             f"Solve left-linear Arden equation R = {q_lit} + ({p_lit})R (where eps not in P):",
             o, a, f"Left-recursive form R = Q + PR simplifies uniquely to R = P*Q = ({p_lit})*{q_lit}.")

    # 20 Hard: Lang Classification Matrix, Complexity reductions, Moore<->Mealy state bounds
    lang_cls = [
        ("{a^n b^n : n >= 0}", "Deterministic Context-Free (DCFL)"),
        ("{a^n b^n c^n : n >= 0}", "Context-Sensitive (Not CFL)"),
        ("{ww : w in {a,b}*}", "Context-Sensitive (Not CFL)"),
        ("{ww^R : w in {a,b}*}", "Nondeterministic Context-Free (NPDA, Not DPDA)"),
        ("{wcw^R : w in {a,b}*}", "Deterministic Context-Free (DPDA)"),
        ("{a^p : p is prime}", "Context-Sensitive (Not Regular, Not CFL)"),
        ("{a^n b^m : n,m >= 0}", "Regular Language"),
        ("{a^(n^2) : n >= 1}", "Context-Sensitive (Not Regular, Not CFL)"),
        ("{a^n b^m c^n : n,m >= 0}", "Deterministic Context-Free (DCFL via middle skip)"),
        ("{a^i b^j c^k : i=j or j=k}", "Inherently Ambiguous CFL"),
        ("0/1 Knapsack Decision Problem", "NP-Complete"),
        ("3-SAT Boolean Satisfiability", "NP-Complete"),
        ("2-SAT (Implication Graph)", "Class P (Linear Time)"),
        ("Vertex Cover / Clique Decision", "NP-Complete"),
        ("All-Pairs Shortest Path (Floyd)", "Class P (O(V^3))"),
        ("Quantified Boolean Formula (TQBF)", "PSPACE-Complete"),
    ]
    cls_opts = list({c for _, c in lang_cls})
    for expr_s, c_ans in lang_cls:
        wr = [x for x in cls_opts if x != c_ans]
        rng.shuffle(wr)
        o, a = _pick(c_ans, wr[:3], rng)
        push("M05/08 Classify", "Hard", "MIMP", "Practice",
             f"Identify the TIGHTEST exact language / complexity class containing: {expr_s}",
             o, a, f"Canonical classification: {expr_s} belongs strictly to {c_ans}.")

    for st_m, out_a in [(4, 2), (5, 3), (6, 2), (3, 4)]:
        mx = st_m * out_a
        o, a = _pick(f"{mx} states", [f"{st_m} states", f"{st_m + out_a} states", f"{2**st_m} states"], rng)
        push("M02 Mealy->Moore", "Hard", "IMP", "Practice",
             f"Converting a {st_m}-state Mealy machine with {out_a} output symbols into an equivalent Moore machine creates at most:",
             o, a, f"Moore states split per distinct incoming edge output: at most |Q| x |Delta| = {st_m}*{out_a} = {mx} states.")

    return easy + mod + hard


def generate_toc_mcq_suite(seed: int = 1111) -> dict:
    all_q = _build_toc_200_pool(seed=seed)
    rng = random.Random(seed + 7)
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
