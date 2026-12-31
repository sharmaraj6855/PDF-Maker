"""Verify all 240 CS questions (TRE 1.0 Q41-120, TRE 2.0 Q71-150, TRE 3.0 Q69-148->71-150)."""
from __future__ import annotations

import json
import re
from pathlib import Path
import pymupdf

RAW = Path(r"f:\PDF Maker\temp\pyq_raw")
data = json.loads((RAW / "parsed_ut_all.json").read_text(encoding="utf-8"))

by_ex = {}
for it in data:
    m = re.match(r"Q(\d+)\b", it["hdr"])
    it["qno"] = int(m.group(1)) if m else it["idx"]
    by_ex.setdefault(it["exam"], []).append(it)

# 1. Extract Official TRE 1.0 Series-A Key (Q41..120)
d_k1 = pymupdf.open(str(RAW / "oy_tre1_key.pdf"))
kt1 = "\n".join(p.get_text() for p in d_k1)
lines1 = [ln.strip() for ln in kt1.splitlines() if ln.strip()]
# Parse pairs after Series-A header: every row has 8 tokens (Q_A, Ans_A, Q_B, Ans_B, Q_C, Ans_C, Q_D, Ans_D)
tre1_key_A: dict[int, str] = {}
toks1 = kt1.split()
# Scan for pattern: int(41..120) followed by A/B/C/D/E/Deleted at Series-A column position
for p in d_k1[1:]:
    words = p.get_text("words")
    # group by row y (within 3pt)
    rows: list[list[tuple[float, str]]] = []
    for w in sorted(words, key=lambda x: (round(x[1] / 3.0), x[0])):
        x0, y0, _, _, txt, *_ = w
        if not rows or abs(y0 - rows[-1][0][1]) > 4.0:
            rows.append([(x0, y0, txt)])
        else:
            rows[-1].append((x0, y0, txt))
    for r in rows:
        r.sort(key=lambda t: t[0])
        # Series-A Q.No is around x < 90, Ans around 90..150
        left = [t[2] for t in r if t[0] < 155]
        if len(left) >= 2 and left[0].isdigit():
            qn = int(left[0])
            if 41 <= qn <= 120:
                tre1_key_A[qn] = left[1]

print("TRE1 OFFICIAL KEY SERIES-A COUNT:", len(tre1_key_A), "missing:", set(range(41, 121)) - set(tre1_key_A))

# Check ut_tre1 against official tre1_key_A
ut1 = [it for it in by_ex["TRE 1.0 (Aug 2023)"] if it["qno"] >= 41]
print("UT TRE1 CS count:", len(ut1))
mismatches_1 = []
# Map ut1 idx: Q41..83 -> Official 41..83; Q84..119 -> Official 85..120
for it in ut1:
    off_q = it["qno"] if it["qno"] <= 83 else it["qno"] + 1
    off_ans = tre1_key_A.get(off_q, "?")
    if it["ans_letter"] != off_ans:
        mismatches_1.append((off_q, it["ans_letter"], off_ans, it["question"][:60]))
print("TRE1 UT vs Official Key mismatches:", len(mismatches_1))
for mm in mismatches_1[:15]:
    print("  DIFF:", mm)

# Inspect official TRE1 Q84 (Deleted) & diagram references in all 3 sets
d1 = pymupdf.open(str(RAW / "oy_tre1_26082023.pdf"))
t1 = "\n".join(p.get_text() for p in d1)
m84 = re.search(r"\n84\.\s*(.*?)(?=\n85\.)", t1, re.S)
print("OFFICIAL TRE1 Q84 TEXT:", repr(m84.group(1)[:400]) if m84 else "NOT FOUND")

for ex_name, rng in [("TRE 1.0 (Aug 2023)", range(41, 120)), ("TRE 2.0 (Dec 2023)", range(71, 151)), ("TRE 3.0 (Jul 2024)", range(69, 149))]:
    sub = [it for it in by_ex[ex_name] if it["qno"] in rng]
    no_ans = [it["qno"] for it in sub if not it["ans_letter"]]
    no_expl = [it["qno"] for it in sub if not it["explanation"]]
    img_refs = [(it["qno"], it["question"][:60]) for it in sub if any(w in it["question"].lower() for w in ("shown", "figure", "diagram", "following circuit", "below"))]
    print(f"{ex_name:20s} | CS count={len(sub)} | no_ans={no_ans} | no_expl={len(no_expl)} | fig_refs={img_refs}")
