"""Fetch BPSC TRE 1.0 (2023) Language Paper-1 (1st Sitting: English Q1-25 & Hindi Q26-100)."""
from __future__ import annotations

import ssl
import urllib.request
from pathlib import Path

RAW = Path(r"f:\PDF Maker\temp\gs_lang_raw")
RAW.mkdir(parents=True, exist_ok=True)
URL = "https://www.utpaper.in/test-series/bpsc-tre-language-and-general-studies-class-1-5/bpsc-tre-1-0-2023-language-paper-1-class-1-5-1st-sitting-previous-year-paper-151/questions"


def main() -> None:
    req = urllib.request.Request(
        URL,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0 Safari/537.36",
            "Accept": "*/*",
        },
    )
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
        data = resp.read()
        (RAW / "ut_tre1_lang_p151.html").write_bytes(data)
        print(f"OK ut_tre1_lang_p151.html | status={resp.status} | bytes={len(data)}")


if __name__ == "__main__":
    main()
