"""
Builds Subject folders 11-17 under f:\\PDF Maker\\BPSC TRE 4.0\\:
11. Theory_of_Computation
12. Artificial_Intelligence
13. IoT_and_Emerging_Trends
14. Society_Law_and_Ethics
15. E_Commerce
16. Multimedia
17. Art_of_Teaching_and_General_Skills
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from bpsc_tre4_engine import build_cheat_pdf, build_marks_analysis_pdf

BASE_OUT = r"f:\PDF Maker\BPSC TRE 4.0"


def main(include_pedagogy: bool = False):
    # =========================================================================
    # 11. Theory_of_Computation (STET Unit 11 + PG Verified TRE)
    # =========================================================================
    s11 = "Theory_of_Computation"
    d11 = os.path.join(BASE_OUT, "11.Theory_of_Computation")
    build_marks_analysis_pdf(
        os.path.join(d11, "TOC_Notes.pdf"), s11,
        "Theory of Computation (TOC)",
        "Scope: DFA/NFA & Minimization, Regular Expressions, Kleene/Arden, Pumping Lemma, Moore/Mealy, CFG/CNF/GNF, PDA, Turing Machines, Undecidability & PCP",
        (3, 3, 3, 3),
        "Steady PG core discriminator (~3 Qs in TRE Part III; ~5 Marks in STET Unit 11)! Questions consistently hit Chomsky Hierarchy matching (Language Class ↔ Automaton ↔ Grammar), Regular vs CFL Closure Properties (intersection/complement traps!), Pumping Lemma, and Decidability (Halting Problem / PCP).",
        [
            ("Chomsky Hierarchy, DFA/NFA & Regular Exprs", 1, 1, 1, 1, "High", "DFA vs NFA power, Epsilon-NFA, Arden's Theorem, Moore vs Mealy, Minimization"),
            ("CFG, Normal Forms (CNF/GNF) & PDA", 1, 1, 1, 1, "High", "Ambiguity, Chomsky/Greibach Normal Form, DPDA vs NPDA, L={a^n b^n}"),
            ("Closure Properties, Pumping Lemma & TM", 1, 1, 1, 1, "High", "Regular/CFL closures, Pumping Lemma, Turing Machine, Halting Problem, PCP"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "2 Qs — Chomsky Hierarchy Type-3 (Regular) → Finite Automata and Type-2 (CFL) → PDA matching."),
            ("TRE 2.0 (Dec 2023)", "3 Qs — Pumping Lemma (negative test for non-regularity!), `a^n b^n c^n` is CSL not CFL, Moore vs Mealy output timing."),
            ("TRE 3.0 & STET", "3 Qs (TRE) / ~5 Qs (STET) — CFL NOT closed under Intersection/Complement (D-trap!), CNF rule format (`A→BC | a`), and Halting Problem RE not Recursive!"),
        ],
        [
            "<strong>CFL Closure Trap (HIGHEST YIELD!):</strong> Context-Free Languages are CLOSED under Union, Concatenation, Kleene Star — but <strong>NOT CLOSED</strong> under <strong>Intersection</strong> or <strong>Complementation</strong>! (DCFL IS closed under complement!).",
            "<strong>Language Hierarchy Trap:</strong> <code>a^n b^n</code> = DCFL (PDA) | <code>ww^R</code> = CFL (NPDA only!) | <code>a^n b^n c^n</code> = CSL (LBA) | Pumping Lemma proves a language is <strong>NOT</strong> regular/CF (never proves it IS!).",
            "<strong>Decidability Split:</strong> Recursive (Decidable — TM halts on ALL inputs) ⊂ Recursively Enumerable (RE — TM halts only on YES inputs; e.g. <strong>Halting Problem</strong> &amp; <strong>PCP</strong> are RE/Undecidable!).",
        ],
        [
            "Memorize the 4-row Chomsky Hierarchy Table cold (Type 3→2→1→0 Grammar, Machine, Examples).",
            "Distinguish <strong>Moore Machine</strong> (output depends on State ONLY; length `n+1`) vs <strong>Mealy</strong> (output on State × Input; length `n`).",
            "Know Normal Forms: <strong>CNF</strong> = `A → BC` or `A → a` | <strong>GNF</strong> = `A → aα` (terminal followed by 0+ variables).",
        ],
    )
    c11_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Chomsky Hierarchy &amp; Finite Automata</h2>
        <table class="cheat-tbl">
          <tr><th>Type &amp; Language</th><th>Grammar Rule</th><th>Recognizer</th><th>Example</th></tr>
          <tr><td><strong>Type 3: Regular</strong></td><td><code>A→aB | a</code></td><td>DFA / NFA</td><td><code>(a+b)*abb</code></td></tr>
          <tr><td><strong>Type 2: Context-Free</strong></td><td><code>A → α</code></td><td>Pushdown (PDA)</td><td><code>{a^n b^n}</code>, <code>{ww^R}</code></td></tr>
          <tr><td><strong>Type 1: Context-Sens</strong></td><td><code>|α| &lt;= |β|</code></td><td>Linear Bounded (LBA)</td><td><code>{a^n b^n c^n}</code>, <code>{ww}</code></td></tr>
          <tr><td><strong>Type 0: Rec. Enum</strong></td><td>Unrestricted</td><td>Turing Machine (TM)</td><td>Halting Lang <code>L_H</code></td></tr>
        </table>
        <ul class="pts">
          <li><strong>DFA vs NFA:</strong> Equal recognition power! <code>n</code>-state NFA converts to at most <code>2^n</code>-state DFA. Minimization merges equivalent states via Myhill-Nerode.</li>
          <li><strong>Arden's Theorem:</strong> <code>R = Q + RP</code> (P has no ε) has unique solution <code>R = QP*</code>.</li>
          <li><strong>Moore vs Mealy:</strong> <strong>Moore</strong> outputs on States (`|out| = |in|+1`); <strong>Mealy</strong> outputs on Transitions (`|out| = |in|`, fewer states!).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. Closure Properties &amp; Pumping Lemma</h2>
        <table class="cheat-tbl">
          <tr><th>Operation</th><th>Regular</th><th>DCFL</th><th>CFL</th><th>Recursive</th><th>RE</th></tr>
          <tr><td>Union / Concat / Kleene*</td><td>✓</td><td>✗ (only U no)</td><td>✓</td><td>✓</td><td>✓</td></tr>
          <tr><td><strong>Intersection (∩)</strong></td><td><strong>✓</strong></td><td><strong>✗</strong></td><td><strong>✗</strong></td><td><strong>✓</strong></td><td><strong>✓</strong></td></tr>
          <tr><td><strong>Complement (')</strong></td><td><strong>✓</strong></td><td><strong>✓</strong></td><td><strong>✗</strong></td><td><strong>✓</strong></td><td><strong>✗</strong></td></tr>
        </table>
        <ul class="pts">
          <li><strong>Regular ∩ CFL = CFL!</strong> (Very frequent exam identity!). Finite languages are ALWAYS Regular!</li>
          <li><strong>Pumping Lemma:</strong> Necessary condition ONLY — used solely to prove a language is <strong>NOT Regular</strong> / <strong>NOT CFL</strong>!</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. CFG Normal Forms &amp; Pushdown Automata</h2>
        <ul class="pts">
          <li><strong>Ambiguity:</strong> Grammar where ≥1 string has &gt;1 leftmost derivation / parse tree. <em>Inherent ambiguity:</em> no unambiguous CFG exists!</li>
          <li><strong>Simplification Order:</strong> Remove ε-productions → Remove Unit productions (`A→B`) → Remove Useless symbols.</li>
          <li><strong>Normal Forms:</strong> <strong>CNF:</strong> <code>A → BC</code> or <code>A → a</code> (binary parse tree; string of len `n` needs `2n-1` steps!). <strong>GNF:</strong> <code>A → aα</code> (terminal first!).</li>
          <li><strong>PDA (FA + 1 Stack):</strong> Final State ≡ Empty Stack acceptance power. <strong>DPDA ≠ NPDA</strong> (NPDA strictly stronger: accepts palindromes `ww^R`!). Two-stack PDA = Turing Machine!</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. Turing Machines &amp; Undecidability</h2>
        <ul class="pts">
          <li><strong>TM Extensions:</strong> Multi-tape, Multi-head, Non-deterministic TM ALL have exact same computational power as 1-tape DTM!</li>
          <li><strong>Church-Turing Thesis:</strong> Every effectively computable algorithm can be computed by a Turing Machine.</li>
          <li><strong>Decidable vs Undecidable:</strong> Emptiness/Finiteness/Membership are <strong>Decidable</strong> for Regular &amp; CFG; <strong>Equivalence of two CFGs</strong> &amp; <strong>Ambiguity of CFG</strong> are <strong>UNDECIDABLE</strong>!</li>
          <li><strong>Halting Problem &amp; PCP:</strong> Halting problem (`L_H`) and Post Correspondence Problem (PCP) are <strong>RE (semi-decidable) but NOT Recursive (Undecidable)</strong>!</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d11, "TOC_Cheat.pdf"), s11,
        "Theory of Computation (TOC)",
        "Cheat Sheet: Chomsky Table, Closure Traps, Moore/Mealy, CNF/GNF, PDA, Turing Machine & Undecidability",
        c11_html,
        [
            ("Machine required to accept L = {a^n b^n c^n | n >= 1}?", "Linear Bounded Automaton (LBA) — Context-Sensitive Language (NOT CFL)!"),
            ("Is Intersection of two Context-Free Languages always CFL?", "NO! CFL is NOT closed under Intersection or Complement!"),
            ("How many derivation steps for string length n in CNF grammar?", "Exact 2n - 1 steps!"),
            ("Which has more power: 2-Stack PDA or Single-Tape Turing Machine?", "Equal! 2-Stack PDA ≡ Turing Machine!"),
            ("Is Equivalence of two CFGs decidable or undecidable?", "Undecidable! (Equivalence of two DFAs IS Decidable!)"),
        ],
    )

    # =========================================================================
    # 12. Artificial_Intelligence (STET Unit 13 + TRE AI/ML/NLP)
    # =========================================================================
    s12 = "Artificial_Intelligence"
    d12 = os.path.join(BASE_OUT, "15.Artificial_Intelligence")
    build_marks_analysis_pdf(
        os.path.join(d12, "AI_Notes.pdf"), s12,
        "Artificial Intelligence",
        "Scope: Production Systems, Search (BFS/DFS/Hill Climbing/Best-First/A*/CSP), Predicate Logic & Resolution, Semantic Nets/Frames, Chaining, Fuzzy/Bayesian/Dempster-Shafer, STRIPS, ML & Expert Systems",
        (1, 1, 2, 2),
        "Focused modern syllabus unit (1 → 2 Qs in TRE 3.0 & TRE 4.0; ~5 Marks in STET Unit 13)! Tests Uninformed vs Informed Search (BFS Queue, DFS Stack, A* `f(n)=g(n)+h(n)` admissibility), Hill Climbing traps (Local Max/Plateau/Ridge), Logic Resolution, Forward vs Backward Chaining, and Expert Systems (MYCIN/DART/XCON).",
        [
            ("Search Strategies (BFS, DFS, Hill Climbing, A*)", 1, 1, 1, 1, "High", "Queue/Stack, Local Max/Plateau/Ridge, f(n)=g(n)+h(n), Admissibility h(n)<=h*(n), CSP"),
            ("Knowledge Rep, Logic, ML & Expert Systems", 0, 0, 1, 1, "High", "Predicate Logic, CNF Resolution, Frames, Fwd vs Bwd Chain, Fuzzy/Bayes, MYCIN"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "2 Qs — A* formula `f(n) = g(n) + h(n)`, Supervised vs Unsupervised ML classification."),
            ("TRE 2.0 (Dec 2023)", "2 Qs — Hill Climbing Local Maximum problem, MYCIN Medical Expert System, and BFS completeness."),
            ("TRE 3.0 & STET", "3 Qs (TRE) / ~5 Qs (STET) — Forward (data-driven) vs Backward (goal-driven) chaining, Semantic Network Inheritance, and Fuzzy set membership `[0, 1]`!"),
        ],
        [
            "<strong>A* Optimality Condition:</strong> A* finds an Optimal solution ONLY if heuristic is <strong>Admissible</strong>: <code>0 &lt;= h(n) &lt;= h*(n)</code> (never overestimates true cost to goal!).",
            "<strong>Hill Climbing vs Best-First Search:</strong> Hill Climbing forgets past choices (no backtracking queue — stuck in Local Max/Plateau/Ridge); Best-First keeps an Open Priority Queue sorted by `h(n)`!",
            "<strong>Chaining Direction Trap:</strong> <strong>Forward Chaining</strong> = Data-driven (Facts → Goal, bottom-up); <strong>Backward Chaining</strong> = Goal-driven (Hypothesis → Facts, top-down, e.g. MYCIN/Prolog!).",
        ],
        [
            "Memorize Expert System landmarks: <strong>MYCIN</strong> (blood infection diagnosis + Certainty Factors), <strong>DART</strong> (logistics), <strong>XCON/R1</strong> (DEC hardware config), <strong>DENDRAL</strong> (chemistry).",
            "Know BFS = <code>O(b^d)</code> time &amp; space (Complete &amp; Optimal for unit step costs); DFS = <code>O(b^m)</code> time, <code>O(bm)</code> linear space (Incomplete in infinite depth!).",
            "Distinguish Probability (chance an event occurs) vs Fuzzy Logic (degree of partial truth in <code>[0, 1]</code>).",
        ],
    )
    c12_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Production Systems &amp; Search Algorithms</h2>
        <ul class="pts">
          <li><strong>Production System:</strong> Global Database (Working Memory) + Production Rules (If-Then) + Control Strategy (Recognize-Act Cycle: Match → Resolve Conflict → Execute).</li>
          <li><strong>Hill Climbing (Greedy Local Search):</strong> Moves strictly to better neighbor (`O(1)` memory). <strong>3 Traps:</strong> <em>Local Maximum</em> (peak lower than global), <em>Plateau</em> (flat equal neighbors), <em>Ridge</em> (sloped narrow crest). Fixed via Simulated Annealing!</li>
          <li><strong>Best-First vs A*:</strong> Best-First uses <code>f(n) = h(n)</code> (not optimal). <strong>A* Algorithm</strong> uses <code>f(n) = g(n) + h(n)</code> (`g`=actual cost from start, `h`=estimated cost to goal); Optimal if <code>h(n) &lt;= h*(n)</code> (Admissible)!</li>
          <li><strong>CSP &amp; Game Playing:</strong> CSP solves via Arc Consistency + Backtracking (Sudoku/N-Queens). Minimax + Alpha-Beta Pruning cuts useless branches without changing result!</li>
        </ul>
        <table class="cheat-tbl">
          <tr><th>Algo</th><th>DS</th><th>Complete?</th><th>Optimal?</th><th>Space</th></tr>
          <tr><td><strong>BFS</strong></td><td>Queue</td><td>Yes ✓</td><td>Unit cost ✓</td><td><code>O(b^d)</code> High</td></tr>
          <tr><td><strong>DFS</strong></td><td>Stack</td><td>No ✗</td><td>No ✗</td><td><code>O(bm)</code> Linear</td></tr>
          <tr><td><strong>A*</strong></td><td>Min-Heap</td><td>Yes ✓</td><td>Admissible ✓</td><td>Exponential</td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>2. Knowledge Representation &amp; Logic</h2>
        <ul class="pts">
          <li><strong>Propositional vs Predicate Logic (FOL):</strong> Propositional treats whole facts (`P, Q`); <strong>Predicate Logic</strong> captures objects, relations &amp; Quantifiers (Universal `∀` → implies `→`; Existential `∃` → conjunction `∧`)!</li>
          <li><strong>Resolution Principle:</strong> Refutation proof — convert KB + <code>¬Goal</code> to CNF clauses, resolve complementary literals (`P ∨ A`, `¬P ∨ B` → `A ∨ B`) until Empty Clause (`⊥`)!</li>
          <li><strong>Semantic Network:</strong> Directed Graph (Nodes=Objects, Arcs=`IS-A` / `HAS-A` supporting Property Inheritance).</li>
          <li><strong>Frames (Minsky):</strong> Record-like structures with Slots &amp; Fillers + procedural demons (`if-needed`, `if-added`).</li>
          <li><strong>Forward vs Backward Chaining:</strong> <strong>Forward</strong> = Data→Goal (monitoring/planning); <strong>Backward</strong> = Goal→Data (diagnostic systems, Prolog).</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Uncertainty Reasoning &amp; Planning (STRIPS)</h2>
        <ul class="pts">
          <li><strong>Bayes' Theorem:</strong> <code>P(H|E) = [P(E|H) · P(H)] / P(E)</code> (updates prior belief from evidence!).</li>
          <li><strong>Fuzzy Logic:</strong> Multi-valued truth `[0.0, 1.0]` (AND=`min(A,B)`, OR=`max(A,B)`, NOT=`1-A`).</li>
          <li><strong>Certainty Factors (MYCIN):</strong> <code>CF in [-1, +1]</code> (`CF = MB - MD` Measure of Belief minus Disbelief).</li>
          <li><strong>Dempster-Shafer Theory:</strong> Assigns Belief (`Bel`) &amp; Plausibility (`Pl`) intervals without forcing `P(A)+P(¬A)=1`!</li>
          <li><strong>STRIPS Planning:</strong> State representation via <em>Preconditions</em>, <em>Add List</em>, and <em>Delete List</em> to solve Sussman Anomaly / Blocks World.</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. Machine Learning, NLP &amp; Expert Systems</h2>
        <ul class="pts">
          <li><strong>Machine Learning Types:</strong> <strong>Supervised</strong> (Labeled data — Classification/Regression, SVM, Decision Trees) | <strong>Unsupervised</strong> (Unlabeled — K-Means Clustering) | <strong>Reinforcement</strong> (Agent + Reward/Penalty, Q-Learning).</li>
          <li><strong>NLP Stages:</strong> Lexical → Syntactic (Parsing) → Semantic → Discourse → Pragmatic!</li>
          <li><strong>Expert System Architecture:</strong> User Interface + Inference Engine + Knowledge Base + Knowledge Acquisition. <em>Explanations:</em> Why / How / Why-Not!</li>
          <li><strong>Classic Systems:</strong> <strong>MYCIN</strong> (medical), <strong>DENDRAL</strong> (mass spec), <strong>XCON</strong> (hardware config), <strong>DART</strong> (logistics).</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d12, "AI_Cheat.pdf"), s12,
        "Artificial Intelligence",
        "Cheat Sheet: BFS/DFS/Hill Climbing/A*, Predicate Logic/Resolution, Chaining, Bayes/Fuzzy, STRIPS & Expert Sys",
        c12_html,
        [
            ("When is A* Search guaranteed to find the Optimal Path?", "When heuristic h(n) is Admissible: 0 <= h(n) <= h*(n) (true cost)!"),
            ("Data-driven vs Goal-driven inference mechanism?", "Forward Chaining = Data-driven; Backward Chaining = Goal-driven!"),
            ("Classic medical Expert System using Certainty Factors?", "MYCIN (Stanford, infectious blood diseases)!"),
            ("3 components of a STRIPS planning operator?", "Precondition List, Add List, Delete List!"),
            ("Three problems encountered by Hill Climbing search?", "Local Maximum, Plateau (flat area), and Ridge!"),
        ],
    )

    # =========================================================================
    # 13. IoT_and_Emerging_Trends (STET Unit 12 + TRE Emerging Trends)
    # =========================================================================
    s13 = "IoT_and_Emerging_Trends"
    d13 = os.path.join(BASE_OUT, "14.IoT_and_Emerging_Trends")
    build_marks_analysis_pdf(
        os.path.join(d13, "IoT_Notes.pdf"), s13,
        "IoT & Emerging Technologies",
        "Scope: IoT Architecture & 4 Pillars, IEEE 802.15.4 / Zigbee / RFID / SCADA / Modbus, WoT, IIoT (Industry 4.0), Cloud (SaaS/PaaS/IaaS), Grid, Big Data 5Vs, AR/VR & Blockchain",
        (2, 2, 2, 2),
        "Consistent 2 Qs in TRE Part III & ~4 Marks in STET Unit 12! Merges TRE's Cloud Computing (`SaaS vs PaaS vs IaaS`), Big Data 5Vs, AR vs VR & Blockchain with STET's IoT protocols (`IEEE 802.15.4`, `Zigbee`, `RFID`, `SCADA`, `MQTT`), Web of Things (WoT) & IIoT Industry 4.0.",
        [
            ("Cloud Computing (SaaS/PaaS/IaaS) & Grid", 1, 1, 1, 1, "High", "Cloud service models, Deployment (Public/Private/Hybrid), Cloud vs Grid"),
            ("IoT Protocols (802.15.4), Big Data 5Vs & AR/VR", 1, 1, 1, 1, "High", "4 Pillars, Zigbee/RFID/SCADA/MQTT, WoT, Big Data 5Vs, AR vs VR, Blockchain"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "2 Qs — SaaS/PaaS/IaaS service model examples (Gmail = SaaS) and IoT Sensor vs Actuator roles."),
            ("TRE 2.0 (Dec 2023)", "3 Qs — Big Data 5 Vs identification, AR vs VR immersion contrast, and Zigbee IEEE 802.15.4 low-power PAN standard."),
            ("TRE 3.0 & STET", "3 Qs (TRE) / ~4 Qs (STET) — MQTT (TCP pub/sub) vs CoAP (UDP constrained), Web of Things HTTP reuse, and Blockchain immutable ledger!"),
        ],
        [
            "<strong>Cloud Ownership Ladder:</strong> <strong>IaaS</strong> = Raw VM/Network/Storage (AWS EC2); <strong>PaaS</strong> = Dev Runtime + OS managed (Google App Engine); <strong>SaaS</strong> = Ready app in browser (Gmail, MS 365)!",
            "<strong>IoT Protocol Standards:</strong> <strong>Zigbee / 6LoWPAN</strong> run over <code>IEEE 802.15.4</code> WPAN | <strong>BACNet / Modbus</strong> serve building &amp; industrial SCADA | <strong>MQTT</strong> uses TCP Pub/Sub.",
            "<strong>IoT vs WoT:</strong> <strong>IoT</strong> connects physical devices at Network layer; <strong>Web of Things (WoT)</strong> integrates them cleanly at Application layer using standard REST/HTTP/JSON!",
        ],
        [
            "Memorize Big Data <strong>5 Vs</strong> (Volume, Velocity, Variety, Veracity, Value).",
            "Distinguish <strong>AR (Augmented Reality)</strong> = overlays virtual objects onto REAL world (Pokémon GO/HUD) vs <strong>VR (Virtual Reality)</strong> = 100% immersive simulated environment (Oculus headset).",
            "Understand Blockchain: Decentralized Ledger Technology linking blocks via cryptographic SHA-256 hashes (`tamper-evident`).",
        ],
    )
    c13_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. IoT Architecture, 4 Pillars &amp; Protocols</h2>
        <ul class="pts">
          <li><strong>IoT Definition:</strong> Network of embedded sensors (measure temp/light) &amp; actuators (control physical switches/valves) exchanging data via IP.</li>
          <li><strong>4 Pillars of IoT:</strong> <strong>M2M</strong> (Machine-to-Machine wired/wireless), <strong>RFID</strong> (Radio Tags passive/active), <strong>WSN</strong> (Wireless Sensor Networks), <strong>SCADA</strong> (Supervisory Control &amp; Data Acquisition).</li>
          <li><strong>Key IoT Protocols:</strong> <strong>IEEE 802.15.4</strong> (LR-WPAN PHY/MAC base for Zigbee/6LoWPAN) | <strong>Zigbee</strong> (mesh low-power) | <strong>Modbus &amp; BACNet</strong> (Industrial/Building automation) | <strong>KNX</strong> (smart home) | <strong>MQTT</strong> (TCP Pub/Sub) vs <strong>CoAP</strong> (UDP lightweight REST).</li>
          <li><strong>WoT &amp; IIoT:</strong> <strong>WoT</strong> wraps IoT hardware into HTTP/REST Web APIs. <strong>IIoT (Industry 4.0)</strong> uses Cyber-Physical systems, Smart Grid &amp; ARMET security monitoring.</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. Cloud Computing (SaaS/PaaS/IaaS) &amp; Grid</h2>
        <table class="cheat-tbl">
          <tr><th>Model</th><th>Provider Manages</th><th>User Manages &amp; Examples</th></tr>
          <tr><td><strong>IaaS</strong></td><td>Hardware, Network, Hypervisor</td><td>OS, Runtime, Apps (<strong>AWS EC2, Azure VM</strong>)</td></tr>
          <tr><td><strong>PaaS</strong></td><td>+ OS, DB &amp; Dev Runtime</td><td>Code &amp; Data ONLY (<strong>Heroku, Google App Engine</strong>)</td></tr>
          <tr><td><strong>SaaS</strong></td><td>Everything (App in Browser!)</td><td>Data/Config ONLY (<strong>Gmail, Docs, Salesforce</strong>)</td></tr>
        </table>
        <ul class="pts">
          <li><strong>Deployments:</strong> Public (shared), Private (single org), Hybrid (public + private burst).</li>
          <li><strong>Cloud vs Grid Computing:</strong> <strong>Cloud</strong> = virtualized on-demand utility pay-per-use; <strong>Grid</strong> = federates distributed heterogeneous computers for a single huge scientific job!</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Big Data (5 Vs) &amp; Blockchain Technology</h2>
        <ul class="pts">
          <li><strong>Big Data 5 Vs:</strong><br>
            (1) <strong>Volume</strong> (TB/PB/ZB scale) · (2) <strong>Velocity</strong> (streaming generation speed) · (3) <strong>Variety</strong> (Structured SQL + Unstructured video/text) · (4) <strong>Veracity</strong> (data trustworthiness/noise) · (5) <strong>Value</strong> (actionable insights).</li>
          <li><strong>Hadoop Basics:</strong> HDFS (distributed fault-tolerant storage) + MapReduce (parallel batch processing).</li>
          <li><strong>Blockchain:</strong> Shared <strong>Immutable Decentralized Ledger</strong> — blocks linked via Prev Hash + Timestamp + Merkle Root of Transactions (`consensus`: PoW / PoS).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>4. AR / VR, Robotics &amp; Smart Cities</h2>
        <ul class="pts">
          <li><strong>AR vs VR:</strong> <strong>Augmented Reality (AR)</strong> superimposes digital graphics onto real physical surroundings (Google Lens/HUD); <strong>Virtual Reality (VR)</strong> shuts out physical reality via HMD headsets!</li>
          <li><strong>Robotics:</strong> Mechanical actuation + Sensors + AI control loop (Drones, Cobots, Humanoids).</li>
          <li><strong>Smart Cities &amp; Grid:</strong> Closed-loop urban automation (Smart Traffic, EV Smart Charging, Automated Metering via AMI).</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d13, "IoT_Cheat.pdf"), s13,
        "IoT & Emerging Technologies",
        "Cheat Sheet: 4 Pillars, IEEE 802.15.4/Zigbee/SCADA/MQTT, SaaS/PaaS/IaaS, Big Data 5Vs, AR/VR & Blockchain",
        c13_html,
        [
            ("Which IEEE standard defines PHY & MAC for Zigbee & 6LoWPAN?", "IEEE 802.15.4 (Low-Rate Wireless Personal Area Network)!"),
            ("Google App Engine / Heroku belong to which Cloud layer?", "PaaS (Platform as a Service)! Gmail = SaaS; AWS EC2 = IaaS!"),
            ("What are the 5 Vs of Big Data?", "Volume, Velocity, Variety, Veracity, Value!"),
            ("Core difference between IoT and WoT?", "IoT = hardware/network layer connectivity; WoT = Web/HTTP/REST integration!"),
            ("What makes a Blockchain tamper-evident?", "Every block stores the cryptographic Hash of the previous block + Consensus!"),
        ],
    )

    # =========================================================================
    # 14. Society_Law_and_Ethics (TRE Societal Impacts & Ethics)
    # =========================================================================
    s14 = "Society_Law_and_Ethics"
    d14 = os.path.join(BASE_OUT, "12.Society_Law_and_Ethics")
    build_marks_analysis_pdf(
        os.path.join(d14, "Ethics_Notes.pdf"), s14,
        "Society, Law & Cyber Ethics",
        "Scope: Active/Passive Digital Footprints, Netiquettes, IPR (Copyright/Patent/Trademark), FOSS (GPL/MIT/Apache/CC), Cybercrime/Malware, E-Waste & Indian IT Act 2000",
        (3, 2, 2, 2),
        "High-accuracy 2–3 Q scoring booster in TRE Part III (~2M integrated in STET Net Security)! Zero math involved — points are won by knowing exact IPR terms/durations in India, FOSS Copyleft (GPL) vs Permissive (MIT/Apache), Malware definitions, E-waste heavy metals, and Indian IT Act 2000 Sections.",
        [
            ("IPR, Plagiarism & Open-Source Licenses", 1, 1, 1, 1, "High", "Copyright vs Patent vs Trademark, GNU GPL vs MIT/Apache vs Creative Commons"),
            ("Cybercrime, Malware, IT Act 2000 & E-Waste", 2, 1, 1, 1, "High", "Phishing/Ransomware/Trojan/Worm, IT Act Sec 43/66/66C/66D, E-Waste Lead/Hg"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "4 Qs — Active vs Passive Digital Footprints, Worm (self-replicating network) vs Trojan (disguised safe), Plagiarism."),
            ("TRE 2.0 (Dec 2023)", "4 Qs — GPL Copyleft requirement, Copyright vs Trademark vs Patent terms, Phishing fake websites."),
            ("TRE 3.0 & STET", "4 Qs (TRE) — IT Act 2000 cybercrime sections (`Sec 66C` Identity Theft), Creative Commons (`CC-BY-NC`), and E-waste toxic elements (Lead/Cadmium/Mercury)!"),
        ],
        [
            "<strong>IPR Durations (India):</strong> <strong>Copyright</strong> = Author Lifetime + 60 years | <strong>Patent</strong> = 20 years from filing | <strong>Trademark</strong> = 10 years (renewable forever!).",
            "<strong>FOSS Copyleft Trap:</strong> <strong>GNU GPL</strong> forces derivative software to also be Open-Source under GPL (Copyleft); <strong>MIT &amp; Apache 2.0</strong> are Permissive (allow closed-source commercial reuse!).",
            "<strong>IT Act 2000 Key Sections:</strong> <strong>Sec 43/66</strong> (Hacking/Unauthorized access), <strong>Sec 66C</strong> (Identity Theft), <strong>Sec 66D</strong> (Cheating by impersonation), <strong>Sec 66F</strong> (Cyber Terrorism).",
        ],
        [
            "Distinguish **Plagiarism** (using others' ideas/text without credit) from **Copyright Infringement** (violating legal exclusive reproduction rights).",
            "Keep **Worm** (standalone self-propagator over network) separate from **Virus** (needs host file) &amp; **Trojan** (disguised useful program).",
            "Review E-waste 3R rules (Reduce, Reuse, Recycle via authorized PRO recyclers) + ergonomic RSI/eye strain rules.",
        ],
    )
    c14_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Digital Footprints, IPR &amp; Open-Source Licenses</h2>
        <ul class="pts">
          <li><strong>Digital Footprints:</strong> <strong>Active</strong> = intentionally shared (tweets, forms, emails) | <strong>Passive</strong> = auto-logged invisibly (IP address, browser cookies, search logs).</li>
          <li><strong>IPR Trio:</strong> <strong>Copyright</strong> (literary/code expression; <em>Life+60 yrs India</em>) | <strong>Patent</strong> (novel technical invention; <em>20 yrs</em>) | <strong>Trademark</strong> (brand logos/names; <em>10 yrs renewable</em>).</li>
          <li><strong>Plagiarism vs Infringement:</strong> Plagiarism = ethical credit theft; Infringement = legal violation of Copyright/Patent.</li>
          <li><strong>Open Source Licenses:</strong> <strong>FOSS</strong> shares source code! <strong>GNU GPL</strong> = <em>Copyleft</em> (derivatives MUST remain open-source GPL); <strong>MIT / BSD / Apache 2.0</strong> = <em>Permissive</em> (allows proprietary binaries); <strong>Creative Commons (CC)</strong> = media sharing (`BY`, `NC`, `ND`, `SA`).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. Malware, Cybercrime &amp; Security Controls</h2>
        <table class="cheat-tbl">
          <tr><th>Threat / Malware</th><th>Key Behavior &amp; Distinguishing Trigger</th></tr>
          <tr><td><strong>Virus vs Worm</strong></td><td>Virus attaches to host file &amp; needs user action; <strong>Worm self-replicates</strong> across network autonomously!</td></tr>
          <tr><td><strong>Trojan Horse</strong></td><td>Disguised as legitimate useful software (`backdoor`), does NOT self-replicate</td></tr>
          <tr><td><strong>Ransomware</strong></td><td>Encrypts victim files &amp; demands payment/crypto ransom for key</td></tr>
          <tr><td><strong>Phishing / Spoofing</strong></td><td>Fake emails/sites tricking users into leaking passwords/OTP/bank pins</td></tr>
        </table>
        <ul class="pts">
          <li><strong>Hacking Roles:</strong> <strong>White Hat</strong> (Ethical pentester), <strong>Black Hat</strong> (Malicious cracker), <strong>Grey Hat</strong>.</li>
          <li><strong>Defenses:</strong> Firewall (filters unauthorized packets), HTTPS/TLS encryption, Digital Signatures (Non-repudiation + Integrity), 2FA.</li>
        </ul>
      </div>
    </div>
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>3. Indian IT Act 2000 &amp; Cyber Laws</h2>
        <table class="cheat-tbl">
          <tr><th>Section</th><th>Covered Cyber Offense / Provision</th></tr>
          <tr><td><strong>Sec 43 / Sec 66</strong></td><td>Unauthorized access, data damage &amp; computer hacking</td></tr>
          <tr><td><strong>Sec 66C / 66D</strong></td><td><strong>Identity Theft</strong> (66C) · Cheating by Personation via computer (66D)</td></tr>
          <tr><td><strong>Sec 66E / 67</strong></td><td>Privacy violation (66E) · Publishing obscene electronic material (67)</td></tr>
          <tr><td><strong>CERT-In</strong></td><td>National nodal agency responding to Indian cybersecurity incidents</td></tr>
        </table>
      </div>
      <div class="card cheat-sec">
        <h2>4. E-Waste Management, Health &amp; Accessibility</h2>
        <ul class="pts">
          <li><strong>E-Waste Toxic Hazards:</strong> Discarded PCs/batteries leach <strong>Lead</strong> (nervous/kidney damage), <strong>Mercury</strong> (brain), <strong>Cadmium</strong> (bones), Beryllium &amp; PVC dioxins!</li>
          <li><strong>Proper Disposal:</strong> <strong>Reduce → Reuse (refurbish) → Recycle</strong> via CPCB-authorized e-waste dismantlers (never landfill/open-burn!).</li>
          <li><strong>Ergonomics &amp; Inclusion:</strong> Maintain 20-20-20 eye rule, neutral wrist posture (avoid <strong>Carpal Tunnel / RSI</strong>). Design websites using <strong>Screen Readers &amp; Alt-Text</strong> for disabled inclusion!</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d14, "Ethics_Cheat.pdf"), s14,
        "Society, Law & Cyber Ethics",
        "Cheat Sheet: Active/Passive Footprints, IPR Terms, GPL vs MIT, Malware, E-Waste & IT Act 2000",
        c14_html,
        [
            ("License requiring derivative works to remain open-source (Copyleft)?", "GNU GPL (General Public License)! MIT & Apache are Permissive!"),
            ("Validity duration of a Patent vs Copyright in India?", "Patent = 20 years; Copyright = Author Lifetime + 60 years!"),
            ("Malware that self-replicates over network without a host file?", "Computer Worm (Virus requires host file/human trigger)!"),
            ("IT Act 2000 section covering Identity Theft (stolen password/signature)?", "Section 66C (Section 66D = Cheating by Impersonation)!"),
            ("Which toxic heavy metal in CRT monitors/solders causes brain/kidney harm?", "Lead (also Mercury & Cadmium in batteries/PCBs)!"),
        ],
    )

    # =========================================================================
    # 15. E_Commerce (STET Unit 14)
    # =========================================================================
    s15 = "E_Commerce"
    d15 = os.path.join(BASE_OUT, "16.E_Commerce")
    build_marks_analysis_pdf(
        os.path.join(d15, "ECom_Notes.pdf"), s15,
        "Fundamentals of E-Commerce",
        "Scope (STET Unit 14): E-Commerce Models (B2B/B2C/C2C), I-way & NSFNET, Security & Firewalls, Electronic Payment Systems (SSL/SET/Tokens/Smart Cards), EDI & Digital Libraries",
        (1, 1, 1, 1),
        "Targeted ~1 Q in BPSC TRE Part III & ~2–3 Marks in STET Unit 14! Crisp, high-reward factual questions focusing on E-Commerce business models (B2B vs B2C vs C2C), Electronic Data Interchange (EDI) standards (UN/EDIFACT, ANSI X12), Electronic Payment protocols (SSL vs SET), and Firewall topologies.",
        [
            ("E-Commerce Business Models & I-way", 0, 1, 0, 0, "Medium", "B2B, B2C, C2C, C2B, Information Superhighway (I-way), NSFNET/ISOC"),
            ("Electronic Payment Systems & Security", 1, 0, 1, 1, "High", "Credit/Smart Cards, Digital Tokens/e-Cash, SSL/TLS vs SET, Firewalls"),
            ("EDI Standards & Corporate Digital Library", 0, 0, 0, 0, "Medium", "Paperless computer-to-computer EDI (X12/EDIFACT), Legal privacy, Data Warehouse"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "1 Q — SSL vs SET security in card payments and firewall filtering."),
            ("TRE 2.0 (Dec 2023)", "1 Q — Classification of eBay/OLX (`C2C`) vs Amazon (`B2C`) vs IndiaMART (`B2B`)."),
            ("TRE 3.0 & STET", "1 Q (TRE) / ~3 Qs (STET) — Electronic Data Interchange (EDI) definition & VAN/AS2 transport, Smart Cards (EMV chip), and Digital Signatures!"),
        ],
        [
            "<strong>SSL vs SET Payment Protocols:</strong> <strong>SSL/TLS</strong> encrypts communication channel (`client↔merchant`, merchant sees card no.); <strong>SET (Secure Electronic Transaction — Visa/Mastercard)</strong> uses dual signatures so merchant CANNOT read customer card details and bank CANNOT read order items!",
            "<strong>EDI (Electronic Data Interchange):</strong> Structured computer-to-computer exchange of standard business documents (PO, Invoice) WITHOUT human re-keying (Standards: <code>ANSI X12</code> US, <code>UN/EDIFACT</code> Global).",
            "<strong>Digital Token vs Smart Card:</strong> Digital Cash/Token = cryptographic blind-signed e-money; Smart Card = physical plastic card with embedded microprocessor &amp; tamper-proof memory.",
        ],
        [
            "Distinguish Business Models cleanly: <strong>B2B</strong> (Indiamart, SAP Ariba — highest dollar volume!), <strong>B2C</strong> (Flipkart/Amazon), <strong>C2C</strong> (OLX/eBay), <strong>G2C</strong> (e-Governance).",
            "Remember <strong>Mercantile Process Model</strong>: Pre-purchase (search/negotiate) → Purchase Consummation → Post-purchase (support).",
        ],
    )
    c15_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. E-Commerce Models, Framework &amp; I-Way</h2>
        <ul class="pts">
          <li><strong>Business Models:</strong> <strong>B2B</strong> (Business-to-Business, ~80% revenue volume!) | <strong>B2C</strong> (Amazon, Flipkart) | <strong>C2C</strong> (OLX, eBay auctions) | <strong>C2B</strong> (freelancer bidding) | <strong>G2C/B2G</strong> (RTI, GeM).</li>
          <li><strong>4 Architectural Pillars:</strong> (1) Network Infrastructure (<strong>I-way</strong> Telecom/Cable/Internet), (2) Multimedia Content, (3) Messaging/Information Distribution (`HTML/HTTP/EDI`), (4) Common Business Services (`Encryption, Payment`).</li>
          <li><strong>Internet Governance:</strong> <strong>ISOC</strong> (Internet Society), <strong>IETF</strong> (Standards/RFCs), <strong>ICANN</strong> (Domains/IPs). NSFNET opened Internet commercially in 1990s.</li>
          <li><strong>Mercantile Models:</strong> <em>Consumer perspective</em> (Discovery → Compare → Pay → Delivery) vs <em>Merchant perspective</em> (Order Processing → Settlement).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. Payment Systems, Firewalls &amp; EDI</h2>
        <ul class="pts">
          <li><strong>Electronic Payment Types:</strong><br>
            • <strong>Digital Token / e-Cash:</strong> Cryptographic anonymous cash tokens (Chaum's Blind Signature).<br>
            • <strong>Smart Cards:</strong> Embedded IC microprocessor chip (EMV, Metro card, SIM — stores value offline!).<br>
            • <strong>Credit/Debit Cards:</strong> Online authorization via Payment Gateway (`3D Secure` / `OTP`).</li>
          <li><strong>Security Protocols:</strong> <strong>HTTPS/SSL</strong> secures transport link; <strong>SET (Secure Electronic Transaction)</strong> uses Dual Digital Signature (hides card info from merchant!).</li>
          <li><strong>Firewall Roles:</strong> Packet Filter, Stateful Inspection, Application Proxy (DMZ isolates public web server from internal DB!).</li>
          <li><strong>EDI &amp; Digital Library:</strong> <strong>EDI</strong> = automated PO/Invoice exchange (`ANSI X12`, `UN/EDIFACT`). <strong>Corporate Digital Library</strong> = structured document warehouse &amp; metadata indexing.</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d15, "ECom_Cheat.pdf"), s15,
        "Fundamentals of E-Commerce",
        "Cheat Sheet: B2B/B2C/C2C, I-way Architecture, SSL vs SET, Smart Cards, EDI Standards & Firewalls",
        c15_html,
        [
            ("Which E-Commerce model generates the highest total transaction volume?", "B2B (Business-to-Business — raw materials & supply chain EDI)!"),
            ("Protocol preventing merchant from seeing buyer's credit card number?", "SET (Secure Electronic Transaction) using Dual Signatures!"),
            ("Major international standard for Electronic Data Interchange (EDI)?", "UN/EDIFACT (Global) & ANSI X12 (North America)!"),
            ("Platform like OLX or eBay exemplifies which model?", "C2C (Consumer-to-Consumer)!"),
        ],
    )

    # =========================================================================
    # 16. Multimedia (STET Unit 15)
    # =========================================================================
    s16 = "Multimedia"
    d16 = os.path.join(BASE_OUT, "17.Multimedia")
    build_marks_analysis_pdf(
        os.path.join(d16, "Multimedia_Notes.pdf"), s16,
        "Multimedia Systems",
        "Scope (STET Unit 15): Multimedia Hardware (CD/DVD), Digital Audio (Sampling/MIDI/MP3), Text & Digital Imaging (RGB/CMYK/Vector/Raster), Animation (Kinematics/Morphing) & Video (NTSC/PAL/MPEG)",
        (1, 1, 1, 1),
        "Consistent 1 Q in TRE Part III & ~2–3 Marks in STET Unit 15! High-precision technical facts covering Lossy vs Lossless media compression (`JPEG`/`MP3`/`MPEG` vs `PNG`/`FLAC`), Nyquist Audio Sampling Rate (`2 × f_max`), MIDI vs WAV/MP3 digital audio, Color Models (`RGB` additive vs `CMYK` subtractive), and Animation Morphing/Tweening.",
        [
            ("Digital Audio: Nyquist, MIDI & Audio Formats", 0, 1, 0, 0, "High", "Nyquist Sampling Theorem, WAV vs MP3 (lossy) vs MIDI (commands not audio!)"),
            ("Images, Graphics & Color Models (RGB/CMYK)", 1, 0, 1, 1, "High", "Raster/Bitmap vs Vector SVG, JPEG (DCT lossy) vs PNG/GIF (lossless), DPI/Resolution"),
            ("Animation, Digital Video & Project Stages", 0, 0, 0, 0, "Medium", "Kinematics, Tweening, Morphing, NTSC 30fps vs PAL 25fps, MPEG-1/2/4"),
        ],
        [
            ("TRE 1.0 (Aug 2023)", "1 Q — Lossless (`PNG`) vs Lossy (`JPEG`) image compression & Raster vs Vector graphics."),
            ("TRE 2.0 (Dec 2023)", "1 Q — MIDI vs MP3 difference (MIDI stores note instructions, tiny file size; NO recorded voice!)."),
            ("TRE 3.0 & STET", "1 Q (TRE) / ~3 Qs (STET) — Nyquist Sampling theorem (`44.1 kHz` CD audio), CMYK print subtractive color model, and Tweening/Morphing!"),
        ],
        [
            "<strong>Nyquist Sampling Theorem:</strong> Minimum sampling frequency to avoid aliasing = <code>f_s &gt;= 2 × f_max</code> (Human ear max ~20 kHz → Audio CD samples at <strong>44.1 kHz</strong>!).",
            "<strong>MIDI vs Digital Audio (WAV/MP3):</strong> <strong>MIDI</strong> (Musical Instrument Digital Interface) does NOT store sound waveforms — it stores musical control instructions (pitch, tempo, duration), ~1000× smaller than WAV!",
            "<strong>RGB vs CMYK Color Models:</strong> Screens/Monitors emit light → <strong>RGB Additive</strong> (R+G+B = White); Printers apply ink → <strong>CMYK Subtractive</strong> (absorbs light!).",
        ],
        [
            "Know Compression Trio: <strong>JPEG</strong> (Photos — Lossy DCT), <strong>PNG</strong> (Web graphics + transparency — Lossless), <strong>GIF</strong> (256 colors max — LZW Lossless).",
            "Remember Analog Broadcast Frame Rates: <strong>NTSC</strong> = 29.97/30 fps (525 lines, US); <strong>PAL</strong> = 25 fps (625 lines, India/Europe!).",
        ],
    )
    c16_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Hardware, Digital Audio (MIDI/MP3) &amp; Text</h2>
        <ul class="pts">
          <li><strong>Storage Media:</strong> <strong>CD-ROM</strong> (~700 MB, red 780nm laser) | <strong>DVD</strong> (4.7 GB single / 8.5 GB dual layer, 650nm) | <strong>Blu-Ray</strong> (25 GB, 405nm blue-violet!).</li>
          <li><strong>Audio Digitization:</strong> Analog → Sampling (<strong>Nyquist:</strong> `f_s >= 2·f_max`; CD = <code>44.1 kHz</code>, 16-bit stereo) → Quantization → Encoding.</li>
          <li><strong>Audio Formats:</strong> <strong>WAV</strong> (uncompressed PCM), <strong>MP3</strong> (MPEG Audio Layer-3, lossy psychoacoustic), <strong>FLAC</strong> (lossless), <strong>MIDI</strong> (music score commands only, ~KB size, zero vocals!).</li>
          <li><strong>Multimedia Text:</strong> Rich Text (RTF), Hypertext (nonlinear links), Anti-aliasing smooths jagged font edges.</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. Graphics, Images, Animation &amp; Video</h2>
        <table class="cheat-tbl">
          <tr><th>Format / Term</th><th>Key Technical Property</th></tr>
          <tr><td><strong>Raster vs Vector</strong></td><td>Raster/Bitmap = pixel grid (scales blurry: `.bmp, .jpg, .png`); <strong>Vector</strong> = math paths (scales infinitely: `.svg`!)</td></tr>
          <tr><td><strong>JPEG / PNG / GIF</strong></td><td>JPEG (Lossy DCT) | PNG (Lossless + Alpha) | GIF (8-bit 256 colors, animation)</td></tr>
          <tr><td><strong>Color Models</strong></td><td><strong>RGB</strong> = Additive (Monitors); <strong>CMYK</strong> = Subtractive (Print Ink, K=Key Black)</td></tr>
          <tr><td><strong>Video Standards</strong></td><td><strong>NTSC</strong> (30 fps, 525 lines) | <strong>PAL</strong> (25 fps, 625 lines — India!) | <strong>MPEG</strong> (Inter-frame I/P/B lossy compression)</td></tr>
        </table>
        <ul class="pts">
          <li><strong>Animation &amp; Team:</strong> <strong>Tweening</strong> auto-fills in-between frames; <strong>Morphing</strong> smoothly blends one shape into another; <strong>Kinematics</strong> computes joint motion. Authoring tools combine assets via timelines/flowcharts.</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d16, f"{s16}_Cheat.pdf"), s16,
        "Multimedia Systems",
        "Cheat Sheet: Nyquist Sampling, WAV/MP3/MIDI, RGB vs CMYK, Raster vs Vector, Morphing & MPEG",
        c16_html,
        [
            ("Standard Audio CD sampling rate according to Nyquist?", "44.1 kHz (twice the ~20 kHz human hearing limit + filter margin)!"),
            ("Can a standard .mid (MIDI) file store recorded human speech?", "NO! MIDI stores synthesized musical instrument commands/notes only!"),
            ("Additive color model (Screens) vs Subtractive color model (Print)?", "Screens = RGB (Additive); Printers = CMYK (Subtractive)!"),
            ("Animation technique transforming one object shape smoothly into another?", "Morphing (vs Tweening = generating intermediate keyframe steps)!"),
        ],
    )

    if not include_pedagogy:
        print("Built Part B (Subjects 11-16) cleanly.")
        return

    # =========================================================================
    # 17. Art_of_Teaching_and_General_Skills (STET Unit II 50M + BPSC Part II 40M)
    # =========================================================================
    s17 = "Art_of_Teaching_and_General_Skills"
    d17 = os.path.join(BASE_OUT, s17)
    build_marks_analysis_pdf(
        os.path.join(d17, f"{s17}_MarksAnalysis.pdf"), s17,
        "Art of Teaching & General Skills",
        "Scope: STET Unit-II (50 Marks: Art of Teaching 30M + GK/EVS/Math/Reasoning 20M) + BPSC TRE Part-II Overlap (40 Marks: General Studies, Math, Reasoning, GK, Science & Geography)",
        (40, 40, 40, 40),
        "Crucial Merit Multiplier alongside Core CS! In Bihar STET Paper-II, Unit II accounts for 50 / 150 Marks (Art of Teaching 30M + Other Skills 20M); in BPSC TRE 4.0, General Studies (Math, Reasoning, GK, EVS/Science, INM, Geography) forms 40 / 150 Marks! Mastering Bloom's Taxonomy, Microteaching & fast Math/Reasoning secures ~32+ easy marks.",
        [
            ("Art of Teaching: Pedagogy & Bloom (STET)", 10, 10, 10, 10, "High", "STET Only (30M total): Teaching Objectives, Bloom's Taxonomy, Microteaching, Evaluation"),
            ("Elementary Maths & Logical Reasoning", 14, 14, 14, 14, "High", "Percentage, Ratio, SI/CI, Profit/Loss, Speed-Time, Number Series, Coding-Decoding"),
            ("General Awareness, Bihar GK & Nat. Movement", 9, 9, 9, 9, "High", "Bihar History/Geography, 1857 Revolt/Gandhian Era, Polity, Current Affairs"),
            ("Environmental Science & General Science", 7, 7, 7, 7, "High", "Greenhouse Gases, Acid Rain, Biodiversity, Ecosystems, Everyday Physics/Chem/Bio"),
        ],
        [
            ("BPSC Part II (40 Marks)", "40 Qs every cycle — Consistent ~14–16 Math/Reasoning, ~10 History/INM/Polity, ~8 Science/EVS, ~6–8 Bihar GK/Current Affairs!"),
            ("Bihar STET Unit II (50 Marks)", "30 Marks dedicated purely to Pedagogy (Bloom's Taxonomy, Herbartian Lesson Plan, Formative vs Summative Evaluation, Microteaching 36-min Indian cycle) + 20 Marks General Skills!"),
            ("Strategic ROI", "Easy 28–34 / 40 marks in BPSC Part II + 40+ / 50 marks in STET Unit II creates an insurmountable cutoff lead!"),
        ],
        [
            "<strong>Bloom's Revised Taxonomy (6 Levels Low→High):</strong> <strong>Remember → Understand → Apply → Analyze → Evaluate → Create</strong> (3 Domains: Cognitive Head, Affective Heart, Psychomotor Hand!).",
            "<strong>NCERT Microteaching Cycle (36 min total):</strong> Teach (6 min) → Feedback (6 min) → Re-plan (12 min) → Re-teach (6 min) → Re-feedback (6 min)!",
            "<strong>Formative vs Summative Assessment:</strong> Formative = Assessment <em>FOR</em> Learning (during class diagnostic feedback); Summative = Assessment <em>OF</em> Learning (final grades/exams)!",
        ],
        [
            "Drill Elementary Maths formulas (Mensuration, Profit/Loss, Percentage, AP/GP) &amp; Coding/Syllogism daily.",
            "Revise <strong>Environmental Protocols</strong> (Montreal = Ozone/CFCs; Kyoto/Paris = Greenhouse CO2; Stockholm; Biodiversity hotspots).",
            "For BPSC Part II, never skip <strong>Bihar Special History (Champaran 1917, Kunwar Singh 1857, Nalanda/Buddhist Councils)</strong>!",
        ],
        denom=40,
        pill_text="STET UNIT-II (50M) & BPSC PART-II (40M)",
    )
    c17_html = """
    <div class="two-col">
      <div class="card cheat-sec">
        <h2>1. Art of Teaching (STET Unit II-A · 30 Marks)</h2>
        <ul class="pts">
          <li><strong>3 Teaching Pillars (John Dewey):</strong> Tri-polar process = Teacher + Student + Curriculum/Environment!</li>
          <li><strong>Bloom's Taxonomy (Domains):</strong> <strong>Cognitive</strong> (Knowledge — Remember, Understand, Apply, Analyze, Evaluate, Create) | <strong>Affective</strong> (Attitude/Values) | <strong>Psychomotor</strong> (Physical/Lab skills).</li>
          <li><strong>Teaching Maxims:</strong> Known → Unknown | Concrete → Abstract | Simple → Complex | Particular → General (<strong>Inductive</strong> = Ex→Rule; <strong>Deductive</strong> = Rule→Ex!).</li>
          <li><strong>Microteaching (Dwight Allen):</strong> Scaled-down 5–10 students, 1 skill at a time. <strong>NCERT 36-Min Cycle:</strong> Teach (6m) → Feedback (6m) → Re-plan (12m) → Re-teach (6m) → Re-feedback (6m).</li>
          <li><strong>Evaluation Types:</strong> <strong>Formative</strong> (<em>for</em> learning — ongoing quiz) vs <strong>Summative</strong> (<em>of</em> learning — final exam) vs <strong>Diagnostic</strong> (finds root learning gaps!).</li>
        </ul>
      </div>
      <div class="card cheat-sec">
        <h2>2. Other Skills &amp; BPSC Part-II GS (STET 20M / BPSC 40M)</h2>
        <ul class="pts">
          <li><strong>Environmental Science (EVS):</strong> <strong>Primary GHGs</strong> = CO2, CH4 (Methane), N2O, CFCs! <strong>Acid Rain</strong> = SO2 + NOx → H2SO4/HNO3. <strong>Ozone Layer</strong> (Stratosphere) damaged by CFCs (<em>Montreal Protocol 1987</em>). Food chain: only <strong>10% Energy</strong> passes to next trophic level (Lindeman's Law)!</li>
          <li><strong>Math Quick Formulas:</strong> <code>SI = PRT/100</code> | <code>Profit% = (Profit/CP)×100</code> | Successive % = <code>a + b + (ab/100)</code> | Avg Speed (equal dist) = <code>2xy/(x+y)</code> | Sum first n natural = <code>n(n+1)/2</code>.</li>
          <li><strong>Logical Reasoning:</strong> Coding-Decoding (A=1..Z=26, EJOTY = 5,10,15,20,25), Blood Relations, Syllogisms (Venn circles), Direction sense (Pythagoras triples 3-4-5, 5-12-13).</li>
          <li><strong>Bihar &amp; National GK:</strong> Champaran Satyagraha (1917), 1857 Bihar leader Babu Kunwar Singh, State Tree (Peepal), River Ganga &amp; Kosi ("Sorrow of Bihar"), Constitutional Articles (Art 21A Right to Free Education!).</li>
        </ul>
      </div>
    </div>"""
    build_cheat_pdf(
        os.path.join(d17, f"{s17}_Cheat.pdf"), s17,
        "Art of Teaching & General Skills",
        "Cheat Sheet: Bloom's Taxonomy, Microteaching 36m Cycle, Formative/Summative, EVS, Math & Bihar GK",
        c17_html,
        [
            ("What are the 3 Domains of Bloom's Taxonomy?", "Cognitive (Head/Knowledge), Affective (Heart/Attitude), Psychomotor (Hand/Skills)!"),
            ("Total duration of Indian NCERT Microteaching Cycle?", "36 minutes (Teach 6 + Feedback 6 + Replan 12 + Reteach 6 + Refeedback 6)!"),
            ("Assessment FOR learning vs Assessment OF learning?", "Formative = FOR learning (during instruction); Summative = OF learning (final)!"),
            ("International treaty protecting the Stratospheric Ozone Layer?", "Montreal Protocol (1987) — phases out CFCs/HCFCs!"),
            ("Two gases primarily responsible for Acid Rain?", "Sulfur Dioxide (SO2) and Nitrogen Oxides (NOx)!"),
        ],
    )
    print("Built Part B (Subjects 11-17) cleanly.")


if __name__ == "__main__":
    main()
