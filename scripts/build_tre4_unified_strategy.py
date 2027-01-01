# -*- coding: utf-8 -*-
"""
Generate: f:\\PDF Maker\\BPSC TRE 4.0\\Strategy\\TRE_4.0__Strategy.pdf
Compact 3-4 Page Complete BPSC TRE 4.0 Preparation Strategy covering ALL THREE PARTS:
  - Part I   (Language Qualifying - 30 Marks)
  - Part II  (General Studies - 40 Marks)
  - Part III (Computer Science - 80 Marks)

Grounded strictly in verified PYQ evidence (160 Part-I, 118 Part-II, 240 Part-III PYQs).
Follows all BPSC TRE 4.0 formatting rules: Cambria font, clickable Page-1 TOC,
bookmarks, glowing MIMP/IMP/PYQ badges, transparent top-right CH XX, and Rajkumar Sharma footer.
"""
from __future__ import annotations

import html
import os
import re
import subprocess
import sys
import uuid

import pymupdf
from PIL import Image, ImageDraw

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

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
from bpsc_tre4_engine import _pil_font

OUT_PDF = os.path.join(BPSC_ROOT, "Strategy", "TRE_4.0_Strategy.pdf")


def make_unified_overview_chart(out_png: str) -> str:
    """2x supersampled side-by-side summary chart: Marks Split vs Study Time Allocation."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    W, H = 980 * S, 185 * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(11.5 * S, bold=True)
    f_lbl = _pil_font(9.5 * S, bold=True)
    f_val = _pil_font(9.5 * S, bold=True)
    f_tck = _pil_font(8.5 * S, bold=False)

    # Left panel: Exam Marks Weightage (150 Qs)
    dr.text((W * 0.25, 16 * S), "EXAM STRUCTURE (150 Qs / 120 Merit Marks)", font=f_ttl, fill="#0F294A", anchor="mm")
    l_bars = [
        ("Part I: Language (Qualify 9/30)", 30, 20.0, "#64748B"),
        ("Part II: General Studies (Merit)", 40, 26.7, "#D97706"),
        ("Part III: Computer Science (Merit)", 80, 53.3, "#059669"),
    ]
    x0, x1 = 195 * S, int(W * 0.48)
    y0, rh = 34 * S, 44 * S
    for i, (nm, val, pct, col) in enumerate(l_bars):
        ry = y0 + i * rh
        dr.text((x0 - 8 * S, ry + 14 * S), nm, font=f_lbl, fill="#1E293B", anchor="rm")
        bw = int((val / 90) * (x1 - x0))
        dr.rectangle([x0, ry + 4 * S, x0 + bw, ry + 24 * S], fill=col)
        dr.text((x0 + bw + 5 * S, ry + 14 * S), f"{val}M ({pct:.1f}%)", font=f_val, fill=col, anchor="lm")

    # Divider
    dr.line([(W // 2, 12 * S), (W // 2, H - 10 * S)], fill="#CBD5E1", width=S)

    # Right panel: 290-Hour 90-Day Assistant Professor Study Allocation
    dr.text((W * 0.75, 16 * S), "90-DAY ASST. PROF. PLAN (290 Hrs Total)", font=f_ttl, fill="#0F294A", anchor="mm")
    r_bars = [
        ("Part I: Language (4%)", 12, 4.1, "#64748B"),
        ("Part II: General Studies (23%)", 68, 23.4, "#D97706"),
        ("Part III: Computer Science (73%)", 210, 72.4, "#0369A1"),
    ]
    rx0, rx1 = int(W * 0.69), W - 75 * S
    for i, (nm, hrs, pct, col) in enumerate(r_bars):
        ry = y0 + i * rh
        dr.text((rx0 - 8 * S, ry + 14 * S), nm, font=f_lbl, fill="#1E293B", anchor="rm")
        bw = int((hrs / 250) * (rx1 - rx0))
        dr.rectangle([rx0, ry + 4 * S, rx0 + bw, ry + 24 * S], fill=col)
        dr.text((rx0 + bw + 5 * S, ry + 14 * S), f"{hrs}h", font=f_val, fill=col, anchor="lm")

    dr.text((W // 2, H - 12 * S), "Safe Merit Formula: Qualify Part I (>=9/30) + Score 26+/40 in Part II GS + 54+/80 in Part III CS = 80+/120 Safe Score", font=f_tck, fill="#0F294A", anchor="mm")
    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


CSS = """
  @page { size: A4; margin: 10.5mm 9.8mm 11.2mm 9.8mm; }
  * { box-sizing: border-box; }
  body {
    font-family: 'Cambria', Georgia, serif;
    font-size: 8.3pt; line-height: 1.26; color: #1E293B; margin: 0; padding: 0;
  }
  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #0369A1 55%, #0D7377 100%);
    color: #FFFFFF; border-radius: 8px; padding: 8px 13px; margin-bottom: 5px;
    border-bottom: 3px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.0pt; letter-spacing: 0.4px; color: #BAE6FD; font-weight: 700; margin-bottom: 2px;
  }
  .banner h1 { margin: 0; font-size: 13.8pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .banner p { margin: 2.5px 0 0; font-size: 7.7pt; color: #E0F2FE; }
  .pill {
    background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.42);
    padding: 1.2px 8px; border-radius: 999px; font-size: 6.8pt; color: #FFFFFF; font-weight: 700; white-space: nowrap;
  }

  .kpi-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; margin-bottom: 5px; }
  .kpi {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0369A1;
    border-radius: 5.5px; padding: 4px 6px; text-align: center;
  }
  .kpi.em { border-top-color: #059669; background: #ECFDF5; }
  .kpi.am { border-top-color: #D97706; background: #FFFBEB; }
  .kpi.vi { border-top-color: #7C3AED; background: #F5F3FF; }
  .kpi-lbl { font-size: 6.6pt; font-weight: 700; color: #475569; text-transform: uppercase; }
  .kpi-val { font-size: 10.5pt; font-weight: 700; color: #0F294A; margin-top: 1px; }
  .kpi-sub { font-size: 6.7pt; color: #475569; margin-top: 1px; }

  .pb {
    display: inline-block; padding: 0.8px 5.2px; border-radius: 99px;
    font-size: 6.1pt; font-weight: 800; letter-spacing: 0.25px; vertical-align: middle; white-space: nowrap;
  }
  .pb-mimp { background: #059669; color: #FFFFFF; box-shadow: 0 0 4px rgba(16,185,129,0.55); }
  .pb-imp  { background: #2563EB; color: #FFFFFF; box-shadow: 0 0 4px rgba(59,130,246,0.55); }
  .pb-pyq  { background: #7C3AED; color: #FFFFFF; box-shadow: 0 0 4px rgba(139,92,246,0.55); }
  .pb3-wrap { display: inline-flex; gap: 2.5px; justify-content: center; align-items: center; }
  .pb3 { color: #FFFFFF; font-weight: 800; font-size: 5.3pt; padding: 0.8px 3.4px; border-radius: 3px; display: inline-block; }
  .pb3-m { background: #059669; }
  .pb3-i { background: #2563EB; }
  .pb3-p { background: #7C3AED; }

  .tag-act  { background: #DBEAFE; color: #1E40AF; font-weight: 800; padding: 0.6px 4.5px; border-radius: 3.5px; font-size: 6.4pt; text-transform: uppercase; display: inline-block; }
  .tag-pred { background: #FFEDD5; color: #C2410C; font-weight: 800; padding: 0.6px 4.5px; border-radius: 3.5px; font-size: 6.4pt; text-transform: uppercase; display: inline-block; }

  .sec-banner {
    background: linear-gradient(90deg, #0F294A 0%, #0369A1 72%, #0D7377 100%);
    color: #FFFFFF; border-radius: 6px; padding: 4.5px 10px; margin: 5px 0 4px;
    display: flex; justify-content: space-between; align-items: center; gap: 12px;
    page-break-after: avoid; break-after: avoid;
  }
  .sec-banner h2 { margin: 0; font-size: 9.8pt; color: #FFFFFF; line-height: 1.15; }
  .sec-sub { font-size: 6.7pt; color: #BAE6FD; font-weight: 700; text-align: right; flex-shrink: 0; }

  .card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 3.8px solid #0369A1;
    border-radius: 6px; padding: 5.5px 8.5px; margin-bottom: 4.5px;
  }
  .card h3 { margin: 0 0 2.8px; font-size: 9.0pt; color: #0F294A; border-bottom: 1px solid #E2E8F0; padding-bottom: 1.5px; }

  .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
  .three-col { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 5px; }
  .box-blue { background: #EFF6FF; border: 1px solid #BFDBFE; border-left: 3.2px solid #1D4ED8; border-radius: 4.5px; padding: 4.2px 7px; font-size: 7.7pt; }
  .box-em   { background: #ECFDF5; border: 1px solid #A7F3D0; border-left: 3.2px solid #059669; border-radius: 4.5px; padding: 4.2px 7px; font-size: 7.7pt; }
  .box-am   { background: #FFFBEB; border: 1px solid #FDE68A; border-left: 3.2px solid #D97706; border-radius: 4.5px; padding: 4.2px 7px; font-size: 7.7pt; }
  .box-vi   { background: #F5F3FF; border: 1px solid #DDD6FE; border-left: 3.2px solid #7C3AED; border-radius: 4.5px; padding: 4.2px 7px; font-size: 7.7pt; }
  .box-warn { background: #FFF7ED; border: 1px solid #FDBA74; border-left: 3.5px solid #C2410C; border-radius: 4.5px; padding: 4.5px 7.5px; font-size: 7.7pt; margin: 3px 0; }

  table { width: 100%; border-collapse: collapse; margin: 2.8px 0; font-size: 7.35pt; line-height: 1.16; }
  tr { break-inside: avoid; }
  th {
    background: #0F294A; color: #FFFFFF; padding: 2.4px 3.8px;
    text-align: center !important; vertical-align: middle !important;
    border: 1px solid #0F294A; font-weight: 700;
  }
  td {
    padding: 2.0px 3.8px; border: 1px solid #CBD5E1;
    text-align: center !important; vertical-align: middle !important;
  }
  td.tl { text-align: left !important; }
  tr:nth-child(even) td { background: #F8FAFC; }
  a.toc-lnk { color: #1D4ED8; text-decoration: none; font-weight: 700; }

  ul.pts { margin: 2px 0 2px 14px; padding: 0; }
  ul.pts li { margin-bottom: 1.5px; font-size: 7.75pt; }

  code {
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2px; border-radius: 2.5px; font-size: 7.0pt;
  }
  .chart-wrap { text-align: center; border: 1px solid #CBD5E1; border-radius: 5.5px; padding: 3px; background: #FFFFFF; margin: 3px 0; }
  .chart-wrap img { max-width: 100%; height: auto; display: block; margin: 0 auto; }
  .pb-break { page-break-before: always; break-before: page; }
"""


def build_html(c_over: str) -> tuple[str, list[tuple[int, str, str, str]]]:
    chapters_meta = [
        (1, "sec_1", "Part I Strategy: Language Qualifying (30 Marks — Pass Rule 9/30)", "160 Verified PYQs (41 Eng + 119 Hindi) • Minimal 15-Hr Plan", "IMP"),
        (2, "sec_2", "Part II Strategy: General Studies (40 Marks — 33.3% of Merit)", "118 Verified PYQs (5x8 Pattern) • NCERT/Bihar/CA & 60-Hr Plan", "MIMP"),
        (3, "sec_3", "Part III Strategy: Core Computer Science (80 Marks — 66.7% of Merit)", "240 Verified PYQs • All 17 Subjects Ranked + 240-Hr Allocation", "MIMP"),
        (4, "sec_4", "Unified 60-Day Study Plan, Revision Loop & 150-Min Exam Clock", "Daily Routine, 3-Pass Revision, Extra Drills & Option D/E Rules", "MIMP"),
    ]

    toc_rows = []
    for cid, aid, title, desc, prio in chapters_meta:
        pcell = pcluster() if prio == "MIMP" else f"{pb('IMP')} {pb('PYQ')}"
        toc_rows.append(
            f"<tr><td><b>{cid}</b></td>"
            f"<td class='tl'><a class='toc-lnk' href='#{aid}'>CH {cid:02d}. {html.escape(title)}</a></td>"
            f"<td class='tl' style='font-size:7.0pt'>{html.escape(desc)}</td>"
            f"<td>{pcell}</td></tr>"
        )

    part3_rows = [
        ("1", "Programming & OOP (C++, C, Java, Python)", "40 (16.7%)", "19/15/6", "13 (16%)", "40 h", "MIMP", "SCERT OOP/struct/class/::/pointers + Python defense"),
        ("2", "Data Structures & Algorithms", "38 (15.8%)", "15/5/18", "11 (14%)", "36 h", "MIMP", "Stack/Queue/Postfix + BST/AVL/Big-O/Spanning Tree"),
        ("3", "Digital Logic & Number Systems", "35 (14.6%)", "5/15/15", "5–6 (7%)", "22 h", "MIMP", "Base conv, 2's comp, Boolean/K-Map, Flip-Flop/MUX"),
        ("4", "Computer Org & Architecture (COA)", "30 (12.5%)", "12/17/1", "5 (6%)", "22 h", "MIMP", "CPU/Memory units, Table 1.2, PC/IR/MAR, Addressing"),
        ("5", "Computer Networks", "21 (8.8%)", "9/8/4", "7 (9%)", "24 h", "MIMP", "Star/Bus/Mesh, Fiber, Switch/Router, IPv4/6, MAC, OSI"),
        ("6", "Operating Systems", "20 (8.3%)", "3/5/12", "8 (10%)", "24 h", "MIMP", "Paging, Page Offset, TLB, Thrashing, Disk FCFS, Threads"),
        ("7", "DBMS (Keys & Normalization)", "13 (5.4%)", "3/5/5", "6 (8%)", "16 h", "MIMP", "Degree/Cardinality/Domain, PK/FK, 1NF–3NF, BCNF"),
        ("8", "Structured Query Language (SQL)", "18 (7.5%)", "11/5/2", "5 (6%)", "16 h", "MIMP", "SELECT/ALTER/UPDATE/DROP, HAVING, ROUND(-1), Joins"),
        ("9–17", "SE (6), Web (4), TOC (2), IoT (3), AI (2), Ethics (5), ECom (2), MM (1), Pandas (0*)", "25 (10.4%)", "3/5/17", "20 (25%)", "40 h", "IMP", "SDLC/Testing, HTML, Turing/Halting, MQTT/A*, IT Act, Pandas def"),
    ]
    p3_html = []
    for rk, nm, tot, tr, pr, hrs, prio, foc in part3_rows:
        p3_html.append(
            f"<tr><td><b>{rk}</b></td><td class='tl'><b>{html.escape(nm)}</b><br><span style='font-size:6.5pt;color:#475569'>{html.escape(foc)}</span></td>"
            f"<td style='background:#EFF6FF'><b>{tot}</b></td><td>{tr}</td>"
            f"<td style='background:#FFF7ED;font-weight:700;color:#C2410C'>{pr}</td>"
            f"<td><b>{hrs}</b></td><td>{pb(prio)}</td></tr>"
        )

    html_doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>

  <!-- PAGE 1: MASTER SUMMARY & UNIFIED BLUEPRINT -->
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT COMPUTER SCIENCE)  •  ALL-IN-ONE MASTER PREPARATION BLUEPRINT</span>
      <span class="pill">PART I (30) + PART II (40) + PART III (80) • 3–4 PAGE EDITION</span>
    </div>
    <h1>TRE 4.0 Complete Strategy: Language (30) + GS (40) + Computer Science (80)</h1>
    <p>Concise Evidence-Based Roadmap Built From 518 Verified BPSC TRE 1.0–3.0 PYQs (160 Part-I · 118 Part-II · 240 Part-III)</p>
  </div>

  <div class="kpi-row">
    <div class="kpi"><div class="k-lbl"><span class="tag-act">Revised Pattern</span> 150 Qs / 150m</div><div class="k-val">5 Opts | −1/3 Neg</div><div class="k-sub">Option (E) = Skip = 0 Penalty</div></div>
    <div class="kpi am"><div class="k-lbl"><span class="tag-act">Part I Target</span> Qualifying Only</div><div class="k-val">&ge; 9 / 30 (30%)</div><div class="k-sub">Aim 15+/30 in 15m · 12 Hrs Prep</div></div>
    <div class="kpi em"><div class="k-lbl"><span class="tag-act">Part II Target</span> GS-40 (33.3% Merit)</div><div class="k-val">26+ / 40 Marks</div><div class="k-sub">Fixed 5x8 Blocks · 68 Hrs Prep</div></div>
    <div class="kpi vi"><div class="k-lbl"><span class="tag-pred">Part III Target</span> CS-80 (66.7% Merit)</div><div class="k-val">54+ / 80 Marks</div><div class="k-sub">80+/120 Safe UR · 210 Hrs Prep</div></div>
  </div>

  <div class="card">
    <h3>Executive Summary, Verified Cut-Off Snapshot &amp; Clickable Section Index</h3>
    <div class="box-em" style="margin-bottom:4px">
      <b>Quick Summary &amp; Cut-Offs (Out of 120 Merit):</b> Portal-reported PGT CS (11–12) cut-offs: <b>TRE 1.0</b> (UR 63 / BC 50 / SC 39), <b>TRE 2.0</b> (UR 72 / BC 46–64 / SC 39–46), <b>TRE 3.0</b> (UR 53–72 / BC 41–50 / SC 39). Floor: UR 40% (48), BC 36.5% (44), EBC 34% (41), SC/ST/F 32% (39). Target <b>78–82+ net</b> via <b>90-Day Asst. Prof. schedule</b> (Weekday 2.5h + Weekend 5.0h) &amp; Option (E) safety.
    </div>
    <table>
      <tr><th style="width:18%">Exam Section</th><th style="width:10%">Marks</th><th style="width:13%">Merit Weight</th><th style="width:12%">PYQ Base</th><th style="width:12%">Study Hours</th><th style="width:11%">Exam Time</th><th style="width:12%">Safe Target</th><th style="width:12%">Priority</th></tr>
      <tr><td class='tl'><b>Part I: Language</b> (Eng 8 + Hin 22)</td><td><b>30 Qs</b></td><td>0% (Qualifying)</td><td>160 PYQs</td><td><b>12 h</b> (4%)</td><td>15 mins</td><td><b>15+/30</b> (Min 9)</td><td>{pb('IMP')}</td></tr>
      <tr><td class='tl'><b>Part II: General Studies</b> (5x8)</td><td><b>40 Qs</b></td><td><b>33.3%</b> of Merit</td><td>118 PYQs</td><td><b>68 h</b> (23%)</td><td>40 mins</td><td><b>26+/40</b></td><td>{pb('MIMP')} {pb('PYQ')}</td></tr>
      <tr><td class='tl'><b>Part III: Computer Science</b></td><td><b>80 Qs</b></td><td><b>66.7%</b> of Merit</td><td>240 PYQs</td><td><b>210 h</b> (73%)</td><td>85 mins</td><td><b>54+/80</b></td><td>{pb('MIMP')} {pb('PYQ')}</td></tr>
      <tr style='background:#EEF2FF;font-weight:800'><td class='tl'>TOTAL BPSC TRE 4.0 PAPER</td><td>150 Qs</td><td>120 Merit</td><td>518 PYQs</td><td>290 h (90d)</td><td>140m + 10m OMR</td><td>80+/120</td><td>{pcluster()}</td></tr>
    </table>
    <table style="margin-top:4px">
      <tr><th style="width:5%">CH</th><th style="width:41%">Strategy Section (Click to Jump)</th><th style="width:40%">Summary Focus</th><th style="width:14%">Priority</th></tr>
      {''.join(toc_rows)}
    </table>
  </div>

  <div class="chart-wrap"><img src="{_uri(c_over)}" alt="Unified Marks vs Hours Chart"/></div>

  <div class="box-warn">
    <b>Core Strategic Rule:</b> Never over-invest time in Part I once you comfortably score 15+/30. Put <b>95% of your energy into Part II (40M) + Part III (80M)</b>. Detailed forensic audits remain in <code>BPSC_TRE_4.0_Part_III_Strategy.pdf</code> (CS) &amp; <code>BPSC_Tre_4.0_Part_II_Strategy.pdf</code> (GS).
  </div>

  <!-- PAGE 2: PART I & PART II -->
  <div id="sec_1" class="sec-banner pb-break">
    <h2>CH 01. Part I Strategy: Language Qualifying (30 Marks — Pass Target 9/30)</h2>
    <span class="sec-sub">English (8 Qs) + Hindi (22 Qs) • 15-Hour Minimal-Effort Plan</span>
  </div>
  <div class="card">
    <div class="two-col">
      <div>
        <h3>1.1 Verified Part-I PYQ Priorities (160 PYQs: 41 Eng + 119 Hindi)</h3>
        <table>
          <tr><th style="width:20%">Language</th><th style="width:52%">Highest-Frequency Verified Topics</th><th style="width:14%">Expected</th><th style="width:14%">Priority</th></tr>
          <tr><td><b>English<br>(Q1–Q8)</b></td><td class='tl'><b>Reading Comprehension (5–6 Qs in TRE 3.0!)</b>, Articles &amp; Determiners (`a/an/the`), Family/Time Vocabulary</td><td><b>8 Qs</b></td><td>{pb('MIMP')}</td></tr>
          <tr><td><b>Hindi<br>(Q9–Q30)</b></td><td class='tl'><b>अपठित गद्यांश (12/22 in TRE 3.0!)</b>, संज्ञा/अव्यय/कारक/वर्ण (3–7 Qs), वाक्य-शुद्धि/एक शब्द (3–4 Qs), पर्यायवाची/विलोम</td><td><b>22 Qs</b></td><td>{pb('MIMP')}</td></tr>
        </table>
      </div>
      <div>
        <h3>1.2 Part-I Method, 15-Hr Budget &amp; Hall Rule</h3>
        <ul class="pts">
          <li><b>Zero Grammar Cramming Needed:</b> Comprehension alone yielded <b>17/30 (56.7%)</b> easy marks in TRE 3.0 (`5` Eng + `12` Hindi) — well above the 9/30 pass bar!</li>
          <li><b>15-Hr Prep Method:</b> Spend 15 mins/day solving 1 mock from <code>Part I/English/English_Model_Paper_01–05</code> &amp; <code>Hindi_Model_Paper_01–05</code> + review basic Hindi कारक/संज्ञा/विलोम &amp; English Articles.</li>
          <li><b>Exam Rule:</b> Finish Part I in the <b>first 15 minutes</b>, lock 15–18 safe marks, and switch immediately to Part III CS.</li>
        </ul>
      </div>
    </div>
  </div>

  <div id="sec_2" class="sec-banner">
    <h2>CH 02. Part II Strategy: General Studies (40 Marks — 33.3% of Final Merit)</h2>
    <span class="sec-sub">Fixed 5x8 Block Pattern • 118 Verified PYQs • 60-Hr Plan</span>
  </div>
  <div class="card">
    <h3>2.1 Subject-Wise Priorities, Source Split (71.2% NCERT + 11.9% Bihar + 16.9% CA) &amp; Time Split</h3>
    <table>
      <tr><th style="width:24%">Part II Subject Block</th><th style="width:8%">TRE Qs</th><th style="width:36%">High-Yield Verified Topics (<span class="tag-act">118 PYQs</span>)</th><th style="width:12%">Hours</th><th style="width:10%">Target</th><th style="width:10%">Priority</th></tr>
      <tr><td class='tl'><b>1. Elementary Mathematics</b></td><td><b>8 / 40</b></td><td class='tl'>Mensuration (4-wall/Cylinder), Work-Time, Profit-Loss/%, Ratio/Avg, Algebra/Quadratics, Exponents</td><td><b>13 h</b></td><td>6–7/8</td><td>{pb('MIMP')}</td></tr>
      <tr><td class='tl'><b>2. General Science</b></td><td><b>8 / 40</b></td><td class='tl'><b>NCERT Class 9–10 verbatim Qs:</b> Optics/Eye/Lenses, Electricity (<code>R/R'</code>, <code>I²R</code>), Biology Reprod/Diseases, Acids/Metals</td><td><b>11 h</b></td><td>6–7/8</td><td>{pb('MIMP')}</td></tr>
      <tr><td class='tl'><b>3. Indian National Movement</b></td><td><b>8 / 40</b></td><td class='tl'><b>Bihar Freedom (~25%):</b> Kunwar Singh, BPCC 1908, Anushilan 1913, Champaran, BSP, AIKS 1936 + INC/Gandhi Acts</td><td><b>11 h</b></td><td>5–6/8</td><td>{pb('MIMP')}</td></tr>
      <tr><td class='tl'><b>4. Geography &amp; Environment</b></td><td><b>8 / 40</b></td><td class='tl'>India Physiography/Peaks, Coromandel Monsoon, Soils, <b>Bihar (8.58% Pop, South Ganga, Rohtas, Bhagalpur)</b></td><td><b>11 h</b></td><td>5–6/8</td><td>{pb('MIMP')}</td></tr>
      <tr><td class='tl'><b>5. Polity, Economy &amp; CA</b></td><td><b>8 / 40</b></td><td class='tl'>Last <b>12 months</b> CA: ISRO (Chandrayaan/Gaganyaan), Green Energy, CAA/UPI, G7/G20, Indices, Bihar Heritage</td><td><b>10 h</b></td><td>4–5/8</td><td>{pb('MIMP')}</td></tr>
      <tr><td class='tl'><b>6. Reasoning (Defense)</b></td><td>0*</td><td class='tl'>0 Qs in PGT CS 118 PYQs; quick review of <code>Reasoning_Cheat.pdf</code> + 5 timed <code>Model_Paper_01–05.pdf</code></td><td><b>4 h</b></td><td>Safety</td><td>{pb('IMP')}</td></tr>
    </table>
    <div class="two-col" style="margin-top:3px">
      <div class="box-blue">
        <b>How to Prepare Part II (90-Day Plan = 68 Hrs):</b><br>
        1st Study <b>Math + Class 9–10 Science</b> (28h, near-100% accuracy) → 2nd Study <b>INM + Geography + Bihar GK</b> (24h) → Final 30 Days <b>12-Month Current Affairs + 5 GS Model Papers</b> (16h).
      </div>
      <div class="box-am">
        <b>High-Failure GS Traps to Practice Extra:</b><br>
        Check signs/units before skipping <b>Option (E)</b> (e.g., `(x+1/x)^2`, `1800W` heater, `110 vs 44`, `Jindhagada` E. Ghats peak) and verify multiple truths for <b>Option (D)</b> (Archery+Rocket, CAA Postal+Census).
      </div>
    </div>
  </div>

  <!-- PAGE 3: PART III COMPUTER SCIENCE -->
  <div id="sec_3" class="sec-banner pb-break">
    <h2>CH 03. Part III Strategy: Computer Science (80 Marks — 66.7% of Final Merit)</h2>
    <span class="sec-sub">240 Verified PYQs • Textbook Audit (NCERT 86 vs SCERT 144 vs UG/PG 89) • 240-Hr Plan</span>
  </div>
  <div class="card">
    <div class="two-col" style="margin-bottom:4px">
      <div class="box-em">
        <b>What the 240-PYQ Textbook Audit Proves (Zero Double-Counting):</b><br>
        • <b>Both NCERT &amp; SCERT:</b> `79 Qs` (32.9%) — shared core backbone.<br>
        • <b>SCERT-Only Advantage:</b> `65 Qs` (27.1%) — C++/OOP, K-Maps/Boolean, 2's Comp, 2NF.<br>
        • <b>NCERT-Only:</b> `7 Qs` (2.9%) | <b>Total Matched:</b> `151/240 (62.9%)`.<br>
        • <b>No Textbook Match (UG/PG):</b> `89 Qs` (37.1%), surging to <b>49/80 (61.2%) in TRE 3.0!</b>
      </div>
      <div class="box-vi">
        <b>Three-Layer Preparation Method for CS-80:</b><br>
        <b>Layer 1 (40% = 96h):</b> Master shared NCERT+SCERT core (Memory, Base Conv, Stack/Queue, Keys/SQL, Networks).<br>
        <b>Layer 2 (30% = 72h):</b> Unlock SCERT C++/OOP &amp; Boolean/K-Maps + defensive NCERT Python/Pandas buffer.<br>
        <b>Layer 3 (30% = 72h):</b> Bridge UG/PG topics (OS Paging/TLB/FCFS, BST/AVL/Big-O, Flip-Flops/MUX, SE, TOC, IoT/AI).
      </div>
    </div>

    <h3>3.1 All 17 CS Subjects Ranked by Verified PYQ Frequency + TRE 4.0 Priorities &amp; Hour Budget</h3>
    <table>
      <tr><th style="width:5%">#</th><th style="width:43%">Subject &amp; High-Priority Focus Areas</th><th style="width:11%">240 PYQs</th><th style="width:10%">1.0/2.0/3.0</th><th style="width:11%">4.0 Pred</th><th style="width:9%">Hours</th><th style="width:11%">Priority</th></tr>
      {''.join(p3_html)}
      <tr style='background:#EEF2FF;font-weight:800'><td colspan='2'>TOTAL CORE COMPUTER SCIENCE (PART III)</td><td>240 (100%)</td><td>80/80/80</td><td>80 (100%)</td><td>240 h</td><td>{pcluster()}</td></tr>
    </table>
    <div class="box-blue" style="margin-top:3px">
      <b>STET Overlap &amp; Class 6–10 Note:</b> STET-to-BPSC repeat overlap was <b>30.4% (TRE 1.0)</b>, <b>15.0% (TRE 2.0)</b>, and <b>44.3% (TRE 3.0)</b> (`1,300` STET PYQs = speed drill, not syllabus priority). For <b>Class 6–10 CS (SC/ST Welfare)</b>: same 150M pattern; prioritize NCERT VI–X + SCERT XI–XII (dept cut-offs are in official merit PDFs only).
    </div>
  </div>

  <!-- PAGE 4: MASTER 90-DAY ASST PROF STUDY PLAN & EXAM EXECUTION -->
  <div id="sec_4" class="sec-banner pb-break">
    <h2>CH 04. Master 90-Day Assistant Professor Study Plan, Revision &amp; −1/3 Exam Clock</h2>
    <span class="sec-sub">Working Faculty Schedule (Weekday 2.5h / Weekend 5.0h • 290 Hours Total)</span>
  </div>
  <div class="card">
    <h3>4.1 Integrated 90-Day Phased Roadmap (Mon–Fri 2.5 Hrs/Day + Sat–Sun 5.0 Hrs/Day)</h3>
    <table>
      <tr><th style="width:13%">Phase</th><th style="width:27%">Part III Core CS (Wd 1.75h / We 3.5h)</th><th style="width:25%">Part II GS (Wd 45m / We 90m)</th><th style="width:17%">Part I &amp; Clinic</th><th style="width:18%">Phase Goal</th></tr>
      <tr><td><b>Phase 1:<br>Days 1–30<br>(Foundation)</b></td><td class='tl'><b>Shared NCERT+SCERT Core:</b> Units, Base Conv, Stack/Queue, Search/Sort, Keys, SQL, Networks, Ethics</td><td class='tl'><b>High-ROI Quant &amp; Sci:</b> Math (Work, %, Ratio, Mensuration) + NCERT Class 9–10 Physics/Bio</td><td class='tl'>1 Eng/Hin passage (3x/wk) + Sun weak-topic clinic</td><td class='tl'>Lock <b>79 shared CS Qs</b> + <b>16 GS core marks</b> early!</td></tr>
      <tr><td><b>Phase 2:<br>Days 31–60<br>(Differentiator)</b></td><td class='tl'><b>SCERT Exclusives + Python:</b> C++ OOP/Classes/Inheritance/Pointers/<code>fstream</code>, K-Maps, 2NF/3NF + Pandas</td><td class='tl'><b>History &amp; Geo + Bihar:</b> Bihar Freedom Orgs (1857–1936), INC, India Maps, Bihar Census/Districts</td><td class='tl'><code>Eng/Hin Model Paper 01–03</code> + Sun error log</td><td class='tl'>Unlock <b>65 SCERT-only CS marks</b> + <b>16 GS Hist/Geo</b>!</td></tr>
      <tr><td><b>Phase 3:<br>Days 61–90<br>(UG/PG + Mocks)</b></td><td class='tl'><b>UG/PG + Full Mocks:</b> OS Paging/TLB/FCFS, BST/AVL/Big-O, Flip-Flops/MUX, COA, SE/TOC/IoT/AI</td><td class='tl'><b>12-Month CA + Polity + Mocks:</b> ISRO, Green Energy, CAA/UPI, <code>Reasoning_Cheat</code> + <code>Model_Paper_01–05</code></td><td class='tl'><code>Model Paper 04–05</code> + 5 timed 150m full mocks</td><td class='tl'>Neutralize <b>TRE 3.0 UG/PG shift</b> &amp; hit <b>80+/120</b>!</td></tr>
    </table>
  </div>

  <div class="two-col">
    <div class="card">
      <h3>4.2 Working Faculty Weekly Slot &amp; 3-Pass Revision</h3>
      <ul class="pts">
        <li><b>Weekday Slot (2.5 Hrs — Morning/Evening):</b>
          <br>1. <b>60m</b> — CS Concept Notes (<code>Subject_Notes.pdf</code> / <code>SCERT_11th/12th</code>)
          <br>2. <b>45m</b> — CS Tracing, Numericals &amp; PYQs (<code>Practice/</code> + <code>BPSC_ALL_PYQs</code>)
          <br>3. <b>45m</b> — Part II GS Notes/MCQs + Part I quick passage (3x/week)</li>
        <li><b>Weekend Slot (5.0 Hrs/Day — Sat Practice, Sun Clinic &amp; Mocks):</b>
          <br>1. <b>Sat:</b> Topic-wise CS &amp; GS drills + <b>Weak-Topic Clinic</b> on error-log traps.
          <br>2. <b>Sun:</b> Timed Full/Sectional Mock under <b>+1 / −1/3 / Option E=0</b> + <b><code>*_Cheat.pdf</code> Recall</b>.</li>
        <li><b>3-Pass Revision Protocol:</b>
          <br>• <b>Pass 1 (Days 1–60):</b> Notes + 100% Practice MCQs.
          <br>• <b>Pass 2 (Days 61–80):</b> Cycle 2 subjects/day via <b>Cheat Books</b> + flagged PYQs.
          <br>• <b>Pass 3 (Days 81–90):</b> Full <code>*_Cheat.pdf</code> scan + zero new topics!</li>
      </ul>
    </div>
    <div class="card">
      <h3>4.3 High-Risk Practice Targets &amp; 150-Minute Exam-Hall Clock</h3>
      <div class="box-am" style="margin-bottom:4px">
        <b>Extra-Practice Checklist (Avoid Negative Marks):</b>
        <ul class="pts">
          <li><b>CS Code/Numeric:</b> <code>sizeof()</code> unevaluated, <code>::i</code> scope, <code>cout</code> spaces, 2's comp `[-128,+127]`, Fractional `.1101`, Postfix leftover operand, BST Pre→Post, Page Offset bits, FCFS disk seek, SQL <code>ROUND(-k)</code> &amp; <code>HAVING</code>.</li>
          <li><b>GS Calculations:</b> Mensuration 4-wall/Cylinder, Loss on SP vs CP, Wire `R/R'=25`, Heater `I²R`, Bihar Orgs years, North/South Ganga districts.</li>
        </ul>
      </div>
      <div class="box-em">
        <b>150-Minute Exam-Hall Order (5 Options | −1/3 Negative Marking):</b>
        <ul class="pts">
          <li><b>Min 0–15: Part I Language</b> → Passages + articles first; lock `15+/30` safely.</li>
          <li><b>Min 15–100: Part III CS (85m)</b> → Pass 1 (35m direct facts) + Pass 2 (50m code trace/K-Map/paging/SQL).</li>
          <li><b>Min 100–140: Part II GS (40m)</b> → Pass 1 (18m Sci/INM/Geo/CA) + Pass 2 (22m Math/Physics math).</li>
          <li><b>Min 140–150: Option (E) Risk Audit</b> → Mark <b>Option (E)</b> on pure blind guesses (`0` penalty vs `−0.33` risk!); verify `D` multi-true items.</li>
        </ul>
      </div>
    </div>
  </div>

</body></html>"""
    html_doc = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", html_doc)
    return html_doc, chapters_meta


def main() -> None:
    os.makedirs(TEMP_DIR, exist_ok=True)
    c_over = make_unified_overview_chart(os.path.join(TEMP_DIR, "tre4_unified_chart.png"))
    full_html, chapters_meta = build_html(c_over)

    uid = uuid.uuid4().hex[:10]
    hp = os.path.join(TEMP_DIR, f"_u_{uid}.html")
    rp = os.path.join(TEMP_DIR, f"_u_{uid}_raw.pdf")
    ud = os.path.join(TEMP_DIR, f"_prof_{uid}")
    os.makedirs(ud, exist_ok=True)
    with open(hp, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = _find_chrome()
    subprocess.run(
        [
            chrome, "--headless", "--disable-gpu", "--no-sandbox",
            "--no-pdf-header-footer", f"--user-data-dir={ud}",
            f"--print-to-pdf={rp}", _uri(hp),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    doc = pymupdf.open(rp)
    tot = len(doc)
    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)

    named = doc.resolve_names()
    sec_starts: list[tuple[int, int, str, str]] = []
    for cid, aid, title, _, prio in chapters_meta:
        pg1 = int(named[aid].get("page", 0)) + 1 if aid in named else cid
        sec_starts.append((pg1, cid, title, prio))

    toc = [[1, "TRE 4.0 Master Strategy (All 3 Parts Overview)", 1]]
    for pg1, cid, title, _ in sec_starts:
        toc.append([2, f"CH {cid:02d}. {title}", pg1])
    doc.set_toc(toc)

    hdr_str = "BPSC TRE 4.0  |  Unified Master Strategy (Part I-30, Part II-40 & Part III-80)"
    ftr_str = "BPSC TRE 4.0 Complete Strategy (Parts I, II & III)  |  Rajkumar Sharma"

    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        ch_id, ch_prio = 0, "MIMP"
        for spg, cid, _, sprio in sec_starts:
            if spg <= pi:
                ch_id, ch_prio = cid, sprio
        ch_label = f"CH {ch_id:02d}" if ch_id > 0 else "TOC"

        pg.draw_line((26, 20), (r.width - 26, 20), color=(0.82, 0.86, 0.92), width=0.6)
        tw_h = pymupdf.TextWriter(r)
        tw_h.append((26, 15), hdr_str, font=f_reg, fontsize=7.4)
        tw_h.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)

        _stamp_top_right(pg, f_bld, ch_label, ch_prio)

        pg.draw_line((26, r.height - 22), (r.width - 26, r.height - 22), color=(0.78, 0.83, 0.90), width=0.7)
        tw_f = pymupdf.TextWriter(r)
        tw_f.append((26, r.height - 12), ftr_str, font=f_reg, fontsize=7.6)
        tw_f.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)

        p_str = f"Page {pi} of {tot}"
        pw = f_bld.text_length(p_str, fontsize=7.6)
        tw_p = pymupdf.TextWriter(r)
        tw_p.append((r.width - 26 - pw, r.height - 12), p_str, font=f_bld, fontsize=7.6)
        tw_p.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)

    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
    tmp_out = OUT_PDF + ".tmp.pdf"
    doc.save(tmp_out, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp_out, OUT_PDF)

    for p in (hp, rp):
        if os.path.exists(p):
            os.remove(p)

    chk = pymupdf.open(OUT_PDF)
    print(f"BUILT: {OUT_PDF} | pages={len(chk)} | p1_links={len(chk[0].get_links())} | toc={len(chk.get_toc())} | sizeMB={os.path.getsize(OUT_PDF)/1048576:.2f}")
    chk.close()


if __name__ == "__main__":
    main()
