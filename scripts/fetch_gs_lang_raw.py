"""
Fetch UTpaper sitemaps & question HTMLs (TRE 1/2/3 CS papers + TRE 1 Language Paper)
and official TRE 1 key / TRE 2 booklet PDF into temp/gs_lang_raw/.
"""
from __future__ import annotations

import re
import ssl
import urllib.error
import urllib.request
from pathlib import Path

RAW = Path(r"f:\PDF Maker\temp\gs_lang_raw")
RAW.mkdir(parents=True, exist_ok=True)
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36",
    "Accept": "*/*",
}


def fetch(url: str, timeout: int = 30) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers=HEADERS)
    ctx = ssl.create_default_context()
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:
        print(f"ERR {url}: {e}")
        return 0, b""


def main() -> None:
    targets = [
        ("utpaper_sitemap.xml", "https://www.utpaper.in/sitemap.xml"),
        ("ut_tre1_qs.html", "https://www.utpaper.in/test-series/bpsc-tre-computer-science-class-11-12/bpsc-tre-1-0-2023-computer-science-class-11-12-previous-year-paper-26/questions"),
        ("ut_tre2_qs.html", "https://www.utpaper.in/test-series/bpsc-tre-computer-science-class-11-12/bpsc-tre-2-0-2023-computer-science-class-11-12-previous-year-paper-25/questions"),
        ("ut_tre3_qs.html", "https://www.utpaper.in/test-series/bpsc-tre-computer-science-class-11-12/bpsc-tre-3-0-2024-computer-science-class-11-12-previous-year-paper-27/questions"),
        ("oy_tre1_key.pdf", "https://www.oldyearpaper.com/portal/answerkey/Answerkey_Computerscience.pdf"),
        ("oy_tre2_15122023.pdf", "https://www.oldyearpaper.com/portal/computerscience_15122023_class11to12.pdf"),
    ]
    for fn, url in targets:
        st, raw = fetch(url)
        print(f"FETCH {fn:24s} | status={st} | bytes={len(raw)}")
        if st == 200 and raw:
            (RAW / fn).write_bytes(raw)

    sm = (RAW / "utpaper_sitemap.xml").read_text(encoding="utf-8", errors="ignore")
    locs = re.findall(r"<loc>(https?://[^<]+)</loc>", sm)
    lang_urls = [u for u in locs if "bpsc" in u.lower() and "language" in u.lower() and "question" in u.lower()]
    if not lang_urls:
        lang_urls = [u for u in locs if "bpsc" in u.lower() and "language" in u.lower()]
    print("LANG_URLS=", len(lang_urls))
    for i, u in enumerate(lang_urls[:10], 1):
        print(f"  [{i}] {u}")
    # Auto-fetch first 2 qualifying language /questions URLs if found
    q_lang = [u for u in locs if "bpsc" in u.lower() and "language" in u.lower() and u.endswith("/questions")]
    for i, u in enumerate(q_lang[:2], 1):
        st, raw = fetch(u)
        print(f"FETCH ut_tre1_lang_{i}.html | status={st} | bytes={len(raw)} | {u}")
        if st == 200 and raw:
            (RAW / f"ut_tre1_lang_{i}.html").write_bytes(raw)


if __name__ == "__main__":
    main()
