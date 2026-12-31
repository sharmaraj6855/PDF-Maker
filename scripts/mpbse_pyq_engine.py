"""
MP Board (MPBSE) Class 12 Previous Year Question Papers & Verified Answers Engine.
Generates: f:/PDF Maker/DEMO/MP_Board_Class12_ALL_PYQs_With_Answers.pdf
Matches the exact structure, formatting, and presentation style of BPSC_ALL_PYQs_With_Answers.pdf:
  - Navy/Cobalt/Teal Hero Banner, 4 KPI Cards, Subject-Wise & Year-Wise Clickable TOC
  - Glowing MIMP / IMP / PYQ Badges, Centered Tables, Section & Answer Key Banners
  - For each Subject -> Year (2026, 2025, 2024): Complete Question Paper first,
    followed immediately on a clean page break by Verified Answers & Detailed Explanations.
  - Bilingual Cambria + Nirmala UI Devanagari typography, 3-level bookmarks,
    transparent top-right page header tag, and Rajkumar Sharma footer.
"""
from __future__ import annotations

import html
import os
import re
import subprocess
from pathlib import Path

import pymupdf

ROOT = r"f:\PDF Maker"
DEMO_DIR = os.path.join(ROOT, "DEMO")
OUT_PDF = os.path.join(DEMO_DIR, "MP_Board_Class12_ALL_PYQs_With_Answers.pdf")
TEMP_DIR = os.path.join(ROOT, "temp", "mpboard_build")

CAMBRIA_REG = r"C:\Windows\Fonts\cambria.ttc"
CAMBRIA_BLD = r"C:\Windows\Fonts\cambriab.ttf"


def _find_chrome() -> str:
    for p in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ):
        if os.path.exists(p):
            return p
    raise FileNotFoundError("Chrome/Edge not found for headless PDF rendering.")


def _uri(path: str) -> str:
    return Path(path).resolve().as_uri()


def pb(kind: str) -> str:
    k = kind.upper().strip()
    if k == "MIMP":
        return "<span class='pb pb-mimp'>MIMP</span>"
    if k == "IMP":
        return "<span class='pb pb-imp'>IMP</span>"
    return "<span class='pb pb-pyq'>PYQ</span>"


def pcluster() -> str:
    return (
        "<span class='pb3-wrap'>"
        "<span class='pb3 pb3-m'>MIMP</span>"
        "<span class='pb3 pb3-i'>IMP</span>"
        "<span class='pb3 pb3-p'>PYQ</span>"
        "</span>"
    )


CSS = """
  @page { size: A4; margin: 12.2mm 10.5mm 12.5mm 10.5mm; }
  * { box-sizing: border-box; }
  body {
    font-family: 'Cambria', 'Nirmala UI', Georgia, serif;
    font-size: 9.15pt; line-height: 1.36; color: #1E293B; margin: 0; padding: 0;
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
  .banner h1 { margin: 0; font-size: 14.4pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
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
  .kpi.am { border-top-color: #D97706; background: #FFFBEB; }
  .kpi-lbl { font-size: 7.2pt; font-weight: 700; color: #475569; text-transform: uppercase; }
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
  .tag-marks { background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; padding: 0.8px 6px; border-radius: 4px; font-size: 6.7pt; font-weight: 700; }
  .tag-topic { background: #E0F2FE; color: #0369A1; border: 1px solid #BAE6FD; padding: 0.8px 6px; border-radius: 4px; font-size: 6.8pt; font-weight: 700; }

  .toc-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0F294A;
    border-radius: 7px; padding: 7px 10px; margin-bottom: 6px;
  }
  .toc-card h2 { margin: 0 0 4px; font-size: 10.4pt; color: #0F294A; }
  table { width: 100%; border-collapse: collapse; margin: 3px 0; font-size: 8.0pt; }
  th {
    background: #0F294A; color: #FFFFFF; padding: 3.4px 5px;
    text-align: center !important; vertical-align: middle !important; border: 1px solid #0F294A; font-weight: 700;
  }
  td {
    padding: 3.0px 5px; border: 1px solid #CBD5E1;
    text-align: center !important; vertical-align: middle !important;
  }
  tr:nth-child(even) td { background: #F8FAFC; }
  a.toc-lnk { color: #1D4ED8; text-decoration: none; font-weight: 700; }
  .yr-lnk {
    display: inline-block; padding: 1px 4px; margin: 1px 1.5px; border-radius: 4px;
    background: #EFF6FF; border: 1px solid #BFDBFE; color: #1D4ED8; font-size: 6.95pt;
    font-weight: 700; text-decoration: none; white-space: nowrap;
  }
  .yr-lnk.ans { background: #ECFDF5; border-color: #A7F3D0; color: #047857; }
  code {
    font-family: 'Cambria', 'Nirmala UI', Georgia, serif !important; font-weight: 700;
    color: #9F1239; background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2.5px;
    border-radius: 3px; font-size: 7.8pt;
  }

  .note-box {
    background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C;
    border-radius: 6px; padding: 5.5px 9px; margin-top: 5px; font-size: 7.95pt; line-height: 1.32;
  }
  .src-box {
    background: #F0F9FF; border: 1px solid #BAE6FD; border-left: 4px solid #0369A1;
    border-radius: 6px; padding: 5.5px 9px; margin-top: 5px; font-size: 7.95pt; line-height: 1.32;
  }

  .sec-banner {
    background: linear-gradient(90deg, #0F294A 0%, #0369A1 72%, #0D7377 100%);
    color: #FFFFFF; border-radius: 7px; padding: 6px 12px; margin: 0 0 6px;
    display: flex; justify-content: space-between; align-items: center;
    page-break-after: avoid; break-after: avoid; border-bottom: 2.5px solid #F59E0B;
  }
  .sec-banner h2 { margin: 0; font-size: 11.4pt; color: #FFFFFF; }
  .sec-sub { font-size: 7.45pt; color: #BAE6FD; font-weight: 700; }

  .ans-banner {
    background: linear-gradient(90deg, #064E3B 0%, #059669 75%, #0D9488 100%);
    color: #FFFFFF; border-radius: 7px; padding: 6px 12px; margin: 0 0 6px;
    display: flex; justify-content: space-between; align-items: center;
    page-break-after: avoid; break-after: avoid; border-bottom: 2.5px solid #34D399;
  }
  .ans-banner h2 { margin: 0; font-size: 11.2pt; color: #FFFFFF; }
  .ans-sub { font-size: 7.45pt; color: #D1FAE5; font-weight: 700; }

  .paper-hdr {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-left: 4px solid #0F294A;
    border-radius: 6px; padding: 5.5px 9px; margin-bottom: 6px; font-size: 8.1pt;
  }
  .paper-hdr-grid {
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; margin-bottom: 4px; text-align: center;
  }
  .ph-box { background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 4px; padding: 2.5px 4px; }
  .ph-k { font-size: 6.8pt; color: #64748B; font-weight: 700; text-transform: uppercase; }
  .ph-v { font-size: 8.4pt; color: #0F294A; font-weight: 700; }
  .instr-list { margin: 2px 0 0; padding-left: 15px; font-size: 7.75pt; color: #334155; }
  .instr-list li { margin: 0.5px 0; }

  .q-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0369A1;
    border-radius: 6px; padding: 5.5px 9px; margin-bottom: 5px; break-inside: avoid;
  }
  .q-card.allow-split { break-inside: auto; }
  .q-meta {
    display: flex; flex-wrap: wrap; gap: 4px; align-items: center;
    border-bottom: 1px solid #E2E8F0; padding-bottom: 2.5px; margin-bottom: 3.5px;
  }
  .q-stem { font-size: 8.95pt; color: #0F172A; line-height: 1.38; }
  .or-sep {
    text-align: center; font-weight: 700; color: #B45309; background: #FFFBEB;
    border: 1px dashed #FCD34D; border-radius: 4px; padding: 1px 6px; margin: 3.5px 0; font-size: 7.6pt;
  }

  .a-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #059669;
    border-radius: 6px; padding: 5.5px 9px; margin-bottom: 5px; break-inside: avoid;
  }
  .a-card.allow-split { break-inside: auto; }
  .ans-bar {
    background: #F0FDF4; border-left: 3.5px solid #059669; border-radius: 4px;
    padding: 3.5px 7px; font-size: 8.35pt; color: #1E293B; margin-top: 2.5px; line-height: 1.36;
  }
  .ans-lbl { color: #047857; font-weight: 700; }

  .passage-box {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-radius: 5px;
    padding: 5px 8px; margin: 3px 0 4px; font-size: 8.35pt; color: #334155; line-height: 1.36;
  }
  .sub-list { margin: 2px 0; padding-left: 14px; font-size: 8.55pt; }
  .sub-list li { margin: 2px 0; }
  .opt-inline { display: flex; flex-wrap: wrap; gap: 3px 12px; font-size: 8.2pt; color: #334155; margin-top: 1px; }
  .match-tbl { width: 100%; border-collapse: collapse; font-size: 8.1pt; margin: 3px 0; }
  .match-tbl th { background: #1E3A5F; font-size: 7.8pt; padding: 2.5px 5px; }
  .match-tbl td { padding: 2.2px 5px; text-align: left !important; }
  .expr { font-family: 'Cambria', 'Nirmala UI', Georgia, serif; font-weight: 700; color: #0F294A; }
  .svg-wrap { text-align: center; margin: 4px 0; }
"""


def build_cover_pdf(subjects: list[dict]) -> str:
    """Build Page 1 Cover + Subject/Year TOC PDF using placeholder anchors replaced post-merge."""
    rows = []
    for sub in subjects:
        sid = sub["id"]
        sname = html.escape(sub["name"])
        code = html.escape(sub["code"])
        marks = html.escape(sub["max_marks"])
        prio = sub["prio"]
        badge = pcluster() if prio == "MIMP" else f"{pb(prio)} {pb('PYQ')}"

        yr_links_q = []
        yr_links_a = []
        for y in sub["years"]:
            yr = y["year"]
            # Use dummy external URL markers so PyMuPDF extracts exact link rects cleanly!
            yr_links_q.append(f"<a class='yr-lnk' href='https://nav.local/sub_{sid}_yr_{yr}_q'>{yr} Q</a>")
            yr_links_a.append(f"<a class='yr-lnk ans' href='https://nav.local/sub_{sid}_yr_{yr}_a'>{yr} Ans</a>")

        rows.append(
            f"<tr>"
            f"<td><b>{sid}</b></td>"
            f"<td><a class='toc-lnk' href='https://nav.local/sub_{sid}_yr_2026_q'>{sname}</a></td>"
            f"<td><b>{code}</b></td>"
            f"<td>{marks}</td>"
            f"<td>{''.join(yr_links_q)}</td>"
            f"<td>{''.join(yr_links_a)}</td>"
            f"<td>{badge}</td>"
            f"</tr>"
        )

    rows.append(
        "<tr style='background:#EFF6FF;font-weight:700'>"
        "<td colspan='2'><b>TOTAL OFFICIAL BOARD ARCHIVE</b></td>"
        "<td><b>5 Codes</b></td>"
        "<td><b>15 Papers + 15 Keys</b></td>"
        "<td><b>2026 • 2025 • 2024</b></td>"
        "<td><b>All Q.1–Q.23 Solved</b></td>"
        "<td>" + pcluster() + "</td>"
        "</tr>"
    )

    cover_html = f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
    <div class="banner">
      <div class="banner-top">
        <span>MP BOARD (MPBSE) CLASS XII • HIGHER SECONDARY MAIN EXAMINATION PYQ ARCHIVE</span>
        <span class="pill">2026 + 2025 + 2024 • 5 SUBJECTS • 15 COMPLETE PAPERS</span>
      </div>
      <h1>MP Board Class 12 Previous Year Question Papers With Answers (2024 – 2026)</h1>
      <p>Organized Subject-Wise &amp; Year-Wise (Paper Followed Immediately by Verified Solutions) &bull; Mathematics &bull; Physics &bull; Chemistry &bull; Hindi &bull; English</p>
    </div>

    <div class="kpi-row">
      <div class="kpi"><div class="kpi-lbl">Official Board Papers</div><div class="kpi-val">15 Full Papers</div></div>
      <div class="kpi em"><div class="kpi-lbl">Exam Years Covered</div><div class="kpi-val">2026 &bull; 2025 &bull; 2024</div></div>
      <div class="kpi vi"><div class="kpi-lbl">Core Class 12 Subjects</div><div class="kpi-val">5 Complete Streams</div></div>
      <div class="kpi am"><div class="kpi-lbl">Paper-to-Answer Flow</div><div class="kpi-val">Year Paper &rarr; Full Key</div></div>
    </div>

    <div class="toc-card">
      <h2>Subject-Wise &amp; Year-Wise Clickable Master Index (Click Any Subject, Paper, or Answer Key to Jump)</h2>
      <table>
        <tr>
          <th>CH</th><th>Subject Name (Click to Open)</th><th>Code</th><th>Pattern &amp; Marks</th>
          <th>Question Papers</th><th>Verified Answer Keys</th><th>Priority</th>
        </tr>
        {''.join(rows)}
      </table>

      <div class="src-box">
        <b>Multi-Source Collection &amp; Answer Verification Record:</b>
        Original bilingual Main Examination booklets collected and verified across multiple educational archives including
        <b>MPBoardOnline</b> (official scanned booklets: Maths <code>264427/202504/I-0770</code>, Physics <code>265307/202535/I-0768</code>, Chemistry <code>265498/202543/I-0769</code>, Hindi <code>263508/202538/I-0751</code>, English <code>263697/202518/I-0752</code>),
        <b>SelfStudys</b>, <b>AglaSem Schools</b>, <b>MPBoardSolutions</b>, <b>PYQVault</b>, and official <b>NCERT Class XII</b> textbooks (Flamingo, Vistas, Aroh-2, Vitan-2, Mathematics, Physics, Chemistry).
      </div>

      <div class="note-box">
        <b>How to Use This Compendium Effectively:</b>
        (1) Every Subject chapter covers <b>2026 &rarr; 2025 &rarr; 2024</b> strictly in order.
        (2) Within each year, solve the <b>Complete Question Paper</b> (Q.1 Objectives through long-answer &amp; <code>OR</code> choices) cleanly first with <b>no answers printed alongside</b>.
        (3) Turn to the immediately following <b>Verified Answers &amp; Detailed Explanations</b> section citing exact <code>MP Board Year &bull; Q.No.</code> for step-by-step numerical derivations, IUPAC equations, and board marking points.
        (4) Where minor print discrepancies appear in English translations (e.g., <i>Chemistry 2024 Q.2(iv)</i>), the official MPBSE rule treating the <b>Hindi version as final</b> is explicitly noted.
      </div>
    </div>
    </body></html>"""

    os.makedirs(TEMP_DIR, exist_ok=True)
    html_p = os.path.join(TEMP_DIR, "_cover.html")
    pdf_p = os.path.join(TEMP_DIR, "_cover.pdf")
    Path(html_p).write_text(cover_html, encoding="utf-8")
    subprocess.run(
        [_find_chrome(), "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={pdf_p}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return pdf_p


def _render_question_block(yr: str, blk: dict) -> str:
    split_cls = " allow-split" if blk.get("allow_split") else ""
    marks = blk.get("marks", "1")
    topic = blk.get("topic", "Board Exam")
    return (
        f"<div class='q-card{split_cls}'>"
        f"<div class='q-meta'>"
        f"<span class='tag-exam'>MP Board {html.escape(yr)} &bull; {html.escape(blk['qnum'])}</span>"
        f"<span class='tag-topic'>{html.escape(topic)}</span>"
        f"<span class='tag-marks'>{html.escape(str(marks))} Marks</span>"
        f"</div>"
        f"<div class='q-stem'>{blk['body_html']}</div>"
        f"</div>"
    )


def _render_answer_block(yr: str, blk: dict) -> str:
    split_cls = " allow-split" if blk.get("allow_split") else ""
    prio = blk.get("prio", "IMP")
    topic = blk.get("topic", "Solution")
    return (
        f"<div class='a-card{split_cls}'>"
        f"<div class='q-meta'>"
        f"{pb(prio)} {pb('PYQ')} "
        f"<span class='tag-exam'>MP Board {html.escape(yr)} &bull; {html.escape(blk['qnum'])} Answer</span>"
        f"<span class='tag-topic'>{html.escape(topic)}</span>"
        f"</div>"
        f"<div class='ans-bar'>{blk['body_html']}</div>"
        f"</div>"
    )


def build_subject_pdf(sub: dict) -> tuple[str, dict[str, int]]:
    """
    Render one complete Subject (all 3 years: Question Paper -> Verified Answers) to PDF,
    returning (pdf_path, anchor_offsets_within_subject_pdf).
    """
    sid = sub["id"]
    sname = sub["name"]
    code = sub["code"]
    chunks = []

    for yidx, y in enumerate(sub["years"]):
        yr = y["year"]
        pcode = y["paper_code"]
        mmarks = y["max_marks"]
        dur = y["duration"]
        tqs = y.get("total_qs", sub["total_qs"])

        pb_q = "page-break-before:always;break-before:page" if yidx > 0 else ""
        q_anchor = f"ANCHOR_S{sid}_Y{yr}_Q"
        a_anchor = f"ANCHOR_S{sid}_Y{yr}_A"

        instr_li = "".join(f"<li>{i}</li>" for i in y["instructions"])
        q_cards = "".join(_render_question_block(yr, b) for b in y["q_blocks"])

        chunks.append(
            f"<div style='{pb_q}'>"
            f"<div class='sec-banner'>"
            f"<div><h2>CH {sid:02d}. {html.escape(sname)} &mdash; {yr} QUESTION PAPER</h2>"
            f"<div class='sec-sub'>Higher Secondary Main Examination {yr} &bull; Code {html.escape(code)} / {html.escape(pcode)} &bull; No Answers Shown Below</div></div>"
            f"<div>{pb(sub['prio'])} {pb('PYQ')}</div>"
            f"</div>"
            f"<span style='font-size:0.1pt;color:#FFFFFF'>{q_anchor}</span>"
            f"<div class='paper-hdr'>"
            f"<div class='paper-hdr-grid'>"
            f"<div class='ph-box'><div class='ph-k'>Exam Year &amp; Set</div><div class='ph-v'>{yr} Main ({html.escape(pcode)})</div></div>"
            f"<div class='ph-box'><div class='ph-k'>Subject &amp; Code</div><div class='ph-v'>{html.escape(sub['short'])} ({html.escape(code)})</div></div>"
            f"<div class='ph-box'><div class='ph-k'>Max Marks &amp; Time</div><div class='ph-v'>{mmarks} Marks &bull; {html.escape(dur)}</div></div>"
            f"<div class='ph-box'><div class='ph-k'>Total Questions</div><div class='ph-v'>{html.escape(tqs)}</div></div>"
            f"</div>"
            f"<ul class='instr-list'>{instr_li}</ul>"
            f"</div>"
            f"{q_cards}"
            f"</div>"
        )

        # Immediately following Verified Answers & Detailed Explanations (on clean new page)
        a_cards = "".join(_render_answer_block(yr, b) for b in y["a_blocks"])
        chunks.append(
            f"<div style='page-break-before:always;break-before:page'>"
            f"<div class='ans-banner'>"
            f"<div><h2>CH {sid:02d}. {html.escape(sname)} &mdash; {yr} VERIFIED ANSWERS &amp; EXPLANATIONS</h2>"
            f"<div class='ans-sub'>MP Board {yr} ({html.escape(pcode)}) &bull; Complete Step-by-Step Solutions &amp; Marking Key</div></div>"
            f"<div>{pb('MIMP')} {pb('PYQ')}</div>"
            f"</div>"
            f"<span style='font-size:0.1pt;color:#FFFFFF'>{a_anchor}</span>"
            f"{a_cards}"
            f"</div>"
        )

    full_html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(chunks)}</body></html>"
    html_p = os.path.join(TEMP_DIR, f"_sub_{sid}.html")
    pdf_p = os.path.join(TEMP_DIR, f"_sub_{sid}.pdf")
    Path(html_p).write_text(full_html, encoding="utf-8")
    subprocess.run(
        [_find_chrome(), "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={pdf_p}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    d = pymupdf.open(pdf_p)
    anchors: dict[str, int] = {}
    for pi, pg in enumerate(d):
        txt = pg.get_text()
        for y in sub["years"]:
            yr = y["year"]
            qk = f"sub_{sid}_yr_{yr}_q"
            ak = f"sub_{sid}_yr_{yr}_a"
            if f"ANCHOR_S{sid}_Y{yr}_Q" in txt and qk not in anchors:
                anchors[qk] = pi
            if f"ANCHOR_S{sid}_Y{yr}_A" in txt and ak not in anchors:
                anchors[ak] = pi
    d.close()
    return pdf_p, anchors


def _stamp_top_right(pg: pymupdf.Page, font_bld: pymupdf.Font, label: str, tag: str) -> None:
    r = pg.rect
    tag_u = tag.upper()
    tag_col = (0.02, 0.59, 0.41) if tag_u == "MIMP" else ((0.49, 0.23, 0.93) if tag_u == "PYQ" else (0.15, 0.39, 0.92))
    full_txt = f"{label} \u2022 {tag_u}"
    fs = 7.7
    w_ch = font_bld.text_length(f"{label} \u2022 ", fontsize=fs)
    w_tot = font_bld.text_length(full_txt, fontsize=fs)
    x0 = r.width - 28 - w_tot
    tw1 = pymupdf.TextWriter(r)
    tw1.append((x0, 17), f"{label} \u2022 ", font=font_bld, fontsize=fs)
    tw1.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)
    tw2 = pymupdf.TextWriter(r)
    tw2.append((x0 + w_ch, 17), tag_u, font=font_bld, fontsize=fs)
    tw2.write_text(pg, color=tag_col, overlay=True)
    sh = pg.new_shape()
    sh.draw_line((x0 - 2, 19.5), (r.width - 28, 19.5))
    sh.finish(color=tag_col, width=0.8)
    sh.commit(overlay=True)


def assemble_master_pdf(subjects: list[dict], out_path: str = OUT_PDF) -> dict:
    os.makedirs(TEMP_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    cov_pdf = build_cover_pdf(subjects)
    master = pymupdf.open(cov_pdf)
    assert len(master) == 1, f"Cover page spilled onto {len(master)} pages!"

    global_anchors: dict[str, int] = {}
    page_tags: dict[int, tuple[str, str]] = {0: ("INDEX", "PYQ")}
    toc = [[1, "MP Board Class 12 PYQ Compendium (Master Index)", 1]]

    for sub in subjects:
        sid = sub["id"]
        sub_pdf, local_anchors = build_subject_pdf(sub)
        start_idx = len(master)
        sdoc = pymupdf.open(sub_pdf)
        master.insert_pdf(sdoc)

        for k, rel_pg in local_anchors.items():
            global_anchors[k] = start_idx + rel_pg

        # Assign per-page headers accurately based on year paper vs answer sections
        sub_ranges: list[tuple[int, str, str]] = []
        for y in sub["years"]:
            yr = y["year"]
            qp = global_anchors[f"sub_{sid}_yr_{yr}_q"]
            ap = global_anchors[f"sub_{sid}_yr_{yr}_a"]
            sub_ranges.append((qp, f"CH {sid:02d} ({yr} Q)", sub["prio"]))
            sub_ranges.append((ap, f"CH {sid:02d} ({yr} ANS)", "PYQ"))

        for pi in range(start_idx, len(master)):
            lbl, tg = f"CH {sid:02d}", sub["prio"]
            for rp, rlbl, rtg in sub_ranges:
                if rp <= pi:
                    lbl, tg = rlbl, rtg
            page_tags[pi] = (lbl, tg)

        # Build 3-level bookmarks
        toc.append([1, f"CH {sid:02d}. {sub['name']}", start_idx + 1])
        for y in sub["years"]:
            yr = y["year"]
            qp = global_anchors[f"sub_{sid}_yr_{yr}_q"] + 1
            ap = global_anchors[f"sub_{sid}_yr_{yr}_a"] + 1
            toc.append([2, f"MP Board {yr} ({y['paper_code']})", qp])
            toc.append([3, f"{yr} Question Paper", qp])
            toc.append([3, f"{yr} Verified Answers & Explanations", ap])

        sdoc.close()

    # Wire clickable Page-1 links from placeholder nav.local URLs to actual page numbers!
    wired_links = 0
    for lnk in list(master[0].get_links()):
        uri = lnk.get("uri", "")
        if "nav.local/" in uri:
            key = uri.split("nav.local/", 1)[1].strip("/")
            if key in global_anchors:
                target_pg = global_anchors[key]
                rect = lnk["from"]
                master[0].delete_link(lnk)
                master[0].insert_link({"kind": pymupdf.LINK_GOTO, "from": rect, "page": target_pg, "to": pymupdf.Point(0, 0)})
                wired_links += 1

    # Stamp header hairlines, top-right badges, and clean footers
    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    tot = len(master)
    for pi, pg in enumerate(master, 1):
        r = pg.rect
        lbl, tg = page_tags.get(pi - 1, ("PYQ", "PYQ"))

        sh = pg.new_shape()
        sh.draw_line((28, 22), (r.width - 28, 22))
        sh.finish(color=(0.82, 0.86, 0.92), width=0.6)
        sh.commit(overlay=True)

        tw = pymupdf.TextWriter(r)
        tw.append(
            (28, 17),
            "MP Board (MPBSE) Class 12  |  Verified Previous Year Question Papers & Answers (2024–2026)",
            font=f_reg,
            fontsize=7.5,
        )
        tw.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)

        _stamp_top_right(pg, f_bld, lbl, tg)

        sh2 = pg.new_shape()
        sh2.draw_line((28, r.height - 24), (r.width - 28, r.height - 24))
        sh2.finish(color=(0.78, 0.83, 0.90), width=0.7)
        sh2.commit(overlay=True)

        tw_f = pymupdf.TextWriter(r)
        tw_f.append(
            (28, r.height - 13),
            "MP Board Class 12 PYQs With Answers (2024–2026)  |  Verified From Multiple Sources  |  Rajkumar Sharma",
            font=f_reg,
            fontsize=7.6,
        )
        tw_f.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)

        tw_p = pymupdf.TextWriter(r)
        pstr = f"Page {pi} of {tot}"
        pw = f_bld.text_length(pstr, fontsize=7.6)
        tw_p.append((r.width - 28 - pw, r.height - 13), pstr, font=f_bld, fontsize=7.6)
        tw_p.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)

    master.set_toc(toc)
    tmp_out = out_path + ".tmp.pdf"
    master.save(tmp_out, garbage=4, deflate=True)
    master.close()
    os.replace(tmp_out, out_path)

    return {
        "file": os.path.basename(out_path),
        "pages": tot,
        "toc": len(toc),
        "p1_links": wired_links,
        "sizeMB": round(os.path.getsize(out_path) / (1024 * 1024), 2),
    }


def build_subject_cover_pdf(sub: dict) -> str:
    """Build Page 1 Cover + Year-Wise Clickable Index for a single Subject PDF."""
    sid = sub["id"]
    sname = html.escape(sub["name"])
    short = html.escape(sub["short"])
    code = html.escape(sub["code"])
    prio = sub["prio"]

    rows = []
    for y in sub["years"]:
        yr = y["year"]
        pcode = html.escape(y["paper_code"])
        mm = y["max_marks"]
        tqs = html.escape(y.get("total_qs", sub["total_qs"]))
        badge = pcluster() if prio == "MIMP" else f"{pb(prio)} {pb('PYQ')}"
        rows.append(
            f"<tr>"
            f"<td><b>{yr} Main</b></td>"
            f"<td><b>{pcode}</b></td>"
            f"<td>{mm} Marks &bull; {tqs}</td>"
            f"<td><a class='yr-lnk' href='https://nav.local/sub_{sid}_yr_{yr}_q'>{yr} Question Paper</a></td>"
            f"<td><a class='yr-lnk ans' href='https://nav.local/sub_{sid}_yr_{yr}_a'>{yr} Verified Answers</a></td>"
            f"<td>{badge}</td>"
            f"</tr>"
        )

    rows.append(
        "<tr style='background:#EFF6FF;font-weight:700'>"
        "<td colspan='2'><b>COMPLETE 3-YEAR ARCHIVE (2024–2026)</b></td>"
        "<td><b>3 Full Main Papers + 3 Answer Keys</b></td>"
        "<td><b>All Q.1–Final Solved</b></td>"
        "<td><b>Official Key + Explanations</b></td>"
        "<td>" + pcluster() + "</td>"
        "</tr>"
    )

    cov_html = f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
    <div class="banner">
      <div class="banner-top">
        <span>MP BOARD (MPBSE) CLASS XII &bull; SUBJECT-WISE PREVIOUS YEAR QUESTION BANK</span>
        <span class="pill">{short.upper()} (CODE {code}) &bull; 2026 + 2025 + 2024</span>
      </div>
      <h1>MP Board Class 12 {sname} — PYQs With Answers (2024 – 2026)</h1>
      <p>Year-Wise Archive for {sname} &bull; Complete Question Paper Followed Immediately by Verified Answers &amp; Explanations</p>
    </div>

    <div class="kpi-row">
      <div class="kpi"><div class="kpi-lbl">Subject &amp; Code</div><div class="kpi-val">{short} ({code})</div></div>
      <div class="kpi em"><div class="kpi-lbl">Exam Years Covered</div><div class="kpi-val">2026 &bull; 2025 &bull; 2024</div></div>
      <div class="kpi vi"><div class="kpi-lbl">Marking Pattern</div><div class="kpi-val">{html.escape(sub['max_marks'])}</div></div>
      <div class="kpi am"><div class="kpi-lbl">Organization Order</div><div class="kpi-val">Paper &rarr; Answer Key</div></div>
    </div>

    <div class="toc-card">
      <h2>Year-Wise Clickable Navigation Index — {short} (Click Any Paper or Answer Key to Jump)</h2>
      <table>
        <tr>
          <th>Exam Year</th><th>Official Paper Code</th><th>Marks &amp; Structure</th>
          <th>Complete Question Paper</th><th>Verified Answer Key</th><th>Priority</th>
        </tr>
        {''.join(rows)}
      </table>

      <div class="src-box">
        <b>Multi-Source Verification &amp; Official Reference Standards ({short}):</b>
        Original bilingual Main Examination booklets verified across <b>MPBoardOnline</b>, <b>SelfStudys</b>, <b>AglaSem Schools</b>, <b>MPBoardSolutions</b>, <b>PYQVault</b>, and official <b>NCERT Class XII</b> curriculum. Every answer clearly cites exact <code>MP Board Year &bull; Q.No.</code> along with formulas, derivations, or NCERT textbook points.
      </div>

      <div class="note-box">
        <b>Recommended Study Flow for {short}:</b>
        (1) Attempt each year's <b>Complete Question Paper</b> (2026 &rarr; 2025 &rarr; 2024) under strict 3-hour exam timing without checking solutions beforehand.
        (2) Immediately cross-check your work using the dedicated <b>Verified Answers &amp; Detailed Explanations</b> section right after that year's paper.
        (3) Prioritize recurring <b>MIMP</b> &amp; <b>PYQ</b> concepts highlighted across consecutive board cycles.
      </div>
    </div>
    </body></html>"""

    os.makedirs(TEMP_DIR, exist_ok=True)
    html_p = os.path.join(TEMP_DIR, f"_cov_sub_{sid}.html")
    pdf_p = os.path.join(TEMP_DIR, f"_cov_sub_{sid}.pdf")
    Path(html_p).write_text(cov_html, encoding="utf-8")
    subprocess.run(
        [_find_chrome(), "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={pdf_p}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return pdf_p


def assemble_single_subject_pdf(sub: dict, out_path: str) -> dict:
    """Create a standalone Subject PDF containing only that subject's 3-year papers & answers."""
    os.makedirs(TEMP_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    sid = sub["id"]
    short = sub["short"].upper()
    cov_pdf = build_subject_cover_pdf(sub)
    doc = pymupdf.open(cov_pdf)
    assert len(doc) == 1, f"Subject {short} cover spilled onto {len(doc)} pages!"

    sub_pdf, local_anchors = build_subject_pdf(sub)
    sdoc = pymupdf.open(sub_pdf)
    doc.insert_pdf(sdoc)
    sdoc.close()

    anchors = {k: v + 1 for k, v in local_anchors.items()}

    # Page header tags per page
    page_tags: dict[int, tuple[str, str]] = {0: (f"{short[:5]} IDX", "PYQ")}
    sub_ranges: list[tuple[int, str, str]] = []
    for y in sub["years"]:
        yr = y["year"]
        qp = anchors[f"sub_{sid}_yr_{yr}_q"]
        ap = anchors[f"sub_{sid}_yr_{yr}_a"]
        sub_ranges.append((qp, f"{short[:5]} {yr} Q", sub["prio"]))
        sub_ranges.append((ap, f"{short[:5]} {yr} ANS", "PYQ"))

    for pi in range(1, len(doc)):
        lbl, tg = short[:5], sub["prio"]
        for rp, rlbl, rtg in sub_ranges:
            if rp <= pi:
                lbl, tg = rlbl, rtg
        page_tags[pi] = (lbl, tg)

    # Wire clickable Page-1 links
    wired_links = 0
    for lnk in list(doc[0].get_links()):
        uri = lnk.get("uri", "")
        if "nav.local/" in uri:
            key = uri.split("nav.local/", 1)[1].strip("/")
            if key in anchors:
                rect = lnk["from"]
                doc[0].delete_link(lnk)
                doc[0].insert_link({"kind": pymupdf.LINK_GOTO, "from": rect, "page": anchors[key], "to": pymupdf.Point(0, 0)})
                wired_links += 1

    # 2-level bookmarks
    toc = [[1, f"{sub['name']} — Subject Index (2024–2026)", 1]]
    for y in sub["years"]:
        yr = y["year"]
        qp = anchors[f"sub_{sid}_yr_{yr}_q"] + 1
        ap = anchors[f"sub_{sid}_yr_{yr}_a"] + 1
        toc.append([1, f"MP Board {yr} ({y['paper_code']})", qp])
        toc.append([2, f"{yr} Question Paper", qp])
        toc.append([2, f"{yr} Verified Answers & Explanations", ap])

    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    tot = len(doc)
    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        lbl, tg = page_tags.get(pi - 1, (short[:5], "PYQ"))

        sh = pg.new_shape()
        sh.draw_line((28, 22), (r.width - 28, 22))
        sh.finish(color=(0.82, 0.86, 0.92), width=0.6)
        sh.commit(overlay=True)

        tw = pymupdf.TextWriter(r)
        tw.append(
            (28, 17),
            f"MP Board (MPBSE) Class 12  |  {sub['short']} (Code {sub['code']})  |  PYQs & Answers (2024–2026)",
            font=f_reg,
            fontsize=7.5,
        )
        tw.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)
        _stamp_top_right(pg, f_bld, lbl, tg)

        sh2 = pg.new_shape()
        sh2.draw_line((28, r.height - 24), (r.width - 28, r.height - 24))
        sh2.finish(color=(0.78, 0.83, 0.90), width=0.7)
        sh2.commit(overlay=True)

        tw_f = pymupdf.TextWriter(r)
        tw_f.append(
            (28, r.height - 13),
            f"MP Board Class 12 {sub['short']} PYQs With Answers (2024–2026)  |  Verified Sources  |  Rajkumar Sharma",
            font=f_reg,
            fontsize=7.6,
        )
        tw_f.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)

        tw_p = pymupdf.TextWriter(r)
        pstr = f"Page {pi} of {tot}"
        pw = f_bld.text_length(pstr, fontsize=7.6)
        tw_p.append((r.width - 28 - pw, r.height - 13), pstr, font=f_bld, fontsize=7.6)
        tw_p.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)

    doc.set_toc(toc)
    tmp_out = out_path + ".tmp.pdf"
    doc.save(tmp_out, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp_out, out_path)

    return {
        "file": os.path.basename(out_path),
        "pages": tot,
        "toc": len(toc),
        "p1_links": wired_links,
        "sizeMB": round(os.path.getsize(out_path) / (1024 * 1024), 2),
    }


def _build_2027_cover(subjects: list[dict]) -> str:
    rows = []
    for sub in subjects:
        sid = sub["id"]
        sname = html.escape(sub["name"])
        code = html.escape(sub["code"])
        marks = html.escape(sub["max_marks"])
        qcnt = html.escape(sub["q_summary"])
        basis = html.escape(sub["repeat_basis"])
        prio = sub["prio"]
        badge = pcluster() if prio == "MIMP" else f"{pb(prio)} {pb('PYQ')}"
        rows.append(
            f"<tr>"
            f"<td><b>{sid}</b></td>"
            f"<td><a class='toc-lnk' href='https://nav.local/e27_s{sid}_q'>{sname}</a></td>"
            f"<td><b>{code}</b></td>"
            f"<td>{marks}</td>"
            f"<td>{qcnt}<br/><span style='font-size:6.8pt;color:#475569'>{basis}</span></td>"
            f"<td><a class='yr-lnk' href='https://nav.local/e27_s{sid}_q'>2027 Questions</a> "
            f"<a class='yr-lnk ans' href='https://nav.local/e27_s{sid}_a'>Full Answers</a></td>"
            f"<td>{badge}</td>"
            f"</tr>"
        )

    rows.append(
        "<tr style='background:#EFF6FF;font-weight:700'>"
        "<td colspan='2'><b>COMPLETE 2027 BOARD FORECAST ARCHIVE</b></td>"
        "<td><b>5 Subjects</b></td>"
        "<td><b>70/80 Marks</b></td>"
        "<td><b>2024–2026 Repeat + Blueprint Synthesis</b></td>"
        "<td><b>Questions &rarr; Keys per Subject</b></td>"
        "<td>" + pcluster() + "</td>"
        "</tr>"
    )

    cov_html = f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
    <div class="banner">
      <div class="banner-top">
        <span>MP BOARD (MPBSE) CLASS XII &bull; 2027 EXAMINATION HIGH-PROBABILITY QUESTION BANK</span>
        <span class="pill">TARGET 2027 &bull; 5 SUBJECTS &bull; VERIFIED ANSWERS AT END OF EACH SUBJECT</span>
      </div>
      <h1>MP Board Class 12 Most Expected Questions &amp; Solutions — 2027 Exam</h1>
      <p>Mathematics &bull; Physics &bull; Chemistry &bull; Hindi &bull; English &bull; Grounded in 2024–2026 Repeat Trend Analysis &amp; 2026–27 MPBSE Blueprint</p>
    </div>

    <div class="kpi-row">
      <div class="kpi"><div class="kpi-lbl">Target Examination</div><div class="kpi-val">MPBSE Class 12 (2027)</div></div>
      <div class="kpi em"><div class="kpi-lbl">Repeat Evidence</div><div class="kpi-val">2024 &bull; 2025 &bull; 2026 PYQs</div></div>
      <div class="kpi vi"><div class="kpi-lbl">All 5 Core Streams</div><div class="kpi-val">Math, Phy, Chem, Hin, Eng</div></div>
      <div class="kpi am"><div class="kpi-lbl">Study Structure</div><div class="kpi-val">Questions &rarr; Full Answers</div></div>
    </div>

    <div class="toc-card">
      <h2>Subject-Wise 2027 Forecast Index (Click Any Subject, Question Set, or Answer Key to Jump)</h2>
      <table>
        <tr>
          <th>CH</th><th>Subject Name (Click to Open)</th><th>Code</th><th>Blueprint Marks</th>
          <th>2027 Forecast Coverage &amp; PYQ Basis</th><th>Quick Navigation</th><th>Priority</th>
        </tr>
        {''.join(rows)}
      </table>

      <div class="src-box">
        <b>Methodology &amp; PYQ-vs-Forecast Transparency:</b>
        Questions in this compendium are <b>predicted high-probability 2027 board items</b> derived strictly from recurring concepts across authentic MP Board <code>2024</code>, <code>2025</code>, and <code>2026</code> papers and the <code>2026–27</code> NCERT/MPBSE blueprint. Badges clearly separate <b>verified past appearances</b> (e.g., <i>Repeat 2024 &amp; 2026</i>) from <b>2027 high-probability selections</b>.
      </div>

      <div class="note-box">
        <b>Exam Preparation Strategy for MP Board 2027:</b>
        (1) Solve each subject's <b>Expected Questions Section</b> independently with zero answers visible alongside.
        (2) Immediately verify against the <b>Answers &amp; Detailed Explanations</b> section at the end of that subject chapter.
        (3) Master all <b>MIMP</b> items first—historically, 55–65% of MPBSE marks come directly from repeated formulas, NCERT derivations, name reactions, grammar transforms, and core literary extracts.
      </div>
    </div>
    </body></html>"""

    html_p = os.path.join(TEMP_DIR, "_cov_2027.html")
    pdf_p = os.path.join(TEMP_DIR, "_cov_2027.pdf")
    Path(html_p).write_text(cov_html, encoding="utf-8")
    subprocess.run(
        [_find_chrome(), "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={pdf_p}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return pdf_p


def _render_2027_sub_pdf(sub: dict) -> tuple[str, dict[str, int]]:
    sid = sub["id"]
    sname = sub["name"]
    code = sub["code"]
    short = sub["short"]

    instr_li = "".join(f"<li>{i}</li>" for i in sub["instructions"])
    q_cards = []
    for b in sub["q_blocks"]:
        split_cls = " allow-split" if b.get("allow_split") else ""
        q_cards.append(
            f"<div class='q-card{split_cls}'>"
            f"<div class='q-meta'>"
            f"{pb(b.get('prio', 'MIMP'))} "
            f"<span class='tag-exam'>2027 Expected &bull; {html.escape(short)} &bull; {html.escape(b['qnum'])}</span>"
            f"<span class='tag-topic'>{html.escape(b['topic'])}</span>"
            f"<span class='tag-marks'>{html.escape(b.get('basis', 'High-Prob 2027'))}</span>"
            f"</div>"
            f"<div class='q-stem'>{b['body_html']}</div>"
            f"</div>"
        )

    a_cards = []
    for b in sub["a_blocks"]:
        split_cls = " allow-split" if b.get("allow_split") else ""
        a_cards.append(
            f"<div class='a-card{split_cls}'>"
            f"<div class='q-meta'>"
            f"{pb(b.get('prio', 'MIMP'))} {pb('PYQ')} "
            f"<span class='tag-exam'>{html.escape(short)} 2027 &bull; {html.escape(b['qnum'])} Answer</span>"
            f"<span class='tag-topic'>{html.escape(b['topic'])}</span>"
            f"</div>"
            f"<div class='ans-bar'>{b['body_html']}</div>"
            f"</div>"
        )

    sub_html = f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
    <div>
      <div class='sec-banner'>
        <div><h2>CH {sid:02d}. {html.escape(sname)} &mdash; 2027 MOST EXPECTED QUESTIONS</h2>
        <div class='sec-sub'>MP Board 2027 Forecast ({html.escape(sub['max_marks'])}) &bull; Code {html.escape(code)} &bull; Answers Provided at Subject End</div></div>
        <div>{pb(sub['prio'])} {pb('PYQ')}</div>
      </div>
      <span style='font-size:0.1pt;color:#FFFFFF'>ANCHOR_E27_S{sid}_Q</span>
      <div class='paper-hdr'>
        <div class='paper-hdr-grid'>
          <div class='ph-box'><div class='ph-k'>Target Exam</div><div class='ph-v'>MP Board 2027</div></div>
          <div class='ph-box'><div class='ph-k'>Subject &amp; Code</div><div class='ph-v'>{html.escape(short)} ({html.escape(code)})</div></div>
          <div class='ph-box'><div class='ph-k'>Blueprint Pattern</div><div class='ph-v'>{html.escape(sub['max_marks'])}</div></div>
          <div class='ph-box'><div class='ph-k'>Repeat Evidence</div><div class='ph-v'>{html.escape(sub['repeat_basis'])}</div></div>
        </div>
        <ul class='instr-list'>{instr_li}</ul>
      </div>
      {''.join(q_cards)}
    </div>

    <div style='page-break-before:always;break-before:page'>
      <div class='ans-banner'>
        <div><h2>CH {sid:02d}. {html.escape(sname)} &mdash; 2027 ANSWERS &amp; DETAILED EXPLANATIONS</h2>
        <div class='ans-sub'>Verified Solutions for All 2027 Expected {html.escape(short)} Questions &bull; Easy-to-Understand Exam Key</div></div>
        <div>{pb('MIMP')} {pb('PYQ')}</div>
      </div>
      <span style='font-size:0.1pt;color:#FFFFFF'>ANCHOR_E27_S{sid}_A</span>
      {''.join(a_cards)}
    </div>
    </body></html>"""

    html_p = os.path.join(TEMP_DIR, f"_e27_s{sid}.html")
    pdf_p = os.path.join(TEMP_DIR, f"_e27_s{sid}.pdf")
    Path(html_p).write_text(sub_html, encoding="utf-8")
    subprocess.run(
        [_find_chrome(), "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer", f"--print-to-pdf={pdf_p}", _uri(html_p)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    d = pymupdf.open(pdf_p)
    anchors: dict[str, int] = {}
    for pi, pg in enumerate(d):
        t = pg.get_text()
        if f"ANCHOR_E27_S{sid}_Q" in t and f"e27_s{sid}_q" not in anchors:
            anchors[f"e27_s{sid}_q"] = pi
        if f"ANCHOR_E27_S{sid}_A" in t and f"e27_s{sid}_a" not in anchors:
            anchors[f"e27_s{sid}_a"] = pi
    d.close()
    return pdf_p, anchors


def assemble_2027_expected_pdf(subjects: list[dict], out_path: str) -> dict:
    """Create combined 5-subject 2027 Expected Questions & Explanations PDF inside DEMO/."""
    os.makedirs(TEMP_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    cov_pdf = _build_2027_cover(subjects)
    master = pymupdf.open(cov_pdf)
    assert len(master) == 1, f"2027 Cover spilled onto {len(master)} pages!"

    global_anchors: dict[str, int] = {}
    page_tags: dict[int, tuple[str, str]] = {0: ("2027 IDX", "PYQ")}
    toc = [[1, "MP Board Class 12 — 2027 Most Expected Forecast Index", 1]]

    for sub in subjects:
        sid = sub["id"]
        sub_pdf, local_anchors = _render_2027_sub_pdf(sub)
        start_idx = len(master)
        sdoc = pymupdf.open(sub_pdf)
        master.insert_pdf(sdoc)
        sdoc.close()

        for k, rel_pg in local_anchors.items():
            global_anchors[k] = start_idx + rel_pg

        qp = global_anchors[f"e27_s{sid}_q"]
        ap = global_anchors[f"e27_s{sid}_a"]
        for pi in range(start_idx, len(master)):
            if pi < ap:
                page_tags[pi] = (f"CH {sid:02d} (2027 Q)", sub["prio"])
            else:
                page_tags[pi] = (f"CH {sid:02d} (ANS)", "PYQ")

        toc.append([1, f"CH {sid:02d}. {sub['name']}", qp + 1])
        toc.append([2, "2027 Most Expected Questions", qp + 1])
        toc.append([2, "Verified Answers & Explanations", ap + 1])

    wired_links = 0
    for lnk in list(master[0].get_links()):
        uri = lnk.get("uri", "")
        if "nav.local/" in uri:
            key = uri.split("nav.local/", 1)[1].strip("/")
            if key in global_anchors:
                rect = lnk["from"]
                master[0].delete_link(lnk)
                master[0].insert_link({"kind": pymupdf.LINK_GOTO, "from": rect, "page": global_anchors[key], "to": pymupdf.Point(0, 0)})
                wired_links += 1

    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    tot = len(master)
    for pi, pg in enumerate(master, 1):
        r = pg.rect
        lbl, tg = page_tags.get(pi - 1, ("2027", "PYQ"))

        sh = pg.new_shape()
        sh.draw_line((28, 22), (r.width - 28, 22))
        sh.finish(color=(0.82, 0.86, 0.92), width=0.6)
        sh.commit(overlay=True)

        tw = pymupdf.TextWriter(r)
        tw.append(
            (28, 17),
            "MP Board (MPBSE) Class 12  |  Most Expected Questions & Answers for 2027 Examination",
            font=f_reg,
            fontsize=7.5,
        )
        tw.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)
        _stamp_top_right(pg, f_bld, lbl, tg)

        sh2 = pg.new_shape()
        sh2.draw_line((28, r.height - 24), (r.width - 28, r.height - 24))
        sh2.finish(color=(0.78, 0.83, 0.90), width=0.7)
        sh2.commit(overlay=True)

        tw_f = pymupdf.TextWriter(r)
        tw_f.append(
            (28, r.height - 13),
            "MP Board Class 12 — 2027 High-Probability Forecast & Solutions  |  Based on 2024–2026 PYQs  |  Rajkumar Sharma",
            font=f_reg,
            fontsize=7.55,
        )
        tw_f.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)

        tw_p = pymupdf.TextWriter(r)
        pstr = f"Page {pi} of {tot}"
        pw = f_bld.text_length(pstr, fontsize=7.6)
        tw_p.append((r.width - 28 - pw, r.height - 13), pstr, font=f_bld, fontsize=7.6)
        tw_p.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)

    master.set_toc(toc)
    tmp_out = out_path + ".tmp.pdf"
    master.save(tmp_out, garbage=4, deflate=True)
    master.close()
    os.replace(tmp_out, out_path)

    return {
        "file": os.path.basename(out_path),
        "pages": tot,
        "toc": len(toc),
        "p1_links": wired_links,
        "sizeMB": round(os.path.getsize(out_path) / (1024 * 1024), 2),
    }
