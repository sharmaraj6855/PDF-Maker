import json
import re
from pathlib import Path
import pymupdf

raw = Path(r"f:\PDF Maker\temp\pyq_raw")

for fname in ("ut_tre1_qs.html", "ut_tre2_qs.html", "ut_tre3_qs.html"):
    s = (raw / fname).read_text(encoding="utf-8", errors="ignore")
    idx = s.find("More than one of the above")
    print("=" * 70)
    print("FILE:", fname, "first hit at:", idx)
    print(s[max(0, idx - 900) : idx + 500])

print("=" * 70)
d1 = pymupdf.open(str(raw / "oy_tre1_key.pdf"))
print("TRE1 OFFICIAL KEY PDF PAGES:", len(d1))
print(d1[0].get_text()[:2000])
