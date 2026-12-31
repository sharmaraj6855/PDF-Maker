"""
Generate: f:\\PDF Maker\\BPSC TRE 4.0\\BPSC_ALL_PYQs_With_Answers.pdf
Complete Subject-Wise Verified CS PYQ Bank (BPSC TRE 1.0, TRE 2.0, TRE 3.0 = 240 Qs).
Strict Cambria typography, MIMP/IMP/PYQ badges, clickable Subject TOC & bookmarks,
centered summary tables, TRE 1.0 Q92 inline SVG logic circuit, and Rajkumar Sharma footer.
"""
from __future__ import annotations

import html
import json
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

RAW = Path(r"f:\PDF Maker\temp\pyq_raw")
OUT_PDF = os.path.join(BPSC_ROOT, "BPSC_ALL_PYQs_With_Answers.pdf")

SUBJECTS = [
    (1, "Programming & OOP (C, C++, Java, Python)", "MIMP"),
    (2, "Data Structures & Algorithms", "MIMP"),
    (3, "Operating Systems", "MIMP"),
    (4, "Computer Networks", "MIMP"),
    (5, "Database Management System (DBMS)", "MIMP"),
    (6, "Structured Query Language (SQL)", "MIMP"),
    (7, "Digital Logic & Number Systems", "MIMP"),
    (8, "Computer Organization & Architecture (COA)", "MIMP"),
    (9, "Software Engineering", "IMP"),
    (10, "Data Handling Using Pandas", "IMP"),
    (11, "Theory of Computation (TOC)", "IMP"),
    (12, "Society, Law & Cyber Ethics", "IMP"),
    (13, "Web Technologies (HTML, CSS, JS)", "IMP"),
    (14, "IoT & Emerging Trends", "IMP"),
    (15, "Artificial Intelligence", "IMP"),
    (16, "E-Commerce", "IMP"),
    (17, "Multimedia Systems", "IMP"),
]


def svg_tre1_q92_circuit() -> str:
    """Clean 3D-styled Cambria vector diagram of TRE 1.0 Series-A Q92 Logic Circuit."""
    return (
        "<svg viewBox='0 0 430 108' width='360' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>"
        "<defs><linearGradient id='g1' x1='0' y1='0' x2='0' y2='1'>"
        "<stop offset='0%' stop-color='#EFF6FF'/><stop offset='100%' stop-color='#DBEAFE'/></linearGradient></defs>"
        "<rect x='1' y='1' width='428' height='106' rx='7' fill='#F8FAFC' stroke='#CBD5E1'/>"
        "<text x='215' y='14' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0F294A'>Official Booklet Q92 Logic Circuit (OR followed by 3 AND Gates)</text>"
        # Input Labels
        "<text x='18' y='30' font-size='9.5' font-weight='700' fill='#0F294A'>A</text>"
        "<text x='18' y='44' font-size='9.5' font-weight='700' fill='#0F294A'>B</text>"
        "<text x='18' y='60' font-size='9.5' font-weight='700' fill='#0F294A'>C</text>"
        "<text x='18' y='77' font-size='9.5' font-weight='700' fill='#0F294A'>D</text>"
        "<text x='18' y='94' font-size='9.5' font-weight='700' fill='#0F294A'>E</text>"
        # Lines into OR gate
        "<line x1='30' y1='27' x2='68' y2='27' stroke='#0F294A' stroke-width='1.4'/>"
        "<line x1='30' y1='41' x2='68' y2='41' stroke='#0F294A' stroke-width='1.4'/>"
        # OR Gate 1 (A+B)
        "<path d='M 64 21 Q 75 34 64 47 Q 86 47 98 34 Q 86 21 64 21 Z' fill='url(#g1)' stroke='#0369A1' stroke-width='1.5'/>"
        "<text x='80' y='37' text-anchor='middle' font-size='8' font-weight='700' fill='#0369A1'>OR</text>"
        # Wire from OR to AND1 + C wire
        "<polyline points='98,34 128,34 128,43 145,43' fill='none' stroke='#0F294A' stroke-width='1.4'/>"
        "<line x1='30' y1='57' x2='145' y2='57' stroke='#0F294A' stroke-width='1.4'/>"
        # AND Gate 1
        "<path d='M 145 36 L 163 36 A 14 14 0 0 1 163 64 L 145 64 Z' fill='url(#g1)' stroke='#0F294A' stroke-width='1.5'/>"
        "<text x='158' y='53' text-anchor='middle' font-size='7.8' font-weight='700' fill='#0F294A'>AND</text>"
        # Wire from AND1 to AND2 + D wire
        "<polyline points='177,50 202,50 202,60 218,60' fill='none' stroke='#0F294A' stroke-width='1.4'/>"
        "<line x1='30' y1='74' x2='218' y2='74' stroke='#0F294A' stroke-width='1.4'/>"
        # AND Gate 2
        "<path d='M 218 53 L 236 53 A 14 14 0 0 1 236 81 L 218 81 Z' fill='url(#g1)' stroke='#0F294A' stroke-width='1.5'/>"
        "<text x='231' y='70' text-anchor='middle' font-size='7.8' font-weight='700' fill='#0F294A'>AND</text>"
        # Wire from AND2 to AND3 + E wire
        "<polyline points='250,67 276,67 276,77 292,77' fill='none' stroke='#0F294A' stroke-width='1.4'/>"
        "<line x1='30' y1='91' x2='292' y2='91' stroke='#0F294A' stroke-width='1.4'/>"
        # AND Gate 3
        "<path d='M 292 70 L 310 70 A 14 14 0 0 1 310 98 L 292 98 Z' fill='url(#g1)' stroke='#059669' stroke-width='1.6'/>"
        "<text x='305' y='87' text-anchor='middle' font-size='7.8' font-weight='700' fill='#059669'>AND</text>"
        # Final output
        "<line x1='324' y1='84' x2='350' y2='84' stroke='#059669' stroke-width='1.6'/>"
        "<text x='355' y='87' font-size='9.5' font-weight='700' fill='#059669'>Y = C(A+B)DE</text>"
        "</svg>"
    )


def format_question_html(idx: int, q_text: str) -> str:
    """Detect embedded C/C++/Java/SQL multi-line code or clean single text cleanly with inline idx."""
    lines = q_text.strip().splitlines()
    code_markers = ("#include", "int main", "void main", "class ", "public void", "int a", "int i =", "int *ptr", "cout", "printf", "return ")
    if len(lines) >= 2 and any(m in q_text for m in code_markers):
        lead, code_lines = [], []
        in_code = False
        for ln in lines:
            if not in_code and any(m in ln for m in code_markers):
                in_code = True
            if in_code:
                code_lines.append(ln)
            else:
                lead.append(ln)
        tail = []
        if code_lines and any(code_lines[-1].strip().endswith(x) for x in ("?", "is", "prints", "following?")) and not code_lines[-1].strip().endswith(";"):
            tail.append(code_lines.pop())
        out = f"<span><b>{idx}.</b> {html.escape(' '.join(lead))}</span>" if lead else f"<span><b>{idx}.</b></span>"
        if code_lines:
            out += f"<pre class='code-blk'>{html.escape(chr(10).join(code_lines))}</pre>"
        if tail:
            out += f"<div style='margin-top:2px'>{html.escape(' '.join(tail))}</div>"
        return out
    return f"<span><b>{idx}.</b> {html.escape(' '.join(ln.strip() for ln in lines))}</span>"


CSS = """
  @page { size: A4; margin: 12.2mm 10.5mm 12.5mm 10.5mm; }
  * { box-sizing: border-box; }
  body {
    font-family: 'Cambria', Georgia, serif;
    font-size: 9.15pt; line-height: 1.34; color: #1E293B; margin: 0; padding: 0;
  }
  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #0369A1 56%, #0D7377 100%);
    color: #FFFFFF; border-radius: 9px; padding: 9px 14px; margin-bottom: 6px;
    border-bottom: 3.5px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.4pt; letter-spacing: 0.4px; color: #BAE6FD; font-weight: 700; margin-bottom: 3px;
  }
  .banner h1 { margin: 0; font-size: 14.8pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .banner p { margin: 3px 0 0; font-size: 8.1pt; color: #E0F2FE; }
  .pill {
    background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.42);
    padding: 1.5px 9px; border-radius: 999px; font-size: 7.0pt; color: #FFFFFF; font-weight: 700; white-space: nowrap;
  }

  .kpi-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin-bottom: 6px; }
  .kpi {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0369A1;
    border-radius: 6px; padding: 5px 8px; text-align: center;
  }
  .kpi.em { border-top-color: #059669; background: #ECFDF5; }
  .kpi.vi { border-top-color: #7C3AED; background: #F5F3FF; }
  .kpi-lbl { font-size: 7.2pt; font-weight: 700; color: #475569; text-transform: uppercase; }
  .kpi-val { font-size: 11.4pt; font-weight: 700; color: #0F294A; margin-top: 1px; }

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
  table { width: 100%; border-collapse: collapse; margin: 3px 0; font-size: 8.0pt; }
  th {
    background: #0F294A; color: #FFFFFF; padding: 3.2px 5px;
    text-align: center !important; vertical-align: middle !important; border: 1px solid #0F294A; font-weight: 700;
  }
  td {
    padding: 2.7px 5px; border: 1px solid #CBD5E1;
    text-align: center !important; vertical-align: middle !important;
  }
  tr:nth-child(even) td { background: #F8FAFC; }
  a.toc-lnk { color: #1D4ED8; text-decoration: none; font-weight: 700; }

  .note-box {
    background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C;
    border-radius: 6px; padding: 5.5px 9px; margin-top: 5px; font-size: 8.1pt; line-height: 1.3;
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
    border-radius: 6.5px; padding: 5.8px 9.5px; margin-bottom: 5.5px; break-inside: avoid;
  }
  .q-card.is-rep { border-left-color: #059669; }
  .q-meta {
    display: flex; flex-wrap: wrap; gap: 4px; align-items: center;
    border-bottom: 1px solid #E2E8F0; padding-bottom: 3px; margin-bottom: 3.5px;
  }
  .q-stem { font-size: 9.15pt; font-weight: 700; color: #0F172A; margin-bottom: 3.5px; }
  pre.code-blk {
    font-family: 'Cambria', Georgia, serif !important; font-size: 7.9pt; line-height: 1.22;
    background: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1; border-left: 3.5px solid #0369A1;
    border-radius: 4px; padding: 3.5px 7px; margin: 3px 0; white-space: pre-wrap; font-weight: 400;
  }
  code {
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2.5px; border-radius: 3px; font-size: 7.8pt;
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
  .ans-bar.del { background: #FFF1F2; border-left-color: #DC2626; }
  .ans-lbl { color: #047857; font-weight: 700; }
  .ans-lbl.del { color: #B91C1C; }
  .disc-note { font-size: 7.55pt; color: #9A3412; font-weight: 700; margin-top: 1.5px; }
  .svg-wrap { text-align: center; margin: 3px 0; }
"""


def build_html(qs: list[dict]) -> tuple[str, list[tuple[int, str, str, str]]]:
    # Group questions per subject
    by_sub: dict[int, list[dict]] = {sid: [] for sid, _, _ in SUBJECTS}
    for q in qs:
        by_sub[q["subject_id"]].append(q)

    # Summary TOC Table Rows
    toc_rows = []
    sec_meta = []
    for sid, sname, prio in SUBJECTS:
        sub = by_sub[sid]
        c1 = sum(1 for q in sub if q["exam"] == "BPSC TRE 1.0")
        c2 = sum(1 for q in sub if q["exam"] == "BPSC TRE 2.0")
        c3 = sum(1 for q in sub if q["exam"] == "BPSC TRE 3.0")
        rep_n = sum(1 for q in sub if q["repeated_cluster"])
        aid = f"sec_{sid}"
        sec_meta.append((sid, aid, f"{sid}. {sname}", prio))
        badge_cell = pcluster() if prio == "MIMP" else f"{pb('IMP')} {pb('PYQ')}"
        rep_str = f"{rep_n} Repeated" if rep_n else ("0 in T1–3 (TRE 4 Focus)" if len(sub) == 0 else "Core Concept")
        toc_rows.append(
            f"<tr><td><b>{sid}</b></td>"
            f"<td><a class='toc-lnk' href='#{aid}'>{html.escape(sname)}</a></td>"
            f"<td>{c1}</td><td>{c2}</td><td>{c3}</td><td><b>{len(sub)}</b></td>"
            f"<td>{rep_str}</td><td>{badge_cell}</td></tr>"
        )
    toc_rows.append(
        "<tr style='background:#EFF6FF;font-weight:700'><td colspan='2'><b>TOTAL VERIFIED CS QUESTIONS (PART III / CORE)</b></td>"
        "<td><b>80</b></td><td><b>80</b></td><td><b>80</b></td><td><b>240</b></td>"
        "<td><b>3 Full Cycles</b></td><td>" + pcluster() + "</td></tr>"
    )

    cover_html = f"""
    <div class="banner">
      <div class="banner-top">
        <span>BPSC TRE 4.0 (PGT COMPUTER SCIENCE) &nbsp;|&nbsp; OFFICIAL VERIFIED PYQ COMPENDIUM</span>
        <span class="pill">TRE 1.0 + TRE 2.0 + TRE 3.0 • 240 VERIFIED QUESTIONS</span>
      </div>
      <h1>BPSC All Previous Year CS Questions With Answers (TRE 1.0 – 3.0)</h1>
      <p>Complete Subject-Wise Archive: TRE 1.0 (26 Aug 2023) &bull; TRE 2.0 (15 Dec 2023) &bull; TRE 3.0 (22 Jul 2024) &bull; Official Key Verified &amp; Explained</p>
    </div>

    <div class="kpi-row">
      <div class="kpi"><div class="kpi-lbl">Total Core CS PYQs</div><div class="kpi-val">240 Questions</div></div>
      <div class="kpi em"><div class="kpi-lbl">Official Exams Covered</div><div class="kpi-val">TRE 1.0 &bull; 2.0 &bull; 3.0</div></div>
      <div class="kpi vi"><div class="kpi-lbl">Subject Organization</div><div class="kpi-val">17 Syllabus Sections</div></div>
      <div class="kpi"><div class="kpi-lbl">Verification Standard</div><div class="kpi-val">Official Keys + CS Check</div></div>
    </div>

    <div class="toc-card">
      <h2>Subject-Wise PYQ Distribution &amp; Clickable Quick Navigation (Click Subject to Jump)</h2>
      <table>
        <tr><th>#</th><th>Subject Name (Clickable TOC)</th><th>TRE 1.0</th><th>TRE 2.0</th><th>TRE 3.0</th><th>Total</th><th>Repeat Pattern</th><th>Priority</th></tr>
        {''.join(toc_rows)}
      </table>
      <div class="note-box">
        <b>Official Key Verification Notes (100% Transparent):</b>
        (1) <b>BPSC TRE 1.0 (26.08.2023, Advt. 26/2023, Series-A Q41–Q120):</b> Reconciled against Official BPSC Final Answer Key; <b>Q84</b> (<code>q1.offer(x)</code>) was officially <b>Deleted</b>; on <b>Q75</b> (Infix-to-Postfix complexity <code>O(N)</code>) &amp; <b>Q103</b> (C++ struct vs class), both verified CS truth and Official Key markings <code>(B)</code>/<code>(D)</code> are noted cleanly.
        (2) <b>BPSC TRE 2.0 (15.12.2023, Advt. 27/2023, Series-A Q71–Q150):</b> Reconciled directly against Official BPSC TRE 2.0 Series-A Final Answer Key (including <code>Q73: 4 GB</code>, <code>Q76: D</code>, <code>Q94: D</code>, <code>Q99: D</code>, <code>Q104: Deleted</code>, <code>Q105: E [FIRST20SECOND no spaces]</code>, <code>Q106: B [character output]</code>, <code>Q118: D</code>).
        (3) <b>BPSC TRE 3.0 (22.07.2024, Advt. 22/2024, Set-E Q71–Q150):</b> Reconciled against Set-E Official Final Key including <code>(D)</code>/<code>(E)</code> traps and official notes (<code>Q91/E</code>, <code>Q93/E</code>, <code>Q115/A</code>).
      </div>
    </div>
    """

    sections_html = []
    for sid, sname, prio in SUBJECTS:
        sub = by_sub[sid]
        aid = f"sec_{sid}"
        sec_badge = pb(prio) + " " + pb("PYQ")
        pb_style = "page-break-before:always;break-before:page" if sid <= 9 else "margin-top:10px"
        sub_head = (
            f"<div class='sec-banner' id='{aid}' style='{pb_style}'>"
            f"<div><h2>CH {sid:02d}. {html.escape(sname)}</h2>"
            f"<div class='sec-sub'>{len(sub)} Verified Official PYQs across BPSC TRE 1.0 (2023), TRE 2.0 (2023) &amp; TRE 3.0 (2024)</div></div>"
            f"<div>{sec_badge}</div></div>"
        )
        if not sub:
            empty_card = (
                "<div class='q-card'>"
                "<div class='q-meta'><span class='tag-topic'>Syllabus Coverage Note</span> " + pb("IMP") + "</div>"
                "<div class='q-stem'>Zero direct Pandas API questions were asked in BPSC TRE 1.0 (2023), TRE 2.0 (2023), or TRE 3.0 (2024) Core CS papers.</div>"
                "<div class='ans-bar'><span class='ans-lbl'>TRE 4.0 Preparation Note:</span> Data Handling using Pandas (<code>Series</code>, <code>DataFrame</code>, <code>loc/iloc</code>, <code>read_csv</code>, <code>isna/fillna</code>, <code>groupby</code>) is part of the Class 11–12 IP / STET Unit syllabus and is strongly recommended for TRE 4.0 readiness. Refer to <code>10.Data_Handling_using_Pandas/Pandas_Notes.pdf</code> and <code>Pandas_Cheat.pdf</code>.</div>"
                "</div>"
            )
            sections_html.append(sub_head + empty_card)
            continue

        cards = []
        for idx, q in enumerate(sub, 1):
            rep_cls = " is-rep" if q["repeated_cluster"] else ""
            p_badge = pb(q["priority"]) + " " + pb("PYQ")
            exam_tag = f"<span class='tag-exam'>{html.escape(q['exam'])} &bull; {html.escape(q['year'])} &bull; Q{q['qno']}</span>"
            topic_tag = f"<span class='tag-topic'>{html.escape(q['topic'])}</span>"
            rep_tag = f"<span class='tag-rep'>Repeated: {html.escape(q['repeated_cluster'])}</span>" if q["repeated_cluster"] else ""

            q_body = format_question_html(idx, q["question"])
            svg_h = f"<div class='svg-wrap'>{svg_tre1_q92_circuit()}</div>" if q.get("has_svg_q92") else ""

            opts_html = []
            for lt, txt in q["options"]:
                cls = "opt-item opt-ok" if lt == q["ans_letter"] else "opt-item"
                opts_html.append(f"<span class='{cls}'><b>({html.escape(lt)})</b> {html.escape(txt)}</span>")

            is_del = q["ans_letter"] == "DELETED"
            ans_cls = "ans-bar del" if is_del else "ans-bar"
            lbl_cls = "ans-lbl del" if is_del else "ans-lbl"
            ans_head = "DELETED BY OFFICIAL KEY" if is_del else f"Ans: ({html.escape(q['ans_letter'])}) {html.escape(q['ans_text'])}"
            note_h = f"<div class='disc-note'>Note: {html.escape(q['note'])}</div>" if q["note"] else ""

            cards.append(
                f"<div class='q-card{rep_cls}'>"
                f"<div class='q-meta'>{p_badge} {exam_tag} {topic_tag} {rep_tag}</div>"
                f"<div class='q-stem'>{q_body}</div>"
                f"{svg_h}"
                f"<div class='opts-row'>{''.join(opts_html)}</div>"
                f"<div class='{ans_cls}'><span class='{lbl_cls}'>{ans_head}</span> &mdash; {html.escape(q['explanation'])}{note_h}</div>"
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


def main() -> None:
    qs = json.loads((RAW / "all_240_pyqs.json").read_text(encoding="utf-8"))
    assert len(qs) == 240, f"Expected 240, got {len(qs)}"

    os.makedirs(TEMP_DIR, exist_ok=True)
    html_p = os.path.join(TEMP_DIR, "_all_pyqs.html")
    raw_pdf = os.path.join(TEMP_DIR, "_all_pyqs_raw.pdf")

    full_html, sec_meta = build_html(qs)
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

    # Map each section anchor target page via internal links on Page 1
    anchor_pages: dict[int, int] = {}
    for lnk in doc[0].get_links():
        if "page" in lnk and "rect" in lnk:
            txt = doc[0].get_textbox(lnk["rect"]).strip()
            for sid, aid, sname, _ in sec_meta:
                if txt and txt in sname:
                    anchor_pages[sid] = lnk["page"] + 1  # 1-indexed
                    break

    # Resolve section page ranges
    sec_starts: list[tuple[int, int, str, str]] = []
    for sid, aid, sname, prio in sec_meta:
        pg = anchor_pages.get(sid)
        if pg is None:
            for pi, page in enumerate(doc, 1):
                if f"CH {sid:02d}." in page.get_text():
                    pg = pi
                    break
        sec_starts.append((pg or 2, sid, sname, prio))

    # Build outline TOC bookmarks
    toc = [[1, "BPSC TRE 1.0–3.0 CS PYQ Compendium (Summary & TOC)", 1]]
    for pg, sid, sname, _ in sec_starts:
        toc.append([2, f"CH {sid:02d}. {sname.split('. ', 1)[1]}", pg])

    # Stamp header, top-right CH XX • PRIO badge, and clean footer on every page
    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        # Determine active chapter on this page
        ch_id, ch_prio = 0, "PYQ"
        for spg, sid, _, sprio in sec_starts:
            if spg <= pi:
                ch_id, ch_prio = sid, sprio
        ch_label = f"CH {ch_id:02d}" if ch_id > 0 else "TOC"

        # Top hairline + title
        sh = pg.new_shape()
        sh.draw_line((28, 22), (r.width - 28, 22))
        sh.finish(color=(0.82, 0.86, 0.92), width=0.6)
        sh.commit(overlay=True)

        tw = pymupdf.TextWriter(r)
        tw.append(
            (28, 17),
            "BPSC TRE 4.0  |  All Verified Computer Science PYQs With Answers (TRE 1.0, 2.0 & 3.0)",
            font=f_reg,
            fontsize=7.6,
        )
        tw.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)

        _stamp_top_right(pg, f_bld, ch_label, ch_prio)

        # Bottom hairline + Rajkumar Sharma footer (no "Complete Notes", no "RKS")
        sh2 = pg.new_shape()
        sh2.draw_line((28, r.height - 24), (r.width - 28, r.height - 24))
        sh2.finish(color=(0.78, 0.83, 0.90), width=0.7)
        sh2.commit(overlay=True)

        tw_f = pymupdf.TextWriter(r)
        tw_f.append(
            (28, r.height - 13),
            "BPSC TRE 4.0 Computer Science  |  TRE 1.0, 2.0 & 3.0 Verified PYQs With Answers  |  Rajkumar Sharma",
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
    tmp_out = OUT_PDF + ".tmp.pdf"
    doc.save(tmp_out, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp_out, OUT_PDF)

    d_chk = pymupdf.open(OUT_PDF)
    sz = os.path.getsize(OUT_PDF) / 1048576.0
    print(f"BUILT: {OUT_PDF} | pages={len(d_chk)} | toc={len(d_chk.get_toc())} | sizeMB={sz:.2f}")


if __name__ == "__main__":
    main()
