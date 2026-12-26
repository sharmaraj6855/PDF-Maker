# -*- coding: utf-8 -*-
"""Unified OOXML, typography, single-line & PDF audit across CN, OS, DBMS & DS."""

import glob
import os
import sys
import zipfile
import xml.etree.ElementTree as ET
from pptx import Presentation

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def check_pptx(path: str):
    prs = Presentation(path)
    issues = []
    n_slides = len(prs.slides)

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
                        if tc.find("{http://schemas.openxmlformats.org/drawingml/2006/main}tcPr") is None:
                            issues.append(f"tbl_nobdr in {zname}")
                            break

    for idx, slide in enumerate(prs.slides, 1):
        has_notes = False
        if slide.has_notes_slide:
            if (slide.notes_slide.notes_text_frame.text or "").strip():
                has_notes = True
        if not has_notes:
            issues.append(f"missing_notes s{idx}")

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
            w_in = shape.width / 914400.0
            if 1 < idx < n_slides and 0.40 <= top_in <= 0.65 and w_in >= 9.0:
                if len(full_txt) > 54:
                    issues.append(f"long_title({len(full_txt)}) s{idx}: {full_txt}")

            if idx == 1:
                for l in [x.strip() for x in full_txt.splitlines() if x.strip()]:
                    if ("MODULE " in l or "PRACTICAL " in l) and len(l) > 45:
                        issues.append(f"cover_pill({len(l)}): {l}")

            for p in shape.text_frame.paragraphs:
                ptxt = p.text.strip()
                if not ptxt or not (1 < idx < n_slides):
                    continue
                fs = p.font.size.pt if p.font.size else None
                if fs and fs >= 17 and w_in <= 4.1 and len(ptxt) > 25:
                    issues.append(f"col3_sub_wrap({len(ptxt)} @{fs}pt) s{idx}: {ptxt}")
                elif fs and fs >= 18.5 and 5.0 <= w_in <= 6.1 and len(ptxt) > 36:
                    issues.append(f"split_sub_wrap({len(ptxt)} @{fs}pt) s{idx}: {ptxt}")

    return n_slides, issues


def audit_subject(subj: str, check_pdfs: bool = False):
    sdir = os.path.join(ROOT, "output", subj)
    lec_pptx = sorted(p for p in glob.glob(os.path.join(sdir, "Lecture", "Slides", "*.pptx")) if not os.path.basename(p).startswith("~$"))
    prac_pptx = sorted(p for p in glob.glob(os.path.join(sdir, "Practical", "Slides", "*.pptx")) if not os.path.basename(p).startswith("~$"))
    all_pptx = lec_pptx + prac_pptx
    tot_sl = tot_err = 0
    print(f"=== {subj}: {len(lec_pptx)} Lecture + {len(prac_pptx)} Practical = {len(all_pptx)} PPTXs ===")
    for p in all_pptx:
        n_sl, iss = check_pptx(p)
        tot_sl += n_sl
        tot_err += len(iss)
        if iss:
            print(f"  [ERR({len(iss)})] {os.path.basename(p)} ({n_sl} sl)")
            for it in iss[:6]:
                print(f"      -> {it}")
        else:
            print(f"  [OK] {os.path.basename(p)} ({n_sl} sl)")

    if check_pdfs:
        lsp = glob.glob(os.path.join(sdir, "Lecture", "Slides_PDF", "*.pdf"))
        psp = glob.glob(os.path.join(sdir, "Practical", "Slides_PDF", "*.pdf"))
        lnp = glob.glob(os.path.join(sdir, "Lecture", "PDFs", "*.pdf"))
        print(f"  PDFs: Lec Slides_PDF={len(lsp)}/{len(lec_pptx)}, Prac Slides_PDF={len(psp)}/{len(prac_pptx)}, Notes={len(lnp)}/{len(lec_pptx)}")
        if len(lsp) != len(lec_pptx) or len(psp) != len(prac_pptx) or len(lnp) != len(lec_pptx):
            tot_err += 1
            print("  [PDF_COUNT_ERR]")
    print(f"-> {subj} SUMMARY: decks={len(all_pptx)} slides={tot_sl} errors={tot_err}\n")
    return tot_err


if __name__ == "__main__":
    subjs = [a for a in sys.argv[1:] if not a.startswith("--")] or ["Computer_Network", "Operating_System", "DBMS", "DS"]
    chk_pdf = "--pdf" in sys.argv
    errs = sum(audit_subject(s, chk_pdf) for s in subjs)
    sys.exit(0 if errs == 0 else 1)
