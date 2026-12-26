"""Cambria Vector SVG Circuit, K-Map, Flip-Flop, Counter & FSM Diagrams for Digital Logic."""
from __future__ import annotations


def svg_logic_gates_universal() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 205' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='205' rx='8' fill='#F8FAFC'/>
  <text x='380' y='18' text-anchor='middle' font-size='12' font-weight='700' fill='#0F294A'>Standard Logic Gate ANSI Symbols &amp; Universal Gate Realization Counts</text>
  <!-- AND -->
  <g transform='translate(18,30)'>
    <rect width='135' height='74' rx='6' fill='#EFF6FF' stroke='#3B82F6'/>
    <line x1='16' y1='24' x2='36' y2='24' stroke='#1E293B' stroke-width='1.8'/>
    <line x1='16' y1='42' x2='36' y2='42' stroke='#1E293B' stroke-width='1.8'/>
    <path d='M36,16 L58,16 A17,17 0 0,1 58,50 L36,50 Z' fill='#FFFFFF' stroke='#1D4ED8' stroke-width='2'/>
    <line x1='75' y1='33' x2='98' y2='33' stroke='#1E293B' stroke-width='1.8'/>
    <text x='67' y='66' text-anchor='middle' font-size='10' font-weight='700' fill='#0F294A'>AND (Y = A·B)</text>
  </g>
  <!-- OR -->
  <g transform='translate(165,30)'>
    <rect width='135' height='74' rx='6' fill='#F0FDFA' stroke='#0D9488'/>
    <line x1='16' y1='24' x2='40' y2='24' stroke='#1E293B' stroke-width='1.8'/>
    <line x1='16' y1='42' x2='40' y2='42' stroke='#1E293B' stroke-width='1.8'/>
    <path d='M36,16 Q50,33 36,50 Q62,50 77,33 Q62,16 36,16 Z' fill='#FFFFFF' stroke='#0D7377' stroke-width='2'/>
    <line x1='77' y1='33' x2='98' y2='33' stroke='#1E293B' stroke-width='1.8'/>
    <text x='67' y='66' text-anchor='middle' font-size='10' font-weight='700' fill='#0F294A'>OR (Y = A + B)</text>
  </g>
  <!-- NOT -->
  <g transform='translate(312,30)'>
    <rect width='135' height='74' rx='6' fill='#FFF7ED' stroke='#EA580C'/>
    <line x1='18' y1='33' x2='42' y2='33' stroke='#1E293B' stroke-width='1.8'/>
    <polygon points='42,18 42,48 70,33' fill='#FFFFFF' stroke='#C2410C' stroke-width='2'/>
    <circle cx='74' cy='33' r='4' fill='#FFFFFF' stroke='#C2410C' stroke-width='2'/>
    <line x1='78' y1='33' x2='104' y2='33' stroke='#1E293B' stroke-width='1.8'/>
    <text x='67' y='66' text-anchor='middle' font-size='10' font-weight='700' fill='#0F294A'>NOT / Inverter (Y = A')</text>
  </g>
  <!-- NAND -->
  <g transform='translate(459,30)'>
    <rect width='135' height='74' rx='6' fill='#FEF2F2' stroke='#DC2626'/>
    <line x1='16' y1='24' x2='36' y2='24' stroke='#1E293B' stroke-width='1.8'/>
    <line x1='16' y1='42' x2='36' y2='42' stroke='#1E293B' stroke-width='1.8'/>
    <path d='M36,16 L56,16 A17,17 0 0,1 56,50 L36,50 Z' fill='#FFFFFF' stroke='#B91C1C' stroke-width='2'/>
    <circle cx='77' cy='33' r='4' fill='#FFFFFF' stroke='#B91C1C' stroke-width='2'/>
    <line x1='81' y1='33' x2='102' y2='33' stroke='#1E293B' stroke-width='1.8'/>
    <text x='67' y='66' text-anchor='middle' font-size='10' font-weight='700' fill='#991B1B'>NAND [Universal]</text>
  </g>
  <!-- NOR -->
  <g transform='translate(606,30)'>
    <rect width='136' height='74' rx='6' fill='#FEF2F2' stroke='#DC2626'/>
    <line x1='14' y1='24' x2='36' y2='24' stroke='#1E293B' stroke-width='1.8'/>
    <line x1='14' y1='42' x2='36' y2='42' stroke='#1E293B' stroke-width='1.8'/>
    <path d='M33,16 Q46,33 33,50 Q58,50 72,33 Q58,16 33,16 Z' fill='#FFFFFF' stroke='#B91C1C' stroke-width='2'/>
    <circle cx='76' cy='33' r='4' fill='#FFFFFF' stroke='#B91C1C' stroke-width='2'/>
    <line x1='80' y1='33' x2='102' y2='33' stroke='#1E293B' stroke-width='1.8'/>
    <text x='68' y='66' text-anchor='middle' font-size='10' font-weight='700' fill='#991B1B'>NOR [Universal]</text>
  </g>
  <!-- XOR & XNOR + Universal Count Table Box -->
  <g transform='translate(18,116)'>
    <rect width='210' height='78' rx='6' fill='#F5F3FF' stroke='#7C3AED'/>
    <line x1='14' y1='24' x2='38' y2='24' stroke='#1E293B' stroke-width='1.8'/>
    <line x1='14' y1='42' x2='38' y2='42' stroke='#1E293B' stroke-width='1.8'/>
    <path d='M32,16 Q45,33 32,50' fill='none' stroke='#6D28D9' stroke-width='2'/>
    <path d='M39,16 Q52,33 39,50 Q64,50 79,33 Q64,16 39,16 Z' fill='#FFFFFF' stroke='#6D28D9' stroke-width='2'/>
    <line x1='79' y1='33' x2='104' y2='33' stroke='#1E293B' stroke-width='1.8'/>
    <text x='145' y='28' text-anchor='middle' font-size='10' font-weight='700' fill='#5B21B6'>XOR: A'B + AB'</text>
    <text x='145' y='44' text-anchor='middle' font-size='9' fill='#475569'>Odd-1s Detector</text>
    <text x='105' y='67' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>Inequality: A != B</text>
  </g>
  <g transform='translate(240,116)'>
    <rect width='210' height='78' rx='6' fill='#EFF6FF' stroke='#0284C7'/>
    <line x1='14' y1='24' x2='38' y2='24' stroke='#1E293B' stroke-width='1.8'/>
    <line x1='14' y1='42' x2='38' y2='42' stroke='#1E293B' stroke-width='1.8'/>
    <path d='M32,16 Q45,33 32,50' fill='none' stroke='#0369A1' stroke-width='2'/>
    <path d='M39,16 Q52,33 39,50 Q62,50 75,33 Q62,16 39,16 Z' fill='#FFFFFF' stroke='#0369A1' stroke-width='2'/>
    <circle cx='79' cy='33' r='4' fill='#FFFFFF' stroke='#0369A1' stroke-width='2'/>
    <line x1='83' y1='33' x2='104' y2='33' stroke='#1E293B' stroke-width='1.8'/>
    <text x='145' y='28' text-anchor='middle' font-size='10' font-weight='700' fill='#0369A1'>XNOR: AB + A'B'</text>
    <text x='145' y='44' text-anchor='middle' font-size='9' fill='#475569'>Even-1s (Equality)</text>
    <text x='105' y='67' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>Equivalence: A == B</text>
  </g>
  <g transform='translate(462,116)'>
    <rect width='280' height='78' rx='6' fill='#FFFBEB' stroke='#D97706'/>
    <text x='140' y='18' text-anchor='middle' font-size='10.5' font-weight='700' fill='#92400E'>Minimum 2-Input Gate Counts (IMP PYQ!)</text>
    <text x='140' y='37' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>NAND Only: NOT=1 | AND=2 | OR=3 | XOR=4 | XNOR=5</text>
    <text x='140' y='54' text-anchor='middle' font-size='9.5' font-weight='700' fill='#B91C1C'>NOR  Only: NOT=1 |  OR=2 | AND=3 | XNOR=4 | XOR=5</text>
    <text x='140' y='70' text-anchor='middle' font-size='8.5' fill='#475569'>Note: Dual pairs swap AND/OR &amp; XOR/XNOR!</text>
  </g>
</svg></div>"""


def svg_kmap_and_mux() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 200' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='200' rx='8' fill='#F8FAFC'/>
  <text x='190' y='18' text-anchor='middle' font-size='11.5' font-weight='700' fill='#0F294A'>4-Variable Karnaugh Map (Gray-Code Cell Indexing m0..m15)</text>
  <!-- 4-var K-Map grid -->
  <g transform='translate(28,28)'>
    <rect x='50' y='20' width='240' height='128' fill='#FFFFFF' stroke='#0F294A' stroke-width='1.5'/>
    <line x1='110' y1='20' x2='110' y2='148' stroke='#94A3B8'/><line x1='170' y1='20' x2='170' y2='148' stroke='#94A3B8'/><line x1='230' y1='20' x2='230' y2='148' stroke='#94A3B8'/>
    <line x1='50' y1='52' x2='290' y2='52' stroke='#94A3B8'/><line x1='50' y1='84' x2='290' y2='84' stroke='#94A3B8'/><line x1='50' y1='116' x2='290' y2='116' stroke='#94A3B8'/>
    <text x='24' y='15' font-size='9.5' font-weight='700' fill='#0369A1'>AB / CD</text>
    <text x='80' y='14' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>00</text>
    <text x='140' y='14' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>01</text>
    <text x='200' y='14' text-anchor='middle' font-size='9.5' font-weight='700' fill='#B91C1C'>11</text>
    <text x='260' y='14' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>10</text>
    <text x='38' y='40' text-anchor='end' font-size='9.5' font-weight='700' fill='#0F294A'>00</text>
    <text x='38' y='72' text-anchor='end' font-size='9.5' font-weight='700' fill='#0F294A'>01</text>
    <text x='38' y='104' text-anchor='end' font-size='9.5' font-weight='700' fill='#B91C1C'>11</text>
    <text x='38' y='136' text-anchor='end' font-size='9.5' font-weight='700' fill='#0F294A'>10</text>
    <!-- Highlight Quad (m5,m7,m13,m15 -> B·D) -->
    <rect x='115' y='56' width='110' height='56' rx='7' fill='#DCFCE7' fill-opacity='0.65' stroke='#15803D' stroke-width='2'/>
    <text x='80' y='40' text-anchor='middle' font-size='9.5'>m0</text><text x='140' y='40' text-anchor='middle' font-size='9.5'>m1</text><text x='200' y='40' text-anchor='middle' font-size='9.5'>m3</text><text x='260' y='40' text-anchor='middle' font-size='9.5'>m2</text>
    <text x='80' y='72' text-anchor='middle' font-size='9.5'>m4</text><text x='140' y='72' text-anchor='middle' font-size='10' font-weight='700' fill='#166534'>m5 (1)</text><text x='200' y='72' text-anchor='middle' font-size='10' font-weight='700' fill='#166534'>m7 (1)</text><text x='260' y='72' text-anchor='middle' font-size='9.5'>m6</text>
    <text x='80' y='104' text-anchor='middle' font-size='9.5'>m12</text><text x='140' y='104' text-anchor='middle' font-size='10' font-weight='700' fill='#166534'>m13 (1)</text><text x='200' y='104' text-anchor='middle' font-size='10' font-weight='700' fill='#166534'>m15 (1)</text><text x='260' y='104' text-anchor='middle' font-size='9.5'>m14</text>
    <text x='80' y='136' text-anchor='middle' font-size='9.5'>m8</text><text x='140' y='136' text-anchor='middle' font-size='9.5'>m9</text><text x='200' y='136' text-anchor='middle' font-size='9.5'>m11</text><text x='260' y='136' text-anchor='middle' font-size='9.5'>m10</text>
    <text x='170' y='164' text-anchor='middle' font-size='9.5' font-weight='700' fill='#15803D'>Quad {m5,m7,m13,m15} eliminates 2 vars -> B·D</text>
  </g>
  <!-- 4:1 MUX Diagram -->
  <line x1='380' y1='14' x2='380' y2='190' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='570' y='18' text-anchor='middle' font-size='11.5' font-weight='700' fill='#0F294A'>4:1 Multiplexer &amp; Full Adder Architecture</text>
  <g transform='translate(405,34)'>
    <polygon points='50,8 125,25 125,95 50,112' fill='#EFF6FF' stroke='#0369A1' stroke-width='2'/>
    <line x1='16' y1='25' x2='50' y2='25' stroke='#1E293B' stroke-width='1.5'/><text x='12' y='28' text-anchor='end' font-size='9'>I0</text>
    <line x1='16' y1='47' x2='50' y2='47' stroke='#1E293B' stroke-width='1.5'/><text x='12' y='50' text-anchor='end' font-size='9'>I1</text>
    <line x1='16' y1='69' x2='50' y2='69' stroke='#1E293B' stroke-width='1.5'/><text x='12' y='72' text-anchor='end' font-size='9'>I2</text>
    <line x1='16' y1='91' x2='50' y2='91' stroke='#1E293B' stroke-width='1.5'/><text x='12' y='94' text-anchor='end' font-size='9'>I3</text>
    <line x1='125' y1='60' x2='165' y2='60' stroke='#B91C1C' stroke-width='2'/><text x='170' y='63' font-size='9.5' font-weight='700' fill='#B91C1C'>Y = MUX(S1,S0)</text>
    <line x1='75' y1='106' x2='75' y2='135' stroke='#0D7377' stroke-width='1.5'/><text x='75' y='146' text-anchor='middle' font-size='9' font-weight='700' fill='#0D7377'>S1</text>
    <line x1='102' y1='100' x2='102' y2='135' stroke='#0D7377' stroke-width='1.5'/><text x='102' y='146' text-anchor='middle' font-size='9' font-weight='700' fill='#0D7377'>S0</text>
    <text x='88' y='63' text-anchor='middle' font-size='10.5' font-weight='700' fill='#0F294A'>4:1 MUX</text>
    <text x='145' y='146' font-size='8.8' fill='#475569'>(Builds any 3-var fn with S1=A, S0=B!)</text>
  </g>
</svg></div>"""


def svg_sequential_fsm_timing() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 190' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='190' rx='8' fill='#F8FAFC'/>
  <!-- Left: Mod-4 Ripple Counter Timing Diagram -->
  <text x='185' y='18' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Ripple Counter Frequency Division Timing Diagram (f / 2, f / 4)</text>
  <g transform='translate(25,28)'>
    <text x='0' y='20' font-size='9.5' font-weight='700' fill='#0F294A'>CLK</text>
    <polyline points='35,24 35,8 65,8 65,24 95,24 95,8 125,8 125,24 155,24 155,8 185,8 185,24 215,24 215,8 245,8 245,24 275,24 275,8 305,8 305,24' fill='none' stroke='#0369A1' stroke-width='2'/>
    <text x='0' y='56' font-size='9.5' font-weight='700' fill='#0D7377'>Q0</text>
    <polyline points='35,60 65,60 65,42 125,42 125,60 185,60 185,42 245,42 245,60 305,60' fill='none' stroke='#0D7377' stroke-width='2'/>
    <text x='0' y='92' font-size='9.5' font-weight='700' fill='#B91C1C'>Q1</text>
    <polyline points='35,96 125,96 125,78 245,78 245,96 305,96' fill='none' stroke='#B91C1C' stroke-width='2'/>
    <text x='175' y='122' text-anchor='middle' font-size='9.2' font-weight='700' fill='#334155'>Count States: 00 -> 01 -> 10 -> 11 -> 00 (Negative-Edge Trigger)</text>
    <text x='175' y='138' text-anchor='middle' font-size='8.8' fill='#475569'>Ring Counter (n FFs) = n states | Johnson Counter (n FFs) = 2n states</text>
  </g>
  <line x1='380' y1='14' x2='380' y2='180' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <!-- Right: Moore vs Mealy FSM Diagram -->
  <text x='570' y='18' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Moore (State Output) vs Mealy (Edge Output) FSM</text>
  <g transform='translate(402,32)'>
    <rect x='0' y='0' width='162' height='138' rx='6' fill='#EFF6FF' stroke='#3B82F6'/>
    <text x='81' y='16' text-anchor='middle' font-size='9.5' font-weight='700' fill='#1D4ED8'>Moore Machine</text>
    <circle cx='46' cy='62' r='22' fill='#FFFFFF' stroke='#1D4ED8' stroke-width='2'/>
    <text x='46' y='59' text-anchor='middle' font-size='9' font-weight='700'>S0/0</text>
    <text x='46' y='71' text-anchor='middle' font-size='8' fill='#475569'>out=0</text>
    <circle cx='120' cy='62' r='22' fill='#DCFCE7' stroke='#15803D' stroke-width='2'/>
    <text x='120' y='59' text-anchor='middle' font-size='9' font-weight='700'>S1/1</text>
    <text x='120' y='71' text-anchor='middle' font-size='8' fill='#15803D'>out=1</text>
    <line x1='68' y1='62' x2='96' y2='62' stroke='#0F294A' stroke-width='1.6'/>
    <text x='82' y='54' text-anchor='middle' font-size='8.5' font-weight='700'>in=1</text>
    <text x='81' y='108' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0F294A'>Output depends ONLY on</text>
    <text x='81' y='122' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0F294A'>present state (+1 extra state!)</text>
  </g>
  <g transform='translate(576,32)'>
    <rect x='0' y='0' width='166' height='138' rx='6' fill='#FFF7ED' stroke='#EA580C'/>
    <text x='83' y='16' text-anchor='middle' font-size='9.5' font-weight='700' fill='#C2410C'>Mealy Machine</text>
    <circle cx='44' cy='62' r='20' fill='#FFFFFF' stroke='#C2410C' stroke-width='2'/>
    <text x='44' y='65' text-anchor='middle' font-size='9.5' font-weight='700'>S0</text>
    <circle cx='124' cy='62' r='20' fill='#FFFFFF' stroke='#C2410C' stroke-width='2'/>
    <text x='124' y='65' text-anchor='middle' font-size='9.5' font-weight='700'>S1</text>
    <line x1='64' y1='62' x2='102' y2='62' stroke='#0F294A' stroke-width='1.6'/>
    <text x='83' y='52' text-anchor='middle' font-size='8.5' font-weight='700' fill='#B91C1C'>1 / z=1</text>
    <text x='83' y='108' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0F294A'>Output depends on state</text>
    <text x='83' y='122' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0F294A'>AND input (faster, fewer states)</text>
  </g>
</svg></div>"""
