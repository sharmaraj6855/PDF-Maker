import json
import re
from pathlib import Path

RAW = Path(r"f:\PDF Maker\temp\pyq_raw")
data = json.loads((RAW / "parsed_ut_all.json").read_text(encoding="utf-8"))

for ex in ("TRE 1.0 (Aug 2023)", "TRE 2.0 (Dec 2023)", "TRE 3.0 (Jul 2024)"):
    sub = [it for it in data if it["exam"] == ex and it["idx"] >= (41 if "1.0" in ex else (71 if "2.0" in ex else 69))]
    notes = [(it["idx"], it["ans_letter"], it["explanation"][-120:].replace("\n", " ")) for it in sub if "source answer key" in it["explanation"].lower()]
    print(f"{ex:20s} | count={len(sub)} | notes={len(notes)}")
    for n in notes:
        print("  NOTE:", n)

# Print TRE2 Q71..Q85 from ut_tre2 + explain why D=0, E=0
tre2 = [it for it in data if it["exam"] == "TRE 2.0 (Dec 2023)" and it["idx"] >= 71]
print("\n=== TRE 2.0 ANSWERS SUMMARY (80 Qs) ===")
from collections import Counter
print("Option counts:", Counter(x["ans_letter"] for x in tre2))
print("TRE2 Q71..80:", [(x["idx"], x["ans_letter"], x["ans_text"][:22]) for x in tre2[:10]])

# Print TRE3 option counts
tre3 = [it for it in data if it["exam"] == "TRE 3.0 (Jul 2024)" and it["idx"] >= 69]
print("\n=== TRE 3.0 ANSWERS SUMMARY (80 Qs) ===")
print("Option counts:", Counter(x["ans_letter"] for x in tre3))

# Also check bpsc_main.txt for any archived/answer-key links
txt = (RAW / "bpsc_main.txt").read_text(encoding="utf-8", errors="ignore")
print("\nBPSC_MAIN LINKS matching key/advt:")
for u in sorted(set(re.findall(r"https?://[^\s\"'<>]+", txt))):
    if any(k in u.lower() for k in ("key", "22-2024", "27-2023", "26-2023", "computer")):
        print(" ", u)
