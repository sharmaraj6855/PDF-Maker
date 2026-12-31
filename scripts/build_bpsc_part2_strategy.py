# -*- coding: utf-8 -*-
"""
Generate: f:\\PDF Maker\\BPSC TRE 4.0\\Strategy\\BPSC_Tre_4.0_Part_II_Strategy.pdf
Evidence-Based BPSC TRE 4.0 Part II (General Studies - 40 Marks) Strategy Guide.

Anchored on ALL 118 Verified BPSC TRE 1.0 (40), 2.0 (40), and 3.0 (38) GS PYQs
from General_Studies_All_PYQ.pdf & strategy_gs_118_data.py.
Follows exact BPSC TRE 4.0 styling: Cambria typography, clickable Page-1 TOC,
nested bookmarks, glowing MIMP/IMP/PYQ badges, transparent top-right CH XX,
2x supersampled Cambria charts, clear ACTUAL vs PREDICTED tags, and Rajkumar Sharma footer.
"""
from __future__ import annotations

import html
import os
import re
import subprocess
import sys
import uuid
from collections import Counter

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
from strategy_gs_118_data import GS_RECORDS_118, compute_gs_metrics

OUT_PDF = os.path.join(BPSC_ROOT, "Strategy", "BPSC_Tre_4.0_Part_II_Strategy.pdf")

GS_SECTIONS = [
    (1, "Elementary Mathematics & Quantitative Aptitude", "1.Elementary_Mathematics/", 8, "MIMP", "Work & Time, Mensuration 2D/3D, Profit-Loss/%, Algebra, Ratios, Probability"),
    (2, "General Science (Physics, Chemistry & Biology)", "2.General_Science/", 8, "MIMP", "Optics/Human Eye, Electricity (R, I^2R), Laws of Motion, Reproduction, Diseases"),
    (3, "Indian National Movement & Bihar Freedom History", "3.Indian_National_Movement/", 8, "MIMP", "Bihar 1857/BPCC/BSP/Champaran/AIKS, INC 1885, Gandhi Mass Movements, Reforms"),
    (4, "Geography, Environment & Bihar Geography", "4.Geography_and_Environment/", 8, "MIMP", "Physiography/Peaks, Monsoon/Cyclones, Soils, Bihar Census 8.58%/Rohtas/Bhagalpur"),
    (5, "Current Affairs, Polity, Economy & General Awareness", "5.Polity_Economy_and_General_Awareness/", 8, "MIMP", "12-18m National/Intl CA, ISRO/Green Energy, Constitutional Bills, Bihar Culture"),
    (6, "Mental Ability & Logical Reasoning (Syllabus Defense)", "6.Mental_Ability_and_Reasoning/", 0, "IMP", "0 Qs in PGT CS 118 PYQs; keep Series/Coding/Blood Rel/Clock cheat sheet ready"),
]


def svg_gs_architecture(m_all: dict) -> str:
    """Clean 3D-styled Cambria vector diagram explaining 118 GS PYQs + Zero Double-Counting."""
    return f"""<svg viewBox='0 0 680 150' width='630' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>
  <defs>
    <linearGradient id='g1' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#DBEAFE'/><stop offset='100%' stop-color='#BFDBFE'/></linearGradient>
    <linearGradient id='g2' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#FEF3C7'/><stop offset='100%' stop-color='#FDE68A'/></linearGradient>
    <linearGradient id='g3' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#D1FAE5'/><stop offset='100%' stop-color='#A7F3D0'/></linearGradient>
  </defs>
  <rect x='2' y='2' width='676' height='146' rx='8' fill='#F8FAFC' stroke='#CBD5E1'/>
  <text x='340' y='19' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Source Partition of All {m_all['total']} Verified BPSC TRE 1.0–3.0 Part-II GS Questions (Zero Double-Counting)</text>

  <rect x='22' y='30' width='200' height='74' rx='7' fill='url(#g1)' stroke='#0369A1' stroke-width='1.5'/>
  <text x='122' y='49' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0369A1'>NCERT CORE (CLASS 6–12)</text>
  <text x='122' y='73' text-anchor='middle' font-size='20' font-weight='700' fill='#0F294A'>{m_all['NCERT_STD']} Qs (71.2%)</text>
  <text x='122' y='92' text-anchor='middle' font-size='8.0' fill='#1E293B'>Math + Science + History + Geography</text>

  <text x='234' y='72' text-anchor='middle' font-size='16' font-weight='700' fill='#475569'>+</text>

  <rect x='246' y='30' width='188' height='74' rx='7' fill='url(#g2)' stroke='#D97706' stroke-width='1.5'/>
  <text x='340' y='49' text-anchor='middle' font-size='9.5' font-weight='700' fill='#B45309'>BIHAR SPECIAL &amp; SCERT</text>
  <text x='340' y='73' text-anchor='middle' font-size='20' font-weight='700' fill='#78350F'>{m_all['BIHAR_SP']} Qs (11.9%)</text>
  <text x='340' y='92' text-anchor='middle' font-size='8.0' fill='#78350F'>Freedom Leaders, Census, Districts, Culture</text>

  <text x='446' y='72' text-anchor='middle' font-size='16' font-weight='700' fill='#475569'>+</text>

  <rect x='458' y='30' width='200' height='74' rx='7' fill='url(#g3)' stroke='#059669' stroke-width='1.6'/>
  <text x='558' y='49' text-anchor='middle' font-size='9.5' font-weight='700' fill='#047857'>CURRENT AFFAIRS &amp; STATIC GA</text>
  <text x='558' y='73' text-anchor='middle' font-size='20' font-weight='700' fill='#065F46'>{m_all['CA_STATIC']} Qs (16.9%)</text>
  <text x='558' y='92' text-anchor='middle' font-size='8.0' fill='#064E3B'>ISRO, Bills/Schemes, Summits, Indices (12–18m)</text>

  <rect x='22' y='113' width='636' height='25' rx='5' fill='#0F294A'/>
  <text x='340' y='129' text-anchor='middle' font-size='9.2' font-weight='700' fill='#FFFFFF'>Sum Check: {m_all['NCERT_STD']} + {m_all['BIHAR_SP']} + {m_all['CA_STATIC']} = {m_all['total']} Verified GS Qs  |  Exact Match: {m_all['EQM']} (69.5%)  |  Concept/Applied: {m_all['CBM']} (30.5%)</text>
</svg>"""


def make_gs_source_chart(out_png: str, metrics: dict) -> str:
    """2x supersampled grouped bar chart: Exam-wise GS Source Composition."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    W, H = 620 * S, 255 * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(12 * S, bold=True)
    f_lbl = _pil_font(9 * S, bold=True)
    f_val = _pil_font(9 * S, bold=True)
    f_tck = _pil_font(9 * S, bold=False)

    dr.text((W // 2, 18 * S), "VERIFIED GS SOURCE MIX ACROSS EXAMS (40 + 40 + 38 = 118 Qs)", font=f_ttl, fill="#0F294A", anchor="mm")
    cats = [
        ("NCERT Core (6–12)", "NCERT_STD", "#1E40AF"),
        ("Bihar Special / SCERT", "BIHAR_SP", "#D97706"),
        ("Current Affairs / Static GA", "CA_STATIC", "#059669"),
    ]
    lx = 62 * S
    for nm, _, col in cats:
        dr.rectangle([lx, 35 * S, lx + 11 * S, 46 * S], fill=col)
        dr.text((lx + 15 * S, 40.5 * S), nm, font=f_tck, fill="#1E293B", anchor="lm")
        lx += 178 * S

    x0, y0, x1, y1 = 48 * S, 58 * S, W - 22 * S, H - 32 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)
    mx = 35
    for g in range(0, mx + 1, 5):
        gy = y1 - int((g / mx) * (y1 - y0))
        dr.line([(x0, gy), (x1, gy)], fill="#E2E8F0", width=S)
        dr.text((x0 - 6 * S, gy), str(g), font=f_tck, fill="#475569", anchor="rm")

    exams = [("TRE 1.0 (40)", "TRE 1.0"), ("TRE 2.0 (40)", "TRE 2.0"), ("TRE 3.0 (38)", "TRE 3.0")]
    gw = (x1 - x0) / 3
    bw = int(gw * 0.22)
    for ei, (lbl, ex) in enumerate(exams):
        gx_start = x0 + ei * gw + gw * 0.14
        dr.text((x0 + (ei + 0.5) * gw, y1 + 15 * S), lbl, font=f_lbl, fill="#0F294A", anchor="mm")
        for ci, (_, key, col) in enumerate(cats):
            val = metrics[ex][key]
            bx = int(gx_start + ci * (bw + 5 * S))
            bh = int((val / mx) * (y1 - y0))
            if bh > 0:
                dr.rectangle([bx, y1 - bh, bx + bw, y1], fill=col)
            dr.text((bx + bw // 2, y1 - bh - 7 * S), str(val), font=f_val, fill=col, anchor="mm")

    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def make_gs_topic_chart(out_png: str, top_rows: list[tuple[str, int, str]]) -> str:
    """2x supersampled horizontal bar chart of high-frequency GS topics across 118 PYQs."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    W, H = 620 * S, (65 + len(top_rows) * 23) * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(12 * S, bold=True)
    f_lbl = _pil_font(8.8 * S, bold=True)
    f_tck = _pil_font(8.5 * S, bold=False)

    dr.text((W // 2, 16 * S), "TOP HIGH-FREQUENCY GS TOPICS IN TRE 1.0–3.0 (Questions)", font=f_ttl, fill="#0F294A", anchor="mm")
    x0, y0, x1, y1 = 235 * S, 34 * S, W - 36 * S, H - 24 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)
    mx = max(10, max(v for _, v, _ in top_rows) + 2)
    for g in range(0, mx + 1, 2):
        gx = x0 + int((g / mx) * (x1 - x0))
        dr.line([(gx, y0), (gx, y1)], fill="#E2E8F0", width=S)
        dr.text((gx, y1 + 10 * S), str(g), font=f_tck, fill="#475569", anchor="mm")

    rh = (y1 - y0) / len(top_rows)
    for i, (nm, val, col) in enumerate(top_rows):
        ry = y0 + i * rh
        if i > 0:
            dr.line([(x0, ry), (x1, ry)], fill="#E2E8F0", width=S)
        dr.text((x0 - 7 * S, ry + rh / 2), nm, font=f_lbl, fill="#0F172A", anchor="rm")
        bw = int((val / mx) * (x1 - x0))
        bh = int(rh * 0.56)
        by = ry + (rh - bh) / 2
        dr.rectangle([x0, by, x0 + bw, by + bh], fill=col)
        dr.text((x0 + bw + 5 * S, by + bh / 2), f"{val} Qs", font=_pil_font(8 * S, bold=True), fill=col, anchor="lm")

    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def tag_src(src: str) -> str:
    if src == "NCERT_STD":
        return "<span class='tg tg-nc'>NCERT (6–12)</span>"
    if src == "BIHAR_SP":
        return "<span class='tg tg-bi'>Bihar / SCERT</span>"
    return "<span class='tg tg-ca'>CA / Static</span>"


def tag_depth(d: str) -> str:
    return "<span class='tg tg-eq'>Exact</span>" if d == "EQM" else "<span class='tg tg-cb'>Concept</span>"


CSS = """
  @page { size: A4; margin: 11.8mm 10.2mm 12.2mm 10.2mm; }
  * { box-sizing: border-box; }
  body {
    font-family: 'Cambria', Georgia, serif;
    font-size: 8.85pt; line-height: 1.33; color: #1E293B; margin: 0; padding: 0;
  }
  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #0369A1 55%, #0D7377 100%);
    color: #FFFFFF; border-radius: 9px; padding: 9px 14px; margin-bottom: 6px;
    border-bottom: 3.5px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.3pt; letter-spacing: 0.4px; color: #BAE6FD; font-weight: 700; margin-bottom: 3px;
  }
  .banner h1 { margin: 0; font-size: 14.2pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .banner p { margin: 3px 0 0; font-size: 8.0pt; color: #E0F2FE; }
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
  .kpi.am { border-top-color: #D97706; background: #FFFBEB; }
  .kpi.vi { border-top-color: #7C3AED; background: #F5F3FF; }
  .kpi-lbl { font-size: 6.9pt; font-weight: 700; color: #475569; text-transform: uppercase; }
  .kpi-val { font-size: 11.0pt; font-weight: 700; color: #0F294A; margin-top: 1px; }
  .kpi-sub { font-size: 7.0pt; color: #475569; margin-top: 1px; }

  .pb {
    display: inline-block; padding: 1.0px 5.8px; border-radius: 99px;
    font-size: 6.35pt; font-weight: 800; letter-spacing: 0.25px; vertical-align: middle; white-space: nowrap;
  }
  .pb-mimp { background: #059669; color: #FFFFFF; box-shadow: 0 0 4px rgba(16,185,129,0.55); }
  .pb-imp  { background: #2563EB; color: #FFFFFF; box-shadow: 0 0 4px rgba(59,130,246,0.55); }
  .pb-pyq  { background: #7C3AED; color: #FFFFFF; box-shadow: 0 0 4px rgba(139,92,246,0.55); }
  .pb3-wrap { display: inline-flex; gap: 3px; justify-content: center; align-items: center; }
  .pb3 { color: #FFFFFF; font-weight: 800; font-size: 5.5pt; padding: 1.0px 3.8px; border-radius: 3px; display: inline-block; }
  .pb3-m { background: #059669; }
  .pb3-i { background: #2563EB; }
  .pb3-p { background: #7C3AED; }

  .tag-act  { background: #DBEAFE; color: #1E40AF; font-weight: 800; padding: 0.8px 5.5px; border-radius: 4px; font-size: 6.8pt; text-transform: uppercase; display: inline-block; }
  .tag-pred { background: #FFEDD5; color: #C2410C; font-weight: 800; padding: 0.8px 5.5px; border-radius: 4px; font-size: 6.8pt; text-transform: uppercase; display: inline-block; }

  .tg { display: inline-block; padding: 0.6px 4.5px; border-radius: 3.5px; font-size: 6.5pt; font-weight: 700; white-space: nowrap; }
  .tg-nc { background: #DBEAFE; color: #0369A1; border: 1px solid #93C5FD; }
  .tg-bi { background: #FEF3C7; color: #B45309; border: 1px solid #FCD34D; }
  .tg-ca { background: #D1FAE5; color: #065F46; border: 1px solid #6EE7B7; }
  .tg-eq { background: #DCFCE7; color: #166534; }
  .tg-cb { background: #E0F2FE; color: #075985; }

  .sec-banner {
    background: linear-gradient(90deg, #0F294A 0%, #0369A1 72%, #0D7377 100%);
    color: #FFFFFF; border-radius: 7px; padding: 5.5px 11px; margin: 8px 0 5px;
    display: flex; justify-content: space-between; align-items: center; gap: 14px;
    page-break-after: avoid; break-after: avoid;
  }
  .sec-banner h2 { margin: 0; font-size: 10.2pt; color: #FFFFFF; line-height: 1.18; }
  .sec-sub { font-size: 6.9pt; color: #BAE6FD; font-weight: 700; text-align: right; max-width: 40%; line-height: 1.15; flex-shrink: 0; }

  .card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0369A1;
    border-radius: 6.5px; padding: 6.5px 9.5px; margin-bottom: 5.5px;
  }
  .card h3 { margin: 0 0 3.5px; font-size: 9.6pt; color: #0F294A; border-bottom: 1px solid #E2E8F0; padding-bottom: 2px; }

  .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; }
  .box-blue { background: #EFF6FF; border: 1px solid #BFDBFE; border-left: 3.5px solid #1D4ED8; border-radius: 5px; padding: 5px 8px; font-size: 8.05pt; }
  .box-em   { background: #ECFDF5; border: 1px solid #A7F3D0; border-left: 3.5px solid #059669; border-radius: 5px; padding: 5px 8px; font-size: 8.05pt; }
  .box-am   { background: #FFFBEB; border: 1px solid #FDE68A; border-left: 3.5px solid #D97706; border-radius: 5px; padding: 5px 8px; font-size: 8.05pt; }
  .box-vi   { background: #F5F3FF; border: 1px solid #DDD6FE; border-left: 3.5px solid #7C3AED; border-radius: 5px; padding: 5px 8px; font-size: 8.05pt; }
  .box-warn { background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C; border-radius: 5px; padding: 5.5px 8.5px; font-size: 8.1pt; margin: 4px 0; }

  table { width: 100%; border-collapse: collapse; margin: 3.5px 0; font-size: 7.7pt; }
  tr { break-inside: avoid; }
  th {
    background: #0F294A; color: #FFFFFF; padding: 2.8px 4.2px;
    text-align: center !important; vertical-align: middle !important;
    border: 1px solid #0F294A; font-weight: 700;
  }
  th.th-act  { background: #1E3A8A !important; }
  th.th-pred { background: #C2410C !important; }
  td {
    padding: 2.3px 4.2px; border: 1px solid #CBD5E1;
    text-align: center !important; vertical-align: middle !important;
  }
  td.tl { text-align: left !important; }
  tr:nth-child(even) td { background: #F8FAFC; }
  a.toc-lnk { color: #1D4ED8; text-decoration: none; font-weight: 700; }

  ul.pts { margin: 2.5px 0 3px 15px; padding: 0; }
  ul.pts li { margin-bottom: 2.0px; font-size: 8.2pt; }

  code {
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2.5px; border-radius: 3px; font-size: 7.4pt;
  }
  .chart-wrap { text-align: center; border: 1px solid #CBD5E1; border-radius: 6px; padding: 4px; background: #FFFFFF; break-inside: avoid; }
  .chart-wrap img { max-width: 100%; height: auto; display: block; margin: 0 auto; }

  .mcq-box {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-left: 3.5px solid #EA580C;
    border-radius: 5px; padding: 4.5px 7.5px; margin-bottom: 4.5px; font-size: 7.9pt; break-inside: avoid;
  }
  .mcq-ans { color: #065F46; font-weight: 700; margin-top: 1.5px; font-size: 7.6pt; }

  .ledger-tbl { font-size: 6.35pt; line-height: 1.09; }
  .ledger-tbl th { padding: 1.8px 2.8px; }
  .ledger-tbl td { padding: 1.15px 2.8px; }
  .pb-break { page-break-before: always; break-before: page; }
"""


def build_html(metrics: dict, c_src: str, c_top: str) -> tuple[str, list[tuple[int, str, str, str]]]:
    m_all = metrics["ALL"]

    chapters_meta = [
        (1, "sec_1", "Part II Exam Architecture & Verified 5x8 Block Pattern", "Role in 120M Merit, TRE 1.0–3.0 counts & NCERT/Bihar/CA matching rules", "MIMP"),
        (2, "sec_2", "Subject-Wise & Topic-Wise PYQ Analysis (118 Verified Qs)", "Exact subtopic hit distribution across Math, Science, INM, Geo & CA/Polity", "MIMP"),
        (3, "sec_3", "Textbook (NCERT/SCERT) vs Bihar Special vs Current Affairs", "Quantifying 71.2% NCERT, 11.9% Bihar GK & 16.9% Current Affairs weightage", "MIMP"),
        (4, "sec_4", "Complete Question-Level Audit Ledger (All 118 GS PYQs)", "Exam Year, Q#, Section, Topic, Source Tag & Exact Fact for TRE 1.0–3.0", "MIMP"),
        (5, "sec_5", "Frequently Repeated Topics & 5-Option D/E Traps (MIMP / IMP)", "Verified cross-exam repeat themes & real Option D/E trap case studies", "MIMP"),
        (6, "sec_6", "Verified Trends vs Predicted TRE 4.0 GS & Sample Traps", "Observed stability separated from predicted shifts + 10 TRE 4.0 GS traps", "IMP"),
        (7, "sec_7", "Practical 60-Hour GS Study Plan, Order & Exam Execution", "Step-by-step sequence, time allocation, Part-II folder map & 40-min hall plan", "MIMP"),
    ]

    toc_rows = []
    for cid, aid, title, desc, prio in chapters_meta:
        pcell = pcluster() if prio == "MIMP" else f"{pb('IMP')} {pb('PYQ')}"
        toc_rows.append(
            f"<tr><td><b>{cid}</b></td>"
            f"<td class='tl'><a class='toc-lnk' href='#{aid}'>CH {cid:02d}. {html.escape(title)}</a></td>"
            f"<td class='tl' style='font-size:7.4pt'>{html.escape(desc)}</td>"
            f"<td>{pcell}</td></tr>"
        )

    # CH 01: 6-folder table
    sec_rows = []
    for sid, nm, fdr, pred_q, prio, scope in GS_SECTIONS:
        sub = [r for r in GS_RECORDS_118 if r["sec"] == sid]
        q1 = sum(1 for r in sub if r["exam"] == "TRE 1.0")
        q2 = sum(1 for r in sub if r["exam"] == "TRE 2.0")
        q3 = sum(1 for r in sub if r["exam"] == "TRE 3.0")
        tot_s = len(sub)
        nc = sum(1 for r in sub if r["src"] == "NCERT_STD")
        bi = sum(1 for r in sub if r["src"] == "BIHAR_SP")
        ca = sum(1 for r in sub if r["src"] == "CA_STATIC")
        tbadge = pb(prio)
        sec_rows.append(
            f"<tr><td>{sid}</td>"
            f"<td class='tl'><b>{html.escape(nm)}</b><br><code>{fdr}</code> — <span style='font-size:6.8pt;color:#475569'>{html.escape(scope)}</span></td>"
            f"<td style='background:#EFF6FF'>{q1}</td>"
            f"<td style='background:#EFF6FF'>{q2}</td>"
            f"<td style='background:#EFF6FF'>{q3}</td>"
            f"<td style='background:#EFF6FF;font-weight:700;color:#1E40AF'>{tot_s}</td>"
            f"<td>{nc} / {bi} / {ca}</td>"
            f"<td style='background:#FFF7ED;font-weight:800;color:#C2410C'>{pred_q} ({pred_q/40*100:.0f}%)</td>"
            f"<td>{tbadge}</td></tr>"
        )
    sec_rows.append(
        "<tr style='background:#EEF2FF;font-weight:800'><td colspan='2'>TOTAL PART II GENERAL STUDIES</td>"
        "<td>40</td><td>40</td><td>38*</td><td style='color:#1E40AF'>118</td>"
        "<td>84 / 14 / 20</td><td style='color:#C2410C'>40 (100%)</td><td>" + pcluster() + "</td></tr>"
    )

    # CH 02: Topic breakdown per section
    topic_blocks = []
    sec_titles = {
        1: "2.1 Elementary Mathematics (24 Qs — Fixed 8 Qs/Exam)",
        2: "2.2 General Science (24 Qs — Fixed 8 Qs/Exam)",
        3: "2.3 Indian National Movement & Bihar Freedom History (24 Qs — Fixed 8 Qs/Exam)",
        4: "2.4 Geography, Environment & Bihar Geography (24 Qs — Fixed 8 Qs/Exam)",
        5: "2.5 Current Affairs, Polity & General Awareness (22 Qs — 8/8/6 Extracted)",
    }
    for sid in range(1, 6):
        sub = [r for r in GS_RECORDS_118 if r["sec"] == sid]
        cnt = Counter(r["topic"] for r in sub)
        rows = []
        for tname, tcnt in cnt.most_common():
            ex_list = ", ".join(f"{r['exam'].replace('TRE ','T')}:Q{r['qno']}" for r in sub if r["topic"] == tname)
            mimp_c = sum(1 for r in sub if r["topic"] == tname and r["prio"] == "MIMP")
            prio_lbl = "MIMP" if mimp_c >= (tcnt + 1) // 2 else "IMP"
            rows.append(f"<tr><td class='tl'><b>{html.escape(tname)}</b></td><td><b>{tcnt}</b></td><td class='tl' style='font-size:6.5pt'>{html.escape(ex_list)}</td><td>{pb(prio_lbl)}</td></tr>")
        topic_blocks.append(
            f"<div class='card' style='padding:4.5px 7.5px;margin-bottom:4px'><h3 style='font-size:8.8pt;margin-bottom:2px'>{sec_titles[sid]}</h3>"
            f"<table style='font-size:6.95pt;line-height:1.12;margin:1.5px 0'><tr><th style='width:34%'>Verified Topic Cluster</th><th style='width:7%'>Qs</th><th style='width:48%'>Exact Exam Occurrences</th><th style='width:11%'>Priority</th></tr>{''.join(rows)}</table></div>"
        )

    # CH 04: Ledger per exam
    sec_short = {1: "Math", 2: "Science", 3: "INM / Hist", 4: "Geography", 5: "CA / Polity"}
    def gs_ledger(ex: str) -> str:
        sub = sorted([r for r in GS_RECORDS_118 if r["exam"] == ex], key=lambda x: x["qno"])
        rows = []
        for r in sub:
            rows.append(
                f"<tr><td><b>Q{r['qno']}</b></td><td>{sec_short[r['sec']]}</td>"
                f"<td class='tl'>{html.escape(r['topic'])}</td>"
                f"<td class='tl'>{html.escape(r['sub'])}</td>"
                f"<td>{tag_src(r['src'])}</td><td>{pb(r['prio'])}</td>"
                f"<td class='tl' style='font-size:6.15pt'>{html.escape(r['ref'])}</td></tr>"
            )
        return "".join(rows)

    html_doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>

  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 • PART II GENERAL STUDIES (40 MARKS)  •  EVIDENCE-BASED STRATEGY &amp; PYQ FORENSIC</span>
      <span class="pill">118 VERIFIED GS PYQs • TRE 1.0, 2.0 &amp; 3.0</span>
    </div>
    <h1>BPSC TRE 4.0 Part II (General Studies-40) — Complete Exam Strategy</h1>
    <p>Subject-Wise &amp; Topic-Wise PYQ Analysis Across BPSC TRE 1.0, 2.0 &amp; 3.0, Bihar-Special Breakdown, Expected Patterns &amp; 60-Hour Prep Plan</p>
  </div>

  <div class="kpi-row">
    <div class="kpi"><div class="k-lbl"><span class="tag-act">Verified</span> GS Dataset</div><div class="k-val">118 BPSC PYQs</div><div class="k-sub">TRE 1.0 (40) + 2.0 (40) + 3.0 (38*)</div></div>
    <div class="kpi em"><div class="k-lbl"><span class="tag-act">Fixed Pattern</span> 5x8 Formula</div><div class="k-val">8 Qs Per Block</div><div class="k-sub">Math · Sci · INM · Geo · CA/GA = 40</div></div>
    <div class="kpi am"><div class="k-lbl"><span class="tag-act">Merit Impact</span> 33.3% Share</div><div class="k-val">40 / 120 Merit</div><div class="k-sub">71.2% NCERT + 11.9% Bihar + 16.9% CA</div></div>
    <div class="kpi vi"><div class="k-lbl"><span class="tag-pred">TRE 4.0 Target</span> Safe GS Score</div><div class="k-val">26+ / 40 Marks</div><div class="k-sub">With 52+ CS &rarr; 78+ Safe UR (−1/3 Risk)</div></div>
  </div>

  <div class="box-em" style="margin-bottom:6px">
    <b>Executive Summary (Part II GS-40):</b> Across <b>118 verified BPSC TRE 1.0–3.0 GS PYQs</b>, every paper uses a fixed <b>5×8 block split</b> (Math 8 + Science 8 + INM 8 + Geo/Env 8 + Polity/CA 8). Exact textbook audit shows <b>71.2% NCERT (Class 6–10)</b>, <b>11.9% Bihar Special</b>, and <b>16.9% Current Affairs/GA</b>. Because TRE 4.0 introduces <b>5 Options (A–E) with −1/3 negative marking</b> (Option E = Skip = 0 penalty), target <b>26–28 net marks</b> via high-accuracy NCERT Science/Math + Bihar INM/Geo and skip wild guesses using Option (E).
  </div>

  <div class="card">
    <h3 style="margin-bottom:4px">Table of Contents — Click Any Strategy Chapter to Jump Directly</h3>
    <table>
      <tr><th style="width:5%">CH</th><th style="width:36%">Chapter Title (Clickable TOC)</th><th style="width:43%">Evidence &amp; Strategic Scope</th><th style="width:16%">Priority</th></tr>
      {''.join(toc_rows)}
    </table>
    <div class="box-warn">
      <b>Evidence Integrity Notice:</b> All counts below come straight from the <b>118 verified Part-II GS questions</b> in <code>General_Studies_All_PYQ.pdf</code> (TRE 1.0 Aug 2023 Q1–40; TRE 2.0 Dec 2023 Q31–70; TRE 3.0 Jul 2024 Q31–68, where <i>*2 Qs Q69–70 were unavailable in the TRE 3.0 source extract</i>). Verified historical data (<span class="tag-act">Verified</span>) is strictly separated from forecasts (<span class="tag-pred">Predicted</span>).
    </div>
  </div>

  <!-- CH 01 -->
  <div id="sec_1" class="sec-banner pb-break">
    <h2>CH 01. Part II Exam Architecture &amp; Verified 5x8 Block Pattern</h2>
    <span class="sec-sub">Role in 120-Mark Merit • Fixed Subject Symmetry</span>
  </div>
  <div class="card">
    <h3>1.1 Official 5-Block Distribution Across TRE 1.0, 2.0 &amp; 3.0 vs Predicted TRE 4.0</h3>
    <table>
      <tr>
        <th style="width:3%">#</th><th style="width:39%">Part II Subject &amp; Folder Mapping</th>
        <th class="th-act" style="width:5%">1.0</th><th class="th-act" style="width:5%">2.0</th><th class="th-act" style="width:5%">3.0</th>
        <th class="th-act" style="width:6%">118 Tot</th><th style="width:13%">NCERT / Bihar / CA</th>
        <th class="th-pred" style="width:11%">TRE 4.0 Pred</th><th style="width:13%">Priority</th>
      </tr>
      {''.join(sec_rows)}
    </table>
    <div style="text-align:center;margin:4px 0">{svg_gs_architecture(m_all)}</div>
    <div class="two-col" style="margin-top:4px">
      <div class="box-blue">
        <b>Why Part II GS Decides Selection Alongside CS (40/120 = 33.3%):</b><br>
        Part I Language (30Q) is purely qualifying (`9/30` to pass). Final merit comes ONLY from <b>Part II GS (40M) + Part III CS (80M) = 120M</b>. Because strong Computer Science candidates cluster around `48–56/80`, scoring <b>25–28/40 in GS</b> rather than `15/40` creates an unbeatable `+10` merit lead!
      </div>
      <div class="box-am">
        <b>Mental Ability (`6.Mental_Ability_and_Reasoning/`) Reality Check:</b><br>
        Across all <b>118 verified PGT CS Part-II PYQs</b>, BPSC asked <b>8 Math + 8 Sci + 8 INM + 8 Geo + 8 CA/GA</b> cleanly with <b>0 pure Reasoning Qs</b>. However, because TRE syllabus guidelines mention Mental Ability &amp; Reasoning alongside Elementary Math, keep <code>Reasoning_Cheat.pdf</code> as a 4-hour defensive polish!
      </div>
    </div>
  </div>

  <!-- CH 02 -->
  <div id="sec_2" class="sec-banner pb-break">
    <h2>CH 02. Subject-Wise &amp; Topic-Wise PYQ Analysis (118 Verified Qs)</h2>
    <span class="sec-sub">Exact Topic Hit Frequency • High-Yield Subtopics Marked MIMP / IMP</span>
  </div>
  <div class="two-col" style="margin-bottom:4px">
    <div class="chart-wrap"><img style="max-height:178px;width:auto" src="{_uri(c_src)}" alt="GS Source Chart"/></div>
    <div class="chart-wrap"><img style="max-height:178px;width:auto" src="{_uri(c_top)}" alt="GS Topic Chart"/></div>
  </div>
  {''.join(topic_blocks[:2])}
  <div class="pb-break"></div>
  {''.join(topic_blocks[2:])}

  <!-- CH 03 -->
  <div id="sec_3" class="sec-banner pb-break">
    <h2>CH 03. NCERT / SCERT vs Bihar Special vs Current Affairs Breakdown</h2>
    <span class="sec-sub">Where Each Question Actually Originates • Class 6–12 Coverage</span>
  </div>
  <div class="card">
    <h3>3.1 Exam-Wise Source Comparison &amp; Depth Distribution (Zero Double-Counting)</h3>
    <table>
      <tr>
        <th rowspan="2">Exam Cycle</th><th rowspan="2">Verified Qs</th>
        <th colspan="3" class="th-act">Mutually Exclusive Source Split (Sums to 100%)</th>
        <th colspan="2" class="th-act">Question Depth</th>
      </tr>
      <tr><th>NCERT Core (6–12)</th><th>Bihar Special / SCERT</th><th>Current Affairs &amp; Static GA</th><th>Exact (EQM)</th><th>Concept / Calc (CBM)</th></tr>
      <tr><td><b>TRE 1.0 (Aug '23)</b></td><td>40</td><td><b>26</b> (65.0%)</td><td><b>9</b> (22.5%)</td><td><b>5</b> (12.5%)</td><td>25 (62.5%)</td><td>15 (37.5%)</td></tr>
      <tr><td><b>TRE 2.0 (Dec '23)</b></td><td>40</td><td><b>30</b> (75.0%)</td><td><b>1</b> (2.5%)</td><td><b>9</b> (22.5%)</td><td>29 (72.5%)</td><td>11 (27.5%)</td></tr>
      <tr><td><b>TRE 3.0 (Jul '24)</b></td><td>38</td><td><b>28</b> (73.7%)</td><td><b>4</b> (10.5%)</td><td><b>6</b> (15.8%)</td><td>28 (73.7%)</td><td>10 (26.3%)</td></tr>
      <tr style='background:#EEF2FF;font-weight:800'><td>TOTAL (1.0–3.0)</td><td>118</td><td style='color:#1E40AF'>84 (71.2%)</td><td style='color:#B45309'>14 (11.9%)</td><td style='color:#065F46'>20 (16.9%)</td><td>82 (69.5%)</td><td>36 (30.5%)</td></tr>
    </table>
    <h3 style="margin-top:6px">3.2 Exact NCERT / Bihar Textbook Mapping by Class Level</h3>
    <table>
      <tr><th style="width:20%">Source Book Bracket</th><th style="width:10%">Verified Qs</th><th style="width:40%">Exact NCERT / SCERT Chapters Proven in PYQs</th><th style="width:30%">Strategic Takeaway for CS Aspirants</th></tr>
      <tr><td class='tl'><b>NCERT Class 6–8 Math &amp; Sci</b></td><td><b>20 Qs</b></td><td class='tl'>Percentages, Profit-Loss, Work-Time, Ratio, Linear Eqs, Cubes, Exponents, Mensuration, Microorganisms/Reprod</td><td class='tl'>{pb('MIMP')} Forms the easiest 100%-accuracy arithmetic core in every paper!</td></tr>
      <tr><td class='tl'><b>NCERT Class 9–10 Math, Sci, Hist &amp; Geo</b></td><td><b>46 Qs</b></td><td class='tl'>Class X Light/Eye/Electricity (exact back-ex Qs!), Acids/Metals, Reproduction, Nationalism in India, India Size/Climate/Resources</td><td class='tl'>{pb('MIMP')} <b>TRE 3.0 copied Class 10 NCERT Electricity &amp; Light questions verbatim!</b></td></tr>
      <tr><td class='tl'><b>NCERT Class 11–12 Geo, Bio &amp; Mod Hist</b></td><td><b>18 Qs</b></td><td class='tl'>India Physical Env (Gondwana, Trewartha, Cyclone lat, Hazards), Human Geography (Dry point), Quit India/Reforms</td><td class='tl'>{pb('IMP')} Explains high-level Geography questions that surprise shallow readers.</td></tr>
      <tr><td class='tl'><b>Bihar Special (SCERT &amp; Census/Eco)</b></td><td><b>14 Qs</b></td><td class='tl'>1857 Kunwar Singh, BPCC 1908, Anushilan 1913, BSP 1931, Champaran, AIKS 1936, Bihar 8.58% Pop, South Ganga, Rohtas/Bhagalpur</td><td class='tl'>{pb('MIMP')} <b>Guaranteed 3–6 Bihar Qs/paper</b> across History, Geo &amp; Heritage!</td></tr>
      <tr><td class='tl'><b>Current Affairs &amp; Static GA (12–18m)</b></td><td><b>20 Qs</b></td><td class='tl'>ISRO (Chandrayaan-3, Gaganyaan), CAA, UPI, Green Hydrogen, G20/G7, Indices, Nobel/Cinema/Sports</td><td class='tl'>{pb('MIMP')} Focus strictly on last <b>12 months</b> national/ISRO/Bihar/awards news.</td></tr>
    </table>
  </div>

  <!-- CH 04 -->
  <div id="sec_4" class="sec-banner pb-break">
    <h2>CH 04. Complete Question-Level Audit Ledger (All 118 GS PYQs)</h2>
    <span class="sec-sub">Exam Year • Question # • Topic • Source • Priority • Verified Reference</span>
  </div>
  <div class="card">
    <h3>4.1 BPSC TRE 1.0 (Aug 2023 • Q1–Q40): All 40 Verified GS PYQs</h3>
    <table class="ledger-tbl">
      <tr><th style="width:6%">Q#</th><th style="width:10%">Block</th><th style="width:20%">Topic</th><th style="width:24%">Verified Fact / Solution</th><th style="width:11%">Source</th><th style="width:7%">Prio</th><th style="width:22%">Textbook / Source Ref</th></tr>
      {gs_ledger('TRE 1.0')}
    </table>
  </div>
  <div class="card pb-break">
    <h3>4.2 BPSC TRE 2.0 (Dec 2023 • Q31–Q70): All 40 Verified GS PYQs</h3>
    <table class="ledger-tbl">
      <tr><th style="width:6%">Q#</th><th style="width:10%">Block</th><th style="width:20%">Topic</th><th style="width:24%">Verified Fact / Solution</th><th style="width:11%">Source</th><th style="width:7%">Prio</th><th style="width:22%">Textbook / Source Ref</th></tr>
      {gs_ledger('TRE 2.0')}
    </table>
  </div>
  <div class="card pb-break">
    <h3>4.3 BPSC TRE 3.0 (Jul 2024 • Q31–Q68): All 38 Extracted Verified GS PYQs</h3>
    <table class="ledger-tbl">
      <tr><th style="width:6%">Q#</th><th style="width:10%">Block</th><th style="width:20%">Topic</th><th style="width:24%">Verified Fact / Solution</th><th style="width:11%">Source</th><th style="width:7%">Prio</th><th style="width:22%">Textbook / Source Ref</th></tr>
      {gs_ledger('TRE 3.0')}
    </table>
  </div>

  <!-- CH 05 -->
  <div id="sec_5" class="sec-banner pb-break">
    <h2>CH 05. Frequently Repeated Topics &amp; 5-Option D/E Traps (MIMP / IMP)</h2>
    <span class="sec-sub">Recurring Themes • Verified Option D &amp; E Trap Analysis</span>
  </div>
  <div class="card">
    <h3>5.1 Six High-Repeat Conceptual Clusters Verified Across TRE 1.0–3.0</h3>
    <table>
      <tr><th style="width:24%">Repeated Cluster</th><th style="width:8%">Hits</th><th style="width:10%">Priority</th><th style="width:26%">Exact Exam Q# References</th><th style="width:32%">Core Fact / Formula Must-Memorize</th></tr>
      <tr><td class='tl'><b>Mensuration, Algebra &amp; Number System</b></td><td><b>14 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q1, Q6, Q8 · 2.0: Q31–34, Q36 · 3.0: Q31, Q33, Q35–37</td><td class='tl'>4-wall area <code>2(l+b)h</code>; Cylinder TSA <code>2πr(r+h)</code>; <code>b²−4ac&gt;0</code> distinct real roots; <code>(x+1/x)² = x²+1/x²+2</code></td></tr>
      <tr><td class='tl'><b>Optics, Eye Defects &amp; Class X Electricity</b></td><td><b>8 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q9 · 2.0: Q39, Q45 · 3.0: Q39–42</td><td class='tl'>Myopia = concave lens; image at Retina; <code>5</code> equal wires in parallel → <code>R/R'=25</code>; Power <code>P=I²R</code>; 5cm convex magnifier</td></tr>
      <tr><td class='tl'><b>Biology Reproduction, Immunity &amp; Plants</b></td><td><b>11 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q13–16 · 2.0: Q40, Q42, Q44 · 3.0: Q43–45</td><td class='tl'>Photosynthesis CO<sub>2</sub> = reduction; Yeast = budding; Vas deferens = male; Anther = pollen; Lymphocytes = immunity</td></tr>
      <tr><td class='tl'><b>Bihar Freedom Leaders &amp; Orgs</b></td><td><b>7 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q37–40 · 2.0: Q63 · 3.0: Q53, Q68</td><td class='tl'>BPCC (1908), Anushilan Patna (1913 Sanyal), Champaran (1917 Rajendra P.), BSP (1931 JP/Phulan), AIKS (1936 Sahajanand)</td></tr>
      <tr><td class='tl'><b>Indian Nationalism &amp; Reform Milestones</b></td><td><b>11 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q33, Q35 · 2.0: Q64–65, Q67–70 · 3.0: Q62–66</td><td class='tl'>W.C. Bonnerjee (1885), Bengal Partition (16 Oct 1905), Queen's Proc (1 Nov 1858), Quit India (8 Aug 1942), Bardoli (Patel)</td></tr>
      <tr><td class='tl'><b>Bihar Geo/Census &amp; Monsoon/Physiography</b></td><td><b>12 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q27–32 · 2.0: Q55–56, Q59, Q61 · 3.0: Q57, Q59, Q61</td><td class='tl'>Bihar pop 8.58%, Rohtas = paddy, Bhagalpur = silk; Coromandel = Oct-Nov retreating rain; E. Ghats peak = Jindhagada!</td></tr>
    </table>
    <h3 style="margin-top:6px">5.2 Verified 5-Option ('D' &amp; 'E') Traps Observed in Part II GS Papers</h3>
    <div class="two-col">
      <div class="box-vi">
        <b>Option (E) "None of the above" Traps (Verify Exactness!):</b>
        <ul class="pts">
          <li><b>TRE 3.0 Q31 Math:</b> `(x + 1/x)^2` needs `+2`, options had `+1` → <b>(E)</b>!</li>
          <li><b>TRE 3.0 Q34 Ratio:</b> `2:5` numbers are `44` &amp; `110`, option swapped order `110 and 44` → <b>(E)</b>!</li>
          <li><b>TRE 3.0 Q40 Science:</b> Heater `I^2 R = 15^2 * 8 = 1800 W`, options gave `220/120/210` → <b>(E)</b>!</li>
          <li><b>TRE 3.0 Q59 Geo:</b> Highest Eastern Ghats peak is <b>Jindhagada</b> (not Mahendragiri) → <b>(E)</b>!</li>
          <li><b>TRE 2.0 Q70 INM:</b> "Charter of Slavery" for GOI Act 1935 was <b>Nehru</b> (absent from options) → <b>(E)</b>!</li>
        </ul>
      </div>
      <div class="box-em">
        <b>Option (D) "More than one of the above" Traps (Test Every Choice!):</b>
        <ul class="pts">
          <li><b>TRE 2.0 Q36 Algebra:</b> When `a = b`, `X = 0 < 30 = Y`, making BOTH (A) and (C) true → <b>(D)</b>!</li>
          <li><b>TRE 1.0 Q15 Science:</b> Respiration involves BOTH arched (expiration) and flattened/lowered diaphragm → <b>(D)</b>!</li>
          <li><b>TRE 2.0 Q45 Science:</b> Both Archery and Space Rocket demonstrate Newton's 3rd Law → <b>(D)</b>!</li>
          <li><b>TRE 3.0 Q47 CA/Polity:</b> CAA 2024 uses BOTH Postal Dept &amp; Census Dept → <b>(D)</b>!</li>
          <li><b>TRE 3.0 Q65 INM:</b> Gandhi started BOTH Quit India and Non-Cooperation Movements → <b>(D)</b>!</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- CH 06 -->
  <div id="sec_6" class="sec-banner pb-break">
    <h2>CH 06. Verified Trends vs Predicted TRE 4.0 GS &amp; Probable Traps</h2>
    <span class="sec-sub">Separating Historical Facts From Predicted Patterns &amp; Questions</span>
  </div>
  <div class="card">
    <div class="two-col" style="margin-bottom:5px">
      <div class="box-blue">
        <span class="tag-act">Verified Historical Facts (TRE 1.0–3.0)</span>
        <ul class="pts">
          <li><b>Ironclad 5x8 Slot Symmetry:</b> Math (8) + Science (8) + INM (8) + Geo (8) + CA/Polity (8) held in every paper.</li>
          <li><b>Class 10 NCERT Verbatim Pull in TRE 3.0:</b> Wire `R/R'=25`, `1800W` heater, `5cm` convex lens &amp; Yeast budding are verbatim NCERT Class 10 Science questions!</li>
          <li><b>Bihar-Special Non-Negotiable Core:</b> 9 Qs in TRE 1.0, 1 in TRE 2.0, 4 in TRE 3.0 (`14/118 = 11.9%`), averaging ~4–5 easy direct marks per paper.</li>
        </ul>
      </div>
      <div class="box-warn" style="margin:0">
        <span class="tag-pred">Predicted TRE 4.0 Shifts &amp; Expected Weights</span>
        <ul class="pts">
          <li><b>Expected 40-Q Split:</b> Keep `8` Math (or `6` Math + `2` Reasoning), `8` Science, `8` INM, `8` Geo/Env, `8` CA/Polity (`4–5` Bihar-special embedded).</li>
          <li><b>More Class 9–10 NCERT Science &amp; Mensuration:</b> Expect direct textbook back-exercise traps turned into Option `(E)`!</li>
          <li><b>Safe Score Target:</b> Because GS accounts for <b>33.3% of final merit (40/120)</b>, target <b>26+/40</b> (`6–7` Math, `6–7` Sci, `5–6` INM, `5` Geo, `4–5` CA).</li>
        </ul>
      </div>
    </div>
    <h3>6.1 <span class="tag-pred">Predicted TRE 4.0</span> 10 High-Probability GS Practice Traps (With Option D/E Checks)</h3>
    <div class="two-col">
      <div>
        <div class="mcq-box"><b>Q1 [Math/NCERT]:</b> If SP is ₹450 after 10% discount on MP, and cost is ₹360, profit % is:<br>A) 20% &nbsp; B) 25% &nbsp; C) 15% &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (B) 25% — Profit = (450−360)/360 = 90/360 = 25%.</div></div>
        <div class="mcq-box"><b>Q2 [Math/Mensuration]:</b> Diagonal of cube with volume `64 cm^3` is:<br>A) `4 cm` &nbsp; B) `4 sqrt(2) cm` &nbsp; C) `4 sqrt(3) cm` &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (C) `4 sqrt(3)` cm — Edge `a = 4`, space diagonal = `a sqrt(3)`.</div></div>
        <div class="mcq-box"><b>Q3 [Science/Physics]:</b> Unit of Electric Power &amp; Focal length formula:<br>A) Watt (`I^2R`) &nbsp; B) Dioptre (`1/f(m)`) for lens power &nbsp; C) Both valid units &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (D) More than one — Watt is electric power (`I^2R`); Dioptre is lens power (`1/f`).</div></div>
        <div class="mcq-box"><b>Q4 [Science/Chem]:</b> Acid present in ant sting and vinegar respectively:<br>A) Acetic, Formic &nbsp; B) Methanoic, Acetic &nbsp; C) Citric, Lactic &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (B) Methanoic (Formic) acid in ant sting &amp; Acetic acid in vinegar (NCERT X Ch 2).</div></div>
        <div class="mcq-box"><b>Q5 [Science/Bio]:</b> Which plant hormone promotes cell division and delays leaf aging?<br>A) Auxin &nbsp; B) Cytokinin &nbsp; C) Abscisic acid &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (B) Cytokinin — Abscisic acid inhibits growth; Cytokinin promotes cell division.</div></div>
      </div>
      <div>
        <div class="mcq-box"><b>Q6 [INM/Bihar]:</b> First session of Bihar Provincial Kisan Sabha (1929) at Sonpur was chaired by:<br>A) Dr. Rajendra Prasad &nbsp; B) Swami Sahajanand Saraswati &nbsp; C) Sri Krishna Singh &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (B) Swami Sahajanand Saraswati — Later presided over AIKS (1936, Lucknow).</div></div>
        <div class="mcq-box"><b>Q7 [INM/Acts]:</b> Separate electorate for Muslims was introduced first under:<br>A) Act of 1909 (Morley-Minto) &nbsp; B) Act of 1919 &nbsp; C) Act of 1935 &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (A) Indian Councils Act 1909 (1919 extended; 1935 introduced provincial autonomy).</div></div>
        <div class="mcq-box"><b>Q8 [Geo/Bihar]:</b> Which Bihar district produces maximum litchi (`Shahi Litchi` GI tag) &amp; makhana?<br>A) Rohtas &nbsp; B) Muzaffarpur / Darbhanga &nbsp; C) Bhagalpur &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (B) Muzaffarpur (Shahi Litchi GI) &amp; Darbhanga/Madhubani (Makhana).</div></div>
        <div class="mcq-box"><b>Q9 [Geo/India]:</b> Which river flows through a Rift Valley westward into Arabian Sea?<br>A) Narmada &nbsp; B) Tapi &nbsp; C) Godavari &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (D) More than one — BOTH Narmada and Tapi flow west in rift valleys (NCERT IX Ch 3)!</div></div>
        <div class="mcq-box"><b>Q10 [Polity/CA]:</b> Under Indian Constitution, Panchayati Raj (73rd Amendment) &amp; Voting Age (61st Amend):<br>A) Art 243, 18 yrs &nbsp; B) Art 356, 21 yrs &nbsp; C) Schedule 11, 73rd Amend &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (D) More than one — 73rd Amend added Schedule 11 &amp; Art 243; 61st lowered age to 18!</div></div>
      </div>
    </div>
  </div>

  <!-- CH 07 -->
  <div id="sec_7" class="sec-banner pb-break">
    <h2>CH 07. 90-Day Assistant Professor GS Plan, Priorities &amp; −1/3 Exam Protocol</h2>
    <span class="sec-sub">90-Day Working-Faculty GS Split (45m Weekday / 90m Weekend) • −1/3 Penalty &amp; Option (E) Rule</span>
  </div>
  <div class="card">
    <h3>7.1 90-Day Phased GS Study Plan for a Working Assistant Professor (~68 Hrs Total GS alongside CS)</h3>
    <table>
      <tr><th style="width:16%">90-Day Phase</th><th style="width:30%">Subjects &amp; Folder Resources Used</th><th style="width:14%">Daily Slot</th><th style="width:40%">Weekly Execution &amp; Milestone</th></tr>
      <tr><td><b>Phase 1 (Days 1–30):<br>High-ROI Core</b></td><td class='tl'><b>Elementary Math + Class 9–10 NCERT Science</b><br>(<code>1.Elementary_Mathematics/Math_Notes.pdf</code> + <code>2.General_Science/Science_Notes.pdf</code>)</td><td><b>45m/day (Wd)<br>75m/day (We)</b></td><td class='tl'>Locks <b>16 / 40 deterministic marks</b> (Mensuration, Profit/Loss, Optics, <code>I²R</code>, Biology Diseases). Weekend: solve 20 PYQs from <code>General_Studies_PYQ.pdf</code>.</td></tr>
      <tr><td><b>Phase 2 (Days 31–60):<br>Bihar &amp; NCERT Hist/Geo</b></td><td class='tl'><b>Indian National Movement + Geography + Bihar Special</b><br>(<code>3.Indian_National_Movement/History_INM_Notes.pdf</code> + <code>4.Geography_and_Environment/Geography_Notes.pdf</code>)</td><td><b>45m/day (Wd)<br>90m/day (We)</b></td><td class='tl'>Locks the next <b>16 / 40 marks</b>. Pair NCERT Modern History &amp; India Geography with Bihar Orgs (1908–1936), Rivers &amp; 2011 Census. Weekend: weak-topic clinic.</td></tr>
      <tr><td><b>Phase 3 (Days 61–75):<br>CA, Polity &amp; Drills</b></td><td class='tl'><b>12-Month Current Affairs + Polity + Reasoning Defense</b><br>(<code>5.Polity_GA_Notes.pdf</code> + <code>6.Reasoning_Cheat.pdf</code>)</td><td><b>45m/day (Wd)<br>90m/day (We)</b></td><td class='tl'>Covers ISRO, Awards, Constitutional Amendments &amp; Bihar Schemes (`~8 Qs`). Revise all 6 <code>_Cheat.pdf</code> booklets once.</td></tr>
      <tr><td><b>Phase 4 (Days 76–90):<br>Mocks &amp; Rapid Recall</b></td><td class='tl'><b>5 Timed GS Model Papers + <code>_Cheat.pdf</code> Final Cycles</b><br>(<code>Model_Paper_01–05.pdf</code> + all 6 <code>_Cheat.pdf</code>)</td><td><b>45m/day (Wd)<br>120m/day (We)</b></td><td class='tl'>Solve 5 timed 40-min GS mocks under strict <b>+1 / −1/3 / Option E=0</b> scoring. Log &amp; fix every negative-marked guess!</td></tr>
    </table>

    <div class="two-col" style="margin-top:5px">
      <div>
        <h3>7.2 Per-Subject Hours &amp; Target Accuracy</h3>
        <table>
          <tr><th>Part II Folder</th><th>Hours</th><th>Target</th><th>Primary Drill Material</th></tr>
          <tr><td class='tl'><b>1. Elementary Mathematics</b></td><td><b>15 h</b></td><td><b>6–7 / 8</b></td><td><code>Math_Cheat.pdf</code> + Mensuration/Profit</td></tr>
          <tr><td class='tl'><b>2. General Science</b></td><td><b>13 h</b></td><td><b>6–7 / 8</b></td><td>NCERT X Back-Ex + <code>Science_Cheat.pdf</code></td></tr>
          <tr><td class='tl'><b>3. Indian National Movement</b></td><td><b>12 h</b></td><td><b>5–6 / 8</b></td><td>Chronology + Bihar Orgs table</td></tr>
          <tr><td class='tl'><b>4. Geography &amp; Environment</b></td><td><b>12 h</b></td><td><b>5–6 / 8</b></td><td>India Map/Peaks + Bihar Census/Rivers</td></tr>
          <tr><td class='tl'><b>5. Polity, Economy &amp; CA</b></td><td><b>10 h</b></td><td><b>4–5 / 8</b></td><td>ISRO, Schemes, Constitutional Amends</td></tr>
          <tr><td class='tl'><b>6. Reasoning Defense + 5 Mocks</b></td><td><b>6 h</b></td><td>Accuracy</td><td><code>Reasoning_Cheat.pdf</code> + <code>Model_Paper_01–05</code></td></tr>
          <tr style='background:#EFF6FF;font-weight:800'><td class='tl'>TOTAL 90-DAY GS PLAN</td><td><b>68 h</b></td><td><b>26–28 / 40</b></td><td>45m weekday + weekend drills alongside CS</td></tr>
        </table>
      </div>
      <div>
        <h3>7.3 High-Risk Practice Targets &amp; 40-Min Exam Clock</h3>
        <div class="box-am" style="margin-bottom:5px">
          <b>4 Concepts Needing Extra Practice Before Exam Day:</b>
          <ul class="pts">
            <li><b>1. Mensuration &amp; Cost/Area Word Problems:</b> Carpet length, 4-wall painting, Cylinder TSA (`968 cm^2`), and Profit/Loss on SP vs CP traps.</li>
            <li><b>2. NCERT Class 10 Physics Back-Exercises:</b> Series/Parallel `R/R'`, Heater `I^2R`, Convex vs Concave lens uses &amp; power (`1/f`), Eye defects.</li>
            <li><b>3. Bihar Special Timelines &amp; Districts:</b> Exact years (`1908 BPCC`, `1913 Anushilan`, `1917 Champaran`, `1931 BSP`, `1936 AIKS`) &amp; North vs South Ganga districts!</li>
            <li><b>4. Option (D) / (E) Double-Check Habit:</b> Never guess `(A)` blindly in Ratio (`110 vs 44`), Equations (`a=b`), or Mountain Peaks (`Jindhagada`)!</li>
          </ul>
        </div>
        <div class="box-em">
          <b>40-Minute GS Exam-Hall Execution (−1/3 Negative Marking &amp; Option E):</b><br>
          • <b>Minutes 0–18 (Pass 1 — Fact Sweep, ~24 Qs):</b> Solve high-certainty Science, INM, Geography &amp; CA theory (~45 sec/Q). Never guess blindly when unsure.<br>
          • <b>Minutes 19–36 (Pass 2 — Math &amp; Physics, 8–10 Qs):</b> Solve Math &amp; Physics numericals cleanly without rushing arithmetic signs.<br>
          • <b>Minutes 37–40 (Option E Safety &amp; OMR Audit):</b> Under the revised <b>5-option (+1 / −1/3 / Option E = 0)</b> rule, mark <b>Option (E)</b> on completely unknown Current Affairs/obscure facts instead of risking −0.33!
        </div>
      </div>
    </div>
  </div>

</body></html>"""
    html_doc = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", html_doc)
    return html_doc, chapters_meta


def main() -> None:
    metrics = compute_gs_metrics()
    os.makedirs(TEMP_DIR, exist_ok=True)
    c_src = make_gs_source_chart(os.path.join(TEMP_DIR, "gs_src_chart.png"), metrics)

    # Compute top topic clusters across all 118 GS PYQs
    tcnt = Counter(r["topic"] for r in GS_RECORDS_118)
    col_map = {1: "#0369A1", 2: "#059669", 3: "#B45309", 4: "#6D28D9", 5: "#0F766E"}
    sec_lookup = {}
    for r in GS_RECORDS_118:
        sec_lookup[r["topic"]] = r["sec"]
    top_rows = [(tp, cnt, col_map[sec_lookup[tp]]) for tp, cnt in tcnt.most_common(12)]
    c_top = make_gs_topic_chart(os.path.join(TEMP_DIR, "gs_top_chart.png"), top_rows)

    full_html, chapters_meta = build_html(metrics, c_src, c_top)

    uid = uuid.uuid4().hex[:10]
    hp = os.path.join(TEMP_DIR, f"_gs_strat_{uid}.html")
    rp = os.path.join(TEMP_DIR, f"_gs_strat_{uid}_raw.pdf")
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
        pg1 = None
        if aid in named:
            pg1 = int(named[aid].get("page", 0)) + 1
        if pg1 is None:
            for pi, p in enumerate(doc, 1):
                if f"CH {cid:02d}." in p.get_text():
                    pg1 = pi
                    break
        sec_starts.append((pg1 or 2, cid, title, prio))

    toc = [[1, "BPSC TRE 4.0 Part II General Studies Strategy (TOC & Overview)", 1]]
    for pg1, cid, title, _ in sec_starts:
        toc.append([2, f"CH {cid:02d}. {title}", pg1])
    doc.set_toc(toc)

    hdr_str = "BPSC TRE 4.0  |  Part II (General Studies-40) Strategy & PYQ Analysis"
    ftr_str = "BPSC TRE 4.0 Part II (General Studies-40)  |  Exam Strategy & PYQ Forensic  |  Rajkumar Sharma"

    for pi, pg in enumerate(doc, 1):
        r = pg.rect
        ch_id, ch_prio = 0, "MIMP"
        for spg, cid, _, sprio in sec_starts:
            if spg <= pi:
                ch_id, ch_prio = cid, sprio
        ch_label = f"CH {ch_id:02d}" if ch_id > 0 else "TOC"

        pg.draw_line((28, 22), (r.width - 28, 22), color=(0.82, 0.86, 0.92), width=0.6)
        tw_h = pymupdf.TextWriter(r)
        tw_h.append((28, 17), hdr_str, font=f_reg, fontsize=7.5)
        tw_h.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)

        _stamp_top_right(pg, f_bld, ch_label, ch_prio)

        pg.draw_line((28, r.height - 24), (r.width - 28, r.height - 24), color=(0.78, 0.83, 0.90), width=0.7)
        tw_f = pymupdf.TextWriter(r)
        tw_f.append((28, r.height - 13), ftr_str, font=f_reg, fontsize=7.7)
        tw_f.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)

        p_str = f"Page {pi} of {tot}"
        pw = f_bld.text_length(p_str, fontsize=7.7)
        tw_p = pymupdf.TextWriter(r)
        tw_p.append((r.width - 28 - pw, r.height - 13), p_str, font=f_bld, fontsize=7.7)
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
