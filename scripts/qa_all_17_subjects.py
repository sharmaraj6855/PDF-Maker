"""Comprehensive PyMuPDF & PNG Visual QA Audit across ALL 17 Part III CS-80 Test Series (340 PDFs)."""
import argparse
import os
import re
import sys
import pymupdf

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from subject_registry_17 import SUBJECT_CONFIGS

OUT_ROOT = r"f:\PDF Maker\BPSC TRE 4.0\Test\Part III\Topic_Wise"
OUT_PNG = r"f:\PDF Maker\temp\qa_all17"
os.makedirs(OUT_PNG, exist_ok=True)


def expected_codes(sid: int) -> list[str]:
    tp = SUBJECT_CONFIGS[sid].get("tough_prefix", "T_Test")
    return [
        "E_Test1", "E_Test2", "E_Test3",
        "M_Test1", "M_Test2", "M_Test3", "M_Test4",
        f"{tp}1", f"{tp}2", f"{tp}3",
    ]


def audit_pdf(path: str, sid: int, code: str, is_answer: bool) -> dict:
    cfg = SUBJECT_CONFIGS[sid]
    doc = pymupdf.open(path)
    pages = len(doc)
    p1_links = [lk for lk in doc[0].get_links() if lk.get("kind") in (pymupdf.LINK_GOTO, pymupdf.LINK_NAMED)]
    toc = doc.get_toc()
    footer_ok = 0
    bad_ent = 0
    bad_bt = 0
    odd_fonts = set()
    parts = []
    for page in doc:
        txt = page.get_text("text").replace("\xa0", " ")
        parts.append(txt)
        if "Rajkumar Sharma" in txt:
            footer_ok += 1
        if sid != 13 and re.search(r"&(?:lt|gt|amp|quot|nbsp);", txt):
            bad_ent += 1
        if "`" in txt:
            bad_bt += 1
        for f in page.get_fonts(full=True):
            # Ignore Chrome Type3 unnamed fallback glyphs for rare Unicode operators like relational bowtie
            if f[3] and "Cambria" not in f[3]:
                odd_fonts.add(f[3])

    full_txt = "\n".join(parts)
    q_nums = {int(m) for m in re.findall(r"(?m)^Q(\d+)\.", full_txt)}
    missing_qs = [n for n in range(1, 41) if n not in q_nums]
    opt_e_cnt = len(re.findall(r"\(E\)\s+Question Not Attempted", full_txt))

    errs = []
    if opt_e_cnt < 40:
        errs.append(f"optE={opt_e_cnt}")
    if any(b in full_txt.lower() for b in ("all choices depend on compiler flags", "none specified by", "depends on runtime environment", "implementation dependent", "only valid in assembly")):
        errs.append("generic_d_option")
    if not is_answer:
        if any(b in full_txt for b in ("Syllabus Coverage", "Topic Distribution", "Clickable Navigation", "Correct Answer:")):
            errs.append("forbidden_section_or_leak")
        if re.search(r"\b(?:MIMP|IMP)\b", full_txt):
            errs.append("imp_mimp_in_q")
        if "REVISED BPSC TRE 4.0 PATTERN" in full_txt:
            errs.append("forbidden_pattern_label")
        if re.search(r"(?:Easy|Moderate|Tough|Hard)\s+Level", full_txt, re.I):
            errs.append("level_label_in_q")
        if "[GATE PYQ]" in full_txt:
            errs.append("gate_pyq_pill_in_q")
        for m_pyq in re.finditer(r"\[(?:(?:BPSC\s+)?TRE [123]\.\d|STET)\s*\([^\)\n]+\)(?:\s*\|\s*(?:(?:BPSC\s+)?TRE [123]\.\d|STET)\s*\([^\)\n]+\))*\]", full_txt):
            if not re.search(r"202\d", m_pyq.group(0)):
                errs.append(f"pyq_missing_year:{m_pyq.group(0)[:30]}")
                break
        for req in ("BPSC TRE 4.0 (CS-80)", "Maximum Marks: 40", "Time Allowed: 40 Minutes", f"{code} — {cfg['test_label']}", "Instructions:"):
            if req not in full_txt:
                errs.append(f"missing:{req[:30]}")
        if not re.search(r"(?m)^Q1\.", doc[0].get_text("text")):
            errs.append("q1_not_on_p1")
    else:
        for req in ("Syllabus Coverage", "Topic Distribution", "Clickable Navigation", "Complete Quick Answer Key Table", "MIMP", "IMP"):
            if req not in full_txt:
                errs.append(f"missing:{req}")
        corr_cnt = full_txt.count("Correct Answer:")
        if corr_cnt != 40:
            errs.append(f"corr={corr_cnt}")

    return {
        "file": os.path.basename(path),
        "pages": pages,
        "p1_links": len(p1_links),
        "bm": len(toc),
        "foot": footer_ok,
        "optE": opt_e_cnt,
        "ent": bad_ent,
        "bt": bad_bt,
        "odd": sorted(odd_fonts),
        "missQ": missing_qs,
        "errs": errs,
    }


def audit_subject(sid: int, render_sample_pngs: bool = False) -> list[dict]:
    cfg = SUBJECT_CONFIGS[sid]
    sdir = os.path.join(OUT_ROOT, cfg["folder_name"])
    qdir = os.path.join(sdir, "Question")
    adir = os.path.join(sdir, "Answer")
    codes = expected_codes(sid)
    qfiles = sorted(os.listdir(qdir))
    afiles = sorted(os.listdir(adir))
    assert len(qfiles) == 10 and len(afiles) == 10, f"S{sid:02d}: Q={len(qfiles)}, A={len(afiles)}"

    # Verify global non-PYQ uniqueness & strict intra-test uniqueness across Q1..Q40
    seen_non_pyq = set()
    issues = []
    for code in codes:
        qp = os.path.join(qdir, f"{code}.pdf")
        ap = os.path.join(adir, f"A_{code}.pdf")
        assert os.path.exists(qp) and os.path.exists(ap)
        rq = audit_pdf(qp, sid, code, False)
        ra = audit_pdf(ap, sid, code, True)

        # Stem intra-test + non-PYQ cross-test uniqueness check
        docq = pymupdf.open(qp)
        qtxt = "\n".join(p.get_text("text").replace("\xa0", " ") for p in docq)
        seen_in_test = set()
        for m in re.finditer(r"(?ms)^Q(\d+)\.\s*(.*?)(?=^\(A\)\s)", qtxt):
            raw_s = m.group(2)
            has_pyq_tag = bool(re.search(r"\[(?:(?:BPSC\s+)?TRE [123]\.\d|STET)\s*\(", raw_s))
            stem_only = re.sub(r"\[(?:(?:BPSC\s+)?TRE [123]\.\d|STET)\s*\([^\)\n]+\)(?:\s*\|\s*(?:(?:BPSC\s+)?TRE [123]\.\d|STET)\s*\([^\)\n]+\))*\]", "", raw_s)
            snorm = re.sub(r"\W+", "", stem_only.lower())[:300]
            if snorm and snorm in seen_in_test:
                rq["errs"].append(f"dup_in_test:Q{m.group(1)}")
            seen_in_test.add(snorm)
            if not has_pyq_tag and snorm and snorm in seen_non_pyq:
                rq["errs"].append(f"dup_non_pyq:Q{m.group(1)}")
            if not has_pyq_tag:
                seen_non_pyq.add(snorm)

        if len(qfiles) != 10 or any(f.startswith("T_Test") for f in qfiles) or any(f.startswith("A_T_Test") for f in afiles):
            rq["errs"].append("stale_t_test_file")

        for is_ans, r in [(False, rq), (True, ra)]:
            ok_links = (r["p1_links"] == 0) if not is_ans else (r["p1_links"] >= 7)
            ok_bm = (r["bm"] >= 5) if not is_ans else (r["bm"] >= 8)
            if (
                not ok_links or not ok_bm or r["foot"] != r["pages"]
                or r["ent"] > 0 or r["bt"] > 0 or r["missQ"] or r["errs"] or r["odd"]
            ):
                issues.append((sid, r))

    if render_sample_pngs:
        tp = SUBJECT_CONFIGS[sid].get("tough_prefix", "T_Test")
        for pdfp, pno, tag in [
            (os.path.join(qdir, "E_Test1.pdf"), 0, f"S{sid:02d}_E1_p1"),
            (os.path.join(qdir, f"{tp}1.pdf"), 0, f"S{sid:02d}_{tp}1_p1"),
            (os.path.join(adir, f"A_{tp}1.pdf"), 0, f"S{sid:02d}_A_{tp}1_p1"),
            (os.path.join(adir, f"A_{tp}1.pdf"), 2, f"S{sid:02d}_A_{tp}1_p3"),
        ]:
            d = pymupdf.open(pdfp)
            if pno < len(d):
                d[pno].get_pixmap(dpi=125).save(os.path.join(OUT_PNG, f"{tag}.png"))

    print(f"S{sid:02d} {cfg['folder_name']:<38} | 20 PDFs | issues={len(issues)}")
    return issues


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sids", type=int, nargs="*", default=list(range(1, 18)))
    ap.add_argument("--png-sids", type=int, nargs="*", default=[2, 4, 6, 10, 15])
    args = ap.parse_args()
    all_issues = []
    for sid in args.sids:
        all_issues.extend(audit_subject(sid, render_sample_pngs=(sid in args.png_sids)))
    print(f"\nTOTAL ISSUES ACROSS SIDS {args.sids}: {len(all_issues)}")
    for sid, it in all_issues[:20]:
        print(f"  ISSUE S{sid:02d}:", it)
