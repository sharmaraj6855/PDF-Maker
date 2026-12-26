"""Cambria Vector SVG Architecture, Indexing, GroupBy, Merge & Plot Diagrams for Pandas."""
from __future__ import annotations


def svg_pandas_structures_and_loc() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 135' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='135' rx='8' fill='#F8FAFC'/>
  <text x='380' y='15' text-anchor='middle' font-size='10.6' font-weight='700' fill='#0F294A'>Pandas 1D Series vs 2D DataFrame Anatomy &amp; loc[] vs iloc[] Slicing Rule (HIGH PYQ!)</text>
  <!-- Series -->
  <g transform='translate(14,24)'>
    <rect width='180' height='102' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='90' y='15' text-anchor='middle' font-size='8.6' font-weight='700' fill='#1E3A8A'>1D Series (Labeled Vector)</text>
    <rect x='22' y='24' width='48' height='16' fill='#0F294A'/><text x='46' y='35' text-anchor='middle' font-size='7.4' font-weight='700' fill='#FFF'>Index</text>
    <rect x='74' y='24' width='84' height='16' fill='#0369A1'/><text x='116' y='35' text-anchor='middle' font-size='7.4' font-weight='700' fill='#FFF'>Values (Homo)</text>
    <rect x='22' y='42' width='48' height='16' fill='#DBEAFE' stroke='#93C5FD'/><text x='46' y='53' text-anchor='middle' font-size='7.4' font-weight='700' fill='#0F294A'>'a'</text>
    <rect x='74' y='42' width='84' height='16' fill='#FFF' stroke='#CBD5E1'/><text x='116' y='53' text-anchor='middle' font-size='7.4' fill='#0F294A'>10</text>
    <rect x='22' y='60' width='48' height='16' fill='#DBEAFE' stroke='#93C5FD'/><text x='46' y='71' text-anchor='middle' font-size='7.4' font-weight='700' fill='#0F294A'>'b'</text>
    <rect x='74' y='60' width='84' height='16' fill='#FFF' stroke='#CBD5E1'/><text x='116' y='71' text-anchor='middle' font-size='7.4' fill='#0F294A'>20</text>
    <text x='90' y='92' text-anchor='middle' font-size='7.4' font-weight='700' fill='#B91C1C'>s1 + s2 unmatched -&gt; NaN (float64)!</text>
  </g>
  <!-- DataFrame -->
  <g transform='translate(206,24)'>
    <rect width='260' height='102' rx='6' fill='#F0FDFA' stroke='#0D7377'/>
    <text x='130' y='15' text-anchor='middle' font-size='8.6' font-weight='700' fill='#065F46'>2D DataFrame (Rows x Hetero Cols)</text>
    <rect x='60' y='24' width='62' height='16' fill='#0F294A'/><text x='91' y='35' text-anchor='middle' font-size='7.4' font-weight='700' fill='#FFF'>Name</text>
    <rect x='124' y='24' width='60' height='16' fill='#0F294A'/><text x='154' y='35' text-anchor='middle' font-size='7.4' font-weight='700' fill='#FFF'>Score</text>
    <rect x='186' y='24' width='60' height='16' fill='#0369A1'/><text x='216' y='35' text-anchor='middle' font-size='7.2' font-weight='700' fill='#FFF'>axis=0 &#8595;</text>
    <rect x='14' y='42' width='44' height='16' fill='#CCFBF1' stroke='#5EEAD4'/><text x='36' y='53' text-anchor='middle' font-size='7.3' font-weight='700' fill='#0F294A'>r0 [0]</text>
    <rect x='60' y='42' width='62' height='16' fill='#FFF' stroke='#CBD5E1'/><text x='91' y='53' text-anchor='middle' font-size='7.3' fill='#0F294A'>Asha</text>
    <rect x='124' y='42' width='60' height='16' fill='#FFF' stroke='#CBD5E1'/><text x='154' y='53' text-anchor='middle' font-size='7.3' fill='#0F294A'>92</text>
    <rect x='14' y='60' width='44' height='16' fill='#CCFBF1' stroke='#5EEAD4'/><text x='36' y='71' text-anchor='middle' font-size='7.3' font-weight='700' fill='#0F294A'>r1 [1]</text>
    <rect x='60' y='60' width='62' height='16' fill='#FFF' stroke='#CBD5E1'/><text x='91' y='71' text-anchor='middle' font-size='7.3' fill='#0F294A'>Ravi</text>
    <rect x='124' y='60' width='60' height='16' fill='#FFF' stroke='#CBD5E1'/><text x='154' y='71' text-anchor='middle' font-size='7.3' fill='#0F294A'>85</text>
    <text x='130' y='92' text-anchor='middle' font-size='7.4' font-weight='700' fill='#065F46'>axis=0: Down rows (Index) | axis=1: Across columns</text>
  </g>
  <!-- loc vs iloc -->
  <g transform='translate(478,24)'>
    <rect width='268' height='102' rx='6' fill='#FFFBEB' stroke='#D97706'/>
    <text x='134' y='15' text-anchor='middle' font-size='8.6' font-weight='700' fill='#92400E'>loc[] vs iloc[] Bound Rule (EXAM TRAP!)</text>
    <rect x='12' y='24' width='244' height='32' rx='4' fill='#DCFCE7' stroke='#059669'/>
    <text x='134' y='37' text-anchor='middle' font-size='8' font-weight='700' fill='#166534'>df.loc['r0':'r1'] -&gt; Label-Based (INCLUSIVE)</text>
    <text x='134' y='50' text-anchor='middle' font-size='7.4' fill='#14532D'>Includes BOTH 'r0' AND 'r1' (Returns 2 rows!)</text>
    <rect x='12' y='62' width='244' height='32' rx='4' fill='#FEE2E2' stroke='#DC2626'/>
    <text x='134' y='75' text-anchor='middle' font-size='8' font-weight='700' fill='#991B1B'>df.iloc[0:1] -&gt; Position-Based (EXCLUSIVE)</text>
    <text x='134' y='88' text-anchor='middle' font-size='7.4' fill='#7F1D1D'>Excludes stop 1 (Returns ONLY row 0!)</text>
  </g>
</svg></div>"""


def svg_groupby_and_joins() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 130' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='130' rx='8' fill='#F8FAFC'/>
  <text x='380' y='15' text-anchor='middle' font-size='10.4' font-weight='700' fill='#0F294A'>Pandas Split-Apply-Combine (groupby) &amp; Relational merge() Join Types</text>
  <!-- Left: GroupBy -->
  <g transform='translate(14,22)'>
    <rect width='360' height='98' rx='6' fill='#EFF6FF' stroke='#2563EB'/>
    <text x='180' y='14' text-anchor='middle' font-size='8.4' font-weight='700' fill='#1E3A8A'>groupby('Dept')['Sal'].mean() Pipeline</text>
    <rect x='12' y='24' width='78' height='50' rx='4' fill='#0F294A'/><text x='51' y='44' text-anchor='middle' font-size='7.5' font-weight='700' fill='#FFF'>Input Table</text><text x='51' y='56' text-anchor='middle' font-size='6.8' fill='#BAE6FD'>IT, HR, IT</text>
    <line x1='90' y1='49' x2='110' y2='49' stroke='#0369A1' stroke-width='1.8'/>
    <rect x='110' y='24' width='72' height='22' rx='3' fill='#DCFCE7' stroke='#059669'/><text x='146' y='38' text-anchor='middle' font-size='7.2' font-weight='700' fill='#166534'>1. SPLIT: IT</text>
    <rect x='110' y='52' width='72' height='22' rx='3' fill='#FEF3C7' stroke='#D97706'/><text x='146' y='66' text-anchor='middle' font-size='7.2' font-weight='700' fill='#92400E'>1. SPLIT: HR</text>
    <line x1='182' y1='49' x2='202' y2='49' stroke='#0369A1' stroke-width='1.8'/>
    <rect x='202' y='28' width='68' height='42' rx='4' fill='#7C3AED'/><text x='236' y='46' text-anchor='middle' font-size='7.4' font-weight='700' fill='#FFF'>2. APPLY</text><text x='236' y='58' text-anchor='middle' font-size='6.8' fill='#EDE9FE'>mean()/agg()</text>
    <line x1='270' y1='49' x2='286' y2='49' stroke='#059669' stroke-width='1.8'/>
    <rect x='286' y='28' width='62' height='42' rx='4' fill='#059669'/><text x='317' y='46' text-anchor='middle' font-size='7.4' font-weight='700' fill='#FFF'>3. COMBINE</text><text x='317' y='58' text-anchor='middle' font-size='6.8' fill='#DCFCE7'>Series/DF</text>
    <text x='180' y='90' text-anchor='middle' font-size='7.3' font-weight='700' fill='#1E3A8A'>count() ignores NaN; size() counts ALL rows including NaN!</text>
  </g>
  <!-- Right: Merge Venn -->
  <g transform='translate(386,22)'>
    <rect width='360' height='98' rx='6' fill='#F0FDFA' stroke='#0D7377'/>
    <text x='180' y='14' text-anchor='middle' font-size='8.4' font-weight='700' fill='#065F46'>pd.merge(df1, df2, on='key', how=...) SQL Joins</text>
    <g transform='translate(14,24)'>
      <circle cx='28' cy='24' r='16' fill='none' stroke='#0369A1' stroke-width='1.5'/>
      <circle cx='46' cy='24' r='16' fill='none' stroke='#059669' stroke-width='1.5'/>
      <path d='M37,10 A16,16 0 0,1 37,38 A16,16 0 0,1 37,10' fill='#0D7377' opacity='0.55'/>
      <text x='37' y='52' text-anchor='middle' font-size='7.3' font-weight='700' fill='#0F294A'>inner (Default)</text>
    </g>
    <g transform='translate(100,24)'>
      <circle cx='28' cy='24' r='16' fill='#0369A1' opacity='0.45' stroke='#0369A1' stroke-width='1.5'/>
      <circle cx='46' cy='24' r='16' fill='none' stroke='#059669' stroke-width='1.5'/>
      <text x='37' y='52' text-anchor='middle' font-size='7.3' font-weight='700' fill='#0369A1'>left</text>
    </g>
    <g transform='translate(186,24)'>
      <circle cx='28' cy='24' r='16' fill='none' stroke='#0369A1' stroke-width='1.5'/>
      <circle cx='46' cy='24' r='16' fill='#059669' opacity='0.45' stroke='#059669' stroke-width='1.5'/>
      <text x='37' y='52' text-anchor='middle' font-size='7.3' font-weight='700' fill='#059669'>right</text>
    </g>
    <g transform='translate(272,24)'>
      <circle cx='28' cy='24' r='16' fill='#0369A1' opacity='0.35' stroke='#0369A1' stroke-width='1.5'/>
      <circle cx='46' cy='24' r='16' fill='#059669' opacity='0.35' stroke='#059669' stroke-width='1.5'/>
      <text x='37' y='52' text-anchor='middle' font-size='7.3' font-weight='700' fill='#7C3AED'>outer (Union)</text>
    </g>
    <text x='180' y='90' text-anchor='middle' font-size='7.3' font-weight='700' fill='#065F46'>merge() joins on columns; df.join() joins by Index default; melt() wide-&gt;long!</text>
  </g>
</svg></div>"""


def svg_matplotlib_chart_guide() -> str:
    return """<div class='svg-box'>
<svg viewBox='0 0 760 112' width='100%' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,Georgia,serif'>
  <rect width='760' height='112' rx='8' fill='#F8FAFC'/>
  <text x='380' y='15' text-anchor='middle' font-size='10.4' font-weight='700' fill='#0F294A'>Matplotlib &amp; Pandas Plot Selection Guide (Line, Bar, Histogram &amp; Boxplot)</text>
  <g transform='translate(14,22)'>
    <rect width='174' height='80' rx='5' fill='#EFF6FF' stroke='#2563EB'/>
    <polyline points='20,56 54,38 90,46 126,24 156,30' fill='none' stroke='#1D4ED8' stroke-width='2.2'/>
    <text x='87' y='71' text-anchor='middle' font-size='7.6' font-weight='700' fill='#1E3A8A'>Line: plt.plot() · Trends</text>
  </g>
  <g transform='translate(200,22)'>
    <rect width='174' height='80' rx='5' fill='#F0FDFA' stroke='#0D7377'/>
    <rect x='28' y='34' width='22' height='24' fill='#0D7377'/><rect x='62' y='22' width='22' height='36' fill='#059669'/><rect x='96' y='40' width='22' height='18' fill='#0369A1'/><rect x='130' y='28' width='22' height='30' fill='#7C3AED'/>
    <text x='87' y='71' text-anchor='middle' font-size='7.6' font-weight='700' fill='#065F46'>Bar: plt.bar() · Categories</text>
  </g>
  <g transform='translate(386,22)'>
    <rect width='174' height='80' rx='5' fill='#FFFBEB' stroke='#D97706'/>
    <rect x='30' y='42' width='24' height='16' fill='#D97706' stroke='#FFF'/><rect x='54' y='24' width='24' height='34' fill='#D97706' stroke='#FFF'/><rect x='78' y='20' width='24' height='38' fill='#B45309' stroke='#FFF'/><rect x='102' y='34' width='24' height='24' fill='#D97706' stroke='#FFF'/><rect x='126' y='46' width='24' height='12' fill='#D97706' stroke='#FFF'/>
    <text x='87' y='71' text-anchor='middle' font-size='7.6' font-weight='700' fill='#92400E'>Hist: plt.hist(bins=5) · Freq</text>
  </g>
  <g transform='translate(572,22)'>
    <rect width='174' height='80' rx='5' fill='#F5F3FF' stroke='#7C3AED'/>
    <line x1='34' y1='38' x2='140' y2='38' stroke='#4C1D95' stroke-width='1.5'/>
    <rect x='62' y='26' width='50' height='24' fill='#DDD6FE' stroke='#6D28D9' stroke-width='1.5'/>
    <line x1='86' y1='26' x2='86' y2='50' stroke='#DC2626' stroke-width='2'/>
    <text x='87' y='71' text-anchor='middle' font-size='7.6' font-weight='700' fill='#5B21B6'>Box: plt.boxplot() · Outliers/IQR</text>
  </g>
</svg></div>"""
