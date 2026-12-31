"""Verify all 80 TRE 3.0 CS questions + options + answers, and check TRE 1/2/3 math/code formatting."""
from __future__ import annotations

import json
from pathlib import Path

RAW = Path(r"f:\PDF Maker\temp\pyq_raw")
data = json.loads((RAW / "parsed_ut_all.json").read_text(encoding="utf-8"))

tre3 = [x for x in data if x["exam"] == "TRE 3.0 (Jul 2024)" and x["idx"] >= 69]
out = RAW / "TRE_3.0_full_audit.txt"
lines = []
for x in tre3:
    qno = x["idx"] + 2
    q = x["question"].replace("\n", " | ").strip()
    opts = " ; ".join(f"{l}:{t}" for l, t in x["options"])
    ex = x["explanation"].replace("\n", " ")[:110]
    lines.append(f"Q{qno:3d} (ut{x['idx']:3d}) ANS={x['ans_letter']} | {q}\n    OPTS: {opts}\n    EXPL: {ex}")
out.write_text("\n".join(lines), encoding="utf-8")
print("WROTE", out, "count=", len(lines))

# Also check TRE1 Q41..120 for any code/math truncation
tre1 = [x for x in data if x["exam"] == "TRE 1.0 (Aug 2023)" and x["idx"] >= 41]
for x in tre1:
    if any(k in x["question"] for k in ("int ", "class ", "void ", "SELECT", "{", "output")):
        qno = x["idx"] if x["idx"] <= 83 else x["idx"] + 1
        print(f"TRE1 Q{qno}: {x['question'].replace(chr(10), ' ')[:100]} -> {x['ans_letter']}")
