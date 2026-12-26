"""Cambria Vector SVG Diagrams for Software Engineering (zero backticks inside SVG)."""
from __future__ import annotations


def svg_sdlc_waterfall_and_spiral() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 155' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='155' rx='8' fill='#F8FAFC'/>
  <text x='380' y='16' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>SDLC Waterfall Model vs Boehm's Risk-Driven Spiral &amp; V-Model Pairing</text>
  <!-- Left: Waterfall -->
  <g transform='translate(14,24)'>
    <rect width='238' height='120' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='119' y='15' text-anchor='middle' font-size='9' font-weight='700' fill='#1E3A8A'>Waterfall Model (Sequential)</text>
    <rect x='14' y='24' width='86' height='16' rx='3' fill='#0F294A'/><text x='57' y='35' text-anchor='middle' font-size='7.5' font-weight='700' fill='#FFF'>1. Requirements</text>
    <rect x='46' y='43' width='86' height='16' rx='3' fill='#0369A1'/><text x='89' y='54' text-anchor='middle' font-size='7.5' font-weight='700' fill='#FFF'>2. System Design</text>
    <rect x='78' y='62' width='86' height='16' rx='3' fill='#0D7377'/><text x='121' y='73' text-anchor='middle' font-size='7.5' font-weight='700' fill='#FFF'>3. Coding / Unit</text>
    <rect x='110' y='81' width='86' height='16' rx='3' fill='#7C3AED'/><text x='153' y='92' text-anchor='middle' font-size='7.5' font-weight='700' fill='#FFF'>4. Testing (QA)</text>
    <rect x='142' y='100' width='86' height='16' rx='3' fill='#059669'/><text x='185' y='111' text-anchor='middle' font-size='7.5' font-weight='700' fill='#FFF'>5. Maint &amp; Deploy</text>
  </g>
  <!-- Center: V-Model -->
  <g transform='translate(262,24)'>
    <rect width='238' height='120' rx='6' fill='#F0FDFA' stroke='#0D7377'/>
    <text x='119' y='15' text-anchor='middle' font-size='9' font-weight='700' fill='#065F46'>V-Model (Verify Left = Validate Right)</text>
    <rect x='12' y='26' width='74' height='18' rx='3' fill='#0F294A'/><text x='49' y='38' text-anchor='middle' font-size='7.3' font-weight='700' fill='#FFF'>SRS Reqs</text>
    <rect x='152' y='26' width='74' height='18' rx='3' fill='#059669'/><text x='189' y='38' text-anchor='middle' font-size='7.3' font-weight='700' fill='#FFF'>Acceptance Test</text>
    <line x1='86' y1='35' x2='152' y2='35' stroke='#64748B' stroke-dasharray='3,2' stroke-width='1.2'/>
    <rect x='30' y='50' width='68' height='18' rx='3' fill='#0369A1'/><text x='64' y='62' text-anchor='middle' font-size='7.3' font-weight='700' fill='#FFF'>HLD / Arch</text>
    <rect x='140' y='50' width='68' height='18' rx='3' fill='#0D7377'/><text x='174' y='62' text-anchor='middle' font-size='7.3' font-weight='700' fill='#FFF'>System Test</text>
    <line x1='98' y1='59' x2='140' y2='59' stroke='#64748B' stroke-dasharray='3,2' stroke-width='1.2'/>
    <rect x='48' y='74' width='64' height='18' rx='3' fill='#7C3AED'/><text x='80' y='86' text-anchor='middle' font-size='7.3' font-weight='700' fill='#FFF'>LLD Design</text>
    <rect x='126' y='74' width='64' height='18' rx='3' fill='#D97706'/><text x='158' y='86' text-anchor='middle' font-size='7.3' font-weight='700' fill='#FFF'>Unit &amp; Integ</text>
    <rect x='84' y='97' width='70' height='18' rx='4' fill='#DC2626'/><text x='119' y='109' text-anchor='middle' font-size='7.6' font-weight='700' fill='#FFF'>Coding Base</text>
  </g>
  <!-- Right: Spiral Model -->
  <g transform='translate(510,24)'>
    <rect width='236' height='120' rx='6' fill='#FFFBEB' stroke='#D97706'/>
    <text x='118' y='15' text-anchor='middle' font-size='9' font-weight='700' fill='#92400E'>Spiral Model (4 Risk Quadrants)</text>
    <line x1='118' y1='24' x2='118' y2='106' stroke='#D97706' stroke-width='1.2'/>
    <line x1='20' y1='65' x2='216' y2='65' stroke='#D97706' stroke-width='1.2'/>
    <circle cx='118' cy='65' r='21' fill='none' stroke='#DC2626' stroke-width='1.8' stroke-dasharray='4,2'/>
    <text x='64' y='44' text-anchor='middle' font-size='7.5' font-weight='700' fill='#0F294A'>1. Objectives &amp;</text>
    <text x='64' y='54' text-anchor='middle' font-size='7.2' fill='#334155'>Constraints</text>
    <text x='172' y='44' text-anchor='middle' font-size='7.5' font-weight='700' fill='#B91C1C'>2. RISK ANALYSIS</text>
    <text x='172' y='54' text-anchor='middle' font-size='7.2' fill='#7F1D1D'>+ Prototypes!</text>
    <text x='172' y='83' text-anchor='middle' font-size='7.5' font-weight='700' fill='#059669'>3. Engineering</text>
    <text x='172' y='93' text-anchor='middle' font-size='7.2' fill='#14532D'>Build &amp; Verify</text>
    <text x='64' y='83' text-anchor='middle' font-size='7.5' font-weight='700' fill='#0369A1'>4. Customer Eval</text>
    <text x='64' y='93' text-anchor='middle' font-size='7.2' fill='#1E3A8A'>Next Loop Plan</text>
    <text x='118' y='115' text-anchor='middle' font-size='7.5' font-weight='700' fill='#92400E'>Radius = Cost | Angular = Progress</text>
  </g>
</svg></div>"""


def svg_dfd_and_cohesion_coupling() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 148' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='148' rx='8' fill='#F8FAFC'/>
  <text x='380' y='16' text-anchor='middle' font-size='10.8' font-weight='700' fill='#0F294A'>Level-0 Context DFD Symbols &amp; Modular Design Quality (High Cohesion + Low Coupling)</text>
  <!-- Left: DFD Symbols + Level-0 -->
  <g transform='translate(14,24)'>
    <rect width='360' height='114' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='180' y='15' text-anchor='middle' font-size='8.8' font-weight='700' fill='#1E3A8A'>Level-0 Context DFD (Single Bubble 0 + External Entities)</text>
    <rect x='14' y='40' width='68' height='32' rx='2' fill='#FFFFFF' stroke='#0F294A' stroke-width='1.5'/>
    <text x='48' y='54' text-anchor='middle' font-size='8' font-weight='700' fill='#0F294A'>External</text>
    <text x='48' y='65' text-anchor='middle' font-size='7.2' fill='#334155'>Student</text>
    <line x1='82' y1='56' x2='132' y2='56' stroke='#0369A1' stroke-width='1.8'/>
    <polygon points='132,52 138,56 132,60' fill='#0369A1'/>
    <text x='110' y='48' text-anchor='middle' font-size='7.2' font-weight='700' fill='#0369A1'>Data Flow</text>
    <circle cx='178' cy='56' r='36' fill='#DCFCE7' stroke='#059669' stroke-width='1.8'/>
    <text x='178' y='52' text-anchor='middle' font-size='8.2' font-weight='700' fill='#166534'>0. Process</text>
    <text x='178' y='64' text-anchor='middle' font-size='7.2' fill='#14532D'>LMS Core</text>
    <line x1='214' y1='56' x2='256' y2='56' stroke='#0369A1' stroke-width='1.8'/>
    <line x1='256' y1='42' x2='344' y2='42' stroke='#0F294A' stroke-width='1.6'/>
    <line x1='256' y1='70' x2='344' y2='70' stroke='#0F294A' stroke-width='1.6'/>
    <text x='300' y='60' text-anchor='middle' font-size='8' font-weight='700' fill='#0F294A'>D1 Data Store</text>
    <text x='180' y='105' text-anchor='middle' font-size='7.5' font-weight='700' fill='#B91C1C'>Rule: Data Store must appear at Level-1+ · Control NOT shown on DFDs!</text>
  </g>
  <!-- Right: Cohesion & Coupling Spectrum -->
  <g transform='translate(386,24)'>
    <rect width='360' height='114' rx='6' fill='#F0FDFA' stroke='#0D7377'/>
    <text x='180' y='15' text-anchor='middle' font-size='8.8' font-weight='700' fill='#065F46'>Golden Architecture Rule: Maximize Cohesion, Minimize Coupling</text>
    <rect x='12' y='24' width='336' height='36' rx='4' fill='#FFFFFF' stroke='#059669'/>
    <text x='180' y='37' text-anchor='middle' font-size='8.1' font-weight='700' fill='#059669'>COHESION (Best -&gt; Worst): Functional &gt; Sequential &gt; Communicational</text>
    <text x='180' y='51' text-anchor='middle' font-size='7.8' fill='#334155'>&gt; Procedural &gt; Temporal &gt; Logical &gt; Coincidental (Worst!)</text>
    <rect x='12' y='68' width='336' height='36' rx='4' fill='#FFFFFF' stroke='#DC2626'/>
    <text x='180' y='81' text-anchor='middle' font-size='8.1' font-weight='700' fill='#1D4ED8'>COUPLING (Best -&gt; Worst): Data &gt; Stamp &gt; Control</text>
    <text x='180' y='95' text-anchor='middle' font-size='7.8' fill='#B91C1C'>&gt; External &gt; Common (Global) &gt; Content Coupling (Worst!)</text>
  </g>
</svg></div>"""


def svg_uml_class_usecase() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 140' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='140' rx='8' fill='#F8FAFC'/>
  <text x='380' y='16' text-anchor='middle' font-size='10.8' font-weight='700' fill='#0F294A'>UML 2.0 Use Case Stereotypes &amp; Class Diagram Relationship Notations</text>
  <g transform='translate(14,24)'>
    <rect width='306' height='106' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='153' y='15' text-anchor='middle' font-size='8.6' font-weight='700' fill='#1E3A8A'>Use Case (&lt;&lt;include&gt;&gt; Mandatory vs &lt;&lt;extend&gt;&gt;)</text>
    <circle cx='38' cy='46' r='8' fill='none' stroke='#0F294A' stroke-width='1.5'/>
    <line x1='38' y1='54' x2='38' y2='76' stroke='#0F294A' stroke-width='1.5'/>
    <line x1='26' y1='62' x2='50' y2='62' stroke='#0F294A' stroke-width='1.5'/>
    <line x1='38' y1='76' x2='28' y2='92' stroke='#0F294A' stroke-width='1.5'/>
    <line x1='38' y1='76' x2='48' y2='92' stroke='#0F294A' stroke-width='1.5'/>
    <text x='38' y='101' text-anchor='middle' font-size='7.2' font-weight='700' fill='#0F294A'>Actor</text>
    <ellipse cx='118' cy='60' rx='42' ry='17' fill='#FFFFFF' stroke='#0369A1' stroke-width='1.5'/>
    <text x='118' y='63' text-anchor='middle' font-size='7.8' font-weight='700' fill='#0369A1'>Checkout</text>
    <line x1='52' y1='60' x2='76' y2='60' stroke='#0F294A' stroke-width='1.4'/>
    <ellipse cx='252' cy='38' rx='44' ry='13' fill='#DCFCE7' stroke='#059669' stroke-width='1.4'/>
    <text x='252' y='41' text-anchor='middle' font-size='7.4' font-weight='700' fill='#166534'>Verify Auth</text>
    <ellipse cx='252' cy='86' rx='44' ry='13' fill='#FEF3C7' stroke='#D97706' stroke-width='1.4'/>
    <text x='252' y='89' text-anchor='middle' font-size='7.4' font-weight='700' fill='#92400E'>Apply Coupon</text>
    <line x1='158' y1='52' x2='208' y2='40' stroke='#059669' stroke-dasharray='3,2' stroke-width='1.3'/>
    <text x='180' y='35' text-anchor='middle' font-size='6.5' font-weight='700' fill='#059669'>&lt;&lt;include&gt;&gt;</text>
    <line x1='208' y1='84' x2='158' y2='69' stroke='#D97706' stroke-dasharray='3,2' stroke-width='1.3'/>
    <text x='180' y='92' text-anchor='middle' font-size='6.5' font-weight='700' fill='#B45309'>&lt;&lt;extend&gt;&gt;</text>
  </g>
  <g transform='translate(332,24)'>
    <rect width='414' height='106' rx='6' fill='#FFFFFF' stroke='#CBD5E1'/>
    <text x='207' y='15' text-anchor='middle' font-size='8.6' font-weight='700' fill='#0F294A'>Class Diagram Arrow Keys (Visibility: +Public, -Private, #Protected)</text>
    <text x='22' y='36' font-size='8' font-weight='700' fill='#0F294A'>1. Generalization (Is-A Inheritance):</text>
    <line x1='235' y1='33' x2='310' y2='33' stroke='#0F294A' stroke-width='1.6'/>
    <polygon points='310,27 322,33 310,39' fill='#FFFFFF' stroke='#0F294A' stroke-width='1.5'/>
    <text x='332' y='36' font-size='7.6' fill='#334155'>Hollow Triangle</text>
    <text x='22' y='54' font-size='8' font-weight='700' fill='#0369A1'>2. Aggregation (Weak Has-A · Independent):</text>
    <polygon points='245,51 255,46 265,51 255,56' fill='#FFFFFF' stroke='#0369A1' stroke-width='1.5'/>
    <line x1='265' y1='51' x2='322' y2='51' stroke='#0369A1' stroke-width='1.6'/>
    <text x='332' y='54' font-size='7.6' fill='#334155'>Hollow Diamond</text>
    <text x='22' y='72' font-size='8' font-weight='700' fill='#DC2626'>3. Composition (Strong Owns · Part dies):</text>
    <polygon points='245,69 255,64 265,69 255,74' fill='#DC2626' stroke='#DC2626' stroke-width='1.5'/>
    <line x1='265' y1='69' x2='322' y2='69' stroke='#DC2626' stroke-width='1.6'/>
    <text x='332' y='72' font-size='7.6' fill='#B91C1C'>Filled Diamond</text>
    <text x='22' y='90' font-size='8' font-weight='700' fill='#059669'>4. Dependency (Uses temporarily):</text>
    <line x1='245' y1='87' x2='322' y2='87' stroke='#059669' stroke-dasharray='4,2' stroke-width='1.5'/>
    <text x='332' y='90' font-size='7.6' fill='#166534'>Dashed Open Arrow</text>
  </g>
</svg></div>"""


def svg_testing_and_cfg() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 135' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='135' rx='8' fill='#F8FAFC'/>
  <text x='380' y='15' text-anchor='middle' font-size='10.6' font-weight='700' fill='#0F294A'>Control Flow Graph (McCabe V(G) = E - N + 2P) &amp; Boundary Value Analysis (4n + 1)</text>
  <!-- Left: CFG -->
  <g transform='translate(14,22)'>
    <rect width='360' height='104' rx='6' fill='#F5F3FF' stroke='#7C3AED'/>
    <text x='180' y='14' text-anchor='middle' font-size='8.6' font-weight='700' fill='#5B21B6'>Basis Path CFG Example (N=5, E=6, Predicate P=2 -&gt; V(G)=3)</text>
    <circle cx='50' cy='56' r='12' fill='#0F294A'/><text x='50' y='60' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>1</text>
    <circle cx='120' cy='56' r='12' fill='#DC2626'/><text x='120' y='60' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>2*</text>
    <circle cx='195' cy='35' r='11' fill='#0369A1'/><text x='195' y='39' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>3</text>
    <circle cx='195' cy='78' r='11' fill='#0369A1'/><text x='195' y='82' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>4</text>
    <circle cx='280' cy='56' r='12' fill='#059669'/><text x='280' y='60' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>5</text>
    <line x1='62' y1='56' x2='108' y2='56' stroke='#1E293B' stroke-width='1.5'/>
    <line x1='131' y1='49' x2='184' y2='36' stroke='#1E293B' stroke-width='1.5'/>
    <line x1='131' y1='63' x2='184' y2='76' stroke='#1E293B' stroke-width='1.5'/>
    <line x1='206' y1='36' x2='269' y2='49' stroke='#1E293B' stroke-width='1.5'/>
    <line x1='206' y1='76' x2='269' y2='63' stroke='#1E293B' stroke-width='1.5'/>
    <path d='M 280,68 Q 165,102 50,68' fill='none' stroke='#7C3AED' stroke-width='1.4'/>
    <text x='325' y='52' text-anchor='middle' font-size='7.8' font-weight='700' fill='#5B21B6'>6 - 5 + 2 = 3</text>
    <text x='325' y='65' text-anchor='middle' font-size='7.2' fill='#4C1D95'>3 Basis Paths</text>
  </g>
  <!-- Right: BVA -->
  <g transform='translate(386,22)'>
    <rect width='360' height='104' rx='6' fill='#F0FDF4' stroke='#059669'/>
    <text x='180' y='14' text-anchor='middle' font-size='8.6' font-weight='700' fill='#065F46'>Black-Box Boundary Value Analysis (BVA = 4n + 1 Cases)</text>
    <line x1='24' y1='52' x2='336' y2='52' stroke='#0F294A' stroke-width='2.2'/>
    <circle cx='54' cy='52' r='5' fill='#059669'/><text x='54' y='41' text-anchor='middle' font-size='7.4' font-weight='700' fill='#0F294A'>Min</text>
    <circle cx='96' cy='52' r='5' fill='#0369A1'/><text x='96' y='41' text-anchor='middle' font-size='7.4' font-weight='700' fill='#0369A1'>Min+1</text>
    <circle cx='180' cy='52' r='5' fill='#7C3AED'/><text x='180' y='41' text-anchor='middle' font-size='7.4' font-weight='700' fill='#5B21B6'>Nominal</text>
    <circle cx='264' cy='52' r='5' fill='#0369A1'/><text x='264' y='41' text-anchor='middle' font-size='7.4' font-weight='700' fill='#0369A1'>Max-1</text>
    <circle cx='306' cy='52' r='5' fill='#DC2626'/><text x='306' y='41' text-anchor='middle' font-size='7.4' font-weight='700' fill='#B91C1C'>Max</text>
    <text x='180' y='74' text-anchor='middle' font-size='7.8' font-weight='700' fill='#0F294A'>Standard BVA (5 values/var, fixed nominal) = 4n + 1 tests</text>
    <text x='180' y='88' text-anchor='middle' font-size='7.5' fill='#334155'>Robust BVA adds Min-1 &amp; Max+1 = 6n + 1 | Worst-Case = 5^n</text>
  </g>
</svg></div>"""


def svg_pert_cpm_and_cmm() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 135' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='135' rx='8' fill='#F8FAFC'/>
  <text x='380' y='15' text-anchor='middle' font-size='10.6' font-weight='700' fill='#0F294A'>PERT/CPM Critical Path Network (Slack = 0) &amp; SEI CMM 5 Maturity Levels</text>
  <!-- Left: PERT/CPM -->
  <g transform='translate(14,22)'>
    <rect width='360' height='104' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='180' y='14' text-anchor='middle' font-size='8.5' font-weight='700' fill='#1E3A8A'>CPM Longest Path Determines Min Project Duration</text>
    <circle cx='34' cy='52' r='13' fill='#0F294A'/><text x='34' y='56' text-anchor='middle' font-size='7.5' font-weight='700' fill='#FFF'>S</text>
    <rect x='74' y='24' width='68' height='22' rx='4' fill='#DC2626'/><text x='108' y='38' text-anchor='middle' font-size='7.5' font-weight='700' fill='#FFF'>A (5d) CP</text>
    <rect x='74' y='62' width='68' height='22' rx='4' fill='#FFFFFF' stroke='#0369A1'/><text x='108' y='76' text-anchor='middle' font-size='7.5' font-weight='700' fill='#0369A1'>B (3d) Slk=5</text>
    <rect x='176' y='24' width='68' height='22' rx='4' fill='#DC2626'/><text x='210' y='38' text-anchor='middle' font-size='7.5' font-weight='700' fill='#FFF'>C (6d) CP</text>
    <circle cx='306' cy='52' r='13' fill='#059669'/><text x='306' y='56' text-anchor='middle' font-size='7.5' font-weight='700' fill='#FFF'>End</text>
    <line x1='47' y1='47' x2='74' y2='35' stroke='#DC2626' stroke-width='2'/>
    <line x1='142' y1='35' x2='176' y2='35' stroke='#DC2626' stroke-width='2'/>
    <line x1='244' y1='35' x2='294' y2='47' stroke='#DC2626' stroke-width='2'/>
    <line x1='47' y1='57' x2='74' y2='73' stroke='#0369A1' stroke-width='1.5'/>
    <line x1='142' y1='73' x2='294' y2='57' stroke='#0369A1' stroke-width='1.5'/>
    <text x='180' y='97' text-anchor='middle' font-size='7.5' font-weight='700' fill='#B91C1C'>Critical Path S-&gt;A-&gt;C-&gt;End = 11d | PERT Te = (O + 4M + P) / 6</text>
  </g>
  <!-- Right: CMM Levels -->
  <g transform='translate(386,22)'>
    <rect width='360' height='104' rx='6' fill='#F0FDFA' stroke='#0D7377'/>
    <text x='180' y='14' text-anchor='middle' font-size='8.5' font-weight='700' fill='#065F46'>SEI CMM / CMMI 5 Process Maturity Levels (Memorize Exact Order!)</text>
    <rect x='14' y='74' width='62' height='22' rx='3' fill='#DC2626'/><text x='45' y='88' text-anchor='middle' font-size='7.3' font-weight='700' fill='#FFF'>1. Initial</text>
    <rect x='81' y='62' width='64' height='34' rx='3' fill='#D97706'/><text x='113' y='79' text-anchor='middle' font-size='7.1' font-weight='700' fill='#FFF'>2. Repeatable</text><text x='113' y='90' text-anchor='middle' font-size='6.5' fill='#FEF3C7'>(Managed)</text>
    <rect x='150' y='50' width='62' height='46' rx='3' fill='#0369A1'/><text x='181' y='70' text-anchor='middle' font-size='7.3' font-weight='700' fill='#FFF'>3. Defined</text><text x='181' y='82' text-anchor='middle' font-size='6.5' fill='#E0F2FE'>Org Std</text>
    <rect x='217' y='38' width='64' height='58' rx='3' fill='#7C3AED'/><text x='249' y='62' text-anchor='middle' font-size='7.1' font-weight='700' fill='#FFF'>4. Managed</text><text x='249' y='74' text-anchor='middle' font-size='6.5' fill='#EDE9FE'>Quantitative</text>
    <rect x='286' y='24' width='62' height='72' rx='3' fill='#059669'/><text x='317' y='54' text-anchor='middle' font-size='7.1' font-weight='700' fill='#FFF'>5. Optimizing</text><text x='317' y='66' text-anchor='middle' font-size='6.5' fill='#DCFCE7'>Continuous</text>
  </g>
</svg></div>"""


def svg_scrum_and_devops() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 120' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='120' rx='8' fill='#F8FAFC'/>
  <text x='380' y='15' text-anchor='middle' font-size='10.4' font-weight='700' fill='#0F294A'>Agile Scrum Sprint Cycle &amp; Modern DevOps Continuous Integration / Delivery (CI/CD)</text>
  <g transform='translate(14,22)'>
    <rect width='360' height='88' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='180' y='14' text-anchor='middle' font-size='8.4' font-weight='700' fill='#1E3A8A'>Scrum Framework (PO, Scrum Master, Dev Team)</text>
    <rect x='12' y='26' width='66' height='36' rx='4' fill='#0F294A'/><text x='45' y='42' text-anchor='middle' font-size='7.1' font-weight='700' fill='#FFF'>Product</text><text x='45' y='52' text-anchor='middle' font-size='7.1' font-weight='700' fill='#BAE6FD'>Backlog</text>
    <line x1='78' y1='44' x2='96' y2='44' stroke='#0369A1' stroke-width='1.8'/>
    <rect x='96' y='26' width='66' height='36' rx='4' fill='#0369A1'/><text x='129' y='42' text-anchor='middle' font-size='7.1' font-weight='700' fill='#FFF'>Sprint</text><text x='129' y='52' text-anchor='middle' font-size='7.1' font-weight='700' fill='#E0F2FE'>Backlog</text>
    <line x1='162' y1='44' x2='180' y2='44' stroke='#059669' stroke-width='1.8'/>
    <rect x='180' y='24' width='88' height='40' rx='6' fill='#DCFCE7' stroke='#059669' stroke-width='1.6'/>
    <text x='224' y='41' text-anchor='middle' font-size='7.8' font-weight='700' fill='#166534'>1–4 Wk Sprint</text>
    <text x='224' y='53' text-anchor='middle' font-size='6.8' fill='#14532D'>15m Daily Scrum</text>
    <line x1='268' y1='44' x2='284' y2='44' stroke='#7C3AED' stroke-width='1.8'/>
    <rect x='284' y='26' width='64' height='36' rx='4' fill='#7C3AED'/><text x='316' y='42' text-anchor='middle' font-size='7.1' font-weight='700' fill='#FFF'>Shippable</text><text x='316' y='52' text-anchor='middle' font-size='7.1' font-weight='700' fill='#EDE9FE'>Increment</text>
    <text x='180' y='79' text-anchor='middle' font-size='7.3' font-weight='700' fill='#1E3A8A'>Events: Sprint Planning -&gt; Daily Standup -&gt; Sprint Review (Product) -&gt; Retro (Process)</text>
  </g>
  <g transform='translate(386,22)'>
    <rect width='360' height='88' rx='6' fill='#F0FDFA' stroke='#0D7377'/>
    <text x='180' y='14' text-anchor='middle' font-size='8.4' font-weight='700' fill='#065F46'>DevOps Continuous Integration &amp; Deployment (CI / CD)</text>
    <rect x='14' y='30' width='52' height='28' rx='4' fill='#0F294A'/><text x='40' y='47' text-anchor='middle' font-size='7.4' font-weight='700' fill='#FFF'>Plan/Code</text>
    <rect x='76' y='30' width='48' height='28' rx='4' fill='#0369A1'/><text x='100' y='47' text-anchor='middle' font-size='7.4' font-weight='700' fill='#FFF'>CI Build</text>
    <rect x='134' y='30' width='52' height='28' rx='4' fill='#D97706'/><text x='160' y='47' text-anchor='middle' font-size='7.4' font-weight='700' fill='#FFF'>Auto Test</text>
    <rect x='196' y='30' width='68' height='28' rx='4' fill='#059669'/><text x='230' y='47' text-anchor='middle' font-size='7.4' font-weight='700' fill='#FFF'>CD Deploy</text>
    <rect x='274' y='30' width='72' height='28' rx='4' fill='#7C3AED'/><text x='310' y='47' text-anchor='middle' font-size='7.4' font-weight='700' fill='#FFF'>Monitor/Ops</text>
    <text x='180' y='78' text-anchor='middle' font-size='7.3' font-weight='700' fill='#065F46'>Git VCS + Automated TDD Pipelines Bridge Dev &amp; Operations Seamlessly</text>
  </g>
</svg></div>"""
