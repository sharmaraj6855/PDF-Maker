"""
Builds Modules 01-08 for BPSC TRE 4.0 Theory of Computation (strictly 1 full A4 page per module):
Covers 100% of every topic listed in the TOC syllabus with:
  - Simple beginner-friendly definitions, formal tuples & step-by-step conversions
  - Cambria vector SVGs (Chomsky + Mod-3 DFA, PDA Stack + Turing Machine, Complexity P/NP)
  - Centered transition/Chomsky/closure/decidability tables with MIMP / IMP / PYQ badges
"""
from __future__ import annotations

import os
from toc_notes_engine import (
    TEMP_DIR,
    pbadge as pb,
    pcluster,
    syn_badge,
)
from toc_svgs import (
    svg_chomsky_and_dfa,
    svg_complexity_classes,
    svg_pda_and_tm,
)


def build_toc_module_jobs() -> list[tuple[str, str, dict]]:
    os.makedirs(TEMP_DIR, exist_ok=True)
    jobs: list[tuple[str, str, dict]] = []

    # =========================================================================
    # MODULE 01: INTRODUCTION TO TOC & CHOMSKY HIERARCHY
    # =========================================================================
    m1_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>1.1 Formal Languages (`Sigma, Strings, Closures`) &amp; Applications</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Core Building Blocks:</strong> <strong>Alphabet (`Sigma`)</strong> = finite non-empty set of symbols (`{{0,1}}`). <strong>String (`w`)</strong> = finite sequence over `Sigma` (`|w|` = length). <strong>Empty String (`eps` / `lambda`)</strong> has length `0`; <strong>Empty Language (`{{}}` / `phi`)</strong> contains zero strings (`|{{eps}}| = 1 != |phi| = 0`!). Applications: compilers (lexers/parsers), regex search, hardware FSMs, protocol verification &amp; DNA string matching.</div>
      <p style='font-size:7.95pt;margin:2px 0'><strong>String &amp; Language Ops:</strong> Concatenation `L1·L2`, Reversal `w^R`, <strong>Kleene Closure (`Sigma*`)</strong> = `Sigma^0 U Sigma^1 U Sigma^2 ...` (ALWAYS includes `eps`), vs <strong>Positive Closure (`Sigma+`)</strong> = `Sigma* - {{eps}}` (`L+ = LL*`). Over binary `|Sigma|=2`, exact length `n` has `2^n` strings; length `<= n` has `2^(n+1) - 1`.</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>1.2 Chomsky Hierarchy (Types 0–3 Grammars &amp; Machines) {pb('PYQ')}</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      {svg_chomsky_and_dfa()}
      <table>
        <tr><th>Type</th><th>Language Class</th><th>Grammar Form (`alpha -> beta`)</th><th>Recognizing Automaton</th><th>Priority</th></tr>
        <tr><td><strong>Type 3</strong></td><td>Regular Language (RL)</td><td>`A -> aB | a` (Right) or `Ba | a` (Left)</td><td>Finite Automaton (DFA / NFA)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Type 2</strong></td><td>Context-Free (CFL)</td><td>`A -> gamma` (Single LHS Non-Terminal)</td><td>Pushdown Automaton (PDA)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Type 1</strong></td><td>Context-Sensitive (CSL)</td><td>`|alpha| <= |beta|` (Non-contracting)</td><td>Linear Bounded Automaton (LBA)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Type 0</strong></td><td>Recursively Enumerable (RE)</td><td>`alpha -> beta` (Unrestricted, 1+ Var in LHS)</td><td>Turing Machine (TM)</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Exam Tip:</strong> Strict containment: `Type 3 (Reg) &sub; Type 2 (CFL) &sub; Type 1 (CSL) &sub; Recursive &sub; Type 0 (RE)`. Memorize Grammar `G = (V, T, P, S)` 4-tuple!</div>
    </div>"""
    jobs.append(("01. Introduction to TOC, Closures & Chomsky Hierarchy", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_m01.pdf"),
        "module_label": "MODULE 01 · INTRODUCTION & CHOMSKY", "pill": "HIGH WEIGHTAGE · MIMP",
        "ch_tag": "CH 01", "ch_prio": "MIMP",
        "doc_title": "01. Introduction to TOC & Chomsky Hierarchy",
        "subtitle": "Alphabets, Strings, eps vs {}, Kleene/Positive Closure, Chomsky Types 0–3 & Grammars",
        "body_html": m1_html,
    }))

    # =========================================================================
    # MODULE 02: FINITE AUTOMATA (DFA, NFA, MINIMIZATION, MOORE & MEALY)
    # =========================================================================
    m2_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>2.1 Deterministic (DFA), Non-Deterministic (NFA), `eps`-NFA &amp; Conversions</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>5-Tuple FA Model:</strong> `M = (Q, Sigma, delta, q0, F)`. <strong>DFA</strong> (`delta: Q x Sigma -> Q`) has exact ONE transition per symbol from every state; <strong>NFA</strong> (`delta: Q x Sigma -> 2^Q`) allows multiple paths or dead ends; <strong>`eps`-NFA</strong> transitions without consuming input! <strong>Equivalence Theorem:</strong> `DFA == NFA == eps-NFA` in language power (all accept Regular Languages!).</div>
      <div class='grid2'>
        <table style='font-size:7.35pt'>
          <tr><th>Mod-3 DFA Table</th><th>Input `0`</th><th>Input `1`</th><th>Accept?</th></tr>
          <tr><td><strong>`-> q0` (Rem 0)</strong></td><td>`q0`</td><td>`q1`</td><td><strong>Yes (*)</strong></td></tr>
          <tr><td><strong>`q1` (Rem 1)</strong></td><td>`q2`</td><td>`q0`</td><td>No</td></tr>
          <tr><td><strong>`q2` (Rem 2)</strong></td><td>`q1`</td><td>`q2`</td><td>No</td></tr>
        </table>
        <div class='ex-box'><strong>Conversions &amp; Minimization:</strong>
          (1) <strong>`eps`-NFA &rarr; NFA:</strong> Compute `eps-closure(q)` preserving reachability;
          (2) <strong>NFA &rarr; DFA (Subset Construction):</strong> States become subsets of `Q` (`<= 2^n` worst case!);
          (3) <strong>DFA Minimization (Myhill-Nerode):</strong> Partition `{{F}}` vs `{{Q-F}}` iteratively by `delta(p,a), delta(q,a)` equivalence!
        </div>
      </div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>2.2 Moore vs Mealy Finite State Machines with Output &amp; Conversions</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <table>
        <tr><th>Parameter</th><th>Moore Machine</th><th>Mealy Machine</th><th>Priority</th></tr>
        <tr><td><strong>Output Function `lambda`</strong></td><td>Depends ONLY on Present State (`Q -> Delta`)</td><td>Depends on State + Input (`Q x Sigma -> Delta`)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Output String Length</strong></td><td><strong>`n + 1`</strong> symbols for input length `n` (emits `q0` first!)</td><td><strong>`n`</strong> symbols for input length `n`</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Conversion State Bound</strong></td><td>`Mealy -> Moore`: splits states per incoming output (`<= |Q|*|Delta|`)</td><td>`Moore -> Mealy`: push state output onto incoming edges (`<= |Q|`)</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Short Tricks (DFA Construction):</strong> Mod-`k` binary divisibility = `k` states | Containing/ending substring `w` = `|w|+1` states | `n`-th symbol from right is `'1'` = `NFA: n+1` vs `DFA: 2^n` states | Complement `~L` flips Final &harr; Non-final keeping EXACT same DFA state count!</div>
    </div>"""
    jobs.append(("02. Finite Automata: DFA, NFA, Minimization, Moore & Mealy", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_m02.pdf"),
        "module_label": "MODULE 02 · FINITE AUTOMATA", "pill": "DFA · NFA · MOORE/MEALY",
        "ch_tag": "CH 02", "ch_prio": "MIMP",
        "doc_title": "02. Finite Automata, Minimization & Output Machines",
        "subtitle": "DFA, NFA, eps-NFA, Subset Construction, Table Minimization, Equivalence, Moore vs Mealy",
        "body_html": m2_html,
    }))

    # =========================================================================
    # MODULE 03: REGULAR EXPRESSIONS, ARDEN & PUMPING LEMMA
    # =========================================================================
    m3_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>3.1 Regular Expressions, Identities, Arden's Theorem &amp; Linear Grammars</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Kleene's Theorem &amp; RE Identities:</strong> Regular Expressions (`phi, eps, a, R+S, RS, R*`) denote exact Regular Languages. Key laws: `R + phi = R`, `R·phi = phi`, `phi* = eps`, `(R*)* = R*`, `(a + b)* = (a*b*)* = (a* + b*)*` (Note: `(a+b)* != a* + b*`!).</div>
      <div class='grid2'>
        <div class='fml-box'>Arden's Theorem (FA &rarr; RE):<br>If `R = Q + RP` (and `eps not in P`), then `R = QP*`! (Left-recursive `R = Q + PR` yields `R = P*Q`).</div>
        <div class='ex-box'><strong>Solved Arden Example:</strong> Given `q1 = eps + q1(0) + q2(1)`, `q2 = q1(1)`. Substitute `q2`: `q1 = eps + q1(0 + 11)` &rarr; matches `Q=eps, P=0+11` &rarr; <strong>`q1 = (0 + 11)*`</strong>! <strong>RE &rarr; FA:</strong> Thompson's `eps`-NFA composition.</div>
      </div>
      <p style='font-size:7.95pt;margin:2px 0'><strong>Regular Grammars:</strong> Both pure <strong>Right-Linear</strong> (`A -> aB | a`) and pure <strong>Left-Linear</strong> (`A -> Ba | a`) generate exact Regular Languages (MIXING both in one grammar can generate non-regular CFLs like `S -> aSb`!).</p>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>3.2 Closure Properties, Pumping Lemma (Negative Test) &amp; Myhill-Nerode</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <table>
        <tr><th>Regular Property / Theorem</th><th>Exact Statement &amp; Exam Application</th><th>Priority</th></tr>
        <tr><td><strong>Regular Closure (Closed Under ALL!)</strong></td><td>Union, Intersection, Complement, Difference, Concat, Kleene `*`, Reversal, Homomorphism, Inv-Homo</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Pumping Lemma for Regular {pb('PYQ')}</strong></td><td>Any `z in L` with `|z| >= p` splits `z = uvw` (`|uv|<=p, |v|>=1`) where `uv^i w in L` for all `i>=0`. <strong>Used ONLY to disprove regularity!</strong> (`{{a^n b^n}}`, `{{a^p}}` non-regular)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Myhill-Nerode Theorem (IFF!)</strong></td><td>`L` is Regular <strong>IFF</strong> indistinguishability relation `R_L` has finitely many equivalence classes (exact min DFA state count!)</td><td>{pcluster()}</td></tr>
      </table>
      <div class='trap-box'><strong>Pumping Lemma &amp; Regular Traps:</strong> Pumping Lemma is a <em>necessary</em>, NOT sufficient condition (passing it never proves regularity — Myhill-Nerode is both necessary &amp; sufficient!). Every <strong>finite</strong> language is ALWAYS Regular!</div>
    </div>"""
    jobs.append(("03. Regular Expressions, Arden's Theorem, Closure & Pumping Lemma", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_m03.pdf"),
        "module_label": "MODULE 03 · REGULAR LANGUAGES", "pill": "ARDEN · PUMPING · CLOSURE",
        "ch_tag": "CH 03", "ch_prio": "MIMP",
        "doc_title": "03. Regular Expressions, Arden's & Pumping Lemma",
        "subtitle": "RE Identities, FA <-> RE Conversions, Linear Grammars, Closure Properties, Pumping Lemma & Myhill-Nerode",
        "body_html": m3_html,
    }))

    # =========================================================================
    # MODULE 04: CONTEXT-FREE GRAMMAR (CFG), AMBIGUITY & CNF / GNF
    # =========================================================================
    m4_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>4.1 CFG, Derivations, Parse Trees &amp; Ambiguity / Inherent Ambiguity</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Context-Free Grammar (`G = (V, T, P, S)`):</strong> Type-2 grammar where every production LHS is a SINGLE non-terminal `A -> gamma`. Replacing the leftmost variable at each step is <strong>Leftmost Derivation (LMD)</strong>; rightmost is <strong>RMD</strong>; hierarchical tree of variables is a <strong>Parse Tree</strong>.</div>
      <div class='ex-box'><strong>Ambiguous Grammar vs Inherent Ambiguity:</strong> A grammar is <em>ambiguous</em> if some string has <strong>`>= 2` distinct parse trees</strong> (e.g., `S -> S+S | S*S | a` parses `a+a*a` in 2 ways; fixed via precedence grammar!). An <strong>Inherently Ambiguous CFL</strong> (e.g. `L = {{a^i b^j c^k : i=j or j=k}}`) has NO unambiguous CFG at all!</div>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>4.2 CFG Simplification Pipeline, Chomsky Normal Form (CNF) &amp; GNF</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <table>
        <tr><th>CFG Step / Form</th><th>Mandatory Exact Rule &amp; Worked Conversion</th><th>Priority</th></tr>
        <tr><td><strong>Simplification Order</strong></td><td><strong>1. Null Removal (`eps`) &rarr; 2. Unit Removal (`A -> B`) &rarr; 3. Useless Symbols</strong> (Non-generating &amp; Unreachable)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Chomsky Normal Form (CNF)</strong> {pb('PYQ')}</td><td>Strictly <strong>`A -> BC`</strong> (2 vars) OR <strong>`A -> a`</strong> (1 terminal) [`S -> eps` allowed if `S` not on RHS]. Length `n` takes strictly <strong>`2n - 1` steps</strong> (`CYK` `O(n^3)`!)</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Greibach Normal Form (GNF)</strong></td><td>Strictly <strong>`A -> a alpha`</strong> (1 leading terminal followed by `0+` non-terminals!). Used directly for CFG&rarr;PDA conversion!</td><td>{pcluster()}</td></tr>
      </table>
      <div class='ex-box'><strong>Step-by-Step CNF Conversion Example:</strong> Given simplified CFG `S -> aSb | ab`: (1) Introduce terminal helpers `X -> a`, `Y -> b` &rarr; `S -> XSY | XY`; (2) Break >2 RHS variables via `R -> SY` &rarr; Final CNF: <strong>`S -> XR | XY`, `R -> SY`, `X -> a`, `Y -> b`</strong>!</div>
      <div class='tip-box'><strong>Simplification Trap:</strong> Eliminating Null (`eps`) productions can introduce NEW Unit (`A -> B`) productions, so ALWAYS remove `eps` BEFORE removing Unit productions, and drop Useless symbols LAST!</div>
    </div>"""
    jobs.append(("04. Context-Free Grammars, Ambiguity, Simplification, CNF & GNF", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_m04.pdf"),
        "module_label": "MODULE 04 · CONTEXT-FREE GRAMMARS", "pill": "CNF · GNF · AMBIGUITY",
        "ch_tag": "CH 04", "ch_prio": "MIMP",
        "doc_title": "04. Context-Free Grammar (CFG), Simplification, CNF & GNF",
        "subtitle": "Derivations, Parse Trees, Ambiguous Grammars, eps/Unit/Useless Removal, CNF & GNF Conversions",
        "body_html": m4_html,
    }))

    # =========================================================================
    # MODULE 05: PUSHDOWN AUTOMATA (PDA) & CFL CLOSURE / PUMPING LEMMA
    # =========================================================================
    m5_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>5.1 Pushdown Automaton (7-Tuple), Stack IDs &amp; DPDA vs NPDA</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Formal 7-Tuple PDA:</strong> `M = (Q, Sigma, Gamma, delta, q0, Z0, F)` adds an unbounded LIFO Stack (`Gamma` stack alphabet, initial bottom `Z0`). Transition `delta(q, a, X) -> (p, gamma)` consumes input `a` (or `eps`), pops stack top `X`, and pushes string `gamma`! Instantaneous Description `(q, w, alpha)` traces state, unread input &amp; stack.</div>
      {svg_pda_and_tm()}
      <table>
        <tr><th>PDA Variant / Equivalence</th><th>Language Recognition Power &amp; Exam Distinction</th><th>Priority</th></tr>
        <tr><td><strong>Final State vs Empty Stack</strong></td><td><strong>Equivalent for NPDAs!</strong> Every CFL accepted by final state is also accepted by empty stack (`&amp; vice versa`).</td><td>{pcluster()}</td></tr>
        <tr><td><strong>DPDA vs NPDA</strong> {pb('PYQ')}</td><td><strong>NPDA is STRICTLY MORE POWERFUL than DPDA!</strong> `wcw^R` (center marker) = DPDA (`DCFL`); `ww^R` (even palindrome) = NPDA only!</td><td>{pcluster()}</td></tr>
        <tr><td><strong>CFG &harr; PDA Construction</strong></td><td>For `A -> alpha`: `delta(q, eps, A) -> (q, alpha)`; match terminals `delta(q, a, a) -> (q, eps)` in 1-state empty-stack PDA!</td><td>{pcluster()}</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>5.2 CFL Closure Properties (TRAP!) &amp; CFL Pumping Lemma</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='grid2'>
        <div class='trap-box'><strong>CFL Closure Properties (MOST TESTED TOC PYQ!):</strong><br>
          <strong>CLOSED under:</strong> Union (`U`), Concatenation, Kleene (`*`), Reversal, Homomorphism, <strong>CFL &cap; Regular</strong>!<br>
          <strong>NOT CLOSED under:</strong> <strong>Intersection (`&cap;`)</strong>, <strong>Complement (`~`)</strong>, Set Difference (`-`)! (Wait: DCFLs ARE closed under Complement!)
        </div>
        <div class='ex-box'><strong>CFL Pumping Lemma (5-part split):</strong> Long string `z = uvwxy` (`|vwx| <= p, |vx| >= 1`) pumps BOTH `v` &amp; `x` simultaneously (`uv^i w x^i y in L`)! Proves <strong>`{{a^n b^n c^n}}`</strong> &amp; <strong>`{{ww}}`</strong> are NOT CFLs (`Type-1 CSL`).</div>
      </div>
    </div>"""
    jobs.append(("05. Pushdown Automata (PDA), DPDA vs NPDA & CFL Properties", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_m05.pdf"),
        "module_label": "MODULE 05 · PUSHDOWN AUTOMATA", "pill": "HIGH PYQ · CFL CLOSURE",
        "ch_tag": "CH 05", "ch_prio": "MIMP",
        "doc_title": "05. Pushdown Automata (PDA) & CFL Properties",
        "subtitle": "7-Tuple PDA, IDs, Final State vs Empty Stack, DPDA vs NPDA, CFG<->PDA, Pumping & Closure",
        "body_html": m5_html,
    }))

    # =========================================================================
    # MODULE 06: TURING MACHINES & CHURCH-TURING THESIS
    # =========================================================================
    m6_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>6.1 Turing Machine Model, IDs, Variations &amp; Church-Turing Thesis</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Formal 7-Tuple TM:</strong> `M = (Q, Sigma, Gamma, delta, q0, B, F)` where `Gamma` includes `Sigma` &amp; Blank symbol `B`. Transition `delta(q, X) = (p, Y, L/R)` reads tape symbol `X`, writes `Y`, and moves head Left/Right on an infinite bidirectional tape! <strong>ID:</strong> `u q v` indicates tape content `uv` with head scanning first symbol of `v` in state `q`.</div>
      <table>
        <tr><th>TM Variant / Concept</th><th>Description &amp; Equivalence Fact (Exam Focus)</th><th>Priority</th></tr>
        <tr><td><strong>Multi-Tape / Multi-Track TM</strong></td><td>`k` independent heads or tracks (`O(t^2)` slowdown on 1 tape) — <strong>EXACT SAME Power (RE)!</strong></td><td>{pcluster()}</td></tr>
        <tr><td><strong>Nondeterministic TM (NDTM)</strong></td><td>Branching BFS tree simulation by DTM — <strong>NO extra language power over DTM!</strong></td><td>{pcluster()}</td></tr>
        <tr><td><strong>Universal TM (UTM) &amp; Thesis</strong></td><td>Simulates any TM `&lt;M, w&gt;` on tape; <strong>Church-Turing Thesis:</strong> Intuitive algorithm == Turing Machine!</td><td>{pcluster()}</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>6.2 TM Construction Strategy, Recursive vs Recursively Enumerable (RE)</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='grid2'>
        <div class='ex-box'><strong>TM Design (`L = {{a^n b^n c^n}}`):</strong> Mark leftmost `'a'` &rarr; `'X'`, scan right marking `'b'` &rarr; `'Y'`, scan right marking `'c'` &rarr; `'Z'`, rewind left to `'X'` &amp; repeat until all symbols match (`q_accept`).</div>
        <div class='fml-box'><strong>Recursive (Decidable):</strong> TM halts in <strong>ACCEPT OR REJECT</strong> on EVERY input.<br>
          <strong>RE (Turing-Recognizable):</strong> Halts &amp; accepts if `w in L`, yet may loop forever if `w not in L`!<br>
          <strong>Theorem:</strong> `L` is Recursive <strong>IFF BOTH `L` and `~L` are RE!</strong>
        </div>
      </div>
      <div class='tip-box'><strong>Common Trap &amp; Summary:</strong> Unlike FA (deterministic) and TM (`DTM == NDTM == Multi-Tape`), ONLY <strong>PDAs</strong> gain extra power from nondeterminism (`NPDA &gt; DPDA`)!</div>
    </div>"""
    jobs.append(("06. Turing Machines, Church-Turing Thesis, Recursive & RE Languages", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_m06.pdf"),
        "module_label": "MODULE 06 · TURING MACHINES", "pill": "UTM · RECURSIVE VS RE",
        "ch_tag": "CH 06", "ch_prio": "MIMP",
        "doc_title": "06. Turing Machines, Variants & Computability",
        "subtitle": "7-Tuple TM, IDs, Multi-Tape/NDTM Equivalence, Universal TM, Church-Turing, Recursive vs RE",
        "body_html": m6_html,
    }))

    # =========================================================================
    # MODULE 07: DECIDABILITY, HALTING PROBLEM, PCP & RICE'S THEOREM
    # =========================================================================
    m7_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>7.1 Decidable vs Undecidable Problems, Halting Problem, PCP &amp; Rice's Theorem</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Decision Classes:</strong> A decision problem is <strong>Decidable</strong> if a halting TM answers YES/NO for every instance (Recursive); <strong>Undecidable</strong> if NO algorithm always halts (`HALT_TM` is RE-Undecidable; `~HALT_TM` is not even RE!). Diagonalization proves uncountably more languages exist than TMs!</div>
      <table>
        <tr><th>Problem / Theorem</th><th>Decidable?</th><th>Class &amp; Key Exam Proof / Concept</th><th>Priority</th></tr>
        <tr><td><strong>Halting `HALT_TM` &amp; `A_TM`</strong></td><td><strong>UNDECIDABLE</strong></td><td>Recognizable (`RE` via UTM), yet undecidable by Cantor diagonalization!</td><td>{pcluster()}</td></tr>
        <tr><td><strong>PCP &amp; Modified PCP (`|Sigma|>=2`)</strong></td><td><strong>UNDECIDABLE</strong></td><td>Post Correspondence (`w_i1...w_im == x_i1...x_im`); used to prove CFG ambiguity undecidable!</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Rice's Theorem {pb('PYQ')}</strong></td><td><strong>UNDECIDABLE</strong></td><td><strong>Every non-trivial semantic property of `L(M)` is Undecidable!</strong> (Syntactic M properties remain decidable!)</td><td>{pcluster()}</td></tr>
      </table>
    </div>
    <div class='sec-card'><div class='sec-hdr'><h2>7.2 Language Family Decidability Matrix &amp; Mapping Reductions (`A &lt;=_m B`)</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <table>
        <tr><th>Decision Question</th><th>Regular (DFA)</th><th>CFL (CFG)</th><th>Recursive / RE (TM)</th></tr>
        <tr><td><strong>Membership (`w in L?`) &amp; Emptiness (`L == phi?`)</strong></td><td><strong>Decidable</strong></td><td><strong>Decidable</strong> (`CYK`)</td><td>Undecidable (Semi-Dec for RE `w in L`)</td></tr>
        <tr><td><strong>Finiteness (`|L| &lt; inf?`)</strong></td><td><strong>Decidable</strong></td><td><strong>Decidable</strong></td><td><strong>Undecidable</strong></td></tr>
        <tr><td><strong>Equivalence (`L1 == L2?`) &amp; Totality (`L == Sigma*?`)</strong></td><td><strong>Decidable</strong></td><td><strong>UNDECIDABLE!</strong></td><td><strong>Undecidable</strong></td></tr>
      </table>
      <div class='tip-box'><strong>Reduction Direction Trick (`A &lt;=_m B`):</strong> If `A` reduces to `B`: (1) `B` Decidable &rarr; `A` Decidable; (2) `A` Undecidable &rarr; `B` Undecidable! Recursive closed under ALL ops; RE NOT closed under Complement/Difference!</div>
    </div>"""
    jobs.append(("07. Decidability, Halting Problem, PCP, Rice's Theorem & Reductions", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_m07.pdf"),
        "module_label": "MODULE 07 · DECIDABILITY & UNDECIDABILITY", "pill": "HALTING · PCP · RICE",
        "ch_tag": "CH 07", "ch_prio": "MIMP",
        "doc_title": "07. Decidability, Undecidability & Reductions",
        "subtitle": "Halting Problem, PCP/MPCP, Rice's Theorem, Mapping Reductions & Complete Decidability Table",
        "body_html": m7_html,
    }))

    # =========================================================================
    # MODULE 08: COMPUTATIONAL COMPLEXITY (P, NP, NPC, COOK'S & PSPACE)
    # =========================================================================
    m8_html = f"""
    <div class='sec-card'><div class='sec-hdr'><h2>8.1 Time/Space Complexity, Class P, NP, NP-Hard, NP-Complete &amp; PSPACE</h2><div class='hdr-badges'>{syn_badge(True)} {pb('MIMP')}</div></div>
      <div class='def-box'><strong>Intractability &amp; Complexity Classes:</strong> <strong>Polynomial Time (`O(n^k)`)</strong> problems are tractable (<strong>Class P</strong>: Sorting, Shortest Path, MST, 2-SAT, Primality); <strong>Exponential (`O(2^n)`)</strong> problems grow intractable. <strong>Class NP</strong> contains decision problems whose YES certificate is <em>verifiable in Polynomial Time</em> (equivalently solved by an NDTM in Poly-time!).</div>
      {svg_complexity_classes()}
      <table>
        <tr><th>Complexity Class</th><th>Formal Definition (`<=_p` Reduction)</th><th>Classic Examples</th><th>Priority</th></tr>
        <tr><td><strong>Class P</strong></td><td>Deterministic TM solves in `O(n^k)` time</td><td>Dijkstra, Kruskal MST, MergeSort, 2-SAT</td><td>{pcluster()}</td></tr>
        <tr><td><strong>Class NP</strong></td><td>Deterministic TM verifies certificate in `O(n^k)` (`P &sube; NP`)</td><td>All of `P`, Graph Coloring, Integer Factoring</td><td>{pcluster()}</td></tr>
        <tr><td><strong>NP-Hard</strong></td><td>Every `L in NP` reduces `L <=_p H` (Need NOT be in NP!)</td><td>TSP-Optimization, <strong>Halting Problem</strong></td><td>{pcluster()}</td></tr>
        <tr><td><strong>NP-Complete (NPC)</strong> {pb('PYQ')}</td><td><strong>`NP &cap; NP-Hard`</strong> (hardest problems inside NP!)</td><td><strong>SAT (Cook's 1st!)</strong>, 3-SAT, Clique, Vertex Cover, 0/1 Knapsack-Dec</td><td>{pcluster()}</td></tr>
        <tr><td><strong>PSPACE</strong></td><td>Solvable in Polynomial Tape Space (`P &sube; NP &sube; PSPACE &sube; EXPTIME`)</td><td>TQBF (PSPACE-Complete), Chess/Go generalized</td><td>{pcluster()}</td></tr>
      </table>
      <div class='tip-box'><strong>Cook-Levin Theorem &amp; `P vs NP` Trap:</strong> Stephen Cook (1971) proved <strong>SAT</strong> is NP-Complete via Turing tableau reduction. Solving ANY single NP-Complete problem in Poly-time collapses the entire hierarchy to `P = NP`!</div>
    </div>"""
    jobs.append(("08. Computational Complexity: P, NP, NP-Complete, Cook's & PSPACE", "MIMP", {
        "out_pdf": os.path.join(TEMP_DIR, "toc_m08.pdf"),
        "module_label": "MODULE 08 · COMPUTATIONAL COMPLEXITY", "pill": "P · NP · NPC · COOK",
        "ch_tag": "CH 08", "ch_prio": "MIMP",
        "doc_title": "08. Computational Complexity Classes & Reductions",
        "subtitle": "Time/Space Complexity, P vs NP, NP-Hard vs NP-Complete, Poly Reductions, Cook's Theorem & PSPACE",
        "body_html": m8_html,
    }))

    return jobs
