import json
from pathlib import Path

RAW = Path(r"f:\PDF Maker\temp\gs_lang_raw")
for name in ("gs_pyqs.json", "english_pyqs.json", "hindi_pyqs.json"):
    arr = json.loads((RAW / name).read_text(encoding="utf-8"))
    no_ans = [x["qno"] for x in arr if not x["ans_letter"]]
    no_exp = [x["qno"] for x in arr if not x["explanation"]]
    max_len = max(len(x["question"]) for x in arr)
    print(f"{name:16s} | n={len(arr):3d} | no_ans={no_ans} | no_exp={no_exp} | max_q_len={max_len}")

# Print sample English & Hindi questions to inspect formatting/passages
eng = json.loads((RAW / "english_pyqs.json").read_text(encoding="utf-8"))
print("\n--- SAMPLE ENG (TRE 1, 2, 3) ---")
for i in (0, 5, 10, 20, 25, 32, 33, 40):
    print(f"  [{eng[i]['exam']} Q{eng[i]['qno']}] ans={eng[i]['ans_letter']} | {eng[i]['question'][:110].replace(chr(10),' ')}")

hin = json.loads((RAW / "hindi_pyqs.json").read_text(encoding="utf-8"))
print("\n--- SAMPLE HIN (TRE 1, 2, 3) ---")
for i in (0, 25, 74, 75, 96, 97, 118):
    print(f"  [{hin[i]['exam']} Q{hin[i]['qno']}] ans={hin[i]['ans_letter']} | {hin[i]['question'][:95].replace(chr(10),' ')}")
