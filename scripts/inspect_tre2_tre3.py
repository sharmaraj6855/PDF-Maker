import json
from pathlib import Path
import pymupdf

data = json.loads(Path(r"f:\PDF Maker\temp\pyq_raw\parsed_ut_all.json").read_text(encoding="utf-8"))

# Check fig_refs and code/image questions across all 3 sets
for ex, rng in (("TRE 1.0 (Aug 2023)", range(41, 120)), ("TRE 2.0 (Dec 2023)", range(71, 151)), ("TRE 3.0 (Jul 2024)", range(69, 149))):
    sub = [it for it in data if it["exam"] == ex and it["idx"] in rng]
    print("=" * 65)
    print(ex, "len=", len(sub), "D=", sum(1 for x in sub if x["ans_letter"]=="D"), "E=", sum(1 for x in sub if x["ans_letter"]=="E"))
    for x in sub[:6]:
        print(" ", x["idx"], x["ans_letter"], x["question"].replace("\n", " ")[:85])
    # Check any fig refs or shortest questions
    print("  SHORTEST:")
    for x in sorted(sub, key=lambda z: len(z["question"]))[:4]:
        print("   ", x["idx"], len(x["question"]), x["question"].replace("\n", " "), "| opts:", x["options"][:3])

# Check TRE1 PDF around Q91..95
d1 = pymupdf.open(r"f:\PDF Maker\temp\pyq_raw\oy_tre1_26082023.pdf")
for pi in range(31, 36):
    txt = d1[pi].get_text()
    if "92." in txt or "93." in txt:
        print(f"--- TRE1 PDF P{pi+1} ---")
        print(txt[:1000])

# Check TRE2 PDF around Q71..76
d2 = pymupdf.open(r"f:\PDF Maker\temp\pyq_raw\oy_tre2_15122023.pdf")
for pi, p in enumerate(d2, 1):
    txt = p.get_text()
    if "\n71." in txt or "\n72." in txt:
        print(f"--- TRE2 PDF P{pi} ---")
        print(txt[:1000])
        break
