"""Fetch mpboardonline Class 12 hub & filter all 2023-2026 PDF/HTML paper links for Maths, Physics, Chemistry, Hindi, English."""
from __future__ import annotations

import json
import re
import ssl
import urllib.request
from pathlib import Path

OUT_DIR = Path(r"f:\PDF Maker\temp\mpboard_raw")
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"}


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=25, context=ssl.create_default_context()) as r:
            return r.read().decode("utf-8", errors="ignore")
    except Exception as e:
        print(f"ERR {url}: {e}")
        return ""


def main() -> None:
    c12_html = fetch("https://www.mpboardonline.com/mp-board-class-12.html")
    (OUT_DIR / "mbo_class12.html").write_text(c12_html, encoding="utf-8")

    # Combine links from mbo_home.html and mbo_class12.html
    mbo_home = (OUT_DIR / "mbo_home.html").read_text(encoding="utf-8", errors="ignore")
    all_links = sorted(set(
        re.findall(r"https?://www\.mpboardonline\.com/papers/mp-board-class-12[^\"'<>\s]+", c12_html + "\n" + mbo_home)
        + ["https://www.mpboardonline.com" + p for p in re.findall(r"(/papers/mp-board-class-12[^\"'<>\s]+)", c12_html + "\n" + mbo_home)]
    ))
    print(f"Total mpboardonline Class 12 paper links: {len(all_links)}")

    subs = {
        "Mathematics": ("math", "mathematics"),
        "Physics": ("physics",),
        "Chemistry": ("chemistry",),
        "Hindi": ("hindi",),
        "English": ("english",),
    }
    years = ("2026", "2025", "2024", "2023")
    matrix: dict[str, dict[str, list[str]]] = {s: {y: [] for y in years} for s in subs}

    for u in all_links:
        ul = u.lower()
        for sname, kws in subs.items():
            if any(k in ul for k in kws):
                for y in years:
                    if y in ul:
                        matrix[sname][y].append(u)

    for sname, ymap in matrix.items():
        print(f"\n=== {sname} ===")
        for y in years:
            print(f"  {y}: {len(ymap[y])} links -> {ymap[y][:4]}")

    (OUT_DIR / "mbo_class12_matrix.json").write_text(json.dumps(matrix, indent=2), encoding="utf-8")

    # Also check one sample paper page from Physics 2025 or 2024 to see if PDF or direct questions exist
    sample = ""
    for y in ("2026", "2025", "2024"):
        if matrix["Physics"][y]:
            sample = matrix["Physics"][y][0]
            break
    if sample:
        print(f"\n=== Fetching sample paper page: {sample} ===")
        sp = fetch(sample)
        (OUT_DIR / "sample_paper_page.html").write_text(sp, encoding="utf-8")
        pdfs = sorted(set(re.findall(r"https?://[^\s\"'<>]+\.pdf", sp, flags=re.I) + re.findall(r"href=[\"']([^\"']+\.pdf[^\"']*)[\"']", sp, flags=re.I)))
        print("PDF links inside page:", pdfs[:10])
        # Check answer key links too
        ans_links = sorted(set(re.findall(r"href=[\"']([^\"']*answer[^\"']*)[\"']", sp, flags=re.I)))
        print("Answer links:", ans_links[:10])


if __name__ == "__main__":
    main()
