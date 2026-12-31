import json
from pathlib import Path
import pymupdf

qs = json.loads(Path(r"f:\PDF Maker\temp\pyq_raw\all_240_pyqs.json").read_text(encoding="utf-8"))
for sid in (1, 3, 4, 5, 6, 7, 8):
    sub = [q for q in qs if q["subject_id"] == sid]
    print(f"=== SUB {sid} ({len(sub)}) ===")
    for q in sub:
        print(f"  [{q['exam'][-3:]} Q{q['qno']:3d}] {q['question'].replace(chr(10), ' ')[:82]}")

f_reg = pymupdf.Font(fontfile=r"C:\Windows\Fonts\cambria.ttc")
all_txt = "".join(q["question"] + q["explanation"] + " ".join(o for _, o in q["options"]) for q in qs)
bad_ch = sorted({c for c in all_txt if ord(c) > 127 and not f_reg.has_glyph(ord(c))})
print("UNSUPPORTED_IN_CAMBRIA=", bad_ch, [hex(ord(c)) for c in bad_ch])
print("ALL_UNICODE_CHARS=", sorted({(c, hex(ord(c))) for c in all_txt if ord(c) > 127}))
