"""
Unified Topic-Wise Practice PDF Engine for `f:/PDF Maker/BPSC TRE 4.0/Practice/`.
Generates `<Subject_Name>_Practice.pdf` (100-200 concept-organized MCQs per subject)
following all BPSC TRE 4.0 formatting & design standards:
  - Strict Cambria typography (including code blocks and tables)
  - Navy-Cobalt-Teal banner + 4 KPI summary cards + Gold highlight rule
  - Clickable Page-1 Topic Distribution Table (all cells centered) + PDF bookmarks
  - Glowing MIMP (#059669) / IMP (#2563EB) / PYQ (#7C3AED) badges & MIMP IMP PYQ clusters
  - Transparent top-right `CH XX • MIMP` / `CH XX • IMP` badge on every page
  - Clean `Rajkumar Sharma` footer + `Page X of Y` numbering
  - Automated quality gate rejecting duplicate stems or placeholder distractors (`Opt-1`, `Val-1`)
"""
from __future__ import annotations

import html
import os
import re
import subprocess
import sys
from pathlib import Path
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_cheat_engine import (
    BPSC_ROOT,
    CAMBRIA_BLD,
    CAMBRIA_REG,
    TEMP_DIR,
    _find_chrome,
    _stamp_top_right,
    _uri,
    pb,
    pcluster,
)
from build_all_pyqs_pdf import CSS, format_question_html

PRACTICE_DIR = os.path.join(BPSC_ROOT, "Practice")
LETTERS = ["A", "B", "C", "D", "E"]
BAD_OPT_RE = re.compile(r"^(?:Val-|Opt--?\d+|Option\s*\d+$)", re.I)

EXTRA_CSS = CSS + """
  .tag-diff-e { background:#DCFCE7; color:#166534; border:1px solid #86EFAC; padding:0.8px 5.5px; border-radius:4px; font-size:6.6pt; font-weight:700; }
  .tag-diff-m { background:#DBEAFE; color:#1E40AF; border:1px solid #93C5FD; padding:0.8px 5.5px; border-radius:4px; font-size:6.6pt; font-weight:700; }
  .tag-diff-h { background:#FEE2E2; color:#991B1B; border:1px solid #FCA5A5; padding:0.8px 5.5px; border-radius:4px; font-size:6.6pt; font-weight:700; }
  .tag-src    { background:#F3E8FF; color:#6B21A8; border:1px solid #D8B4FE; padding:0.8px 5.5px; border-radius:4px; font-size:6.6pt; font-weight:700; }
  .syl-box {
    background:#ECFDF5; border:1px solid #6EE7B7; border-left:4px solid #059669;
    border-radius:6px; padding:5px 9px; margin-top:5px; font-size:8.0pt; color:#064E3B; line-height:1.32;
  }
"""


def _diff_badge(diff: str) -> str:
    d = (diff or "Moderate").strip().lower()
    if d in ("easy", "basic"):
        return "<span class='tag-diff-e'>Easy</span>"
    if d in ("hard", "advanced"):
        return "<span class='tag-diff-h'>Hard</span>"
    return "<span class='tag-diff-m'>Moderate</span>"


def _clean_text(s: str) -> str:
    s = " ".join(str(s or "").split()).strip()
    return s


def validate_practice_spec(spec: dict) -> tuple[int, list[str]]:
    errors: list[str] = []
    seen_stems: set[str] = set()
    total = 0
    for ci, ch in enumerate(spec.get("chapters", []), 1):
        qs = ch.get("questions", [])
        if not qs:
            errors.append(f"CH {ci:02d} ({ch.get('title')}) has 0 questions")
        for qi, q in enumerate(qs, 1):
            total += 1
            stem = _clean_text(q.get("question", ""))
            opts = [_clean_text(o) for o in q.get("options", [])]
            ans_i = q.get("ans_idx", -1)
            expl = _clean_text(q.get("explanation", ""))
            if len(stem) < 8:
                errors.append(f"CH{ci} Q{qi}: short/empty stem")
            norm = re.sub(r"\W+", "", stem.lower())
            if norm in seen_stems:
                errors.append(f"CH{ci} Q{qi}: duplicate stem -> {stem[:60]}")
            seen_stems.add(norm)
            if len(opts) < 4:
                errors.append(f"CH{ci} Q{qi}: fewer than 4 options")
            for oi, ot in enumerate(opts):
                if not ot or BAD_OPT_RE.match(ot):
                    errors.append(f"CH{ci} Q{qi} opt{oi}: bad option {ot!r}")
            if len(set(o.lower() for o in opts)) < len(opts):
                errors.append(f"CH{ci} Q{qi}: duplicate option text in {opts}")
            if not (0 <= ans_i < len(opts)):
                errors.append(f"CH{ci} Q{qi}: invalid ans_idx={ans_i}")
            if len(expl) < 8:
                errors.append(f"CH{ci} Q{qi}: short/empty explanation")
    if not (100 <= total <= 200):
        errors.append(f"Total questions {total} outside 100..200 range")
    return total, errors


def build_practice_html(spec: dict) -> tuple[str, list[tuple[int, str, str, str]], int]:
    subj_title = spec["subject_title"]
    part_label = spec["part_label"]
    ref_label = spec["ref_label"]
    syllabus_check = spec["syllabus_check"]
    chapters = spec["chapters"]

    total_qs = sum(len(ch["questions"]) for ch in chapters)
    toc_rows = []
    sec_meta = []
    for cid, ch in enumerate(chapters, 1):
        qs = ch["questions"]
        prio = ch.get("priority", "IMP")
        aid = f"sec_{cid}"
        sec_meta.append((cid, aid, ch["title"], prio))
        badge_cell = pcluster()
        e_cnt = sum(1 for q in qs if (q.get("diff", "").lower() in ("easy", "basic")))
        m_cnt = sum(1 for q in qs if (q.get("diff", "").lower() in ("moderate", "intermediate", "")))
        h_cnt = len(qs) - e_cnt - m_cnt
        mix_str = f"E:{e_cnt} / M:{m_cnt} / H:{h_cnt}"
        toc_rows.append(
            f"<tr><td><b>{cid}</b></td>"
            f"<td><a class='toc-lnk' href='#{aid}'>{html.escape(ch['title'])}</a></td>"
            f"<td>{html.escape(ch.get('concepts', ''))}</td>"
            f"<td><b>{len(qs)}</b></td>"
            f"<td>{mix_str}</td>"
            f"<td>{badge_cell}</td></tr>"
        )

    toc_rows.append(
        f"<tr style='background:#EFF6FF;font-weight:700'><td colspan='3'><b>TOTAL SYLLABUS-VERIFIED PRACTICE QUESTIONS</b></td>"
        f"<td><b>{total_qs}</b></td><td><b>{len(chapters)} Units</b></td><td>{pcluster()}</td></tr>"
    )

    cover_html = f"""
    <div class="banner">
      <div class="banner-top">
        <span>BPSC TRE 4.0 &nbsp;|&nbsp; {html.escape(part_label)}</span>
        <span class="pill">{total_qs} SOLVED PRACTICE MCQs &bull; {len(chapters)} TOPIC CHAPTERS</span>
      </div>
      <h1>{html.escape(subj_title)} — Topic-Wise Practice Bank</h1>
      <p>{html.escape(spec.get('subtitle', ''))} &bull; Simple Explanations &amp; Verified Answer Keys</p>
    </div>

    <div class="kpi-row">
      <div class="kpi"><div class="kpi-lbl">Total Practice Qs</div><div class="kpi-val">{total_qs} Questions</div></div>
      <div class="kpi em"><div class="kpi-lbl">Organization</div><div class="kpi-val">{len(chapters)} Concept Chapters</div></div>
      <div class="kpi vi"><div class="kpi-lbl">Syllabus Verification</div><div class="kpi-val">100% Covered</div></div>
      <div class="kpi"><div class="kpi-lbl">Primary References</div><div class="kpi-val" style="font-size:9.3pt">{html.escape(ref_label)}</div></div>
    </div>

    <div class="toc-card">
      <h2>Chapter-Wise Practice Distribution &amp; Clickable Quick Navigation</h2>
      <table>
        <tr><th style="width:5%">#</th><th style="width:27%">Topic / Chapter (Clickable)</th><th style="width:36%">Core Concepts Covered</th><th style="width:7%">Qs</th><th style="width:12%">Difficulty</th><th style="width:13%">Priority</th></tr>
        {''.join(toc_rows)}
      </table>
      <div class="syl-box">
        <b>Syllabus Coverage Audit &amp; Preparation Strategy:</b> {html.escape(syllabus_check)}
      </div>
    </div>
    """

    sections_html = []
    global_idx = 0
    for cid, ch in enumerate(chapters, 1):
        qs = ch["questions"]
        prio = ch.get("priority", "IMP")
        aid = f"sec_{cid}"
        sec_badge = pb(prio) + " " + pb("PYQ")
        pb_style = "page-break-before:always;break-before:page" if cid == 1 else "margin-top:10px"
        sub_head = (
            f"<div class='sec-banner' id='{aid}' style='{pb_style}'>"
            f"<div><h2>CH {cid:02d}. {html.escape(ch['title'])}</h2>"
            f"<div class='sec-sub'>{len(qs)} Topic-Ordered Practice Questions &bull; Concepts: {html.escape(ch.get('concepts', ''))}</div></div>"
            f"<div>{sec_badge}</div></div>"
        )
        cards = []
        for local_i, q in enumerate(qs, 1):
            global_idx += 1
            q_prio = q.get("priority", prio)
            src = q.get("source", "Practice")
            concept = q.get("concept", ch["title"])
            p_badge = pb("MIMP") if q_prio in ("MIMP", "HIGH") else pb("IMP")
            if "PYQ" in src.upper():
                p_badge += " " + pb("PYQ")
            src_tag = f"<span class='tag-src'>{html.escape(src)}</span>"
            c_tag = f"<span class='tag-topic'>{html.escape(concept)}</span>"
            d_tag = _diff_badge(q.get("diff", "Moderate"))

            q_body = format_question_html(local_i, q["question"])
            opts = q["options"]
            ans_i = q["ans_idx"]
            opts_html = []
            for oi, ot in enumerate(opts):
                cls = "opt-item opt-ok" if oi == ans_i else "opt-item"
                opts_html.append(f"<span class='{cls}'><b>({LETTERS[oi]})</b> {html.escape(ot)}</span>")
            ans_head = f"Ans: ({LETTERS[ans_i]}) {html.escape(opts[ans_i])}"
            cards.append(
                f"<div class='q-card'>"
                f"<div class='q-meta'>{p_badge} {src_tag} {d_tag} {c_tag}</div>"
                f"<div class='q-stem'>{q_body}</div>"
                f"<div class='opts-row'>{''.join(opts_html)}</div>"
                f"<div class='ans-bar'><span class='ans-lbl'>{ans_head}</span> &mdash; {html.escape(q['explanation'])}</div>"
                f"</div>"
            )
        sections_html.append(sub_head + "".join(cards))

    full_html = (
        f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{EXTRA_CSS}</style></head><body>"
        + cover_html
        + "".join(sections_html)
        + "</body></html>"
    )
    return full_html, sec_meta, total_qs


def render_practice_pdf(spec: dict) -> str:
    total_qs, errs = validate_practice_spec(spec)
    if errs:
        raise ValueError(f"{spec['pdf_filename']} failed validation:\n  - " + "\n  - ".join(errs[:15]))

    os.makedirs(PRACTICE_DIR, exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    fname = spec["pdf_filename"]
    stem = os.path.splitext(fname)[0]
    html_p = os.path.join(TEMP_DIR, f"_{stem}.html")
    raw_pdf = os.path.join(TEMP_DIR, f"_{stem}_raw.pdf")
    out_pdf = os.path.join(PRACTICE_DIR, fname)

    full_html, sec_meta, total_qs = build_practice_html(spec)
    Path(html_p).write_text(full_html, encoding="utf-8")

    chrome = _find_chrome()
    subprocess.run(
        [
            chrome,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={raw_pdf}",
            _uri(html_p),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    doc = pymupdf.open(raw_pdf)
    tot = len(doc)
    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)

    anchor_pages: dict[int, int] = {}
    for lnk in doc[0].get_links():
        if "page" in lnk and "rect" in lnk:
            txt = doc[0].get_textbox(lnk["rect"]).strip()
            for cid, aid, ctitle, _ in sec_meta:
                if txt and (txt in ctitle or ctitle in txt):
                    anchor_pages[cid] = lnk["page"] + 1
                    break

    sec_starts: list[tuple[int, int, str, str]] = []
    for cid, aid, ctitle, prio in sec_meta:
        pg = anchor_pages.get(cid)
        if pg is None:
            for pi, page in enumerate(doc, 1):
                if f"CH {cid:02d}." in page.get_text():
                    pg = pi
                    break
        sec_starts.append((pg or 2, cid, ctitle, prio))

    subj_title = spec["subject_title"]
    toc = [[1, f"{subj_title} — Practice Bank ({total_qs} MCQs)", 1]]
    for pg, cid, ctitle, _ in sec_starts:
        toc.append([2, f"CH {cid:02d}. {ctitle}", pg])

    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        ch_id, ch_prio = 0, "MIMP"
        for spg, cid, _, sprio in sec_starts:
            if spg <= pi:
                ch_id, ch_prio = cid, sprio
        ch_label = f"CH {ch_id:02d}" if ch_id > 0 else "TOC"

        sh = pg.new_shape()
        sh.draw_line((28, 22), (r.width - 28, 22))
        sh.finish(color=(0.82, 0.86, 0.92), width=0.6)
        sh.commit(overlay=True)

        tw = pymupdf.TextWriter(r)
        tw.append(
            (28, 17),
            f"BPSC TRE 4.0 Practice Bank  |  {subj_title} ({total_qs} Topic-Wise Solved MCQs)",
            font=f_reg,
            fontsize=7.6,
        )
        tw.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)

        _stamp_top_right(pg, f_bld, ch_label, ch_prio)

        sh2 = pg.new_shape()
        sh2.draw_line((28, r.height - 24), (r.width - 28, r.height - 24))
        sh2.finish(color=(0.78, 0.83, 0.90), width=0.7)
        sh2.commit(overlay=True)

        tw_f = pymupdf.TextWriter(r)
        tw_f.append(
            (28, r.height - 13),
            f"BPSC TRE 4.0  |  {subj_title} Practice Bank  |  Rajkumar Sharma",
            font=f_reg,
            fontsize=7.7,
        )
        tw_f.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)

        tw_p = pymupdf.TextWriter(r)
        pstr = f"Page {pi} of {tot}"
        pw = f_bld.text_length(pstr, fontsize=7.7)
        tw_p.append((r.width - 28 - pw, r.height - 13), pstr, font=f_bld, fontsize=7.7)
        tw_p.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)

    doc.set_toc(toc)
    tmp_out = out_pdf + ".tmp.pdf"
    doc.save(tmp_out, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp_out, out_pdf)

    for p in (html_p, raw_pdf):
        if os.path.exists(p):
            os.remove(p)

    sz = os.path.getsize(out_pdf) / 1048576.0
    print(f"BUILT: {fname:48s} | qs={total_qs:3d} | chs={len(spec['chapters']):2d} | pages={tot:2d} | size={sz:.2f}MB")
    return out_pdf
