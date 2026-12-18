# -*- coding: utf-8 -*-
"""Render sample PDF pages across CN, OS, DBMS & DS for final visual inspection."""

import os
import pymupdf as fitz

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "temp", "_audit_all4")
os.makedirs(OUT, exist_ok=True)

SAMPLES = [
    (os.path.join(ROOT, "output", "Computer_Network", "Lecture", "Slides_PDF", "MOD-01 - Introduction - Slides.pdf"), [0, 26, 28], "cn_m1"),
    (os.path.join(ROOT, "output", "Computer_Network", "Lecture", "Slides_PDF", "MOD-04 - Medium Access Sub Layer - Slides.pdf"), [12], "cn_m4"),
    (os.path.join(ROOT, "output", "Operating_System", "Lecture", "Slides_PDF", "MOD-02 - Processes and Threads Management - Slides.pdf"), [0, 4], "os_m2"),
    (os.path.join(ROOT, "output", "Operating_System", "Lecture", "Slides_PDF", "MOD-07 - Disk Management - Slides.pdf"), [4, 6], "os_m7"),
    (os.path.join(ROOT, "output", "DBMS", "Lecture", "Slides_PDF", "MOD-06 - Normalization - Slides.pdf"), [17], "dbms_m6"),
    (os.path.join(ROOT, "output", "DS", "Lecture", "Slides_PDF", "MOD-08 - Symbol Table and Hashing - Slides.pdf"), [0, 2], "ds_m8"),
]

rendered = []
for pdf_path, pages, tag in SAMPLES:
    doc = fitz.open(pdf_path)
    for pg in pages:
        if pg < len(doc):
            p = os.path.join(OUT, f"{tag}_s{pg+1}.png")
            doc[pg].get_pixmap(dpi=130).save(p)
            rendered.append(p)
    doc.close()

print(f"Rendered {len(rendered)} sample visual check PNGs -> {OUT}")
