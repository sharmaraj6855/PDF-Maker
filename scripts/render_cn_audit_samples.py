# -*- coding: utf-8 -*-
"""Render sample Slide PDF & A4 Notes PDF pages into temp/_audit_cn for visual inspection."""

import os
import fitz

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "temp", "_audit_cn")
CN = os.path.join(ROOT, "output", "Computer_Network")
os.makedirs(OUT, exist_ok=True)

SAMPLES = [
    (os.path.join(CN, "Lecture", "Slides_PDF", "MOD-01 - Introduction - Slides.pdf"), [0, 7, 11], "m1"),
    (os.path.join(CN, "Lecture", "Slides_PDF", "MOD-05 - Network Layer - Slides.pdf"), [0, 4, 8, 9], "m5"),
    (os.path.join(CN, "Lecture", "Slides_PDF", "MOD-07 - Application Layer - Slides.pdf"), [0, 4], "m7"),
    (os.path.join(CN, "Practical", "Slides_PDF", "PRAC-01 - LAN Cables & Crimping - Slides.pdf"), [0, 3], "p1"),
    (os.path.join(CN, "Practical", "Slides_PDF", "PRAC-09 - OSPF Link State Routing - Slides.pdf"), [0, 3, 4], "p9"),
    (os.path.join(CN, "Practical", "Slides_PDF", "PRAC-11 - DHCP & DNS Lab - Slides.pdf"), [0, 2], "p11"),
    (os.path.join(CN, "Lecture", "PDFs", "MOD-05 - Network Layer Notes.pdf"), [0], "m5_notes"),
]

rendered = []
for pdf_path, pages, tag in SAMPLES:
    doc = fitz.open(pdf_path)
    for pg in pages:
        if pg < len(doc):
            pix = doc[pg].get_pixmap(dpi=130)
            out_png = os.path.join(OUT, f"{tag}_s{pg+1}.png")
            pix.save(out_png)
            rendered.append(out_png)
    doc.close()

print(f"Rendered {len(rendered)} audit PNGs into {OUT}")
