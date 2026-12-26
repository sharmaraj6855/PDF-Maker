"""Clean Cambria SVG Visual Diagrams for BPSC TRE 4.0 SQL Study Suite."""
from __future__ import annotations

F = "font-family='Cambria, Georgia, serif'"


def svg_sql_joins_venn() -> str:
    """All Major SQL Joins Visual Venn & Output Comparison."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 154' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='355' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>SQL Joins Architecture: INNER, LEFT, RIGHT, FULL, CROSS, SEMI &amp; ANTI Joins</text>
  <!-- INNER -->
  <rect x='12' y='24' width='128' height='120' rx='5' fill='#F8FAFC' stroke='#CBD5E1'/>
  <circle cx='60' cy='72' r='26' fill='none' stroke='#1D4ED8' stroke-width='1.8'/>
  <circle cx='92' cy='72' r='26' fill='none' stroke='#15803D' stroke-width='1.8'/>
  <ellipse cx='76' cy='72' rx='10' ry='20' fill='#93C5FD' opacity='0.85'/>
  <text x='76' y='114' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#0F294A'>INNER JOIN</text>
  <text x='76' y='128' text-anchor='middle' font-size='7.4'>Matching rows in BOTH</text>
  <!-- LEFT -->
  <rect x='150' y='24' width='128' height='120' rx='5' fill='#F8FAFC' stroke='#CBD5E1'/>
  <circle cx='198' cy='72' r='26' fill='#BBF7D0' stroke='#15803D' stroke-width='1.8'/>
  <circle cx='230' cy='72' r='26' fill='none' stroke='#1D4ED8' stroke-width='1.8'/>
  <text x='214' y='114' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#065F46'>LEFT JOIN</text>
  <text x='214' y='128' text-anchor='middle' font-size='7.4'>All Left + NULL right</text>
  <!-- RIGHT -->
  <rect x='288' y='24' width='128' height='120' rx='5' fill='#F8FAFC' stroke='#CBD5E1'/>
  <circle cx='336' cy='72' r='26' fill='none' stroke='#15803D' stroke-width='1.8'/>
  <circle cx='368' cy='72' r='26' fill='#FDE68A' stroke='#D97706' stroke-width='1.8'/>
  <text x='352' y='114' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#92400E'>RIGHT JOIN</text>
  <text x='352' y='128' text-anchor='middle' font-size='7.4'>All Right + NULL left</text>
  <!-- FULL -->
  <rect x='426' y='24' width='128' height='120' rx='5' fill='#F8FAFC' stroke='#CBD5E1'/>
  <circle cx='474' cy='72' r='26' fill='#DDD6FE' stroke='#7E22CE' stroke-width='1.8'/>
  <circle cx='506' cy='72' r='26' fill='#DDD6FE' stroke='#7E22CE' stroke-width='1.8'/>
  <text x='490' y='114' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#6B21A8'>FULL OUTER JOIN</text>
  <text x='490' y='128' text-anchor='middle' font-size='7.4'>Left U Right (ALL rows)</text>
  <!-- SPECIAL -->
  <rect x='564' y='24' width='134' height='120' rx='5' fill='#EFF6FF' stroke='#1D4ED8'/>
  <text x='631' y='42' text-anchor='middle' font-size='8.5' font-weight='bold' fill='#1E3A8A'>Special Exam Joins</text>
  <text x='631' y='58' text-anchor='middle' font-size='7.5'>CROSS: |A| x |B| pairs</text>
  <text x='631' y='73' text-anchor='middle' font-size='7.5'>SELF: Table joined to itself</text>
  <text x='631' y='88' text-anchor='middle' font-size='7.5'>SEMI (EXISTS): L match R</text>
  <text x='631' y='103' text-anchor='middle' font-size='7.5' font-weight='bold' fill='#991B1B'>ANTI (NOT EXISTS): L not R</text>
  <text x='631' y='118' text-anchor='middle' font-size='7.5'>NATURAL: Auto-col match</text>
</svg></div>"""


def svg_sql_execution_and_windows() -> str:
    """SQL Logical Execution Order & Window Function Partition/Frame Flow."""
    return f"""<div class='svg-box'>
<svg viewBox='0 0 710 154' width='675' xmlns='http://www.w3.org/2000/svg' {F}>
  <text x='172' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0F294A'>SQL Logical Execution Order (Exam Favorite!)</text>
  <rect x='14' y='24' width='146' height='22' rx='4' fill='#0F294A'/><text x='87' y='38' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#FFF'>1. FROM / JOIN</text>
  <rect x='184' y='24' width='146' height='22' rx='4' fill='#1D4ED8'/><text x='257' y='38' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#FFF'>2. WHERE (Row Filter)</text>
  <rect x='14' y='54' width='146' height='22' rx='4' fill='#0B6E73'/><text x='87' y='68' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#FFF'>3. GROUP BY (Buckets)</text>
  <rect x='184' y='54' width='146' height='22' rx='4' fill='#D97706'/><text x='257' y='68' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#FFF'>4. HAVING (Grp Filter)</text>
  <rect x='14' y='84' width='146' height='22' rx='4' fill='#15803D'/><text x='87' y='98' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#FFF'>5. SELECT / WINDOW</text>
  <rect x='184' y='84' width='146' height='22' rx='4' fill='#7E22CE'/><text x='257' y='98' text-anchor='middle' font-size='8.2' font-weight='bold' fill='#FFF'>6. DISTINCT / ORDER / LIMIT</text>
  <text x='172' y='125' text-anchor='middle' font-size='8' font-weight='bold' fill='#991B1B'>Why WHERE cannot use SELECT aliases or AVG() -> Step 2 runs BEFORE Step 5!</text>
  <text x='172' y='139' text-anchor='middle' font-size='7.8'>ORDER BY runs at Step 6, so SELECT aliases DO work inside ORDER BY!</text>

  <line x1='344' y1='12' x2='344' y2='146' stroke='#CBD5E1' stroke-dasharray='4,3'/>
  <text x='528' y='15' text-anchor='middle' font-size='11' font-weight='bold' fill='#0B6E73'>Window Functions &amp; 3-Valued NULL Truth</text>
  <rect x='358' y='24' width='338' height='58' rx='5' fill='#F0FDFA' stroke='#0D7377'/>
  <text x='527' y='39' text-anchor='middle' font-size='8.6' font-weight='bold' fill='#065F46'>OVER (PARTITION BY dept ORDER BY sal DESC)</text>
  <text x='527' y='54' text-anchor='middle' font-size='7.9'>Tie Values [100, 100, 80] =&gt; ROW_NUMBER: 1,2,3 | RANK: 1,1,3 | DENSE_RANK: 1,1,2</text>
  <text x='527' y='69' text-anchor='middle' font-size='7.8'>Running Sum / Moving Avg: ROWS BETWEEN 2 PRECEDING AND CURRENT ROW</text>

  <rect x='358' y='88' width='338' height='58' rx='5' fill='#FFF1F2' stroke='#DC2626'/>
  <text x='527' y='103' text-anchor='middle' font-size='8.6' font-weight='bold' fill='#991B1B'>3-Valued NULL Logic (TRUE, FALSE, UNKNOWN)</text>
  <text x='527' y='118' text-anchor='middle' font-size='7.9'>NULL = NULL -&gt; UNKNOWN (use IS NULL!) | NULL + 5 -&gt; NULL | COUNT(*) keeps, COUNT(c) skips!</text>
  <text x='527' y='133' text-anchor='middle' font-size='7.9'>NOT IN (10, NULL) evaluates ALL UNKNOWN -&gt; 0 rows! Prefer NOT EXISTS!</text>
</svg></div>"""
