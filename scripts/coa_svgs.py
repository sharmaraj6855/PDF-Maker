"""Cambria Vector SVG Architecture, Bus, Cache, TLB, DMA, Pipeline & Flynn Diagrams for COA."""
from __future__ import annotations


def svg_von_neumann_vs_harvard() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 195' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='195' rx='8' fill='#F8FAFC'/>
  <text x='380' y='18' text-anchor='middle' font-size='11.5' font-weight='700' fill='#0F294A'>Von Neumann (Shared Bus) vs Harvard Architecture (Separate Instruction &amp; Data Buses)</text>
  <!-- Left: Von Neumann -->
  <g transform='translate(14,28)'>
    <rect width='358' height='156' rx='7' fill='#EFF6FF' stroke='#2563EB' stroke-width='1.4'/>
    <text x='179' y='17' text-anchor='middle' font-size='10.2' font-weight='700' fill='#1E3A8A'>Von Neumann Architecture (Stored Program)</text>
    <rect x='16' y='30' width='112' height='92' rx='6' fill='#0F294A'/>
    <text x='72' y='48' text-anchor='middle' font-size='10' font-weight='700' fill='#FFF'>CPU</text>
    <rect x='26' y='56' width='92' height='24' rx='4' fill='#0369A1'/>
    <text x='72' y='72' text-anchor='middle' font-size='9' font-weight='700' fill='#FFF'>Control Unit (CU)</text>
    <rect x='26' y='86' width='92' height='24' rx='4' fill='#0D7377'/>
    <text x='72' y='102' text-anchor='middle' font-size='9' font-weight='700' fill='#FFF'>ALU + Registers</text>
    <!-- Single Shared Bus -->
    <line x1='128' y1='64' x2='208' y2='64' stroke='#DC2626' stroke-width='3'/>
    <polygon points='208,60 216,64 208,68' fill='#DC2626'/>
    <polygon points='136,60 128,64 136,68' fill='#DC2626'/>
    <text x='172' y='54' text-anchor='middle' font-size='8.3' font-weight='700' fill='#B91C1C'>Single Shared Bus</text>
    <text x='172' y='79' text-anchor='middle' font-size='7.8' fill='#7F1D1D'>(Bottleneck!)</text>
    <!-- Unified Memory -->
    <rect x='216' y='30' width='126' height='92' rx='6' fill='#FFFFFF' stroke='#1D4ED8' stroke-width='1.6'/>
    <text x='279' y='50' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>Unified Memory</text>
    <rect x='228' y='58' width='102' height='24' rx='4' fill='#DBEAFE'/>
    <text x='279' y='74' text-anchor='middle' font-size='8.5' font-weight='700' fill='#1E40AF'>Instructions (Code)</text>
    <rect x='228' y='88' width='102' height='24' rx='4' fill='#DCFCE7'/>
    <text x='279' y='104' text-anchor='middle' font-size='8.5' font-weight='700' fill='#166534'>Data &amp; Stack</text>
    <text x='179' y='143' text-anchor='middle' font-size='8.5' font-weight='700' fill='#1E3A8A'>PC / General Purpose CPUs · Cannot fetch code + data together</text>
  </g>
  <!-- Right: Harvard -->
  <g transform='translate(388,28)'>
    <rect width='358' height='156' rx='7' fill='#F0FDFA' stroke='#059669' stroke-width='1.4'/>
    <text x='179' y='17' text-anchor='middle' font-size='10.2' font-weight='700' fill='#065F46'>Harvard Architecture (Split Instruction &amp; Data)</text>
    <rect x='18' y='30' width='102' height='42' rx='5' fill='#FFFFFF' stroke='#0369A1' stroke-width='1.5'/>
    <text x='69' y='49' text-anchor='middle' font-size='9' font-weight='700' fill='#0369A1'>Instruction Mem</text>
    <text x='69' y='63' text-anchor='middle' font-size='7.8' fill='#475569'>(ROM / Code)</text>
    <rect x='238' y='30' width='102' height='42' rx='5' fill='#FFFFFF' stroke='#059669' stroke-width='1.5'/>
    <text x='289' y='49' text-anchor='middle' font-size='9' font-weight='700' fill='#059669'>Data Memory</text>
    <text x='289' y='63' text-anchor='middle' font-size='7.8' fill='#475569'>(RAM / Operands)</text>
    <!-- Two Separate Buses -->
    <line x1='120' y1='51' x2='142' y2='51' stroke='#0369A1' stroke-width='2.4'/>
    <line x1='142' y1='51' x2='142' y2='86' stroke='#0369A1' stroke-width='2.4'/>
    <line x1='238' y1='51' x2='216' y2='51' stroke='#059669' stroke-width='2.4'/>
    <line x1='216' y1='51' x2='216' y2='86' stroke='#059669' stroke-width='2.4'/>
    <rect x='122' y='84' width='114' height='38' rx='6' fill='#0F294A'/>
    <text x='179' y='101' text-anchor='middle' font-size='9.5' font-weight='700' fill='#FFF'>CU + ALU</text>
    <text x='179' y='114' text-anchor='middle' font-size='7.8' fill='#BAE6FD'>Parallel Buses!</text>
    <text x='179' y='143' text-anchor='middle' font-size='8.5' font-weight='700' fill='#065F46'>DSPs, AVR/PIC MCUs &amp; L1 Split I/D-Cache · Zero Bus Contention</text>
  </g>
</svg></div>"""


def svg_mano_common_bus_registers() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 175' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='175' rx='8' fill='#F8FAFC'/>
  <text x='380' y='17' text-anchor='middle' font-size='11.5' font-weight='700' fill='#0F294A'>Basic Computer 16-Bit Common Bus System (3-Bit MUX Select S2 S1 S0) &amp; CPU Registers</text>
  <!-- Common Bus Bar -->
  <rect x='22' y='125' width='716' height='22' rx='5' fill='#0F294A'/>
  <text x='380' y='140' text-anchor='middle' font-size='9.5' font-weight='700' fill='#FDE68A'>16-BIT COMMON SYSTEM BUS (Mux Select S2 S1 S0 = 001..111 Selects One Source Register at a Time)</text>
  <!-- 7 Bus Sources -->
  <g transform='translate(24,30)'>
    <rect width='88' height='74' rx='5' fill='#EFF6FF' stroke='#1D4ED8' stroke-width='1.4'/>
    <text x='44' y='17' text-anchor='middle' font-size='9' font-weight='700' fill='#1E3A8A'>Memory</text>
    <text x='44' y='32' text-anchor='middle' font-size='8.2' font-weight='700' fill='#0F294A'>4096 x 16</text>
    <text x='44' y='47' text-anchor='middle' font-size='7.8' fill='#334155'>Addr: AR</text>
    <text x='44' y='64' text-anchor='middle' font-size='8' font-weight='700' fill='#DC2626'>S2S1S0 = 111</text>
    <line x1='44' y1='74' x2='44' y2='95' stroke='#1D4ED8' stroke-width='2'/>
  </g>
  <g transform='translate(122,30)'>
    <rect width='82' height='74' rx='5' fill='#F0FDFA' stroke='#0D7377' stroke-width='1.4'/>
    <text x='41' y='17' text-anchor='middle' font-size='9' font-weight='700' fill='#065F46'>AR (12-bit)</text>
    <text x='41' y='32' text-anchor='middle' font-size='7.7' fill='#334155'>Address Reg</text>
    <text x='41' y='47' text-anchor='middle' font-size='7.7' fill='#334155'>Holds Mem Addr</text>
    <text x='41' y='64' text-anchor='middle' font-size='8' font-weight='700' fill='#DC2626'>Sel = 001</text>
    <line x1='41' y1='74' x2='41' y2='95' stroke='#0D7377' stroke-width='2'/>
  </g>
  <g transform='translate(214,30)'>
    <rect width='82' height='74' rx='5' fill='#F0FDFA' stroke='#0D7377' stroke-width='1.4'/>
    <text x='41' y='17' text-anchor='middle' font-size='9' font-weight='700' fill='#065F46'>PC (12-bit)</text>
    <text x='41' y='32' text-anchor='middle' font-size='7.7' fill='#334155'>Program Counter</text>
    <text x='41' y='47' text-anchor='middle' font-size='7.7' fill='#334155'>Next Instr Addr</text>
    <text x='41' y='64' text-anchor='middle' font-size='8' font-weight='700' fill='#DC2626'>Sel = 010</text>
    <line x1='41' y1='74' x2='41' y2='95' stroke='#0D7377' stroke-width='2'/>
  </g>
  <g transform='translate(306,30)'>
    <rect width='82' height='74' rx='5' fill='#FEF3C7' stroke='#D97706' stroke-width='1.4'/>
    <text x='41' y='17' text-anchor='middle' font-size='9' font-weight='700' fill='#92400E'>DR (16-bit)</text>
    <text x='41' y='32' text-anchor='middle' font-size='7.7' fill='#334155'>Data Register</text>
    <text x='41' y='47' text-anchor='middle' font-size='7.7' fill='#334155'>Mem Operand</text>
    <text x='41' y='64' text-anchor='middle' font-size='8' font-weight='700' fill='#DC2626'>Sel = 011</text>
    <line x1='41' y1='74' x2='41' y2='95' stroke='#D97706' stroke-width='2'/>
  </g>
  <g transform='translate(398,30)'>
    <rect width='96' height='74' rx='5' fill='#DCFCE7' stroke='#15803D' stroke-width='1.4'/>
    <text x='48' y='17' text-anchor='middle' font-size='9' font-weight='700' fill='#166534'>AC (16-bit)</text>
    <text x='48' y='32' text-anchor='middle' font-size='7.7' fill='#334155'>Accumulator</text>
    <text x='48' y='47' text-anchor='middle' font-size='7.7' fill='#334155'>ALU Result + E</text>
    <text x='48' y='64' text-anchor='middle' font-size='8' font-weight='700' fill='#DC2626'>Sel = 100</text>
    <line x1='48' y1='74' x2='48' y2='95' stroke='#15803D' stroke-width='2'/>
  </g>
  <g transform='translate(504,30)'>
    <rect width='104' height='74' rx='5' fill='#F5F3FF' stroke='#7C3AED' stroke-width='1.4'/>
    <text x='52' y='17' text-anchor='middle' font-size='9' font-weight='700' fill='#5B21B6'>IR (16-bit)</text>
    <text x='52' y='32' text-anchor='middle' font-size='7.7' fill='#334155'>Instr Register</text>
    <text x='52' y='47' text-anchor='middle' font-size='7.7' fill='#334155'>Current Opcode</text>
    <text x='52' y='64' text-anchor='middle' font-size='8' font-weight='700' fill='#DC2626'>Sel = 101</text>
    <line x1='52' y1='74' x2='52' y2='95' stroke='#7C3AED' stroke-width='2'/>
  </g>
  <g transform='translate(618,30)'>
    <rect width='118' height='74' rx='5' fill='#FFF1F2' stroke='#E11D48' stroke-width='1.4'/>
    <text x='59' y='17' text-anchor='middle' font-size='9' font-weight='700' fill='#9F1239'>TR (16b) &amp; I/O</text>
    <text x='59' y='32' text-anchor='middle' font-size='7.7' fill='#334155'>Temp Reg (Sel=110)</text>
    <text x='59' y='47' text-anchor='middle' font-size='7.7' fill='#334155'>INPR (8b) -> AC(0-7)</text>
    <text x='59' y='64' text-anchor='middle' font-size='8' font-weight='700' fill='#9F1239'>AC(0-7) -> OUTR</text>
    <line x1='59' y1='74' x2='59' y2='95' stroke='#E11D48' stroke-width='2'/>
  </g>
  <text x='380' y='164' text-anchor='middle' font-size='8.3' font-weight='700' fill='#0F294A'>Key Control Rule: LD (Load) copies from Bus into Register; INR increments; CLR resets to 0. 4-to-16 Decoder + Timing T0..T15</text>
</svg></div>"""


def svg_booth_and_ieee754() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 165' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='165' rx='8' fill='#F8FAFC'/>
  <!-- Top: IEEE 754 Single & Double Precision -->
  <text x='380' y='16' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>IEEE 754 Floating-Point Formats &amp; Booth's Signed Multiplication Decision Rule</text>
  <g transform='translate(18,26)'>
    <text x='0' y='13' font-size='8.8' font-weight='700' fill='#1E3A8A'>Single Precision (32-bit):</text>
    <rect x='145' y='0' width='48' height='22' rx='3' fill='#DC2626'/>
    <text x='169' y='14' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>S (1b)</text>
    <rect x='195' y='0' width='165' height='22' rx='3' fill='#0369A1'/>
    <text x='277' y='14' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Biased Exp E (8b · Bias=127)</text>
    <rect x='362' y='0' width='360' height='22' rx='3' fill='#059669'/>
    <text x='542' y='14' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Normalized Mantissa Fraction M (23b · Implicit 1.M)</text>
  </g>
  <g transform='translate(18,54)'>
    <text x='0' y='13' font-size='8.8' font-weight='700' fill='#0F766E'>Double Precision (64-bit):</text>
    <rect x='145' y='0' width='48' height='22' rx='3' fill='#DC2626'/>
    <text x='169' y='14' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>S (1b)</text>
    <rect x='195' y='0' width='195' height='22' rx='3' fill='#0369A1'/>
    <text x='292' y='14' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Biased Exp E (11b · Bias=1023)</text>
    <rect x='392' y='0' width='330' height='22' rx='3' fill='#059669'/>
    <text x='557' y='14' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Mantissa Fraction M (52b)</text>
  </g>
  <!-- Bottom: Booth's Decision Flow -->
  <g transform='translate(18,86)'>
    <rect width='724' height='68' rx='6' fill='#EFF6FF' stroke='#3B82F6'/>
    <text x='362' y='15' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>Booth's Algorithm Cycle (Init: A=0, Q=Multiplier, Q[-1]=0, M=Multiplicand, Count=n)</text>
    <rect x='14' y='24' width='162' height='36' rx='5' fill='#FFFFFF' stroke='#1D4ED8'/>
    <text x='95' y='39' text-anchor='middle' font-size='8.5' font-weight='700' fill='#1E3A8A'>Inspect (Q[0], Q[-1])</text>
    <text x='95' y='52' text-anchor='middle' font-size='8' fill='#334155'>00 or 11: Shift Only</text>
    <rect x='192' y='24' width='162' height='36' rx='5' fill='#FEE2E2' stroke='#DC2626'/>
    <text x='273' y='39' text-anchor='middle' font-size='8.5' font-weight='700' fill='#991B1B'>Pair = 10</text>
    <text x='273' y='52' text-anchor='middle' font-size='8.2' font-weight='700' fill='#7F1D1D'>A &lt;- A - M (Add 2's M)</text>
    <rect x='370' y='24' width='162' height='36' rx='5' fill='#DCFCE7' stroke='#059669'/>
    <text x='451' y='39' text-anchor='middle' font-size='8.5' font-weight='700' fill='#166534'>Pair = 01</text>
    <text x='451' y='52' text-anchor='middle' font-size='8.2' font-weight='700' fill='#14532D'>A &lt;- A + M</text>
    <rect x='548' y='24' width='162' height='36' rx='5' fill='#FEF3C7' stroke='#D97706'/>
    <text x='629' y='39' text-anchor='middle' font-size='8.5' font-weight='700' fill='#92400E'>ASR (A, Q, Q[-1])</text>
    <text x='629' y='52' text-anchor='middle' font-size='8' fill='#78350F'>Count-- · Sign Extend A</text>
  </g>
</svg></div>"""


def svg_memory_hierarchy_and_cache() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 205' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='205' rx='8' fill='#F8FAFC'/>
  <text x='380' y='17' text-anchor='middle' font-size='11.2' font-weight='700' fill='#0F294A'>Memory Hierarchy Pyramid &amp; Cache Address Bit Splitting (Direct vs Set-Associative)</text>
  <!-- Left: Memory Pyramid -->
  <g transform='translate(14,26)'>
    <rect width='280' height='168' rx='7' fill='#FFFFFF' stroke='#CBD5E1'/>
    <text x='140' y='16' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>Memory Hierarchy (Top = Fastest)</text>
    <polygon points='140,26 184,52 96,52' fill='#DC2626'/>
    <text x='140' y='46' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>Registers</text>
    <polygon points='94,55 186,55 208,80 72,80' fill='#D97706'/>
    <text x='140' y='71.5' text-anchor='middle' font-size='7.8' font-weight='700' fill='#FFF'>L1 / L2 / L3 Cache (SRAM)</text>
    <polygon points='70,83 210,83 230,109 50,109' fill='#0369A1'/>
    <text x='140' y='100' text-anchor='middle' font-size='8.2' font-weight='700' fill='#FFF'>Main Memory (DRAM RAM)</text>
    <polygon points='48,112 232,112 250,138 30,138' fill='#0D7377'/>
    <text x='140' y='129' text-anchor='middle' font-size='8.2' font-weight='700' fill='#FFF'>SSD / Magnetic Disk (VM)</text>
    <polygon points='28,141 252,141 268,163 12,163' fill='#475569'/>
    <text x='140' y='156' text-anchor='middle' font-size='8.1' font-weight='700' fill='#FFF'>Magnetic Tape / Optical</text>
  </g>
  <!-- Right: Cache Address Formats -->
  <g transform='translate(306,26)'>
    <rect width='440' height='168' rx='7' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='220' y='16' text-anchor='middle' font-size='9.8' font-weight='700' fill='#1E3A8A'>Physical Address Splitting Across All 3 Cache Mappings (Total = N bits)</text>
    <!-- Direct Mapping -->
    <text x='14' y='37' font-size='8.5' font-weight='700' fill='#0F294A'>1. Direct Mapping (1 Comparator):</text>
    <rect x='14' y='42' width='165' height='23' rx='3' fill='#7C3AED'/>
    <text x='96' y='57' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Tag = N - (L + W)</text>
    <rect x='181' y='42' width='135' height='23' rx='3' fill='#0369A1'/>
    <text x='248' y='57' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Line Index L = log2(Lines)</text>
    <rect x='318' y='42' width='108' height='23' rx='3' fill='#059669'/>
    <text x='372' y='57' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Block Offset W</text>
    <!-- Fully Associative -->
    <text x='14' y='83' font-size='8.5' font-weight='700' fill='#0F294A'>2. Fully Associative (Lines Comparators, Zero Conflict Miss):</text>
    <rect x='14' y='88' width='302' height='23' rx='3' fill='#DC2626'/>
    <text x='165' y='103' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Tag Bits = N - W (Block No.)</text>
    <rect x='318' y='88' width='108' height='23' rx='3' fill='#059669'/>
    <text x='372' y='103' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Block Offset W</text>
    <!-- k-Way Set Associative -->
    <text x='14' y='129' font-size='8.5' font-weight='700' fill='#0F294A'>3. k-Way Set Associative (k Comparators · Sets S = Lines / k):</text>
    <rect x='14' y='134' width='180' height='23' rx='3' fill='#7C3AED'/>
    <text x='104' y='149' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Tag = N - (s + W)</text>
    <rect x='196' y='134' width='120' height='23' rx='3' fill='#D97706'/>
    <text x='256' y='149' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Set Index s = log2(S)</text>
    <rect x='318' y='134' width='108' height='23' rx='3' fill='#059669'/>
    <text x='372' y='149' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>Block Offset W</text>
  </g>
</svg></div>"""


def svg_virtual_memory_tlb() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 155' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='155' rx='8' fill='#F8FAFC'/>
  <text x='380' y='16' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Virtual-to-Physical Address Translation with TLB (Hardware Associative Cache of Page Table)</text>
  <!-- CPU Virtual Address -->
  <rect x='16' y='48' width='150' height='44' rx='5' fill='#0F294A'/>
  <text x='91' y='65' text-anchor='middle' font-size='9' font-weight='700' fill='#FDE68A'>CPU Virtual Address</text>
  <text x='91' y='81' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>[ Page No. p | Offset d ]</text>
  <!-- Arrows -->
  <line x1='166' y1='58' x2='218' y2='45' stroke='#059669' stroke-width='2.2'/>
  <line x1='166' y1='78' x2='218' y2='104' stroke='#D97706' stroke-width='2.2'/>
  <line x1='91' y1='92' x2='91' y2='132' stroke='#0369A1' stroke-width='1.8'/>
  <line x1='91' y1='132' x2='595' y2='132' stroke='#0369A1' stroke-width='1.8'/>
  <line x1='595' y1='132' x2='595' y2='96' stroke='#0369A1' stroke-width='1.8'/>
  <text x='345' y='145' text-anchor='middle' font-size='8.3' font-weight='700' fill='#0369A1'>Page Offset d Copies Unchanged Directly to Physical Address!</text>
  <!-- TLB -->
  <rect x='218' y='26' width='155' height='44' rx='5' fill='#DCFCE7' stroke='#059669' stroke-width='1.5'/>
  <text x='295' y='44' text-anchor='middle' font-size='9.2' font-weight='700' fill='#166534'>TLB Lookup (Hit h)</text>
  <text x='295' y='58' text-anchor='middle' font-size='8' fill='#14532D'>Fast CAM · t_TLB</text>
  <!-- Page Table -->
  <rect x='218' y='80' width='155' height='42' rx='5' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/>
  <text x='295' y='98' text-anchor='middle' font-size='9.2' font-weight='700' fill='#92400E'>Page Table (TLB Miss)</text>
  <text x='295' y='112' text-anchor='middle' font-size='8' fill='#78350F'>In RAM (+t_m)</text>
  <!-- Frame f merge -->
  <line x1='373' y1='48' x2='435' y2='66' stroke='#059669' stroke-width='2.2'/>
  <line x1='373' y1='101' x2='435' y2='76' stroke='#D97706' stroke-width='2.2'/>
  <rect x='435' y='50' width='78' height='40' rx='5' fill='#EFF6FF' stroke='#1D4ED8' stroke-width='1.5'/>
  <text x='474' y='67' text-anchor='middle' font-size='8.8' font-weight='700' fill='#1E3A8A'>Frame f</text>
  <text x='474' y='80' text-anchor='middle' font-size='7.8' fill='#334155'>Valid Bit?</text>
  <line x1='513' y1='70' x2='552' y2='70' stroke='#0F294A' stroke-width='2.2'/>
  <rect x='552' y='48' width='192' height='48' rx='5' fill='#0D7377'/>
  <text x='648' y='67' text-anchor='middle' font-size='9.2' font-weight='700' fill='#FFF'>Physical Address [ Frame f | d ]</text>
  <text x='648' y='83' text-anchor='middle' font-size='7.8' fill='#CCFBF1'>EAT = h(t_TLB+t_m) + (1-h)(t_TLB+2t_m)</text>
</svg></div>"""


def svg_dma_and_daisy_chain() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 155' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='155' rx='8' fill='#F8FAFC'/>
  <text x='380' y='16' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>DMA Handshake (HOLD / HLDA) &amp; Daisy-Chaining Hardware Interrupt Priority</text>
  <!-- Left: DMA -->
  <g transform='translate(14,25)'>
    <rect width='358' height='120' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='179' y='15' text-anchor='middle' font-size='9.5' font-weight='700' fill='#1E3A8A'>DMA Controller High-Speed Transfer</text>
    <rect x='14' y='28' width='86' height='40' rx='5' fill='#0F294A'/>
    <text x='57' y='46' text-anchor='middle' font-size='9' font-weight='700' fill='#FFF'>CPU</text>
    <text x='57' y='59' text-anchor='middle' font-size='7.5' fill='#BAE6FD'>Tristates Bus</text>
    <line x1='100' y1='40' x2='142' y2='40' stroke='#DC2626' stroke-width='2'/>
    <text x='121' y='35' text-anchor='middle' font-size='7.3' font-weight='700' fill='#DC2626'>HOLD</text>
    <line x1='142' y1='56' x2='100' y2='56' stroke='#059669' stroke-width='2'/>
    <text x='121' y='67' text-anchor='middle' font-size='7.3' font-weight='700' fill='#059669'>HLDA</text>
    <rect x='142' y='26' width='104' height='46' rx='5' fill='#FFFFFF' stroke='#0369A1' stroke-width='1.5'/>
    <text x='194' y='43' text-anchor='middle' font-size='8.8' font-weight='700' fill='#0369A1'>DMA Controller</text>
    <text x='194' y='55' text-anchor='middle' font-size='7.3' fill='#334155'>AR + WC + CR</text>
    <text x='194' y='66' text-anchor='middle' font-size='7.3' font-weight='700' fill='#B45309'>Burst / Cycle Steal</text>
    <line x1='246' y1='48' x2='276' y2='48' stroke='#0D7377' stroke-width='2.4'/>
    <rect x='276' y='28' width='68' height='40' rx='5' fill='#0D7377'/>
    <text x='310' y='46' text-anchor='middle' font-size='8.8' font-weight='700' fill='#FFF'>RAM</text>
    <text x='310' y='59' text-anchor='middle' font-size='7.5' fill='#CCFBF1'>&lt;-&gt; I/O</text>
    <text x='179' y='92' text-anchor='middle' font-size='8.2' font-weight='700' fill='#0F294A'>3 Registers: Address Reg (AR), Word Count (WC), Control (CR)</text>
    <text x='179' y='107' text-anchor='middle' font-size='8' fill='#334155'>CPU interrupted ONLY once at start &amp; once at DMA completion!</text>
  </g>
  <!-- Right: Daisy Chaining -->
  <g transform='translate(388,25)'>
    <rect width='358' height='120' rx='6' fill='#F0FDFA' stroke='#0D7377'/>
    <text x='179' y='15' text-anchor='middle' font-size='9.5' font-weight='700' fill='#065F46'>Daisy-Chaining Serial Interrupt Priority (PI -&gt; PO)</text>
    <rect x='14' y='32' width='66' height='44' rx='5' fill='#0F294A'/>
    <text x='47' y='51' text-anchor='middle' font-size='8.8' font-weight='700' fill='#FFF'>CPU</text>
    <text x='47' y='64' text-anchor='middle' font-size='7.4' fill='#FDE68A'>INTACK=1</text>
    <line x1='80' y1='46' x2='106' y2='46' stroke='#059669' stroke-width='2.2'/>
    <rect x='106' y='32' width='64' height='44' rx='5' fill='#FFFFFF' stroke='#059669' stroke-width='1.5'/>
    <text x='138' y='49' text-anchor='middle' font-size='8.5' font-weight='700' fill='#065F46'>Device 1</text>
    <text x='138' y='63' text-anchor='middle' font-size='7.4' font-weight='700' fill='#DC2626'>Highest Prio</text>
    <line x1='170' y1='46' x2='196' y2='46' stroke='#059669' stroke-width='2.2'/>
    <rect x='196' y='32' width='64' height='44' rx='5' fill='#FFFFFF' stroke='#0369A1' stroke-width='1.5'/>
    <text x='228' y='49' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0369A1'>Device 2</text>
    <text x='228' y='63' text-anchor='middle' font-size='7.4' fill='#334155'>Mid Prio</text>
    <line x1='260' y1='46' x2='284' y2='46' stroke='#059669' stroke-width='2.2'/>
    <rect x='284' y='32' width='62' height='44' rx='5' fill='#FFFFFF' stroke='#64748B' stroke-width='1.5'/>
    <text x='315' y='49' text-anchor='middle' font-size='8.5' font-weight='700' fill='#475569'>Device 3</text>
    <text x='315' y='63' text-anchor='middle' font-size='7.4' fill='#334155'>Lowest</text>
    <text x='179' y='94' text-anchor='middle' font-size='8.2' font-weight='700' fill='#0F294A'>Rule: If Dev i has pending INT, PO=0 (blocks Dev i+1), puts VAD on Bus!</text>
    <text x='179' y='108' text-anchor='middle' font-size='8' fill='#334155'>Else PI=1 passes to PO=1 toward next device (Risk: Lower-priority Starvation)</text>
  </g>
</svg></div>"""


def svg_pipeline_and_flynn() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 185' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='185' rx='8' fill='#F8FAFC'/>
  <text x='380' y='17' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>5-Stage Instruction Pipeline (Time-Space Diagram) &amp; Flynn's Parallel Taxonomy</text>
  <!-- Left: 5-Stage Pipeline -->
  <g transform='translate(14,26)'>
    <rect width='436' height='148' rx='6' fill='#FFFFFF' stroke='#CBD5E1'/>
    <text x='218' y='15' text-anchor='middle' font-size='9.3' font-weight='700' fill='#0F294A'>5-Stage RISC Pipeline · Ideal T = (k + n - 1) x t_p</text>
    <!-- Header Clocks -->
    <text x='38' y='34' font-size='8' font-weight='700' fill='#475569'>Instr</text>
    <text x='100' y='34' text-anchor='middle' font-size='8' font-weight='700' fill='#475569'>C1</text>
    <text x='150' y='34' text-anchor='middle' font-size='8' font-weight='700' fill='#475569'>C2</text>
    <text x='200' y='34' text-anchor='middle' font-size='8' font-weight='700' fill='#475569'>C3</text>
    <text x='250' y='34' text-anchor='middle' font-size='8' font-weight='700' fill='#475569'>C4</text>
    <text x='300' y='34' text-anchor='middle' font-size='8' font-weight='700' fill='#475569'>C5</text>
    <text x='350' y='34' text-anchor='middle' font-size='8' font-weight='700' fill='#475569'>C6</text>
    <text x='400' y='34' text-anchor='middle' font-size='8' font-weight='700' fill='#475569'>C7</text>
    <!-- I1 -->
    <text x='38' y='55' font-size='8.5' font-weight='700' fill='#0F294A'>I1:</text>
    <rect x='78' y='40' width='44' height='21' rx='3' fill='#0F294A'/><text x='100' y='54' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>IF</text>
    <rect x='128' y='40' width='44' height='21' rx='3' fill='#0369A1'/><text x='150' y='54' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>ID</text>
    <rect x='178' y='40' width='44' height='21' rx='3' fill='#0D7377'/><text x='200' y='54' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>EX</text>
    <rect x='228' y='40' width='44' height='21' rx='3' fill='#7C3AED'/><text x='250' y='54' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>MEM</text>
    <rect x='278' y='40' width='44' height='21' rx='3' fill='#059669'/><text x='300' y='54' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>WB</text>
    <!-- I2 -->
    <text x='38' y='83' font-size='8.5' font-weight='700' fill='#0F294A'>I2:</text>
    <rect x='128' y='68' width='44' height='21' rx='3' fill='#0F294A'/><text x='150' y='82' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>IF</text>
    <rect x='178' y='68' width='44' height='21' rx='3' fill='#0369A1'/><text x='200' y='82' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>ID</text>
    <rect x='228' y='68' width='44' height='21' rx='3' fill='#0D7377'/><text x='250' y='82' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>EX</text>
    <rect x='278' y='68' width='44' height='21' rx='3' fill='#7C3AED'/><text x='300' y='82' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>MEM</text>
    <rect x='328' y='68' width='44' height='21' rx='3' fill='#059669'/><text x='350' y='82' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>WB</text>
    <!-- I3 -->
    <text x='38' y='111' font-size='8.5' font-weight='700' fill='#0F294A'>I3:</text>
    <rect x='178' y='96' width='44' height='21' rx='3' fill='#0F294A'/><text x='200' y='110' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>IF</text>
    <rect x='228' y='96' width='44' height='21' rx='3' fill='#0369A1'/><text x='250' y='110' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>ID</text>
    <rect x='278' y='96' width='44' height='21' rx='3' fill='#0D7377'/><text x='300' y='110' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>EX</text>
    <rect x='328' y='96' width='44' height='21' rx='3' fill='#7C3AED'/><text x='350' y='110' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>MEM</text>
    <rect x='378' y='96' width='44' height='21' rx='3' fill='#059669'/><text x='400' y='110' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>WB</text>
    <text x='218' y='136' text-anchor='middle' font-size='8.2' font-weight='700' fill='#B91C1C'>Hazards: Structural (Resource), Data (RAW/WAR/WAW -> Forwarding), Control (Branch)</text>
  </g>
  <!-- Right: Flynn 2x2 -->
  <g transform='translate(462,26)'>
    <rect width='284' height='148' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='142' y='16' text-anchor='middle' font-size='9.3' font-weight='700' fill='#1E3A8A'>Flynn's Classification Matrix</text>
    <rect x='12' y='26' width='124' height='52' rx='5' fill='#FFFFFF' stroke='#0369A1'/>
    <text x='74' y='43' text-anchor='middle' font-size='9.2' font-weight='700' fill='#0F294A'>SISD</text>
    <text x='74' y='56' text-anchor='middle' font-size='7.8' fill='#334155'>Single Instr, Single Data</text>
    <text x='74' y='69' text-anchor='middle' font-size='7.6' font-weight='700' fill='#0369A1'>Uniprocessor (8085)</text>
    <rect x='148' y='26' width='124' height='52' rx='5' fill='#DCFCE7' stroke='#059669'/>
    <text x='210' y='43' text-anchor='middle' font-size='9.2' font-weight='700' fill='#166534'>SIMD</text>
    <text x='210' y='56' text-anchor='middle' font-size='7.8' fill='#334155'>Single Instr, Multi Data</text>
    <text x='210' y='69' text-anchor='middle' font-size='7.6' font-weight='700' fill='#059669'>GPUs, Vector / AVX</text>
    <rect x='12' y='86' width='124' height='52' rx='5' fill='#FEF3C7' stroke='#D97706'/>
    <text x='74' y='103' text-anchor='middle' font-size='9.2' font-weight='700' fill='#92400E'>MISD</text>
    <text x='74' y='116' text-anchor='middle' font-size='7.8' fill='#334155'>Multi Instr, Single Data</text>
    <text x='74' y='129' text-anchor='middle' font-size='7.6' font-weight='700' fill='#B45309'>Systolic / Fault-Tolerant</text>
    <rect x='148' y='86' width='124' height='52' rx='5' fill='#F5F3FF' stroke='#7C3AED'/>
    <text x='210' y='103' text-anchor='middle' font-size='9.2' font-weight='700' fill='#5B21B6'>MIMD</text>
    <text x='210' y='116' text-anchor='middle' font-size='7.8' fill='#334155'>Multi Instr, Multi Data</text>
    <text x='210' y='129' text-anchor='middle' font-size='7.6' font-weight='700' fill='#7C3AED'>Multi-core CPUs, Clusters</text>
  </g>
</svg></div>"""


def svg_addressing_and_cu() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 155' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='155' rx='8' fill='#F8FAFC'/>
  <text x='380' y='16' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Addressing Modes (Memory References) &amp; Microprogrammed Control Unit</text>
  <!-- Left: Addressing modes -->
  <g transform='translate(14,25)'>
    <rect width='388' height='120' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='194' y='15' text-anchor='middle' font-size='9.3' font-weight='700' fill='#1E3A8A'>Effective Address (EA) &amp; Memory Accesses per Operand</text>
    <rect x='12' y='24' width='115' height='26' rx='4' fill='#DCFCE7' stroke='#059669'/>
    <text x='69' y='35' text-anchor='middle' font-size='8' font-weight='700' fill='#166534'>Immediate (0 Mem)</text>
    <text x='69' y='46' text-anchor='middle' font-size='7.3' fill='#14532D'>Operand inside IR</text>
    <rect x='136' y='24' width='115' height='26' rx='4' fill='#FFFFFF' stroke='#0369A1'/>
    <text x='193' y='35' text-anchor='middle' font-size='8' font-weight='700' fill='#0369A1'>Register (0 Mem)</text>
    <text x='193' y='46' text-anchor='middle' font-size='7.3' fill='#334155'>Operand = Reg[R]</text>
    <rect x='260' y='24' width='115' height='26' rx='4' fill='#FFFFFF' stroke='#0369A1'/>
    <text x='317' y='35' text-anchor='middle' font-size='8' font-weight='700' fill='#0F294A'>Direct (1 Mem)</text>
    <text x='317' y='46' text-anchor='middle' font-size='7.3' fill='#334155'>EA = Addr Field A</text>
    <rect x='12' y='56' width='115' height='28' rx='4' fill='#FEF3C7' stroke='#D97706'/>
    <text x='69' y='68' text-anchor='middle' font-size='8' font-weight='700' fill='#92400E'>Indirect (2 Mem)</text>
    <text x='69' y='79' text-anchor='middle' font-size='7.3' fill='#78350F'>EA = M[A] (Pointers)</text>
    <rect x='136' y='56' width='115' height='28' rx='4' fill='#F5F3FF' stroke='#7C3AED'/>
    <text x='193' y='68' text-anchor='middle' font-size='8' font-weight='700' fill='#5B21B6'>Indexed (1 Mem)</text>
    <text x='193' y='79' text-anchor='middle' font-size='7.3' fill='#4C1D95'>EA = A + IX (Arrays)</text>
    <rect x='260' y='56' width='115' height='28' rx='4' fill='#FFF1F2' stroke='#DC2626'/>
    <text x='317' y='68' text-anchor='middle' font-size='8' font-weight='700' fill='#991B1B'>PC-Relative (1 Mem)</text>
    <text x='317' y='79' text-anchor='middle' font-size='7.3' fill='#7F1D1D'>EA = PC + Offset</text>
    <text x='194' y='105' text-anchor='middle' font-size='8' font-weight='700' fill='#0F294A'>Note: Register Indirect (1 Mem: EA = R); Base Reg (EA = BR + Disp -&gt; Relocation!)</text>
  </g>
  <!-- Right: Microprogrammed CU -->
  <g transform='translate(414,25)'>
    <rect width='332' height='120' rx='6' fill='#F0FDFA' stroke='#0D7377'/>
    <text x='166' y='15' text-anchor='middle' font-size='9.3' font-weight='700' fill='#065F46'>Microprogrammed Control Unit Flow</text>
    <rect x='16' y='30' width='78' height='34' rx='4' fill='#0F294A'/>
    <text x='55' y='45' text-anchor='middle' font-size='8.2' font-weight='700' fill='#FFF'>Next Addr</text>
    <text x='55' y='57' text-anchor='middle' font-size='7.4' fill='#BAE6FD'>Sequencer</text>
    <line x1='94' y1='47' x2='116' y2='47' stroke='#0369A1' stroke-width='2'/>
    <rect x='116' y='30' width='56' height='34' rx='4' fill='#FFFFFF' stroke='#0369A1'/>
    <text x='144' y='51' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0369A1'>CAR</text>
    <line x1='172' y1='47' x2='194' y2='47' stroke='#059669' stroke-width='2'/>
    <rect x='194' y='26' width='124' height='42' rx='4' fill='#DCFCE7' stroke='#059669' stroke-width='1.5'/>
    <text x='256' y='44' text-anchor='middle' font-size='8.6' font-weight='700' fill='#166534'>Control Memory</text>
    <text x='256' y='58' text-anchor='middle' font-size='7.4' fill='#14532D'>(ROM Micro-Ops)</text>
    <rect x='194' y='78' width='124' height='28' rx='4' fill='#FEF3C7' stroke='#D97706'/>
    <text x='256' y='96' text-anchor='middle' font-size='8.3' font-weight='700' fill='#92400E'>CDR -&gt; Control Signals</text>
    <line x1='256' y1='68' x2='256' y2='78' stroke='#D97706' stroke-width='2'/>
    <line x1='194' y1='92' x2='55' y2='92' stroke='#7C3AED' stroke-width='1.6'/>
    <line x1='55' y1='92' x2='55' y2='64' stroke='#7C3AED' stroke-width='1.6'/>
    <text x='124' y='111' text-anchor='middle' font-size='7.8' font-weight='700' fill='#5B21B6'>Next-Addr Field Feedback</text>
  </g>
</svg></div>"""
