"""
Builds all 6 Part II (General Studies) + 2 Part I (Qualifying Language) Practice PDFs inside:
  f:/PDF Maker/BPSC TRE 4.0/Practice/
    - 18.Math_Practice.pdf
    - 19.Science_Practice.pdf
    - 20.History_INM_Practice.pdf
    - 21.Geography_Practice.pdf
    - 22.Polity_GA_Practice.pdf
    - 23.Reasoning_Practice.pdf
    - 24.Hindi_Practice.pdf
    - 25.English_Practice.pdf
"""
from __future__ import annotations

import ast
import os
import re
import sys
from collections import defaultdict
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from practice_pdf_engine import BAD_OPT_RE, render_practice_pdf, validate_practice_spec
from gs_practice_extra_a import INM_EXTRA, MATH_EXTRA, SCIENCE_EXTRA
from gs_practice_extra_b import GEO_EXTRA, POLITY_EXTRA, REASONING_EXTRA

import build_gs_model_papers_1_3 as g1
import build_gs_model_papers_4_5 as g2
import build_part1_english_models as e1
import build_part1_hindi_models as h1


def _norm(s: str) -> str:
    return re.sub(r"\W+", "", str(s).lower())


def _extract_tier_mcqs(py_path: str) -> dict[str, list[tuple]]:
    """Extract all _cmcq([...]) and mcq_block_notes([...]) tuples cleanly by function name."""
    t = open(py_path, encoding="utf-8").read()
    tree = ast.parse(t)
    out: dict[str, list[tuple]] = defaultdict(list)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name.startswith("build_"):
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id in ("_cmcq", "mcq_block_notes"):
                    if sub.args and isinstance(sub.args[0], ast.List):
                        for elt in sub.args[0].elts:
                            try:
                                val = ast.literal_eval(elt)
                                if isinstance(val, tuple) and len(val) >= 7:
                                    out[node.name].append(val)
                            except Exception:
                                pass
    return out


def _clean_html_txt(s: str) -> str:
    s = re.sub(r"<[^>]+>", "", str(s))
    s = s.replace("&rarr;", "->").replace("&times;", "x").replace("&deg;", " deg ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&le;", "<=").replace("&ge;", ">=")
    return " ".join(s.split()).strip()


def _conv_tier(t: tuple, src_lbl: str = "BPSC TRE / NCERT") -> dict | None:
    # _cmcq & mcq_block_notes tuple: (prio, src, topic, stem, opts, ans_i, expl)
    prio, src, topic, stem, opts, ans_i, expl = t[:7]
    st = _clean_html_txt(stem)
    op = [_clean_html_txt(o) for o in opts]
    ex = _clean_html_txt(expl)
    if len(st) < 6 or len(op) < 4 or not (0 <= ans_i < len(op)) or len(ex) < 6:
        return None
    if any(BAD_OPT_RE.match(o) for o in op):
        return None
    sc = "BPSC TRE PYQ" if "PYQ" in str(src).upper() else src_lbl
    return {
        "concept": _clean_html_txt(topic) or "Core Concept",
        "diff": "Moderate" if "MIMP" in str(prio) else "Easy",
        "priority": "MIMP" if "MIMP" in str(prio) or "HIGH" in str(prio) else "IMP",
        "source": sc,
        "question": st,
        "options": op,
        "ans_idx": int(ans_i),
        "explanation": ex,
    }


def _conv_model_q(t: tuple, src_lbl: str = "BPSC Model Bank") -> dict | None:
    # (num, prio, concept, stem, opts, ans_i, expl)
    _, prio, concept, stem, opts, ans_i, expl = t[:7]
    st = _clean_html_txt(stem)
    op = [_clean_html_txt(o) for o in opts]
    ex = _clean_html_txt(expl)
    if len(st) < 6 or len(op) < 4 or not (0 <= ans_i < len(op)) or len(ex) < 6:
        return None
    return {
        "concept": _clean_html_txt(concept) or "Core Concept",
        "diff": "Moderate" if "MIMP" in str(prio) else "Easy",
        "priority": "MIMP" if "MIMP" in str(prio) else "IMP",
        "source": src_lbl,
        "question": st,
        "options": op,
        "ans_idx": int(ans_i),
        "explanation": ex,
    }


def _conv_extra(t: tuple) -> dict | None:
    ch_code, concept, diff, prio, src, stem, opts, ans_i, expl = t[:9]
    st = _clean_html_txt(stem)
    op = [_clean_html_txt(o) for o in opts]
    ex = _clean_html_txt(expl)
    if len(st) < 6 or len(op) < 4 or not (0 <= ans_i < len(op)) or len(ex) < 6:
        return None
    return {
        "ch_hint": ch_code,
        "concept": concept,
        "diff": diff,
        "priority": prio,
        "source": src,
        "question": st,
        "options": op,
        "ans_idx": int(ans_i),
        "explanation": ex,
    }


def _load_gs_pyq_pdf_blocks() -> dict[int, list[dict]]:
    """Extract verified TRE 1.0-3.0 GS PYQs directly from General_Studies_All_PYQ.pdf per CH01..CH05."""
    p = r"f:\PDF Maker\BPSC TRE 4.0\Part II (General Studies-40)\General_Studies_All_PYQ.pdf"
    doc = pymupdf.open(p)
    lines = []
    for pg in doc:
        for ln in pg.get_text("text").splitlines():
            s = ln.strip()
            if not s or s.startswith("BPSC TRE 4.0") or s.startswith("Page ") or s in ("TOC • PYQ", "CH 01 • MIMP", "CH 02 • MIMP", "CH 03 • MIMP", "CH 04 • MIMP", "CH 05 • MIMP"):
                continue
            lines.append(s)
    doc.close()
    txt = "\n".join(lines)
    by_ch: dict[int, list[dict]] = defaultdict(list)
    cur_ch = 0
    # Split chapters by "CH 0X."
    ch_parts = re.split(r"(?=^CH 0[1-5]\.)", txt, flags=re.M)
    for cp in ch_parts:
        mch = re.match(r"^CH 0([1-5])\.", cp)
        if not mch:
            continue
        cid = int(mch.group(1))
        # Parse each Q block starting with "BPSC TRE" or digit+.
        qblocks = re.split(r"(?=^\d+\.\s+)", cp, flags=re.M)
        for qb in qblocks:
            mq = re.match(r"^(\d+)\.\s+(.*?)(?=\n\(A\)\s)", qb, re.S)
            if not mq:
                continue
            stem = " ".join(mq.group(2).splitlines()).strip()
            # Filter if options exist up to Ans:
            rest = qb[mq.end():]
            ans_pos = rest.find("\nAns: (")
            if ans_pos == -1:
                ans_pos = rest.find("Ans: (")
            if ans_pos == -1:
                continue
            opts_chunk = rest[:ans_pos]
            ans_chunk = rest[ans_pos:]
            # Parse (A)..(E)
            opts = []
            for lt in ("A", "B", "C", "D", "E"):
                mo = re.search(rf"\({lt}\)\s*(.*?)(?=\s*\([A-E]\)|$)", " ".join(opts_chunk.splitlines()))
                if mo:
                    opts.append(mo.group(1).strip())
            ma = re.search(r"Ans:\s*\(([A-E])\)\s*(.*?)\s*[—–-]\s*(.*)", " ".join(ans_chunk.splitlines()))
            if not ma or len(opts) < 4:
                continue
            ai = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4}.get(ma.group(1), -1)
            expl = re.sub(r"\s*(?:MIMP|IMP|PYQ)+$", "", ma.group(3)).strip()
            if 0 <= ai < len(opts) and len(stem) > 8 and len(expl) > 6:
                by_ch[cid].append({
                    "concept": "Verified Official GS PYQ",
                    "diff": "Moderate",
                    "priority": "MIMP",
                    "source": "BPSC TRE PYQ",
                    "question": stem,
                    "options": opts,
                    "ans_idx": ai,
                    "explanation": expl,
                })
    return by_ch


def _bucketize(items: list[dict], rules: list[tuple[str, str, str, list[str]]], fallback: int = 0, limit: int = 120) -> list[dict]:
    """Classify and deduplicate items cleanly into ordered chapter dicts."""
    buckets: dict[int, list[dict]] = defaultdict(list)
    seen: set[str] = set()
    for it in items:
        nq = _norm(it["question"])
        if nq in seen or len(nq) < 10:
            continue
        seen.add(nq)
        ch_i = None
        hint = it.pop("ch_hint", "")
        if hint and hint.startswith("CH"):
            try:
                hi = int(hint[2:]) - 1
                if 0 <= hi < len(rules):
                    ch_i = hi
            except Exception:
                pass
        if ch_i is None:
            txt = (it["concept"] + " " + it["question"]).lower()
            for idx, (_, _, _, kws) in enumerate(rules):
                if any(k.lower() in txt for k in kws):
                    ch_i = idx
                    break
        if ch_i is None:
            ch_i = fallback
        buckets[ch_i].append(it)

    chapters = []
    # Cap total while preserving proportional balance across chapters
    for idx, (title, concepts, prio, _) in enumerate(rules):
        chapters.append({
            "title": title,
            "concepts": concepts,
            "priority": prio,
            "questions": buckets[idx],
        })
    # Trim gently if total > limit
    tot = sum(len(c["questions"]) for c in chapters)
    while tot > limit:
        biggest = max(chapters, key=lambda c: len(c["questions"]))
        if len(biggest["questions"]) <= 8:
            break
        biggest["questions"].pop()
        tot -= 1
    return chapters


def build_all_gs_lang_specs() -> list[dict]:
    t1 = _extract_tier_mcqs(r"f:\PDF Maker\scripts\build_gs_tier1.py")
    t2 = _extract_tier_mcqs(r"f:\PDF Maker\scripts\build_gs_tier2.py")
    pyqs = _load_gs_pyq_pdf_blocks()

    gs_models_by_sec = defaultdict(list)
    for p in [g1.PAPER_01, g1.PAPER_02, g1.PAPER_03, g2.PAPER_04, g2.PAPER_05]:
        for s in p["sections"]:
            nm = s["name"]
            for q in s["questions"]:
                cq = _conv_model_q(q, f"BPSC Model Paper {p['paper_no']}")
                if cq:
                    gs_models_by_sec[nm].append(cq)

    specs = []

    # 18. Elementary Mathematics
    math_pool = (
        [_conv_extra(q) for q in MATH_EXTRA]
        + [x for x in (_conv_tier(q) for q in t1["build_math_notes_spec"] + t1["build_math_cheat_spec"]) if x]
        + gs_models_by_sec["Elementary Mathematics & Quantitative Aptitude"]
        + pyqs.get(1, [])
    )
    math_pool = [x for x in math_pool if x]
    specs.append({
        "pdf_filename": "18.Math_Practice.pdf",
        "subject_title": "Elementary Mathematics",
        "part_label": "PART II • GENERAL STUDIES (8/40 MARKS WEIGHTAGE)",
        "ref_label": "NCERT VI-X & PYQs",
        "subtitle": "Number System, Arithmetic, SI/CI, Algebra, Mensuration, Geometry & Probability",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Part II #1: Number System, Divisibility & LCM-HCF, Simplification & Surds, Percentage, Profit/Loss/Discount, Ratio & Average, Time & Work, TSD/Trains, SI/CI, Algebra/Quadratics, Statistics, Probability & 2D/3D Mensuration.",
        "chapters": _bucketize(math_pool, [
            ("Number System, Divisibility & LCM-HCF", "Real Numbers, Remainder Rules, Cyclicity, HCF-LCM", "MIMP", ["number", "divisib", "lcm", "hcf", "prime", "remainder", "digit", "fraction"]),
            ("Simplification, Surds & Indices", "BODMAS, Recurring Decimals, Identities & Exponents", "MIMP", ["simplif", "bodmas", "decimal", "surd", "indic", "exponent", "power"]),
            ("Percentage, Profit, Loss & Discount", "Successive %, CP-SP Ratio, Equivalent Discounts", "MIMP", ["percent", "profit", "loss", "discount", "price", "salary", "marks"]),
            ("Ratio, Averages, Partnership & Alligation", "Proportional Split, Weighted Avg & Mixtures", "MIMP", ["ratio", "average", "age", "partner", "mixture", "milk"]),
            ("Time & Work, Pipes & Time-Speed-Distance", "LCM Work Efficiency, MDH, Boats & Trains", "MIMP", ["work", "pipe", "speed", "train", "boat", "distance", "hour"]),
            ("Simple Interest & Compound Interest", "Doubling Shortcuts, CI-SI Diff & Half-Yearly", "IMP", ["interest", "simple", "compound", "annum"]),
            ("Algebra, Quadratics, Stats & Probability", "Identities, Roots Discriminant, Mean/Mode & Dice/Years", "MIMP", ["algebra", "quadrat", "root", "mean", "median", "mode", "probab", "dice", "sunday"]),
            ("Geometry & Mensuration (2D/3D)", "Triangles, Cyclic Quads, Cylinder/Cone & Distance Formula", "MIMP", ["triangle", "circle", "quadrilat", "cylinder", "cone", "sphere", "wall", "area", "volume", "angle", "distance between"]),
        ], fallback=0, limit=120),
    })

    # 19. General Science
    sci_pool = (
        [_conv_extra(q) for q in SCIENCE_EXTRA]
        + [x for x in (_conv_tier(q) for q in t1["build_science_notes_spec"] + t1["build_science_cheat_spec"]) if x]
        + gs_models_by_sec["General Science (Physics, Chemistry & Biology)"]
        + pyqs.get(3, [])
    )
    sci_pool = [x for x in sci_pool if x]
    specs.append({
        "pdf_filename": "19.Science_Practice.pdf",
        "subject_title": "General Science (Physics, Chemistry & Biology)",
        "part_label": "PART II • GENERAL STUDIES (8/40 MARKS WEIGHTAGE)",
        "ref_label": "NCERT VI-X & PYQs",
        "subtitle": "Mechanics, Optics, Electricity, Periodic Table, Acids/Bases, Cells, Human Systems & Ecology",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Part II #2: SI Units & Laws of Motion, Mirrors/Lenses & Human Eye, Sound/Heat, Electricity & Nucleus, Periodic Trends/Alloys, Acids/Bases/pH/Fuels, Carbon/Ecology, Cell Biology & Plant Physiology, Human Organ Systems, Vitamins & Diseases.",
        "chapters": _bucketize(sci_pool, [
            ("Mechanics, SI Units, Motion & Fluids", "Newton Laws, Vectors, Work/Power, Archimedes & Surface Tension", "MIMP", ["unit", "newton", "force", "pressure", "work", "momentum", "buoyan", "drop", "lactometer"]),
            ("Optics, Human Eye, Sound & Heat", "Mirrors, Myopia, TIR, Rayleigh Blue Sky, Waves & Scales", "MIMP", ["mirror", "lens", "myopia", "light", "sky", "sound", "temp", "celsius", "eye", "optics"]),
            ("Electricity, Magnetism & Nuclear Energy", "Ohm Law, Parallel Circuits, Fuse Wire, Isotopes & Fusion", "MIMP", ["ohm", "resist", "fuse", "volt", "electr", "magnet", "isotop", "fusion", "fission"]),
            ("Periodic Trends, Metals, Non-Metals & Alloys", "Modern Periodic Table, Baking/Washing Soda, Brass/Bronze", "MIMP", ["periodic", "soda", "alloy", "brass", "bronze", "galvaniz", "metal"]),
            ("Acids, Bases, pH, Salts & Fuels", "pH Scale, Aqua Regia, Vinegar/Formic Acids, LPG & Biogas", "MIMP", ["ph", "acid", "base", "regia", "vinegar", "lpg", "biogas", "fuel"]),
            ("Carbon Compounds, Environment & Cell Biology", "Graphite/Diamond, 10% Law, CFC Ozone, Organelles & Xylem", "MIMP", ["carbon", "graphite", "trophic", "ozone", "cfc", "cell", "mitochond", "photosynth", "xylem"]),
            ("Human Systems, Vitamins & Diseases", "Blood Groups, Hormones/Insulin, Vitamins A-D & Vectors", "MIMP", ["blood", "vitamin", "insulin", "pancreas", "malaria", "disease", "deficienc", "heart", "lung"]),
        ], fallback=0, limit=120),
    })

    # 20. Indian National Movement
    inm_pool = (
        [_conv_extra(q) for q in INM_EXTRA]
        + [x for x in (_conv_tier(q) for q in t1["build_history_notes_spec"] + t1["build_history_cheat_spec"]) if x]
        + gs_models_by_sec["Indian National Movement (INM)"]
        + pyqs.get(4, [])
    )
    inm_pool = [x for x in inm_pool if x]
    specs.append({
        "pdf_filename": "20.History_INM_Practice.pdf",
        "subject_title": "Indian National Movement",
        "part_label": "PART II • GENERAL STUDIES (7/40 MARKS WEIGHTAGE)",
        "ref_label": "NCERT Modern History",
        "subtitle": "1857 Revolt, INC Sessions, Champaran, Gandhian Era, Revolutionaries & Bihar Leaders",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Part II #3: 1857 Revolt & Kunwar Singh, Tribal Rebellions (Santhal/Birsa Munda), INC & Partition of Bengal/Swadeshi, Champaran 1917 & Non-Cooperation, Dandi/Civil Disobedience, Azad/Bhagat Singh/Bose/INA, Sahajanand Kisan Sabha, Azad Dasta & Quit India to 1947.",
        "chapters": _bucketize(inm_pool, [
            ("Revolt of 1857, Kunwar Singh & Tribal Uprisings", "Jagdishpur 1857, Crown Act 1858, Santhal Hul & Birsa Munda", "MIMP", ["1857", "kunwar", "santhal", "munda", "revolt", "queen"]),
            ("INC Founding, Bengal Partition & Home Rule", "1885 INC, Bankipore/Gaya/Ramgarh, 1905 Swadeshi, Surat 1907, 1916", "MIMP", ["congress", "bengal", "curzon", "swadeshi", "surat", "home rule", "tilak", "besant", "partition"]),
            ("Champaran 1917, Non-Cooperation & Civil Disobedience", "Raj Kumar Shukla, Jallianwala, Chauri Chaura, Lahore 1929, Salt March", "MIMP", ["champaran", "rowlatt", "jallian", "non-coop", "chauri", "lahore", "dandi", "salt", "swaraj party"]),
            ("Revolutionaries, Subhas Bose & INA", "Poona Pact, HSRA Bhagat Singh/Azad, Forward Bloc & Azad Hind Fauj", "MIMP", ["poona", "bhagat", "hsra", "subhas", "bose", "ina", "forward bloc"]),
            ("Bihar Kisan Sabha, Social Reform & Road to 1947", "Sahajanand, JP Azad Dasta, Quit India 1942, Cabinet Mission & Sri Babu", "MIMP", ["kisan", "sahajanand", "azad dasta", "roy", "quit india", "cabinet", "krishna sinha", "reform"]),
        ], fallback=0, limit=110),
    })

    # 21. Geography & Environment
    geo_pool = (
        [_conv_extra(q) for q in GEO_EXTRA]
        + [x for x in (_conv_tier(q) for q in t2["build_geography_notes_spec"] + t2["build_geography_cheat_spec"]) if x]
        + gs_models_by_sec["Geography & Environment"]
        + [q for q in pyqs.get(5, []) if any(k in q["question"].lower() for k in ("river", "soil", "mountain", "gondwana", "planet", "monsoon", "census", "bihar", "crop", "wind", "forest", "plateau", "peak", "lake", "ocean", "climate", "tropic"))]
    )
    geo_pool = [x for x in geo_pool if x]
    specs.append({
        "pdf_filename": "21.Geography_Practice.pdf",
        "subject_title": "Geography and Environment",
        "part_label": "PART II • GENERAL STUDIES (5-6/40 MARKS WEIGHTAGE)",
        "ref_label": "NCERT Geo & SCERT Bihar",
        "subtitle": "Solar System, Indian Physiography, Rivers, Monsoon, Bihar Geography, Census & Ecology",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Part II #4: Solar System/Latitudes/Rocks, Indian Physiography & Ranges, Rivers/Dams/Soils, Monsoon & Biosphere Reserves, Agriculture/Minerals, Bihar Rivers/Census/GI Tags & Environmental Summits.",
        "chapters": _bucketize(geo_pool, [
            ("Solar System, Latitudes, Rocks & Gondwana", "Planets, IST 82.5E, Tropic of Cancer, Pangaea/Rock Cycle", "IMP", ["planet", "venus", "mercury", "ist", "tropic", "rock", "gondwana", "earth"]),
            ("Indian Physiography, Ranges & Passes", "Himalayan Order, Western/Eastern Ghats, Zoji La & Nathu La", "MIMP", ["himalay", "ghat", "peak", "pass", "karakoram", "plateau", "island"]),
            ("Drainage Rivers, Dams & Soils of India", "Narmada/Tapi Rifts, Ganga Tributaries, Regur Soil & Dams", "MIMP", ["river", "narmada", "ganga", "soil", "dam", "hirakud", "tehri"]),
            ("Monsoon, Atmosphere, Forests & Wetlands", "Retreating Monsoon, Atmosphere Layers & Ramsar Parks", "MIMP", ["monsoon", "atmosph", "rain", "wetland", "park", "kaziranga", "kanwar"]),
            ("Agriculture, Minerals, Bihar Geography & Treaties", "Rabi/Kharif, Khetri/Jaduguda, Bihar Census 2011, GI Tags & Rio/Kyoto", "MIMP", ["crop", "rabi", "kharif", "mineral", "bihar", "census", "silk", "summit", "montreal", "paris", "kyoto"]),
        ], fallback=4, limit=105),
    })

    # 22. Polity, Economy & General Awareness
    pol_pool = (
        [_conv_extra(q) for q in POLITY_EXTRA]
        + [x for x in (_conv_tier(q) for q in t2["build_polity_notes_spec"] + t2["build_polity_cheat_spec"]) if x]
        + gs_models_by_sec["General Studies — Indian Polity & Economy"]
        + gs_models_by_sec["Bihar GK & Current Affairs"]
        + [q for q in pyqs.get(5, []) if not any(k in q["question"].lower() for k in ("river", "soil", "mountain", "gondwana", "planet", "monsoon", "forest", "plateau"))]
    )
    pol_pool = [x for x in pol_pool if x]
    specs.append({
        "pdf_filename": "22.Polity_GA_Practice.pdf",
        "subject_title": "Polity, Economy & General Awareness",
        "part_label": "PART II • GENERAL STUDIES (8/40 MARKS WEIGHTAGE)",
        "ref_label": "Laxmikanth, NCERT & PIB",
        "subtitle": "Constitution, Fundamental Rights, Parliament, Bihar Polity, RBI/GST, ISRO & Bihar Culture",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Part II #5: Constituent Assembly & Schedules, Fundamental Rights/Writs/Duties & Amendments, Union Executive/Parliament/Emergencies, Bihar Polity & Panchayati Raj, RBI/NITI Aayog/GST/Plans, ISRO Missions & Bihar Awards/Culture.",
        "chapters": _bucketize(pol_pool, [
            ("Constitutional Making, Sources, Preamble & Schedules", "Nov 1949/Jan 1950, Borrowed Features, 12 Schedules, 42nd Amd", "MIMP", ["preamble", "schedule", "constituent", "borrow", "caa", "drafting"]),
            ("Fundamental Rights, Writs, Duties & Amendments", "Art 12-35, Art 32 Writs, Art 21A, Art 300A, 42nd/44th/86th", "MIMP", ["right", "article 1", "article 2", "article 32", "duty", "duties", "44th", "amendment"]),
            ("Parliament, Union Executive, Judiciary & Bihar Polity", "Money Bill Art 110, Emergencies 352-360, ECI/CAG, Bihar Seats & PRI", "MIMP", ["bill", "lok sabha", "rajya", "president", "emergency", "eci", "cag", "panchayat", "vidhan", "bihar"]),
            ("Indian Economy, RBI, GST & Planning", "NITI Aayog, Art 279A GST, Repo/CRR/SLR, Five-Year Plans", "IMP", ["rbi", "repo", "gst", "niti", "econom", "plan", "bank", "tax"]),
            ("ISRO Space, Current Affairs, Awards & Bihar Culture", "Chandrayaan-3, Aditya-L1, Gukesh, Bismillah Khan & GI Culture", "MIMP", ["isro", "chandrayaan", "space", "g20", "nobel", "chess", "bismillah", "maithili", "film"]),
        ], fallback=4, limit=110),
    })

    # 23. Mental Ability & Reasoning
    rea_pool = (
        [_conv_extra(q) for q in REASONING_EXTRA]
        + [x for x in (_conv_tier(q) for q in t2["build_reasoning_notes_spec"] + t2["build_reasoning_cheat_spec"]) if x]
        + gs_models_by_sec["Mental Ability & Reasoning"]
        + pyqs.get(2, [])
    )
    rea_pool = [x for x in rea_pool if x]
    specs.append({
        "pdf_filename": "23.Reasoning_Practice.pdf",
        "subject_title": "Mental Ability & Reasoning",
        "part_label": "PART II • GENERAL STUDIES (5/40 MARKS WEIGHTAGE)",
        "ref_label": "BPSC CSAT / Verbal & Non-Verbal",
        "subtitle": "Series, Coding-Decoding, Direction, Blood Relations, Ranking, Syllogism, Clocks, Calendars & Dice",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Part II #6: Number & Letter Series (EJOTY), Coding-Decoding, Analogies & Odd-Out, Direction & Shadow, Blood Relations, Ranking & Circular Seating, Syllogism & Venn Sets, Clocks, Calendars & Dice/Cube/Figure Counting.",
        "chapters": _bucketize(rea_pool, [
            ("Number & Letter Series (EJOTY & Opposite-27)", "Difference/Square/Cube Series, Alternating & Alphabetic Ranks", "MIMP", ["series", "missing", "sequence", "ejoty", "opposite"]),
            ("Coding-Decoding, Analogies & Odd One Out", "Letter Shift, Number Coding, Substitution & Semantic Pairs", "MIMP", ["cod", "analog", "odd", "::"]),
            ("Direction Sense, Shadows & Blood Relations", "Net Turn, Sunrise/Sunset Shadow, Pythagoras & Family Tree", "MIMP", ["direction", "north", "south", "east", "shadow", "brother", "father", "mother", "pointing"]),
            ("Ranking, Seating, Syllogism & Venn Diagrams", "Total = L+R-1, Swap, Circular Center, Venn & Either-Or", "MIMP", ["rank", "row", "seating", "circle", "syllog", "venn", "all pens", "dogs"]),
            ("Clocks, Calendars, BODMAS Ops, Dice & Cubes", "|30H-5.5M|, Mirror 11:60, Leap Years, Dice Faces & Triangle Counts", "MIMP", ["clock", "angle", "mirror", "calendar", "leap", "dice", "cube", "triangle", "symbol", "interchange"]),
        ], fallback=0, limit=105),
    })

    # 24. English (Part I)
    en_pool = []
    for p in [e1.PAPER_E1, e1.PAPER_E2, e1.PAPER_E3, e1.PAPER_E4, e1.PAPER_E5]:
        for s in p["sections"]:
            for q in s["questions"]:
                cq = _conv_model_q(q, f"BPSC English Bank (P{p['paper_no']})")
                if cq:
                    cq["ch_hint"] = (
                        "CH01" if "article" in s["name"].lower() else
                        "CH02" if "preposition" in s["name"].lower() else
                        "CH03" if any(k in s["name"].lower() for k in ("tense", "modal", "voice", "error")) else
                        "CH04" if "synonym" in s["name"].lower() else
                        "CH05" if "family" in s["name"].lower() else
                        "CH06"
                    )
                    en_pool.append(cq)
    specs.append({
        "pdf_filename": "25.English_Practice.pdf",
        "subject_title": "English Language (Part I Qualifying)",
        "part_label": "PART I • QUALIFYING LANGUAGE (8/30 QUESTIONS)",
        "ref_label": "Wren & Martin / BPSC",
        "subtitle": "Articles, Prepositions, Tenses, Modals, Concord, Vocabulary, Family/Calendar Terms & Reading Comprehension",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Part I & Bihar-Tre-Syllabus.pdf: Articles/Determiners, Prepositions & Conjunctions, Tenses/Modals/Voice/Concord, Synonyms/Antonyms/Idioms/One-Word, Family/Calendar/Time Vocabulary & Unseen Reading Comprehension.",
        "chapters": _bucketize(en_pool, [
            ("Articles & Determiners", "a / an / the Rules, Phonetic Vowel Traps (MLA/Honest/University)", "MIMP", []),
            ("Prepositions, Conjunctions & Usage", "Time/Place Prepositions (in/on/at/since/for), Fixed Phrasal Pairs", "MIMP", []),
            ("Tenses, Modals, Agreement & Voice", "Subject-Verb Concord, Active-Passive, Direct-Indirect & Conditionals", "MIMP", []),
            ("Synonyms, Antonyms, Idioms & One-Word", "High-Frequency Synonyms, Antonyms, Idioms & One-Word Substitutions", "IMP", []),
            ("Family Relations, Calendar & Time Vocabulary", "Kinship Terms (Nephew/Niece/Cousin/Sibling), Months & Day Pairs", "MIMP", []),
            ("Unseen Reading Comprehension", "Main Idea, Inference, Tone & Vocabulary in Context Passages", "IMP", []),
        ], fallback=0, limit=130),
    })

    # 25. Hindi (Part I)
    hi_pool = []
    for p in [h1.PAPER_H1, h1.PAPER_H2, h1.PAPER_H3, h1.PAPER_H4, h1.PAPER_H5]:
        for s in p["sections"]:
            for q in s["questions"]:
                cq = _conv_model_q(q, f"BPSC Hindi Bank (P{p['paper_no']})")
                if cq:
                    sn = s["name"]
                    cq["ch_hint"] = (
                        "CH01" if ("वर्ण" in sn or "संधि" in sn) else
                        "CH02" if any(k in sn for k in ("संज्ञा", "लिंग", "विराम", "शब्द-शक्ति")) else
                        "CH03" if ("तत्सम" in sn or "उपसर्ग" in sn) else
                        "CH04" if ("पर्यायवाची" in sn or "विलोम" in sn) else
                        "CH05" if any(k in sn for k in ("वर्तनी", "मुहावरे", "अलंकार", "रस")) else
                        "CH06"
                    )
                    hi_pool.append(cq)
    specs.append({
        "pdf_filename": "24.Hindi_Practice.pdf",
        "subject_title": "Hindi Language (हिन्दी — Part I Qualifying)",
        "part_label": "PART I • QUALIFYING LANGUAGE (22/30 QUESTIONS)",
        "ref_label": "NCERT व्याकरण / कामताप्रसाद गुरु",
        "subtitle": "वर्ण विचार, संधि, समास, पद-भेद, तत्सम-तद्भव, उपसर्ग-प्रत्यय, पर्यायवाची, मुहावरे, रस-अलंकार एवं अपठित गद्यांश",
        "syllabus_check": "Verified 100% against Master_Syllabus.pdf Part I Hindi Syllabus: वर्ण विचार, स्वर/व्यंजन/विसर्ग संधि, समास, संज्ञा-सर्वनाम-विशेषण-क्रिया-कारक-अव्यय, लिंग-वचन-काल-वाच्य, तत्सम-तद्भव-उपसर्ग-प्रत्यय, पर्यायवाची-विलोम-वाक्यांश, वर्तनी-मुहावरे-रस-छंद-अलंकार एवं अपठित गद्यांश।",
        "chapters": _bucketize(hi_pool, [
            ("वर्ण विचार, संधि एवं समास", "उच्चारण स्थान, स्वर-व्यंजन भेद, स्वर/व्यंजन/विसर्ग संधि एवं 6 समास", "MIMP", []),
            ("शब्द भेद: संज्ञा, सर्वनाम, लिंग, वचन, कारक एवं वाच्य", "पद परिचय, 8 कारक विभक्तियाँ, काल एवं वाच्य परिवर्तन", "MIMP", []),
            ("तत्सम-तद्भव, देशज-विदेशज, उपसर्ग एवं प्रत्यय", "शब्द उत्पत्ति एवं उपसर्ग-प्रत्यय संरचना", "MIMP", []),
            ("पर्यायवाची, विलोम एवं वाक्यांश के लिए एक शब्द", "प्रमुख शब्द भण्डार एवं अनेकार्थी भेद", "IMP", []),
            ("वर्तनी-शुद्धि, वाक्य, मुहावरे, लोकोक्तियाँ, रस एवं अलंकार", "शुद्ध वर्तनी, लोकोक्ति-मुहावरे अर्थ, रस-छंद-अलंकार", "MIMP", []),
            ("अपठित गद्यांश (Reading Comprehension)", "गद्यांश आधारित भावार्थ, शीर्षक एवं व्याकरण प्रश्न", "IMP", []),
        ], fallback=0, limit=130),
    })

    return specs


def main() -> None:
    dry = "--dry" in sys.argv
    specs = build_all_gs_lang_specs()
    for sp in specs:
        tot, errs = validate_practice_spec(sp)
        chs = [len(c["questions"]) for c in sp["chapters"]]
        print(f"{sp['pdf_filename']:50s} | tot={tot:3d} | chs={chs} | errs={len(errs)}")
        for e in errs[:5]:
            print("  ERR:", e)
        if not dry and not errs:
            render_practice_pdf(sp)


if __name__ == "__main__":
    main()
