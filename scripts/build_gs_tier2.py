"""
Build Tier 2 Part II (General Studies-40) Study Notes & 5-8p Cheat Sheets:
  4. 4.Geography_and_Environment/Geography_Notes.pdf & Geography_Cheat.pdf
  5. 5.Polity_Economy_and_General_Awareness/Polity_GA_Notes.pdf & Polity_GA_Cheat.pdf
  6. 6.Mental_Ability_and_Reasoning/Reasoning_Notes.pdf & Reasoning_Cheat.pdf
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_cheat_engine import card, mcq_block, pb, pcluster, render_cheat_batch
from gs_notes_engine import PART2_ROOT, mcq_block_notes, ncard, render_gs_notes_book
from gs_svgs import (
    svg_geography_himalaya_india,
    svg_polity_pillars,
    svg_reasoning_compass_clock,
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
# 4. GEOGRAPHY & ENVIRONMENT (PART II #4 • 8/40 Qs per paper)
# ==============================================================================

def build_geography_notes_spec() -> dict:
    m1_html = (
        ncard(
            "1.1 Planets, Mercury Moon-Like Planet & Motions",
            "IMP",
            "<div class='def-box'><b>Solar System Benchmarks (TRE 3.0 Q54):</b> Order from Sun: Mercury, Venus, Earth, Mars (Terrestrial/Inner, rocky), "
            "Jupiter, Saturn, Uranus, Neptune (Jovian/Outer, gaseous). <b>Mercury</b> is the <b>'Moon-like planet'</b> because it lacks a substantial atmosphere and is heavily cratered. "
            "<b>Venus</b> is the hottest &amp; brightest planet (CO2 greenhouse, rotates East-to-West like Uranus).</div>"
            + _tbl(
                ["Earth Concept", "Key Value / Rule", "Exam Fact", "Priority"],
                [
                    ["<b>Latitudes &amp; Tropic</b>", "1 deg lat ~ 111 km; IST = 82.5 deg E (Mirzapur)", "Tropic of Cancer (23.5 deg N) passes through <b>8 Indian states</b>", pcluster()],
                    ["<b>Rotation &amp; Revolution</b>", "23h 56m (Day/Night) / 365.25d (Seasons)", "Solstice: June 21 (longest N day), Dec 22; Equinox: Mar 21, Sep 23", pcluster()],
                    ["<b>Moon-Like &amp; Red</b>", "Mercury (cratered) / Mars (iron oxide)", "Jupiter = largest; Saturn = least dense (floats on water)", pcluster()],
                ],
                ["20%", "31%", "33%", "16%"],
            ),
            sub="NCERT Class VI/XI Physical Geography • Solar System, Latitudes & Longitudes",
            syl=True,
        )
        + ncard(
            "1.2 Gondwana Land, Earthquakes, Volcanoes & Rocks",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>Gondwana Land (TRE 1.0 Q30)</h3>"
            "<p style='margin:2px 0'>Ancient supercontinent <b>Pangaea</b> split into northern <b>Laurasia/Angaraland</b> and southern <b>Gondwana Land</b> "
            "(South America, Africa, Antarctica, Australia &amp; <b>South Peninsular Upland of India</b>).</p></div>"
            "<div class='box box-teal'><h3>Earth Structure &amp; Rocks</h3>"
            "<ul class='pts'>"
            "<li><b>Layers:</b> Crust (SiAl), Mantle (SiMa, asthenosphere), Core (NiFe).</li>"
            "<li><b>Rocks:</b> Igneous (Granite, Basalt - primary), Sedimentary (Limestone, Coal, Sandstone - fossils), Metamorphic (Marble, Slate, Quartzite).</li>"
            "</ul></div></div>",
            sub="Continental Drift, Peninsular Shield & Three Rock Classes",
            syl=True,
        )
    )

    m2_html = (
        ncard(
            "2.1 Physiographic Area Order & Mountain Ranges N-S",
            "MIMP",
            "<div class='svg-box'>" + svg_geography_himalaya_india() + "</div>"
            + "<div class='ex-box'><b>Two Mandatory TRE 2.0 Sequences (Memorize!):</b><br>"
            "<b>1. North-to-South Ranges (TRE 2.0 Q56):</b> <b>Karakoram (K2) &rarr; Ladakh &rarr; Zanskar &rarr; Pir Panjal</b> (Code: 2, 1, 4, 3).<br>"
            "<b>2. Ascending Order by Geographical Area (TRE 2.0 Q55):</b> <b>Coastal Plains &lt; Central Highlands &lt; Great Plains &lt; Northern Mountains</b> (Code: 3, 1, 2, 4 per official TRE key).</div>",
            sub="Trans-Himalayan Sequence & Physiographic Area Ordering",
            syl=True,
        )
        + ncard(
            "2.2 Peninsular Plateau, Malnad & Eastern Ghats Peaks",
            "MIMP",
            _tbl(
                ["Region / Peak", "Location / Association", "Verified TRE Trap / Key Fact", "Priority"],
                [
                    ["<b>Malnad Region</b>", "Western hilly forested Karnataka Plateau", "<b>TRE 1.0 Q29:</b> Associated with <b>Karnataka Plateau</b> (East = Maidan)", pcluster()],
                    ["<b>Eastern Ghats Peak</b>", "<b>Jindhagada / Arma Konda</b> (1690m, AP)", "<b>TRE 3.0 Q59 Trap:</b> Mahendragiri (1501m) is 2nd &rarr; Official key marked <b>(E)</b>!", pcluster()],
                    ["<b>Western Ghats Peak</b>", "<b>Anai Mudi</b> (2695m, Kerala, Annamalai)", "Highest peak of entire Peninsular India; Nilgiris = Doddabetta (2637m)", pcluster()],
                    ["<b>Landslide Zones</b>", "Himalaya &amp; steep Western Ghats prone", "<b>TRE 2.0 Q58: Eastern Ghats</b> are worn-down old hills &rarr; NOT landslide-prone", pcluster()],
                ],
                ["20%", "27%", "37%", "16%"],
            ),
            sub="Malnad-Maidan, Jindhagada Peak Trap & Landslide Vulnerability",
            syl=True,
        )
    )

    m3_html = (
        ncard(
            "3.1 Himalayan & Peninsular Rivers, Projects & Lakes",
            "IMP",
            "<div class='grid2'>"
            "<div class='box box-blue'><h3>Himalayan vs Peninsular Rivers</h3>"
            "<ul class='pts'>"
            "<li><b>Indus Treaty (1960):</b> India gets Ravi, Beas, Sutlej; Pakistan gets Indus, Jhelum, Chenab.</li>"
            "<li><b>Ganga:</b> Devprayag = Bhagirathi + Alaknanda; enters Bihar at Chausa (Buxar); Yamuna joins at Prayagraj.</li>"
            "<li><b>West-Flowing Rift Rivers:</b> <b>Narmada &amp; Tapi</b> flow west in rift valleys, making <b>Estuaries</b> (NOT deltas!).</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Major Multipurpose Projects &amp; Lakes</h3>"
            "<ul class='pts'>"
            "<li><b>Bhakra Nangal:</b> Sutlej; <b>Hirakud (longest dam):</b> Mahanadi (Odisha); <b>Tehri (tallest):</b> Bhagirathi; <b>Nagarjuna Sagar:</b> Krishna.</li>"
            "<li><b>Lakes:</b> Wular (J&amp;K largest freshwater), Chilika (Odisha brackish), Sambhar (Rajasthan salt), Loktak (Manipur floating Phumdis).</li>"
            "</ul></div></div>",
            sub="Drainage Patterns, Estuaries vs Deltas & River Valley Projects",
            syl=True,
        )
        + ncard(
            "3.2 Indian Soils & Gully vs Sheet Erosion",
            "MIMP",
            _tbl(
                ["Soil / Erosion Type", "Formation &amp; Key Crops", "Exam / TRE Distinction", "Priority"],
                [
                    ["<b>Alluvial Soil (~43%)</b>", "River silt; Khadar (new fertile) &amp; Bhangar (old)", "Covers Indo-Gangetic-Bihar plains; rice, wheat, sugarcane", pcluster()],
                    ["<b>Black (Regur) Soil</b>", "Deccan basalt lava; high clay retains moisture", "Best for <b>Cotton</b>; self-ploughing cracks when dry", pcluster()],
                    ["<b>Laterite &amp; Red Soil</b>", "Intense leaching in high rain / Iron oxide", "Laterite = Tea, Coffee, Cashew, Bricks", pcluster()],
                    ["<b>Gully Erosion (TRE 2.0 Q60)</b>", "Running water cuts deep channels in clayey soil", "Forms <b>Ravines / Badlands (Chambal)</b>; Sheet = uniform thin layer", pcluster()],
                ],
                ["21%", "32%", "31%", "16%"],
            ),
            sub="ICAR Soils, Khadar-Bhangar & Chambal Badlands",
            syl=True,
        )
    )

    m4_html = (
        ncard(
            "4.1 Trewartha Climate, SW Withdrawal & Retreating Monsoon",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>Monsoon Mechanics &amp; Dates</h3>"
            "<ul class='pts'>"
            "<li><b>Trewartha India Climate (TRE 1.0 Q26):</b> <b>Subtropical Monsoon Climate</b> (Caw over North Plains).</li>"
            "<li><b>Onset &amp; Withdrawal (TRE 1.0 Q27):</b> Arrives Kerala <b>1 June</b>; withdraws from <b>Hyderabad around 15 October</b>!</li>"
            "<li><b>Retreating / NE Monsoon (TRE 2.0 Q61):</b> Gives heavy Oct-Nov rainfall to <b>Coromandel Coast (Tamil Nadu)</b>.</li>"
            "</ul></div>"
            "<div class='box box-teal'><h3>Tropical Cyclones (TRE 2.0 Q57 &amp; Q59)</h3>"
            "<ul class='pts'>"
            "<li><b>Origin Latitude (TRE 2.0 Q57):</b> Most monsoon-season cyclones originate between <b>10 deg N and 15 deg N</b> in Bay of Bengal.</li>"
            "<li><b>Most Cyclone-Affected Coast (TRE 2.0 Q59):</b> <b>Coromandel (East) Coast</b> (ahead of Konkan &amp; Malabar).</li>"
            "<li><b>Local Winds:</b> Mango Showers (Kerala/KA), Kalbaisakhi (Bengal/Assam), Loo (North India).</li>"
            "</ul></div></div>",
            sub="IMD Monsoon Dates, Trewartha Classification & Bay of Bengal Cyclones",
            syl=True,
        )
        + ncard(
            "4.2 Natural Vegetation, Wildlife & Flora-Fauna Depletion",
            "MIMP",
            "<div class='ex-box'><b>NCERT Depletion Trap (TRE 3.0 Q60):</b> Which is NOT considered a valid major reason for flora/fauna depletion per NCERT? "
            "<b>Grazing and fuel wood collection</b> (traditionally local &amp; low-impact compared with <b>agricultural expansion</b> &amp; <b>large development projects</b>).</div>"
            "<ul class='pts'>"
            "<li><b>Forest Types:</b> Tropical Evergreen (&gt;200cm, Western Ghats/NE), Tropical Deciduous/Monsoon (70-200cm — largest cover, Teak, Sal), Mangrove (Sundarbans — Sundari tree).</li>"
            "<li><b>Protected Areas:</b> Jim Corbett (1936, 1st National Park), Kaziranga (1-horned rhino), Gir (Asiatic lion), Project Tiger (1973), Wildlife Act (1972).</li>"
            "</ul>",
            sub="Forest Belts, Project Tiger & NCERT Conservation Critique",
            syl=True,
        )
    )

    m5_html = (
        ncard(
            "5.1 Agriculture, Horticulture & Dry-Point Settlements",
            "IMP",
            "<div class='grid2'>"
            "<div class='box box-blue'><h3>Cropping Seasons &amp; Branches</h3>"
            "<ul class='pts'>"
            "<li><b>Kharif (June-Oct):</b> Rice, Maize, Jowar, Cotton, Soybean | <b>Rabi (Oct-Mar):</b> Wheat, Mustard, Gram, Barley | <b>Zaid:</b> Watermelon, Cucumber.</li>"
            "<li><b>Horticulture (TRE 2.0 Q62):</b> Cultivation of <b>fruits &amp; vegetables</b> (Floriculture = flowers; Sericulture = silk; Viticulture = grapes).</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Settlement Types (TRE 3.0 Q56)</h3>"
            "<ul class='pts'>"
            "<li><b>Dry-Point Settlement:</b> Built on slightly elevated dry ground to escape floods/marshes (flood-prone deltas, deltaic uplands — TRE 3.0 key marked <b>(D) More than one</b>!).</li>"
            "<li><b>Wet-Point Settlement:</b> Clustered around scarce water sources in arid/desert areas (oasis, springs).</li>"
            "</ul></div></div>",
            sub="Cropping Calendar, Agricultural Revolutions & Settlement Geography",
            syl=True,
        )
        + ncard(
            "5.2 Thermal Power Plants, Minerals & Census 2011 Urbanization",
            "MIMP",
            _tbl(
                ["Resource / Census Metric", "Ordered Sequence / Top States", "Verified TRE Question", "Priority"],
                [
                    ["<b>Thermal Plants (East &rarr; West)</b>", "Namrup (Assam) &rarr; Obra (UP) &rarr; Parichha (Jhansi) &rarr; Kota (Raj)", "<b>TRE 1.0 Q25:</b> Code <b>2, 3, 4, 1</b>", pcluster()],
                    ["<b>Max Urbanization (2011)</b>", "<b>Goa (~62.2%)</b> &gt; Mizoram &gt; Tamil Nadu &gt; Kerala &gt; Maha", "<b>TRE 1.0 Q28:</b> Goa (among options)", pcluster()],
                    ["<b>Coal &amp; Iron Belts</b>", "Jharia/Bokaro (Jharkhand); Bailadila (CG), Singhbhum", "Gondwana fields hold 98% of India's coal", pcluster()],
                ],
                ["22%", "36%", "26%", "16%"],
            ),
            sub="Power Station Geography, Mineral Belts & Census 2011 Benchmarks",
            syl=True,
        )
    )

    m6_html = (
        ncard(
            "6.1 Bihar Physiography, North-South Ganga Districts & Rivers",
            "MIMP",
            "<div class='def-box'><b>North vs South Ganga Split (TRE 1.0 Q32):</b> The Ganga flows West-to-East dividing Bihar into <b>North Bihar Plains</b> "
            "(Vaishali, Saran, Muzaffarpur, Darbhanga, Saharsa, Purnia — flood-prone due to Himalayan rivers Ghaghara, Gandak, Burhi Gandak, Bagmati, Kosi, Mahananda) and "
            "<b>South Bihar Plains</b> (Patna, Bhojpur, Buxar, Nalanda, Gaya, Arwal, Munger, Bhagalpur — drained by Son, Punpun, Phalgu, Kiul). "
            "<b>Exam Check:</b> <b>Patna-Vaishali</b> is NOT a south-of-Ganga pair because <b>Vaishali lies North of the Ganga</b>!</div>"
            "<ul class='pts'>"
            "<li><b>Sorrow of Bihar:</b> <b>Kosi River</b> (notorious for course shifting &amp; floods); <b>Highest Peak of Bihar:</b> Someshwar Fort (874m, West Champaran).</li>"
            "<li><b>Districts Touching Ganga (12 Districts):</b> Buxar to Katihar; longest Ganga length in <b>Patna (~99 km)</b>.</li>"
            "</ul>",
            sub="Bihar Physical Map, River Confluences & North-South District Trap",
            syl=True,
        )
        + ncard(
            "6.2 Bihar Census (8.58%), Rohtas Paddy & Bhagalpur Silk",
            "MIMP",
            _tbl(
                ["Bihar Indicator", "Exact Figure / Leading District", "TRE Verification", "Priority"],
                [
                    ["<b>Bihar Share of India Pop.</b>", "<b>8.58% - 8.6%</b> (~10.41 Cr of 121 Cr, 3rd Rank)", "<b>TRE 1.0 Q31</b> (Sex Ratio 918; Literacy 61.8%)", pcluster()],
                    ["<b>Max Paddy Production</b>", "<b>Rohtas</b> ('Rice Bowl of Bihar')", "<b>TRE 3.0 Q57</b> (Canal irrigation via Sone)", pcluster()],
                    ["<b>Max Silk Textile Production</b>", "<b>Bhagalpur</b> ('Silk City', Tussar silk)", "<b>TRE 3.0 Q61</b> (GI tagged Bhagalpuri Silk)", pcluster()],
                    ["<b>Valmiki TR &amp; Kanwar Lake</b>", "West Champaran (Tiger) / Begusarai (Ramsar)", "Top conservation sites in Bihar", pcluster()],
                ],
                ["24%", "32%", "28%", "16%"],
            ),
            sub="Bihar Demography, Agro-Leading Districts & GI Products",
            syl=True,
        )
    )

    m7_html = (
        ncard(
            "7.1 World Mountains (Alborz/Tehran), Rift Valley & Oceans",
            "IMP",
            "<div class='grid2'>"
            "<div class='box box-teal'><h3>World Landforms (TRE 3.0 Q55 &amp; Q58)</h3>"
            "<ul class='pts'>"
            "<li><b>Origin of Man (Fossils, TRE 3.0 Q55):</b> <b>Rift Valley of Africa</b> (East African Olduvai Gorge — cradle of humanity).</li>"
            "<li><b>Tehran Mountain (TRE 3.0 Q58):</b> Situated at southern foot of the <b>Alborz (Elburz) Mountains</b> in northern Iran (South of Caspian Sea).</li>"
            "<li><b>Young Fold Ranges:</b> Andes (longest), Rockies, Alps, Himalayas; <b>Old/Block:</b> Urals, Appalachians, Vosges.</li>"
            "</ul></div>"
            "<div class='box box-navy'><h3>Atmospheric Layers &amp; Oceans</h3>"
            "<ul class='pts'>"
            "<li><b>Atmosphere:</b> Troposphere (weather), <b>Stratosphere</b> (O3 ozone, jets), Mesosphere (meteors burn), Thermosphere/Ionosphere (radio waves).</li>"
            "<li><b>Deepest Trench:</b> Mariana Trench (Pacific Ocean); <b>Busiest Ocean:</b> Atlantic; <b>Warm Currents:</b> Gulf Stream, Kuroshio.</li>"
            "</ul></div></div>",
            sub="Human Origin Fossils, World Ranges & Atmospheric Structure",
            syl=True,
        )
        + ncard(
            "7.2 Biosphere Reserves, Ramsar Sites & Environmental Summits",
            "IMP",
            "<ul class='pts'>"
            "<li><b>First Biosphere Reserve in India:</b> <b>Nilgiri (1986)</b> (TN, Kerala, Karnataka); 18 total Reserves (12 in UNESCO MAB).</li>"
            "<li><b>Major Environmental Conventions:</b> Ramsar Convention 1971 (Wetlands), Stockholm 1972 (UNEP), Montreal Protocol 1987 (CFC/Ozone), Rio Earth Summit 1992 (Agenda 21/CBD), Kyoto 1997 &amp; Paris 2015 (Climate).</li>"
            "</ul>",
            sub="UNESCO MAB Network & International Environmental Agreements",
            syl=True,
        )
    )

    m8_html = (
        ncard(
            "8.1 High-Yield Geography Sequence & Peak Tables",
            "MIMP",
            _tbl(
                ["Ordering Axis", "Correct Sequence", "Exam Reference", "Priority"],
                [
                    ["<b>Himalayas (North &rarr; South)</b>", "Karakoram &rarr; Ladakh &rarr; Zanskar &rarr; Pir Panjal", "TRE 2.0 Q56", pcluster()],
                    ["<b>Physiographic Area (Asc.)</b>", "Coastal Plains &lt; Central Highlands &lt; Great Plains &lt; Northern Mts", "TRE 2.0 Q55", pcluster()],
                    ["<b>Thermal Plants (East &rarr; West)</b>", "Namrup (Assam) &rarr; Obra (UP) &rarr; Parichha (UP) &rarr; Kota (Raj)", "TRE 1.0 Q25", pcluster()],
                    ["<b>Highest Peaks</b>", "India/POK: K2 (8611m) | Ind-Admin: Kanchenjunga | E. Ghats: Jindhagada", "TRE 3.0 Q59", pcluster()],
                ],
                ["23%", "41%", "20%", "16%"],
            ),
            sub="Quick-Recall Map Sequences for Eliminating Confusing Codes",
            syl=True,
        )
        + ncard(
            "8.2 Common BPSC Geography Traps & Key Peaks/Reserves Matrix",
            "IMP",
            "<div class='tip-box'><b>3 Quick Trap Busters:</b> (1) <b>Mahendragiri vs Jindhagada:</b> Jindhagada (Arma Konda, 1690m) is highest in Eastern Ghats, so Mahendragiri triggered <b>(E)</b>! "
            "(2) <b>Vaishali is North of Ganga:</b> Patna-Vaishali crosses the Ganga. (3) <b>Goa vs Maharashtra:</b> Goa (~62%) leads India in % urbanization.</div>"
            + _tbl(
                ["Indian Biosphere / Sanctuary", "State / Bihar District", "Signature Feature / River", "Priority"],
                [
                    ["<b>Nilgiri / Silent Valley</b>", "TN-KA-Kerala / Kerala", "1st Biosphere Reserve (1986) / Rare Evergreen Rainforest (<b>TRE 1.0 Q14</b>)", pcluster()],
                    ["<b>Kaziranga / Gir / Corbett</b>", "Assam / Gujarat / Uttarakhand", "1-Horned Rhino / Asiatic Lion / India 1st National Park (1936)", pcluster()],
                    ["<b>Valmiki TR &amp; Kanwar Lake</b>", "West Champaran &amp; Begusarai (Bihar)", "Bihar only Tiger Reserve / 1st Ramsar Wetland of Bihar", pcluster()],
                ],
                ["24%", "24%", "36%", "16%"],
            ),
            sub="NCERT Clarifications & High-Yield Parks/Sanctuaries Table",
            syl=False,
        )
    )

    m9_html = (
        ncard(
            "9.1 Solved TRE 1.0-3.0 Geography PYQs (24 Authentic Qs Summary Set)",
            "MIMP",
            mcq_block_notes([
                ("IMP", "TRE1", "Power Plants", "Arrange thermal power projects East to West: 1.Kota 2.Namrup 3.Obra 4.Parichha:", ["1, 2, 3, 4", "2, 4, 1, 3", "2, 3, 4, 1", "More than one of the above", "None of the above"], 2, "Namrup(Assam) -> Obra(UP) -> Parichha(UP) -> Kota(Raj) = 2,3,4,1."),
                ("IMP", "TRE1", "Climate", "Which type of climate is in India according to Trewartha?", ["Savanna type", "Subtropical monsoon climate", "Mediterranean type", "More than one of the above", "None of the above"], 1, "Trewartha classifies India predominantly under Subtropical Monsoon."),
                ("IMP", "TRE1", "Monsoon", "Normal date of withdrawal of south-west monsoon at Hyderabad:", ["1st October", "15th October", "1st November", "More than one of the above", "None of the above"], 1, "IMD normal SW monsoon withdrawal at Hyderabad is 15 October."),
                ("IMP", "TRE1", "Census", "Which of the following States has maximum urbanization?", ["Goa", "Maharashtra", "Karnataka", "More than one of the above", "None of the above"], 0, "Census 2011: Goa (~62.2%) is the most urbanized state in India."),
                ("IMP", "TRE1", "Plateaus", "Malnad region is associated with which plateau of India?", ["Telangana Plateau", "Maharashtra Plateau", "Karnataka Plateau", "More than one of the above", "None of the above"], 2, "Malnad is the forested western hill tract of Karnataka Plateau."),
                ("IMP", "TRE1", "Geology", "South Peninsular Upland is a part of:", ["Gondwana Land", "Laurentia Land", "Antarctica Continent", "More than one of the above", "None of the above"], 0, "Peninsular India is a stable cratonic block of Gondwana Land."),
                ("MIMP", "TRE1", "Bihar Census", "Percentage of population of Bihar with respect to India total population:", ["8.58%", "10.10%", "12.25%", "More than one of the above", "None of the above"], 0, "Census 2011: Bihar ~10.41 Cr out of 121 Cr = 8.58%."),
                ("MIMP", "TRE1", "Bihar Geo", "Pair NOT correctly matched with respect to south of Ganga region in Bihar:", ["Patna-Munger", "Gaya-Arwal", "Patna-Vaishali", "More than one of the above", "None of the above"], 2, "Vaishali lies on the north bank of the Ganga."),
            ], start_q=1),
            sub="Part A: TRE 1.0 Verified Keys (Complete 24 in General_Studies_All_PYQ.pdf)",
            syl=True,
        )
        + ncard(
            "9.1B Solved TRE 2.0 & 3.0 Geography PYQs (Continued)",
            "MIMP",
            mcq_block_notes([
                ("IMP", "TRE2", "Ranges", "Arrange ranges North to South: 1.Ladakh 2.Karakoram 3.Pir Panjal 4.Zanskar:", ["1, 3, 2, 4", "2, 1, 4, 3", "3, 4, 1, 2", "More than one of the above", "None of the above"], 1, "Karakoram -> Ladakh -> Zanskar -> Pir Panjal = 2, 1, 4, 3."),
                ("IMP", "TRE2", "Cyclones", "During monsoon season in India, most cyclones have their origin:", ["Between 8N and 13N", "Between 10N and 15N latitude", "Between 16N and 21N", "More than one of the above", "None of the above"], 1, "Standard textbook/key: 10 deg N to 15 deg N over Bay of Bengal."),
                ("IMP", "TRE2", "Hazards", "Which of the following is NOT a landslide-prone area?", ["Western Ghats", "Eastern Ghats", "Himalayan Regions", "More than one of the above", "None of the above"], 1, "Eastern Ghats are eroded old hills with low landslide risk."),
                ("IMP", "TRE2", "Erosion", "Running water cuts clayey soils making deep channels, leading to:", ["Gully erosion", "Sheet erosion", "Deforestation", "More than one of the above", "None of the above"], 0, "Deep water channels/ravines define gully erosion (e.g., Chambal)."),
                ("IMP", "TRE2", "Rainfall", "Receives heavy rainfall in October and November:", ["Garo, Khasi, Jaintia", "Coromandel Coasts", "Chota Nagpur Plateau", "More than one of the above", "None of the above"], 1, "Retreating NE monsoon brings Oct-Nov rain to Coromandel Coast."),
                ("IMP", "TRE3", "Planets", "Which is the moon-like planet?", ["Mercury", "Mars", "Earth", "More than one of the above", "None of the above"], 0, "Mercury is airless and heavily cratered like Earth's Moon."),
                ("MIMP", "TRE3", "Bihar Crops", "In which district of Bihar is paddy crop production maximum?", ["Bhojpur", "Rohtas", "Nalanda", "More than one of the above", "None of the above"], 1, "Rohtas is the Rice Bowl of Bihar with highest paddy output."),
                ("MIMP", "TRE3", "Peaks", "The highest peak in the Eastern Ghats of India is:", ["Anai Mudi", "Kanchenjunga", "Mahendragiri", "More than one of the above", "None of the above"], 4, "Official Key (E): Jindhagada / Arma Konda is highest (not in options)."),
                ("MIMP", "TRE3", "Bihar Industry", "In which district of Bihar is silk textile production maximum?", ["Madhubani", "Bhagalpur", "Aurangabad", "More than one of the above", "None of the above"], 1, "Bhagalpur (Silk City) leads Tussar silk production."),
            ], start_q=9),
            sub="Part B: TRE 2.0 & TRE 3.0 Official Final Key Geography Answers",
            syl=True,
        )
        + ncard(
            "9.2 Bihar & India Map Practice Mock MCQs [PRACTICE]",
            "IMP",
            mcq_block_notes([
                ("MIMP", "PRAC", "Bihar Rivers", "Which river enters Bihar near Chausa (Buxar) dividing the state into north and south plains?", ["Gandak", "Ganga", "Kosi", "More than one of the above", "None of the above"], 1, "The Ganga enters Bihar at Chausa and flows through 12 districts."),
                ("IMP", "PRAC", "Lakes", "Kanwar Lake, Bihar's first Ramsar Wetland site, is located in which district?", ["Begusarai", "Darbhanga", "Katihar", "More than one of the above", "None of the above"], 0, "Kabar Tal / Kanwar Lake is an oxbow wetland in Begusarai."),
                ("IMP", "PRAC", "Rift Rivers", "Which river flows westward through a rift valley forming an estuary instead of a delta?", ["Mahanadi", "Narmada", "Godavari", "More than one of the above", "None of the above"], 1, "Narmada and Tapi flow westward in rift valleys into Arabian Sea."),
                ("IMP", "PRAC", "Atmosphere", "The protective Ozone layer is primarily concentrated in which atmospheric layer?", ["Troposphere", "Stratosphere", "Mesosphere", "More than one of the above", "None of the above"], 1, "Stratospheric ozone (~15-35 km) absorbs harmful UV radiation."),
            ], start_q=18),
            sub="Original 5-Option Indian & Bihar Map Practice [PRACTICE]",
            syl=False,
        )
    )

    return {
        "folder": "4.Geography_and_Environment",
        "out_name": "Geography_Notes.pdf",
        "subject_tag": "GEOGRAPHY & ENVIRONMENT",
        "priority_label": "PART II #4 • 8/40 CORE Qs (20%)",
        "title": "Geography, Environment & Bihar Geography Notes",
        "subtitle": "Solar System, Indian Physiography, Monsoon, Soils, Agriculture, Bihar Districts & Ecology + TRE PYQs",
        "summary_title": "Consolidated BPSC TRE 4.0 Part-II Geography Resource",
        "summary_body": (
            "Covers SCERT/NCERT Geography, Climate, Resources & Bihar District Geography aligned with TRE 1.0-3.0 "
            "(24 verified PYQs analyzed). Includes Pure-Cambria Himalayas/India SVG, N-S/E-W sequences, and official TRE keys."
        ),
        "footer_subject": "Geography & Environment (Part II)",
        "modules": [
            {"ch": 1, "title": "01. Solar System, Gondwana & Earth Rocks", "banner_sub": "Mercury Moon-Like Planet, Latitudes, Pangaea/Gondwana & Rock Cycle", "prio": "IMP", "col": "left",
             "topics": [("1.1 Planets, Mercury Moon-Like Planet & Motions", ["Mercury", "82.5E IST"]),
                        ("1.2 Gondwana Land, Earthquakes, Volcanoes & Rocks", ["South Plateau", "Igneous/Meta"])], "html": m1_html},
            {"ch": 2, "title": "02. Indian Physiography & Ranges (SVG)", "banner_sub": "Karakoram-Ladakh-Zanskar-Pir Panjal, Malnad & Jindhagada Trap", "prio": "MIMP", "col": "left",
             "topics": [("2.1 Physiographic Area Order & Mountain Ranges N-S", ["N-S Ranges", "Area Order"]),
                        ("2.2 Peninsular Plateau, Malnad & Eastern Ghats Peaks", ["Karnataka Plat.", "Jindhagada (E)"])], "html": m2_html},
            {"ch": 3, "title": "03. Rivers, Multipurpose Dams & Soils", "banner_sub": "Ganga-Indus-Rift Rivers, Alluvial/Regur Soils & Gully Erosion", "prio": "IMP", "col": "left",
             "topics": [("3.1 Himalayan & Peninsular Rivers, Projects & Lakes", ["Narmada Rift", "Hirakud/Tehri"]),
                        ("3.2 Indian Soils & Gully vs Sheet Erosion", ["Khadar/Regur", "Chambal Gully"])], "html": m3_html},
            {"ch": 4, "title": "04. Monsoon, Cyclones & Conservation", "banner_sub": "Trewartha Subtropical, Oct 15 Withdrawal, 10-15N & Coromandel Rain", "prio": "MIMP", "col": "left",
             "topics": [("4.1 Trewartha Climate, SW Withdrawal & Retreating Monsoon", ["15 Oct Hyd.", "Coromandel"]),
                        ("4.2 Natural Vegetation, Wildlife & Flora-Fauna Depletion", ["Grazing Trap", "Project Tiger"])], "html": m4_html},
            {"ch": 5, "title": "05. Agriculture, Power Plants & Urbanization", "banner_sub": "Horticulture, Dry-Point Settlements, Namrup-to-Kota & Goa 62%", "prio": "MIMP", "col": "left",
             "topics": [("5.1 Agriculture, Horticulture & Dry-Point Settlements", ["Horticulture", "Dry-Point"]),
                        ("5.2 Thermal Power Plants, Minerals & Census 2011", ["E-to-W Power", "Goa Max Urban"])], "html": m5_html},
            {"ch": 6, "title": "06. Bihar Geography, Census & Agro-Industry", "banner_sub": "Vaishali North-of-Ganga, 8.58% Pop Share, Rohtas Paddy & Bhagalpur Silk", "prio": "MIMP", "col": "right",
             "topics": [("6.1 Bihar Physiography, North-South Ganga Districts", ["Patna-Vaishali", "Kosi Sorrow"]),
                        ("6.2 Bihar Census (8.58%), Rohtas Paddy & Bhagalpur", ["Rohtas Rice", "Bhagalpur Silk"])], "html": m6_html},
            {"ch": 7, "title": "07. World Geography & Environmental Treaties", "banner_sub": "African Rift Valley, Alborz (Tehran), Atmosphere & Global Protocols", "prio": "IMP", "col": "right",
             "topics": [("7.1 World Mountains (Alborz/Tehran), Rift Valley & Oceans", ["Rift Fossils", "Stratosphere"]),
                        ("7.2 Biosphere Reserves, Ramsar Sites & Environmental", ["Nilgiri 1986", "Montreal/Paris"])], "html": m7_html},
            {"ch": 8, "title": "08. Map Sequence Anchors & NCERT Traps", "banner_sub": "High-Speed Ordering Tables & Official Key Trap Clarifications", "prio": "MIMP", "col": "right",
             "topics": [("8.1 High-Yield Geography Sequence & Peak Tables", ["N-S / E-W Codes", "Peaks Matrix"]),
                        ("8.2 Common BPSC Geography Traps & NCERT Distinctions", ["Jindhagada E", "Goa Urban%"])], "html": m8_html},
            {"ch": 9, "title": "09. Verified TRE 1.0-3.0 Geography PYQs", "banner_sub": "Solved Official TRE Geography Questions (2023-24) & Map Drills", "prio": "MIMP", "col": "right",
             "topics": [("9.1 Solved TRE 1.0-3.0 Geography PYQs (24 Authentic", ["TRE 1.0-3.0", "Exact Keys"]),
                        ("9.2 Bihar & India Map Practice Mock MCQs", ["Bihar Rivers", "5-Option Mock"])], "html": m9_html},
        ],
    }


def build_geography_cheat_spec() -> dict:
    return {
        "out_pdf": os.path.join(PART2_ROOT, "4.Geography_and_Environment", "Geography_Cheat.pdf"),
        "subject": "Geography & Environment (Part II #4)",
        "priority_label": "IMP • 8/40 Qs (20%) • 5-8P REVISION",
        "title": "Geography & Bihar Geography — Complete Quick-Revision Cheat Book",
        "subtitle": "Solar System, Indian Physiography, Rivers, Monsoon, Soils, Bihar Districts, Parks & Verified TRE 1.0-3.0 Keys",
        "sections": [
            ("1. Solar System, Earth & Gondwana Geology [IMP]", "1. Earth/Geology", "IMP",
             card("Planets, Longitudes, Continental Drift &amp; Rock Families", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Planets, IST &amp; Tropic of Cancer</h3><ul class='pts'>"
                  "<li><b>Moon-Like Planet (TRE 3.0 Q54):</b> <b>Mercury</b> (airless, cratered). Venus = hottest (E&rarr;W rotation).</li>"
                  "<li><b>IST &amp; Parallels:</b> 82.5 deg E (Mirzapur); 1 deg lat ~ 111 km; Tropic of Cancer (23.5 deg N) cuts <b>8 states</b>.</li>"
                  "<li><b>Earth Layers:</b> Crust (SiAl), Mantle (SiMa), Core (NiFe).</li></ul></div>"
                  "<div class='box box-teal'><h3>Gondwana &amp; Three Rock Types</h3><ul class='pts'>"
                  "<li><b>Gondwana Land (TRE 1.0 Q30):</b> <b>South Peninsular Upland</b> is part of ancient southern Gondwana supercontinent.</li>"
                  "<li><b>Rocks:</b> Igneous (Basalt, Granite - primary); Sedimentary (Coal, Limestone - fossils); Metamorphic (Marble, Slate).</li></ul></div></div>")),
            ("2. Himalayas & Indian Physiography [MIMP]", "2. Physiography", "MIMP",
             card("Mandatory N-S Mountain Sequence, Area Order &amp; Eastern Ghats Trap", "MIMP",
                  "<div class='svg-box'>" + svg_geography_himalaya_india() + "</div>"
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>Mountain &amp; Area Sequences (TRE 2.0)</h3><ul class='pts'>"
                  "<li><b>Ranges North &rarr; South (Q56):</b> <b>Karakoram &rarr; Ladakh &rarr; Zanskar &rarr; Pir Panjal</b> (Code: 2, 1, 4, 3).</li>"
                  "<li><b>Area Ascending (Q55):</b> Coastal Plains &lt; Central Highlands &lt; Great Plains &lt; Northern Mts (3, 1, 2, 4).</li>"
                  "<li><b>Malnad (TRE 1.0 Q29):</b> Forested hill tract of <b>Karnataka Plateau</b> (East = Maidan).</li></ul></div>"
                  "<div class='box box-amber'><h3>Peaks &amp; Landslide Risk</h3><ul class='pts'>"
                  "<li><b>Eastern Ghats Peak (TRE 3.0 Q59):</b> <b>Jindhagada / Arma Konda</b> (1690m) beats Mahendragiri &rarr; Key <b>(E)</b>!</li>"
                  "<li><b>Western Ghats Peak:</b> Anai Mudi (2695m); Nilgiris = Doddabetta.</li>"
                  "<li><b>Low Landslide Area (TRE 2.0 Q58):</b> <b>Eastern Ghats</b> (worn old hills; vs Himalaya/W. Ghats).</li></ul></div></div>")),
            ("3. Indian Rivers, Dams & Lakes [IMP]", "3. Rivers/Dams", "IMP",
             card("Himalayan, Peninsular Estuaries &amp; Multipurpose Projects", "IMP",
                  _tbl(
                      ["River / Basin", "Origin / Landmark Project", "Critical Exam Distinction", "Priority"],
                      [
                          ["<b>Ganga System</b>", "Devprayag (Bhagirathi+Alaknanda); Tehri Dam", "Enters Bihar at Chausa; largest Ganga stretch in Patna", pcluster()],
                          ["<b>Indus Treaty (1960)</b>", "Bhakra Nangal (Sutlej); Pong (Beas)", "Eastern (Ravi/Beas/Sutlej) to India; Western to Pakistan", pcluster()],
                          ["<b>Narmada &amp; Tapi</b>", "Amarkantak / Multai; Sardar Sarovar", "Flow West in <b>Rift Valleys</b> &rarr; form <b>Estuaries</b> (no delta)", pcluster()],
                          ["<b>Major Lakes &amp; Dams</b>", "Hirakud (Mahanadi longest dam); Wular, Chilika, Loktak", "Loktak (Manipur) has floating Keibul Lamjao park", pcluster()],
                      ],
                      ["20%", "31%", "33%", "16%"],
                  ))),
            ("4. Monsoon, Cyclones & Rainfall [MIMP]", "4. Climate", "MIMP",
             card("Trewartha India, Withdrawal Dates &amp; Coromandel Storms", "MIMP",
                  _tbl(
                      ["Concept", "Verified Fact / Rule", "TRE Verification", "Priority"],
                      [
                          ["<b>Trewartha Climate</b>", "India = <b>Subtropical Monsoon Climate</b>", "TRE 1.0 Q26", pcluster()],
                          ["<b>Hyderabad Withdrawal</b>", "Normal SW Monsoon retreat date = <b>15th October</b>", "TRE 1.0 Q27", pcluster()],
                          ["<b>Cyclone Belt</b>", "Originate mainly between <b>10 deg N and 15 deg N</b> (Bay of Bengal)", "TRE 2.0 Q57", pcluster()],
                          ["<b>Coromandel Coast</b>", "Heavy <b>Oct-Nov NE Monsoon rain</b> &amp; most violent tropical cyclones", "TRE 2.0 Q59 &amp; Q61", pcluster()],
                      ],
                      ["22%", "42%", "20%", "16%"],
                  ))),
            ("5. Soils, Erosion & Natural Vegetation [MIMP]", "5. Soils & Flora", "MIMP",
             card("ICAR Soil Classes, Gully Ravines &amp; NCERT Conservation Trap", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Soils &amp; Erosion (TRE 2.0 Q60)</h3><ul class='pts'>"
                  "<li><b>Alluvial (~43%):</b> Khadar (new fertile flood silt) vs Bhangar (old terraces).</li>"
                  "<li><b>Black (Regur):</b> Basalt lava cotton soil; self-ploughing. Laterite = Tea/Cashew/Bricks.</li>"
                  "<li><b>Gully Erosion (Q60):</b> Running water cuts deep channels in clay &rarr; Chambal Badlands!</li></ul></div>"
                  "<div class='box box-teal'><h3>Flora, Parks &amp; NCERT Trap</h3><ul class='pts'>"
                  "<li><b>Depletion Trap (TRE 3.0 Q60):</b> <b>Grazing &amp; fuelwood</b> is NOT a primary NCERT depletion cause (Agri expansion &amp; mega-projects are!).</li>"
                  "<li><b>Largest Cover:</b> Tropical Deciduous (Sal, Teak); Sundarbans = Mangroves.</li>"
                  "<li><b>1st Reserve/Park:</b> Nilgiri (1986) / Jim Corbett (1936).</li></ul></div></div>")),
            ("6. Agriculture, Power Plants & Census 2011 [MIMP]", "6. Power/Census", "MIMP",
             card("Crops, Dry-Point Settlements, Thermal E-W Order &amp; Urbanization", "MIMP",
                  "<ul class='pts'>"
                  "<li><b>Horticulture (TRE 2.0 Q62):</b> Cultivation of <b>fruits &amp; vegetables</b> (Kharif=Jun-Oct Rice/Maize; Rabi=Oct-Mar Wheat/Mustard).</li>"
                  "<li><b>Dry-Point Settlements (TRE 3.0 Q56):</b> Built on raised dry ground above flood/marsh zones (Official Key <b>(D)</b>).</li>"
                  "<li><b>Thermal Power Plants East &rarr; West (TRE 1.0 Q25):</b> <b>Namrup (Assam) &rarr; Obra (UP) &rarr; Parichha (Jhansi, UP) &rarr; Kota (Raj)</b> (2, 3, 4, 1).</li>"
                  "<li><b>Max Urbanization 2011 (TRE 1.0 Q28):</b> <b>Goa (~62.2%)</b> leads India in % urban population.</li></ul>")),
            ("7. Bihar Geography, Census & Economic Districts [MIMP]", "7. Bihar Map", "MIMP",
             card("North-South Ganga Split, Rivers, 8.58% Share, Paddy &amp; Silk", "MIMP",
                  _tbl(
                      ["Bihar Indicator", "Exact Geographical Fact", "TRE Link", "Priority"],
                      [
                          ["<b>India Population Share</b>", "<b>8.58%</b> (~10.41 Cr of 121 Cr, 3rd largest state)", "TRE 1.0 Q31", pcluster()],
                          ["<b>South vs North Ganga</b>", "<b>Vaishali lies NORTH</b> of Ganga (Patna-Vaishali NOT south-bank pair)", "TRE 1.0 Q32", pcluster()],
                          ["<b>Kosi &amp; 12 Ganga Dists</b>", "Kosi = Sorrow of Bihar; Ganga flows Buxar to Katihar (Patna longest)", "State Geo", pcluster()],
                          ["<b>Max Paddy / Silk City</b>", "<b>Rohtas</b> = Rice Bowl (Paddy) | <b>Bhagalpur</b> = Silk City (Tussar)", "TRE 3.0 Q57 &amp; Q61", pcluster()],
                      ],
                      ["23%", "41%", "20%", "16%"],
                  ))),
            ("8. World Geography, Fossils & Treaties [IMP]", "8. World & Env", "IMP",
             card("African Rift Valley, Alborz Range &amp; Atmospheric Layers", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>World Landforms (TRE 3.0)</h3><ul class='pts'>"
                  "<li><b>Origin of Man (TRE 3.0 Q55):</b> Oldest hominid fossils in <b>Rift Valley of Africa</b>.</li>"
                  "<li><b>Tehran Mountain (TRE 3.0 Q58):</b> Southern foothills of <b>Alborz (Elburz) Mountains</b>.</li>"
                  "<li><b>Fold Mountains:</b> Andes (longest), Rockies, Alps, Himalayas | Deepest = Mariana Trench.</li></ul></div>"
                  "<div class='box box-amber'><h3>Atmosphere &amp; Protocols</h3><ul class='pts'>"
                  "<li><b>Layers:</b> Troposphere (weather), <b>Stratosphere (O3 ozone, jets)</b>, Ionosphere (radio).</li>"
                  "<li><b>Treaties:</b> Ramsar 1971 (Wetlands), Montreal 1987 (CFC), Rio 1992, Kyoto 1997 &amp; Paris 2015.</li></ul></div></div>")),
            ("9. Indian Passes, Islands, Minerals & Agri Revolutions [MIMP]", "9. Passes/Mines", "MIMP",
             card("High-Yield Passes, Channel Borders, Ores &amp; Agricultural Revolutions", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Mountain Passes &amp; Islands</h3><ul class='pts'>"
                  "<li><b>Passes:</b> Zoji La (Srinagar-Leh), Shipki La &amp; Rohtang (HP), Nathu La &amp; Jelep La (Sikkim), Palghat &amp; Thalghat (W. Ghats).</li>"
                  "<li><b>Channels &amp; Islands:</b> <b>10 deg Channel</b> separates Andaman &amp; Nicobar; <b>Barren Island</b> (only active volcano); Indira Point (6 deg 45 min N).</li>"
                  "<li><b>Waterfalls:</b> Jog/Gersoppa (Sharavati), Shivasamudram (Kaveri), Kunchikal (Varahi).</li></ul></div>"
                  "<div class='box box-teal'><h3>Minerals, Mines &amp; Revolutions</h3><ul class='pts'>"
                  "<li><b>Mines:</b> Jharia/Raniganj (Coal), Digboi/Mumbai High (Oil), Khetri (Copper), Panna (Diamond), Kolar (Gold), Jaduguda (Uranium).</li>"
                  "<li><b>Revolutions:</b> Green (Wheat/Rice, Swaminathan), White (Milk, Kurien), Blue (Fish), Yellow (Oilseeds), Golden (Horticulture/Honey).</li></ul></div></div>")),
            ("10. Ports, Waterways, World Straits & TRE 24-Q Matrix [MIMP]", "10. Ports/TRE", "MIMP",
             card("Major Ports, Straits, Grasslands &amp; Official TRE 1.0-3.0 Key Matrix", "MIMP",
                  "<div class='fml-box'><b>Major Seaports &amp; Straits:</b> Kandla/Deendayal (Tidal, Guj), Vishakhapatnam (Deepest landlocked), Paradip (Odisha), Haldia (Riverine) | <b>Straits:</b> Palk (India-SL), Malacca (Pacific-Indian), Bering (Asia-NA) | <b>Grasslands:</b> Prairies (NA), Pampas (Arg), Steppes (Eurasia), Downs (Aus).</div>"
                  + _tbl(
                      ["TRE Exam", "Verified Geography Question &amp; Final Official Key Summary (All 24 Qs)", "Priority"],
                      [
                          ["<b>TRE 1.0 (Q25-Q32)</b>", "Thermal E-W (<b>Namrup-Obra-Parichha-Kota</b>) | Trewartha (<b>Subtropical Monsoon</b>) | Hyd Withdraw (<b>15 Oct</b>) | Urban (<b>Goa</b>) | Malnad (<b>Karnataka</b>) | Upland (<b>Gondwana</b>) | Bihar Pop (<b>8.58%</b>) | Not S-Ganga (<b>Patna-Vaishali</b>)", pcluster()],
                          ["<b>TRE 2.0 (Q55-Q62)</b>", "Area Asc (<b>3,1,2,4</b>) | Ranges N-S (<b>Karakoram-Ladakh-Zanskar-Pir Panjal</b>) | Cyclones (<b>10-15N</b>) | Non-Landslide (<b>E. Ghats</b>) | Cyclone Coast (<b>Coromandel</b>) | Deep Channels (<b>Gully Erosion</b>) | Oct-Nov Rain (<b>Coromandel</b>) | Fruit/Veg (<b>Horticulture</b>)", pcluster()],
                          ["<b>TRE 3.0 (Q54-Q61)</b>", "Moon-like (<b>Mercury</b>) | Human Fossils (<b>Africa Rift</b>) | Dry-point (<b>D</b>) | Bihar Paddy (<b>Rohtas</b>) | Tehran Mt (<b>Alborz</b>) | E. Ghats Peak (<b>E - Jindhagada</b>) | Not Depletion (<b>Grazing/Fuelwood</b>) | Bihar Silk (<b>Bhagalpur</b>)", pcluster()],
                      ],
                      ["20%", "64%", "16%"],
                  ))),
            ("11. Simple Analogies & 5-Point Map Checklist [IMP]", "11. Checklist", "IMP",
             card("Instant Sequence Memory Aids", "IMP",
                  "<ol class='pts'>"
                  "<li><b>Himalayan N-S Code (K-L-Z-P):</b> 'King Lear Zips Pants' = Karakoram &rarr; Ladakh &rarr; Zanskar &rarr; Pir Panjal.</li>"
                  "<li><b>Coromandel Double Event:</b> Bay of Bengal East Coast absorbs BOTH retreating Oct-Nov monsoon AND violent cyclones!</li>"
                  "<li><b>Gandhi Setu Geography Check:</b> Crosses Ganga from South (Patna) to North (Vaishali) &rarr; Vaishali is North Bank!</li>"
                  "<li><b>Goa % vs Maharashtra Headcount:</b> Small state Goa (~62%) tops % urbanization ahead of Maharashtra.</li>"
                  "<li><b>Jindhagada Peak Alert:</b> Arma Konda / Jindhagada (1690m) tops Mahendragiri (1501m) in Eastern Ghats &rarr; check Option (E)!</li>"
                  "</ol>")),
            ("12. Bihar Rivers, Soils & Conservation Map [MIMP]", "12. Bihar Map", "MIMP",
             card("Bihar Agro-Climatic Zones, River Tributaries &amp; Wildlife Sanctuaries", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>North vs South Bihar Tributaries</h3><ul class='pts'>"
                  "<li><b>North Tributaries (Himalayan):</b> Ghaghara (joins Saran), Gandak (Hajipur), Burhi Gandak, Bagmati, <b>Kosi</b> (Kursela, shifts course!), Mahananda (Katihar).</li>"
                  "<li><b>South Tributaries (Peninsular):</b> Karamnasa, <b>Son</b> (joins near Maner/Danapur), Punpun (Fatuha), Phalgu/Niranjana (Gaya), Kiul.</li>"
                  "<li><b>Soils:</b> Terai (N border), Khadar (N floods), Tal (Backwater south of Ganga levees), Balthar (Kaimur).</li></ul></div>"
                  "<div class='box box-teal'><h3>Sanctuaries &amp; Waterways</h3><ul class='pts'>"
                  "<li><b>Valmiki Tiger Reserve:</b> West Champaran (Gandak valley); <b>Kanwar Lake:</b> Begusarai (1st Bihar Ramsar).</li>"
                  "<li><b>Vikramshila Dolphin Sanctuary:</b> Sultanganj to Kahalgaon (Bhagalpur); <b>Kakolat Waterfall:</b> Nawada.</li>"
                  "<li><b>Highest Bihar Peak:</b> Someshwar Fort (874m, West Champaran); Hot springs = Rajgir &amp; Munger.</li></ul></div></div>")),
            ("13. Climate Belts, Ocean Currents & Winds Matrix [IMP]", "13. Winds/Ocean", "IMP",
             card("Planetary Winds, Warm vs Cold Currents &amp; Pressure Systems", "IMP",
                  _tbl(
                      ["Wind / Current", "Classification / Ocean", "Signature Weather Effect", "Priority"],
                      [
                          ["<b>Trade Winds &amp; Westerlies</b>", "0-30 deg / 30-60 deg Lat", "Trades blow toward Equator (NE/SE); Roaring Forties in South", pcluster()],
                          ["<b>Warm Ocean Currents</b>", "Gulf Stream, Kuroshio, Brazil", "Raise coastal temperature &amp; bring rainfall (ice-free ports)", pcluster()],
                          ["<b>Cold Ocean Currents</b>", "Humboldt/Peru, Labrador, Benguela", "Cause coastal aridity/deserts (Atacama) &amp; plankton fishing zones", pcluster()],
                          ["<b>El Nino vs La Nina</b>", "Eastern Pacific Warming vs Cooling", "El Nino weakens Indian Monsoon; La Nina strengthens it!", pcluster()],
                      ],
                      ["21%", "25%", "38%", "16%"],
                  ))),
            ("14. Census 2011 India vs Bihar & Tribes Matrix [MIMP]", "14. Census 2011", "MIMP",
             card("Demographic Scorecard (2011) &amp; Major Tribes of India/Bihar", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Census 2011: India vs Bihar</h3><ul class='pts'>"
                  "<li><b>Population Share:</b> Bihar = <b>8.58%</b> (10.41 Cr) of India (121 Cr, 3rd Rank).</li>"
                  "<li><b>Density:</b> Bihar = <b>1106 /sq km</b> (1st among states!) vs India = 382.</li>"
                  "<li><b>Sex Ratio / Literacy:</b> India (943 / 74.04%) vs Bihar (918 / 61.8%).</li>"
                  "<li><b>Highest Urban %:</b> Goa (62.2%) in India; Patna in Bihar.</li></ul></div>"
                  "<div class='box box-teal'><h3>Tribes &amp; International Borders</h3><ul class='pts'>"
                  "<li><b>Tribes:</b> Bhil &amp; Gond (largest), Santhal &amp; Tharu (Bihar), Toda (Nilgiri), Jarawa/Sentinelese (Andaman).</li>"
                  "<li><b>India Borders:</b> Longest with <b>Bangladesh (4096 km)</b> &gt; China &gt; Pakistan &gt; Nepal (Bihar shares 7 districts with Nepal!).</li>"
                  "<li><b>Tropic of Cancer (8 States):</b> Guj, Raj, MP, CG, Jhk, WB, Tripura, Mizoram.</li></ul></div></div>")),
            ("15. World Rivers, Continents, Cities & Indian Waterways [IMP]", "15. World/Cities", "IMP",
             card("Highest Peaks, Longest Rivers, National Waterways &amp; Top Crop States", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>World Extremes &amp; Rivers</h3><ul class='pts'>"
                  "<li><b>Rivers:</b> Nile (longest), Amazon (largest volume), Yangtze (Asia longest), Danube (most countries).</li>"
                  "<li><b>7-Summit Peaks:</b> Everest (Asia), Aconcagua (S. America), Denali (N. America), Kilimanjaro (Africa), Elbrus (Europe).</li>"
                  "<li><b>Deserts &amp; Lakes:</b> Sahara (largest hot), Atacama (driest), Baikal (deepest lake), Caspian (largest).</li></ul></div>"
                  "<div class='box box-teal'><h3>Indian Cities, Waterways &amp; Crop Leaders</h3><ul class='pts'>"
                  "<li><b>Waterways:</b> <b>NW-1 Ganga</b> (Prayagraj-Haldia, longest), NW-2 Brahmaputra (Dhubri-Sadiya).</li>"
                  "<li><b>Top Producing States:</b> Rice (WB), Wheat &amp; Sugarcane (UP), Cotton &amp; Groundnut (Guj), Tea (Assam), Coffee (KA).</li>"
                  "<li><b>Sobriquets:</b> Jaipur (Pink City), Ahmedabad (Manchester of India), Bengaluru (Silicon Valley), Bhagalpur (Silk City).</li></ul></div></div>")),
            ("16. Top 14 Verified TRE 1.0-3.0 Geography Drill [MIMP]", "16. PYQ Drill", "MIMP",
             card("Complete 5-Option Exam Verification Set", "MIMP",
                  _cmcq([
                      ("IMP", "TRE1", "Power", "East to West thermal plants: 1.Kota 2.Namrup 3.Obra 4.Parichha:", ["1,2,3,4", "2,4,1,3", "2,3,4,1", "More than one", "None"], 2, "Assam -> UP -> UP -> Raj."),
                      ("IMP", "TRE1", "Climate", "Climate in India according to Trewartha:", ["Savanna", "Subtropical monsoon", "Mediterranean", "More than one", "None"], 1, "Subtropical monsoon climate."),
                      ("IMP", "TRE1", "Monsoon", "Normal SW monsoon withdrawal date at Hyderabad:", ["1 Oct", "15 Oct", "1 Nov", "More than one", "None"], 1, "IMD normal = 15 October."),
                      ("IMP", "TRE1", "Urban", "Maximum urbanization state (Census 2011):", ["Goa", "Maharashtra", "Karnataka", "More than one", "None"], 0, "Goa leads at ~62.2%."),
                      ("IMP", "TRE1", "Plateau", "Malnad region belongs to which plateau?", ["Telangana", "Maharashtra", "Karnataka", "More than one", "None"], 2, "Western hill tract of Karnataka."),
                      ("MIMP", "TRE1", "Bihar", "Bihar share of India total population:", ["8.58%", "10.10%", "12.25%", "More than one", "None"], 0, "10.41 Cr / 121 Cr = 8.58%."),
                      ("IMP", "TRE2", "Ranges", "N to S: 1.Ladakh 2.Karakoram 3.Pir Panjal 4.Zanskar:", ["1,3,2,4", "2,1,4,3", "3,4,1,2", "More than one", "None"], 1, "Karakoram->Ladakh->Zanskar->Pir Panjal."),
                      ("IMP", "TRE2", "Hazards", "Area that is NOT landslide-prone:", ["Western Ghats", "Eastern Ghats", "Himalayas", "More than one", "None"], 1, "Eroded old Eastern Ghats."),
                      ("IMP", "TRE2", "Erosion", "Deep water channels in clayey soils cause:", ["Gully erosion", "Sheet erosion", "Deforestation", "More than one", "None"], 0, "Gully erosion (Chambal)."),
                      ("IMP", "TRE2", "Coast", "Heavy rainfall in October and November occurs at:", ["Garo Hills", "Coromandel Coasts", "Chota Nagpur", "More than one", "None"], 1, "Retreating NE monsoon (TN)."),
                      ("IMP", "TRE3", "Planet", "Which is the moon-like planet?", ["Mercury", "Mars", "Earth", "More than one", "None"], 0, "Airless, heavily cratered Mercury."),
                      ("MIMP", "TRE3", "Crops", "Maximum paddy district in Bihar:", ["Bhojpur", "Rohtas", "Nalanda", "More than one", "None"], 1, "Rohtas = Rice Bowl."),
                      ("MIMP", "TRE3", "Peaks", "Highest peak in Eastern Ghats:", ["Anai Mudi", "Kanchenjunga", "Mahendragiri", "More than one", "None"], 4, "Jindhagada not listed -> (E)."),
                      ("MIMP", "TRE3", "Silk", "Maximum silk textile production in Bihar:", ["Madhubani", "Bhagalpur", "Aurangabad", "More than one", "None"], 1, "Bhagalpur = Silk City."),
                  ]))),
        ],
    }


# ==============================================================================
# 5. POLITY, ECONOMY & GENERAL AWARENESS (PART II #5 • 6-8/40 Qs per paper)
# ==============================================================================

def build_polity_notes_spec() -> dict:
    m1_html = (
        ncard(
            "1.1 Constituent Assembly, Sources & Schedules 1-12",
            "MIMP",
            "<div class='def-box'><b>Constitutional Making:</b> Constituent Assembly met on <b>9 Dec 1946</b> (Temp Pres: Dr. Sachchidananda Sinha of Bihar; "
            "Permanent Pres: <b>Dr. Rajendra Prasad</b>, 11 Dec 1946; Drafting Committee Chair: <b>Dr. B. R. Ambedkar</b>). Adopted <b>26 Nov 1949</b>; enforced <b>26 Jan 1950</b>.</div>"
            + _tbl(
                ["Borrowed Feature", "Source Country", "Key Schedules (Mnemonics: TEARS OF OLD PM)", "Priority"],
                [
                    ["Parliamentary Govt, Single Citizenship, Writs", "<b>United Kingdom</b>", "1(States), 2(Salaries), 3(Oaths), 4(Rajya Sabha seats)", pcluster()],
                    ["Fundamental Rights, Judicial Review, Preamble", "<b>USA</b>", "5(Scheduled Areas), 6(AMTM NE Tribal), 7(Lists U/S/C)", pcluster()],
                    ["DPSP, Presidential Election Method", "<b>Ireland</b>", "8(22 Languages), 9(Land Reforms), 10(Anti-Defection 52nd)", pcluster()],
                    ["Concurrent List (Aus) / Amendments (SA) / Duties (USSR)", "<b>Aus / SA / USSR</b>", "11(Panchayats 73rd, 29 items), 12(Municipalities 74th, 18)", pcluster()],
                ],
                ["28%", "17%", "39%", "16%"],
            ),
            sub="NCERT Class IX-XI Indian Constitution • Sources & All 12 Schedules",
            syl=True,
        )
        + ncard(
            "1.2 Preamble, Citizenship (Art 5-11) & CAA 2024 Processing",
            "MIMP",
            "<div class='ex-box'><b>TRE 3.0 Q47 (Citizenship Amendment Act Rules 2024):</b> Applications under the CAA 2019 Rules (notified March 2024) are handled by "
            "<b>District-Level Committees headed by the Department of Posts</b> and <b>Empowered Committees headed by the Director of Census Operations</b> "
            "&rarr; Official TRE 3.0 answer marked <b>(D) More than one of the above</b>!</div>"
            "<ul class='pts'>"
            "<li><b>Preamble:</b> 42nd Amendment (1976) added only 3 words: <b>Socialist, Secular, Integrity</b>.</li>"
            "<li><b>Citizenship (Part II, Art 5-11):</b> Citizenship Act 1955 gives 5 ways to acquire (Birth, Descent, Registration, Naturalisation, Incorporation).</li>"
            "</ul>",
            sub="Preamble Amendments & Verified TRE 3.0 CAA Administrative Workflow",
            syl=True,
        )
    )

    m2_html = (
        ncard(
            "2.1 Fundamental Rights (Art 12-35) & 5 Writs",
            "MIMP",
            _tbl(
                ["Right / Article", "Core Provision", "5 Writs (Art 32 / Art 226)", "Priority"],
                [
                    ["<b>Equality (Art 14-18)</b>", "Law equality, Art 17 Untouchability end, Art 18 Titles end", "<b>Habeas Corpus:</b> Produce detained body", pcluster()],
                    ["<b>Freedom (Art 19-22)</b>", "6 freedoms (Art 19), Art 21 Life, <b>Art 21A</b> Free Ed (6-14, 86th)", "<b>Mandamus:</b> Command public official to perform duty", pcluster()],
                    ["<b>Exploitation &amp; Religion (23-28)</b>", "Art 24 No child labour &lt;14; Art 25 Freedom of conscience", "<b>Prohibition &amp; Certiorari:</b> Higher court stops/quashes lower", pcluster()],
                    ["<b>Constitutional Remedies (Art 32)</b>", "Ambedkar called it <b>'Heart &amp; Soul'</b> (Property moved to Art 300A)", "<b>Quo Warranto:</b> 'By what authority' holds public office", pcluster()],
                ],
                ["24%", "32%", "28%", "16%"],
            ),
            sub="Magna Carta of India (Part III) & Supreme/High Court Writs",
            syl=True,
        )
        + ncard(
            "2.2 DPSP (Art 36-51), Duties (Art 51A) & Key Amendments",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-teal'><h3>DPSP (Part IV) &amp; Duties (Part IVA)</h3>"
            "<ul class='pts'>"
            "<li><b>DPSP Non-Justiciable:</b> Art 40 (Gram Panchayats), Art 44 (Uniform Civil Code), Art 48A (Environment), Art 51 (Int'l Peace).</li>"
            "<li><b>Fundamental Duties (Art 51A):</b> Added by <b>42nd Amend (1976)</b> on Swaran Singh Committee recommendation (now <b>11 Duties</b>; 11th added by 86th).</li>"
            "</ul></div>"
            "<div class='box box-navy'><h3>Landmark Constitutional Amendments</h3>"
            "<ul class='pts'>"
            "<li><b>42nd (1976):</b> Mini Constitution; <b>44th (1978):</b> Property legal right (300A); <b>61st (1988):</b> Voting age 21 &rarr; 18.</li>"
            "<li><b>73rd &amp; 74th (1992):</b> Panchayati Raj &amp; Municipalities; <b>101st:</b> GST; <b>106th:</b> 33% Women's Reservation.</li>"
            "</ul></div></div>",
            sub="Directive Principles, 11 Duties & Must-Know Constitutional Amendments",
            syl=True,
        )
    )

    m3_html = (
        ncard(
            "3.1 President, PM, Parliament (Art 79-122) & Money Bill",
            "MIMP",
            "<div class='svg-box'>" + svg_polity_pillars() + "</div>"
            + "<ul class='pts'>"
            "<li><b>President (Art 52-61):</b> Min age 35; elected by MPs + MLAs (no nominated); Pardoning power <b>Art 72</b>; Ordinance <b>Art 123</b>; Impeachment Art 61.</li>"
            "<li><b>Parliament (Art 79):</b> President + Rajya Sabha (max 250, min age 30, 6-yr term, 12 nominated) + Lok Sabha (max 550, min age 25, 5-yr term).</li>"
            "<li><b>Money Bill (Art 110):</b> Introduced only in Lok Sabha with President prior consent; Speaker certifies; Rajya Sabha can hold max <b>14 days</b>. Joint Sitting = <b>Art 108</b>.</li>"
            "</ul>",
            sub="Three Constitutional Pillars, Legislative Procedures & Age Limits",
            syl=True,
        )
        + ncard(
            "3.2 Supreme Court, Emergency & Constitutional Bodies",
            "IMP",
            _tbl(
                ["Constitutional Body / Provision", "Key Article", "Appointment / Tenure / Exam Note", "Priority"],
                [
                    ["<b>Supreme Court &amp; Judicial Review</b>", "Art 124 / Art 13", "Retires at age <b>65</b>; High Court judge retires at <b>62</b> (Art 217)", pcluster()],
                    ["<b>CAG / Election Comm. / UPSC</b>", "Art 148 / 324 / 315", "6 yrs or 65 yrs; ECI conducts Parliament, State &amp; Pres/VP elections", pcluster()],
                    ["<b>Finance Commission / Attorney Gen.</b>", "Art 280 / Art 76", "16th FC Chair: Arvind Panagariya; AG = highest law officer", pcluster()],
                    ["<b>Three Emergencies</b>", "Art 352 / 356 / 360", "National (352), President's Rule (356), Financial (360 - never imposed)", pcluster()],
                ],
                ["26%", "18%", "40%", "16%"],
            ),
            sub="Guardian of Constitution, Independent Commissions & Emergencies",
            syl=True,
        )
    )

    m4_html = (
        ncard(
            "4.1 Governor, CM, State Legislature & Bihar Admin",
            "IMP",
            "<div class='grid2'>"
            "<div class='box box-blue'><h3>State Executive &amp; Bicameral Bihar</h3>"
            "<ul class='pts'>"
            "<li><b>Governor (Art 153-161):</b> Appointed by President; Pardoning Art 161; Ordinance Art 213.</li>"
            "<li><b>Bicameral States (6):</b> <b>Bihar, UP, Maharashtra, Karnataka, Andhra, Telangana</b> (Legislative Assembly 243 + Legislative Council 75 in Bihar; 40 Lok Sabha, 16 Rajya Sabha seats).</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Bihar Backward Classes Commission (TRE 1.0 Q23)</h3>"
            "<ul class='pts'>"
            "<li><b>TRE 1.0 Q23 Key Fact:</b> Bihar Government appointed retired <b>Justice Sanjay Kumar</b> as Chairman of the State Commission for Backward Classes (Jan 2022 notification).</li>"
            "<li>First CM of Bihar: Sri Krishna Sinha; First Governor: Jairamdas Daulatram.</li>"
            "</ul></div></div>",
            sub="State Legislature Seats in Bihar & State Commissions",
            syl=True,
        )
        + ncard(
            "4.2 Panchayati Raj (73rd Amendment) & Urban Local Bodies",
            "MIMP",
            "<ul class='pts'>"
            "<li><b>Evolution:</b> Balwant Rai Mehta (1957, 3-tier) &rarr; First Panchayat at <b>Nagaur, Rajasthan (2 Oct 1959)</b> &rarr; Ashok Mehta (1977, 2-tier) &rarr; L.M. Singhvi &rarr; <b>73rd Amend (1992, 24 Apr 1993)</b>.</li>"
            "<li><b>Bihar Special Landmark:</b> Bihar was the <b>FIRST state in India (2006)</b> to provide <b>50% reservation for women</b> in Panchayati Raj Institutions (Gram Panchayat, Panchayat Samiti, Zila Parishad).</li>"
            "</ul>",
            sub="Grassroots Democracy, Art 243 & Bihar's 50% Women Quota",
            syl=True,
        )
    )

    m5_html = (
        ncard(
            "5.1 NITI Aayog, Five-Year Plans, RBI & Inflation",
            "IMP",
            _tbl(
                ["Economic Institution / Concept", "Key Details", "Exam Distinction", "Priority"],
                [
                    ["<b>Planning Comm. &rarr; NITI Aayog</b>", "1950 &rarr; <b>1 Jan 2015</b> (PM is Ex-Officio Chair)", "Think tank ('Cooperative Federalism'); 1st Plan = Agriculture, 2nd = Mahalanobis", pcluster()],
                    ["<b>RBI &amp; Monetary Policy</b>", "Est. 1 Apr 1935 (Hilton Young), Nationalized 1949", "Tools: Repo, Reverse Repo, CRR, SLR; RBI issues notes except Rs 1/coins", pcluster()],
                    ["<b>GDP vs GNP &amp; Fiscal Deficit</b>", "GNP = GDP + Net Factor Income Abroad", "Fiscal Deficit = Total Exp - Non-debt Receipts", pcluster()],
                    ["<b>GST (101st Amendment)</b>", "Implemented <b>1 July 2017</b> (Indirect Destination Tax)", "GST Council headed by Union Finance Minister (Art 279A)", pcluster()],
                ],
                ["24%", "28%", "32%", "16%"],
            ),
            sub="Macroeconomics, Monetary Policy Tools & Indirect Tax Reform",
            syl=True,
        )
        + ncard(
            "5.2 UPI Global Expansion & Digital India Portals",
            "MIMP",
            "<div class='ex-box'><b>Verified TRE Current Economy &amp; Portals:</b><br>"
            "&bull; <b>UPI Launch Abroad (TRE 3.0 Q48):</b> India launched UPI in <b>Mauritius</b> and Sri Lanka in Feb 2024 (France earlier).<br>"
            "&bull; <b>UTSAH Portal (TRE 1.0 Q18):</b> Launched by <b>UGC</b> (Undertaking Transformative Strategies and Actions in Higher Education).<br>"
            "&bull; <b>Green Hydrogen (TRE 1.0 Q20 &amp; TRE 3.0 Q51):</b> Produced by <b>Electrolysis</b> of water; India's 1st 99.999% pure green H2 plant commissioned at <b>Jorhat, Assam</b> (Oil India Ltd).</div>",
            sub="NPCI UPI Expansion, UGC Portals & Clean Hydrogen Economy",
            syl=True,
        )
    )

    m6_html = (
        ncard(
            "6.1 ISRO Missions: Chandrayaan-3, Gaganyaan & Kalam SLV",
            "MIMP",
            "<ul class='pts'>"
            "<li><b>Chandrayaan-2 to Chandrayaan-3 Message (TRE 2.0 Q51):</b> Orbiter welcomed Vikram lander in Aug 2023 saying <b>'Welcome, buddy'</b>! Landing site (23 Aug 2023) named <i>Shiv Shakti Point</i> (National Space Day = 23 Aug).</li>"
            "<li><b>Gaganyaan (TRE 3.0 Q49):</b> ISRO's human spaceflight spacecraft to carry Indian astronauts (Vyomanauts) into Low Earth Orbit.</li>"
            "<li><b>A.P.J. Abdul Kalam Student SLV Mission (TRE 1.0 Q19):</b> Launched on <b>19 February 2023</b> from Pattipulam, Tamil Nadu carrying 150 student PICO satellites.</li>"
            "<li><b>Aditya-L1:</b> India's first solar observatory placed at Sun-Earth Lagrange Point L1.</li>"
            "</ul>",
            sub="ISRO Space Landmarks Frequently Tested in BPSC TRE 1.0-3.0",
            syl=True,
        )
        + ncard(
            "6.2 Science-Tech Initiatives & Global Indices (TRE 3.0)",
            "IMP",
            "<ul class='pts'>"
            "<li><b>Cost of Living Index 2024 (TRE 3.0 Q52):</b> In Numbeo 2024 cost-of-living ranking, the TRE 3.0 key marked <b>Pakistan</b> as cheaper / 'better on cost parameter' than India (ahead of Nigeria/Bangladesh in that key).</li>"
            "<li><b>UN International Year of Millets (TRE 1.0 Q21):</b> Declared for <b>2023</b> upon India's proposal ('Shree Anna').</li>"
            "</ul>",
            sub="Global Indices & UN Year Declarations",
            syl=True,
        )
    )

    m7_html = (
        ncard(
            "7.1 International Groupings: G20 (African Union) & G7",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>G20 Delhi 2023 &amp; African Union (TRE 2.0 Q54)</h3>"
            "<ul class='pts'>"
            "<li><b>African Union (55 nations):</b> Became 21st permanent G20 member during New Delhi Summit (Sept 2023); Chairperson was <b>Azali Assoumani</b> (Reconciled TRE 2.0 Final Key: <b>(A)</b>!).</li>"
            "<li>G20 Theme: <i>Vasudhaiva Kutumbakam</i> ('One Earth, One Family, One Future').</li>"
            "</ul></div>"
            "<div class='box box-teal'><h3>G7, BRICS &amp; World Leaders (TRE 2.0 &amp; 3.0)</h3>"
            "<ul class='pts'>"
            "<li><b>G7 Non-Member (TRE 3.0 Q50):</b> Members = USA, Canada, UK, France, Germany, Italy, Japan; <b>Russia</b> is NOT a member (suspended 2014).</li>"
            "<li><b>Ireland PM (TRE 2.0 Q53):</b> Leo Varadkar elected 2nd term (Dec 2022).</li>"
            "<li><b>India Bloc Full Form (TRE 2.0 Q50):</b> Indian National Developmental Inclusive Alliance.</li>"
            "</ul></div></div>",
            sub="Summits, Groupings & Political Abbreviations",
            syl=True,
        )
        + ncard(
            "7.2 Awards, Cinema, Sports & Global Facts (TRE 1.0-3.0)",
            "IMP",
            _tbl(
                ["Award / Cultural Milestone", "Verified Answer", "TRE Exam Ref", "Priority"],
                [
                    ["<b>2022 Nobel Peace Prize</b>", "<b>Ales Bialiatski</b> (+ Memorial &amp; Center for Civil Liberties)", "TRE 1.0 Q22", pcluster()],
                    ["<b>Oppenheimer Director (2023)</b>", "<b>Christopher Nolan</b> (Best Picture &amp; Director Oscars)", "TRE 2.0 Q48", pcluster()],
                    ["<b>Twitter Blue Bird Logo (2012)</b>", "Designed by <b>Martin Grasser</b> (before X)", "TRE 2.0 Q47", pcluster()],
                    ["<b>2026 CWG Host Pullout / China 1989</b>", "<b>Victoria, Australia</b> pulled out / TRE Key: <b>Jiang Zemin</b>", "TRE 2.0 Q49, Q52", pcluster()],
                ],
                ["26%", "38%", "20%", "16%"],
            ),
            sub="Nobel Prizes, Cinema, Media & Sports Event Keys",
            syl=True,
        )
    )

    m8_html = (
        ncard(
            "8.1 Bihar Heritage: Dariya Saheb, Bhojpuri Cinema & Arts",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-amber'><h3>Saint-Poet &amp; First Cinema (TRE 1.0 Q17 &amp; Q24)</h3>"
            "<ul class='pts'>"
            "<li><b><i>Gyan Deepak</i> Author (TRE 1.0 Q17):</b> Saint-poet <b>Dariya Saheb</b> of Dharkandha (Rohtas, Bihar), founder of Dariyapanthi sect.</li>"
            "<li><b>First Bhojpuri Film (TRE 1.0 Q24):</b> <i><b>Ganga Maiya Tohe Piyari Chadhaibo</b></i> (1963, inspired by Dr. Rajendra Prasad).</li>"
            "</ul></div>"
            "<div class='box box-blue'><h3>Bihar Culture, Monuments &amp; GI Tags</h3>"
            "<ul class='pts'>"
            "<li><b>Paintings &amp; Dance:</b> Madhubani (Mithila) Painting, Manjusha Art (Bhagalpur), Jat-Jatin, Bidesia (Bhikhari Thakur).</li>"
            "<li><b>GI Tags:</b> Makhana (Mithila), Shahi Litchi (Muzaffarpur), Jardalu Mango &amp; Katarni Rice (Bhagalpur), Silao Khaja (Nalanda).</li>"
            "</ul></div></div>",
            sub="Bihar Literature, Cinema, Folk Art & GI Products",
            syl=True,
        )
        + ncard(
            "8.2 Static & Current Affairs Revision Strategy for TRE 4.0",
            "IMP",
            "<div class='tip-box'><b>Important Note on Current Affairs Currency:</b> The PYQs above reflect official TRE 1.0-3.0 (2023-24) questions. "
            "For <b>BPSC TRE 4.0</b>, pair these Constitutional/Static GK pillars with the <b>last 12 months of Union &amp; Bihar Budgets, Padma/Nobel/Sports winners, and ISRO/Government portals</b>!</div>",
            sub="How Static Polity Anchors Changing Current Affairs",
            syl=False,
        )
    )

    m9_html = (
        ncard(
            "9.1 Solved TRE 1.0-3.0 Polity & GA PYQs (22 Authentic Qs Set)",
            "IMP",
            mcq_block_notes([
                ("IMP", "TRE1", "Bihar Culture", "The book entitled Gyan Deepak was authored by great saint:", ["Salar Masood Ghazi", "Dariya Saheb", "Imam Shah Faqih", "More than one of the above", "None of the above"], 1, "Dariya Saheb of Rohtas (Bihar) authored Gyan Deepak."),
                ("IMP", "TRE1", "Higher Ed", "Which agency in India has launched UTSAH portal?", ["UGC", "AICTE", "MCI", "More than one of the above", "None of the above"], 0, "UGC launched UTSAH portal for higher education quality."),
                ("IMP", "TRE1", "Space", "A. P. J. Abdul Kalam Satellite Launch Vehicle Mission was launched on:", ["13th Feb, 2023", "20th Feb, 2023", "19th Feb, 2023", "More than one of the above", "None of the above"], 2, "Launched 19 February 2023 from Pattipulam near Chennai."),
                ("MIMP", "TRE1", "Energy", "In which city was India's first pure green hydrogen plant commissioned?", ["Hyderabad", "Mumbai", "Pune", "More than one of the above", "None of the above"], 4, "Commissioned by Oil India Ltd at Jorhat, Assam -> (E) None."),
                ("IMP", "TRE1", "UN", "Which year was declared by UNO as International Year of Millets?", ["2023", "2022", "2024", "More than one of the above", "None of the above"], 0, "UN declared 2023 as International Year of Millets."),
                ("IMP", "TRE1", "Nobel", "Who among the following won the 2022 Nobel Peace Prize?", ["Ales Bialiatski", "Nadia Murad", "Maria Ressa", "More than one of the above", "None of the above"], 0, "Ales Bialiatski won 2022 Nobel Peace Prize with two orgs."),
                ("MIMP", "TRE1", "Bihar Polity", "Chairman of Bihar State Commission for Backward Classes (2 Jan 2022):", ["Justice Sanjay Kumar", "Justice Balmiki P. Sinha", "Justice Iqbal A. Ansari", "More than one of the above", "None of the above"], 0, "Official Key marks retired Justice Sanjay Kumar."),
                ("IMP", "TRE1", "Cinema", "Which was the first movie in Bhojpuri?", ["Ganga Maiya Tohe Piyari Chadhaibo", "Kanyadan", "Nadiya Ke Paar", "More than one of the above", "None of the above"], 0, "Released 1963 with encouragement from Dr. Rajendra Prasad."),
                ("IMP", "TRE2", "ISRO", "Message sent by Chandrayaan-2 orbiter to Chandrayaan-3 lander in Aug 2023?", ["Welcome home", "Chalo chand ke paar", "Welcome, buddy", "More than one of the above", "None of the above"], 2, "Two-way contact message reported by ISRO: 'Welcome, buddy!'"),
                ("IMP", "TRE2", "G20", "African Union joined G-20 as permanent member. Chairman of African Union?", ["Azali Assoumani", "Justin Trudeau", "Ursula von der Leyen", "More than one of the above", "None of the above"], 0, "Reconciled TRE 2.0 Final Key: (A) Azali Assoumani."),
                ("MIMP", "TRE3", "Citizenship", "Processing citizenship applications under CAA will be undertaken by:", ["Postal Department", "Census Department", "Central Security IB", "More than one of the above", "None of the above"], 3, "Both Dept of Posts & Director of Census Operations handle CAA -> (D)."),
                ("IMP", "TRE3", "Economy", "In which country did India launch its UPI in Feb 2024?", ["Thailand", "Myanmar", "Mauritius", "More than one of the above", "None of the above"], 2, "India launched UPI in Mauritius (along with Sri Lanka)."),
                ("IMP", "TRE3", "Space", "Name of spacecraft launched/planned by ISRO to carry astronauts?", ["Akashyan", "Gaganyan", "Bhramyan", "More than one of the above", "None of the above"], 1, "Gaganyaan is ISRO's crewed orbital spacecraft."),
                ("IMP", "TRE3", "World", "Which country is NOT a member of G7?", ["Russia", "Canada", "USA", "More than one of the above", "None of the above"], 0, "Russia was suspended from G8 in 2014; not in G7."),
                ("IMP", "TRE3", "Energy", "The process involved in achieving Green hydrogen is:", ["Electrolysis", "Dehydrogenesis", "Dehydration", "More than one of the above", "None of the above"], 0, "Electrolysis splits water using renewable electricity."),
            ], start_q=1),
            sub="15 Verified TRE 1.0, 2.0 & 3.0 GA/Polity Questions (Complete 22 in General_Studies_PYQ.pdf)",
            syl=True,
        )
        + ncard(
            "9.2 Constitution, Polity & Static GK Mock Bank [PRACTICE]",
            "MIMP",
            mcq_block_notes([
                ("MIMP", "PRAC", "Constitution", "Which Article did Dr. B. R. Ambedkar call the 'Heart and Soul of the Constitution'?", ["Article 14", "Article 21", "Article 32", "More than one of the above", "None of the above"], 2, "Article 32 grants Constitutional Remedies via 5 Supreme Court writs."),
                ("MIMP", "PRAC", "Panchayat", "Which state first introduced 50% reservation for women in Panchayati Raj?", ["Rajasthan", "Bihar", "Kerala", "More than one of the above", "None of the above"], 1, "Bihar implemented 50% women quota in PRIs in 2006."),
                ("IMP", "PRAC", "Parliament", "A Money Bill certified by the Speaker can be delayed by Rajya Sabha for at most:", ["14 days", "30 days", "6 months", "More than one of the above", "None of the above"], 0, "Article 109/110 limits Rajya Sabha delay to 14 days."),
                ("IMP", "PRAC", "Economy", "NITI Aayog replaced the Planning Commission on:", ["1 Jan 2014", "1 Jan 2015", "1 July 2017", "More than one of the above", "None of the above"], 1, "NITI Aayog came into effect on 1 January 2015 (GST = 1 July 2017)."),
            ], start_q=16),
            sub="Original 5-Option Indian Polity & Economy Practice [PRACTICE]",
            syl=False,
        )
    )

    return {
        "folder": "5.Polity_Economy_and_General_Awareness",
        "out_name": "Polity_GA_Notes.pdf",
        "subject_tag": "POLITY, ECONOMY & GENERAL AWARENESS",
        "priority_label": "PART II #5 • 6-8/40 CORE Qs (~18%)",
        "title": "Indian Polity, Economy & General Awareness Notes",
        "subtitle": "Constitution, Writs, Parliament, Bihar Admin, NITI Aayog, RBI, ISRO Missions, Bihar Arts & TRE PYQs",
        "summary_title": "Consolidated BPSC TRE 4.0 Part-II Polity & GA Resource",
        "summary_body": (
            "Covers Indian Polity (Articles 1-395, Schedules, Amendments, Panchayats), Economics (NITI, RBI, GST, UPI), "
            "Space/Clean Energy GK, and Bihar Cultural Heritage aligned with 22 verified TRE 1.0-3.0 PYQs."
        ),
        "footer_subject": "Polity, Economy & GA (Part II)",
        "modules": [
            {"ch": 1, "title": "01. Constitutional Making, Schedules & CAA", "banner_sub": "Sources, 12 Schedules Mnemonic, Preamble & TRE 3.0 CAA Processing", "prio": "MIMP", "col": "left",
             "topics": [("1.1 Constituent Assembly, Sources & Schedules 1-12", ["UK/USA/Ireland", "12 Schedules"]),
                        ("1.2 Preamble, Citizenship (Art 5-11) & CAA 2024", ["42nd Words", "Posts+Census (D)"])], "html": m1_html},
            {"ch": 2, "title": "02. Fundamental Rights, Writs & Amendments", "banner_sub": "Art 12-35, Five Writs (Art 32), 11 Duties & 42nd/44th/73rd/101st", "prio": "MIMP", "col": "left",
             "topics": [("2.1 Fundamental Rights (Art 12-35) & 5 Writs", ["Art 21A & 32", "5 Writs"]),
                        ("2.2 DPSP (Art 36-51), Duties (Art 51A) & Key", ["11 Duties", "Key Amends"])], "html": m2_html},
            {"ch": 3, "title": "03. Union Executive, Parliament & Judiciary (SVG)", "banner_sub": "President/PM/Lok Sabha/Rajya Sabha, Money Bill (14d) & Emergencies", "prio": "MIMP", "col": "left",
             "topics": [("3.1 President, PM, Parliament (Art 79-122) & Money", ["Age 35/30/25", "Art 110 & 108"]),
                        ("3.2 Supreme Court, Emergency & Constitutional Bodies", ["65 vs 62 Ret.", "Art 352/356/360"])], "html": m3_html},
            {"ch": 4, "title": "04. State Govt, Bihar Polity & Panchayati Raj", "banner_sub": "Bicameral Bihar (243/75), Justice Sanjay Kumar & 50% Women PRI", "prio": "IMP", "col": "left",
             "topics": [("4.1 Governor, CM, State Legislature & Bihar Admin", ["Bihar Seats", "Backward Comm."]),
                        ("4.2 Panchayati Raj (73rd Amendment) & Urban", ["Nagaur 1959", "Bihar 50% Quota"])], "html": m4_html},
            {"ch": 5, "title": "05. Economy, RBI, GST, UPI & Clean Hydrogen", "banner_sub": "NITI Aayog, RBI Policy Tools, UTSAH Portal, UPI Mauritius & Electrolysis", "prio": "IMP", "col": "left",
             "topics": [("5.1 NITI Aayog, Five-Year Plans, RBI & Inflation", ["NITI 2015", "GST 101st"]),
                        ("5.2 UPI Global Expansion & Digital India Portals", ["Mauritius UPI", "Jorhat Green H2"])], "html": m5_html},
            {"ch": 6, "title": "06. ISRO Space Missions & Global Indices", "banner_sub": "Chandrayaan-3 ('Welcome, buddy'), Gaganyaan, Kalam SLV & UN Millets", "prio": "MIMP", "col": "right",
             "topics": [("6.1 ISRO Missions: Chandrayaan-3, Gaganyaan & Kalam", ["Welcome Buddy", "19 Feb 2023"]),
                        ("6.2 Science-Tech Initiatives & Global Indices", ["Year of Millets", "Numbeo 2024"])], "html": m6_html},
            {"ch": 7, "title": "07. International Summits, Nobel & Culture", "banner_sub": "G20 African Union, G7 Non-Russia, 2022 Nobel Peace & Cinema", "prio": "IMP", "col": "right",
             "topics": [("7.1 International Groupings: G20 (African Union)", ["Azali Assoumani", "Russia Not G7"]),
                        ("7.2 Awards, Cinema, Sports & Global Facts", ["Bialiatski", "Nolan/Grasser"])], "html": m7_html},
            {"ch": 8, "title": "08. Bihar Special Culture, Heritage & GI Tags", "banner_sub": "Dariya Saheb (Gyan Deepak), 1st Bhojpuri Film & Mithila/Bhagalpur GI", "prio": "MIMP", "col": "right",
             "topics": [("8.1 Bihar Heritage: Dariya Saheb, Bhojpuri Cinema", ["Gyan Deepak", "1963 1st Film"]),
                        ("8.2 Static & Current Affairs Revision Strategy", ["Current Update", "GI Tags"])], "html": m8_html},
            {"ch": 9, "title": "09. Verified TRE 1.0-3.0 Polity & GA PYQs", "banner_sub": "Solved Official TRE Questions (2023-24) & Constitution Mock Bank", "prio": "IMP", "col": "right",
             "topics": [("9.1 Solved TRE 1.0-3.0 Polity & GA PYQs (22 Authentic", ["TRE 1.0-3.0", "Reconciled A"]),
                        ("9.2 Constitution, Polity & Static GK Mock Bank", ["Art 32 / 14d", "Practice Set"])], "html": m9_html},
        ],
    }


def build_polity_cheat_spec() -> dict:
    return {
        "out_pdf": os.path.join(PART2_ROOT, "5.Polity_Economy_and_General_Awareness", "Polity_GA_Cheat.pdf"),
        "subject": "Polity, Economy & GA (Part II #5)",
        "priority_label": "IMP • 6-8/40 Qs • 5-8P REVISION",
        "title": "Polity, Economy & General Awareness — Complete Cheat Book",
        "subtitle": "Constitution Sources, 12 Schedules, Writs, Parliament, Bihar Admin, RBI, ISRO, Bihar Culture & TRE Keys",
        "sections": [
            ("1. Constitutional Framework & 12 Schedules [MIMP]", "1. Schedules", "MIMP",
             card("Assembly, Sources, Preamble &amp; CAA 2024 Dual Processing", "MIMP",
                  _tbl(
                      ["Borrowed Feature", "Country", "12 Schedules (TEARS OF OLD PM)", "Priority"],
                      [
                          ["Parliament, Single Citizenship, Writs", "<b>UK</b>", "1(States), 2(Emoluments), 3(Oaths), 4(RS Seats)", pcluster()],
                          ["Fundamental Rights, Judicial Review, Preamble", "<b>USA</b>", "5(Sched. Areas), 6(AMTM NE States), 7(U/S/C Lists)", pcluster()],
                          ["DPSP, Pres. Election Method", "<b>Ireland</b>", "8(22 Languages), 9(1st Amend), 10(Defection 52nd)", pcluster()],
                          ["Concurrent List / Amend / Duties", "<b>Aus/SA/USSR</b>", "11(Panchayats 73rd, 29) &amp; 12(Urban 74th, 18)", pcluster()],
                      ],
                      ["26%", "18%", "40%", "16%"],
                  )
                  + "<div class='ex-box'><b>Preamble &amp; CAA (TRE 3.0 Q47):</b> 42nd Amend (1976) added Socialist, Secular, Integrity. Under CAA 2024 Rules, BOTH <b>Postal Dept</b> &amp; <b>Census Dept</b> process applications &rarr; Official Key <b>(D)</b>!</div>")),
            ("2. Fundamental Rights, Writs & Amendments [MIMP]", "2. FR & Writs", "MIMP",
             card("Articles 12-51A, 5 Supreme Court Writs &amp; Key Amendments", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Fundamental Rights &amp; 5 Writs</h3><ul class='pts'>"
                  "<li><b>Art 14-18:</b> Equality (Art 17 Untouchability, Art 18 Titles); <b>Art 19-22:</b> 6 Freedoms, Life (21), <b>Free Ed 6-14 (21A, 86th)</b>.</li>"
                  "<li><b>Art 32 ('Heart &amp; Soul' per Ambedkar):</b> Habeas Corpus, Mandamus, Prohibition, Certiorari, Quo Warranto.</li></ul></div>"
                  "<div class='box box-teal'><h3>DPSP, Duties &amp; Top Amendments</h3><ul class='pts'>"
                  "<li><b>DPSP:</b> Art 40 (Panchayats), Art 44 (UCC), Art 48A (Env.); <b>Duties (51A):</b> 11 Duties (42nd + 86th).</li>"
                  "<li><b>Amendments:</b> 42nd (Mini), 44th (Prop=300A), 61st (Vote 21&rarr;18), 73rd/74th (PRI), 101st (GST), 106th (Women).</li></ul></div></div>")),
            ("3. Union Parliament, President & Judiciary [MIMP]", "3. Union & SC", "MIMP",
             card("Three Pillars, Age Limits, Money Bill &amp; Emergency Provisions", "MIMP",
                  "<div class='svg-box'>" + svg_polity_pillars() + "</div>"
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>President, PM &amp; Parliament</h3><ul class='pts'>"
                  "<li><b>Ages:</b> LS/MLA = <b>25</b> | RS/MLC = <b>30</b> | President/Governor = <b>35</b>.</li>"
                  "<li><b>President Powers:</b> Pardon (Art 72), Ordinance (Art 123), Joint Sitting (Art 108).</li>"
                  "<li><b>Money Bill (Art 110):</b> Lok Sabha only (Speaker certifies); RS can hold max <b>14 days</b>!</li></ul></div>"
                  "<div class='box box-amber'><h3>Judiciary, Bodies &amp; Emergencies</h3><ul class='pts'>"
                  "<li><b>Retirement Ages:</b> Supreme Court = <b>65 yrs</b> (Art 124) | High Court = <b>62 yrs</b>.</li>"
                  "<li><b>Watchdogs:</b> CAG (148), ECI (324), UPSC (315), Finance Comm (280), Attorney Gen (76).</li>"
                  "<li><b>Emergencies:</b> National (<b>352</b>), State/Pres. Rule (<b>356</b>), Financial (<b>360</b>).</li></ul></div></div>")),
            ("4. Bihar Admin, Culture & Panchayati Raj [MIMP]", "4. Bihar & PRI", "MIMP",
             card("Bihar Commissions, Saints, Bhojpuri Cinema &amp; 50% Women PRI", "MIMP",
                  _tbl(
                      ["Topic / Landmark", "Verified Answer / Fact", "TRE Link", "Priority"],
                      [
                          ["<b>Bihar Backward Comm.</b>", "Chairman: <b>Justice Sanjay Kumar</b> (Jan 2022)", "TRE 1.0 Q23", pcluster()],
                          ["<b><i>Gyan Deepak</i> Author</b>", "Saint-poet <b>Dariya Saheb</b> (Rohtas, Bihar)", "TRE 1.0 Q17", pcluster()],
                          ["<b>First Bhojpuri Film</b>", "<i><b>Ganga Maiya Tohe Piyari Chadhaibo</b></i> (1963)", "TRE 1.0 Q24", pcluster()],
                          ["<b>Bihar PRI &amp; Seats</b>", "1st state with <b>50% Women PRI Quota (2006)</b>; 243 MLA, 75 MLC, 40 LS, 16 RS", "Bihar Polity", pcluster()],
                      ],
                      ["23%", "41%", "20%", "16%"],
                  ))),
            ("5. Economy, RBI, GST & Digital Portals [MIMP]", "5. Econ & Tech", "MIMP",
             card("NITI Aayog, Monetary Tools, UPI Abroad &amp; Green Hydrogen", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Macro, RBI &amp; Tax</h3><ul class='pts'>"
                  "<li><b>NITI Aayog:</b> Replaced Planning Comm on <b>1 Jan 2015</b> (PM Ex-Officio Chair).</li>"
                  "<li><b>RBI (1935):</b> Controls Repo, Reverse Repo, CRR, SLR; Finance Min signs Re 1 note.</li>"
                  "<li><b>GST:</b> 101st Amend, launched <b>1 July 2017</b> (Indirect destination tax).</li></ul></div>"
                  "<div class='box box-teal'><h3>Portals, UPI &amp; Green H2 (TRE 1-3)</h3><ul class='pts'>"
                  "<li><b>UPI Abroad (TRE 3.0 Q48):</b> Launched in <b>Mauritius</b> (&amp; Sri Lanka, Feb 2024).</li>"
                  "<li><b>UTSAH Portal (TRE 1.0 Q18):</b> Launched by <b>UGC</b> for higher ed quality.</li>"
                  "<li><b>Green H2:</b> Made by <b>Electrolysis (TRE 3.0 Q51)</b>; 1st plant <b>Jorhat, Assam (TRE 1.0 &rarr; (E))</b>!</li></ul></div></div>")),
            ("6. ISRO Space Missions & Global Summits [MIMP]", "6. ISRO & World", "MIMP",
             card("Chandrayaan-3, Gaganyaan, G20 African Union &amp; G7", "MIMP",
                  "<ul class='pts'>"
                  "<li><b>Chandrayaan-2 to Chandrayaan-3 (TRE 2.0 Q51):</b> Orbiter greeted Vikram saying <b>'Welcome, buddy'</b> (Landing 23 Aug 2023 = Nat'l Space Day).</li>"
                  "<li><b>Gaganyaan (TRE 3.0 Q49):</b> ISRO crewed spacecraft; <b>Kalam Student SLV (TRE 1.0 Q19):</b> Launched <b>19 Feb 2023</b> (Pattipulam).</li>"
                  "<li><b>G20 Delhi &amp; African Union (TRE 2.0 Q54):</b> Chairman <b>Azali Assoumani</b> (Reconciled TRE 2.0 Key: <b>(A)</b>!).</li>"
                  "<li><b>G7 Non-Member (TRE 3.0 Q50):</b> <b>Russia</b> (suspended 2014). <b>UN Int'l Year of Millets (TRE 1.0 Q21):</b> <b>2023</b>.</li></ul>")),
            ("7. Awards, Cinema, GI Tags & Static GK [IMP]", "7. Awards & GI", "IMP",
             card("Nobel, Cinema, Bihar GI Products &amp; 2022-24 GK Keys", "IMP",
                  _tbl(
                      ["Category / Award", "Verified Answer / Fact", "Exam Context", "Priority"],
                      [
                          ["<b>2022 Nobel Peace / Opp.</b>", "<b>Ales Bialiatski</b> / Dir: <b>Christopher Nolan</b>", "TRE 1.0 Q22 &amp; TRE 2.0 Q48", pcluster()],
                          ["<b>Twitter Bird / CWG 2026</b>", "<b>Martin Grasser</b> / <b>Victoria, Australia</b> withdrew", "TRE 2.0 Q47 &amp; Q49", pcluster()],
                          ["<b>Bihar GI Products</b>", "Makhana, Shahi Litchi, Jardalu Mango, Silao Khaja, Bhagalpuri Silk", "Bihar Culture &amp; Economy", pcluster()],
                      ],
                      ["26%", "38%", "20%", "16%"],
                  ))),
            ("8. Historical Acts, Committees & Bodies Matrix [MIMP]", "8. Acts/Bodies", "MIMP",
             card("Evolution (1773-1946), Parliamentary Motions &amp; Constitutional vs Statutory Bodies", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Constitutional Evolution &amp; Motions</h3><ul class='pts'>"
                  "<li><b>Regulating 1773:</b> 1st Gov-Gen of Bengal (Warren Hastings); <b>Charter 1833:</b> Gov-Gen of India (W. Bentinck).</li>"
                  "<li><b>Constituent Assembly Committees:</b> Union Power/Const. = Nehru; Drafting = Ambedkar; Rules/Steering = Rajendra Prasad.</li>"
                  "<li><b>Parliament Tools:</b> Zero Hour (12 noon, Indian innovation); PAC (22 MPs: 15 LS + 7 RS, chaired by Opp. leader); Estimates = 30 LS only.</li></ul></div>"
                  "<div class='box box-teal'><h3>Constitutional vs Statutory Bodies</h3><ul class='pts'>"
                  "<li><b>Constitutional:</b> ECI (324), UPSC (315), CAG (148), FC (280), NCSC (338), NCST (338A), GST Council (279A).</li>"
                  "<li><b>Non-Constitutional / Statutory:</b> NITI Aayog (Executive), NHRC (1993), SEBI (1992), Lokpal (2013), CBI, RBI.</li>"
                  "<li><b>10th Schedule:</b> Anti-Defection decided by Presiding Officer (Speaker/Chairman).</li></ul></div></div>")),
            ("9. Banking, Deficits, Int'l Orgs HQ & TRE 22-Q Key [MIMP]", "9. Econ/World/TRE", "MIMP",
             card("Fiscal Metrics, UN/Global Headquarters &amp; Verified TRE 1.0-3.0 Polity/GA Master Table", "MIMP",
                  "<div class='fml-box'><b>Fiscal Metrics:</b> Fiscal Deficit = Total Exp - Non-debt Receipts | Primary Deficit = Fiscal Deficit - Interest Payments | <b>World HQs:</b> UN (New York), UNESCO (Paris), WHO/WTO/ILO (Geneva), IMF/WB (Washington DC), SAARC (Kathmandu), ASEAN (Jakarta).</div>"
                  + _tbl(
                      ["TRE Paper", "Question Focus &amp; Reconciled Official Keys (All 22 Qs)", "Priority"],
                      [
                          ["<b>TRE 1.0 (Q17-Q24)</b>", "Gyan Deepak (<b>Dariya Saheb</b>) | UTSAH (<b>UGC</b>) | Kalam SLV (<b>19 Feb 2023</b>) | Green H2 City (<b>E - Jorhat</b>) | Year of Millets (<b>2023</b>) | Nobel Peace 22 (<b>Bialiatski</b>) | Bihar BC Chair (<b>Justice Sanjay Kumar</b>) | 1st Bhojpuri Film (<b>Ganga Maiya...</b>)", pcluster()],
                          ["<b>TRE 2.0 (Q47-Q54)</b>", "Twitter Bird (<b>Martin Grasser</b>) | Oppenheimer (<b>Nolan</b>) | CWG Pullout (<b>Victoria</b>) | I.N.D.I.A (<b>Dev. Inclusive Alliance</b>) | CY-3 Msg (<b>Welcome, buddy</b>) | China 1989 Key (<b>Jiang Zemin</b>) | Ireland PM (<b>Leo Varadkar</b>) | AU Chair Key (<b>A - Azali Assoumani</b>)", pcluster()],
                          ["<b>TRE 3.0 (Q47-Q52)</b>", "CAA Processing (<b>D - Posts &amp; Census</b>) | UPI Launch (<b>Mauritius</b>) | Astronaut Craft (<b>Gaganyaan</b>) | Non-G7 (<b>Russia</b>) | Green H2 Process (<b>Electrolysis</b>) | Cost of Living Key (<b>Pakistan</b>)", pcluster()],
                      ],
                      ["20%", "64%", "16%"],
                  ))),
            ("10. Simple Analogies & 5-Point Polity Checklist [IMP]", "10. Checklist", "IMP",
             card("Fast Revision Hooks", "IMP",
                  "<ol class='pts'>"
                  "<li><b>Schedule Mnemonic:</b> 'TEARS OF OLD PM' resolves all 12 Schedules in seconds (8=Lang, 10=Defection, 11=PRI).</li>"
                  "<li><b>Mirror Pardon/Ordinance:</b> President (Art 72, 123) vs Governor (Art 161, 213) — add 89/90 respectively!</li>"
                  "<li><b>SC vs HC Retirement:</b> Supreme Court retires at <b>65 yrs</b>; High Court retires at <b>62 yrs</b> (3-yr gap).</li>"
                  "<li><b>First-in-India Bihar Anchors:</b> 1st Pres Dr. Rajendra Prasad, 1st State with 50% PRI Women Quota, 1st Bhojpuri film (1963).</li>"
                  "<li><b>Watch Dual Implementing Agencies:</b> CAA 2024 utilizes Posts + Census jointly &rarr; triggers Option <b>(D)</b>!</li>"
                  "</ol>")),
            ("11. Union Budget Terms, Poverty & Constitutional Writs [MIMP]", "11. Budget/Writs", "MIMP",
             card("Writs Meaning, Unemployment Types &amp; Poverty Committees", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Five Constitutional Writs (Art 32 / 226)</h3><ul class='pts'>"
                  "<li><b>Habeas Corpus ('You may have body'):</b> Protects illegal detention (even private individuals!).</li>"
                  "<li><b>Mandamus ('We command'):</b> Directs public officer to perform official legal duty.</li>"
                  "<li><b>Prohibition vs Certiorari:</b> Prohibition stops lower court mid-trial; Certiorari quashes final illegal order.</li>"
                  "<li><b>Quo Warranto ('By what authority'):</b> Challenges illegal usurpation of public office.</li></ul></div>"
                  "<div class='box box-teal'><h3>Economic Growth, Poverty &amp; Unemployment</h3><ul class='pts'>"
                  "<li><b>Disguised Unemployment:</b> Marginal productivity = Zero (classic in Indian agriculture).</li>"
                  "<li><b>Inequality &amp; Inflation:</b> <b>Gini Coefficient</b> (0=equal, 1=unequal) + Lorenz Curve; CPI vs WPI.</li>"
                  "<li><b>Development Banks:</b> NABARD (1982, Shivaraman), SIDBI (1990 MSMEs), SEBI (1988/92 Stock).</li></ul></div></div>")),
            ("12. Important Articles Matrix (Art 1 to 395) [MIMP]", "12. Articles", "MIMP",
             card("Must-Know Constitutional Articles Across Parts I to XX", "MIMP",
                  _tbl(
                      ["Article Group", "Key Articles &amp; Exact Provision", "Exam Note", "Priority"],
                      [
                          ["<b>Union, Citizens, Rights</b>", "1(India=Bharat), 5-11(Citizenship), 14(Equality), 17(Untouch.), 19(Speech), 21A(Ed), 32(Writs)", "Art 20 &amp; 21 never suspended in Emergency!", pcluster()],
                          ["<b>DPSP &amp; Union Exec</b>", "40(Panchayat), 44(UCC), 50(Sep Jud/Exec), 51A(Duties), 52(Pres), 61(Impeach), 72(Pardon)", "Art 74-75: PM &amp; Council advise President", pcluster()],
                          ["<b>Parliament &amp; Courts</b>", "79(Parl), 108(Joint Sit), 110(Money Bill), 112(Budget), 123(Ord), 124(SC), 148(CAG)", "Budget word in Constitution = Annual Financial Statement!", pcluster()],
                          ["<b>States, ECI &amp; Amend</b>", "153(Gov), 169(Council), 213(Gov Ord), 243(PRI), 280(FC), 324(ECI), 352/356/360, 368(Amend)", "Art 368 Amendment taken from South Africa", pcluster()],
                      ],
                      ["21%", "41%", "22%", "16%"],
                  ))),
            ("13. Five-Year Plans, PRI Committees & Bihar Static GK [MIMP]", "13. FYP/Bihar", "MIMP",
             card("Planning Milestones, Grassroots Committees &amp; State Symbols", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>FYP &amp; Panchayati Committees</h3><ul class='pts'>"
                  "<li><b>1st Plan (1951-56):</b> Harrod-Domar (Agriculture); <b>2nd (1956-61):</b> PC Mahalanobis (Heavy Industry); 12th = Last Plan.</li>"
                  "<li><b>PRI Committees:</b> Balwant Rai Mehta (1957, 3-tier), Ashok Mehta (1977, 2-tier), GVK Rao (1985), <b>L.M. Singhvi (1986, Const. status)</b>.</li>"
                  "<li><b>SC Collegium &amp; PIL:</b> Bhagwati pioneered PIL; EVM + VVPAT trials ensure poll audit.</li></ul></div>"
                  "<div class='box box-teal'><h3>Bihar State Symbols &amp; Landmarks</h3><ul class='pts'>"
                  "<li><b>State Tree / Flower / Bird / Animal:</b> Peepal / Kachnar / House Sparrow / Gaur (Ox); Fish = Mangur.</li>"
                  "<li><b>Bihar Divas:</b> <b>22 March</b> (1912 formation); Districts = <b>38</b> (newest: Arwal).</li>"
                  "<li><b>World Heritage in Bihar:</b> Mahabodhi Temple (Bodh Gaya) &amp; Nalanda Mahavihara Ruins.</li></ul></div></div>")),
            ("14. Official Languages, Emergency Rules & Flagship Schemes [MIMP]", "14. Lang/Schemes", "MIMP",
             card("8th Schedule Languages, Emergency Approvals &amp; Core National Missions", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Languages &amp; Emergency Timelines</h3><ul class='pts'>"
                  "<li><b>8th Schedule (22 Languages):</b> Started 14; added Sindhi (21st), Konkani-Manipuri-Nepali (71st), <b>Bodo-Dogri-Maithili-Santhali (92nd, 2003 — Maithili is from Bihar!)</b>.</li>"
                  "<li><b>National Emergency (Art 352):</b> Must be approved by Parliament within <b>1 month</b> (Special majority); Pres. Rule (356) &amp; Fin. (360) within <b>2 months</b>.</li>"
                  "<li><b>CEC Term (ECI, Art 324):</b> 6 yrs or 65 yrs; NOTA &amp; VVPAT ensure ballot transparency.</li></ul></div>"
                  "<div class='box box-teal'><h3>Taxation &amp; Flagship Missions</h3><ul class='pts'>"
                  "<li><b>Direct vs Indirect Taxes:</b> Direct (Income Tax, Corporate Tax) vs Indirect (<b>GST 5/12/18/28%</b>, Customs).</li>"
                  "<li><b>NEP 2020 Formula:</b> Replaces 10+2 with <b>5 + 3 + 3 + 4</b> curricular structure (Foundational to Secondary).</li>"
                  "<li><b>Key Schemes:</b> PM-KISAN (Rs 6000/yr), Jan Dhan (2014), Ayushman Bharat (Rs 5L cover), Swachh Bharat (2 Oct 2014).</li></ul></div></div>")),
            ("15. Complete Constitutional Amendments Ladder (1st-106th) [MIMP]", "15. Amendments", "MIMP",
             card("Landmark Constitutional Amendments &amp; Judicial Doctrine Milestones", "MIMP",
                  _tbl(
                      ["Amendment (Year)", "Key Constitutional Change", "Judicial / Political Impact", "Priority"],
                      [
                          ["<b>1st (1951) &amp; 7th (1956)</b>", "9th Schedule Land Reforms / State Reorg (14 States, 6 UTs)", "Protected tenancy acts; linguistic reorganization", pcluster()],
                          ["<b>42nd (1976) &amp; 44th (1978)</b>", "Mini-Constitution (+3 Preamble words, 51A) / Art 300A Prop.", "44th guarded Fundamental Rights &amp; armed rebellion rule", pcluster()],
                          ["<b>52nd (1985) &amp; 61st (1988)</b>", "10th Schedule Anti-Defection / Voting Age 21 &rarr; <b>18 yrs</b>", "Curbed Aya Ram-Gaya Ram; expanded youth democracy", pcluster()],
                          ["<b>69th (1991) &amp; 86th (2002)</b>", "Delhi NCT Legislature / Art 21A Right to Education (6-14)", "11th Fundamental Duty added under Art 51A(k)", pcluster()],
                          ["<b>101st (2016) &amp; 106th (2023)</b>", "GST Indirect Tax / Nari Shakti Vandan (33% Women Quota)", "GST Council (279A); Lok Sabha &amp; Assembly seats", pcluster()],
                      ],
                      ["21%", "38%", "25%", "16%"],
                  ))),
            ("16. World Orgs HQ, National Days & Static GK Bank [IMP]", "16. HQ & Days", "IMP",
             card("UN/Global Headquarters, Statutory Commissions &amp; Must-Know National Days", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>International HQ &amp; Heads Reference</h3><ul class='pts'>"
                  "<li><b>UN / UNICEF / UNDP:</b> New York (24 Oct 1945 UN Day); <b>UNESCO:</b> Paris; <b>ICJ:</b> The Hague.</li>"
                  "<li><b>WHO / WTO / ILO / WIPO:</b> Geneva (Switzerland); <b>IAEA:</b> Vienna; <b>FAO:</b> Rome.</li>"
                  "<li><b>IMF &amp; World Bank (Bretton Woods):</b> Washington DC; <b>ADB:</b> Manila; <b>BRICS NDB:</b> Shanghai.</li></ul></div>"
                  "<div class='box box-teal'><h3>Important National &amp; Exam Days</h3><ul class='pts'>"
                  "<li><b>25 Jan:</b> National Voters Day (ECI 1950) | <b>22 Mar:</b> Bihar Diwas &amp; Water Day.</li>"
                  "<li><b>24 Apr:</b> Panchayati Raj Day | <b>23 Aug:</b> National Space Day (CY-3) | <b>26 Nov:</b> Constitution Day.</li>"
                  "<li><b>5 Sept / 14 Sept / 2 Oct:</b> Teachers' Day / Hindi Diwas / Gandhi-Shastri Jayanti.</li></ul></div></div>")),
            ("17. Top 15 Verified TRE 1.0-3.0 Polity & GA Drill [IMP]", "17. PYQ Drill", "IMP",
             card("Complete 5-Option Polity, Economy &amp; GK Exam Drill", "IMP",
                  _cmcq([
                      ("IMP", "TRE1", "Saint", "Author of famous book Gyan Deepak:", ["Salar Masood", "Dariya Saheb", "Imam Shah", "More than one", "None"], 1, "Dariya Saheb of Rohtas, Bihar."),
                      ("IMP", "TRE1", "Portals", "UTSAH portal was launched by:", ["UGC", "AICTE", "MCI", "More than one", "None"], 0, "UGC quality portal."),
                      ("IMP", "TRE1", "Space", "APJ Abdul Kalam Student SLV Mission launched on:", ["13 Feb 2023", "20 Feb 2023", "19 Feb 2023", "More than one", "None"], 2, "19 Feb 2023 from Pattipulam."),
                      ("IMP", "TRE1", "UN", "Year declared by UNO as International Year of Millets:", ["2023", "2022", "2024", "More than one", "None"], 0, "UN Year of Millets = 2023."),
                      ("IMP", "TRE1", "Nobel", "Winner of the 2022 Nobel Peace Prize:", ["Ales Bialiatski", "Nadia Murad", "Maria Ressa", "More than one", "None"], 0, "Ales Bialiatski (+2 human rights orgs)."),
                      ("MIMP", "TRE1", "Energy", "India's 1st pure green H2 plant commissioned in:", ["Hyderabad", "Mumbai", "Pune", "More than one", "None"], 4, "Jorhat, Assam -> (E) None."),
                      ("MIMP", "TRE1", "Bihar", "Chair of Bihar Backward Classes Commission (Jan 2022):", ["Justice Sanjay Kumar", "Balmiki Sinha", "Iqbal Ansari", "More than one", "None"], 0, "Justice Sanjay Kumar."),
                      ("IMP", "TRE1", "Cinema", "First movie made in Bhojpuri language:", ["Ganga Maiya Tohe Piyari Chadhaibo", "Kanyadan", "Nadiya Ke Paar", "More than one", "None"], 0, "Released in 1963."),
                      ("IMP", "TRE2", "ISRO", "Chandrayaan-2 orbiter message to Chandrayaan-3:", ["Welcome home", "Chalo chand", "Welcome, buddy", "More than one", "None"], 2, "ISRO quote: 'Welcome, buddy'."),
                      ("IMP", "TRE2", "G20", "Chairman of African Union upon joining G20:", ["Azali Assoumani", "Justin Trudeau", "Ursula von der Leyen", "More than one", "None"], 0, "Reconciled Key (A)."),
                      ("MIMP", "TRE3", "CAA", "Citizenship applications under CAA processed by:", ["Postal Dept", "Census Dept", "IB", "More than one", "None"], 3, "Both Postal & Census -> (D)."),
                      ("IMP", "TRE3", "Economy", "Country where India launched UPI in Feb 2024:", ["Thailand", "Myanmar", "Mauritius", "More than one", "None"], 2, "Mauritius & Sri Lanka."),
                      ("IMP", "TRE3", "Space", "ISRO spacecraft for carrying astronauts in 2024:", ["Akashyan", "Gaganyan", "Bhramyan", "More than one", "None"], 1, "Gaganyaan crewed mission."),
                      ("IMP", "TRE3", "World", "Country NOT a member of G7:", ["Russia", "Canada", "USA", "More than one", "None"], 0, "Russia excluded since 2014."),
                      ("IMP", "TRE3", "Energy", "Process involved in achieving Green Hydrogen:", ["Electrolysis", "Dehydrogenesis", "Dehydration", "More than one", "None"], 0, "Water electrolysis."),
                  ]))),
        ],
    }


# ==============================================================================
# 6. MENTAL ABILITY & REASONING (PART II #6 • Logic & Quant Supplement)
# ==============================================================================

def build_reasoning_notes_spec() -> dict:
    m1_html = (
        ncard(
            "1.1 Difference, Square/Cube & Alternating Series Rules",
            "MIMP",
            "<div class='def-box'><b>3-Step Number Series Solver:</b> Always check in this exact order: "
            "(1) Slow growth &rarr; take 1st &amp; 2nd differences (Arithmetic / Prime diff); "
            "(2) Fast growth &rarr; Multiplication +/- k or Squares/Cubes (<span class='expr'>n^2 +/- 1</span>, <span class='expr'>n^3 +/- n</span>); "
            "(3) Zig-zag rise &amp; fall &rarr; split into <b>2 alternating sub-series</b> (odd positions &amp; even positions)!</div>"
            + _tbl(
                ["Pattern Type", "Example Sequence", "Step Rule", "Priority"],
                [
                    ["<b>Double Difference</b>", "2, 5, 11, 20, 32, ?", "+3, +6, +9, +12, +15 &rarr; <b>47</b>", pcluster()],
                    ["<b>Square / Cube +/- 1</b>", "0, 7, 26, 63, 124, ?", "<span class='expr'>n^3 - 1</span> (1^3-1..6^3-1) &rarr; <b>215</b>", pcluster()],
                    ["<b>Multiply + Offset</b>", "3, 7, 15, 31, 63, ?", "<span class='expr'>*2 + 1</span> at every step &rarr; <b>127</b>", pcluster()],
                    ["<b>Alternating Series</b>", "10, 22, 13, 19, 16, 16, ?", "Odd: +3 (10,13,16,<b>19</b>); Even: -3", pcluster()],
                ],
                ["22%", "28%", "34%", "16%"],
            ),
            sub="Number Series Recognition Tree & Missing-Term Strategies",
            syl=True,
        )
        + ncard(
            "1.2 Alphabetic Position EJOTY & Missing Matrix Patterns",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>EJOTY &amp; Reverse Sum = 27</h3>"
            "<ul class='pts'>"
            "<li><b>Forward Rank:</b> <b>E=5, J=10, O=15, T=20, Y=25</b> (CFILORUX = multiples of 3!).</li>"
            "<li><b>Opposite Pair Trick:</b> Opposite letters ALWAYS sum to <b>27</b>: A(1)+Z(26)=27, B+Y=27, G(7)+T(20)=27, K(11)+P(16)=27!</li>"
            "</ul></div>"
            "<div class='box box-teal'><h3>Missing Number Grid Strategies</h3>"
            "<ul class='pts'>"
            "<li>Scan row-wise OR column-wise toward the largest cell.</li>"
            "<li>Common grid rules: (A*B)+C, <span class='expr'>A^2 + B^2 = C</span>, or Row Sum = Constant.</li>"
            "</ul></div></div>",
            sub="Alphabet Indexing, Opposite Letters & Matrix Logic",
            syl=True,
        )
    )

    m2_html = (
        ncard(
            "2.1 Forward/Backward Shifts & Substitution Coding",
            "MIMP",
            "<div class='ex-box'><b>3 Coding Families:</b> "
            "(1) <b>Uniform / Progressive Shift:</b> CAT &rarr; DBU (+1) or +1, +2, +3; "
            "(2) <b>Cross / Half-Reversal:</b> Split 6-letter word into two halves of 3 and reverse each half; "
            "(3) <b>Sentence Elimination ('Chinese Coding'):</b> Compare two sentences with 1 common word to isolate its exact code token!</div>"
            "<ul class='pts'>"
            "<li><b>Word-Replacement Rule:</b> 'If Red means Blue, Blue means Green, Green means Yellow, what is sky colour?' &rarr; Sky is Blue; Blue means <b>Green</b> (stop after 1 hop!).</li>"
            "</ul>",
            sub="Letter Shifting, Mirror Positions & Chinese Sentence Coding",
            syl=True,
        )
        + ncard(
            "2.2 Semantic, Number & Letter Analogies / Odd-One-Out",
            "IMP",
            _tbl(
                ["Analogy / Odd-Out Type", "Pattern Example", "Quick Verification Check", "Priority"],
                [
                    ["<b>Tool : Action / Study : Field</b>", "Thermometer : Temp :: Barometer : Pressure", "Ornithology = Birds; Seismology = Earthquakes", pcluster()],
                    ["<b>Number Analogy</b>", "6 : 222 :: 7 : ?", "<span class='expr'>n^3 + n</span>: 6^3+6=222 &rarr; 7^3+7 = <b>350</b>", pcluster()],
                    ["<b>Odd-One-Out (Letters)</b>", "ACE, BDF, GIK, LMO", "Gap +2,+2 vs +1,+2 in LMO &rarr; <b>LMO</b>", pcluster()],
                ],
                ["24%", "30%", "30%", "16%"],
            ),
            sub="Verbal, Numeric & Alphabetical Classification Patterns",
            syl=True,
        )
    )

    m3_html = (
        ncard(
            "3.1 8-Direction Compass, Shadow & Pythagoras Distance",
            "MIMP",
            "<div class='svg-box'>" + svg_reasoning_compass_clock() + "</div>"
            + "<div class='grid2'>"
            "<div class='box box-blue'><h3>Turn, Angle &amp; Distance</h3>"
            "<ul class='pts'>"
            "<li><b>Left = 90 deg Anti-Clockwise | Right = 90 deg Clockwise.</b> Cancel opposite turns first (+90 CW - 90 ACW = 0!).</li>"
            "<li><b>Shortest Displacement:</b> Draw North-South net (|N - S|) &amp; East-West net (|E - W|), then apply <span class='expr'>sqrt(NS^2 + EW^2)</span>.</li>"
            "</ul></div>"
            "<div class='box box-amber'><h3>Morning vs Evening Shadow Rule</h3>"
            "<ul class='pts'>"
            "<li><b>Morning (Sun in East):</b> Shadows ALWAYS fall <b>West</b>.</li>"
            "<li><b>Evening (Sun in West):</b> Shadows ALWAYS fall <b>East</b>.</li>"
            "<li>If friend's shadow falls to YOUR Left in morning &rarr; your Left = West &rarr; you face <b>North</b>!</li>"
            "</ul></div></div>",
            sub="8-Point Compass, Turn Cancellation & Sunrise/Sunset Shadows",
            syl=True,
        )
        + ncard(
            "3.2 Family Tree Symbols, Coded Relations & Pointing Puzzles",
            "MIMP",
            "<div class='def-box'><b>Fail-Safe Tree Notation:</b> Box = Male (+), Circle = Female (-), '=' = Married couple, single horizontal '-' = Siblings, vertical arrow = Parent above Child. "
            "<b>Pointing Rule:</b> Always break 'My father's only daughter's son' backward starting from the word <b>'My' (the speaker)</b>!</div>"
            "<ul class='pts'>"
            "<li><b>Common Trap:</b> 'A is B's brother; B is C's sister' does NOT fix C's gender unless stated ('C is son/daughter'). Never assume gender from a person's name!</li>"
            "</ul>",
            sub="Generational Diagrams, Reverse Decomposition & Gender Traps",
            syl=True,
        )
    )

    m4_html = (
        ncard(
            "4.1 Linear Rank Formulas (T = L+R-1) & Swap Tricks",
            "IMP",
            _tbl(
                ["Ranking Case", "Exact Formula", "Solved Numerical", "Priority"],
                [
                    ["<b>Total in Row (1 person)</b>", "<span class='expr'>Total = Left + Right - 1</span>", "12th from L, 15th from R &rarr; 12+15-1 = <b>26</b>", pcluster()],
                    ["<b>Max &amp; Min Overlap</b>", "Max = L+R+Mid | Min = L+R-Mid-2 (if Mid &lt; min(L,R)-1)", "A=10 L, B=12 R, 3 between &rarr; Max=25, Min=17", pcluster()],
                    ["<b>Position Interchange</b>", "New Total = Old(A)_new + Old(B)_old - 1", "Add one person's NEW rank + other's OLD rank - 1", pcluster()],
                ],
                ["22%", "34%", "28%", "16%"],
            ),
            sub="Single-Row Counting, Overlapping Case & Rank Swaps",
            syl=True,
        )
        + ncard(
            "4.2 Linear & Circular Seating Arrangements",
            "IMP",
            "<ul class='pts'>"
            "<li><b>Facing North vs Facing Center (Circle):</b> Left is Anti-Clockwise / West; Right is Clockwise / East (for North) or Anti-Clockwise = Right inside a circle facing center!</li>"
            "<li><b>Who/And Rule:</b> 'A is 2nd left of B, <b>who</b> is opposite C' &rarr; 'who/which' refers to the immediate neighbour <b>B</b>; '<b>and</b>' refers to the first subject <b>A</b>!</li>"
            "</ul>",
            sub="Circular Clockwise/Anticlockwise & Relative-Clause Anchor Rules",
            syl=True,
        )
    )

    m5_html = (
        ncard(
            "5.1 Syllogism: Venn Diagrams & Either-Or Complementary Pair",
            "IMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>4 Standard Categorical Statements</h3>"
            "<ul class='pts'>"
            "<li><b>All A are B:</b> Circle A inside B (Some B are A is True; All B are A is NOT certain!).</li>"
            "<li><b>Some A are B:</b> Overlapping circles (Some B are A = True).</li>"
            "<li><b>No A is B:</b> Disjoint circles (All negative conclusions between A &amp; B hold).</li>"
            "</ul></div>"
            "<div class='box box-teal'><h3>Either I or II Holds ONLY When All 3 Met:</h3>"
            "<ol class='pts'>"
            "<li>Both conclusions are individually <b>False/Doubtful</b>.</li>"
            "<li>Both have the <b>exact same Subject &amp; Predicate</b>.</li>"
            "<li>One is Positive &amp; one Negative: <b>(Some + No)</b> OR <b>(All + Some Not)</b>.</li>"
            "</ol></div></div>",
            sub="100% Certainty Venn Method & Complementary Pairs",
            syl=True,
        )
        + ncard(
            "5.2 Venn Set Formula & Data Sufficiency Logic",
            "IMP",
            "<div class='fml-box'>2-Set Venn: <span class='expr'>n(A u B) = n(A) + n(B) - n(A n B)</span> | "
            "3-Set Venn: <span class='expr'>n(A u B u C) = n(A)+n(B)+n(C) - n(AnB)-n(BnC)-n(AnC) + n(AnBnC)</span>.</div>"
            "<div class='grid2'>"
            "<div class='box box-blue'><h3>Solved Venn &amp; Syllogism Exemplar</h3><ul class='pts'>"
            "<li><b>Venn Math:</b> In a class of 60, 35 play Cricket, 30 play Football, and 10 play both &rarr; Playing at least one = 35+30-10 = <b>55</b>; Playing neither = 60-55 = <b>5</b>!</li>"
            "<li><b>Possibility Check:</b> When 'Some A are B' &amp; 'No B is C', 'Some A are NOT C' is <b>100% True</b>, whereas 'All A being C' is Impossible!</li></ul></div>"
            "<div class='box box-amber'><h3>Data Sufficiency 4-Step Protocol</h3><ul class='pts'>"
            "<li>Test <b>Statement I ALONE</b> first (erase II from mind).</li>"
            "<li>Test <b>Statement II ALONE</b> second (erase I from mind).</li>"
            "<li>Only if BOTH fail individually, combine <b>(I + II)</b>; never assume external data!</li></ul></div></div>",
            sub="Inclusion-Exclusion Worked Example & Statement Testing Discipline",
            syl=True,
        )
    )

    m6_html = (
        ncard(
            "6.1 Clock Angle Formula, Mirror Time & Coinciding Hands",
            "MIMP",
            _tbl(
                ["Clock Concept", "Exact Formula", "Solved Example", "Priority"],
                [
                    ["<b>Angle Between Hands</b>", "<span class='expr'>theta = |30*H - 5.5*M|</span> (or 11M/2)", "At 4:20: |120 - 110| = <b>10 deg</b> (reflex = 360 - theta)", pcluster()],
                    ["<b>Mirror Image of Clock</b>", "Subtract from <b>11:60</b> (or 23:60)", "Mirror of 4:40 = 11:60 - 4:40 = <b>7:20</b>", pcluster()],
                    ["<b>0 deg / 180 deg / 90 deg in 12h</b>", "0 deg = <b>11 times</b> | 180 deg = <b>11 times</b> | 90 deg = <b>22 times</b>", "In 24 hours: 22, 22, and <b>44 right angles</b>!", pcluster()],
                ],
                ["22%", "32%", "30%", "16%"],
            ),
            sub="Hour-Minute Hand Speed (0.5 deg/min vs 6 deg/min) & Reflex Angles",
            syl=True,
        )
        + ncard(
            "6.2 Calendar Odd Days Logic & BODMAS Symbol Swap",
            "MIMP",
            "<div class='grid2'>"
            "<div class='box box-amber'><h3>Calendar Odd Days Shortcuts</h3>"
            "<ul class='pts'>"
            "<li><b>Odd Days:</b> Remainder of Total Days &divide; 7. Ordinary yr = <b>1 odd day</b>; Leap yr = <b>2 odd days</b>.</li>"
            "<li><b>Century Odd Days:</b> 100 yrs = 5, 200 = 3, 300 = 1, <b>400 = 0 odd days</b>!</li>"
            "<li><b>Leap Century Check:</b> Divisible by <b>400</b> (1900 = NOT leap, 2000 = Leap).</li>"
            "<li>Day Codes: 0=Sun, 1=Mon, 2=Tue, 3=Wed, 4=Thu, 5=Fri, 6=Sat.</li>"
            "</ul></div>"
            "<div class='box box-blue'><h3>BODMAS Mathematical Operations</h3>"
            "<ul class='pts'>"
            "<li>First substitute ALL new operators/numbers cleanly; NEVER skip brackets or solve left-to-right blindly.</li>"
            "<li>Tip for option testing: Check the division operator (<span class='expr'>&divide;</span>) first so operands divide cleanly into integers!</li>"
            "</ul></div></div>",
            sub="Exact Day-of-Week Calculation & Operator Substitution Tricks",
            syl=True,
        )
    )

    m7_html = (
        ncard(
            "7.1 Standard/Open Dice Opposite Faces & Painted Cube Cuts",
            "IMP",
            "<div class='grid2'>"
            "<div class='box box-navy'><h3>Dice Opposite Face Rules</h3>"
            "<ul class='pts'>"
            "<li><b>Standard Dice:</b> Opposite faces sum to <b>7</b> (1-6, 2-5, 3-4); adjacent never sum to 7.</li>"
            "<li><b>1-Common Face Rule:</b> Rotate both dice <b>Clockwise</b> from the common face; aligned numbers are opposite!</li>"
            "<li><b>Open Dice:</b> Alternate squares in a straight line are opposite (skip 1 square in between).</li>"
            "</ul></div>"
            "<div class='box box-teal'><h3>Painted Cube Cut into n^3 Cubes</h3>"
            "<ul class='pts'>"
            "<li><b>3 Faces Painted (Corners):</b> Always <b>8</b> (for n &ge; 2).</li>"
            "<li><b>2 Faces (Edges):</b> <span class='expr'>12 * (n - 2)</span>.</li>"
            "<li><b>1 Face (Centers):</b> <span class='expr'>6 * (n - 2)^2</span> | <b>0 Faces (Inner):</b> <span class='expr'>(n - 2)^3</span>.</li>"
            "</ul></div></div>",
            sub="Dice Rotation Rule, Unfolding & Cube Slicing Formulas",
            syl=True,
        )
        + ncard(
            "7.2 Counting Triangles/Squares & Mirror/Water Images",
            "IMP",
            "<ul class='pts'>"
            "<li><b>Triangles in Divided Vertex:</b> Number parts 1..k &rarr; Sum = <span class='expr'>k(k+1)/2</span>; multiply by horizontal floors.</li>"
            "<li><b>Triangles in N-Part Square Diagonals:</b> 2 * (number of small parts), e.g., 4 parts &rarr; 8 triangles; 8 parts &rarr; 16 triangles.</li>"
            "<li><b>Mirror vs Water Image:</b> Vertical Mirror swaps <b>Left &harr; Right</b> (top/bottom same); Horizontal Water flips <b>Top &harr; Bottom</b> (left/right same).</li>"
            "</ul>",
            sub="Visual Counting Shortcuts & Symmetry Transformations",
            syl=True,
        )
    )

    m8_html = (
        ncard(
            "8.1 Solved Mental Ability Worked Exemplars",
            "MIMP",
            "<div class='ex-box'><b>Worked Drill — Combine Concept + Speed:</b><br>"
            "&bull; <b>Calendar (15 Aug 1947):</b> 1600 (0) + 300 (1) + 46 yrs (11 leap + 35 ord = 57 &rarr; 1 odd) + Jan..15 Aug (3+0+3+2+3+2+3+1=17 &rarr; 3). Total = 0+1+1+3 = <b>5 = Friday</b>!<br>"
            "&bull; <b>Clock Angle at 3:40:</b> <span class='expr'>|30*3 - 5.5*40| = |90 - 220| = 130 deg</span>.<br>"
            "&bull; <b>Dice 1-Common Face:</b> Dice-1 (2, 4, 6) &amp; Dice-2 (2, 5, 1) &rarr; Clockwise from 2: (2-4-6) &amp; (2-1-5) &rarr; 4 opp 1, 6 opp 5, <b>2 opp 3</b>!</div>",
            sub="Step-by-Step Benchmark Derivations for Exam Speed",
            syl=True,
        )
        + ncard(
            "8.2 BPSC Pattern Reasoning Speed Drill [PRACTICE]",
            "MIMP",
            mcq_block_notes([
                ("MIMP", "PRAC", "Series", "Find the missing term in: 3, 8, 15, 24, 35, ?", ["46", "48", "50", "More than one of the above", "None of the above"], 1, "Pattern n^2 - 1 (2^2-1..7^2-1 = 48) or diffs +5, +7, +9, +11, +13."),
                ("MIMP", "PRAC", "Coding", "If TEACHER is coded as VGCEJGT, how is CHILDREN coded?", ["EJKNFGTP", "EJKNEGTP", "EJKNFGTO", "More than one of the above", "None of the above"], 0, "Each letter shifts +2 forward: C->E, H->J, I->K, L->N, D->F, R->G? Wait R+2=T, E+2=G, N+2=P -> EJKNFGTP!"),
                ("MIMP", "PRAC", "Direction", "A man walks 6 km North, turns right and walks 8 km East. Distance from start?", ["14 km", "10 km", "12 km", "More than one of the above", "None of the above"], 1, "Pythagorean triple (6, 8, 10): sqrt(6^2 + 8^2) = 10 km."),
                ("MIMP", "PRAC", "Clock", "What is the acute angle between clock hands at 5:10?", ["95 deg", "85 deg", "105 deg", "More than one of the above", "None of the above"], 0, "|30*5 - 5.5*10| = |150 - 55| = 95 deg."),
                ("IMP", "PRAC", "Ranking", "Ravi ranks 16th from left and 21st from right in a row. Total students?", ["35", "36", "37", "More than one of the above", "None of the above"], 1, "Total = 16 + 21 - 1 = 36."),
                ("IMP", "PRAC", "Cube", "A 4 cm cube painted red is cut into 1 cm cubes. How many have exactly 2 faces painted?", ["8", "12", "24", "More than one of the above", "None of the above"], 2, "n = 4; 2-face cubes = 12*(n-2) = 12*2 = 24."),
                ("MIMP", "PRAC", "Calendar", "If 1 Jan 2024 (leap year) was Monday, what day was 1 Jan 2025?", ["Tuesday", "Wednesday", "Thursday", "More than one of the above", "None of the above"], 1, "2024 has Feb 29 -> 2 odd days -> Monday + 2 = Wednesday."),
                ("IMP", "PRAC", "Blood Rel", "Pointing to a boy, Meena said, 'He is the son of my grandfather's only son.' Boy to Meena?", ["Brother", "Uncle", "Cousin", "More than one of the above", "None of the above"], 0, "Grandfather's only son = Meena's father; his son = Meena's Brother."),
                ("IMP", "PRAC", "Syllogism", "Statements: All pens are books. All books are papers. Conclusion: (I) All pens are papers (II) All papers are pens.", ["Only I follows", "Only II follows", "Both I and II", "More than one of the above", "None of the above"], 0, "Inner circle Pens inside Books inside Papers -> Only I follows."),
                ("IMP", "PRAC", "Odd-Out", "Find the odd number pair out: 27, 64, 125, 144:", ["27", "64", "144", "More than one of the above", "None of the above"], 2, "27=3^3, 64=4^3, 125=5^3 are perfect cubes; 144=12^2 is only a square."),
            ], start_q=1),
            sub="10 Original 5-Option Speed Practice Questions [PRACTICE]",
            syl=False,
        )
    )

    return {
        "folder": "6.Mental_Ability_and_Reasoning",
        "out_name": "Reasoning_Notes.pdf",
        "subject_tag": "MENTAL ABILITY & REASONING",
        "priority_label": "PART II #6 • CORE APTITUDE & LOGIC",
        "title": "Mental Ability & Logical Reasoning Notes",
        "subtitle": "Series, Coding-Decoding, Direction, Blood Relations, Ranking, Syllogism, Clocks, Calendars & Non-Verbal",
        "summary_title": "Consolidated BPSC TRE 4.0 Part-II Reasoning Resource",
        "summary_body": (
            "Covers complete Verbal, Analytical & Non-Verbal Reasoning concepts from beginner to exam speed. "
            "Includes Pure-Cambria Compass/Clock SVG, EJOTY & Opposite-27 tables, Venn Either-Or rules, cube slicing, and 5-option drills."
        ),
        "footer_subject": "Mental Ability & Reasoning (Part II)",
        "modules": [
            {"ch": 1, "title": "01. Number, Letter Series & Missing Grids", "banner_sub": "Difference/Alternating Series, EJOTY Ranks & Sum=27 Opposite Pairs", "prio": "MIMP", "col": "left",
             "topics": [("1.1 Difference, Square/Cube & Alternating Series", ["Double Diff", "n^3 +/- 1"]),
                        ("1.2 Alphabetic Position EJOTY & Missing Matrix", ["EJOTY=5..25", "Opp Sum=27"])], "html": m1_html},
            {"ch": 2, "title": "02. Coding-Decoding, Analogies & Odd-Out", "banner_sub": "Letter Shifts, Chinese Coding, Word Hops & Semantic Pairs", "prio": "MIMP", "col": "left",
             "topics": [("2.1 Forward/Backward Shifts & Substitution Coding", ["Half-Reverse", "1-Hop Replace"]),
                        ("2.2 Semantic, Number & Letter Analogies / Odd", ["n^3 + n", "Letter Gaps"])], "html": m2_html},
            {"ch": 3, "title": "03. Direction Sense & Blood Relations", "banner_sub": "Pythagoras Distance, Morning/Evening Shadows & Family Tree Symbols", "prio": "MIMP", "col": "left",
             "topics": [("3.1 8-Direction Compass, Shadow & Pythagoras", ["Turn Cancel", "AM=W / PM=E"]),
                        ("3.2 Family Tree Symbols, Coded Relations & Pointing", ["Reverse My", "Gender Trap"])], "html": m3_html},
            {"ch": 4, "title": "04. Ranking, Order & Seating Arrangement", "banner_sub": "T=L+R-1, Max/Min Overlap, Rank Swap & Circular Center Facing", "prio": "IMP", "col": "left",
             "topics": [("4.1 Linear Rank Formulas (T = L+R-1) & Swap", ["L + R - 1", "Max/Min Gap"]),
                        ("4.2 Linear & Circular Seating Arrangements", ["Who vs And", "CW/ACW Rules"])], "html": m4_html},
            {"ch": 5, "title": "05. Syllogism, Venn & Data Sufficiency", "banner_sub": "Categorical Venn Diagrams, 3 Either-Or Rules & 2/3-Set Formula", "prio": "IMP", "col": "right",
             "topics": [("5.1 Syllogism: Venn Diagrams & Either-Or Complementary", ["Some+No Pair", "All+Some Not"]),
                        ("5.2 Venn Set Formula & Data Sufficiency Logic", ["n(AuB)", "Test I then II"])], "html": m5_html},
            {"ch": 6, "title": "06. Clocks, Calendars & BODMAS Ops (SVG)", "banner_sub": "|30H-5.5M| Angle, 11:60 Mirror, 400-Yr Odd Days & Symbol Swap", "prio": "MIMP", "col": "right",
             "topics": [("6.1 Clock Angle Formula, Mirror Time & Coinciding", ["|30H-5.5M|", "11:60 Mirror"]),
                        ("6.2 Calendar Odd Days Logic & BODMAS Symbol Swap", ["0..6 Day Code", "Leap Century"])], "html": m6_html},
            {"ch": 7, "title": "07. Non-Verbal: Dice, Cubes & Figures", "banner_sub": "1-Common Face CW Rotation, Painted Cube Cuts & Triangle Sums", "prio": "IMP", "col": "right",
             "topics": [("7.1 Standard/Open Dice Opposite Faces & Painted", ["1-Common CW", "12(n-2) Edges"]),
                        ("7.2 Counting Triangles/Squares & Mirror/Water", ["k(k+1)/2", "2*Parts Rule"])], "html": m7_html},
            {"ch": 8, "title": "08. Worked Exemplars & 5-Option Speed Drill", "banner_sub": "15 Aug 1947 Proof, Clock/Dice Walkthrough & 10-MCQ Practice", "prio": "MIMP", "col": "right",
             "topics": [("8.1 Solved Mental Ability Worked Exemplars", ["15 Aug 1947", "3:40 Angle"]),
                        ("8.2 BPSC Pattern Reasoning Speed Drill", ["10 Practice Qs", "5-Option Format"])], "html": m8_html},
        ],
    }


def build_reasoning_cheat_spec() -> dict:
    return {
        "out_pdf": os.path.join(PART2_ROOT, "6.Mental_Ability_and_Reasoning", "Reasoning_Cheat.pdf"),
        "subject": "Mental Ability & Reasoning (Part II #6)",
        "priority_label": "CORE APTITUDE • 5-8P REVISION",
        "title": "Mental Ability & Logical Reasoning — Complete Cheat Book",
        "subtitle": "Series, EJOTY, Coding, Compass Shadows, Blood Trees, Ranking, Syllogism, Clocks, Calendars & Cubes",
        "sections": [
            ("1. Number & Letter Series + Matrices [MIMP]", "1. Series & Grids", "MIMP",
             card("Patterns, EJOTY Ranks &amp; Sum=27 Opposite Pairs", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Number Series Solver</h3><ul class='pts'>"
                  "<li><b>Step 1 (Diff):</b> Take 1st &amp; 2nd differences (2, 5, 11, 20, 32 &rarr; +3,+6,+9,+12 &rarr; +15 = <b>47</b>).</li>"
                  "<li><b>Step 2 (Pow/Mul):</b> Test <span class='expr'>n^2+/-1</span>, <span class='expr'>n^3+/-1</span> (0,7,26,63 &rarr; <span class='expr'>n^3-1</span> &rarr; 124).</li>"
                  "<li><b>Step 3 (Alternate):</b> Zig-zag rise/fall splits into odd &amp; even sub-series.</li></ul></div>"
                  "<div class='box box-teal'><h3>Alphabet EJOTY &amp; Matrix Logic</h3><ul class='pts'>"
                  "<li><b>EJOTY:</b> E=5, J=10, O=15, T=20, Y=25 (Multiples of 3: C-F-I-L-O-R-U-X).</li>"
                  "<li><b>Opposite Sum = 27:</b> A-Z(1+26), G-T(7+20), K-P(11+16), M-N(13+14)!</li>"
                  "<li><b>Missing Grids:</b> Follow row/col toward largest number (<span class='expr'>A^2+B^2=C</span> or <span class='expr'>A*B+C</span>).</li></ul></div></div>")),
            ("2. Coding-Decoding, Analogies & Odd-Out [MIMP]", "2. Coding", "MIMP",
             card("Cipher Tricks, Word Hops &amp; Classification Patterns", "MIMP",
                  _tbl(
                      ["Reasoning Family", "Exact Solving Method", "Solved Speed Example", "Priority"],
                      [
                          ["<b>Shift / Half-Reverse</b>", "Assign 1..26 ranks; detect +k or mirror halves", "TEACHER (+2) &rarr; VGCEJGT", pcluster()],
                          ["<b>Chinese Coding</b>", "Cross out shared words across two lines", "'sky is blue' &amp; 'blue sea' &rarr; 'blue' isolated", pcluster()],
                          ["<b>Word Replacement</b>", "Move exactly 1 hop to substitute colour/item", "Sky = Blue; if Blue=Green &rarr; Answer <b>Green</b>", pcluster()],
                          ["<b>Number Analogy/Odd</b>", "Cubes vs Squares, Primes, Digit Sums", "27, 64, 125, <b>144</b> (144 only square, not cube)", pcluster()],
                      ],
                      ["21%", "35%", "28%", "16%"],
                  ))),
            ("3. Direction Sense, Shadows & Blood Relations [MIMP]", "3. Dir & Blood", "MIMP",
             card("8-Point Compass, Sunrise/Sunset Shadows &amp; Family Tree Rules", "MIMP",
                  "<div class='svg-box'>" + svg_reasoning_compass_clock() + "</div>"
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>Distance &amp; Morning/Evening Shadow</h3><ul class='pts'>"
                  "<li><b>Net Turn:</b> Cancel +90 CW with -90 ACW; Displacement = <span class='expr'>sqrt(|N-S|^2+|E-W|^2)</span>.</li>"
                  "<li><b>Shadows:</b> Morning (East sun) &rarr; Shadow falls <b>West</b>; Evening &rarr; <b>East</b>.</li>"
                  "<li>Friend shadow on YOUR Left at sunrise &rarr; Left = West &rarr; Facing <b>North</b>!</li></ul></div>"
                  "<div class='box box-amber'><h3>Blood Tree Symbols &amp; Trap</h3><ul class='pts'>"
                  "<li><b>Notation:</b> Box (+Male), Circle (-Female), '=' Married, '-' Sibling, vertical Parent.</li>"
                  "<li><b>Pointing Rule:</b> Always decode backward from <b>'My' (Speaker)</b>.</li>"
                  "<li><b>Zero-Guess Rule:</b> NEVER infer gender from a name ('Ravi', 'Kiran').</li></ul></div></div>")),
            ("4. Ranking, Order & Seating Arrangements [IMP]", "4. Ranking", "IMP",
             card("Linear Rank Formulas, Overlap &amp; Circular Facing", "IMP",
                  _tbl(
                      ["Topic", "Exact Formula / Rule", "Quick Numerical / Note", "Priority"],
                      [
                          ["<b>Total in Row</b>", "<span class='expr'>T = Left + Right - 1</span>", "16th L &amp; 21st R &rarr; 16+21-1 = <b>36</b>", pcluster()],
                          ["<b>Max vs Min Overlap</b>", "Max=L+R+Mid | Min=L+R-Mid-2", "A=10 L, B=12 R, 3 mid &rarr; Max 25, Min 17", pcluster()],
                          ["<b>Position Swap</b>", "Total = NewRank(A) + OldRank(B) - 1", "Compare shift of A = shift of B", pcluster()],
                          ["<b>Who / Which vs And</b>", "'Who' binds to neighbour B; 'And' binds to subject A", "Crucial for circular center-facing seating", pcluster()],
                      ],
                      ["20%", "36%", "28%", "16%"],
                  ))),
            ("5. Syllogism, Venn & Data Sufficiency [IMP]", "5. Venn/Syllog", "IMP",
             card("Categorical Venn Diagrams, Either-Or &amp; Set Inclusion-Exclusion", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Venn &amp; Either-Or 3-Check</h3><ul class='pts'>"
                  "<li><b>All A are B:</b> Circle A inside B &rarr; 'Some B are A' True; 'All B are A' Doubtful.</li>"
                  "<li><b>Either I or II Holds ONLY If:</b> Both doubtful + Same Subject/Predicate + <b>(Some+No) OR (All+Some Not)</b>!</li></ul></div>"
                  "<div class='box box-teal'><h3>Set Math &amp; Sufficiency</h3><ul class='pts'>"
                  "<li><b>2-Set Venn:</b> <span class='expr'>n(AuB) = n(A)+n(B)-n(AnB)</span>.</li>"
                  "<li><b>Data Sufficiency:</b> Test I ALONE &rarr; Test II ALONE &rarr; Combine (I+II) only if needed.</li></ul></div></div>")),
            ("6. Clocks & Calendars Complete Matrix [MIMP]", "6. Clocks & Cal", "MIMP",
             card("Clock Angle |30H-5.5M|, Mirror Clocks &amp; 400-Yr Calendar Odd Days", "MIMP",
                  _tbl(
                      ["Formula", "Mathematical Expression", "Worked Exam Example", "Priority"],
                      [
                          ["<b>Clock Angle</b>", "<span class='expr'>theta = |30*H - 5.5*M|</span>", "At 5:10 &rarr; |150-55| = <b>95 deg</b> (Reflex = 265 deg)", pcluster()],
                          ["<b>Mirror Image</b>", "Subtract from <b>11:60</b> (or 23:60)", "Mirror of 4:40 = 11:60 - 4:40 = <b>7:20</b>", pcluster()],
                          ["<b>0 / 180 / 90 in 12h</b>", "0 deg=11 | 180 deg=11 | 90 deg=<b>22 times</b>", "In 24 hours: 22, 22, and 44 times", pcluster()],
                          ["<b>Calendar Odd Days</b>", "Ord=1, Leap=2 | 100y=5, 200y=3, 300y=1, <b>400y=0</b>", "15 Aug 1947 = <b>Friday</b>; 1900 NOT leap", pcluster()],
                      ],
                      ["20%", "34%", "30%", "16%"],
                  ))),
            ("7. Non-Verbal: Dice, Cubes & Counting [IMP]", "7. Dice & Cubes", "IMP",
             card("1-Common Face Rotation, Cube Cuts &amp; Triangle Sums", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>Dice &amp; Mirror/Water</h3><ul class='pts'>"
                  "<li><b>Standard Dice:</b> Opposite faces sum to <b>7</b>.</li>"
                  "<li><b>1-Common Face:</b> Spin <b>Clockwise</b> from common digit; paired faces are opposite!</li>"
                  "<li><b>Open Dice:</b> Alternate inline faces are opposite.</li>"
                  "<li><b>Images:</b> Mirror swaps Left-Right; Water flips Top-Bottom.</li></ul></div>"
                  "<div class='box box-amber'><h3>Painted Cube (n^3 Cuts) &amp; Figures</h3><ul class='pts'>"
                  "<li><b>3-Face (Corners):</b> Always <b>8</b> | <b>2-Face (Edges):</b> <span class='expr'>12(n-2)</span>.</li>"
                  "<li><b>1-Face (Centers):</b> <span class='expr'>6(n-2)^2</span> | <b>0-Face (Inner):</b> <span class='expr'>(n-2)^3</span>.</li>"
                  "<li><b>Triangles:</b> Divided = <span class='expr'>k(k+1)/2</span>; Square diagonals = <span class='expr'>2*parts</span>.</li></ul></div></div>")),
            ("8. Worked Series, Coded Blood & Matrix Exemplars [MIMP]", "8. Exemplars", "MIMP",
             card("Solved Step-by-Step Patterns: Prime Diffs, Equation Family Trees &amp; 3x3 Grids", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>8 Solved Series &amp; Coding Benchmarks</h3><ul class='pts'>"
                  "<li><b>Prime Diffs:</b> 5, 7, 10, 15, 22, ? (+2,+3,+5,+7,+11) &rarr; <b>33</b>!</li>"
                  "<li><b>Fibonacci Sum:</b> 2, 3, 5, 8, 13, 21 &rarr; Next = 13+21 = <b>34</b>.</li>"
                  "<li><b>Mixed Alpha-Num:</b> A1Z, C4X, F9U, J16Q &rarr; +2,+3,+4,+5 letters, squares 1,4,9,16,25, Opp = <b>O25L</b>!</li>"
                  "<li><b>Letter Rank Coding:</b> CAT=24 (3+1+20); DOG=26 (4+15+7); ANT = 1+14+20 = <b>35</b>!</li></ul></div>"
                  "<div class='box box-teal'><h3>Coded Relations &amp; 2-Common Dice</h3><ul class='pts'>"
                  "<li><b>Equation Parser:</b> If A+B=Father, A-B=Sister, A*B=Brother, solve <b>P+Q*R-S</b> from right-to-left: R is S's sister, Q is R's brother, P is Q's father &rarr; P is S's <b>Father</b>!</li>"
                  "<li><b>2-Common Faces in Dice:</b> If (1,2,4) &amp; (1,2,6) share 1 &amp; 2, remaining digits <b>4 and 6 MUST be opposite</b>!</li>"
                  "<li><b>Unchanged Mirror Capital Letters (11):</b> A, H, I, M, O, T, U, V, W, X, Y!</li></ul></div></div>")),
            ("9. Statement-Assumption, Action & Symmetry Rules [IMP]", "9. Critical Logic", "IMP",
             card("Statement-Assumption Filters, Paper Folding &amp; Unchanged Water Letters", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-blue'><h3>Critical Reasoning Elimination Rules</h3><ul class='pts'>"
                  "<li><b>Valid Assumption:</b> Implicit unstated bridge making statement logical; NEVER restatement or extreme words ('only', 'all', 'definitely').</li>"
                  "<li><b>Course of Action:</b> Must practically solve/reduce problem without creating harsh side-effects or exceeding authority.</li>"
                  "<li><b>Assertion-Reason:</b> First check if A &amp; R are individually true, THEN check if 'because R' logically proves A!</li></ul></div>"
                  "<div class='box box-amber'><h3>Paper Folding &amp; Water Letters</h3><ul class='pts'>"
                  "<li><b>Paper Cut Rule:</b> Unfold in exact reverse order of folds, reflecting symmetric punches across each crease axis!</li>"
                  "<li><b>Unchanged Water Capitals (9):</b> B, C, D, E, H, I, K, O, X (vertical axis symmetry flips top-bottom identically).</li>"
                  "<li><b>Square Count in NxN Grid:</b> <span class='expr'>1^2 + 2^2 + ... + n^2 = n(n+1)(2n+1)/6</span> (3x3 = 14 squares!).</li></ul></div></div>")),
            ("10. BODMAS & Simple Reasoning Checklist [IMP]", "10. Checklist", "IMP",
             card("Operator Swap Shortcut &amp; 5 Pre-Marking Checks", "IMP",
                  "<ol class='pts'>"
                  "<li><b>Scan Division (&divide;) First:</b> In BODMAS sign-swap MCQs, pick choices placing '&divide;' only between divisible integers!</li>"
                  "<li><b>Opposite Letters Sum = 27:</b> Memorize G=7&harr;T=20 &amp; K=11&harr;P=16 to crack coding in under 5 seconds.</li>"
                  "<li><b>Analogy — Shadow Direction:</b> Sun in East at sunrise throws shadows to West; check observer Left/Right from facing compass.</li>"
                  "<li><b>12-Hour Mirror Clock:</b> Subtract 12:xx times from 23:60 (so 12:25 becomes 11:35).</li>"
                  "<li><b>5-Option Vigilance:</b> Compute calendar leap years strictly (Feb 29 only in years div by 4, century div by 400).</li>"
                  "</ol>")),
            ("11. Circular Seating, Flowcharts & Data Sufficiency [IMP]", "11. Puzzles/DS", "IMP",
             card("Circular Center-vs-Outward Seating, Venn Syllogism &amp; Worked Exemplars", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Seating &amp; Puzzle Rules</h3><ul class='pts'>"
                  "<li><b>Facing Center:</b> Left = Clockwise, Right = Anti-Clockwise (facing Outward reverses this!).</li>"
                  "<li><b>Worked Linear Gap:</b> Row of 40 students: Rahul is 12th Left, Neha is 15th Right &rarr; Students strictly between them = 40 - (12+15) = <b>13 students</b>!</li>"
                  "<li><b>Worked Rank Interchange:</b> Ravi moves from 10th Left to 18th Left (+8 shift) &rarr; Priya at 12th Right shifts to <b>20th Right</b>; Total = 18+12-1 = <b>29</b>!</li></ul></div>"
                  "<div class='box box-teal'><h3>Calendar &amp; Clock Precision Tricks</h3><ul class='pts'>"
                  "<li><b>Same Calendar Repeat:</b> Leap year + <b>28 yrs</b>; (Leap+1) + <b>6 yrs</b>; (Leap+2 or +3) + <b>11 yrs</b> (unless 1900 boundary crossed).</li>"
                  "<li><b>Hands Coincide (0 deg) Past H O'Clock:</b> Exact minutes <span class='expr'>M = (60*H)/11</span> (between 4 &amp; 5: 240/11 = <b>21 9/11 min past 4</b>!).</li>"
                  "<li><b>Leap Years in 400 Years:</b> Total = <b>97 leap years</b> (century years 100, 200, 300 skip; 400 counts!).</li></ul></div></div>")),
            ("12. Verbal Analogy Reference & Clock Error Formulas [MIMP]", "12. Analogies/Err", "MIMP",
             card("20 High-Yield Study/Instrument Analogies, Same-Day Months &amp; Fast/Slow Clocks", "MIMP",
                  _tbl(
                      ["Domain", "High-Yield Pairs / Formula", "Quick Solution / Key Note", "Priority"],
                      [
                          ["<b>Study / Science (-logy)</b>", "Ornithology:Birds | Entomology:Insects | Seismology:Quakes | Nephrology:Kidney", "Mycology:Fungi | Phycology:Algae | Cardiology:Heart", pcluster()],
                          ["<b>Instrument : Measure</b>", "Barometer:Air Pressure | Anemometer:Wind Speed | Hygrometer:Humidity", "Ammeter:Current | Seismograph:Earthquake | Lux:Light", pcluster()],
                          ["<b>Country : Currency</b>", "Japan:Yen | UK:Pound | Thailand:Baht | Bangladesh:Taka | UAE:Dirham", "South Korea:Won | Russia:Ruble | Myanmar:Kyat", pcluster()],
                          ["<b>Clock Gain/Loss &amp; Months</b>", "True hands meet every <b>65 5/11 min</b> | Non-leap Same-1st: Jan=Oct, Apr=Jul, Feb=Mar=Nov", "Fast/Slow error = <span class='expr'>(65 5/11 - M) / M * TotalHrs</span>", pcluster()],
                      ],
                      ["21%", "39%", "24%", "16%"],
                  ))),
            ("13. Venn Syllogism Possibility & Grid Formula Bank [IMP]", "13. Grids/Possib", "IMP",
             card("Syllogism Possibility Rules, Only-a-Few &amp; Visual Rectangle/Line Counting", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Syllogism Possibility &amp; Only-a-Few</h3><ul class='pts'>"
                  "<li><b>Rule 1 (Definite = NO Possibility):</b> If 'All A are B' is definitely True or False, its 'possibility' is False!</li>"
                  "<li><b>Rule 2 (No Direct Relation):</b> Between unrelated A &amp; C, ALL 4 possibilities (All/Some/No/Some-Not) are True!</li>"
                  "<li><b>'Only a few A are B':</b> Means BOTH 'Some A are B' AND 'Some A are NOT B' hold simultaneously!</li></ul></div>"
                  "<div class='box box-teal'><h3>Figure &amp; Grid Formulas</h3><ul class='pts'>"
                  "<li><b>Rectangles in m x n Grid:</b> <span class='expr'>[m(m+1)/2] * [n(n+1)/2]</span> (Chessboard 8x8 = 36*36 = <b>1296</b> rectangles, <b>204</b> squares!).</li>"
                  "<li><b>Handshakes / Matches (n people):</b> <span class='expr'>n(n-1) / 2</span> (10 players = 45 matches).</li>"
                  "<li><b>Direction Turn Degree Sum:</b> Sum CW degrees - Sum ACW degrees first; apply net rotation once!</li></ul></div></div>")),
            ("14. Non-Verbal Pattern Bank & Solved Matrix Puzzles [MIMP]", "14. Matrix/NonV", "MIMP",
             card("Cube Net Unfolding Rules, Dot-Situation Check &amp; Worked 3x3 Grids", "MIMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Open Cube Nets, Embedded &amp; Dot Rules</h3><ul class='pts'>"
                  "<li><b>T-Net / Z-Net / Stair-Step Open Cube:</b> Any 3 inline squares make Ends Opposite; Z-step diagonally opposite corners never share an edge!</li>"
                  "<li><b>No-Common Face in Dice:</b> If two views share NO digit, check if sum = 7 (Standard) or verify rotational orientation.</li>"
                  "<li><b>Dot Situation Rule:</b> Identify exact region set (e.g., inside Circle+Triangle ONLY, outside Square) before eliminating options A-D.</li></ul></div>"
                  "<div class='box box-teal'><h3>Solved Missing Number Grids &amp; BODMAS Swap</h3><ul class='pts'>"
                  "<li><b>Worked Grid 1:</b> Row1: (4, 9, 13) | Row2: (16, 25, 41) &rarr; Rule: <span class='expr'>Col1 + Col2 = Col3</span> (4+9=13; 16+25=41)!</li>"
                  "<li><b>Worked Grid 2:</b> (3, 4 &rarr; 25), (5, 12 &rarr; 169) &rarr; Pythagorean sum <span class='expr'>A^2 + B^2 = C^2</span>!</li>"
                  "<li><b>Word-Building / Dictionary Order:</b> Alphabetize letter-by-letter; for 'cannot be formed' count repeated letter frequency!</li></ul></div></div>")),
            ("15. Shadow Facing Matrix & Clock Angle Lookup Table [MIMP]", "15. Lookup/Shadow", "MIMP",
             card("Instant Shadow Direction Table &amp; Pre-Computed High-Frequency Clock Angles", "MIMP",
                  _tbl(
                      ["Time &amp; Shadow Position", "Person's Shadow Direction", "Person Facing Direction", "Pre-Computed Clock Angles", "Priority"],
                      [
                          ["<b>Morning</b> (Shadow Falls Left)", "West (Sun in East)", "Facing <b>NORTH</b>", "<b>2:20</b> &rarr; 50 deg | <b>3:30</b> &rarr; 75 deg", pcluster()],
                          ["<b>Morning</b> (Shadow Falls Right)", "West (Sun in East)", "Facing <b>SOUTH</b>", "<b>4:20</b> &rarr; 10 deg | <b>5:10</b> &rarr; 95 deg", pcluster()],
                          ["<b>Evening</b> (Shadow Falls Left)", "East (Sun in West)", "Facing <b>SOUTH</b>", "<b>7:20</b> &rarr; 100 deg | <b>8:30</b> &rarr; 75 deg", pcluster()],
                          ["<b>Evening</b> (Shadow Falls Right)", "East (Sun in West)", "Facing <b>NORTH</b>", "<b>9:15</b> &rarr; 172.5 deg | <b>10:10</b> &rarr; 115 deg", pcluster()],
                      ],
                      ["24%", "18%", "18%", "24%", "16%"],
                  ))),
            ("16. Floor-Box Puzzles, Coding Patterns & Alphabet Traps [IMP]", "16. Floor/Code", "IMP",
             card("Step-by-Step Floor/Box Solver, Letter-Swap Coding &amp; Data Sufficiency Guide", "IMP",
                  "<div class='grid2'>"
                  "<div class='box box-navy'><h3>Floor &amp; Box Puzzle Execution Rules</h3><ul class='pts'>"
                  "<li><b>Numbering Floors:</b> Always number floors bottom-up (Ground = 1, Top = N) in two parallel columns for Cases A/B!</li>"
                  "<li><b>Lock Definite Positions First:</b> Place 'P lives on even-numbered floor above 4' (6 or 8) before gap clues ('2 floors between P &amp; Q').</li>"
                  "<li><b>Immediate Above/Below vs Above/Below:</b> 'Above' allows gaps; 'immediately above' forces N+1 strictly!</li></ul></div>"
                  "<div class='box box-teal'><h3>Alphabet Pair &amp; Dictionary Speed Tricks</h3><ul class='pts'>"
                  "<li><b>Vowel vs Consonant Rule:</b> Often vowels shift +1/-1 while consonants take opposite (Sum=27)!</li>"
                  "<li><b>Pair-Counting in Word:</b> Scan forward AND backward (e.g., COMPUTER pairs having same letter gap as alphabet).</li>"
                  "<li><b>Inequality Chain:</b> Open &gt; Beats &ge; Beats =; opposite signs (&gt; and &lt;) give NO definite conclusion!</li></ul></div></div>")),
            ("17. Top 15 Reasoning Exam Speed Drill [MIMP]", "17. Speed Drill", "MIMP",
             card("Full 5-Option Speed Verification Set [PRACTICE]", "MIMP",
                  _cmcq([
                      ("MIMP", "PRAC", "Series", "Missing term: 3, 8, 15, 24, 35, ?", ["46", "48", "50", "More than one", "None"], 1, "7^2 - 1 = 48."),
                      ("MIMP", "PRAC", "Mixed", "Next term: A1Z, C4X, F9U, J16Q, ?", ["O25L", "N25M", "O25K", "More than one", "None"], 0, "+2,+3,+4,+5 -> O; 5^2=25; Opp(O)=L -> O25L."),
                      ("MIMP", "PRAC", "Coding", "If TEACHER = VGCEJGT, CHILDREN = ?", ["EJKNFGTP", "EJKNEGTP", "EJKNFGTO", "More than one", "None"], 0, "Uniform +2 letter shift."),
                      ("MIMP", "PRAC", "CodeNum", "If CAT = 24 and DOG = 26, find ANT:", ["34", "35", "36", "More than one", "None"], 1, "1 + 14 + 20 = 35."),
                      ("MIMP", "PRAC", "Direction", "6 km North then 8 km East. Shortest distance?", ["14 km", "10 km", "12 km", "More than one", "None"], 1, "sqrt(36+64) = 10 km."),
                      ("MIMP", "PRAC", "Clock", "Angle between clock hands at 5:10:", ["95 deg", "85 deg", "105 deg", "More than one", "None"], 0, "|150 - 55| = 95 deg."),
                      ("IMP", "PRAC", "Mirror", "Mirror image time of 12:25 on analog clock:", ["11:35", "11:25", "12:35", "More than one", "None"], 0, "23:60 - 12:25 = 11:35."),
                      ("IMP", "PRAC", "Ranking", "16th from left and 21st from right. Total?", ["35", "36", "37", "More than one", "None"], 1, "16+21-1 = 36."),
                      ("IMP", "PRAC", "Swap", "Row of 40: Rahul 12th L, Neha 15th R. Strictly between them?", ["12", "13", "14", "More than one", "None"], 1, "40 - (12+15) = 13."),
                      ("IMP", "PRAC", "Cube", "4 cm cube cut in 1 cm cubes. 2-face painted:", ["8", "12", "24", "More than one", "None"], 2, "12*(4-2) = 24."),
                      ("IMP", "PRAC", "Grid", "Total squares inside a 3 x 3 square grid:", ["9", "14", "15", "More than one", "None"], 1, "1^2 + 2^2 + 3^2 = 14."),
                      ("IMP", "PRAC", "Handshakes", "Total handshakes among 10 persons (each once):", ["45", "90", "55", "More than one", "None"], 0, "10*9/2 = 45."),
                      ("MIMP", "PRAC", "Calendar", "1 Jan 2024 was Monday. Day on 1 Jan 2025?", ["Tuesday", "Wednesday", "Thursday", "More than one", "None"], 1, "Leap year +2 odd days -> Wed."),
                      ("IMP", "PRAC", "Venn", "35 Cricket, 30 Football, 10 both out of 60. Neither?", ["5", "10", "15", "More than one", "None"], 0, "60 - (35+30-10) = 5."),
                      ("IMP", "PRAC", "Odd-Out", "Odd number out: 27, 64, 125, 144:", ["27", "64", "144", "More than one", "None"], 2, "144 is square; others are cubes."),
                  ]))),
        ],
    }


def main():
    os.makedirs(PART2_ROOT, exist_ok=True)
    cheats_only = "--cheats-only" in sys.argv

    if not cheats_only:
        print("=== Building Tier 2 Part II Notes PDFs (Geography, Polity & GA, Reasoning) ===")
        r_geo_n = render_gs_notes_book(build_geography_notes_spec())
        print("[NOTES]", r_geo_n)
        r_pol_n = render_gs_notes_book(build_polity_notes_spec())
        print("[NOTES]", r_pol_n)
        r_rea_n = render_gs_notes_book(build_reasoning_notes_spec())
        print("[NOTES]", r_rea_n)

    print("\n=== Building Tier 2 Part II Cheat PDFs (Target: 5-8 Pages) ===")
    cheat_res = render_cheat_batch(
        [build_geography_cheat_spec(), build_polity_cheat_spec(), build_reasoning_cheat_spec()],
        max_workers=3,
    )
    for r in cheat_res:
        print("[CHEAT]", r)


if __name__ == "__main__":
    main()
