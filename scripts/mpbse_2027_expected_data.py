"""
MP Board (MPBSE) Class 12 — 2027 Examination Most Expected Questions & Verified Answers
Across all 5 Core Subjects: Mathematics, Physics, Chemistry, Hindi, and English.
Grounded strictly in 2024–2026 PYQ repeat frequency + 2026–27 NCERT/MPBSE Blueprint.
"""
from __future__ import annotations

from mpbse_data_physics import _svg_wheatstone


def _svg_fullwave_rectifier() -> str:
    return (
        "<svg viewBox='0 0 330 112' width='270' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<rect x='1' y='1' width='328' height='110' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='165' y='13' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0F294A'>Centre-Tap Full-Wave Rectifier (2025 Q.20 / High-Prob 2027)</text>"
        "<line x1='26' y1='32' x2='26' y2='86' stroke='#0F294A' stroke-width='1.5'/>"
        "<line x1='52' y1='26' x2='52' y2='92' stroke='#0F294A' stroke-width='1.5'/>"
        "<line x1='58' y1='26' x2='58' y2='92' stroke='#0F294A' stroke-width='1.5'/>"
        "<line x1='84' y1='28' x2='84' y2='90' stroke='#0F294A' stroke-width='1.5'/>"
        "<text x='16' y='62' font-size='8' font-weight='700' fill='#0369A1'>AC</text>"
        # Diode D1 top
        "<line x1='84' y1='28' x2='145' y2='28' stroke='#0369A1' stroke-width='1.5'/>"
        "<polygon points='145,21 163,28 145,35' fill='#DBEAFE' stroke='#0369A1' stroke-width='1.3'/>"
        "<line x1='163' y1='21' x2='163' y2='35' stroke='#0369A1' stroke-width='1.6'/>"
        "<text x='153' y='44' text-anchor='middle' font-size='7.8' font-weight='700' fill='#0369A1'>D1</text>"
        # Diode D2 bottom
        "<line x1='84' y1='90' x2='145' y2='90' stroke='#0369A1' stroke-width='1.5'/>"
        "<polygon points='145,83 163,90 145,97' fill='#DBEAFE' stroke='#0369A1' stroke-width='1.3'/>"
        "<line x1='163' y1='83' x2='163' y2='97' stroke='#0369A1' stroke-width='1.6'/>"
        "<text x='153' y='80' text-anchor='middle' font-size='7.8' font-weight='700' fill='#0369A1'>D2</text>"
        # Common cathode & Load R_L to centre tap
        "<polyline points='163,28 215,28 215,90 163,90' fill='none' stroke='#059669' stroke-width='1.5'/>"
        "<line x1='84' y1='59' x2='245' y2='59' stroke='#0F294A' stroke-width='1.3'/>"
        "<line x1='215' y1='59' x2='215' y2='59'/>"
        "<polyline points='215,52 245,52 245,66' fill='none' stroke='#059669' stroke-width='1.3'/>"
        "<rect x='240' y='42' width='22' height='14' rx='3' fill='#ECFDF5' stroke='#059669'/>"
        "<text x='251' y='51.5' text-anchor='middle' font-size='7.5' font-weight='700' fill='#059669'>R_L</text>"
        "<line x1='215' y1='49' x2='240' y2='49' stroke='#059669' stroke-width='1.4'/>"
        "<line x1='262' y1='49' x2='290' y2='49' stroke='#059669' stroke-width='1.4'/>"
        "<line x1='245' y1='59' x2='290' y2='59' stroke='#0F294A' stroke-width='1.3'/>"
        "<text x='294' y='56' font-size='7.8' font-weight='700' fill='#059669'>DC Out</text>"
        "</svg>"
    )


def get_2027_subjects() -> list[dict]:
    return [
        # =====================================================================
        # CH 01. MATHEMATICS — 2027 MOST EXPECTED
        # =====================================================================
        {
            "id": 1,
            "name": "Mathematics (Higher Mathematics)",
            "short": "Mathematics",
            "code": "150",
            "max_marks": "80 Theory + 20 Internal",
            "q_summary": "32 Obj + 12 Key Subjective Qs",
            "repeat_basis": "Calculus ~38M • Vectors/3D ~14M",
            "prio": "MIMP",
            "instructions": [
                "Solve Section I (Objectives) and Section II–III (2M, 3M, 4M) first with zero answers alongside.",
                "Every item reflects verified <b>2024–2026 MPBSE repeat trends</b> + NCERT Class XII high-weightage blueprint areas.",
            ],
            "q_blocks": [
                {
                    "qnum": "Sec I (MCQs)", "prio": "MIMP", "topic": "High-Probability Objective MCQs (1×8 = 8 Marks)", "basis": "2024–2026 Repeat Core", "allow_split": True,
                    "body_html": (
                        "<ol class='sub-list' type='i'>"
                        "<li>If set <span class='expr'>A = {1, 2, 3}</span>, how many equivalence relations contain <span class='expr'>(1, 2)</span>? [(a) 1 (b) 2 (c) 3 (d) 4]</li>"
                        "<li>What is the value of <span class='expr'>cos<sup>−1</sup>(−1/2) + 2 sin<sup>−1</sup>(1/2)</span>? [(a) &pi;/3 (b) 2&pi;/3 (c) &pi; (d) &pi;/2]</li>"
                        "<li>If <i>A</i> is a nonsingular <span class='expr'>3&times;3</span> matrix with <span class='expr'>|A| = 5</span>, then <span class='expr'>|adj A|</span> equals: [(a) 5 (b) 25 (c) 125 (d) 1/5]</li>"
                        "<li>If <i>A</i> and <i>B</i> are symmetric matrices of the same order, then <span class='expr'>AB − BA</span> is always: [(a) Symmetric (b) Skew-symmetric (c) Zero (d) Identity]</li>"
                        "<li>Order and degree of differential equation <span class='expr'>(d<sup>2</sup>y/dx<sup>2</sup>)<sup>2</sup> + cos(dy/dx) = 0</span> are: [(a) Order 2, Deg 2 (b) Order 2, Deg 1 (c) Order 2, Deg Not Defined (d) Order 1, Deg 2]</li>"
                        "<li>The value of <span class='expr'>&icirc;&middot;(&jcirc;&times;k&#770;) + &jcirc;&middot;(k&#770;&times;&icirc;) + k&#770;&middot;(&icirc;&times;&jcirc;)</span> is: [(a) 0 (b) 1 (c) −1 (d) 3]</li>"
                        "<li>Integrating factor (I.F.) of <span class='expr'>x (dy/dx) − y = 2x<sup>2</sup></span> is: [(a) e<sup>−x</sup> (b) x (c) 1/x (d) log x]</li>"
                        "<li>Probability that a leap year selected at random will contain 53 Sundays is: [(a) 1/7 (b) 2/7 (c) 3/7 (d) 5/7]</li>"
                        "</ol>"
                    ),
                },
                {
                    "qnum": "Sec I (Obj 2)", "prio": "MIMP", "topic": "Expected Blanks, True/False & Standard Integrals Match (14 Marks)", "basis": "Asked Every Year 2024–26", "allow_split": True,
                    "body_html": (
                        "<b>A. Fill in the blanks:</b> (i) Principal value range of <span class='expr'>cos<sup>−1</sup> x</span> is ___. (ii) If <span class='expr'>|A| &ne; 0</span>, unique solution of <span class='expr'>AX = B</span> is ___. (iii) If a line has DCs <span class='expr'>l, m, n</span>, then <span class='expr'>l<sup>2</sup>+m<sup>2</sup>+n<sup>2</sup> = ___</span>. (iv) Number of arbitrary constants in particular solution of 4th-order ODE is ___. (v) Minimum value of <span class='expr'>f(x) = x<sup>2</sup> + 2</span> for real <i>x</i> is ___.<br/>"
                        "<b>B. Match Standard Integrals (Top Repeat):</b> Col A: (i) <span class='expr'>&int; dx/(x<sup>2</sup>−a<sup>2</sup>)</span>, (ii) <span class='expr'>&int; dx/(a<sup>2</sup>−x<sup>2</sup>)</span>, (iii) <span class='expr'>&int; dx/&radic;(x<sup>2</sup>+a<sup>2</sup>)</span>, (iv) <span class='expr'>&int; &radic;(a<sup>2</sup>−x<sup>2</sup>)dx</span>, (v) <span class='expr'>&int; tan x dx</span>.<br/>"
                        "<b>C. True/False:</b> (i) Every differentiable function is continuous, but converse need not hold. (ii) Multiplication of diagonal matrices of same order is commutative. (iii) If <span class='expr'>f(x) = |x|</span>, <i>f</i> is differentiable at x = 0. (iv) Independent events satisfy <span class='expr'>P(E&cap;F) = P(E)&middot;P(F)</span>."
                    ),
                },
                {
                    "qnum": "Sec II (2M–3M)", "prio": "MIMP", "topic": "High-Yield Short Questions Q.1–Q.6 (2 & 3 Marks Each)", "basis": "2024–2026 Top Repeats", "allow_split": True,
                    "body_html": (
                        "<b>Q.1 (2M • Repeat 2024/2026).</b> Show that <span class='expr'>R = {(T<sub>1</sub>, T<sub>2</sub>) : T<sub>1</sub> &cong; T<sub>2</sub>}</span> on set of triangles is an equivalence relation, OR prove <span class='expr'>f: N &rarr; N, f(x) = 3x</span> is one-one but not onto.<br/>"
                        "<b>Q.2 (2M • High-Prob).</b> Find simplest form of <span class='expr'>tan<sup>−1</sup>((cos x − sin x)/(cos x + sin x))</span> and prove <span class='expr'>3 sin<sup>−1</sup> x = sin<sup>−1</sup>(3x − 4x<sup>3</sup>)</span>.<br/>"
                        "<b>Q.3 (2M • Repeat 2024/2026).</b> Find rate of change of circle area &amp; circumference when radius grows at <span class='expr'>0.7 cm/s</span> at <span class='expr'>r = 5 cm</span>.<br/>"
                        "<b>Q.4 (2M • Repeat 2025/2026).</b> Find intervals in which <span class='expr'>f(x) = 4x<sup>3</sup> − 6x<sup>2</sup> − 72x + 30</span> is (a) strictly increasing, (b) strictly decreasing.<br/>"
                        "<b>Q.5 (3M • Asked 2024, 2025, 2026).</b> Using integration, find the area bounded by the ellipse <span class='expr'>x<sup>2</sup>/a<sup>2</sup> + y<sup>2</sup>/b<sup>2</sup> = 1</span>.<br/>"
                        "<b>Q.6 (3M • Repeat 2024/2025).</b> Bag I contains 3 red &amp; 4 black balls; Bag II contains 5 red &amp; 6 black balls. One ball is drawn at random and found red. Find probability it came from Bag II."
                    ),
                },
                {
                    "qnum": "Sec III (4M)", "prio": "MIMP", "topic": "Most Expected 4-Mark Long Questions Q.7–Q.12", "basis": "2027 High-Prob Blueprint", "allow_split": True,
                    "body_html": (
                        "<b>Q.7 (4M).</b> Solve linear system using Matrix Method: <span class='expr'>2x + 3y + 3z = 5; x − 2y + z = −4; 3x − y − 2z = 3</span>.<br/>"
                        "<b>Q.8 (4M • Repeat 2025).</b> Find <i>K</i> so <span class='expr'>f(x) = (K cos x)/(&pi; − 2x) [x &ne; &pi;/2], 3 [x = &pi;/2]</span> is continuous at <span class='expr'>x = &pi;/2</span>.<br/>"
                        "<b>Q.9 (4M • Repeat 2024/2026).</b> If <span class='expr'>y = (tan<sup>−1</sup> x)<sup>2</sup></span>, show <span class='expr'>(x<sup>2</sup>+1)<sup>2</sup>y'' + 2x(x<sup>2</sup>+1)y' = 2</span>.<br/>"
                        "<b>Q.10 (4M • Top King's Rule).</b> Evaluate: (a) <span class='expr'>&int;<sub>0</sub><sup>&pi;/2</sup> &radic;(sin x) / (&radic;(sin x) + &radic;(cos x)) dx</span> and (b) <span class='expr'>&int;<sub>0</sub><sup>&pi;</sup> (x sin x)/(1 + cos<sup>2</sup> x) dx</span>.<br/>"
                        "<b>Q.11 (4M).</b> Solve Linear Differential Equation: <span class='expr'>dy/dx + y cot x = 2x + x<sup>2</sup> cot x</span> (<span class='expr'>x &ne; 0</span>).<br/>"
                        "<b>Q.12 (4M • Asked 2024, 2025, 2026).</b> Find shortest distance between lines <span class='expr'>r&#8407; = (&icirc;+2&jcirc;+k&#770;) + &lambda;(&icirc;−&jcirc;+k&#770;)</span> and <span class='expr'>r&#8407; = (2&icirc;−&jcirc;−k&#770;) + &mu;(2&icirc;+&jcirc;+2k&#770;)</span>. Also solve LPP graphically: Maximise <span class='expr'>Z = 4x + y</span> s.t. <span class='expr'>x+y &le; 50, 3x+y &le; 90, x,y &ge; 0</span>."
                    ),
                },
            ],
            "a_blocks": [
                {
                    "qnum": "Sec I", "prio": "MIMP", "topic": "2027 Expected Maths Objective Answers & Explanations", "allow_split": True,
                    "body_html": (
                        "<b>MCQs:</b> (i) <b>(b) 2</b> ({(1,1),(2,2),(3,3),(1,2),(2,1)} &amp; universal set); (ii) <b>(c) &pi;</b> (<span class='expr'>2&pi;/3 + 2(&pi;/6) = &pi;</span>); (iii) <b>(b) 25</b> (<span class='expr'>|A|<sup>3−1</sup> = 5<sup>2</sup></span>); (iv) <b>(b) Skew-symmetric</b>; (v) <b>(c) Order 2, Deg Not Defined</b> (not a polynomial in derivatives due to cos(y')); (vi) <b>(d) 3</b> (1+1+1=3); (vii) <b>(c) 1/x</b> (<span class='expr'>e<sup>−ln x</sup></span>); (viii) <b>(b) 2/7</b> (2 extra days: {Sat,Sun} or {Sun,Mon}).<br/>"
                        "<b>Blanks &amp; Match:</b> Blanks: (i) <span class='expr'>[0, &pi;]</span>; (ii) <span class='expr'>X = A<sup>−1</sup>B</span>; (iii) <b>1</b>; (iv) <b>0</b> (particular solution has no arbitrary constants); (v) <b>2</b> (at x=0). Integrals: <span class='expr'>(1/2a)log|(x−a)/(x+a)|+c</span>; <span class='expr'>(1/2a)log|(a+x)/(a−x)|+c</span>; <span class='expr'>log|x+&radic;(x<sup>2</sup>+a<sup>2</sup>)|+c</span>; <span class='expr'>(x/2)&radic;(a<sup>2</sup>−x<sup>2</sup>)+(a<sup>2</sup>/2)sin<sup>−1</sup>(x/a)+c</span>; <span class='expr'>log|sec x|+c</span>.<br/>"
                        "<b>T/F:</b> (i) <b>True</b>; (ii) <b>True</b>; (iii) <b>False</b> (corner at 0: LHD=-1 &ne; RHD=+1); (iv) <b>True</b>."
                    ),
                },
                {
                    "qnum": "Q.1–Q.12", "prio": "MIMP", "topic": "2027 Expected Maths Step-by-Step Solutions (Q.1–Q.12)", "allow_split": True,
                    "body_html": (
                        "<b>Q.1–Q.4:</b> Equivalence proved via Reflexive/Symmetric/Transitive; <span class='expr'>&pi;/4 − x</span>; <span class='expr'>dC/dt = 1.4&pi; cm/s</span>, <span class='expr'>dA/dt = 2&pi;(5)(0.7) = 7&pi; cm<sup>2</sup>/s</span>; <span class='expr'>f'(x) = 12(x−3)(x+2) &rArr;</span> Inc <span class='expr'>(−&infin;,−2]&cup;[3,&infin;)</span>, Dec <span class='expr'>[−2,3]</span>.<br/>"
                        "<b>Q.5–Q.6:</b> Ellipse Area = <span class='expr'>4(b/a)&int;<sub>0</sub><sup>a</sup> &radic;(a<sup>2</sup>−x<sup>2</sup>)dx = &pi;ab</span>. Bayes: <span class='expr'>P(II|R) = (1/2 &times; 5/11) / (1/2&times;3/7 + 1/2&times;5/11) = 35/68</span>.<br/>"
                        "<b>Q.7–Q.9:</b> Matrix <span class='expr'>|A| = 40 &ne; 0 &rArr; x = 1, y = 2, z = −1</span>; <span class='expr'>lim_{x->&pi;/2} K cos x/(&pi;−2x) = K/2 = 3 &rArr; K = 6</span>; Differentiating <span class='expr'>(1+x<sup>2</sup>)y' = 2 tan<sup>−1</sup>x</span> again gives <span class='expr'>(x<sup>2</sup>+1)<sup>2</sup>y'' + 2x(x<sup>2</sup>+1)y' = 2</span>.<br/>"
                        "<b>Q.10–Q.12:</b> King's rule: (a) <span class='expr'>2I = &pi;/2 &rArr; I = &pi;/4</span>; (b) <span class='expr'>I = &pi;<sup>2</sup>/4</span>. ODE: <span class='expr'>I.F. = e<sup>&int; cot x dx</sup> = sin x &rArr; y sin x = x<sup>2</sup> sin x + C</span>. Shortest distance: <span class='expr'>3/&radic;2</span> units; LPP <span class='expr'>Z<sub>max</sub> = 120 at (30, 0)</span>."
                    ),
                },
            ],
        },
        # =====================================================================
        # CH 02. PHYSICS — 2027 MOST EXPECTED
        # =====================================================================
        {
            "id": 2,
            "name": "Physics (भौतिकशास्त्र)",
            "short": "Physics",
            "code": "210",
            "max_marks": "70 Theory + 30 Practical",
            "q_summary": "25 Obj + 11 Core Derivations/Num",
            "repeat_basis": "Optics/Electrostatics/Semiconductors",
            "prio": "MIMP",
            "instructions": [
                "Targets top recurring NCERT & MPBSE blueprint topics (70 Marks Theory pattern).",
                "Includes Wheatstone Bridge & Full-Wave Rectifier diagrams inside Verified Answers.",
            ],
            "q_blocks": [
                {
                    "qnum": "Sec I (Obj)", "prio": "MIMP", "topic": "High-Probability Physics Objectives (MCQs, Blanks, T/F, One-Word)", "basis": "2024–2026 Repeat Core", "allow_split": True,
                    "body_html": (
                        "<b>A. MCQs:</b> (i) Kirchhoff's Second Law (Loop Rule) is based on conservation of: [(a) Charge (b) Energy (c) Momentum (d) Mass]; (ii) Specific resistance of a conductor depends on: [(a) Length (b) Area (c) Material &amp; temperature (d) Mass]; (iii) Width of depletion layer in p-n junction diode is ~[(a) 1 mm (b) 1 &mu;m (c) 1 nm (d) 1 pm]; (iv) Resistance of an ideal voltmeter is: [(a) Zero (b) Low (c) Infinite (d) 1 &Omega;]; (v) If Young's double-slit setup is immersed in water (n=1.33), fringe width &beta;: [(a) Increases (b) Decreases (c) Unchanged (d) Zero]; (vi) Majority carriers in p-type semiconductor: [(a) Electrons (b) Holes (c) Neutrons (d) Ions].<br/>"
                        "<b>B. Blanks &amp; One-Word:</b> (i) SI unit of magnetic flux is ___ (or Volt&times;sec). (ii) 1 Coulomb = ___ electrons. (iii) Germanium diode threshold voltage &approx; ___ V. (iv) Power factor of pure resistive circuit = ___. (v) Dimensional formula of magnetic permeability &mu;<sub>0</sub>. (vi) Formula for Bohr's n-th orbit energy in H-atom.<br/>"
                        "<b>C. True/False:</b> (i) Electric field inside a hollow charged conductor is zero. (ii) Magnetic field lines always form closed loops. (iii) Conductance of semiconductors decreases on heating. (iv) In &gamma;-decay high-energy photons are emitted."
                    ),
                },
                {
                    "qnum": "Sec II–III", "prio": "MIMP", "topic": "Most Expected 2, 3 & 4-Mark Physics Questions (Q.1–Q.10)", "basis": "2024–2026 Top Repeats", "allow_split": True,
                    "body_html": (
                        "<b>Q.1 (2M • Repeat 2024/2026).</b> State Ampere's circuital law &amp; write 2 properties of diamagnetic vs paramagnetic substances.<br/>"
                        "<b>Q.2 (2M • Repeat 2025/2026).</b> Establish relation between drift velocity &amp; current density (<span class='expr'>J = nev<sub>d</sub></span>) and calculate power &amp; nature of lens of <span class='expr'>P = −5 D</span>.<br/>"
                        "<b>Q.3 (3M • Repeat 2024/2025/2026).</b> Relate EMF <i>E</i>, terminal voltage <i>V</i>, and internal resistance <i>r</i>. Solve: A battery of 12 V and internal resistance <span class='expr'>0.4 &Omega;</span> gives max current = ?<br/>"
                        "<b>Q.4 (3M • High-Prob 2027).</b> State Biot-Savart's law &amp; derive magnetic field at center/axis of a circular current-carrying coil.<br/>"
                        "<b>Q.5 (3M • Repeat 2025/2026).</b> Derive Lens Maker's Formula <span class='expr'>1/f = (n−1)(1/R<sub>1</sub> − 1/R<sub>2</sub>)</span> for thin convex lens.<br/>"
                        "<b>Q.6 (3M • Repeat 2025/2026).</b> State Bohr's three postulates &amp; compute binding energy (in MeV) of <span class='expr'><sub>7</sub>N<sup>14</sup></span> (<span class='expr'>m<sub>N</sub> = 14.00307 u</span>).<br/>"
                        "<b>Q.7 (4M • Repeat 2024/2025).</b> Explain Wheatstone Bridge (principle, circuit diagram, balanced condition <span class='expr'>P/Q = R/S</span>).<br/>"
                        "<b>Q.8 (4M • Repeat 2025/2026).</b> Explain P-N junction diode as a <b>Full-Wave Rectifier</b> with neat circuit diagram and input/output waveforms.<br/>"
                        "<b>Q.9 (4M • Repeat 2024/2026).</b> Derive expression for Series LCR impedance, phase angle &amp; resonance Q-factor, OR explain transformer energy losses.<br/>"
                        "<b>Q.10 (4M • Repeat 2024/2025).</b> Derive refractive index of prism <span class='expr'>&mu; = sin((A+&delta;<sub>m</sub>)/2)/sin(A/2)</span> &amp; write 4 differences between interference and diffraction."
                    ),
                },
            ],
            "a_blocks": [
                {
                    "qnum": "Sec I", "prio": "MIMP", "topic": "2027 Expected Physics Objective Solutions", "allow_split": True,
                    "body_html": (
                        "<b>MCQs:</b> (i) <b>(b) Energy</b> (1st law KCL = Charge, 2nd law KVL = Energy!); (ii) <b>(c) Material &amp; temperature</b>; (iii) <b>(b) 1 &mu;m</b>; (iv) <b>(c) Infinite</b> (ideal ammeter = 0); (v) <b>(b) Decreases</b> (<span class='expr'>&beta;' = &beta;/n</span>); (vi) <b>(b) Holes</b>.<br/>"
                        "<b>Blanks &amp; One-Word:</b> (i) <b>Weber (Wb)</b>; (ii) <span class='expr'>6.25&times;10<sup>18</sup></span>; (iii) <b>0.3 V</b> (Si = 0.7 V); (iv) <b>1</b>; (v) <span class='expr'>[M L T<sup>−2</sup> A<sup>−2</sup>]</span>; (vi) <span class='expr'>E<sub>n</sub> = −13.6/n<sup>2</sup> eV</span>.<br/>"
                        "<b>T/F:</b> (i) <b>True</b>; (ii) <b>True</b>; (iii) <b>False</b> (increases due to exponential rise in carrier concentration); (iv) <b>True</b>."
                    ),
                },
                {
                    "qnum": "Q.1–Q.10", "prio": "MIMP", "topic": "2027 Expected Physics Derivations, Numericals & Diagrams", "allow_split": True,
                    "body_html": (
                        "<div class='svg-wrap'>" + _svg_wheatstone() + " &nbsp; " + _svg_fullwave_rectifier() + "</div>"
                        "<b>Q.1–Q.3:</b> <span class='expr'>&oint;B&#8407;&middot;dl&#8407; = &mu;<sub>0</sub>I</span>; <span class='expr'>f = −20 cm</span> (Concave lens); <span class='expr'>r = R(E/V − 1)</span>; <span class='expr'>I<sub>max</sub> = 12/0.4 = 30 A</span>.<br/>"
                        "<b>Q.4–Q.6:</b> Axial coil <span class='expr'>B = (&mu;<sub>0</sub>NIa<sup>2</sup>)/(2(a<sup>2</sup>+x<sup>2</sup>)<sup>3/2</sup>)</span>; Lens Maker derives from two spherical refractions (<span class='expr'>n<sub>2</sub>/v − n<sub>1</sub>/u = (n<sub>2</sub>−n<sub>1</sub>)/R</span>); Binding energy <span class='expr'>&Delta;m = 0.11236 u &rArr; 104.66 MeV</span>.<br/>"
                        "<b>Q.7–Q.10:</b> Balanced Wheatstone (<span class='expr'>I<sub>g</sub>=0 &rArr; P/Q=R/S</span>); Centre-tap Full-Wave Rectifier uses D1 during +ve half-cycle and D2 during −ve half-cycle for unidirectional DC output; Transformer losses = Copper, Eddy current (laminated core), Hysteresis, Flux leakage; <span class='expr'>Z = &radic;(R<sup>2</sup>+(X<sub>L</sub>−X<sub>C</sub>)<sup>2</sup>), Q = &omega;<sub>r</sub>L/R</span>."
                    ),
                },
            ],
        },
        # =====================================================================
        # CH 03. CHEMISTRY — 2027 MOST EXPECTED
        # =====================================================================
        {
            "id": 3,
            "name": "Chemistry (रसायनशास्त्र)",
            "short": "Chemistry",
            "code": "220",
            "max_marks": "70 Theory + 30 Practical",
            "q_summary": "24 Obj + 10 High-Yield Theory/Org Qs",
            "repeat_basis": "Name Reactions + Kinetics + Electrochem",
            "prio": "MIMP",
            "instructions": [
                "Covers Physical, Inorganic, Coordination, Organic Name Reactions & Biomolecules per 2026–27 NCERT syllabus.",
            ],
            "q_blocks": [
                {
                    "qnum": "Sec I (Obj)", "prio": "MIMP", "topic": "High-Probability Chemistry Objectives (MCQs, Blanks, Match, One-Word)", "basis": "2024–2026 Repeat Core", "allow_split": True,
                    "body_html": (
                        "<b>A. MCQs:</b> (i) Best colligative property to find molar mass of proteins/polymers: [(a) &Delta;T<sub>b</sub> (b) &Delta;T<sub>f</sub> (c) Osmotic pressure (d) RLVP]; (ii) Order of reaction with <span class='expr'>Rate = k[A]<sup>1/2</sup>[B]<sup>3/2</sup></span>: [(a) 1 (b) 2 (c) 3 (d) 1/2]; (iii) Reduction of 1 mol <span class='expr'>Al<sup>3+</sup></span> to Al needs: [(a) 1F (b) 2F (c) 3F (d) 4F]; (iv) <span class='expr'>[Co(NH<sub>3</sub>)<sub>5</sub>Br]SO<sub>4</sub></span> &amp; <span class='expr'>[Co(NH<sub>3</sub>)<sub>5</sub>SO<sub>4</sub>]Br</span> show: [(a) Linkage (b) Hydrate (c) Ionisation (d) Coordination]; (v) Which synthesis gives strictly 1&deg; aliphatic amine (never aniline)? [(a) Hoffmann (b) Gabriel phthalimide (c) Carbylamine (d) Coupling]; (vi) Vitamin deficiency causing Rickets &amp; chemical name of Vitamin B<sub>2</sub>.<br/>"
                        "<b>B. Blanks &amp; T/F:</b> (i) EDTA is ___ ligand. (ii) 2,4,6-trinitrophenol is called ___. (iii) Boiling point order of alkyl halides: RI __ RBr __ RCl __ RF. (iv) van't Hoff factor <i>i</i> for complete dissociation of <span class='expr'>K<sub>2</sub>SO<sub>4</sub></span> is ___. (v) T/F: Specific conductivity increases with dilution. (vi) T/F: Household sugar is glucose."
                    ),
                },
                {
                    "qnum": "Sec II–III", "prio": "MIMP", "topic": "Most Expected 2, 3 & 4-Mark Chemistry Questions (Q.1–Q.10)", "basis": "Top Organic/Physical Repeats", "allow_split": True,
                    "body_html": (
                        "<b>Q.1 (2M • Repeat 2024/2026).</b> State Henry's law &amp; 2 applications; Compute molality of <span class='expr'>2.5 g</span> ethanoic acid in <span class='expr'>75 g</span> benzene.<br/>"
                        "<b>Q.2 (2M • Repeat 2024/2025/2026).</b> Define Specific &amp; Molar conductivity; Why is <span class='expr'>[NiCl<sub>4</sub>]<sup>2−</sup></span> paramagnetic while <span class='expr'>[Ni(CO)<sub>4</sub>]</span> is diamagnetic?<br/>"
                        "<b>Q.3 (3M • Repeat 2024/2025).</b> State Kohlrausch's law &amp; calculate mass of Cu deposited by <span class='expr'>1.5 A</span> current for 10 min in <span class='expr'>CuSO<sub>4</sub></span>.<br/>"
                        "<b>Q.4 (3M • Repeat 2024/2026).</b> Prove that for a 1st-order reaction <span class='expr'>t<sub>99.9%</sub> &approx; 10 t<sub>1/2</sub></span> and <span class='expr'>t<sub>99%</sub> = 2 t<sub>90%</sub></span>.<br/>"
                        "<b>Q.5 (3M • Repeat 2024/2025/2026).</b> Explain Lanthanoid contraction + why <span class='expr'>Cr<sup>2+</sup></span> is reducing and <span class='expr'>Mn<sup>3+</sup></span> oxidising.<br/>"
                        "<b>Q.6 (3M • Top Biomolecules).</b> Define Zwitter ion, Denaturation of proteins &amp; reactions of D-glucose with <span class='expr'>HI, Br<sub>2</sub> water, HNO<sub>3</sub></span>.<br/>"
                        "<b>Q.7 (4M • High-Prob Colligative).</b> Derive molar mass of non-volatile solute from Elevation in Boiling Point or Osmotic Pressure.<br/>"
                        "<b>Q.8–Q.10 (4M • Top Name Reactions).</b> Write equations for: (a) Rosenmund reduction, (b) Cannizzaro vs Aldol condensation, (c) Reimer-Tiemann, (d) Hoffmann Bromamide, (e) Sandmeyer &amp; Diazotisation, (f) Etard &amp; Gatterman-Koch, (g) Finkelstein &amp; Wurtz-Fittig."
                    ),
                },
            ],
            "a_blocks": [
                {
                    "qnum": "Sec I", "prio": "MIMP", "topic": "2027 Expected Chemistry Objective Answers", "allow_split": True,
                    "body_html": (
                        "<b>MCQs:</b> (i) <b>(c) Osmotic pressure</b> (measurable near room temp, avoids polymer degradation); (ii) <b>(b) 2</b>; (iii) <b>(c) 3F</b>; (iv) <b>(c) Ionisation isomerism</b>; (v) <b>(b) Gabriel phthalimide synthesis</b>; (vi) <b>Vitamin D</b> (Rickets), Vit B<sub>2</sub> = <b>Riboflavin</b>.<br/>"
                        "<b>Blanks &amp; T/F:</b> (i) <b>Hexadentate</b>; (ii) <b>Picric acid</b>; (iii) <span class='expr'>RI &gt; RBr &gt; RCl &gt; RF</span>; (iv) <b>3</b>; (v) <b>False</b> (&kappa; decreases on dilution; &Lambda;<sub>m</sub> increases); (vi) <b>False</b> (Sucrose)."
                    ),
                },
                {
                    "qnum": "Q.1–Q.10", "prio": "MIMP", "topic": "2027 Expected Chemistry Numericals & Equations", "allow_split": True,
                    "body_html": (
                        "<b>Q.1–Q.4:</b> <span class='expr'>p = K<sub>H</sub>&chi;</span> (carbonated drinks, deep-sea bends); Molality <span class='expr'>m = (2.5/60)/0.075 = 0.556 mol/kg</span>; Cl<sup>−</sup> weak-field leaves 2 unpaired e<sup>−</sup> in <span class='expr'>[NiCl<sub>4</sub>]<sup>2−</sup></span>; Cu mass <span class='expr'>= 0.296 g</span>; 1st-order <span class='expr'>t<sub>99.9%</sub>/t<sub>1/2</sub> = 3(2.303)/0.693 &approx; 10</span>.<br/>"
                        "<b>Q.5–Q.7:</b> Poor 4<i>f</i> shielding causes Lanthanoid contraction; Glucose + HI &rarr; <i>n</i>-hexane, + Br<sub>2</sub> water &rarr; gluconic acid, + HNO<sub>3</sub> &rarr; saccharic acid; <span class='expr'>M<sub>B</sub> = (1000 K<sub>b</sub> w<sub>B</sub>)/(&Delta;T<sub>b</sub> w<sub>A</sub>) = (w<sub>B</sub>RT)/(&pi;V)</span>.<br/>"
                        "<b>Q.8–Q.10 Reactions:</b> Rosenmund (<span class='expr'>RCOCl + H<sub>2</sub>/Pd-BaSO<sub>4</sub> &rarr; RCHO</span>); Cannizzaro (HCHO &rarr; CH<sub>3</sub>OH + HCOONa); Reimer-Tiemann (Phenol + CHCl<sub>3</sub>/NaOH &rarr; Salicylaldehyde); Hoffmann (<span class='expr'>RCONH<sub>2</sub> + Br<sub>2</sub> + 4NaOH &rarr; RNH<sub>2</sub></span>); Etard (<span class='expr'>PhCH<sub>3</sub> + CrO<sub>2</sub>Cl<sub>2</sub> &rarr; PhCHO</span>)."
                    ),
                },
            ],
        },
        # =====================================================================
        # CH 04. HINDI — 2027 MOST EXPECTED
        # =====================================================================
        {
            "id": 4,
            "name": "Hindi (हिन्दी — आरोह व वितान भाग-2)",
            "short": "Hindi",
            "code": "051",
            "max_marks": "80 Theory + 20 Internal",
            "q_summary": "प्रमुख वस्तुनिष्ठ + व्याकरण, परिचय व निबंध",
            "repeat_basis": "आरोह-2 / वितान-2 / रस-छंद-अलंकार",
            "prio": "IMP",
            "instructions": [
                "सभी प्रश्नों का उत्तर पहले स्वयं लिखें; अंत में दिए गए सत्यापित उत्तर व व्याकरण नियमों से मिलान करें।",
            ],
            "q_blocks": [
                {
                    "qnum": "खण्ड अ (वस्तुनिष्ठ)", "prio": "MIMP", "topic": "2027 सर्वाधिक संभावित वस्तुनिष्ठ प्रश्न (MCQs, रिक्त स्थान, जोड़ी, एक वाक्य)", "basis": "2024–2026 सर्वाधिक दोहराए गए", "allow_split": True,
                    "body_html": (
                        "<b>अ. बहुविकल्पीय प्रश्न:</b> (i) 'रसराज' किस रस को कहा गया है? [(अ) वीर (ब) शृंगार (स) शांत (द) करुण] (ii) भक्तिन का वास्तविक नाम व मूल निवास स्थान: [(अ) लक्ष्मी-झूँसी (ब) दुर्गा-झाँसी] (iii) बाज़ार का जादू किस राह काम करता है? [(अ) कान (ब) आँख] (iv) निपात शब्द पहचानिए: 'कल मैं <b>भी</b> चलूँगा' (v) रेडियो नाटक में नहीं होते: [(अ) संवाद (ब) दृश्य] (vi) भारत में पहला छापाखाना 1556 में कहाँ खुला? [(अ) मुंबई (ब) गोवा]<br/>"
                        "<b>ब. रिक्त स्थान / सत्य-असत्य / जोड़ी:</b> (i) 'रामचरित मानस' की भाषा ___ है। (ii) सौंदलगेकर मास्टर ___ पढ़ाते थे। (iii) दुर्मिल सवैया का दूसरा नाम ___ है। (iv) सिंधु सभ्यता की ईंटों का अनुपात ___ था तथा मुअनजो-दड़ो में धार्मिक स्थान को ___ कहते थे। (v) हिंदी में नेट पत्रकारिता की शुरुआत ___ से हुई। (vi) सत्य/असत्य: शब्द-शक्ति तीन प्रकार की होती है (अभिधा, लक्षणा, व्यंजना); 'जूझ' का हिंदी अनुवाद केशव प्रथम वीर ने किया।"
                    ),
                },
                {
                    "qnum": "खण्ड ब (वर्णनात्मक)", "prio": "MIMP", "topic": "2027 संभावित 2, 3 व 4 अंक के प्रश्न (प्र.1–प्र.8)", "basis": "MPBSE 2026–27 ब्लूप्रिंट", "allow_split": True,
                    "body_html": (
                        "<b>प्र.1 (2M):</b> छायावाद एवं प्रयोगवाद की दो-दो विशेषताएँ व प्रमुख कवि; अथवा रीतिकाल का परिचय।<br/>"
                        "<b>प्र.2 (2M • 100% पैटर्न):</b> दो अंतर लिखिए— (क) महाकाव्य बनाम खण्डकाव्य, (ख) कहानी बनाम उपन्यास, (ग) आत्मकथा बनाम जीवनी, (घ) नाटक बनाम एकांकी।<br/>"
                        "<b>प्र.3 (2M):</b> परिभाषा व उदाहरण— संदेह बनाम भ्रांतिमान अलंकार, विरोधाभास अलंकार, सोरठा छंद, तथा राष्ट्रभाषा बनाम राजभाषा में अंतर।<br/>"
                        "<b>प्र.4 (2M • शुद्धीकरण):</b> वाक्य शुद्ध कीजिए: (i) 'उसके पास केवल मात्र दो सौ रुपये हैं', (ii) 'महादेवी वर्मा विद्वान महिला थी', (iii) 'ललिता एक फूलों की माला लाई', (iv) 'श्रीकृष्ण के अनेकों नाम हैं'।<br/>"
                        "<b>प्र.5 (3M):</b> काव्यगत व साहित्यिक परिचय (दो रचनाएँ, भावपक्ष/भाषा-शैली, साहित्य में स्थान): हरिवंशराय बच्चन, रघुवीर सहाय, महादेवी वर्मा, हजारीप्रसाद द्विवेदी।<br/>"
                        "<b>प्र.6 (4M • प्रमुख सन्दर्भ-प्रसंग):</b> *आत्मपरिचय*, *पतंग*, *उषा*, *कवितावली* (तुलसीदास) पद्यांश तथा *बाज़ार दर्शन*, *पहलवान की ढोलक*, *शिरीष के फूल* गद्यांश।<br/>"
                        "<b>प्र.7 (4M • पत्र):</b> नगर निगम निगमायुक्त को नियमित जल आपूर्ति हेतु आवेदन अथवा मण्डल सचिव भोपाल को द्वितीय अंकसूची हेतु आवेदन।<br/>"
                        "<b>प्र.8 (4M • निबंध):</b> रूपरेखा सहित निबंध — पर्यावरण सुरक्षा, अंतरिक्ष में भारत, आधुनिक तकनीक व एआई, विद्यार्थी जीवन में अनुशासन।"
                    ),
                },
            ],
            "a_blocks": [
                {
                    "qnum": "खण्ड अ–ब", "prio": "MIMP", "topic": "2027 संभावित हिन्दी आदर्श उत्तर एवं व्याख्या", "allow_split": True,
                    "body_html": (
                        "<b>वस्तुनिष्ठ उत्तर:</b> (i) <b>शृंगार रस</b>; (ii) <b>लक्ष्मी (लछमिन), झूँसी (प्रयागराज)</b>; (iii) <b>आँख की राह</b>; (iv) <b>भी</b>; (v) <b>दृश्य</b>; (vi) <b>गोवा (1556)</b>। रिक्त स्थान: (i) <b>अवधी</b>; (ii) <b>मराठी</b>; (iii) <b>चंद्रकला छंद</b> (24 वर्ण); (iv) <b>1:2:4</b>, <b>कॉलेज ऑफ प्रीस्ट्स</b>; (v) <b>वेब दुनिया</b>; (vi) दोनों <b>सत्य</b>।<br/>"
                        "<b>प्र.1–प्र.4 उत्तर:</b> छायावाद: प्रकृति चित्रण व वैयक्तिकता (प्रसाद, महादेवी); प्रयोगवाद: नवीन उपमान व यथार्थ (अज्ञेय, मुक्तिबोध); महाकाव्य (*कामायनी*, समग्र जीवन) vs खण्डकाव्य (*पंचवटी*, एक खंड); <b>प्र.4 शुद्धि:</b> (i) 'केवल' हटाकर/एक रखकर; (ii) '<b>विदुषी</b> महिला थीं'; (iii) '<b>फूलों की एक माला</b>'; (iv) '<b>अनेक</b> नाम हैं'।<br/>"
                        "<b>प्र.5–प्र.8 परीक्षा टिप:</b> परिचय में ठीक 2 रचनाएँ (बच्चन: *मधुशाला, निशा निमंत्रण*; महादेवी: *यामा, स्मृति की रेखाएँ*), सन्दर्भ में पाठ व रचनाकार का नाम, पत्र में औपचारिक प्रारूप तथा निबंध में प्रारंभ में 5–6 बिंदुओं की रूपरेखा अनिवार्य रूप से लिखें।"
                    ),
                },
            ],
        },
        # =====================================================================
        # CH 05. ENGLISH — 2027 MOST EXPECTED
        # =====================================================================
        {
            "id": 5,
            "name": "English (General / Compulsory — Flamingo & Vistas)",
            "short": "English",
            "code": "052",
            "max_marks": "80 Theory + 20 Internal",
            "q_summary": "Reading + Writing + Grammar + Flamingo/Vistas",
            "repeat_basis": "Grammar Traps + Core Extracts",
            "prio": "IMP",
            "instructions": [
                "Follows exact 80-mark MPBSE split: Sec A Reading (14M), Sec B Writing (12M), Sec C Grammar (10M), Sec D Literature (44M).",
            ],
            "q_blocks": [
                {
                    "qnum": "Sec A & B", "prio": "MIMP", "topic": "2027 Expected Reading, Note-Making & Writing Skills (26 Marks)", "basis": "2024–2026 Identical Pattern", "allow_split": True,
                    "body_html": (
                        "<b>Q.1–Q.2 (Reading • 14M):</b> Expect 1 unseen factual/reflective passage with 10 MCQs (10M: main idea, synonym/antonym, noun/verb/adjective conversion) + 1 passage for <b>Note-Making with abbreviations (3M) &amp; Title (1M)</b> (tested on Meditation/Reading habits across 2024–2026).<br/>"
                        "<b>Q.3 (4M):</b> Draft a <b>Notice</b> (Inter-School Debate / Discipline / Cultural Fest) OR Classified <b>Advertisement</b> (For Sale: Bike/Household goods) / Public Poster (Say No to Drugs / Save Water).<br/>"
                        "<b>Q.4 (4M):</b> <b>Application to Principal</b> (Extra Classes / TC / Fee Concession) OR <b>Letter to Editor / Municipal Commissioner</b> (Road Accidents / Irregular Water Supply) OR Congratulatory Letter to Friend.<br/>"
                        "<b>Q.5 (4M):</b> 120-word <b>Paragraph / Report</b>: Importance of Computers &amp; AI, Clean India Green India, Role of Youth, or School Annual/Sports Day Report."
                    ),
                },
                {
                    "qnum": "Sec C (10M)", "prio": "MIMP", "topic": "2027 Must-Practice Grammar Fillers & Do As Directed (10 Marks)", "basis": "100% Repeat Grammar Rules", "allow_split": True,
                    "body_html": (
                        "<b>A. Fill in the blanks (Most Repeated):</b> (i) He ___ football since morning. (played / has been playing) (ii) Table is made ___ wood. (of / from) (iii) Mohan is senior/superior ___ Rakesh. (than / to) (iv) She works hard ___ she may pass. (so that / though) (v) Would you like ___ tea? (some / any) (vi) ___ Ganga is a holy river. (A / The) (vii) How ___ milk do you buy? (many / much)<br/>"
                        "<b>B. Do as directed (High-Probability Transformations):</b> (i) As soon as the thief saw the policeman, he ran away. (<i>Rewrite using 'No sooner...than'</i>) (ii) I know him. (<i>Change the voice</i>) (iii) He shut the door. (<i>Negative sentence</i>) (iv) If you do not work hard, you will fail. (<i>Use 'Unless'</i>) (v) The tea is so hot that I cannot drink it. (<i>Use 'too...to'</i>) (vi) He had his lunch. (<i>Change into Past Perfect</i>)"
                    ),
                },
                {
                    "qnum": "Sec D (44M)", "prio": "MIMP", "topic": "2027 Top Expected Flamingo & Vistas Short/Long Questions", "basis": "Core Chapter Repeats", "allow_split": True,
                    "body_html": (
                        "<b>Flamingo Prose:</b> (i) What was put on the bulletin board? (*Last Lesson*); (ii) Hazards of glass bangle industry &amp; Saheb at tea stall (*Lost Spring*); (iii) How instructor built a swimmer out of Douglas (*Deep Water*); (iv) Why crofter welcomed peddler &amp; Edla's doubts (*The Rattrap*); (v) Why Gandhi agreed to 25% refund &amp; Lucknow 1916 meeting (*Indigo*).<br/>"
                        "<b>Flamingo Poetry:</b> (i) Young trees sprinting &amp; 'late winter's moon' (*My Mother at Sixty-Six*, Kamla Das); (ii) Sadness &amp; what Earth teaches (*Keeping Quiet*, Neruda); (iii) Central idea of *A Thing of Beauty* (Keats) &amp; *Aunt Jennifer's Tigers* (Adrienne Rich).<br/>"
                        "<b>Vistas:</b> (i) Third Level as medium of escape (*Third Level*); (ii) Astrologer prophecy &amp; revenge of 100th wooden tiger (*Tiger King*); (iii) Dr Sadao &amp; Hana helping the American POW (*The Enemy*); (iv) Character sketch of Mr Lamb &amp; Derry (*On the Face of It*)."
                    ),
                },
            ],
            "a_blocks": [
                {
                    "qnum": "Sec A–D", "prio": "MIMP", "topic": "2027 Expected English Verified Answers & Grammar Explanations", "allow_split": True,
                    "body_html": (
                        "<b>Sec C Blanks:</b> (i) <b>has been playing</b> ('since morning' requires Present Perfect Continuous); (ii) <b>of</b> (material intact; use 'from' when chemically altered like paper/curd); (iii) <b>to</b> (Latin comparatives <i>senior, junior, superior, prior</i> always take 'to'); (iv) <b>so that</b> (purpose clause with <i>may</i>); (v) <b>some</b> (polite requests/offers); (vi) <b>The</b> (unique rivers); (vii) <b>much</b> (uncountable noun).<br/>"
                        "<b>Sec C Do as Directed:</b> (i) <i>No sooner did the thief see the policeman than he ran away.</i> (always 'did + V1' + 'than'!); (ii) <i>He is known to me.</i> ('know' takes 'to', never 'by'); (iii) <i>He did not shut the door.</i> (since 'He shut' lacks -s, it is V2 Past!); (iv) <i>Unless you work hard, you will fail.</i>; (v) <i>The tea is too hot for me to drink.</i>; (vi) <i>He had had his lunch.</i><br/>"
                        "<b>Sec D Marking Key:</b> *Last Lesson* = Order from Berlin banning French in Alsace/Lorraine; *Indigo* = 25% broke landlords' deadlock; *My Mother at Sixty-Six* = Sprinting trees contrast aging mother's pale winter-moon face; *The Enemy* = Medical duty above narrow nationalism; *Tiger King* = Wooden splinter infection fulfills prophecy."
                    ),
                },
            ],
        },
    ]
