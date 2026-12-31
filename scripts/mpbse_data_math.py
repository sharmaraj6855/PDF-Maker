"""
Complete 3-Year MP Board Class 12 Mathematics (Higher Mathematics - Code 150) PYQ Data:
  - 2026 Main (Code 264427, Set-A): Q.1–Q.23 + Complete Verified Explanations
  - 2025 Main (Code 202504, Set-A): Q.1–Q.23 + Complete Verified Explanations
  - 2024 Main (Code I-0770, Set-A): Q.1–Q.23 + Complete Verified Explanations
"""
from __future__ import annotations


def get_math_subject() -> dict:
    return {
        "id": 1,
        "name": "Mathematics (Higher Mathematics)",
        "short": "Mathematics",
        "code": "150",
        "max_marks": "80 Theory + 20 Internal",
        "total_qs": "23 Questions",
        "prio": "MIMP",
        "years": [
            # =====================================================================
            # 2026 MATHEMATICS (264427_A)
            # =====================================================================
            {
                "year": "2026",
                "paper_code": "264427 (Set-A)",
                "max_marks": 80,
                "duration": "3 Hours",
                "total_qs": "23 Questions",
                "instructions": [
                    "All questions are compulsory. Subquestions of Q.1 to Q.5 carry <b>1 mark each</b> (32 objective marks total).",
                    "Q.6 to Q.15 carry <b>2 marks each</b>; Q.16 to Q.19 carry <b>3 marks each</b>; Q.20 to Q.23 carry <b>4 marks each</b> (with internal OR choices).",
                ],
                "q_blocks": [
                    {
                        "qnum": "Q.1", "topic": "Choose Correct Option (MCQs)", "marks": "1×6 = 6", "allow_split": True,
                        "body_html": (
                            "<ol class='sub-list' type='i'>"
                            "<li>If <i>R</i> be the relation in set <i>N</i> given by <span class='expr'>R = {(a, b) : a = b − 2, b &gt; 6}</span>, then:<div class='opt-inline'><span>(a) (2, 4) &isin; R</span><span>(b) (3, 8) &isin; R</span><span>(c) (6, 8) &isin; R</span><span>(d) (8, 7) &isin; R</span></div></li>"
                            "<li>If <i>A</i> and <i>B</i> are symmetric matrices of same order, then <span class='expr'>AB − BA</span> is a:<div class='opt-inline'><span>(a) Skew symmetric matrix</span><span>(b) Symmetric matrix</span><span>(c) Zero matrix</span><span>(d) Identity matrix</span></div></li>"
                            "<li>The number of arbitrary constants in the general solution of a differential equation of fourth order are:<div class='opt-inline'><span>(a) 0</span><span>(b) 2</span><span>(c) 3</span><span>(d) 4</span></div></li>"
                            "<li>The principal value of <span class='expr'>sin<sup>−1</sup>(1/&radic;2)</span> is:<div class='opt-inline'><span>(a) −&pi;/4</span><span>(b) &pi;/3</span><span>(c) &pi;/6</span><span>(d) &pi;/4</span></div></li>"
                            "<li>If <i>A</i> is an invertible matrix of order 2, then <span class='expr'>det(A<sup>−1</sup>)</span> is equal to:<div class='opt-inline'><span>(a) det(A)</span><span>(b) 1/det(A)</span><span>(c) 1</span><span>(d) 0</span></div></li>"
                            "<li>The value of <span class='expr'>&icirc;&middot;(&jcirc;&times;k&#770;) + &jcirc;&middot;(&icirc;&times;k&#770;) + k&#770;&middot;(&icirc;&times;&jcirc;)</span> is:<div class='opt-inline'><span>(a) 0</span><span>(b) −1</span><span>(c) 1</span><span>(d) 3</span></div></li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.2", "topic": "Fill in the Blanks", "marks": "1×6 = 6",
                        "body_html": (
                            "<ol class='sub-list' type='i'>"
                            "<li>The derivative of <span class='expr'>e<sup>x</sup></span> with respect to <i>x</i>, is _______.</li>"
                            "<li>Unique solution of equation <span class='expr'>AX = B</span> is given by <span class='expr'>X = _______</span>, where <span class='expr'>|A| &ne; 0</span>.</li>"
                            "<li>The degree of the differential equation <span class='expr'>xy (d<sup>2</sup>y/dx<sup>2</sup>) + x(dy/dx)<sup>2</sup> − y(dy/dx) = 0</span> is _______.</li>"
                            "<li>Minimum value of function <i>f</i> is _______ given by <span class='expr'>f(x) = x<sup>2</sup>, x &isin; R</span>.</li>"
                            "<li>A quantity that has magnitude as well as direction is called a _______.</li>"
                            "<li>A matrix is said to be a column matrix if it has only _______.</li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.3", "topic": "Match the Correct Pair", "marks": "1×7 = 7",
                        "body_html": (
                            "<table class='match-tbl'><tr><th>Column 'A'</th><th>Column 'B'</th></tr>"
                            "<tr><td>(i) &int; sin 2x dx</td><td>(a) (1/2a) log|(x − a)/(x + a)| + c</td></tr>"
                            "<tr><td>(ii) &int; dx / &radic;(1 − x<sup>2</sup>)</td><td>(b) (sin 2x)/2 + c</td></tr>"
                            "<tr><td>(iii) &int; dx / (1 + x<sup>2</sup>)</td><td>(c) (x/2)&radic;(a<sup>2</sup> − x<sup>2</sup>) + (a<sup>2</sup>/2) sin<sup>−1</sup>(x/a) + c</td></tr>"
                            "<tr><td>(iv) &int; dx / (x<sup>2</sup> − a<sup>2</sup>)</td><td>(d) −(cos 2x)/2 + c</td></tr>"
                            "<tr><td>(v) &int; dx / (a<sup>2</sup> − x<sup>2</sup>)</td><td>(e) sin<sup>−1</sup> x + c</td></tr>"
                            "<tr><td>(vi) &int; cos 2x dx</td><td>(f) (1/2a) log|(a + x)/(a − x)| + c</td></tr>"
                            "<tr><td>(vii) &int; &radic;(a<sup>2</sup> − x<sup>2</sup>) dx</td><td>(g) tan<sup>−1</sup> x + c</td></tr>"
                            "</table>"
                        ),
                    },
                    {
                        "qnum": "Q.4", "topic": "Write True or False", "marks": "1×6 = 6",
                        "body_html": (
                            "<ol class='sub-list' type='i'>"
                            "<li>Multiplication of diagonal matrices of same order will be commutative.</li>"
                            "<li>Two collinear vectors are always equal in magnitude.</li>"
                            "<li>Every differentiable function is continuous, but the converse is not true.</li>"
                            "<li>If <i>A</i> and <i>B</i> are two events such that <span class='expr'>P(A) &ne; 0</span> and <span class='expr'>P(B/A) = 1</span>, then <span class='expr'>A = &phi;</span>.</li>"
                            "<li>Order and degree (if defined) of a differential equation are always positive integers.</li>"
                            "<li><span class='expr'>f : X &rarr; Y</span> is onto if and only if range of <span class='expr'>f = Y</span>.</li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.5", "topic": "Answer in One Word / Sentence", "marks": "1×7 = 7",
                        "body_html": (
                            "<ol class='sub-list' type='i'>"
                            "<li>Write the principal value branch (Range) of <span class='expr'>sin<sup>−1</sup> x</span>.</li>"
                            "<li>Define equivalence relation.</li>"
                            "<li>Write the minimum value of <span class='expr'>(1 − x + x<sup>2</sup>)/(1 + x + x<sup>2</sup>)</span> for all real values of <i>x</i>.</li>"
                            "<li>Write the general solution of a differential equation of the type <span class='expr'>dx/dy + P<sub>1</sub>x = Q<sub>1</sub></span>.</li>"
                            "<li>If <i>E</i> and <i>F</i> are independent events then write the value of <span class='expr'>P(E &cap; F)</span>.</li>"
                            "<li>Write the equation of a line in Cartesian form which passes through a point <span class='expr'>(x<sub>1</sub>, y<sub>1</sub>, z<sub>1</sub>)</span> and whose direction cosines are <span class='expr'>l, m, n</span>.</li>"
                            "<li>Write the value of <span class='expr'>&int;<sub>1</sub><sup>3</sup> dx</span>.</li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.10", "topic": "Short Answer Questions (Relations, Calculus, ITF, Vectors, 3D)", "marks": "2×5 = 10", "allow_split": True,
                        "body_html": (
                            "<b>Q.6.</b> Let <i>T</i> be the set of all triangles in a plane with <i>R</i> given by <span class='expr'>R = {(T<sub>1</sub>, T<sub>2</sub>) : T<sub>1</sub> is congruent to T<sub>2</sub>}</span>. Show that <i>R</i> is an equivalence relation. <b>OR</b> Show that <span class='expr'>f : N &rarr; N</span>, given by <span class='expr'>f(x) = 3x</span>, is one-one but not onto.<br/>"
                            "<b>Q.7.</b> Find the derivative of <span class='expr'>f(x) = sin(cos x)</span> w.r.t. <i>x</i>. <b>OR</b> If <span class='expr'>y + sin y = cos x</span>, then find <span class='expr'>dy/dx</span>.<br/>"
                            "<b>Q.8.</b> Find the value of <span class='expr'>tan<sup>−1</sup>[2 cos(2 sin<sup>−1</sup>(1/2))]</span>. <b>OR</b> Find the value of <span class='expr'>cos<sup>−1</sup>(1/2) + 2 sin<sup>−1</sup>(1/2)</span>.<br/>"
                            "<b>Q.9.</b> The radius of a circle is increasing at <span class='expr'>0.7 cm/s</span>. What is the rate of increase of its circumference when <span class='expr'>r = 4.9 cm</span>? <b>OR</b> Show that <span class='expr'>f(x) = x<sup>3</sup> − 3x<sup>2</sup> + 4x, x &isin; R</span> is increasing on <i>R</i>.<br/>"
                            "<b>Q.10.</b> Find a vector in the direction of <span class='expr'>a&#8407; = &icirc; − 2&jcirc;</span> that has magnitude 7 units. <b>OR</b> If vectors <span class='expr'>a&#8407; = &jcirc; + 2k&#770;</span> and <span class='expr'>b&#8407; = &icirc; + 2&jcirc;</span> represent adjacent sides of a triangle, find the area of the triangle."
                        ),
                    },
                    {
                        "qnum": "Q.11–Q.15", "topic": "Short Answer Questions (3D Lines, ITF, Differential Eq, Vectors, AOD)", "marks": "2×5 = 10", "allow_split": True,
                        "body_html": (
                            "<b>Q.11.</b> If a line makes angles <span class='expr'>90&deg;, 60&deg;, 30&deg;</span> with positive <i>x, y, z</i>-axes, find its direction cosines. <b>OR</b> Find the vector equation of the line through <span class='expr'>(1, 2, 3)</span> parallel to <span class='expr'>3&icirc; + 2&jcirc; − 2k&#770;</span>.<br/>"
                            "<b>Q.12.</b> Show that <span class='expr'>sin<sup>−1</sup>(2x&radic;(1 − x<sup>2</sup>)) = 2 sin<sup>−1</sup> x</span> for <span class='expr'>−1/&radic;2 &le; x &le; 1/&radic;2</span>. <b>OR</b> Write <span class='expr'>tan<sup>−1</sup>((cos x − sin x)/(cos x + sin x)), −&pi;/4 &lt; x &lt; 3&pi;/4</span> in simplest form.<br/>"
                            "<b>Q.13.</b> Find the general solution of <span class='expr'>dy/dx = (1 + y<sup>2</sup>)/(1 + x<sup>2</sup>)</span>. <b>OR</b> Verify that <span class='expr'>y = e<sup>x</sup> + 1</span> is a solution of <span class='expr'>d<sup>2</sup>y/dx<sup>2</sup> − dy/dx = 0</span>.<br/>"
                            "<b>Q.14.</b> Find <span class='expr'>|a&#8407; &times; b&#8407;|</span> if <span class='expr'>a&#8407; = 2&icirc; + &jcirc; + 3k&#770;</span> and <span class='expr'>b&#8407; = 3&icirc; + 5&jcirc; − 2k&#770;</span>. <b>OR</b> Find the angle between two vectors with magnitudes 1 and 2 and <span class='expr'>a&#8407;&middot;b&#8407; = 1</span>.<br/>"
                            "<b>Q.15.</b> Length <i>x</i> of a rectangle decreases at <span class='expr'>3 cm/min</span> and width <i>y</i> increases at <span class='expr'>2 cm/min</span>. At <span class='expr'>x=10, y=16 cm</span>, find rate of change of perimeter. <b>OR</b> Prove that <span class='expr'>f(x) = cos x</span> is decreasing in <span class='expr'>(0, &pi;)</span>."
                        ),
                    },
                    {
                        "qnum": "Q.16–Q.19", "topic": "3-Mark Questions (Matrices, Area under Curves, LPP, Probability)", "marks": "3×4 = 12", "allow_split": True,
                        "body_html": (
                            "<b>Q.16.</b> If <span class='expr'>A = [[2,4],[3,2]]</span> and <span class='expr'>B = [[1,3],[-2,5]]</span>, find (i) <span class='expr'>A+B</span>, (ii) <span class='expr'>A−B</span>, (iii) <span class='expr'>AB</span>. <b>OR</b> If <span class='expr'>A' = [[3,4],[-1,2],[0,1]]</span> and <span class='expr'>B = [[-1,2,1],[1,2,3]]</span>, verify <span class='expr'>(A+B)' = A' + B'</span>.<br/>"
                            "<b>Q.17.</b> Using integration, find the area enclosed by the ellipse <span class='expr'>x<sup>2</sup>/a<sup>2</sup> + y<sup>2</sup>/b<sup>2</sup> = 1</span>. <b>OR</b> Find the area enclosed by circle <span class='expr'>x<sup>2</sup> + y<sup>2</sup> = a<sup>2</sup></span>.<br/>"
                            "<b>Q.18.</b> Solve LPP graphically: Maximise <span class='expr'>Z = 4x + y</span> subject to <span class='expr'>x+y &le; 50, 3x+y &le; 90, x &ge; 0, y &ge; 0</span>. <b>OR</b> Maximise <span class='expr'>Z = 2x + 5y</span> subject to <span class='expr'>x+y &le; 6, x &ge; 0, y &ge; 0</span>.<br/>"
                            "<b>Q.19.</b> In a school of 1000 students, 430 are girls; 10% of girls study in Class XII. Find probability a randomly chosen student studies in XII given it is a girl. <b>OR</b> Given <span class='expr'>P(A)=6/11, P(B)=5/11, P(A&cup;B)=7/11</span>, find <span class='expr'>P(A&cap;B), P(A|B), P(B|A)</span>."
                        ),
                    },
                    {
                        "qnum": "Q.20–Q.23", "topic": "4-Mark Long Questions (Higher Derivatives, Matrix Inverse, 3D Distance, Definite Integrals)", "marks": "4×4 = 16", "allow_split": True,
                        "body_html": (
                            "<b>Q.20.</b> If <span class='expr'>y = (tan<sup>−1</sup> x)<sup>2</sup></span>, show that <span class='expr'>(x<sup>2</sup>+1)<sup>2</sup> y'' + 2x(x<sup>2</sup>+1) y' = 2</span>. <b>OR</b> Differentiate <span class='expr'>sin<sup>2</sup> x</span> with respect to <span class='expr'>e<sup>cos x</sup></span>.<br/>"
                            "<b>Q.21.</b> If <span class='expr'>A = [[2,3],[1,-4]]</span> and <span class='expr'>B = [[1,-2],[-1,3]]</span>, verify <span class='expr'>(AB)<sup>−1</sup> = B<sup>−1</sup>A<sup>−1</sup></span>. <b>OR</b> Solve <span class='expr'>2x + 5y = 1, 3x + 2y = 7</span> by matrix method.<br/>"
                            "<b>Q.22.</b> Find shortest distance between <span class='expr'>r&#8407; = (&icirc;+3&jcirc;) + &lambda;(2&icirc;−&jcirc;+k&#770;)</span> and <span class='expr'>r&#8407; = (2&icirc;+3&jcirc;−k&#770;) + &mu;(3&icirc;−5&jcirc;+2k&#770;)</span>. <b>OR</b> Find <i>p</i> so lines <span class='expr'>(1−x)/3 = (7y−14)/(2p) = (z−3)/2</span> and <span class='expr'>(7−7x)/(3p) = (y−5)/1 = (6−z)/5</span> are at right angles.<br/>"
                            "<b>Q.23.</b> Evaluate <span class='expr'>I = &int;<sub>&pi;/6</sub><sup>&pi;/3</sup> dx / (1 + &radic;(tan x))</span>. <b>OR</b> Evaluate <span class='expr'>I = &int;<sub>0</sub><sup>&pi;/2</sup> log(cos x) dx</span>."
                        ),
                    },
                ],
                "a_blocks": [
                    {
                        "qnum": "Q.1", "prio": "MIMP", "topic": "MCQs Verified Key & Solutions (MP Board 2026 • Q.1)",
                        "body_html": (
                            "<span class='ans-lbl'>(i) (c) (6, 8) &isin; R:</span> Since <span class='expr'>b = 8 &gt; 6</span> and <span class='expr'>a = 8 − 2 = 6</span>.<br/>"
                            "<span class='ans-lbl'>(ii) (a) Skew symmetric matrix:</span> Since <span class='expr'>A'=A, B'=B</span>, <span class='expr'>(AB − BA)' = B'A' − A'B' = BA − AB = −(AB − BA)</span>.<br/>"
                            "<span class='ans-lbl'>(iii) (d) 4:</span> General solution of an <i>n</i>-th order ODE contains exactly <i>n</i> = 4 independent arbitrary constants.<br/>"
                            "<span class='ans-lbl'>(iv) (d) &pi;/4:</span> <span class='expr'>sin(&pi;/4) = 1/&radic;2</span> and <span class='expr'>&pi;/4 &isin; [−&pi;/2, &pi;/2]</span>.<br/>"
                            "<span class='ans-lbl'>(v) (b) 1/det(A):</span> Since <span class='expr'>AA<sup>−1</sup> = I &rArr; det(A)det(A<sup>−1</sup>) = 1</span>.<br/>"
                            "<span class='ans-lbl'>(vi) (c) 1:</span> <span class='expr'>&icirc;&middot;&icirc; + &jcirc;&middot;(−&jcirc;) + k&#770;&middot;k&#770; = 1 − 1 + 1 = 1</span>."
                        ),
                    },
                    {
                        "qnum": "Q.2–Q.5", "prio": "MIMP", "topic": "Objective Questions Q.2–Q.5 Complete Verified Key (26 Marks)", "allow_split": True,
                        "body_html": (
                            "<b>Q.2 (Blanks):</b> (i) <span class='expr'>e<sup>x</sup></span>; (ii) <span class='expr'>A<sup>−1</sup>B</span>; (iii) <span class='expr'>1</span> (power of highest order term d<sup>2</sup>y/dx<sup>2</sup>); (iv) <span class='expr'>0</span> (at x=0, x<sup>2</sup> &ge; 0); (v) <span class='expr'>Vector quantity</span>; (vi) <span class='expr'>one column (m &times; 1 order)</span>.<br/>"
                            "<b>Q.3 (Match):</b> (i)&rarr;(d) <span class='expr'>−cos(2x)/2 + c</span>; (ii)&rarr;(e) <span class='expr'>sin<sup>−1</sup>x + c</span>; (iii)&rarr;(g) <span class='expr'>tan<sup>−1</sup>x + c</span>; (iv)&rarr;(a) <span class='expr'>(1/2a)log|(x−a)/(x+a)|+c</span>; (v)&rarr;(f) <span class='expr'>(1/2a)log|(a+x)/(a−x)|+c</span>; (vi)&rarr;(b) <span class='expr'>sin(2x)/2 + c</span>; (vii)&rarr;(c) <span class='expr'>(x/2)&radic;(a<sup>2</sup>−x<sup>2</sup>)+(a<sup>2</sup>/2)sin<sup>−1</sup>(x/a)+c</span>.<br/>"
                            "<b>Q.4 (True/False):</b> (i) <b>True</b>; (ii) <b>False</b> (need only be parallel/scalar multiples); (iii) <b>True</b> (e.g. |x| is continuous but not differentiable at 0); (iv) <b>False</b> (P(B|A)=1 implies A &sube; B with P(A)&ne;0); (v) <b>True</b>; (vi) <b>True</b>.<br/>"
                            "<b>Q.5 (One-word):</b> (i) <span class='expr'>[−&pi;/2, &pi;/2]</span>; (ii) A relation that is reflexive, symmetric and transitive; (iii) <span class='expr'>1/3</span> (attained at x=1); (iv) <span class='expr'>x &middot; I.F. = &int; Q<sub>1</sub> &middot; I.F. dy + C</span> where <span class='expr'>I.F. = e<sup>&int; P<sub>1</sub> dy</sup></span>; (v) <span class='expr'>P(E) &middot; P(F)</span>; (vi) <span class='expr'>(x−x<sub>1</sub>)/l = (y−y<sub>1</sub>)/m = (z−z<sub>1</sub>)/n</span>; (vii) <span class='expr'>2</span> (since [x]<sub>1</sub><sup>3</sup> = 3 − 1 = 2)."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.10", "prio": "MIMP", "topic": "Step-by-Step 2-Mark Solutions (MP Board 2026 • Q.6–Q.10)", "allow_split": True,
                        "body_html": (
                            "<b>Q.6:</b> Every triangle T<sub>1</sub> is congruent to itself (Reflexive); T<sub>1</sub>&cong;T<sub>2</sub> &rArr; T<sub>2</sub>&cong;T<sub>1</sub> (Symmetric); T<sub>1</sub>&cong;T<sub>2</sub> and T<sub>2</sub>&cong;T<sub>3</sub> &rArr; T<sub>1</sub>&cong;T<sub>3</sub> (Transitive) &rArr; Equivalence relation. <i>OR:</i> <span class='expr'>3x<sub>1</sub>=3x<sub>2</sub> &rArr; x<sub>1</sub>=x<sub>2</sub></span> (one-one), but 2 &isin; N has no pre-image (not onto).<br/>"
                            "<b>Q.7:</b> Chain rule: <span class='expr'>f'(x) = cos(cos x)&middot;(−sin x) = −sin x cos(cos x)</span>. <i>OR:</i> <span class='expr'>y' + cos y &middot; y' = −sin x &rArr; dy/dx = −sin x / (1 + cos y)</span>.<br/>"
                            "<b>Q.8:</b> <span class='expr'>sin<sup>−1</sup>(1/2) = &pi;/6 &rArr; 2 cos(&pi;/3) = 1 &rArr; tan<sup>−1</sup>(1) = &pi;/4</span>. <i>OR:</i> <span class='expr'>&pi;/3 + 2(&pi;/6) = 2&pi;/3</span>.<br/>"
                            "<b>Q.9:</b> <span class='expr'>C = 2&pi;r &rArr; dC/dt = 2&pi;(dr/dt) = 2&pi;(0.7) = 1.4&pi; &approx; 4.4 cm/s</span>. <i>OR:</i> <span class='expr'>f'(x) = 3x<sup>2</sup>−6x+4 = 3(x−1)<sup>2</sup>+1 &gt; 0 &forall; x&isin;R</span> &rArr; strictly increasing.<br/>"
                            "<b>Q.10:</b> <span class='expr'>|a&#8407;| = &radic;(1+4) = &radic;5</span> &rArr; Vector = <span class='expr'>7(&icirc; − 2&jcirc;)/&radic;5</span>. <i>OR:</i> <span class='expr'>a&#8407;&times;b&#8407; = −4&icirc;+2&jcirc;−k&#770;</span> &rArr; Area = <span class='expr'>(1/2)&radic;(16+4+1) = &radic;21 / 2 sq. units</span>."
                        ),
                    },
                    {
                        "qnum": "Q.11–Q.15", "prio": "MIMP", "topic": "Step-by-Step 2-Mark Solutions (MP Board 2026 • Q.11–Q.15)", "allow_split": True,
                        "body_html": (
                            "<b>Q.11:</b> <span class='expr'>l = cos 90&deg; = 0, m = cos 60&deg; = 1/2, n = cos 30&deg; = &radic;3/2</span>. <i>OR:</i> <span class='expr'>r&#8407; = (&icirc;+2&jcirc;+3k&#770;) + &lambda;(3&icirc;+2&jcirc;−2k&#770;)</span>.<br/>"
                            "<b>Q.12:</b> Put <span class='expr'>x = sin &theta;</span> (<span class='expr'>−&pi;/4 &le; &theta; &le; &pi;/4</span>): <span class='expr'>sin<sup>−1</sup>(2 sin&theta; cos&theta;) = sin<sup>−1</sup>(sin 2&theta;) = 2&theta; = 2 sin<sup>−1</sup>x</span>. <i>OR:</i> Divide by cos x: <span class='expr'>tan<sup>−1</sup>((1−tan x)/(1+tan x)) = &pi;/4 − x</span>.<br/>"
                            "<b>Q.13:</b> Separating variables: <span class='expr'>&int; dy/(1+y<sup>2</sup>) = &int; dx/(1+x<sup>2</sup>) &rArr; tan<sup>−1</sup>y = tan<sup>−1</sup>x + C</span>. <i>OR:</i> <span class='expr'>y' = e<sup>x</sup>, y'' = e<sup>x</sup> &rArr; y'' − y' = 0</span> (verified).<br/>"
                            "<b>Q.14:</b> <span class='expr'>a&#8407;&times;b&#8407; = −17&icirc; + 13&jcirc; + 7k&#770; &rArr; |a&#8407;&times;b&#8407;| = &radic;(289+169+49) = &radic;507</span>. <i>OR:</i> <span class='expr'>cos&theta; = 1/(1&times;2) = 1/2 &rArr; &theta; = &pi;/3</span>.<br/>"
                            "<b>Q.15:</b> <span class='expr'>P = 2(x+y) &rArr; dP/dt = 2(−3 + 2) = −2 cm/min</span> (decreasing at 2 cm/min). <i>OR:</i> <span class='expr'>f'(x) = −sin x &lt; 0 on (0, &pi;)</span> &rArr; strictly decreasing."
                        ),
                    },
                    {
                        "qnum": "Q.16–Q.19", "prio": "MIMP", "topic": "Detailed 3-Mark Solutions (MP Board 2026 • Q.16–Q.19)", "allow_split": True,
                        "body_html": (
                            "<b>Q.16:</b> <span class='expr'>A+B = [[3,7],[1,7]]</span>; <span class='expr'>A−B = [[1,1],[5,-3]]</span>; <span class='expr'>AB = [[-6,26],[-1,19]]</span>. <i>OR:</i> <span class='expr'>A = [[3,-1,0],[4,2,1]]</span>, <span class='expr'>A+B = [[2,1,1],[5,4,4]]</span> &rArr; <span class='expr'>(A+B)' = [[2,5],[1,4],[1,4]] = A'+B'</span>.<br/>"
                            "<b>Q.17:</b> Area = <span class='expr'>4 &int;<sub>0</sub><sup>a</sup> (b/a)&radic;(a<sup>2</sup>−x<sup>2</sup>) dx = (4b/a)[&pi;a<sup>2</sup>/4] = &pi;ab</span> sq. units. <i>OR:</i> Putting b=a gives circle area <span class='expr'>&pi;a<sup>2</sup></span>.<br/>"
                            "<b>Q.18:</b> Vertices of feasible region: <span class='expr'>(0,0), (30,0), (20,30), (0,50)</span>. At <span class='expr'>(30,0), Z<sub>max</sub> = 4(30)+0 = 120</span>. <i>OR:</i> At <span class='expr'>(0,6), Z<sub>max</sub> = 2(0)+5(6) = 30</span>.<br/>"
                            "<b>Q.19:</b> <span class='expr'>P(Girl) = 430/1000</span>, <span class='expr'>P(XII &cap; Girl) = 43/1000 &rArr; P(XII | Girl) = 43/430 = 0.1</span>. <i>OR:</i> <span class='expr'>P(A&cap;B) = 6/11+5/11−7/11 = 4/11</span>; <span class='expr'>P(A|B) = 4/5</span>; <span class='expr'>P(B|A) = 4/6 = 2/3</span>."
                        ),
                    },
                    {
                        "qnum": "Q.20–Q.23", "prio": "MIMP", "topic": "Detailed 4-Mark Solutions (MP Board 2026 • Q.20–Q.23)", "allow_split": True,
                        "body_html": (
                            "<b>Q.20:</b> <span class='expr'>y' = 2 tan<sup>−1</sup>x / (1+x<sup>2</sup>) &rArr; (1+x<sup>2</sup>)y' = 2 tan<sup>−1</sup>x</span>. Differentiate again: <span class='expr'>(1+x<sup>2</sup>)y'' + 2xy' = 2/(1+x<sup>2</sup>) &rArr; (x<sup>2</sup>+1)<sup>2</sup>y'' + 2x(x<sup>2</sup>+1)y' = 2</span>. <i>OR:</i> <span class='expr'>(2 sin x cos x)/(−sin x &middot; e<sup>cos x</sup>) = −2 cos x &middot; e<sup>−cos x</sup></span>.<br/>"
                            "<b>Q.21:</b> <span class='expr'>AB = [[-1, 5],[5, -14]]</span>, <span class='expr'>|AB|=−11</span> &rArr; <span class='expr'>(AB)<sup>−1</sup> = (1/11)[[14,5],[5,1]]</span>; <span class='expr'>B<sup>−1</sup>=[[3,2],[1,1]]</span>, <span class='expr'>A<sup>−1</sup>=(−1/11)[[-4,-3],[-1,2]]</span> &rArr; <span class='expr'>B<sup>−1</sup>A<sup>−1</sup> = (1/11)[[14,5],[5,1]] = (AB)<sup>−1</sup></span>. <i>OR:</i> <span class='expr'>x = 3, y = −1</span>.<br/>"
                            "<b>Q.22:</b> <span class='expr'>a<sub>2</sub>−a<sub>1</sub>=(1,0,−1), b<sub>1</sub>&times;b<sub>2</sub>=(3,−1,−7)</span> &rArr; <span class='expr'>SD = |(1)(3)+0+(−1)(−7)|/&radic;(9+1+49) = 10/&radic;59</span>. <i>OR:</i> Standard DRs: <span class='expr'>(−3, 2p/7, 2)</span> &amp; <span class='expr'>(−3p/7, 1, −5)</span>; perpendicularity dot=0 gives <span class='expr'>9p/7 + 2p/7 − 10 = 0 &rArr; p = 70/11</span>.<br/>"
                            "<b>Q.23:</b> Using King's rule <span class='expr'>&int;<sub>a</sub><sup>b</sup> f(x)dx = &int;<sub>a</sub><sup>b</sup> f(a+b−x)dx</span> with <span class='expr'>a+b = &pi;/2</span> gives <span class='expr'>tan(&pi;/2−x) = cot x</span>; adding 2I gives <span class='expr'>2I = &pi;/3 − &pi;/6 = &pi;/6 &rArr; I = &pi;/12</span>. <i>OR:</i> Standard King's rule result: <span class='expr'>I = −(&pi;/2) log 2</span>."
                        ),
                    },
                ],
            },
            # =====================================================================
            # 2025 MATHEMATICS (202504_A)
            # =====================================================================
            {
                "year": "2025",
                "paper_code": "202504 (Set-A)",
                "max_marks": 80,
                "duration": "3 Hours",
                "total_qs": "23 Questions",
                "instructions": [
                    "All questions are compulsory. Subquestions of Q.1 to Q.5 carry 1 mark each.",
                    "Q.6–Q.15 carry 2 marks each; Q.16–Q.19 carry 3 marks each; Q.20–Q.23 carry 4 marks each (internal choice provided).",
                ],
                "q_blocks": [
                    {
                        "qnum": "Q.1", "topic": "Choose Correct Option (MCQs)", "marks": "1×6 = 6", "allow_split": True,
                        "body_html": (
                            "<ol class='sub-list' type='i'>"
                            "<li>If <span class='expr'>f : R &rarr; R</span> be defined as <span class='expr'>f(x) = 3x</span>, then:<div class='opt-inline'><span>(a) one-one onto</span><span>(b) many one onto</span><span>(c) one-one not onto</span><span>(d) neither</span></div></li>"
                            "<li>The principal value of <span class='expr'>cos<sup>−1</sup>(−1/&radic;2)</span> is:<div class='opt-inline'><span>(a) &pi;/3</span><span>(b) 3&pi;/4</span><span>(c) 2&pi;/3</span><span>(d) −&pi;/3</span></div></li>"
                            "<li>If <span class='expr'>A = [[cos &alpha;, −sin &alpha;], [sin &alpha;, cos &alpha;]]</span> and <span class='expr'>A + A' = I</span>, then <span class='expr'>&alpha;</span> is:<div class='opt-inline'><span>(a) &pi;/6</span><span>(b) &pi;</span><span>(c) 3&pi;/2</span><span>(d) &pi;/3</span></div></li>"
                            "<li>If <span class='expr'>|1, x; x, 1| = |0, 2; 1, 2|</span>, then value of <i>x</i> is:<div class='opt-inline'><span>(a) 0</span><span>(b) &plusmn;1</span><span>(c) &plusmn;&radic;3</span><span>(d) &plusmn;&radic;2</span></div></li>"
                            "<li>If <span class='expr'>a&#8407;</span> and <span class='expr'>b&#8407;</span> are two non-zero vectors and <span class='expr'>a&#8407;&middot;b&#8407; = 0</span>, then angle between them is:<div class='opt-inline'><span>(a) &theta; = &pi;/2</span><span>(b) &theta; = 0</span><span>(c) &theta; = &pi;</span><span>(d) &theta; = &pi;/4</span></div></li>"
                            "<li>Probability of obtaining an odd prime number on each die, when a pair of dice is rolled, is:<div class='opt-inline'><span>(a) 0</span><span>(b) 1/3</span><span>(c) 1/18</span><span>(d) 1/36</span></div></li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.2–Q.5", "topic": "Blanks, True/False, Match Column & One-Word (26 Marks)", "marks": "26", "allow_split": True,
                        "body_html": (
                            "<b>Q.2 Fill in the blanks (1&times;6=6):</b> (i) If <span class='expr'>y = log(log x), x&gt;1</span>, then <span class='expr'>dy/dx = ___</span>. (ii) Rate of change of area of circle w.r.t. radius at <span class='expr'>r = 6 cm</span> is ___. (iii) If <span class='expr'>−1 &le; x &le; 1</span>, then <span class='expr'>sin(sin<sup>−1</sup> x) = ___</span>. (iv) If <i>l, m, n</i> are DCs of a line, <span class='expr'>l<sup>2</sup>+m<sup>2</sup>+n<sup>2</sup> = ___</span>. (v) If <span class='expr'>A={1,2,3}</span>, number of equivalence relations containing (1,2) is ___. (vi) Vector sum of three sides of a triangle taken in order is ___.<br/>"
                            "<b>Q.3 Write True or False (1&times;6=6):</b> (i) If <i>f</i> is invertible, then <i>f</i> must be one-one and onto. (ii) If <span class='expr'>A' = −A</span>, then <i>A</i> is symmetric. (iii) Inverse of a square matrix, if it exists, is unique. (iv) Differential coefficient of <span class='expr'>sec<sup>2</sup> x</span> w.r.t. <i>x</i> is <span class='expr'>tan x</span>. (v) If <i>A</i> is invertible of order 2, <span class='expr'>det(A<sup>−1</sup>) = det(A)</span>. (vi) If <i>A</i> is singular matrix, <span class='expr'>|A| = 0</span>.<br/>"
                            "<b>Q.4 Match Columns (1&times;7=7):</b> Col A: (i) <span class='expr'>&int; dx/&radic;(x<sup>2</sup>+a<sup>2</sup>)</span>, (ii) <span class='expr'>&int; &radic;(x<sup>2</sup>+a<sup>2</sup>) dx</span>, (iii) <span class='expr'>&int; tan x dx</span>, (iv) <span class='expr'>&int; cot x dx</span>, (v) <span class='expr'>&int; &radic;(x<sup>2</sup>−9) dx</span>, (vi) <span class='expr'>&int; dx/&radic;(x<sup>2</sup>−9)</span>, (vii) simplest form of <span class='expr'>tan(1/&radic;(x<sup>2</sup>−1)), x&gt;1</span>. Col B: (a) <span class='expr'>log|sin x|+c</span>, (b) <span class='expr'>(x/2)&radic;(x<sup>2</sup>−9)−(9/2)log|x+&radic;(x<sup>2</sup>−9)|+c</span>, (c) <span class='expr'>cosec<sup>−1</sup> x</span>, (d) <span class='expr'>log|x+&radic;(x<sup>2</sup>−9)|+c</span>, (e) <span class='expr'>(x/2)&radic;(x<sup>2</sup>+a<sup>2</sup>)+(a<sup>2</sup>/2)log|x+&radic;(x<sup>2</sup>+a<sup>2</sup>)|+c</span>, (f) <span class='expr'>log|x+&radic;(x<sup>2</sup>+a<sup>2</sup>)|+c</span>, (g) <span class='expr'>log|sec x|+c</span>.<br/>"
                            "<b>Q.5 Answer in one word/sentence (1&times;7=7):</b> (i) Min value of <span class='expr'>f(x) = |x|, x&isin;R</span>. (ii) If <span class='expr'>P(B)=0.5, P(A&cap;B)=0.32</span>, write <span class='expr'>P(A/B)</span>. (iii) Define scalar matrix. (iv) Value of <span class='expr'>(&icirc;&times;&jcirc;)&middot;k&#770; + (&jcirc;&times;k&#770;)&middot;&icirc;</span>. (v) If <span class='expr'>A=[[1,2],[3,4]]</span>, write <span class='expr'>|adj(A)|</span>. (vi) Range of principal value of <span class='expr'>tan<sup>−1</sup> x</span>. (vii) Interval where <span class='expr'>f(x) = x<sup>2</sup> − 2x</span> is increasing."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.15", "topic": "2-Mark Short Questions (Set Theory, ITF, Matrices, Calculus, Vectors, 3D)", "marks": "2×10 = 20", "allow_split": True,
                        "body_html": (
                            "<b>Q.6.</b> Show <span class='expr'>R={(1,2),(2,1)}</span> on <span class='expr'>{1,2,3}</span> is symmetric, neither reflexive nor transitive. <b>OR</b> Show <span class='expr'>f={(1,4),(2,5),(3,6)}</span> is one-one.<br/>"
                            "<b>Q.7.</b> Prove <span class='expr'>3 cos<sup>−1</sup> x = cos<sup>−1</sup>(4x<sup>3</sup>−3x), x&isin;[1/2, 1]</span>. <b>OR</b> Find <span class='expr'>tan<sup>−1</sup>(&radic;3) − sec<sup>−1</sup>(−2)</span>.<br/>"
                            "<b>Q.8.</b> If <span class='expr'>x[2;3] + y[-1;1] = [10;5]</span>, find <i>x, y</i>. <b>OR</b> Show <span class='expr'>[[0,1,-1],[-1,0,1],[1,-1,0]]</span> is skew-symmetric.<br/>"
                            "<b>Q.9.</b> Find adjoint of <span class='expr'>A = [[2,3],[1,4]]</span>. <b>OR</b> Area of triangle with vertices <span class='expr'>(1,0), (6,0), (4,3)</span> using determinants.<br/>"
                            "<b>Q.10.</b> If <span class='expr'>2x+3y = sin y</span>, find <span class='expr'>dy/dx</span>. <b>OR</b> If <span class='expr'>x = a cos&theta;, y = b sin&theta;</span>, find <span class='expr'>dy/dx</span>.<br/>"
                            "<b>Q.11.</b> Find <span class='expr'>&int; cos<sup>2</sup> x dx</span>. <b>OR</b> Evaluate <span class='expr'>&int;<sub>0</sub><sup>&pi;/2</sup> sin<sup>4</sup> x / (sin<sup>4</sup>x + cos<sup>4</sup>x) dx</span>.<br/>"
                            "<b>Q.12.</b> Verify <span class='expr'>y = e<sup>−3x</sup></span> solves <span class='expr'>y'' + y' − 6y = 0</span>. <b>OR</b> Solve <span class='expr'>dy/dx = −4xy<sup>2</sup></span>.<br/>"
                            "<b>Q.13.</b> Find unit vector along <span class='expr'>PQ&#8407;</span> for <span class='expr'>P(1,2,3), Q(4,5,6)</span>. <b>OR</b> Projection of <span class='expr'>2&icirc;+3&jcirc;+2k&#770;</span> on <span class='expr'>&icirc;+2&jcirc;+k&#770;</span>.<br/>"
                            "<b>Q.14.</b> Angle between <span class='expr'>&icirc;+&jcirc;−k&#770;</span> and <span class='expr'>&icirc;−&jcirc;+k&#770;</span>. <b>OR</b> Find <span class='expr'>|x&#8407;|</span> if <span class='expr'>(x&#8407;−a&#8407;)&middot;(x&#8407;+a&#8407;) = 12</span> for unit vector <span class='expr'>a&#8407;</span>.<br/>"
                            "<b>Q.15.</b> Vector equation of line through <span class='expr'>(5,2,−4)</span> parallel to <span class='expr'>3&icirc;+2&jcirc;−8k&#770;</span>. <b>OR</b> Show <span class='expr'>(x−5)/7=(y+2)/−5=z/1</span> and <span class='expr'>x/1=y/2=z/3</span> are perpendicular."
                        ),
                    },
                    {
                        "qnum": "Q.16–Q.23", "topic": "3-Mark & 4-Mark Questions (AOD, Area, LPP, Bayes, Continuity, Integrals, ODE, 3D)", "marks": "28", "allow_split": True,
                        "body_html": (
                            "<b>Q.16 (3M).</b> Wave radius grows at <span class='expr'>4 cm/s</span>; find rate of area increase at <span class='expr'>r=10 cm</span>. <b>OR</b> Intervals where <span class='expr'>4x<sup>3</sup>−6x<sup>2</sup>−72x+30</span> is (a) increasing (b) decreasing.<br/>"
                            "<b>Q.17 (3M).</b> Area of circle <span class='expr'>x<sup>2</sup>+y<sup>2</sup> = 16</span> by integration. <b>OR</b> Area of ellipse <span class='expr'>x<sup>2</sup>/4 + y<sup>2</sup>/9 = 1</span>.<br/>"
                            "<b>Q.18 (3M).</b> Maximise <span class='expr'>Z = 3x+4y</span> s.t. <span class='expr'>x+y &le; 4, x,y &ge; 0</span>. <b>OR</b> Minimize <span class='expr'>Z = −4x+3y</span> s.t. <span class='expr'>x+2y &le; 8, 3x+2y &le; 12, x,y &ge; 0</span>.<br/>"
                            "<b>Q.19 (3M).</b> Bag I (3R,3B), Bag II (4R,5B); 1 red ball drawn &rarr; probability from Bag I. <b>OR</b> Die thrown once: E='multiple of 3', F='even'; test independence.<br/>"
                            "<b>Q.20 (4M).</b> If <span class='expr'>y = sin<sup>−1</sup> x</span>, show <span class='expr'>(1−x<sup>2</sup>)y'' − xy' = 0</span>. <b>OR</b> Find <i>K</i> so <span class='expr'>f(x) = K cos x/(&pi;−2x) (x&ne;&pi;/2), 3 (x=&pi;/2)</span> is continuous at <span class='expr'>&pi;/2</span>.<br/>"
                            "<b>Q.21 (4M).</b> Evaluate <span class='expr'>&int;<sub>0</sub><sup>&pi;</sup> x sin x / (1 + cos<sup>2</sup>x) dx</span>. <b>OR</b> Evaluate <span class='expr'>&int; xe<sup>x</sup>/(1+x)<sup>2</sup> dx</span>.<br/>"
                            "<b>Q.22 (4M).</b> Solve <span class='expr'>x dy/dx + 2y = x<sup>2</sup></span>. <b>OR</b> Solve <span class='expr'>(x<sup>2</sup>−y<sup>2</sup>)dx + 2xy dy = 0</span>.<br/>"
                            "<b>Q.23 (4M).</b> Shortest distance between <span class='expr'>(x+1)/7=(y+1)/−6=(z+1)/1</span> and <span class='expr'>(x−3)/1=(y−5)/−2=(z−7)/1</span>. <b>OR</b> Between <span class='expr'>r&#8407;=(&icirc;+2&jcirc;+k&#770;)+&lambda;(&icirc;−&jcirc;+k&#770;)</span> and <span class='expr'>r&#8407;=(2&icirc;−&jcirc;−k&#770;)+&mu;(2&icirc;+&jcirc;+2k&#770;)</span>."
                        ),
                    },
                ],
                "a_blocks": [
                    {
                        "qnum": "Q.1–Q.5", "prio": "MIMP", "topic": "Verified Objectives Key (MP Board 2025 • Q.1–Q.5)", "allow_split": True,
                        "body_html": (
                            "<b>Q.1 MCQs:</b> (i) <b>(a)</b> one-one onto; (ii) <b>(b)</b> <span class='expr'>3&pi;/4</span>; (iii) <b>(d)</b> <span class='expr'>&pi;/3</span> (<span class='expr'>2 cos&alpha;=1</span>); (iv) <b>(c)</b> <span class='expr'>&plusmn;&radic;3</span> (<span class='expr'>1−x<sup>2</sup>=−2</span>); (v) <b>(a)</b> <span class='expr'>&pi;/2</span>; (vi) <b>Discrepancy Note:</b> Odd primes on a die are {3,5} (2/6 = 1/3 each) &rArr; exact pair probability = <span class='expr'>(1/3)<sup>2</sup> = 1/9</span> (MPBSE modified 2024's 'even prime' = 1/36 question without changing printed options (a)-(d)).<br/>"
                            "<b>Q.2 Blanks:</b> (i) <span class='expr'>1/(x log x)</span>; (ii) <span class='expr'>12&pi; cm<sup>2</sup>/cm</span> (<span class='expr'>dA/dr=2&pi;r</span>); (iii) <span class='expr'>x</span>; (iv) <span class='expr'>1</span>; (v) <span class='expr'>2</span>; (vi) <span class='expr'>Zero vector (0&#8407;)</span>.<br/>"
                            "<b>Q.3 T/F:</b> (i) <b>True</b>; (ii) <b>False</b> (skew-symmetric); (iii) <b>True</b>; (iv) <b>False</b> (derivative is <span class='expr'>2 sec<sup>2</sup>x tan x</span>); (v) <b>False</b> (<span class='expr'>1/det(A)</span>); (vi) <b>True</b>.<br/>"
                            "<b>Q.4 Match:</b> (i)&rarr;(f); (ii)&rarr;(e); (iii)&rarr;(g); (iv)&rarr;(a); (v)&rarr;(b); (vi)&rarr;(d); (vii) Note: <span class='expr'>tan(1/&radic;(x<sup>2</sup>−1)) = cot<sup>−1</sup>(1/&radic;(x<sup>2</sup>−1))?</span> Wait: putting <span class='expr'>x = sec&theta;</span> gives <span class='expr'>1/&radic;(x<sup>2</sup>−1) = cot&theta;</span>; if outer function is <span class='expr'>cosec<sup>−1</sup> x</span> as listed in (c), note (c) <span class='expr'>cosec<sup>−1</sup> x</span> is the intended board match option remaining.<br/>"
                            "<b>Q.5 One-word:</b> (i) <span class='expr'>0</span>; (ii) <span class='expr'>0.32/0.5 = 0.64</span>; (iii) Diagonal matrix with all main diagonal elements equal; (iv) <span class='expr'>1+1 = 2</span>; (v) <span class='expr'>det(A)=−2 &rArr; |adj A| = −2</span>; (vi) <span class='expr'>(−&pi;/2, &pi;/2)</span>; (vii) <span class='expr'>f'(x)=2x−2&ge;0 &rArr; [1, &infin;)</span>."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.15", "prio": "MIMP", "topic": "Verified 2-Mark Solutions (MP Board 2025 • Q.6–Q.15)", "allow_split": True,
                        "body_html": (
                            "<b>Q.6:</b> <span class='expr'>(1,2),(2,1)&isin;R</span> &rArr; symmetric, missing (1,1) (not reflexive) and (1,1) for (1,2),(2,1) (not transitive). <i>OR:</i> Distinct inputs 1,2,3 have distinct images 4,5,6 &rArr; one-one.<br/>"
                            "<b>Q.7:</b> Put <span class='expr'>x = cos&theta;</span>: <span class='expr'>cos<sup>−1</sup>(cos 3&theta;) = 3&theta; = 3 cos<sup>−1</sup>x</span>. <i>OR:</i> <span class='expr'>&pi;/3 − (&pi; − &pi;/3) = &pi;/3 − 2&pi;/3 = −&pi;/3</span>.<br/>"
                            "<b>Q.8:</b> <span class='expr'>2x−y=10, 3x+y=5 &rArr; 5x=15 &rArr; x=3, y=−4</span>. <i>OR:</i> <span class='expr'>A' = −A</span> verified.<br/>"
                            "<b>Q.9:</b> <span class='expr'>adj(A) = [[4,−3],[−1,2]]</span>. <i>OR:</i> <span class='expr'>&Delta; = (1/2)|1(0−3) − 0 + 1(18)| = 15/2 sq. units</span>.<br/>"
                            "<b>Q.10:</b> <span class='expr'>2+3y' = cos y &middot; y' &rArr; dy/dx = 2/(cos y − 3)</span>. <i>OR:</i> <span class='expr'>dy/dx = (b cos&theta;)/(−a sin&theta;) = −(b/a) cot&theta;</span>.<br/>"
                            "<b>Q.11:</b> <span class='expr'>&int;(1+cos 2x)/2 dx = x/2 + (sin 2x)/4 + C</span>. <i>OR:</i> By King's rule, <span class='expr'>2I = &pi;/2 &rArr; I = &pi;/4</span>.<br/>"
                            "<b>Q.12:</b> <span class='expr'>9e<sup>−3x</sup> − 3e<sup>−3x</sup> − 6e<sup>−3x</sup> = 0</span>. <i>OR:</i> <span class='expr'>−1/y = −2x<sup>2</sup> + C &rArr; y = 1/(2x<sup>2</sup> + k)</span>.<br/>"
                            "<b>Q.13:</b> <span class='expr'>PQ&#8407; = 3&icirc;+3&jcirc;+3k&#770; &rArr; unit = (&icirc;+&jcirc;+k&#770;)/&radic;3</span>. <i>OR:</i> <span class='expr'>(2+6+2)/&radic;(1+4+1) = 10/&radic;6</span>.<br/>"
                            "<b>Q.14:</b> <span class='expr'>cos&theta; = (1−1−1)/(&radic;3&middot;&radic;3) = −1/3 &rArr; &theta; = cos<sup>−1</sup>(−1/3)</span>. <i>OR:</i> <span class='expr'>|x|<sup>2</sup> − 1 = 12 &rArr; |x| = &radic;13</span>.<br/>"
                            "<b>Q.15:</b> <span class='expr'>r&#8407; = (5&icirc;+2&jcirc;−4k&#770;) + &lambda;(3&icirc;+2&jcirc;−8k&#770;)</span>. <i>OR:</i> Dot of DRs = <span class='expr'>7(1)−5(2)+1(3) = 0</span> &rArr; perpendicular."
                        ),
                    },
                    {
                        "qnum": "Q.16–Q.23", "prio": "MIMP", "topic": "Verified 3-Mark & 4-Mark Solutions (MP Board 2025 • Q.16–Q.23)", "allow_split": True,
                        "body_html": (
                            "<b>Q.16:</b> <span class='expr'>dA/dt = 2&pi;r(dr/dt) = 2&pi;(10)(4) = 80&pi; cm<sup>2</sup>/s</span>. <i>OR:</i> <span class='expr'>f'(x) = 12(x−3)(x+2)</span> &rArr; Inc on <span class='expr'>(−&infin;,−2]&cup;[3,&infin;)</span>, Dec on <span class='expr'>[−2,3]</span>.<br/>"
                            "<b>Q.17:</b> Circle area = <span class='expr'>16&pi;</span> sq. units. <i>OR:</i> Ellipse <span class='expr'>a=2, b=3 &rArr; &pi;ab = 6&pi;</span> sq. units.<br/>"
                            "<b>Q.18:</b> Max <span class='expr'>Z=3x+4y</span> at <span class='expr'>(0,4) = 16</span>. <i>OR:</i> Corners <span class='expr'>(0,0), (4,0), (2,3), (0,4)</span> &rArr; Min <span class='expr'>Z = −16</span> at <span class='expr'>(4,0)</span>.<br/>"
                            "<b>Q.19:</b> Bayes: <span class='expr'>P(E<sub>1</sub>|R) = (1/2 &times; 1/2) / (1/2 &times; 1/2 + 1/2 &times; 4/9) = (1/2)/(17/18) = 9/17</span>. <i>OR:</i> <span class='expr'>P(E)=2/6=1/3, P(F)=3/6=1/2, P(E&cap;F)=P({6})=1/6 = P(E)P(F)</span> &rArr; Independent.<br/>"
                            "<b>Q.20:</b> <span class='expr'>&radic;(1−x<sup>2</sup>)y' = 1</span> &rArr; squaring &amp; differentiating yields <span class='expr'>(1−x<sup>2</sup>)y'' − xy' = 0</span>. <i>OR:</i> <span class='expr'>lim_{h->0} (K sin h)/(2h) = K/2 = 3 &rArr; K = 6</span>.<br/>"
                            "<b>Q.21:</b> Using King's rule, <span class='expr'>2I = &pi; &int;<sub>0</sub><sup>&pi;</sup> sin x/(1+cos<sup>2</sup>x) dx = &pi;(&pi;/2) &rArr; I = &pi;<sup>2</sup>/4</span>. <i>OR:</i> Rewrite <span class='expr'>e<sup>x</sup>[1/(1+x) − 1/(1+x)<sup>2</sup>] &rArr; e<sup>x</sup>/(1+x) + C</span>.<br/>"
                            "<b>Q.22:</b> Linear DE: <span class='expr'>I.F. = e<sup>&int; 2/x dx</sup> = x<sup>2</sup> &rArr; y x<sup>2</sup> = x<sup>4</sup>/4 + C &rArr; y = x<sup>2</sup>/4 + Cx<sup>−2</sup></span>. <i>OR:</i> Homogeneous <span class='expr'>y=vx</span> gives <span class='expr'>x<sup>2</sup> + y<sup>2</sup> = Cx</span>.<br/>"
                            "<b>Q.23:</b> Cartesian lines: <span class='expr'>|116| / &radic;116 = &radic;116 = 2&radic;29</span>. <i>OR:</i> Vectors: <span class='expr'>|(1,-3,-2)&middot;(-3,0,3)| / &radic;(9+0+9) = 9/(3&radic;2) = 3/&radic;2</span>."
                        ),
                    },
                ],
            },
            # =====================================================================
            # 2024 MATHEMATICS (I-0770_A)
            # =====================================================================
            {
                "year": "2024",
                "paper_code": "I-0770 (Set-A)",
                "max_marks": 80,
                "duration": "3 Hours",
                "total_qs": "23 Questions",
                "instructions": [
                    "All questions are compulsory. Subquestions of Q.1 to Q.5 carry 1 mark each.",
                    "Q.6–Q.15 carry 2 marks; Q.16–Q.19 carry 3 marks; Q.20–Q.23 carry 4 marks (internal OR options).",
                ],
                "q_blocks": [
                    {
                        "qnum": "Q.1", "topic": "Choose Correct Option (MCQs)", "marks": "1×6 = 6", "allow_split": True,
                        "body_html": (
                            "<ol class='sub-list' type='i'>"
                            "<li>If <span class='expr'>f : R &rarr; R</span> be defined as <span class='expr'>f(x) = x<sup>2</sup></span>, then:<div class='opt-inline'><span>(a) one-one onto</span><span>(b) many one onto</span><span>(c) one-one not onto</span><span>(d) neither one-one nor onto</span></div></li>"
                            "<li>The principal value of <span class='expr'>sin<sup>−1</sup>(−1/2)</span> is:<div class='opt-inline'><span>(a) &pi;/6</span><span>(b) −&pi;/6</span><span>(c) 4&pi;/3</span><span>(d) 2&pi;/3</span></div></li>"
                            "<li>Number of all possible matrices of order <span class='expr'>2&times;2</span> with each entry 0 or 1 is:<div class='opt-inline'><span>(a) 27</span><span>(b) 512</span><span>(c) 16</span><span>(d) 2</span></div></li>"
                            "<li>Probability of obtaining an even prime number on each die, when a pair of dice is rolled, is:<div class='opt-inline'><span>(a) 0</span><span>(b) 1/3</span><span>(c) 1/12</span><span>(d) 1/36</span></div></li>"
                            "<li>If <i>A</i> is a nonsingular square matrix of order <span class='expr'>3&times;3</span> and <span class='expr'>|A| = 2</span>, then <span class='expr'>|adj A|</span> equals:<div class='opt-inline'><span>(a) 4</span><span>(b) 2</span><span>(c) 8</span><span>(d) 0</span></div></li>"
                            "<li>If <span class='expr'>a&#8407;</span> and <span class='expr'>b&#8407;</span> are two non-zero vectors, then <span class='expr'>a&#8407;&middot;b&#8407; = −|a&#8407;||b&#8407;|</span>, if:<div class='opt-inline'><span>(a) &theta; = &pi;/2</span><span>(b) &theta; = 0&deg;</span><span>(c) &theta; = &pi;</span><span>(d) &theta; = 3&pi;/2</span></div></li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.2–Q.5", "topic": "Blanks, True/False, Match & One-Word (26 Marks)", "marks": "26", "allow_split": True,
                        "body_html": (
                            "<b>Q.2 Blanks (1&times;6=6):</b> (i) Relation <i>R</i> in <i>A</i> is ___ if reflexive, symmetric and transitive. (ii) Value of ITF lying in principal branch is called ___ value. (iii) If <span class='expr'>A' = A</span>, <i>A</i> is called ___ matrix. (iv) Value of <span class='expr'>|cos&theta;, −sin&theta;; sin&theta;, cos&theta;|</span> is ___. (v) Differential coefficient of <span class='expr'>e<sup>−x</sup></span> is ___. (vi) Point <i>C</i> where <span class='expr'>f'(C)=0</span> or <i>f</i> is non-differentiable is called ___ point.<br/>"
                            "<b>Q.3 True/False (1&times;6=6):</b> (i) <span class='expr'>f:X&rarr;Y</span> is one-one if <span class='expr'>f(x<sub>1</sub>)=f(x<sub>2</sub>) &rArr; x<sub>1</sub>&ne;x<sub>2</sub></span>. (ii) Range of principal branch of <span class='expr'>cot<sup>−1</sup></span> is <span class='expr'>(0, &pi;)</span>. (iii) Any square matrix = sum of symmetric and skew-symmetric matrix. (iv) Multiplication of diagonal matrices of same order is commutative. (v) Differential coefficient of <span class='expr'>1/x</span> w.r.t. <i>x</i> is <span class='expr'>log x</span>. (vi) Acute angle &theta; between lines with DCs l<sub>1</sub>,m<sub>1</sub>,n<sub>1</sub> and l<sub>2</sub>,m<sub>2</sub>,n<sub>2</sub> satisfies <span class='expr'>sin&theta; = |l<sub>1</sub>l<sub>2</sub>+m<sub>1</sub>m<sub>2</sub>+n<sub>1</sub>n<sub>2</sub>|</span>.<br/>"
                            "<b>Q.4 Match Columns (1&times;7=7):</b> Col A: (i) <span class='expr'>&int;&radic;(x<sup>2</sup>−a<sup>2</sup>)dx</span>, (ii) <span class='expr'>&int;&radic;(a<sup>2</sup>−x<sup>2</sup>)dx</span>, (iii) <span class='expr'>&int;dx/&radic;(x<sup>2</sup>−a<sup>2</sup>)</span>, (iv) <span class='expr'>&int;dx/&radic;(a<sup>2</sup>−x<sup>2</sup>)</span>, (v) <span class='expr'>&int;dx/(x<sup>2</sup>−a<sup>2</sup>)</span>, (vi) <span class='expr'>&int;dx/(a<sup>2</sup>−x<sup>2</sup>)</span>, (vii) Simplest form of <span class='expr'>cot<sup>−1</sup>(1/&radic;(x<sup>2</sup>−1)), x&gt;1</span>. Col B has options (a)–(i) standard integral formulas plus (f) <span class='expr'>sec<sup>−1</sup>x</span>, (i) <span class='expr'>tan<sup>−1</sup>x</span>.<br/>"
                            "<b>Q.5 One-word (1&times;7=7):</b> (i) Min value of <span class='expr'>f(x)=x<sup>2</sup></span>. (ii) If <span class='expr'>A&sub;B, P(A)&ne;0</span>, write <span class='expr'>P(B/A)</span>. (iii) If <span class='expr'>x(&icirc;+&jcirc;+k&#770;)</span> is unit vector, find <i>x</i>. (iv) <span class='expr'>&icirc;&middot;(&jcirc;&times;k&#770;)+&jcirc;&middot;(&icirc;&times;k&#770;)+k&#770;&middot;(&icirc;&times;&jcirc;)</span>. (v) Degree of <span class='expr'>xy y'' + x(y')<sup>2</sup> − y y' = 0</span>. (vi) Integrating factor of <span class='expr'>dy/dx + 2y = sin x</span>. (vii) Arbitrary constants in particular solution of 3rd order DE."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.15", "topic": "2-Mark Short Questions (MP Board 2024 • Q.6–Q.15)", "marks": "2×10 = 20", "allow_split": True,
                        "body_html": (
                            "<b>Q.6.</b> Show one-one <span class='expr'>f:{1,2,3}&rarr;{1,2,3}</span> must be onto. <b>OR</b> Show <span class='expr'>R={(1,2),(2,1),(2,3),(3,2)}</span> is symmetric, neither reflexive nor transitive.<br/>"
                            "<b>Q.7.</b> Prove <span class='expr'>tan<sup>−1</sup>&radic;x = (1/2)cos<sup>−1</sup>((1−x)/(1+x))</span>. <b>OR</b> Evaluate <span class='expr'>tan<sup>−1</sup>[2 cos(2 sin<sup>−1</sup>(1/2))]</span>.<br/>"
                            "<b>Q.8.</b> Solve <span class='expr'>2[[x,z],[y,t]] + 3[[1,-1],[0,2]] = 3[[3,5],[4,6]]</span>. <b>OR</b> Verify <span class='expr'>A − A'</span> is skew-symmetric for <span class='expr'>A=[[1,5],[6,7]]</span>.<br/>"
                            "<b>Q.9.</b> If <span class='expr'>2x+3y = sin x</span>, find <span class='expr'>dy/dx</span>. <b>OR</b> If <span class='expr'>x=a cos&theta;, y=a sin&theta;</span>, find <span class='expr'>dy/dx</span>.<br/>"
                            "<b>Q.10.</b> Show <span class='expr'>f(x)=3x+17</span> is increasing on R. <b>OR</b> <span class='expr'>cos x</span> decreasing on <span class='expr'>(0,&pi;)</span>.<br/>"
                            "<b>Q.11.</b> Circle radius increases at <span class='expr'>0.7 cm/s</span>; rate of circumference at <span class='expr'>r=4.9</span>. <b>OR</b> Rate of area at <span class='expr'>r=20 cm</span> if <span class='expr'>dr/dt=3 cm/s</span>.<br/>"
                            "<b>Q.12.</b> Find <span class='expr'>&int; xe<sup>x</sup> dx</span>. <b>OR</b> Find <span class='expr'>&int; (2−3 sin x)/cos<sup>2</sup>x dx</span>.<br/>"
                            "<b>Q.13.</b> Prove <span class='expr'>(a&#8407;+b&#8407;)&middot;(a&#8407;+b&#8407;) = |a&#8407;|<sup>2</sup>+|b&#8407;|<sup>2</sup> &hArr; a&#8407;&perp;b&#8407;</span>. <b>OR</b> Compute <span class='expr'>(a&#8407;+b&#8407;)&times;(a&#8407;−b&#8407;)</span> for <span class='expr'>(1,1,1), (1,2,3)</span>.<br/>"
                            "<b>Q.14.</b> Angle between <span class='expr'>(&icirc;−2&jcirc;+3k&#770;)</span> and <span class='expr'>(3&icirc;−2&jcirc;+k&#770;)</span>. <b>OR</b> Projection of <span class='expr'>&icirc;+3&jcirc;+7k&#770;</span> on <span class='expr'>7&icirc;−&jcirc;+8k&#770;</span>.<br/>"
                            "<b>Q.15.</b> Vector line through <span class='expr'>2&icirc;−&jcirc;+4k&#770;</span> along <span class='expr'>3&icirc;+2&jcirc;−2k&#770;</span>. <b>OR</b> Show lines <span class='expr'>(x+5)/7=(y+2)/−5=z/−1</span> and <span class='expr'>x/−1=(y−1)/−2=(z+2)/3</span> are perpendicular."
                        ),
                    },
                    {
                        "qnum": "Q.16–Q.23", "topic": "3-Mark & 4-Mark Questions (MP Board 2024 • Q.16–Q.23)", "marks": "28", "allow_split": True,
                        "body_html": (
                            "<b>Q.16 (3M).</b> Area of circle <span class='expr'>x<sup>2</sup>+y<sup>2</sup>=a<sup>2</sup></span>. <b>OR</b> Area of ellipse <span class='expr'>x<sup>2</sup>/a<sup>2</sup>+y<sup>2</sup>/b<sup>2</sup>=1</span>.<br/>"
                            "<b>Q.17 (3M).</b> Curve through <span class='expr'>(1,1)</span> with <span class='expr'>x dy = (2x<sup>2</sup>+1)dx</span>. <b>OR</b> Solve <span class='expr'>dy/dx + y/x = x<sup>2</sup></span>.<br/>"
                            "<b>Q.18 (3M).</b> Maximise <span class='expr'>Z=4x+y</span> s.t. <span class='expr'>x+y&le;50, 3x+y&le;90</span>. <b>OR</b> Maximise <span class='expr'>Z=3x+2y</span> s.t. <span class='expr'>x+2y&le;10, 3x+y&le;15</span>.<br/>"
                            "<b>Q.19 (3M).</b> Bag I (3R,4B), Bag II (5R,6B); red ball drawn &rarr; P(Bag II). <b>OR</b> 3 cards without replacement: first 2 Kings and 3rd Ace.<br/>"
                            "<b>Q.20 (4M).</b> Verify <span class='expr'>(AB)<sup>−1</sup>=B<sup>−1</sup>A<sup>−1</sup></span> for <span class='expr'>[[2,3],[1,-4]], [[1,-2],[-1,3]]</span>. <b>OR</b> Solve <span class='expr'>5x+2y=4, 7x+3y=5</span> by matrix method.<br/>"
                            "<b>Q.21 (4M).</b> If <span class='expr'>y = 3 cos(log x) + 4 sin(log x)</span>, show <span class='expr'>x<sup>2</sup>y'' + xy' + y = 0</span>. <b>OR</b> Relationship between <i>a, b</i> for continuity at <span class='expr'>x=3</span> of <span class='expr'>ax+1 (x&le;3), bx+3 (x&gt;3)</span>.<br/>"
                            "<b>Q.22 (4M).</b> Evaluate <span class='expr'>&int;<sub>0</sub><sup>2</sup> x&radic;(2−x) dx</span>. <b>OR</b> Evaluate <span class='expr'>&int; x tan<sup>−1</sup> x dx</span>.<br/>"
                            "<b>Q.23 (4M).</b> Shortest distance between <span class='expr'>r&#8407;=(6&icirc;+2&jcirc;+2k&#770;)+&lambda;(&icirc;−2&jcirc;+2k&#770;)</span> and <span class='expr'>r&#8407;=(−4&icirc;−k&#770;)+&mu;(3&icirc;−2&jcirc;−2k&#770;)</span>. <b>OR</b> Value of <i>P</i> for perpendicularity of <span class='expr'>(1−x)/3=(7y−14)/(2P)=(z−3)/2</span> and <span class='expr'>(7−7x)/(3P)=(y−5)/1=(6−z)/5</span>."
                        ),
                    },
                ],
                "a_blocks": [
                    {
                        "qnum": "Q.1–Q.5", "prio": "MIMP", "topic": "Verified Objectives Key (MP Board 2024 • Q.1–Q.5)", "allow_split": True,
                        "body_html": (
                            "<b>Q.1 MCQs:</b> (i) <b>(d)</b> neither one-one nor onto (<span class='expr'>f(−1)=f(1)=1</span>; negatives have no real pre-image); (ii) <b>(b)</b> <span class='expr'>−&pi;/6</span>; (iii) <b>(c)</b> <span class='expr'>16</span> (<span class='expr'>2<sup>4</sup>=16</span>); (iv) <b>(d)</b> <span class='expr'>1/36</span> (even prime = {2} on each die &rarr; 1/6 &times; 1/6); (v) <b>(a)</b> <span class='expr'>4</span> (<span class='expr'>|A|<sup>3−1</sup> = 2<sup>2</sup>=4</span>); (vi) <b>(c)</b> <span class='expr'>&theta; = &pi;</span> (<span class='expr'>cos&pi;=−1</span>).<br/>"
                            "<b>Q.2 Blanks:</b> (i) <span class='expr'>Equivalence</span>; (ii) <span class='expr'>Principal</span>; (iii) <span class='expr'>Symmetric</span>; (iv) <span class='expr'>cos<sup>2</sup>&theta;+sin<sup>2</sup>&theta; = 1</span>; (v) <span class='expr'>−e<sup>−x</sup></span>; (vi) <span class='expr'>Critical</span> point.<br/>"
                            "<b>Q.3 T/F:</b> (i) <b>False</b> (must yield x<sub>1</sub>=x<sub>2</sub>); (ii) <b>True</b>; (iii) <b>True</b> (<span class='expr'>A = (A+A')/2 + (A−A')/2</span>); (iv) <b>True</b>; (v) <b>False</b> (derivative is <span class='expr'>−1/x<sup>2</sup></span>; log x is integral); (vi) <b>False</b> (it is <span class='expr'>cos &theta;</span>, not sin &theta;).<br/>"
                            "<b>Q.4 Match:</b> (i)&rarr;(e); (ii)&rarr;(c); (iii)&rarr;(d); (iv)&rarr;(b); (v)&rarr;(a); (vi)&rarr;(g); (vii)&rarr;(f) <span class='expr'>sec<sup>−1</sup> x</span> (let <span class='expr'>x = sec&theta; &rArr; cot<sup>−1</sup>(tan&theta;) = &pi;/2 − &theta;</span>? Note: actually <span class='expr'>1/&radic;(x<sup>2</sup>−1) = cot&theta; &rArr; cot<sup>−1</sup>(cot&theta;) = &theta; = sec<sup>−1</sup>x</span>!).<br/>"
                            "<b>Q.5 One-word:</b> (i) <span class='expr'>0</span>; (ii) <span class='expr'>1</span> (since A&sub;B &rArr; A&cap;B=A &rArr; P(A)/P(A)=1); (iii) <span class='expr'>x = &plusmn;1/&radic;3</span>; (iv) <span class='expr'>1</span>; (v) <span class='expr'>1</span>; (vi) <span class='expr'>e<sup>2x</sup></span>; (vii) <span class='expr'>0</span> (zero arbitrary constants in a particular solution)."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.23", "prio": "MIMP", "topic": "Verified Subjective & Long Solutions (MP Board 2024 • Q.6–Q.23)", "allow_split": True,
                        "body_html": (
                            "<b>Q.6:</b> By Pigeonhole principle on finite 3-element set, distinct images force all 3 elements in codomain to be covered (onto). <b>Q.7:</b> Put <span class='expr'>x=tan<sup>2</sup>&theta; &rArr; &theta; = tan<sup>−1</sup>&radic;x</span>; OR <span class='expr'>&pi;/4</span>.<br/>"
                            "<b>Q.8:</b> <span class='expr'>2x+3=9&rArr;x=3; 2z−3=15&rArr;z=9; 2y=12&rArr;y=6; 2t+6=18&rArr;t=6</span>. <b>Q.9:</b> <span class='expr'>(cos x − 2)/3</span>; OR <span class='expr'>−cot &theta;</span>. <b>Q.10:</b> <span class='expr'>f'(x)=3&gt;0</span>.<br/>"
                            "<b>Q.11:</b> <span class='expr'>4.4 cm/s</span>; OR <span class='expr'>dA/dt = 2&pi;(20)(3) = 120&pi; cm<sup>2</sup>/s</span>. <b>Q.12:</b> <span class='expr'>(x−1)e<sup>x</sup> + C</span>; OR <span class='expr'>2 tan x − 3 sec x + C</span>.<br/>"
                            "<b>Q.13:</b> <span class='expr'>|a&#8407;+b&#8407;|<sup>2</sup> = |a&#8407;|<sup>2</sup>+|b&#8407;|<sup>2</sup>+2a&#8407;&middot;b&#8407;</span>; OR <span class='expr'>−2(a&#8407;&times;b&#8407;) = −2(&icirc;−2&jcirc;+k&#770;)</span>. <b>Q.14:</b> <span class='expr'>cos&theta; = (3+4+3)/14 = 10/14 = 5/7 &rArr; cos<sup>−1</sup>(5/7)</span>; OR <span class='expr'>60/&radic;114</span>.<br/>"
                            "<b>Q.15:</b> <span class='expr'>r&#8407;=(2&icirc;−&jcirc;+4k&#770;)+&lambda;(3&icirc;+2&jcirc;−2k&#770;)</span>; OR dot <span class='expr'>−7+10−3=0</span>. <b>Q.16:</b> <span class='expr'>&pi;a<sup>2</sup></span>; OR <span class='expr'>&pi;ab</span>.<br/>"
                            "<b>Q.17:</b> <span class='expr'>y = x<sup>2</sup> + log|x|</span>; OR <span class='expr'>I.F.=x &rArr; xy = x<sup>4</sup>/4 + C</span>. <b>Q.18:</b> Max <span class='expr'>120 at (30,0)</span>; OR corners <span class='expr'>(0,0),(5,0),(4,3),(0,5) &rArr; Z<sub>max</sub>=18 at (4,3)</span>.<br/>"
                            "<b>Q.19:</b> Bayes: <span class='expr'>(5/11)/(3/7 + 5/11) = 35 / (33+35) = 35/68</span>; OR <span class='expr'>(4/52)(3/51)(4/50) = 2/5525</span>.<br/>"
                            "<b>Q.20:</b> <span class='expr'>x=2, y=−3</span>. <b>Q.21:</b> <span class='expr'>x y' = −3 sin(log x)+4 cos(log x) &rArr; x<sup>2</sup>y''+xy'+y=0</span>; OR <span class='expr'>3a+1 = 3b+3 &rArr; a − b = 2/3</span>.<br/>"
                            "<b>Q.22:</b> <span class='expr'>16&radic;2 / 15</span>; OR <span class='expr'>(x<sup>2</sup>/2)tan<sup>−1</sup>x − x/2 + (1/2)tan<sup>−1</sup>x + C</span>. <b>Q.23:</b> <span class='expr'>a<sub>2</sub>−a<sub>1</sub>=(−10,−2,−3), b<sub>1</sub>&times;b<sub>2</sub>=(8,8,4) &rArr; SD = |−80−16−12|/12 = 108/12 = 9</span> units; OR <span class='expr'>P = 70/11</span>."
                        ),
                    },
                ],
            },
        ],
    }
