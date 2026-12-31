"""
Complete 3-Year MP Board Class 12 Chemistry (Code 220, 70 Marks) PYQ Data:
  - 2026 Main (Code 265498, Set-A): Q.1–Q.20 + Complete Verified Explanations
  - 2025 Main (Code 202543, Set-A): Q.1–Q.20 + Complete Verified Explanations
  - 2024 Main (Code I-0769, Set-B): Q.1–Q.20 + Complete Verified Explanations
"""
from __future__ import annotations


def get_chemistry_subject() -> dict:
    return {
        "id": 3,
        "name": "Chemistry (रसायनशास्त्र)",
        "short": "Chemistry",
        "code": "220",
        "max_marks": "70 Theory + 30 Practical",
        "total_qs": "20 Questions",
        "prio": "MIMP",
        "years": [
            # =================================================================
            # 2026 CHEMISTRY (265498_A)
            # =================================================================
            {
                "year": "2026",
                "paper_code": "265498 (Set-A)",
                "max_marks": 70,
                "duration": "3 Hours",
                "total_qs": "20 Questions",
                "instructions": [
                    "All questions compulsory. Q.1 to Q.5 carry 28 objective marks total (1 mark per sub-question).",
                    "Q.6–Q.12 carry 2M (~30 words); Q.13–Q.16 carry 3M (~75 words); Q.17–Q.20 carry 4M (~120 words) with OR options.",
                ],
                "q_blocks": [
                    {
                        "qnum": "Q.1", "topic": "Choose Correct Option (MCQs)", "marks": "1×6 = 6", "allow_split": True,
                        "body_html": (
                            "<ol class='sub-list' type='i'>"
                            "<li>The pressure of solution that just prevents the flow of solvent is called:<div class='opt-inline'><span>(a) Vapour Pressure</span><span>(b) Osmotic Pressure</span><span>(c) Partial Pressure</span><span>(d) Gas pressure</span></div></li>"
                            "<li>How much charge is required for the 1 mol <span class='expr'>Al<sup>3+</sup></span> to Al?<div class='opt-inline'><span>(a) 1F</span><span>(b) 2F</span><span>(c) 4F</span><span>(d) 3F</span></div></li>"
                            "<li>For a chemical reaction with rise in temperature by <span class='expr'>10&deg;C</span> the rate constant is nearly:<div class='opt-inline'><span>(a) No change</span><span>(b) Tripled</span><span>(c) Doubled</span><span>(d) Ten time increases</span></div></li>"
                            "<li>Total number of elements in d-block is _______:<div class='opt-inline'><span>(a) 39</span><span>(b) 40</span><span>(c) 38</span><span>(d) 36</span></div></li>"
                            "<li>Acetylation of salicylic acid produces:<div class='opt-inline'><span>(a) Aspirin</span><span>(b) DDT</span><span>(c) Phenol</span><span>(d) BHC</span></div></li>"
                            "<li>Acid chloride is hydrogenated over suspended palladium as catalyst on barium sulphate to form aldehydes. This reaction is:<div class='opt-inline'><span>(a) Stephen</span><span>(b) Carbyl amine</span><span>(c) Hunsdiecker</span><span>(d) Rosenmund reduction</span></div></li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.2–Q.5", "topic": "Blanks, True/False, Match & One-Word (22 Marks)", "marks": "22", "allow_split": True,
                        "body_html": (
                            "<b>Q.2 Fill in blanks (1&times;6=6):</b> (i) All ___ properties of solution relate to lowering in vapour pressure. (ii) Fuel cells produce electricity with efficiency of about ___ % compared to thermal plants (~40%). (iii) Zn, Cd and Hg are generally not considered as ___ elements. (iv) Disappearance of reddish brown Br<sub>2</sub> in CCl<sub>4</sub> detects ___ in a molecule. (v) Amines behave as ___ due to unshared electron pair on N. (vi) Only ___ are obtained on hydrolysis of protein.<br/>"
                            "<b>Q.3 True/False (1&times;6=6):</b> (i) Conductivity of a solution increases with dilution. (ii) Magnetic moment of divalent aqueous ion with Z=25 is 5.92 B.M. (iii) Bromo, iodo and polychloro hydrocarbons are heavier than water. (iv) Aldehydes and ketones undergo nucleophilic addition reactions. (v) Lower aliphatic amines are water-soluble while higher amines are insoluble. (vi) Most common domestic sugar is glucose.<br/>"
                            "<b>Q.4 Match Columns (1&times;5=5):</b> Col A: (i) Glycogen, (ii) Sodium benzoate, (iii) 2,4,6-trinitrophenol, (iv) <span class='expr'>K<sub>4</sub>[Fe(CN)<sub>6</sub>]</span>, (v) <span class='expr'>Rate = K[A]<sup>3/2</sup>[B]<sup>−1</sup></span>. Col B: (a) Picric acid, (b) Secondary valency 6, (c) Food preservative, (d) Half order, (e) Animal starch.<br/>"
                            "<b>Q.5 One word/sentence (1&times;5=5):</b> (i) Chemical name of Vitamin B<sub>2</sub>. (ii) Chemical formula of Iron(III) hexacyanidoferrate(II). (iii) Unit of rate constant for second order reaction. (iv) Substances with zero resistivity / infinite conductivity. (v) Numerical value of <i>i</i> for complete dissociation of <span class='expr'>K<sub>2</sub>SO<sub>4</sub></span>."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.20", "topic": "Short, 3-Mark & 4-Mark Subjective & Numerical Questions (42 Marks)", "marks": "42", "allow_split": True,
                        "body_html": (
                            "<b>Q.6 (2M).</b> Suggest two fuels other than H<sub>2</sub> for fuel cells. <b>OR</b> Define specific &amp; molar conductivity.<br/>"
                            "<b>Q.7 (2M).</b> Structure &amp; hybridization of chromate ion (<span class='expr'>CrO<sub>4</sub><sup>2−</sup></span>). <b>OR</b> Structure &amp; hybridization of manganate ion (<span class='expr'>MnO<sub>4</sub><sup>2−</sup></span>).<br/>"
                            "<b>Q.8 (2M).</b> Number &amp; general config of f-block elements. <b>OR</b> Number of 3d electrons in <span class='expr'>Cr<sup>3+</sup></span> and <span class='expr'>Fe<sup>3+</sup></span>.<br/>"
                            "<b>Q.9 (2M).</b> Why is <span class='expr'>[NiCl<sub>4</sub>]<sup>2−</sup></span> paramagnetic while <span class='expr'>[Ni(CO)<sub>4</sub>]</span> is diamagnetic? <b>OR</b> Why no geometrical isomerism in tetrahedral <span class='expr'>[MA<sub>2</sub>B<sub>2</sub>]</span>?<br/>"
                            "<b>Q.10 (2M).</b> Two differences between Cannizaro &amp; Aldol condensation. <b>OR</b> Methyl Mg bromide + dry ice + hydrolysis eq.<br/>"
                            "<b>Q.11 (2M).</b> Two isomeric amines of <span class='expr'>C<sub>4</sub>H<sub>11</sub>N</span> with IUPAC names. <b>OR</b> Convert: (i) <span class='expr'>CH<sub>3</sub>CH<sub>2</sub>Cl &rarr; CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>NH<sub>2</sub></span>, (ii) <span class='expr'>C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub>Cl &rarr; C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub>CH<sub>2</sub>NH<sub>2</sub></span>.<br/>"
                            "<b>Q.12 (2M).</b> Convert Benzene&rarr;aniline &amp; Ethanamide&rarr;ethanamine. <b>OR</b> Explain Sandmeyer reaction.<br/>"
                            "<b>Q.13 (3M).</b> <span class='expr'>E&deg;<sub>cell</sub> = 1.1 V</span> for Daniell cell <span class='expr'>Zn + Cu<sup>2+</sup> &rarr; Zn<sup>2+</sup> + Cu</span>; compute <span class='expr'>&Delta;G&deg;</span>. <b>OR</b> 3 electrolytically extracted metals &amp; 3 uses of Mercury cell.<br/>"
                            "<b>Q.14 (3M).</b> 3 structural isomerisms in coordination compounds. <b>OR</b> Formulas of K[Zn(OH)<sub>4</sub>] potassium tetrahydroxidozincate(II), <span class='expr'>[Co(NH<sub>3</sub>)<sub>5</sub>(ONO)]Cl<sub>2</sub></span>, <span class='expr'>K<sub>3</sub>[Cr(C<sub>2</sub>O<sub>4</sub>)<sub>3</sub>]</span>.<br/>"
                            "<b>Q.15 (3M).</b> Convert acetophenone, bromobenzene, styrene to benzoic acid. <b>OR</b> Reasons for B.P. order &amp; reactivity of aldehydes vs ketones.<br/>"
                            "<b>Q.16 (3M).</b> Define peptide linkage, primary structure, denaturation. <b>OR</b> D-glucose + HI, Br<sub>2</sub> water, HNO<sub>3</sub>.<br/>"
                            "<b>Q.17 (4M).</b> (i) Mole fraction of 20% mass <span class='expr'>C<sub>2</sub>H<sub>6</sub>O<sub>2</sub></span> aqueous solution; (ii) Molality of 2.5g ethanoic acid in 75g benzene. <b>OR</b> 2 applications of Henry's law &amp; molecular interaction in alcohol+water.<br/>"
                            "<b>Q.18 (4M).</b> First-order <span class='expr'>K=5.5&times;10<sup>−14</sup> s<sup>−1</sup></span>, find <span class='expr'>t<sub>1/2</sub></span>; + 2 effects of catalyst. <b>OR</b> Zero-order NH<sub>3</sub> on hot Pt &amp; prove <span class='expr'>t<sub>99.9%</sub> &approx; 10 t<sub>1/2</sub></span>.<br/>"
                            "<b>Q.19 (4M).</b> Major products: (i) <span class='expr'>CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>Cl + NaI/acetone</span>, (ii) <span class='expr'>(CH<sub>3</sub>)<sub>3</sub>CBr + alc. KOH/&Delta;</span>, (iii) <span class='expr'>But-1-ene + HBr/peroxide</span>, (iv) <span class='expr'>2-methylbut-2-ene + HBr</span>. <b>OR</b> <span class='expr'>C<sub>4</sub>H<sub>9</sub>Br</span> isomeric chain problem.<br/>"
                            "<b>Q.20 (4M).</b> Products &amp; IUPAC names: (a) butanal catalytic reduction, (b) propene + dil. H<sub>2</sub>SO<sub>4</sub>/H<sub>2</sub>O, (c) propanone + MeMgBr + H<sub>3</sub>O<sup>+</sup>, (d) chlorobenzene + NaOH then HCl. <b>OR</b> Reactions of methoxyethane/HI, phenol/Zn, ethanol/acidified KMnO<sub>4</sub>, anisole/nitration."
                        ),
                    },
                ],
                "a_blocks": [
                    {
                        "qnum": "Q.1–Q.5", "prio": "MIMP", "topic": "Verified Objective Key (MP Board 2026 • Q.1–Q.5)", "allow_split": True,
                        "body_html": (
                            "<b>Q.1 MCQs:</b> (i) <b>(b) Osmotic Pressure</b>; (ii) <b>(d) 3F</b> (<span class='expr'>Al<sup>3+</sup>+3e<sup>−</sup>&rarr;Al</span>); (iii) <b>(c) Doubled</b>; (iv) <b>(b) 40</b> (4 rows &times; 10 groups); (v) <b>(a) Aspirin</b>; (vi) <b>(d) Rosenmund reduction</b>.<br/>"
                            "<b>Q.2 Blanks:</b> (i) <b>Colligative</b>; (ii) <b>70%</b>; (iii) <b>Transition</b>; (iv) <b>Unsaturation (C=C / C&equiv;C)</b>; (v) <b>Lewis base</b>; (vi) <b>&alpha;-Amino acids</b>.<br/>"
                            "<b>Q.3 T/F:</b> (i) <b>False</b> (Specific conductivity &kappa; decreases on dilution due to fewer ions/cm<sup>3</sup>; only molar conductivity &Lambda;<sub>m</sub> increases); (ii) <b>True</b> (<span class='expr'>Mn<sup>2+</sup>: d<sup>5</sup> &rArr; &radic;35 = 5.92 BM</span>); (iii) <b>True</b>; (iv) <b>True</b>; (v) <b>True</b>; (vi) <b>False</b> (common table sugar is Sucrose).<br/>"
                            "<b>Q.4 Match:</b> (i)&rarr;(e) Animal starch; (ii)&rarr;(c) Food preservative; (iii)&rarr;(a) Picric acid; (iv)&rarr;(b) Secondary valency 6; (v)&rarr;(d) Half order (<span class='expr'>3/2 − 1 = 1/2</span>).<br/>"
                            "<b>Q.5 One-word:</b> (i) <b>Riboflavin</b>; (ii) <span class='expr'>Fe<sub>4</sub>[Fe(CN)<sub>6</sub>]<sub>3</sub></span>; (iii) <span class='expr'>mol<sup>−1</sup> L s<sup>−1</sup></span>; (iv) <b>Superconductors</b>; (v) <b>3</b> (<span class='expr'>2K<sup>+</sup> + SO<sub>4</sub><sup>2−</sup></span>)."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.20", "prio": "MIMP", "topic": "Verified Numericals, Equations & Explanations (MP Board 2026 • Q.6–Q.20)", "allow_split": True,
                        "body_html": (
                            "<b>Q.6–Q.12:</b> Methane &amp; Methanol; Both chromate &amp; manganate are <b>Tetrahedral, d<sup>3</sup>s / sp<sup>3</sup></b>; 28 f-block elements <span class='expr'>(n−2)f<sup>1–14</sup>(n−1)d<sup>0–1</sup>ns<sup>2</sup></span>; <span class='expr'>Cr<sup>3+</sup>=3d<sup>3</sup>(3e), Fe<sup>3+</sup>=3d<sup>5</sup>(5e)</span>; Weak Cl<sup>−</sup> cannot pair electrons in <span class='expr'>[NiCl<sub>4</sub>]<sup>2−</sup></span> (sp<sup>3</sup>, 2 unpaired e<sup>−</sup>) whereas strong CO pairs all (diamagnetic); Tetrahedral positions are equidistant so no cis/trans; Cannizaro (no &alpha;-H, disproportionation) vs Aldol (&alpha;-H, &beta;-hydroxy carbonyl); Step-up via KCN + LiAlH<sub>4</sub>/H<sub>2</sub>-Ni; Nitration+Sn/HCl (aniline), Hoffmann bromamide (ethanamide&rarr;methanamine; note ethanol dehydration/reduction yields ethanamine: <span class='expr'>CH<sub>3</sub>CONH<sub>2</sub> + LiAlH<sub>4</sub> &rarr; CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub></span>).<br/>"
                            "<b>Q.13 Numerical:</b> <span class='expr'>n = 2 &rArr; &Delta;G&deg; = −nFE&deg; = −2 &times; 96487 &times; 1.1 = −212,271 J/mol &approx; −212.27 kJ/mol</span>.<br/>"
                            "<b>Q.14–Q.16:</b> Formulas: <span class='expr'>K<sub>2</sub>[Zn(OH)<sub>4</sub>]</span>, <span class='expr'>[Co(NH<sub>3</sub>)<sub>5</sub>(ONO)]Cl<sub>2</sub></span>, <span class='expr'>K<sub>3</sub>[Cr(C<sub>2</sub>O<sub>4</sub>)<sub>3</sub>]</span>; D-glucose + HI &rarr; <i>n</i>-hexane, + Br<sub>2</sub> water &rarr; gluconic acid, + HNO<sub>3</sub> &rarr; saccharic acid.<br/>"
                            "<b>Q.17 Numerical:</b> (i) 20g glycol (M=62) = 0.3226 mol, 80g H<sub>2</sub>O (M=18) = 4.444 mol &rArr; <span class='expr'>&chi;<sub>gly</sub> = 0.3226/4.767 = 0.0677</span>. (ii) <span class='expr'>m = (2.5/60)/0.075 = 0.556 mol/kg</span>.<br/>"
                            "<b>Q.18 Numerical:</b> <span class='expr'>t<sub>1/2</sub> = 0.693 / (5.5&times;10<sup>−14</sup>) = 1.26&times;10<sup>13</sup> s</span>. <i>OR:</i> <span class='expr'>t<sub>99.9%</sub> = (2.303/k)log(1000) = 3(2.303/k); t<sub>1/2</sub>=0.693/k &rArr; t<sub>99.9%</sub>/t<sub>1/2</sub> = 6.909/0.693 &approx; 9.97 &approx; 10</span>.<br/>"
                            "<b>Q.19 Reactions:</b> (i) <span class='expr'>CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>I</span> (Finkelstein); (ii) 2-methylpropene <span class='expr'>(CH<sub>3</sub>)<sub>2</sub>C=CH<sub>2</sub></span> (E2); (iii) 1-bromobutane (Anti-Markovnikov); (iv) 2-bromo-2-methylbutane (Markovnikov). <i>OR:</i> (a) isobutyl bromide <span class='expr'>(CH<sub>3</sub>)<sub>2</sub>CHCH<sub>2</sub>Br</span>.<br/>"
                            "<b>Q.20:</b> (a) Butan-1-ol; (b) Propan-2-ol; (c) 2-Methylpropan-2-ol; (d) Phenol."
                        ),
                    },
                ],
            },
            # =================================================================
            # 2025 CHEMISTRY (202543_A)
            # =================================================================
            {
                "year": "2025",
                "paper_code": "202543 (Set-A)",
                "max_marks": 70,
                "duration": "3 Hours",
                "total_qs": "20 Questions",
                "instructions": [
                    "All questions compulsory. Q.1 to Q.5 carry 28 objective marks; Q.6–Q.12 (2M), Q.13–Q.16 (3M), Q.17–Q.20 (4M).",
                ],
                "q_blocks": [
                    {
                        "qnum": "Q.1", "topic": "Choose Correct Option (MCQs)", "marks": "1×6 = 6", "allow_split": True,
                        "body_html": (
                            "<ol class='sub-list' type='i'>"
                            "<li>Homogeneous mixture of two or more components is:<div class='opt-inline'><span>(a) Solution</span><span>(b) Liquid solute</span><span>(c) Liquid solvent</span><span>(d) Solvent</span></div></li>"
                            "<li><span class='expr'>Rate = K[A]<sup>1/2</sup>[B]<sup>3/2</sup></span>, overall order of reaction is:<div class='opt-inline'><span>(a) 4</span><span>(b) 3</span><span>(c) 2</span><span>(d) 1</span></div></li>"
                            "<li>Transition element is:<div class='opt-inline'><span>(a) Sodium</span><span>(b) Potassium</span><span>(c) Titanium</span><span>(d) Cesium</span></div></li>"
                            "<li>Benzaldehyde is:<div class='opt-inline'><span>(a) C<sub>6</sub>H<sub>5</sub>OH</span><span>(b) C<sub>6</sub>H<sub>4</sub>(CHO)(OH)</span><span>(c) C<sub>6</sub>H<sub>5</sub>CHO</span><span>(d) C<sub>6</sub>H<sub>6</sub>CHO</span></div></li>"
                            "<li>Ethane-1,2-diamine is:<div class='opt-inline'><span>(a) H<sub>2</sub>N−CH<sub>2</sub>−CH<sub>2</sub>−NH<sub>2</sub></span><span>(b) CH<sub>3</sub>NHCH<sub>2</sub>CH<sub>3</sub></span><span>(c) H<sub>2</sub>N−CH<sub>2</sub>−NH−CH<sub>3</sub></span><span>(d) CH<sub>3</sub>NHCH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub></span></div></li>"
                            "<li>Molecules acting as intercellular messengers are:<div class='opt-inline'><span>(a) DNA</span><span>(b) RNA</span><span>(c) Hormones</span><span>(d) Enzymes</span></div></li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.2–Q.5", "topic": "Blanks, True/False, Match & One-Sentence (22 Marks)", "marks": "22", "allow_split": True,
                        "body_html": (
                            "<b>Q.2 Blanks (1&times;6=6):</b> (i) Moles of solute per litre of solution = ___. (ii) Unit of first-order rate constant = ___. (iii) Fehling reagent = Fehling A and ___. (iv) Lower aliphatic amines are gases with ___ odour. (v) Glucose occurs freely as well as in ___ form. (vi) Third amino acid + dipeptide &rarr; ___.<br/>"
                            "<b>Q.3 T/F (1&times;6=6):</b> (i) Ideal solutions obey Raoult's law over entire concentration range. (ii) Cell potential is addition of cathode &amp; anode reduction potentials. (iii) <span class='expr'>Ca<sup>2+</sup>, Mg<sup>2+</sup></span> form stable complexes with EDTA. (iv) <span class='expr'>C<sub>2</sub>H<sub>5</sub>OCH<sub>3</sub></span> is symmetrical ether. (v) Ketones contain carbonyl group. (vi) Hinsberg's reagent reacts with 1&deg; and 2&deg; amines to form sulphonamides.<br/>"
                            "<b>Q.4 Match (1&times;5=5):</b> (i) Silicon, (ii) <span class='expr'>K<sub>4</sub>[Fe(CN)<sub>6</sub>]</span>, (iii) Lucas reagent, (iv) Formic acid, (v) Monosaccharides. Col B: (a) Reducing sugars, (b) Semiconductor, (c) Red ants, (d) Conc. HCl &amp; ZnCl<sub>2</sub>, (e) Counter ions.<br/>"
                            "<b>Q.5 One-word (1&times;5=5):</b> (i) Conductivity of superconductor. (ii) Formula of potassium dichromate. (iii) Central metal atom in <span class='expr'>[Ni(CO)<sub>4</sub>]</span>. (iv) Boiling point order of RI, RF, RBr, RCl. (v) Hormone for deep voice in males."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.20", "topic": "Short, Numerical & Organic Reaction Questions (42 Marks)", "marks": "42", "allow_split": True,
                        "body_html": (
                            "<b>Q.6–Q.12 (2M):</b> <b>Q.6</b> Corrosion / Faraday's 1st law. <b>Q.7</b> Elementary / Complex reactions. <b>Q.8</b> Interstitial compounds / Uses of d, f-block. <b>Q.9</b> Homoleptic vs Heteroleptic complex. <b>Q.10</b> IUPAC formulas (<span class='expr'>K<sub>2</sub>[Ni(CN)<sub>4</sub>], [Co(NH<sub>3</sub>)<sub>5</sub>CO<sub>3</sub>]Cl</span>) / Names (<span class='expr'>K<sub>2</sub>[PdCl<sub>4</sub>], [Cr(NH<sub>3</sub>)<sub>3</sub>(H<sub>2</sub>O)<sub>3</sub>]Cl<sub>3</sub></span>). <b>Q.11</b> Monohalo products: cyclohexanol+SOCl<sub>2</sub>, 4-nitroethylbenzene+Br<sub>2</sub>/UV. <b>Q.12</b> 4 sources of Vitamin A / Protein.<br/>"
                            "<b>Q.13–Q.16 (3M):</b> <b>Q.13</b> Molecularity / Order characteristics. <b>Q.14</b> High enthalpy of atomisation of transition metals / Why <span class='expr'>Cr<sup>2+</sup></span> reducing &amp; <span class='expr'>Mn<sup>3+</sup></span> oxidising. <b>Q.15</b> Human effects of DCM / CCl<sub>4</sub>. <b>Q.16</b> Diazotisation / Hoffmann bromamide degradation.<br/>"
                            "<b>Q.17–Q.20 (4M):</b> <b>Q.17</b> Boiling point elevation / RLVP molar mass derivation. <b>Q.18</b> <span class='expr'>CuSO<sub>4</sub></span> electrolysed 10 min @ 1.5 A, mass of Cu? <b>OR</b> <span class='expr'>0.001028 M</span> acetic acid <span class='expr'>&kappa;=4.95&times;10<sup>−5</sup> S/cm, &Lambda;&deg;=390.5</span>, find <span class='expr'>K<sub>a</sub></span>. <b>Q.19</b> Complete ether/phenol/alkene reactions. <b>Q.20</b> Gatterman-Koch &amp; Etard / Stephen &amp; Friedel-Crafts acylation."
                        ),
                    },
                ],
                "a_blocks": [
                    {
                        "qnum": "Q.1–Q.5", "prio": "MIMP", "topic": "Verified Objective Key (MP Board 2025 • Q.1–Q.5)", "allow_split": True,
                        "body_html": (
                            "<b>Q.1:</b> (i)<b>(a) Solution</b>; (ii)<b>(c) 2</b> (<span class='expr'>1/2+3/2=2</span>); (iii)<b>(c) Titanium</b>; (iv)<b>(c) C<sub>6</sub>H<sub>5</sub>CHO</b>; (v)<b>(a) H<sub>2</sub>NCH<sub>2</sub>CH<sub>2</sub>NH<sub>2</sub></b>; (vi)<b>(c) Hormones</b>.<br/>"
                            "<b>Q.2:</b> (i) <b>Molarity</b>; (ii) <span class='expr'>s<sup>−1</sup></span>; (iii) <b>Fehling B</b> (alkaline Rochelle salt); (iv) <b>Fishy</b>; (v) <b>Combined (cyclic/polysaccharide)</b>; (vi) <b>Tripeptide</b>.<br/>"
                            "<b>Q.3:</b> (i)<b>True</b>; (ii)<b>False</b> (<span class='expr'>E<sub>cathode</sub>−E<sub>anode</sub></span>); (iii)<b>True</b>; (iv)<b>False</b> (unsymmetrical); (v)<b>True</b>; (vi)<b>True</b>.<br/>"
                            "<b>Q.4:</b> (i)&rarr;(b); (ii)&rarr;(e); (iii)&rarr;(d); (iv)&rarr;(c); (v)&rarr;(a).<br/>"
                            "<b>Q.5:</b> (i) <b>Infinite</b>; (ii) <span class='expr'>K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub></span>; (iii) <b>Nickel (Ni)</b>; (iv) <span class='expr'>RI &gt; RBr &gt; RCl &gt; RF</span>; (v) <b>Testosterone</b>."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.20", "prio": "MIMP", "topic": "Verified Subjective, Numericals & Reactions (MP Board 2025 • Q.6–Q.20)", "allow_split": True,
                        "body_html": (
                            "<b>Q.6:</b> Corrosion = slow oxidative deterioration of metals by moisture/air (e.g., rusting <span class='expr'>Fe<sub>2</sub>O<sub>3</sub>&middot;xH<sub>2</sub>O</span>); <i>OR</i> Faraday's 1st law: mass deposited <span class='expr'>w &prop; Q &rArr; w = Z I t</span>.<br/>"
                            "<b>Q.7:</b> Elementary reactions occur in a single step (order = molecularity); <i>OR</i> Complex reactions occur in multiple elementary steps (slowest step is rate-determining).<br/>"
                            "<b>Q.8:</b> Interstitial compounds trap small H/C/N atoms in crystal voids (high M.P., very hard, chemically inert); <i>OR</i> Catalysts (Fe in Haber, V<sub>2</sub>O<sub>5</sub> in Contact) &amp; alloy steels / coinage metals.<br/>"
                            "<b>Q.9:</b> Homoleptic has one ligand type (<span class='expr'>[Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup></span>); <i>OR</i> Heteroleptic has &gt;1 ligand types (<span class='expr'>[Co(NH<sub>3</sub>)<sub>4</sub>Cl<sub>2</sub>]<sup>+</sup></span>).<br/>"
                            "<b>Q.10:</b> Formulas: <span class='expr'>K<sub>2</sub>[Ni(CN)<sub>4</sub>]</span>, <span class='expr'>[Co(NH<sub>3</sub>)<sub>5</sub>(CO<sub>3</sub>)]Cl</span>; <i>OR</i> IUPAC Names: Potassium tetrachloridopalladate(II); Triamminetriaquachromium(III) chloride.<br/>"
                            "<b>Q.11:</b> (i) Chlorocyclohexane (<span class='expr'>+ SO<sub>2</sub> + HCl</span>); (ii) 1-(1-bromoethyl)-4-nitrobenzene (benzylic free-radical bromination); <i>OR</i> cyclohexene + Br<sub>2</sub>/UV &rarr; 3-bromocyclohexene (allylic); C<sub>2</sub>H<sub>5</sub>Br + NaI &rarr; C<sub>2</sub>H<sub>5</sub>I (Finkelstein).<br/>"
                            "<b>Q.12:</b> Vit A sources: carrot, fish liver oil, butter, milk; <i>OR</i> Protein sources: milk, pulses, eggs, meat.<br/>"
                            "<b>Q.13–Q.16:</b> Molecularity (theoretical integer 1–3) vs Order (experimental, can be 0/fractional); Transition metals exhibit high atomisation enthalpy due to strong metallic bonds from unpaired <i>d</i> electrons; <span class='expr'>Cr<sup>2+</sup>&rarr;Cr<sup>3+</sup></span> gains stable half-filled <span class='expr'>t<sub>2g</sub><sup>3</sup></span> while <span class='expr'>Mn<sup>3+</sup>&rarr;Mn<sup>2+</sup></span> gains stable <span class='expr'>d<sup>5</sup></span>; DCM harms CNS/vision; CCl<sub>4</sub> causes liver cancer/ozone depletion; Diazotisation (<span class='expr'>PhNH<sub>2</sub>+NaNO<sub>2</sub>+2HCl @ 273–278K &rarr; PhN<sub>2</sub><sup>+</sup>Cl<sup>−</sup></span>); Hoffmann loses C as <span class='expr'>CO<sub>3</sub><sup>2−</sup></span>.<br/>"
                            "<b>Q.17:</b> <span class='expr'>&Delta;T<sub>b</sub> = K<sub>b</sub>m &rArr; M<sub>B</sub> = (1000 K<sub>b</sub> w<sub>B</sub>)/(&Delta;T<sub>b</sub> w<sub>A</sub>)</span>; <i>OR</i> RLVP: <span class='expr'>(P&deg;−P)/P&deg; = n<sub>B</sub>/n<sub>A</sub></span>.<br/>"
                            "<b>Q.18 Numerical:</b> <span class='expr'>Q = 1.5 &times; 600 = 900 C &rArr; m = (63.5 &times; 900)/(2 &times; 96500) = 0.296 g Cu</span>. <i>OR:</i> <span class='expr'>&Lambda;<sub>m</sub> = (4.95&times;10<sup>−5</sup>&times;1000)/0.001028 = 48.15 S cm<sup>2</sup> mol<sup>−1</sup></span>; <span class='expr'>&alpha; = 48.15/390.5 = 0.1233</span>; <span class='expr'>K<sub>a</sub> = C&alpha;<sup>2</sup>/(1−&alpha;) = 1.78&times;10<sup>−5</sup> mol/L</span>.<br/>"
                            "<b>Q.19–Q.20:</b> <b>Q.19</b> (i) 1-Propanol + CH<sub>3</sub>Br; (ii) Benzene; (iii) Propan-2-ol; (iv) 2,4,6-Trinitrophenol; <i>OR</i> (i) tert-butyl iodide + ethanol (SN1); (ii) CH<sub>3</sub>OH; (iii) 2,4,6-tribromophenol; (iv) o/p-nitrophenol. <b>Q.20</b> Gatterman-Koch (<span class='expr'>PhH + CO + HCl &rarr; PhCHO</span>), Etard (<span class='expr'>PhCH<sub>3</sub> + CrO<sub>2</sub>Cl<sub>2</sub> &rarr; PhCHO</span>); <i>OR</i> Stephen (<span class='expr'>RCN + SnCl<sub>2</sub>/HCl &rarr; RCHO</span>), Friedel-Crafts acylation (<span class='expr'>PhH + RCOCl/AlCl<sub>3</sub> &rarr; PhCOR</span>)."
                        ),
                    },
                ],
            },
            # =================================================================
            # 2024 CHEMISTRY (I-0769_B)
            # =================================================================
            {
                "year": "2024",
                "paper_code": "I-0769 (Set-B)",
                "max_marks": 70,
                "duration": "3 Hours",
                "total_qs": "20 Questions",
                "instructions": [
                    "All questions compulsory. Q.1 to Q.5 carry 28 objective marks; Q.6–Q.20 carry 42 subjective marks.",
                ],
                "q_blocks": [
                    {
                        "qnum": "Q.1", "topic": "Choose Correct Option (MCQs)", "marks": "1×6 = 6", "allow_split": True,
                        "body_html": (
                            "<ol class='sub-list' type='i'>"
                            "<li>A first order reaction completes 75% in 16 minutes. Time to complete 50%?<div class='opt-inline'><span>(a) 8 min</span><span>(b) 32 min</span><span>(c) 24 min</span><span>(d) 4 min</span></div></li>"
                            "<li>Enzyme decomposing maltose into glucose:<div class='opt-inline'><span>(a) Invertase</span><span>(b) Zymase</span><span>(c) Maltase</span><span>(d) Urease</span></div></li>"
                            "<li>Nature of &alpha;-hydrogen in aldehydes is:<div class='opt-inline'><span>(a) Acidic</span><span>(b) Basic</span><span>(c) Neutral</span><span>(d) Amphoteric</span></div></li>"
                            "<li>5 g NaOH dissolved in 250 ml solution; Molarity is:<div class='opt-inline'><span>(a) 0.5 M</span><span>(b) 0.25 M</span><span>(c) 2.5 M</span><span>(d) 5.0 M</span></div></li>"
                            "<li>Unit of cell constant is:<div class='opt-inline'><span>(a) ohm cm</span><span>(b) cm<sup>−1</sup></span><span>(c) cm</span><span>(d) ohm<sup>−1</sup>cm<sup>−1</sup></span></div></li>"
                            "<li>Isomerism between <span class='expr'>[Co(NH<sub>3</sub>)<sub>5</sub>(Cl)]SO<sub>4</sub></span> &amp; <span class='expr'>[Co(NH<sub>3</sub>)<sub>5</sub>(SO<sub>4</sub>)]Cl</span>:<div class='opt-inline'><span>(a) Bond</span><span>(b) Hydrate</span><span>(c) Coordination</span><span>(d) Ionisation</span></div></li>"
                            "</ol>"
                        ),
                    },
                    {
                        "qnum": "Q.2–Q.20", "topic": "Blanks, T/F, Match, One-Word & Subjective (64 Marks)", "marks": "64", "allow_split": True,
                        "body_html": (
                            "<b>Q.2 Blanks (6M):</b> (i) EDTA is ___ ligand. (ii) 2,4,6-trinitrophenol is called ___. (iii) <span class='expr'>C<sub>6</sub>H<sub>5</sub>COOH + ___ &rarr; C<sub>6</sub>H<sub>5</sub>CONH<sub>2</sub> + H<sub>2</sub>O</span>. (iv) Methyl amine is ___ basic than ethyl amine (<i>Hindi: क्षारीय</i>; English scan misprinted 'acidic'). (v) Gas solubility in liquid follows ___ law. (vi) 1 Faraday = ___ coulomb.<br/>"
                            "<b>Q.3 T/F (6M):</b> (i) 1&deg; amines prepared by Hoffmann bromamide. (ii) Keratin is globular protein. (iii) Ketones prepared by Stephen reaction. (iv) Rate unit is <span class='expr'>mol L<sup>−1</sup> s<sup>−1</sup></span>. (v) Lanthanoids more reactive than actinoids. (vi) Phenol is carbolic acid.<br/>"
                            "<b>Q.4 Match (5M):</b> (i) Vit D, (ii) Diazonium salt, (iii) Hinsberg reagent, (iv) Vit B<sub>12</sub>, (v) Protein. Col B: (a) <span class='expr'>C<sub>6</sub>H<sub>5</sub>SO<sub>2</sub>Cl</span>, (b) Keratin, (c) <span class='expr'>C<sub>6</sub>H<sub>5</sub>NH<sub>2</sub></span>, (d) Rickets, (e) <span class='expr'>C<sub>6</sub>H<sub>5</sub>N<sub>2</sub>Cl</span>, (f) Cobalt.<br/>"
                            "<b>Q.5 One-word (5M):</b> (i) Unit of equivalent conductivity. (ii) General config of f-block. (iii) Propounder of coordination theory. (iv) Define Formalin. (v) Define Molality.<br/>"
                            "<b>Q.6–Q.20 Subjective (42M):</b> <b>Q.6</b> Complex ion / Ionisation isomerism; <b>Q.7</b> Uses of DDT / CCl<sub>4</sub>; <b>Q.8</b> Ammonolysis / Coupling reaction; <b>Q.9</b> Resistivity / Specific conductivity; <b>Q.10</b> Rate / Molecularity; <b>Q.11</b> Variable oxidation state &amp; colour of transition ions; <b>Q.12</b> IUPAC of <span class='expr'>K<sub>2</sub>[HgI<sub>4</sub>], [Cr(H<sub>2</sub>O)<sub>6</sub>]Cl<sub>3</sub></span>; <b>Q.13</b> Phenol+Na, Reimer-Tiemann / Propene&rarr;propan-2-ol, Benzyl chloride&rarr;alcohol; <b>Q.14</b> Enzymes / Amino acids; <b>Q.15</b> Prove <span class='expr'>t<sub>99%</sub> = 2 t<sub>90%</sub></span> / zero-order <span class='expr'>t<sub>1/2</sub> &propto; [R]<sub>0</sub></span>; <b>Q.16</b> d/f block chars; <b>Q.17</b> CHCl<sub>3</sub> oxidation, Wurtz-Fittig; <b>Q.18</b> Cannizaro, Rosenmund / Friedel-Crafts &amp; Gatterman-Koch; <b>Q.19</b> Osmotic pressure / Freezing depression molar mass; <b>Q.20</b> Kohlrausch's law / Galvanic vs Electrolytic cell."
                        ),
                    },
                ],
                "a_blocks": [
                    {
                        "qnum": "Q.1–Q.5", "prio": "MIMP", "topic": "Verified Objective Key (MP Board 2024 • Q.1–Q.5)", "allow_split": True,
                        "body_html": (
                            "<b>Q.1:</b> (i)<b>(a) 8 min</b> (75% = 2 half-lives &rArr; t<sub>1/2</sub>=8 min); (ii)<b>(c) Maltase</b>; (iii)<b>(a) Acidic</b>; (iv)<b>(a) 0.5 M</b> (<span class='expr'>(5/40)/0.25 = 0.5 M</span>); (v)<b>(b) cm<sup>−1</sup></b>; (vi)<b>(d) Ionisation isomerism</b>.<br/>"
                            "<b>Q.2:</b> (i) <b>Hexadentate</b>; (ii) <b>Picric acid</b>; (iii) <span class='expr'>NH<sub>3</sub></span> (with &Delta;); (iv) <b>Less (कम)</b> basic in aqueous solution (Hindi final rule resolves English 'acidic' misprint); (v) <b>Henry's</b>; (vi) <b>96500 C</b> (96487 C).<br/>"
                            "<b>Q.3:</b> (i)<b>True</b>; (ii)<b>False</b> (fibrous protein); (iii)<b>False</b> (aldehydes, not ketones); (iv)<b>True</b>; (v)<b>False</b> (actinoids more reactive); (vi)<b>True</b>.<br/>"
                            "<b>Q.4:</b> (i)&rarr;(d) Rickets; (ii)&rarr;(e) <span class='expr'>C<sub>6</sub>H<sub>5</sub>N<sub>2</sub>Cl</span>; (iii)&rarr;(a) <span class='expr'>C<sub>6</sub>H<sub>5</sub>SO<sub>2</sub>Cl</span>; (iv)&rarr;(f) Cobalt; (v)&rarr;(b) Keratin.<br/>"
                            "<b>Q.5:</b> (i) <span class='expr'>S cm<sup>2</sup> eq<sup>−1</sup></span> (or ohm<sup>−1</sup>cm<sup>2</sup>eq<sup>−1</sup>); (ii) <span class='expr'>(n−2)f<sup>1–14</sup>(n−1)d<sup>0–1</sup>ns<sup>2</sup></span>; (iii) <b>Alfred Werner</b>; (iv) 40% aqueous formaldehyde (HCHO) solution; (v) Moles of solute per kg of solvent."
                        ),
                    },
                    {
                        "qnum": "Q.6–Q.20", "prio": "MIMP", "topic": "Verified Equations, Derivations & Answers (MP Board 2024 • Q.6–Q.20)", "allow_split": True,
                        "body_html": (
                            "<b>Q.6:</b> Complex ion = charged species formed by central metal atom bonded to ligands (<span class='expr'>[Fe(CN)<sub>6</sub>]<sup>4−</sup></span>); <i>OR</i> Ionisation isomerism yields different ions in water (<span class='expr'>[Co(NH<sub>3</sub>)<sub>5</sub>Br]SO<sub>4</sub></span> vs <span class='expr'>[Co(NH<sub>3</sub>)<sub>5</sub>SO<sub>4</sub>]Br</span>).<br/>"
                            "<b>Q.7:</b> DDT: agricultural insecticide &amp; mosquito vector control; <i>OR</i> CCl<sub>4</sub>: fire extinguisher (Pyrene) &amp; industrial solvent.<br/>"
                            "<b>Q.8:</b> Ammonolysis: <span class='expr'>R−X + NH<sub>3</sub> &rarr; R−NH<sub>2</sub> + HX</span>; <i>OR</i> Coupling: <span class='expr'>PhN<sub>2</sub><sup>+</sup>Cl<sup>−</sup> + PhOH &rarr; p-hydroxyazobenzene</span> (orange dye).<br/>"
                            "<b>Q.9:</b> Resistivity <span class='expr'>&rho; = R(A/l)</span> (&Omega;&middot;m); <i>OR</i> Specific conductivity <span class='expr'>&kappa; = 1/&rho;</span> (<span class='expr'>S m<sup>−1</sup></span>).<br/>"
                            "<b>Q.10–Q.11:</b> Rate = change in conc./time; Molecularity = colliding species in elementary step; Transition metals show variable oxidation states (comparable energy of <i>ns</i> and <i>(n−1)d</i>) and colour due to <i>d–d</i> transitions.<br/>"
                            "<b>Q.12 IUPAC:</b> <span class='expr'>K<sub>2</sub>[HgI<sub>4</sub>]</span> = Potassium tetraiodidomercurate(II); <span class='expr'>[Cr(H<sub>2</sub>O)<sub>6</sub>]Cl<sub>3</sub></span> = Hexaaquachromium(III) chloride. <i>OR:</i> <span class='expr'>K<sub>2</sub>[Zn(OH)<sub>4</sub>], [Ni(CO)<sub>4</sub>]</span>.<br/>"
                            "<b>Q.13–Q.14:</b> Phenol+Na &rarr; Sodium phenoxide + H<sub>2</sub>; Reimer-Tiemann &rarr; Salicylaldehyde; <i>OR</i> Propene+H<sub>2</sub>O/H<sup>+</sup> &rarr; Propan-2-ol; Benzyl chloride + aq.KOH &rarr; Benzyl alcohol; Enzymes = biocatalysts (e.g., Invertase); Essential amino acids must come from diet (valine, leucine), non-essential are synthesized by body.<br/>"
                            "<b>Q.15 Kinetics Proof:</b> <span class='expr'>t<sub>99%</sub> = (2.303/k)log(100/1) = 2(2.303/k); t<sub>90%</sub> = (2.303/k)log(100/10) = 2.303/k &rArr; t<sub>99%</sub> = 2 t<sub>90%</sub></span>. <i>OR:</i> Zero-order <span class='expr'>t<sub>1/2</sub> = [R]<sub>0</sub>/(2k) &rArr; t<sub>1/2</sub> &prop; [R]<sub>0</sub></span>.<br/>"
                            "<b>Q.16–Q.20:</b> d-block (incomplete d-subshell, catalytic/magnetic); f-block (lanthanoids/actinoids, lanthanoid contraction); Chloroform oxidation &rarr; Phosgene (<span class='expr'>COCl<sub>2</sub> + HCl</span>); Wurtz-Fittig forms alkylbenzene; Cannizaro (HCHO &rarr; CH<sub>3</sub>OH + HCOONa); Rosenmund (RCOCl &rarr; RCHO); <span class='expr'>&pi; = CRT &rArr; M<sub>B</sub> = (w<sub>B</sub>RT)/(&pi;V)</span>; <span class='expr'>&Delta;T<sub>f</sub> = K<sub>f</sub>m</span>; Kohlrausch: <span class='expr'>&Lambda;&deg;<sub>m</sub> = &nu;<sub>+</sub>&lambda;&deg;<sub>+</sub> + &nu;<sub>−</sub>&lambda;&deg;<sub>−</sub></span>."
                        ),
                    },
                ],
            },
        ],
    }
