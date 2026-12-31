import json
from pathlib import Path
import pymupdf

data = json.loads(Path(r"f:\PDF Maker\temp\pyq_raw\parsed_ut_all.json").read_text(encoding="utf-8"))
for it in data:
    if it["exam"].startswith("TRE 1") and it["idx"] in (75, 90, 102):
        print(f"UT idx={it['idx']} | ans={it['ans_letter']} | Q={it['question']}")
        print("  OPTS:", it["options"])
        print("  EXPL:", it["explanation"][:220])

d1 = pymupdf.open(r"f:\PDF Maker\temp\pyq_raw\oy_tre1_26082023.pdf")
for pi, p in enumerate(d1, 1):
    txt = p.get_text()
    if "91." in txt and "Boolean expression" in txt:
        print("Q91 PDF PAGE:", pi, "IMAGES:", len(p.get_images()), "DRAWINGS:", len(p.get_drawings()))
        out = Path(r"f:\PDF Maker\temp\pyq_raw\tre1_q91_page.png")
        p.get_pixmap(dpi=150).save(str(out))
        print("Saved:", out)

# Also check if any questions in TRE 2 or TRE 3 mention code formatting issues or missing answers
for ex in ("TRE 2.0 (Dec 2023)", "TRE 3.0 (Jul 2024)"):
    sub = [it for it in data if it["exam"] == ex and it["idx"] >= (71 if "2.0" in ex else 69)]
    print(ex, "len=", len(sub), "min_q=", min(len(x["question"]) for x in sub), "optD_count=", sum(1 for x in sub if x["ans_letter"]=="D"), "optE_count=", sum(1 for x in sub if x["ans_letter"]=="E"))
