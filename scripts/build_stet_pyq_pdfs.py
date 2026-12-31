"""
Generate Year-Wise Bihar STET Computer Science PYQ Compendiums inside:
  f:\\PDF Maker\\BPSC TRE 4.0\\STET\\
    - STET_ALL_PYQs_2026.pdf  (3 shifts, 300 CS PYQs)
    - STET_ALL_PYQs_2025.pdf  (4 shifts, 400 CS PYQs)
    - STET_ALL_PYQs_2024.pdf  (3 shifts, 300 CS PYQs)
    - STET_ALL_PYQs_2023.pdf  (3 shifts, 300 CS PYQs)

Follows the exact layout, Cambria typography, MIMP/IMP/PYQ glowing badges,
clickable Page-1 Subject TOC & nested PDF bookmarks, transparent top-right
CH XX • PRIO stamp, centered summary tables, and Rajkumar Sharma footer
used in `BPSC_ALL_PYQs_With_Answers.pdf`.
"""
from __future__ import annotations

import html
import json
import os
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
from prepare_stet_dataset import SUBJECTS

RAW = Path(r"f:\PDF Maker\temp\stet_raw")
STET_DIR = os.path.join(BPSC_ROOT, "STET")

YEAR_META = {
    "2026": {
        "shifts": [
            ("2026_S1_07Nov", "Shift 1", "07 Nov (9 AM)"),
            ("2026_S2_07Nov", "Shift 2", "07 Nov (2 PM)"),
            ("2026_S3_09Nov", "Shift 3", "09 Nov (9 AM)"),
        ],
        "subtitle": "All 3 Shifts: 07 Nov 2026 (Shift 1 & Shift 2) &bull; 09 Nov 2026 (Shift 1) &bull; 100 Core CS Questions per Shift &bull; Verified Official Keys &amp; Explanations",
        "notes": (
            "(1) Strictly contains <b>Computer Science (Paper-II, Subject Code 226/213 Core CS Q1–Q100)</b> from all 3 conducted STET 2026 shifts (300 CS questions total; Teaching Art &amp; General Skills excluded). "
            "(2) Answer keys reflect BSEB provisional/official keys; where key choices conflict with CS theory (e.g., Shift 1 internal vs. external fragmentation wording), both the official key and textbook clarification are transparently stated."
        ),
    },
    "2025": {
        "shifts": [
            ("2025_S1_03Nov", "Shift 1", "03 Nov 9AM"),
            ("2025_S2_03Nov", "Shift 2", "03 Nov 2PM"),
            ("2025_S3_04Nov", "Shift 3", "04 Nov 2PM"),
            ("2025_S4_07Nov", "Shift 4", "07 Nov 9AM"),
        ],
        "subtitle": "All 4 Shifts: 03 Nov 2025 (Shift 1 &amp; 2) &bull; 04 Nov 2025 (Shift 2) &bull; 07 Nov 2025 (Shift 1) &bull; 100 Core CS Questions per Shift &bull; Verified Keys &amp; Explanations",
        "notes": (
            "(1) Strictly contains <b>Computer Science (Core CS Q1–Q100 per shift)</b> across all 4 conducted Bihar STET 2025 shifts (400 CS questions total; Teaching Art &amp; General Skills excluded). "
            "(2) Reconciled against official CBT keys and standard CS textbooks; any official key discrepancy notes are highlighted clearly below the affected answer box."
        ),
    },
    "2024": {
        "shifts": [
            ("2024_S1_11Jun", "Shift 1", "11 Jun (10 AM)"),
            ("2024_S2_11Jun", "Shift 2", "11 Jun (3 PM)"),
            ("2024_S3_12Jun", "Shift 3", "12 Jun (10 AM)"),
        ],
        "subtitle": "All 3 Shifts: 11 Jun 2024 (10:00 AM &amp; 03:00 PM) &bull; 12 Jun 2024 (10:00 AM) &bull; 100 Core CS Questions per Shift &bull; Verified Official Keys &amp; Explanations",
        "notes": (
            "(1) Strictly contains <b>Computer Science (Paper-II Code 213/203 Core CS Q1–Q100)</b> across all 3 conducted Bihar STET 2024 shifts (300 CS questions total; Teaching Art &amp; General Skills excluded). "
            "(2) Includes transparent reconciliation notes wherever BSEB Official Final Key options conflicted with Boolean algebra or algorithm definitions."
        ),
    },
    "2023": {
        "shifts": [
            ("2023_S1_12Sep", "Shift 1", "12 Sep (10 AM)"),
            ("2023_S2_12Sep", "Shift 2", "12 Sep (3 PM)"),
            ("2023_S3_18Sep", "Shift 3", "18 Sep (3 PM)"),
        ],
        "subtitle": "All 3 Shifts: 12 Sep 2023 (10:00 AM &amp; 03:00 PM) &bull; 18 Sep 2023 (03:00 PM) &bull; 100 Core CS Questions per Shift &bull; Verified Official Keys &amp; Explanations",
        "notes": (
            "(1) Strictly contains <b>Computer Science (Paper-II Code 226 Core CS Q1–Q100)</b> across all 3 conducted Bihar STET 2023 shifts, including both 12 Sep shifts and the 18 Sep re-exam shift (300 CS questions total; Teaching Art &amp; General Skills excluded). "
            "(2) BSEB did not conduct a Computer Science STET exam in 2022 (the 2022 cycle covered Commerce only), making STET 2023 the earliest cycle in the 2022–2026 archive."
        ),
    },
}


def build_year_html(yr: str, qs: list[dict]) -> tuple[str, list[tuple[int, str, str, str]]]:
    meta = YEAR_META[yr]
    shifts = meta["shifts"]
    by_sub: dict[int, list[dict]] = {sid: [] for sid, _, _ in SUBJECTS}
    for q in qs:
        by_sub[q["subject_id"]].append(q)

    shift_ths = "".join(
        f"<th>{html.escape(s_name)}<br><span style='font-size:6.5pt;font-weight:400'>{html.escape(s_date)}</span></th>"
        for _, s_name, s_date in shifts
    )

    toc_rows = []
    sec_meta = []
    for sid, sname, prio in SUBJECTS:
        sub = by_sub[sid]
        scounts = [sum(1 for q in sub if q["shift_id"] == sh_id) for sh_id, _, _ in shifts]
        rep_n = sum(1 for q in sub if q["repeated_cluster"])
        aid = f"sec_{sid}"
        sec_meta.append((sid, aid, f"{sid}. {sname}", prio))
        badge_cell = pcluster() if prio == "MIMP" else f"{pb('IMP')} {pb('PYQ')}"
        rep_str = f"{rep_n} Repeated" if rep_n else ("0 in STET " + yr if len(sub) == 0 else "Unique Set")
        sc_cells = "".join(f"<td>{c}</td>" for c in scounts)
        toc_rows.append(
            f"<tr><td><b>{sid}</b></td>"
            f"<td><a class='toc-lnk' href='#{aid}'>{html.escape(sname)}</a></td>"
            f"{sc_cells}<td><b>{len(sub)}</b></td>"
            f"<td>{rep_str}</td><td>{badge_cell}</td></tr>"
        )

    tot_cells = "".join(f"<td><b>100</b></td>" for _ in shifts)
    toc_rows.append(
        f"<tr style='background:#EFF6FF;font-weight:700'><td colspan='2'><b>TOTAL VERIFIED CS QUESTIONS (STET {yr})</b></td>"
        f"{tot_cells}<td><b>{len(qs)}</b></td>"
        f"<td><b>{len(shifts)} Full Shifts</b></td><td>{pcluster()}</td></tr>"
    )

    cover_html = f"""
    <div class="banner">
      <div class="banner-top">
        <span>BPSC TRE 4.0 (STET ARCHIVE) &nbsp;|&nbsp; BIHAR STET COMPUTER SCIENCE PYQ COMPENDIUM ({yr})</span>
        <span class="pill">STET {yr} &bull; {len(shifts)} SHIFTS &bull; {len(qs)} CS QUESTIONS</span>
      </div>
      <h1>Bihar STET {yr} All Computer Science PYQs With Answers (Every Shift)</h1>
      <p>{meta['subtitle']}</p>
    </div>

    <div class="kpi-row">
      <div class="kpi"><div class="kpi-lbl">Total Core CS PYQs</div><div class="kpi-val">{len(qs)} Questions</div></div>
      <div class="kpi em"><div class="kpi-lbl">Shifts Covered ({yr})</div><div class="kpi-val">{len(shifts)} Official Shifts</div></div>
      <div class="kpi vi"><div class="kpi-lbl">Subject Chapters</div><div class="kpi-val">17 Syllabus Sections</div></div>
      <div class="kpi"><div class="kpi-lbl">Verification Standard</div><div class="kpi-val">Official Keys + Explained</div></div>
    </div>

    <div class="toc-card">
      <h2>Subject-Wise &amp; Shift-Wise CS PYQ Distribution (Click Any Subject to Jump)</h2>
      <table>
        <tr><th>#</th><th>Subject Name (Clickable TOC)</th>{shift_ths}<th>Total</th><th>Cross-Shift Pattern</th><th>Priority</th></tr>
        {''.join(toc_rows)}
      </table>
      <div class="note-box">
        <b>Bihar STET {yr} Verification &amp; Archive Notes:</b> {meta['notes']}
      </div>
    </div>
    """

    sections_html = []
    shift_order = {sh_id: i for i, (sh_id, _, _) in enumerate(shifts)}
    for sid, sname, prio in SUBJECTS:
        sub = sorted(by_sub[sid], key=lambda q: (shift_order.get(q["shift_id"], 99), q["qno"]))
        aid = f"sec_{sid}"
        sec_badge = pb(prio) + " " + pb("PYQ")
        pb_style = "page-break-before:always;break-before:page" if sid <= 9 else "margin-top:10px"
        sub_head = (
            f"<div class='sec-banner' id='{aid}' style='{pb_style}'>"
            f"<div><h2>CH {sid:02d}. {html.escape(sname)}</h2>"
            f"<div class='sec-sub'>{len(sub)} Verified CS PYQs in Bihar STET {yr} ({len(shifts)} Shifts)</div></div>"
            f"<div>{sec_badge}</div></div>"
        )
        if not sub:
            empty_card = (
                "<div class='q-card'>"
                "<div class='q-meta'><span class='tag-topic'>Syllabus Coverage Note</span> " + pb("IMP") + "</div>"
                f"<div class='q-stem'>Zero direct Data Handling / Pandas questions appeared in Bihar STET {yr} Computer Science shifts.</div>"
                "<div class='ans-bar'><span class='ans-lbl'>Preparation Note:</span> Review <code>10.Data_Handling_Using_Pandas/Pandas_Notes.pdf</code> and <code>Pandas_Cheat.pdf</code> for Class 11–12 IP / BPSC TRE 4.0 coverage.</div>"
                "</div>"
            )
            sections_html.append(sub_head + empty_card)
            continue

        cards = []
        for idx, q in enumerate(sub, 1):
            rep_cls = " is-rep" if q["repeated_cluster"] else ""
            p_badge = pb(q["priority"]) + " " + pb("PYQ")
            exam_tag = f"<span class='tag-exam'>STET {yr} &bull; {html.escape(q['shift_label'])} &bull; Q{q['qno']}</span>"
            topic_tag = f"<span class='tag-topic'>{html.escape(q['topic'])}</span>"
            rep_tag = f"<span class='tag-rep'>Repeated: {html.escape(q['repeated_cluster'])}</span>" if q["repeated_cluster"] else ""

            q_body = format_question_html(idx, q["question"])
            opts_html = []
            for lt, txt in q["options"]:
                cls = "opt-item opt-ok" if lt == q["ans_letter"] else "opt-item"
                opts_html.append(f"<span class='{cls}'><b>({html.escape(lt)})</b> {html.escape(txt)}</span>")

            ans_head = f"Ans: ({html.escape(q['ans_letter'])}) {html.escape(q['ans_text'])}"
            note_h = f"<div class='disc-note'>Note: {html.escape(q['note'])}</div>" if q.get("note") else ""

            cards.append(
                f"<div class='q-card{rep_cls}'>"
                f"<div class='q-meta'>{p_badge} {exam_tag} {topic_tag} {rep_tag}</div>"
                f"<div class='q-stem'>{q_body}</div>"
                f"<div class='opts-row'>{''.join(opts_html)}</div>"
                f"<div class='ans-bar'><span class='ans-lbl'>{ans_head}</span> &mdash; {html.escape(q['explanation'])}{note_h}</div>"
                f"</div>"
            )
        sections_html.append(sub_head + "".join(cards))

    full_html = (
        f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"
        + cover_html
        + "".join(sections_html)
        + "</body></html>"
    )
    return full_html, sec_meta


def build_year_pdf(yr: str) -> str:
    qs = json.loads((RAW / f"stet_{yr}.json").read_text(encoding="utf-8"))
    os.makedirs(STET_DIR, exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    html_p = os.path.join(TEMP_DIR, f"_stet_{yr}.html")
    raw_pdf = os.path.join(TEMP_DIR, f"_stet_{yr}_raw.pdf")
    out_pdf = os.path.join(STET_DIR, f"STET_ALL_PYQs_{yr}.pdf")

    full_html, sec_meta = build_year_html(yr, qs)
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

    # Resolve internal clickable TOC targets
    anchor_pages: dict[int, int] = {}
    for lnk in doc[0].get_links():
        if "page" in lnk and "rect" in lnk:
            txt = doc[0].get_textbox(lnk["rect"]).strip()
            for sid, aid, sname, _ in sec_meta:
                if txt and txt in sname:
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

    toc = [[1, f"Bihar STET {yr} CS PYQ Compendium (Summary & TOC)", 1]]
    for pg, sid, sname, _ in sec_starts:
        toc.append([2, f"CH {sid:02d}. {sname.split('. ', 1)[1]}", pg])

    n_shifts = len(YEAR_META[yr]["shifts"])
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
        tw.append(
            (28, 17),
            f"BPSC TRE 4.0  |  Bihar STET {yr} Computer Science PYQs With Answers ({n_shifts} Shifts • {len(qs)} Qs)",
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
            f"BPSC TRE 4.0 Computer Science  |  STET {yr} All Shifts Official CS PYQs With Answers  |  Rajkumar Sharma",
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

    d_chk = pymupdf.open(out_pdf)
    sz = os.path.getsize(out_pdf) / 1048576.0
    print(f"BUILT: {out_pdf} | pages={len(d_chk)} | toc={len(d_chk.get_toc())} | qs={len(qs)} | sizeMB={sz:.2f}")
    d_chk.close()
    return out_pdf


def main() -> None:
    for yr in ("2026", "2025", "2024", "2023"):
        build_year_pdf(yr)


if __name__ == "__main__":
    main()
