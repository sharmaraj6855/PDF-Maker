"""Inspect downloaded mpboardonline answer HTMLs and check mpboardhub/questionpaper links."""
from __future__ import annotations

import re
import ssl
import urllib.request
from pathlib import Path

ANS_DIR = Path(r"f:\PDF Maker\temp\mpboard_raw\answers")


def main() -> None:
    for p in sorted(ANS_DIR.glob("*.html")):
        txt = p.read_text(encoding="utf-8", errors="ignore")
        links = sorted(set(re.findall(r"href=[\"']([^\"']+)[\"']", txt)))
        rel = [
            u for u in links
            if any(k in u.lower() for k in ("2024", "2025", "2026", "ans", ".pdf"))
            and "mpboardonline" in u.lower() or u.endswith(".html") or u.endswith(".pdf")
        ]
        print(f"=== {p.name} ({len(rel)} relevant links) ===")
        for u in rel[:20]:
            print("  ", u)


if __name__ == "__main__":
    main()
