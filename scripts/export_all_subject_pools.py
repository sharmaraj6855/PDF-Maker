"""
Export clean, deduplicated base MCQ pools for ALL 17 Part III CS subjects into:
  f:/PDF Maker/temp/pools_17/pool_01.json .. pool_17.json
Merges:
  1. Genuine BPSC TRE 1.0/2.0/3.0 PYQs (only valid A/B/C concrete-answer items or clean D rewrites)
  2. Genuine STET 2023-2026 PYQs
  3. NCERT Class 11 & 12 CS MCQs
  4. SCERT Class 11 & 12 CS MCQs
  5. Diverse-capped subject question banks (max 2 per numeric template)
"""
import ast
import json
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, r"f:\PDF Maker\scripts")
import ai_question_bank, cn_question_bank, coa_question_bank, dbms_question_bank
import dl_question_bank, ecom_question_bank, ethics_question_bank, iot_question_bank
import mm_question_bank, os_question_bank, pandas_question_bank, prog_question_bank
import se_question_bank, sql_question_bank, toc_question_bank, web_question_bank
from cs_practice_extra import DSA_EXTRA_80, PANDAS_EXTRA_35, PROG_EXTRA_20, SQL_EXTRA_30
from bpsc_d4_clean import BPSC_CH_OVERRIDES, bpsc_concrete_d4
import ncert11_mcq_bank_a as n11a, ncert11_mcq_bank_b as n11b
import ncert12_mcq_bank_a as n12a, ncert12_mcq_bank_b as n12b
import scert11_mcq_bank_a as s11a, scert11_mcq_bank_b as s11b
import scert12_mcq_bank_a as s12a, scert12_mcq_bank_b as s12b

OUT_DIR = r"f:\PDF Maker\temp\pools_17"
os.makedirs(OUT_DIR, exist_ok=True)

with open(r"f:\PDF Maker\temp\extracted_pyqs_17.json", encoding="utf-8") as f:
    pyq_data = json.load(f)


def norm(s: str) -> str:
    return re.sub(r"\W+", "", str(s).lower())


def tmpl_sig(s: str) -> str:
    x = re.sub(r"\[[^\]]+\]", "[L]", str(s))
    x = re.sub(r"\b\d+(?:\.\d+)?\b", "N", x)
    x = re.sub(r"\b0x[0-9a-fA-F]+\b", "HEX", x)
    return re.sub(r"\s+", " ", x.strip().lower())[:105]


def clean_item(
    sec_hint: str,
    topic: str,
    diff: str,
    prio: str,
    src: str,
    pyq: bool,
    q: str,
    opts: list[str],
    ans: int,
    exp: str,
    code: str = "",
    pyq_exams: str = "",
    pyq_rep_cnt: int = 0,
    pyq_origin: str = "",
) -> dict | None:
    qc = " ".join(str(q).split()).strip()
    oc = [" ".join(str(o).split()).strip() for o in opts]
    ec = " ".join(str(exp).split()).strip()
    if len(qc) < 10 or len(oc) != 4 or len(ec) < 12 or ans not in (0, 1, 2, 3):
        return None
    if any(not o or "more than one" in o.lower() or "none of the above" in o.lower() for o in oc):
        return None
    if len(set(o.lower() for o in oc)) != 4:
        return None
    d = diff.strip().title()
    if d == "Hard":
        d = "Tough"
    if d not in ("Easy", "Moderate", "Tough"):
        d = "Moderate"
    p = "MIMP" if (pyq_rep_cnt >= 2 or str(prio).upper() in ("MIMP", "HIGH")) else "IMP"
    return {
        "bucket": str(sec_hint).strip(),
        "topic": str(topic).replace("`", "").strip()[:48] or "Core Concept",
        "diff": d,
        "prio": p,
        "src": str(src).strip(),
        "pyq": bool(pyq),
        "pyq_exams": pyq_exams,
        "pyq_rep_cnt": int(pyq_rep_cnt),
        "pyq_origin": pyq_origin,
        "q": qc,
        "opts": oc,
        "ans": int(ans),
        "exp": ec,
        "code": code.strip(),
    }


def _canon_pyq_key(q_txt: str) -> str:
    """Group exact matches AND verified equivalent BPSC-TRE + STET cross-exam PYQs under one canonical key."""
    ql = str(q_txt).lower()
    if "spanning tree" in ql and "edge" in ql:
        return "__canon_spanning_tree_edges"
    if "ipv6" in ql and "address" in ql and ("length" in ql or "bits" in ql):
        return "__canon_ipv6_len"
    if "relational database" in ql and "primary key" in ql:
        return "__canon_primary_key"
    if "sql" in ql and "retrieve" in ql and ("database" in ql or "data" in ql):
        return "__canon_sql_select"
    if "sql" in ql and "remove" in ql and ("table" in ql or "relation" in ql):
        return "__canon_sql_drop"
    return norm(q_txt)


# Index every verified PYQ appearance across BPSC TRE 1.0/2.0/3.0 & STET 2023-2026
_rep_map = defaultdict(list)
for _x in pyq_data["bpsc"]:
    _ex = _x["src"].split("•")[0].strip()
    _ym = re.search(r"20\d{2}", _x["src"])
    if _ym:
        _rep_map[_canon_pyq_key(_x["q"])].append(("BPSC", _ex, _ym.group(0)))
for _x in pyq_data["stet"]:
    _yr = str(_x.get("year") or "").strip()
    if not _yr:
        _ym = re.search(r"20\d{2}", _x["src"])
        _yr = _ym.group(0) if _ym else ""
    if _yr:
        _rep_map[_canon_pyq_key(_x["q"])].append(("STET", "STET", _yr))


def _fmt_years(yrs: list[str]) -> str:
    ys = sorted({str(y).strip() for y in yrs if str(y).strip()})
    if not ys:
        return ""
    if len(ys) == 1:
        return ys[0]
    return ", ".join([ys[0]] + [y[-2:] if len(y) == 4 and y[:2] == ys[0][:2] else y for y in ys[1:]])


def _format_pyq_meta(q_txt: str, fb_grp: str, fb_exam: str, fb_yr: str) -> tuple[str, int, str]:
    entries = _rep_map.get(_canon_pyq_key(q_txt), []) or [(fb_grp, fb_exam, fb_yr)]
    rep_cnt = len(entries)
    by_bpsc = defaultdict(list)
    stet_yrs = []
    for g, ex, yr in entries:
        if g == "BPSC":
            # Normalize "BPSC TRE 1.0" -> "TRE 1.0"
            short_ex = re.sub(r"^BPSC\s+", "", ex.strip(), flags=re.I)
            by_bpsc[short_ex].append(yr)
        else:
            stet_yrs.append(yr)
    parts = [f"{ex} ({_fmt_years(ys)})" for ex, ys in sorted(by_bpsc.items())]
    if stet_yrs:
        parts.append(f"STET ({_fmt_years(stet_yrs)})")
    has_b = any(g == "BPSC" for g, _, _ in entries)
    has_s = any(g == "STET" for g, _, _ in entries)
    origin = "BOTH" if (has_b and has_s) else ("BPSC" if has_b else "STET")
    return " | ".join(parts), rep_cnt, origin


# Build clean BPSC & STET items per subject ch=1..17
bpsc_by_ch = defaultdict(list)
for x in pyq_data["bpsc"]:
    ch = x["ch"]
    ql_low = x["q"].lower()
    for pat_k, new_ch in BPSC_CH_OVERRIDES:
        if pat_k in ql_low:
            ch = new_ch
            break
    al = x["ans_ltr"]
    opts_d = x["opts"]
    # Keep concrete A/B/C/D options; if D is 'More than one of the above' and ans is A/B/C, replace D with domain-specific distractor
    if al in ("A", "B", "C") and all(k in opts_d for k in ("A", "B", "C")):
        d_raw = opts_d.get("D", "")
        if not d_raw or "more than one" in d_raw.lower():
            d_raw = bpsc_concrete_d4(ch, x["q"], opts_d["A"], opts_d["B"], opts_d["C"])
        opts = [opts_d["A"], opts_d["B"], opts_d["C"], d_raw]
        ans_i = {"A": 0, "B": 1, "C": 2}[al]
        exam_name = x["src"].split("•")[0].strip()  # e.g. "BPSC TRE 1.0"
        yr_m = re.search(r"20\d{2}", x["src"])
        yr_s = yr_m.group(0) if yr_m else "2023"
        src_short = f"{exam_name} ({yr_s})"
        m_q = re.search(r"Q\d+", x["src"])
        if m_q:
            src_short += f" • {m_q.group(0)}"
        pyq_ex, rep_cnt, origin = _format_pyq_meta(x["q"], "BPSC", exam_name, yr_s)
        diff = "Moderate" if len(x["q"]) > 110 or any(k in x["q"].lower() for k in ("output", "complexity", "calculate", "which of the following")) else "Easy"
        it = clean_item(
            "PYQ", x["topic"], diff, "MIMP" if (ch <= 8 or rep_cnt >= 2) else "IMP",
            src_short, True, x["q"], opts, ans_i, x["exp"],
            pyq_exams=pyq_ex, pyq_rep_cnt=rep_cnt, pyq_origin=origin,
        )
        if it:
            bpsc_by_ch[ch].append(it)

stet_by_ch = defaultdict(list)
for x in pyq_data["stet"]:
    ch = x["ch"]
    al = x["ans_ltr"]
    opts_d = x["opts"]
    if al in ("A", "B", "C", "D") and all(k in opts_d for k in ("A", "B", "C", "D")):
        opts = [re.sub(r"Assertion \(A$", "Assertion (A)", opts_d[k]) for k in ("A", "B", "C", "D")]
        ans_i = {"A": 0, "B": 1, "C": 2, "D": 3}[al]
        ql = x["q"].lower()
        if any(bad in ql for bad in ("pizza", "train", "age of father", "profit percentage", "compound interest", "speed of boat")):
            continue
        if ch == 1:
            if "kleene star" in ql:
                ch = 11
            elif "search engine available over the internet" in ql or "goal of information retrieval" in ql:
                ch = 13
            elif "smart message service" in ql:
                ch = 14
        yr_s = str(x.get("year") or "2024").strip()
        src_short = f"STET ({yr_s})"
        m_q = re.search(r"Q\d+", x["src"])
        if m_q:
            src_short += f" • {m_q.group(0)}"
        pyq_ex, rep_cnt, origin = _format_pyq_meta(x["q"], "STET", "STET", yr_s)
        diff = "Easy" if len(x["q"]) < 85 and not any(k in ql for k in ("calculate", "complexity", "output")) else "Moderate"
        it = clean_item(
            "STET", x["topic"], diff, "MIMP" if (ch <= 8 or rep_cnt >= 2) else "IMP",
            src_short, True, x["q"], opts, ans_i, x["exp"],
            pyq_exams=pyq_ex, pyq_rep_cnt=rep_cnt, pyq_origin=origin,
        )
        if it:
            stet_by_ch[ch].append(it)

# NCERT & SCERT chapter routing -> subject sid 1..17
NCERT_ROUTE = {
    ("N11", 1): 8, ("N11", 2): 7, ("N11", 3): 15, ("N11", 4): 1,
    ("N11", 5): 1, ("N11", 6): 1, ("N11", 7): 1, ("N11", 8): 1, ("N11", 9): 1, ("N11", 10): 1,
    ("N11", 11): 12,
    ("N12", 1): 1, ("N12", 2): 1,
    ("N12", 3): 2, ("N12", 4): 2, ("N12", 5): 2, ("N12", 6): 2,
    ("N12", 7): 10, ("N12", 8): 5, ("N12", 9): 6,
    ("N12", 10): 4, ("N12", 11): 4, ("N12", 12): 12, ("N12", 13): 9,
}
SCERT_ROUTE = {
    ("S11", 1): 8, ("S11", 2): 3,
    ("S11", 3): 1, ("S11", 4): 1, ("S11", 5): 1, ("S11", 6): 1, ("S11", 7): 1, ("S11", 8): 1, ("S11", 9): 1,
    ("S11", 10): 7,
    ("S12", 1): 1, ("S12", 2): 1, ("S12", 3): 1, ("S12", 4): 1, ("S12", 5): 1, ("S12", 6): 1,
    ("S12", 7): 2, ("S12", 8): 2, ("S12", 9): 2,
    ("S12", 10): 5, ("S12", 11): 7, ("S12", 12): 4,
}

board_by_ch = defaultdict(list)
for tag, src_lbl, lst, rmap in [
    ("N11", "NCERT XI", n11a.QUESTIONS_11_A + n11b.QUESTIONS_11_B, NCERT_ROUTE),
    ("N12", "NCERT XII", n12a.QUESTIONS_12_A + n12b.QUESTIONS_12_B, NCERT_ROUTE),
    ("S11", "SCERT XI", s11a.QUESTIONS_S11_A + s11b.QUESTIONS_S11_B, SCERT_ROUTE),
    ("S12", "SCERT XII", s12a.QUESTIONS_S12_A + s12b.QUESTIONS_S12_B, SCERT_ROUTE),
]:
    for q in lst:
        sid = rmap.get((tag, q["cid"]))
        if tag == "N11" and q["cid"] == 3:
            ql = q["q"].lower()
            if any(k in ql for k in ("iot", "internet of things", "sensor", "actuator", "web of things", "wot", "smart cities", "cloud", "grid", "blockchain", "big data")):
                sid = 14
        if sid:
            it = clean_item(tag, q["topic"], q.get("diff", "Easy"), q.get("prio", "MIMP"), src_lbl, False, q["q"], q["opts"], q["ans"], q["exp"])
            if it:
                board_by_ch[sid].append(it)


def load_dsa_tuples():
    src = open(r"f:\PDF Maker\scripts\build_dsa_phase7_mcqs_index.py", encoding="utf-8").read()
    tree = ast.parse(src)
    ds_raw, al_raw, m1_raw, m2_raw = [], [], [], []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in ("build_topic_mcqs", "build_mock_tests"):
            for sub in node.body:
                if isinstance(sub, ast.Assign):
                    tgt = sub.targets[0].id if isinstance(sub.targets[0], ast.Name) else ""
                    if tgt == "ds_mcqs": ds_raw = ast.literal_eval(sub.value)
                    elif tgt == "al_mcqs": al_raw = ast.literal_eval(sub.value)
                    elif tgt == "m1": m1_raw = ast.literal_eval(sub.value)
                    elif tgt == "m2": m2_raw = ast.literal_eval(sub.value)
    out = list(DSA_EXTRA_80)
    for i, t in enumerate(ds_raw + al_raw + m1_raw + m2_raw):
        kt, lvl, q, oa, ob, oc, od, ae = t
        m_ans = re.match(r"^([ABCD])\)\s*(.*)$", ae.strip())
        if not m_ans:
            continue
        ai = {"A": 0, "B": 1, "C": 2, "D": 3}[m_ans.group(1)]
        qc = re.sub(r"<[^>]+>", "", q).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
        oc = [re.sub(r"<[^>]+>", "", o).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">") for o in (oa, ob, oc, od)]
        # Skip non-DSA C syntax questions in m1/m2
        if t in m1_raw + m2_raw and not any(k in qc.lower() for k in ("tree", "bst", "postfix", "prefix", "linked", "merge", "heap", "avl", "graph", "hash", "queue", "stack", "sort", "bellman", "floyd", "topological", "hanoi", "recurrence", "complexity", "column-major", "row-major")):
            continue
        src_s = "BPSC TRE PYQ" if kt == "PYQ" else "GeeksforGeeks"
        out.append(("DSA", "Data Structures & Algorithms", "Moderate" if lvl == "HIGH" else "Easy", "MIMP" if lvl == "IMP" else "IMP", src_s, qc, oc, ai, m_ans.group(2).strip()))
    return out


def suite3(mod, fn):
    a, b, c = getattr(mod, fn)()
    return list(a) + list(b) + list(c)


def dsuite(mod, fn):
    res = getattr(mod, fn)()
    out = list(res.get("topic_100", []))
    for mk in res.get("mocks", []):
        out.extend(mk[-1] if isinstance(mk, tuple) else mk)
    return out


dl_res = dl_question_bank.generate_dl_mcq_suite()
dl_all = [q for _, lst in dl_res["topic_banks"] for q in lst] + [q for mk in dl_res["mocks"] for q in (mk[-1] if isinstance(mk, tuple) else mk)]
sq_res = sql_question_bank.generate_sql_question_suite()
sql_all = list(sq_res["mcq_1000"]) + list(sq_res["output_300"]) + list(sq_res["mock_1000"]) + list(SQL_EXTRA_30)

raw_banks = {
    1: suite3(prog_question_bank, "generate_prog_mcq_suite") + list(PROG_EXTRA_20),
    2: load_dsa_tuples(),
    3: os_question_bank.generate_parameterized_questions(),
    4: cn_question_bank.generate_cn_mcq_bank(seed=2027),
    5: dbms_question_bank.generate_dbms_mcq_bank(seed=2027),
    6: sql_all,
    7: dl_all,
    8: dsuite(coa_question_bank, "generate_coa_mcq_suite"),
    9: dsuite(se_question_bank, "generate_se_mcq_suite"),
    10: dsuite(pandas_question_bank, "generate_pandas_mcq_suite") + list(PANDAS_EXTRA_35),
    11: dsuite(toc_question_bank, "generate_toc_mcq_suite"),
    12: suite3(ethics_question_bank, "generate_ethics_mcq_suite"),
    13: suite3(web_question_bank, "generate_web_mcq_suite"),
    14: suite3(iot_question_bank, "generate_iot_mcq_suite"),
    15: suite3(ai_question_bank, "generate_ai_mcq_suite"),
    16: suite3(ecom_question_bank, "generate_ecom_mcq_suite"),
    17: suite3(mm_question_bank, "generate_mm_mcq_suite"),
}

print(f"{'ID':>2} | {'BPSC':>4} | {'STET':>4} | {'Board':>5} | {'BankDiv':>7} | {'TOTAL':>5} | {'E/M/T (before expansion)'}")
print("-" * 78)
for sid in range(1, 18):
    seen = set()
    tcnt = defaultdict(int)
    pool = []

    def add_it(it, cap_tmpl=99):
        nq = norm(it["q"])
        if nq in seen:
            return False
        ts = tmpl_sig(it["q"])
        if tcnt[ts] >= cap_tmpl:
            return False
        seen.add(nq)
        tcnt[ts] += 1
        pool.append(it)
        return True

    # 1. BPSC PYQs
    bc = sum(1 for it in bpsc_by_ch[sid] if add_it(it, cap_tmpl=5))
    # 2. STET PYQs
    sc = sum(1 for it in stet_by_ch[sid] if add_it(it, cap_tmpl=5))
    # 3. NCERT/SCERT
    ndc = sum(1 for it in board_by_ch[sid] if add_it(it, cap_tmpl=5))
    # 4. Practice Banks (diverse cap = 2 per numeric template!)
    bkc = 0
    for tup in raw_banks[sid]:
        bucket, qtype, diff, prio, src, stem, opts, ans_i, expl = tup[:9]
        if "more than one" in " ".join(str(o) for o in opts).lower():
            continue
        src_clean = "Exam Focus" if "pyq" in str(src).lower() else src
        it = clean_item(bucket, qtype or bucket, diff, prio, src_clean, False, stem, opts, ans_i, expl)
        if it and add_it(it, cap_tmpl=2):
            bkc += 1

    ec = sum(1 for x in pool if x["diff"] == "Easy")
    mc = sum(1 for x in pool if x["diff"] == "Moderate")
    tc = sum(1 for x in pool if x["diff"] == "Tough")
    print(f"{sid:2d} | {bc:4d} | {sc:4d} | {ndc:5d} | {bkc:7d} | {len(pool):5d} | E={ec}, M={mc}, T={tc}")
    with open(os.path.join(OUT_DIR, f"pool_{sid:02d}.json"), "w", encoding="utf-8") as f:
        json.dump(pool, f, ensure_ascii=False, indent=1)
