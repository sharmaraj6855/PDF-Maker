"""Reconcile all 240 CS questions (TRE 1.0, TRE 2.0, TRE 3.0) with Official Final Answer Keys."""
from __future__ import annotations

import json
import re
from pathlib import Path
import pymupdf

RAW = Path(r"f:\PDF Maker\temp\pyq_raw")
data = json.loads((RAW / "parsed_ut_all.json").read_text(encoding="utf-8"))

# Official TRE 2.0 Series-A Final Answer Key collected from BPSC Final Key (Advt 27/2023, 15.12.2023)
TRE2_OFFICIAL_KEY_A = {
    71: "A", 72: "B", 73: "A", 74: "A", 75: "A", 76: "D", 77: "C", 78: "A", 79: "B", 80: "B",
    81: "C", 82: "C", 83: "B", 84: "C", 85: "B", 86: "C", 87: "C", 88: "C", 89: "B", 90: "A",
    91: "A", 92: "A", 93: "B", 94: "D", 95: "B", 96: "A", 97: "A", 98: "B", 99: "D", 100: "B",
    101: "B", 102: "B", 103: "A", 104: "DELETE", 105: "E", 106: "B", 107: "C", 108: "C", 109: "C", 110: "B",
    111: "A", 112: "A", 113: "A", 114: "B", 115: "C", 116: "C", 117: "A", 118: "D", 119: "B", 120: "A",
    121: "A", 122: "B", 123: "B", 124: "B", 125: "A", 126: "C", 127: "A", 128: "B", 129: "B", 130: "B",
    131: "A", 132: "C", 133: "B", 134: "C", 135: "B", 136: "A", 137: "C", 138: "C", 139: "C", 140: "B",
    141: "A", 142: "B", 143: "C", 144: "A", 145: "A", 146: "B", 147: "C", 148: "A", 149: "C", 150: "B",
}

tre2 = [it for it in data if it["exam"] == "TRE 2.0 (Dec 2023)" and it["idx"] >= 71]
print("TRE 2.0 MISMATCHES (UT vs Official Series-A Key):")
for it in tre2:
    q = it["idx"]
    off = TRE2_OFFICIAL_KEY_A[q]
    if it["ans_letter"] != off:
        print(f"  Q{q}: UT={it['ans_letter']} vs OFF={off} | {it['question'][:85]} | opts={it['options'][:4]}")

# Print official Q106 (cout in C++ = character output B!)
print("\nTRE2 Q106:", [x for x in tre2 if x["idx"] == 106][0]["options"])
