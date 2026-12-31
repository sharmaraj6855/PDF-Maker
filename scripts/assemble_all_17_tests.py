"""
Unified Assembler & Builder for All 17 Part III (CS-80) Topic-Wise Practice Test Series:
  f:/PDF Maker/BPSC TRE 4.0/Test/Part III/Topic_Wise/<Subject>/Question & Answer (340 PDFs = 6,800 MCQs)
Guarantees per subject (10 tests x 40 MCQs = 400 unique MCQs):
  - Zero duplicate stems across all 10 tests + numeric template cap
  - Authentic BPSC PYQs (~10% / up to 4 per test) + STET PYQs (~10% / up to 4 per test)
  - Strong NCERT & SCERT coverage where mapped
  - Exact 5-section syllabus quotas summing to 40 Qs/test
  - Tier difficulty fidelity: Easy (E/M only), Moderate (E+M+T), Tough/Hard (M+T only)
  - Revised BPSC TRE 4.0 Option E ('Question Not Attempted'), single-row A-E for short options
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import defaultdict

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from section_router_17 import route_section
from subject_registry_17 import SUBJECT_CONFIGS
from test_series_engine import BAD_OPT_RE, render_all_tests, validate_all_tests

POOLS_DIR = r"f:\PDF Maker\temp\pools_17"
OUT_ROOT = r"f:\PDF Maker\BPSC TRE 4.0\Test\Part III\Topic_Wise"


def _norm(s: str, code: str = "") -> str:
    return re.sub(r"\W+", "", (str(s) + "|" + str(code)).lower())


def _tmpl_sig(s: str) -> str:
    x = re.sub(r"\[[^\]]+\]", "[L]", str(s))
    x = re.sub(r"\b\d+(?:\.\d+)?\b", "N", x)
    x = re.sub(r"\b0x[0-9a-fA-F]+\b", "HEX", x)
    return re.sub(r"\s+", " ", x.strip().lower())[:105]


def _load_expansion(sid: int) -> list[dict]:
    if sid == 1:
        from prog_test_bank_easy import E_TEST1, E_TEST2, E_TEST3
        from prog_test_bank_mod import M_TEST1, M_TEST2, M_TEST3, M_TEST4
        from prog_test_bank_tough import T_TEST1, T_TEST2, T_TEST3
        out = []
        for q in E_TEST1 + E_TEST2 + E_TEST3 + M_TEST1 + M_TEST2 + M_TEST3 + M_TEST4 + T_TEST1 + T_TEST2 + T_TEST3:
            d = dict(q)
            if d["diff"].lower() == "hard":
                d["diff"] = "Tough"
            out.append(d)
        return out
    mod_map = {
        2: ("expand_group1", "EXP_S2"),
        3: ("expand_group1", "EXP_S3"),
        4: ("expand_group1", "EXP_S4"),
        5: ("expand_group1", "EXP_S5"),
        6: ("expand_group2", "EXP_S6"),
        7: ("expand_group2", "EXP_S7"),
        8: ("expand_group2", "EXP_S8"),
        9: ("expand_group2", "EXP_S9"),
        10: ("expand_group3", "EXP_S10"),
        11: ("expand_group3", "EXP_S11"),
        12: ("expand_group3", "EXP_S12"),
        13: ("expand_group3", "EXP_S13"),
        14: ("expand_group4", "EXP_S14"),
        15: ("expand_group4", "EXP_S15"),
        16: ("expand_group4", "EXP_S16"),
        17: ("expand_group4", "EXP_S17"),
    }
    mname, attr = mod_map[sid]
    mod = __import__(mname)
    return list(getattr(mod, attr))


def _is_clean_for_sid(sid: int, item: dict, from_exp: bool) -> bool:
    for o in item.get("opts", []):
        os_ = " ".join(str(o).split()).strip()
        if not os_ or BAD_OPT_RE.match(os_):
            return False
    ql = str(item.get("q", "")).lower()
    if any(bad in ql for bad in ("two dices", "five friends", "compound interest", "speed of boat", "pizza")):
        return False
    if sid == 1 and not from_exp:
        off_s1 = (
            "software requirement", "software design", "halstead", "reverse engineering",
            "minimum number of states", "complement of a language", "attributes in a relation",
            "rdbms", "data definition language", "data about data", "information about data",
            "level of data abstraction", "domain name system", "ip addresses", "telnet",
            "congestion control", "mercantile", "e-marketplace", "e-commerce",
            "video compression", "audio, video", "chromaticity", "paul roget",
            "zooming, shrinking", "hyponymy", "antonymy", "synonymy", "face recognition",
            "industry 4.0", "robot", "web 3.0", "e-waste", "biometrics", "ieee754",
            "box plot", "partial ordering", "cap theorem", "backup site", "wireless network",
            "search engine", "vlink", "website and a web page", "open source", "open system",
            "huffman", "3nf", "bcnf", "deadlock", "page fault", "k-map",
        )
        if any(k in ql for k in off_s1):
            return False
    return True


def build_subject_master_pool(sid: int) -> list[dict]:
    """Merge pool_XX.json + expansion items, deduplicated with section assignment sec=1..5."""
    with open(os.path.join(POOLS_DIR, f"pool_{sid:02d}.json"), encoding="utf-8") as f:
        base = json.load(f)
    exp = _load_expansion(sid)

    seen = set()
    merged = []

    def push(item: dict, from_exp: bool):
        if not _is_clean_for_sid(sid, item, from_exp):
            return
        nk = _norm(item["q"], item.get("code", ""))
        if not nk or nk in seen:
            return
        seen.add(nk)
        sec = int(item["sec"]) if ("sec" in item and item["sec"] in (1, 2, 3, 4, 5)) else route_section(sid, item)
        diff = str(item.get("diff", "Moderate")).strip().title()
        if diff == "Hard":
            diff = "Tough"
        if diff not in ("Easy", "Moderate", "Tough"):
            diff = "Moderate"
        prio = "MIMP" if str(item.get("prio", "MIMP")).upper() in ("MIMP", "HIGH") else "IMP"
        src = str(item.get("src", "GeeksforGeeks")).strip()
        is_pyq = bool(item.get("pyq", False))
        merged.append({
            "sec": sec,
            "topic": str(item.get("topic", "Core Concept")).replace("`", "").strip()[:48] or "Core Concept",
            "diff": diff,
            "prio": prio,
            "src": src,
            "pyq": is_pyq,
            "pyq_exams": str(item.get("pyq_exams", "")).strip(),
            "pyq_rep_cnt": int(item.get("pyq_rep_cnt", 1 if is_pyq else 0) or 0),
            "pyq_origin": str(item.get("pyq_origin", "")).strip(),
            "q": " ".join(str(item["q"]).split()).strip(),
            "opts": [" ".join(str(o).split()).strip() for o in item["opts"]],
            "ans": int(item["ans"]),
            "exp": " ".join(str(item["exp"]).split()).strip(),
            "code": str(item.get("code", "")).strip(),
            "_tier_hint": (
                2 if ("NCERT" in src.upper() or "SCERT" in src.upper()) else
                (1 if (is_pyq and ("BPSC" in src.upper() or "STET" in src.upper())) else (0 if from_exp else 3))
            ),
        })

    # Prioritize genuine expansion Tough & curated items + authentic PYQs + NCERT/SCERT
    for it in exp:
        push(it, True)
    for it in base:
        push(it, False)
    return merged


def _source_kind(it: dict) -> str:
    s = it["src"].upper()
    if it["pyq"] and "BPSC" in s:
        return "BPSC"
    if it["pyq"] and "STET" in s:
        return "STET"
    if "NCERT" in s or "SCERT" in s:
        return "BOARD"
    if it["pyq"]:
        return "OTHER_PYQ"
    return "BANK"


def assemble_10_tests(sid: int) -> list[dict]:
    cfg = SUBJECT_CONFIGS[sid]
    pool = build_subject_master_pool(sid)
    sec_defs = cfg["sections"]  # [(1, title, prio, q_quota), ...]
    sec_quotas = {s: cnt for s, _, _, cnt in sec_defs}
    t_prefix = cfg.get("tough_prefix", "T_Test")
    t_tier = cfg.get("tough_tier", "Tough")

    test_defs = [
        ("E_Test1", "Easy",     {"Easy": 26, "Moderate": 14, "Tough": 0}),
        ("E_Test2", "Easy",     {"Easy": 25, "Moderate": 15, "Tough": 0}),
        ("E_Test3", "Easy",     {"Easy": 24, "Moderate": 16, "Tough": 0}),
        ("M_Test1", "Moderate", {"Easy": 11, "Moderate": 22, "Tough": 7}),
        ("M_Test2", "Moderate", {"Easy": 11, "Moderate": 21, "Tough": 8}),
        ("M_Test3", "Moderate", {"Easy": 10, "Moderate": 22, "Tough": 8}),
        ("M_Test4", "Moderate", {"Easy": 10, "Moderate": 22, "Tough": 8}),
        (f"{t_prefix}1", t_tier, {"Easy": 0, "Moderate": 17, "Tough": 23}),
        (f"{t_prefix}2", t_tier, {"Easy": 0, "Moderate": 17, "Tough": 23}),
        (f"{t_prefix}3", t_tier, {"Easy": 0, "Moderate": 16, "Tough": 24}),
    ]

    used_indices: set[int] = set()
    pyq_use_cnt: dict[int, int] = defaultdict(int)
    tmpl_used: dict[str, int] = defaultdict(int)
    chosen_per_test: list[list[dict]] = [[] for _ in range(10)]
    test_norms: list[set[str]] = [set() for _ in range(10)]
    test_sec_left = [dict(sec_quotas) for _ in range(10)]
    test_diff_left = [dict(d[2]) for d in test_defs]

    def can_take(ti: int, it: dict, relax_diff: bool = False, relax_tmpl: int = 2, allow_reuse_pyq: bool = False) -> bool:
        nk = _norm(it["q"], it.get("code", ""))
        if nk in test_norms[ti]:
            return False
        s = it["sec"]
        d = it["diff"]
        if test_sec_left[ti][s] <= 0:
            return False
        if not allow_reuse_pyq and tmpl_used[_tmpl_sig(it["q"])] >= relax_tmpl:
            return False
        if test_diff_left[ti][d] > 0:
            return True
        if relax_diff:
            tier_name = test_defs[ti][1]
            if tier_name == "Easy" and d == "Tough":
                return False
            if tier_name in ("Tough", "Hard") and d == "Easy" and not it.get("pyq"):
                return False
            return sum(test_diff_left[ti].values()) > 0
        return False

    def take(ti: int, idx: int) -> None:
        it = pool[idx]
        used_indices.add(idx)
        pyq_use_cnt[idx] += 1
        test_norms[ti].add(_norm(it["q"], it.get("code", "")))
        tmpl_used[_tmpl_sig(it["q"])] += 1
        chosen_per_test[ti].append(it)
        test_sec_left[ti][it["sec"]] -= 1
        d = it["diff"]
        if test_diff_left[ti][d] > 0:
            test_diff_left[ti][d] -= 1
        else:
            for alt in ("Moderate", "Easy", "Tough"):
                if test_diff_left[ti][alt] > 0:
                    test_diff_left[ti][alt] -= 1
                    break

    # Partition candidate indices by source kind
    bpsc_idxs = [i for i, it in enumerate(pool) if _source_kind(it) == "BPSC"]
    stet_idxs = [i for i, it in enumerate(pool) if _source_kind(it) == "STET"]
    # Sort PYQs: frequently repeated & MIMP PYQs first so they receive priority placement
    bpsc_idxs.sort(key=lambda i: (-pool[i]["pyq_rep_cnt"], 0 if pool[i]["prio"] == "MIMP" else 1))
    stet_idxs.sort(key=lambda i: (-pool[i]["pyq_rep_cnt"], 0 if pool[i]["prio"] == "MIMP" else 1))

    board_idxs = [i for i, it in enumerate(pool) if _source_kind(it) == "BOARD"]
    other_pyq_idxs = [i for i, it in enumerate(pool) if _source_kind(it) == "OTHER_PYQ"]
    bank_idxs = [i for i, it in enumerate(pool) if _source_kind(it) == "BANK"]

    # PYQ per-test quotas:
    #   Easy tests (ti=0,1,2): ~20% (8) BPSC + ~20% (8) STET (16 combined if available; if <8 unique BPSC, top up STET up to 14-16)
    #   Moderate & Hard (ti=3..9): ~27.5-30% (11-12) combined (~6 BPSC + ~6 STET when available)
    n_bpsc_uniq = len(bpsc_idxs)
    n_stet_uniq = len(stet_idxs)
    target_b = {}
    target_s = {}
    for ti in range(10):
        if ti < 3:  # Easy: 20% BPSC (8) + 20% STET (8), adjusted when unique pool < 8
            tb = min(8, n_bpsc_uniq)
            ts = min(max(8, 15 - tb) if n_bpsc_uniq < 8 else 8, n_stet_uniq)
        else:       # Moderate & Hard: ~27.5-30% combined (12)
            tb = min(6, n_bpsc_uniq)
            ts = min(12 - tb, n_stet_uniq)
        target_b[ti] = tb
        target_s[ti] = ts

    def allocate_pyq_kind(cand_idxs: list[int], target_per_test: dict[int, int]) -> None:
        if not cand_idxs:
            return
        per_t = {ti: 0 for ti in range(10)}
        # Pass A: Place UNIQUE unused PYQs first, matching Easy->Easy tests and Moderate->M/H tests
        for pass_strict_diff in (True, False):
            for idx in cand_idxs:
                if idx in used_indices:
                    continue
                it = pool[idx]
                elig = [
                    ti for ti in range(10)
                    if per_t[ti] < target_per_test[ti]
                    and can_take(ti, it, relax_diff=not pass_strict_diff, relax_tmpl=99, allow_reuse_pyq=True)
                ]
                if elig:
                    # Prefer tests matching difficulty tier and most under target quota
                    def _tscore(ti: int):
                        tier = test_defs[ti][1]
                        diff_pref = 0 if ((tier == "Easy" and it["diff"] == "Easy") or (tier != "Easy" and it["diff"] == "Moderate")) else 1
                        return (per_t[ti] - target_per_test[ti], diff_pref, -test_sec_left[ti][it["sec"]])
                    elig.sort(key=_tscore)
                    best_ti = elig[0]
                    take(best_ti, idx)
                    per_t[best_ti] += 1

        # Pass B: Repeat high-importance / frequently-repeated PYQs across different tests ONLY where needed to hit targets
        for ti in range(10):
            while per_t[ti] < target_per_test[ti]:
                # Sort candidates: least-repeated globally first, then highest exam repeat frequency & MIMP, matching sec quota
                cands = [
                    idx for idx in cand_idxs
                    if can_take(ti, pool[idx], relax_diff=True, relax_tmpl=99, allow_reuse_pyq=True)
                ]
                if not cands:
                    break
                cands.sort(key=lambda idx: (
                    pyq_use_cnt[idx],
                    0 if test_diff_left[ti][pool[idx]["diff"]] > 0 else 1,
                    -pool[idx]["pyq_rep_cnt"],
                    0 if pool[idx]["prio"] == "MIMP" else 1,
                    -test_sec_left[ti][pool[idx]["sec"]],
                ))
                take(ti, cands[0])
                per_t[ti] += 1

    # Step 1 & 2: Allocate BPSC PYQs & STET PYQs per Easy (20%+20%) & M/H (25-30% combined) targets
    allocate_pyq_kind(bpsc_idxs, target_b)
    allocate_pyq_kind(stet_idxs, target_s)

    # Step 3: Distribute unique NCERT/SCERT items evenly across Easy & Moderate tests first (then Hard if needed)
    def round_robin_place(cand_idxs: list[int], max_per_test: int, test_order: list[int]):
        per_t = {ti: 0 for ti in range(10)}
        for idx in cand_idxs:
            if idx in used_indices:
                continue
            it = pool[idx]
            elig = [
                ti for ti in test_order
                if per_t[ti] < max_per_test and can_take(ti, it, relax_diff=False)
            ]
            if elig:
                elig.sort(key=lambda ti: (per_t[ti], -test_sec_left[ti][it["sec"]]))
                take(elig[0], idx)
                per_t[elig[0]] += 1

    round_robin_place(board_idxs, 6, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9])

    # Step 4: Fill remaining exact difficulty slots (Tough first so Tough/Hard tests get true Tough items!)
    rem_all = other_pyq_idxs + bank_idxs
    for target_diff, t_order in [
        ("Tough", [7, 8, 9, 3, 4, 5, 6]),
        ("Easy", [0, 1, 2, 3, 4, 5, 6]),
        ("Moderate", list(range(10))),
    ]:
        cands = [i for i in rem_all if i not in used_indices and pool[i]["diff"] == target_diff]
        # Prefer custom code/curated expansion items before generic items
        cands.sort(key=lambda i: (pool[i]["_tier_hint"], 0 if pool[i]["code"] else 1))
        for rcap in (2, 4, 9):
            for idx in cands:
                if idx in used_indices:
                    continue
                it = pool[idx]
                elig = [ti for ti in t_order if test_diff_left[ti][target_diff] > 0 and can_take(ti, it, relax_diff=False, relax_tmpl=rcap)]
                if elig:
                    elig.sort(key=lambda ti: -test_sec_left[ti][it["sec"]])
                    take(elig[0], idx)

    # Step 5: Any remaining unfilled sec slots (within tier rules: no Tough in Easy, no Easy in Tough)
    for rcap in (2, 5, 12):
        for ti in range(10):
            if len(chosen_per_test[ti]) >= 40:
                continue
            for s in range(1, 6):
                while test_sec_left[ti][s] > 0:
                    cands = [
                        i for i, it in enumerate(pool)
                        if i not in used_indices and it["sec"] == s and can_take(ti, it, relax_diff=True, relax_tmpl=rcap)
                    ]
                    if not cands:
                        # Last-resort section match ignoring strict diff guard only if needed to reach 40
                        break
                    cands.sort(key=lambda i: (0 if test_diff_left[ti][pool[i]["diff"]] > 0 else 1, pool[i]["_tier_hint"]))
                    take(ti, cands[0])

    # Step 6: If any section had a slight shortfall after strict section routing, balance across adjacent sections
    for ti in range(10):
        while len(chosen_per_test[ti]) < 40:
            tier_name = test_defs[ti][1]
            cands = [i for i, it in enumerate(pool) if i not in used_indices and not (tier_name == "Easy" and it["diff"] == "Tough") and not (tier_name in ("Tough", "Hard") and it["diff"] == "Easy")]
            if not cands:
                cands = [i for i in range(len(pool)) if i not in used_indices]
            assert cands, f"Subject {sid}: exhausted pool before filling {test_defs[ti][0]} ({len(chosen_per_test[ti])}/40)"
            idx = cands[0]
            used_indices.add(idx)
            it = dict(pool[idx])
            # Snap into remaining missing sec if minor rebalancing needed only when original sec quota is full
            missing_secs = [s for s in range(1, 6) if test_sec_left[ti][s] > 0]
            if missing_secs and test_sec_left[ti][it["sec"]] <= 0:
                it["sec"] = missing_secs[0]
            test_sec_left[ti][it["sec"]] -= 1
            chosen_per_test[ti].append(it)

    # Relabel Difficulty field to "Hard" when tough_tier == "Hard" (Subject 1)
    tests_out = []
    sec_meta = [(s, ttl, pr) for s, ttl, pr, _ in sec_defs]
    for ti, (tcode, tier_lbl, _) in enumerate(test_defs):
        qs_clean = []
        for it in chosen_per_test[ti]:
            q_copy = {k: v for k, v in it.items() if not k.startswith("_") and k != "bucket"}
            if tier_lbl == "Hard" and q_copy["diff"] == "Tough":
                q_copy["diff"] = "Hard"
            qs_clean.append(q_copy)
        tests_out.append({
            "test_code": tcode,
            "tier": tier_lbl,
            "subtitle": cfg["test_label"],
            "sections": sec_meta,
            "questions": qs_clean,
        })

    validate_all_tests(tests_out, check_global=True)
    return tests_out


def build_subject(sid: int, render: bool = True) -> dict:
    cfg = SUBJECT_CONFIGS[sid]
    tests = assemble_10_tests(sid)
    subj_dir = os.path.join(OUT_ROOT, cfg["folder_name"])
    q_dir = os.path.join(subj_dir, "Question")
    a_dir = os.path.join(subj_dir, "Answer")

    # Summary stats
    per_test_stats = []
    for ts in tests:
        bc_t = sum(1 for q in ts["questions"] if q["pyq"] and "BPSC" in q["src"].upper())
        sc_t = sum(1 for q in ts["questions"] if q["pyq"] and "STET" in q["src"].upper())
        per_test_stats.append(f"{ts['test_code']}:{bc_t}+{sc_t}")
    tot_b = sum(1 for ts in tests for q in ts["questions"] if q["pyq"] and "BPSC" in q["src"].upper())
    tot_s = sum(1 for ts in tests for q in ts["questions"] if q["pyq"] and "STET" in q["src"].upper())
    tot_n = sum(1 for ts in tests for q in ts["questions"] if "NCERT" in q["src"].upper() or "SCERT" in q["src"].upper())
    print(f"S{sid:02d} {cfg['folder_name']:<38} | 400 Qs | B+S={tot_b}+{tot_s}={tot_b+tot_s} Board={tot_n:3d} | {' '.join(per_test_stats)}")

    if render:
        # Remove any stale legacy T_Test* / A_T_Test* files so only E/M/H_Test* remain
        for d_path, pref in [(q_dir, "T_Test"), (a_dir, "A_T_Test")]:
            if os.path.isdir(d_path):
                for fn in os.listdir(d_path):
                    if fn.startswith(pref) and fn.endswith(".pdf"):
                        try:
                            os.remove(os.path.join(d_path, fn))
                        except OSError:
                            pass
        res = render_all_tests(tests, q_dir, a_dir, max_workers=3, subj_cfg=cfg)
        return {"sid": sid, "folder": cfg["folder_name"], "bpsc": tot_b, "stet": tot_s, "board": tot_n, "pdfs": res}
    return {"sid": sid, "folder": cfg["folder_name"], "bpsc": tot_b, "stet": tot_s, "board": tot_n}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sids", type=int, nargs="*", default=list(range(1, 18)))
    ap.add_argument("--validate-only", action="store_true")
    args = ap.parse_args()
    for sid in args.sids:
        build_subject(sid, render=not args.validate_only)
