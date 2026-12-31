"""
Fetch publicly accessible BPSC TRE 1.0, TRE 2.0, and TRE 3.0 Computer Science
question pages / sitemaps cleanly using standard HTTP GET (no auth/CAPTCHA bypass).
"""
from __future__ import annotations

import json
import os
import re
import ssl
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

OUT_DIR = Path(r"f:\PDF Maker\temp\pyq_raw")
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}


def fetch(url: str, timeout: int = 20) -> tuple[int, str, bytes]:
    req = urllib.request.Request(url, headers=HEADERS)
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            return resp.status, resp.geturl(), resp.read()
    except urllib.error.HTTPError as e:
        return e.code, url, b""
    except Exception as e:
        print(f"ERR {url}: {e}")
        return 0, url, b""


def main() -> None:
    seeds = [
        ("utpaper_home", "https://utpaper.in/"),
        ("utpaper_sitemap", "https://utpaper.in/sitemap.xml"),
        ("utpaper_tre1", "https://utpaper.in/bpsc-tre-1-0-2023-computer-science-class-11-12-previous-year-paper"),
        ("utpaper_tre2", "https://utpaper.in/bpsc-tre-2-0-computer-science-question-paper-class-11-12"),
        ("utpaper_tre3", "https://utpaper.in/bpsc-tre-3-0-2024-computer-science-class-11-12-previous-year-paper"),
        ("drishti_tre3", "https://www.drishtiteachingexams.com/bpsc-tre-3-0"),
        ("drishti_sitemap", "https://www.drishtiteachingexams.com/sitemap.xml"),
        ("oldyear_sitemap", "https://www.oldyearpaper.com/sitemap.xml"),
        ("bpsc_main", "https://bpsc.bihar.gov.in/"),
    ]
    found_urls: dict[str, list[str]] = {}
    for name, url in seeds:
        st, final_url, raw = fetch(url)
        txt = raw.decode("utf-8", errors="ignore")
        print(f"SEED {name:16s} | status={st} | len={len(raw)} | final={final_url}")
        if st == 200 and raw:
            (OUT_DIR / f"{name}.txt").write_text(txt, encoding="utf-8")
            urls = sorted(set(re.findall(r"https?://[^\s\"'<>]+", txt)))
            bpsc_links = [
                u for u in urls
                if any(k in u.lower() for k in ("bpsc", "tre", "computer", "pgt", "cs", "11-12"))
            ]
            found_urls[name] = bpsc_links[:120]
            print(f"   -> matching BPSC/CS URLs: {len(bpsc_links)}")
            for u in bpsc_links[:15]:
                print("      ", u)
    (OUT_DIR / "discovered_urls.json").write_text(json.dumps(found_urls, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
