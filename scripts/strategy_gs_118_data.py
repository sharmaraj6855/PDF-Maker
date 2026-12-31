# -*- coding: utf-8 -*-
"""
Evidence-Based Forensic Mapping of ALL 118 Verified BPSC TRE Part-II General Studies PYQs
(TRE 1.0: Q1-Q40 | TRE 2.0: Q31-Q70 | TRE 3.0: Q31-Q68; Note: Q69-Q70 of TRE 3.0 absent from extract).
Mutually exclusive classification (Zero Double-Counting):
  src in ("NCERT_STD", "BIHAR_SP", "CA_STATIC")
  depth in ("EQM", "CBM")
"""
from __future__ import annotations


def _g(idx: int, exam: str, qno: int, sec: int, topic: str, subtopic: str, prio: str, src: str, depth: str, ref: str) -> dict:
    return {
        "idx": idx, "exam": exam, "qno": qno, "sec": sec,
        "topic": topic, "sub": subtopic, "prio": prio,
        "src": src, "depth": depth, "ref": ref,
    }


# sec IDs:
#   1 = Elementary Mathematics & Quantitative Aptitude (24 Qs)
#   2 = General Science: Physics, Chemistry & Biology (24 Qs)
#   3 = Indian National Movement & Bihar Freedom History (24 Qs)
#   4 = Geography, Environment & Bihar Geography (24 Qs)
#   5 = Current Affairs, Polity, Economy & General Awareness (22 Qs)

GS_RECORDS_118 = [
    # ==================== SEC 1: ELEMENTARY MATHEMATICS (1..24) ====================
    _g(1, "TRE 1.0", 1, 1, "Number System & Divisibility", "3-digit divisible by 5 (180)", "MIMP", "NCERT_STD", "CBM", "NCERT VI/X AP & Divisibility (Math_Notes CH 1)"),
    _g(2, "TRE 1.0", 2, 1, "Simplification & Series", "Telescoping product (60.5)", "IMP", "NCERT_STD", "CBM", "NCERT VII/VIII Fractions (Math_Notes CH 2)"),
    _g(3, "TRE 1.0", 3, 1, "Time, Speed & Distance", "Two-leg avg time (3h 20m)", "MIMP", "NCERT_STD", "CBM", "NCERT VII/VIII Speed-Distance (Math_Notes CH 5)"),
    _g(4, "TRE 1.0", 4, 1, "Percentage, Profit & Loss", "10% loss on SP -> 9 1/11% on CP", "MIMP", "NCERT_STD", "CBM", "NCERT VIII Comparing Quantities (Math_Notes CH 3)"),
    _g(5, "TRE 1.0", 5, 1, "Fractions & Comparison", "Comparing 2/5, 3/4, 9/16", "IMP", "NCERT_STD", "CBM", "NCERT VI/VII Fractions (Math_Notes CH 1)"),
    _g(6, "TRE 1.0", 6, 1, "Mensuration (2D/3D)", "Carpet cost & room breadth (7.5m)", "MIMP", "NCERT_STD", "CBM", "NCERT VIII Mensuration (Math_Notes CH 8)"),
    _g(7, "TRE 1.0", 7, 1, "Time & Work", "A+B 15d, A 20d -> B 60d", "MIMP", "NCERT_STD", "CBM", "NCERT VIII Direct/Inverse Prop (Math_Notes CH 5)"),
    _g(8, "TRE 1.0", 8, 1, "Algebra & Linear Equations", "Fraction n+d=11 -> 3/8", "MIMP", "NCERT_STD", "CBM", "NCERT VIII/X Linear Eqs (Math_Notes CH 7)"),
    _g(9, "TRE 2.0", 31, 1, "Mensuration (2D/3D)", "4-wall painting height (6m)", "MIMP", "NCERT_STD", "CBM", "NCERT IX Surface Area Ex 13.1 (Math_Notes CH 8)"),
    _g(10, "TRE 2.0", 32, 1, "Number System & Divisibility", "Natural vs Whole vs Integer", "MIMP", "NCERT_STD", "EQM", "NCERT IX Ch 1 Number Systems (Math_Notes CH 1)"),
    _g(11, "TRE 2.0", 33, 1, "Ratio, Average & Proportion", "Average of 7 consecutive = 20 -> 23", "MIMP", "NCERT_STD", "CBM", "NCERT VII/VIII Averages (Math_Notes CH 4)"),
    _g(12, "TRE 2.0", 34, 1, "Algebra & Quadratics", "Distinct real roots b^2-4ac > 0", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 4 Quadratic Eqs (Math_Notes CH 7)"),
    _g(13, "TRE 2.0", 35, 1, "Time & Work", "Mohan 25d, Sohan 20d, 5d work -> 11d", "MIMP", "NCERT_STD", "CBM", "NCERT VIII Time & Work (Math_Notes CH 5)"),
    _g(14, "TRE 2.0", 36, 1, "Algebra & Identities", "X=a^2-b^2, Y=30, a+b=15 (Opt D)", "MIMP", "NCERT_STD", "CBM", "NCERT VIII Algebraic Identities (Math_Notes CH 7)"),
    _g(15, "TRE 2.0", 37, 1, "Probability & Statistics", "Non-leap year 53 Sundays (1/7)", "IMP", "NCERT_STD", "CBM", "NCERT X Ch 15 Probability (Math_Notes CH 7)"),
    _g(16, "TRE 2.0", 38, 1, "Exponents & Surds", "7^(12x+6) = 49^(3x+12) -> x=3", "IMP", "NCERT_STD", "CBM", "NCERT VIII Exponents & Powers (Math_Notes CH 2)"),
    _g(17, "TRE 3.0", 31, 1, "Algebra & Identities", "(x + 1/x)^2 expansion (Opt E!)", "MIMP", "NCERT_STD", "CBM", "NCERT VIII Algebraic Identities (Math_Notes CH 7)"),
    _g(18, "TRE 3.0", 32, 1, "Percentage, Profit & Loss", "+10% markup, 10% discount -> 1% loss", "MIMP", "NCERT_STD", "CBM", "NCERT VIII Discount & % (Math_Notes CH 3)"),
    _g(19, "TRE 3.0", 33, 1, "Number System & Cubes", "81 / 3 = 27 perfect cube", "IMP", "NCERT_STD", "EQM", "NCERT VIII Ch 7 Cubes & Cube Roots (Math_Notes CH 2)"),
    _g(20, "TRE 3.0", 34, 1, "Ratio, Average & Proportion", "Ratio 2:5, diff 66 -> 44 & 110 (Opt E)", "MIMP", "NCERT_STD", "CBM", "NCERT VIII Linear Eqs / Ratio (Math_Notes CH 4)"),
    _g(21, "TRE 3.0", 35, 1, "Geometry & Mensuration", "Parallelogram A:B=1:2 -> A=60 deg", "MIMP", "NCERT_STD", "CBM", "NCERT VIII Ch 3 Quadrilaterals (Math_Notes CH 8)"),
    _g(22, "TRE 3.0", 36, 1, "Mensuration (2D/3D)", "Cylinder TSA=968, r=7 -> h=15 cm", "MIMP", "NCERT_STD", "CBM", "NCERT VIII/IX Mensuration (Math_Notes CH 8)"),
    _g(23, "TRE 3.0", 37, 1, "Exponents & Surds", "(-3)^(m+1) * (-3)^5 = (-3)^7 -> m=1", "IMP", "NCERT_STD", "EQM", "NCERT VIII Ch 12 Exponents (Math_Notes CH 2)"),
    _g(24, "TRE 3.0", 38, 1, "Ratio & Proportion", "Inverse proportion: xy = constant", "IMP", "NCERT_STD", "EQM", "NCERT VIII Ch 13 Direct & Inverse Prop (Math_Notes CH 4)"),

    # ==================== SEC 2: GENERAL SCIENCE (25..48) ====================
    _g(25, "TRE 1.0", 9, 2, "Physics: Optics, Lenses & Human Eye", "Isotropic 2 cd -> 8pi lumen", "IMP", "NCERT_STD", "CBM", "NCERT/SCERT XI-XII Optics (Science_Notes CH 2)"),
    _g(26, "TRE 1.0", 10, 2, "Physics: Mechanics, Motion & Fluids", "Spray bottle -> Bernoulli's principle", "MIMP", "NCERT_STD", "EQM", "NCERT XI Ch 10 Fluids (Science_Notes CH 1)"),
    _g(27, "TRE 1.0", 11, 2, "Chemistry: Compounds, Metals & Acids", "Basic lead carbonate = White lead", "IMP", "NCERT_STD", "EQM", "Static Chem / SCERT Compounds (Science_Notes CH 4)"),
    _g(28, "TRE 1.0", 12, 2, "Chemistry: Periodic & Atomic Structure", "Largest atomic radius (Lithium)", "IMP", "NCERT_STD", "CBM", "NCERT X Ch 5 Periodic Classif (Science_Notes CH 4)"),
    _g(29, "TRE 1.0", 13, 2, "Biology: Plants, Photosynthesis & Ecology", "Photoperiodism -> Garner & Allard", "IMP", "NCERT_STD", "EQM", "NCERT XI Plant Growth (Science_Notes CH 7)"),
    _g(30, "TRE 1.0", 14, 2, "Biology: Plants, Photosynthesis & Ecology", "Silent Valley Kerala rare species", "IMP", "NCERT_STD", "EQM", "NCERT/SCERT Biodiversity (Science_Notes CH 6)"),
    _g(31, "TRE 1.0", 15, 2, "Biology: Human Systems, Immunity & Diseases", "Diaphragm during respiration (Opt D)", "MIMP", "NCERT_STD", "CBM", "NCERT X Ch 6 Life Processes (Science_Notes CH 8)"),
    _g(32, "TRE 1.0", 16, 2, "Biology: Human Systems, Immunity & Diseases", "Immunity cell type -> Lymphocytes", "MIMP", "NCERT_STD", "EQM", "NCERT XII Human Health / Bio (Science_Notes CH 7)"),
    _g(33, "TRE 2.0", 39, 2, "Physics: Optics, Lenses & Human Eye", "Myopia -> distant objects blurred", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 11 Human Eye (Science_Notes CH 2)"),
    _g(34, "TRE 2.0", 40, 2, "Biology: Genetics & Reproduction", "Heredity refers to Genetics", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 9 Heredity (Science_Notes CH 7)"),
    _g(35, "TRE 2.0", 41, 2, "Chemistry: Compounds, Metals & Acids", "Food cans tin not zinc (Zn reactive)", "IMP", "NCERT_STD", "EQM", "NCERT X Ch 3 Metals & Non-metals (Science_Notes CH 5)"),
    _g(36, "TRE 2.0", 42, 2, "Biology: Plants, Photosynthesis & Ecology", "CO2 -> carbohydrates = Reduction", "MIMP", "NCERT_STD", "CBM", "NCERT X Ch 1 & Ch 6 (Science_Notes CH 7)"),
    _g(37, "TRE 2.0", 43, 2, "General Tech & Computing", "Printer quality measured in DPI", "IMP", "CA_STATIC", "EQM", "General Computer Science Fact"),
    _g(38, "TRE 2.0", 44, 2, "Biology: Human Systems, Immunity & Diseases", "Trachoma disease affects Eyes", "MIMP", "NCERT_STD", "EQM", "SCERT/NCERT Diseases Table (Science_Notes CH 8)"),
    _g(39, "TRE 2.0", 45, 2, "Physics: Mechanics, Motion & Fluids", "Newton's 3rd Law (Archery/Rocket Opt D)", "MIMP", "NCERT_STD", "CBM", "NCERT IX Ch 9 Force & Laws (Science_Notes CH 1)"),
    _g(40, "TRE 2.0", 46, 2, "Chemistry: Periodic & Atomic Structure", "Add Neutrons -> same chemical prop", "IMP", "NCERT_STD", "EQM", "NCERT IX Ch 4 Structure of Atom (Science_Notes CH 3)"),
    _g(41, "TRE 3.0", 39, 2, "Physics: Electricity & Power", "Wire R cut 5 parallel -> R/R' = 25", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 12 Electricity Ex 1 (Science_Notes CH 3)"),
    _g(42, "TRE 3.0", 40, 2, "Physics: Electricity & Power", "Heater 8 ohm, 15A -> 1800 W (Opt E)", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 12 Electricity Ex 17 (Science_Notes CH 3)"),
    _g(43, "TRE 3.0", 41, 2, "Physics: Optics, Lenses & Human Eye", "Reading small print -> 5cm convex (Opt E)", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 10 Light Back-Ex (Science_Notes CH 2)"),
    _g(44, "TRE 3.0", 42, 2, "Physics: Optics, Lenses & Human Eye", "Eye forms image at Retina", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 11 Human Eye (Science_Notes CH 2)"),
    _g(45, "TRE 3.0", 43, 2, "Biology: Genetics & Reproduction", "Not female repro -> Vas deferens", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 8 Reproduction (Science_Notes CH 8)"),
    _g(46, "TRE 3.0", 44, 2, "Biology: Genetics & Reproduction", "Anther contains Pollen grains", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 8 How Do Organisms Reprod (Science_Notes CH 7)"),
    _g(47, "TRE 3.0", 45, 2, "Biology: Genetics & Reproduction", "Budding takes place in Yeast", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 8 Asexual Reprod (Science_Notes CH 7)"),
    _g(48, "TRE 3.0", 46, 2, "Chemistry: Compounds, Metals & Acids", "Medicine for indigestion -> Antacid", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 2 Acids, Bases (Science_Notes CH 5)"),

    # ==================== SEC 5 IN PYQ FILE -> SEC 3: INM & BIHAR FREEDOM (49..72) ====================
    _g(49, "TRE 1.0", 33, 3, "Socio-Religious Reforms", "Prophet of New India -> Rammohan Roy", "IMP", "NCERT_STD", "EQM", "NCERT VIII / Modern History (History_INM CH 2)"),
    _g(50, "TRE 1.0", 34, 3, "Revolts & Literature", "Anandamath revolt -> Sannyasi", "IMP", "NCERT_STD", "EQM", "Modern History / Bihar SCERT (History_INM CH 5)"),
    _g(51, "TRE 1.0", 35, 3, "Revolutionary Movements", "Abhinav Bharat -> V. D. Savarkar", "MIMP", "NCERT_STD", "EQM", "Modern India Revolutionary Orgs (History_INM CH 5)"),
    _g(52, "TRE 1.0", 36, 3, "Revolutionary Movements", "Ghadar Party -> USA (San Francisco)", "MIMP", "NCERT_STD", "EQM", "Modern India Abroad Orgs (History_INM CH 5)"),
    _g(53, "TRE 1.0", 37, 3, "Tribal Uprisings (Jharkhand/Bihar)", "Birsa Munda Commander -> Opt E (Gaya Munda)", "IMP", "BIHAR_SP", "CBM", "Bihar/Jharkhand Tribal History (History_INM CH 5)"),
    _g(54, "TRE 1.0", 38, 3, "Bihar Freedom Organizations", "Bihar Socialist Party -> Phulan P. & JP", "MIMP", "BIHAR_SP", "EQM", "SCERT Bihar Freedom Struggle (History_INM CH 8)"),
    _g(55, "TRE 1.0", 39, 3, "Bihar Freedom Organizations", "BPCC formed at Patna -> 1908", "MIMP", "BIHAR_SP", "EQM", "SCERT Bihar Freedom Struggle (History_INM CH 8)"),
    _g(56, "TRE 1.0", 40, 3, "Bihar Freedom Organizations", "Anushilan Samiti Patna (1913) -> Sanyal", "MIMP", "BIHAR_SP", "EQM", "SCERT Bihar Freedom Struggle (History_INM CH 8)"),
    _g(57, "TRE 2.0", 63, 3, "Bihar 1857 Revolt", "Patna/Ara/Shahabad 1857 -> Kunwar Singh", "MIMP", "BIHAR_SP", "EQM", "SCERT VIII/X & NCERT VIII Ch 5 (History_INM CH 1)"),
    _g(58, "TRE 2.0", 64, 3, "Bengal Partition & Swadeshi", "Partition effective -> 16 Oct 1905", "MIMP", "NCERT_STD", "EQM", "NCERT XII / Modern History (History_INM CH 4)"),
    _g(59, "TRE 2.0", 65, 3, "Gandhian Mass Movements", "Quit India Resolution -> 8 Aug 1942", "MIMP", "NCERT_STD", "EQM", "NCERT X/XII Quit India (History_INM CH 7)"),
    _g(60, "TRE 2.0", 66, 3, "Colonial Policy", "Long British rule -> Divide and Rule", "IMP", "NCERT_STD", "EQM", "Modern Indian History (History_INM CH 4)"),
    _g(61, "TRE 2.0", 67, 3, "1857 Revolt & Crown Act", "Queen Victoria Proclamation -> 1 Nov 1858", "MIMP", "NCERT_STD", "EQM", "NCERT VIII Ch 5 / SCERT (History_INM CH 1)"),
    _g(62, "TRE 2.0", 68, 3, "Socio-Religious Reforms", "Rammohan/Dayanand/Vivekananda (Opt D)", "MIMP", "NCERT_STD", "CBM", "NCERT VIII Ch 8/9 Reforms (History_INM CH 2)"),
    _g(63, "TRE 2.0", 69, 3, "Early Nationalism & INC", "Unofficial Ambassador -> Dadabhai Naoroji", "MIMP", "NCERT_STD", "EQM", "Modern History Early INC (History_INM CH 3)"),
    _g(64, "TRE 2.0", 70, 3, "Constitutional Acts", "GOI Act 1935 Charter of Slavery (Nehru Opt E)", "IMP", "NCERT_STD", "CBM", "NCERT XII / Modern History (History_INM CH 7)"),
    _g(65, "TRE 3.0", 53, 3, "Bihar Gandhian Satyagraha", "Champaran 1917 ally -> Rajendra Prasad", "MIMP", "BIHAR_SP", "EQM", "NCERT X/XII & Bihar SCERT (History_INM CH 6)"),
    _g(66, "TRE 3.0", 62, 3, "Gandhian Era & Milestones", "Viceroy in Jallianwala 1919 -> Chelmsford", "MIMP", "NCERT_STD", "EQM", "NCERT X Nationalism in India (History_INM CH 6)"),
    _g(67, "TRE 3.0", 63, 3, "Early Nationalism & INC", "First INC President -> W. C. Bonnerjee", "MIMP", "NCERT_STD", "EQM", "NCERT VIII Ch 9 (History_INM CH 3)"),
    _g(68, "TRE 3.0", 64, 3, "Early Nationalism & INC", "Grand Old Man of India -> Dadabhai Naoroji", "MIMP", "NCERT_STD", "EQM", "NCERT VIII / Modern History (History_INM CH 3)"),
    _g(69, "TRE 3.0", 65, 3, "Gandhian Mass Movements", "Movements started by Gandhi (Quit & NCM Opt D)", "MIMP", "NCERT_STD", "CBM", "NCERT X/XII Gandhi Era (History_INM CH 6/7)"),
    _g(70, "TRE 3.0", 66, 3, "Peasant & Mass Satyagrahas", "Bardoli Satyagraha 1928 -> Patel", "MIMP", "NCERT_STD", "EQM", "NCERT X / Modern History (History_INM CH 6)"),
    _g(71, "TRE 3.0", 67, 3, "Home Rule Movement", "Not associated with Home Rule -> Opt E", "IMP", "NCERT_STD", "CBM", "Modern History 1916 Home Rule (History_INM CH 4)"),
    _g(72, "TRE 3.0", 68, 3, "Bihar Peasant Organizations", "AIKS 1936 Bihar -> Swami Sahajanand Saraswati", "MIMP", "BIHAR_SP", "EQM", "SCERT Bihar Kisan Sabha (History_INM CH 8)"),

    # ==================== SEC 4: GEOGRAPHY, ENVIRONMENT & BIHAR (73..96) ====================
    _g(73, "TRE 1.0", 25, 4, "Power & Resources Map", "Thermal plants East-West (Namrup..Kota)", "IMP", "NCERT_STD", "CBM", "NCERT X/XII Energy Resources (Geo_Notes CH 5)"),
    _g(74, "TRE 1.0", 26, 4, "Climate & Monsoon", "India climate per Trewartha (Subtropical monsoon)", "IMP", "NCERT_STD", "EQM", "NCERT XI Physical/India Env (Geo_Notes CH 4)"),
    _g(75, "TRE 1.0", 27, 4, "Climate & Monsoon", "SW monsoon withdrawal Hyderabad -> 15 Oct", "IMP", "NCERT_STD", "EQM", "NCERT IX Ch 4 / XI Ch 4 Climate (Geo_Notes CH 4)"),
    _g(76, "TRE 1.0", 28, 4, "Census & Demographics", "Max urbanization state -> Goa", "MIMP", "NCERT_STD", "EQM", "Census 2011 / NCERT XII (Geo_Notes CH 5)"),
    _g(77, "TRE 1.0", 29, 4, "Indian Physiography", "Malnad region -> Karnataka Plateau", "IMP", "NCERT_STD", "EQM", "NCERT IX/XI Physiography (Geo_Notes CH 2)"),
    _g(78, "TRE 1.0", 30, 4, "Indian Physiography", "South Peninsular Upland -> Gondwana Land", "MIMP", "NCERT_STD", "EQM", "NCERT IX Ch 2 Physical Features (Geo_Notes CH 1)"),
    _g(79, "TRE 1.0", 31, 4, "Bihar Census & Geography", "Bihar % of India population -> 8.58%", "MIMP", "BIHAR_SP", "EQM", "Bihar Census 2011 / SCERT (Geo_Notes CH 6)"),
    _g(80, "TRE 1.0", 32, 4, "Bihar Districts & Rivers", "South of Ganga mismatch -> Patna-Vaishali", "MIMP", "BIHAR_SP", "CBM", "Bihar Political/River Map SCERT (Geo_Notes CH 6)"),
    _g(81, "TRE 2.0", 55, 4, "Indian Physiography", "Physiographic area ascending order", "MIMP", "NCERT_STD", "CBM", "NCERT IX/XI Physiographic Units (Geo_Notes CH 2)"),
    _g(82, "TRE 2.0", 56, 4, "Indian Physiography", "North-South: Karakoram-Ladakh-Zanskar-Pir Panjal", "MIMP", "NCERT_STD", "EQM", "NCERT IX Ch 2 / XI Ch 2 (Geo_Notes CH 2)"),
    _g(83, "TRE 2.0", 57, 4, "Climate & Cyclones", "Monsoon cyclones origin -> 10N to 15N", "IMP", "NCERT_STD", "EQM", "NCERT XI India Physical Env (Geo_Notes CH 4)"),
    _g(84, "TRE 2.0", 58, 4, "Hazards & Physiography", "Not landslide-prone -> Eastern Ghats", "IMP", "NCERT_STD", "EQM", "NCERT XI Ch 7 Natural Hazards (Geo_Notes CH 2)"),
    _g(85, "TRE 2.0", 59, 4, "Climate & Cyclones", "Violent tropical cyclones -> Coromandel Coast", "MIMP", "NCERT_STD", "EQM", "NCERT IX/XI Climate & Coasts (Geo_Notes CH 4)"),
    _g(86, "TRE 2.0", 60, 4, "Soils & Conservation", "Deep clayey channels -> Gully erosion", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 1 Resources & Dev (Geo_Notes CH 3)"),
    _g(87, "TRE 2.0", 61, 4, "Climate & Monsoon", "Oct-Nov heavy rain -> Coromandel Coast", "MIMP", "NCERT_STD", "EQM", "NCERT IX Ch 4 Retreating Monsoon (Geo_Notes CH 4)"),
    _g(88, "TRE 2.0", 62, 4, "Agriculture & Crops", "Fruits & vegetables -> Horticulture", "IMP", "NCERT_STD", "EQM", "NCERT X Ch 4 Agriculture (Geo_Notes CH 5)"),
    _g(89, "TRE 3.0", 54, 4, "Solar System & Earth", "Moon-like planet -> Mercury", "IMP", "NCERT_STD", "EQM", "NCERT VI/VIII Solar System (Geo_Notes CH 1)"),
    _g(90, "TRE 3.0", 55, 4, "World Geography / Evolution", "Origin place of man -> Rift Valley of Africa", "IMP", "NCERT_STD", "EQM", "NCERT/SCERT Human Evolution (Geo_Notes CH 7)"),
    _g(91, "TRE 3.0", 56, 4, "Human Settlements", "Dry-point settlement in India (Opt D)", "IMP", "NCERT_STD", "CBM", "NCERT XII Fundamentals/India People (Geo_Notes CH 5)"),
    _g(92, "TRE 3.0", 57, 4, "Bihar Agriculture", "Max paddy production Bihar -> Rohtas", "MIMP", "BIHAR_SP", "EQM", "Bihar Eco Survey / SCERT (Geo_Notes CH 6)"),
    _g(93, "TRE 3.0", 58, 4, "World Geography", "Mountain where Tehran lies -> Alborz", "IMP", "CA_STATIC", "EQM", "World Atlas Static Fact (Geo_Notes CH 7)"),
    _g(94, "TRE 3.0", 59, 4, "Indian Physiography", "Highest peak Eastern Ghats -> Jindhagada (Opt E)", "MIMP", "NCERT_STD", "CBM", "NCERT IX Ch 2 vs Latest Survey (Geo_Notes CH 2)"),
    _g(95, "TRE 3.0", 60, 4, "Environment & Flora-Fauna", "Not valid forest depletion cause -> Grazing/fuel", "MIMP", "NCERT_STD", "EQM", "NCERT X Ch 2 Forest & Wildlife (Geo_Notes CH 4)"),
    _g(96, "TRE 3.0", 61, 4, "Bihar Agro-Industry", "Max silk textile Bihar -> Bhagalpur", "MIMP", "BIHAR_SP", "EQM", "Bihar Special / SCERT (Geo_Notes CH 6)"),

    # ==================== SEC 5: CURRENT AFFAIRS, POLITY & GA (97..118) ====================
    _g(97, "TRE 1.0", 17, 5, "Bihar Culture & Governance", "Gyan Deepak author -> Dariya Saheb", "IMP", "BIHAR_SP", "EQM", "Bihar Heritage / SCERT (Polity_GA CH 8)"),
    _g(98, "TRE 1.0", 18, 5, "Polity, Schemes & Digital India", "UTSAH portal launched by -> UGC", "IMP", "CA_STATIC", "EQM", "2023 Current Affairs Higher Ed (Polity_GA CH 5)"),
    _g(99, "TRE 1.0", 19, 5, "ISRO Space & Clean Energy", "APJ Abdul Kalam Satellite Mission -> 19 Feb 2023", "IMP", "CA_STATIC", "EQM", "2023 Current Affairs Space (Polity_GA CH 6)"),
    _g(100, "TRE 1.0", 20, 5, "ISRO Space & Clean Energy", "1st pure green hydrogen plant -> Jorhat (Opt E)", "MIMP", "CA_STATIC", "CBM", "2022-23 India Energy Current Affairs (Polity_GA CH 5)"),
    _g(101, "TRE 1.0", 21, 5, "International Summits, UN & Politics", "UN International Year of Millets -> 2023", "MIMP", "CA_STATIC", "EQM", "2023 Global Current Affairs (Polity_GA CH 7)"),
    _g(102, "TRE 1.0", 22, 5, "Awards, Cinema, Sports & Culture CA", "2022 Nobel Peace Prize -> Ales Bialiatski", "IMP", "CA_STATIC", "EQM", "2022-23 Nobel Current Affairs (Polity_GA CH 7)"),
    _g(103, "TRE 1.0", 23, 5, "Bihar Culture & Governance", "Bihar OBC Commission Chair -> Justice Sanjay Kumar", "IMP", "BIHAR_SP", "EQM", "Bihar State Current Affairs (Polity_GA CH 4)"),
    _g(104, "TRE 1.0", 24, 5, "Bihar Culture & Governance", "First Bhojpuri movie -> Ganga Maiya Tohe...", "IMP", "BIHAR_SP", "EQM", "Bihar Static Culture (Polity_GA CH 8)"),
    _g(105, "TRE 2.0", 47, 5, "Awards, Cinema, Sports & Culture CA", "Creator of Twitter Blue Bird 2012 -> Martin Grasser", "IMP", "CA_STATIC", "EQM", "2023 Tech Current Affairs (Polity_GA CH 7)"),
    _g(106, "TRE 2.0", 48, 5, "Awards, Cinema, Sports & Culture CA", "Director of Oppenheimer -> Christopher Nolan", "IMP", "CA_STATIC", "EQM", "2023 Global Cinema CA (Polity_GA CH 7)"),
    _g(107, "TRE 2.0", 49, 5, "Awards, Cinema, Sports & Culture CA", "2026 CWG host withdrew -> Victoria, Australia", "MIMP", "CA_STATIC", "EQM", "2023 Sports Current Affairs (Polity_GA CH 7)"),
    _g(108, "TRE 2.0", 50, 5, "Polity, Schemes & Digital India", "I.N.D.I.A. alliance full form", "IMP", "CA_STATIC", "EQM", "2023 Indian Political CA (Polity_GA CH 3)"),
    _g(109, "TRE 2.0", 51, 5, "ISRO Space & Clean Energy", "Chandrayaan-2 to 3 message -> Welcome, buddy", "MIMP", "CA_STATIC", "EQM", "Aug 2023 ISRO Current Affairs (Polity_GA CH 6)"),
    _g(110, "TRE 2.0", 52, 5, "International Summits, UN & Politics", "1989 China President key -> Jiang Zemin", "IMP", "CA_STATIC", "EQM", "Static GK World Politics (Polity_GA CH 7)"),
    _g(111, "TRE 2.0", 53, 5, "International Summits, UN & Politics", "Ireland PM 2nd term -> Leo Varadkar", "IMP", "CA_STATIC", "EQM", "2023 International CA (Polity_GA CH 7)"),
    _g(112, "TRE 2.0", 54, 5, "International Summits, UN & Politics", "African Union Chair G20 -> Azali Assoumani", "MIMP", "CA_STATIC", "EQM", "Sep 2023 G20 India CA (Polity_GA CH 7)"),
    _g(113, "TRE 3.0", 47, 5, "Polity, Schemes & Digital India", "CAA 2024 processing -> Postal + Census (Opt D)", "MIMP", "CA_STATIC", "CBM", "2024 Polity/Citizenship CA (Polity_GA CH 1)"),
    _g(114, "TRE 3.0", 48, 5, "Polity, Schemes & Digital India", "UPI launched Feb 2024 in -> Mauritius", "MIMP", "CA_STATIC", "EQM", "2024 Fintech Current Affairs (Polity_GA CH 5)"),
    _g(115, "TRE 3.0", 49, 5, "ISRO Space & Clean Energy", "ISRO 2024 astronaut craft -> Gaganyaan", "MIMP", "CA_STATIC", "EQM", "2024 Space Current Affairs (Polity_GA CH 6)"),
    _g(116, "TRE 3.0", 50, 5, "International Summits, UN & Politics", "Not a G7 member -> Russia", "MIMP", "CA_STATIC", "EQM", "Static/CA Groupings (Polity_GA CH 7)"),
    _g(117, "TRE 3.0", 51, 5, "ISRO Space & Clean Energy", "Green hydrogen process -> Electrolysis", "MIMP", "NCERT_STD", "EQM", "NCERT X/XII & Energy CA (Polity_GA CH 5)"),
    _g(118, "TRE 3.0", 52, 5, "Economy & Global Indices", "2024 Cost of Living cheaper than India -> Pakistan", "IMP", "CA_STATIC", "EQM", "2024 Global Index CA (Polity_GA CH 6)"),
]


def compute_gs_metrics() -> dict:
    assert len(GS_RECORDS_118) == 118
    seen = set()
    for r in GS_RECORDS_118:
        k = (r["exam"], r["qno"])
        assert k not in seen, f"Dup {k}"
        seen.add(k)
        assert r["src"] in ("NCERT_STD", "BIHAR_SP", "CA_STATIC")
        assert r["depth"] in ("EQM", "CBM")

    out = {}
    for ex in ("TRE 1.0", "TRE 2.0", "TRE 3.0"):
        sub = [r for r in GS_RECORDS_118 if r["exam"] == ex]
        out[ex] = {
            "total": len(sub),
            "sec1": sum(1 for r in sub if r["sec"] == 1),
            "sec2": sum(1 for r in sub if r["sec"] == 2),
            "sec3": sum(1 for r in sub if r["sec"] == 3),
            "sec4": sum(1 for r in sub if r["sec"] == 4),
            "sec5": sum(1 for r in sub if r["sec"] == 5),
            "NCERT_STD": sum(1 for r in sub if r["src"] == "NCERT_STD"),
            "BIHAR_SP": sum(1 for r in sub if r["src"] == "BIHAR_SP"),
            "CA_STATIC": sum(1 for r in sub if r["src"] == "CA_STATIC"),
            "EQM": sum(1 for r in sub if r["depth"] == "EQM"),
            "CBM": sum(1 for r in sub if r["depth"] == "CBM"),
        }
    out["ALL"] = {k: sum(out[ex][k] for ex in ("TRE 1.0", "TRE 2.0", "TRE 3.0")) for k in out["TRE 1.0"]}
    return out


if __name__ == "__main__":
    import pprint
    pprint.pprint(compute_gs_metrics())
