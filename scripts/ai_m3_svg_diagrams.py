"""Generate 10 crisp Cambria-font 3D SVG diagrams & hero cover for SECE4221 AI Module 3."""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ds_svg_diagrams import render_svg_batch


def get_ai_m3_svgs() -> list[tuple[str, int, int, str]]:
    svgs: list[tuple[str, int, int, str]] = []

    # 1. Cover Hero (640 x 445) — Open transparent floating 3D elements
    svgs.append(("cover_ai_m3_hero", 640, 445, """
  <!-- Top Floating 3D Logic Pill -->
  <rect x="44" y="34" width="552" height="58" rx="14" fill="#0f294a" stroke="#0d7377" stroke-width="2"/>
  <text x="320" y="69" text-anchor="middle" font-size="20" font-weight="bold" fill="#5eead4">∀x  (Roman(x) ∧ Pompeian(x))  →  Disloyal(x, Caesar)</text>

  <!-- Left Floating 3D Semantic Net -->
  <text x="178" y="138" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">Semantic Network</text>
  <line x1="178" y1="194" x2="108" y2="278" stroke="#0d7377" stroke-width="3.5"/>
  <line x1="178" y1="194" x2="248" y2="278" stroke="#0369a1" stroke-width="3.5"/>
  <line x1="108" y1="278" x2="178" y2="360" stroke="#15803d" stroke-width="3.5"/>
  <line x1="248" y1="278" x2="178" y2="360" stroke="#d97706" stroke-width="3.5"/>
  <circle cx="178" cy="194" r="30" fill="#0f294a"/><text x="178" y="199" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Agent</text>
  <circle cx="108" cy="278" r="28" fill="#0d7377"/><text x="108" y="283" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Logic</text>
  <circle cx="248" cy="278" r="28" fill="#0369a1"/><text x="248" y="283" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Frame</text>
  <circle cx="178" cy="360" r="30" fill="#15803d"/><text x="178" y="365" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">Infer (∅)</text>

  <line x1="316" y1="120" x2="316" y2="404" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5,4"/>

  <!-- Right Floating Reasoning & NMR Nodes -->
  <text x="468" y="138" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Forward &amp; Backward</text>
  <rect x="352" y="158" width="106" height="36" rx="9" fill="#0369a1"/><text x="405" y="181" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#ffffff">Facts → Goal</text>
  <rect x="478" y="158" width="106" height="36" rx="9" fill="#0d7377"/><text x="531" y="181" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#ffffff">Goal → Facts</text>
  <text x="468" y="226" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0369a1">Unification + CNF Resolution</text>

  <line x1="348" y1="252" x2="588" y2="252" stroke="#cbd5e1" stroke-width="2"/>

  <text x="468" y="286" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">Non-Monotonic TMS</text>
  <rect x="354" y="306" width="228" height="38" rx="9" fill="#15803d"/><text x="468" y="330" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Bird(x) ∧ ¬Abnormal(x) → Flies</text>
  <text x="468" y="376" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#c41414">Retracts beliefs on new facts!</text>
"""))

    # 2. Representations and Mappings (1080 x 390) — Floating dual columns
    svgs.append(("ai_m3_rep_map", 1080, 390, """
  <text x="214" y="48" text-anchor="middle" font-size="21" font-weight="bold" fill="#0f294a">REAL WORLD (Facts)</text>
  <line x1="84" y1="60" x2="344" y2="60" stroke="#0369a1" stroke-width="3"/>
  <rect x="64" y="88" width="300" height="72" rx="12" fill="#0369a1"/>
  <text x="214" y="120" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Initial Real-World Facts</text>
  <text x="214" y="144" text-anchor="middle" font-size="14.5" fill="#e0f2fe">"Spot is a dog"</text>
  <line x1="214" y1="164" x2="214" y2="236" stroke="#0f294a" stroke-width="3" stroke-dasharray="6,4" marker-end="url(#arr)"/>
  <text x="214" y="206" text-anchor="middle" font-size="14" font-weight="bold" fill="#334155">Physical Reality (Hidden Law)</text>
  <rect x="64" y="244" width="300" height="74" rx="12" fill="#15803d"/>
  <text x="214" y="276" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Inferred Real-World Fact</text>
  <text x="214" y="300" text-anchor="middle" font-size="14.5" fill="#dcfce7">"Spot has a tail!"</text>

  <text x="866" y="48" text-anchor="middle" font-size="21" font-weight="bold" fill="#0d7377">INTERNAL REPRESENTATION</text>
  <line x1="726" y1="60" x2="1006" y2="60" stroke="#0d7377" stroke-width="3"/>
  <rect x="716" y="88" width="300" height="72" rx="12" fill="#0f294a"/>
  <text x="866" y="120" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">Symbolic Statements</text>
  <text x="866" y="144" text-anchor="middle" font-size="14.5" fill="#5eead4">dog(Spot) , ∀x dog(x)→hasTail(x)</text>
  <line x1="866" y1="164" x2="866" y2="236" stroke="#0d7377" stroke-width="3.5" marker-end="url(#arrT)"/>
  <text x="866" y="206" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">AI Program Reasoning</text>
  <rect x="716" y="244" width="300" height="74" rx="12" fill="#0d7377"/>
  <text x="866" y="276" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">New Derived Symbol</text>
  <text x="866" y="300" text-anchor="middle" font-size="14.5" fill="#ffffff">hasTail(Spot)  [English Output]</text>

  <!-- Cross Mappings -->
  <line x1="372" y1="124" x2="708" y2="124" stroke="#0369a1" stroke-width="3.5" marker-end="url(#arrB)"/>
  <rect x="442" y="90" width="196" height="28" rx="8" fill="#0369a1"/>
  <text x="540" y="109" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#ffffff">Forward Mapping (Encode)</text>

  <line x1="708" y1="281" x2="372" y2="281" stroke="#15803d" stroke-width="3.5" marker-end="url(#arrG)"/>
  <rect x="436" y="294" width="208" height="28" rx="8" fill="#15803d"/>
  <text x="540" y="313" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#ffffff">Backward Mapping (Decode)</text>
"""))

    # 3. 4 Desirable Properties of KR (1080 x 380)
    svgs.append(("ai_m3_four_props", 1080, 380, """
  <circle cx="540" cy="190" r="78" fill="#0f294a" stroke="#0d7377" stroke-width="3"/>
  <text x="540" y="182" text-anchor="middle" font-size="19" font-weight="bold" fill="#ffffff">Ideal KR</text>
  <text x="540" y="208" text-anchor="middle" font-size="17" font-weight="bold" fill="#5eead4">System</text>

  <line x1="464" y1="158" x2="365" y2="108" stroke="#0369a1" stroke-width="3" marker-end="url(#arrB)"/>
  <line x1="616" y1="158" x2="715" y2="108" stroke="#0d7377" stroke-width="3" marker-end="url(#arrT)"/>
  <line x1="464" y1="222" x2="365" y2="272" stroke="#15803d" stroke-width="3" marker-end="url(#arrG)"/>
  <line x1="616" y1="222" x2="715" y2="272" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>

  <rect x="30" y="26" width="330" height="132" rx="14" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.2"/>
  <text x="195" y="58" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">1. Representational Adequacy</text>
  <text x="195" y="92" text-anchor="middle" font-size="15.5" fill="#1e293b">Can express ALL needed domain facts</text>
  <text x="195" y="118" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">(Objects, Relations, Time, Uncertainty)</text>

  <rect x="720" y="26" width="330" height="132" rx="14" fill="#ccfbf1" stroke="#0d7377" stroke-width="2.2"/>
  <text x="885" y="58" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">2. Inferential Adequacy</text>
  <text x="885" y="92" text-anchor="middle" font-size="15.5" fill="#1e293b">Can manipulate facts to derive</text>
  <text x="885" y="118" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">NEW valid implicit structures</text>

  <rect x="30" y="222" width="330" height="132" rx="14" fill="#dcfce7" stroke="#15803d" stroke-width="2.2"/>
  <text x="195" y="254" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">3. Inferential Efficiency</text>
  <text x="195" y="288" text-anchor="middle" font-size="15.5" fill="#1e293b">Stores guidance &amp; heuristics to</text>
  <text x="195" y="314" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">derive conclusions FAST without search blowup</text>

  <rect x="720" y="222" width="330" height="132" rx="14" fill="#fee2e2" stroke="#c41414" stroke-width="2.2"/>
  <text x="885" y="254" text-anchor="middle" font-size="18" font-weight="bold" fill="#c41414">4. Acquisitional Efficiency</text>
  <text x="885" y="288" text-anchor="middle" font-size="15.5" fill="#1e293b">Easy to add new facts via domain</text>
  <text x="885" y="314" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">experts or machine learning automatically</text>
"""))

    # 4. FOPL Anatomy Diagram (1080 x 390)
    svgs.append(("ai_m3_pl_vs_fol", 1080, 390, """
  <rect x="40" y="18" width="1000" height="62" rx="12" fill="#0f294a"/>
  <text x="540" y="56" text-anchor="middle" font-size="22" font-weight="bold" fill="#ffffff">FOPL Building Blocks:  ∀x  [ Student(x) ∧ Studies(x, AI) → Passes(x, Exam(x)) ]</text>

  <rect x="40" y="114" width="232" height="248" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <rect x="56" y="130" width="200" height="38" rx="8" fill="#0369a1"/>
  <text x="156" y="155" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">1. Quantifiers (∀, ∃)</text>
  <text x="156" y="198" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">∀x : "For ALL x"</text>
  <text x="156" y="226" text-anchor="middle" font-size="14.5" fill="#334155">Usually paired with →</text>
  <text x="156" y="266" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#c41414">∃x : "There EXISTS x"</text>
  <text x="156" y="294" text-anchor="middle" font-size="14.5" fill="#334155">Usually paired with ∧</text>
  <text x="156" y="334" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Sets scope of variables</text>

  <rect x="296" y="114" width="232" height="248" rx="12" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <rect x="312" y="130" width="200" height="38" rx="8" fill="#0d7377"/>
  <text x="412" y="155" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">2. Terms (Objects)</text>
  <text x="412" y="198" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Constants: Ravi, AI</text>
  <text x="412" y="226" text-anchor="middle" font-size="14.5" fill="#334155">Specific named entities</text>
  <text x="412" y="264" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0d7377">Variables: x, y</text>
  <text x="412" y="298" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#15803d">Functions: Exam(x)</text>
  <text x="412" y="334" text-anchor="middle" font-size="14" fill="#334155">Returns an object term</text>

  <rect x="552" y="114" width="232" height="248" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <rect x="568" y="130" width="200" height="38" rx="8" fill="#15803d"/>
  <text x="668" y="155" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">3. Predicates (Truth)</text>
  <text x="668" y="198" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#15803d">Student(x) → True/False</text>
  <text x="668" y="228" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0369a1">Studies(x, AI) → Relation</text>
  <text x="668" y="264" text-anchor="middle" font-size="14.5" fill="#334155">Maps objects to Boolean</text>
  <text x="668" y="294" text-anchor="middle" font-size="14.5" fill="#334155">Properties &amp; N-ary relations</text>
  <text x="668" y="334" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Atomic formulas in FOL</text>

  <rect x="808" y="114" width="232" height="248" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <rect x="824" y="130" width="200" height="38" rx="8" fill="#b45309"/>
  <text x="924" y="155" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">4. Connectives</text>
  <text x="924" y="198" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">¬ (NOT)   ∧ (AND)</text>
  <text x="924" y="232" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0369a1">∨ (OR)    → (IMPLIES)</text>
  <text x="924" y="266" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#c41414">↔ (IFF / Equivalent)</text>
  <text x="924" y="302" text-anchor="middle" font-size="14" fill="#334155">A → B  ≡  ¬A ∨ B</text>
  <text x="924" y="334" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">Same truth rules as PL</text>
"""))

    # 5. 9-Step Conversion to CNF Flowchart (1080 x 420)
    svgs.append(("ai_m3_cnf_flow", 1080, 420, """
  <rect x="30" y="20" width="315" height="92" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="187" y="52" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">1. Eliminate → &amp; ↔</text>
  <text x="187" y="84" text-anchor="middle" font-size="15" fill="#1e293b">Replace A → B with  ¬A ∨ B</text>
  <line x1="348" y1="66" x2="376" y2="66" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>

  <rect x="382" y="20" width="315" height="92" rx="12" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="539" y="52" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">2. Move ¬ Inward (De Morgan)</text>
  <text x="539" y="84" text-anchor="middle" font-size="15" fill="#1e293b">¬∀x P(x) → ∃x ¬P(x) ; ¬¬P → P</text>
  <line x1="700" y1="66" x2="728" y2="66" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>

  <rect x="734" y="20" width="316" height="92" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="892" y="52" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">3. Standardize Variables</text>
  <text x="892" y="84" text-anchor="middle" font-size="15" fill="#1e293b">Give each quantifier unique var names</text>

  <line x1="892" y1="115" x2="892" y2="152" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>

  <rect x="734" y="158" width="316" height="92" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="892" y="190" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">4. Move Quantifiers Left</text>
  <text x="892" y="222" text-anchor="middle" font-size="15" fill="#1e293b">Prenex Normal Form (∀, ∃ at front)</text>
  <line x1="730" y1="204" x2="702" y2="204" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>

  <rect x="382" y="158" width="315" height="92" rx="12" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="539" y="190" text-anchor="middle" font-size="17" font-weight="bold" fill="#c41414">5. Skolemize (Drop ∃)</text>
  <text x="539" y="222" text-anchor="middle" font-size="15" fill="#1e293b">Replace ∃y with constant c or f(x)</text>
  <line x1="378" y1="204" x2="350" y2="204" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>

  <rect x="30" y="158" width="315" height="92" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="187" y="190" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">6. Drop ∀ Prefix</text>
  <text x="187" y="222" text-anchor="middle" font-size="15" fill="#1e293b">All remaining variables implicitly ∀</text>

  <line x1="187" y1="254" x2="187" y2="294" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>

  <rect x="30" y="300" width="315" height="94" rx="12" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="187" y="332" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">7. Distribute ∨ over ∧</text>
  <text x="187" y="364" text-anchor="middle" font-size="15" fill="#1e293b">A ∨ (B ∧ C) → (A ∨ B) ∧ (A ∨ C)</text>
  <line x1="348" y1="347" x2="376" y2="347" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>

  <rect x="382" y="300" width="315" height="94" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="539" y="332" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">8. Split Conjuncts ∧</text>
  <text x="539" y="364" text-anchor="middle" font-size="15" fill="#1e293b">Each (L1 ∨ L2 ...) becomes a Clause</text>
  <line x1="700" y1="347" x2="728" y2="347" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>

  <rect x="734" y="300" width="316" height="94" rx="12" fill="#0f294a"/>
  <text x="892" y="332" text-anchor="middle" font-size="17" font-weight="bold" fill="#5eead4">9. Rename Vars per Clause</text>
  <text x="892" y="364" text-anchor="middle" font-size="15" fill="#ffffff">Ready for Resolution (NIL)</text>
"""))

    # 6. Marcus Resolution Refutation Tree (1080 x 420)
    svgs.append(("ai_m3_resolution_tree", 1080, 420, """
  <rect x="28" y="18" width="372" height="58" rx="10" fill="#fee2e2" stroke="#c41414" stroke-width="2.2"/>
  <text x="214" y="53" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#c41414">Negated Goal: ¬Hate(Marcus, Caesar)</text>

  <rect x="424" y="18" width="628" height="58" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.2"/>
  <text x="738" y="53" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0369a1">C5: ¬Roman(x) ∨ ¬LoyalTo(x,Caesar) ∨ ¬Ruler(Caesar) ∨ Hate(x,Caesar)</text>

  <line x1="214" y1="78" x2="455" y2="128" stroke="#0f294a" stroke-width="2.8" marker-end="url(#arr)"/>
  <line x1="738" y1="78" x2="575" y2="128" stroke="#0f294a" stroke-width="2.8" marker-end="url(#arr)"/>
  <text x="515" y="108" text-anchor="middle" font-size="14" font-weight="bold" fill="#0d7377">MGU: { x / Marcus }</text>

  <rect x="210" y="132" width="640" height="52" rx="10" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="530" y="164" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">¬Roman(Marcus) ∨ ¬LoyalTo(Marcus, Caesar) ∨ ¬Ruler(Caesar)</text>

  <rect x="48" y="132" width="142" height="52" rx="10" fill="#0369a1"/>
  <text x="119" y="164" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">C4: Ruler(Caesar)</text>

  <line x1="119" y1="186" x2="360" y2="232" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>
  <line x1="530" y1="186" x2="480" y2="232" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>

  <rect x="210" y="236" width="520" height="50" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="470" y="267" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">¬Roman(Marcus) ∨ ¬LoyalTo(Marcus, Caesar)</text>

  <rect x="768" y="236" width="272" height="50" rx="10" fill="#0d7377"/>
  <text x="904" y="267" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">C1+C2+C3: Roman(Marcus) &amp; Loyal</text>

  <line x1="470" y1="288" x2="540" y2="334" stroke="#15803d" stroke-width="3" marker-end="url(#arrG)"/>
  <line x1="904" y1="288" x2="620" y2="334" stroke="#15803d" stroke-width="3" marker-end="url(#arrG)"/>

  <rect x="260" y="338" width="580" height="62" rx="12" fill="#15803d"/>
  <text x="550" y="376" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#ffffff">NIL / {} — EMPTY CLAUSE (Contradiction → PROVED!)</text>
"""))

    # 7. Semantic Network Graph (1080 x 400) — Floating 3D Graph + Scope Boundary
    svgs.append(("ai_m3_semantic_net", 1080, 400, """
  <text x="367" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Semantic Network (Inheritance + Property Links)</text>

  <line x1="365" y1="108" x2="185" y2="205" stroke="#0d7377" stroke-width="3.2" marker-end="url(#arrT)"/>
  <line x1="365" y1="108" x2="545" y2="205" stroke="#0369a1" stroke-width="3.2" marker-end="url(#arrB)"/>
  <line x1="185" y1="205" x2="185" y2="310" stroke="#15803d" stroke-width="3.2" marker-end="url(#arrG)"/>
  <line x1="545" y1="205" x2="545" y2="310" stroke="#b45309" stroke-width="3.2" marker-end="url(#arr)"/>
  <line x1="365" y1="108" x2="545" y2="108" stroke="#6d28d9" stroke-width="3" marker-end="url(#arr)"/>

  <text x="255" y="148" text-anchor="middle" font-size="14" font-weight="bold" fill="#0d7377">IS-A</text>
  <text x="475" y="148" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">IS-A</text>
  <text x="215" y="265" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">IS-A</text>
  <text x="585" y="265" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">INSTANCE</text>
  <text x="455" y="96" text-anchor="middle" font-size="14" font-weight="bold" fill="#6d28d9">HAS</text>

  <ellipse cx="365" cy="108" rx="68" ry="28" fill="#0f294a"/><text x="365" y="114" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Animal</text>
  <ellipse cx="605" cy="108" rx="62" ry="26" fill="#6d28d9"/><text x="605" y="114" text-anchor="middle" font-size="15" font-weight="bold" fill="#ffffff">Cells/Life</text>
  <ellipse cx="185" cy="205" rx="64" ry="28" fill="#0d7377"/><text x="185" y="211" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Mammal</text>
  <ellipse cx="545" cy="205" rx="60" ry="28" fill="#0369a1"/><text x="545" y="211" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Bird</text>
  <ellipse cx="185" cy="316" rx="66" ry="28" fill="#15803d"/><text x="185" y="322" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Dog (Rover)</text>
  <ellipse cx="545" cy="316" rx="76" ry="28" fill="#b45309"/><text x="545" y="322" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Tweety (CanFly)</text>

  <line x1="705" y1="24" x2="705" y2="376" stroke="#cbd5e1" stroke-width="2"/>

  <!-- Partitioned Net Side (Dashed Partition Scope Only) -->
  <text x="887" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0369a1">Partitioned Semantic Net</text>
  <rect x="740" y="70" width="294" height="126" rx="12" fill="none" stroke="#0d7377" stroke-width="2.5" stroke-dasharray="7,4"/>
  <text x="887" y="98" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0d7377">Scope Partition GS1 (∀ Dog)</text>
  <text x="887" y="134" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">d (var) ──Bites──▶ m (Mailman)</text>
  <text x="887" y="168" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">"Every dog bit some mailman"</text>
  <rect x="740" y="218" width="294" height="140" rx="12" fill="#0f294a"/>
  <text x="887" y="252" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#5eead4">Why Partitioning Works:</text>
  <text x="887" y="286" text-anchor="middle" font-size="14.5" fill="#ffffff">Splits graphs into nested</text>
  <text x="887" y="312" text-anchor="middle" font-size="14.5" fill="#ffffff">spaces so ∀ and ∃ scope</text>
  <text x="887" y="338" text-anchor="middle" font-size="14.5" fill="#fde68a">is represented cleanly!</text>
"""))

    # 8. Frame Hierarchy & Procedural Attachment (1080 x 400)
    svgs.append(("ai_m3_frame_struct", 1080, 400, """
  <rect x="40" y="24" width="430" height="352" rx="14" fill="#eff6ff" stroke="#0f294a" stroke-width="2.5"/>
  <rect x="40" y="24" width="430" height="48" rx="10" fill="#0f294a"/>
  <text x="255" y="55" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#ffffff">Class Frame: PPSU_Student</text>
  <text x="68" y="106" font-size="16" font-weight="bold" fill="#0369a1">Slot 1: IS-A         →  University_Learner</text>
  <text x="68" y="144" font-size="16" font-weight="bold" fill="#0d7377">Slot 2: Degree       →  [Default: B.Tech CSE]</text>
  <text x="68" y="182" font-size="16" font-weight="bold" fill="#15803d">Slot 3: Credits_Req  →  160</text>
  <rect x="64" y="212" width="382" height="140" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="255" y="244" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#15803d">Procedural Attachments (Demons)</text>
  <text x="255" y="278" text-anchor="middle" font-size="14.5" fill="#1e293b">• IF-NEEDED: compute_CGPA() on demand</text>
  <text x="255" y="306" text-anchor="middle" font-size="14.5" fill="#1e293b">• IF-ADDED: update_credits_ledger()</text>
  <text x="255" y="334" text-anchor="middle" font-size="14.5" fill="#1e293b">• IF-REMOVED: clear_hostel_allocation()</text>

  <line x1="600" y1="200" x2="476" y2="200" stroke="#0d7377" stroke-width="3.5" marker-end="url(#arrT)"/>
  <text x="538" y="186" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0d7377">Inherits</text>

  <rect x="605" y="24" width="435" height="352" rx="14" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>
  <rect x="605" y="24" width="435" height="48" rx="10" fill="#b45309"/>
  <text x="822" y="55" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#ffffff">Instance Frame: Aarav_Patel</text>
  <text x="633" y="106" font-size="16" font-weight="bold" fill="#0f294a">INSTANCE-OF →  PPSU_Student</text>
  <text x="633" y="144" font-size="16" font-weight="bold" fill="#0369a1">Semester    →  8th (Final Year)</text>
  <text x="633" y="182" font-size="16" font-weight="bold" fill="#15803d">Course_Code →  SECE4221 (AI)</text>
  <text x="633" y="220" font-size="16" font-weight="bold" fill="#c41414">Degree      →  B.Tech CSE (Inherited!)</text>
  <rect x="630" y="252" width="386" height="98" rx="10" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
  <text x="823" y="286" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#b45309">Instance Override Power:</text>
  <text x="823" y="318" text-anchor="middle" font-size="14.5" fill="#1e293b">Local slot values override class defaults!</text>
"""))

    # 9. Forward vs Backward Reasoning (1080 x 390) — Floating Flowcharts
    svgs.append(("ai_m3_fwd_bwd", 1080, 390, """
  <rect x="28" y="22" width="492" height="46" rx="12" fill="#0369a1"/>
  <text x="274" y="52" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#ffffff">Forward Reasoning (Data-Driven)</text>
  <rect x="134" y="90" width="280" height="52" rx="12" fill="#0f294a"/>
  <text x="274" y="122" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#5eead4">Known Facts: Fever(Pat), Cough(Pat)</text>
  <line x1="274" y1="145" x2="274" y2="188" stroke="#0369a1" stroke-width="3" marker-end="url(#arrB)"/>
  <rect x="114" y="192" width="320" height="54" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="274" y="225" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0369a1">Match Rule LHS → Fire &amp; Add Fact</text>
  <line x1="274" y1="248" x2="274" y2="290" stroke="#15803d" stroke-width="3" marker-end="url(#arrG)"/>
  <rect x="134" y="294" width="280" height="52" rx="12" fill="#15803d"/>
  <text x="274" y="326" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#ffffff">Conclusion: Flu(Pat) Reached!</text>

  <line x1="540" y1="24" x2="540" y2="366" stroke="#cbd5e1" stroke-width="2"/>

  <rect x="560" y="22" width="492" height="46" rx="12" fill="#0d7377"/>
  <text x="806" y="52" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#ffffff">Backward Reasoning (Goal-Driven)</text>
  <rect x="666" y="90" width="280" height="52" rx="12" fill="#c41414"/>
  <text x="806" y="122" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#ffffff">Hypothesis Goal: Flu(Pat)?</text>
  <line x1="806" y1="145" x2="806" y2="188" stroke="#0d7377" stroke-width="3" marker-end="url(#arrT)"/>
  <rect x="646" y="192" width="320" height="54" rx="12" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="806" y="225" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0d7377">Match Rule RHS → Prove Subgoals</text>
  <line x1="806" y1="248" x2="806" y2="290" stroke="#15803d" stroke-width="3" marker-end="url(#arrG)"/>
  <rect x="666" y="294" width="280" height="52" rx="12" fill="#0f294a"/>
  <text x="806" y="326" text-anchor="middle" font-size="16.5" font-weight="bold" fill="#5eead4">Verify Facts: Fever? Yes! Cough? Yes!</text>
"""))

    # 10. Non-Monotonic Reasoning & TMS Graph (1080 x 400) — Open Floating Diagrams
    svgs.append(("ai_m3_nmr_tms", 1080, 400, """
  <text x="275" y="48" text-anchor="middle" font-size="20" font-weight="bold" fill="#b45309">Non-Monotonic Update (New Exception)</text>
  <line x1="85" y1="60" x2="465" y2="60" stroke="#b45309" stroke-width="2.5"/>
  <rect x="65" y="80" width="420" height="58" rx="12" fill="#15803d"/>
  <text x="275" y="114" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Time t1: Know Bird(Tweety) → Flies(Tweety) [IN]</text>
  <line x1="275" y1="140" x2="275" y2="180" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>
  <rect x="65" y="184" width="420" height="58" rx="12" fill="#0369a1"/>
  <text x="275" y="218" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Time t2: Learn New Fact → Penguin(Tweety)</text>
  <line x1="275" y1="244" x2="275" y2="284" stroke="#c41414" stroke-width="3" marker-end="url(#arrR)"/>
  <rect x="65" y="288" width="420" height="64" rx="12" fill="#c41414"/>
  <text x="275" y="325" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Retract! Flies(Tweety) → [OUT] (Default Overridden)</text>

  <line x1="540" y1="24" x2="540" y2="376" stroke="#cbd5e1" stroke-width="2"/>

  <text x="805" y="48" text-anchor="middle" font-size="20" font-weight="bold" fill="#0f294a">JTMS Dependency &amp; Justification Graph</text>
  <line x1="625" y1="60" x2="985" y2="60" stroke="#0f294a" stroke-width="2.5"/>
  <rect x="615" y="92" width="160" height="52" rx="12" fill="#0369a1"/>
  <text x="695" y="123" text-anchor="middle" font-size="15" font-weight="bold" fill="#ffffff">+ IN: Bird(Tweety)</text>
  <rect x="835" y="92" width="160" height="52" rx="12" fill="#c41414"/>
  <text x="915" y="123" text-anchor="middle" font-size="15" font-weight="bold" fill="#ffffff">- OUT-list: Penguin</text>
  <line x1="695" y1="146" x2="775" y2="206" stroke="#15803d" stroke-width="2.8" marker-end="url(#arrG)"/>
  <line x1="915" y1="146" x2="835" y2="206" stroke="#c41414" stroke-width="2.8" stroke-dasharray="6,4" marker-end="url(#arrR)"/>
  <rect x="665" y="210" width="280" height="60" rx="12" fill="#0f294a"/>
  <text x="805" y="246" text-anchor="middle" font-size="16" font-weight="bold" fill="#5eead4">Belief Node: Flies(Tweety)</text>
  <text x="805" y="316" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#334155">Valid ONLY while IN-list holds &amp; OUT-list empty!</text>
  <text x="805" y="344" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0d7377">Tracks WHO justified WHAT for instant updates</text>
"""))

    return svgs


def generate_all(root: str) -> dict[str, str]:
    out_dir = os.path.join(root, "temp", "ai_m3_svgs")
    temp_dir = os.path.join(root, "temp")
    return render_svg_batch(get_ai_m3_svgs(), out_dir, temp_dir, transparent_bg=True)


if __name__ == "__main__":
    r = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    res = generate_all(r)
    print(f"Rendered {len(res)} AI Module 3 3D SVGs ->", os.path.join(r, "temp", "ai_m3_svgs"))
