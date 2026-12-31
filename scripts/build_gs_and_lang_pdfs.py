"""
Build the 3 Part-I & Part-II BPSC TRE 4.0 PYQ PDFs:
  1. BPSC TRE 4.0/Part II (General Studies-40)/General_Studies_PYQ.pdf   (118 Qs: TRE 1, 2, 3)
  2. BPSC TRE 4.0/Part I (Language Qualifying -30)/English_PYQ.pdf     (41 Qs:  TRE 1, 2, 3)
  3. BPSC TRE 4.0/Part I (Language Qualifying -30)/Hindi_PYQ.pdf       (119 Qs: TRE 1, 2, 3)

Uses Cambria typography (with Nirmala UI fallback solely for Devanagari Hindi glyphs),
MIMP/IMP/PYQ glow badges, clickable TOC + PDF bookmarks, centered summary tables,
transparent CH XX headers, and clean Rajkumar Sharma footers.
"""
from __future__ import annotations

import html
import json
import os
import re
import subprocess
import sys
from collections import Counter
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

RAW = Path(r"f:\PDF Maker\temp\gs_lang_raw")

GS_SUBJECTS = [
    (1, "Elementary Mathematics & Quantitative Aptitude", "MIMP"),
    (2, "General Science (Physics, Chemistry & Biology)", "MIMP"),
    (3, "Current Affairs, Polity & General Awareness", "IMP"),
    (4, "Geography, Environment & Bihar Geography", "IMP"),
    (5, "Indian National Movement & Bihar Freedom History", "MIMP"),
]

CSS = """
  @page { size: A4; margin: 12.2mm 10.5mm 12.5mm 10.5mm; }
  * { box-sizing: border-box; }
  body {
    font-family: 'Cambria', 'Nirmala UI', Georgia, serif;
    font-size: 9.15pt; line-height: 1.35; color: #1E293B; margin: 0; padding: 0;
  }
  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #0369A1 56%, #0D7377 100%);
    color: #FFFFFF; border-radius: 9px; padding: 9px 14px; margin-bottom: 6px;
    border-bottom: 3.5px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.3pt; letter-spacing: 0.35px; color: #BAE6FD; font-weight: 700; margin-bottom: 3px;
  }
  .banner h1 { margin: 0; font-size: 14.4pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .banner p { margin: 3px 0 0; font-size: 8.0pt; color: #E0F2FE; }
  .pill {
    background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.42);
    padding: 1.5px 9px; border-radius: 999px; font-size: 6.95pt; color: #FFFFFF; font-weight: 700; white-space: nowrap;
  }

  .kpi-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin-bottom: 6px; }
  .kpi {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0369A1;
    border-radius: 6px; padding: 5px 8px; text-align: center;
  }
  .kpi.em { border-top-color: #059669; background: #ECFDF5; }
  .kpi.vi { border-top-color: #7C3AED; background: #F5F3FF; }
  .kpi-lbl { font-size: 7.1pt; font-weight: 700; color: #475569; text-transform: uppercase; }
  .kpi-val { font-size: 11.1pt; font-weight: 700; color: #0F294A; margin-top: 1px; }

  .pb {
    display: inline-block; padding: 1.0px 6px; border-radius: 99px;
    font-size: 6.45pt; font-weight: 800; letter-spacing: 0.25px; vertical-align: middle; white-space: nowrap;
  }
  .pb-mimp { background: #059669; color: #FFFFFF; box-shadow: 0 0 4px rgba(16,185,129,0.55); }
  .pb-imp  { background: #2563EB; color: #FFFFFF; box-shadow: 0 0 4px rgba(59,130,246,0.55); }
  .pb-pyq  { background: #7C3AED; color: #FFFFFF; box-shadow: 0 0 4px rgba(139,92,246,0.55); }
  .pb3-wrap { display: inline-flex; gap: 3px; justify-content: center; align-items: center; }
  .pb3 { color: #FFFFFF; font-weight: 800; font-size: 5.5pt; padding: 1.0px 3.8px; border-radius: 3px; display: inline-block; }
  .pb3-m { background: #059669; }
  .pb3-i { background: #2563EB; }
  .pb3-p { background: #7C3AED; }

  .tag-exam { background: #0F294A; color: #FFFFFF; padding: 1.0px 6.5px; border-radius: 4px; font-size: 6.8pt; font-weight: 700; }
  .tag-topic { background: #E0F2FE; color: #0369A1; border: 1px solid #BAE6FD; padding: 0.8px 6px; border-radius: 4px; font-size: 6.8pt; font-weight: 700; }
  .tag-rep { background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; padding: 0.8px 6px; border-radius: 4px; font-size: 6.7pt; font-weight: 700; }

  .toc-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0F294A;
    border-radius: 7px; padding: 7px 10px; margin-bottom: 6px;
  }
  .toc-card h2 { margin: 0 0 4px; font-size: 10.6pt; color: #0F294A; }
  table { width: 100%; border-collapse: collapse; margin: 3px 0; font-size: 8.1pt; }
  th {
    background: #0F294A; color: #FFFFFF; padding: 3.3px 5px;
    text-align: center !important; vertical-align: middle !important; border: 1px solid #0F294A; font-weight: 700;
  }
  td {
    padding: 3.0px 5px; border: 1px solid #CBD5E1;
    text-align: center !important; vertical-align: middle !important;
  }
  tr:nth-child(even) td { background: #F8FAFC; }
  a.toc-lnk { color: #1D4ED8; text-decoration: none; font-weight: 700; }

  .note-box {
    background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C;
    border-radius: 6px; padding: 5.5px 9px; margin-top: 5px; font-size: 8.1pt; line-height: 1.32;
  }

  .sec-banner {
    background: linear-gradient(90deg, #0F294A 0%, #0369A1 75%, #0D7377 100%);
    color: #FFFFFF; border-radius: 7px; padding: 5.5px 11px; margin: 8px 0 6px;
    display: flex; justify-content: space-between; align-items: center;
    page-break-after: avoid; break-after: avoid;
  }
  .sec-banner h2 { margin: 0; font-size: 11.2pt; color: #FFFFFF; }
  .sec-sub { font-size: 7.4pt; color: #BAE6FD; font-weight: 700; }

  .q-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0369A1;
    border-radius: 6.5px; padding: 5.6px 9.5px; margin-bottom: 5.2px; break-inside: avoid;
  }
  .q-card.is-rep { border-left-color: #059669; }
  .q-meta {
    display: flex; flex-wrap: wrap; gap: 4px; align-items: center;
    border-bottom: 1px solid #E2E8F0; padding-bottom: 2.8px; margin-bottom: 3.5px;
  }
  .q-stem { font-size: 9.15pt; font-weight: 700; color: #0F172A; margin-bottom: 3.5px; }
  .pass-box {
    background: #EFF6FF; border: 1px solid #BFDBFE; border-left: 3.5px solid #1D4ED8;
    border-radius: 4px; padding: 4px 7.5px; font-size: 8.3pt; font-weight: 400; color: #1E293B; margin: 3px 0;
  }
  .opts-row {
    display: flex; flex-wrap: wrap; gap: 4px 10px; font-size: 8.35pt; color: #1E293B; margin-bottom: 3.5px;
  }
  .opt-item { padding: 1px 4px; border-radius: 3.5px; }
  .opt-ok { background: #ECFDF5; border: 1px solid #6EE7B7; color: #065F46; font-weight: 700; }
  .ans-bar {
    background: #F0FDF4; border-left: 3.5px solid #059669; border-radius: 4px;
    padding: 3.0px 7px; font-size: 8.2pt; color: #1E293B;
  }
  .ans-lbl { color: #047857; font-weight: 700; }
  .disc-note { font-size: 7.55pt; color: #9A3412; font-weight: 700; margin-top: 1.5px; }
"""


def _split_passage(q_txt: str, prev_passage: list[str], qno: int) -> tuple[str, list[str]]:
    """Cleanly style reading passages without repeating an identical 1,000-char passage 5 times."""
    lines = [ln.strip() for ln in q_txt.splitlines() if ln.strip()]
    if len(lines) >= 3 and len(q_txt) > 360:
        # First line is Direction, middle is passage body, last line is actual question
        dir_ln = lines[0]
        body = " ".join(lines[1:-1])
        ask = lines[-1]
        if prev_passage and prev_passage[0] == body:
            return (
                f"<span>{html.escape(dir_ln)} <i>(Passage as shown in Q{prev_passage[1]} above)</i><br><b>{html.escape(ask)}</b></span>",
                prev_passage,
            )
        return (
            f"<span>{html.escape(dir_ln)}</span>"
            f"<div class='pass-box'><b>Passage:</b> {html.escape(body)}</div>"
            f"<div><b>{html.escape(ask)}</b></div>",
            [body, str(qno)],
        )
    return f"<span>{' '.join(html.escape(ln) for ln in lines)}</span>", prev_passage


def _render_cards(items: list[dict], numbered: bool = True) -> str:
    cards = []
    prev_pass: list[str] = []
    for idx, q in enumerate(items, 1):
        rep_cls = " is-rep" if q.get("repeated_cluster") else ""
        p_badge = pb(q["priority"]) + " " + pb("PYQ")
        exam_tag = f"<span class='tag-exam'>{html.escape(q['exam'])} &bull; {html.escape(q['year'])} &bull; Q{q['qno']}</span>"
        topic_tag = f"<span class='tag-topic'>{html.escape(q['topic'])}</span>"
        rep_tag = f"<span class='tag-rep'>Repeated: {html.escape(q['repeated_cluster'])}</span>" if q.get("repeated_cluster") else ""

        q_html, prev_pass = _split_passage(q["question"], prev_pass, q["qno"])
        prefix = f"<b>{idx}.</b> " if numbered else ""

        opts_html = []
        for lt, txt in q["options"]:
            cls = "opt-item opt-ok" if lt == q["ans_letter"] else "opt-item"
            opts_html.append(f"<span class='{cls}'><b>({html.escape(lt)})</b> {html.escape(txt)}</span>")

        ans_head = f"Ans: ({html.escape(q['ans_letter'])}) {html.escape(q['ans_text'])}"
        note_h = f"<div class='disc-note'>Note: {html.escape(q['note'])}</div>" if q.get("note") else ""

        cards.append(
            f"<div class='q-card{rep_cls}'>"
            f"<div class='q-meta'>{p_badge} {exam_tag} {topic_tag} {rep_tag}</div>"
            f"<div class='q-stem'>{prefix}{q_html}</div>"
            f"<div class='opts-row'>{''.join(opts_html)}</div>"
            f"<div class='ans-bar'><span class='ans-lbl'>{ans_head}</span> &mdash; {html.escape(q['explanation'])}{note_h}</div>"
            f"</div>"
        )
    return "".join(cards)


def _compile_pdf(
    html_str: str,
    out_pdf: str,
    sec_meta: list[tuple[int, str, str, str]],
    hdr_title: str,
    ftr_label: str,
    toc_root_title: str,
    tmp_tag: str,
) -> dict:
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)
    html_p = os.path.join(TEMP_DIR, f"_{tmp_tag}.html")
    raw_p = os.path.join(TEMP_DIR, f"_{tmp_tag}_raw.pdf")
    Path(html_p).write_text(html_str, encoding="utf-8")

    chrome = _find_chrome()
    subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={raw_p}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    doc = pymupdf.open(raw_p)
    tot = len(doc)
    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)

    anchor_pages: dict[int, int] = {}
    for lnk in doc[0].get_links():
        if "page" in lnk and "rect" in lnk:
            txt = doc[0].get_textbox(lnk["rect"]).strip()
            for sid, aid, sname, _ in sec_meta:
                if txt and (txt in sname or sname.split(". ", 1)[1] in txt):
                    anchor_pages[sid] = lnk["page"] + 1
                    break

    sec_starts: list[tuple[int, int, str, str]] = []
    for sid, aid, sname, prio in sec_meta:
        pg = anchor_pages.get(sid)
        if pg is None:
            for pi, page in enumerate(doc, 1):
                if f"CH {sid:02d}." in page.get_text():
                    pg = pi
                    break
        sec_starts.append((pg or 2, sid, sname, prio))

    toc = [[1, toc_root_title, 1]]
    for pg, sid, sname, _ in sec_starts:
        toc.append([2, f"CH {sid:02d}. {sname.split('. ', 1)[1]}", pg])

    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        ch_id, ch_prio = 0, "PYQ"
        for spg, sid, _, sprio in sec_starts:
            if spg <= pi:
                ch_id, ch_prio = sid, sprio
        ch_label = f"CH {ch_id:02d}" if ch_id > 0 else "TOC"

        sh = pg.new_shape()
        sh.draw_line((28, 22), (r.width - 28, 22))
        sh.finish(color=(0.82, 0.86, 0.92), width=0.6)
        sh.commit(overlay=True)

        tw = pymupdf.TextWriter(r)
        tw.append((28, 17), hdr_title, font=f_reg, fontsize=7.6)
        tw.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)

        _stamp_top_right(pg, f_bld, ch_label, ch_prio)

        sh2 = pg.new_shape()
        sh2.draw_line((28, r.height - 24), (r.width - 28, r.height - 24))
        sh2.finish(color=(0.78, 0.83, 0.90), width=0.7)
        sh2.commit(overlay=True)

        tw_f = pymupdf.TextWriter(r)
        tw_f.append((28, r.height - 13), f"BPSC TRE 4.0 Computer Science  |  {ftr_label}  |  Rajkumar Sharma", font=f_reg, fontsize=7.7)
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

    chk = pymupdf.open(out_pdf)
    return {
        "file": os.path.basename(out_pdf),
        "pages": len(chk),
        "toc": len(chk.get_toc()),
        "p1_links": len(chk[0].get_links()),
        "sizeMB": round(os.path.getsize(out_pdf) / 1048576.0, 2),
    }


def build_general_studies() -> dict:
    qs = json.loads((RAW / "gs_pyqs.json").read_text(encoding="utf-8"))
    by_sub = {sid: [] for sid, _, _ in GS_SUBJECTS}
    for q in qs:
        by_sub[q["subject_id"]].append(q)

    toc_rows, sec_meta, sec_htmls = [], [], []
    for sid, sname, prio in GS_SUBJECTS:
        sub = by_sub[sid]
        c1 = sum(1 for q in sub if q["exam"] == "BPSC TRE 1.0")
        c2 = sum(1 for q in sub if q["exam"] == "BPSC TRE 2.0")
        c3 = sum(1 for q in sub if q["exam"] == "BPSC TRE 3.0")
        rep_n = sum(1 for q in sub if q.get("repeated_cluster"))
        aid = f"gs_sec_{sid}"
        sec_meta.append((sid, aid, f"{sid}. {sname}", prio))
        bcell = pcluster() if prio == "MIMP" else f"{pb('IMP')} {pb('PYQ')}"
        toc_rows.append(
            f"<tr><td><b>{sid}</b></td>"
            f"<td><a class='toc-lnk' href='#{aid}'>{html.escape(sname)}</a></td>"
            f"<td>{c1}</td><td>{c2}</td><td>{c3}</td><td><b>{len(sub)}</b></td>"
            f"<td>{rep_n} Repeated</td><td>{bcell}</td></tr>"
        )
        pb_style = "page-break-before:always;break-before:page" if sid <= 6 else "margin-top:8px"
        sec_htmls.append(
            f"<div class='sec-banner' id='{aid}' style='{pb_style}'>"
            f"<div><h2>CH {sid:02d}. {html.escape(sname)}</h2>"
            f"<div class='sec-sub'>{len(sub)} Verified PYQs across TRE 1.0 (Aug 2023), TRE 2.0 (Dec 2023) &amp; TRE 3.0 (Jul 2024)</div></div>"
            f"<div>{pb(prio)} {pb('PYQ')}</div></div>"
            + _render_cards(sub)
        )

    toc_rows.append(
        "<tr style='background:#EFF6FF;font-weight:700'><td colspan='2'><b>TOTAL VERIFIED GENERAL STUDIES PYQs (PART II)</b></td>"
        "<td><b>40</b></td><td><b>40</b></td><td><b>38*</b></td><td><b>118</b></td>"
        "<td><b>3 Official Papers</b></td><td>" + pcluster() + "</td></tr>"
    )

    cover = f"""
    <div class="banner">
      <div class="banner-top">
        <span>BPSC TRE 4.0 (PART II • GENERAL STUDIES — 40 MARKS) &nbsp;|&nbsp; VERIFIED PYQ BANK</span>
        <span class="pill">TRE 1.0 + TRE 2.0 + TRE 3.0 • 118 VERIFIED QUESTIONS</span>
      </div>
      <h1>Part II: General Studies — Previous Year Questions With Answers</h1>
      <p>Subject-Wise Solved PYQs: Elementary Math, Reasoning, General Science, INM History, Geography &amp; Bihar GK (TRE 1.0 – 3.0)</p>
    </div>
    <div class="kpi-row">
      <div class="kpi"><div class="kpi-lbl">Verified GS PYQs</div><div class="kpi-val">118 Questions</div></div>
      <div class="kpi em"><div class="kpi-lbl">Exam Weightage</div><div class="kpi-val">40 / 120 Merit Marks</div></div>
      <div class="kpi vi"><div class="kpi-lbl">Subject Sections</div><div class="kpi-val">5 Core GS Sections</div></div>
      <div class="kpi"><div class="kpi-lbl">Official Sources</div><div class="kpi-val">TRE 1.0 • 2.0 • 3.0 Keys</div></div>
    </div>
    <div class="toc-card">
      <h2>General Studies Subject-Wise Distribution &amp; Clickable Navigation</h2>
      <table>
        <tr><th>#</th><th>GS Subject Section (Click to Jump)</th><th>TRE 1.0</th><th>TRE 2.0</th><th>TRE 3.0</th><th>Total</th><th>Repeat Pattern</th><th>Priority</th></tr>
        {''.join(toc_rows)}
      </table>
      <div class="note-box">
        <b>Verification &amp; Completeness Note:</b>
        <b>TRE 1.0 (26.08.2023, Q1–40):</b> 40/40 matched against Official BPSC Final Answer Key Series-A.
        <b>TRE 2.0 (15.12.2023, Q31–70):</b> 40/40 reconciled against Official BPSC TRE 2.0 Series-A Final Answer Key (including <code>Q45: D</code>, <code>Q54: A</code>, <code>Q70: E</code>).
        <b>*TRE 3.0 (22.07.2024, Q31–68):</b> 38 active GS questions indexed cleanly in the Set-E CS paper (2 omitted/deleted slots not fabricated).
      </div>
    </div>
    """
    out_pdf = os.path.join(BPSC_ROOT, "Part II (General Studies-40)", "General_Studies_PYQ.pdf")
    return _compile_pdf(
        f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{cover}{''.join(sec_htmls)}</body></html>",
        out_pdf,
        sec_meta,
        "BPSC TRE 4.0  |  Part II: General Studies — Previous Year Questions (TRE 1.0–3.0)",
        "Part II General Studies PYQs",
        "General Studies PYQs (TRE 1.0–3.0)",
        "gs_pyq",
    )


def build_language_pdf(lang: str) -> dict:
    is_en = lang == "English"
    raw_file = "english_pyqs.json" if is_en else "hindi_pyqs.json"
    qs = json.loads((RAW / raw_file).read_text(encoding="utf-8"))

    exams = [
        (1, "BPSC TRE 1.0", "TRE 1.0 Language Paper-1 (24 Aug 2023)", "MIMP"),
        (2, "BPSC TRE 2.0", "TRE 2.0 Part-I Qualifying (15 Dec 2023)", "MIMP"),
        (3, "BPSC TRE 3.0", "TRE 3.0 Part-I Qualifying (22 Jul 2024)", "MIMP"),
    ]
    toc_rows, sec_meta, sec_htmls = [], [], []
    for sid, ek, title, prio in exams:
        sub = [q for q in qs if q["exam"] == ek]
        aid = f"{lang.lower()}_sec_{sid}"
        sec_meta.append((sid, aid, f"{sid}. {title}", prio))
        topics_top = ", ".join(f"{k} ({v})" for k, v in Counter(q["topic"] for q in sub).most_common(3))
        q_rng = f"Q{sub[0]['qno']}–Q{sub[-1]['qno']}" if sub else "—"
        toc_rows.append(
            f"<tr><td><b>{sid}</b></td>"
            f"<td><a class='toc-lnk' href='#{aid}'>{html.escape(title)}</a></td>"
            f"<td>{q_rng}</td><td><b>{len(sub)}</b></td>"
            f"<td>{html.escape(topics_top)}</td><td>{pcluster()}</td></tr>"
        )
        pb_style = "page-break-before:always;break-before:page" if (sid == 1 or len(sub) >= 15) else "margin-top:10px"
        sec_htmls.append(
            f"<div class='sec-banner' id='{aid}' style='{pb_style}'>"
            f"<div><h2>CH {sid:02d}. {html.escape(title)}</h2>"
            f"<div class='sec-sub'>{len(sub)} Verified {lang} Qualifying PYQs ({q_rng}) with Official Answers &amp; Explanations</div></div>"
            f"<div>{pb(prio)} {pb('PYQ')}</div></div>"
            + _render_cards(sub)
        )

    toc_rows.append(
        f"<tr style='background:#EFF6FF;font-weight:700'><td colspan='3'><b>TOTAL VERIFIED {lang.upper()} PYQs</b></td>"
        f"<td><b>{len(qs)}</b></td><td><b>Qualifying Target: 9 / 30 (30%) Combined</b></td><td>{pcluster()}</td></tr>"
    )

    if is_en:
        h1 = "Part I (Language Qualifying): English Previous Year Questions"
        sub_p = "Verified English Qualifying PYQs from TRE 1.0 Language Paper-1 (Aug '23) &amp; TRE 2.0 / 3.0 Part-I (Q1–Q8)"
        note_txt = "<b>Qualifying Rule:</b> Part-I consists of 30 questions (<b>8 English + 22 Hindi</b>). You need at least <b>9/30 (30%)</b> marks combined to qualify for merit evaluation (Part II + Part III). TRE 1.0 dedicated Language Paper-1 included 25 English questions (Q1–Q25), all verified below."
        out_pdf = os.path.join(BPSC_ROOT, "Part I (Language Qualifying -30)", "English_PYQ.pdf")
        hdr = "BPSC TRE 4.0  |  Part I (Qualifying Language): English PYQs (TRE 1.0, 2.0 & 3.0)"
        ftr = "Part I English Qualifying PYQs"
    else:
        h1 = "Part I (Language Qualifying): Hindi (हिन्दी) Previous Year Questions"
        sub_p = "Verified Hindi Qualifying PYQs from TRE 1.0 Language Paper-1 (Q26–100) &amp; TRE 2.0 / 3.0 Part-I (Q9–Q30)"
        note_txt = "<b>महत्वपूर्ण नियम (Qualifying Rule):</b> भाग-I में कुल 30 प्रश्न (<b>8 English + 22 हिन्दी</b>) होते हैं, जिसमें न्यूनतम <b>30% (9/30 अंक)</b> लाना अनिवार्य है। नीचे TRE 1.0 (75 प्रश्न), TRE 2.0 (22 प्रश्न, Official Key से सत्यापित), और TRE 3.0 (22 प्रश्न) के सभी <b>119 प्रामाणिक हिन्दी प्रश्न</b> व्याख्या सहित दिए गए हैं।"
        out_pdf = os.path.join(BPSC_ROOT, "Part I (Language Qualifying -30)", "Hindi_PYQ.pdf")
        hdr = "BPSC TRE 4.0  |  Part I (Qualifying Language): Hindi PYQs (TRE 1.0, 2.0 & 3.0)"
        ftr = "Part I Hindi Qualifying PYQs"

    cover = f"""
    <div class="banner">
      <div class="banner-top">
        <span>BPSC TRE 4.0 (PART I • LANGUAGE QUALIFYING — 30 MARKS) &nbsp;|&nbsp; VERIFIED PYQs</span>
        <span class="pill">TRE 1.0 + TRE 2.0 + TRE 3.0 • {len(qs)} VERIFIED QUESTIONS</span>
      </div>
      <h1>{h1}</h1>
      <p>{sub_p}</p>
    </div>
    <div class="kpi-row">
      <div class="kpi"><div class="kpi-lbl">Verified {lang} PYQs</div><div class="kpi-val">{len(qs)} Questions</div></div>
      <div class="kpi em"><div class="kpi-lbl">Qualifying Target</div><div class="kpi-val">9 / 30 Combined</div></div>
      <div class="kpi vi"><div class="kpi-lbl">Exams Covered</div><div class="kpi-val">TRE 1.0 • 2.0 • 3.0</div></div>
      <div class="kpi"><div class="kpi-lbl">Format</div><div class="kpi-val">5-Option (A–E) Verified</div></div>
    </div>
    <div class="toc-card">
      <h2>Exam-Wise {lang} PYQ Summary &amp; Clickable Navigation</h2>
      <table>
        <tr><th>#</th><th>Official Exam Cycle (Click to Jump)</th><th>Q Range</th><th>Questions</th><th>Top Recurring Topics</th><th>Priority</th></tr>
        {''.join(toc_rows)}
      </table>
      <div class="note-box">{note_txt}</div>
    </div>
    """
    return _compile_pdf(
        f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{cover}{''.join(sec_htmls)}</body></html>",
        out_pdf,
        sec_meta,
        hdr,
        ftr,
        f"Part I {lang} Qualifying PYQs (TRE 1.0–3.0)",
        f"lang_{lang.lower()}",
    )


def main() -> None:
    r_gs = build_general_studies()
    print("BUILT GS:", r_gs)
    r_en = build_language_pdf("English")
    print("BUILT ENG:", r_en)
    r_hi = build_language_pdf("Hindi")
    print("BUILT HIN:", r_hi)


if __name__ == "__main__":
    main()
