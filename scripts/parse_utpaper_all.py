"""Parse all qa-card items from ut_tre1_qs.html, ut_tre2_qs.html, and ut_tre3_qs.html."""
from __future__ import annotations

import json
import re
from pathlib import Path
from bs4 import BeautifulSoup

RAW = Path(r"f:\PDF Maker\temp\pyq_raw")


def parse_file(fname: str, exam: str) -> list[dict]:
    html_text = (RAW / fname).read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html_text, "html.parser")
    # Try finding qa-card articles/divs
    cards = soup.select(".qa-card")
    if not cards:
        # fallback: find parent of .qa-card__q
        cards = [q.parent for q in soup.select(".qa-card__q")]
    items = []
    for idx, c in enumerate(cards, 1):
        hdr = c.select_one("header")
        hdr_txt = hdr.get_text(" ", strip=True) if hdr else ""
        q_el = c.select_one(".qa-card__q")
        q_txt = q_el.get_text("\n", strip=True) if q_el else ""
        # Check for code/pre inside q_el
        opts = []
        ans_letter = ""
        ans_text = ""
        for li in c.select(".qa-card__options > li"):
            lt_el = li.select_one(".qa-card__letter")
            op_el = li.select_one(".qa-card__opt")
            lt = lt_el.get_text(strip=True) if lt_el else ""
            op = op_el.get_text(" ", strip=True) if op_el else li.get_text(" ", strip=True)
            opts.append((lt, op))
            if "is-correct" in (li.get("class") or []):
                ans_letter = lt
                ans_text = op
        det = c.select_one(".qa-card__answer")
        expl = ""
        if det:
            # Remove <summary> text
            det_copy = BeautifulSoup(str(det), "html.parser")
            for sm in det_copy.select("summary"):
                sm.decompose()
            expl = det_copy.get_text("\n", strip=True)
        items.append({
            "exam": exam,
            "idx": idx,
            "hdr": hdr_txt,
            "question": q_txt,
            "options": opts,
            "ans_letter": ans_letter,
            "ans_text": ans_text,
            "explanation": expl,
        })
    return items


def main() -> None:
    all_data = []
    for fname, exam in (
        ("ut_tre1_qs.html", "TRE 1.0 (Aug 2023)"),
        ("ut_tre2_qs.html", "TRE 2.0 (Dec 2023)"),
        ("ut_tre3_qs.html", "TRE 3.0 (Jul 2024)"),
    ):
        items = parse_file(fname, exam)
        all_data.extend(items)
        print(f"{exam:20s} -> total cards={len(items)} | sample headers:")
        for it in items[:3]:
            print("   FIRST:", it["idx"], "|", it["hdr"][:50], "|", it["question"][:60].replace("\n", " "))
        # Print transitions around Q30, Q40, Q70, Q71
        for k in (30, 31, 40, 41, 70, 71, 80, len(items)):
            if 1 <= k <= len(items):
                it = items[k - 1]
                print(f"   @{k:3d}: hdr={it['hdr'][:35]} | {it['question'][:70].replace(chr(10), ' ')}")
    (RAW / "parsed_ut_all.json").write_text(json.dumps(all_data, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
