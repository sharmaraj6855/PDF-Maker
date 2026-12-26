"""Generate transparent 32-bit RGBA 3D SVGs for AI MOD-04, AI PRAC 5-6, and NNDL PRAC 4-6."""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ds_svg_diagrams import render_svg_batch


def get_ai_nndl_new_svgs() -> list[tuple[str, int, int, str]]:
    svgs: list[tuple[str, int, int, str]] = []

    # 1. AI MOD-04 Cover Hero (640 x 445): Prolog Declarative Engine
    svgs.append(("cover_ai_m4_hero", 640, 445, """
  <rect x="44" y="28" width="552" height="54" rx="14" fill="#0f294a" stroke="#0d7377" stroke-width="2"/>
  <text x="320" y="61" text-anchor="middle" font-size="19.5" font-weight="bold" fill="#5eead4">?- ancestor(dashrath, Who).  →  Who = ram ; luv ; kush</text>

  <rect x="36" y="120" width="236" height="122" rx="14" fill="#eff6ff" stroke="#0369a1" stroke-width="2.2"/>
  <text x="154" y="148" text-anchor="middle" font-size="16" font-weight="bold" fill="#0f294a">Facts &amp; Rules KB</text>
  <text x="52" y="176" font-size="14" font-weight="bold" fill="#0b6e73">parent(dashrath, ram).</text>
  <text x="52" y="199" font-size="14" font-weight="bold" fill="#0369a1">ancestor(X, Z) :-</text>
  <text x="68" y="222" font-size="14" fill="#1e293b">parent(X, Y), ancestor(Y, Z).</text>

  <path d="M 278 181 L 346 181" stroke="#0f294a" stroke-width="3" fill="none"/>
  <polygon points="346,174 360,181 346,188" fill="#0f294a"/>

  <ellipse cx="478" cy="181" rx="112" ry="62" fill="#0f294a" stroke="#0284c7" stroke-width="2.5"/>
  <text x="478" y="172" text-anchor="middle" font-size="17" font-weight="bold" fill="#7dd3fc">Prolog Inference</text>
  <text x="478" y="196" text-anchor="middle" font-size="14.5" fill="#f8fafc">Unification + Backtracking</text>

  <path d="M 426 244 L 386 304" stroke="#15803d" stroke-width="2.8" fill="none"/>
  <path d="M 526 244 L 552 304" stroke="#c41414" stroke-width="2.5" stroke-dasharray="6,4" fill="none"/>

  <rect x="296" y="308" width="168" height="58" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2.2"/>
  <text x="380" y="335" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#15803d">Goal Proved: true</text>
  <text x="380" y="355" text-anchor="middle" font-size="13" fill="#0f294a">{Who = ram, luv, kush}</text>

  <rect x="486" y="308" width="124" height="58" rx="12" fill="#fee2e2" stroke="#c41414" stroke-width="2.2"/>
  <text x="548" y="335" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#c41414">Dead Branch</text>
  <text x="548" y="355" text-anchor="middle" font-size="13" fill="#991b1b">fail → Backtrack</text>

  <rect x="36" y="294" width="236" height="82" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="154" y="322" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">Declarative Paradigm</text>
  <text x="154" y="346" text-anchor="middle" font-size="13.5" fill="#1e293b">Specify WHAT is true (Logic)</text>
  <text x="154" y="365" text-anchor="middle" font-size="13.5" fill="#15803d">Prolog figures out HOW!</text>

  <text x="320" y="420" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">SECE4221 Module 4  •  Facts  |  Rules  |  Unification  |  Control &amp; Arithmetic</text>
"""))

    # 2. AI MOD-04 SLD Resolution & Backtracking Tree (980 x 400)
    svgs.append(("ai_m4_sld_tree", 980, 400, """
  <rect x="290" y="18" width="400" height="52" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2"/>
  <text x="490" y="42" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Query: ?- grandparent(dashrath, GC).</text>
  <text x="490" y="61" text-anchor="middle" font-size="13" fill="#5eead4">Rule: grandparent(X, Z) :- parent(X, Y), parent(Y, Z).</text>

  <line x1="490" y1="70" x2="490" y2="114" stroke="#0f294a" stroke-width="2.5"/>
  <rect x="308" y="114" width="364" height="48" rx="11" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.2"/>
  <text x="490" y="136" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">Subgoals: parent(dashrath, Y), parent(Y, GC)</text>
  <text x="490" y="154" text-anchor="middle" font-size="13" fill="#0369a1">Bind X = dashrath  |  Search KB top-to-bottom</text>

  <line x1="410" y1="162" x2="235" y2="218" stroke="#15803d" stroke-width="2.6"/>
  <line x1="570" y1="162" x2="745" y2="218" stroke="#c41414" stroke-width="2.4" stroke-dasharray="6,4"/>

  <rect x="85" y="218" width="300" height="50" rx="11" fill="#dcfce7" stroke="#15803d" stroke-width="2.2"/>
  <text x="235" y="240" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">1. Y = ram  →  parent(ram, GC)?</text>
  <text x="235" y="259" text-anchor="middle" font-size="13" fill="#0f294a">Matches parent(ram, luv) &amp; parent(ram, kush)</text>

  <rect x="600" y="218" width="300" height="50" rx="11" fill="#fef3c7" stroke="#b45309" stroke-width="2.2"/>
  <text x="750" y="240" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#b45309">2. Press ';' → Backtrack Y = bharat</text>
  <text x="750" y="259" text-anchor="middle" font-size="13" fill="#991b1b">No parent(bharat, GC) → FAIL cleanly!</text>

  <line x1="175" y1="268" x2="135" y2="322" stroke="#15803d" stroke-width="2.5"/>
  <line x1="295" y1="268" x2="345" y2="322" stroke="#15803d" stroke-width="2.5"/>

  <rect x="45" y="322" width="180" height="54" rx="10" fill="#15803d"/>
  <text x="135" y="346" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">GC = luv ✓</text>
  <text x="135" y="366" text-anchor="middle" font-size="12.5" fill="#dcfce7">Solution 1 Found</text>

  <rect x="255" y="322" width="180" height="54" rx="10" fill="#0d7377"/>
  <text x="345" y="346" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">GC = kush ✓</text>
  <text x="345" y="366" text-anchor="middle" font-size="12.5" fill="#ccfbf1">Solution 2 (via ;)</text>

  <rect x="645" y="322" width="210" height="54" rx="10" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="750" y="347" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">false. (Search Ends)</text>
  <text x="750" y="366" text-anchor="middle" font-size="12.5" fill="#7f1d1d">All clauses exhausted</text>
"""))

    # 3. AI MOD-04 Cut (!) & Negation Diagram (980 x 390)
    svgs.append(("ai_m4_control_cut", 980, 390, r"""
  <rect x="40" y="24" width="420" height="340" rx="16" fill="#eff6ff" stroke="#0369a1" stroke-width="2.2"/>
  <text x="250" y="56" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Without Cut (!): Explores All Clauses</text>
  <circle cx="250" cy="112" r="24" fill="#0f294a"/><text x="250" y="118" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">grade</text>
  <line x1="250" y1="136" x2="140" y2="214" stroke="#0369a1" stroke-width="2.5"/>
  <line x1="250" y1="136" x2="250" y2="214" stroke="#0369a1" stroke-width="2.5"/>
  <line x1="250" y1="136" x2="360" y2="214" stroke="#0369a1" stroke-width="2.5"/>
  <rect x="85" y="214" width="110" height="52" rx="10" fill="#15803d"/>
  <text x="140" y="238" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">A (M>=80)</text>
  <text x="140" y="256" text-anchor="middle" font-size="12" fill="#dcfce7">Success 1</text>
  <rect x="205" y="214" width="90" height="52" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
  <text x="250" y="245" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#b45309">Backtrack?</text>
  <rect x="305" y="214" width="110" height="52" rx="10" fill="#fee2e2" stroke="#c41414" stroke-width="1.8"/>
  <text x="360" y="245" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#c41414">Slow Retry</text>
  <text x="250" y="328" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#c41414">Redundant checks even after M &gt;= 80 matches!</text>

  <rect x="520" y="24" width="420" height="340" rx="16" fill="#ecfdf5" stroke="#15803d" stroke-width="2.2"/>
  <text x="730" y="56" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">With Cut (!): Locks Choice &amp; Prunes</text>
  <circle cx="730" cy="112" r="24" fill="#0d7377"/><text x="730" y="118" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">grade !</text>
  <line x1="730" y1="136" x2="620" y2="214" stroke="#15803d" stroke-width="3"/>
  <line x1="730" y1="136" x2="730" y2="214" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5,4"/>
  <line x1="730" y1="136" x2="840" y2="214" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5,4"/>
  <rect x="562" y="214" width="116" height="52" rx="10" fill="#15803d"/>
  <text x="620" y="238" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">A (M>=80, !)</text>
  <text x="620" y="256" text-anchor="middle" font-size="12" fill="#dcfce7">Locked Choice</text>
  <rect x="688" y="214" width="84" height="52" rx="10" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5"/>
  <text x="730" y="245" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">✂ PRUNED</text>
  <rect x="784" y="214" width="112" height="52" rx="10" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5"/>
  <text x="840" y="245" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">✂ PRUNED</text>
  <text x="730" y="328" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0f294a">Fast, deterministic!  Negation: \+ Goal :- Goal, !, fail.</text>
"""))

    # 4. AI MOD-04 Arithmetic Operators (= vs is vs =:=) (980 x 380)
    svgs.append(("ai_m4_arith_flow", 980, 380, """
  <rect x="30" y="30" width="286" height="310" rx="16" fill="#fef2f2" stroke="#c41414" stroke-width="2.2"/>
  <text x="173" y="66" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#c41414">1. Unification:  X = 2 + 3</text>
  <circle cx="173" cy="128" r="24" fill="#c41414"/><text x="173" y="135" text-anchor="middle" font-size="20" font-weight="bold" fill="#ffffff">+</text>
  <line x1="156" y1="146" x2="122" y2="195" stroke="#1e293b" stroke-width="2.2"/>
  <line x1="190" y1="146" x2="224" y2="195" stroke="#1e293b" stroke-width="2.2"/>
  <circle cx="122" cy="212" r="20" fill="#0f294a"/><text x="122" y="218" text-anchor="middle" font-size="15" font-weight="bold" fill="#ffffff">2</text>
  <circle cx="224" cy="212" r="20" fill="#0f294a"/><text x="224" y="218" text-anchor="middle" font-size="15" font-weight="bold" fill="#ffffff">3</text>
  <rect x="52" y="264" width="242" height="54" rx="10" fill="#ffffff" stroke="#c41414" stroke-width="1.6"/>
  <text x="173" y="288" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#c41414">Result: X = 2+3  (NOT 5!)</text>
  <text x="173" y="307" text-anchor="middle" font-size="12.5" fill="#475569">Structural match only, zero math</text>

  <rect x="347" y="30" width="286" height="310" rx="16" fill="#ecfdf5" stroke="#15803d" stroke-width="2.2"/>
  <text x="490" y="66" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#15803d">2. Evaluation:  X is 2 + 3</text>
  <rect x="405" y="106" width="170" height="44" rx="10" fill="#0d7377"/>
  <text x="490" y="134" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Eval RHS → 5</text>
  <path d="M 490 150 L 490 188" stroke="#15803d" stroke-width="3" fill="none"/>
  <polygon points="483,184 497,184 490,198" fill="#15803d"/>
  <circle cx="490" cy="222" r="24" fill="#15803d"/><text x="490" y="229" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">5</text>
  <rect x="369" y="264" width="242" height="54" rx="10" fill="#ffffff" stroke="#15803d" stroke-width="1.6"/>
  <text x="490" y="288" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">Result: X = 5  (Evaluated!)</text>
  <text x="490" y="307" text-anchor="middle" font-size="12.5" fill="#475569">RHS MUST have bound variables</text>

  <rect x="664" y="30" width="286" height="310" rx="16" fill="#eff6ff" stroke="#0369a1" stroke-width="2.2"/>
  <text x="807" y="66" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#0369a1">3. Compare:  2+3 =:= 1+4</text>
  <rect x="692" y="110" width="96" height="44" rx="10" fill="#0369a1"/>
  <text x="740" y="137" text-anchor="middle" font-size="15" font-weight="bold" fill="#ffffff">LHS → 5</text>
  <rect x="826" y="110" width="96" height="44" rx="10" fill="#0369a1"/>
  <text x="874" y="137" text-anchor="middle" font-size="15" font-weight="bold" fill="#ffffff">RHS → 5</text>
  <text x="807" y="205" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">5 == 5  →  TRUE!</text>
  <rect x="686" y="264" width="242" height="54" rx="10" fill="#ffffff" stroke="#0369a1" stroke-width="1.6"/>
  <text x="807" y="288" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0369a1">Evaluates BOTH Sides</text>
  <text x="807" y="307" text-anchor="middle" font-size="12.5" fill="#475569">2+3 = 1+4 would return false!</text>
"""))

    # 5. AI PRAC-05 Cover Hero (640 x 445): Animal Taxonomy Rules
    svgs.append(("cover_ai_p5_hero", 640, 445, """
  <rect x="54" y="26" width="532" height="50" rx="14" fill="#0f294a" stroke="#0d7377" stroke-width="2"/>
  <text x="320" y="57" text-anchor="middle" font-size="19" font-weight="bold" fill="#5eead4">?- mammal(X), lives_in(X, water).  →  X = whale</text>
  <ellipse cx="320" cy="145" rx="95" ry="34" fill="#0369a1"/>
  <text x="320" y="151" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">animal(X)</text>
  <line x1="265" y1="172" x2="155" y2="232" stroke="#0d7377" stroke-width="2.6"/>
  <line x1="375" y1="172" x2="485" y2="232" stroke="#b45309" stroke-width="2.6"/>
  <rect x="75" y="232" width="160" height="46" rx="11" fill="#0d7377"/>
  <text x="155" y="261" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">mammal(X)</text>
  <rect x="405" y="232" width="160" height="46" rx="11" fill="#b45309"/>
  <text x="485" y="261" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">bird(X) / fish(X)</text>
  <rect x="45" y="318" width="110" height="44" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="100" y="346" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#15803d">dog, cat</text>
  <rect x="172" y="318" width="128" height="44" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="236" y="346" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#0369a1">whale, bat</text>
  <rect x="405" y="318" width="160" height="44" rx="10" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="485" y="346" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#c41414">eagle, shark</text>
  <line x1="125" y1="278" x2="100" y2="318" stroke="#15803d" stroke-width="2.2"/>
  <line x1="185" y1="278" x2="236" y2="318" stroke="#0369a1" stroke-width="2.2"/>
  <line x1="485" y1="278" x2="485" y2="318" stroke="#c41414" stroke-width="2.2"/>
  <text x="320" y="415" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Practical 5  •  Prolog Knowledge Base  |  Behavioral Inference</text>
"""))

    # 6. AI PRAC-05 Animal Taxonomy & Behavioral Rules SVG (980 x 400)
    svgs.append(("ai_p5_animal_tax", 980, 400, r"""
  <rect x="370" y="18" width="240" height="50" rx="12" fill="#0f294a"/>
  <text x="490" y="48" text-anchor="middle" font-size="18" font-weight="bold" fill="#ffffff">Root: animal(X)</text>

  <line x1="430" y1="68" x2="210" y2="122" stroke="#0d7377" stroke-width="2.8"/>
  <line x1="490" y1="68" x2="550" y2="122" stroke="#0369a1" stroke-width="2.8"/>
  <line x1="550" y1="68" x2="815" y2="122" stroke="#b45309" stroke-width="2.8"/>

  <rect x="70" y="122" width="280" height="58" rx="12" fill="#0d7377"/>
  <text x="210" y="147" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">mammal(X)</text>
  <text x="210" y="168" text-anchor="middle" font-size="13" fill="#ccfbf1">warm_blooded(X), gives_birth(X)</text>

  <rect x="425" y="122" width="250" height="58" rx="12" fill="#0369a1"/>
  <text x="550" y="147" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">bird(X)</text>
  <text x="550" y="168" text-anchor="middle" font-size="13" fill="#e0f2fe">has_feathers(X), lays_eggs(X)</text>

  <rect x="710" y="122" width="220" height="58" rx="12" fill="#b45309"/>
  <text x="820" y="147" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">fish(X)</text>
  <text x="820" y="168" text-anchor="middle" font-size="13" fill="#fef3c7">has_gills(X), lives_in(water)</text>

  <line x1="125" y1="180" x2="90" y2="235" stroke="#15803d" stroke-width="2.2"/>
  <line x1="210" y1="180" x2="210" y2="235" stroke="#15803d" stroke-width="2.2"/>
  <line x1="295" y1="180" x2="340" y2="235" stroke="#c41414" stroke-width="2.2"/>
  <line x1="500" y1="180" x2="480" y2="235" stroke="#0369a1" stroke-width="2.2"/>
  <line x1="600" y1="180" x2="625" y2="235" stroke="#6d28d9" stroke-width="2.2"/>
  <line x1="820" y1="180" x2="820" y2="235" stroke="#b45309" stroke-width="2.2"/>

  <rect x="28" y="235" width="124" height="56" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="90" y="259" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">dog / lion</text>
  <text x="90" y="278" text-anchor="middle" font-size="12.5" fill="#1e293b">walks, barks/roars</text>

  <rect x="162" y="235" width="106" height="56" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="215" y="259" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">bat</text>
  <text x="215" y="278" text-anchor="middle" font-size="12.5" fill="#1e293b">mammal + flies!</text>

  <rect x="278" y="235" width="122" height="56" rx="10" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="339" y="259" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">whale</text>
  <text x="339" y="278" text-anchor="middle" font-size="12.5" fill="#1e293b">mammal + swims!</text>

  <rect x="422" y="235" width="116" height="56" rx="10" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="480" y="259" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">eagle</text>
  <text x="480" y="278" text-anchor="middle" font-size="12.5" fill="#1e293b">flies, hunts</text>

  <rect x="552" y="235" width="146" height="56" rx="10" fill="#f3e8ff" stroke="#6d28d9" stroke-width="2"/>
  <text x="625" y="259" text-anchor="middle" font-size="15" font-weight="bold" fill="#6d28d9">penguin</text>
  <text x="625" y="278" text-anchor="middle" font-size="12.5" fill="#1e293b">bird + \+ can_fly</text>

  <rect x="745" y="235" width="150" height="56" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="820" y="259" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">shark / salmon</text>
  <text x="820" y="278" text-anchor="middle" font-size="12.5" fill="#1e293b">swims, gills</text>

  <rect x="130" y="322" width="720" height="52" rx="11" fill="#0f294a"/>
  <text x="490" y="354" text-anchor="middle" font-size="15" font-weight="bold" fill="#5eead4">Derived Rule:  aquatic_mammal(X) :- mammal(X), lives_in(X, water).  →  Unifies X = whale!</text>
"""))

    # 7. AI PRAC-06 Cover Hero (640 x 445): Family Tree Relationships
    svgs.append(("cover_ai_p6_hero", 640, 445, """
  <rect x="50" y="26" width="540" height="50" rx="14" fill="#0f294a" stroke="#0d7377" stroke-width="2"/>
  <text x="320" y="57" text-anchor="middle" font-size="18.5" font-weight="bold" fill="#5eead4">?- uncle(lakshman, luv).  →  true  |  ?- cousin(luv, angad).  →  true</text>
  <rect x="145" y="108" width="145" height="46" rx="10" fill="#0369a1"/><text x="217" y="137" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">Dashrath (M)</text>
  <rect x="350" y="108" width="145" height="46" rx="10" fill="#6d28d9"/><text x="422" y="137" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">Kaushalya (F)</text>
  <line x1="290" y1="131" x2="350" y2="131" stroke="#0f294a" stroke-width="3"/>
  <line x1="320" y1="131" x2="320" y2="180" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="170" y1="180" x2="470" y2="180" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="170" y1="180" x2="170" y2="210" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="470" y1="180" x2="470" y2="210" stroke="#0f294a" stroke-width="2.5"/>
  <rect x="100" y="210" width="140" height="44" rx="10" fill="#0d7377"/><text x="170" y="238" text-anchor="middle" font-size="15" font-weight="bold" fill="#ffffff">Ram (M) + Sita</text>
  <rect x="395" y="210" width="150" height="44" rx="10" fill="#b45309"/><text x="470" y="238" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#ffffff">Lakshman + Urmila</text>
  <line x1="170" y1="254" x2="110" y2="306" stroke="#15803d" stroke-width="2.4"/>
  <line x1="170" y1="254" x2="230" y2="306" stroke="#15803d" stroke-width="2.4"/>
  <line x1="470" y1="254" x2="470" y2="306" stroke="#15803d" stroke-width="2.4"/>
  <rect x="52" y="306" width="110" height="44" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="107" y="334" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Luv (M)</text>
  <rect x="180" y="306" width="110" height="44" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="235" y="334" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Kush (M)</text>
  <rect x="415" y="306" width="110" height="44" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><text x="470" y="334" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">Angad (M)</text>
  <text x="320" y="405" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Practical 6  •  Parent/2 Facts  |  Derived Rules  |  Recursive Ancestor/2</text>
"""))

    # 8. AI PRAC-06 Full 3-Generation Family Tree Diagram (980 x 400)
    svgs.append(("ai_p6_family_tree", 980, 400, r"""
  <text x="72" y="66" font-size="15" font-weight="bold" fill="#0369a1">Gen 1 (Grandparents)</text>
  <rect x="300" y="28" width="175" height="54" rx="12" fill="#0f294a"/><text x="387" y="54" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">dashrath (male)</text>
  <text x="387" y="73" text-anchor="middle" font-size="12" fill="#7dd3fc">Root Father</text>
  <rect x="550" y="28" width="185" height="54" rx="12" fill="#6d28d9"/><text x="642" y="54" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">kaushalya (female)</text>
  <text x="642" y="73" text-anchor="middle" font-size="12" fill="#ddd6fe">Root Mother</text>
  <line x1="475" y1="55" x2="550" y2="55" stroke="#0f294a" stroke-width="3"/>

  <line x1="512" y1="55" x2="512" y2="118" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="250" y1="118" x2="775" y2="118" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="250" y1="118" x2="250" y2="148" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="512" y1="118" x2="512" y2="148" stroke="#0f294a" stroke-width="2.5"/>
  <line x1="775" y1="118" x2="775" y2="148" stroke="#0f294a" stroke-width="2.5"/>

  <text x="54" y="182" font-size="14.5" font-weight="bold" fill="#0d7377">Gen 2 (Parents)</text>
  <rect x="175" y="148" width="150" height="54" rx="11" fill="#0d7377"/><text x="250" y="174" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">ram (M) + sita (F)</text>
  <text x="250" y="193" text-anchor="middle" font-size="12" fill="#ccfbf1">parent(dashrath, ram)</text>
  <rect x="427" y="148" width="170" height="54" rx="11" fill="#b45309"/><text x="512" y="174" text-anchor="middle" font-size="15" font-weight="bold" fill="#ffffff">lakshman + urmila</text>
  <text x="512" y="193" text-anchor="middle" font-size="12" fill="#fef3c7">sibling(ram, lakshman)</text>
  <rect x="695" y="148" width="160" height="54" rx="11" fill="#0369a1"/><text x="775" y="174" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">priya (female)</text>
  <text x="775" y="193" text-anchor="middle" font-size="12" fill="#e0f2fe">aunt(priya, luv)</text>

  <line x1="250" y1="202" x2="180" y2="262" stroke="#15803d" stroke-width="2.4"/>
  <line x1="250" y1="202" x2="320" y2="262" stroke="#15803d" stroke-width="2.4"/>
  <line x1="512" y1="202" x2="512" y2="262" stroke="#b45309" stroke-width="2.4"/>

  <text x="54" y="294" font-size="14.5" font-weight="bold" fill="#15803d">Gen 3 (Children)</text>
  <rect x="200" y="262" width="116" height="50" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="258" y="292" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">luv (male)</text>
  <rect x="330" y="262" width="116" height="50" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="388" y="292" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">kush (male)</text>
  <rect x="444" y="262" width="136" height="50" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><text x="512" y="292" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#b45309">angad (male)</text>

  <rect x="160" y="334" width="660" height="46" rx="10" fill="#0f294a"/>
  <text x="490" y="362" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#5eead4">Key Rule Guard: sibling(X, Y) :- parent(P, X), parent(P, Y), X \= Y.  [Prevents self-sibling match!]</text>
"""))

    # 9. NNDL PRAC-04 CNN Architecture 3D Pipeline (980 x 390)
    svgs.append(("nndl_p4_cnn_arch", 980, 390, """
  <rect x="25" y="105" width="122" height="145" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.4"/>
  <text x="86" y="148" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#0f294a">Input Image</text>
  <text x="86" y="176" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">28 × 28 × 1</text>
  <text x="86" y="205" text-anchor="middle" font-size="13" fill="#334155">Grayscale Digits</text>
  <text x="86" y="226" text-anchor="middle" font-size="13" fill="#15803d">[0.0 .. 1.0]</text>

  <path d="M 150 177 L 185 177" stroke="#0f294a" stroke-width="3"/><polygon points="183,170 197,177 183,184" fill="#0f294a"/>

  <rect x="198" y="88" width="150" height="178" rx="12" fill="#0369a1"/>
  <text x="273" y="130" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Conv2D + ReLU</text>
  <text x="273" y="158" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#7dd3fc">32 Filters (3×3)</text>
  <text x="273" y="186" text-anchor="middle" font-size="14" fill="#ffffff">Output: 26×26×32</text>
  <text x="273" y="216" text-anchor="middle" font-size="13" fill="#e0f2fe">Detects Edges &amp;</text>
  <text x="273" y="236" text-anchor="middle" font-size="13" fill="#e0f2fe">Curves Locally</text>

  <path d="M 352 177 L 387 177" stroke="#0f294a" stroke-width="3"/><polygon points="385,170 399,177 385,184" fill="#0f294a"/>

  <rect x="400" y="102" width="142" height="150" rx="12" fill="#0d7377"/>
  <text x="471" y="142" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">MaxPool2D</text>
  <text x="471" y="170" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#5eead4">Pool (2×2, S=2)</text>
  <text x="471" y="198" text-anchor="middle" font-size="14" fill="#ffffff">Output: 13×13×32</text>
  <text x="471" y="224" text-anchor="middle" font-size="13" fill="#ccfbf1">75% Downsample</text>

  <path d="M 546 177 L 581 177" stroke="#0f294a" stroke-width="3"/><polygon points="579,170 593,177 579,184" fill="#0f294a"/>

  <rect x="594" y="114" width="136" height="126" rx="12" fill="#6d28d9"/>
  <text x="662" y="154" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Flatten</text>
  <text x="662" y="182" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#ddd6fe">13×13×32</text>
  <text x="662" y="208" text-anchor="middle" font-size="14" fill="#ffffff">→ 5,408 Vector</text>

  <path d="M 734 177 L 769 177" stroke="#0f294a" stroke-width="3"/><polygon points="767,170 781,177 767,184" fill="#0f294a"/>

  <rect x="782" y="96" width="172" height="162" rx="12" fill="#15803d"/>
  <text x="868" y="138" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">Dense + Softmax</text>
  <text x="868" y="168" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#bbf7d0">FC(128) → 10</text>
  <text x="868" y="198" text-anchor="middle" font-size="14" fill="#ffffff">Probabilities [0..9]</text>
  <text x="868" y="226" text-anchor="middle" font-size="13.5" font-weight="bold" fill="#fde68a">ŷ = argmax(p)</text>

  <rect x="145" y="302" width="690" height="50" rx="10" fill="#0f294a"/>
  <text x="490" y="333" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#5eead4">Output Size Formula:  O = floor((W − K + 2P) / S) + 1   |   Params = (K_h × K_w × C_in + 1) × C_out</text>
"""))

    # 10. NNDL PRAC-05 Transfer Learning Architecture (980 x 390)
    svgs.append(("nndl_p5_transfer", 980, 390, """
  <rect x="28" y="26" width="464" height="270" rx="16" fill="#eff6ff" stroke="#0369a1" stroke-width="2.5"/>
  <text x="260" y="60" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Pretrained Backbone (ImageNet 1.4M Images)</text>
  <rect x="55" y="84" width="115" height="175" rx="10" fill="#0f294a"/>
  <text x="112" y="138" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#ffffff">Conv Block 1</text>
  <text x="112" y="164" text-anchor="middle" font-size="12.5" fill="#7dd3fc">Edges &amp; Color</text>
  <text x="112" y="218" text-anchor="middle" font-size="13" font-weight="bold" fill="#5eead4">❄ FROZEN</text>
  <rect x="195" y="84" width="120" height="175" rx="10" fill="#0369a1"/>
  <text x="255" y="138" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#ffffff">Conv Blocks 2-4</text>
  <text x="255" y="164" text-anchor="middle" font-size="12.5" fill="#e0f2fe">Textures &amp; Shapes</text>
  <text x="255" y="218" text-anchor="middle" font-size="13" font-weight="bold" fill="#5eead4">❄ FROZEN</text>
  <rect x="340" y="84" width="128" height="175" rx="10" fill="#0d7377"/>
  <text x="404" y="138" text-anchor="middle" font-size="14.5" font-weight="bold" fill="#ffffff">Top Conv Layer</text>
  <text x="404" y="164" text-anchor="middle" font-size="12.5" fill="#ccfbf1">Object Parts</text>
  <text x="404" y="218" text-anchor="middle" font-size="13" font-weight="bold" fill="#fde68a">Optional Tune</text>

  <path d="M 498 165 L 542 165" stroke="#15803d" stroke-width="3.2"/><polygon points="540,157 556,165 540,173" fill="#15803d"/>

  <rect x="558" y="26" width="394" height="270" rx="16" fill="#ecfdf5" stroke="#15803d" stroke-width="2.5"/>
  <text x="755" y="60" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">New Trainable Classifier Head</text>
  <rect x="582" y="96" width="108" height="150" rx="10" fill="#15803d"/>
  <text x="636" y="155" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">GlobalAvg</text>
  <text x="636" y="177" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Pool2D</text>
  <text x="636" y="210" text-anchor="middle" font-size="12.5" fill="#dcfce7">1280-D vec</text>
  <rect x="708" y="96" width="108" height="150" rx="10" fill="#b45309"/>
  <text x="762" y="155" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Dense(128)</text>
  <text x="762" y="177" text-anchor="middle" font-size="13" fill="#fef3c7">+ Dropout 0.3</text>
  <text x="762" y="212" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">🔥 TRAIN</text>
  <rect x="832" y="96" width="100" height="150" rx="10" fill="#c41414"/>
  <text x="882" y="155" text-anchor="middle" font-size="14" font-weight="bold" fill="#ffffff">Softmax</text>
  <text x="882" y="177" text-anchor="middle" font-size="13.5" fill="#fee2e2">K Classes</text>
  <text x="882" y="212" text-anchor="middle" font-size="13" font-weight="bold" fill="#ffffff">🔥 TRAIN</text>

  <rect x="90" y="320" width="800" height="48" rx="10" fill="#0f294a"/>
  <text x="490" y="350" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#5eead4">include_top=False discards original 1000-class ImageNet head &amp; preserves universal visual filters!</text>
"""))

    # 11. NNDL PRAC-06 LSTM Cell Gates Diagram (980 x 400)
    svgs.append(("nndl_p6_lstm_cell", 980, 400, """
  <rect x="145" y="28" width="690" height="320" rx="22" fill="#f8fafc" stroke="#0f294a" stroke-width="2.5"/>
  <text x="490" y="58" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">LSTM Memory Cell Architecture (Time Step t)</text>

  <!-- Cell State Highway -->
  <line x1="60" y1="106" x2="910" y2="106" stroke="#0d7377" stroke-width="4.5"/>
  <polygon points="908,98 926,106 908,114" fill="#0d7377"/>
  <text x="42" y="92" font-size="14.5" font-weight="bold" fill="#0f294a">C_(t-1)</text>
  <text x="955" y="92" text-anchor="end" font-size="14.5" font-weight="bold" fill="#15803d">C_t (Long-Term Memory)</text>

  <!-- Forget, Input, Output Gates -->
  <rect x="210" y="196" width="142" height="72" rx="12" fill="#c41414"/>
  <text x="281" y="226" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">Forget Gate (f_t)</text>
  <text x="281" y="250" text-anchor="middle" font-size="13.5" fill="#fee2e2">σ(W_f · [h, x] + b_f)</text>

  <rect x="392" y="196" width="152" height="72" rx="12" fill="#0369a1"/>
  <text x="468" y="226" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">Input Gate (i_t, C̃_t)</text>
  <text x="468" y="250" text-anchor="middle" font-size="13.5" fill="#e0f2fe">σ × tanh (Write New)</text>

  <rect x="615" y="196" width="152" height="72" rx="12" fill="#6d28d9"/>
  <text x="691" y="226" text-anchor="middle" font-size="15.5" font-weight="bold" fill="#ffffff">Output Gate (o_t)</text>
  <text x="691" y="250" text-anchor="middle" font-size="13.5" fill="#ddd6fe">o_t ⊙ tanh(C_t) → h_t</text>

  <circle cx="281" cy="106" r="18" fill="#0f294a"/><text x="281" y="112" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">×</text>
  <circle cx="468" cy="106" r="18" fill="#15803d"/><text x="468" y="112" text-anchor="middle" font-size="17" font-weight="bold" fill="#ffffff">+</text>
  <circle cx="691" cy="150" r="18" fill="#6d28d9"/><text x="691" y="156" text-anchor="middle" font-size="16" font-weight="bold" fill="#ffffff">×</text>

  <line x1="281" y1="196" x2="281" y2="126" stroke="#c41414" stroke-width="2.5"/>
  <line x1="468" y1="196" x2="468" y2="126" stroke="#0369a1" stroke-width="2.5"/>
  <line x1="691" y1="106" x2="691" y2="132" stroke="#0d7377" stroke-width="2.5"/>
  <line x1="691" y1="196" x2="691" y2="170" stroke="#6d28d9" stroke-width="2.5"/>

  <!-- h_(t-1), x_t bottom bus -->
  <line x1="60" y1="310" x2="885" y2="310" stroke="#0f294a" stroke-width="3"/>
  <polygon points="883,303 898,310 883,317" fill="#0f294a"/>
  <line x1="281" y1="310" x2="281" y2="268" stroke="#0f294a" stroke-width="2.2"/>
  <line x1="468" y1="310" x2="468" y2="268" stroke="#0f294a" stroke-width="2.2"/>
  <line x1="691" y1="310" x2="691" y2="268" stroke="#0f294a" stroke-width="2.2"/>
  <line x1="709" y1="150" x2="815" y2="150" stroke="#15803d" stroke-width="2.8"/>
  <line x1="815" y1="150" x2="815" y2="310" stroke="#15803d" stroke-width="2.8"/>
  <text x="42" y="338" font-size="14" font-weight="bold" fill="#0f294a">h_(t-1) + x_t (Word Vector)</text>
  <text x="955" y="338" text-anchor="end" font-size="14" font-weight="bold" fill="#15803d">h_t (Hidden Output)</text>
"""))

    return svgs


def render_all_new_svgs() -> dict[str, str]:
    base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "temp", "ai_nndl_new_svgs"))
    return render_svg_batch(get_ai_nndl_new_svgs(), os.path.join(base, "_html"), base, transparent_bg=True)


if __name__ == "__main__":
    paths = render_all_new_svgs()
    print(f"Rendered {len(paths)} transparent 3D SVGs -> {os.path.dirname(next(iter(paths.values())))}")
