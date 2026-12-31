"""
Build Tier 1 Part II (General Studies-40) Study Notes & 5-8p Cheat Sheets:
  1. 1.Elementary_Mathematics/Math_Notes.pdf & Math_Cheat.pdf
  2. 2.General_Science/Science_Notes.pdf & Science_Cheat.pdf
  3. 3.Indian_National_Movement/History_INM_Notes.pdf & History_INM_Cheat.pdf
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_cheat_engine import card, mcq_block, pb, pcluster, render_cheat_batch
from gs_notes_engine import PART2_ROOT, mcq_block_notes, ncard, render_gs_notes_book
from gs_svgs import (
    svg_history_timeline,
    svg_math_mensuration,
    svg_math_profit_si_ci,
    svg_science_circuits,
    svg_science_optics_eye,
)


def _tbl(headers: list[str], rows: list[list[str]], widths: list[str] | None = None) -> str:
    ths = "".join(
        f"<th style='width:{widths[i]}'>{h}</th>" if widths else f"<th>{h}</th>"
        for i, h in enumerate(headers)
    )
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>"


def _cmcq(items: list[tuple]) -> str:
    letters = ["A", "B", "C", "D", "E"]
    conv = []
    for prio, src, _topic, stem, opts, ans_i, expl in items:
        opts_line = " &nbsp; ".join(f"<b>{letters[k]})</b> {opts[k]}" for k in range(len(opts)))
        conv.append((prio, src, stem, opts_line, f"{letters[ans_i]}) {opts[ans_i]} &mdash; {expl}"))
    return mcq_block(conv)


# ==============================================================================
# 1. ELEMENTARY MATHEMATICS (PART II #1 • 8/40 Qs per paper)
# ==============================================================================

def build_math_notes_spec() -> dict:
    m1_html = (
        ncard(
            "1.1 Real Numbers, Divisibility Rules & Remainders",
            "MIMP",
            "<div class='def-box'><b>Number Hierarchy (TRE 2.0 Q32 Trap):</b> <b>Natural (N)</b> = {1, 2, 3...} &subset; "
            "<b>Whole (W)</b> = {0, 1, 2...} &subset; <b>Integers (Z)</b> = {...-2, -1, 0, 1, 2...} &subset; <b>Rational (Q)</b> = p/q (q != 0). "
            "<b>Crucial Check:</b> Every natural/whole number is an integer, but <b>NOT every integer is a whole number</b> (e.g., -3 &isin; Z but -3 &notin; W). "
            "Smallest prime = <b>2</b> (only even prime); 1 is neither prime nor composite.</div>"
            + _tbl(
                ["Divisor", "Fast Divisibility Test", "Solved Example", "Priority"],
                [
                    ["<b>2, 4, 8</b>", "Last 1, 2, or 3 digits divisible by 2, 4, 8", "7352 &rarr; 52 / 4 = 13 (Yes)", pcluster()],
                    ["<b>3 &amp; 9</b>", "Sum of all digits divisible by 3 or 9", "8172 &rarr; 8+1+7+2 = 18 / 9 (Yes)", pcluster()],
                    ["<b>5 &amp; 10</b>", "Last digit 0 or 5 (for 5); ends in 0 (for 10)", "3-digit mult. of 5: 100..995 (180)", pcluster()],
                    ["<b>6 &amp; 12</b>", "Divisible by both (2 &amp; 3) for 6; (3 &amp; 4) for 12", "432 &rarr; even &amp; sum 9 (Div by 6 &amp; 12)", pcluster()],
                    ["<b>11</b>", "|(Sum odd places) - (Sum even places)| = 0 or 11k", "1364 &rarr; |(1+6)-(3+4)| = 0 (Yes)", pcluster()],
                ],
                ["13%", "40%", "31%", "16%"],
            )
            + "<div class='ex-box'><b>Solved PYQ Concept (TRE 1.0 Q1):</b> Count 3-digit numbers divisible by 5. "
            "First = 100, Last = 995, d = 5. By AP formula <span class='expr'>n = [(L - a)/d] + 1 = (995 - 100)/5 + 1 = 180</span>.</div>",
            sub="NCERT Class VI-X Foundations • Number Classification, Tests & AP Counting",
            syl=True,
        )
        + ncard(
            "1.2 Unit Digits, Factors & LCM-HCF Applications",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>Unit Digit Cyclicity (a^n)</h3>"
            "<ul class='pts'>"
            "<li><b>0, 1, 5, 6:</b> Unit digit stays identical for any power &ge; 1.</li>"
            "<li><b>4 &amp; 9:</b> Cycle = 2 (4^odd=4, 4^even=6; 9^odd=9, 9^even=1).</li>"
            "<li><b>2, 3, 7, 8:</b> Cycle = 4. Divide power by 4; remainder r &rarr; 1,2,3,4 (r=0 takes 4th power).</li>"
            "</ul></div>"
            "<div class='box box-teal'><h3>LCM, HCF &amp; Remainders</h3>"
            "<ul class='pts'>"
            "<li><span class='expr'>LCM(a,b) * HCF(a,b) = a * b</span> (for two positive integers).</li>"
            "<li><span class='expr'>HCF(a/b, c/d) = HCF(a,c) / LCM(b,d)</span> &amp; vice versa for LCM.</li>"
            "<li><b>Number of Factors:</b> For <span class='expr'>N = p^a * q^b</span>, total factors = <span class='expr'>(a+1)(b+1)</span>.</li>"
            "</ul></div></div>"
            "<div class='tip-box'><b>Euler / Remainder Trick &amp; Perfect Cubes:</b> "
            "To make a number a <b>perfect square or cube</b> by multiplication/division, prime-factorize it so exponents become multiples of 2 or 3. "
            "Example (TRE 3.0 Q33): <span class='expr'>81 = 3^4</span> &rarr; divide by <b>3</b> to get <span class='expr'>27 = 3^3</span> (perfect cube).</div>",
            sub="Cyclicity, Factor Counting, Rational LCM/HCF & Cube Factorization",
            syl=True,
        )
    )

    m2_html = (
        ncard(
            "2.1 Telescoping Series, BODMAS & Recurring Decimals",
            "MIMP",
            "<div class='fml-box'>BODMAS Order: Bracket [(), {}, []] &rarr; Of (Multiplication) &rarr; Division (&divide;) &rarr; Multiplication (*) &rarr; Addition (+) &rarr; Subtraction (-). "
            "For fractions a/b vs c/d, cross-multiply ad vs bc or convert to decimals (TRE 1.0 Q5: 2/5=0.40, 9/16=0.5625, 3/4=0.75 &rarr; 3/4 largest).</div>"
            "<div class='grid2'>"
            "<div class='box box-blue'><h3>Telescoping Product Pattern</h3>"
            "<p style='margin:2px 0'><b>TRE 1.0 Q2:</b> <span class='expr'>(1+1/2)(1+1/3)...(1+1/120)</span><br>"
            "Rewrite as <span class='expr'>(3/2)*(4/3)*(5/4)*...*(121/120)</span>. Diagonals cancel cleanly leaving <span class='expr'>121/2 = 60.5</span>!</p></div>"
            "<div class='box box-amber'><h3>Recurring Decimal to Fraction</h3>"
            "<ul class='pts'>"
            "<li>Pure: <span class='expr'>0.abab... = ab / 99</span> (nine per repeating digit).</li>"
            "<li>Mixed: <span class='expr'>0.x(yy...) = (xy - x) / 90</span> (9 per bar digit, 0 per non-bar).</li>"
            "<li>Ex: <span class='expr'>0.27(bar 7) = (27-2)/90 = 25/90 = 5/18</span>.</li>"
            "</ul></div></div>",
            sub="Simplification, Cancellation Series & Bar-Decimal Conversions",
            syl=True,
        )
        + ncard(
            "2.2 Laws of Exponents, Surds & Cube/Square Roots",
            "MIMP",
            _tbl(
                ["Law / Surd Identity", "Formula", "TRE Solved Example", "Priority"],
                [
                    ["<b>Product &amp; Quotient</b>", "<span class='expr'>a^m * a^n = a^(m+n); a^m / a^n = a^(m-n)</span>", "TRE 3.0 Q37: (-3)^(m+1)*(-3)^5 = (-3)^7 &rarr; m = 1", pcluster()],
                    ["<b>Power of Power</b>", "<span class='expr'>(a^m)^n = a^(m*n); a^0 = 1 (a != 0)</span>", "TRE 2.0 Q38: 7^(12x+6) = 7^2(3x+12) &rarr; x = 3", pcluster()],
                    ["<b>Negative Exponent</b>", "<span class='expr'>a^(-n) = 1 / a^n; (a/b)^(-n) = (b/a)^n</span>", "(2/3)^(-2) = 9/4 = 2.25", pcluster()],
                    ["<b>Infinite Nested Surd</b>", "<span class='expr'>sqrt(n + sqrt(n + ...))</span> for n = k(k+1)", "Answer = k+1 for '+', k for '-'. Ex: n=12=3*4 &rarr; 4", pcluster()],
                ],
                ["22%", "30%", "32%", "16%"],
            ),
            sub="Class VIII Exponents & Competitive Simplification Identities",
            syl=True,
        )
    )

    m3_html = (
        ncard(
            "3.1 Percentage Conversions & Successive Change",
            "MIMP",
            "<div class='def-box'><b>Real-Life Analogy:</b> Percentage simply means 'out of 100'. Memorizing fraction equivalents turns 30-second multiplication into 2-second mental division (e.g., 16.67% = 1/6, 12.5% = 1/8, 9.09% = 1/11).</div>"
            + _tbl(
                ["Fraction", "Percent", "Fraction", "Percent", "Core Formula", "Priority"],
                [
                    ["1/2, 1/4, 1/8", "50%, 25%, 12.5%", "1/3, 1/6, 1/12", "33.33%, 16.67%, 8.33%", "<b>% Change</b> = (Diff / Initial)*100", pcluster()],
                    ["1/5, 1/10, 1/20", "20%, 10%, 5%", "1/9, 1/11", "11 1/9%, 9 1/11%", "<b>Successive</b>: x + y + (xy/100)", pcluster()],
                    ["1/7, 2/7, 3/7", "14 2/7%, 28 4/7%, 42 6/7%", "3/8, 5/8, 7/8", "37.5%, 62.5%, 87.5%", "<b>Price +x%</b> &rarr; Cut Consump: 100x/(100+x)%", pcluster()],
                ],
                ["14%", "16%", "14%", "16%", "24%", "16%"],
            )
            + "<div class='ex-box'><b>Successive Markup &amp; Discount (TRE 3.0 Q32):</b> Price marked +10%, then 10% discount allowed. "
            "Net change = <span class='expr'>+10 + (-10) + (10)(-10)/100 = -1%</span> &rarr; Always <b>1% Loss</b> (note: +x% followed by -x% ALWAYS gives <span class='expr'>x^2/100 % loss</span>).</div>",
            sub="Fraction-Percent Matrix & Net Successive Formula",
            syl=True,
        )
        + ncard(
            "3.2 Profit, Loss on SP vs CP & Marked Price",
            "MIMP",
            "<div class='svg-box'>" + svg_math_profit_si_ci() + "</div>"
            + "<div class='grid2'>"
            "<div class='box box-navy'><h3>Standard vs Trap Formulas</h3>"
            "<ul class='pts'>"
            "<li><b>True Gain/Loss%:</b> Always on CP: <span class='expr'>(Profit or Loss / CP) * 100</span>.</li>"
            "<li><b>SP-Basis Trap (TRE 1.0 Q4):</b> '10% loss on SP' &rarr; let SP=100, Loss=10 &rarr; CP=100+10=110 &rarr; True Loss% = <span class='expr'>10/110 * 100 = 9 1/11%</span>!</li>"
            "<li><b>Dishonest Dealer:</b> Gain% = <span class='expr'>[(True Wt - False Wt)/False Wt] * 100</span>.</li>"
            "</ul></div>"
            "<div class='box box-teal'><h3>MP-CP Golden Ratio</h3>"
            "<ul class='pts'>"
            "<li><span class='expr'>CP / MP = (100 - Discount%) / (100 + Profit%)</span></li>"
            "<li><b>Two Items Same SP, +x% and -x%:</b> Overall always loss = <span class='expr'>x^2 / 100 %</span>.</li>"
            "<li><b>Equivalent Single Discount</b> of d1%, d2%: <span class='expr'>d1 + d2 - (d1*d2)/100</span>.</li>"
            "</ul></div></div>",
            sub="CP-SP-MP Bridge, Dishonest Weight & Loss-on-SP Conversions",
            syl=True,
        )
    )

    m4_html = (
        ncard(
            "4.1 Ratio-Proportion, Direct/Inverse Variation & Ages",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-blue'><h3>Proportions &amp; Variation (TRE 3.0 Q38)</h3>"
            "<ul class='pts'>"
            "<li><b>4th Proportional (a, b, c):</b> <span class='expr'>x = (b*c)/a</span>; <b>Mean Proportional (a, b):</b> <span class='expr'>sqrt(ab)</span>.</li>"
            "<li><b>Direct Proportion:</b> <span class='expr'>x / y = k</span> (constant).</li>"
            "<li><b>Inverse Proportion:</b> <span class='expr'>x * y = k</span> (e.g., more workers &rarr; fewer days).</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>TRE Order-Sensitivity Trap (TRE 3.0 Q34)</h3>"
            "<p style='margin:2px 0'><b>Question:</b> Difference = 66, ratio = 2:5. Numbers = 2k, 5k &rarr; 3k = 66 &rarr; k = 22 &rarr; <b>44 and 110</b>.<br>"
            "<b>Official Trap:</b> Option (C) wrote '110 and 44' (which is 5:2, reversed order!). Official BPSC Key marked <b>(E) None of the above</b>! Always check ratio order carefully.</p></div></div>",
            sub="Merging Ratios, Mean/Third/Fourth Proportionals & Variation",
            syl=True,
        )
        + ncard(
            "4.2 Consecutive Averages, Partnership & Alligation",
            "MIMP",
            _tbl(
                ["Topic", "Key Formula / Rule", "Solved TRE / Exam Example", "Priority"],
                [
                    ["<b>Arithmetic Mean</b>", "<span class='expr'>Avg = Sum of observations / Count</span>", "Avg of 7 consecutive nos = 20 &rarr; middle 4th=20 &rarr; Largest = <b>23</b> (TRE 2.0 Q33)", pcluster()],
                    ["<b>Odd Consecutive</b>", "For N consecutive/AP terms, Avg = exact middle term", "Avg of first n odd nos = n; even nos = n+1", pcluster()],
                    ["<b>Partnership</b>", "<span class='expr'>Profit Ratio = (Capital_1 * T_1) : (Capital_2 * T_2)</span>", "A puts 4000 for 12m, B puts 6000 for 8m &rarr; 48000:48000 = 1:1", pcluster()],
                    ["<b>Alligation Rule</b>", "<span class='expr'>Qty Cheap / Qty Dear = (Dear - Mean) / (Mean - Cheap)</span>", "Mix Rs 20/kg &amp; Rs 30/kg to get Rs 26/kg &rarr; Ratio = 4:6 = 2:3", pcluster()],
                ],
                ["18%", "32%", "34%", "16%"],
            ),
            sub="Middle-Term Average Shortcut, Weighted Mean & Mixture Rule",
            syl=True,
        )
    )

    m5_html = (
        ncard(
            "5.1 LCM Work Method, Leaving/Joining & Pipes",
            "MIMP",
            "<div class='def-box'><b>Golden LCM Trick (Zero Fractions!):</b> Instead of 1/A + 1/B, assume <b>Total Work = LCM(days)</b>. "
            "Then 1-day efficiency = Total Work / Days. Example (TRE 1.0 Q7): A+B = 15d, A = 20d &rarr; LCM = <b>60 units</b>. "
            "Eff(A+B) = 4 u/day, Eff(A) = 3 u/day &rarr; Eff(B) = 4 - 3 = 1 u/day &rarr; B takes <b>60/1 = 60 days</b>!</div>"
            "<div class='grid2'>"
            "<div class='box box-teal'><h3>Leaving Mid-Work (TRE 2.0 Q35)</h3>"
            "<p style='margin:2px 0'>Mohan = 25d, Sohan = 20d &rarr; Work = LCM(25,20) = 100 units. Eff(M)=4, Eff(S)=5. "
            "Together 5 days = 5*(4+5) = 45 units. Left = 55 units. Sohan finishes in <b>55/5 = 11 days</b>.</p></div>"
            "<div class='box box-navy'><h3>MDH Chain &amp; Cistern Pipes</h3>"
            "<ul class='pts'>"
            "<li><b>MDH Rule:</b> <span class='expr'>(M1 * D1 * H1) / W1 = (M2 * D2 * H2) / W2</span>.</li>"
            "<li><b>Pipes:</b> Outlet pipe has <b>negative efficiency</b> (e.g., +4 - 1 = +3 net fill/hr).</li>"
            "</ul></div></div>",
            sub="Efficiency Method, MDH Chain & Inlet-Outlet Cisterns",
            syl=True,
        )
        + ncard(
            "5.2 Average Speed, Relative Speed, Trains & Boats",
            "MIMP",
            _tbl(
                ["Concept", "Core Formula &amp; Unit Rule", "Solved Numerical", "Priority"],
                [
                    ["<b>km/h &harr; m/s</b>", "<span class='expr'>* 5/18</span> for m/s; <span class='expr'>* 18/5</span> for km/h", "72 km/h = 72 * 5/18 = 20 m/s", pcluster()],
                    ["<b>Average Speed</b>", "<span class='expr'>Total Distance / Total Time</span> (Never avg speeds!)", "<b>TRE 1.0 Q3:</b> 120km@90 (4/3h) + 80km@40 (2h) = <b>3h 20m</b>", pcluster()],
                    ["<b>Equal-Dist Avg</b>", "<span class='expr'>2*u*v / (u + v)</span> (Harmonic mean)", "Go @60, return @40 &rarr; 2*60*40/100 = 48 km/h", pcluster()],
                    ["<b>Trains / Boats</b>", "Opp: u+v, Same: |u-v|. Downstream: b+s, Up: b-s", "200m train @72km/h crosses pole in 200/20 = 10 s", pcluster()],
                ],
                ["18%", "33%", "33%", "16%"],
            ),
            sub="Harmonic Mean Trap, Crossing Poles/Platforms & Stream Speed",
            syl=True,
        )
    )

    m6_html = (
        ncard(
            "6.1 Simple Interest, Doubling Tricks & SI-CI Difference",
            "IMP",
            "<div class='fml-box'>Simple Interest: <span class='expr'>SI = (P * R * T) / 100</span>, Amount <span class='expr'>A = P + SI = P(1 + RT/100)</span>. "
            "Doubling/N-times Trick: If money becomes N times in T yrs at SI, <span class='expr'>R = 100*(N - 1) / T</span>.</div>"
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>2-Year &amp; 3-Year CI-SI Difference</h3>"
            "<ul class='pts'>"
            "<li><b>2 Years:</b> <span class='expr'>CI - SI = P * (R/100)^2 = (SI_1yr * R)/200</span>.</li>"
            "<li><b>3 Years:</b> <span class='expr'>CI - SI = P*(R/100)^2 * (3 + R/100)</span>.</li>"
            "<li>Ex: P = 10,000, R = 10% for 2 yrs &rarr; Diff = 10000*(0.01) = <b>Rs 100</b>.</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Effective Rate &amp; Doubling</h3>"
            "<ul class='pts'>"
            "<li><b>2-Yr Effective CI%:</b> <span class='expr'>2R + R^2/100</span> (e.g., 10% &rarr; 21%; 5% &rarr; 10.25%).</li>"
            "<li><b>CI Doubling:</b> If P doubles in 4 yrs, it becomes 2^3 = 8 times in 4*3 = 12 yrs!</li>"
            "</ul></div></div>",
            sub="Interest Foundations, Ratio Growth & Quick Effective Rates",
            syl=True,
        )
        + ncard(
            "6.2 Compound Interest: Annual, Half-Yearly & Quarterly",
            "IMP",
            _tbl(
                ["Compounding Type", "Rate Used", "Time Periods (n)", "Amount Formula", "Priority"],
                [
                    ["<b>Annual</b>", "R%", "T years", "<span class='expr'>P(1 + R/100)^T</span>", pcluster()],
                    ["<b>Half-Yearly</b>", "R / 2 %", "2T half-years", "<span class='expr'>P(1 + R/200)^(2T)</span>", pcluster()],
                    ["<b>Quarterly</b>", "R / 4 %", "4T quarters", "<span class='expr'>P(1 + R/400)^(4T)</span>", pcluster()],
                ],
                ["19%", "15%", "17%", "33%", "16%"],
            ),
            sub="Compounding Frequency Adjustments",
            syl=True,
        )
    )

    m7_html = (
        ncard(
            "7.1 Algebraic Identities, Linear Eqs & Discriminant",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-blue'><h3>Must-Know Identities (TRE 3.0 Q31)</h3>"
            "<ul class='pts'>"
            "<li><span class='expr'>(a+b)^2 = a^2 + b^2 + 2ab</span>; <span class='expr'>(x + 1/x)^2 = x^2 + 1/x^2 + 2</span> (TRE 3.0 E-trap omitted '+2'!).</li>"
            "<li><span class='expr'>a^2 - b^2 = (a+b)(a-b)</span> (Used in TRE 2.0 Q36!).</li>"
            "<li>If <span class='expr'>x + 1/x = k</span> &rarr; <span class='expr'>x^2 + 1/x^2 = k^2 - 2</span>; <span class='expr'>x^3 + 1/x^3 = k^3 - 3k</span>.</li>"
            "</ul></div>"
            "<div class='box box-teal'><h3>Quadratic Nature of Roots (TRE 2.0 Q34)</h3>"
            "<ul class='pts'>"
            "<li>For <span class='expr'>ax^2 + bx + c = 0</span>, Discriminant <span class='expr'>D = b^2 - 4ac</span>.</li>"
            "<li><b>D &gt; 0:</b> Two distinct real roots | <b>D = 0:</b> Real &amp; equal roots | <b>D &lt; 0:</b> No real roots.</li>"
            "<li>Sum of roots <span class='expr'>alpha + beta = -b/a</span>; Product <span class='expr'>alpha*beta = c/a</span>.</li>"
            "</ul></div></div>"
            "<div class='ex-box'><b>Consistency of Linear Pair a1x+b1y+c1=0, a2x+b2y+c2=0:</b> "
            "(1) Intersecting / Unique solution: <span class='expr'>a1/a2 != b1/b2</span>; "
            "(2) Parallel / No solution: <span class='expr'>a1/a2 = b1/b2 != c1/c2</span>; "
            "(3) Coincident / Infinite: <span class='expr'>a1/a2 = b1/b2 = c1/c2</span>.</div>",
            sub="Algebraic Expansions, Linear Consistency & Quadratic Discriminant",
            syl=True,
        )
        + ncard(
            "7.2 Mean-Median-Mode & Calendar Probability",
            "MIMP",
            _tbl(
                ["Measure / Topic", "Empirical Formula / Rule", "TRE / Exam Application", "Priority"],
                [
                    ["<b>Empirical Mode</b>", "<span class='expr'>Mode = 3 * Median - 2 * Mean</span>", "Given Mean=20, Median=22 &rarr; Mode = 66 - 40 = 26", pcluster()],
                    ["<b>Probability P(E)</b>", "<span class='expr'>0 &lt;= P(E) &lt;= 1</span>; <span class='expr'>P(E) + P(not E) = 1</span>", "Non-leap yr = 52 wks + 1 day &rarr; P(53 Sundays) = <b>1/7</b> (TRE 2.0 Q37)", pcluster()],
                    ["<b>Leap Year Sundays</b>", "366 days = 52 wks + 2 days (7 pairs)", "P(53 Sundays in leap year) = <b>2/7</b>", pcluster()],
                    ["<b>AP Nth Term &amp; Sum</b>", "<span class='expr'>Tn = a+(n-1)d</span>; <span class='expr'>Sn = n/2 [2a+(n-1)d]</span>", "Sum of first n natural nos = <span class='expr'>n(n+1)/2</span>", pcluster()],
                ],
                ["19%", "31%", "34%", "16%"],
            ),
            sub="NCERT Class IX-X Statistics, Probability & Progressions",
            syl=True,
        )
    )

    m8_html = (
        ncard(
            "8.1 Triangles, Circles, Parallelograms & Angles",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>Polygons &amp; Parallelograms (TRE 3.0 Q35)</h3>"
            "<ul class='pts'>"
            "<li><b>Parallelogram:</b> Opposite angles equal; adjacent angles supplementary (<span class='expr'>A + B = 180 deg</span>). If A:B = 1:2 &rarr; A = 60 deg, B = 120 deg!</li>"
            "<li><b>N-sided Polygon:</b> Sum of interior angles = <span class='expr'>(n - 2)*180 deg</span>; exterior sum = <b>360 deg</b>.</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Circle &amp; Triangle Theorems</h3>"
            "<ul class='pts'>"
            "<li><b>Thales / Semicircle:</b> Angle inscribed in a semicircle = <b>90 deg</b>; centre angle = 2 * circumference angle.</li>"
            "<li><b>Cyclic Quadrilateral:</b> Sum of opposite angles = <b>180 deg</b>.</li>"
            "<li><b>Pythagorean Triples:</b> (3,4,5), (5,12,13), (8,15,17), (7,24,25).</li>"
            "</ul></div></div>",
            sub="Lines, Triangles, Cyclic Quadrilaterals & Polygon Angle Rules",
            syl=True,
        )
        + ncard(
            "8.2 2D/3D Mensuration, Carpeting Walls & Cylinders",
            "MIMP",
            "<div class='svg-box'>" + svg_math_mensuration() + "</div>"
            + _tbl(
                ["Shape", "Area / CSA / LSA", "Perimeter / TSA", "Volume / Key Trap", "Priority"],
                [
                    ["<b>Rectangle &amp; 4 Walls</b>", "l*b; Walls = <span class='expr'>2(l+b)*h = Perim*h</span>", "Perim = 2(l + b)", "TRE 2.0 Q31: 250*h = 1500 &rarr; h = 6m", pcluster()],
                    ["<b>Circle &amp; Sector</b>", "<span class='expr'>pi*r^2</span>; Sector = <span class='expr'>(theta/360)*pi*r^2</span>", "<span class='expr'>2*pi*r</span>", "TRE 1.0 Q6: Carpet len*width = Room area", pcluster()],
                    ["<b>Cylinder</b>", "CSA = <span class='expr'>2*pi*r*h</span>", "TSA = <span class='expr'>2*pi*r(r + h)</span>", "V = <span class='expr'>pi*r^2*h</span> (TRE 3.0 Q36: h=15cm)", pcluster()],
                    ["<b>Cone &amp; Sphere</b>", "Cone CSA = <span class='expr'>pi*r*l</span>; Sph = <span class='expr'>4*pi*r^2</span>", "Cone TSA = <span class='expr'>pi*r(r+l)</span>", "Cone V = <span class='expr'>(1/3)pi*r^2*h</span>; Sph = <span class='expr'>(4/3)pi*r^3</span>", pcluster()],
                ],
                ["17%", "23%", "20%", "24%", "16%"],
            ),
            sub="Pure-Cambria 3D Surface Area, Volume & Carpeting Formulas",
            syl=True,
        )
    )

    m9_html = (
        ncard(
            "9.1 Solved TRE 1.0-3.0 Math PYQs (Verified Key Selection)",
            "MIMP",
            mcq_block_notes([
                ("MIMP", "TRE1", "Number System", "How many three-digit numbers are divisible by 5?", ["180", "200", "120", "More than one of the above", "None of the above"], 0, "100 to 995 step 5: (995-100)/5 + 1 = 180."),
                ("MIMP", "TRE1", "Simplification", "The value of (1 + 1/2)(1 + 1/3)...(1 + 1/120) is:", ["60.5", "30.0", "40.5", "More than one of the above", "None of the above"], 0, "Telescoping product (3/2)(4/3)...(121/120) = 121/2 = 60.5."),
                ("MIMP", "TRE1", "Time & Distance", "Car travels 120 km at 90 km/hr and remaining 80 km of 200 km at 40 km/hr. Total time?", ["3 hr 20 min", "3 hr 30 min", "4 hr 45 min", "More than one of the above", "None of the above"], 0, "120/90 = 4/3 h (1h 20m) + 80/40 (2h) = 3 hr 20 min."),
                ("MIMP", "TRE1", "Profit & Loss", "10% loss on selling price is what percent loss on cost price?", ["9 1/11 %", "9 2/11 %", "10%", "More than one of the above", "None of the above"], 0, "Let SP=100, Loss=10 &rarr; CP=110. Loss% = 10/110 * 100 = 9 1/11%."),
                ("MIMP", "TRE1", "Mensuration", "Cost of carpeting 18 m room with 75 cm carpet at Rs 4.50/m is Rs 810. Breadth of room?", ["7 m", "7.5 m", "8 m", "More than one of the above", "None of the above"], 1, "Len = 810/4.5 = 180m; Area = 180*0.75 = 135 m^2; b = 135/18 = 7.5 m."),
                ("MIMP", "TRE1", "Time & Work", "A and B together finish work in 15 days; A alone takes 20 days. B alone takes?", ["35 days", "25 days", "60 days", "More than one of the above", "None of the above"], 2, "LCM(15,20)=60: Eff(A+B)=4, Eff(A)=3 &rarr; Eff(B)=1 &rarr; 60 days."),
                ("MIMP", "TRE1", "Linear Equations", "Sum of numerator &amp; denominator is 11. Adding 1 to num and subtracting 2 from den gives 2/3. Fraction?", ["5/6", "6/5", "3/8", "More than one of the above", "None of the above"], 2, "n=3, d=8 satisfies 3+8=11 and (3+1)/(8-2) = 4/6 = 2/3."),
                ("MIMP", "TRE2", "Mensuration", "Floor perimeter = 250 m; painting 4 walls @ Rs 10/m^2 costs Rs 15,000. Hall height?", ["7 meters", "16 meters", "6 meters", "More than one of the above", "None of the above"], 2, "Wall area = 15000/10 = 1500 m^2 = 250 * h &rarr; h = 6 meters."),
                ("MIMP", "TRE2", "Number System", "Which statement is NOT true?", ["Every natural number is a whole number", "Every integer is a whole number", "Every natural number is an integer", "More than one of the above", "None of the above"], 1, "Negative integers (-3) are integers but NOT whole numbers."),
                ("MIMP", "TRE2", "Quadratic Eqs", "Equation ax^2 + bx + c = 0 has two distinct real roots if:", ["b^2 - 4ac &lt; 0", "b^2 - 4ac &gt; 0", "b^2 - 4ac = 0", "More than one of the above", "None of the above"], 1, "Discriminant D = b^2 - 4ac &gt; 0 gives two distinct real roots."),
                ("MIMP", "TRE2", "Probability", "Probability that a randomly selected non-leap year has 53 Sundays?", ["1/7", "2/53", "1/53", "More than one of the above", "None of the above"], 0, "365 days = 52 weeks + 1 extra day (can be Sun..Sat) &rarr; 1/7."),
                ("MIMP", "TRE3", "Algebra", "Which of the following is the value of (x + 1/x)^2?", ["x^2 + 1/x^2", "x^2 - 1/x^2", "x^2 + 1/x^2 + 1", "More than one of the above", "None of the above"], 4, "Expansion equals x^2 + 1/x^2 + 2; missing '+2' in options A-C &rarr; (E)."),
                ("MIMP", "TRE3", "Percentage", "Article marked 10% above CP; 10% discount allowed. Net result?", ["1% gain", "1% loss", "No gain no loss", "More than one of the above", "None of the above"], 1, "Successive +10% and -10%: 1.10 * 0.90 = 0.99 &rarr; 1% loss."),
                ("MIMP", "TRE3", "Mensuration", "Cylinder with radius 7 cm and TSA = 968 cm^2 has height:", ["15 cm", "17 cm", "19 cm", "More than one of the above", "None of the above"], 0, "2*(22/7)*7*(7+h) = 44(7+h) = 968 &rarr; 7+h = 22 &rarr; h = 15 cm."),
            ], start_q=1),
            sub="14 High-Frequency Verified BPSC TRE 1.0, 2.0 & 3.0 Questions (Complete 24 in General_Studies_PYQ.pdf)",
            syl=True,
        )
        + ncard(
            "9.2 BPSC Pattern Practice & 5-Option Trap MCQs",
            "IMP",
            mcq_block_notes([
                ("MIMP", "PRAC", "SI-CI", "Difference between CI and SI on Rs 8,000 for 2 years at 5% p.a. is:", ["Rs 20", "Rs 40", "Rs 25", "More than one of the above", "None of the above"], 0, "Diff = P*(R/100)^2 = 8000 * (5/100)^2 = 8000/400 = Rs 20."),
                ("IMP", "PRAC", "LCM-HCF", "If HCF(24, 36) = 12, then LCM(24, 36) equals:", ["48", "72", "96", "More than one of the above", "None of the above"], 1, "LCM = (24*36)/12 = 72."),
                ("MIMP", "PRAC", "Ratio", "If A:B = 2:3 and B:C = 4:5, find A:B:C:", ["8:12:15", "6:12:15", "4:6:5", "More than one of the above", "None of the above"], 0, "Equalize B to 12: A:B = 8:12 and B:C = 12:15 &rarr; 8:12:15."),
                ("IMP", "PRAC", "Statistics", "If Mean = 30 and Median = 32, find empirical Mode:", ["36", "34", "38", "More than one of the above", "None of the above"], 0, "Mode = 3(Median) - 2(Mean) = 96 - 60 = 36."),
                ("IMP", "PRAC", "Algebra", "If x + 1/x = 5, then x^2 + 1/x^2 equals:", ["25", "23", "27", "More than one of the above", "None of the above"], 1, "x^2 + 1/x^2 = k^2 - 2 = 25 - 2 = 23."),
                ("IMP", "PRAC", "Geometry", "Each interior angle of a regular hexagon measures:", ["108 deg", "120 deg", "135 deg", "More than one of the above", "None of the above"], 1, "Sum = (6-2)*180 = 720 deg; each = 720/6 = 120 deg."),
            ], start_q=15),
            sub="Original 5-Option BPSC Mock Practice Questions [PRACTICE]",
            syl=False,
        )
    )

    return {
        "folder": "1.Elementary_Mathematics",
        "out_name": "Math_Notes.pdf",
        "subject_tag": "ELEMENTARY MATHEMATICS",
        "priority_label": "PART II #1 • 8/40 CORE Qs (20%)",
        "title": "Elementary Mathematics — Complete Study Material",
        "subtitle": "Number System, Simplification, Percentage, Profit/Loss, Work, SI-CI, Algebra, Geometry, Mensuration & TRE PYQs",
        "summary_title": "Consolidated BPSC TRE 4.0 Part-II Mathematics Resource",
        "summary_body": (
            "Covers SCERT/NCERT Class VI-X & Graduation Quantitative Aptitude strictly aligned with TRE 1.0-3.0 trends "
            "(24 verified Math PYQs analyzed). Includes Pure-Cambria SVGs, fraction-to-percent tables, LCM work method, "
            "BPSC 5-option (D)/(E) trap alerts, solved numericals, and original practice sets."
        ),
        "footer_subject": "Elementary Mathematics (Part II)",
        "modules": [
            {"ch": 1, "title": "01. Number System, Divisibility & LCM-HCF", "banner_sub": "Real Number Hierarchy, Divisibility Tests, Unit Digit Cyclicity & Factors", "prio": "MIMP", "col": "left",
             "topics": [("1.1 Real Numbers, Divisibility Rules & Remainders", ["N/W/Z/Q Hierarchy", "2..11 Rules", "AP Counting"]),
                        ("1.2 Unit Digits, Factors & LCM-HCF Applications", ["Power Cyclicity", "LCM*HCF=ab", "Cube/Square"])], "html": m1_html},
            {"ch": 2, "title": "02. Simplification, Surds & Indices", "banner_sub": "BODMAS, Telescoping Series, Recurring Decimals & Exponent Laws", "prio": "MIMP", "col": "left",
             "topics": [("2.1 Telescoping Series, BODMAS & Recurring Decimals", ["Product Cancel", "Bar Decimals"]),
                        ("2.2 Laws of Exponents, Surds & Cube/Square Roots", ["Same-Base Eq", "Nested Surds"])], "html": m2_html},
            {"ch": 3, "title": "03. Percentage, Profit, Loss & Discount", "banner_sub": "Fraction Conversions, Successive Change, SP-vs-CP Loss & MP Ratio", "prio": "MIMP", "col": "left",
             "topics": [("3.1 Percentage Conversions & Successive Change", ["Fraction Table", "x^2/100 Loss"]),
                        ("3.2 Profit, Loss on SP vs CP & Marked Price", ["SP-Loss Trap", "CP/MP Ratio"])], "html": m3_html},
            {"ch": 4, "title": "04. Ratio, Averages, Partnership & Alligation", "banner_sub": "Variation Laws, Ratio Order Trap, Middle-Term Avg & Mixture Rule", "prio": "MIMP", "col": "left",
             "topics": [("4.1 Ratio-Proportion, Direct/Inverse Variation & Ages", ["Direct/Inverse", "Order Trap"]),
                        ("4.2 Consecutive Averages, Partnership & Alligation", ["Middle Avg", "Weighted Mean"])], "html": m4_html},
            {"ch": 5, "title": "05. Time & Work, Pipes & Time-Speed-Distance", "banner_sub": "LCM Efficiency Method, MDH Chain, Harmonic Mean & Trains/Boats", "prio": "MIMP", "col": "left",
             "topics": [("5.1 LCM Work Method, Leaving/Joining & Pipes", ["Zero-Fraction LCM", "MDH Rule"]),
                        ("5.2 Average Speed, Relative Speed, Trains & Boats", ["5/18 Conversion", "Harmonic Avg"])], "html": m5_html},
            {"ch": 6, "title": "06. Simple & Compound Interest", "banner_sub": "SI Doubling Shortcut, 2-Yr/3-Yr CI-SI Difference & Half-Yearly Rates", "prio": "IMP", "col": "right",
             "topics": [("6.1 Simple Interest, Doubling Tricks & SI-CI Difference", ["P(R/100)^2", "2R+R^2/100"]),
                        ("6.2 Compound Interest: Annual, Half-Yearly & Quarterly", ["2T Half-Yrs", "4T Quarters"])], "html": m6_html},
            {"ch": 7, "title": "07. Algebra, Quadratics, Stats & Probability", "banner_sub": "(x+1/x)^2 Identities, Discriminant Roots, Empirical Mode & Sundays", "prio": "MIMP", "col": "right",
             "topics": [("7.1 Algebraic Identities, Linear Eqs & Discriminant", ["b^2-4ac Rules", "Consistency"]),
                        ("7.2 Mean-Median-Mode & Calendar Probability", ["3Med - 2Mean", "Leap/Non-Leap"])], "html": m7_html},
            {"ch": 8, "title": "08. Geometry & Mensuration (2D/3D SVG)", "banner_sub": "Parallelogram Angles, Cyclic Quads, 4-Wall Carpeting & Cylinder TSA", "prio": "MIMP", "col": "right",
             "topics": [("8.1 Triangles, Circles, Parallelograms & Angles", ["Supp. Angles", "Polygon Sum"]),
                        ("8.2 2D/3D Mensuration, Carpeting Walls & Cylinders", ["Perim*Height", "2pi*r(r+h)"])], "html": m8_html},
            {"ch": 9, "title": "09. Verified TRE 1.0-3.0 PYQs & Mock Bank", "banner_sub": "Solved Official TRE Questions (2023-24) & Original 5-Option Practice", "prio": "MIMP", "col": "right",
             "topics": [("9.1 Solved TRE 1.0-3.0 Math PYQs (Verified Key", ["TRE 1.0-3.0 Keys", "(D)/(E) Alerts"]),
                        ("9.2 BPSC Pattern Practice & 5-Option Trap MCQs", ["Mock Set", "Quick Check"])], "html": m9_html},
        ],
    }


def build_math_cheat_spec() -> dict:
    return {
        "out_pdf": os.path.join(PART2_ROOT, "1.Elementary_Mathematics", "Math_Cheat.pdf"),
        "subject": "Elementary Mathematics (Part II #1)",
        "priority_label": "MIMP • 8/40 Qs (20%) • 5-8P REVISION",
        "title": "Elementary Mathematics — Complete Quick-Revision Cheat Book",
        "subtitle": "Number System, Simplification, Arithmetic, SI/CI, Algebra, Geometry, Mensuration, Stats & Verified TRE 1.0-3.0 Traps",
        "sections": [
            ("1. Number System & Classification [MIMP]", "1. Numbers", "MIMP",
             card("Real Number Hierarchy, Primes &amp; Divisibility Tests (2 to 11)", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Number Tree &amp; TRE 2.0 Q32 Trap</h3><ul class='pts'>"
                  "<li><b>Hierarchy:</b> Natural <span class='expr'>N = {1,2,3...}</span> &subset; Whole <span class='expr'>W = {0,1,2...}</span> &subset; Integers <span class='expr'>Z</span> &subset; Rational <span class='expr'>Q = p/q</span>.</li>"
                  "<li><b>Exam Check (TRE 2.0):</b> Every N is W and Z, but <b>NOT every integer is a whole number</b> (-5 &isin; Z, -5 &notin; W).</li>"
                  "<li><b>Prime Rules:</b> <b>2</b> is smallest &amp; only even prime; 1 is neither prime nor composite. Primes under 50 = 15; under 100 = 25.</li>"
                  "<li><b>AP Multiples Count (TRE 1.0 Q1):</b> 3-digit numbers div by 5 (100..995): <span class='expr'>n = (995-100)/5 + 1 = 180</span>.</li></ul></div>"
                  "<div class='box box-teal'><h3>Fast Divisibility Tests</h3><ul class='pts'>"
                  "<li><b>2 / 4 / 8:</b> Last 1, 2, or 3 digits divisible by 2, 4, or 8 respectively.</li>"
                  "<li><b>3 &amp; 9:</b> Sum of all digits divisible by 3 or 9 (8172 &rarr; 18 &rarr; Yes).</li>"
                  "<li><b>6 &amp; 12:</b> Divisible by co-prime pairs (2 &amp; 3) for 6; (3 &amp; 4) for 12.</li>"
                  "<li><b>11 Rule:</b> <span class='expr'>|(Sum odd places) - (Sum even places)| = 0 or 11k</span>.</li>"
                  "<li><b>7 / 13 Test:</b> Alternating blocks of 3 digits from right; difference divisible by 7 or 13.</li></ul></div></div>"
                  "<div class='fml-box'>Unit Digit Cyclicity: <b>0,1,5,6</b> stay same | <b>4,9</b> repeat every 2 powers | <b>2,3,7,8</b> repeat every 4 (divide exp by 4; r=0 uses power 4).</div>")),
            ("2. LCM, HCF & Factors [MIMP]", "2. LCM & HCF", "MIMP",
             card("Factor Counting, Rational LCM/HCF &amp; Perfect Cubes", "MIMP",
                  _tbl(
                      ["Concept", "Quick Formula / Rule", "Worked TRE / Exam Example", "Priority"],
                      [
                          ["<b>Two-Number Product</b>", "<span class='expr'>LCM(a,b) * HCF(a,b) = a * b</span>", "HCF=12, a=24, b=36 &rarr; LCM = 864/12 = <b>72</b>", pcluster()],
                          ["<b>Fractions LCM / HCF</b>", "HCF = HCF(Num)/LCM(Den); LCM = LCM(Num)/HCF(Den)", "HCF(2/3, 4/9) = 2/9; LCM(2/3, 4/9) = 4/3", pcluster()],
                          ["<b>Total &amp; Even Factors</b>", "<span class='expr'>N = p^a * q^b</span> &rarr; Total = <span class='expr'>(a+1)(b+1)</span>", "360 = 2^3*3^2*5^1 &rarr; 4*3*2 = 24 factors", pcluster()],
                          ["<b>Make Perfect Cube</b>", "Group prime powers into multiples of 3", "<b>TRE 3.0 Q33:</b> 81 = 3^4 &rarr; divide by <b>3</b> to get 27 = 3^3", pcluster()],
                      ],
                      ["21%", "33%", "30%", "16%"],
                  ))),
            ("3. Simplification, BODMAS & Surds [MIMP]", "3. Surds", "MIMP",
             card("Telescoping Fractions, Bar Decimals &amp; Laws of Exponents", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>Series &amp; Bar Conversions</h3><ul class='pts'>"
                  "<li><b>Telescoping Series (TRE 1.0 Q2):</b> <span class='expr'>(1+1/2)(1+1/3)...(1+1/120)</span> = <span class='expr'>(3/2)(4/3)...(121/120) = 121/2 = 60.5</span>!</li>"
                  "<li><b>Fraction Ranking (TRE 1.0 Q5):</b> Convert to decimals: 2/5=0.40, 9/16=0.5625, 3/4=0.75.</li>"
                  "<li><b>Recurring Decimal:</b> Pure <span class='expr'>0.ab(bar) = ab/99</span>; Mixed <span class='expr'>0.x(y bar) = (xy-x)/90</span>.</li></ul></div>"
                  "<div class='box box-amber'><h3>Exponents &amp; Surds Rules</h3><ul class='pts'>"
                  "<li><b>Same Base (TRE 3.0 Q37):</b> <span class='expr'>(-3)^(m+1)*(-3)^5 = (-3)^7</span> &rarr; m+6=7 &rarr; <b>m=1</b>.</li>"
                  "<li><b>Power Match (TRE 2.0 Q38):</b> <span class='expr'>7^(12x+6) = 49^(3x+12)</span> &rarr; 12x+6 = 6x+24 &rarr; <b>x=3</b>.</li>"
                  "<li><b>Infinite Surd:</b> <span class='expr'>sqrt(k(k+1) + sqrt(...)) = k+1</span> (for '+' sign) and <span class='expr'>k</span> (for '-').</li></ul></div></div>")),
            ("4. Percentage & Successive Formulas [MIMP]", "4. Percentage", "MIMP",
             card("Fraction Equivalents &amp; Successive Percentage Laws", "MIMP",
                  _tbl(
                      ["Fraction Pair", "Percentage Value", "Fraction Pair", "Percentage Value", "Core Operational Formula", "Priority"],
                      [
                          ["1/2, 1/4, 1/8", "50%, 25%, 12.5%", "1/3, 1/6, 1/12", "33.33%, 16.67%, 8.33%", "<b>% Change</b> = (Diff / Initial)*100", pcluster()],
                          ["1/5, 1/10, 1/20", "20%, 10%, 5%", "1/9, 1/11", "11 1/9%, 9 1/11%", "<b>Successive:</b> <span class='expr'>x + y + (xy/100)</span>", pcluster()],
                          ["1/7, 2/7, 3/7", "14 2/7%, 28 4/7%, 42 6/7%", "3/8, 5/8, 7/8", "37.5%, 62.5%, 87.5%", "<b>Constant Exp.:</b> Cut% = <span class='expr'>100x/(100+x)</span>", pcluster()],
                      ],
                      ["14%", "16%", "14%", "16%", "24%", "16%"],
                  )
                  + "<div class='ex-box'><b>Solved Markup-Discount (TRE 3.0 Q32):</b> Price marked +10%, discount 10% allowed &rarr; Net = +10 - 10 - (100/100) = <b>1% Loss</b> (Remember: +x% then -x% ALWAYS gives <b>x^2/100 % Loss</b>!).</div>")),
            ("5. Profit, Loss, Discount & Visuals [MIMP]", "5. Profit/Loss", "MIMP",
             card("CP-SP-MP Bridge, SP-Loss Trap &amp; Dishonest Dealer", "MIMP",
                  "<div class='svg-box'>" + svg_math_profit_si_ci() + "</div>"
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Profit &amp; SP-Loss Trap (TRE 1.0 Q4)</h3><ul class='pts'>"
                  "<li><b>True Gain/Loss%:</b> Computed on CP unless stated otherwise.</li>"
                  "<li><b>Loss on SP Conversion:</b> '10% loss on SP' &rarr; Set SP=100, Loss=10, CP=110 &rarr; Loss on CP = <span class='expr'>10/110 * 100 = 9 1/11%</span>!</li>"
                  "<li><b>Dishonest Weight:</b> Gain% = <span class='expr'>[(True Wt - False Wt)/False Wt] * 100</span> (e.g., 800g for 1kg &rarr; 200/800 = 25% gain).</li></ul></div>"
                  "<div class='box box-teal'><h3>Discount &amp; Marked Price Bridge</h3><ul class='pts'>"
                  "<li><b>CP-to-MP Golden Ratio:</b> <span class='expr'>CP / MP = (100 - D%) / (100 + P%)</span>.</li>"
                  "<li><b>Successive Discounts d1%, d2%:</b> Single eq. = <span class='expr'>d1 + d2 - (d1*d2)/100</span>.</li>"
                  "<li><b>Two Articles Same SP:</b> One +x% profit, one -x% loss &rarr; Always net <b>x^2/100 % Loss</b>!</li></ul></div></div>")),
            ("6. Ratio, Variation & Averages [MIMP]", "6. Ratio & Avg", "MIMP",
             card("Proportions, TRE Order Trap, Consecutive Averages &amp; Alligation", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>Variation &amp; Ratio Trap (TRE 3.0 Q34, Q38)</h3><ul class='pts'>"
                  "<li><b>Direct vs Inverse:</b> Direct &rarr; <span class='expr'>x/y = k</span>; Inverse &rarr; <span class='expr'>x*y = k</span>.</li>"
                  "<li><b>Ratio Order Trap (Q34):</b> Diff=66, ratio 2:5 &rarr; Numbers = <b>44 &amp; 110</b>; Option (C) swapped to '110 &amp; 44' &rarr; Key marked <b>(E) None</b>!</li>"
                  "<li><b>Proportionals:</b> Mean of a,b = <span class='expr'>sqrt(ab)</span>; 3rd = <span class='expr'>b^2/a</span>; 4th = <span class='expr'>bc/a</span>.</li></ul></div>"
                  "<div class='box box-amber'><h3>Averages, Ages &amp; Alligation</h3><ul class='pts'>"
                  "<li><b>Consecutive Middle Trick (TRE 2.0 Q33):</b> Avg of 7 consecutive nos = 20 &rarr; 4th = 20 &rarr; 17..23 &rarr; Largest = <b>23</b>!</li>"
                  "<li><b>Alligation Rule:</b> Cheap/Dear qty = <span class='expr'>(Dear - Mean) / (Mean - Cheap)</span>.</li>"
                  "<li><b>Age Gap Rule:</b> Difference between two people's ages stays <b>constant forever</b>!</li></ul></div></div>")),
            ("7. Time & Work, Pipes & Partnership [MIMP]", "7. Work & Pipes", "MIMP",
             card("Zero-Fraction LCM Work Method &amp; MDH Formula", "MIMP",
                  _tbl(
                      ["Scenario", "Shortcut Formula", "Solved TRE Question", "Priority"],
                      [
                          ["<b>Joint / Alone Work</b>", "Assume Work = LCM(days); Days = Work / Eff", "<b>TRE 1.0 Q7:</b> A+B=15, A=20 &rarr; LCM=60, B=60/(4-3)=<b>60d</b>", pcluster()],
                          ["<b>Worker Leaves Mid-Way</b>", "Sub joint units from LCM; divide rest by survivor", "<b>TRE 2.0 Q35:</b> M=25, S=20; 5d joint=45/100 &rarr; S=<b>11d</b>", pcluster()],
                          ["<b>MDH Work Chain</b>", "<span class='expr'>(M1*D1*H1)/W1 = (M2*D2*H2)/W2</span>", "12 men * 8d = 16 men * D2 &rarr; D2 = 6 days", pcluster()],
                          ["<b>Pipes &amp; Cisterns</b>", "Inlet = (+Eff), Leak/Outlet = (-Eff)", "Fill 10h, Empty 15h &rarr; Net 3-2=+1/30 &rarr; 30 hrs", pcluster()],
                      ],
                      ["20%", "34%", "30%", "16%"],
                  ))),
            ("8. Speed, Distance, Trains & Boats [MIMP]", "8. Speed/Trains", "MIMP",
             card("Average Speed, Relative Motion &amp; Upstream/Downstream", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Speed Conversions &amp; Trains</h3><ul class='pts'>"
                  "<li><b>Units:</b> <span class='expr'>km/h * (5/18) = m/s</span>; <span class='expr'>m/s * (18/5) = km/h</span>.</li>"
                  "<li><b>Total Time Rule (TRE 1.0 Q3):</b> 120km@90 (4/3h = 1h20m) + 80km@40 (2h) = <b>3 hr 20 min</b>.</li>"
                  "<li><b>Equal-Dist Harmonic Avg:</b> <span class='expr'>2uv / (u + v)</span> (60 &amp; 40 &rarr; 48 km/h).</li>"
                  "<li><b>Trains:</b> Opp dir add speeds (u+v); Same dir subtract |u-v|. Distance = L_train + L_platform.</li></ul></div>"
                  "<div class='box box-teal'><h3>Boats, Streams &amp; Linear Eqs</h3><ul class='pts'>"
                  "<li><b>Downstream (D):</b> <span class='expr'>b + s</span>; <b>Upstream (U):</b> <span class='expr'>b - s</span>.</li>"
                  "<li><b>Recover Boat &amp; Stream:</b> <span class='expr'>b = (D+U)/2</span>; <span class='expr'>s = (D-U)/2</span>.</li>"
                  "<li><b>Fraction Eqs (TRE 1.0 Q8):</b> n+d=11, (n+1)/(d-2)=2/3 &rarr; 3n+3=2(11-n)-4 &rarr; 5n=15 &rarr; <b>3/8</b>.</li></ul></div></div>")),
            ("9. Simple & Compound Interest [IMP]", "9. SI & CI", "IMP",
             card("SI/CI Core Formulas, Doubling Laws &amp; 2-Yr/3-Yr Differences", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-amber'><h3>Simple &amp; Effective Compound</h3><ul class='pts'>"
                  "<li><b>SI:</b> <span class='expr'>(P*R*T)/100</span> | N-times SI: <span class='expr'>R = 100(N-1)/T</span>.</li>"
                  "<li><b>CI:</b> <span class='expr'>A = P(1+R/100)^T</span> | Half-Yr: R/2, 2T | Quarterly: R/4, 4T.</li>"
                  "<li><b>2-Yr Effective CI%:</b> <span class='expr'>2R + R^2/100</span> (10%&rarr;21%, 12%&rarr;25.44%).</li></ul></div>"
                  "<div class='box box-blue'><h3>CI-SI Differences &amp; Growth</h3><ul class='pts'>"
                  "<li><b>2-Yr Diff:</b> <span class='expr'>CI - SI = P*(R/100)^2</span>.</li>"
                  "<li><b>3-Yr Diff:</b> <span class='expr'>CI - SI = P*(R/100)^2 * (3 + R/100)</span>.</li>"
                  "<li><b>CI Doubling Rule:</b> Money doubles in T yrs &rarr; becomes 2^k times in <span class='expr'>k*T</span> yrs!</li></ul></div></div>")),
            ("10. Algebra, Quadratics, Stats & Probability [MIMP]", "10. Algebra/Prob", "MIMP",
             card("Identities, Discriminant, Linear Consistency &amp; Calendar Prob", "MIMP",
                  _tbl(
                      ["Topic", "Key Identity / Condition", "TRE Exam Key / Application", "Priority"],
                      [
                          ["<b>Reciprocal Sq/Cube</b>", "<span class='expr'>(x+1/x)^2 = x^2+1/x^2+2</span>; <span class='expr'>x^3+1/x^3 = k^3-3k</span>", "<b>TRE 3.0 Q31:</b> Missing +2 triggered Key <b>(E)</b>", pcluster()],
                          ["<b>Quadratic Discriminant</b>", "<span class='expr'>D = b^2 - 4ac</span>: D&gt;0 (2 real), D=0 (equal), D&lt;0 (no real)", "<b>TRE 2.0 Q34:</b> b^2 - 4ac &gt; 0 &rarr; distinct real roots", pcluster()],
                          ["<b>Difference of Squares</b>", "<span class='expr'>a^2 - b^2 = (a+b)(a-b)</span>", "<b>TRE 2.0 Q36:</b> a=b &rarr; X=0 &lt; 30 &rarr; Both A &amp; C (D)", pcluster()],
                          ["<b>Stats &amp; Sundays</b>", "<span class='expr'>Mode = 3*Med - 2*Mean</span> | P(53 Sun): <b>1/7</b> non-leap, 2/7 leap", "<b>TRE 2.0 Q37:</b> Non-leap 365d = 52w + 1d &rarr; 1/7", pcluster()],
                      ],
                      ["21%", "37%", "26%", "16%"],
                  ))),
            ("11. Geometry Theorems & Polygons [MIMP]", "11. Geometry", "MIMP",
             card("Triangles, Parallelograms, Circles &amp; Polygon Angle Sums", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Lines, Triangles &amp; Parallelograms</h3><ul class='pts'>"
                  "<li><b>Parallelogram (TRE 3.0 Q35):</b> Opposite angles equal; adjacent <span class='expr'>A + B = 180 deg</span> (A:B = 1:2 &rarr; A = <b>60 deg</b>).</li>"
                  "<li><b>N-Polygon:</b> Interior sum = <span class='expr'>(n-2)*180 deg</span>; Each reg = <span class='expr'>(n-2)180/n</span>; Exterior = 360 deg.</li>"
                  "<li><b>Pythagorean Triples:</b> (3,4,5), (5,12,13), (8,15,17), (7,24,25).</li></ul></div>"
                  "<div class='box box-teal'><h3>Circles &amp; Cyclic Theorems</h3><ul class='pts'>"
                  "<li><b>Semicircle Angle:</b> Always <b>90 deg</b>; Central angle = 2 * Circumference angle.</li>"
                  "<li><b>Cyclic Quad:</b> Opposite angles sum to <b>180 deg</b>.</li>"
                  "<li><b>Tangent-Chord / Secant:</b> Radius perp. tangent at contact point; equal tangents from ext. pt.</li></ul></div></div>")),
            ("12. Mensuration 2D & 3D Complete Matrix [MIMP]", "12. Mensuration", "MIMP",
             card("All 2D Areas, 4-Wall Formula &amp; 3D Solids Visual Reference", "MIMP",
                  "<div class='svg-box'>" + svg_math_mensuration() + "</div>"
                  + _tbl(
                      ["Figure", "Area / CSA / LSA", "TSA / Perimeter", "Volume / TRE Question", "Priority"],
                      [
                          ["<b>Room / Cuboid</b>", "4 Walls = <span class='expr'>2(l+b)*h = Perim*h</span>", "TSA = 2(lb+bh+hl)", "<b>TRE 2.0 Q31:</b> 250*h=1500 &rarr; <b>h=6m</b>", pcluster()],
                          ["<b>Circle / Carpet</b>", "<span class='expr'>pi*r^2</span>; Sector = <span class='expr'>(theta/360)pi*r^2</span>", "C = <span class='expr'>2*pi*r</span>", "<b>TRE 1.0 Q6:</b> 180*0.75/18 = <b>7.5m</b>", pcluster()],
                          ["<b>Cylinder</b>", "CSA = <span class='expr'>2*pi*r*h</span>", "TSA = <span class='expr'>2*pi*r(r+h)</span>", "V = <span class='expr'>pi*r^2*h</span> (<b>TRE 3.0 Q36: h=15cm</b>)", pcluster()],
                          ["<b>Cone &amp; Sphere</b>", "Cone <span class='expr'>pi*r*l</span>; Sph <span class='expr'>4*pi*r^2</span>", "Cone <span class='expr'>pi*r(r+l)</span>", "Cone <span class='expr'>1/3 pi*r^2*h</span>; Sph <span class='expr'>4/3 pi*r^3</span>", pcluster()],
                      ],
                      ["17%", "23%", "20%", "24%", "16%"],
                  ))),
            ("13. Trigonometry, Coordinate & Progressions [IMP]", "13. Trig/Coord", "IMP",
             card("Standard Angles, AP/GP Sum &amp; Straight-Line Distance", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Trig Ratios &amp; Heights</h3><ul class='pts'>"
                  "<li><b>Identities:</b> <span class='expr'>sin^2+cos^2=1</span>; <span class='expr'>1+tan^2=sec^2</span>; <span class='expr'>1+cot^2=csc^2</span>.</li>"
                  "<li><b>sin theta (0,30,45,60,90):</b> 0, 1/2, 1/rt2, rt3/2, 1 (cos reverses!).</li>"
                  "<li><b>Heights &amp; Dist:</b> tan 30 = 1/rt3, tan 45 = 1, tan 60 = rt3.</li></ul></div>"
                  "<div class='box box-teal'><h3>Coordinate &amp; Sequences</h3><ul class='pts'>"
                  "<li><b>Distance:</b> <span class='expr'>sqrt((x2-x1)^2+(y2-y1)^2)</span>; Centroid = <span class='expr'>((x1+x2+x3)/3, (y1+y2+y3)/3)</span>.</li>"
                  "<li><b>AP:</b> <span class='expr'>Tn = a+(n-1)d</span>; <span class='expr'>Sn = n/2(a+l)</span>; Mean = (a+b)/2.</li>"
                  "<li><b>GP:</b> <span class='expr'>Tn = a*r^(n-1)</span>; Infinite (|r|&lt;1): <span class='expr'>S = a/(1-r)</span>.</li></ul></div></div>")),
            ("14. Data Interpretation, Clock Angles & Sets [MIMP]", "14. DI & Sets", "MIMP",
             card("Pie-Chart Degree Rules, Venn Math &amp; 24-PYQ Master Key Summary", "MIMP",
                  "<div class='fml-box'>Pie Chart Angle: <span class='expr'>1% = 3.6 deg</span> (100% = 360 deg) | 2-Set Venn: <span class='expr'>n(AuB) = n(A)+n(B)-n(AnB)</span> | 3-Set: add AnBnC!</div>"
                  + _tbl(
                      ["TRE Paper", "Core Question Topic &amp; Verified Key Snapshot", "Priority"],
                      [
                          ["<b>TRE 1.0 (Q1-Q8)</b>", "3-dig/5 (180) | Series (60.5) | Car time (3h20m) | SP loss (9 1/11%) | Pizza (Day 2) | Carpet (7.5m) | B alone (60d) | Frac (3/8)", pcluster()],
                          ["<b>TRE 2.0 (Q31-Q38)</b>", "Hall height (6m) | Z not W (B) | 7-consec max (23) | D&gt;0 | Work rem (11d) | X vs Y (D) | 53 Sun (1/7) | Exp (x=3)", pcluster()],
                          ["<b>TRE 3.0 (Q31-Q38)</b>", "(x+1/x)^2 (E) | +10/-10% (1% loss) | 81/3 cube (3) | 44:110 order (E) | Para angle (60 deg) | Cyl h (15cm) | m=1 | xy=k", pcluster()],
                      ],
                      ["20%", "64%", "16%"],
                  ))),
            ("15. Simple Analogies & 5-Point Exam Checklist [IMP]", "15. Checklist", "IMP",
             card("Concept Anchors &amp; 5 Pre-Submit Verifications", "IMP",
                  "<ol class='pts'>"
                  "<li><b>Analogy — Average Speed vs Exam Marks:</b> Never take arithmetic mean (90+40)/2; slow segments eat far more time, pulling average down!</li>"
                  "<li><b>Analogy — SP Loss vs CP Loss:</b> Changing base from CP=100 to SP=100 shrinks/grows % (10% on SP=100 means CP=110 &rarr; 9 1/11%).</li>"
                  "<li><b>Check Units Before Plugging:</b> Always turn 75 cm carpet to 0.75 m and km/h to m/s (*5/18).</li>"
                  "<li><b>Inspect Option Order Carefully:</b> Swapping (44, 110) into (110, 44) caused BPSC TRE 3.0 Q34 to select <b>(E) None</b>!</li>"
                  "<li><b>Verify Full Algebraic Expansions:</b> Confirm '+2ab' terms in squares and whether multiple statements satisfy (D).</li>"
                  "</ol>")),
            ("16. Solved Arithmetic & Mensuration Worked Bank [MIMP]", "16. Worked Ex", "MIMP",
             card("6 High-Yield Numerical Walkthroughs: CI, Mixture, Boat, Weight &amp; Solids", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Worked Arithmetic Benchmarks</h3><ul class='pts'>"
                  "<li><b>Ex 1 (2-Yr CI-SI Diff):</b> P=8000, R=5% &rarr; Diff = <span class='expr'>8000*(5/100)^2 = Rs 20</span>!</li>"
                  "<li><b>Ex 2 (Dishonest Grocer):</b> Uses 800g weight instead of 1000g &rarr; Gain% = <span class='expr'>200/800 * 100 = 25%</span>!</li>"
                  "<li><b>Ex 3 (Mixture Milk-Water):</b> 40L ratio 3:1 (30M, 10W); add W for 3:2 &rarr; 30/W = 3/2 &rarr; W=20 &rarr; Add <b>10L water</b>!</li></ul></div>"
                  "<div class='box box-teal'><h3>Trains, Boat &amp; Mensuration Melt</h3><ul class='pts'>"
                  "<li><b>Ex 4 (Train Platform):</b> 150m train at 54 km/h (15 m/s) crosses 300m bridge in <span class='expr'>(150+300)/15 = 30s</span>!</li>"
                  "<li><b>Ex 5 (Upstream/Down):</b> Boat=10, Stream=2 &rarr; 24 km round trip time = 24/12 + 24/8 = <b>5 hrs</b>!</li>"
                  "<li><b>Ex 6 (Solid Melt):</b> Sphere R melted to cones &rarr; equate <span class='expr'>Volume_1 = n * Volume_2</span> directly!</li></ul></div></div>")),
            ("17. Polynomials, Permutations & Reference Tables [IMP]", "17. Tables/P&C", "IMP",
             card("Factor/Remainder Theorems, Counting (nPr/nCr) &amp; Must-Know Squares/Cubes", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>Polynomials, P&amp;C &amp; Probability</h3><ul class='pts'>"
                  "<li><b>Remainder Theorem:</b> P(x) divided by (x - a) leaves remainder <b>P(a)</b>; zero remainder &rarr; factor!</li>"
                  "<li><b>Linear Pair Consistency:</b> Unique (<span class='expr'>a1/a2 != b1/b2</span>), No sol (<span class='expr'>= !=</span>), Inf (<span class='expr'>= =</span>).</li>"
                  "<li><b>Counting:</b> <span class='expr'>nCr = n!/[r!(n-r)!]</span> | 2 Dice Sum=7 Prob = 6/36 = <b>1/6</b> | Deck=52 (13*4).</li></ul></div>"
                  "<div class='box box-amber'><h3>Speed Calculation Reference Bank</h3><ul class='pts'>"
                  "<li><b>Squares (11..25):</b> 121, 144, 169, 196, 225, 256, 289, 324, 361, 400, 441, 484, 529, 576, 625.</li>"
                  "<li><b>Cubes (2..12):</b> 8, 27, 64, 125, 216, 343, 512, 729, 1000, 1331, 1728.</li>"
                  "<li><b>Constants:</b> <span class='expr'>rt2=1.414, rt3=1.732, rt5=2.236, pi=3.1416</span>.</li></ul></div></div>")),
            ("18. Top 12 Verified TRE 1.0-3.0 Math Drill [MIMP]", "18. PYQ Drill", "MIMP",
             card("Full-Syllabus 5-Option TRE 1.0-3.0 Exam Practice", "MIMP",
                  _cmcq([
                      ("MIMP", "TRE1", "Numbers", "How many 3-digit numbers are divisible by 5?", ["180", "200", "120", "More than one", "None"], 0, "(995-100)/5 + 1 = 180."),
                      ("MIMP", "TRE1", "Series", "Value of (1+1/2)(1+1/3)...(1+1/120):", ["60.5", "30.0", "40.5", "More than one", "None"], 0, "121/2 = 60.5."),
                      ("MIMP", "TRE1", "Profit", "10% loss on SP is what % loss on CP?", ["9 1/11%", "10%", "11 1/9%", "More than one", "None"], 0, "10/110 * 100 = 9 1/11%."),
                      ("MIMP", "TRE1", "Work", "A+B finish in 15d; A alone in 20d. B alone takes:", ["35d", "25d", "60d", "More than one", "None"], 2, "60/(4-3) = 60 days."),
                      ("MIMP", "TRE2", "Mensuration", "Perim=250m, painting 4 walls @10/m^2 costs 15000. Height?", ["7m", "16m", "6m", "More than one", "None"], 2, "1500/250 = 6m."),
                      ("MIMP", "TRE2", "Probability", "Probability non-leap year has 53 Sundays:", ["1/7", "2/53", "1/53", "More than one", "None"], 0, "1 extra day -> 1/7."),
                      ("MIMP", "TRE2", "Work", "Mohan=25d, Sohan=20d; work 5d together, Mohan leaves. Sohan remaining?", ["20d", "11d", "14d", "More than one", "None"], 1, "55/5 = 11 days."),
                      ("MIMP", "TRE2", "Average", "Average of 7 consecutive numbers is 20. Largest?", ["20", "21", "23", "More than one", "None"], 2, "Middle=20 -> 17..23."),
                      ("MIMP", "TRE3", "Algebra", "Value of (x + 1/x)^2 is:", ["x^2+1/x^2", "x^2-1/x^2", "x^2+1/x^2+1", "More than one", "None"], 4, "Missing +2 term -> (E)."),
                      ("MIMP", "TRE3", "Discount", "Marked +10% above CP, 10% discount given. Result?", ["1% gain", "1% loss", "No profit", "More than one", "None"], 1, "1.1 * 0.9 = 0.99 -> 1% loss."),
                      ("MIMP", "TRE3", "Mensuration", "Cylinder r=7cm, TSA=968cm^2. Height:", ["15 cm", "17 cm", "19 cm", "More than one", "None"], 0, "44(7+h)=968 -> h=15 cm."),
                      ("MIMP", "TRE3", "Geometry", "Parallelogram angles A:B = 1:2. Angle A?", ["30 deg", "45 deg", "60 deg", "More than one", "None"], 2, "A+B=180 -> 180/3 = 60 deg."),
                  ]))),
        ],
    }


# ==============================================================================
# 2. GENERAL SCIENCE (PART II #2 • 8/40 Qs per paper)
# ==============================================================================

def build_science_notes_spec() -> dict:
    m1_html = (
        ncard(
            "1.1 SI Units, Newton Laws & Gravitation",
            "MIMP",
            "<div class='def-box'><b>Real-Life Physics Check (TRE 2.0 Q45):</b> Newton's <b>3rd Law</b> (Action = -Reaction) drives BOTH <b>space rockets</b> (exhaust pushes gas down, gas pushes rocket up) and <b>archery</b> (bowstring pushes arrow, arrow pushes back), making Option (D) 'More than one of the above' the exact official TRE 2.0 answer!</div>"
            + _tbl(
                ["Physical Quantity", "SI Unit (Symbol)", "Core Formula / Law", "Key Exam Fact", "Priority"],
                [
                    ["<b>Force &amp; Weight</b>", "Newton (N)", "<span class='expr'>F = m*a</span>; <span class='expr'>W = m*g</span>", "Mass stays constant on Moon; Weight becomes 1/6th", pcluster()],
                    ["<b>Work &amp; Energy</b>", "Joule (J)", "<span class='expr'>W = F*d*cos(theta)</span>; <span class='expr'>KE = 1/2 mv^2</span>", "90 deg angle &rarr; zero work (porter carrying horizontally)", pcluster()],
                    ["<b>Power &amp; Flux</b>", "Watt (W); Lumen", "<span class='expr'>P = W/t</span>; Flux = <span class='expr'>4*pi*I</span>", "<b>TRE 1.0 Q9:</b> 2 cd isotropic source = <b>8*pi lumen</b>", pcluster()],
                    ["<b>Pressure</b>", "Pascal (Pa = N/m^2)", "<span class='expr'>P = F/A = h*rho*g</span>", "1 atm = 1.013*10^5 Pa; Barometer measures atm P", pcluster()],
                ],
                ["17%", "17%", "26%", "24%", "16%"],
            ),
            sub="NCERT Class IX-X Physics • Mechanics, Units, Laws of Motion & Luminosity",
            syl=True,
        )
        + ncard(
            "1.2 Fluid Pressure, Archimedes & Bernoulli Principle",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>Bernoulli Principle (TRE 1.0 Q10)</h3>"
            "<p style='margin:2px 0'>Where fluid speed increases, static pressure drops (<span class='expr'>P + 1/2 rho*v^2 + rho*gh = const</span>).<br>"
            "<b>Applications:</b> Perfume/window <b>spray bottles</b> (atomizer), airplane wing lift, roofs blowing off in storms, spinning ball curve (Magnus effect).</p></div>"
            "<div class='box box-teal'><h3>Pascal, Archimedes &amp; Capillarity</h3>"
            "<ul class='pts'>"
            "<li><b>Pascal Law:</b> Hydraulic brakes, hydraulic lift (pressure transmits equally).</li>"
            "<li><b>Archimedes:</b> Buoyant upthrust = weight of displaced fluid (lactometer, ships).</li>"
            "<li><b>Capillary Action:</b> Oil rising in lamp wick, blotting paper, water rise in plant xylem.</li>"
            "</ul></div></div>",
            sub="Fluid Mechanics Applications vs Capillary vs Pascal Distinction",
            syl=True,
        )
    )

    m2_html = (
        ncard(
            "2.1 Reflection, Refraction, Mirrors & Lens Formulas",
            "MIMP",
            "<div class='svg-box'>" + svg_science_optics_eye() + "</div>"
            + _tbl(
                ["Formula / Device", "Mathematical Expression", "Everyday / Exam Use", "Priority"],
                [
                    ["<b>Mirror Formula</b>", "<span class='expr'>1/f = 1/v + 1/u</span>; <span class='expr'>m = -v/u</span>", "Concave: shaving, dentist, headlight; Convex: rear-view", pcluster()],
                    ["<b>Lens Formula &amp; Power</b>", "<span class='expr'>1/f = 1/v - 1/u</span>; <span class='expr'>P(D) = 1/f(m) = 100/f(cm)</span>", "Convex (+) converging; Concave (-) diverging", pcluster()],
                    ["<b>Snell Law &amp; TIR</b>", "<span class='expr'>n = c/v = sin(i)/sin(r)</span>", "Diamond sparkle, mirage, optical fibre (TIR)", pcluster()],
                    ["<b>Dictionary Magnifier</b>", "Short-focus convex lens (<b>f ~ 5 cm</b>)", "<b>TRE 3.0 Q41 Trap:</b> 50cm convex too weak; none listed &rarr; (E)!", pcluster()],
                ],
                ["20%", "31%", "33%", "16%"],
            ),
            sub="Optics Sign Convention, Power in Dioptres & Total Internal Reflection",
            syl=True,
        )
        + ncard(
            "2.2 Human Eye Defects, Sound Waves & Heat",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-blue'><h3>Human Eye &amp; Defects (TRE 2.0 Q39, TRE 3.0 Q42)</h3>"
            "<ul class='pts'>"
            "<li><b>Image Formation:</b> Always real &amp; inverted on the <b>Retina</b>; iris controls pupil light; cornea does major refraction.</li>"
            "<li><b>Myopia (Short-sighted):</b> Near clear, <b>far blurred</b> (focus before retina) &rarr; <b>Concave (-) lens</b>.</li>"
            "<li><b>Hypermetropia (Long-sighted):</b> Far clear, near blurred &rarr; <b>Convex (+) lens</b>.</li>"
            "<li><b>Presbyopia:</b> Aging ciliary muscles &rarr; <b>Bifocal lens</b>; <b>Astigmatism</b> &rarr; Cylindrical lens.</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Sound, Heat &amp; Tech</h3>"
            "<ul class='pts'>"
            "<li><b>Sound:</b> Longitudinal mechanical wave (needs medium; fastest in solids &gt; liquids &gt; gases). Audible: <b>20 Hz - 20 kHz</b>.</li>"
            "<li><b>Temp Scale:</b> <span class='expr'>C/5 = (F-32)/9</span> (-40 deg same on both); <span class='expr'>K = C + 273.15</span>.</li>"
            "<li><b>Printer Quality (TRE 2.0 Q43):</b> Measured in <b>dpi (dots per inch)</b>.</li>"
            "</ul></div></div>",
            sub="Vision Corrections, Audible Range & Temperature Scales",
            syl=True,
        )
    )

    m3_html = (
        ncard(
            "3.1 Ohm Law, Series-Parallel Resistance & Power",
            "MIMP",
            "<div class='svg-box'>" + svg_science_circuits() + "</div>"
            + "<div class='ex-box'><b>TRE 3.0 Exact Numericals Solved:</b><br>"
            "<b>(Q39) Wire Resistance Split:</b> Resistance R cut into 5 equal parts &rarr; each has <span class='expr'>R/5</span>. Connected in parallel: "
            "<span class='expr'>R' = (R/5)/5 = R/25</span> &rarr; <span class='expr'>R / R' = 25</span>! General rule for n parts: <span class='expr'>R/R' = n^2</span>.<br>"
            "<b>(Q40) Heater Rate of Heat:</b> R = 8 ohm, I = 15 A &rarr; <span class='expr'>P = I^2 * R = 15^2 * 8 = 225 * 8 = 1800 W</span> (Options had 220/120/210 W &rarr; Official key <b>(E) None of the above</b>!).</div>"
            "<div class='fml-box'>Ohm Law: <span class='expr'>V = I*R</span> | <span class='expr'>R = rho * (L/A)</span> | Electric Energy: <span class='expr'>1 kWh = 1 Unit = 3.6 * 10^6 J</span> | Fuse Wire: Low melting point, high R (Sn-Pb alloy), connected in <b>Series on Live wire</b>.</div>",
            sub="Circuits, Joule Heating, Resistivity & Domestic Wiring",
            syl=True,
        )
        + ncard(
            "3.2 Electromagnetism, Fleming Rules & Atomic Nucleus",
            "IMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>Fleming Rules &amp; Devices</h3>"
            "<ul class='pts'>"
            "<li><b>Left-Hand Rule (Motor):</b> Force/Motion on current-carrying conductor in B-field.</li>"
            "<li><b>Right-Hand Rule (Generator):</b> Direction of induced current (EMI by Faraday).</li>"
            "<li><b>AC vs DC:</b> India mains = <b>220 V, 50 Hz AC</b>; Transformer works only on AC.</li>"
            "</ul></div>"
            "<div class='box box-teal'><h3>Atomic Structure &amp; Nucleus (TRE 2.0 Q46)</h3>"
            "<ul class='pts'>"
            "<li><b>Protons (Z):</b> Define element identity; <b>Electrons</b> govern chemical properties.</li>"
            "<li><b>Neutrons:</b> Adding neutrons creates <b>Isotopes</b> WITHOUT changing chemical properties!</li>"
            "<li><b>Fission vs Fusion:</b> Nuclear reactors use U-235 fission; Sun shines via H-to-He fusion.</li>"
            "</ul></div></div>",
            sub="Motors, Generators, Isotopes & Nuclear Energy",
            syl=True,
        )
    )

    m4_html = (
        ncard(
            "4.1 Chemical Equations, Periodic Trends & Bonding",
            "MIMP",
            "<div class='def-box'><b>Periodic Table Rule (TRE 1.0 Q12):</b> Going <b>Left &rarr; Right</b> across a period (e.g., Li &rarr; Be &rarr; B &rarr; C), "
            "nuclear charge rises while shell stays same, pulling electrons closer &rarr; <b>Atomic Radius DECREASES</b> (so <b>Lithium</b> &gt; Be &gt; B). "
            "Going <b>Top &rarr; Bottom</b> down a group, new shells add &rarr; Atomic Radius INCREASES.</div>"
            + _tbl(
                ["Property / Concept", "Trend / Type", "Key Exam Fact &amp; Examples", "Priority"],
                [
                    ["<b>Metallic Character</b>", "&larr; Left &amp; Down &darr; increases", "Group 1 Alkali (Na, K kept in kerosene); Group 17 Halogens (F most electronegative)", pcluster()],
                    ["<b>Oxidation vs Reduction</b>", "OIL RIG (Loss / Gain e-)", "<b>TRE 2.0 Q42:</b> Photosynthesis turns CO2 &rarr; Sugar via <b>Reduction</b> (+H / -O)", pcluster()],
                    ["<b>Isotopes vs Isobars</b>", "Same Z vs Same Mass A", "Isotopes: C-12, C-14 (dating), I-131 (goitre), Co-60 (cancer)", pcluster()],
                    ["<b>Chemical Bonds</b>", "Ionic vs Covalent", "Ionic (NaCl: e- transfer, high MP); Covalent (CH4, CO2: e- sharing)", pcluster()],
                ],
                ["21%", "21%", "42%", "16%"],
            ),
            sub="NCERT Chemistry • Periodic Trends, Redox Reactions & Isotopes",
            syl=True,
        )
        + ncard(
            "4.2 Chemical Trade Names, Alloys & Ores (High-Yield Table)",
            "MIMP",
            _tbl(
                ["Common / Trade Name", "Chemical Name &amp; Formula", "Key Usage / TRE Note", "Priority"],
                [
                    ["<b>White Lead (TRE 1.0 Q11)</b>", "Basic Lead Carbonate: 2PbCO3.Pb(OH)2", "White paint pigment (Red lead = Pb3O4; Litharge = PbO)", pcluster()],
                    ["<b>Baking / Washing Soda</b>", "NaHCO3 / Na2CO3.10H2O", "Baking soda = mild <b>Antacid</b>, fire extinguisher", pcluster()],
                    ["<b>Plaster of Paris / Gypsum</b>", "CaSO4.1/2 H2O / CaSO4.2H2O", "POP sets hard with water; bone casts &amp; statues", pcluster()],
                    ["<b>Bleaching Powder / Blue Vitriol</b>", "CaOCl2 / CuSO4.5H2O", "Disinfecting water; fungicide", pcluster()],
                    ["<b>Brass / Bronze / Solder</b>", "Cu+Zn / Cu+Sn / Pb+Sn", "<b>Solder</b> low MP for electrical joints; Stainless steel = Fe+Cr+Ni", pcluster()],
                ],
                ["24%", "29%", "31%", "16%"],
            ),
            sub="Industrial & Household Compounds Asked Frequently in BPSC",
            syl=True,
        )
    )

    m5_html = (
        ncard(
            "5.1 Acids, Bases, pH Scale & Everyday Neutralization",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-blue'><h3>pH Benchmarks &amp; Indicators</h3>"
            "<ul class='pts'>"
            "<li><b>pH &lt; 7 Acidic:</b> Gastric juice (1.2), Lemon (2.2), Vinegar (Acetic), Tamarind (Tartaric), Ant sting (Formic/Methanoic).</li>"
            "<li><b>pH = 7 Neutral:</b> Pure water; Rainwater pH &lt; 5.6 = <b>Acid Rain</b> (SO2 + NO2).</li>"
            "<li><b>pH &gt; 7 Basic:</b> Human blood (7.4), Milk of Magnesia Mg(OH)2 (10).</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Antacids &amp; Reactivity (TRE 2.0 Q41, TRE 3.0 Q46)</h3>"
            "<ul class='pts'>"
            "<li><b>Indigestion Medicine:</b> <b>Antacid</b> (weak base like Mg(OH)2, NaHCO3) neutralizes excess HCl; NOT antibiotic/analgesic!</li>"
            "<li><b>Food Can Coating:</b> Coated with <b>Tin (Sn)</b>, NOT Zinc (Zn), because <b>Zn is more reactive than Sn</b> and reacts with food acids!</li>"
            "<li><b>Activity Series:</b> K &gt; Na &gt; Ca &gt; Mg &gt; Al &gt; Zn &gt; Fe &gt; Pb &gt; [H] &gt; Cu &gt; Hg &gt; Ag &gt; Au.</li>"
            "</ul></div></div>",
            sub="pH Scale, Natural Acids, Reactivity Series & Galvanization",
            syl=True,
        )
        + ncard(
            "5.2 Metals, Non-Metals, Fuels & Green Hydrogen",
            "MIMP",
            "<ul class='pts'>"
            "<li><b>Exceptions:</b> <b>Mercury (Hg)</b> = liquid metal; <b>Bromine (Br)</b> = liquid non-metal; <b>Graphite</b> = conducting non-metal; <b>Diamond</b> = hardest natural allotrope; <b>Na/K/Li</b> = soft metals cut by knife.</li>"
            "<li><b>Green Hydrogen (TRE 1.0 Q20 &amp; TRE 3.0 Q51):</b> Produced by <b>Electrolysis of water</b> using renewable electricity (1st pure green H2 plant in India at <b>Jorhat, Assam</b>).</li>"
            "<li><b>Fuels &amp; Gases:</b> CNG = Methane (CH4); LPG = Butane + Propane (ethyl mercaptan added for smell); Marsh gas = CH4; Laughing gas = N2O.</li>"
            "</ul>",
            sub="Metallurgy Exceptions, Electrolysis & Hydrocarbon Fuels",
            syl=True,
        )
    )

    m6_html = (
        ncard(
            "6.1 Carbon Compounds, Polymers & Soaps",
            "IMP",
            "<div class='def-box'><b>Catenation &amp; Tetravalency:</b> Carbon forms strong covalent chains with itself and 4 bonds: "
            "<b>Alkanes</b> (<span class='expr'>CnH2n+2</span>, single bond, saturated), <b>Alkenes</b> (<span class='expr'>CnH2n</span>, double), <b>Alkynes</b> (<span class='expr'>CnH2n-2</span>, triple).</div>"
            "<ul class='pts'>"
            "<li><b>Functional Groups:</b> Alcohol (-OH, Ethanol), Aldehyde (-CHO), Carboxylic Acid (-COOH, Ethanoic/Acetic acid = 5-8% vinegar).</li>"
            "<li><b>Soaps vs Detergents:</b> Soaps form scum in hard water (Ca2+/Mg2+ salts); Detergents work in hard water too via micelle action.</li>"
            "<li><b>Polymers &amp; Fibers:</b> Natural rubber monomer = Isoprene (vulcanized with Sulphur); Teflon = PTFE (non-stick); Bakelite = thermosetting switch plastic.</li>"
            "</ul>",
            sub="NCERT Class X Chapter 4 & Everyday Organic Chemistry",
            syl=True,
        )
        + ncard(
            "6.2 Ecology, Environment & Biodiversity Conservation",
            "MIMP",
            "<div class='ex-box'><b>TRE 1.0 Q14 (Silent Valley, Kerala):</b> Preserved because it contains rare, undisturbed tropical evergreen flora &amp; endangered fauna (lion-tailed macaque). "
            "<b>10% Energy Law (Lindeman):</b> Only 10% energy transfers from one trophic level to the next; Ozone layer (O3 in Stratosphere) is depleted by CFCs.</div>"
            "<ul class='pts'>"
            "<li><b>Greenhouse Gases:</b> CO2 (~60%), CH4, N2O, CFCs; <b>Kyoto Protocol</b> (GHGs), <b>Montreal Protocol (1987)</b> (Ozone protection).</li>"
            "<li><b>Bihar Biodiversity:</b> Valmiki Tiger Reserve (West Champaran), Vikramshila Gangetic Dolphin Sanctuary (Bhagalpur), Kanwar Lake Ramsar site (Begusarai).</li>"
            "</ul>",
            sub="Ecosystems, Trophic Pyramids & Global Environmental Treaties",
            syl=True,
        )
    )

    m7_html = (
        ncard(
            "7.1 Cell Organelles, Cell Division & Immunity",
            "MIMP",
            _tbl(
                ["Cell Component", "Key Function / Nickname", "Exam Distinction", "Priority"],
                [
                    ["<b>Mitochondria</b>", "ATP energy synthesis (Powerhouse)", "Has own DNA &amp; 70S ribosomes (double membrane)", pcluster()],
                    ["<b>Lysosome &amp; Ribosome</b>", "Suicidal Bag (digestive enzymes) / Protein Factory", "Ribosome = non-membranous (70S prok / 80S euk)", pcluster()],
                    ["<b>Blood &amp; Immunity</b>", "RBC (O2 via Hb), Platelets (clotting), WBC", "<b>TRE 1.0 Q16: Lymphocytes</b> (B/T cells) = key immunity cell!", pcluster()],
                    ["<b>Mitosis vs Meiosis</b>", "Equational (2n&rarr;2n, growth) vs Reductional (2n&rarr;n)", "Meiosis forms gametes &amp; enables crossing-over variation", pcluster()],
                ],
                ["19%", "31%", "34%", "16%"],
            ),
            sub="Cell Biology, Blood Components & Specific Immunity",
            syl=True,
        )
        + ncard(
            "7.2 Plant Physiology, Flower Parts, Reproduction & Genetics",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-teal'><h3>Photosynthesis &amp; Photoperiodism</h3>"
            "<ul class='pts'>"
            "<li><b>Photosynthesis:</b> <span class='expr'>6CO2 + 6H2O &rarr; C6H12O6 + 6O2</span> (CO2 is <b>Reduced</b>; H2O is oxidised; <b>TRE 2.0 Q42</b>).</li>"
            "<li><b>Photoperiodism (TRE 1.0 Q13):</b> Plant flowering response to light/dark length discovered by <b>Garner &amp; Allard (1920)</b> on tobacco.</li>"
            "<li><b>Plant Hormones:</b> Auxin (growth), Gibberellin (stem), Cytokinin (cell division), <b>Ethylene</b> (gaseous fruit ripening), ABA (stress/dormancy).</li>"
            "</ul></div>"
            "<div class='box box-blue'><h3>Flower, Asexual Reprod. &amp; Heredity</h3>"
            "<ul class='pts'>"
            "<li><b>Anther (TRE 3.0 Q44):</b> Part of stamen containing <b>Pollen grains</b>; Ovary contains Ovules (seed after fertilization).</li>"
            "<li><b>Asexual Modes (TRE 3.0 Q45):</b> <b>Yeast = Budding</b>; Amoeba = Binary fission; Plasmodium = Multiple fission; Planaria = Regeneration.</li>"
            "<li><b>Heredity (TRE 2.0 Q40):</b> Studied in <b>Genetics</b> (Gregor Mendel, Pea laws).</li>"
            "</ul></div></div>",
            sub="Botany, Mendelian Genetics & Reproductive Modes",
            syl=True,
        )
    )

    m8_html = (
        ncard(
            "8.1 Human Systems: Respiration, Digestion & Reproduction",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>Respiration &amp; Digestion</h3>"
            "<ul class='pts'>"
            "<li><b>Diaphragm (TRE 1.0 Q15):</b> At rest/expiration it is <b>arched (dome)</b>; during inspiration it contracts, <b>flattens and lowers</b> &rarr; TRE 1.0 key marked <b>(D) More than one</b>!</li>"
            "<li><b>Digestion:</b> Salivary amylase (starch &rarr; maltose); Stomach HCl + Pepsin (proteins); Liver bile (emulsifies fat, no enzyme); Small intestine completes absorption (villi).</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Human Reproductive System (TRE 3.0 Q43)</h3>"
            "<ul class='pts'>"
            "<li><b>Male Organs:</b> Testes (sperm + testosterone), <b>Vas deferens</b> (transports sperm — NOT female!), Prostate.</li>"
            "<li><b>Female Organs:</b> Ovary (egg + estrogen/progesterone), Fallopian tube (fertilization site), Uterus (implantation).</li>"
            "</ul></div></div>",
            sub="Human Anatomy & NCERT Class X Life Processes",
            syl=True,
        )
        + ncard(
            "8.2 Vitamins, Deficiency & Pathogenic Diseases",
            "MIMP",
            _tbl(
                ["Vitamin / Pathogen", "Chemical Name / Agent", "Deficiency / Disease &amp; Target Organ", "Priority"],
                [
                    ["<b>Vit A, B1, C, D, K</b>", "Retinol, Thiamine, Ascorbic, Calciferol, Phylloquinone", "Night blindness, Beriberi, Scurvy, Rickets, Non-clotting", pcluster()],
                    ["<b>Bacterial Diseases</b>", "Chlamydia / Vibrio / Salmonella / Mycobacterium", "<b>Trachoma (Eyes, TRE 2.0 Q44)</b>, Cholera, Typhoid, TB", pcluster()],
                    ["<b>Viral &amp; Protozoan</b>", "HIV, Polio, Dengue / Plasmodium, Leishmania", "AIDS, Polio / Malaria (female Anopheles), Kala-azar (Sandfly)", pcluster()],
                    ["<b>Hormonal Disorders</b>", "Insulin (Pancreas), Thyroxine (Thyroid, Iodine)", "Diabetes mellitus (low insulin), Goitre (low iodine)", pcluster()],
                ],
                ["20%", "29%", "35%", "16%"],
            ),
            sub="Nutrition, Endocrine Glands & Disease Vectors",
            syl=True,
        )
    )

    m9_html = (
        ncard(
            "9.1 Solved TRE 1.0-3.0 Science PYQs (Verified Key Selection)",
            "MIMP",
            mcq_block_notes([
                ("MIMP", "TRE1", "Optics", "An isotropic source of 2 candela produces light flux equal to:", ["2*pi lumen", "4*pi lumen", "8*pi lumen", "More than one of the above", "None of the above"], 2, "Total solid angle = 4*pi sr; flux = 4*pi * 2 = 8*pi lumen."),
                ("MIMP", "TRE1", "Fluids", "Spray bottles used as window cleaner or perfume sprayer work on:", ["Capillary action", "Bernoulli principle", "Pascal law", "More than one of the above", "None of the above"], 1, "Fast air lowers pressure above tube, pushing liquid up (Bernoulli)."),
                ("MIMP", "TRE1", "Chemistry", "The trade name of basic lead carbonate is:", ["White lead", "Red lead", "Litharge", "More than one of the above", "None of the above"], 0, "2PbCO3.Pb(OH)2 is White Lead; Pb3O4 is Red Lead; PbO is Litharge."),
                ("MIMP", "TRE1", "Periodic Table", "Which of the following elements has the largest atomic radius?", ["Lithium", "Beryllium", "Boron", "More than one of the above", "None of the above"], 0, "Across a period (Li -> Be -> B), atomic radius decreases; Li is largest."),
                ("MIMP", "TRE1", "Botany", "The phenomenon of photoperiodism in plants was discovered by:", ["Garner and Allard", "Steward and Salisbury", "Thimann and Skoog", "More than one of the above", "None of the above"], 0, "W.W. Garner and H.A. Allard discovered photoperiodism in 1920."),
                ("MIMP", "TRE1", "Respiration", "During normal respiration in a mammal, the diaphragm is:", ["Arched", "Flattened", "Lowered", "More than one of the above", "None of the above"], 3, "Expiration = arched; inspiration = flattened & lowered -> More than one."),
                ("MIMP", "TRE1", "Biology", "The most important cell type associated with immunity of the body is:", ["Platelets", "Lymphocytes", "RBCs", "More than one of the above", "None of the above"], 1, "Lymphocytes (B & T cells) produce antibodies and cell-mediated immunity."),
                ("MIMP", "TRE2", "Eye Defects", "Myopia is a disease in which a person cannot see:", ["Distant objects clearly", "Nearby objects clearly", "Both nearby and distant", "More than one of the above", "None of the above"], 0, "Myopia (short-sightedness) blurs distant objects; fixed by concave lens."),
                ("MIMP", "TRE2", "Chemistry", "Food cans are coated with tin and not zinc because:", ["Tin is more reactive than zinc", "Zinc is more reactive than tin", "Zinc is costlier than tin", "More than one of the above", "None of the above"], 1, "Zinc is more reactive and would react with acids inside canned food."),
                ("MIMP", "TRE2", "Botany", "During photosynthesis, atmospheric CO2 is converted into carbohydrates by:", ["Oxidation", "Reduction", "Hydrolysis", "More than one of the above", "None of the above"], 1, "CO2 gains hydrogen to form C6H12O6 -> Reduction."),
                ("MIMP", "TRE2", "Physics Laws", "Which of the following makes use of Newton third law of motion?", ["Archery", "Space rocket", "Venturimeter", "More than one of the above", "None of the above"], 3, "Final TRE 2.0 Key marks (D): both Archery & Space rocket use 3rd law."),
                ("MIMP", "TRE2", "Atom", "Particles added to nucleus without changing chemical properties:", ["Neutrons", "Electrons", "Protons", "More than one of the above", "None of the above"], 0, "Adding neutrons gives isotopes with identical Z and chemical behavior."),
                ("MIMP", "TRE3", "Electricity", "Wire of resistance R cut into 5 equal parts connected in parallel (R'). Ratio R/R'?", ["1/25", "1/5", "25", "More than one of the above", "None of the above"], 2, "Each part R/5; 5 in parallel -> R' = R/25 -> R/R' = 25."),
                ("MIMP", "TRE3", "Electricity", "Heater of 8 ohm draws 15 A for 2 hrs. Rate at which heat develops?", ["220 watt", "120 watt", "210 watt", "More than one of the above", "None of the above"], 4, "Power = I^2*R = 225*8 = 1800 W -> None of the above (E)."),
                ("MIMP", "TRE3", "Biology", "Not part of female reproductive system in human beings:", ["Ovary", "Uterus", "Vas deferens", "More than one of the above", "None of the above"], 2, "Vas deferens is a male reproductive duct."),
                ("MIMP", "TRE3", "Chemistry", "Medicine used for treating indigestion:", ["Antibiotic", "Antacid", "Analgesic", "More than one of the above", "None of the above"], 1, "Antacids neutralize excess stomach HCl."),
            ], start_q=1),
            sub="16 Official BPSC TRE 1.0, 2.0 & 3.0 Questions (Complete 24 in General_Studies_PYQ.pdf)",
            syl=True,
        )
        + ncard(
            "9.2 NCERT & High-Yield Practice MCQs [PRACTICE]",
            "IMP",
            mcq_block_notes([
                ("IMP", "PRAC", "Physics", "A convex lens has focal length +25 cm. Its power is:", ["+2 D", "+4 D", "-4 D", "More than one of the above", "None of the above"], 1, "P = 100/f(cm) = 100/25 = +4 Dioptre."),
                ("IMP", "PRAC", "Chemistry", "Which metal can be easily cut with a knife?", ["Sodium", "Potassium", "Mercury", "More than one of the above", "None of the above"], 3, "Both Sodium and Potassium are soft alkali metals -> (D)."),
                ("IMP", "PRAC", "Biology", "Deficiency of which vitamin prevents normal blood clotting?", ["Vitamin A", "Vitamin C", "Vitamin K", "More than one of the above", "None of the above"], 2, "Vitamin K (Phylloquinone) is essential for prothrombin clotting."),
                ("IMP", "PRAC", "Environment", "Gas mainly responsible for Ozone layer depletion is:", ["Methane", "Chlorofluorocarbons (CFCs)", "Carbon monoxide", "More than one of the above", "None of the above"], 1, "CFCs release Cl radicals destroying stratospheric O3 (Montreal Protocol)."),
            ], start_q=17),
            sub="Original 5-Option NCERT Practice Set [PRACTICE]",
            syl=False,
        )
    )

    return {
        "folder": "2.General_Science",
        "out_name": "Science_Notes.pdf",
        "subject_tag": "GENERAL SCIENCE",
        "priority_label": "PART II #2 • 8/40 CORE Qs (20%)",
        "title": "General Science — Physics, Chemistry & Biology Notes",
        "subtitle": "Mechanics, Fluids, Optics, Electricity, Periodic Table, Acids-Salts, Cell Biology, Human Systems & TRE PYQs",
        "summary_title": "Consolidated BPSC TRE 4.0 Part-II General Science Resource",
        "summary_body": (
            "Covers NCERT Class VI-X Physics, Chemistry, Biology & Ecology aligned with TRE 1.0-3.0 (11 repeated topics identified across 24 Science PYQs). "
            "Includes Optics & Electric Circuit SVGs, formula matrices, chemical trade-name tables, disease/vitamin guides, and official TRE keys."
        ),
        "footer_subject": "General Science (Part II)",
        "modules": [
            {"ch": 1, "title": "01. Mechanics, Motion, Work & Fluids", "banner_sub": "SI Units, Newton Third Law, Luminosity Flux & Bernoulli Spray Principle", "prio": "MIMP", "col": "left",
             "topics": [("1.1 SI Units, Newton Laws & Gravitation", ["4pi*I Flux", "Action-Reaction"]),
                        ("1.2 Fluid Pressure, Archimedes & Bernoulli Principle", ["Spray Atomizer", "Pascal/Buoyancy"])], "html": m1_html},
            {"ch": 2, "title": "02. Optics, Human Eye, Sound & Heat", "banner_sub": "Mirror/Lens Formulas, Myopia Correction, Retina & Temperature Scales", "prio": "MIMP", "col": "left",
             "topics": [("2.1 Reflection, Refraction, Mirrors & Lens Formulas", ["P = 100/f(cm)", "Magnifier Trap"]),
                        ("2.2 Human Eye Defects, Sound Waves & Heat", ["Myopia=Concave", "20Hz-20kHz"])], "html": m2_html},
            {"ch": 3, "title": "03. Electricity, Magnetism & Atomic Nucleus", "banner_sub": "Ohm Law, Series-Parallel Split, I^2R Heating, Motors & Neutrons/Isotopes", "prio": "MIMP", "col": "left",
             "topics": [("3.1 Ohm Law, Series-Parallel Resistance & Power", ["R/R'=n^2", "P=I^2R Trap"]),
                        ("3.2 Electromagnetism, Fleming Rules & Atomic Nucleus", ["Left/Right Hand", "Isotopes"])], "html": m3_html},
            {"ch": 4, "title": "04. Periodic Trends, Trade Names & Alloys", "banner_sub": "Atomic Radius Trend, Redox Reduction, White Lead & Common Alloys", "prio": "MIMP", "col": "left",
             "topics": [("4.1 Chemical Equations, Periodic Trends & Bonding", ["Li>Be>B Radius", "OIL RIG Redox"]),
                        ("4.2 Chemical Trade Names, Alloys & Ores", ["White Lead", "Brass/Bronze/POP"])], "html": m4_html},
            {"ch": 5, "title": "05. Acids, Bases, Reactivity & Clean Fuels", "banner_sub": "pH Benchmarks, Antacids, Tin vs Zinc Coating & Green H2 Electrolysis", "prio": "MIMP", "col": "left",
             "topics": [("5.1 Acids, Bases, pH Scale & Everyday Neutralization", ["Antacid Base", "Zn > Sn React"]),
                        ("5.2 Metals, Non-Metals, Fuels & Green Hydrogen", ["Hg/Br/Na Exc.", "Jorhat Plant"])], "html": m5_html},
            {"ch": 6, "title": "06. Carbon Compounds & Ecology Conservation", "banner_sub": "Hydrocarbons, Soaps, Silent Valley Rainforest & Trophic Energy Law", "prio": "IMP", "col": "right",
             "topics": [("6.1 Carbon Compounds, Polymers & Soaps", ["Alkane/ene/yne", "Hard Water"]),
                        ("6.2 Ecology, Environment & Biodiversity Conservation", ["Silent Valley", "10% Lindeman"])], "html": m6_html},
            {"ch": 7, "title": "07. Cell Biology, Plant Physiology & Genetics", "banner_sub": "Organelles, Lymphocyte Immunity, Photoperiodism, Anther & Budding", "prio": "MIMP", "col": "right",
             "topics": [("7.1 Cell Organelles, Cell Division & Immunity", ["Mitochondria", "Lymphocytes"]),
                        ("7.2 Plant Physiology, Flower Parts, Reproduction & Genetics", ["Garner-Allard", "Yeast/Anther"])], "html": m7_html},
            {"ch": 8, "title": "08. Human Systems, Vitamins & Diseases", "banner_sub": "Diaphragm Motion, Reproductive Organs, Vitamins & Trachoma/Vectors", "prio": "MIMP", "col": "right",
             "topics": [("8.1 Human Systems: Respiration, Digestion & Reproduction", ["Diaphragm Arch", "Vas Deferens"]),
                        ("8.2 Vitamins, Deficiency & Pathogenic Diseases", ["Vit A-K Table", "Trachoma=Eye"])], "html": m8_html},
            {"ch": 9, "title": "09. Verified TRE 1.0-3.0 Science PYQs & Mock Bank", "banner_sub": "Solved Official TRE Science Questions (2023-24) & NCERT Practice", "prio": "MIMP", "col": "right",
             "topics": [("9.1 Solved TRE 1.0-3.0 Science PYQs (Verified Key", ["TRE 1.0-3.0", "(D)/(E) Keys"]),
                        ("9.2 NCERT & High-Yield Practice MCQs", ["NCERT Practice", "5-Option Drills"])], "html": m9_html},
        ],
    }


def build_science_cheat_spec() -> dict:
    return {
        "out_pdf": os.path.join(PART2_ROOT, "2.General_Science", "Science_Cheat.pdf"),
        "subject": "General Science (Part II #2)",
        "priority_label": "MIMP • 8/40 Qs (20%) • 5-8P REVISION",
        "title": "General Science — Complete Quick-Revision Cheat Book",
        "subtitle": "Physics, Chemistry, Biology, Ecology & Human Systems with SVGs & Verified TRE 1.0-3.0 Keys",
        "sections": [
            ("1. Physics: Mechanics, SI Units & Newton Laws [MIMP]", "1. Mechanics", "MIMP",
             card("Motion, Forces, Work-Energy &amp; Luminous Flux", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Laws of Motion &amp; Flux</h3><ul class='pts'>"
                  "<li><b>Newton 1st:</b> Inertia (seatbelt, bus jerk); <b>2nd:</b> <span class='expr'>F = dp/dt = m*a</span> (catch ball lowers hand).</li>"
                  "<li><b>Newton 3rd (TRE 2.0 Q45):</b> Action = -Reaction drives BOTH <b>Archery</b> &amp; <b>Space Rocket</b> &rarr; Official Key <b>(D)</b>!</li>"
                  "<li><b>Luminous Flux (TRE 1.0 Q9):</b> Isotropic source I cd into 4*pi sr &rarr; Flux = <span class='expr'>4*pi*I</span> (2 cd = <b>8*pi lumen</b>).</li></ul></div>"
                  "<div class='box box-teal'><h3>Work, Power &amp; Gravitation</h3><ul class='pts'>"
                  "<li><b>SI Units:</b> Force (N), Work/Energy (J), Power (W), Pressure (Pa), Freq (Hz), Decibel (dB sound).</li>"
                  "<li><b>Moon Gravity:</b> Mass stays <b>invariant</b>; Weight drops to <b>1/6th</b> (g = 9.8 m/s^2 on Earth).</li>"
                  "<li><b>Kinetic &amp; Potential Energy:</b> <span class='expr'>KE = 1/2 mv^2</span>, <span class='expr'>PE = mgh</span>; 90 deg carry = 0 work.</li></ul></div></div>")),
            ("2. Fluid Mechanics & Heat/Sound [MIMP]", "2. Fluids/Heat", "MIMP",
             card("Bernoulli Spray, Pascal, Archimedes &amp; Temp/Sound Laws", "MIMP",
                  _tbl(
                      ["Principle / Wave", "Core Rule / Formula", "Real-Life &amp; TRE Example", "Priority"],
                      [
                          ["<b>Bernoulli Principle</b>", "High fluid speed &rarr; low static pressure", "<b>TRE 1.0 Q10: Spray bottles</b>, airplane lift, storm roofs", pcluster()],
                          ["<b>Pascal &amp; Archimedes</b>", "Uniform pressure / Upthrust = displaced wt", "Hydraulic brake (Pascal), lactometer &amp; ships (Archimedes)", pcluster()],
                          ["<b>Capillary Action</b>", "Surface tension lifts liquid in narrow tubes", "Lamp wick, blotting paper, root-to-leaf xylem rise", pcluster()],
                          ["<b>Sound &amp; Temperature</b>", "Audible 20 Hz-20 kHz | <span class='expr'>C/5 = (F-32)/9</span>", "Longitudinal wave fastest in solids; -40 deg C = -40 deg F", pcluster()],
                      ],
                      ["21%", "31%", "32%", "16%"],
                  ))),
            ("3. Optics & Human Eye Defects [MIMP]", "3. Optics & Eye", "MIMP",
             card("Mirrors, Lenses, Magnifiers &amp; Myopia/Hypermetropia", "MIMP",
                  "<div class='svg-box'>" + svg_science_optics_eye() + "</div>"
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>Mirrors &amp; Lenses</h3><ul class='pts'>"
                  "<li><b>Mirror Formula:</b> <span class='expr'>1/f = 1/v + 1/u</span> (Concave: shaving, dentist; Convex: rear-view).</li>"
                  "<li><b>Lens &amp; Power:</b> <span class='expr'>1/f = 1/v - 1/u</span>; <span class='expr'>P(D) = 100/f(cm)</span>.</li>"
                  "<li><b>Magnifier Trap (TRE 3.0 Q41):</b> Reading dictionary needs short convex (f~5 cm); 50 cm weak &rarr; <b>(E)</b>.</li></ul></div>"
                  "<div class='box box-amber'><h3>Human Eye (TRE 2.0/3.0)</h3><ul class='pts'>"
                  "<li><b>Image Formation (TRE 3.0 Q42):</b> Forms real, inverted image on the <b>Retina</b>!</li>"
                  "<li><b>Myopia (TRE 2.0 Q39):</b> Far blurred (focus before retina) &rarr; <b>Concave (-) lens</b>.</li>"
                  "<li><b>Hypermetropia:</b> Near blurred &rarr; <b>Convex (+) lens</b> | Astigmatism &rarr; Cylindrical.</li></ul></div></div>")),
            ("4. Electricity, Circuits & Domestic Wiring [MIMP]", "4. Electricity", "MIMP",
             card("Wire Cut Ratio, I^2R Power, Fuse &amp; Magnetism", "MIMP",
                  "<div class='svg-box'>" + svg_science_circuits() + "</div>"
                  "<div class='ex-box'><b>Solved TRE 3.0 Numericals:</b> (1) <b>Q39 Wire Cut:</b> R cut into n=5 parallel parts &rarr; <span class='expr'>R' = R/n^2 = R/25</span> &rarr; <b>R/R' = 25</b>! "
                  "(2) <b>Q40 Heater:</b> R=8 ohm, I=15 A &rarr; <span class='expr'>P = I^2 R = 225*8 = 1800 W</span> (Options omitted 1800W &rarr; <b>(E) None</b>!).</div>"
                  "<ul class='pts'>"
                  "<li><b>Fleming Rules:</b> Left-Hand = Motor (Motion); Right-Hand = Generator (Induced Current). India AC = <b>220V, 50Hz</b>; 1 kWh = 3.6*10^6 J.</li></ul>")),
            ("5. Chemistry: Atoms, Periodic Trends & Redox [MIMP]", "5. Periodic/Atom", "MIMP",
             card("Neutron Isotopes, Atomic Radius &amp; Photosynthesis Redox", "MIMP",
                  _tbl(
                      ["Topic", "Scientific Rule / Trend", "Verified TRE Key / Exam Fact", "Priority"],
                      [
                          ["<b>Atomic Size</b>", "Decreases Left &rarr; Right across a period", "<b>TRE 1.0 Q12: Lithium</b> &gt; Be &gt; B (largest radius)", pcluster()],
                          ["<b>Isotopes / Neutrons</b>", "Same Z (protons/e-), different neutrons", "<b>TRE 2.0 Q46: Neutrons</b> keep chemistry identical!", pcluster()],
                          ["<b>Redox (Photosynth.)</b>", "OIL (Loss e- / +O) | RIG (Gain e- / +H)", "<b>TRE 2.0 Q42:</b> CO2 turns to carbohydrate by <b>Reduction</b>", pcluster()],
                          ["<b>Food Can Coating</b>", "Coated with <b>Tin (Sn)</b>, never Zinc (Zn)", "<b>TRE 2.0 Q41: Zn is more reactive</b> than Sn (corrodes)", pcluster()],
                      ],
                      ["19%", "31%", "34%", "16%"],
                  ))),
            ("6. Trade Names, Acids, Bases & Alloys [MIMP]", "6. Compounds", "MIMP",
             card("Essential Chemical Names, pH &amp; Antacids", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Industrial Trade Names</h3><ul class='pts'>"
                  "<li><b>White Lead (TRE 1.0 Q11):</b> <span class='expr'>2PbCO3.Pb(OH)2</span> (Red=Pb3O4; Litharge=PbO).</li>"
                  "<li><b>POP / Gypsum:</b> <span class='expr'>CaSO4.1/2 H2O</span> / <span class='expr'>CaSO4.2H2O</span>.</li>"
                  "<li><b>Baking / Washing Soda:</b> NaHCO3 / Na2CO3.10H2O.</li>"
                  "<li><b>Alloys:</b> Brass (Cu+Zn), Bronze (Cu+Sn), Solder (Pb+Sn).</li></ul></div>"
                  "<div class='box box-teal'><h3>pH, Antacids &amp; Fuels</h3><ul class='pts'>"
                  "<li><b>Indigestion (TRE 3.0 Q46):</b> <b>Antacid</b> (Mg(OH)2, NaHCO3) neutralizes HCl.</li>"
                  "<li><b>Green H2 (TRE 1/3):</b> Water <b>Electrolysis</b> (1st plant: Jorhat, Assam).</li>"
                  "<li><b>Natural Acids:</b> Lemon=Citric, Vinegar=Acetic, Tamarind=Tartaric, Ant=Formic.</li></ul></div></div>")),
            ("7. Organic Chemistry & Printer Tech [IMP]", "7. Carbon & Tech", "IMP",
             card("Hydrocarbons, Polymers, Soaps &amp; Printing DPI", "IMP",
                  "<ul class='pts'>"
                  "<li><b>Hydrocarbons:</b> Alkanes (<span class='expr'>CnH2n+2</span>), Alkenes (<span class='expr'>CnH2n</span>), Alkynes (<span class='expr'>CnH2n-2</span>). Natural gas/Marsh gas = Methane (CH4); LPG = Butane+Propane.</li>"
                  "<li><b>Soaps vs Detergents:</b> Detergents clean in hard water (Ca/Mg salts) without scum; Bakelite = switch plastic; Teflon = non-stick.</li>"
                  "<li><b>Printer Quality (TRE 2.0 Q43):</b> Resolution measured in <b>dpi (dots per inch)</b>.</li></ul>")),
            ("8. Cell Biology, Plant Physiology & Genetics [MIMP]", "8. Cell & Botany", "MIMP",
             card("Organelles, Immunity, Flower Anatomy &amp; Reproduction", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>Cell &amp; Blood Immunity</h3><ul class='pts'>"
                  "<li><b>Immunity (TRE 1.0 Q16):</b> <b>Lymphocytes</b> (B/T WBCs) fight infections specifically.</li>"
                  "<li><b>Organelles:</b> Mitochondria (ATP powerhouse), Lysosome (suicide bag), Ribosome (protein).</li>"
                  "<li><b>Heredity (TRE 2.0 Q40):</b> Studied in <b>Genetics</b> (Gregor Mendel pea laws).</li></ul></div>"
                  "<div class='box box-amber'><h3>Botany &amp; Asexual Modes</h3><ul class='pts'>"
                  "<li><b>Photoperiodism (TRE 1.0 Q13):</b> Discovered by <b>Garner &amp; Allard (1920)</b>.</li>"
                  "<li><b>Anther (TRE 3.0 Q44):</b> Produces/holds <b>Pollen grains</b>; Ovary holds Ovules.</li>"
                  "<li><b>Budding (TRE 3.0 Q45):</b> <b>Yeast</b> (Amoeba = Binary fission, Plasmodium = Multiple).</li></ul></div></div>")),
            ("9. Human Systems, Vitamins & Diseases [MIMP]", "9. Human Bio", "MIMP",
             card("Diaphragm, Reproductive Organs &amp; Pathogenic Illnesses", "MIMP",
                  _tbl(
                      ["Topic / Disease", "Organ / Vitamin / Agent", "TRE Trap / Exam Key", "Priority"],
                      [
                          ["<b>Respiration</b>", "Diaphragm: Arched (rest/exhale); Flattened/Lowered (inhale)", "<b>TRE 1.0 Q15: (D) More than one</b>", pcluster()],
                          ["<b>Reproduction</b>", "Vas deferens = Male duct; Ovary/Uterus/Fallopian = Female", "<b>TRE 3.0 Q43: Vas deferens</b> NOT female", pcluster()],
                          ["<b>Trachoma &amp; Kala-azar</b>", "Trachoma (Chlamydia bacteria &rarr; <b>Eyes</b>); Kala-azar (Sandfly)", "<b>TRE 2.0 Q44:</b> Trachoma affects Eyes", pcluster()],
                          ["<b>Vitamins A..K</b>", "A(Night blind), B1(Beriberi), C(Scurvy), D(Rickets), K(Clotting)", "Water-sol: B, C | Fat-sol: A, D, E, K", pcluster()],
                      ],
                      ["20%", "35%", "29%", "16%"],
                  ))),
            ("10. Ecology, Silent Valley & Treaties [MIMP]", "10. Ecology", "MIMP",
             card("Biodiversity Conservation &amp; Environmental Protocols", "MIMP",
                  "<ul class='pts'>"
                  "<li><b>Silent Valley, Kerala (TRE 1.0 Q14):</b> Preserved for rare tropical evergreen plants &amp; animals (lion-tailed macaque).</li>"
                  "<li><b>Lindeman 10% Law:</b> Only 10% energy moves up each trophic level; CFCs deplete Stratospheric Ozone (<b>Montreal Protocol 1987</b>).</li>"
                  "<li><b>Bihar Sites:</b> Valmiki Tiger Reserve (W. Champaran), Vikramshila Dolphin Sanctuary (Bhagalpur), Kanwar Lake Ramsar (Begusarai).</li></ul>")),
            ("11. Gravitation, EMI, Nuclear & Sound Waves [IMP]", "11. Waves/Nuclear", "IMP",
             card("Escape Velocity, Transformers, Nuclear Reactors &amp; Radioactivity", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Gravitation, Waves &amp; EM Spectrum</h3><ul class='pts'>"
                  "<li><b>Gravity g:</b> Max at Poles, min at Equator; 0 at Earth center; Escape velocity = <b>11.2 km/s</b>.</li>"
                  "<li><b>Sound &amp; Echo:</b> Min distance for echo = <b>17.2 m</b> (0.1s persistence); SONAR uses ultrasonic (&gt;20kHz).</li>"
                  "<li><b>EM Order (Low &lambda; to High):</b> Gamma &lt; X-ray &lt; UV &lt; Visible &lt; IR &lt; Microwave &lt; Radio.</li></ul></div>"
                  "<div class='box box-teal'><h3>Transformers &amp; Nuclear Physics</h3><ul class='pts'>"
                  "<li><b>Transformer:</b> Works only on <b>AC</b> (mutual induction); Step-up raises V, lowers I.</li>"
                  "<li><b>Nuclear Reactor:</b> Fuel = U-235; <b>Moderator = Heavy Water (D2O)/Graphite</b>; <b>Control Rods = Boron/Cadmium</b>.</li>"
                  "<li><b>Rays:</b> Alpha (He2+), Beta (fast e-), Gamma (neutral EM highest penetration).</li></ul></div></div>")),
            ("12. Metallurgy Ores, Endocrine Glands & Instruments [MIMP]", "12. Ores/Endocr", "MIMP",
             card("Important Metal Ores, Hormones &amp; Scientific Instruments", "MIMP",
                  _tbl(
                      ["Category", "Key Item / Metal / Gland", "Ore / Hormone / Scientific Function", "Priority"],
                      [
                          ["<b>Ores &amp; Minerals</b>", "Al, Fe, Hg, Pb, U", "<b>Bauxite</b> (Al), <b>Hematite/Magnetite</b> (Fe), <b>Cinnabar</b> (Hg), Galena (Pb)", pcluster()],
                          ["<b>Endocrine Glands</b>", "Pituitary, Thyroid, Pancreas, Adrenal", "Growth/Master | <b>Thyroxine (Iodine)</b> | <b>Insulin</b> (sugar) | Fight-or-Flight", pcluster()],
                          ["<b>Brain &amp; Heart</b>", "Cerebellum, Medulla, 4 Chambers", "Cerebellum = posture/balance; Medulla = involuntary; Normal BP = <b>120/80</b>", pcluster()],
                          ["<b>Medical Instruments</b>", "ECG, EEG, Sphygmo, Dialysis", "Heart | Brain | Blood Pressure | Artificial Kidney filtration", pcluster()],
                      ],
                      ["19%", "26%", "39%", "16%"],
                  ))),
            ("13. Verified TRE 1.0-3.0 Science 24-Q Master Matrix [MIMP]", "13. TRE Matrix", "MIMP",
             card("Complete Official TRE 1.0-3.0 Science Exam Key Summary", "MIMP",
                  _tbl(
                      ["TRE Exam", "Question Focus &amp; Official Answer Keys", "Priority"],
                      [
                          ["<b>TRE 1.0 (Q9-Q16)</b>", "2 cd Flux (<b>8*pi</b>) | Spray (<b>Bernoulli</b>) | Basic lead carb (<b>White lead</b>) | Radius (<b>Li</b>) | Photoperiodism (<b>Garner-Allard</b>) | Silent Valley (<b>Rare flora/fauna</b>) | Diaphragm (<b>D</b>) | Immunity (<b>Lymphocytes</b>)", pcluster()],
                          ["<b>TRE 2.0 (Q39-Q46)</b>", "Myopia (<b>Distant blurred</b>) | Heredity (<b>Genetics</b>) | Tin over Zn (<b>Zn reactive</b>) | Photo CO2 (<b>Reduction</b>) | Printer (<b>dpi</b>) | Trachoma (<b>Eyes</b>) | Newton 3rd (<b>D</b>) | Same chem (<b>Neutrons</b>)", pcluster()],
                          ["<b>TRE 3.0 (Q39-Q46)</b>", "5-part wire (<b>25</b>) | 8ohm/15A (<b>E - 1800W</b>) | Dictionary lens (<b>E</b>) | Eye image (<b>Retina</b>) | Not female (<b>Vas deferens</b>) | Anther (<b>Pollen grains</b>) | Budding (<b>Yeast</b>) | Indigestion (<b>Antacid</b>)", pcluster()],
                      ],
                      ["20%", "64%", "16%"],
                  ))),
            ("14. Simple Analogies & 5-Point Science Checklist [IMP]", "14. Checklist", "IMP",
             card("Concept Anchors Before Selecting (A)-(E)", "IMP",
                  "<ol class='pts'>"
                  "<li><b>Spray Bottle = Airplane Wing:</b> Fast airflow creates low pressure (Bernoulli), sucking liquid upward!</li>"
                  "<li><b>Myopia vs Hypermetropia:</b> Short word Myopia (far blurred) = Concave (-); longer word Hypermetropia = Convex (+).</li>"
                  "<li><b>Tin vs Zinc Food Cans:</b> Less reactive Tin stays safe against tomato/fruit acids; Zinc would corrode.</li>"
                  "<li><b>Calculate Direct Power &amp; Resistance:</b> Check <span class='expr'>P = I^2 R</span> &amp; <span class='expr'>R/n^2</span> before dismissing Option (E).</li>"
                  "<li><b>Cycle Questions = Multiple States:</b> Breathing diaphragm is BOTH arched and flattened in one cycle &rarr; (D)!</li>"
                  "</ol>")),
            ("15. Everyday Science & Biology Real-Life Applications [MIMP]", "15. Real-Life App", "MIMP",
             card("Everyday Explanations: Household, Body Systems &amp; Agriculture Science", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Physics &amp; Chemistry in Daily Life</h3><ul class='pts'>"
                  "<li><b>Sky Blue &amp; Red Sunset:</b> Rayleigh Scattering (short blue scatters more; red travels longest through atmosphere).</li>"
                  "<li><b>Twinkling of Stars:</b> Atmospheric refraction across varying air density; planets appear steady (extended source).</li>"
                  "<li><b>Pressure Cooker:</b> Higher boiling point (&gt;100 deg C) cooks rice faster; soap bubbles show iridescence via interference.</li>"
                  "<li><b>Rusting Prevention:</b> Galvanization (coating Fe with Zn); Stainless Steel mixes Fe + Cr (18%) + Ni (8%).</li></ul></div>"
                  "<div class='box box-teal'><h3>Human Body &amp; Agricultural Facts</h3><ul class='pts'>"
                  "<li><b>Digestive Flow:</b> Mouth (Amylase) &rarr; Stomach (HCl+Pepsin) &rarr; Small Intestine (Villi full absorption, Bile fat emulsification).</li>"
                  "<li><b>Universal Donor/Recipient:</b> <b>O-</b> donor (no antigens); <b>AB+</b> recipient (no antibodies). Kidney unit = <b>Nephron</b>.</li>"
                  "<li><b>Nitrogen Fixation:</b> <i>Rhizobium</i> bacteria in legume root nodules turns atmospheric N2 to nitrates; Urea = 46% N.</li></ul></div></div>")),
            ("16. Chemical Reactions, Electrochemistry & Human Pathogens [MIMP]", "16. Reactions/Dis", "MIMP",
             card("Reaction Types, Corrosion, Disease Agents &amp; Convex/Concave Rules", "MIMP",
                  _tbl(
                      ["Domain", "Category / Classification", "Key Examples &amp; Exam Rules", "Priority"],
                      [
                          ["<b>Chemical Reactions</b>", "Comb., Decomp., Displ., Double-Displ.", "Quicklime + H2O (Exothermic) | Fe + CuSO4 &rarr; FeSO4 + Cu | Rancidity (Antioxidants N2)", pcluster()],
                          ["<b>Mirror/Lens Image Rules</b>", "Convex Lens / Concave Mirror", "At Infinity &rarr; Focus; At 2F &rarr; Same size inverted at 2F; Within F &rarr; Virtual erect Magnified!", pcluster()],
                          ["<b>Viral vs Bacterial vs Protozoa</b>", "Pathogen Class &amp; Vector", "Viral (AIDS, Polio, Dengue) | Bacterial (TB, Typhoid, Cholera, Trachoma) | Protozoan (Malaria, Kala-azar)", pcluster()],
                          ["<b>Plant Kingdom / Tissues</b>", "Xylem / Phloem / Five Kingdoms", "Xylem (water up) vs Phloem (food both ways) | Monera (Prok.) &rarr; Protista &rarr; Fungi &rarr; Plantae &rarr; Animalia", pcluster()],
                      ],
                      ["21%", "26%", "37%", "16%"],
                  ))),
            ("17. Optics Scattering, Electricity Formulas & Inventors [IMP]", "17. Optics/Inv", "IMP",
             card("Mirage, Dispersion, Faraday Laws &amp; Landmark Scientists", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Light &amp; Electricity Summary</h3><ul class='pts'>"
                  "<li><b>Prism VIBGYOR:</b> Violet bends most (min wavelength), Red bends least (danger signals!).</li>"
                  "<li><b>Convex Mirror:</b> Always forms Diminished, Virtual, Erect image (wide rear-view field!).</li>"
                  "<li><b>Circuit Rule:</b> Ammeter in <b>Series</b> (low R); Voltmeter in <b>Parallel</b> (high R); Earth wire = Green.</li></ul></div>"
                  "<div class='box box-teal'><h3>Landmark Scientists &amp; Discoveries</h3><ul class='pts'>"
                  "<li><b>Cell (1665):</b> Robert Hooke | <b>Nucleus:</b> Robert Brown | <b>Cell Theory:</b> Schleiden &amp; Schwann.</li>"
                  "<li><b>Vaccination:</b> Edward Jenner (Smallpox) | <b>Penicillin:</b> Alexander Fleming (1928).</li>"
                  "<li><b>Photoperiodism:</b> Garner &amp; Allard (1920) | <b>Circulation:</b> William Harvey | <b>Blood Groups:</b> Landsteiner.</li></ul></div></div>")),
            ("18. Top 12 Verified TRE 1.0-3.0 Science Drill [MIMP]", "18. PYQ Drill", "MIMP",
             card("High-Frequency Exam Practice", "MIMP",
                  _cmcq([
                      ("MIMP", "TRE1", "Optics", "Isotropic source of 2 candela produces luminous flux:", ["2*pi lm", "4*pi lm", "8*pi lm", "More than one", "None"], 2, "Flux = 4*pi*I = 8*pi lumen."),
                      ("MIMP", "TRE1", "Fluids", "Household spray bottle works on:", ["Capillary", "Bernoulli", "Pascal", "More than one", "None"], 1, "Bernoulli low-pressure suction."),
                      ("MIMP", "TRE1", "Chemistry", "Trade name of basic lead carbonate:", ["White lead", "Red lead", "Litharge", "More than one", "None"], 0, "2PbCO3.Pb(OH)2 = White lead."),
                      ("MIMP", "TRE1", "Biology", "Most important cell type for body immunity:", ["Platelets", "Lymphocytes", "RBCs", "More than one", "None"], 1, "B & T Lymphocytes."),
                      ("MIMP", "TRE2", "Eye", "In Myopia, a person cannot see:", ["Distant objects", "Nearby objects", "Both", "More than one", "None"], 0, "Distant blurred -> Concave lens."),
                      ("MIMP", "TRE2", "Atom", "Particle added leaving chemistry same?", ["Neutrons", "Electrons", "Protons", "More than one", "None"], 0, "Neutrons change mass only (isotopes)."),
                      ("MIMP", "TRE2", "Chemistry", "CO2 turns to carbohydrate in photosynthesis by:", ["Oxidation", "Reduction", "Hydrolysis", "More than one", "None"], 1, "Gain of H = Reduction."),
                      ("MIMP", "TRE2", "Disease", "Trachoma disease is related to:", ["Lungs", "Ears", "Eyes", "More than one", "None"], 2, "Bacterial eye infection."),
                      ("MIMP", "TRE3", "Circuits", "Wire R cut into 5 parallel parts. R/R'?", ["1/25", "1/5", "25", "More than one", "None"], 2, "R/n^2 -> Ratio = 25."),
                      ("MIMP", "TRE3", "Heating", "8 ohm heater draws 15A. Heat rate?", ["220 W", "120 W", "210 W", "More than one", "None"], 4, "I^2R = 1800W -> (E) None."),
                      ("MIMP", "TRE3", "Botany", "Anther of a flower contains:", ["Sepals", "Ovules", "Pollen grains", "More than one", "None"], 2, "Pollen grains."),
                      ("MIMP", "TRE3", "Biology", "Asexual budding occurs in:", ["Amoeba", "Yeast", "Plasmodium", "More than one", "None"], 1, "Yeast reproduces by budding."),
                  ]))),
        ],
    }


# ==============================================================================
# 3. INDIAN NATIONAL MOVEMENT (PART II #3 • 8/40 Qs per paper)
# ==============================================================================

def build_history_notes_spec() -> dict:
    m1_html = (
        ncard(
            "1.1 Causes, Centres & Leaders of 1857 Revolt",
            "MIMP",
            "<div class='def-box'><b>1857 Spark &amp; Nature:</b> Triggered on <b>29 March 1857</b> at Barrackpore by <b>Mangal Pandey</b> (34th NI) and erupted as open mutiny at <b>Meerut on 10 May 1857</b> over Enfield greased cartridges, following economic drain, Doctrine of Lapse (Dalhousie), and annexation of Awadh (1856).</div>"
            + _tbl(
                ["Centre of 1857", "Indian Leader(s)", "British Suppressor", "Key Exam Note", "Priority"],
                [
                    ["<b>Delhi</b>", "Bahadur Shah II &amp; Bakht Khan", "Nicholson &amp; Hudson", "Proclaimed Shahenshah-e-Hindustan", pcluster()],
                    ["<b>Kanpur / Lucknow</b>", "Nana Saheb, Tantia Tope / Begum Hazrat Mahal", "Colin Campbell", "Hazrat Mahal fought for son Birjis Qadr", pcluster()],
                    ["<b>Jhansi &amp; Gwalior</b>", "Rani Lakshmibai &amp; Tantia Tope", "Hugh Rose", "Rose called Rani 'best &amp; bravest military leader'", pcluster()],
                    ["<b>Ara / Jagdishpur (Bihar)</b>", "<b>Babu Kunwar Singh</b> (Amar Singh later)", "William Taylor &amp; Eyre", "<b>TRE 2.0 Q63:</b> Led Patna-Ara-Shahabad at age 80", pcluster()],
                ],
                ["19%", "26%", "19%", "20%", "16%"],
            ),
            sub="NCERT Class VIII/XII • Major Revolt Centres, Leaders & Suppression",
            syl=True,
        )
        + ncard(
            "1.2 Kunwar Singh in Bihar & 1858 Queen Proclamation",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-teal'><h3>Bihar 1857 Timeline</h3>"
            "<ul class='pts'>"
            "<li><b>12 June 1857:</b> Rohini (Deoghar) 32nd Regiment mutiny; <b>3 July 1857:</b> Pir Ali led Patna uprising.</li>"
            "<li><b>25 July 1857:</b> Danapur Sepoys marched to Ara and joined <b>Babu Kunwar Singh</b> of Jagdishpur (Bhojpur).</li>"
            "<li>Kunwar Singh won Azamgarh &amp; crossed Ganga (April 1858), losing an arm before passing away on 26 April 1858.</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Crown Act &amp; 1858 Proclamation (TRE 2.0 Q67)</h3>"
            "<ul class='pts'>"
            "<li><b>1 November 1858:</b> <b>Queen Victoria's Proclamation</b> read out by <b>Lord Canning</b> at Allahabad Darbar.</li>"
            "<li><b>GOI Act 1858:</b> Ended East India Company rule; replaced Governor-General with <b>Viceroy</b> (1st: Lord Canning) + Secretary of State.</li>"
            "</ul></div></div>",
            sub="Danapur-Jagdishpur Campaigns & Transfer of Power to British Crown",
            syl=True,
        )
    )

    m2_html = (
        ncard(
            "2.1 Brahmo Samaj, Arya Samaj & Ramakrishna Mission",
            "MIMP",
            _tbl(
                ["Organization (Year)", "Founder &amp; City", "Core Ideas, Slogans &amp; Titles", "Priority"],
                [
                    ["<b>Brahmo Samaj (1828)</b>", "Raja Ram Mohan Roy (Calcutta)", "Monotheism, abolished Sati (1829, Bentinck), <b>'Prophet of New India' (TRE 1.0 Q33)</b>", pcluster()],
                    ["<b>Arya Samaj (1875)</b>", "Swami Dayananda Saraswati (Bombay)", "'Go Back to Vedas', <b>'India for Indians' (TRE 2.0 Q68)</b>, Satyarth Prakash", pcluster()],
                    ["<b>Ramakrishna Mission (1897)</b>", "Swami Vivekananda (Belur)", "<b>Chicago World Religions Parliament (1893, TRE 2.0 Q68)</b>; Guru: Ramakrishna", pcluster()],
                    ["<b>Satyashodhak Samaj (1873)</b>", "Jyotirao Phule (Pune)", "Anti-caste equality, girls education; book <i>Gulamgiri</i>", pcluster()],
                    ["<b>Prarthana / Theosophical</b>", "Atmaram Pandurang (1867) / Blavatsky (1875)", "Annie Besant led Theosophical Society (Adyar) &amp; Central Hindu College", pcluster()],
                ],
                ["24%", "24%", "36%", "16%"],
            ),
            sub="19th-Century Indian Renaissance (Asked in Both TRE 1.0 & TRE 2.0!)",
            syl=True,
        )
        + ncard(
            "2.2 Reformers, Books, Newspapers & Women Pioneers",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>Landmark Books &amp; Press</h3>"
            "<ul class='pts'>"
            "<li><b>Rammohan Roy:</b> <i>Sambad Kaumudi</i> (Bengali), <i>Mirat-ul-Akhbar</i> (Persian), <i>Tuhfat-ul-Muwahhidin</i>.</li>"
            "<li><b>Bankim Chandra (TRE 1.0 Q34):</b> <i>Anandamath</i> (1882) features <b>Sannyasi Rebellion</b> &amp; 'Vande Mataram'.</li>"
            "<li><b>Tilak:</b> <i>Kesari</i> (Marathi), <i>Mahratta</i> (English), <i>Gita Rahasya</i>.</li>"
            "</ul></div>"
            "<div class='box box-blue'><h3>Vernacular Press &amp; Social Acts</h3>"
            "<ul class='pts'>"
            "<li><b>Vernacular Press Act (1878):</b> Lord Lytton (Gagging Act; repealed by <b>Lord Ripon</b> 1882).</li>"
            "<li><b>Widow Remarriage Act (1856):</b> Ishwar Chandra Vidyasagar effort (Lord Dalhousie/Canning).</li>"
            "<li><b>Ilbert Bill (1883):</b> Ripon controversy over Indian judges trying Europeans.</li>"
            "</ul></div></div>",
            sub="Literary Mobilization, Press Acts & Social Legislation",
            syl=True,
        )
    )

    m3_html = (
        ncard(
            "3.1 Pre-Congress Bodies & 1885 INC Foundation",
            "MIMP",
            "<div class='def-box'><b>Indian National Congress (28 Dec 1885):</b> Founded by retired ICS officer <b>A. O. Hume</b> at Gokuldas Tejpal Sanskrit College, <b>Bombay</b> (72 delegates). "
            "<b>First President (TRE 3.0 Q63):</b> <b>W. C. Bonnerjee</b>. Viceroy at founding: <b>Lord Dufferin</b> ('microscopic minority').</div>"
            + _tbl(
                ["Early INC Milestone", "Year &amp; Place", "President / Significance", "Priority"],
                [
                    ["<b>1st INC Session</b>", "1885, Bombay", "<b>W. C. Bonnerjee</b> (First President)", pcluster()],
                    ["<b>2nd &amp; 3rd Sessions</b>", "1886 Calcutta / 1887 Madras", "<b>Dadabhai Naoroji</b> (1st Parsi) / <b>Badruddin Tyabji</b> (1st Muslim)", pcluster()],
                    ["<b>4th &amp; 1st Woman</b>", "1888 Allahabad / 1917 Calcutta", "<b>George Yule</b> (1st English) / <b>Annie Besant</b> (1925: Sarojini Naidu)", pcluster()],
                    ["<b>Bankipur &amp; Gaya (Bihar)</b>", "1912 Patna / 1922 Gaya", "<b>R. N. Mudholkar</b> (27th) / <b>C. R. Das</b> (37th, led to Swaraj Party)", pcluster()],
                ],
                ["22%", "22%", "40%", "16%"],
            ),
            sub="Important INC Sessions (Including Bihar Sessions 1912 & 1922)",
            syl=True,
        )
        + ncard(
            "3.2 Moderates, Extremists & Economic Drain Theory",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-teal'><h3>Grand Old Man &amp; Drain Theory (TRE 2.0 Q69, TRE 3.0 Q64)</h3>"
            "<ul class='pts'>"
            "<li><b>Dadabhai Naoroji:</b> Known as <b>'Grand Old Man of India'</b> &amp; <b>'India's Unofficial Ambassador to England'</b>.</li>"
            "<li>First Indian MP in British House of Commons (1892, Finsbury Central).</li>"
            "<li>Book: <i>Poverty and Un-British Rule in India</i> (1901) propounded <b>Drain of Wealth Theory</b>.</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Moderates vs Extremists (Lal-Bal-Pal)</h3>"
            "<ul class='pts'>"
            "<li><b>Moderates (1885-1905):</b> Naoroji, Gopal Krishna Gokhale (Gandhi's guru, Servants of India Society 1905), S. N. Banerjee &mdash; 3P policy (Prayers, Petitions, Protests).</li>"
            "<li><b>Extremists:</b> Lala Lajpat Rai, Bal Gangadhar Tilak ('Swaraj is my birthright'), Bipin Chandra Pal, Aurobindo Ghosh.</li>"
            "</ul></div></div>",
            sub="Economic Critique of British Rule & Ideological Split",
            syl=True,
        )
    )

    m4_html = (
        ncard(
            "4.1 Bengal Partition (1905), Swadeshi & Divide-and-Rule",
            "MIMP",
            "<div class='ex-box'><b>Exact TRE Dates &amp; Strategy (TRE 2.0 Q64 &amp; Q66):</b> Lord Curzon announced Partition of Bengal on 20 July 1905 and enforced it on "
            "<b>16 October 1905</b> (observed as Mourning Day &amp; Rakhi Bandhan). The British sustained rule via <b>Policy of Divide and Rule</b> (Partition, Muslim League 1906, Separate Electorates 1909).</div>"
            "<ul class='pts'>"
            "<li><b>Swadeshi &amp; Boycott Movement (1905-08):</b> Launched at Town Hall Calcutta (7 Aug 1905) before Gandhi's return (TRE 3.0 Q65 check!); Tagore wrote <i>Amar Sonar Bangla</i>.</li>"
            "<li><b>1907 Surat Split:</b> Moderates (Rash Behari Ghosh) vs Extremists over Swadeshi scope &amp; President; Partition annulled in <b>1911 Delhi Darbar</b> (Capital shifted to Delhi; Bihar-Odisha carved out in 1912).</li>"
            "</ul>",
            sub="Partition of Bengal, Swadeshi Mobilization & 1911 Annulment",
            syl=True,
        )
        + ncard(
            "4.2 Lucknow Pact (1916) & Home Rule Movement",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-blue'><h3>Lucknow Pact (1916)</h3>"
            "<ul class='pts'>"
            "<li>Presided by <b>A. C. Mazumdar</b>: reunited Moderates &amp; Extremists + Congress-Muslim League joint demand.</li>"
            "<li>Also marked Raj Kumar Shukla's appeal to Gandhiji for Champaran indigo farmers.</li>"
            "</ul></div>"
            "<div class='box box-teal'><h3>Home Rule Movement (1916, TRE 3.0 Q67)</h3>"
            "<ul class='pts'>"
            "<li><b>Tilak League (April 1916):</b> Belgaum HQ (Maharashtra, Berar).</li>"
            "<li><b>Annie Besant League (Sept 1916):</b> Adyar, Madras (All-India; active members included <b>Sarojini Naidu</b>, Nehru, Jinnah).</li>"
            "</ul></div></div>",
            sub="Reunion of Nationalism & Self-Government Leagues",
            syl=True,
        )
    )

    m5_html = (
        ncard(
            "5.1 Revolutionary Organizations in India & Abroad",
            "MIMP",
            _tbl(
                ["Group / Event", "Year &amp; Place", "Founder / Key Revolutionaries &amp; TRE Note", "Priority"],
                [
                    ["<b>Abhinav Bharat</b>", "1904 Pune / London", "<b>Vinayak Damodar Savarkar</b> (evolved from Mitra Mela, TRE 1.0 Q35)", pcluster()],
                    ["<b>Anushilan Samiti (Patna)</b>", "1913 Patna (1902 Cal)", "<b>Sachindra Nath Sanyal</b> in Patna (TRE 1.0 Q40); P. Mitra in Calcutta", pcluster()],
                    ["<b>Ghadar Party</b>", "1913 San Francisco (<b>USA</b>)", "<b>Lala Har Dayal</b> &amp; Sohan Singh Bhakna (TRE 1.0 Q36)", pcluster()],
                    ["<b>HRA / HSRA</b>", "1924 Kanpur / 1928 Delhi", "Bismil/Sanyal (Kakori 1925) &rarr; Bhagat Singh, Chandrashekhar Azad", pcluster()],
                    ["<b>Chittagong Armoury</b>", "April 1930 Bengal", "<b>Surya Sen ('Masterda')</b>, Pritilata Waddedar, Kalpana Datta", pcluster()],
                ],
                ["20%", "21%", "43%", "16%"],
            ),
            sub="Militant Nationalism Across Bengal, Bihar, Punjab & Overseas",
            syl=True,
        )
        + ncard(
            "5.2 Peasant & Tribal Uprisings (Sannyasi, Santhal & Birsa Munda)",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>Sannyasi, Indigo &amp; Santhal</h3>"
            "<ul class='pts'>"
            "<li><b>Sannyasi Revolt (1763-1800, Bengal):</b> Mentioned in <i>Anandamath</i> (TRE 1.0 Q34).</li>"
            "<li><b>Santhal Hul (1855-56):</b> <b>Sidhu, Kanhu</b>, Chand, Bhairav at Bhagnadihi (Damin-i-Koh).</li>"
            "<li><b>Indigo Revolt (1859-60):</b> Dinabandhu Mitra's play <i>Nil Darpan</i>.</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Birsa Munda Ulgulan (1899-1900)</h3>"
            "<ul class='pts'>"
            "<li>Known as <i>Dharti Aba</i>; against British land alienation (Khuntkatti) &amp; Dikus; led to Chotanagpur Tenancy Act 1908.</li>"
            "<li><b>TRE 1.0 Q37 Trap:</b> Official key marked <b>(E) None of the above</b> for Commander-in-Chief options (Gaya Munda was key lieutenant).</li>"
            "</ul></div></div>",
            sub="Early Anti-Colonial & Tribal Resistance Movements",
            syl=True,
        )
    )

    m6_html = (
        ncard(
            "6.1 Champaran (1917), Rowlatt & Jallianwala Bagh (1919)",
            "MIMP",
            "<div class='svg-box'>" + svg_history_timeline() + "</div>"
            + "<ul class='pts'>"
            "<li><b>Champaran Satyagraha (1917, First Civil Disobedience):</b> Invited by <b>Raj Kumar Shukla</b> against <b>Tinkathia system (3/20 indigo)</b>; supported by <b>Dr. Rajendra Prasad (TRE 3.0 Q53)</b>, Mazharul Haq, Anugrah Narayan Sinha.</li>"
            "<li><b>1918:</b> Ahmedabad Mill Strike (First Hunger Strike) &amp; Kheda Satyagraha (First Non-Cooperation, with Vallabhbhai Patel).</li>"
            "<li><b>Rowlatt Act &amp; Jallianwala Bagh (13 April 1919):</b> 'No Dalil, No Vakil, No Appeal'; General Dyer fired at Amritsar under Viceroy <b>Lord Chelmsford (TRE 3.0 Q62)</b>; Tagore returned Knighthood.</li>"
            "</ul>",
            sub="Gandhi Early Satyagrahas & 1919 Watershed Timeline",
            syl=True,
        )
        + ncard(
            "6.2 Non-Cooperation (1920), Bardoli (1928) & Civil Disobedience",
            "MIMP",
            _tbl(
                ["Movement / Session", "Year &amp; Leader", "Key Events &amp; TRE Verification", "Priority"],
                [
                    ["<b>Non-Cooperation (NCM)</b>", "1920-22, <b>M. K. Gandhi</b>", "Khilafat unity; withdrawn after Chauri Chaura (4/5 Feb 1922); <b>TRE 3.0 Q65</b>", pcluster()],
                    ["<b>Bardoli Satyagraha</b>", "1928, <b>Vallabhbhai Patel</b>", "Against 22% tax hike; women gave title <b>'Sardar' (TRE 3.0 Q66)</b>", pcluster()],
                    ["<b>Lahore INC &amp; Dandi</b>", "Dec 1929 / Mar-Apr 1930", "J. L. Nehru 'Purna Swaraj' (26 Jan); Salt March Sabarmati to Dandi (12 Mar-6 Apr)", pcluster()],
                    ["<b>Gandhi-Irwin &amp; Poona</b>", "Mar 1931 / Sept 1932", "2nd RTC participation; Ambedkar-Gandhi depressed classes seats pact", pcluster()],
                ],
                ["21%", "22%", "41%", "16%"],
            ),
            sub="Mass Gandhian Movements, Swaraj & Salt Satyagraha",
            syl=True,
        )
    )

    m7_html = (
        ncard(
            "7.1 Constitutional Acts (1909/19/35) & Quit India (1942)",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>GOI Acts &amp; Cripps Mission</h3>"
            "<ul class='pts'>"
            "<li><b>1909 Morley-Minto:</b> Separate electorates (communal voting).</li>"
            "<li><b>1919 Montagu-Chelmsford:</b> Provincial Dyarchy + Bicameral Centre.</li>"
            "<li><b>GOI Act 1935:</b> Provincial Autonomy; All-India Federation; Federal Court. J. L. Nehru called it a <b>'Charter of Slavery'</b> (<b>TRE 2.0 Q70 Trap:</b> Nehru not in options &rarr; official key <b>(E)</b>!).</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Quit India Resolution (TRE 2.0 Q65)</h3>"
            "<ul class='pts'>"
            "<li>Adopted by AICC at Gowalia Tank, Bombay on <b>8 August 1942</b> ('Do or Die' mantra).</li>"
            "<li><b>9 August 1942:</b> Operation Zero Hour arrested top leaders; underground radio run by Usha Mehta; parallel governments at Ballia, Tamluk, Satara.</li>"
            "</ul></div></div>",
            sub="British Constitutional Reforms & August Kranti 1942",
            syl=True,
        )
        + ncard(
            "7.2 Subhas Chandra Bose (INA), Cabinet Mission & Independence",
            "MIMP",
            "<ul class='pts'>"
            "<li><b>Subhas Chandra Bose:</b> Forward Bloc (1939); took charge of <b>Azad Hind Fauj (INA)</b> in Singapore (1943, originally formed by Mohan Singh / Rash Behari Bose); slogans 'Delhi Chalo', 'Give me blood...'.</li>"
            "<li><b>Cabinet Mission (1946):</b> Pethick-Lawrence, Stafford Cripps, A. V. Alexander &rarr; formed <b>Constituent Assembly &amp; Interim Government</b>.</li>"
            "<li><b>Mountbatten Plan (3 June 1947) &amp; Indian Independence Act (18 July 1947):</b> India &amp; Pakistan created on 15 Aug 1947.</li>"
            "</ul>",
            sub="INA Struggle, Cabinet Mission & 1947 Transfer of Power",
            syl=True,
        )
    )

    m8_html = (
        ncard(
            "8.1 Bihar Freedom Orgs: BPCC (1908), Anushilan & Socialist Party",
            "MIMP",
            _tbl(
                ["Bihar Org / Event", "Year &amp; Founders", "Exam Verification (Repeated Across TRE 1-3)", "Priority"],
                [
                    ["<b>Bihar Provincial Congress (BPCC)</b>", "<b>1908, Patna HQ</b>", "TRE 1.0 Q39: 1st Conference under Ali Imam / Hasan Imam", pcluster()],
                    ["<b>Patna Anushilan Samiti</b>", "<b>1913, Sachindra Nath Sanyal</b>", "TRE 1.0 Q40: Active among B. N. College students", pcluster()],
                    ["<b>Bihar Socialist Party</b>", "<b>1931</b>, Phulan Prasad Varma &amp; <b>J. P. Narayan</b>", "TRE 1.0 Q38 (also CSP 1934 at Patna under Narendra Dev &amp; JP)", pcluster()],
                    ["<b>Azad Dasta (1942)</b>", "Jayaprakash Narayan (Nepal Terai)", "Trained guerrilla youth during Quit India after Hazaribagh jail escape", pcluster()],
                ],
                ["24%", "29%", "31%", "16%"],
            ),
            sub="Top BPSC Bihar-Specific History Questions (12 Repeated Leaders/Events!)",
            syl=True,
        )
        + ncard(
            "8.2 Swami Sahajanand Saraswati, Kisan Sabha & Bihar Heroes",
            "MIMP",
            "<div class='ex-box'><b>All India Kisan Sabha (AIKS, TRE 3.0 Q68):</b> Swami Sahajanand Saraswati formed the <b>Bihar Provincial Kisan Sabha (1929, Sonepur)</b> "
            "and became the <b>First President of AIKS (1936, Lucknow)</b> (General Secretary: N. G. Ranga).</div>"
            "<ul class='pts'>"
            "<li><b>1942 Patna Secretariat Firing (11 Aug 1942):</b> 7 brave students martyred hoisting the Tricolour (W. G. Archer ordered firing).</li>"
            "<li><b>Other Bihar Pillars:</b> Maulana Mazharul Haq (Sadaqat Ashram, <i>The Motherland</i>), Sri Krishna Sinha (First Bihar CM, 'Bihar Kesari'), Dr. Anugrah Narayan Sinha ('Bihar Vibhuti'), Karpoori Thakur ('Jan Nayak').</li>"
            "</ul>",
            sub="Peasant Movements & Prominent Bihar Freedom Leaders",
            syl=True,
        )
    )

    m9_html = (
        ncard(
            "9.1 Solved TRE 1.0-3.0 INM PYQs (Verified Key Selection)",
            "MIMP",
            mcq_block_notes([
                ("MIMP", "TRE1", "Renaissance", "Who is called the Prophet of New India?", ["Raja Ram Mohan Roy", "Dayananda Saraswati", "Dadabhai Naoroji", "More than one of the above", "None of the above"], 0, "Rammohan Roy pioneered modern social & educational reform."),
                ("MIMP", "TRE1", "Literature", "Which revolt is mentioned in Anandamath of Bankim Chandra?", ["Sannyasi", "Santhal", "Indigo", "More than one of the above", "None of the above"], 0, "Anandamath (1882) depicts the Sannyasi Rebellion of Bengal."),
                ("MIMP", "TRE1", "Revolutionary", "Where was the Ghadar Party established?", ["France", "Germany", "United States of America", "More than one of the above", "None of the above"], 2, "Founded at San Francisco (USA) in 1913 by Lala Har Dayal."),
                ("MIMP", "TRE1", "Bihar History", "Who formed the Bihar Socialist Party?", ["Phulan Chand &amp; Rajendra Prasad", "Phulan Prasad Varma &amp; Jayaprakash Narayan", "Raj Kumar Shukla &amp; Agnivesh", "More than one of the above", "None of the above"], 1, "Formed in 1931 by Phulan Prasad Varma and J. P. Narayan."),
                ("MIMP", "TRE1", "Bihar History", "In which year was Bihar Provincial Congress Committee formed at Patna?", ["1908", "1910", "1906", "More than one of the above", "None of the above"], 0, "BPCC formed in 1908 with Patna as headquarters."),
                ("MIMP", "TRE1", "Bihar History", "Who established a branch of Anushilan Samiti in Patna in 1913?", ["Ramananda Sinha", "Satish Jha", "Sachindra Nath Sanyal", "More than one of the above", "None of the above"], 2, "Sachindra Nath Sanyal founded the Patna branch in 1913."),
                ("MIMP", "TRE2", "1857 Bihar", "Who led the Revolt of 1857 in Patna, Ara and Shahabad?", ["Raj Kumar Shukla", "Namdar Khan", "Kunwar Singh", "More than one of the above", "None of the above"], 2, "Babu Kunwar Singh of Jagdishpur led Bihar in 1857."),
                ("MIMP", "TRE2", "1905", "The Partition of Bengal was made effective on:", ["14 October, 1905", "15 October, 1905", "16 October, 1905", "More than one of the above", "None of the above"], 2, "Curzon partition took effect on 16 October 1905."),
                ("MIMP", "TRE2", "1942", "Quit India Resolution was adopted by Congress in Bombay on:", ["7 August, 1942", "8 August, 1942", "9 August, 1942", "More than one of the above", "None of the above"], 1, "Adopted 8 Aug 1942 at Gowalia Tank; arrests began early 9 Aug."),
                ("MIMP", "TRE2", "Acts", "Queen Victoria Proclamation was issued on:", ["1 November, 1857", "27 March, 1858", "1 November, 1858", "More than one of the above", "None of the above"], 2, "Read by Lord Canning at Allahabad on 1 November 1858."),
                ("MIMP", "TRE2", "Reform", "Correct statements: (A) Rammohan Roy pioneer of modern ed. (B) Dayanand India for Indians (C) Vivekananda at Chicago:", ["A only", "B only", "C only", "More than one of the above", "None of the above"], 3, "All three statements A, B, and C are historically correct -> (D)."),
                ("MIMP", "TRE2", "1935 Act", "Who described the Government of India Act 1935 as Charter of Slavery?", ["Mahatma Gandhi", "Subhas Chandra Bose", "Maulana Hasrat Mohani", "More than one of the above", "None of the above"], 4, "Attributed to Jawaharlal Nehru (not listed) -> Final Key (E)."),
                ("MIMP", "TRE3", "Gandhian", "Who supported Gandhiji in Champaran Satyagraha in 1917?", ["Birsa Munda", "Rajendra Prasad", "Satya Narayan Sinha", "More than one of the above", "None of the above"], 1, "Dr. Rajendra Prasad accompanied Gandhiji during 1917 Champaran."),
                ("MIMP", "TRE3", "1919", "Viceroy of India during Jallianwala Bagh massacre?", ["Lord Curzon", "Lord Chelmsford", "Lord Irwin", "More than one of the above", "None of the above"], 1, "Lord Chelmsford was Viceroy (1916-1921) on 13 April 1919."),
                ("MIMP", "TRE3", "INC", "The first President of the Indian National Congress was:", ["Dadabhai Naoroji", "W. C. Bonnerjee", "Badruddin Tyabji", "More than one of the above", "None of the above"], 1, "W. C. Bonnerjee presided at Bombay (1885)."),
                ("MIMP", "TRE3", "Peasant", "All India Kisan Sabha (AIKS) founded in 1936 under leadership of:", ["Dr. Rajendra Prasad", "Jai Prakash Narayan", "Swami Sahajanand Saraswati", "More than one of the above", "None of the above"], 2, "Swami Sahajanand Saraswati served as AIKS first president."),
            ], start_q=1),
            sub="16 High-Frequency Verified TRE 1.0, 2.0 & 3.0 Questions (Complete 24 in General_Studies_PYQ.pdf)",
            syl=True,
        )
        + ncard(
            "9.2 Chronology & Bihar Freedom Mock Bank [PRACTICE]",
            "IMP",
            mcq_block_notes([
                ("MIMP", "PRAC", "Bihar 1922", "Who presided over the 1922 Gaya Session of the Indian National Congress?", ["W. C. Bonnerjee", "C. R. Das", "Maulana Azad", "More than one of the above", "None of the above"], 1, "Deshbandhu Chittaranjan Das presided at Gaya (1922) before forming Swaraj Party."),
                ("IMP", "PRAC", "Dandi", "Gandhiji started the Dandi Salt March on which date in 1930?", ["12 March 1930", "6 April 1930", "26 January 1930", "More than one of the above", "None of the above"], 0, "Started 12 March 1930 from Sabarmati Ashram; broke salt law 6 April 1930."),
                ("IMP", "PRAC", "Women", "Who was the first Indian woman President of the Indian National Congress?", ["Annie Besant", "Sarojini Naidu", "Sucheta Kripalani", "More than one of the above", "None of the above"], 1, "Sarojini Naidu (1925 Kanpur); Annie Besant (1917) was first woman overall."),
                ("IMP", "PRAC", "1942", "Who organized Azad Dasta in Nepal Terai during the Quit India Movement?", ["Kunwar Singh", "Jayaprakash Narayan", "Anugrah Narayan Sinha", "More than one of the above", "None of the above"], 1, "Jayaprakash Narayan escaped Hazaribagh Jail and formed Azad Dasta."),
            ], start_q=17),
            sub="Original 5-Option Chronology & Bihar History Drill [PRACTICE]",
            syl=False,
        )
    )

    return {
        "folder": "3.Indian_National_Movement",
        "out_name": "History_INM_Notes.pdf",
        "subject_tag": "INDIAN NATIONAL MOVEMENT",
        "priority_label": "PART II #3 • 8/40 CORE Qs (20%)",
        "title": "Indian National Movement & Bihar Freedom History",
        "subtitle": "1857 Revolt, Reformers, INC Sessions, Swadeshi, Revolutionaries, Gandhian Era, Quit India, Bihar Leaders & TRE PYQs",
        "summary_title": "Consolidated BPSC TRE 4.0 Part-II Freedom History Resource",
        "summary_body": (
            "Covers SCERT/NCERT Modern India (1857-1947) with heavy emphasis on Bihar Freedom Struggles "
            "(12 repeated items across 24 TRE 1.0-3.0 PYQs!). Includes Freedom Timeline SVG, dates, slogans, acts, and official TRE keys."
        ),
        "footer_subject": "Indian National Movement (Part II)",
        "modules": [
            {"ch": 1, "title": "01. Revolt of 1857, Kunwar Singh & Crown Act", "banner_sub": "Centres, Leaders, Jagdishpur Campaign & Queen Proclamation (1 Nov 1858)", "prio": "MIMP", "col": "left",
             "topics": [("1.1 Causes, Centres & Leaders of 1857 Revolt", ["Mangal Pandey", "Major Centres"]),
                        ("1.2 Kunwar Singh in Bihar & 1858 Queen Proclamation", ["Jagdishpur 1857", "Canning 1858"])], "html": m1_html},
            {"ch": 2, "title": "02. Socio-Religious Reforms & Awakening", "banner_sub": "Rammohan Roy, Dayananda, Vivekananda, Anandamath & Social Acts", "prio": "MIMP", "col": "left",
             "topics": [("2.1 Brahmo Samaj, Arya Samaj & Ramakrishna Mission", ["Prophet New India", "1893 Chicago"]),
                        ("2.2 Reformers, Books, Newspapers & Women Pioneers", ["Anandamath", "Press Acts"])], "html": m2_html},
            {"ch": 3, "title": "03. Early Nationalism, INC & Drain Theory", "banner_sub": "1885 Bombay Session, Bankipur/Gaya & Dadabhai Naoroji", "prio": "MIMP", "col": "left",
             "topics": [("3.1 Pre-Congress Bodies & 1885 INC Foundation", ["W.C. Bonnerjee", "Bihar INC 1912/22"]),
                        ("3.2 Moderates, Extremists & Economic Drain Theory", ["Grand Old Man", "Lal-Bal-Pal"])], "html": m3_html},
            {"ch": 4, "title": "04. Bengal Partition, Swadeshi & Home Rule", "banner_sub": "16 Oct 1905 Partition, Divide & Rule, Surat 1907 & 1916 Leagues", "prio": "MIMP", "col": "left",
             "topics": [("4.1 Bengal Partition (1905), Swadeshi & Divide-and-Rule", ["16 Oct 1905", "1911 Delhi"]),
                        ("4.2 Lucknow Pact (1916) & Home Rule Movement", ["Tilak & Besant", "Sarojini Naidu"])], "html": m4_html},
            {"ch": 5, "title": "05. Revolutionaries & Tribal Uprisings", "banner_sub": "Abhinav Bharat, Patna Anushilan, Ghadar, Santhal & Birsa Munda", "prio": "MIMP", "col": "left",
             "topics": [("5.1 Revolutionary Organizations in India & Abroad", ["Savarkar/USA", "Sanyal Patna"]),
                        ("5.2 Peasant & Tribal Uprisings", ["Sannyasi/Santhal", "Birsa Ulgulan"])], "html": m5_html},
            {"ch": 6, "title": "06. Gandhian Era & Mass Satyagrahas (SVG)", "banner_sub": "Champaran 1917, Jallianwala 1919, NCM 1920, Bardoli 1928 & Dandi 1930", "prio": "MIMP", "col": "right",
             "topics": [("6.1 Champaran (1917), Rowlatt & Jallianwala Bagh (1919)", ["Rajendra Prasad", "Chelmsford"]),
                        ("6.2 Non-Cooperation (1920), Bardoli (1928) & Civil", ["Sardar Patel", "Salt March"])], "html": m6_html},
            {"ch": 7, "title": "07. Constitutional Acts, Quit India & INA", "banner_sub": "GOI 1935 Trap, 8 Aug 1942 Resolution, Subhas Bose & Independence", "prio": "MIMP", "col": "right",
             "topics": [("7.1 Constitutional Acts (1909/19/35) & Quit India", ["8 Aug 1942", "1935 Act Trap"]),
                        ("7.2 Subhas Chandra Bose (INA), Cabinet Mission", ["Azad Hind Fauj", "1947 Act"])], "html": m7_html},
            {"ch": 8, "title": "08. Bihar Freedom Organizations & Kisan Sabhas", "banner_sub": "BPCC 1908, Bihar Socialist 1931, Sahajanand AIKS 1936 & Azad Dasta", "prio": "MIMP", "col": "right",
             "topics": [("8.1 Bihar Freedom Orgs: BPCC (1908), Anushilan & Socialist", ["BPCC 1908", "JP Narayan"]),
                        ("8.2 Swami Sahajanand Saraswati, Kisan Sabha & Bihar", ["AIKS 1936", "7 Martyrs 1942"])], "html": m8_html},
            {"ch": 9, "title": "09. Verified TRE 1.0-3.0 History PYQs & Mock Bank", "banner_sub": "Solved Official TRE History Questions (2023-24) & Bihar Drills", "prio": "MIMP", "col": "right",
             "topics": [("9.1 Solved TRE 1.0-3.0 INM PYQs (Verified Key", ["TRE 1.0-3.0", "Exact Dates"]),
                        ("9.2 Chronology & Bihar Freedom Mock Bank", ["Practice Set", "5-Option Keys"])], "html": m9_html},
        ],
    }


def build_history_cheat_spec() -> dict:
    return {
        "out_pdf": os.path.join(PART2_ROOT, "3.Indian_National_Movement", "History_INM_Cheat.pdf"),
        "subject": "Indian National Movement (Part II #3)",
        "priority_label": "MIMP • 8/40 Qs (20%) • 5-8P REVISION",
        "title": "Indian National Movement — Complete Quick-Revision Cheat Book",
        "subtitle": "1857 to 1947 Chronology, Reformers, INC Sessions, Revolutionaries, Gandhian Era, Bihar Leaders & TRE Keys",
        "sections": [
            ("1. Revolt of 1857 Centres & Suppression [MIMP]", "1. 1857 Revolt", "MIMP",
             card("Major Uprising Centres, Bihar Hero Kunwar Singh &amp; 1858 Crown Transfer", "MIMP",
                  _tbl(
                      ["Centre of 1857", "Indian Leader(s)", "British Suppressor", "Verified Exam Highlight", "Priority"],
                      [
                          ["<b>Delhi / Meerut</b>", "Bahadur Shah II &amp; Bakht Khan", "Nicholson &amp; Hudson", "Meerut 10 May 1857 spark (Mangal Pandey 29 Mar)", pcluster()],
                          ["<b>Kanpur / Lucknow</b>", "Nana Saheb, Tantia Tope / Hazrat Mahal", "Colin Campbell", "Begum Hazrat Mahal fought for son Birjis Qadr", pcluster()],
                          ["<b>Jhansi &amp; Gwalior</b>", "Rani Lakshmibai &amp; Tantia Tope", "Hugh Rose", "Rose called Rani 'best &amp; bravest leader'", pcluster()],
                          ["<b>Ara / Jagdishpur</b>", "<b>Babu Kunwar Singh</b> (Amar Singh later)", "William Taylor &amp; Eyre", "<b>TRE 2.0 Q63:</b> Led Patna-Ara-Shahabad at 80", pcluster()],
                      ],
                      ["19%", "26%", "19%", "20%", "16%"],
                  )
                  + "<div class='ex-box'><b>Queen Victoria Proclamation (TRE 2.0 Q67):</b> Issued on <b>1 November 1858</b> at Allahabad by <b>Lord Canning</b> (1st Viceroy), ending East India Company rule.</div>")),
            ("2. Socio-Religious Reformers & Literature [MIMP]", "2. Reformers", "MIMP",
             card("19th-Century Awakening, Landmark Books &amp; Press Acts", "MIMP",
                  _tbl(
                      ["Organization / Book", "Founder / Author &amp; Year", "TRE Exam Highlight", "Priority"],
                      [
                          ["<b>Brahmo Samaj</b>", "Raja Ram Mohan Roy (1828, Cal)", "<b>'Prophet of New India' (TRE 1.0 Q33)</b>; Sati ban 1829", pcluster()],
                          ["<b>Arya Samaj</b>", "Swami Dayananda (1875, Bombay)", "<b>'India for Indians' (TRE 2.0 Q68)</b>; Go Back to Vedas", pcluster()],
                          ["<b>RK Mission / Chicago</b>", "Swami Vivekananda (1897 / 1893)", "Spoke at <b>Parliament of World Religions 1893 (TRE 2.0 Q68)</b>", pcluster()],
                          ["<b>Anandamath (1882)</b>", "Bankim Chandra Chattopadhyay", "Depicts <b>Sannyasi Rebellion (TRE 1.0 Q34)</b>; Vande Mataram", pcluster()],
                          ["<b>Satyashodhak Samaj</b>", "Jyotirao Phule (1873, Pune)", "Book <i>Gulamgiri</i>; anti-caste girls education", pcluster()],
                      ],
                      ["21%", "25%", "38%", "16%"],
                  )
                  + "<ul class='pts'><li><b>Press &amp; Reforms:</b> Vernacular Press Act 1878 (Lytton, repealed by Ripon 1882); Widow Remarriage Act 1856 (Vidyasagar); Ilbert Bill 1883 (Ripon).</li></ul>")),
            ("3. Early INC Sessions & Drain Theory [MIMP]", "3. Early INC", "MIMP",
             card("1885 Foundation, Bihar Sessions &amp; Grand Old Man", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Landmark INC Presidents</h3><ul class='pts'>"
                  "<li><b>1885 Bombay (1st):</b> A. O. Hume founded; <b>Pres: W. C. Bonnerjee (TRE 3.0 Q63)</b>.</li>"
                  "<li><b>1886 Cal / 1887 Mad:</b> Dadabhai Naoroji (1st Parsi) / Badruddin Tyabji (1st Muslim).</li>"
                  "<li><b>1888 All / 1917 Cal / 1925 Kan:</b> George Yule (1st Eng.) / Annie Besant (1st Woman) / Sarojini Naidu (1st Ind. Woman).</li>"
                  "<li><b>Bihar Sessions:</b> 1912 Bankipur (Mudholkar) &amp; 1922 Gaya (C. R. Das).</li></ul></div>"
                  "<div class='box box-teal'><h3>Moderates, Extremists &amp; Naoroji</h3><ul class='pts'>"
                  "<li><b>Dadabhai Naoroji (TRE 2.0/3.0):</b> <b>'Grand Old Man'</b> &amp; <b>'Unofficial Ambassador to England'</b>; Drain of Wealth Theory.</li>"
                  "<li><b>Moderates:</b> Gokhale (Gandhi Guru), S. N. Banerjee &mdash; 3Ps (Prayer, Petition, Protest).</li>"
                  "<li><b>Extremists (Lal-Bal-Pal):</b> Tilak ('Swaraj is my birthright', <i>Kesari</i>), Lala Lajpat Rai, B. C. Pal.</li></ul></div></div>")),
            ("4. Bengal Partition (1905) & Home Rule [MIMP]", "4. 1905-1916", "MIMP",
             card("Partition Date, Swadeshi, Surat Split &amp; 1916 Leagues", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>1905-1911 Events</h3><ul class='pts'>"
                  "<li><b>Bengal Partition (TRE 2.0 Q64):</b> Effective <b>16 October 1905</b> (Lord Curzon) as <b>Divide &amp; Rule (Q66)</b>.</li>"
                  "<li><b>Swadeshi Movement:</b> Started 1905 (before Gandhi, <b>TRE 3.0 Q65</b> check!); Annulled <b>1911 Delhi Darbar</b>.</li>"
                  "<li><b>1907 Surat Split:</b> Moderates vs Extremists; Muslim League founded Dec 1906 (Dacca).</li></ul></div>"
                  "<div class='box box-amber'><h3>1916 Reunion &amp; Home Rule</h3><ul class='pts'>"
                  "<li><b>Lucknow Pact (1916):</b> A. C. Mazumdar reunited INC factions + Muslim League.</li>"
                  "<li><b>Home Rule Movement (TRE 3.0 Q67):</b> Tilak (Apr 1916, Belgaum) &amp; Annie Besant (Sep 1916, Adyar); <b>Sarojini Naidu</b> also joined.</li></ul></div></div>")),
            ("5. Revolutionary & Tribal Movements [MIMP]", "5. Revolution", "MIMP",
             card("Secret Societies, Ghadar &amp; Tribal/Peasant Revolts", "MIMP",
                  _tbl(
                      ["Org / Uprising", "Year &amp; Place", "Founder / Key Fact (TRE Verified)", "Priority"],
                      [
                          ["<b>Abhinav Bharat</b>", "1904 Pune &rarr; London", "<b>V. D. Savarkar</b> (TRE 1.0 Q35)", pcluster()],
                          ["<b>Anushilan Samiti (Patna)</b>", "1913 Patna", "<b>Sachindra Nath Sanyal</b> (TRE 1.0 Q40)", pcluster()],
                          ["<b>Ghadar Party</b>", "1913 San Francisco (<b>USA</b>)", "<b>Lala Har Dayal</b> &amp; Sohan Singh Bhakna (TRE 1.0 Q36)", pcluster()],
                          ["<b>HRA / HSRA &amp; Chittagong</b>", "1924/1928 / 1930", "Bismil (Kakori 1925); Bhagat Singh &amp; Azad; Surya Sen", pcluster()],
                          ["<b>Birsa Munda / Santhal</b>", "1899-1900 / 1855-56", "Birsa Ulgulan (TRE 1.0 Q37 C-in-C &rarr; <b>(E) None</b>); Sidhu-Kanhu", pcluster()],
                      ],
                      ["24%", "20%", "40%", "16%"],
                  ))),
            ("6. Gandhian Era: 1917 to 1942 Timeline [MIMP]", "6. Gandhi Era", "MIMP",
             card("Visual Freedom Chronology, Champaran &amp; Mass Struggles", "MIMP",
                  "<div class='svg-box'>" + svg_history_timeline() + "</div>"
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Early Satyagrahas &amp; 1919</h3><ul class='pts'>"
                  "<li><b>Champaran (1917, TRE 3.0 Q53):</b> Invited by Raj Kumar Shukla vs Tinkathia (3/20); supported by <b>Dr. Rajendra Prasad</b>.</li>"
                  "<li><b>1918:</b> Ahmedabad Mill (1st Hunger Strike) &amp; Kheda (Patel).</li>"
                  "<li><b>Jallianwala Bagh (13 Apr 1919):</b> Viceroy <b>Lord Chelmsford (TRE 3.0 Q62)</b>; Gen Dyer fired.</li></ul></div>"
                  "<div class='box box-teal'><h3>NCM, Bardoli &amp; Civil Disob.</h3><ul class='pts'>"
                  "<li><b>NCM (1920-22):</b> Launched by Gandhi (<b>TRE 3.0 Q65</b>); ended after Chauri Chaura.</li>"
                  "<li><b>Bardoli (1928, TRE 3.0 Q66):</b> Led by <b>Vallabhbhai Patel</b> ('Sardar' title).</li>"
                  "<li><b>Dandi March (12 Mar - 6 Apr 1930):</b> Salt Law broken after 1929 Lahore Purna Swaraj.</li></ul></div></div>")),
            ("7. Constitutional Acts, Quit India & INA [MIMP]", "7. Acts & QIM", "MIMP",
             card("GOI Acts (1909/1919/1935), 8 Aug 1942 &amp; Subhas Bose", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>British Constitutional Milestones</h3><ul class='pts'>"
                  "<li><b>1909 Morley-Minto:</b> Communal electorates; <b>1919 Montagu-Chelmsford:</b> Provincial Dyarchy.</li>"
                  "<li><b>GOI Act 1935 (TRE 2.0 Q70):</b> Provincial Autonomy. Nehru called it <b>'Charter of Slavery'</b> (Nehru absent &rarr; Key <b>(E)</b>!).</li>"
                  "<li><b>Cabinet Mission (1946) &rarr; Mountbatten Plan (3 Jun 1947).</b></li></ul></div>"
                  "<div class='box box-amber'><h3>Quit India &amp; Azad Hind Fauj</h3><ul class='pts'>"
                  "<li><b>Quit India (TRE 2.0 Q65):</b> Adopted at Bombay on <b>8 August 1942</b> ('Do or Die'); leaders jailed 9 Aug.</li>"
                  "<li><b>Subhas Chandra Bose:</b> Forward Bloc (1939); reorganized <b>INA</b> in Singapore (1943); 'Delhi Chalo'.</li></ul></div></div>")),
            ("8. Bihar Special Freedom Struggle & Kisan Sabha [MIMP]", "8. Bihar Special", "MIMP",
             card("Most Repeated BPSC Section (12 TRE Hits!)", "MIMP",
                  _tbl(
                      ["Bihar Org / Event", "Exact Year", "Key Leader(s) &amp; TRE Reference", "Priority"],
                      [
                          ["<b>Bihar Provincial Congress (BPCC)</b>", "<b>1908</b>", "Headquarters at Patna (TRE 1.0 Q39)", pcluster()],
                          ["<b>Patna Anushilan Samiti</b>", "<b>1913</b>", "<b>Sachindra Nath Sanyal</b> (TRE 1.0 Q40)", pcluster()],
                          ["<b>Bihar Provincial Kisan Sabha</b>", "<b>1929 / 1936 AIKS</b>", "<b>Swami Sahajanand Saraswati</b> (TRE 3.0 Q68)", pcluster()],
                          ["<b>Bihar Socialist Party</b>", "<b>1931</b>", "Phulan Prasad Varma &amp; <b>J. P. Narayan</b> (TRE 1.0 Q38)", pcluster()],
                          ["<b>Azad Dasta / Patna Secretariat</b>", "<b>1942</b>", "JP Narayan (Nepal Terai) / 7 Martyr Students (11 Aug 1942)", pcluster()],
                      ],
                      ["28%", "16%", "40%", "16%"],
                  ))),
            ("9. Viceroys, Land Systems & Nationalist Press [MIMP]", "9. Viceroys & Press", "MIMP",
             card("Governor-Generals, Zamindari-Ryotwari &amp; Iconic Newspapers", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Key Viceroys &amp; Land Revenue</h3><ul class='pts'>"
                  "<li><b>Permanent Settlement (1793):</b> Cornwallis (Bengal-Bihar-Odisha zamindars); Ryotwari (Munro); Mahalwari (Mackenzie).</li>"
                  "<li><b>Dalhousie:</b> Doctrine of Lapse, Railways (1853); <b>Canning:</b> 1857-58 Crown Transfer; <b>Ripon:</b> Local Self-Govt &amp; Ilbert Bill.</li>"
                  "<li><b>Curzon:</b> 1905 Partition; <b>Chelmsford:</b> 1919 Jallianwala (TRE 3.0 Q62); <b>Mountbatten:</b> 1947.</li></ul></div>"
                  "<div class='box box-teal'><h3>Newspapers &amp; Bihar Stalwarts</h3><ul class='pts'>"
                  "<li><b>Papers:</b> <i>Young India/Harijan</i> (Gandhi), <i>Al-Hilal</i> (Azad), <i>Kesari</i> (Tilak), <i>Motherland</i> (Mazharul Haq).</li>"
                  "<li><b>Bihar Legends:</b> Sri Krishna Sinha ('Bihar Kesari', 1st CM), Anugrah Narayan ('Bihar Vibhuti'), Karpoori Thakur ('Jan Nayak'), Jagjivan Ram.</li></ul></div></div>")),
            ("10. Round Table, Cripps, Cabinet & 24-PYQ Matrix [MIMP]", "10. RTC & Keys", "MIMP",
             card("1930-47 Negotiations &amp; Verified TRE 1.0-3.0 INM 24-Question Master Key", "MIMP",
                  "<div class='fml-box'><b>1930-47 Fast Chain:</b> 1st RTC (1930, INC absent) &rarr; Gandhi-Irwin &amp; 2nd RTC (1931) &rarr; Poona Pact (1932) &rarr; Tripuri (1939 Bose) &rarr; August Offer (1940) &rarr; Cripps (1942) &rarr; Cabinet Mission (1946) &rarr; 15 Aug 1947.</div>"
                  + _tbl(
                      ["TRE Paper", "Question Topic &amp; Official Key Summary (All 24 History PYQs)", "Priority"],
                      [
                          ["<b>TRE 1.0 (Q33-Q40)</b>", "Prophet New India (<b>Rammohan</b>) | Anandamath (<b>Sannyasi</b>) | Abhinav Bharat (<b>Savarkar</b>) | Ghadar (<b>USA</b>) | Birsa C-in-C (<b>E</b>) | Bihar Socialist (<b>Phulan-JP</b>) | BPCC (<b>1908</b>) | Patna Anushilan (<b>Sanyal</b>)", pcluster()],
                          ["<b>TRE 2.0 (Q63-Q70)</b>", "1857 Bihar (<b>Kunwar Singh</b>) | Bengal Part. (<b>16 Oct 1905</b>) | QIM Adopted (<b>8 Aug 1942</b>) | British Rule (<b>Divide &amp; Rule</b>) | Victoria Proc. (<b>1 Nov 1858</b>) | Reformers (<b>D</b>) | Ambassador Eng (<b>Naoroji</b>) | 1935 Charter Slavery (<b>E</b>)", pcluster()],
                          ["<b>TRE 3.0 (Q53,62-68)</b>", "Champaran 1917 (<b>Rajendra Prasad</b>) | Jallianwala Viceroy (<b>Chelmsford</b>) | 1st INC Pres (<b>W.C. Bonnerjee</b>) | Grand Old Man (<b>Naoroji</b>) | Gandhi Starts (<b>D</b>) | Bardoli (<b>Patel</b>) | Home Rule (<b>E</b>) | AIKS 1936 (<b>Sahajanand</b>)", pcluster()],
                      ],
                      ["20%", "64%", "16%"],
                  ))),
            ("11. Simple Analogies & 5-Point History Checklist [IMP]", "11. Checklist", "IMP",
             card("Chronology Hooks &amp; Official Option-(E) Alerts", "IMP",
                  "<ol class='pts'>"
                  "<li><b>Timeline Chain:</b> 16 Oct 1905 (Bengal) &rarr; 1908 (BPCC) &rarr; 1913 (Patna Anushilan &amp; Ghadar) &rarr; 1917 (Champaran).</li>"
                  "<li><b>8 Aug vs 9 Aug 1942:</b> Quit India Resolution passed on <b>8 August</b> evening; arrests happened early morning <b>9 August</b>.</li>"
                  "<li><b>Gandhi Launch Filter:</b> Gandhi came to India in Jan 1915, so 1905 Swadeshi was NOT started by Gandhi (only NCM &amp; QIM &rarr; (D)).</li>"
                  "<li><b>Naoroji Twin Titles:</b> Remember BOTH 'Grand Old Man of India' AND 'India's Unofficial Ambassador to England'.</li>"
                  "<li><b>Spot Missing Attributee:</b> Whenever 'Charter of Slavery' or C-in-C lacks Jawaharlal Nehru / actual answer, check <b>(E) None</b>!</li>"
                  "</ol>")),
            ("12. Landmark Movements Comparison & Slogans [MIMP]", "12. Slogans/Mov", "MIMP",
             card("Famous Freedom Slogans, Founders &amp; Chronological Triads", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Most Asked Slogans &amp; Epithets</h3><ul class='pts'>"
                  "<li><b>Do or Die / Swaraj:</b> Gandhi (QIM 1942) / Tilak ('Swaraj is my birthright').</li>"
                  "<li><b>Inquilab Zindabad:</b> Hasrat Mohani coined; popularized by Bhagat Singh.</li>"
                  "<li><b>Delhi Chalo / Jai Hind:</b> Subhas Chandra Bose (INA 1943).</li>"
                  "<li><b>Simon Go Back:</b> Yusuf Meherally (coined); Lala Lajpat Rai martyred (1928).</li></ul></div>"
                  "<div class='box box-teal'><h3>Bihar Pre-1947 Milestones Summary</h3><ul class='pts'>"
                  "<li><b>1912 Separation:</b> Bihar &amp; Orissa carved out of Bengal Presidency (22 March = Bihar Diwas!).</li>"
                  "<li><b>1917 Champaran:</b> Tinkathia abolished after <b>Champaran Agrarian Act 1918</b>.</li>"
                  "<li><b>1937 1st Ministry:</b> Yunus formed interim; Sri Krishna Sinha became Premier (1937).</li></ul></div></div>")),
            ("13. Chronology Ladder (1763-1947) & Women Pioneers [MIMP]", "13. Chronology", "MIMP",
             card("Dated Freedom Ladder &amp; Iconic Women Freedom Fighters", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Pre-Gandhian &amp; Gandhian Sequence</h3><ul class='pts'>"
                  "<li><b>1763 Sannyasi</b> &rarr; <b>1828 Brahmo</b> &rarr; <b>1855 Santhal Hul</b> &rarr; <b>1857 Revolt</b> &rarr; <b>1885 INC</b>.</li>"
                  "<li><b>1905 Bengal</b> &rarr; <b>1908 BPCC</b> &rarr; <b>1913 Ghadar &amp; Patna Anushilan</b> &rarr; <b>1916 Home Rule</b>.</li>"
                  "<li><b>1917 Champaran</b> &rarr; <b>1919 Rowlatt/Jallianwala</b> &rarr; <b>1920 NCM</b> &rarr; <b>1928 Bardoli/Simon</b>.</li>"
                  "<li><b>1930 Dandi</b> &rarr; <b>1931 Bihar Socialist</b> &rarr; <b>1936 AIKS</b> &rarr; <b>1942 Quit India</b> &rarr; <b>1947</b>!</li></ul></div>"
                  "<div class='box box-amber'><h3>Women Pioneers &amp; Social Reformers</h3><ul class='pts'>"
                  "<li><b>Madam Bhikaji Cama:</b> Unfurled 1st Tricolour abroad (Stuttgart 1907).</li>"
                  "<li><b>Annie Besant / Sarojini Naidu:</b> Home Rule / Nightingale of India (1st Gov UP).</li>"
                  "<li><b>Aruna Asaf Ali / Usha Mehta:</b> Hoisted flag Gowalia Tank / Underground Radio 1942.</li>"
                  "<li><b>Dr. B. R. Ambedkar:</b> Bahishkrit Hitakarini Sabha (1924), Poona Pact (1932), <i>Annihilation of Caste</i>.</li></ul></div></div>")),
            ("14. Constitutional Acts & Landmark Books Table [IMP]", "14. Acts & Books", "IMP",
             card("British Acts (1858-1947) &amp; Must-Know Nationalist Works", "IMP",
                  _tbl(
                      ["Act / Mission (Year)", "Core Provision", "Book / Title", "Author / Reformer", "Priority"],
                      [
                          ["GOI Act 1858 / 1909", "Crown Rule / Communal Electorate", "<i>Gita Rahasya</i>", "Bal Gangadhar Tilak", pcluster()],
                          ["GOI 1919 / Simon 1927", "Dyarchy / All-White Commission", "<i>Discovery of India</i>", "Jawaharlal Nehru", pcluster()],
                          ["GOI Act 1935", "Prov. Autonomy + Federal Court", "<i>Hind Swaraj / Satyarth</i>", "M. K. Gandhi / Dayananda", pcluster()],
                          ["Cripps 42 / Cabinet 46", "Post-war Dom. / Const. Assembly", "<i>Nil Darpan / Anandamath</i>", "D. Mitra / Bankim Chandra", pcluster()],
                      ],
                      ["21%", "25%", "20%", "18%", "16%"],
                  ))),
            ("15. Top 12 Verified TRE 1.0-3.0 History Drill [MIMP]", "15. PYQ Drill", "MIMP",
             card("High-Yield Freedom Struggle Practice", "MIMP",
                  _cmcq([
                      ("MIMP", "TRE1", "Reform", "Who is called Prophet of New India?", ["Rammohan Roy", "Dayananda", "Naoroji", "More than one", "None"], 0, "Raja Ram Mohan Roy."),
                      ("MIMP", "TRE1", "Ghadar", "Where was the Ghadar Party established?", ["France", "Germany", "USA", "More than one", "None"], 2, "San Francisco (USA), 1913."),
                      ("MIMP", "TRE1", "Bihar", "Bihar Provincial Congress Committee formed at Patna in:", ["1908", "1910", "1906", "More than one", "None"], 0, "BPCC established 1908."),
                      ("MIMP", "TRE1", "Bihar", "Who formed the Bihar Socialist Party?", ["Phulan &amp; Rajendra", "Phulan Prasad &amp; JP Narayan", "Shukla &amp; Agnivesh", "More than one", "None"], 1, "1931 by Phulan Varma & JP."),
                      ("MIMP", "TRE1", "Patna", "Established branch of Anushilan Samiti in Patna (1913):", ["Ramananda", "Satish Jha", "Sachindra Nath Sanyal", "More than one", "None"], 2, "Sachindra Nath Sanyal."),
                      ("MIMP", "TRE2", "1857", "Led 1857 revolt in Patna, Ara &amp; Shahabad:", ["Raj Kumar Shukla", "Namdar Khan", "Kunwar Singh", "More than one", "None"], 2, "Babu Kunwar Singh of Jagdishpur."),
                      ("MIMP", "TRE2", "Acts", "Queen Victoria Proclamation was issued on:", ["1 Nov 1857", "27 Mar 1858", "1 Nov 1858", "More than one", "None"], 2, "Read by Canning at Allahabad (1858)."),
                      ("MIMP", "TRE2", "1942", "Quit India Resolution adopted in Bombay on:", ["7 Aug 1942", "8 Aug 1942", "9 Aug 1942", "More than one", "None"], 1, "Adopted 8 August 1942."),
                      ("MIMP", "TRE3", "Bihar", "Supported Gandhiji in Champaran Satyagraha (1917):", ["Birsa Munda", "Rajendra Prasad", "Satya Narayan", "More than one", "None"], 1, "Dr. Rajendra Prasad."),
                      ("MIMP", "TRE3", "1919", "Viceroy during Jallianwala Bagh massacre:", ["Curzon", "Chelmsford", "Irwin", "More than one", "None"], 1, "Lord Chelmsford (1916-21)."),
                      ("MIMP", "TRE3", "INC", "First President of Indian National Congress:", ["Naoroji", "W. C. Bonnerjee", "Tyabji", "More than one", "None"], 1, "W. C. Bonnerjee (1885)."),
                      ("MIMP", "TRE3", "Kisan", "AIKS founded in 1936 under leadership of:", ["Rajendra Prasad", "JP Narayan", "Sahajanand Saraswati", "More than one", "None"], 2, "Swami Sahajanand Saraswati."),
                  ]))),
        ],
    }


def main():
    os.makedirs(PART2_ROOT, exist_ok=True)
    cheats_only = "--cheats-only" in sys.argv

    if not cheats_only:
        print("=== Building Tier 1 Part II Notes PDFs (Math, Science, History INM) ===")
        r_math_n = render_gs_notes_book(build_math_notes_spec())
        print("[NOTES]", r_math_n)
        r_sci_n = render_gs_notes_book(build_science_notes_spec())
        print("[NOTES]", r_sci_n)
        r_hist_n = render_gs_notes_book(build_history_notes_spec())
        print("[NOTES]", r_hist_n)

    print("\n=== Building Tier 1 Part II Cheat PDFs (Target: 5-8 Pages) ===")
    cheat_res = render_cheat_batch(
        [build_math_cheat_spec(), build_science_cheat_spec(), build_history_cheat_spec()],
        max_workers=3,
    )
    for r in cheat_res:
        print("[CHEAT]", r)


if __name__ == "__main__":
    main()
