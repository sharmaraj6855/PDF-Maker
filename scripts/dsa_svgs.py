"""
Crisp inline SVG diagram library in Cambria for BPSC TRE 4.0 DSA Notes.
All labels use Cambria / Cambria Math with high-contrast academic colors.
"""

FONT = "font-family='Cambria, Georgia, serif'"


def svg_c_memory_layout() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 720 155' width='680' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='360' y='16' text-anchor='middle' font-size='12' font-weight='bold' fill='#0F172A'>C / C++ Process Memory Layout (Low Address → High Address)</text>
  <rect x='25' y='32' width='125' height='76' rx='6' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/>
  <text x='87' y='56' text-anchor='middle' font-size='11' font-weight='bold' fill='#1E3A8A'>Text / Code</text>
  <text x='87' y='74' text-anchor='middle' font-size='9.5' fill='#334155'>Machine Instructions</text>
  <text x='87' y='92' text-anchor='middle' font-size='9' fill='#475569'>(Read-Only)</text>

  <rect x='160' y='32' width='130' height='76' rx='6' fill='#CCFBF1' stroke='#0F766E' stroke-width='1.8'/>
  <text x='225' y='56' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F766E'>Initialized Data</text>
  <text x='225' y='74' text-anchor='middle' font-size='9.5' fill='#334155'>Global &amp; static vars</text>
  <text x='225' y='92' text-anchor='middle' font-size='9' fill='#475569'>int g = 10;</text>

  <rect x='300' y='32' width='120' height='76' rx='6' fill='#FEF3C7' stroke='#D97706' stroke-width='1.8'/>
  <text x='360' y='56' text-anchor='middle' font-size='11' font-weight='bold' fill='#92400E'>BSS Segment</text>
  <text x='360' y='74' text-anchor='middle' font-size='9.5' fill='#334155'>Uninitialized global/</text>
  <text x='360' y='92' text-anchor='middle' font-size='9' fill='#475569'>static (auto 0)</text>

  <rect x='430' y='32' width='125' height='76' rx='6' fill='#EDE9FE' stroke='#6D28D9' stroke-width='1.8'/>
  <text x='492' y='54' text-anchor='middle' font-size='11' font-weight='bold' fill='#5B21B6'>Heap →→</text>
  <text x='492' y='72' text-anchor='middle' font-size='9.5' fill='#334155'>malloc / new</text>
  <text x='492' y='92' text-anchor='middle' font-size='9' fill='#475569'>Dynamic (grows up)</text>

  <rect x='565' y='32' width='130' height='76' rx='6' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.8'/>
  <text x='630' y='54' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>←← Stack</text>
  <text x='630' y='72' text-anchor='middle' font-size='9.5' fill='#334155'>Local vars, frames</text>
  <text x='630' y='92' text-anchor='middle' font-size='9' fill='#475569'>Recursion (grows down)</text>

  <line x1='25' y1='130' x2='695' y2='130' stroke='#475569' stroke-width='1.5'/>
  <text x='25' y='145' font-size='9.5' font-weight='bold' fill='#1E3A8A'>0x0000 (Low Address)</text>
  <text x='695' y='145' text-anchor='end' font-size='9.5' font-weight='bold' fill='#991B1B'>0xFFFF (High Address + CLI argv)</text>
</svg></div>"""


def svg_pointer_diagram() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 700 130' width='660' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='350' y='16' text-anchor='middle' font-size='12' font-weight='bold' fill='#0F172A'>Pointer &amp; Double Pointer Dereferencing: int x = 25; int *p = &amp;x; int **q = &amp;p;</text>
  <rect x='40' y='35' width='140' height='58' rx='6' fill='#FEF3C7' stroke='#D97706' stroke-width='1.8'/>
  <text x='110' y='54' text-anchor='middle' font-size='11' font-weight='bold' fill='#92400E'>q (int **)</text>
  <text x='110' y='74' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F172A'>Addr: 2000</text>
  <text x='110' y='88' text-anchor='middle' font-size='9' fill='#475569'>at Mem 3000</text>

  <line x1='180' y1='64' x2='265' y2='64' stroke='#D97706' stroke-width='2.2'/>
  <polygon points='265,59 275,64 265,69' fill='#D97706'/>
  <text x='228' y='56' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#92400E'>*q</text>

  <rect x='275' y='35' width='140' height='58' rx='6' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/>
  <text x='345' y='54' text-anchor='middle' font-size='11' font-weight='bold' fill='#1E3A8A'>p (int *)</text>
  <text x='345' y='74' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F172A'>Addr: 1000</text>
  <text x='345' y='88' text-anchor='middle' font-size='9' fill='#475569'>at Mem 2000</text>

  <line x1='415' y1='64' x2='500' y2='64' stroke='#1D4ED8' stroke-width='2.2'/>
  <polygon points='500,59 510,64 500,69' fill='#1D4ED8'/>
  <text x='462' y='56' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1E3A8A'>*p = **q</text>

  <rect x='510' y='35' width='145' height='58' rx='6' fill='#DCFCE7' stroke='#059669' stroke-width='1.8'/>
  <text x='582' y='54' text-anchor='middle' font-size='11' font-weight='bold' fill='#065F46'>x (int)</text>
  <text x='582' y='74' text-anchor='middle' font-size='13' font-weight='bold' fill='#0F172A'>25</text>
  <text x='582' y='88' text-anchor='middle' font-size='9' fill='#475569'>at Mem 1000</text>

  <text x='350' y='118' text-anchor='middle' font-size='10' fill='#991B1B' font-weight='bold'>Rule: p + 1 adds sizeof(int) = 4 bytes → 1004  |  *p == 25  |  **q == 25</text>
</svg></div>"""


def svg_flowchart_loop() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 700 135' width='660' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='350' y='15' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#0F172A'>Algorithm Flowchart: Standard Condition &amp; Loop Control Flow</text>
  <ellipse cx='65' cy='68' rx='42' ry='20' fill='#DCFCE7' stroke='#059669' stroke-width='1.8'/>
  <text x='65' y='72' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#065F46'>START</text>
  <line x1='107' y1='68' x2='142' y2='68' stroke='#334155' stroke-width='1.8'/>
  <polygon points='142,63 150,68 142,73' fill='#334155'/>

  <rect x='150' y='48' width='105' height='40' rx='4' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/>
  <text x='202' y='72' text-anchor='middle' font-size='10' font-weight='bold' fill='#1E3A8A'>Init i = 0</text>
  <line x1='255' y1='68' x2='290' y2='68' stroke='#334155' stroke-width='1.8'/>
  <polygon points='290,63 298,68 290,73' fill='#334155'/>

  <polygon points='355,34 415,68 355,102 295,68' fill='#FEF3C7' stroke='#D97706' stroke-width='1.8'/>
  <text x='355' y='72' text-anchor='middle' font-size='10' font-weight='bold' fill='#92400E'>i &lt; n ?</text>

  <line x1='415' y1='68' x2='455' y2='68' stroke='#059669' stroke-width='1.8'/>
  <polygon points='455,63 463,68 455,73' fill='#059669'/>
  <text x='434' y='61' text-anchor='middle' font-size='9' font-weight='bold' fill='#059669'>True</text>

  <rect x='463' y='48' width='115' height='40' rx='4' fill='#EDE9FE' stroke='#6D28D9' stroke-width='1.8'/>
  <text x='520' y='66' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#5B21B6'>Body &amp; i++</text>
  <text x='520' y='80' text-anchor='middle' font-size='8.5' fill='#475569'>(Update step)</text>

  <path d='M 520,88 L 520,120 L 355,120 L 355,104' fill='none' stroke='#6D28D9' stroke-width='1.5'/>
  <polygon points='350,108 355,101 360,108' fill='#6D28D9'/>

  <line x1='355' y1='34' x2='355' y2='28' stroke='#DC2626' stroke-width='1.6'/>
  <path d='M 355,28 L 642,28 L 642,46' fill='none' stroke='#DC2626' stroke-width='1.6'/>
  <polygon points='637,43 642,50 647,43' fill='#DC2626'/>
  <text x='515' y='39' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#DC2626'>False (Loop Exits)</text>

  <ellipse cx='642' cy='70' rx='42' ry='20' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.8'/>
  <text x='642' y='74' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#991B1B'>STOP</text>
</svg></div>"""


def svg_linked_list() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 140' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='355' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#0F172A'>Singly Linked List vs Doubly Linked List Memory Nodes</text>
  <!-- Singly LL -->
  <text x='20' y='44' font-size='10' font-weight='bold' fill='#1E3A8A'>HEAD →</text>
  <rect x='75' y='28' width='80' height='28' rx='4' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.6'/>
  <line x1='122' y1='28' x2='122' y2='56' stroke='#1D4ED8' stroke-width='1.4'/>
  <text x='98' y='46' text-anchor='middle' font-size='10.5' font-weight='bold'>10</text>
  <text x='138' y='46' text-anchor='middle' font-size='9' fill='#475569'>next</text>
  <line x1='155' y1='42' x2='190' y2='42' stroke='#1D4ED8' stroke-width='1.8'/>
  <polygon points='190,38 197,42 190,46' fill='#1D4ED8'/>

  <rect x='197' y='28' width='80' height='28' rx='4' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.6'/>
  <line x1='244' y1='28' x2='244' y2='56' stroke='#1D4ED8' stroke-width='1.4'/>
  <text x='220' y='46' text-anchor='middle' font-size='10.5' font-weight='bold'>20</text>
  <text x='260' y='46' text-anchor='middle' font-size='9' fill='#475569'>next</text>
  <line x1='277' y1='42' x2='312' y2='42' stroke='#1D4ED8' stroke-width='1.8'/>
  <polygon points='312,38 319,42 312,46' fill='#1D4ED8'/>

  <rect x='319' y='28' width='88' height='28' rx='4' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.6'/>
  <line x1='364' y1='28' x2='364' y2='56' stroke='#1D4ED8' stroke-width='1.4'/>
  <text x='341' y='46' text-anchor='middle' font-size='10.5' font-weight='bold'>30</text>
  <text x='385' y='46' text-anchor='middle' font-size='9' fill='#DC2626' font-weight='bold'>NULL</text>
  <text x='430' y='46' font-size='9.5' fill='#334155'>Singly LL (O(1) head insert)</text>

  <!-- Doubly LL -->
  <text x='15' y='96' font-size='10' font-weight='bold' fill='#065F46'>DLL ↔</text>
  <rect x='75' y='78' width='115' height='32' rx='4' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/>
  <line x1='112' y1='78' x2='112' y2='110' stroke='#059669' stroke-width='1.3'/>
  <line x1='152' y1='78' x2='152' y2='110' stroke='#059669' stroke-width='1.3'/>
  <text x='93' y='98' text-anchor='middle' font-size='8.5' fill='#DC2626'>NULL</text>
  <text x='132' y='98' text-anchor='middle' font-size='10.5' font-weight='bold'>A</text>
  <text x='171' y='98' text-anchor='middle' font-size='8.5'>next</text>

  <line x1='190' y1='89' x2='232' y2='89' stroke='#059669' stroke-width='1.6'/>
  <polygon points='232,85 239,89 232,93' fill='#059669'/>
  <line x1='239' y1='101' x2='197' y2='101' stroke='#0F766E' stroke-width='1.6'/>
  <polygon points='197,97 190,101 197,105' fill='#0F766E'/>

  <rect x='239' y='78' width='115' height='32' rx='4' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/>
  <line x1='276' y1='78' x2='276' y2='110' stroke='#059669' stroke-width='1.3'/>
  <line x1='316' y1='78' x2='316' y2='110' stroke='#059669' stroke-width='1.3'/>
  <text x='257' y='98' text-anchor='middle' font-size='8.5'>prev</text>
  <text x='296' y='98' text-anchor='middle' font-size='10.5' font-weight='bold'>B</text>
  <text x='335' y='98' text-anchor='middle' font-size='8.5' fill='#DC2626'>NULL</text>
  <text x='375' y='98' font-size='9.5' fill='#334155'>Doubly LL (2-way traversal + O(1) delete given ptr)</text>
  <text x='355' y='130' text-anchor='middle' font-size='9.5' fill='#475569'>Circular LL links last->next back to HEAD (used in Round-Robin CPU scheduling!)</text>
</svg></div>"""


def svg_stack_and_queue() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 155' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <!-- Stack -->
  <text x='155' y='17' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#1E3A8A'>Stack (LIFO): Push / Pop at TOP</text>
  <line x1='95' y1='32' x2='95' y2='135' stroke='#1E3A8A' stroke-width='2.5'/>
  <line x1='95' y1='135' x2='215' y2='135' stroke='#1E3A8A' stroke-width='2.5'/>
  <line x1='215' y1='32' x2='215' y2='135' stroke='#1E3A8A' stroke-width='2.5'/>
  <rect x='101' y='105' width='108' height='24' rx='3' fill='#DBEAFE' stroke='#1D4ED8'/>
  <text x='155' y='121' text-anchor='middle' font-size='10.5' font-weight='bold'>10</text>
  <rect x='101' y='77' width='108' height='24' rx='3' fill='#DBEAFE' stroke='#1D4ED8'/>
  <text x='155' y='93' text-anchor='middle' font-size='10.5' font-weight='bold'>20</text>
  <rect x='101' y='49' width='108' height='24' rx='3' fill='#FEF3C7' stroke='#D97706' stroke-width='1.8'/>
  <text x='155' y='65' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#92400E'>30 (TOP=2)</text>
  <text x='230' y='62' font-size='9.5' font-weight='bold' fill='#059669'>← Push / Pop O(1)</text>
  <text x='230' y='95' font-size='9' fill='#475569'>Full: top == N-1</text>
  <text x='230' y='112' font-size='9' fill='#475569'>Empty: top == -1</text>

  <!-- Circular Queue -->
  <text x='525' y='17' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#065F46'>Circular Queue (FIFO): Modulo Ring</text>
  <rect x='375' y='52' width='56' height='36' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.5'/>
  <text x='403' y='74' text-anchor='middle' font-size='10' font-weight='bold'>[0] 50</text>
  <rect x='431' y='52' width='56' height='36' fill='#F1F5F9' stroke='#94A3B8'/>
  <text x='459' y='74' text-anchor='middle' font-size='10' fill='#64748B'>[1] --</text>
  <rect x='487' y='52' width='56' height='36' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/>
  <text x='515' y='74' text-anchor='middle' font-size='10' font-weight='bold'>[2] 20</text>
  <rect x='543' y='52' width='56' height='36' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/>
  <text x='571' y='74' text-anchor='middle' font-size='10' font-weight='bold'>[3] 30</text>
  <rect x='599' y='52' width='56' height='36' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/>
  <text x='627' y='74' text-anchor='middle' font-size='10' font-weight='bold'>[4] 40</text>
  <text x='403' y='44' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#DC2626'>REAR=0</text>
  <text x='515' y='44' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#059669'>FRONT=2</text>
  <text x='515' y='110' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#0F172A'>Full Condition: (rear + 1) % N == front</text>
  <text x='515' y='128' text-anchor='middle' font-size='9' fill='#475569'>Advance: idx = (idx + 1) % N (eliminates false overflow!)</text>
</svg></div>"""


def svg_bst_and_avl() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 175' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <!-- BST -->
  <text x='170' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#1E3A8A'>Binary Search Tree (Left &lt; Root &lt; Right)</text>
  <line x1='170' y1='42' x2='105' y2='82' stroke='#475569' stroke-width='1.8'/>
  <line x1='170' y1='42' x2='235' y2='82' stroke='#475569' stroke-width='1.8'/>
  <line x1='105' y1='82' x2='65' y2='124' stroke='#475569' stroke-width='1.6'/>
  <line x1='105' y1='82' x2='145' y2='124' stroke='#475569' stroke-width='1.6'/>
  <line x1='235' y1='82' x2='275' y2='124' stroke='#475569' stroke-width='1.6'/>
  <circle cx='170' cy='42' r='16' fill='#1E3A8A'/><text x='170' y='46' text-anchor='middle' font-size='11' font-weight='bold' fill='#FFF'>50</text>
  <circle cx='105' cy='82' r='15' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/><text x='105' y='86' text-anchor='middle' font-size='10.5' font-weight='bold'>30</text>
  <circle cx='235' cy='82' r='15' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/><text x='235' y='86' text-anchor='middle' font-size='10.5' font-weight='bold'>70</text>
  <circle cx='65' cy='124' r='14' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/><text x='65' y='128' text-anchor='middle' font-size='10' font-weight='bold'>20</text>
  <circle cx='145' cy='124' r='14' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/><text x='145' y='128' text-anchor='middle' font-size='10' font-weight='bold'>40</text>
  <circle cx='275' cy='124' r='14' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/><text x='275' y='128' text-anchor='middle' font-size='10' font-weight='bold'>90</text>
  <text x='170' y='162' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#065F46'>Inorder (LNR): 20, 30, 40, 50, 70, 90 (Always Sorted!)</text>

  <!-- AVL LL Rotation -->
  <line x1='345' y1='25' x2='345' y2='165' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='530' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#991B1B'>AVL Tree LL Unbalance → Single Right Rotation</text>
  <line x1='430' y1='46' x2='395' y2='84' stroke='#DC2626' stroke-width='1.8'/>
  <line x1='395' y1='84' x2='365' y2='122' stroke='#DC2626' stroke-width='1.8'/>
  <circle cx='430' cy='46' r='14' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.8'/><text x='430' y='50' text-anchor='middle' font-size='10' font-weight='bold'>30</text>
  <text x='458' y='48' font-size='8.5' font-weight='bold' fill='#DC2626'>BF=+2</text>
  <circle cx='395' cy='84' r='14' fill='#FEF3C7' stroke='#D97706' stroke-width='1.6'/><text x='395' y='88' text-anchor='middle' font-size='10' font-weight='bold'>20</text>
  <circle cx='365' cy='122' r='14' fill='#FEF3C7' stroke='#D97706' stroke-width='1.6'/><text x='365' y='126' text-anchor='middle' font-size='10' font-weight='bold'>10</text>

  <text x='505' y='88' text-anchor='middle' font-size='12' font-weight='bold' fill='#059669'>⟹</text>
  <text x='505' y='103' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#059669'>Rotate R</text>

  <line x1='610' y1='52' x2='565' y2='98' stroke='#059669' stroke-width='1.8'/>
  <line x1='610' y1='52' x2='655' y2='98' stroke='#059669' stroke-width='1.8'/>
  <circle cx='610' cy='52' r='15' fill='#059669'/><text x='610' y='56' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#FFF'>20</text>
  <circle cx='565' cy='98' r='14' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/><text x='565' y='102' text-anchor='middle' font-size='10' font-weight='bold'>10</text>
  <circle cx='655' cy='98' r='14' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/><text x='655' y='102' text-anchor='middle' font-size='10' font-weight='bold'>30</text>
  <text x='535' y='162' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#0F172A'>Valid Balance Factor BF = Height(L) - Height(R) ∈ {{-1, 0, +1}}</text>
</svg></div>"""


def svg_graph_and_reps() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 155' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='120' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#1E3A8A'>Weighted Graph (4 Vertices, 4 Edges)</text>
  <line x1='70' y1='45' x2='170' y2='45' stroke='#334155' stroke-width='2'/>
  <line x1='70' y1='45' x2='70' y2='120' stroke='#334155' stroke-width='2'/>
  <line x1='170' y1='45' x2='170' y2='120' stroke='#334155' stroke-width='2'/>
  <line x1='70' y1='120' x2='170' y2='45' stroke='#EA580C' stroke-width='2'/>
  <circle cx='70' cy='45' r='14' fill='#1E3A8A'/><text x='70' y='49' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#FFF'>0</text>
  <circle cx='170' cy='45' r='14' fill='#1E3A8A'/><text x='170' y='49' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#FFF'>1</text>
  <circle cx='70' cy='120' r='14' fill='#0F766E'/><text x='70' y='124' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#FFF'>2</text>
  <circle cx='170' cy='120' r='14' fill='#0F766E'/><text x='170' y='124' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#FFF'>3</text>
  <text x='120' y='38' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#1E3A8A'>4</text>
  <text x='56' y='86' font-size='9.5' font-weight='bold' fill='#1E3A8A'>2</text>
  <text x='184' y='86' font-size='9.5' font-weight='bold' fill='#1E3A8A'>3</text>
  <text x='126' y='92' font-size='9.5' font-weight='bold' fill='#EA580C'>1</text>

  <!-- Matrix -->
  <text x='345' y='16' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F172A'>Adj Matrix O(V²)</text>
  <rect x='265' y='28' width='160' height='108' rx='4' fill='#F8FAFC' stroke='#94A3B8'/>
  <text x='345' y='48' text-anchor='middle' font-size='10' font-weight='bold' fill='#1E3A8A'>    0   1   2   3</text>
  <text x='345' y='67' text-anchor='middle' font-size='10'>0 [ 0,  4,  2,  0 ]</text>
  <text x='345' y='85' text-anchor='middle' font-size='10'>1 [ 4,  0,  1,  3 ]</text>
  <text x='345' y='103' text-anchor='middle' font-size='10'>2 [ 2,  1,  0,  0 ]</text>
  <text x='345' y='121' text-anchor='middle' font-size='10'>3 [ 0,  3,  0,  0 ]</text>

  <!-- List -->
  <text x='580' y='16' text-anchor='middle' font-size='11' font-weight='bold' fill='#065F46'>Adj List O(V + E)</text>
  <rect x='465' y='28' width='225' height='108' rx='4' fill='#ECFDF5' stroke='#059669'/>
  <text x='480' y='50' font-size='10' font-weight='bold' fill='#065F46'>0 → (1, wt:4) → (2, wt:2)</text>
  <text x='480' y='72' font-size='10' font-weight='bold' fill='#065F46'>1 → (0, 4) → (2, 1) → (3, 3)</text>
  <text x='480' y='94' font-size='10' font-weight='bold' fill='#065F46'>2 → (0, 2) → (1, 1)</text>
  <text x='480' y='116' font-size='10' font-weight='bold' fill='#065F46'>3 → (1, 3)</text>
  <text x='355' y='149' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#334155'>BFS (Queue) from 0: 0, 1, 2, 3  |  DFS (Stack) from 0: 0, 1, 2, 3</text>
</svg></div>"""


def svg_sorting_quicksort() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 138' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='355' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#0F172A'>Divide &amp; Conquer QuickSort Partitioning (Pivot = 35)</text>
  <rect x='45' y='30' width='48' height='26' fill='#DBEAFE' stroke='#1D4ED8'/><text x='69' y='47' text-anchor='middle' font-size='10.5' font-weight='bold'>50</text>
  <rect x='93' y='30' width='48' height='26' fill='#DBEAFE' stroke='#1D4ED8'/><text x='117' y='47' text-anchor='middle' font-size='10.5' font-weight='bold'>20</text>
  <rect x='141' y='30' width='48' height='26' fill='#DBEAFE' stroke='#1D4ED8'/><text x='165' y='47' text-anchor='middle' font-size='10.5' font-weight='bold'>80</text>
  <rect x='189' y='30' width='48' height='26' fill='#DBEAFE' stroke='#1D4ED8'/><text x='213' y='47' text-anchor='middle' font-size='10.5' font-weight='bold'>10</text>
  <rect x='237' y='30' width='48' height='26' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.8'/><text x='261' y='47' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#991B1B'>35*</text>

  <text x='330' y='47' text-anchor='middle' font-size='12' font-weight='bold' fill='#D97706'>⟹</text>

  <rect x='375' y='30' width='48' height='26' fill='#DCFCE7' stroke='#059669'/><text x='399' y='47' text-anchor='middle' font-size='10.5' font-weight='bold'>20</text>
  <rect x='423' y='30' width='48' height='26' fill='#DCFCE7' stroke='#059669'/><text x='447' y='47' text-anchor='middle' font-size='10.5' font-weight='bold'>10</text>
  <rect x='471' y='30' width='48' height='26' fill='#DC2626' stroke='#991B1B'/><text x='495' y='47' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#FFF'>35</text>
  <rect x='519' y='30' width='48' height='26' fill='#FEF3C7' stroke='#D97706'/><text x='543' y='47' text-anchor='middle' font-size='10.5' font-weight='bold'>50</text>
  <rect x='567' y='30' width='48' height='26' fill='#FEF3C7' stroke='#D97706'/><text x='591' y='47' text-anchor='middle' font-size='10.5' font-weight='bold'>80</text>

  <text x='423' y='74' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#065F46'>All &lt; 35</text>
  <text x='495' y='74' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#DC2626'>Fixed Pos!</text>
  <text x='567' y='74' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#92400E'>All &gt; 35</text>

  <rect x='45' y='92' width='605' height='36' rx='5' fill='#F8FAFC' stroke='#CBD5E1'/>
  <text x='347' y='108' text-anchor='middle' font-size='10' font-weight='bold' fill='#1E3A8A'>Best / Avg Time: O(n log n) [Balanced Splits]   |   Worst Time: O(n²) [Sorted + End Pivot]</text>
  <text x='347' y='122' text-anchor='middle' font-size='9.2' fill='#475569'>Merge Sort splits blindly O(n log n) always (Stable, O(n) space) · QuickSort partitions in-place (Unstable, O(log n) stack)</text>
</svg></div>"""


def svg_p_np_venn() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 700 155' width='660' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='350' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#0F172A'>Complexity Classes Relationship (Assuming P ≠ NP)</text>
  <ellipse cx='235' cy='90' rx='175' ry='55' fill='#EFF6FF' stroke='#1D4ED8' stroke-width='2'/>
  <text x='170' y='52' text-anchor='middle' font-size='11' font-weight='bold' fill='#1E3A8A'>NP (Verifiable in Poly-Time)</text>

  <ellipse cx='160' cy='102' rx='72' ry='31' fill='#DCFCE7' stroke='#059669' stroke-width='1.8'/>
  <text x='160' y='99' text-anchor='middle' font-size='11' font-weight='bold' fill='#065F46'>P</text>
  <text x='160' y='114' text-anchor='middle' font-size='8.5' fill='#065F46'>BFS, Dijkstra, Sort</text>

  <ellipse cx='455' cy='90' rx='185' ry='55' fill='#FFF1F2' stroke='#DC2626' stroke-width='2' fill-opacity='0.65'/>
  <text x='535' y='78' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>NP-Hard</text>
  <text x='535' y='96' text-anchor='middle' font-size='9' fill='#7F1D1D'>Halting Problem, TSP Opt</text>

  <path d='M 340,44 A 175,55 0 0,1 340,136 A 185,55 0 0,1 340,44 Z' fill='#FEF3C7' stroke='#D97706' stroke-width='1.8' fill-opacity='0.85'/>
  <text x='340' y='83' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#92400E'>NP-Complete</text>
  <text x='340' y='98' text-anchor='middle' font-size='8.5' fill='#78350F'>3-SAT, Clique,</text>
  <text x='340' y='110' text-anchor='middle' font-size='8.5' fill='#78350F'>Hamiltonian Cycle</text>
</svg></div>"""


def svg_recursion_stack() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 148' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='175' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#1E3A8A'>Recursion Call Stack: fact(3) = 3 * 2 * 1 = 6</text>
  <rect x='22' y='96' width='122' height='32' rx='4' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.6'/>
  <text x='83' y='116' text-anchor='middle' font-size='10' font-weight='bold'>fact(3): 3 * fact(2)</text>
  <rect x='22' y='60' width='122' height='32' rx='4' fill='#CCFBF1' stroke='#0F766E' stroke-width='1.6'/>
  <text x='83' y='80' text-anchor='middle' font-size='10' font-weight='bold'>fact(2): 2 * fact(1)</text>
  <rect x='22' y='24' width='122' height='32' rx='4' fill='#DCFCE7' stroke='#059669' stroke-width='1.8'/>
  <text x='83' y='44' text-anchor='middle' font-size='10' font-weight='bold' fill='#065F46'>fact(1) = 1 (Base)</text>

  <path d='M 150,112 C 175,95 175,55 150,40' fill='none' stroke='#1D4ED8' stroke-width='1.8'/>
  <polygon points='153,36 146,40 153,45' fill='#1D4ED8'/>
  <text x='178' y='78' font-size='9' font-weight='bold' fill='#1E3A8A'>Push</text>
  <path d='M 218,42 C 242,60 242,95 218,112' fill='none' stroke='#059669' stroke-width='1.8'/>
  <polygon points='222,108 215,113 223,117' fill='#059669'/>
  <text x='246' y='78' font-size='9' font-weight='bold' fill='#065F46'>Unwind: 1→2→6</text>

  <line x1='355' y1='22' x2='355' y2='138' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='535' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#991B1B'>2D Array Row-Major Memory Layout (A[2][3])</text>
  <rect x='380' y='38' width='52' height='34' fill='#DBEAFE' stroke='#1D4ED8'/><text x='406' y='59' text-anchor='middle' font-size='9.5' font-weight='bold'>A[0][0]</text>
  <rect x='432' y='38' width='52' height='34' fill='#DBEAFE' stroke='#1D4ED8'/><text x='458' y='59' text-anchor='middle' font-size='9.5' font-weight='bold'>A[0][1]</text>
  <rect x='484' y='38' width='52' height='34' fill='#DBEAFE' stroke='#1D4ED8'/><text x='510' y='59' text-anchor='middle' font-size='9.5' font-weight='bold'>A[0][2]</text>
  <rect x='536' y='38' width='52' height='34' fill='#FEF3C7' stroke='#D97706'/><text x='562' y='59' text-anchor='middle' font-size='9.5' font-weight='bold'>A[1][0]</text>
  <rect x='588' y='38' width='52' height='34' fill='#FEF3C7' stroke='#D97706'/><text x='614' y='59' text-anchor='middle' font-size='9.5' font-weight='bold'>A[1][1]</text>
  <rect x='640' y='38' width='52' height='34' fill='#FEF3C7' stroke='#D97706'/><text x='666' y='59' text-anchor='middle' font-size='9.5' font-weight='bold'>A[1][2]</text>
  <text x='458' y='90' text-anchor='middle' font-size='9' font-weight='bold' fill='#1E3A8A'>Row 0 Contiguous</text>
  <text x='614' y='90' text-anchor='middle' font-size='9' font-weight='bold' fill='#92400E'>Row 1 Contiguous</text>
  <text x='535' y='118' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#0F172A'>Addr(A[i][j]) = B + w·[(i - Lr)·N + (j - Lc)]</text>
</svg></div>"""


def svg_cpp_diamond_vtable() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 155' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <!-- Diamond Problem -->
  <text x='165' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#1E3A8A'>Diamond Problem Fixed via virtual Base</text>
  <line x1='165' y1='46' x2='95' y2='76' stroke='#059669' stroke-width='1.8'/>
  <line x1='165' y1='46' x2='235' y2='76' stroke='#059669' stroke-width='1.8'/>
  <line x1='95' y1='102' x2='165' y2='128' stroke='#1D4ED8' stroke-width='1.8'/>
  <line x1='235' y1='102' x2='165' y2='128' stroke='#1D4ED8' stroke-width='1.8'/>
  <rect x='125' y='24' width='80' height='24' rx='4' fill='#DCFCE7' stroke='#059669' stroke-width='1.8'/>
  <text x='165' y='40' text-anchor='middle' font-size='10' font-weight='bold' fill='#065F46'>Base (1 Copy)</text>
  <rect x='45' y='74' width='95' height='26' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/>
  <text x='92' y='91' text-anchor='middle' font-size='9' font-weight='bold'>virtual public Base</text>
  <rect x='190' y='74' width='95' height='26' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/>
  <text x='237' y='91' text-anchor='middle' font-size='9' font-weight='bold'>virtual public Base</text>
  <rect x='115' y='124' width='100' height='24' rx='4' fill='#FEF3C7' stroke='#D97706' stroke-width='1.6'/>
  <text x='165' y='140' text-anchor='middle' font-size='10' font-weight='bold' fill='#92400E'>Derived (No Ambiguity)</text>

  <!-- vtable Runtime Dispatch -->
  <line x1='335' y1='22' x2='335' y2='148' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='522' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#991B1B'>Runtime Polymorphism: vptr → vtable Dispatch</text>
  <rect x='355' y='46' width='112' height='54' rx='5' fill='#FFF1F2' stroke='#DC2626' stroke-width='1.6'/>
  <text x='411' y='65' text-anchor='middle' font-size='10' font-weight='bold' fill='#991B1B'>Circle Obj (*s)</text>
  <rect x='365' y='74' width='92' height='20' rx='3' fill='#FFFFFF' stroke='#E11D48'/>
  <text x='411' y='88' text-anchor='middle' font-size='9' font-weight='bold'>hidden vptr</text>

  <line x1='467' y1='84' x2='520' y2='84' stroke='#DC2626' stroke-width='2'/>
  <polygon points='520,79 528,84 520,89' fill='#DC2626'/>

  <rect x='528' y='40' width='162' height='80' rx='5' fill='#EFF6FF' stroke='#1D4ED8' stroke-width='1.8'/>
  <text x='609' y='58' text-anchor='middle' font-size='10' font-weight='bold' fill='#1E3A8A'>Circle vtable</text>
  <line x1='528' y1='64' x2='690' y2='64' stroke='#93C5FD'/>
  <text x='609' y='82' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#065F46'>draw() → Circle::draw()</text>
  <text x='609' y='103' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#5B21B6'>~dtor() → ~Circle()</text>
  <text x='522' y='142' text-anchor='middle' font-size='9' font-weight='bold' fill='#475569'>Late Binding at Runtime when Base pointer calls virtual method!</text>
</svg></div>"""


def svg_heap_and_hashing() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 155' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <!-- Max-Heap -->
  <text x='165' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#1E3A8A'>Max-Heap Tree &amp; 0-Indexed Array Map</text>
  <line x1='165' y1='42' x2='105' y2='78' stroke='#475569' stroke-width='1.8'/>
  <line x1='165' y1='42' x2='225' y2='78' stroke='#475569' stroke-width='1.8'/>
  <line x1='105' y1='78' x2='72' y2='112' stroke='#475569' stroke-width='1.6'/>
  <line x1='105' y1='78' x2='138' y2='112' stroke='#475569' stroke-width='1.6'/>
  <circle cx='165' cy='42' r='15' fill='#1E3A8A'/><text x='165' y='46' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#FFF'>90</text>
  <circle cx='105' cy='78' r='14' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.6'/><text x='105' y='82' text-anchor='middle' font-size='10' font-weight='bold'>70</text>
  <circle cx='225' cy='78' r='14' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.6'/><text x='225' y='82' text-anchor='middle' font-size='10' font-weight='bold'>50</text>
  <circle cx='72' cy='112' r='13' fill='#DCFCE7' stroke='#059669' stroke-width='1.5'/><text x='72' y='116' text-anchor='middle' font-size='9.5' font-weight='bold'>40</text>
  <circle cx='138' cy='112' r='13' fill='#DCFCE7' stroke='#059669' stroke-width='1.5'/><text x='138' y='116' text-anchor='middle' font-size='9.5' font-weight='bold'>20</text>
  <text x='165' y='143' text-anchor='middle' font-size='9' font-weight='bold' fill='#0F172A'>Arr: [90, 70, 50, 40, 20] · Left=2i+1, Right=2i+2, Par=(i-1)/2</text>

  <!-- Hashing Chaining -->
  <line x1='350' y1='22' x2='350' y2='148' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='530' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#991B1B'>Hash Table Chaining (h(k) = k mod 5)</text>
  <rect x='380' y='32' width='50' height='22' fill='#F1F5F9' stroke='#475569'/><text x='405' y='47' text-anchor='middle' font-size='9.5' font-weight='bold'>0</text>
  <rect x='380' y='54' width='50' height='22' fill='#FEF3C7' stroke='#D97706'/><text x='405' y='69' text-anchor='middle' font-size='9.5' font-weight='bold'>1</text>
  <rect x='380' y='76' width='50' height='22' fill='#F1F5F9' stroke='#475569'/><text x='405' y='91' text-anchor='middle' font-size='9.5' font-weight='bold'>2</text>
  <rect x='380' y='98' width='50' height='22' fill='#DCFCE7' stroke='#059669'/><text x='405' y='113' text-anchor='middle' font-size='9.5' font-weight='bold'>3</text>

  <text x='445' y='47' font-size='9.5' fill='#64748B'>→ NULL</text>
  <text x='445' y='69' font-size='9.5' font-weight='bold' fill='#92400E'>→ [11] → [26] → NULL  (Collision Resolved!)</text>
  <text x='445' y='91' font-size='9.5' fill='#64748B'>→ NULL</text>
  <text x='445' y='113' font-size='9.5' font-weight='bold' fill='#065F46'>→ [18] → NULL</text>
  <text x='530' y='143' text-anchor='middle' font-size='9' font-weight='bold' fill='#991B1B'>Open Addressing puts 26 at next free slot ((h+i)%m)</text>
</svg></div>"""


def svg_merge_sort_tree() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 150' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='355' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#0F172A'>Merge Sort Divide &amp; Conquer Recursion Tree (Guaranteed O(n log n), Stable)</text>
  <rect x='255' y='26' width='200' height='22' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/>
  <text x='355' y='41' text-anchor='middle' font-size='10' font-weight='bold'>[ 38, 27, 43, 9 ]</text>

  <line x1='310' y1='48' x2='200' y2='66' stroke='#475569' stroke-width='1.5'/>
  <line x1='400' y1='48' x2='510' y2='66' stroke='#475569' stroke-width='1.5'/>
  <rect x='135' y='66' width='130' height='22' rx='4' fill='#FEF3C7' stroke='#D97706'/>
  <text x='200' y='81' text-anchor='middle' font-size='9.5' font-weight='bold'>Split: [ 38, 27 ]</text>
  <rect x='445' y='66' width='130' height='22' rx='4' fill='#FEF3C7' stroke='#D97706'/>
  <text x='510' y='81' text-anchor='middle' font-size='9.5' font-weight='bold'>Split: [ 43, 9 ]</text>

  <line x1='175' y1='88' x2='145' y2='104' stroke='#059669' stroke-width='1.5'/>
  <line x1='225' y1='88' x2='255' y2='104' stroke='#059669' stroke-width='1.5'/>
  <line x1='485' y1='88' x2='455' y2='104' stroke='#059669' stroke-width='1.5'/>
  <line x1='535' y1='88' x2='565' y2='104' stroke='#059669' stroke-width='1.5'/>

  <rect x='115' y='104' width='60' height='20' rx='3' fill='#DCFCE7' stroke='#059669'/><text x='145' y='118' text-anchor='middle' font-size='9' font-weight='bold'>[27, 38]</text>
  <rect x='225' y='104' width='60' height='20' rx='3' fill='#DCFCE7' stroke='#059669'/><text x='255' y='118' text-anchor='middle' font-size='9' font-weight='bold'>Merge ↑</text>
  <rect x='425' y='104' width='60' height='20' rx='3' fill='#DCFCE7' stroke='#059669'/><text x='455' y='118' text-anchor='middle' font-size='9' font-weight='bold'>[9, 43]</text>
  <rect x='535' y='104' width='60' height='20' rx='3' fill='#DCFCE7' stroke='#059669'/><text x='565' y='118' text-anchor='middle' font-size='9' font-weight='bold'>Merge ↑</text>

  <text x='355' y='142' text-anchor='middle' font-size='10' font-weight='bold' fill='#065F46'>Final Sorted Output: [ 9, 27, 38, 43 ]  (Recurrence: T(n) = 2T(n/2) + Θ(n) → Θ(n log n))</text>
</svg></div>"""


def svg_mst_shortest_path() -> str:
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 148' width='670' xmlns='http://www.w3.org/2000/svg' {FONT}>
  <text x='170' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#1E3A8A'>Dijkstra Edge Relaxation (Greedy SSSP)</text>
  <line x1='70' y1='65' x2='175' y2='40' stroke='#059669' stroke-width='2.4'/>
  <line x1='175' y1='40' x2='270' y2='65' stroke='#059669' stroke-width='2.4'/>
  <line x1='70' y1='65' x2='270' y2='65' stroke='#CBD5E1' stroke-width='1.8' stroke-dasharray='4,3'/>
  <circle cx='70' cy='65' r='14' fill='#1E3A8A'/><text x='70' y='69' text-anchor='middle' font-size='10' font-weight='bold' fill='#FFF'>0</text>
  <circle cx='175' cy='40' r='14' fill='#059669'/><text x='175' y='44' text-anchor='middle' font-size='10' font-weight='bold' fill='#FFF'>2</text>
  <circle cx='270' cy='65' r='14' fill='#059669'/><text x='270' y='69' text-anchor='middle' font-size='10' font-weight='bold' fill='#FFF'>1</text>
  <text x='115' y='44' font-size='9.5' font-weight='bold' fill='#065F46'>wt=2</text>
  <text x='228' y='44' font-size='9.5' font-weight='bold' fill='#065F46'>wt=1</text>
  <text x='170' y='80' text-anchor='middle' font-size='9' fill='#DC2626'>direct wt=4 (relaxed to 2+1=3!)</text>
  <text x='170' y='112' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#0F172A'>if (d[u] + w &lt; d[v]) d[v] = d[u] + w;</text>
  <text x='170' y='132' text-anchor='middle' font-size='8.8' fill='#475569'>Fails on neg edges! Use Bellman-Ford O(VE) for neg weights.</text>

  <line x1='350' y1='22' x2='350' y2='142' stroke='#CBD5E1' stroke-width='1.5' stroke-dasharray='4,3'/>
  <text x='530' y='16' text-anchor='middle' font-size='11.5' font-weight='bold' fill='#991B1B'>Minimum Spanning Tree (Kruskal / Prim = V - 1 Edges)</text>
  <line x1='430' y1='48' x2='530' y2='48' stroke='#CBD5E1' stroke-width='1.6' stroke-dasharray='4,3'/>
  <line x1='430' y1='48' x2='430' y2='106' stroke='#D97706' stroke-width='2.6'/>
  <line x1='430' y1='106' x2='530' y2='48' stroke='#D97706' stroke-width='2.6'/>
  <line x1='530' y1='48' x2='625' y2='82' stroke='#D97706' stroke-width='2.6'/>
  <circle cx='430' cy='48' r='13' fill='#1E3A8A'/><text x='430' y='52' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#FFF'>A</text>
  <circle cx='530' cy='48' r='13' fill='#1E3A8A'/><text x='530' y='52' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#FFF'>B</text>
  <circle cx='430' cy='106' r='13' fill='#0F766E'/><text x='430' y='110' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#FFF'>C</text>
  <circle cx='625' cy='82' r='13' fill='#0F766E'/><text x='625' y='86' text-anchor='middle' font-size='9.5' font-weight='bold' fill='#FFF'>D</text>
  <text x='480' y='41' text-anchor='middle' font-size='8.5' fill='#94A3B8'>wt=9 (skip)</text>
  <text x='413' y='80' font-size='9.5' font-weight='bold' fill='#B45309'>2</text>
  <text x='486' y='84' font-size='9.5' font-weight='bold' fill='#B45309'>1</text>
  <text x='584' y='58' font-size='9.5' font-weight='bold' fill='#B45309'>3</text>
  <text x='530' y='132' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#065F46'>4 Vertices → 3 MST Edges (Min Total Cost = 1+2+3 = 6)</text>
</svg></div>"""
