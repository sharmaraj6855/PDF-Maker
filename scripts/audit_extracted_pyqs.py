import json
import re
from pathlib import Path
import pymupdf

RAW = Path(r"f:\PDF Maker\temp\pyq_raw")
data = json.loads((RAW / "parsed_ut_all.json").read_text(encoding="utf-8"))

by_exam = {}
for it in data:
    by_exam.setdefault(it["exam"], []).append(it)

for ex, items in by_exam.items():
    print("=" * 70)
    print(ex, "count=", len(items))
    for k in range(len(items)):
        m = re.match(r"Q(\d+)\b", items[k]["hdr"])
        qno = int(m.group(1)) if m else items[k]["idx"]
        items[k]["qno"] = qno
    # Check transitions 38..44 and 67..73
    for it in items:
        if (it["qno"] in range(38, 45)) or (it["qno"] in range(67, 74)):
            print(f"  Q{it['qno']:3d}: ans={it['ans_letter']} | {it['question'][:85].replace(chr(10),' ')}")

print("=" * 70)
# Inspect oy_tre1_key.pdf all pages for Q41..120 Series-A
d_k1 = pymupdf.open(str(RAW / "oy_tre1_key.pdf"))
print("TRE1 KEY PAGES:", len(d_k1))
for pi, p in enumerate(d_k1, 1):
    print(f"--- KEY PAGE {pi} ---")
    print(p.get_text())

print("=" * 70)
# Check oy_tre1_26082023.pdf around Q91 and Q120
d1 = pymupdf.open(str(RAW / "oy_tre1_26082023.pdf"))
t1 = "\n".join(p.get_text() for p in d1)
for q in ("91.", "118.", "119.", "120."):
    idx = t1.find("\n" + q)
    print(f"TRE1 PDF '{q}' at {idx}:", repr(t1[idx:idx+260]) if idx >= 0 else "NOT FOUND")
