"""
Build BPSC TRE 4.0 Part II (General Studies-40) Practice Model Papers 04 & 05
and run full quality & formatting audit across all 5 Model Papers (01-05):
  - Model_Paper_04.pdf (Bihar Special, Modern Chronology & Applied Science Mock)
  - Model_Paper_05.pdf (Grand Final Full-Length Merit Mock Test)
"""
from __future__ import annotations

import os
import sys

import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gs_model_paper_engine import MODEL_PAPER_ROOT, PART2_ROOT, ROOT, render_model_paper_pdf

D_OPT = "More than one of the above"
E_OPT = "None of the above"


def _sec(code: str, name: str, short: str, prio: str, focus: str, qs: list) -> dict:
    return {"code": code, "name": name, "short": short, "prio": prio, "focus": focus, "questions": qs}


# ==============================================================================
# MODEL PAPER 04 — Bihar Special, Modern Chronology & Applied Science (Q1 - Q40)
# ==============================================================================
PAPER_04 = {
    "paper_no": 4,
    "out_name": "Model_Paper_04.pdf",
    "title": "BPSC TRE 4.0 Part II — Model Practice Paper 04",
    "subtitle": "Full-Length 40-Question Special Mock: Bihar Movements, Trigonometry/Alligation, Genetics & Constitution",
    "theme_focus": "High-Repeat Bihar History/Geography, Applied Science & Mixed Aptitude",
    "sections": [
        _sec("A", "Elementary Mathematics & Quantitative Aptitude", "Sec A: Math (Q1-8)", "MIMP",
             "AP/GP, Mixture Alligation, Dishonest Weight, Mensuration & Trig", [
                 (1, "MIMP", "Mixture/Alligation", "In what ratio must rice at Rs 32/kg be mixed with rice at Rs 44/kg so that the mixture is worth Rs 36/kg?",
                  ["2 : 1", "1 : 2", "3 : 2", D_OPT, E_OPT], 0,
                  "Alligation: Cheap/Dear = (44 - 36) : (36 - 32) = 8 : 4 = 2 : 1."),
                 (2, "MIMP", "Profit & Loss", "A dishonest dealer professes to sell goods at cost price but uses an 800 gm weight instead of 1 kg. His gain percentage is:",
                  ["20 %", "25 %", "15 %", D_OPT, E_OPT], 1,
                  "Gain% = [(True Wt - False Wt) / False Wt] * 100 = (200 / 800) * 100 = 25%."),
                 (3, "MIMP", "Time & Work", "15 men complete a road repair in 16 days. How many days will 24 men take to complete the exact same job?",
                  ["12 days", "10 days", "8 days", D_OPT, E_OPT], 1,
                  "M1 * D1 = M2 * D2 -> 15 * 16 = 24 * D2 -> D2 = 240 / 24 = 10 days (inverse proportion xy = k)."),
                 (4, "IMP", "Compound Interest", "A sum placed at Compound Interest doubles in 4 years. In how many years will it become 8 times itself at the same rate?",
                  ["16 years", "12 years", "32 years", D_OPT, E_OPT], 1,
                  "8 = 2^3. Since it multiplies by 2 every 4 years, 3 doublings take 3 * 4 = 12 years."),
                 (5, "MIMP", "AP Progressions", "Find the sum of all natural numbers from 1 to 50:",
                  ["1250", "1275", "1300", D_OPT, E_OPT], 1,
                  "Sum of first n natural numbers = n(n + 1)/2 = 50 * 51 / 2 = 25 * 51 = 1275."),
                 (6, "MIMP", "Mensuration", "A solid metallic sphere of radius 6 cm is melted and recast into small spheres of radius 2 cm. How many small spheres are formed?",
                  ["9", "18", "27", D_OPT, E_OPT], 2,
                  "Conserve volume: n = (4/3 pi R^3) / (4/3 pi r^3) = (R / r)^3 = (6 / 2)^3 = 3^3 = 27 small spheres."),
                 (7, "IMP", "Trigonometry", "If tan(theta) = sqrt(3) for an acute angle theta, what is the value of sin(theta) + cos(theta)?",
                  ["(sqrt(3) + 1) / 2", "sqrt(3) / 2", "1 / 2", D_OPT, E_OPT], 0,
                  "tan(theta) = sqrt(3) implies theta = 60 deg. Thus sin 60 + cos 60 = sqrt(3)/2 + 1/2 = (sqrt(3) + 1)/2."),
                 (8, "IMP", "Probability", "Two fair dice are rolled simultaneously. What is the probability of getting a sum equal to 7?",
                  ["1/12", "1/6", "5/36", D_OPT, E_OPT], 1,
                  "Out of 36 outcomes, 6 pairs give sum 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1). Probability = 6/36 = 1/6."),
             ]),
        _sec("B", "General Science (Physics, Chemistry & Biology)", "Sec B: Science (Q9-16)", "MIMP",
             "Sound Echo, Nuclear Moderators, Alloys, Organic Hydrocarbons & Genetics", [
                 (9, "MIMP", "Sound Waves", "What is the minimum distance required between a speaker and a reflecting wall to hear a distinct echo at 22 deg C (speed ~344 m/s)?",
                  ["17.2 m", "34.4 m", "10.0 m", D_OPT, E_OPT], 0,
                  "Human ear persists sound for 0.1 s. Distance = 344 * 0.1 = 34.4 m round trip -> wall distance = 34.4 / 2 = 17.2 m."),
                 (10, "IMP", "Nuclear Reactor", "In nuclear fission reactors, which substance acts as a 'Moderator' to slow down fast neutrons?",
                  ["Heavy water (D2O)", "Graphite", "Sodium chloride", D_OPT, E_OPT], 3,
                  "Both Heavy water (D2O) and Graphite slow neutrons as moderators (Boron/Cadmium act as control rods) -> (D) More than one!"),
                 (11, "MIMP", "Food Preservation", "Food-packaging cans are electroplated with Tin (Sn) rather than Zinc (Zn) because:",
                  ["Tin is costlier than Zinc", "Zinc is more reactive than Tin", "Tin has a higher melting point than Steel", D_OPT, E_OPT], 1,
                  "Zinc sits above Tin in the reactivity series and would react with food acids, contaminating canned food."),
                 (12, "MIMP", "Hydrocarbons", "What is the general molecular formula for saturated Alkanes (e.g., Methane, Ethane, Propane)?",
                  ["Cn H2n", "Cn H2n+2", "Cn H2n-2", D_OPT, E_OPT], 1,
                  "Alkanes = Cn H2n+2; Alkenes = Cn H2n; Alkynes = Cn H2n-2."),
                 (13, "MIMP", "Everyday Chemistry", "Vinegar used in cooking is essentially a 5% to 8% aqueous solution of which organic acid?",
                  ["Citric acid", "Acetic (Ethanoic) acid", "Tartaric acid", D_OPT, E_OPT], 1,
                  "Vinegar = Dilute Acetic / Ethanoic acid (CH3COOH); Lemon = Citric; Tamarind = Tartaric."),
                 (14, "MIMP", "Botany", "Which plant tissue is specifically responsible for transporting water and dissolved minerals upward from roots to leaves?",
                  ["Phloem", "Xylem", "Cambium", D_OPT, E_OPT], 1,
                  "Xylem conducts water &amp; minerals unidirectionally upward; Phloem translocates prepared sugars bidirectionally."),
                 (15, "MIMP", "Human Blood", "Which human blood group is termed the 'Universal Recipient' because it lacks plasma anti-A and anti-B antibodies?",
                  ["O negative", "AB positive", "B positive", D_OPT, E_OPT], 1,
                  "AB+ receives from all ABO/Rh groups (Universal Recipient); O- is Universal Donor."),
                 (16, "IMP", "Endocrine Glands", "Iodine deficiency in the diet impairs Thyroxine hormone synthesis by which endocrine gland, leading to Goitre?",
                  ["Adrenal gland", "Thyroid gland", "Pituitary gland", D_OPT, E_OPT], 1,
                  "The Thyroid gland in the neck requires dietary Iodine to produce Thyroxine; deficiency enlarges the gland (Goitre)."),
             ]),
        _sec("C", "Indian National Movement (INM)", "Sec C: History INM (Q17-23)", "MIMP",
             "1857 Bihar, Bankipur 1912, Patna Anushilan, Socialists, Azad Dasta & 1942", [
                 (17, "MIMP", "1857 Bihar", "While Babu Kunwar Singh led Ara-Jagdishpur in 1857, who led the July 1857 anti-British uprising inside Patna City?",
                  ["Amar Singh", "Pir Ali", "Hare Krishna Singh", D_OPT, E_OPT], 1,
                  "Bookseller Pir Ali Khan led the heroic 3 July 1857 uprising in Patna; Kunwar Singh led Danapur-Ara-Shahabad."),
                 (18, "MIMP", "Bihar INC 1912", "Where in Bihar was the 27th Session of the Indian National Congress held in 1912 under R. N. Mudholkar?",
                  ["Gaya", "Bankipur (Patna)", "Bhagalpur", D_OPT, E_OPT], 1,
                  "The 1912 INC session was held at Bankipur (Patna) with R. N. Mudholkar presiding and Mazharul Haq as Reception Chair."),
                 (19, "MIMP", "Patna Anushilan", "Who founded a branch of the revolutionary Anushilan Samiti in Patna in 1913?",
                  ["Rash Behari Bose", "Sachindra Nath Sanyal", "Batukeshwar Dutt", D_OPT, E_OPT], 1,
                  "Sachindra Nath Sanyal opened the Patna Anushilan Samiti branch in 1913, recruiting students largely from B. N. College."),
                 (20, "MIMP", "Bihar Socialist", "Who were the key founders of the Bihar Socialist Party formed in 1931 (and later CSP 1934)?",
                  ["Phulan Prasad Varma &amp; Jayaprakash Narayan", "Raj Kumar Shukla &amp; Sahajanand", "Anugrah Narayan &amp; Sri Krishna Sinha", D_OPT, E_OPT], 0,
                  "Phulan Prasad Varma and Jayaprakash Narayan (along with Ganga Sharan Sinha, Rambriksh Benipuri) formed Bihar Socialist Party in 1931."),
                 (21, "MIMP", "Lahore 1929", "At which historic December 1929 INC session on the banks of River Ravi was 'Purna Swaraj' declared?",
                  ["Calcutta Session", "Lahore Session", "Karachi Session", D_OPT, E_OPT], 1,
                  "Jawaharlal Nehru presided over the December 1929 Lahore Session, declaring Purna Swaraj and observing 26 Jan 1930 as Independence Day."),
                 (22, "MIMP", "Quit India Bihar", "After escaping Hazaribagh Central Jail in November 1942, Jayaprakash Narayan organized which underground guerrilla force in Nepal Terai?",
                  ["Hindustan Republican Army", "Azad Dasta", "Forward Bloc", D_OPT, E_OPT], 1,
                  "JP Narayan formed Azad Dasta (Freedom Brigade) at Bakri ka Tapu (Nepal Terai) during the 1942 Quit India Movement."),
                 (23, "IMP", "Cabinet Mission", "Which 1946 British delegation formulated the plan for India's Constituent Assembly and Interim Government?",
                  ["Simon Commission", "Cripps Mission", "Cabinet Mission", D_OPT, E_OPT], 2,
                  "The Cabinet Mission (1946: Pethick-Lawrence, Stafford Cripps, A. V. Alexander) enabled the Constituent Assembly."),
             ]),
        _sec("D", "Geography & Environment", "Sec D: Geography (Q24-28)", "IMP",
             "Weathering/Soils, Thermal Sequence, Agri Revolutions, Bihar Crops & World Ranges", [
                 (24, "MIMP", "Power Projects", "Arrange the following thermal power projects of India from East to West: 1. Kota  2. Namrup  3. Obra  4. Parichha:",
                  ["2, 3, 4, 1", "2, 4, 3, 1", "1, 4, 3, 2", D_OPT, E_OPT], 0,
                  "From East to West: Namrup (Assam, 2) -> Obra (Sonbhadra UP, 3) -> Parichha (Jhansi UP, 4) -> Kota (Rajasthan, 1)."),
                 (25, "IMP", "World Geography", "Tehran, the capital city of Iran, sits along the southern foothills of which mountain range?",
                  ["Zagros", "Alborz (Elburz)", "Caucasus", D_OPT, E_OPT], 1,
                  "Tehran lies at the southern foot of the Alborz Mountains (verified BPSC TRE 3.0 geography question!)."),
                 (26, "MIMP", "Bihar Economy", "Which district of Bihar is known as the 'Rice Bowl of Bihar' for leading the state in paddy production?",
                  ["Nalanda", "Rohtas", "Madhubani", D_OPT, E_OPT], 1,
                  "Rohtas leads Bihar in paddy &amp; wheat output due to fertile alluvial tracts and Sone canal irrigation."),
                 (27, "IMP", "Revolutions", "Which pair matches Agricultural Revolution and its pioneer in India?",
                  ["White Revolution (Milk) — Dr. Verghese Kurien", "Green Revolution (Grains) — Dr. M. S. Swaminathan", "Blue Revolution — Iron Ore Mining", D_OPT, E_OPT], 3,
                  "Both (A) White Revolution (Kurien) and (B) Green Revolution (Swaminathan) are correctly matched; Blue = Fisheries -> (D)!"),
                 (28, "IMP", "Bihar Lakes", "Kanwar Lake (Kabar Tal), Bihar's first Ramsar Wetland site and an oxbow lake of Burhi Gandak, is located in:",
                  ["Darbhanga", "Begusarai", "Katihar", D_OPT, E_OPT], 1,
                  "Kabar Tal / Kanwar Lake Bird Sanctuary lies in Begusarai district, Bihar."),
             ]),
        _sec("E", "General Studies — Indian Polity & Economy", "Sec E: Polity/Econ (Q29-32)", "MIMP",
             "Constitutional Articles, Joint Sitting, Official Languages & Banking", [
                 (29, "MIMP", "Parliament", "Which Article authorizes the President of India to summon a Joint Sitting of Lok Sabha and Rajya Sabha to resolve a legislative deadlock?",
                  ["Article 108", "Article 110", "Article 123", D_OPT, E_OPT], 0,
                  "Article 108 provides for Joint Sitting (presided over by Lok Sabha Speaker); Art 110 = Money Bill; Art 123 = President Ordinance."),
                 (30, "MIMP", "Languages", "By the 92nd Constitutional Amendment (2003), which four languages—including one widely spoken in Bihar—were added to the 8th Schedule?",
                  ["Bodo, Dogri, Maithili, Santhali", "Konkani, Manipuri, Nepali, Sindhi", "Bhojpuri, Magahi, Maithili, Angika", D_OPT, E_OPT], 0,
                  "The 92nd Amendment (2003) added Bodo, Dogri, Maithili (Bihar), and Santhali, bringing the 8th Schedule total to 22 languages."),
                 (31, "MIMP", "Judiciary", "What is the mandatory constitutional retirement age for Judges of the Supreme Court and High Courts respectively?",
                  ["62 yrs and 65 yrs", "65 yrs and 62 yrs", "65 yrs and 60 yrs", D_OPT, E_OPT], 1,
                  "Supreme Court Judges retire at age 65 (Art 124); High Court Judges retire at age 62 (Art 217)."),
                 (32, "IMP", "Development Banks", "Which apex rural development bank was established in July 1982 on the recommendation of the Sivaraman Committee?",
                  ["SIDBI", "NABARD", "EXIM Bank", D_OPT, E_OPT], 1,
                  "NABARD (National Bank for Agriculture and Rural Development) was founded on 12 July 1982 (Sivaraman Committee)."),
             ]),
        _sec("F", "Mental Ability & Reasoning", "Sec F: Reasoning (Q33-36)", "MIMP",
             "Word-Replace Coding, Circular/Rank Swap, Calendar Leap & Dice Rotation", [
                 (33, "MIMP", "Word Coding", "If 'White' is called 'Blue', 'Blue' is called 'Red', 'Red' is called 'Yellow', and 'Yellow' is called 'Green', what is the colour of clear sky?",
                  ["Blue", "Red", "Yellow", D_OPT, E_OPT], 1,
                  "Clear sky is Blue; here 'Blue' is called 'Red' -> Stop after 1 hop -> Answer is Red!"),
                 (34, "MIMP", "Calendar", "What day of the week fell on 15 August 1947 (India's Independence Day)?",
                  ["Thursday", "Friday", "Saturday", D_OPT, E_OPT], 1,
                  "Odd days: 1600 yrs (0) + 300 yrs (1) + 46 yrs (11 leap + 35 ord = 57 -> 1 odd) + Jan..15 Aug 1947 (3+0+3+2+3+2+3+1 = 17 -> 3). Total = 5 = Friday!"),
                 (35, "IMP", "Rank Swap", "In a queue, Aman is 10th from left and Bina is 14th from right. After swapping spots, Aman becomes 17th from left. Total persons in queue?",
                  ["30", "31", "24", D_OPT, E_OPT], 0,
                  "New total = Aman's new left rank + Bina's old right rank - 1 = 17 + 14 - 1 = 30 persons."),
                 (36, "IMP", "Standard Dice", "In a Standard Dice (where opposite faces sum to 7), which digit MUST lie opposite to 2?",
                  ["4", "5", "6", D_OPT, E_OPT], 1,
                  "Standard Dice opposite pairs satisfy Sum = 7: (1-6), (2-5), (3-4). Thus 5 lies opposite 2."),
             ]),
        _sec("G", "Bihar GK & Current Affairs", "Sec G: Bihar/Current (Q37-40)", "MIMP",
             "Bihar Census Density, Silk/Art, Modern Nalanda Campus & NEP 2020", [
                 (37, "MIMP", "Bihar Census 2011", "Per Census 2011, which state in India had the HIGHEST population density (persons per sq km)?",
                  ["West Bengal", "Bihar", "Uttar Pradesh", D_OPT, E_OPT], 1,
                  "Bihar topped all Indian states with a population density of 1,106 persons/sq km (Census 2011), ahead of West Bengal (1,028)."),
                 (38, "MIMP", "Bihar Art/Culture", "Famous folk dramatist Bhikhari Thakur, celebrated as the 'Shakespeare of Bhojpuri', created which iconic Bhojpuri folk theatre?",
                  ["Jat-Jatin", "Bidesia", "Sama Chakeva", D_OPT, E_OPT], 1,
                  "Bhikhari Thakur (Chhapra/Saran) founded Bidesia folk theatre highlighting migrant workers' social struggles."),
                 (39, "IMP", "Education Policy", "Under the National Education Policy (NEP) 2020, the traditional 10+2 school structure is replaced by which curricular structure?",
                  ["5 + 3 + 3 + 4", "4 + 4 + 2 + 2", "5 + 4 + 3 + 2", D_OPT, E_OPT], 0,
                  "NEP 2020 introduces the 5 + 3 + 3 + 4 framework (Foundational 5, Preparatory 3, Middle 3, Secondary 4)."),
                 (40, "IMP", "Bihar Milestone", "In June 2024, the new Net-Zero international campus of Nalanda University was inaugurated near which ancient site in Bihar?",
                  ["Vaishali", "Rajgir (Nalanda)", "Vikramshila (Bhagalpur)", D_OPT, E_OPT], 1,
                  "The modern Nalanda University campus at Rajgir (Nalanda district) was formally inaugurated in June 2024."),
             ]),
    ],
}


# ==============================================================================
# MODEL PAPER 05 — Grand Final Full-Length Merit Mock Test (Q1 - Q40)
# ==============================================================================
PAPER_05 = {
    "paper_no": 5,
    "out_name": "Model_Paper_05.pdf",
    "title": "BPSC TRE 4.0 Part II — Model Practice Paper 05",
    "subtitle": "Grand Final Full-Length 40-Question Simulation Test: Complete Syllabus Coverage Across All 7 Sections",
    "theme_focus": "Mixed Speed, Exam-Day Accuracy & High-Probability TRE 4.0 Topics",
    "sections": [
        _sec("A", "Elementary Mathematics & Quantitative Aptitude", "Sec A: Math (Q1-8)", "MIMP",
             "Unit Digits, Recurring Fractions, Ages, Leaving Work, Trains & Cones", [
                 (1, "MIMP", "Unit Digit", "What is the unit digit in the product (247)^13 * (134)^22 ?",
                  ["2", "4", "8", D_OPT, E_OPT], 0,
                  "Unit digit of 7^13: 13 mod 4 = 1 -> 7^1 = 7. Unit digit of 4^22 (even power) = 6. Product 7 * 6 = 42 -> Unit digit = 2!"),
                 (2, "IMP", "Recurring Decimals", "Express the pure recurring decimal 0.363636... in simplest fractional form p/q:",
                  ["9/25", "4/11", "36/99", D_OPT, E_OPT], 3,
                  "0.36(bar) = 36/99 (C), which simplifies by dividing by 9 to 4/11 (B)! Since BOTH (B) and (C) match numerically -> (D) More than one!"),
                 (3, "MIMP", "Ages & Ratio", "The present age ratio of A and B is 4 : 5. After 6 years, the ratio becomes 5 : 6. Find A's present age:",
                  ["20 years", "24 years", "30 years", D_OPT, E_OPT], 1,
                  "Both parts increase by +1 unit (4->5, 5->6) over 6 years, so 1 unit = 6 years! Present age of A = 4 * 6 = 24 years."),
                 (4, "MIMP", "Work & Leaving", "A can finish work in 12 days and B in 15 days. Both work together for 4 days, then A leaves. How long will B take for the rest?",
                  ["6 days", "8 days", "10 days", D_OPT, E_OPT], 0,
                  "Work = LCM(12,15) = 60 units. Eff(A)=5, Eff(B)=4. 4 days joint = 4*(5+4) = 36 units. Remaining = 24 units -> B finishes in 24/4 = 6 days!"),
                 (5, "IMP", "Simple Interest", "At what annual rate of Simple Interest will a sum of money triple itself in 16 years?",
                  ["10 %", "12.5 %", "15 %", D_OPT, E_OPT], 1,
                  "Triple means N = 3 -> R = 100 * (N - 1) / T = 100 * 2 / 16 = 200 / 16 = 12.5% per annum."),
                 (6, "MIMP", "Linear Pair", "For what value of k do the lines 2x + 3y = 7 and 4x + ky = 10 represent parallel lines (NO solution)?",
                  ["6", "3", "14", D_OPT, E_OPT], 0,
                  "Parallel condition: a1/a2 = b1/b2 != c1/c2 -> 2/4 = 3/k != 7/10 -> k = 6 (and 1/2 != 7/10 holds!)."),
                 (7, "MIMP", "Mensuration", "Find the volume of a right circular cone of base radius 7 cm and perpendicular height 12 cm (pi = 22/7):",
                  ["616 cm^3", "1848 cm^3", "308 cm^3", D_OPT, E_OPT], 0,
                  "Volume of cone = (1/3) * pi * r^2 * h = (1/3) * (22/7) * 7 * 7 * 12 = 22 * 7 * 4 = 616 cm^3."),
                 (8, "IMP", "Averages", "The average weight of 10 students is 42 kg. When the teacher joins, the average increases by 2 kg. Find the teacher's weight:",
                  ["62 kg", "64 kg", "54 kg", D_OPT, E_OPT], 1,
                  "Teacher brings 42 + (11 * 2) = 42 + 22 = 64 kg! (Check: 11 * 44 - 10 * 42 = 484 - 420 = 64 kg)."),
             ]),
        _sec("B", "General Science (Physics, Chemistry & Biology)", "Sec B: Science (Q9-16)", "MIMP",
             "Rayleigh Scattering, Concave Mirror, Redox, Polymers, Photoperiodism & Vitamins", [
                 (9, "MIMP", "Light Scattering", "Why does the clear daytime sky appear blue while the Sun appears reddish at sunrise and sunset?",
                  ["Total internal reflection", "Rayleigh scattering of shorter wavelengths", "Doppler shift", D_OPT, E_OPT], 1,
                  "Atmospheric molecules scatter shorter blue wavelengths strongly across the sky, leaving longer red light for low-horizon sunsets."),
                 (10, "IMP", "Motors & EMI", "Which device converts electrical energy into mechanical rotational energy using Fleming's Left-Hand Rule?",
                  ["Electric Generator", "Step-up Transformer", "Electric Motor", D_OPT, E_OPT], 2,
                  "Electric Motor uses Fleming's Left-Hand Rule (Electrical -> Mechanical); Generator uses Right-Hand Rule (Mechanical -> Electrical)."),
                 (11, "MIMP", "Chemistry Names", "What is the common name of Calcium Oxychloride (CaOCl2) used to disinfect drinking water?",
                  ["Washing soda", "Bleaching powder", "Caustic soda", D_OPT, E_OPT], 1,
                  "CaOCl2 is Bleaching powder; Caustic soda is NaOH."),
                 (12, "MIMP", "Redox Reaction", "In the reaction CuO + H2 -> Cu + H2O, which reactant is being REDUCED?",
                  ["Copper oxide (CuO)", "Hydrogen (H2)", "Water (H2O)", D_OPT, E_OPT], 0,
                  "CuO loses oxygen to become metallic Cu -> CuO is reduced (and acts as oxidizing agent), while H2 is oxidized to H2O."),
                 (13, "IMP", "Polymers/Materials", "Which non-stick polymer coating is applied onto kitchen frying pans because of its high heat resistance and low friction?",
                  ["Bakelite", "Polytetrafluoroethylene (Teflon)", "PVC", D_OPT, E_OPT], 1,
                  "Teflon (PTFE) provides non-stick pan coatings; Bakelite is a thermosetting plastic used in electrical switches."),
                 (14, "MIMP", "Plant Science", "Asexual reproduction by 'Budding' is characteristic of which unicellular fungus?",
                  ["Amoeba", "Yeast", "Plasmodium", D_OPT, E_OPT], 1,
                  "Yeast reproduces asexually via unequal budding (Hydra too); Amoeba uses binary fission; Plasmodium uses multiple fission."),
                 (15, "IMP", "Vitamin Names", "Which fat-soluble vitamin is essential for synthesizing prothrombin in the liver for blood clotting?",
                  ["Vitamin A", "Vitamin E", "Vitamin K", D_OPT, E_OPT], 2,
                  "Vitamin K (Phylloquinone) enables blood clotting; deficiency causes delayed coagulation (hemorrhage)."),
                 (16, "MIMP", "Ozone Protocol", "Which landmark 1987 international treaty successfully phased out Ozone-depleting Chlorofluorocarbons (CFCs)?",
                  ["Kyoto Protocol", "Montreal Protocol", "Basel Convention", D_OPT, E_OPT], 1,
                  "Montreal Protocol (1987) protects the Stratospheric Ozone layer by phasing out CFCs/halons."),
             ]),
        _sec("C", "Indian National Movement (INM)", "Sec C: History INM (Q17-23)", "MIMP",
             "Bengal Press, Drain Theory, Surat Split, Rowlatt, Dandi March & 1942 Martyrs", [
                 (17, "MIMP", "Press & Reform", "Raja Ram Mohan Roy started which pioneering Persian newspaper in 1822 alongside 'Sambad Kaumudi' in Bengali?",
                  ["Mirat-ul-Akhbar", "Rast Goftar", "Amrita Bazar Patrika", D_OPT, E_OPT], 0,
                  "Rammohan Roy published Mirat-ul-Akhbar (Persian) and Sambad Kaumudi (Bengali) to spread social reform &amp; rationalism."),
                 (18, "MIMP", "INC History", "Where did the 1907 split between Moderates and Extremists inside the Indian National Congress occur?",
                  ["Calcutta", "Surat", "Nagpur", D_OPT, E_OPT], 1,
                  "The 1907 Surat Session (under Rash Behari Ghosh) saw the formal split between Moderates and Extremists until reunion at Lucknow (1916)."),
                 (19, "MIMP", "Revolutionary", "Who founded the secret society 'Abhinav Bharat' in 1904 (evolved from Mitra Mela) and spread it to London?",
                  ["Vinayak Damodar Savarkar", "Madan Lal Dhingra", "Shyamji Krishna Varma", D_OPT, E_OPT], 0,
                  "V. D. Savarkar founded Abhinav Bharat (1904) and authored 'The Indian War of Independence of 1857'."),
                 (20, "MIMP", "Gandhi 1930", "Mahatma Gandhi launched the historic 24-day Dandi Salt March on 12 March 1930 from:",
                  ["Wardha Ashram", "Sabarmati Ashram", "Phoenix Farm", D_OPT, E_OPT], 1,
                  "Gandhiji marched with 78 followers from Sabarmati Ashram (Ahmedabad) on 12 March 1930 and broke Salt Law at Dandi on 6 April 1930."),
                 (21, "MIMP", "Bihar Martyrs", "During which movement were seven young students martyred while hoisting the national flag outside the Patna Secretariat on 11 August 1942?",
                  ["Non-Cooperation Movement", "Civil Disobedience Movement", "Quit India Movement", D_OPT, E_OPT], 2,
                  "During the August 1942 Quit India Movement, W. G. Archer ordered firing at Patna Secretariat killing 7 brave student protesters."),
                 (22, "IMP", "Peasant Acts", "Which Inquiry Committee's findings after Gandhiji's 1917 Champaran Satyagraha led to abolition of the Tinkathia system in 1918?",
                  ["Hunter Committee", "Champaran Agrarian Committee", "Muddiman Committee", D_OPT, E_OPT], 1,
                  "Mahatma Gandhi served as a member on the Champaran Agrarian Committee, resulting in the Champaran Agrarian Act, 1918."),
                 (23, "IMP", "Partition 1947", "Which plan announced on 3 June 1947 set the framework for India's independence and partition on 15 August 1947?",
                  ["Wavell Plan", "Mountbatten Plan", "Cripps Plan", D_OPT, E_OPT], 1,
                  "Lord Mountbatten's 3 June 1947 Plan led directly to the Indian Independence Act passed in July 1947."),
             ]),
        _sec("D", "Geography & Environment", "Sec D: Geography (Q24-28)", "IMP",
             "Tropic of Cancer, Trewartha Monsoon, World Fossils, Coral/Ghats & Bihar Geography", [
                 (24, "MIMP", "Latitudes", "Through how many Indian states does the Tropic of Cancer (23.5 deg N) pass?",
                  ["6 states", "7 states", "8 states", D_OPT, E_OPT], 2,
                  "8 states: Gujarat, Rajasthan, MP, Chhattisgarh, Jharkhand, West Bengal, Tripura, and Mizoram (does NOT cross Bihar!)."),
                 (25, "IMP", "Cyclones/Climate", "According to standard Indian meteorology texts, most tropical cyclones of the monsoon season originate between which latitudes?",
                  ["5 deg N and 8 deg N", "10 deg N and 15 deg N", "22 deg N and 28 deg N", D_OPT, E_OPT], 1,
                  "Verified BPSC TRE 2.0 Geography fact: Bay of Bengal monsoon cyclones mostly originate between 10 deg N and 15 deg N."),
                 (26, "IMP", "World Geography", "Based on paleoanthropological fossil evidence, which region is recognized as the origin place ('cradle') of early humans?",
                  ["Central Asia Steppe", "Rift Valley of Africa", "Amazon Basin", D_OPT, E_OPT], 1,
                  "Olduvai Gorge and surrounding East African Rift Valley fossils establish Africa as humanity's birthplace (TRE 3.0!)."),
                 (27, "MIMP", "Soil & Conservation", "Silent Valley National Park in Kerala is protected primarily because:",
                  ["It preserves rare evergreen rainforest flora and endangered lion-tailed macaques", "It holds vast bauxite reserves", "It serves as a thermal power corridor", D_OPT, E_OPT], 0,
                  "Silent Valley in the Nilgiris (Kerala) safeguards undisturbed tropical evergreen rainforest biodiversity."),
                 (28, "MIMP", "Bihar Industry", "Which district of Bihar is renowned as the 'Silk City' for producing the highest volume of Tussar silk textiles?",
                  ["Madhubani", "Bhagalpur", "Gaya", D_OPT, E_OPT], 1,
                  "Bhagalpur leads Bihar in Tussar silk weaving and holds a GI tag for Bhagalpuri Silk."),
             ]),
        _sec("E", "General Studies — Indian Polity & Economy", "Sec E: Polity/Econ (Q29-32)", "MIMP",
             "Union Lists, Preamble/Citizenship, CAG/UPSC & NITI/Plans", [
                 (29, "MIMP", "Federal Lists", "Which subjects are placed in the Concurrent List (7th Schedule) allowing both Parliament and State Legislatures to enact laws?",
                  ["Education and Forests", "Banking and Defence", "Police and Public Health", D_OPT, E_OPT], 0,
                  "42nd Amendment (1976) shifted Education and Forests from State to Concurrent List (Banking/Defence = Union; Police = State)."),
                 (30, "MIMP", "Ordinances", "What is the maximum lifespan of a Presidential Ordinance (Article 123) once Parliament reassembles without approving it?",
                  ["14 days", "6 weeks", "6 months", D_OPT, E_OPT], 1,
                  "Since Parliament gap can be max 6 months, an ordinance lasts up to 6 months + 6 weeks after Parliament reassembles (strictly 6 weeks post-reassembly!)."),
                 (31, "IMP", "Panchayati Raj", "On 2 October 1959, modern Panchayati Raj was first inaugurated in India at:",
                  ["Vaishali (Bihar)", "Nagaur (Rajasthan)", "Anand (Gujarat)", D_OPT, E_OPT], 1,
                  "PM Jawaharlal Nehru inaugurated 3-tier Panchayati Raj (Balwant Rai Mehta recommendation) at Nagaur, Rajasthan on 2 Oct 1959."),
                 (32, "IMP", "Planning History", "The 2nd Five-Year Plan (1956-61), emphasizing rapid heavy industrialization (Bhilai, Rourkela, Durgapur), was based on:",
                  ["Harrod-Domar Model", "P. C. Mahalanobis Model", "LPG Reform Model", D_OPT, E_OPT], 1,
                  "Prof. P. C. Mahalanobis designed the 2nd Plan; 1st Plan followed Harrod-Domar (agriculture priority)."),
             ]),
        _sec("F", "Mental Ability & Reasoning", "Sec F: Reasoning (Q33-36)", "MIMP",
             "Matrix Missing Number, Opposite Dice, Clock 90-deg & Odd-Days", [
                 (33, "MIMP", "Matrix Grid", "Identify the missing number from the row-wise pattern: Row 1: (3, 4 -> 25)  |  Row 2: (5, 12 -> 169)  |  Row 3: (8, 15 -> ?)",
                  ["225", "289", "256", D_OPT, E_OPT], 1,
                  "Pattern: A^2 + B^2 = C -> 3^2+4^2 = 25; 5^2+12^2 = 169; 8^2 + 15^2 = 64 + 225 = 289 (17^2)!"),
                 (34, "MIMP", "Clock Coincide/90", "How many times do the hour and minute hands of a clock form a Right Angle (90 deg) in a full 24-hour day?",
                  ["22 times", "44 times", "48 times", D_OPT, E_OPT], 1,
                  "Hands make 90 deg 22 times every 12 hours (loss around 3 &amp; 9 o'clock), so 22 * 2 = 44 times in 24 hours!"),
                 (35, "IMP", "Handshakes", "At an academic seminar, 12 teachers shake hands with every other teacher exactly once. Total handshakes exchanged?",
                  ["66", "132", "78", D_OPT, E_OPT], 0,
                  "Total combinations = n(n - 1) / 2 = (12 * 11) / 2 = 66 handshakes."),
                 (36, "IMP", "Calendar", "If 15 March 2023 was a Wednesday, what day of the week was 15 March 2024 (crossing February 2024)?",
                  ["Thursday", "Friday", "Saturday", D_OPT, E_OPT], 1,
                  "2024 is a leap year containing 29 Feb 2024 inside the interval -> +2 odd days -> Wednesday + 2 = Friday!"),
             ]),
        _sec("G", "Bihar GK & Current Affairs", "Sec G: Bihar/Current (Q37-40)", "MIMP",
             "Bihar Census Population Share, Folk Cinema, Sports & Space Landmarks", [
                 (37, "MIMP", "Bihar Census", "According to Census 2011, what percentage of India's total population resides in Bihar (~10.41 crore out of 121 crore)?",
                  ["8.58 %", "10.10 %", "12.25 %", D_OPT, E_OPT], 0,
                  "Bihar's 10.41 crore population equals 8.58% (approx 8.6%) of India's total population (3rd largest state)."),
                 (38, "MIMP", "Bihar Cinema", "Encouraged by Dr. Rajendra Prasad, which film released in 1963 became the very first Bhojpuri movie?",
                  ["Nadiya Ke Paar", "Ganga Maiya Tohe Piyari Chadhaibo", "Bidesia", D_OPT, E_OPT], 1,
                  "'Ganga Maiya Tohe Piyari Chadhaibo' (1963, directed by Kundan Kumar) was the first Bhojpuri film."),
                 (39, "IMP", "Olympics/Sports", "At the Paris 2024 Summer Olympics, which Indian shooter created history as the first Indian post-independence to win TWO medals in a single Olympics?",
                  ["Neeraj Chopra", "Manu Bhaker", "Swapnil Kusale", D_OPT, E_OPT], 1,
                  "Manu Bhaker won bronze in 10m Air Pistol Women and bronze in 10m Air Pistol Mixed Team (with Sarabjot Singh) at Paris 2024."),
                 (40, "IMP", "ISRO Space Tech", "What is the name of ISRO's dedicated Indian human spaceflight orbital spacecraft programme designed to carry astronauts to Low Earth Orbit?",
                  ["Chandrayaan", "Aditya-L1", "Gaganyaan", D_OPT, E_OPT], 2,
                  "Gaganyaan is India's crewed orbital spacecraft mission (Aditya-L1 is solar; Chandrayaan is lunar)."),
             ]),
    ],
}


def audit_all_5_model_papers():
    print("\n=== Auditing All 5 Model Papers (Q1-Q40, Options, Separation & Design) ===")
    os.makedirs(os.path.join(ROOT, "temp", "verify_gs_model_papers"), exist_ok=True)
    issues = []

    for pno in range(1, 6):
        fname = f"Model_Paper_{pno:02d}.pdf"
        path = os.path.join(MODEL_PAPER_ROOT, "Part II", fname)
        if not os.path.exists(path):
            issues.append(f"MISSING {fname}")
            continue
        doc = pymupdf.open(path)
        n_pages = len(doc)
        n_toc = len(doc.get_toc())
        p1_links = len(doc[0].get_links())
        bt = sum(p.get_text().count(chr(96)) for p in doc)

        fonts = set()
        bad_ftr = []
        sparse = []
        min_c = 999999
        ans_leak_in_q = False

        # Verify Page-1 Portal + Question Pages have ZERO '[OK]' answer leaks before Answer Key banner
        ans_start_page = None
        for pi, p in enumerate(doc, 1):
            for f in p.get_fonts():
                fonts.add(f[3])
            txt = p.get_text().replace("\xa0", " ")
            ln = len(txt.strip())
            if ln < min_c:
                min_c = ln
            if ln < 650:
                sparse.append((pi, ln))
            low = txt.lower()
            if "rajkumar sharma" not in low or "complete notes" in low or " rks " in f" {low} ":
                bad_ftr.append(pi)
            if "PART II: OFFICIAL-STYLE ANSWER KEY" in txt:
                ans_start_page = pi
            if ans_start_page is None and pi >= 2:
                if "[OK]" in txt:
                    ans_leak_in_q = True

        non_camb = [ft for ft in fonts if "cambria" not in ft.lower()]
        if n_toc < 12 or p1_links < 7 or bt > 0 or non_camb or bad_ftr or sparse or ans_leak_in_q or ans_start_page is None:
            issues.append(f"{fname}: toc={n_toc}, links={p1_links}, bt={bt}, nonCamb={non_camb}, badFtr={bad_ftr}, sparse={sparse}, leak={ans_leak_in_q}, ansPage={ans_start_page}")

        print(
            f"[{'OK' if not any(fname in i for i in issues) else 'WARN'}] {fname} | "
            f"p={n_pages} | ansStart=p.{ans_start_page} | toc={n_toc} | links={p1_links} | "
            f"minC={min_c} | bt={bt} | nonCamb={len(non_camb)} | leak={ans_leak_in_q} | "
            f"sparse={sparse} | badFtr={bad_ftr} | MB={round(os.path.getsize(path)/1048576, 2)}"
        )

        # Render PNGs for Paper 1 & Paper 5
        if pno == 1:
            for idx, lbl in [(0, "mp01_p1_portal.png"), (1, "mp01_p2_questions.png"), (ans_start_page - 1, "mp01_ans_key.png")]:
                doc[idx].get_pixmap(dpi=135).save(os.path.join(ROOT, "temp", "verify_gs_model_papers", lbl))
        if pno == 5:
            doc[0].get_pixmap(dpi=135).save(os.path.join(ROOT, "temp", "verify_gs_model_papers", "mp05_p1_portal.png"))
        doc.close()

    if issues:
        print("\nAUDIT ISSUES:")
        for i in issues:
            print(" -", i)
        sys.exit(1)
    else:
        print("\nALL 5 PART II MODEL PAPERS PASSED EVERY CHECK PERFECTLY!")


def main():
    for spec in (PAPER_04, PAPER_05):
        r = render_model_paper_pdf(spec)
        print("[MODEL PAPER]", r)
    audit_all_5_model_papers()


if __name__ == "__main__":
    main()
