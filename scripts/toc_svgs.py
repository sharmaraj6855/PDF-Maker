"""Cambria Vector SVG Automata, Chomsky Hierarchy, PDA, TM & Complexity Diagrams for TOC."""
from __future__ import annotations


def svg_chomsky_and_dfa() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 138' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='138' rx='8' fill='#F8FAFC'/>
  <text x='380' y='15' text-anchor='middle' font-size='10.6' font-weight='700' fill='#0F294A'>Chomsky Language Containment &amp; Sample DFA (Binary Numbers Divisible by 3)</text>
  <!-- Left: Chomsky Concentric -->
  <g transform='translate(14,22)'>
    <rect width='340' height='106' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <rect x='14' y='10' width='312' height='88' rx='10' fill='#EDE9FE' stroke='#7C3AED'/>
    <text x='170' y='23' text-anchor='middle' font-size='7.8' font-weight='700' fill='#5B21B6'>Type 0: Recursively Enumerable (Turing Machine)</text>
    <rect x='34' y='28' width='272' height='64' rx='9' fill='#DBEAFE' stroke='#1D4ED8'/>
    <text x='170' y='40' text-anchor='middle' font-size='7.6' font-weight='700' fill='#1E40AF'>Type 1: Context-Sensitive (LBA) · Decidable Subset</text>
    <rect x='56' y='45' width='228' height='42' rx='8' fill='#CCFBF1' stroke='#0D7377'/>
    <text x='170' y='57' text-anchor='middle' font-size='7.5' font-weight='700' fill='#065F46'>Type 2: Context-Free (PDA)</text>
    <rect x='84' y='62' width='172' height='21' rx='6' fill='#DCFCE7' stroke='#059669' stroke-width='1.5'/>
    <text x='170' y='76' text-anchor='middle' font-size='7.5' font-weight='700' fill='#166534'>Type 3: Regular (DFA / NFA)</text>
  </g>
  <!-- Right: Mod-3 DFA Diagram -->
  <g transform='translate(366,22)'>
    <rect width='380' height='106' rx='6' fill='#F0FDFA' stroke='#0D7377'/>
    <text x='190' y='14' text-anchor='middle' font-size='8.4' font-weight='700' fill='#065F46'>Min DFA: Binary Strings Divisible by 3 (3 States: q0, q1, q2)</text>
    <line x1='22' y1='58' x2='52' y2='58' stroke='#0F294A' stroke-width='1.6'/>
    <polygon points='52,54 58,58 52,62' fill='#0F294A'/>
    <circle cx='78' cy='58' r='19' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/>
    <circle cx='78' cy='58' r='15' fill='none' stroke='#059669' stroke-width='1.2'/>
    <text x='78' y='61' text-anchor='middle' font-size='8.2' font-weight='700' fill='#065F46'>q0</text>
    <path d='M69,40 Q78,24 87,40' fill='none' stroke='#059669' stroke-width='1.3'/><text x='78' y='28' text-anchor='middle' font-size='7.4' font-weight='700' fill='#059669'>0</text>
    <circle cx='186' cy='58' r='18' fill='#FFFFFF' stroke='#0369A1' stroke-width='1.6'/>
    <text x='186' y='61' text-anchor='middle' font-size='8.2' font-weight='700' fill='#0369A1'>q1</text>
    <circle cx='294' cy='58' r='18' fill='#FFFFFF' stroke='#7C3AED' stroke-width='1.6'/>
    <text x='294' y='61' text-anchor='middle' font-size='8.2' font-weight='700' fill='#5B21B6'>q2</text>
    <path d='M96,49 Q132,33 168,49' fill='none' stroke='#0F294A' stroke-width='1.3'/><text x='132' y='37' text-anchor='middle' font-size='7.5' font-weight='700' fill='#0F294A'>1</text>
    <path d='M168,67 Q132,83 96,67' fill='none' stroke='#DC2626' stroke-width='1.3'/><text x='132' y='83' text-anchor='middle' font-size='7.5' font-weight='700' fill='#DC2626'>1</text>
    <path d='M204,49 Q240,33 276,49' fill='none' stroke='#0369A1' stroke-width='1.3'/><text x='240' y='37' text-anchor='middle' font-size='7.5' font-weight='700' fill='#0369A1'>0</text>
    <path d='M276,67 Q240,83 204,67' fill='none' stroke='#7C3AED' stroke-width='1.3'/><text x='240' y='83' text-anchor='middle' font-size='7.5' font-weight='700' fill='#7C3AED'>0</text>
    <path d='M285,41 Q294,24 303,41' fill='none' stroke='#7C3AED' stroke-width='1.3'/><text x='294' y='28' text-anchor='middle' font-size='7.4' font-weight='700' fill='#7C3AED'>1</text>
    <text x='190' y='98' text-anchor='middle' font-size='7.3' font-weight='700' fill='#065F46'>Mod-k Binary DFA needs k states; Accept = q0 (Final State Double Circle)</text>
  </g>
</svg></div>"""


def svg_pda_and_tm() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 128' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='128' rx='8' fill='#F8FAFC'/>
  <text x='380' y='15' text-anchor='middle' font-size='10.4' font-weight='700' fill='#0F294A'>Pushdown Automaton (Finite Control + LIFO Stack) &amp; Turing Machine (Infinite Read/Write Tape)</text>
  <!-- Left: PDA -->
  <g transform='translate(14,22)'>
    <rect width='360' height='96' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='180' y='14' text-anchor='middle' font-size='8.4' font-weight='700' fill='#1E3A8A'>PDA Architecture (7-Tuple M = (Q, Sigma, Gamma, delta, q0, Z0, F))</text>
    <rect x='14' y='26' width='76' height='22' rx='3' fill='#FFFFFF' stroke='#0369A1'/><text x='52' y='40' text-anchor='middle' font-size='7.5' font-weight='700' fill='#0369A1'>a | a | b | b</text>
    <line x1='90' y1='37' x2='120' y2='37' stroke='#0F294A' stroke-width='1.5'/>
    <rect x='120' y='24' width='102' height='36' rx='5' fill='#0F294A'/><text x='171' y='40' text-anchor='middle' font-size='7.8' font-weight='700' fill='#FFF'>Finite Control</text><text x='171' y='52' text-anchor='middle' font-size='6.9' fill='#BAE6FD'>State q in Q</text>
    <line x1='222' y1='42' x2='256' y2='42' stroke='#059669' stroke-width='1.5'/>
    <rect x='256' y='22' width='86' height='54' rx='4' fill='#DCFCE7' stroke='#059669'/><text x='299' y='37' text-anchor='middle' font-size='7.6' font-weight='700' fill='#166534'>LIFO Stack</text><text x='299' y='51' text-anchor='middle' font-size='7.3' fill='#14532D'>Push a / Pop</text><text x='299' y='66' text-anchor='middle' font-size='7.2' font-weight='700' fill='#059669'>Bottom: Z0</text>
    <text x='180' y='88' text-anchor='middle' font-size='7.3' font-weight='700' fill='#1E3A8A'>NPDA strictly &gt; DPDA (Palindrome ww^R = NPDA; wcw^R = DPDA!)</text>
  </g>
  <!-- Right: TM -->
  <g transform='translate(386,22)'>
    <rect width='360' height='96' rx='6' fill='#F0FDFA' stroke='#0D7377'/>
    <text x='180' y='14' text-anchor='middle' font-size='8.4' font-weight='700' fill='#065F46'>Turing Machine (Infinite Tape + Bidirectional L/R Read/Write Head)</text>
    <rect x='26' y='26' width='44' height='20' fill='#FFF' stroke='#0D7377'/><text x='48' y='39' text-anchor='middle' font-size='7.6' fill='#334155'>B</text>
    <rect x='70' y='26' width='44' height='20' fill='#FFF' stroke='#0D7377'/><text x='92' y='39' text-anchor='middle' font-size='7.6' font-weight='700' fill='#0F294A'>a</text>
    <rect x='114' y='26' width='44' height='20' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/><text x='136' y='39' text-anchor='middle' font-size='7.6' font-weight='700' fill='#B45309'>X</text>
    <rect x='158' y='26' width='44' height='20' fill='#FFF' stroke='#0D7377'/><text x='180' y='39' text-anchor='middle' font-size='7.6' font-weight='700' fill='#0F294A'>b</text>
    <rect x='202' y='26' width='44' height='20' fill='#FFF' stroke='#0D7377'/><text x='224' y='39' text-anchor='middle' font-size='7.6' font-weight='700' fill='#0F294A'>c</text>
    <rect x='246' y='26' width='44' height='20' fill='#FFF' stroke='#0D7377'/><text x='268' y='39' text-anchor='middle' font-size='7.6' fill='#334155'>B</text>
    <rect x='290' y='26' width='44' height='20' fill='#FFF' stroke='#0D7377'/><text x='312' y='39' text-anchor='middle' font-size='7.6' fill='#334155'>...</text>
    <line x1='136' y1='46' x2='136' y2='58' stroke='#DC2626' stroke-width='1.8'/>
    <rect x='76' y='58' width='120' height='18' rx='4' fill='#0F294A'/><text x='136' y='70' text-anchor='middle' font-size='7.3' font-weight='700' fill='#FFF'>TM Control (L / R Move)</text>
    <text x='180' y='89' text-anchor='middle' font-size='7.3' font-weight='700' fill='#065F46'>DTM = Multi-Tape TM = NDTM in Power (Church-Turing Thesis!)</text>
  </g>
</svg></div>"""


def svg_complexity_classes() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 118' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='118' rx='8' fill='#F8FAFC'/>
  <text x='380' y='15' text-anchor='middle' font-size='10.4' font-weight='700' fill='#0F294A'>Computational Complexity World: P, NP, NP-Complete, NP-Hard &amp; PSPACE (Assuming P != NP)</text>
  <g transform='translate(14,22)'>
    <rect width='360' height='86' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <rect x='14' y='10' width='134' height='66' rx='8' fill='#DCFCE7' stroke='#059669' stroke-width='1.5'/>
    <text x='81' y='32' text-anchor='middle' font-size='8.6' font-weight='700' fill='#166534'>Class P</text>
    <text x='81' y='45' text-anchor='middle' font-size='7.2' fill='#14532D'>Poly-time Solvable</text>
    <text x='81' y='58' text-anchor='middle' font-size='6.9' fill='#065F46'>Sort, Shortest Path, MST</text>
    <rect x='160' y='10' width='186' height='66' rx='8' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/>
    <text x='253' y='26' text-anchor='middle' font-size='8.2' font-weight='700' fill='#92400E'>Class NP (Poly Verifiable)</text>
    <rect x='172' y='34' width='162' height='34' rx='5' fill='#FEE2E2' stroke='#DC2626'/>
    <text x='253' y='49' text-anchor='middle' font-size='7.8' font-weight='700' fill='#991B1B'>NP-Complete (NPC)</text>
    <text x='253' y='61' text-anchor='middle' font-size='6.9' fill='#7F1D1D'>SAT, 3-SAT, TSP-Dec, Clique</text>
  </g>
  <g transform='translate(386,22)'>
    <rect width='360' height='86' rx='6' fill='#F5F3FF' stroke='#7C3AED'/>
    <text x='180' y='17' text-anchor='middle' font-size='8.3' font-weight='700' fill='#5B21B6'>Strict Complexity Facts (High PYQ Yield!)</text>
    <text x='180' y='34' text-anchor='middle' font-size='7.6' font-weight='700' fill='#0F294A'>1. NP-Complete = NP &#8745; NP-Hard (Cook's Theorem: SAT is 1st NPC!)</text>
    <text x='180' y='50' text-anchor='middle' font-size='7.6' fill='#334155'>2. NP-Hard may NOT be in NP (e.g. Halting Problem is NP-Hard, not NP)</text>
    <text x='180' y='66' text-anchor='middle' font-size='7.6' font-weight='700' fill='#0369A1'>3. Known Chain: P &#8838; NP &#8838; PSPACE &#8838; EXPTIME</text>
    <text x='180' y='79' text-anchor='middle' font-size='7.1' fill='#B91C1C'>If ANY NPC problem is solved in Poly time -&gt; P = NP cleanly!</text>
  </g>
</svg></div>"""
