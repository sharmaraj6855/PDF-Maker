# -*- coding: utf-8 -*-
"""Comprehensive OOXML, typography, single-line & asset audit for SECE2240 Computer Networks."""

import glob
import os
import sys
import zipfile
import xml.etree.ElementTree as ET
from pptx import Presentation

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CN_DIR = os.path.join(ROOT, "output", "Computer_Network")
PRE_ONLY = "--pre" in sys.argv


def check_pptx(path: str):
    prs = Presentation(path)
    issues = []
    name = os.path.basename(path)
    n_slides = len(prs.slides)

    # Check raw XML fonts, table borders
    with zipfile.ZipFile(path, "r") as z:
        for zname in z.namelist():
            if zname.startswith("ppt/slides/slide") and zname.endswith(".xml"):
                xml_data = z.read(zname).decode("utf-8", errors="ignore")
                root = ET.fromstring(xml_data)
                for elem in root.iter():
                    tag = elem.tag.split("}")[-1]
                    if tag in ("latin", "ea", "cs"):
                        tf = elem.attrib.get("typeface", "")
                        if tf and tf != "Cambria":
                            issues.append(f"non_cambria({tf}) in {zname}")
                for tbl in root.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}tbl"):
                    tcs = list(tbl.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}tc"))
                    for tc in tcs[:4]:
                        tcPr = tc.find("{http://schemas.openxmlformats.org/drawingml/2006/main}tcPr")
                        if tcPr is None:
                            issues.append(f"tbl_nobdr in {zname}")
                            break

    for idx, slide in enumerate(prs.slides, 1):
        # Notes check
        has_notes = False
        if slide.has_notes_slide:
            txt = (slide.notes_slide.notes_text_frame.text or "").strip()
            if txt:
                has_notes = True
        if not has_notes:
            issues.append(f"missing_notes s{idx}")

        # Text & bounds check
        for shape in slide.shapes:
            if not shape.has_text_frame:
                continue
            full_txt = (shape.text_frame.text or "").strip()
            if "\x60" in full_txt:
                issues.append(f"backtick s{idx}: {full_txt[:40]}")
            for ch in ("\u2713", "\u2717", "\u2208"):
                if ch in full_txt:
                    issues.append(f"bad_sym({repr(ch)}) s{idx}: {full_txt[:40]}")

            top_in = shape.top / 914400.0
            left_in = shape.left / 914400.0
            w_in = shape.width / 914400.0
            h_in = shape.height / 914400.0
            if idx > 1 and idx < n_slides and 0.40 <= top_in <= 0.65 and w_in >= 9.0:
                if len(full_txt) > 54:
                    issues.append(f"long_title({len(full_txt)}) s{idx}: {full_txt}")

            if idx == 1:
                lines = [l.strip() for l in full_txt.splitlines() if l.strip()]
                for l in lines:
                    if ("MODULE " in l or "PRACTICAL " in l) and len(l) > 45:
                        issues.append(f"cover_pill({len(l)}): {l}")
                    if w_in >= 5.0 and len(l) > 76 and "SECE2240" not in l and "Mr. Rajkumar" not in l and "School of Engineering" not in l and ":" not in l[:20]:
                        # approximate check on subtitle length
                        if any(p.font.size and int(p.font.size.pt) in (13, 14, 15, 16) for p in shape.text_frame.paragraphs if l in p.text):
                            issues.append(f"cover_sub({len(l)}): {l}")

            # Split / col heading width heuristic
            for p in shape.text_frame.paragraphs:
                ptxt = p.text.strip()
                if not ptxt:
                    continue
                fs = p.font.size.pt if p.font.size else None
                if fs and fs >= 17 and w_in <= 4.1 and len(ptxt) > 25 and idx > 1 and idx < n_slides:
                    issues.append(f"col3_sub_wrap({len(ptxt)} @{fs}pt w={w_in:.2f}) s{idx}: {ptxt}")
                elif fs and fs >= 18.5 and 5.0 <= w_in <= 6.1 and len(ptxt) > 36 and idx > 1 and idx < n_slides:
                    issues.append(f"split_sub_wrap({len(ptxt)} @{fs}pt w={w_in:.2f}) s{idx}: {ptxt}")

    return n_slides, issues


def main():
    lec_pptx = sorted(glob.glob(os.path.join(CN_DIR, "Lecture", "Slides", "*.pptx")))
    prac_pptx = sorted(glob.glob(os.path.join(CN_DIR, "Practical", "Slides", "*.pptx")))
    all_pptx = lec_pptx + prac_pptx
    total_slides = 0
    total_errs = 0

    print(f"Found {len(lec_pptx)} Lecture PPTXs + {len(prac_pptx)} Practical PPTXs = {len(all_pptx)} total.")
    for p in all_pptx:
        n_sl, iss = check_pptx(p)
        total_slides += n_sl
        total_errs += len(iss)
        status = "OK" if not iss else f"ERR({len(iss)})"
        print(f"  [{status}] {os.path.basename(p)} ({n_sl} slides)")
        for it in iss:
            print(f"      -> {it}")

    if not PRE_ONLY:
        lec_spdf = sorted(glob.glob(os.path.join(CN_DIR, "Lecture", "Slides_PDF", "*.pdf")))
        prac_spdf = sorted(glob.glob(os.path.join(CN_DIR, "Practical", "Slides_PDF", "*.pdf")))
        lec_npdf = sorted(glob.glob(os.path.join(CN_DIR, "Lecture", "PDFs", "*.pdf")))
        print(f"PDF Counts: Lecture Slides_PDF={len(lec_spdf)}, Practical Slides_PDF={len(prac_spdf)}, Lecture Notes PDFs={len(lec_npdf)}")
        for pdf in lec_spdf + prac_spdf + lec_npdf:
            if not os.path.exists(pdf) or os.path.getsize(pdf) < 5000:
                print(f"  [PDF_ERR] Small/missing: {pdf}")
                total_errs += 1
        if len(lec_spdf) != len(lec_pptx) or len(prac_spdf) != len(prac_pptx) or len(lec_npdf) != len(lec_pptx):
            print("  [COUNT_ERR] PDF count mismatch against PPTX count!")
            total_errs += 1

    print(f"SUMMARY: decks={len(all_pptx)} slides={total_slides} errors={total_errs}")
    sys.exit(0 if total_errs == 0 else 1)


if __name__ == "__main__":
    main()
