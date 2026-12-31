"""
Download the 15 annual MP Board Class 12 Question Paper PDFs (2026, 2025, 2024)
for Mathematics, Physics, Chemistry, Hindi, and English from mpboardonline.com,
plus inspect mpboardonline answer section & extract PyMuPDF text/page stats.
"""
from __future__ import annotations

import json
import re
import ssl
import urllib.error
import urllib.request
from pathlib import Path

import pymupdf

PDF_DIR = Path(r"f:\PDF Maker\temp\mpboard_raw\pdfs")
TXT_DIR = Path(r"f:\PDF Maker\temp\mpboard_raw\extracted")
PDF_DIR.mkdir(parents=True, exist_ok=True)
TXT_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36",
    "Referer": "https://www.mpboardonline.com/mp-board-class-12.html",
}

PAPERS = [
    ("Mathematics", "2026", "https://www.mpboardonline.com/papers/mp-board-class-12-mathematics-264427-set-a-2026.html"),
    ("Mathematics", "2025", "https://www.mpboardonline.com/papers/mp-board-class-12-higher-mathematics-202504-set-a-2025.html"),
    ("Mathematics", "2024", "https://www.mpboardonline.com/papers/mp-board-class-12-higher-mathematics-i0770-set-a-2024.html"),

    ("Physics", "2026", "https://www.mpboardonline.com/papers/mp-board-class-12-physics-265307-set-a-2026.html"),
    ("Physics", "2025", "https://www.mpboardonline.com/papers/mp-board-class-12-physics-202535-set-a-2025.html"),
    ("Physics", "2024", "https://www.mpboardonline.com/papers/mp-board-class-12-physics-i0768-set-a-2024.html"),

    ("Chemistry", "2026", "https://www.mpboardonline.com/papers/mp-board-class-12-chemistry-265498-set-a-2026.html"),
    ("Chemistry", "2025", "https://www.mpboardonline.com/papers/mp-board-class-12-chemistry-202543-set-a-2025.html"),
    ("Chemistry", "2024", "https://www.mpboardonline.com/papers/mp-board-class-12-chemistry-i0769-set-b-2024.html"),

    ("Hindi", "2026", "https://www.mpboardonline.com/papers/mp-board-class-12-hindi-263508-set-a-2026.html"),
    ("Hindi", "2025", "https://www.mpboardonline.com/papers/mp-board-class-12-hindi-202538-set-a-2025.html"),
    ("Hindi", "2024", "https://www.mpboardonline.com/papers/mp-board-class-12-hindi-i0751-set-a-2024.html"),

    ("English", "2026", "https://www.mpboardonline.com/papers/mp-board-class-12-english-263697-set-a-2026.html"),
    ("English", "2025", "https://www.mpboardonline.com/papers/mp-board-class-12-english-202518-set-a-2025.html"),
    ("English", "2024", "https://www.mpboardonline.com/papers/mp-board-class-12-english-i0752-set-a-2024.html"),
]


def fetch_bytes(url: str, timeout: int = 30) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ssl.create_default_context()) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:
        print(f"ERR {url}: {e}")
        return 0, b""


def main() -> None:
    report = []
    for subj, yr, page_url in PAPERS:
        st, html_raw = fetch_bytes(page_url)
        html_txt = html_raw.decode("utf-8", errors="ignore")
        # Find exact .pdf link on the page
        m = re.search(r"(https?://www\.mpboardonline\.com/papers/[^\"'<>\s]+\.pdf)", html_txt, flags=re.I)
        if m:
            pdf_url = m.group(1)
        else:
            m2 = re.search(r"([a-zA-Z0-9_-]+\.pdf)", html_txt)
            pdf_url = (
                "https://www.mpboardonline.com/papers/" + m2.group(1)
                if m2
                else page_url[:-5] + ".pdf"
            )

        out_pdf = PDF_DIR / f"{subj}_{yr}.pdf"
        pst, pdf_raw = fetch_bytes(pdf_url, timeout=45)
        if pst == 200 and pdf_raw.startswith(b"%PDF"):
            out_pdf.write_bytes(pdf_raw)
            doc = pymupdf.open(out_pdf)
            pages = len(doc)
            full_txt = "\n--- PAGE BREAK ---\n".join(p.get_text() for p in doc)
            (TXT_DIR / f"{subj}_{yr}.txt").write_text(full_txt, encoding="utf-8")
            nchars = len(full_txt.strip())
            nimgs = sum(len(p.get_images()) for p in doc)
            doc.close()
            print(f"[OK] {subj:12s} {yr} | pages={pages:2d} | chars={nchars:6d} | imgs={nimgs:2d} | size={len(pdf_raw)//1024:4d}KB | {pdf_url}")
            report.append({"subj": subj, "year": yr, "ok": True, "pages": pages, "chars": nchars, "imgs": nimgs, "pdf_url": pdf_url})
        else:
            print(f"[FAIL] {subj:12s} {yr} | html_st={st} | pdf_st={pst} | {pdf_url}")
            report.append({"subj": subj, "year": yr, "ok": False, "pdf_url": pdf_url})

    # Also check mpboardonline answer section
    ast, araw = fetch_bytes("https://www.mpboardonline.com/answer/")
    if ast == 200:
        atxt = araw.decode("utf-8", errors="ignore")
        (Path(r"f:\PDF Maker\temp\mpboard_raw") / "mbo_answers.html").write_text(atxt, encoding="utf-8")
        alinks = [u for u in re.findall(r"href=[\"']([^\"']+)[\"']", atxt) if "12" in u.lower()]
        print(f"\nAnswer page links mentioning 12: {len(alinks)}")
        for u in alinks[:20]:
            print("  ", u)

    (Path(r"f:\PDF Maker\temp\mpboard_raw") / "download_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
