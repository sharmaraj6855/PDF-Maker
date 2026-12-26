"""
Crisp inline Cambria SVG diagram library for BPSC TRE 4.0 — 1.Programming_and_OOP.
All labels use Cambria / Cambria Math with high-contrast academic colors.
"""

FONT = "font-family='Cambria, Georgia, serif'"


def svg_flowchart_algo() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 142' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='355' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#0F172A'>Problem Solving: Standard Flowchart Symbols &amp; Branching Loop</text>
  <ellipse cx='58' cy='68' rx='40' ry='18' fill='#DCFCE7' stroke='#059669' stroke-width='1.8'/>
  <text x='58' y='72' text-anchor='middle' font-size='10' font-weight='bold' fill='#065F46'>START</text>
  <line x1='98' y1='68' x2='122' y2='68' stroke='#334155' stroke-width='1.6'/>
  <polygon points='122,64 129,68 122,72' fill='#334155'/>

  <polygon points='135,50 232,50 218,86 121,86' fill='#E0F2FE' stroke='#0284C7' stroke-width='1.7'/>
  <text x='176' y='72' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#0369A1'>Input N (I/O)</text>
  <line x1='225' y1='68' x2='252' y2='68' stroke='#334155' stroke-width='1.6'/>
  <polygon points='252,64 259,68 252,72' fill='#334155'/>

  <polygon points='315,34 372,68 315,102 258,68' fill='#FEF3C7' stroke='#D97706' stroke-width='1.8'/>
  <text x='315' y='72' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#92400E'>N % 2 == 0?</text>

  <line x1='372' y1='68' x2='408' y2='68' stroke='#059669' stroke-width='1.7'/>
  <polygon points='408,64 415,68 408,72' fill='#059669'/>
  <text x='390' y='61' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#059669'>True</text>

  <rect x='415' y='50' width='110' height='36' rx='4' fill='#EDE9FE' stroke='#6D28D9' stroke-width='1.7'/>
  <text x='470' y='72' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#5B21B6'>Print "Even"</text>

  <path d='M 315,102 L 315,125 L 470,125 L 470,115' fill='none' stroke='#DC2626' stroke-width='1.6'/>
  <rect x='415' y='96' width='110' height='26' rx='4' fill='#FFF1F2' stroke='#DC2626' stroke-width='1.5'/>
  <text x='470' y='113' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#991B1B'>Print "Odd"</text>
  <text x='380' y='121' font-size='8.8' font-weight='bold' fill='#DC2626'>False</text>

  <line x1='525' y1='68' x2='582' y2='68' stroke='#334155' stroke-width='1.6'/>
  <path d='M 525,109 L 558,109 L 558,68' fill='none' stroke='#334155' stroke-width='1.5'/>
  <polygon points='582,64 589,68 582,72' fill='#334155'/>

  <ellipse cx='632' cy='68' rx='40' ry='18' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.8'/>
  <text x='632' y='72' text-anchor='middle' font-size='10' font-weight='bold' fill='#991B1B'>STOP</text>
</svg></div>"""


def svg_python_memory_types() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 148' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='172' y='16' text-anchor='middle' font-size='11.2' font-weight='bold' fill='#1E3A8A'>Aliasing (b = a) vs Shallow Copy (c = a[:])</text>
  <rect x='25' y='34' width='68' height='24' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/><text x='59' y='50' text-anchor='middle' font-size='10' font-weight='bold'>a (name)</text>
  <rect x='25' y='68' width='68' height='24' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/><text x='59' y='84' text-anchor='middle' font-size='10' font-weight='bold'>b = a</text>
  <line x1='93' y1='46' x2='142' y2='58' stroke='#1D4ED8' stroke-width='1.8'/>
  <line x1='93' y1='80' x2='142' y2='66' stroke='#DC2626' stroke-width='1.8'/>
  <rect x='144' y='44' width='125' height='36' rx='5' fill='#FEF3C7' stroke='#D97706' stroke-width='1.7'/>
  <text x='206' y='60' text-anchor='middle' font-size='10' font-weight='bold' fill='#92400E'>[10, 20, 30]</text>
  <text x='206' y='74' text-anchor='middle' font-size='8.5' fill='#78350F'>id = 1001 · a is b True!</text>

  <rect x='25' y='104' width='68' height='24' rx='4' fill='#DCFCE7' stroke='#059669'/><text x='59' y='120' text-anchor='middle' font-size='10' font-weight='bold'>c = a[:]</text>
  <line x1='93' y1='116' x2='142' y2='116' stroke='#059669' stroke-width='1.8'/>
  <rect x='144' y='98' width='125' height='36' rx='5' fill='#DCFCE7' stroke='#059669' stroke-width='1.7'/>
  <text x='206' y='114' text-anchor='middle' font-size='10' font-weight='bold' fill='#065F46'>[10, 20, 30]</text>
  <text x='206' y='128' text-anchor='middle' font-size='8.5' fill='#065F46'>id = 2002 · a is c False!</text>

  <line x1='315' y1='22' x2='315' y2='140' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='512' y='16' text-anchor='middle' font-size='11.2' font-weight='bold' fill='#991B1B'>Immutable vs Mutable Types &amp; Internals</text>
  <rect x='338' y='34' width='168' height='88' rx='6' fill='#FFF1F2' stroke='#DC2626' stroke-width='1.6'/>
  <text x='422' y='52' text-anchor='middle' font-size='10' font-weight='bold' fill='#991B1B'>IMMUTABLE (New Object)</text>
  <text x='422' y='70' text-anchor='middle' font-size='9.2' fill='#334155'>int, float, bool, complex</text>
  <text x='422' y='87' text-anchor='middle' font-size='9.2' fill='#334155'>str, tuple, frozenset</text>
  <text x='422' y='108' text-anchor='middle' font-size='8.6' font-weight='bold' fill='#991B1B'>Safe as Dictionary Keys!</text>

  <rect x='518' y='34' width='168' height='88' rx='6' fill='#ECFDF5' stroke='#059669' stroke-width='1.6'/>
  <text x='602' y='52' text-anchor='middle' font-size='10' font-weight='bold' fill='#065F46'>MUTABLE (In-Place Edit)</text>
  <text x='602' y='70' text-anchor='middle' font-size='9.2' fill='#334155'>list [1, 2], dict {{k: v}}</text>
  <text x='602' y='87' text-anchor='middle' font-size='9.2' fill='#334155'>set {{1, 2}}, bytearray</text>
  <text x='602' y='108' text-anchor='middle' font-size='8.6' font-weight='bold' fill='#DC2626'>Unhashable → TypeError key!</text>
  <text x='512' y='138' text-anchor='middle' font-size='9' font-weight='bold' fill='#1E3A8A'>l-value (assignable var name) = r-value (expr/literal value)  |  is tests id(), == tests value</text>
</svg></div>"""


def svg_slicing_collections() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 138' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='355' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#0F172A'>Python Positive vs Negative Index Ruler &amp; Slicing [start : stop : step]</text>
  <!-- 6 chars: P Y T H O N -->
  <text x='100' y='40' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1D4ED8'>+0</text>
  <text x='172' y='40' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1D4ED8'>+1</text>
  <text x='244' y='40' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1D4ED8'>+2</text>
  <text x='316' y='40' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1D4ED8'>+3</text>
  <text x='388' y='40' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1D4ED8'>+4</text>
  <text x='460' y='40' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1D4ED8'>+5</text>

  <rect x='64' y='48' width='72' height='32' fill='#F8FAFC' stroke='#475569'/><text x='100' y='69' text-anchor='middle' font-size='12' font-weight='bold'>'P'</text>
  <rect x='136' y='48' width='72' height='32' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/><text x='172' y='69' text-anchor='middle' font-size='12' font-weight='bold' fill='#1E3A8A'>'Y'</text>
  <rect x='208' y='48' width='72' height='32' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/><text x='244' y='69' text-anchor='middle' font-size='12' font-weight='bold' fill='#1E3A8A'>'T'</text>
  <rect x='280' y='48' width='72' height='32' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/><text x='316' y='69' text-anchor='middle' font-size='12' font-weight='bold' fill='#1E3A8A'>'H'</text>
  <rect x='352' y='48' width='72' height='32' fill='#F8FAFC' stroke='#475569'/><text x='388' y='69' text-anchor='middle' font-size='12' font-weight='bold'>'O'</text>
  <rect x='424' y='48' width='72' height='32' fill='#F8FAFC' stroke='#475569'/><text x='460' y='69' text-anchor='middle' font-size='12' font-weight='bold'>'N'</text>

  <text x='100' y='96' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#DC2626'>-6</text>
  <text x='172' y='96' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#DC2626'>-5</text>
  <text x='244' y='96' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#DC2626'>-4</text>
  <text x='316' y='96' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#DC2626'>-3</text>
  <text x='388' y='96' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#DC2626'>-2</text>
  <text x='460' y='96' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#DC2626'>-1</text>

  <rect x='512' y='40' width='175' height='58' rx='5' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/>
  <text x='600' y='57' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#92400E'>s[1:4] → "YTH" (stop 4 excl)</text>
  <text x='600' y='74' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#065F46'>s[::-1] → "NOHTYP" (rev)</text>
  <text x='600' y='90' text-anchor='middle' font-size='9' font-weight='bold' fill='#DC2626'>s[4:1:-1] → "OHT"</text>

  <text x='355' y='125' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#0F172A'>Rule: Out-of-range slice s[1:99] returns valid substring safely (NO IndexError), whereas s[99] raises IndexError!</text>
</svg></div>"""


def svg_legb_and_seek() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 155' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <!-- LEGB -->
  <text x='172' y='16' text-anchor='middle' font-size='11.2' font-weight='bold' fill='#1E3A8A'>Python Name Resolution: LEGB Rule (Inner → Outer)</text>
  <rect x='25' y='28' width='295' height='114' rx='8' fill='#F8FAFC' stroke='#475569' stroke-width='1.5'/>
  <text x='172' y='42' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#475569'>B: Built-in (len, int, print, abs)</text>
  <rect x='46' y='49' width='253' height='86' rx='7' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/>
  <text x='172' y='63' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#92400E'>G: Global Module Scope (global x)</text>
  <rect x='68' y='70' width='209' height='58' rx='6' fill='#CCFBF1' stroke='#0F766E' stroke-width='1.5'/>
  <text x='172' y='83' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#0F766E'>E: Enclosing Function (nonlocal x)</text>
  <rect x='92' y='90' width='161' height='31' rx='5' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/>
  <text x='172' y='109' text-anchor='middle' font-size='9.8' font-weight='bold' fill='#1E3A8A'>L: Local Function First!</text>

  <!-- seek / tell -->
  <line x1='345' y1='22' x2='345' y2='146' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='528' y='16' text-anchor='middle' font-size='11.2' font-weight='bold' fill='#991B1B'>File Pointer: tell() &amp; seek(offset, whence)</text>
  <rect x='375' y='44' width='56' height='30' fill='#DBEAFE' stroke='#1D4ED8'/><text x='403' y='63' text-anchor='middle' font-size='10' font-weight='bold'>Byte 0</text>
  <rect x='431' y='44' width='56' height='30' fill='#F8FAFC' stroke='#94A3B8'/><text x='459' y='63' text-anchor='middle' font-size='10'>...</text>
  <rect x='487' y='44' width='68' height='30' fill='#DCFCE7' stroke='#059669' stroke-width='1.8'/><text x='521' y='63' text-anchor='middle' font-size='10' font-weight='bold' fill='#065F46'>Current</text>
  <rect x='555' y='44' width='56' height='30' fill='#F8FAFC' stroke='#94A3B8'/><text x='583' y='63' text-anchor='middle' font-size='10'>...</text>
  <rect x='611' y='44' width='62' height='30' fill='#FEE2E2' stroke='#DC2626'/><text x='642' y='63' text-anchor='middle' font-size='10' font-weight='bold' fill='#991B1B'>EOF</text>

  <text x='403' y='92' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#1E3A8A'>whence=0</text>
  <text x='521' y='92' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#059669'>whence=1</text>
  <text x='642' y='92' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#DC2626'>whence=2</text>
  <text x='528' y='116' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#0F172A'>f.tell() returns current byte offset from Start</text>
  <text x='528' y='134' text-anchor='middle' font-size='8.6' fill='#DC2626'>Binary mode ('rb+'): f.seek(-5, 2) OK! Text mode: only offset 0 allowed for whence 1,2!</text>
</svg></div>"""


def svg_oop_pillars_mro() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 155' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <!-- Left: Constructor/Destructor + MRO -->
  <text x='172' y='16' text-anchor='middle' font-size='11.2' font-weight='bold' fill='#1E3A8A'>Inheritance Order &amp; Diamond C3 MRO / virtual Base</text>
  <line x1='172' y1='46' x2='102' y2='76' stroke='#059669' stroke-width='1.8'/>
  <line x1='172' y1='46' x2='242' y2='76' stroke='#059669' stroke-width='1.8'/>
  <line x1='102' y1='102' x2='172' y2='128' stroke='#1D4ED8' stroke-width='1.8'/>
  <line x1='242' y1='102' x2='172' y2='128' stroke='#1D4ED8' stroke-width='1.8'/>
  <rect x='128' y='24' width='88' height='22' rx='4' fill='#DCFCE7' stroke='#059669' stroke-width='1.7'/>
  <text x='172' y='39' text-anchor='middle' font-size='9.8' font-weight='bold' fill='#065F46'>A / Base (1st Ctor)</text>
  <rect x='50' y='74' width='98' height='24' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/>
  <text x='99' y='90' text-anchor='middle' font-size='9.2' font-weight='bold'>B (virtual Base)</text>
  <rect x='194' y='74' width='98' height='24' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/>
  <text x='243' y='90' text-anchor='middle' font-size='9.2' font-weight='bold'>C (virtual Base)</text>
  <rect x='96' y='124' width='152' height='24' rx='4' fill='#FEF3C7' stroke='#D97706' stroke-width='1.6'/>
  <text x='172' y='140' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#92400E'>D (1st Dtor) MRO: D→B→C→A</text>

  <!-- Right: vtable Runtime Poly -->
  <line x1='345' y1='22' x2='345' y2='148' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='528' y='16' text-anchor='middle' font-size='11.2' font-weight='bold' fill='#991B1B'>C++ Runtime Polymorphism (vptr → vtable) &amp; ABC</text>
  <rect x='362' y='44' width='112' height='54' rx='5' fill='#FFF1F2' stroke='#DC2626' stroke-width='1.6'/>
  <text x='418' y='62' text-anchor='middle' font-size='9.8' font-weight='bold' fill='#991B1B'>Derived Obj (*p)</text>
  <rect x='372' y='72' width='92' height='19' rx='3' fill='#FFFFFF' stroke='#E11D48'/>
  <text x='418' y='85' text-anchor='middle' font-size='8.8' font-weight='bold'>hidden vptr</text>

  <line x1='474' y1='81' x2='520' y2='81' stroke='#DC2626' stroke-width='2'/>
  <polygon points='520,76 528,81 520,86' fill='#DC2626'/>

  <rect x='528' y='38' width='164' height='78' rx='5' fill='#EFF6FF' stroke='#1D4ED8' stroke-width='1.8'/>
  <text x='610' y='56' text-anchor='middle' font-size='9.8' font-weight='bold' fill='#1E3A8A'>Derived vtable</text>
  <line x1='528' y1='62' x2='692' y2='62' stroke='#93C5FD'/>
  <text x='610' y='80' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#065F46'>draw() → Derived::draw()</text>
  <text x='610' y='100' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#5B21B6'>~dtor() → ~Derived()</text>
  <text x='528' y='138' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#334155'>Pure Virtual (=0) / ABC @abstractmethod → Cannot Instantiate!</text>
</svg></div>"""


def svg_exception_flow() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 132' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='355' y='16' text-anchor='middle' font-size='11.2' font-weight='bold' fill='#0F172A'>Python Exception Execution Flow: try → except → else → finally</text>
  <rect x='25' y='46' width='105' height='36' rx='5' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.7'/>
  <text x='77' y='68' text-anchor='middle' font-size='10.2' font-weight='bold' fill='#1E3A8A'>try: block</text>

  <polygon points='210,32 270,64 210,96 150,64' fill='#FEF3C7' stroke='#D97706' stroke-width='1.7'/>
  <text x='210' y='68' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#92400E'>Error?</text>
  <line x1='130' y1='64' x2='146' y2='64' stroke='#334155' stroke-width='1.7'/>
  <polygon points='146,60 152,64 146,68' fill='#334155'/>

  <!-- No error -> else -->
  <line x1='270' y1='64' x2='338' y2='64' stroke='#059669' stroke-width='1.7'/>
  <polygon points='338,60 344,64 338,68' fill='#059669'/>
  <text x='304' y='57' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#059669'>No Error</text>
  <rect x='344' y='44' width='128' height='36' rx='5' fill='#DCFCE7' stroke='#059669' stroke-width='1.7'/>
  <text x='408' y='66' text-anchor='middle' font-size='10' font-weight='bold' fill='#065F46'>else: runs</text>

  <!-- Error -> except -->
  <path d='M 210,96 L 210,114 L 340,114' fill='none' stroke='#DC2626' stroke-width='1.7'/>
  <polygon points='338,110 344,114 338,118' fill='#DC2626'/>
  <text x='274' y='109' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#DC2626'>Exception Raised</text>
  <rect x='344' y='94' width='128' height='32' rx='5' fill='#FFF1F2' stroke='#DC2626' stroke-width='1.7'/>
  <text x='408' y='114' text-anchor='middle' font-size='10' font-weight='bold' fill='#991B1B'>except: handles</text>

  <!-- Both merge into finally -->
  <line x1='472' y1='62' x2='536' y2='62' stroke='#334155' stroke-width='1.7'/>
  <path d='M 472,110 L 504,110 L 504,62' fill='none' stroke='#334155' stroke-width='1.6'/>
  <polygon points='536,58 542,62 536,66' fill='#334155'/>

  <rect x='542' y='40' width='146' height='46' rx='6' fill='#EDE9FE' stroke='#6D28D9' stroke-width='2'/>
  <text x='615' y='60' text-anchor='middle' font-size='10.2' font-weight='bold' fill='#5B21B6'>finally: ALWAYS</text>
  <text x='615' y='76' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#4C1D95'>Runs even on return!</text>
</svg></div>"""
