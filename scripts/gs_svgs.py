"""
Pure-Cambria 3D-Styled Vector SVG Diagrams for BPSC TRE 4.0 Part II (General Studies):
  - Math (Number Tree, Mensuration 2D/3D Formulas, SI/CI & Profit-Loss Flow)
  - Science (Convex/Concave Optics & Eye Defects, Series/Parallel Circuits, Human Heart/Respiration & Cell)
  - History INM (1857-1947 Freedom Timeline & Bihar Leaders Map)
  - Geography (Himalayan Ranges N->S & Soil/Monsoon Systems, Bihar River Drainage)
  - Polity & GA (Indian Constitution Pillars & Writs, 3-Tier Panchayati Raj & Money Bill)
  - Reasoning (8-Direction Compass + Clock Angles + Calendar Odd-Days Cycle)
"""
from __future__ import annotations

_STYLE = (
    "<defs>"
    "<linearGradient id='gNavy' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#1E3A8A'/><stop offset='100%' stop-color='#0F294A'/></linearGradient>"
    "<linearGradient id='gTeal' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#0D9488'/><stop offset='100%' stop-color='#0B6E73'/></linearGradient>"
    "<linearGradient id='gBlue' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#EFF6FF'/><stop offset='100%' stop-color='#DBEAFE'/></linearGradient>"
    "<linearGradient id='gEm' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#ECFDF5'/><stop offset='100%' stop-color='#D1FAE5'/></linearGradient>"
    "<linearGradient id='gAmb' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#FFFBEB'/><stop offset='100%' stop-color='#FEF3C7'/></linearGradient>"
    "<linearGradient id='gVi' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#F5F3FF'/><stop offset='100%' stop-color='#EDE9FE'/></linearGradient>"
    "</defs>"
)


def _wrap(w: int, h: int, body: str) -> str:
    return (
        f"<svg viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        + _STYLE
        + f"<rect x='1' y='1' width='{w-2}' height='{h-2}' rx='8' fill='#FFFFFF' stroke='#CBD5E1'/>"
        + body
        + "</svg>"
    )


# ---------------- MATH SVGs ----------------
def svg_math_mensuration() -> str:
    b = (
        "<text x='320' y='18' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>2D &amp; 3D Mensuration Visual Formula Map (Frequent TRE PYQs)</text>"
        # Rectangle + Circle + Triangle
        "<rect x='18' y='32' width='138' height='92' rx='6' fill='url(#gBlue)' stroke='#0369A1'/>"
        "<rect x='46' y='44' width='80' height='36' fill='#FFFFFF' stroke='#0369A1' stroke-width='1.5'/>"
        "<text x='86' y='66' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>l x b</text>"
        "<text x='87' y='96' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0369A1'>Area = l*b | Diag = sqrt(l^2+b^2)</text>"
        "<text x='87' y='112' text-anchor='middle' font-size='8.2' fill='#1E293B'>Peri = 2(l+b) | Wall = Peri * h</text>"

        "<rect x='168' y='32' width='145' height='92' rx='6' fill='url(#gEm)' stroke='#059669'/>"
        "<circle cx='240' cy='62' r='20' fill='#FFFFFF' stroke='#059669' stroke-width='1.5'/>"
        "<line x1='240' y1='62' x2='260' y2='62' stroke='#C41414' stroke-width='1.4'/>"
        "<text x='249' y='58' font-size='8' font-weight='700' fill='#C41414'>r</text>"
        "<text x='240' y='96' text-anchor='middle' font-size='8.5' font-weight='700' fill='#059669'>Area = pi*r^2 | C = 2*pi*r</text>"
        "<text x='240' y='112' text-anchor='middle' font-size='8.2' fill='#1E293B'>Sector = (theta/360)*pi*r^2</text>"

        "<rect x='325' y='32' width='150' height='92' rx='6' fill='url(#gAmb)' stroke='#D97706'/>"
        "<polygon points='400,40 365,80 435,80' fill='#FFFFFF' stroke='#D97706' stroke-width='1.5'/>"
        "<text x='400' y='96' text-anchor='middle' font-size='8.5' font-weight='700' fill='#B45309'>Right: (1/2)bh | Equil: (rt3/4)a^2</text>"
        "<text x='400' y='112' text-anchor='middle' font-size='8.2' fill='#1E293B'>Heron: sqrt(s(s-a)(s-b)(s-c))</text>"

        "<rect x='487' y='32' width='136' height='92' rx='6' fill='url(#gVi)' stroke='#6D28D9'/>"
        "<ellipse cx='555' cy='48' rx='24' ry='7' fill='#FFFFFF' stroke='#6D28D9' stroke-width='1.4'/>"
        "<path d='M 531 48 L 531 74 A 24 7 0 0 0 579 74 L 579 48' fill='#FFFFFF' stroke='#6D28D9' stroke-width='1.4'/>"
        "<text x='555' y='96' text-anchor='middle' font-size='8.3' font-weight='700' fill='#6D28D9'>Cyl: V=pi*r^2*h | TSA=2pi*r(r+h)</text>"
        "<text x='555' y='112' text-anchor='middle' font-size='8.1' fill='#1E293B'>Cone: V=(1/3)pi*r^2*h | Sph:4/3pi*r^3</text>"
    )
    return _wrap(640, 134, b)


def svg_math_profit_si_ci() -> str:
    b = (
        "<text x='320' y='18' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Commercial Arithmetic Flow: CP -&gt; MP -&gt; SP &amp; Interest Loops</text>"
        "<rect x='20' y='34' width='130' height='54' rx='7' fill='url(#gNavy)'/>"
        "<text x='85' y='56' text-anchor='middle' font-size='10' font-weight='700' fill='#FFFFFF'>Cost Price (CP)</text>"
        "<text x='85' y='74' text-anchor='middle' font-size='8.5' fill='#BAE6FD'>100% Base Reference</text>"
        "<line x1='150' y1='61' x2='200' y2='61' stroke='#059669' stroke-width='2'/>"
        "<text x='175' y='54' text-anchor='middle' font-size='8' font-weight='700' fill='#059669'>+P% / -L%</text>"
        "<rect x='202' y='34' width='136' height='54' rx='7' fill='url(#gTeal)'/>"
        "<text x='270' y='56' text-anchor='middle' font-size='10' font-weight='700' fill='#FFFFFF'>Selling Price (SP)</text>"
        "<text x='270' y='74' text-anchor='middle' font-size='8.5' fill='#CCFBF1'>SP = CP*(100+-P)/100</text>"
        "<line x1='388' y1='61' x2='338' y2='61' stroke='#C41414' stroke-width='2'/>"
        "<text x='363' y='54' text-anchor='middle' font-size='8' font-weight='700' fill='#C41414'>-Disc%</text>"
        "<rect x='390' y='34' width='136' height='54' rx='7' fill='url(#gAmb)' stroke='#D97706'/>"
        "<text x='458' y='56' text-anchor='middle' font-size='10' font-weight='700' fill='#B45309'>Marked Price (MP)</text>"
        "<text x='458' y='74' text-anchor='middle' font-size='8.5' fill='#78350F'>SP = MP*(100-D)/100</text>"
        "<rect x='538' y='34' width='88' height='54' rx='7' fill='url(#gVi)' stroke='#6D28D9'/>"
        "<text x='582' y='54' text-anchor='middle' font-size='9' font-weight='700' fill='#6D28D9'>2-Yr CI-SI</text>"
        "<text x='582' y='71' text-anchor='middle' font-size='8.5' font-weight='700' fill='#1E293B'>P*(R/100)^2</text>"
        "<text x='320' y='110' text-anchor='middle' font-size='9' font-weight='700' fill='#C41414'>TRE 3.0 Trap: +10% markup &amp; -10% discount ALWAYS yields (10^2)/100 = 1% LOSS!</text>"
    )
    return _wrap(640, 122, b)


# ---------------- SCIENCE SVGs ----------------
def svg_science_optics_eye() -> str:
    b = (
        "<text x='320' y='18' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Ray Optics &amp; Human Eye Defects (Myopia vs Hypermetropia PYQs)</text>"
        "<rect x='16' y='30' width='296' height='96' rx='6' fill='url(#gBlue)' stroke='#0369A1'/>"
        "<text x='164' y='46' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>Myopia (Near-Sightedness) -&gt; CONCAVE Lens (-D)</text>"
        "<ellipse cx='164' cy='82' rx='54' ry='26' fill='#FFFFFF' stroke='#0369A1' stroke-width='1.5'/>"
        "<line x1='50' y1='72' x2='110' y2='72' stroke='#C41414' stroke-width='1.5'/>"
        "<line x1='50' y1='92' x2='110' y2='92' stroke='#C41414' stroke-width='1.5'/>"
        "<line x1='110' y1='72' x2='190' y2='82' stroke='#C41414' stroke-width='1.5'/>"
        "<line x1='110' y1='92' x2='190' y2='82' stroke='#C41414' stroke-width='1.5'/>"
        "<circle cx='190' cy='82' r='3' fill='#C41414'/>"
        "<text x='164' y='120' text-anchor='middle' font-size='8.3' fill='#1E293B'>Image forms IN FRONT of Retina | Far vision blurry</text>"

        "<rect x='328' y='30' width='296' height='96' rx='6' fill='url(#gEm)' stroke='#059669'/>"
        "<text x='476' y='46' text-anchor='middle' font-size='9.5' font-weight='700' fill='#059669'>Hypermetropia (Far-Sighted) -&gt; CONVEX Lens (+D)</text>"
        "<ellipse cx='458' cy='82' rx='50' ry='26' fill='#FFFFFF' stroke='#059669' stroke-width='1.5'/>"
        "<line x1='352' y1='72' x2='408' y2='72' stroke='#059669' stroke-width='1.5'/>"
        "<line x1='352' y1='92' x2='408' y2='92' stroke='#059669' stroke-width='1.5'/>"
        "<line x1='408' y1='72' x2='536' y2='82' stroke='#059669' stroke-width='1.5'/>"
        "<line x1='408' y1='92' x2='536' y2='82' stroke='#059669' stroke-width='1.5'/>"
        "<circle cx='536' cy='82' r='3' fill='#059669'/>"
        "<text x='476' y='120' text-anchor='middle' font-size='8.3' fill='#1E293B'>Image forms BEHIND Retina | Convex reads small print</text>"
    )
    return _wrap(640, 134, b)


def svg_science_circuits() -> str:
    b = (
        "<text x='320' y='18' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Electric Circuits, Ohm's Law &amp; Wire Cut in 5 Equal Parts (TRE 3.0 PYQ)</text>"
        "<rect x='16' y='30' width='296' height='92' rx='6' fill='url(#gAmb)' stroke='#D97706'/>"
        "<text x='164' y='46' text-anchor='middle' font-size='9.5' font-weight='700' fill='#B45309'>Series vs Parallel Equivalence</text>"
        "<text x='164' y='66' text-anchor='middle' font-size='9' font-weight='700' fill='#0F294A'>Series: R_eq = R1 + R2 + ... (Same Current I)</text>"
        "<text x='164' y='85' text-anchor='middle' font-size='9' font-weight='700' fill='#059669'>Parallel: 1/R_eq = 1/R1 + 1/R2 (Same Voltage V)</text>"
        "<text x='164' y='106' text-anchor='middle' font-size='8.3' fill='#1E293B'>5 equal pieces (R/5 each) in Parallel =&gt; R' = (R/5)/5 = R/25!</text>"

        "<rect x='328' y='30' width='296' height='92' rx='6' fill='url(#gVi)' stroke='#6D28D9'/>"
        "<text x='476' y='46' text-anchor='middle' font-size='9.5' font-weight='700' fill='#6D28D9'>Joule Heating &amp; Power Equations</text>"
        "<text x='476' y='66' text-anchor='middle' font-size='9.5' font-weight='700' fill='#C41414'>V = I * R  |  P = V * I = I^2 * R = V^2 / R</text>"
        "<text x='476' y='86' text-anchor='middle' font-size='9' font-weight='700' fill='#0F294A'>Heat H = I^2 * R * t (Joules)  |  1 kWh = 3.6 x 10^6 J</text>"
        "<text x='476' y='106' text-anchor='middle' font-size='8.3' fill='#1E293B'>TRE 3.0 Q40: R=8 ohm, I=15A -&gt; P = 15^2 * 8 = 1800 W!</text>"
    )
    return _wrap(640, 130, b)


# ---------------- HISTORY INM SVGs ----------------
def svg_history_timeline() -> str:
    b = (
        "<text x='320' y='18' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Indian National Movement Timeline (1857 - 1947 High-Yield PYQ Milestones)</text>"
        "<line x1='28' y1='64' x2='612' y2='64' stroke='#0F294A' stroke-width='3'/>"
        "<rect x='18' y='30' width='86' height='24' rx='4' fill='url(#gNavy)'/><text x='61' y='45' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>1857 Revolt</text>"
        "<text x='61' y='83' text-anchor='middle' font-size='7.8' font-weight='700' fill='#C41414'>Kunwar Singh (Ara)</text>"

        "<rect x='114' y='30' width='86' height='24' rx='4' fill='url(#gTeal)'/><text x='157' y='45' text-anchor='middle' font-size='8.5' font-weight='700' fill='#FFF'>1885 &amp; 1905</text>"
        "<text x='157' y='83' text-anchor='middle' font-size='7.8' font-weight='700' fill='#0F294A'>INC | Bengal Split</text>"

        "<rect x='210' y='30' width='96' height='24' rx='4' fill='url(#gAmb)' stroke='#D97706'/><text x='258' y='45' text-anchor='middle' font-size='8.5' font-weight='700' fill='#B45309'>1917 Champaran</text>"
        "<text x='258' y='83' text-anchor='middle' font-size='7.8' font-weight='700' fill='#B45309'>Indigo / R.K. Shukla</text>"

        "<rect x='316' y='30' width='96' height='24' rx='4' fill='url(#gBlue)' stroke='#0369A1'/><text x='364' y='45' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0369A1'>1919-1928</text>"
        "<text x='364' y='83' text-anchor='middle' font-size='7.8' font-weight='700' fill='#0369A1'>Jallianwala | Bardoli</text>"

        "<rect x='422' y='30' width='96' height='24' rx='4' fill='url(#gEm)' stroke='#059669'/><text x='470' y='45' text-anchor='middle' font-size='8.5' font-weight='700' fill='#059669'>1930-1936</text>"
        "<text x='470' y='83' text-anchor='middle' font-size='7.8' font-weight='700' fill='#059669'>Dandi | Act '35 | AIKS</text>"

        "<rect x='528' y='30' width='94' height='24' rx='4' fill='url(#gVi)' stroke='#6D28D9'/><text x='575' y='45' text-anchor='middle' font-size='8.5' font-weight='700' fill='#6D28D9'>1942-1947</text>"
        "<text x='575' y='83' text-anchor='middle' font-size='7.8' font-weight='700' fill='#6D28D9'>Quit India | Freedom</text>"
        "<text x='320' y='108' text-anchor='middle' font-size='8.6' font-weight='700' fill='#0F294A'>Bihar Focus: BPCC 1908 | Anushilan Patna 1913 | Champaran 1917 | Bihar Socialist 1931 | AIKS 1936 (Sahajanand)</text>"
    )
    return _wrap(640, 120, b)


# ---------------- GEOGRAPHY SVGs ----------------
def svg_geography_himalaya_india() -> str:
    b = (
        "<text x='320' y='18' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>North-to-South Himalayan Ranges &amp; Indian Monsoon Systems (TRE 1-3 PYQs)</text>"
        "<rect x='16' y='30' width='296' height='96' rx='6' fill='url(#gBlue)' stroke='#0369A1'/>"
        "<text x='164' y='46' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>Himalayan Sequence North -&gt; South (TRE 2.0)</text>"
        "<rect x='44' y='54' width='240' height='14' rx='3' fill='#0F294A'/><text x='164' y='64' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>1. Karakoram Range (K2)</text>"
        "<rect x='44' y='71' width='240' height='14' rx='3' fill='#0369A1'/><text x='164' y='81' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>2. Ladakh Range  -&gt;  3. Zanskar Range</text>"
        "<rect x='44' y='88' width='240' height='14' rx='3' fill='#0D7377'/><text x='164' y='98' text-anchor='middle' font-size='8' font-weight='700' fill='#FFF'>4. Pir Panjal -&gt; 5. Shiwalik (Outer)</text>"
        "<text x='164' y='118' text-anchor='middle' font-size='8' font-weight='700' fill='#0F294A'>Mnemonic: Ka-La-Za-Pi-Shi (North to South!)</text>"

        "<rect x='328' y='30' width='296' height='96' rx='6' fill='url(#gEm)' stroke='#059669'/>"
        "<text x='476' y='46' text-anchor='middle' font-size='9.5' font-weight='700' fill='#059669'>Monsoon &amp; Bihar Agriculture Quick Map</text>"
        "<text x='476' y='66' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0F294A'>SW Monsoon (Jun-Sep): 80% India Rain | Arabian + Bay Branches</text>"
        "<text x='476' y='84' text-anchor='middle' font-size='8.5' font-weight='700' fill='#C41414'>NE Retreating Monsoon (Oct-Nov): Coromandel Coast (TN)</text>"
        "<text x='476' y='103' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0369A1'>Bihar Top Crops/Craft: Rohtas (Paddy) | Bhagalpur (Silk)</text>"
    )
    return _wrap(640, 134, b)


# ---------------- POLITY & GA SVGs ----------------
def svg_polity_pillars() -> str:
    b = (
        "<text x='320' y='18' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Indian Constitutional Pillars, 6 Fundamental Rights &amp; 3-Tier Governance</text>"
        "<rect x='16' y='32' width='192' height='86' rx='6' fill='url(#gNavy)'/>"
        "<text x='112' y='50' text-anchor='middle' font-size='9.5' font-weight='700' fill='#FFF'>6 Fundamental Rights (Part III)</text>"
        "<text x='112' y='67' text-anchor='middle' font-size='8' fill='#E0F2FE'>Equality (14-18) | Freedom (19-22)</text>"
        "<text x='112' y='82' text-anchor='middle' font-size='8' fill='#E0F2FE'>Exploitation (23-24) | Religion (25-28)</text>"
        "<text x='112' y='97' text-anchor='middle' font-size='8' fill='#FCD34D'>Culture (29-30) | Remedies (Art 32!)</text>"

        "<rect x='220' y='32' width='200' height='86' rx='6' fill='url(#gBlue)' stroke='#0369A1'/>"
        "<text x='320' y='50' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>Union Parliament (Art 79)</text>"
        "<text x='320' y='67' text-anchor='middle' font-size='8.2' font-weight='700' fill='#0369A1'>President (52) + Rajya Sabha (80)</text>"
        "<text x='320' y='82' text-anchor='middle' font-size='8.2' font-weight='700' fill='#0369A1'>+ Lok Sabha (81) | Money Bill (110)</text>"
        "<text x='320' y='97' text-anchor='middle' font-size='8.1' fill='#1E293B'>Joint Sitting: Art 108 (Chaired by Speaker)</text>"

        "<rect x='432' y='32' width='192' height='86' rx='6' fill='url(#gEm)' stroke='#059669'/>"
        "<text x='528' y='50' text-anchor='middle' font-size='9.5' font-weight='700' fill='#059669'>Panchayati Raj &amp; Duties</text>"
        "<text x='528' y='67' text-anchor='middle' font-size='8.2' font-weight='700' fill='#1E293B'>73rd Amend (1992): 11th Sch (29 items)</text>"
        "<text x='528' y='82' text-anchor='middle' font-size='8.2' font-weight='700' fill='#1E293B'>74th Amend: Municipalities (12th Sch)</text>"
        "<text x='528' y='97' text-anchor='middle' font-size='8.1' fill='#0F294A'>Duties: Art 51A (42nd Amend 1976, 11)</text>"
    )
    return _wrap(640, 128, b)


# ---------------- REASONING SVGs ----------------
def svg_reasoning_compass_clock() -> str:
    b = (
        "<text x='320' y='18' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Direction Compass, Clock Angle &amp; Calendar Odd-Day Rules</text>"
        "<rect x='16' y='30' width='186' height='98' rx='6' fill='url(#gBlue)' stroke='#0369A1'/>"
        "<line x1='109' y1='44' x2='109' y2='114' stroke='#0F294A' stroke-width='1.6'/>"
        "<line x1='74' y1='79' x2='144' y2='79' stroke='#0F294A' stroke-width='1.6'/>"
        "<text x='109' y='40' text-anchor='middle' font-size='8.5' font-weight='700' fill='#C41414'>N</text>"
        "<text x='109' y='123' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0F294A'>S</text>"
        "<text x='150' y='82' font-size='8.5' font-weight='700' fill='#0F294A'>E</text>"
        "<text x='62' y='82' font-size='8.5' font-weight='700' fill='#0F294A'>W</text>"
        "<text x='145' y='52' font-size='7.8' font-weight='700' fill='#0369A1'>NE (45 deg)</text>"

        "<rect x='214' y='30' width='202' height='98' rx='6' fill='url(#gEm)' stroke='#059669'/>"
        "<text x='315' y='48' text-anchor='middle' font-size='9.2' font-weight='700' fill='#059669'>Clock Angle &amp; Speed Math</text>"
        "<text x='315' y='69' text-anchor='middle' font-size='9.2' font-weight='700' fill='#C41414'>Angle = |30*H - (11/2)*M|</text>"
        "<text x='315' y='87' text-anchor='middle' font-size='8.1' fill='#1E293B'>Minute hand = 6 deg/min | Hour = 0.5 deg/min</text>"
        "<text x='315' y='105' text-anchor='middle' font-size='8.1' fill='#0F294A'>Overlap: 11x/12h | Right angle: 22x/12h</text>"

        "<rect x='428' y='30' width='196' height='98' rx='6' fill='url(#gAmb)' stroke='#D97706'/>"
        "<text x='526' y='48' text-anchor='middle' font-size='9.2' font-weight='700' fill='#B45309'>Calendar Odd Days (TRE PYQs)</text>"
        "<text x='526' y='68' text-anchor='middle' font-size='8.3' font-weight='700' fill='#0F294A'>Ordinary Year (365d) = 52w + 1 Odd Day</text>"
        "<text x='526' y='86' text-anchor='middle' font-size='8.3' font-weight='700' fill='#C41414'>Leap Year (366d) = 52w + 2 Odd Days</text>"
        "<text x='526' y='105' text-anchor='middle' font-size='8.1' fill='#1E293B'>100y=5 | 200y=3 | 300y=1 | 400y=0 Odd!</text>"
    )
    return _wrap(640, 136, b)
