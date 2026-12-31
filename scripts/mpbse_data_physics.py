"""
Complete 3-Year MP Board Class 12 Physics (Code 210, 70 Marks) PYQ Data:
  - 2026 Main (Code 265307, Set-A): Q.1–Q.20 + Complete Verified Explanations
  - 2025 Main (Code 202535, Set-A): Q.1–Q.20 + Complete Verified Explanations
  - 2024 Main (Code I-0768, Set-A): Q.1–Q.20 + Complete Verified Explanations
"""
from __future__ import annotations


def _svg_wheatstone() -> str:
    return (
        "<svg viewBox='0 0 310 110' width='255' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<rect x='1' y='1' width='308' height='108' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='155' y='13' text-anchor='middle' font-size='8.5' font-weight='700' fill='#0F294A'>Balanced Wheatstone Bridge: P/Q = R/S (I_g = 0)</text>"
        "<polygon points='85,54 155,22 225,54 155,86' fill='none' stroke='#0369A1' stroke-width='1.6'/>"
        "<line x1='155' y1='22' x2='155' y2='86' stroke='#059669' stroke-width='1.5'/>"
        "<circle cx='155' cy='54' r='9.5' fill='#ECFDF5' stroke='#059669' stroke-width='1.4'/>"
        "<text x='155' y='57.5' text-anchor='middle' font-size='9' font-weight='700' fill='#059669'>G</text>"
        "<text x='110' y='34' font-size='8.5' font-weight='700' fill='#0F294A'>P</text>"
        "<text x='194' y='34' font-size='8.5' font-weight='700' fill='#0F294A'>Q</text>"
        "<text x='110' y='80' font-size='8.5' font-weight='700' fill='#0F294A'>R</text>"
        "<text x='194' y='80' font-size='8.5' font-weight='700' fill='#0F294A'>S</text>"
        "<polyline points='85,54 55,54 55,98 255,98 255,54 225,54' fill='none' stroke='#0F294A' stroke-width='1.2'/>"
        "<rect x='138' y='92' width='34' height='11' rx='3' fill='#FEF3C7' stroke='#D97706'/>"
        "<text x='155' y='100' text-anchor='middle' font-size='7.5' font-weight='700' fill='#92400E'>Cell E</text>"
        "</svg>"
    )


def get_physics_subject() -> dict:
    return {
        "id": 2,
        "name": "Physics (भौतिकशास्त्र)",
        "short": "Physics",
        "code": "210",
        "max_marks": "70 Theory + 30 Practical",
        "total_qs": "20 Questions",
        "prio": "MIMP",
        "years": [
            # =================================================================
            # 2026 PHYSICS (265307_A)
            # =================================================================
            {
                "year": "2026",
                "paper_code": "265307 (Set-A)",
                "max_marks": 70,
                "duration": "3 Hours",
                "total_qs": "20 Questions",
                "instructions": [
                    "All questions are compulsory. Q.1, Q.2, Q.4 carry 6 marks each; Q.3, Q.5 carry 5 marks each (28 objective marks).",
                    "Q.6–Q.12 carry 2 marks (~30 words); Q.13–Q.16 carry 3 marks (~75 words); Q.17–Q.20 carry 4 marks (~120 words) with OR choices.",
                ],
                "q_blocks": [
                    {
                        "qnum": "Q.1", "topic": "Choose Correct Option (MCQs)", "marks": "1×6 = 6", "allow_split": True,
                        "body_html": (
                            "<ol class='sub-list' type='a'>"
                            "<li>The size of ideal dipole is _______.<div class='opt-inline'><span>(i) Zero</span><span>(ii) Infinite</span><span>(iii) One</span><span>(iv) None of the above</span></div></li>"
                            "<li>The standard potential of earth is _______.<div class='opt-inline'><span>(i) Zero</span><span>(ii) Infinite</span><span>(iii) One</span><span>(iv) None of the above</span></div></li>"
                            "<li>The wavelength range of infra-red waves is _______.<div class='opt-inline'><span>(i) 400 nm to 700 nm</span><span>(ii) 1 nm to 400 nm</span><span>(iii) 1 mm to 0.1 m</span><span>(iv) 700 nm to 1 mm</span></div></li>"
                            "<li>If angle of incidence for a surface is <span class='expr'>60&deg;</span>, then angle of reflection at that plane will be:<div class='opt-inline'><span>(i) 30&deg;</span><span>(ii) 45&deg;</span><span>(iii) 75&deg;</span><span>(iv) 60&deg;</span></div></li>"
                            "<li>The specific charge of electron is:<div class='opt-inline'><span>(i) 1.9&times;10<sup>−31</sup> C/kg</span><span>(ii) 1.6&times;10<sup>−19</sup> C/kg</span><span>(iii) 1.76&times;10<sup>11</sup> C/kg</span><span>(iv) 1.76&times;10<sup>−11</sup> C/kg</span></div></li>"
                            "<li>In P-n junction diode the width of depletion layer is:<div class='opt-inline'><span>(i) 1 m</span><span>(ii) 1 &mu;m</span><span>(iii) 1 nm</span><span>(iv) 1 pm</span></div></li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.2–Q.5", "topic": "Match, One-Sentence, Blanks & True/False (22 Marks)", "marks": "22", "allow_split": True,
                        "body_html": (
                            "<b>Q.2 Match Columns (1&times;6=6):</b> Col A: (a) Electric flux, (b) Potential gradient, (c) Magnetic flux, (d) Motional emf, (e) Magnetic field inside solenoid, (f) Magnetic field at any end of solenoid. Col B: (i) <span class='expr'>&mu;<sub>0</sub>nI</span>, (ii) Volt&times;second, (iii) <span class='expr'>&mu;<sub>0</sub>nI/2</span>, (iv) Volt&times;meter, (v) <span class='expr'>Volt&times;meter<sup>−1</sup></span>, (vi) Volt.<br/>"
                            "<b>Q.3 Answer in one sentence (1&times;5=5):</b> (a) State Ohm's law in terms of current density, specific conductance and electric field intensity. (b) Dimensional formula of magnetic permeability. (c) Formula of impedance of LCR circuit. (d) In refraction of light, which property remains unchanged? (e) Majority charge carrier in P-type semiconductor.<br/>"
                            "<b>Q.4 Fill in the blanks (1&times;6=6):</b> (a) Magnetic flux density is ___ quantity. (b) Lamps of ___ rays kill germs in water purifiers. (c) For unpolarized wave displacement changes randomly while always remaining ___ to propagation direction. (d) Rest mass of photon is ___. (e) Value of Planck's constant is ___. (f) For germanium diode threshold voltage is nearly ___ volt.<br/>"
                            "<b>Q.5 True or False (1&times;5=5):</b> (a) Quality factor is <span class='expr'>&omega;<sub>r</sub>L/R</span>. (b) Energy redistribution takes place in diffraction. (c) By heating, sufficient thermal energy can free electrons out of metal. (d) In &gamma;-decay low energy photons are emitted. (e) On increasing temperature of semiconductors, their conductance becomes less."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.12", "topic": "2-Mark Short Questions (Electrostatics, Current, Magnetism, Optics, Modern)", "marks": "2×7 = 14", "allow_split": True,
                        "body_html": (
                            "<b>Q.6.</b> Show electric flux through surface parallel to electric field is zero. <b>OR</b> What is volume charge density? Write SI unit.<br/>"
                            "<b>Q.7.</b> What are ohmic and non-ohmic resistances? <b>OR</b> What is internal resistance? Write its dimensional formula.<br/>"
                            "<b>Q.8.</b> State Ampere's circuital law. <b>OR</b> Write two differences between diamagnetic and paramagnetic substances.<br/>"
                            "<b>Q.9.</b> Write two properties of electromagnetic waves. <b>OR</b> Names of EM waves in decreasing order of frequencies.<br/>"
                            "<b>Q.10.</b> Power of lens is <span class='expr'>−5 D</span>; find focal length &amp; name of lens. <b>OR</b> Telescope <span class='expr'>f<sub>o</sub>=144 cm, f<sub>e</sub>=6.0 cm</span>; find magnifying power and separation.<br/>"
                            "<b>Q.11.</b> What is de-Broglie wave? Write formula for moving particle. <b>OR</b> Write Einstein's photoelectric equation.<br/>"
                            "<b>Q.12.</b> Using Bohr's model, calculate hydrogen electron energy for <span class='expr'>n=1, 2</span>. <b>OR</b> Calculate energy equivalent of <span class='expr'>1 g</span> of substance."
                        ),
                    },
                    {
                        "qnum": "Q.13–Q.20", "topic": "3-Mark & 4-Mark Derivations & Long Questions", "marks": "28", "allow_split": True,
                        "body_html": (
                            "<b>Q.13 (3M).</b> Define drift velocity &amp; relate current density with drift velocity. <b>OR</b> Relate internal resistance, emf and terminal voltage.<br/>"
                            "<b>Q.14 (3M).</b> Sensitivity of moving coil galvanometer, formula &amp; conditions for max value. <b>OR</b> Explain Biot-Savart's law.<br/>"
                            "<b>Q.15 (3M).</b> Three postulates of Bohr's atomic model. <b>OR</b> What is nuclear force? Write two properties.<br/>"
                            "<b>Q.16 (3M).</b> Three differences between N-type and P-type semiconductors. <b>OR</b> P-N junction diode as half-wave rectifier (Principle, Circuit, Working).<br/>"
                            "<b>Q.17 (4M).</b> Derive refraction at convex spherical surface <span class='expr'>n/v − 1/u = (n−1)/R</span>. <b>OR</b> Focal length of two thin lenses in contact.<br/>"
                            "<b>Q.18 (4M).</b> Derive electric potential due to a point charge. <b>OR</b> Equivalent capacitance in series &amp; parallel combinations.<br/>"
                            "<b>Q.19 (4M).</b> Explain energy losses in a transformer. <b>OR</b> State Faraday's laws of EMI and explain second law.<br/>"
                            "<b>Q.20 (4M).</b> Define critical angle, relate with refractive index &amp; state conditions for TIR. <b>OR</b> Explain: (i) why frequency stays same during reflection/refraction, (ii) does reduced speed in denser medium mean reduced energy, (iii) what determines intensity in photon picture?"
                        ),
                    },
                ],
                "a_blocks": [
                    {
                        "qnum": "Q.1–Q.5", "prio": "MIMP", "topic": "Verified Objective Key (MP Board 2026 • Q.1–Q.5)", "allow_split": True,
                        "body_html": (
                            "<b>Q.1 MCQs:</b> (a) <b>(i) Zero</b> (point dipole separation &rarr; 0); (b) <b>(i) Zero</b> (Earth is taken as zero reference potential); (c) <b>(iv) 700 nm to 1 mm</b>; (d) <b>(iv) 60&deg;</b> (angle of reflection = angle of incidence); (e) <b>(iii) 1.76&times;10<sup>11</sup> C/kg</b> (<span class='expr'>e/m = 1.6&times;10<sup>−19</sup> / 9.11&times;10<sup>−31</sup></span>); (f) <b>(ii) 1 &mu;m</b> (<span class='expr'>~10<sup>−6</sup> m</span>).<br/>"
                            "<b>Q.2 Match:</b> (a)&rarr;(iv) <span class='expr'>Volt&middot;m</span>; (b)&rarr;(v) <span class='expr'>V&middot;m<sup>−1</sup></span>; (c)&rarr;(ii) <span class='expr'>Volt&middot;s (Wb)</span>; (d)&rarr;(vi) <span class='expr'>Volt</span>; (e)&rarr;(i) <span class='expr'>&mu;<sub>0</sub>nI</span>; (f)&rarr;(iii) <span class='expr'>&mu;<sub>0</sub>nI/2</span>.<br/>"
                            "<b>Q.3 One-sentence:</b> (a) <span class='expr'>J&#8407; = &sigma; E&#8407;</span>; (b) <span class='expr'>[M L T<sup>−2</sup> A<sup>−2</sup>]</span>; (c) <span class='expr'>Z = &radic;(R<sup>2</sup> + (X<sub>L</sub> − X<sub>C</sub>)<sup>2</sup>)</span>; (d) <b>Frequency</b> remains unchanged; (e) <b>Holes</b>.<br/>"
                            "<b>Q.4 Blanks:</b> (a) <b>Vector</b>; (b) <b>Ultraviolet (UV)</b>; (c) <b>Perpendicular</b>; (d) <b>Zero</b>; (e) <span class='expr'>6.626&times;10<sup>−34</sup> J&middot;s</span>; (f) <span class='expr'>0.3</span> V.<br/>"
                            "<b>Q.5 T/F:</b> (a) <b>True</b>; (b) <b>True</b> (diffraction redistributes wave intensity while conserving energy); (c) <b>True</b> (thermionic emission); (d) <b>False</b> (&gamma;-decay emits high-energy photons in keV–MeV range); (e) <b>False</b> (semiconductor conductance increases with temperature)."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.20", "prio": "MIMP", "topic": "Verified Subjective & Numerical Solutions (MP Board 2026 • Q.6–Q.20)", "allow_split": True,
                        "body_html": (
                            "<b>Q.6:</b> Area vector <span class='expr'>dA&#8407;</span> is perpendicular to surface, hence <span class='expr'>&perp; E&#8407; (&theta;=90&deg;) &rArr; &phi; = EA cos 90&deg; = 0</span>. <i>OR:</i> <span class='expr'>&rho; = dq/dV</span>, SI unit <span class='expr'>C/m<sup>3</sup></span>.<br/>"
                            "<b>Q.7:</b> Ohmic obey <span class='expr'>V&propto;I</span> linearly (metals); non-ohmic give curved V–I (diodes). <i>OR:</i> Resistance offered by electrolyte/electrodes inside cell, <span class='expr'>[M L<sup>2</sup> T<sup>−3</sup> A<sup>−2</sup>]</span>.<br/>"
                            "<b>Q.8:</b> <span class='expr'>&oint; B&#8407;&middot;dl&#8407; = &mu;<sub>0</sub> I<sub>enc</sub></span>. <i>OR:</i> Diamagnetic are weakly repelled (<span class='expr'>&chi; &lt; 0</span>); paramagnetic weakly attracted (<span class='expr'>&chi; &gt; 0</span>).<br/>"
                            "<b>Q.9:</b> Transverse nature, speed <span class='expr'>c = 3&times;10<sup>8</sup> m/s</span> in vacuum. <i>OR:</i> Gamma &gt; X-rays &gt; UV &gt; Visible &gt; IR &gt; Microwaves &gt; Radio.<br/>"
                            "<b>Q.10:</b> <span class='expr'>f = 1/P = −0.2 m = −20 cm</span> (Concave lens). <i>OR:</i> <span class='expr'>m = f<sub>o</sub>/f<sub>e</sub> = 144/6 = 24</span>, <span class='expr'>L = 144 + 6 = 150 cm</span>.<br/>"
                            "<b>Q.11:</b> Matter wave <span class='expr'>&lambda; = h/(mv) = h/p</span>. <i>OR:</i> <span class='expr'>h&nu; = &phi;<sub>0</sub> + K<sub>max</sub></span>.<br/>"
                            "<b>Q.12:</b> <span class='expr'>E<sub>n</sub> = −13.6/n<sup>2</sup> eV &rArr; E<sub>1</sub> = −13.6 eV, E<sub>2</sub> = −3.4 eV</span>. <i>OR:</i> <span class='expr'>E = mc<sup>2</sup> = 10<sup>−3</sup>&times;(3&times;10<sup>8</sup>)<sup>2</sup> = 9&times;10<sup>13</sup> J</span>.<br/>"
                            "<b>Q.13–Q.16:</b> <span class='expr'>J = n e v<sub>d</sub></span>; <span class='expr'>r = R(E/V − 1)</span>; Galv. current sensitivity <span class='expr'>S<sub>I</sub> = NBA/k</span> (maximize N,B,A, minimize k); Biot-Savart <span class='expr'>dB = (&mu;<sub>0</sub>/4&pi;)(I dl sin&theta;/r<sup>2</sup>)</span>; Half-wave rectifier conducts only on positive half-cycles using 1 diode.<br/>"
                            "<b>Q.17–Q.20:</b> Refraction formula via paraxial Snell's law (<span class='expr'>n<sub>2</sub>/v − n<sub>1</sub>/u = (n<sub>2</sub>−n<sub>1</sub>)/R</span> &rArr; divide by n<sub>1</sub>); Point charge <span class='expr'>V = kq/r</span>; Transformer losses: copper (I<sup>2</sup>R), eddy current (laminated core), hysteresis, flux leakage; <span class='expr'>n = 1/sin i<sub>c</sub></span> (conditions: denser&rarr;rarer &amp; <span class='expr'>i &gt; i<sub>c</sub></span>). For Q.20(OR): frequency depends only on source; energy carried depends on intensity/photon flux, not speed; in photon picture intensity depends on number of photons per unit area per unit time."
                        ),
                    },
                ],
            },
            # =================================================================
            # 2025 PHYSICS (202535_A)
            # =================================================================
            {
                "year": "2025",
                "paper_code": "202535 (Set-A)",
                "max_marks": 70,
                "duration": "3 Hours",
                "total_qs": "20 Questions",
                "instructions": [
                    "All questions compulsory. Q.1, Q.2, Q.4 carry 6 marks; Q.3, Q.5 carry 5 marks (28 objective marks).",
                    "Q.6–Q.12 carry 2M (~30 words); Q.13–Q.16 carry 3M (~75 words); Q.17–Q.20 carry 4M (~120 words) with OR options.",
                ],
                "q_blocks": [
                    {
                        "qnum": "Q.1", "topic": "Choose Correct Option (MCQs)", "marks": "1×6 = 6", "allow_split": True,
                        "body_html": (
                            "<ol class='sub-list' type='a'>"
                            "<li>Majority charge carriers in n-type semiconductors are:<div class='opt-inline'><span>(i) Electrons</span><span>(ii) Holes</span><span>(iii) Neutrons</span><span>(iv) Moving ion</span></div></li>"
                            "<li>Dielectric constant of air:<div class='opt-inline'><span>(i) Infinity</span><span>(ii) Zero</span><span>(iii) One</span><span>(iv) Two</span></div></li>"
                            "<li>Moving charge produce:<div class='opt-inline'><span>(i) Only magnetic field</span><span>(ii) Only electric field</span><span>(iii) Magnetic and electric field both</span><span>(iv) Neither</span></div></li>"
                            "<li>First law of Kirchhoff of current distribution follows:<div class='opt-inline'><span>(i) Energy conservation</span><span>(ii) Charge conservation</span><span>(iii) Momentum</span><span>(iv) Mass</span></div></li>"
                            "<li>Which phenomenon does not reveal wave nature of light?<div class='opt-inline'><span>(i) Photo electric effect</span><span>(ii) Interference</span><span>(iii) Diffraction</span><span>(iv) Polarisation</span></div></li>"
                            "<li>Who discovered the photo electric effect?<div class='opt-inline'><span>(i) Lenz</span><span>(ii) Maxwell</span><span>(iii) J.J. Thomson</span><span>(iv) Heinrich Hertz</span></div></li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.2–Q.5", "topic": "Blanks, True/False, Match Column & One-Sentence (22 Marks)", "marks": "22", "allow_split": True,
                        "body_html": (
                            "<b>Q.2 Fill in blanks (1&times;6=6):</b> (a) 1 C charge has ___ electrons. (b) The ___ to field line at a point gives resultant B direction. (c) Nature of EM wave propagation is ___. (d) ___ of light shows redistribution of energy. (e) In TIR, refractive angle is ___ when i = critical angle. (f) Simple microscope is a converging lens of ___ focal length.<br/>"
                            "<b>Q.3 True/False (1&times;5=5):</b> (a) Inside a conductor, electrostatic field is zero. (b) Magnetic field lines always form closed loops. (c) Frequency is maximum for long radio waves. (d) For unpolarised wave displacement remains constant w.r.t. time. (e) Average AC over a full cycle is zero.<br/>"
                            "<b>Q.4 Match Columns (1&times;6=6):</b> Col A: (a) Intensity of light, (b) Frequency of light, (c) Work function, (d) Matter waves, (e) Threshold frequency, (f) Particle nature of light. Col B: (i) Min energy to emit electrons, (ii) Min freq to emit electrons, (iii) Frequency of photon, (iv) Number of photons, (v) Moving particle, (vi) Photon, (vii) Einstein.<br/>"
                            "<b>Q.5 Answer in one sentence (1&times;5=5):</b> (a) Mathematical form of quantisation of charge. (b) Order of frequency of visible light. (c) Power of lens with +0.5 m focal length. (d) SI unit of mutual inductance. (e) Root mean square value of AC."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.20", "topic": "Subjective Numericals, Short & Long Questions (42 Marks)", "marks": "42", "allow_split": True,
                        "body_html": (
                            "<b>Q.6 (2M).</b> Intrinsic vs Extrinsic semiconductors (2 diffs). <b>OR</b> Why semiconductors conduct at higher temp?<br/>"
                            "<b>Q.7 (2M).</b> Ionization energy. <b>OR</b> Significance of negative energy of orbital electron.<br/>"
                            "<b>Q.8 (2M).</b> Malus law. <b>OR</b> Polarised vs Unpolarised light (2 diffs).<br/>"
                            "<b>Q.9 (2M).</b> Why AC of same voltage is more dangerous/powerful than DC? <b>OR</b> Why transformer core is laminated?<br/>"
                            "<b>Q.10 (2M).</b> Lenz's law. <b>OR</b> Why sparks occur when circuit cuts off suddenly?<br/>"
                            "<b>Q.11 (2M).</b> Battery emf <span class='expr'>12V, r=0.4&Omega;</span>; max current? <b>OR</b> <span class='expr'>E=10V, r=3&Omega;, I=0.5A</span>; find external R.<br/>"
                            "<b>Q.12 (2M).</b> Define capacitance &amp; SI unit. <b>OR</b> Why potential inside hollow charged conductor is constant?<br/>"
                            "<b>Q.13 (3M).</b> Electric field on axial line of dipole. <b>OR</b> Coulomb's law from Gauss's theorem.<br/>"
                            "<b>Q.14 (3M).</b> Torque on bar magnet in uniform B. <b>OR</b> Mutual inductance of two concentric plane coils.<br/>"
                            "<b>Q.15 (3M).</b> Relate real depth, apparent depth and refractive index. <b>OR</b> Lens maker's formula.<br/>"
                            "<b>Q.16 (3M).</b> Electron speed in H-atom for <span class='expr'>n=1,2,3</span>. <b>OR</b> Binding energy (MeV) of <span class='expr'><sub>7</sub>N<sup>14</sup></span> given <span class='expr'>m<sub>N</sub>=14.00307 u</span>.<br/>"
                            "<b>Q.17 (4M).</b> Parallel plate capacitor C &amp; 2 factors. <b>OR</b> Wheatstone bridge (principle, circuit, balance condition, 1 use).<br/>"
                            "<b>Q.18 (4M).</b> Magnetic field on axis of circular current loop. <b>OR</b> A.C. Generator (principle, diagram, working).<br/>"
                            "<b>Q.19 (4M).</b> Prism refractive index formula. <b>OR</b> Interference vs Diffraction (4 diffs).<br/>"
                            "<b>Q.20 (4M).</b> P-N diode as full-wave rectifier. <b>OR</b> Why C is insulator while Si, Ge are semiconductors despite same diamond lattice?"
                        ),
                    },
                ],
                "a_blocks": [
                    {
                        "qnum": "Q.1–Q.5", "prio": "MIMP", "topic": "Verified Objective Key (MP Board 2025 • Q.1–Q.5)", "allow_split": True,
                        "body_html": (
                            "<b>Q.1 MCQs:</b> (a) <b>(i) Electrons</b>; (b) <b>(iii) One</b> (air &kappa; &approx; 1.00059 &approx; 1); (c) <b>(iii) Magnetic &amp; electric field both</b>; (d) <b>(ii) Charge conservation</b>; (e) <b>(i) Photo electric effect</b>; (f) <b>(iv) Heinrich Hertz</b> (1887).<br/>"
                            "<b>Q.2 Blanks:</b> (a) <span class='expr'>6.25&times;10<sup>18</sup></span>; (b) <b>Tangent</b>; (c) <b>Transverse</b>; (d) <b>Interference (or Diffraction)</b>; (e) <span class='expr'>90&deg;</span>; (f) <b>Small (short)</b>.<br/>"
                            "<b>Q.3 T/F:</b> (a) <b>True</b>; (b) <b>True</b>; (c) <b>False</b> (minimum frequency); (d) <b>False</b>; (e) <b>True</b>.<br/>"
                            "<b>Q.4 Match:</b> (a)&rarr;(iv) Number of photons; (b)&rarr;(iii) Frequency of photon; (c)&rarr;(i) Min energy; (d)&rarr;(v) Moving particle; (e)&rarr;(ii) Min frequency; (f)&rarr;(vi) Photon (note: Einstein (vii) explained photoelectric effect via photons).<br/>"
                            "<b>Q.5 One-sentence:</b> (a) <span class='expr'>q = &plusmn;ne</span>; (b) <span class='expr'>~10<sup>14</sup> Hz</span>; (c) <span class='expr'>P = 1/0.5 = +2 D</span>; (d) <b>Henry (H)</b>; (e) <span class='expr'>I<sub>rms</sub> = I<sub>0</sub> / &radic;2</span>."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.20", "prio": "MIMP", "topic": "Verified Numericals, Derivations & Diagram Solutions (MP Board 2025 • Q.6–Q.20)", "allow_split": True,
                        "body_html": (
                            "<div class='svg-wrap'>" + _svg_wheatstone() + "</div>"
                            "<b>Q.6–Q.10:</b> Intrinsic = pure Si/Ge (<span class='expr'>n<sub>e</sub>=n<sub>h</sub></span>), Extrinsic = doped; Ionization E = +13.6 eV for H (negative energy means bound state); Malus <span class='expr'>I = I<sub>0</sub> cos<sup>2</sup>&theta;</span>; AC peak voltage = <span class='expr'>&radic;2 V<sub>rms</sub></span> (~311V for 220V); Lamination reduces eddy currents; Sparks occur due to high induced back-emf <span class='expr'>−L(dI/dt)</span>.<br/>"
                            "<b>Q.11 Numerical:</b> <span class='expr'>I<sub>max</sub> = E/r = 12/0.4 = 30 A</span>. <i>OR:</i> <span class='expr'>0.5 = 10/(R+3) &rArr; R = 17 &Omega;</span>.<br/>"
                            "<b>Q.12–Q.15:</b> <span class='expr'>C = Q/V</span> (Farad); <span class='expr'>E = 0</span> inside hollow conductor so <span class='expr'>V = const</span>; Axial dipole <span class='expr'>E = 2kp/r<sup>3</sup></span>; Torque <span class='expr'>&tau; = MB sin&theta;</span>; Mutual ind. <span class='expr'>M = &mu;<sub>0</sub>&pi;r<sub>1</sub><sup>2</sup>/(2r<sub>2</sub>)</span>; <span class='expr'>&mu; = real/apparent depth</span>; Lens maker <span class='expr'>1/f = (n−1)(1/R<sub>1</sub>−1/R<sub>2</sub>)</span>.<br/>"
                            "<b>Q.16 Numerical:</b> <span class='expr'>v<sub>n</sub> = 2.18&times;10<sup>6</sup>/n m/s &rArr; v<sub>1</sub>=2.18&times;10<sup>6</sup>, v<sub>2</sub>=1.09&times;10<sup>6</sup>, v<sub>3</sub>=7.27&times;10<sup>5</sup> m/s</span>. <i>OR:</i> <span class='expr'>&Delta;m = 7(1.007825+1.008665)−14.00307 = 0.11236 u &rArr; B.E. = 0.11236&times;931.5 &approx; 104.66 MeV</span>.<br/>"
                            "<b>Q.17–Q.20:</b> <span class='expr'>C = &kappa;&epsilon;<sub>0</sub>A/d</span>; Wheatstone balance <span class='expr'>P/Q = R/S</span> (diagram above); Prism <span class='expr'>&mu; = sin((A+&delta;<sub>m</sub>)/2)/sin(A/2)</span>; Diamond band gap <span class='expr'>E<sub>g</sub> &approx; 5.4 eV</span> (insulator) vs Si (<span class='expr'>1.1 eV</span>), Ge (<span class='expr'>0.7 eV</span>)."
                        ),
                    },
                ],
            },
            # =================================================================
            # 2024 PHYSICS (I-0768_A)
            # =================================================================
            {
                "year": "2024",
                "paper_code": "I-0768 (Set-A)",
                "max_marks": 70,
                "duration": "3 Hours",
                "total_qs": "20 Questions",
                "instructions": [
                    "All questions compulsory. Q.1, Q.2, Q.4 carry 6 marks; Q.3, Q.5 carry 5 marks (28 objective marks).",
                    "Q.6–Q.12 carry 2M; Q.13–Q.16 carry 3M; Q.17–Q.20 carry 4M with internal choices.",
                ],
                "q_blocks": [
                    {
                        "qnum": "Q.1", "topic": "Choose Correct Option (MCQs)", "marks": "1×6 = 6", "allow_split": True,
                        "body_html": (
                            "<ol class='sub-list' type='a'>"
                            "<li>Electric dipole moment per unit volume of a substance is called:<div class='opt-inline'><span>(i) Electric field</span><span>(ii) Polarisation</span><span>(iii) Potential</span><span>(iv) Capacitance</span></div></li>"
                            "<li>Specific resistance of a wire depends on:<div class='opt-inline'><span>(i) Material of wire</span><span>(ii) Diameter</span><span>(iii) Length</span><span>(iv) Mass</span></div></li>"
                            "<li>Who discovered the magnetic effect of current?<div class='opt-inline'><span>(i) Ampere</span><span>(ii) Lorentz</span><span>(iii) Faraday</span><span>(iv) Oersted</span></div></li>"
                            "<li>Correct relation between radius of curvature R and focal length f of spherical mirror:<div class='opt-inline'><span>(i) R = 2f</span><span>(ii) f = 2R</span><span>(iii) R = f/2</span><span>(iv) R = 1/f</span></div></li>"
                            "<li><span class='expr'><sub>1</sub><sup>3</sup>H</span> and <span class='expr'><sub>2</sub><sup>3</sup>He</span> atoms are examples of:<div class='opt-inline'><span>(i) Isotope</span><span>(ii) Isotone</span><span>(iii) Isobar</span><span>(iv) Radioactivity</span></div></li>"
                            "<li>In depletion layer of p-n junction diode, there are:<div class='opt-inline'><span>(i) Electron</span><span>(ii) Protons</span><span>(iii) Mobile ions</span><span>(iv) Immobile ions</span></div></li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.2–Q.5", "topic": "Blanks, True/False, Match & One-Sentence (22 Marks)", "marks": "22", "allow_split": True,
                        "body_html": (
                            "<b>Q.2 Blanks (1&times;6=6):</b> (a) Potential ___ on moving along direction of electric field. (b) Substances with negative susceptibility are ___ substances. (c) Variable electric field produces ___ current. (d) In reflecting telescope a concave mirror is used as an ___. (e) Energy band above valence band is ___ band. (f) In p-type semiconductor, concentration of ___ exceeds electrons.<br/>"
                            "<b>Q.3 T/F (1&times;5=5):</b> (a) Electric field inside cavity of conductor is always zero. (b) Resistivity of semiconductors increases with temperature. (c) Lorentz force on stationary charge in magnetic field is zero. (d) EM waves cannot propagate through any physical medium other than vacuum. (e) Si and Ge are compound semiconductors.<br/>"
                            "<b>Q.4 Match (1&times;6=6):</b> Col A: (a) Electrostatic force, (b) Direction of induced current, (c) EM wave, (d) Double-slit interference, (e) Dual nature of matter, (f) Mass-energy equivalence. Col B: (i) De-Broglie, (ii) Maxwell, (iii) Ohm, (iv) Einstein, (v) Coulomb, (vi) Lenz, (vii) Young.<br/>"
                            "<b>Q.5 One sentence (1&times;5=5):</b> (a) Total electric flux from unit positive charge in air. (b) Instrument measuring current. (c) Power factor for pure resistive circuit. (d) Position when refracted ray inside prism is parallel to base. (e) Extrinsic semiconductor formed by trivalent doping."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.20", "topic": "Subjective Short, Numericals & Derivations (42 Marks)", "marks": "42", "allow_split": True,
                        "body_html": (
                            "<b>Q.6–Q.12 (2M each):</b> <b>Q.6</b> Two properties of electric field lines / equipotential surfaces. <b>Q.7</b> Self vs mutual induction / Step-up vs Step-down transformer. <b>Q.8</b> Ampere's law / Gauss law for magnetism. <b>Q.9</b> Heat waves &amp; greenhouse role / Highest freq EM wave &amp; 1 use. <b>Q.10</b> Concave mirror lower half covered effect / Rarer&rarr;denser effect on v and f. <b>Q.11</b> Two conclusions of &alpha;-scattering / 2 features of nuclear force. <b>Q.12</b> Forward-bias diode diagram / Half-wave rectifier diagram.<br/>"
                            "<b>Q.13–Q.16 (3M each):</b> <b>Q.13</b> EMF, V, r relation / Wheatstone bridge balance condition. <b>Q.14</b> Solenoid <span class='expr'>L=2 m, N=100, I=10 A</span>; find B / Straight wire <span class='expr'>I=30 A</span> at <span class='expr'>30 cm</span>; find B. <b>Q.15</b> Total internal reflection / Huygens' spherical wave principle. <b>Q.16</b> 3 observations of photoelectric effect / 3 properties of photon.<br/>"
                            "<b>Q.17–Q.20 (4M each):</b> <b>Q.17</b> Charges <span class='expr'>2 &mu;C, −2 &mu;C</span> 40 cm apart; E at midpoint / Capacitors <span class='expr'>3, 4, 5 pF</span> in parallel with 120V; total C &amp; Q on each. <b>Q.18</b> Motional EMF / Series LCR impedance &amp; phase via phasor. <b>Q.19</b> Net power <span class='expr'>P = P<sub>1</sub>+P<sub>2</sub></span> / Simple microscope ray diagram &amp; magnification. <b>Q.20</b> Rutherford shortcomings overcome by Bohr / Nuclear fusion &amp; fission examples."
                        ),
                    },
                ],
                "a_blocks": [
                    {
                        "qnum": "Q.1–Q.5", "prio": "MIMP", "topic": "Verified Objective Key (MP Board 2024 • Q.1–Q.5)", "allow_split": True,
                        "body_html": (
                            "<b>Q.1 MCQs:</b> (a) <b>(ii) Polarisation</b>; (b) <b>(i) Material of wire</b> (resistivity &rho; is material property); (c) <b>(iv) Oersted</b>; (d) <b>(i) R = 2f</b>; (e) <b>(iii) Isobar</b> (same mass A=3); (f) <b>(iv) Immobile ions</b>.<br/>"
                            "<b>Q.2 Blanks:</b> (a) <b>decreases</b>; (b) <b>diamagnetic</b>; (c) <b>displacement</b>; (d) <b>objective</b>; (e) <b>conduction</b>; (f) <b>holes</b>.<br/>"
                            "<b>Q.3 T/F:</b> (a) <b>True</b>; (b) <b>False</b> (decreases); (c) <b>True</b>; (d) <b>False</b> (EM waves travel in dielectric media like glass/water); (e) <b>False</b> (elemental semiconductors).<br/>"
                            "<b>Q.4 Match:</b> (a)&rarr;(v) Coulomb; (b)&rarr;(vi) Lenz; (c)&rarr;(ii) Maxwell; (d)&rarr;(vii) Young; (e)&rarr;(i) De-Broglie; (f)&rarr;(iv) Einstein.<br/>"
                            "<b>Q.5 One-sentence:</b> (a) <span class='expr'>1/&epsilon;<sub>0</sub></span>; (b) <b>Ammeter</b>; (c) <b>1</b> (<span class='expr'>cos 0&deg; = 1</span>); (d) <b>Minimum deviation position</b>; (e) <b>p-type semiconductor</b>."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.20", "prio": "MIMP", "topic": "Verified Numericals & Derivations (MP Board 2024 • Q.6–Q.20)", "allow_split": True,
                        "body_html": (
                            "<b>Q.6–Q.13:</b> Lines never intersect; equipotential work=0; <span class='expr'>&oint;B&middot;dA = 0</span>; Infrared = heat waves (greenhouse); Gamma rays = highest frequency (cancer therapy); Covering half mirror cuts brightness in half while forming complete image; velocity decreases while frequency stays constant; <span class='expr'>V = E − Ir</span>.<br/>"
                            "<b>Q.14 Numerical:</b> <span class='expr'>n = 100/2 = 50 m<sup>−1</sup> &rArr; B = &mu;<sub>0</sub>nI = 4&pi;&times;10<sup>−7</sup>&times;50&times;10 = 6.28&times;10<sup>−4</sup> T</span>. <i>OR:</i> <span class='expr'>B = &mu;<sub>0</sub>I/(2&pi;r) = 2&times;10<sup>−7</sup>&times;30/0.30 = 2&times;10<sup>−5</sup> T</span>.<br/>"
                            "<b>Q.17 Numerical:</b> Midpoint distance <span class='expr'>r = 20 cm = 0.2 m</span>; opposite charges add: <span class='expr'>E = 2&times;(9&times;10<sup>9</sup>&times;2&times;10<sup>−6</sup>)/(0.2)<sup>2</sup> = 9&times;10<sup>5</sup> N/C</span> toward B. <i>OR:</i> <span class='expr'>C<sub>eq</sub> = 3+4+5 = 12 pF</span>; charges: <span class='expr'>Q<sub>1</sub>=360 pC, Q<sub>2</sub>=480 pC, Q<sub>3</sub>=600 pC</span>.<br/>"
                            "<b>Q.18–Q.20:</b> Motional EMF <span class='expr'>e = Blv</span>; LCR <span class='expr'>Z = &radic;(R<sup>2</sup>+(X<sub>L</sub>−X<sub>C</sub>)<sup>2</sup>), tan&phi; = (X<sub>L</sub>−X<sub>C</sub>)/R</span>; Thin lenses <span class='expr'>P = P<sub>1</sub>+P<sub>2</sub></span>; Simple microscope <span class='expr'>m<sub>&infin;</sub>=D/f, m<sub>D</sub>=1+D/f</span>; Fusion (sun's D+T&rarr;He), Fission (<span class='expr'><sup>235</sup>U+n&rarr;Ba+Kr+3n</span>)."
                        ),
                    },
                ],
            },
        ],
    }
