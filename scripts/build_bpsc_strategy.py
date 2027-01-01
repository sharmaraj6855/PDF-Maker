# -*- coding: utf-8 -*-
"""
Update: f:\\PDF Maker\\BPSC TRE 4.0\\Strategy\\BPSC_TRE_4.0_Strategy.pdf
Detailed, Evidence-Based BPSC TRE 4.0 Computer Science Study Strategy.

Strict Forensic Standards:
  1. All 240 verified BPSC TRE 1.0 (80), 2.0 (80), and 3.0 (80) CS PYQs compared directly
     against Official NCERT Class XI (kecs101-111) & XII (lecs101-113) and Bihar SCERT/BSEB
     Class XI & XII CS curricula via strategy_240_audit_data.py.
  2. Mutually exclusive textbook buckets (NCERT Only, SCERT Only, Both, NVTM) = ZERO double-counting.
  3. Clear upfront textbook-matching rules separating Exact Match (EQM), Concept Match (CBM),
     and No Verified Textbook Match (NVTM), with question-level ledger (Year, Q#, Class, Ch, Page).
  4. Separate Class 11 & Class 12 tables for NCERT and SCERT.
  5. STET analysis strictly isolated in CH 08 as a secondary conceptual reference ONLY.
  6. BPSC TRE 4.0 Project Styling: Cambria typography, clickable Page-1 TOC, nested bookmarks,
     glowing MIMP (#059669) / IMP (#2563EB) / PYQ (#7C3AED) badges, transparent top-right CH XX,
     and Rajkumar Sharma footer on every page.
"""
from __future__ import annotations

import html
import json
import os
import re
import subprocess
import sys
import uuid
from collections import Counter
from pathlib import Path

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
from strategy_240_audit_data import RECORDS_240, compute_metrics

OUT_PDF = os.path.join(BPSC_ROOT, "Strategy", "BPSC_TRE_4.0_Part_III_Strategy.pdf")
STET_JSON = Path(r"f:\PDF Maker\temp\stet_raw\stet_all_1300.json")

SUBJECT_META = [
    (1, "Programming & OOP (C, C++, Java, Python)", 13, "MIMP", "C++/C/OOP pillars, scope ::, pointers, Python defensive buffer"),
    (2, "Data Structures & Algorithms", 11, "MIMP", "Stacks, Queues, Infix/Postfix, Binary Search + BST/AVL/Big-O/Graphs"),
    (7, "Digital Logic & Number Systems", 5, "MIMP", "Base conversions, 2's Comp, Boolean laws, De Morgan, K-Maps, Gates, MUX"),
    (8, "Computer Organization & Architecture (COA)", 5, "MIMP", "CPU/ALU/CU/Memory units, Microprocessor Table 1.2, PC/IR/MAR, Addressing"),
    (4, "Computer Networks", 7, "MIMP", "Topologies, LAN/WAN, Switch/Router, IPv4/IPv6/MAC, OSI & TCP/IP"),
    (3, "Operating Systems", 8, "MIMP", "Paging, TLB, Thrashing, Disk FCFS, Segmentation, Threads, Utilities"),
    (5, "Database Management System (DBMS)", 6, "MIMP", "Relational terms, Primary/Foreign keys, 1NF-2NF-3NF, BCNF, Distributed"),
    (6, "Structured Query Language (SQL)", 5, "MIMP", "DDL/DML, WHERE vs HAVING, GROUP BY, LIKE, ORDER BY, Joins, ROUND(-k)"),
    (9, "Software Engineering", 4, "IMP", "SDLC (Waterfall/Agile/Spiral), Requirements, Verification vs Validation"),
    (13, "Web Technologies (HTML, CSS, JS)", 2, "IMP", "HTML, WWW, Browsers, Server-side scripting basics, HTTP/DOM"),
    (11, "Theory of Computation (TOC)", 3, "IMP", "Turing Machines, Halting Problem, Chomsky Hierarchy, DFA vs NFA"),
    (14, "IoT & Emerging Trends", 2, "IMP", "Short-range IoT (Bluetooth/BLE), MQTT protocol, Cloud/Blockchain"),
    (15, "Artificial Intelligence", 2, "IMP", "AI subfields (ML, NLP, Robotics), Supervised vs Unsupervised (Trees), A*"),
    (12, "Society, Law & Cyber Ethics", 2, "IMP", "Hacking, Virus/Malware, Software Piracy, Data Integrity, IT Act 2000"),
    (16, "E-Commerce", 1, "IMP", "B2B, B2C, C2C, C2B models, electronic payment basics"),
    (17, "Multimedia Systems", 1, "IMP", "Authoring tools (Flash), audio/image formats (JPEG/PNG/MIDI)"),
    (10, "Data Handling Using Pandas", 3, "IMP", "0 PYQs in TRE 1.0-3.0; defensive syllabus coverage (loc/iloc/NaN)"),
]


def svg_textbook_venn(m_all: dict) -> str:
    """Clean 3D-styled Cambria vector diagram explaining Zero Double-Counting Math."""
    return f"""<svg viewBox='0 0 680 155' width='630' xmlns='http://www.w3.org/2000/svg' style='font-family:Cambria,serif'>
  <defs>
    <linearGradient id='gN' x1='0' y1='0' x2='1' y2='1'><stop offset='0%' stop-color='#DBEAFE'/><stop offset='100%' stop-color='#BFDBFE'/></linearGradient>
    <linearGradient id='gS' x1='0' y1='0' x2='1' y2='1'><stop offset='0%' stop-color='#FEF3C7'/><stop offset='100%' stop-color='#FDE68A'/></linearGradient>
    <linearGradient id='gB' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#D1FAE5'/><stop offset='100%' stop-color='#A7F3D0'/></linearGradient>
    <linearGradient id='gU' x1='0' y1='0' x2='0' y2='1'><stop offset='0%' stop-color='#EDE9FE'/><stop offset='100%' stop-color='#DDD6FE'/></linearGradient>
  </defs>
  <rect x='2' y='2' width='676' height='151' rx='8' fill='#F8FAFC' stroke='#CBD5E1'/>
  <text x='340' y='19' text-anchor='middle' font-size='11' font-weight='700' fill='#0F294A'>Mutual-Exclusion Partition of All 240 Verified BPSC TRE 1.0–3.0 CS Questions (Zero Double-Counting)</text>

  <rect x='16' y='30' width='130' height='78' rx='7' fill='url(#gN)' stroke='#0369A1' stroke-width='1.5'/>
  <text x='81' y='49' text-anchor='middle' font-size='9.5' font-weight='700' fill='#0369A1'>NCERT ONLY</text>
  <text x='81' y='74' text-anchor='middle' font-size='20' font-weight='700' fill='#0F294A'>{m_all['NCERT_ONLY']} Qs</text>
  <text x='81' y='94' text-anchor='middle' font-size='8.2' fill='#1E293B'>2.9% (AI/IoT/Hash/T1.2)</text>

  <text x='158' y='73' text-anchor='middle' font-size='16' font-weight='700' fill='#475569'>+</text>

  <rect x='170' y='30' width='146' height='78' rx='7' fill='url(#gB)' stroke='#059669' stroke-width='1.6'/>
  <text x='243' y='49' text-anchor='middle' font-size='9.5' font-weight='700' fill='#047857'>BOTH (OVERLAP)</text>
  <text x='243' y='74' text-anchor='middle' font-size='20' font-weight='700' fill='#065F46'>{m_all['BOTH']} Qs</text>
  <text x='243' y='94' text-anchor='middle' font-size='8.2' fill='#064E3B'>32.9% (Shared Core)</text>

  <text x='328' y='73' text-anchor='middle' font-size='16' font-weight='700' fill='#475569'>+</text>

  <rect x='340' y='30' width='146' height='78' rx='7' fill='url(#gS)' stroke='#D97706' stroke-width='1.5'/>
  <text x='413' y='49' text-anchor='middle' font-size='9.5' font-weight='700' fill='#B45309'>SCERT ONLY</text>
  <text x='413' y='74' text-anchor='middle' font-size='20' font-weight='700' fill='#78350F'>{m_all['SCERT_ONLY']} Qs</text>
  <text x='413' y='94' text-anchor='middle' font-size='8.2' fill='#78350F'>27.1% (C++/KMap/2NF)</text>

  <text x='498' y='73' text-anchor='middle' font-size='16' font-weight='700' fill='#475569'>+</text>

  <rect x='510' y='30' width='154' height='78' rx='7' fill='url(#gU)' stroke='#7C3AED' stroke-width='1.5'/>
  <text x='587' y='49' text-anchor='middle' font-size='9.5' font-weight='700' fill='#6D28D9'>NO TEXTBOOK MATCH</text>
  <text x='587' y='74' text-anchor='middle' font-size='20' font-weight='700' fill='#4C1D95'>{m_all['NVTM']} Qs</text>
  <text x='587' y='94' text-anchor='middle' font-size='8.2' fill='#4C1D95'>37.1% (UG/PG Depth)</text>

  <rect x='16' y='118' width='648' height='26' rx='5' fill='#0F294A'/>
  <text x='340' y='134.5' text-anchor='middle' font-size='9.3' font-weight='700' fill='#FFFFFF'>Reconciliation: Total Matched = {m_all['NCERT_ONLY']}+{m_all['BOTH']}+{m_all['SCERT_ONLY']} = {m_all['NCERT_ONLY']+m_all['BOTH']+m_all['SCERT_ONLY']} (62.9%)  |  NCERT Reach = {m_all['NCERT_REACH']}  |  SCERT Reach = {m_all['SCERT_REACH']}  |  All = {m_all['total']} Qs (100%)</text>
</svg>"""


def make_exam_source_chart(out_png: str, metrics: dict) -> str:
    """2x supersampled grouped bar chart: Exam-wise Mutually Exclusive Textbook Breakdown."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    W, H = 640 * S, 265 * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(13 * S, bold=True)
    f_lbl = _pil_font(10 * S, bold=True)
    f_val = _pil_font(9 * S, bold=True)
    f_tck = _pil_font(9 * S, bold=False)

    dr.text((W // 2, 18 * S), "VERIFIED SOURCE SPLIT: Mutually Exclusive Qs per Exam (Out of 80)", font=f_ttl, fill="#0F294A", anchor="mm")

    cats = [
        ("NCERT Only", "NCERT_ONLY", "#0284C7"),
        ("Both (NCERT+SCERT)", "BOTH", "#059669"),
        ("SCERT Only", "SCERT_ONLY", "#D97706"),
        ("No Textbook Match", "NVTM", "#7C3AED"),
    ]
    lx = 62 * S
    for name, _, col in cats:
        dr.rectangle([lx, 36 * S, lx + 11 * S, 47 * S], fill=col)
        dr.text((lx + 15 * S, 41.5 * S), name, font=f_tck, fill="#1E293B", anchor="lm")
        lx += 142 * S

    x0, y0, x1, y1 = 50 * S, 60 * S, W - 24 * S, H - 34 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)
    mx = 55
    for g in range(0, mx + 1, 10):
        gy = y1 - int((g / mx) * (y1 - y0))
        dr.line([(x0, gy), (x1, gy)], fill="#E2E8F0", width=S)
        dr.text((x0 - 6 * S, gy), f"{g}", font=f_tck, fill="#475569", anchor="rm")

    exams = ["TRE 1.0", "TRE 2.0", "TRE 3.0"]
    gw = (x1 - x0) / 3
    bw = int(gw * 0.18)
    for ei, ex in enumerate(exams):
        gx_start = x0 + ei * gw + gw * 0.12
        dr.text((x0 + (ei + 0.5) * gw, y1 + 15 * S), f"{ex} (80 Q)", font=f_lbl, fill="#0F294A", anchor="mm")
        for ci, (_, key, col) in enumerate(cats):
            val = metrics[ex][key]
            bx = int(gx_start + ci * (bw + 4 * S))
            bh = int((val / mx) * (y1 - y0))
            if bh > 0:
                dr.rectangle([bx, y1 - bh, bx + bw, y1], fill=col)
            dr.text((bx + bw // 2, y1 - bh - 7 * S), str(val), font=f_val, fill=col, anchor="mm")

    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def make_class_comparison_chart(out_png: str, metrics: dict) -> str:
    """2x supersampled bar chart: NCERT (Class XI vs XII) vs SCERT (Class XI vs XII) Reach."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    W, H = 560 * S, 265 * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(12 * S, bold=True)
    f_lbl = _pil_font(9 * S, bold=True)
    f_val = _pil_font(9 * S, bold=True)
    f_tck = _pil_font(9 * S, bold=False)

    dr.text((W // 2, 18 * S), "CLASS 11 vs CLASS 12 REACH (Total Hits Across 240 PYQs)", font=f_ttl, fill="#0F294A", anchor="mm")
    leg = [("#0284C7", "NCERT Class XI"), ("#1E40AF", "NCERT Class XII"), ("#F59E0B", "SCERT Class XI"), ("#B45309", "SCERT Class XII")]
    lx = 34 * S
    for col, txt in leg:
        dr.rectangle([lx, 36 * S, lx + 11 * S, 47 * S], fill=col)
        dr.text((lx + 15 * S, 41.5 * S), txt, font=f_tck, fill="#1E293B", anchor="lm")
        lx += 130 * S

    x0, y0, x1, y1 = 44 * S, 60 * S, W - 20 * S, H - 34 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)
    mx = 45
    for g in range(0, mx + 1, 10):
        gy = y1 - int((g / mx) * (y1 - y0))
        dr.line([(x0, gy), (x1, gy)], fill="#E2E8F0", width=S)
        dr.text((x0 - 6 * S, gy), f"{g}", font=f_tck, fill="#475569", anchor="rm")

    exams = ["TRE 1.0", "TRE 2.0", "TRE 3.0"]
    keys = [("NCERT_XI", "#0284C7"), ("NCERT_XII", "#1E40AF"), ("SCERT_XI", "#F59E0B"), ("SCERT_XII", "#B45309")]
    gw = (x1 - x0) / 3
    bw = int(gw * 0.18)
    for ei, ex in enumerate(exams):
        gx_start = x0 + ei * gw + gw * 0.12
        dr.text((x0 + (ei + 0.5) * gw, y1 + 15 * S), f"{ex}", font=f_lbl, fill="#0F294A", anchor="mm")
        for ci, (k, col) in enumerate(keys):
            val = metrics[ex][k]
            bx = int(gx_start + ci * (bw + 4 * S))
            bh = int((val / mx) * (y1 - y0))
            if bh > 0:
                dr.rectangle([bx, y1 - bh, bx + bw, y1], fill=col)
            dr.text((bx + bw // 2, y1 - bh - 7 * S), str(val), font=f_val, fill=col, anchor="mm")

    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def make_subject_trend_chart(out_png: str, subj_stats: list[tuple]) -> str:
    """2x supersampled horizontal chart: Actual 3-Exam Avg vs TRE 3.0 Actual vs Predicted TRE 4.0."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    rows = subj_stats[:14]
    W, H = 1100 * S, (86 + len(rows) * 30) * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(14 * S, bold=True)
    f_lbl = _pil_font(10 * S, bold=True)
    f_tck = _pil_font(9 * S, bold=False)

    dr.text((W // 2, 18 * S), "ACTUAL TRE 1.0–3.0 Avg  vs  ACTUAL TRE 3.0  vs  PREDICTED TRE 4.0 (Questions Out of 80)", font=f_ttl, fill="#0F294A", anchor="mm")
    leg = [("#1E40AF", "ACTUAL Avg (TRE 1.0–3.0)"), ("#059669", "ACTUAL TRE 3.0 (Latest)"), ("#EA580C", "PREDICTED TRE 4.0 Forecast")]
    lx = 220 * S
    for col, txt in leg:
        dr.rectangle([lx, 36 * S, lx + 13 * S, 48 * S], fill=col)
        dr.text((lx + 18 * S, 42 * S), txt, font=f_tck, fill="#1E293B", anchor="lm")
        lx += 245 * S

    x0, y0, x1, y1 = 290 * S, 58 * S, W - 40 * S, H - 28 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)
    mx = 20
    for g in range(0, mx + 1, 2):
        gx = x0 + int((g / mx) * (x1 - x0))
        dr.line([(gx, y0), (gx, y1)], fill="#E2E8F0", width=S)
        dr.text((gx, y1 + 11 * S), f"{g}Q", font=f_tck, fill="#475569", anchor="mm")

    row_h = (y1 - y0) / len(rows)
    for i, r in enumerate(rows):
        nm, q1, q2, q3, avg, q4_pred = r[1], r[2], r[3], r[4], r[5], r[6]
        ry = y0 + i * row_h
        if i > 0:
            dr.line([(x0, ry), (x1, ry)], fill="#E2E8F0", width=S)
        short_nm = nm if len(nm) <= 37 else nm[:34] + "..."
        dr.text((x0 - 8 * S, ry + row_h / 2), short_nm, font=f_lbl, fill="#0F172A", anchor="rm")
        bh = max(3 * S, int((row_h - 8 * S) / 3.2))
        ya = ry + (row_h - 3 * bh - 3 * S) / 2
        for bi, (val, col, txt) in enumerate([
            (avg, "#1E40AF", f"{avg:.1f}"),
            (q3, "#059669", f"{q3}"),
            (q4_pred, "#EA580C", f"{q4_pred}Q"),
        ]):
            bw = int((val / mx) * (x1 - x0))
            by = ya + bi * (bh + S)
            if bw > 0:
                dr.rectangle([x0, by, x0 + bw, by + bh], fill=col)
            dr.text((x0 + bw + 4 * S, by + bh / 2), txt, font=_pil_font(8 * S, bold=True), fill=col, anchor="lm")

    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def make_cutoff_chart(out_png: str) -> str:
    """2x supersampled grouped bar chart: BPSC TRE 1.0–3.0 PGT CS Category Cut-Offs & TRE 4.0 Safe Target."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    W, H = 640 * S, 240 * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(12 * S, bold=True)
    f_lbl = _pil_font(9.5 * S, bold=True)
    f_val = _pil_font(8.5 * S, bold=True)
    f_tck = _pil_font(8.5 * S, bold=False)

    dr.text((W // 2, 16 * S), "BPSC TRE 1.0–3.0 CS (CLASS 11–12) CUT-OFF TRENDS & TRE 4.0 TARGET (OUT OF 120)", font=f_ttl, fill="#0F294A", anchor="mm")
    cats = [
        ("TRE 1.0 (2023)", "#0284C7"),
        ("TRE 2.0 (Dec 2023)", "#059669"),
        ("TRE 3.0 (Jul 2024)", "#7C3AED"),
        ("TRE 4.0 Safe Target", "#EA580C"),
    ]
    lx = 55 * S
    for name, col in cats:
        dr.rectangle([lx, 32 * S, lx + 11 * S, 43 * S], fill=col)
        dr.text((lx + 15 * S, 37.5 * S), name, font=f_tck, fill="#1E293B", anchor="lm")
        lx += 142 * S

    x0, y0, x1, y1 = 48 * S, 54 * S, W - 20 * S, H - 32 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)
    mx = 100
    for g in range(0, mx + 1, 20):
        gy = y1 - int((g / mx) * (y1 - y0))
        dr.line([(x0, gy), (x1, gy)], fill="#E2E8F0", width=S)
        dr.text((x0 - 6 * S, gy), str(g), font=f_tck, fill="#475569", anchor="rm")

    # Portal-reported midpoint/official values (Out of 120)
    groups = [
        ("UR",   [63, 72, 53, 82]),
        ("EWS",  [52, 69, 52, 74]),
        ("BC",   [50, 64, 50, 72]),
        ("EBC",  [41, 64, 39, 66]),
        ("SC",   [39, 46, 39, 55]),
        ("ST",   [39, 41, 57, 58]),
    ]
    gw = (x1 - x0) / len(groups)
    bw = int(gw * 0.17)
    cols = ["#0284C7", "#059669", "#7C3AED", "#EA580C"]
    for gi, (grp, vals) in enumerate(groups):
        gx_start = x0 + gi * gw + gw * 0.10
        dr.text((x0 + (gi + 0.5) * gw, y1 + 14 * S), grp, font=f_lbl, fill="#0F294A", anchor="mm")
        for bi, val in enumerate(vals):
            bx = int(gx_start + bi * (bw + 3 * S))
            bh = int((val / mx) * (y1 - y0))
            dr.rectangle([bx, y1 - bh, bx + bw, y1], fill=cols[bi])
            dr.text((bx + bw // 2, y1 - bh - 6 * S), str(val), font=f_val, fill=cols[bi], anchor="mm")

    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def tag_src(src: str) -> str:
    if src == "NCERT_ONLY":
        return "<span class='tg tg-nc'>NCERT Only</span>"
    if src == "SCERT_ONLY":
        return "<span class='tg tg-sc'>SCERT Only</span>"
    if src == "BOTH":
        return "<span class='tg tg-bo'>Both</span>"
    return "<span class='tg tg-nv'>No Match</span>"


def tag_depth(d: str) -> str:
    if d == "EQM":
        return "<span class='tg tg-eq'>Exact</span>"
    if d == "CBM":
        return "<span class='tg tg-cb'>Concept</span>"
    return "<span class='tg tg-nv'>NVTM</span>"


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
  .banner h1 { margin: 0; font-size: 14.4pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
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
  .tg-sc { background: #FEF3C7; color: #B45309; border: 1px solid #FCD34D; }
  .tg-bo { background: #D1FAE5; color: #065F46; border: 1px solid #6EE7B7; }
  .tg-nv { background: #EDE9FE; color: #5B21B6; border: 1px solid #C4B5FD; }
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
  .card h3 { margin: 0 0 3.5px; font-size: 9.7pt; color: #0F294A; border-bottom: 1px solid #E2E8F0; padding-bottom: 2px; }

  .two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; }
  .box-blue { background: #EFF6FF; border: 1px solid #BFDBFE; border-left: 3.5px solid #1D4ED8; border-radius: 5px; padding: 5px 8px; font-size: 8.1pt; }
  .box-em   { background: #ECFDF5; border: 1px solid #A7F3D0; border-left: 3.5px solid #059669; border-radius: 5px; padding: 5px 8px; font-size: 8.1pt; }
  .box-am   { background: #FFFBEB; border: 1px solid #FDE68A; border-left: 3.5px solid #D97706; border-radius: 5px; padding: 5px 8px; font-size: 8.1pt; }
  .box-vi   { background: #F5F3FF; border: 1px solid #DDD6FE; border-left: 3.5px solid #7C3AED; border-radius: 5px; padding: 5px 8px; font-size: 8.1pt; }
  .box-warn { background: #FFF7ED; border: 1px solid #FDBA74; border-left: 4px solid #C2410C; border-radius: 5px; padding: 5.5px 8.5px; font-size: 8.15pt; margin: 4px 0; }

  table { width: 100%; border-collapse: collapse; margin: 3.5px 0; font-size: 7.75pt; }
  tr { break-inside: avoid; }
  th {
    background: #0F294A; color: #FFFFFF; padding: 3.0px 4.5px;
    text-align: center !important; vertical-align: middle !important;
    border: 1px solid #0F294A; font-weight: 700;
  }
  th.th-act  { background: #1E3A8A !important; }
  th.th-pred { background: #C2410C !important; }
  td {
    padding: 2.4px 4.5px; border: 1px solid #CBD5E1;
    text-align: center !important; vertical-align: middle !important;
  }
  td.tl { text-align: left !important; }
  tr:nth-child(even) td { background: #F8FAFC; }
  a.toc-lnk { color: #1D4ED8; text-decoration: none; font-weight: 700; }

  ul.pts { margin: 2.5px 0 3px 15px; padding: 0; }
  ul.pts li { margin-bottom: 2.0px; font-size: 8.3pt; }

  code {
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2.5px; border-radius: 3px; font-size: 7.45pt;
  }
  .chart-wrap { text-align: center; border: 1px solid #CBD5E1; border-radius: 6px; padding: 4px; background: #FFFFFF; break-inside: avoid; }
  .chart-wrap img { max-width: 100%; height: auto; display: block; margin: 0 auto; }

  .mcq-box {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-left: 3.5px solid #EA580C;
    border-radius: 5px; padding: 4.5px 7.5px; margin-bottom: 4.5px; font-size: 7.9pt; break-inside: avoid;
  }
  .mcq-ans { color: #065F46; font-weight: 700; margin-top: 1.5px; font-size: 7.6pt; }

  .ledger-tbl { font-size: 6.95pt; line-height: 1.18; }
  .ledger-tbl th { padding: 2.2px 3.5px; }
  .ledger-tbl td { padding: 1.7px 3.5px; }
  .pb-break { page-break-before: always; break-before: page; }
"""


def build_html(metrics: dict, c_exam: str, c_cls: str, c_subj: str, c_cut: str, subj_stats: list[tuple]) -> tuple[str, list[tuple[int, str, str, str]]]:
    m_all = metrics["ALL"]

    chapters_meta = [
        (1, "sec_1", "Textbook-Matching Methodology & Zero Double-Counting Rules", "Exact (EQM) vs Concept (CBM) vs NVTM rules; NCERT & SCERT definitions", "MIMP"),
        (2, "sec_2", "Exam-Wise Textbook Coverage: TRE 1.0, 2.0 & 3.0", "Mutually exclusive split + Class XI/XII reach per exam cycle", "MIMP"),
        (3, "sec_3", "Subject-Wise & Topic-Wise Distribution (240 PYQs)", "Actual TRE 1.0-3.0 counts, cross-topic reconciliation & TRE 4.0 shift", "MIMP"),
        (4, "sec_4", "Separate NCERT & SCERT Analysis (Class 11 vs Class 12)", "Chapter-by-chapter hit breakdown for kecs1, lecs1 & SCERT Units", "MIMP"),
        (5, "sec_5", "Complete Question-Level Textbook Match Verification Ledger", "All 151 matched Qs (Year, Q#, Class, Ch, Page) + 89 NVTM summary", "MIMP"),
        (6, "sec_6", "Frequently Repeated Concepts & High-Yield Traps (MIMP / IMP)", "Verified cross-exam repeat clusters with Exam & Question numbers", "MIMP"),
        (7, "sec_7", "Verified Evidence vs Predicted TRE 4.0 Weightage & Sample Traps", "Observed trends separated from predicted 80Q weights & 5-Option D/E drills", "IMP"),
        (8, "sec_8", "STET & BPSC TRE Comparison (Strictly Isolated Counts)", "Exact vs conceptual STET overlap rates in TRE 1.0, 2.0 & 3.0 + 1,300-Q breakdown", "IMP"),
        (9, "sec_9", "Cut-Off Analysis (TRE 1.0–3.0) & Class 6–10 SC/ST Welfare CS", "Category-wise cut-offs, sources, safe TRE 4.0 targets & TRE 3.0 Class 6–10 audit", "MIMP"),
        (10, "sec_10", "90-Day Working Assistant Professor Study Plan & Exam Tactics", "Manageable weekday 2.5h + weekend 5h plan, weak-topic clinic & -1/3 Option E protocol", "MIMP"),
    ]

    # Page 1 TOC rows
    toc_rows = []
    for cid, aid, title, desc, prio in chapters_meta:
        pcell = pcluster() if prio == "MIMP" else f"{pb('IMP')} {pb('PYQ')}"
        toc_rows.append(
            f"<tr><td><b>{cid}</b></td>"
            f"<td class='tl'><a class='toc-lnk' href='#{aid}'>CH {cid:02d}. {html.escape(title)}</a></td>"
            f"<td class='tl' style='font-size:7.4pt'>{html.escape(desc)}</td>"
            f"<td>{pcell}</td></tr>"
        )

    # CH 02: Exam-wise tables
    ex_rows = []
    for ex in ("TRE 1.0", "TRE 2.0", "TRE 3.0"):
        s = metrics[ex]
        tot_matched = s["NCERT_ONLY"] + s["SCERT_ONLY"] + s["BOTH"]
        ex_rows.append(
            f"<tr><td><b>{ex}</b></td><td>{s['total']}</td>"
            f"<td><b>{s['NCERT_ONLY']}</b> ({s['NCERT_ONLY']/80*100:.1f}%)</td>"
            f"<td><b>{s['BOTH']}</b> ({s['BOTH']/80*100:.1f}%)</td>"
            f"<td><b>{s['SCERT_ONLY']}</b> ({s['SCERT_ONLY']/80*100:.1f}%)</td>"
            f"<td><b>{s['NVTM']}</b> ({s['NVTM']/80*100:.1f}%)</td>"
            f"<td style='background:#ECFDF5;font-weight:700'>{tot_matched} ({tot_matched/80*100:.1f}%)</td>"
            f"<td>{s['EQM']}</td><td>{s['CBM']}</td>"
            f"<td>{s['NCERT_REACH']} ({s['NCERT_REACH']/80*100:.1f}%)</td>"
            f"<td>{s['SCERT_REACH']} ({s['SCERT_REACH']/80*100:.1f}%)</td></tr>"
        )
    tot_m_all = m_all["NCERT_ONLY"] + m_all["SCERT_ONLY"] + m_all["BOTH"]
    ex_rows.append(
        f"<tr style='background:#EEF2FF;font-weight:800'><td>TOTAL (1.0–3.0)</td><td>{m_all['total']}</td>"
        f"<td>{m_all['NCERT_ONLY']} (2.9%)</td><td>{m_all['BOTH']} (32.9%)</td>"
        f"<td>{m_all['SCERT_ONLY']} (27.1%)</td><td>{m_all['NVTM']} (37.1%)</td>"
        f"<td style='color:#065F46'>{tot_m_all} (62.9%)</td>"
        f"<td>{m_all['EQM']}</td><td>{m_all['CBM']}</td>"
        f"<td>{m_all['NCERT_REACH']} (35.8%)</td><td>{m_all['SCERT_REACH']} (60.0%)</td></tr>"
    )

    # CH 03: Subject-wise distribution table
    sub_rows = []
    for disp_rank, (sid, nm, q1, q2, q3, avg, q4_pred, prio, note, n_hit, s_hit, nv_hit, true_cnt) in enumerate(subj_stats, 1):
        tot_s = q1 + q2 + q3
        pbadge = pb(prio)
        tbadge = "<span class='pb pb-mimp'>MIMP</span>" if prio == "MIMP" else "<span class='pb pb-imp'>IMP</span>"
        diff_txt = f"{tot_s} (True: {true_cnt})" if true_cnt != tot_s else f"{tot_s}"
        sub_rows.append(
            f"<tr><td>{disp_rank}</td>"
            f"<td class='tl'><b>{html.escape(nm)}</b><br><span style='font-size:6.8pt;color:#475569'>{html.escape(note)}</span></td>"
            f"<td style='background:#EFF6FF'>{q1}</td>"
            f"<td style='background:#EFF6FF'>{q2}</td>"
            f"<td style='background:#EFF6FF'>{q3}</td>"
            f"<td style='background:#EFF6FF;font-weight:700;color:#1E40AF'>{diff_txt} ({avg:.1f})</td>"
            f"<td>{n_hit}/{s_hit}/{nv_hit}</td>"
            f"<td style='background:#FFF7ED;font-weight:800;color:#C2410C'>{q4_pred} ({q4_pred/80*100:.1f}%)</td>"
            f"<td>{tbadge}</td></tr>"
        )
    sub_rows.append(
        "<tr style='background:#EEF2FF;font-weight:800'><td colspan='2'>TOTAL CORE CS (PART III)</td>"
        "<td>80</td><td>80</td><td>80</td><td style='color:#1E40AF'>240 (80.0/ex)</td>"
        "<td>86 / 144 / 89</td><td style='color:#C2410C'>80 (100%)</td><td>" + pcluster() + "</td></tr>"
    )

    # CH 04: Compute exact chapter-by-chapter counts for NCERT XI, NCERT XII, SCERT XI, SCERT XII
    # Helper to count chapter mentions cleanly
    def count_ch_prefix(recs, field_cls, target_cls, field_ref, token):
        matched = [r for r in recs if r[field_cls] == target_cls and token in r[field_ref]]
        eq = sum(1 for r in matched if r["depth"] == "EQM")
        cb = sum(1 for r in matched if r["depth"] == "CBM")
        return len(matched), eq, cb, ", ".join(f"{r['exam'].replace('TRE ','T')}:Q{r['qno']}" for r in matched[:8]) + ("..." if len(matched) > 8 else "")

    ncert_11_chs = [
        ("Ch 1", "Computer System (kecs101)", "pp. 1–26", "Ch 1 (", "CPU, ALU/CU, Babbage, Silicon, Microprocessor Table 1.2, RAM/ROM, Tera, OS, Translators"),
        ("Ch 2", "Encoding Schemes & Number System (kecs102)", "pp. 27–44", "Ch 2 (", "Decimal/Binary/Octal/Hex Conversions & Fractions"),
        ("Ch 3", "Emerging Trends (kecs103)", "pp. 45–60", "Ch 3 (", "IoT short-range Bluetooth & AI Subfields (ML/NLP/Robotics)"),
        ("Ch 4", "Introduction to Problem Solving (kecs104)", "pp. 61–86", "Ch 4 (", "Algorithm definition, program representation"),
        ("Ch 5", "Getting Started with Python (kecs105)", "pp. 87–120", "Ch 5 (", "Identifier naming rules (conceptual overlap)"),
        ("Ch 6–10", "Python Flow, Functions, Strings, Lists, Tuples & Dicts", "pp. 121–228", "Ch 6 (", "0 PYQs in TRE 1.0–3.0 (Python syntax NOT yet tested; defensive prep!)"),
        ("Ch 11", "Societal Impact (kecs111)", "pp. 229–252", "Ch 11 ", "Hacking, Viruses, Software Piracy, Data Integrity"),
    ]
    n11_rows = []
    for ch_no, ch_title, pgs, tok, topics in ncert_11_chs:
        if ch_no == "Ch 6–10":
            c, eq, cb, cites = 0, 0, 0, "Zero hits in TRE 1.0–3.0 (high TRE 4.0 trap risk!)"
        else:
            c, eq, cb, cites = count_ch_prefix(RECORDS_240, "n_cls", "XI", "n_ref", tok)
        prio_ch = "MIMP" if c >= 4 else "IMP"
        n11_rows.append(
            f"<tr><td><b>{ch_no}</b></td><td class='tl'><b>{html.escape(ch_title)}</b></td><td>{pgs}</td>"
            f"<td><b>{c}</b></td><td>{eq} / {cb}</td><td class='tl' style='font-size:6.85pt'>{html.escape(cites)}</td><td>{pb(prio_ch)}</td></tr>"
        )

    ncert_12_chs = [
        ("Ch 1–2", "Exception & File Handling in Python (lecs101–102)", "pp. 1–38", "Ch 1 (", "0 PYQs in TRE 1.0–3.0 (C++ <fstream> tested instead)"),
        ("Ch 3", "Stack (lecs103)", "pp. 39–52", "Ch 3 (", "LIFO, Recursion Stack, Infix/Prefix/Postfix Eval & Conversion"),
        ("Ch 4", "Queue (lecs104)", "pp. 53–66", "Ch 4 (", "FIFO/LILO, Underflow, Deque, Linear/Circular Queue types"),
        ("Ch 5", "Sorting (lecs105)", "pp. 67–80", "Ch 5 (", "0 direct sorting-algo Qs from Ch 5 (Merge Sort is UG NVTM)"),
        ("Ch 6", "Searching (lecs106)", "pp. 81–96", "Ch 6 (", "Binary Search O(log n) & Hashing Search (Hash Table)"),
        ("Ch 7", "Understanding Data (lecs107)", "pp. 97–110", "Ch 7 (", "0 PYQs in TRE 1.0–3.0"),
        ("Ch 8", "Database Concepts (lecs108)", "pp. 111–130", "Ch 8 (", "Domain, Degree, Cardinality, Primary/Foreign Key, Ref Integrity"),
        ("Ch 9", "Structured Query Language (lecs109)", "pp. 131–180", "Ch 9 (", "SELECT, INSERT, UPDATE, ALTER, DROP, HAVING, ORDER BY, LIKE, ROUND, Joins"),
        ("Ch 10", "Computer Networks (lecs110)", "pp. 181–202", "Ch 10 (", "LAN, Star/Bus/Mesh, Switch/Router, IPv4 32b, IPv6 128b, MAC 48b, HTML/WWW"),
        ("Ch 11", "Data Communication (lecs111)", "pp. 203–222", "Ch 11 (", "Optical Fiber EMI immunity, SMTP email protocol"),
        ("Ch 12", "Security Aspects (lecs112)", "pp. 223–240", "Ch 12 ", "Asymmetric cryptography private key + Security integrity"),
        ("Ch 13", "Project Based Learning (lecs113)", "pp. 241–248", "Ch 13 ", "0 PYQs"),
    ]
    n12_rows = []
    for ch_no, ch_title, pgs, tok, topics in ncert_12_chs:
        if ch_no in ("Ch 1–2", "Ch 5", "Ch 7", "Ch 13"):
            c, eq, cb, cites = 0, 0, 0, "Zero direct hits in TRE 1.0–3.0"
        elif ch_no == "Ch 12":
            # Include TRE 1.0 Q111 and Q100 (shared XI Ch11/XII Ch12 counts in n_cls="XII" for Q111)
            matched = [r for r in RECORDS_240 if "Ch 12" in r["n_ref"]]
            c = len(matched)
            eq = sum(1 for r in matched if r["depth"] == "EQM")
            cb = sum(1 for r in matched if r["depth"] == "CBM")
            cites = ", ".join(f"{r['exam'].replace('TRE ','T')}:Q{r['qno']}" for r in matched)
        else:
            c, eq, cb, cites = count_ch_prefix(RECORDS_240, "n_cls", "XII", "n_ref", tok)
        prio_ch = "MIMP" if c >= 4 else "IMP"
        n12_rows.append(
            f"<tr><td><b>{ch_no}</b></td><td class='tl'><b>{html.escape(ch_title)}</b></td><td>{pgs}</td>"
            f"<td><b>{c}</b></td><td>{eq} / {cb}</td><td class='tl' style='font-size:6.85pt'>{html.escape(cites)}</td><td>{pb(prio_ch)}</td></tr>"
        )

    scert_chs = [
        ("XI", "Unit 1 Ch 1–3", "Evolution, Components, OS/Translators, Problem Solving", "SCERT_11th pp.2–4", ["U1 Ch"], "CPU/ALU/CU/ROM/PROM/EPROM, Compiler/Assembler/Interpreter, Input/Optical devices"),
        ("XI", "Unit 2 Ch 4", "Introduction to OOP Concepts", "SCERT_11th p.5", ["U2 Ch"], "Pure OOP pillars, Object vs Class instance"),
        ("XI", "Unit 3 Ch 5–9", "C++ Basics, Operators, Flow, Recursion, Arrays & C-Strings", "SCERT_11th pp.6–10", ["U3 Ch"], "Header .h, cout, ::i scope, a<<2, sizeof, recursion, char[] concat, array decl"),
        ("XI", "Unit 4 Ch 10", "Number Systems, 2's Complement & Logic Gates", "SCERT_11th p.11", ["U4 Ch", "U1,4 Ch"], "Base conversions, 8-bit 2's comp range, 1000 self-comp, NAND/NOR universal, Truth tables"),
        ("XII", "Unit 1 Ch 1–6", "C++ Review, Classes, Constructors, Inheritance, Pointers, <fstream>", "SCERT_12th pp.2–7", ["U1 Ch"], "struct vs class, 3 specifiers, ::, constructor, inheritance syntax, delete NULL, ios::in/trunc"),
        ("XII", "Unit 2 Ch 7–9", "Arrays (Sparse), Searching, Stacks, Queues & Circular Queues", "SCERT_12th pp.8–10", ["U2 Ch"], "Sparse matrix, Stack LIFO/Infix-Postfix, Queue FIFO/Deque, Circular Queue Front=Rear=-1"),
        ("XII", "Unit 3 Ch 10", "Relational DB, Keys, Normalization (1NF–3NF), Views & SQL", "SCERT_12th p.11", ["U3 Ch"], "Degree/Domain/PK/FK, 2NF full FD, Views=Virtual Tables, SELECT/UPDATE/ALTER/HAVING/Joins"),
        ("XII", "Unit 4 Ch 11", "Boolean Algebra, SOP/POS, De Morgan & K-Maps", "SCERT_12th p.12", ["U4 Ch"], "SOP/SOM/POM, Absorption, Redundancy, Distributive, 2-var fns=16, De Morgan, Don't Care"),
        ("XII", "Unit 5 Ch 12", "Networks, Media, Topologies, Devices, Protocols & Security", "SCERT_12th p.13", ["U5 Ch"], "Star/Bus/Mesh, Switch/Router, IPv4/IPv6/MAC, SMTP, HTML/WWW, Hacking/Virus/Piracy"),
    ]
    sc_rows = []
    sc_hit_sum = 0
    for cls_lbl, unit_lbl, title_lbl, ref_pg, toks, focus in scert_chs:
        matched = [r for r in RECORDS_240 if r["s_cls"] == cls_lbl and any(t in r["s_ref"] for t in toks)]
        c = len(matched)
        sc_hit_sum += c
        eq = sum(1 for r in matched if r["depth"] == "EQM")
        cb = sum(1 for r in matched if r["depth"] == "CBM")
        sc_only = sum(1 for r in matched if r["src"] == "SCERT_ONLY")
        prio_ch = "MIMP" if c >= 6 else "IMP"
        sc_rows.append(
            f"<tr><td><b>{cls_lbl}</b></td><td>{unit_lbl}</td><td class='tl'><b>{html.escape(title_lbl)}</b><br><span style='font-size:6.7pt;color:#475569'>{html.escape(focus)}</span></td>"
            f"<td>{ref_pg}</td><td><b>{c}</b></td><td>{sc_only}</td><td>{eq} / {cb}</td><td>{pb(prio_ch)}</td></tr>"
        )
    assert sc_hit_sum == m_all["SCERT_REACH"], (sc_hit_sum, m_all["SCERT_REACH"])

    # CH 05: Complete 151 Verified Textbook-Match Ledger (organized by Exam: TRE 1.0, 2.0, 3.0)
    def build_ledger_rows(exam_name: str) -> str:
        sub = sorted([r for r in RECORDS_240 if r["exam"] == exam_name and r["src"] != "NVTM"], key=lambda x: x["qno"])
        out = []
        for r in sub:
            if r["n_ref"] and r["s_ref"]:
                cite = f"<b>N:</b> {html.escape(r['n_ref'])}<br><b>S:</b> {html.escape(r['s_ref'])}"
            elif r["n_ref"]:
                cite = f"<b>N:</b> {html.escape(r['n_ref'])}"
            else:
                cite = f"<b>S:</b> {html.escape(r['s_ref'])}"
            out.append(
                f"<tr><td><b>Q{r['qno']}</b></td><td class='tl'>{html.escape(r['topic'])}</td>"
                f"<td>{tag_src(r['src'])}</td><td>{tag_depth(r['depth'])}</td><td class='tl'>{cite}</td></tr>"
            )
        return "".join(out)

    # NVTM Summary grouped by exam & topic domain
    nvtm_groups = [
        ("TRE 1.0 (28 NVTM)", [
            ("COA Addressing, Buses, Memory-Mapped I/O, EFLAGS, Polling", "Q47, Q53, Q55, Q56, Q57, Q58, Q67, Q69 (8 Qs)"),
            ("DSA Binary Trees, BST, Doubly Linked List, Stack-via-Queue, Postfix O(N)", "Q75, Q84, Q85, Q87, Q89 (5 Qs)"),
            ("C++ Advanced/Legacy & Language History (Pascal, graphics.h, Ctrl+F9, is_array, RTTI)", "Q42, Q49, Q50, Q115, Q118 (5 Qs)"),
            ("CN Deep Layers (IPv6 Header Trans, MAC Sublayer, SMTP Client Relay, ICMP Ping, Host-to-host)", "Q99, Q101, Q104, Q107, Q109 (5 Qs)"),
            ("OS History/Compaction, SQL CTE/COMMIT, 7-Seg Decoder", "Q41, Q45, Q70, Q73, Q95 (5 Qs)"),
        ]),
        ("TRE 2.0 (12 NVTM)", [
            ("COA Registers & Address Sizing (64K FFFF, PC, IR, MAR, Buffer)", "Q87, Q131, Q132, Q133, Q134 (5 Qs)"),
            ("CN OSI Transport Layer, QoS Residual Error, Email Speed", "Q110, Q111, Q112 (3 Qs)"),
            ("OS Shortcuts/Loader, Partition Table Virus, Min 4 NAND for XOR", "Q85, Q90, Q120, Q150 (4 Qs)"),
        ]),
        ("TRE 3.0 (49 NVTM)", [
            ("Operating Systems & Virtual Memory (RTOS, Paging/Seg, NTFS, Interrupts, Page Offset 12b, TLB, Thrashing, Threads, Disk FCFS)", "Q107–Q116, Q118, Q119 (12 Qs)"),
            ("Advanced DSA & Algorithms (BST, AVL, Catalan 14, Big-O, D&C, Merge Sort, Spanning Tree, NP-Complete)", "Q90, Q92, Q96, Q97, Q99–Q104 (10 Qs)"),
            ("Digital Logic Combinational/Sequential/Arithmetic (Flip-Flop, Half-Adder, PLA, 8:1 MUX, Booth's, CRC/Hamming, BCD max 9)", "Q75, Q77, Q79, Q80, Q82, Q83, Q84 (7 Qs)"),
            ("Software Engineering & TOC (SDLC, Req, Verif vs Valid, Prototype, SE Goal, Halting, Turing Machine)", "Q131–Q135, Q142, Q143 (7 Qs)"),
            ("Modern/Applied Tech & Java (Java extends/pkg, Dist DBMS, Subnet Mask, OSI L3, Server Scripting, BT 5.0, MQTT, Decision Tree, E-Com B2C, Flash)", "Q120, Q124, Q126, Q129, Q130, Q137, Q138, Q141, Q145, Q147–Q150 (13 Qs)"),
        ]),
    ]
    nvtm_rows = []
    for grp, items in nvtm_groups:
        for idx_i, (desc, qlist) in enumerate(items):
            gcell = f"<td rowspan='{len(items)}'><b>{grp}</b></td>" if idx_i == 0 else ""
            nvtm_rows.append(f"<tr>{gcell}<td class='tl'>{html.escape(desc)}</td><td class='tl'><code>{html.escape(qlist)}</code></td></tr>")

    # CH 08: STET stats (kept completely isolated)
    stet_total = 0
    stet_top_rows = []
    if STET_JSON.exists():
        sd = json.loads(STET_JSON.read_text(encoding="utf-8"))
        stet_total = len(sd)
        stet_sub_names = {s[0]: s[1] for s in SUBJECT_META}
        scnt = Counter(x["subject_id"] for x in sd)
        for sid, cnt in scnt.most_common():
            tops = ", ".join(t for t, _ in Counter(x["topic"] for x in sd if x["subject_id"] == sid).most_common(2))
            stet_top_rows.append(
                f"<tr><td class='tl'><b>{html.escape(stet_sub_names.get(sid, f'Sub {sid}'))}</b></td>"
                f"<td>{cnt} Qs ({cnt/stet_total*100:.1f}%)</td>"
                f"<td class='tl' style='font-size:7.1pt'>{html.escape(tops)}</td></tr>"
            )

    html_doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>

  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (PGT COMPUTER SCIENCE)  •  EVIDENCE-BASED TEXTBOOK &amp; PYQ FORENSIC STRATEGY</span>
      <span class="pill">240 VERIFIED PYQs • ZERO DOUBLE-COUNTING</span>
    </div>
    <h1>BPSC TRE 4.0 Computer Science — Textbook Forensic &amp; Strategic Blueprint</h1>
    <p>Empirical Comparison of BPSC TRE 1.0, 2.0 &amp; 3.0 (240 CS Qs) Against Official NCERT &amp; Bihar SCERT Class 11–12 Books, Strictly Separated from STET Reference</p>
  </div>

  <div class="kpi-row">
    <div class="kpi"><div class="k-lbl"><span class="tag-act">Verified</span> Exam Dataset</div><div class="k-val">240 BPSC PYQs</div><div class="k-sub">TRE 1.0 (80) + 2.0 (80) + 3.0 (80)</div></div>
    <div class="kpi em"><div class="k-lbl"><span class="tag-act">Verified</span> Textbook Match</div><div class="k-val">151 / 240 (62.9%)</div><div class="k-sub">102 Exact + 49 Concept Matches</div></div>
    <div class="kpi am"><div class="k-lbl"><span class="tag-act">Verified</span> SCERT vs NCERT</div><div class="k-val">144 vs 86 Qs</div><div class="k-sub">79 Overlap • 65 SCERT-Only • 7 NCERT-Only</div></div>
    <div class="kpi vi"><div class="k-lbl"><span class="tag-act">TRE 3.0 Shift</span> Beyond Textbooks</div><div class="k-val">49 / 80 (61.2%)</div><div class="k-sub">Overall 89/240 (37.1%) UG/PG Depth</div></div>
  </div>

  <div class="box-em" style="margin-bottom:5px">
    <b>Executive Summary:</b> Across <b>240 verified BPSC TRE 1.0–3.0 CS PYQs</b>, <b>62.9% (151 Qs)</b> match Class 11–12 textbooks (<b>42.5% Exact + 20.4% Concept</b>; SCERT leads 144 vs NCERT 86), while <b>37.1% (89 Qs)</b> test UG/PG depth (surging to <b>61.2% in TRE 3.0</b>). Exact verbatim repeats from STET are low (<b>1.3%–2.5%</b>), but shared conceptual themes reach <b>15.0%–44.3%</b>. Under the revised <b>5-Option (-1/3 negative marking, Option E = 0)</b> pattern and rising cut-offs (UR 53–72/120), target <b>80+/120</b> via the <b>90-Day Working Assistant Professor Schedule</b> in <b>CH 10</b>.
  </div>

  <div class="card">
    <h3 style="margin-bottom:4px">Table of Contents — Click Any Strategy Chapter to Jump Directly</h3>
    <table>
      <tr>
        <th style="width:5%">CH</th>
        <th style="width:34%">Chapter Title (Clickable TOC)</th>
        <th style="width:45%">Evidence &amp; Strategic Coverage</th>
        <th style="width:16%">Priority</th>
      </tr>
      {''.join(toc_rows)}
    </table>
    <div class="box-warn">
      <b>Audit Integrity Notice:</b> All counts, percentages, and question citations in Chapters 1–7 &amp; 9 are computed strictly from the <b>240 verified BPSC TRE CS questions</b> (TRE 1.0 Aug 2023 Q41–120; TRE 2.0 Dec 2023 Q71–150; TRE 3.0 Jul 2024 Q71–150). Verified historical metrics (<span class="tag-act">Verified</span>) are kept strictly separate from forecasts (<span class="tag-pred">Predicted</span>). Bihar STET data (1,300 Qs) is isolated solely in <b>CH 08</b>.
    </div>
  </div>

  <!-- CH 01 -->
  <div id="sec_1" class="sec-banner pb-break">
    <h2>CH 01. Textbook-Matching Methodology &amp; Zero Double-Counting Rules</h2>
    <span class="sec-sub">Rules Defined Before Forensic Audit • Official NCERT vs Bihar SCERT</span>
  </div>
  <div class="card">
    <h3>1.1 Official Reference Books &amp; Mutually Exclusive Source Buckets (No Double-Counting)</h3>
    <div class="two-col" style="margin-bottom:5px">
      <div class="box-blue">
        <b>Official NCERT Class XI &amp; XII Textbooks Verified:</b>
        <ul class="pts">
          <li><b>NCERT Class XI (<code>kecs101–111</code>, pp. 1–252):</b> Ch 1 Computer System (1–26), Ch 2 Encoding/Number System (27–44), Ch 3 Emerging Trends (45–60), Ch 4 Problem Solving (61–86), Ch 5–10 Python Core/Flow/Functions/Strings/Lists/Tuples/Dicts (87–228), Ch 11 Societal Impact (229–252).</li>
          <li><b>NCERT Class XII (<code>lecs101–113</code>, pp. 1–248):</b> Ch 1–2 Exceptions/Files (1–38), Ch 3–4 Stack/Queue (39–66), Ch 5–6 Sorting/Searching &amp; Hashing (67–96), Ch 7–9 Data/DBMS/SQL (97–180), Ch 10–12 Networks/Data Comm/Security (181–240).</li>
        </ul>
      </div>
      <div class="box-am">
        <b>Bihar SCERT / BSEB Class XI &amp; XII Curriculum Verified:</b>
        <ul class="pts">
          <li><b>SCERT Class XI (Units 1–4, 10 Chs, <code>SCERT_11th.pdf</code>):</b> Evolution/OS/Translators, Problem Solving, Intro to OOP, C++ Tokens/I/O/<code>::</code>, Operators/Casting, Control Flow, Functions/Recursion, 1D/2D Arrays &amp; C-Strings, Number Systems, 2's Complement &amp; Logic Gates.</li>
          <li><b>SCERT Class XII (Units 1–5, 12 Chs, <code>SCERT_12th.pdf</code>):</b> <code>struct</code>/<code>typedef</code>/Macros, Classes/<code>static</code>/<code>friend</code>, Constructors/Destructors, Inheritance, Pointers/<code>new</code>/<code>delete</code>, <code>&lt;fstream&gt;</code>, Arrays/Search/Sort, Stacks/Queues/Circular Queues, DB/Keys/1NF–3NF/SQL, Boolean Algebra/De Morgan/K-Maps, Networks &amp; Security.</li>
        </ul>
      </div>
    </div>
    <div style="text-align:center;margin:4px 0">{svg_textbook_venn(m_all)}</div>
    <h3>1.2 Formal Rules for Match Bucket &amp; Match Depth Classification</h3>
    <table>
      <tr><th style="width:18%">Classification Dimension</th><th style="width:20%">Category Tag</th><th style="width:62%">Strict Operational Rule Used for Every PYQ (1 to 240)</th></tr>
      <tr><td rowspan="4"><b>Source Bucket</b><br>(Mutually Exclusive,<br>Sums to 80 / 240)</td><td>{tag_src('NCERT_ONLY')}</td><td class='tl'>Concept/fact is explicitly taught in official NCERT Class XI/XII CS (<code>kecs1</code>/<code>lecs1</code>) and is <b>absent</b> from standard Bihar SCERT C++-based XI/XII CS (e.g., AI subfields, IoT Bluetooth in Ch 3, Hashing in <code>lecs106</code>, Table 1.2 8085/32-bit 4GB, Asymmetric key cryptography, SQL <code>ROUND(-1)</code>).</td></tr>
      <tr><td>{tag_src('SCERT_ONLY')}</td><td class='tl'>Concept/syntax is explicitly taught in Bihar SCERT XI/XII CS and is <b>absent</b> from current NCERT Python CS (e.g., all C++ syntax/OOP/<code>struct</code>/<code>::</code>/constructors/pointers/<code>fstream</code>, 2's complement, Boolean laws/De Morgan/K-Maps, 2NF normalization, SQL views, sparse matrix, circular queue <code>-1</code>).</td></tr>
      <tr><td>{tag_src('BOTH')}</td><td class='tl'>Shared foundational topic taught cleanly in <b>BOTH</b> NCERT XI/XII and SCERT XI/XII (e.g., ALU/CU/RAM/ROM/Tera, Translators, Base conversions, Stack LIFO/Postfix, Queue FIFO/Deque, Binary Search, Relational Degree/Domain/Keys, SQL <code>SELECT/ALTER/UPDATE/DROP/HAVING</code>, LAN/Star/Bus/Mesh/IPv4/IPv6/MAC/SMTP, Virus/Piracy/HTML).</td></tr>
      <tr><td>{tag_src('NVTM')}</td><td class='tl'>No verified match in Class 11–12 NCERT or SCERT textbooks (UG/PG B.Tech/MCA/GATE level: OS Paging/TLB/Thrashing/Disk FCFS, BST/AVL/Catalan/NP-Complete, Flip-Flops/Adders/MUX/Booth's/Hamming, COA MAR/IR/PC/Addressing/IA-32, Software Engg, TOC, Java, Server Web, E-Com, Flash).</td></tr>
      <tr><td rowspan="3"><b>Match Depth</b><br>(EQM + CBM = Total<br>Matched = 151 Qs)</td><td>{tag_depth('EQM')}</td><td class='tl'><b>Exact Question Match:</b> Direct textbook definition, table entry, syntax rule, port/bit size, or near-verbatim factual recall verifiable directly on a cited chapter/page.</td></tr>
      <tr><td>{tag_depth('CBM')}</td><td class='tl'><b>Concept-Based Match:</b> Exam applies a textbook-taught rule to a new code snippet, numeric conversion, postfix trace, Boolean reduction, or database calculation.</td></tr>
      <tr><td>{tag_depth('NVTM')}</td><td class='tl'><b>No Verified Textbook Match:</b> Co-extensive with the <code>NVTM</code> source bucket (requires UG/PG reference material beyond Class 11–12 books).</td></tr>
    </table>
  </div>

  <!-- CH 02 -->
  <div id="sec_2" class="sec-banner pb-break">
    <h2>CH 02. Exam-Wise Textbook Coverage: BPSC TRE 1.0, 2.0 &amp; 3.0</h2>
    <span class="sec-sub">Verified 80 + 80 + 80 = 240 Analysis • Why TRE 3.0 Changed Everything</span>
  </div>
  <div class="card">
    <h3>2.1 Mutually Exclusive Exam-Wise Match Table &amp; Effective Textbook Reach</h3>
    <table>
      <tr>
        <th rowspan="2">Exam Cycle</th><th rowspan="2">Total Qs</th>
        <th colspan="4" class="th-act">Mutually Exclusive Source Split (Zero Double-Counting)</th>
        <th rowspan="2" style="background:#059669">Unique Matched</th>
        <th colspan="2" class="th-act">Match Depth</th>
        <th colspan="2" style="background:#0369A1">Effective Reach*</th>
      </tr>
      <tr>
        <th>NCERT Only</th><th>Both (Overlap)</th><th>SCERT Only</th><th>No Match (NVTM)</th>
        <th>Exact (EQM)</th><th>Concept (CBM)</th><th>Total NCERT</th><th>Total SCERT</th>
      </tr>
      {''.join(ex_rows)}
    </table>
    <p style="font-size:7.3pt;color:#475569;margin:2px 0 5px"><i>*Reconciliation Check:</i> <b>Total NCERT Reach</b> = NCERT Only + Both (<code>7 + 79 = 86</code>). <b>Total SCERT Reach</b> = SCERT Only + Both (<code>65 + 79 = 144</code>). Because 79 questions overlap, <code>86 + 144 − 79 = 151</code> unique textbook-matched questions, and <code>151 + 89 (NVTM) = 240</code> exactly.</p>

    <div class="two-col">
      <div class="chart-wrap"><img src="{_uri(c_exam)}" alt="Exam Source Split Chart"/></div>
      <div class="chart-wrap"><img src="{_uri(c_cls)}" alt="Class 11 vs Class 12 Reach Chart"/></div>
    </div>

    <div class="two-col" style="margin-top:5px">
      <div class="box-em">
        <b>Key Forensic Finding 1 — Why SCERT Outperforms NCERT Alone (144 vs 86):</b><br>
        In <b>TRE 1.0 (62.5%)</b> and <b>TRE 2.0 (82.5%)</b>, Bihar SCERT covered nearly twice as many questions as NCERT alone because TRE 1.0–2.0 relied heavily on <b>C++ OOP</b> (`struct` vs `class`, constructors, `fstream`, `::`) and <b>Boolean Algebra/K-Maps/2NF</b> — all present in SCERT Bihar Class 11–12 and absent from current NCERT Python books.
      </div>
      <div class="box-vi">
        <b>Key Forensic Finding 2 — The TRE 3.0 UG/PG Paradigm Shift (61.2% NVTM):</b><br>
        In <b>TRE 2.0</b>, <b>85.0% (68/80)</b> of CS questions came from Class 11–12 textbooks (`49 EQM` + `19 CBM`). In <b>TRE 3.0 (Jul 2024)</b>, textbook coverage dropped sharply to <b>38.8% (31/80)</b> while <b>No-Textbook UG/PG questions jumped to 61.2% (49/80)</b> — led by OS Virtual Memory (12 Qs), Trees/Graphs/Big-O (10 Qs), Sequential Digital Logic (7 Qs), and SE/TOC/Web/AI/E-Com!
      </div>
    </div>
  </div>

  <!-- CH 03 -->
  <div id="sec_3" class="sec-banner pb-break">
    <h2>CH 03. Subject-Wise &amp; Topic-Wise Distribution (TRE 1.0, 2.0 &amp; 3.0)</h2>
    <span class="sec-sub">Actual 240-Question Forensic Counts vs Predicted TRE 4.0 Allocation</span>
  </div>
  <div class="card">
    <h3>3.1 Complete 17-Subject Quantitative Comparison (Verified Actual vs Predicted TRE 4.0)</h3>
    <table style="font-size:7.15pt;line-height:1.15">
      <tr>
        <th style="width:3%">#</th>
        <th style="width:37%">Subject &amp; Verified Question Scope</th>
        <th class="th-act" style="width:5%">1.0</th>
        <th class="th-act" style="width:5%">2.0</th>
        <th class="th-act" style="width:5%">3.0</th>
        <th class="th-act" style="width:12%">240 Total (Avg)</th>
        <th style="width:12%">Reach (N / S / NV)</th>
        <th class="th-pred" style="width:11%">TRE 4.0 Pred</th>
        <th style="width:10%">Priority</th>
      </tr>
      {''.join(sub_rows)}
    </table>
    <div class="box-blue" style="margin-top:4px;font-size:7.5pt">
      <b>Cross-Bucket Reconciliation Note:</b> Total column reflects the exact classification in <code>BPSC_ALL_PYQs_With_Answers.pdf</code> (80/exam). Six questions inside that file sit in adjacent buckets by code regex — true conceptual counts are shown in parentheses: TRE 2.0 Q79–81 (Translators: COA), TRE 1.0 Q112 (C++ Recursion: Prog), TRE 1.0 Q106 (<code>ios::trunc</code>: Prog), TRE 1.0 Q107 &amp; TRE 3.0 Q129 (TCP/IP &amp; Subnet Mask: CN), TRE 1.0 Q44 (Compiler: COA), TRE 3.0 Q80 (8:1 MUX: Digital Logic), and TRE 3.0 Q118 (Disk FCFS: OS). Every textbook match in CH 04–05 inspects the actual question content directly.
    </div>
  </div>
  <div class="card pb-break">
    <h3>3.2 Topic-Wise Trend Visualization &amp; 3-Cycle Evolution Findings</h3>
    <div class="chart-wrap" style="margin-bottom:6px"><img src="{_uri(c_subj)}" alt="Subject Trend Chart"/></div>
    <div class="two-col">
      <div class="box-blue">
        <b>Observed Shifts Across Cycles (<span class="tag-act">Actual PYQs</span>):</b>
        <ul class="pts">
          <li><b>DSA Surged in TRE 3.0 (15 → 5 → 18 Qs):</b> Shifted from linear Stacks/Queues toward non-linear <b>BSTs, AVL, Catalan count, Big-O, Merge Sort &amp; Spanning Trees</b>.</li>
          <li><b>Operating Systems Surged 4&times; (3 → 5 → 12 Qs):</b> Heavy TRE 3.0 weight on <b>Paging, Page Offset bits, TLB, Thrashing, Segmentation, Threads &amp; Disk FCFS</b>.</li>
          <li><b>Digital Logic Doubled &amp; Held (5 → 15 → 15 Qs):</b> Consistently strong across TRE 2.0 &amp; 3.0, expanding into <b>Flip-Flops, Adders, MUX, Booth's &amp; Error Codes</b>.</li>
        </ul>
      </div>
      <div class="box-warn" style="margin:0">
        <b>What Declined &amp; What Emerged (<span class="tag-pred">Strategy Takeaway</span>):</b>
        <ul class="pts">
          <li><b>Pure C++ &amp; COA Shifted Down in 3.0:</b> Prog &amp; OOP dropped (19 → 15 → 6) and COA dropped (12 → 17 → 1), while <b>Software Engineering (0 → 1 → 5)</b> &amp; emerging subjects rose.</li>
          <li><b>TRE 3.0 Breadth Explosion (10 Qs in Ch 11–17):</b> TRE 3.0 added <b>TOC (2), Web (2), IoT (3), AI (2), E-Commerce (2), Multimedia (1)</b>—proving balanced coverage beats narrow cramming.</li>
          <li><b>Top-8 Core Still Dominates (215 / 240 = 89.6%):</b> Never neglect Programming/OOP, DSA, Digital Logic, COA, CN, OS, DBMS &amp; SQL.</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- CH 04 -->
  <div id="sec_4" class="sec-banner pb-break">
    <h2>CH 04. Separate NCERT &amp; SCERT Analysis (Class 11 vs Class 12)</h2>
    <span class="sec-sub">Chapter-by-Chapter Hits, Printed Pages &amp; Zero-Hit Vulnerability Chapters</span>
  </div>
  <div class="card">
    <h3>4.1 Official NCERT Class XI (<code>kecs101–111</code>: 35 Hits) &amp; Class XII (<code>lecs101–113</code>: 51 Hits)</h3>
    <table>
      <tr><th style="width:8%">NCERT XI</th><th style="width:31%">Chapter Name &amp; Official Code</th><th style="width:11%">Pages</th><th style="width:6%">Hits</th><th style="width:9%">EQM / CBM</th><th style="width:27%">Verified Exam Citations</th><th style="width:8%">Priority</th></tr>
      {''.join(n11_rows)}
      <tr style='background:#EFF6FF;font-weight:800'><td colspan='3'>NCERT CLASS XI SUBTOTAL (kecs101–kecs111)</td><td>35</td><td>24 / 11</td><td class='tl'>Led by Ch 1 Computer System (22 hits) &amp; Ch 2 Number Systems (5 hits)</td><td>{pb('MIMP')}</td></tr>
    </table>
    <table style="margin-top:4px">
      <tr><th style="width:8%">NCERT XII</th><th style="width:31%">Chapter Name &amp; Official Code</th><th style="width:11%">Pages</th><th style="width:6%">Hits</th><th style="width:9%">EQM / CBM</th><th style="width:27%">Verified Exam Citations</th><th style="width:8%">Priority</th></tr>
      {''.join(n12_rows)}
      <tr style='background:#EFF6FF;font-weight:800'><td colspan='3'>NCERT CLASS XII SUBTOTAL (lecs101–lecs113)</td><td>51</td><td>36 / 15</td><td class='tl'>Led by Ch 10–11 Networks (15), Ch 9 SQL (11), Ch 3–4 Stack/Queue (11)</td><td>{pb('MIMP')}</td></tr>
    </table>

  </div>
  <div class="card pb-break">
    <h3>4.2 Bihar SCERT / BSEB Class XI (55 Hits) &amp; Class XII (89 Hits) Analysis</h3>
    <table>
      <tr><th style="width:6%">Class</th><th style="width:12%">SCERT Unit/Ch</th><th style="width:41%">Chapters &amp; Exam-Tested Concepts</th><th style="width:13%">Notes Ref</th><th style="width:6%">Hits</th><th style="width:7%">SCERT-Only</th><th style="width:8%">EQM/CBM</th><th style="width:7%">Priority</th></tr>
      {''.join(sc_rows)}
      <tr style='background:#FFFBEB;font-weight:800'><td colspan='4'>TOTAL SCERT REACH (Class XI: 55 + Class XII: 89 = 144 Hits; 65 SCERT-Exclusive!)</td><td>144</td><td>65</td><td>100 / 44</td><td>{pb('MIMP')}</td></tr>
    </table>
    <div class="box-am" style="margin-top:3px">
      <b>Why Zero-Hit NCERT Chapters (Python Flow/Lists/Tuples/Dicts/Files/Exceptions &amp; Pandas) Still Matter:</b> Notice that NCERT XI Ch 6–10 and NCERT XII Ch 1–2 had <b>0 hits</b> in TRE 1.0–3.0 because BPSC leaned toward C++ in TRE 1.0–2.0 and UG CS in TRE 3.0. However, because the official TRE 4.0 syllabus explicitly retains Class 11–12 NCERT Python &amp; Pandas, allocating a <b>compact defensive buffer</b> (Ch 9) ensures you never lose easy Python output marks if TRE 4.0 swings back toward Python.
    </div>
  </div>

  <!-- CH 05 -->
  <div id="sec_5" class="sec-banner pb-break">
    <h2>CH 05. Complete Question-Level Verification Ledger (All 240 PYQs)</h2>
    <span class="sec-sub">Exam Year • Question Number • Source Bucket • Match Depth • Class, Chapter &amp; Page</span>
  </div>
  <div class="card">
    <h3>5.1 BPSC TRE 1.0 (Aug 2023 • Q41–Q120): All 52 Verified Textbook Matches</h3>
    <table class="ledger-tbl">
      <tr><th style="width:7%">Q#</th><th style="width:28%">Verified Question Topic</th><th style="width:11%">Bucket</th><th style="width:9%">Depth</th><th style="width:45%">Exact Verified Textbook Citation (NCERT Page / SCERT Unit-Ch)</th></tr>
      {build_ledger_rows('TRE 1.0')}
    </table>
  </div>
  <div class="card pb-break">
    <h3>5.2 BPSC TRE 2.0 (Dec 2023 • Q71–Q150): All 68 Verified Textbook Matches</h3>
    <table class="ledger-tbl">
      <tr><th style="width:7%">Q#</th><th style="width:28%">Verified Question Topic</th><th style="width:11%">Bucket</th><th style="width:9%">Depth</th><th style="width:45%">Exact Verified Textbook Citation (NCERT Page / SCERT Unit-Ch)</th></tr>
      {build_ledger_rows('TRE 2.0')}
    </table>
  </div>
  <div class="card pb-break">
    <h3>5.3 BPSC TRE 3.0 (Jul 2024 • Q71–Q150): All 31 Verified Textbook Matches</h3>
    <table class="ledger-tbl">
      <tr><th style="width:7%">Q#</th><th style="width:28%">Verified Question Topic</th><th style="width:11%">Bucket</th><th style="width:9%">Depth</th><th style="width:45%">Exact Verified Textbook Citation (NCERT Page / SCERT Unit-Ch)</th></tr>
      {build_ledger_rows('TRE 3.0')}
    </table>
  </div>
  <div class="card pb-break">
    <h3>5.4 Complete Audit of All 89 Non-Textbook Questions (NVTM: 28 in 1.0 + 12 in 2.0 + 49 in 3.0)</h3>
    <table class="ledger-tbl">
      <tr><th style="width:18%">Exam Cohort</th><th style="width:50%">Beyond-Textbook Domain (UG/PG Level)</th><th style="width:32%">Exact Exam Question Numbers</th></tr>
      {''.join(nvtm_rows)}
    </table>
    <div class="box-vi" style="margin-top:6px">
      <b>Three Practical Lessons from the 89 Non-Textbook Questions:</b>
      <ul class="pts">
        <li><b>1. Not Random Trivia — Predictable UG/PG Pillars:</b> Out of 89 NVTM questions, <b>69 (77.5%)</b> cluster tightly inside just five well-defined undergraduate areas: <b>Operating Systems Virtual Memory/Disk</b> (16 Qs), <b>Trees/Graphs/Asymptotics</b> (15 Qs), <b>COA Addressing/Registers/Buses</b> (13 Qs), <b>Combinational/Sequential Digital Circuits</b> (10 Qs), and <b>CN OSI/Protocols + SE/TOC</b> (15 Qs).</li>
        <li><b>2. TRE 3.0 Exposed School-Only Preparation:</b> Because <b>49 out of 80 (61.2%)</b> TRE 3.0 questions sat outside Class 11–12 textbooks, candidates relying solely on NCERT or SCERT school books capped out at ~31/80 in CS.</li>
        <li><b>3. Targeted Notes Cover 100% of This Gap:</b> Every single UG/PG concept listed above is fully covered inside your subject folders (<code>Part III (Computer Science-80)/</code> Chapters 2, 3, 4, 7, 8, 9, 11–17) without needing external multi-volume textbooks.</li>
      </ul>
    </div>
  </div>

  <!-- CH 06 -->
  <div id="sec_6" class="sec-banner pb-break">
    <h2>CH 06. Frequently Repeated Questions &amp; Concepts (MIMP / IMP)</h2>
    <span class="sec-sub">Cross-Exam Repeat Clusters Verified Across TRE 1.0, 2.0 &amp; 3.0</span>
  </div>
  <div class="card">
    <h3>6.1 Top 13 Repeated Question Clusters (With Exact Exam + Q# Citations)</h3>
    <table>
      <tr><th style="width:23%">Repeated Concept Cluster</th><th style="width:8%">Repeats</th><th style="width:11%">Priority</th><th style="width:28%">Verified Exam Occurrences</th><th style="width:30%">Core Concept / Exam Trap to Memorize</th></tr>
      <tr><td class='tl'><b>Network Topologies, Media, Devices &amp; Sizes</b></td><td><b>12 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q96, Q97, Q99, Q102, Q105<br>2.0: Q109, Q112–116 · 3.0: Q125, Q127</td><td class='tl'>Star (hub), Bus (backbone), Mesh (highest reliability), Optical fiber (EMI-free), IPv4=32b, MAC=48b, IPv6=128b, Switch (LAN) vs Router (inter-LAN)</td></tr>
      <tr><td class='tl'><b>SQL Commands, Clauses, Views &amp; Modes</b></td><td><b>12 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q60, Q66, Q68, Q71, Q73, Q106<br>2.0: Q125–128, Q130 · 3.0: Q123</td><td class='tl'>Views=virtual tables; ORDER BY default ASC; HAVING filters groups; SELECT/INSERT/UPDATE/DELETE vs ALTER/DROP; <code>ROUND(65.726,-1)=70</code></td></tr>
      <tr><td class='tl'><b>Stack, Queue, Deque &amp; Infix/Postfix</b></td><td><b>10 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q75, Q78–83 · 2.0: Q91, Q94 · 3.0: Q91, Q94</td><td class='tl'>Stack=LIFO (infix→postfix), Queue=FIFO/LILO, check Underflow on delete, Deque dual-end ops, postfix eval extra-operand trap (Opt E!)</td></tr>
      <tr><td class='tl'><b>Boolean Simplification, Canonical &amp; K-Maps</b></td><td><b>10 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q91–93 · 2.0: Q141–145, Q147<br>3.0: Q86</td><td class='tl'>SOM/POM canonical, <code>x+xy=x</code>, <code>x(x+y)=x</code>, <code>x+x'y=x+y</code>, <code>A+BC=(A+B)(A+C)</code>, De Morgan, <code>2^(2^n)</code> fns</td></tr>
      <tr><td class='tl'><b>DBMS Keys, Degree/Card &amp; 2NF</b></td><td><b>9 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q61, Q63, Q88 · 2.0: Q121–122, Q129<br>3.0: Q120–122</td><td class='tl'>Max 1 Primary Key; Foreign Key = Referential Integrity; Degree=Cols, Card=Rows; 2NF = full functional dependency (no partial dep)</td></tr>
      <tr><td class='tl'><b>CPU Registers, CU Signals &amp; Memory Units</b></td><td><b>8 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q51, Q94, Q120 · 2.0: Q89, Q131–132<br>3.0: Q119</td><td class='tl'>Control Unit sends control signals (asked <i>twice</i> in TRE 1.0: Q51 &amp; Q94!); Silicon chips; Tera=2<sup>40</sup>; PC (next addr) vs IR (executing)</td></tr>
      <tr><td class='tl'><b>Translators: Compiler, Assembler, Interp.</b></td><td><b>6 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q44 · 2.0: Q75, Q79–81, Q90</td><td class='tl'>Assembler (Asm→Mach), Compiler (whole HLL), Interpreter (line-by-line), Loader (always in RAM), Microprocessor vs Microcontroller</td></tr>
      <tr><td class='tl'><b>OS Memory Paging, Thrashing &amp; Disk</b></td><td><b>6 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q45, Q57 · 3.0: Q108, Q111, Q114, Q118</td><td class='tl'>Compaction fixes ext frag; Fragmentation != technique; Page = virtual block; Thrashing = excessive paging; FCFS disk seek calc</td></tr>
      <tr><td class='tl'><b>BST Properties, AVL &amp; Traversals</b></td><td><b>6 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q77, Q85, Q89 · 3.0: Q90, Q92, Q96</td><td class='tl'>Left &lt; Root &lt; Right; AVL balance |hL−hR| &lt;= 1; reconstruct Postorder from Preorder BST</td></tr>
      <tr><td class='tl'><b>Base Conversions &amp; 2's Complement</b></td><td><b>5 Qs</b></td><td>{pb('IMP')} {pb('PYQ')}</td><td class='tl'>2.0: Q136, Q137, Q139 · 3.0: Q81, Q85</td><td class='tl'>8-bit 2's comp [−128, +127]; <code>1000</code> self-comp; 1234→bin/oct/hex; fractional <code>.1101</code> = 0.8125 (Opt E!)</td></tr>
      <tr><td class='tl'><b>Cyber Security, Viruses &amp; Piracy</b></td><td><b>5 Qs</b></td><td>{pb('IMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q100 · 2.0: Q117–120</td><td class='tl'>Hacking = unauthorized entry; Virus clones &amp; damages (Opt D!); Software piracy; Partition table corruption</td></tr>
      <tr><td class='tl'><b>C++ struct vs class Default Access</b></td><td><b>2 Qs</b></td><td>{pb('MIMP')} {pb('PYQ')}</td><td class='tl'>1.0: Q103 · 2.0: Q97, Q98</td><td class='tl'><code>struct</code> defaults to <code>public</code>; <code>class</code> defaults to <code>private</code></td></tr>
      <tr><td class='tl'><b>Universal Gates (NAND / NOR)</b></td><td><b>2 Qs</b></td><td>{pb('IMP')} {pb('PYQ')}</td><td class='tl'>2.0: Q149 · 3.0: Q71</td><td class='tl'>Both NAND and NOR are universal gates capable of building any digital circuit (watch Option D!)</td></tr>
    </table>
  </div>

  <!-- CH 07 -->
  <div id="sec_7" class="sec-banner pb-break">
    <h2>CH 07. Verified Evidence vs Predicted TRE 4.0 Weightage &amp; Traps</h2>
    <span class="sec-sub">Clear Boundary Between Historical Facts &amp; Probable TRE 4.0 Patterns</span>
  </div>
  <div class="card">
    <div class="two-col" style="margin-bottom:5px">
      <div class="box-blue">
        <span class="tag-act">Verified Historical Facts (TRE 1.0–3.0)</span>
        <ul class="pts">
          <li><b>Top-8 Core = 215 / 240 Qs (89.6%):</b> Prog &amp; OOP (40), DSA (38), Digital Logic (35), COA (30), CN (21), OS (20), SQL (18), DBMS (13).</li>
          <li><b>Textbook Reliance Drops in Harder Papers:</b> Matched Qs moved from 52/80 (1.0) → 68/80 (2.0) → <b>31/80 (3.0)</b>, proving single-book prep is fragile.</li>
          <li><b>Option D &amp; E Traps Are Real Deciders:</b> Across 240 Qs, "More than one (D)" and "None (E)" punished partial knowledge (e.g., <code>cout &lt;&lt; "FIRST"&lt;&lt;(a&lt;&lt;2)</code> spacing, <code>sizeof</code> side-effect, postfix leftover operand, binary fraction <code>11.8125</code>).</li>
        </ul>
      </div>
      <div class="box-warn" style="margin:0">
        <span class="tag-pred">Predicted TRE 4.0 Shift &amp; Safe Merit Target</span>
        <ul class="pts">
          <li><b>Balanced 3-Layer Paper Predicted:</b> Expect ~13 Prog/OOP, ~11 DSA, ~8 OS, ~7 CN, ~11 DBMS+SQL, ~10 Digital+COA, and ~20 spread across SE/Pandas/TOC/Ethics/Web/IoT/AI/E-Com/MM.</li>
          <li><b>Defend Against Python + Pandas Return:</b> Even though 0 Pandas &amp; 0 Python-syntax Qs appeared in TRE 1.0–3.0, TRE 4.0's Class 11–12 NCERT mandate makes 4–6 Python/Pandas Qs likely.</li>
          <li><b>Merit Target (Part II + III = 120):</b> Language (30Q) is qualifying (9/30). Target <b>54+ / 80 CS</b> + <b>24+ / 40 GS</b> = <b>78+ / 120 Safe Score</b>.</li>
        </ul>
      </div>
    </div>
    <h3>7.1 <span class="tag-pred">Predicted TRE 4.0</span> 10 Probable Practice Traps (Modelled on TRE 2.0/3.0 Style)</h3>
    <div class="two-col">
      <div>
        <div class="mcq-box"><b>Q1 [C++/SCERT]:</b> Output of <code>int x=5; cout &lt;&lt; sizeof(x++) &lt;&lt; " " &lt;&lt; x;</code> (4-byte int)?<br>A) 4 6 &nbsp; B) 2 5 &nbsp; C) 4 5 &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (C) 4 5 — <code>sizeof</code> never evaluates <code>x++</code> at runtime (exact TRE 3.0 Q98 pattern).</div></div>
        <div class="mcq-box"><b>Q2 [DSA/NVTM]:</b> Preorder of BST is <code>20, 10, 5, 15, 30, 25</code>. What is Postorder?<br>A) 5, 15, 10, 25, 30, 20 &nbsp; B) 5, 10, 15, 25, 30, 20 &nbsp; C) 15, 5, 10, 30, 25, 20 &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (A) 5, 15, 10, 25, 30, 20 — Left-Right-Root reconstruction (TRE 3.0 Q96 pattern).</div></div>
        <div class="mcq-box"><b>Q3 [OS/NVTM]:</b> With 8 KB page size and 32 GB physical RAM, how many page-offset bits are required?<br>A) 12 &nbsp; B) 13 &nbsp; C) 14 &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (B) 13 — Page offset depends ONLY on page size: 8 KB = 2<sup>13</sup> bytes (TRE 3.0 Q112 pattern).</div></div>
        <div class="mcq-box"><b>Q4 [Digital/SCERT]:</b> Which circuit can implement any Boolean function alone?<br>A) NAND &nbsp; B) NOR &nbsp; C) XOR &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (D) More than one — Both NAND and NOR are universal gates (TRE 3.0 Q71 trap).</div></div>
        <div class="mcq-box"><b>Q5 [DBMS/SCERT]:</b> Which normal form removes transitive functional dependency?<br>A) 1NF &nbsp; B) 2NF &nbsp; C) 3NF &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (C) 3NF — 1NF = atomic, 2NF = no partial dep, 3NF = no transitive dep.</div></div>
      </div>
      <div>
        <div class="mcq-box"><b>Q6 [SQL/NCERT]:</b> Query <code>SELECT ROUND(45.926, -1);</code> returns:<br>A) 45.9 &nbsp; B) 46 &nbsp; C) 50 &nbsp; D) 40 &nbsp; E) None<div class="mcq-ans">Ans: (C) 50 — Negative position <code>-1</code> rounds to nearest ten (TRE 1.0 Q71 pattern).</div></div>
        <div class="mcq-box"><b>Q7 [Python/NCERT Def]:</b> Output of <code>for i in range(2): break\nelse: print("OK")</code>?<br>A) OK &nbsp; B) 0 OK &nbsp; C) 0 1 OK &nbsp; D) Error &nbsp; E) None (No Output)<div class="mcq-ans">Ans: (E) None — <code>else</code> on a Python loop skips completely when terminated by <code>break</code>.</div></div>
        <div class="mcq-box"><b>Q8 [CN/Both]:</b> Match sizes of IPv4, MAC, and IPv6 addresses in bits:<br>A) 32, 48, 64 &nbsp; B) 32, 48, 128 &nbsp; C) 16, 48, 128 &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (B) 32, 48, 128 — Three recurring facts tested individually in TRE 1.0 &amp; 2.0.</div></div>
        <div class="mcq-box"><b>Q9 [TOC/SE NVTM]:</b> Which statement is true about the Halting Problem and Prototyping?<br>A) Halting is undecidable &nbsp; B) Prototype refines requirements &nbsp; C) Both valid &nbsp; D) More than one &nbsp; E) None<div class="mcq-ans">Ans: (D) More than one — Statements A and B are both verified CS truths.</div></div>
        <div class="mcq-box"><b>Q10 [Pandas/NCERT Def]:</b> In a DataFrame <code>df</code> with labels <code>['p','q','r','s']</code>, rows returned by <code>df.loc['p':'r']</code>?<br>A) 2 &nbsp; B) 3 &nbsp; C) 4 &nbsp; D) Error &nbsp; E) None<div class="mcq-ans">Ans: (B) 3 — Label-based <code>.loc</code> includes both endpoints (<code>'p','q','r'</code>), unlike <code>.iloc</code>.</div></div>
      </div>
    </div>
  </div>

  <!-- CH 08: STRICTLY ISOLATED STET SECTION -->
  <div id="sec_8" class="sec-banner pb-break">
    <h2>CH 08. STET &amp; BPSC TRE Comparison (Strictly Isolated Section)</h2>
    <span class="sec-sub">Exact vs Conceptual Overlap in TRE 1.0, 2.0 &amp; 3.0 • Excluded From TRE Weights</span>
  </div>
  <div class="card" style="border-left-color:#7C3AED">
    <div class="box-vi" style="margin-bottom:5px">
      <b>Strict Boundary Policy:</b> Bihar STET Paper-II (`1,300` PYQs across 2023–2026) is analyzed here <b>ONLY as a secondary reference</b>. <b>Zero STET questions are mixed into the 240 BPSC TRE textbook counts or TRE 4.0 priority weights.</b>
    </div>
    <h3>8.1 Exact vs Conceptual Questions Repeated from STET in BPSC TRE 1.0, 2.0 &amp; 3.0</h3>
    <table>
      <tr><th style="width:18%">BPSC Exam Cycle</th><th style="width:12%">Total CS Qs*</th><th style="width:18%">Verbatim / Equiv. STET Repeats</th><th style="width:20%">Conceptual Topic Overlap w/ STET</th><th style="width:16%">Combined Overlap</th><th style="width:16%">Verified Exact Examples</th></tr>
      <tr><td><b>BPSC TRE 1.0 (Aug 2023)</b></td><td>79</td><td><b>1 Q (1.3%)</b></td><td>23 Qs (29.1%)</td><td><b>24 (30.4%)</b></td><td class='tl'>IPv6 128-bit length</td></tr>
      <tr><td><b>BPSC TRE 2.0 (Dec 2023)</b></td><td>80</td><td><b>2 Qs (2.5%)</b></td><td>10 Qs (12.5%)</td><td><b>12 (15.0%)</b></td><td class='tl'>SQL <code>SELECT</code>, <code>DROP TABLE</code></td></tr>
      <tr><td><b>BPSC TRE 3.0 (Jul 2024)</b></td><td>79</td><td><b>2 Qs (2.5%)</b></td><td>33 Qs (41.8%)</td><td><b>35 (44.3%)</b></td><td class='tl'>Primary Key, Spanning Tree (<code>n-1</code>)</td></tr>
      <tr style='background:#EEF2FF;font-weight:700'><td>Internal TRE 1.0 → 2.0 → 3.0</td><td>238</td><td><b>0 (0.0%) verbatim</b></td><td>&gt;65% core concept continuity</td><td>High theme repeat</td><td class='tl'><code>struct/class</code>, Postfix, K-Map, SQL</td></tr>
    </table>
    <p style="font-size:7.1pt;color:#475569;margin:2px 0 4px">*238 non-deleted CS PYQs compared programmatically against 1,300 verified STET 2023–2026 PYQs.</p>

    <h3>8.2 Secondary Conceptual Distribution Across {stet_total} STET Questions (2023–2026)</h3>
    <div class="two-col">
      <div>
        <table>
          <tr><th>Subject Area (STET Ref)</th><th>STET Qs</th><th>Common Conceptual Themes Seen</th></tr>
          {''.join(stet_top_rows[:9])}
        </table>
      </div>
      <div>
        <table>
          <tr><th>Subject Area (STET Ref)</th><th>STET Qs</th><th>Common Conceptual Themes Seen</th></tr>
          {''.join(stet_top_rows[9:])}
        </table>
        <div class="box-blue" style="margin-top:5px">
          <b>How to Use STET Without Distorting TRE 4.0 Priorities:</b>
          <ul class="pts">
            <li><b>Do NOT mirror STET's weightage:</b> Notice STET asks heavily in Web Tech (90), IoT (87), TOC (74), Multimedia (66), and AI (54), whereas BPSC TRE gave ~<b>89.6% (215/240)</b> to the Top-8 Core CS pillars.</li>
            <li><b>DO use STET Qs for speed practice:</b> Verbatim repeats are rare (~1.3–2.5%), but <b>15%–44% of BPSC questions share STET concepts</b>; solve <code>STET/</code> PYQs after finishing core notes.</li>
          </ul>
        </div>
      </div>
    </div>
  </div>

  <!-- CH 09: CUT-OFF ANALYSIS & CLASS 6-10 CS -->
  <div id="sec_9" class="sec-banner pb-break">
    <h2>CH 09. Cut-Off Analysis (TRE 1.0–3.0) &amp; Class 6–10 SC/ST Welfare CS</h2>
    <span class="sec-sub">Verified Category Cut-Offs, Sources, Qualifying Floors &amp; Class 6–10 Audit</span>
  </div>
  <div class="card">
    <h3>9.1 BPSC TRE 1.0, 2.0 &amp; 3.0 Computer Science (Class 11–12) Category Cut-Offs (Out of 120)</h3>
    <div class="box-blue" style="margin-bottom:4px">
      <b>Official BPSC Qualifying Thresholds (Mandatory Minimum Floor):</b> Part I Language = <b>30% (9/30)</b> qualifying only. Merit List is out of <b>120 Marks</b> (Part II 40 + Part III 80) with category floors: <b>UR: 40% (48/120)</b> · <b>BC: 36.5% (44/120)</b> · <b>EBC: 34% (41/120)</b> · <b>SC / ST / Women / PwD: 32% (39/120)</b>.
    </div>
    <table>
      <tr><th style="width:16%">Category</th><th style="width:14%">Min Floor (/120)</th><th style="width:17%">TRE 1.0 (Aug 2023)</th><th style="width:18%">TRE 2.0 (Dec 2023)</th><th style="width:18%">TRE 3.0 (Jul 2024)*</th><th style="width:17%">TRE 4.0 Safe Target</th></tr>
      <tr><td><b>UR (General)</b></td><td>48 (40%)</td><td><b>63</b> <span style='font-size:6.8pt;color:#475569'>(or 39 floor*)</span></td><td><b>72</b> <span style='font-size:6.8pt;color:#475569'>(up to 91 suppl.)</span></td><td><b>53 – 72</b></td><td style='background:#FFF7ED;font-weight:800;color:#C2410C'><b>80 – 85+</b></td></tr>
      <tr><td><b>UR (Female)</b></td><td>39 (32%)</td><td><b>52</b></td><td><b>69</b></td><td><b>52 – 69</b></td><td style='background:#FFF7ED;font-weight:800;color:#C2410C'><b>72 – 76+</b></td></tr>
      <tr><td><b>EWS</b></td><td>48 (40%)</td><td><b>52</b></td><td><b>64 – 69</b></td><td><b>46 – 52</b></td><td style='background:#FFF7ED;font-weight:800;color:#C2410C'><b>72 – 75+</b></td></tr>
      <tr><td><b>BC</b></td><td>44 (36.5%)</td><td><b>50</b></td><td><b>46 – 64</b></td><td><b>41 – 50</b></td><td style='background:#FFF7ED;font-weight:800;color:#C2410C'><b>70 – 74+</b></td></tr>
      <tr><td><b>EBC</b></td><td>41 (34%)</td><td><b>41</b></td><td><b>41 – 64</b></td><td><b>39 – 64</b></td><td style='background:#FFF7ED;font-weight:800;color:#C2410C'><b>64 – 68+</b></td></tr>
      <tr><td><b>SC</b></td><td>39 (32%)</td><td><b>39</b> (Min Floor)</td><td><b>39 – 46</b></td><td><b>39</b> (Min Floor)</td><td style='background:#FFF7ED;font-weight:800;color:#C2410C'><b>52 – 58+</b></td></tr>
      <tr><td><b>ST</b></td><td>39 (32%)</td><td><b>39</b> (Min Floor)</td><td><b>39 – 41</b></td><td><b>41 – 57</b></td><td style='background:#FFF7ED;font-weight:800;color:#C2410C'><b>55 – 60+</b></td></tr>
    </table>
    <p style="font-size:7.0pt;color:#475569;margin:2px 0 4px"><b>Verified Sources &amp; Variance Note:</b> Aggregated from <code>bpsc.bih.nic.in</code> official merit notices, <code>adda247.com</code>, <code>pw.live</code>, <code>testbook.com</code> &amp; <code>notegov.com</code>. *Variations across TRE 1.0/3.0 reflect Education Dept vs SC/ST Welfare Dept rounds, tie-breaker DOBs, and supplementary lists. Always target above the <b>TRE 4.0 Safe Score</b> even under revised <b>-1/3 negative marking</b>.</p>
    <div class="chart-wrap"><img src="{_uri(c_cut)}" alt="Cut-Off Trends Chart"/></div>

    <h3>9.2 BPSC TRE 3.0 Computer Science Analysis for Classes 6–10 (SC &amp; ST Welfare Dept)</h3>
    <div class="two-col">
      <div class="box-am">
        <b>Exam Pattern &amp; Official Cut-Off Availability:</b>
        <ul class="pts">
          <li><b>Pattern (150 Marks / 2h 30m):</b> Part I Language (30Q, 30% qualifying), Part II General Studies (40Q), Part III Computer Subject (80Q); Merit = <b>120 marks</b> with <b>32% (39/120)</b> SC/ST qualifying floor.</li>
          <li><b>Official Cut-Off Status:</b> Department-wise Class 6–10 SC/ST Welfare Computer cut-offs (Advt. 22/2024) are issued solely in official <code>bpsc.bih.nic.in</code> merit PDFs and are <b>not publicly compiled in third-party portals</b> (<code>Unavailable / Official PDF Only</code>).</li>
        </ul>
      </div>
      <div class="box-em">
        <b>Relevant Textbooks, Chapters &amp; Frequently Tested Topics (Class 6–10):</b>
        <ul class="pts">
          <li><b>Books &amp; Chapters:</b> Basic Computer Fundamentals (NCERT Class 6–10 ICT + Class XI <code>kecs101–102</code>, <code>kecs105</code>), Class XII <code>lecs103–104, lecs108–112</code>, and Bihar SCERT XI–XII Units 1–5.</li>
          <li><b>High-Frequency Core Topics:</b> Hardware &amp; Memory Hierarchy, Windows/Linux OS basics, C/C++/Python fundamentals &amp; OOP, Basic DS (Array/Stack/Queue), DBMS Keys &amp; SQL, Networks/OSI/Topologies, Cyber Security &amp; AI/Cloud overview.</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- CH 10: 90-DAY WORKING ASSISTANT PROFESSOR PLAN -->
  <div id="sec_10" class="sec-banner pb-break">
    <h2>CH 10. 90-Day Working Assistant Professor Study Plan &amp; Exam Protocol</h2>
    <span class="sec-sub">Manageable 2.5h Weekdays + 5h Weekends • Revision &amp; -1/3 Option E Strategy</span>
  </div>
  <div class="card">
    <h3>10.1 Realistic 90-Day Schedule Tailored for a Working Assistant Professor (~250 Hours Total)</h3>
    <table>
      <tr><th style="width:15%">Phase (Days)</th><th style="width:29%">Weekdays (Mon–Fri · 2.5 hrs/day)</th><th style="width:32%">Weekends (Sat–Sun · 5.0 hrs/day)</th><th style="width:24%">Outcome &amp; Revision Target</th></tr>
      <tr><td><b>Days 1–30:<br>Core Foundation<br>(Shared Core)</b></td><td class='tl'><b>5:30 AM (60m):</b> Shared NCERT+SCERT Notes (Units 1, 2, 4, 5, 6, 7)<br><b>8:15 PM (45m):</b> 30 Topic Practice MCQs<br><b>9:30 PM (45m):</b> Part II Math/Sci + Cheat recall</td><td class='tl'><b>Sat (5h):</b> Weak-topic clinic + C++/Pointer trace + Part II Science/Math blocks<br><b>Sun (5h):</b> 2 Topic-Wise Tests (<code>E_Test</code>) + Star PYQ (4–6×) review + Part I Passage</td><td class='tl'>Locks the <b>32.9% Shared Core (79 PYQs)</b> + Part II Quant/Science base cleanly without lecture fatigue.</td></tr>
      <tr><td><b>Days 31–60:<br>SCERT + UG/PG<br>Score-Breakers</b></td><td class='tl'><b>5:30 AM (60m):</b> SCERT C++/OOP, K-Maps, 2NF &amp; UG/PG OS/DSA/COA Notes<br><b>8:15 PM (45m):</b> Output/Numerical drills (<code>M_Test</code>)<br><b>9:30 PM (45m):</b> Bihar INM/Geo + Cheat recall</td><td class='tl'><b>Sat (5h):</b> Deep OS Paging/FCFS, BST/AVL, Flip-Flops/MUX + SE/TOC/Web/IoT/AI<br><b>Sun (5h):</b> 2 Moderate Tests + Part II GS Model Paper + Error Log audit</td><td class='tl'>Unlocks <b>65 SCERT-only CS Qs</b> + bridges the <b>61.2% TRE 3.0 UG/PG surge</b> + 16 GS Hist/Geo marks.</td></tr>
      <tr><td><b>Days 61–90:<br>Weak Clinic, Mocks<br>&amp; 3-Pass Revision</b></td><td class='tl'><b>5:30 AM (60m):</b> Pass 2/3 via <code>*_Cheat.pdf</code> (2 subjects/day)<br><b>8:15 PM (45m):</b> <code>H_Test</code> Tough Drills + 12m CA<br><b>9:30 PM (45m):</b> Only flagged mistakes &amp; Option E traps</td><td class='tl'><b>Sat (5h):</b> 1 Full 150-Q Timed Mock (strict <b>-1/3</b> &amp; Option E rule) + deep analysis<br><b>Sun (5h):</b> Weak-topic repair + Final Cheat-Book cycle + <code>BPSC_ALL_PYQs</code></td><td class='tl'>Polishes speed, eliminates <b>-1/3 guessing penalties</b>, and stabilizes <b>80+/120 Safe Score</b>.</td></tr>
    </table>

    <div class="two-col" style="margin-top:5px">
      <div>
        <h3>10.2 Subject-Wise Priority &amp; Hour Budget (90 Days · 250 Hrs)</h3>
        <table>
          <tr><th>Priority Tier &amp; Folders</th><th>Share</th><th>Hrs</th><th>Revision Focus</th></tr>
          <tr><td class='tl'><b>1. Programming &amp; OOP (C++, C, Python)</b></td><td>16%</td><td><b>32 h</b></td><td>Output tracing + <code>_Cheat.pdf</code></td></tr>
          <tr><td class='tl'><b>2. Data Structures &amp; Algorithms</b></td><td>14%</td><td><b>28 h</b></td><td>Postfix + BST Pre→Post + Catalan</td></tr>
          <tr><td class='tl'><b>3–4. Digital Logic &amp; COA</b></td><td>16%</td><td><b>34 h</b></td><td>Conversions + K-Map/MUX + MAR/IR</td></tr>
          <tr><td class='tl'><b>5–6. Computer Networks &amp; OS</b></td><td>16%</td><td><b>34 h</b></td><td>OSI/IPv4-6/Ports + Paging/FCFS</td></tr>
          <tr><td class='tl'><b>7–8. DBMS &amp; SQL (Keys, 1NF–3NF)</b></td><td>12%</td><td><b>24 h</b></td><td>2NF/3NF + HAVING/ROUND/Views</td></tr>
          <tr><td class='tl'><b>9–17. SE/Web/TOC/IoT/AI/Ethics/ECom/MM/Pandas</b></td><td>16%</td><td><b>38 h</b></td><td>SDLC/HTML/Halting/MQTT/A*/<code>loc</code></td></tr>
          <tr style='background:#EFF6FF;font-weight:800'><td class='tl'>Part II GS (40M) + Part I Lang (30M) + Mocks</td><td>—</td><td><b>48h + 12h</b></td><td>GS Model Papers + 9/30 Lang safety</td></tr>
        </table>
      </div>
      <div>
        <h3>10.3 Zero-Error Drills &amp; Revised 150-Min Exam Clock</h3>
        <div class="box-am" style="margin-bottom:5px">
          <b>5 High-Failure Areas Proven in TRE 1.0–3.0:</b>
          <ul class="pts">
            <li><b>1. C / C++ Quirks:</b> Unevaluated <code>sizeof(expr)</code>, <code>::i</code> scope, <code>cout</code> spacing, <code>delete NULL</code>, <code>struct</code> vs <code>class</code>.</li>
            <li><b>2. Binary Arithmetic:</b> 8-bit 2's comp <code>[-128..+127]</code>, fractional binary <code>.1101 = .8125</code>, K-Maps.</li>
            <li><b>3. OS Numericals:</b> Page offset bits (<code>4 KB → 12b</code>), TLB EMAT, Thrashing, FCFS disk seek.</li>
            <li><b>4. Tree &amp; Stack Traps:</b> BST Pre→Post, invalid postfix operands, queue ops, Catalan <code>C(n)</code>.</li>
            <li><b>5. Revised 5-Option Rule (+1 / -1/3 / Option E=0):</b> Darken <b>(E) Question Not Attempted</b> on true 50-50 blind guesses instead of risking <code>-1/3</code>!</li>
          </ul>
        </div>
        <div class="box-em">
          <b>150-Minute Exam-Hall Clock (Revised -1/3 Marking):</b><br>
          • <b>Min 0–15:</b> Part I Language (lock 15+/30 safely).<br>
          • <b>Min 15–100:</b> Part III CS (35m direct facts + 50m trace/K-Map/paging/SQL).<br>
          • <b>Min 100–140:</b> Part II GS (18m Sci/INM/Geo/CA + 22m Math/Physics).<br>
          • <b>Min 140–150:</b> Darken Option <b>(E)</b> on unattempted Qs (never leave blank = <code>-1/3</code>!).
        </div>
      </div>
    </div>
  </div>

</body></html>"""
    html_doc = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", html_doc)
    return html_doc, chapters_meta


def main() -> None:
    metrics = compute_metrics()

    # Build 17-subject stats from RECORDS_240 directly (no hardcoded guesses!)
    subj_stats = []
    for sid, nm, q4_pred, prio, note in SUBJECT_META:
        sub_pyq = [r for r in RECORDS_240 if r["subj_pyq"] == sid]
        q1 = sum(1 for r in sub_pyq if r["exam"] == "TRE 1.0")
        q2 = sum(1 for r in sub_pyq if r["exam"] == "TRE 2.0")
        q3 = sum(1 for r in sub_pyq if r["exam"] == "TRE 3.0")
        avg = (q1 + q2 + q3) / 3.0
        n_hit = sum(1 for r in sub_pyq if r["src"] in ("NCERT_ONLY", "BOTH"))
        s_hit = sum(1 for r in sub_pyq if r["src"] in ("SCERT_ONLY", "BOTH"))
        nv_hit = sum(1 for r in sub_pyq if r["src"] == "NVTM")
        true_cnt = sum(1 for r in RECORDS_240 if r["subj_true"] == sid)
        subj_stats.append((sid, nm, q1, q2, q3, avg, q4_pred, prio, note, n_hit, s_hit, nv_hit, true_cnt))

    os.makedirs(TEMP_DIR, exist_ok=True)
    c_exam = make_exam_source_chart(os.path.join(TEMP_DIR, "strat_exam_split.png"), metrics)
    c_cls = make_class_comparison_chart(os.path.join(TEMP_DIR, "strat_class_cmp.png"), metrics)
    c_subj = make_subject_trend_chart(os.path.join(TEMP_DIR, "strat_subj_trend.png"), subj_stats)
    c_cut = make_cutoff_chart(os.path.join(TEMP_DIR, "strat_cutoff_chart.png"))

    full_html, chapters_meta = build_html(metrics, c_exam, c_cls, c_subj, c_cut, subj_stats)

    uid = uuid.uuid4().hex[:10]
    hp = os.path.join(TEMP_DIR, f"_strat_{uid}.html")
    rp = os.path.join(TEMP_DIR, f"_strat_{uid}_raw.pdf")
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

    # Resolve anchor page numbers from Page-1 TOC links or heading text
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

    toc = [[1, "BPSC TRE 4.0 Evidence-Based Strategy (TOC & Overview)", 1]]
    for pg1, cid, title, _ in sec_starts:
        toc.append([2, f"CH {cid:02d}. {title}", pg1])
    doc.set_toc(toc)

    hdr_str = "BPSC TRE 4.0  |  Evidence-Based CS Strategy (240 PYQs vs NCERT & SCERT)"
    ftr_str = "BPSC TRE 4.0 Computer Science  |  Strategy & Textbook Forensic Guide  |  Rajkumar Sharma"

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
