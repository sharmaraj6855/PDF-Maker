"""
Download the exact public BPSC TRE 1.0, 2.0, and 3.0 Computer Science pages & PDFs
discovered in sitemaps into temp/pyq_raw/.
"""
from __future__ import annotations

import ssl
import urllib.error
import urllib.request
from pathlib import Path

OUT_DIR = Path(r"f:\PDF Maker\temp\pyq_raw")
OUT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "*/*",
}

TARGETS = [
    ("ut_tre1_paper.html", "https://www.utpaper.in/competitive-exams/bpsc-tre/bpsc-tre-1-0-computer-science-question-paper-class-11-12-30"),
    ("ut_tre2_paper.html", "https://www.utpaper.in/competitive-exams/bpsc-tre/bpsc-tre-2-0-computer-science-question-paper-class-11-12-60"),
    ("ut_tre3_paper.html", "https://www.utpaper.in/competitive-exams/bpsc-tre/bpsc-tre-3-0-computer-science-question-paper-class-11-12-89"),
    ("ut_tre1_qs.html", "https://www.utpaper.in/test-series/bpsc-tre-computer-science-class-11-12/bpsc-tre-1-0-2023-computer-science-class-11-12-previous-year-paper-26/questions"),
    ("ut_tre2_qs.html", "https://www.utpaper.in/test-series/bpsc-tre-computer-science-class-11-12/bpsc-tre-2-0-2023-computer-science-class-11-12-previous-year-paper-25/questions"),
    ("ut_tre3_qs.html", "https://www.utpaper.in/test-series/bpsc-tre-computer-science-class-11-12/bpsc-tre-3-0-2024-computer-science-class-11-12-previous-year-paper-27/questions"),
    ("oy_tre1_26082023.pdf", "https://www.oldyearpaper.com/portal/computer_science_26082023_11and12.pdf"),
    ("oy_tre1_key.pdf", "https://www.oldyearpaper.com/portal/answerkey/Answerkey_Computerscience.pdf"),
    ("oy_tre2_15122023.pdf", "https://www.oldyearpaper.com/portal/computerscience_15122023_class11to12.pdf"),
]


def main() -> None:
    ctx = ssl.create_default_context()
    for fname, url in TARGETS:
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
                data = resp.read()
                (OUT_DIR / fname).write_bytes(data)
                print(f"OK {fname:24s} | status={resp.status} | bytes={len(data)}")
        except urllib.error.HTTPError as e:
            print(f"HTTP {e.code} {fname:20s} | {url}")
        except Exception as e:
            print(f"ERR {fname:22s} | {e}")


if __name__ == "__main__":
    main()
