"""Inspect total unique & template-diverse MCQs available per subject across existing verified banks."""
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
import ncert11_mcq_bank_a, ncert11_mcq_bank_b, ncert12_mcq_bank_a, ncert12_mcq_bank_b
import scert11_mcq_bank_a, scert11_mcq_bank_b, scert12_mcq_bank_a, scert12_mcq_bank_b

with open(r"f:\PDF Maker\temp\extracted_pyqs_17.json", encoding="utf-8") as f:
    pyq_data = json.load(f)


def norm(s):
    return re.sub(r"\W+", "", str(s).lower())


def tmpl_sig(s):
    x = re.sub(r"\[[^\]]+\]", "[L]", str(s))
    x = re.sub(r"\b\d+(?:\.\d+)?\b", "N", x)
    x = re.sub(r"\b0x[0-9a-fA-F]+\b", "HEX", x)
    return re.sub(r"\s+", " ", x.strip().lower())[:110]


def count_diverse(items, get_q):
    seen = set()
    tcnt = defaultdict(int)
    u_cnt = 0
    d_cnt = 0
    for it in items:
        q = get_q(it)
        nq = norm(q)
        if not nq or nq in seen:
            continue
        seen.add(nq)
        u_cnt += 1
        ts = tmpl_sig(q)
        if tcnt[ts] < 2:
            d_cnt += 1
        tcnt[ts] += 1
    return u_cnt, d_cnt


# DSA AST loader
def load_dsa_bank():
    src = open(r"f:\PDF Maker\scripts\build_dsa_phase7_mcqs_index.py", encoding="utf-8").read()
    tree = ast.parse(src)
    out = list(DSA_EXTRA_80)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in ("build_topic_mcqs", "build_mock_tests"):
            for sub in node.body:
                if isinstance(sub, ast.Assign):
                    tgt = sub.targets[0].id if isinstance(sub.targets[0], ast.Name) else ""
                    if tgt in ("ds_mcqs", "al_mcqs", "m1", "m2"):
                        for t in ast.literal_eval(sub.value):
                            out.append((tgt, t[2]))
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

banks = {
    1: ("1.Prog_and_OOP", suite3(prog_question_bank, "generate_prog_mcq_suite") + list(PROG_EXTRA_20), lambda x: x[5]),
    2: ("2.DSA", load_dsa_bank(), lambda x: x[5] if len(x) > 5 else x[1]),
    3: ("3.OS", os_question_bank.generate_parameterized_questions(), lambda x: x[5]),
    4: ("4.CN", cn_question_bank.generate_cn_mcq_bank(seed=2027), lambda x: x[5]),
    5: ("5.DBMS", dbms_question_bank.generate_dbms_mcq_bank(seed=2027), lambda x: x[5]),
    6: ("6.SQL", sql_all, lambda x: x[5]),
    7: ("7.DL", dl_all, lambda x: x[5]),
    8: ("8.COA", dsuite(coa_question_bank, "generate_coa_mcq_suite"), lambda x: x[5]),
    9: ("9.SE", dsuite(se_question_bank, "generate_se_mcq_suite"), lambda x: x[5]),
    10: ("10.Pandas", dsuite(pandas_question_bank, "generate_pandas_mcq_suite") + list(PANDAS_EXTRA_35), lambda x: x[5]),
    11: ("11.TOC", dsuite(toc_question_bank, "generate_toc_mcq_suite"), lambda x: x[5]),
    12: ("12.Ethics", suite3(ethics_question_bank, "generate_ethics_mcq_suite"), lambda x: x[5]),
    13: ("13.Web", suite3(web_question_bank, "generate_web_mcq_suite"), lambda x: x[5]),
    14: ("14.IoT", suite3(iot_question_bank, "generate_iot_mcq_suite"), lambda x: x[5]),
    15: ("15.AI", suite3(ai_question_bank, "generate_ai_mcq_suite"), lambda x: x[5]),
    16: ("16.ECom", suite3(ecom_question_bank, "generate_ecom_mcq_suite"), lambda x: x[5]),
    17: ("17.MM", suite3(mm_question_bank, "generate_mm_mcq_suite"), lambda x: x[5]),
}

print(f"{'ID':>2} | {'Subject':<15} | {'BPSC':>4} | {'STET':>4} | {'BankU':>5} | {'BankDiv':>7}")
print("-" * 55)
for sid in range(1, 18):
    name, items, getter = banks[sid]
    bu, bd = count_diverse(items, getter)
    bc = sum(1 for x in pyq_data["bpsc"] if x["ch"] == sid)
    sc = sum(1 for x in pyq_data["stet"] if x["ch"] == sid)
    print(f"{sid:2d} | {name:<15} | {bc:4d} | {sc:4d} | {bu:5d} | {bd:7d}")
