import json
from pathlib import Path

data = json.loads(Path(r"f:\PDF Maker\temp\pyq_raw\parsed_ut_all.json").read_text(encoding="utf-8"))
for ex, start in (("TRE 2.0 (Dec 2023)", 71), ("TRE 3.0 (Jul 2024)", 69)):
    sub = [x for x in data if x["exam"] == ex and x["idx"] >= start]
    out = Path(r"f:\PDF Maker\temp\pyq_raw") / (f"{ex[:7].replace(' ', '_')}_list.txt")
    lines = []
    for x in sub:
        q = x["question"].replace("\n", " ").strip()
        opts = " | ".join(f"({l}) {t}" for l, t in x["options"][:3])
        lines.append(f"idx={x['idx']:3d} ans={x['ans_letter']} | {q[:95]} || {opts[:85]}")
    out.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", out, "count=", len(lines))
