"""All 22 Required DBMS Visual SVG Diagrams (Pure Cambria, Dual-Panel Builders for High Clarity)."""
from __future__ import annotations

F = "font-family='Cambria, Georgia, serif'"


def svg_3schema_and_3tier() -> str:
    """1. Three-Schema ANSI-SPARC Architecture & 2. Three-Tier Client-Server Architecture."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 165' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>1. ANSI-SPARC Three-Schema Architecture</text>
  <rect x='14' y='24' width='100' height='26' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/><text x='64' y='40' text-anchor='middle' font-size='8.5' font-weight='bold'>View 1 (Student)</text>
  <rect x='124' y='24' width='100' height='26' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/><text x='174' y='40' text-anchor='middle' font-size='8.5' font-weight='bold'>View 2 (Faculty)</text>
  <rect x='234' y='24' width='100' height='26' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/><text x='284' y='40' text-anchor='middle' font-size='8.5' font-weight='bold'>External Level</text>
  <line x1='174' y1='50' x2='174' y2='68' stroke='#15803D' stroke-width='1.8'/>
  <text x='255' y='63' font-size='7.6' font-weight='bold' fill='#15803D'>Logical Data Indep.</text>
  <rect x='30' y='68' width='288' height='30' rx='5' fill='#DCFCE7' stroke='#15803D' stroke-width='1.5'/>
  <text x='174' y='87' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#065F46'>Conceptual Schema (Tables, Keys, Constraints)</text>
  <line x1='174' y1='98' x2='174' y2='116' stroke='#B45309' stroke-width='1.8'/>
  <text x='255' y='111' font-size='7.6' font-weight='bold' fill='#B45309'>Physical Data Indep.</text>
  <rect x='30' y='116' width='288' height='30' rx='5' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/>
  <text x='174' y='135' text-anchor='middle' font-size='9.2' font-weight='bold' fill='#92400E'>Internal Schema (Files, B+ Tree Indexes, Pages)</text>

  <line x1='346' y1='12' x2='346' y2='156' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='528' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#065F46'>2. Three-Tier Web Application Architecture</text>
  <rect x='370' y='26' width='316' height='30' rx='5' fill='#EFF6FF' stroke='#1D4ED8'/>
  <text x='528' y='44' text-anchor='middle' font-size='9' font-weight='bold' fill='#1E3A8A'>Presentation Tier (Browser / Mobile UI)</text>
  <line x1='528' y1='56' x2='528' y2='70' stroke='#0F294A' stroke-width='1.8'/>
  <rect x='370' y='70' width='316' height='34' rx='5' fill='#065F46'/>
  <text x='528' y='86' text-anchor='middle' font-size='9' font-weight='bold' fill='#FFF'>Application / Business Logic Tier (Web/API Server)</text>
  <text x='528' y='98' text-anchor='middle' font-size='7.4' fill='#A7F3D0'>Auth, Validation, Connection Pooling (No direct client SQL!)</text>
  <line x1='528' y1='104' x2='528' y2='118' stroke='#0F294A' stroke-width='1.8'/>
  <rect x='370' y='118' width='316' height='32' rx='5' fill='#0F294A'/>
  <text x='528' y='138' text-anchor='middle' font-size='9' font-weight='bold' fill='#FFF'>Database Tier (DBMS Server: MySQL / PostgreSQL / Oracle)</text>
</svg></div>"""


def svg_data_models_and_er() -> str:
    """3. Hierarchical vs Network Model & 4. ER / EER Diagram Symbols & Schema."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 172' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='150' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>3. Hierarchical (1:N Tree) vs Network (M:N Graph)</text>
  <rect x='14' y='24' width='134' height='140' rx='5' fill='#FFFBEB' stroke='#D97706'/>
  <text x='81' y='38' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#92400E'>Hierarchical (Tree)</text>
  <rect x='51' y='48' width='60' height='20' rx='3' fill='#D97706'/><text x='81' y='61' text-anchor='middle' font-size='8' font-weight='bold' fill='#FFF'>College</text>
  <line x1='81' y1='68' x2='48' y2='88' stroke='#475569'/><line x1='81' y1='68' x2='114' y2='88' stroke='#475569'/>
  <rect x='22' y='88' width='52' height='18' fill='#FFF' stroke='#D97706'/><text x='48' y='100' text-anchor='middle' font-size='7.8'>Dept A</text>
  <rect x='88' y='88' width='52' height='18' fill='#FFF' stroke='#D97706'/><text x='114' y='100' text-anchor='middle' font-size='7.8'>Dept B</text>
  <text x='81' y='125' text-anchor='middle' font-size='7.6'>1 Parent -&gt; N Children</text>
  <text x='81' y='138' text-anchor='middle' font-size='7.6'>Fast 1:N, poor M:N!</text>

  <rect x='156' y='24' width='136' height='140' rx='5' fill='#EFF6FF' stroke='#1D4ED8'/>
  <text x='224' y='38' text-anchor='middle' font-size='8.8' font-weight='bold' fill='#1E3A8A'>Network (CODASYL)</text>
  <rect x='166' y='48' width='48' height='18' fill='#1D4ED8'/><text x='190' y='60' text-anchor='middle' font-size='7.8' fill='#FFF'>Store 1</text>
  <rect x='234' y='48' width='48' height='18' fill='#1D4ED8'/><text x='258' y='60' text-anchor='middle' font-size='7.8' fill='#FFF'>Store 2</text>
  <rect x='198' y='92' width='52' height='18' fill='#DBEAFE' stroke='#1D4ED8'/><text x='224' y='104' text-anchor='middle' font-size='7.8' font-weight='bold'>Order X</text>
  <line x1='190' y1='66' x2='220' y2='92' stroke='#1D4ED8'/><line x1='258' y1='66' x2='228' y2='92' stroke='#1D4ED8'/>
  <text x='224' y='128' text-anchor='middle' font-size='7.6'>Many Parents (M:N Graph)</text>
  <text x='224' y='141' text-anchor='middle' font-size='7.6'>Complex pointer navigation</text>

  <line x1='304' y1='12' x2='304' y2='166' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='506' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#065F46'>4–5. Complete ER &amp; EER Notation (College Example)</text>
  <!-- Strong Entity Student -->
  <rect x='320' y='42' width='78' height='26' fill='#DCFCE7' stroke='#15803D' stroke-width='1.8'/>
  <text x='359' y='59' text-anchor='middle' font-size='8.8' font-weight='bold'>STUDENT</text>
  <!-- Key Attribute + Multivalued + Derived -->
  <ellipse cx='359' cy='102' rx='38' ry='12' fill='#FFF' stroke='#0F294A'/><text x='359' y='105' text-anchor='middle' font-size='7.8' text-decoration='underline' font-weight='bold'>Roll_No</text>
  <line x1='359' y1='68' x2='359' y2='90' stroke='#475569'/>
  <ellipse cx='359' cy='140' rx='38' ry='12' fill='#FFF' stroke='#7E22CE' stroke-dasharray='3,2'/><text x='359' y='143' text-anchor='middle' font-size='7.8'>Age (Derived)</text>
  <!-- Diamond Enrolls -->
  <polygon points='475,38 518,55 475,72 432,55' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/>
  <text x='475' y='58' text-anchor='middle' font-size='8' font-weight='bold'>Enrolls (M:N)</text>
  <line x1='398' y1='55' x2='432' y2='55' stroke='#0F294A' stroke-width='2.2'/>
  <!-- Total Participation double line -->
  <rect x='552' y='42' width='78' height='26' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.8'/>
  <text x='591' y='59' text-anchor='middle' font-size='8.8' font-weight='bold'>COURSE</text>
  <line x1='518' y1='52' x2='552' y2='52' stroke='#0F294A'/><line x1='518' y1='57' x2='552' y2='57' stroke='#0F294A'/>
  <text x='535' y='48' text-anchor='middle' font-size='7'>Total</text>
  <!-- Weak Entity Section -->
  <rect x='549' y='100' width='84' height='28' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.4'/>
  <rect x='553' y='104' width='76' height='20' fill='none' stroke='#DC2626'/>
  <text x='591' y='117' text-anchor='middle' font-size='8' font-weight='bold' fill='#991B1B'>SECTION (Weak)</text>
  <line x1='591' y1='68' x2='591' y2='100' stroke='#DC2626' stroke-width='1.6'/>
  <text x='525' y='158' text-anchor='middle' font-size='7.8' font-weight='bold' fill='#0F294A'>Weak Entity = Double Rect · Multivalued = Double Oval · EER Is-A = Triangle (Gen/Spec)</text>
</svg></div>"""


def svg_rel_norm_and_txn() -> str:
    """6. Normalization Ladder (1NF->BCNF) & 7. Transaction 5-State Diagram."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 162' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>6. Complete Normalization Ladder (1NF → 5NF)</text>
  <rect x='14' y='24' width='318' height='22' rx='4' fill='#EFF6FF' stroke='#1D4ED8'/><text x='173' y='38' text-anchor='middle' font-size='8.3'><tspan font-weight='bold'>1NF:</tspan> Atomic values only (NO multivalued / nested cells)</text>
  <rect x='14' y='49' width='318' height='22' rx='4' fill='#DCFCE7' stroke='#15803D'/><text x='173' y='63' text-anchor='middle' font-size='8.3'><tspan font-weight='bold'>2NF:</tspan> 1NF + ZERO Partial Dependency (Non-prime on part of CK)</text>
  <rect x='14' y='74' width='318' height='22' rx='4' fill='#FEF3C7' stroke='#D97706'/><text x='173' y='88' text-anchor='middle' font-size='8.3'><tspan font-weight='bold'>3NF:</tspan> 2NF + ZERO Transitive Dep (LHS=SK or RHS=Prime)</text>
  <rect x='14' y='99' width='318' height='22' rx='4' fill='#FEE2E2' stroke='#DC2626'/><text x='173' y='113' text-anchor='middle' font-size='8.3'><tspan font-weight='bold'>BCNF:</tspan> Every non-trivial X→Y requires X = Super Key!</text>
  <rect x='14' y='124' width='318' height='22' rx='4' fill='#FAF5FF' stroke='#7E22CE'/><text x='173' y='138' text-anchor='middle' font-size='8.1'><tspan font-weight='bold'>4NF:</tspan> No MVD (X→→Y) | <tspan font-weight='bold'>5NF:</tspan> No Join Dependency</text>

  <line x1='344' y1='12' x2='344' y2='152' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='528' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>7. Transaction 5-State Lifecycle Diagram</text>
  <rect x='360' y='52' width='64' height='28' rx='12' fill='#DBEAFE' stroke='#1D4ED8' stroke-width='1.5'/><text x='392' y='69' text-anchor='middle' font-size='8.5' font-weight='bold'>Active</text>
  <rect x='464' y='34' width='90' height='26' rx='10' fill='#FEF3C7' stroke='#D97706' stroke-width='1.5'/><text x='509' y='50' text-anchor='middle' font-size='8' font-weight='bold'>Part. Committed</text>
  <rect x='600' y='34' width='90' height='26' rx='10' fill='#DCFCE7' stroke='#15803D' stroke-width='1.8'/><text x='645' y='50' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#065F46'>Committed</text>
  <rect x='464' y='100' width='90' height='26' rx='10' fill='#FEE2E2' stroke='#DC2626' stroke-width='1.5'/><text x='509' y='116' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#991B1B'>Failed</text>
  <rect x='600' y='100' width='90' height='26' rx='10' fill='#F1F5F9' stroke='#475569' stroke-width='1.5'/><text x='645' y='116' text-anchor='middle' font-size='8.5' font-weight='bold'>Aborted</text>
  <line x1='424' y1='60' x2='464' y2='47' stroke='#15803D' stroke-width='1.5'/>
  <line x1='554' y1='47' x2='600' y2='47' stroke='#15803D' stroke-width='1.8'/>
  <line x1='424' y1='72' x2='464' y2='110' stroke='#DC2626' stroke-width='1.5'/>
  <line x1='509' y1='60' x2='509' y2='100' stroke='#DC2626' stroke-width='1.4'/>
  <line x1='554' y1='113' x2='600' y2='113' stroke='#475569' stroke-width='1.6'/>
  <text x='528' y='148' text-anchor='middle' font-size='8' font-weight='bold' fill='#0F294A'>Terminated State follows either Committed (permanent) or Aborted (rolled back)</text>
</svg></div>"""


def svg_precedence_waitfor_2pl() -> str:
    """8. Precedence Graph, 9. Wait-For Deadlock Graph & 10. Two-Phase Locking (2PL)."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 154' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='115' y='15' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#0F294A'>8. Precedence Graph</text>
  <rect x='14' y='24' width='202' height='120' rx='5' fill='#ECFDF5' stroke='#15803D'/>
  <circle cx='56' cy='62' r='13' fill='#DBEAFE' stroke='#1D4ED8'/><text x='56' y='66' text-anchor='middle' font-size='8.5' font-weight='bold'>T1</text>
  <circle cx='116' cy='62' r='13' fill='#DBEAFE' stroke='#1D4ED8'/><text x='116' y='66' text-anchor='middle' font-size='8.5' font-weight='bold'>T2</text>
  <circle cx='176' cy='62' r='13' fill='#DBEAFE' stroke='#1D4ED8'/><text x='176' y='66' text-anchor='middle' font-size='8.5' font-weight='bold'>T3</text>
  <line x1='69' y1='62' x2='103' y2='62' stroke='#15803D' stroke-width='1.8'/><polygon points='103,62 96,58 96,66' fill='#15803D'/>
  <line x1='129' y1='62' x2='163' y2='62' stroke='#15803D' stroke-width='1.8'/><polygon points='163,62 156,58 156,66' fill='#15803D'/>
  <text x='115' y='100' text-anchor='middle' font-size='8' font-weight='bold' fill='#065F46'>DAG (No Cycle) =&gt; Conflict</text>
  <text x='115' y='113' text-anchor='middle' font-size='8' font-weight='bold' fill='#065F46'>Serializable (T1 -&gt; T2 -&gt; T3)!</text>
  <text x='115' y='132' text-anchor='middle' font-size='7.5'>Cycle =&gt; NOT Conflict Serializable</text>

  <line x1='228' y1='12' x2='228' y2='146' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='338' y='15' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#991B1B'>9. Wait-For Graph</text>
  <rect x='240' y='24' width='196' height='120' rx='5' fill='#FFF1F2' stroke='#DC2626'/>
  <circle cx='288' cy='62' r='13' fill='#FEE2E2' stroke='#DC2626'/><text x='288' y='66' text-anchor='middle' font-size='8.5' font-weight='bold'>T1</text>
  <circle cx='388' cy='62' r='13' fill='#FEE2E2' stroke='#DC2626'/><text x='388' y='66' text-anchor='middle' font-size='8.5' font-weight='bold'>T2</text>
  <path d='M 301 56 Q 338 35 375 56' fill='none' stroke='#DC2626' stroke-width='1.8'/>
  <path d='M 375 68 Q 338 90 301 68' fill='none' stroke='#DC2626' stroke-width='1.8'/>
  <text x='338' y='108' text-anchor='middle' font-size='8' font-weight='bold' fill='#991B1B'>Cycle T1 -&gt; T2 -&gt; T1 =&gt; DEADLOCK!</text>
  <text x='338' y='124' text-anchor='middle' font-size='7.5'>Break via Wait-Die / Wound-Wait</text>

  <line x1='448' y1='12' x2='448' y2='146' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='578' y='15' text-anchor='middle' font-size='10.5' font-weight='bold' fill='#7E22CE'>10. Two-Phase Locking (2PL)</text>
  <rect x='460' y='24' width='236' height='120' rx='5' fill='#FAF5FF' stroke='#7E22CE'/>
  <line x1='476' y1='112' x2='680' y2='112' stroke='#475569'/>
  <polyline points='486,112 578,42 666,112' fill='none' stroke='#7E22CE' stroke-width='2.2'/>
  <line x1='578' y1='42' x2='578' y2='112' stroke='#DC2626' stroke-dasharray='3,2'/>
  <text x='530' y='66' text-anchor='middle' font-size='7.8' font-weight='bold' fill='#1D4ED8'>Growing</text>
  <text x='530' y='77' text-anchor='middle' font-size='7.2'>Acquire Locks</text>
  <text x='630' y='66' text-anchor='middle' font-size='7.8' font-weight='bold' fill='#DC2626'>Shrinking</text>
  <text x='630' y='77' text-anchor='middle' font-size='7.2'>Release Only</text>
  <text x='578' y='37' text-anchor='middle' font-size='7.6' font-weight='bold' fill='#065F46'>Lock Point (Serial Order!)</text>
  <text x='578' y='132' text-anchor='middle' font-size='7.5'>Strict 2PL holds X-locks until Commit (Cascadeless!)</text>
</svg></div>"""


def svg_btree_and_extendible_hashing() -> str:
    """11. B-Tree vs B+ Tree Structure & 12. Extendible Hashing (Global/Local Depth)."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 165' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>11. B+ Tree Structure (Data Pointers ONLY at Leaves!)</text>
  <rect x='128' y='26' width='88' height='22' rx='3' fill='#0F294A'/><text x='172' y='40' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#FFF'>Root [ 30 ]</text>
  <line x1='150' y1='48' x2='92' y2='70' stroke='#475569'/><line x1='194' y1='48' x2='252' y2='70' stroke='#475569'/>
  <rect x='46' y='70' width='92' height='20' rx='3' fill='#DBEAFE' stroke='#1D4ED8'/><text x='92' y='83' text-anchor='middle' font-size='8' font-weight='bold'>[ 10 | 20 ]</text>
  <rect x='206' y='70' width='92' height='20' rx='3' fill='#DBEAFE' stroke='#1D4ED8'/><text x='252' y='83' text-anchor='middle' font-size='8' font-weight='bold'>[ 40 | 50 ]</text>
  <!-- Linked leaves -->
  <rect x='18' y='112' width='86' height='22' rx='3' fill='#DCFCE7' stroke='#15803D'/><text x='61' y='126' text-anchor='middle' font-size='7.8' font-weight='bold'>5, 10</text>
  <rect x='114' y='112' width='86' height='22' rx='3' fill='#DCFCE7' stroke='#15803D'/><text x='157' y='126' text-anchor='middle' font-size='7.8' font-weight='bold'>15, 20, 25</text>
  <rect x='210' y='112' width='112' height='22' rx='3' fill='#DCFCE7' stroke='#15803D'/><text x='266' y='126' text-anchor='middle' font-size='7.8' font-weight='bold'>30, 40 -&gt; 50, 60</text>
  <line x1='104' y1='123' x2='114' y2='123' stroke='#DC2626' stroke-width='2'/><line x1='200' y1='123' x2='210' y2='123' stroke='#DC2626' stroke-width='2'/>
  <text x='172' y='152' text-anchor='middle' font-size='7.8' font-weight='bold' fill='#065F46'>Sequential Leaf Linked List gives O(1) fast Range Queries (WHERE x BETWEEN a AND b)</text>

  <line x1='346' y1='12' x2='346' y2='158' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='528' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#7E22CE'>12. Extendible Hashing (Global d=2, Local d')</text>
  <rect x='368' y='28' width='112' height='22' fill='#7E22CE'/><text x='424' y='42' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#FFF'>Directory (GD = 2)</text>
  <rect x='368' y='52' width='112' height='20' fill='#FAF5FF' stroke='#7E22CE'/><text x='424' y='65' text-anchor='middle' font-size='8' font-weight='bold'>00  ---&gt;</text>
  <rect x='368' y='72' width='112' height='20' fill='#FAF5FF' stroke='#7E22CE'/><text x='424' y='85' text-anchor='middle' font-size='8' font-weight='bold'>01  ---&gt;</text>
  <rect x='368' y='92' width='112' height='20' fill='#FAF5FF' stroke='#7E22CE'/><text x='424' y='105' text-anchor='middle' font-size='8' font-weight='bold'>10  ---&gt;</text>
  <rect x='368' y='112' width='112' height='20' fill='#FAF5FF' stroke='#7E22CE'/><text x='424' y='125' text-anchor='middle' font-size='8' font-weight='bold'>11  ---&gt;</text>
  <rect x='528' y='44' width='160' height='28' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/><text x='608' y='61' text-anchor='middle' font-size='8' font-weight='bold'>B0 [00, 01] (LD = 1)</text>
  <rect x='528' y='78' width='160' height='26' rx='4' fill='#DCFCE7' stroke='#15803D'/><text x='608' y='94' text-anchor='middle' font-size='8' font-weight='bold'>B1 [10] (LD = 2)</text>
  <rect x='528' y='108' width='160' height='26' rx='4' fill='#FEF3C7' stroke='#D97706'/><text x='608' y='124' text-anchor='middle' font-size='8' font-weight='bold'>B2 [11] (LD = 2)</text>
  <line x1='480' y1='62' x2='528' y2='58' stroke='#1D4ED8'/><line x1='480' y1='82' x2='528' y2='62' stroke='#1D4ED8'/>
  <line x1='480' y1='102' x2='528' y2='91' stroke='#15803D'/><line x1='480' y1='122' x2='528' y2='121' stroke='#D97706'/>
  <text x='528' y='152' text-anchor='middle' font-size='7.8'>Directory size = 2^GD | Overflow w/ LD == GD doubles directory!</text>
</svg></div>"""


def svg_query_and_warehouse() -> str:
    """13. Query Processing & Selection Pushdown Tree & 14. Star vs Snowflake Data Warehouse."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 156' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>13. Query Processing &amp; Heuristic Selection Pushdown</text>
  <rect x='14' y='26' width='90' height='28' rx='4' fill='#DBEAFE' stroke='#1D4ED8'/><text x='59' y='43' text-anchor='middle' font-size='8' font-weight='bold'>SQL Parser</text>
  <rect x='124' y='26' width='95' height='28' rx='4' fill='#FEF3C7' stroke='#D97706'/><text x='171' y='43' text-anchor='middle' font-size='8' font-weight='bold'>RA Optimizer</text>
  <rect x='238' y='26' width='92' height='28' rx='4' fill='#DCFCE7' stroke='#15803D'/><text x='284' y='43' text-anchor='middle' font-size='8' font-weight='bold'>Eval Engine</text>
  <line x1='104' y1='40' x2='124' y2='40' stroke='#0F294A' stroke-width='1.5'/><line x1='219' y1='40' x2='238' y2='40' stroke='#0F294A' stroke-width='1.5'/>
  <rect x='14' y='68' width='316' height='78' rx='5' fill='#F8FAFC' stroke='#065F46'/>
  <text x='172' y='84' text-anchor='middle' font-size='8.6' font-weight='bold' fill='#065F46'>Rule: Push Selection (σ) &amp; Projection (π) BEFORE Join (⋈)!</text>
  <text x='172' y='102' text-anchor='middle' font-size='8'>Naive: Join 1M × 100k rows first, THEN filter Dept='CSE' (Huge I/O!)</text>
  <text x='172' y='118' text-anchor='middle' font-size='8' font-weight='bold' fill='#1D4ED8'>Optimized Tree: Filter σ_Dept='CSE'(EMP) &amp; project columns FIRST, then Join!</text>
  <text x='172' y='134' text-anchor='middle' font-size='7.6'>Dramatically shrinks intermediate relation tuples and Disk Block I/O!</text>

  <line x1='344' y1='12' x2='344' y2='148' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='528' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#991B1B'>14. Data Warehouse: Star vs Snowflake Schema</text>
  <rect x='480' y='68' width='94' height='30' rx='4' fill='#0F294A'/><text x='527' y='86' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#FFF'>FACT_SALES</text>
  <rect x='362' y='30' width='78' height='22' rx='3' fill='#FEF3C7' stroke='#D97706'/><text x='401' y='44' text-anchor='middle' font-size='7.8' font-weight='bold'>Dim_Time</text>
  <rect x='614' y='30' width='80' height='22' rx='3' fill='#FEF3C7' stroke='#D97706'/><text x='654' y='44' text-anchor='middle' font-size='7.8' font-weight='bold'>Dim_Store</text>
  <rect x='362' y='112' width='78' height='22' rx='3' fill='#FEF3C7' stroke='#D97706'/><text x='401' y='126' text-anchor='middle' font-size='7.8' font-weight='bold'>Dim_Product</text>
  <rect x='614' y='112' width='80' height='22' rx='3' fill='#FEE2E2' stroke='#DC2626'/><text x='654' y='126' text-anchor='middle' font-size='7.6' font-weight='bold'>Sub_Category</text>
  <line x1='440' y1='44' x2='485' y2='70' stroke='#D97706'/><line x1='614' y1='44' x2='568' y2='70' stroke='#D97706'/>
  <line x1='440' y1='116' x2='485' y2='96' stroke='#D97706'/><line x1='574' y1='92' x2='614' y2='118' stroke='#DC2626' stroke-dasharray='3,2'/>
  <text x='528' y='146' text-anchor='middle' font-size='7.6' font-weight='bold'>Star = Denormalized 1-hop Joins (Fast) · Snowflake = Normalized Dimensions</text>
</svg></div>"""
