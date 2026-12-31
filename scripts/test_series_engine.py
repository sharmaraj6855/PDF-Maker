# -*- coding: utf-8 -*-
"""
Unified Topic-Wise Test Series PDF Engine for BPSC TRE 4.0 (All 17 CS-80 Subjects).
Features:
  - Revised BPSC TRE 4.0 5-Option Pattern: (A)-(D) choices + (E) Question Not Attempted.
  - Smart Option Layout: Short options A-E fit in a SINGLE horizontal row; medium in 2x2+(E); long in 1-col.
  - Authentic Competitive-Exam Question Papers (`Question/`): head.pdf-inspired centered bold headings,
    concise exam instructions (+1, -1/3 wrong/blank, E=0), Q1-Q40 flow, NO IMP/MIMP labels, NO TOC/Syllabus.
  - Complete Answer Guides (`Answer/`): Subject-specific cool color palette, KPI cards, Clickable Navigation Index,
    Syllabus Coverage, Topic Distribution table, Quick Answer Key (Q1-Q40), and Q1-Q40 Detailed Solutions
    with MIMP/IMP/BPSC PYQ/STET PYQ/NCERT/SCERT badges and matching (A)-(E) options.
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import sys
import uuid
from concurrent.futures import ThreadPoolExecutor

import pymupdf

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from bpsc_cheat_engine import (
    CAMBRIA_BLD,
    CAMBRIA_REG,
    TEMP_DIR,
    _find_chrome,
    _stamp_top_right,
    _uri,
    pb,
    pcluster,
)

LETTERS = ["A", "B", "C", "D"]
OPTION_E_TEXT = "Question Not Attempted"
BAD_OPT_RE = re.compile(r"^(?:Val-|Opt--?\d+|Option\s*\d+$)", re.I)

# Subject-specific cool academic palettes (banner dark -> mid -> accent, masthead accent)
SUBJECT_THEMES = {
    1:  ("#0F294A", "#0369A1", "#0D7377"),  # Navy -> Cobalt -> Teal
    2:  ("#0F294A", "#1D4ED8", "#0284C7"),  # Deep Royal Blue -> Azure
    3:  ("#134E4A", "#0F766E", "#0369A1"),  # Deep Pine Teal -> Cyan Cobalt
    4:  ("#1E1B4B", "#3730A3", "#0284C7"),  # Deep Indigo -> Sky Cobalt
    5:  ("#0C4A6E", "#0369A1", "#059669"),  # Ocean Blue -> Emerald
    6:  ("#064E3B", "#047857", "#0D9488"),  # Forest Emerald -> Teal
    7:  ("#1E293B", "#0F766E", "#2563EB"),  # Graphite Slate -> Teal -> Blue
    8:  ("#172554", "#1E40AF", "#0D9488"),  # Midnight Sapphire -> Teal
    9:  ("#312E81", "#4338CA", "#0891B2"),  # Royal Violet Indigo -> Cyan
    10: ("#0F3D3E", "#0D7377", "#2563EB"),  # Cyan Teal -> Electric Blue
    11: ("#1E1B4B", "#4F46E5", "#0284C7"),  # Deep Violet Blue -> Cerulean
    12: ("#0F294A", "#0F766E", "#059669"),  # Navy -> Teal -> Emerald
    13: ("#164E63", "#0E7490", "#2563EB"),  # Cyan Dark -> Electric Blue
    14: ("#0B3B5C", "#0284C7", "#0D9488"),  # Deep Marine -> Aqua Teal
    15: ("#1E1B4B", "#312E81", "#0D9488"),  # Deep Space Indigo -> Teal
    16: ("#064E3B", "#0D7377", "#1D4ED8"),  # Deep Emerald -> Cobalt
    17: ("#172554", "#3730A3", "#0891B2"),  # Deep Navy Indigo -> Cyan
}


def build_test_css(c1: str = "#0F294A", c2: str = "#0369A1", c3: str = "#0D7377") -> str:
    return f"""
  @page {{ size: A4; margin: 9.8mm 9.2mm 10.2mm 9.2mm; }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: 'Cambria', Georgia, serif;
    font-size: 9.0pt; line-height: 1.29; color: #1E293B; margin: 0; padding: 0;
  }}
  body.qp-doc {{
    font-size: 8.75pt; line-height: 1.22;
  }}
  body.qp-doc .exam-masthead {{ padding: 1px 4px 3px; margin-bottom: 3.8px; }}
  body.qp-doc .exam-org {{ font-size: 15.4pt; line-height: 1.12; }}
  body.qp-doc .exam-series {{ font-size: 9.8pt; margin-top: 1px; }}
  body.qp-doc .exam-paper {{ font-size: 9.3pt; }}
  body.qp-doc .exam-title {{ font-size: 10.0pt; margin: 1.5px 0 3px; }}
  body.qp-doc .exam-meta-bar {{ font-size: 8.2pt; padding-top: 2px; }}
  body.qp-doc .inst-wrap {{ padding: 3.4px 9px; margin-bottom: 4.2px; }}
  body.qp-doc .inst-hdr {{ font-size: 8.5pt; margin-bottom: 1.5px; }}
  body.qp-doc .inst-ol {{ font-size: 7.75pt; line-height: 1.20; }}
  body.qp-doc .inst-ol li {{ margin: 0.4px 0; }}
  body.qp-doc .qp-item {{ padding: 3.4px 8.0px; margin-bottom: 3.0px; }}
  body.qp-doc .qp-row-top {{ margin-bottom: 1.1px; }}
  body.qp-doc .qp-stem {{ font-size: 8.7pt; line-height: 1.22; }}
  body.qp-doc .opts-grid {{ font-size: 8.15pt; gap: 1.0px 10px; margin-top: 1.0px; }}
  body.qp-doc .opts-1row {{ font-size: 7.95pt; margin-top: 1.0px; }}
  body.qp-doc .opt-item {{ padding: 0.4px 3.0px; }}
  body.qp-doc .opt-e {{ font-size: 7.7pt; margin-top: 0.5px; padding-top: 0.5px; }}
  body.qp-doc .q-pyq-ref {{ font-size: 7.3pt; padding: 0.2px 5px; }}
  body.qp-doc pre.code-blk {{ font-size: 7.45pt; line-height: 1.12; padding: 2.2px 6px; margin: 1.8px 0 1.4px; }}

  /* --- head.pdf-Inspired Formal Examination Masthead (Question Paper) --- */
  .exam-masthead {{
    text-align: center; padding: 2px 4px 4px; margin-bottom: 5px;
    border-bottom: 2.2px solid {c1};
  }}
  .exam-org {{
    font-size: 16.2pt; font-weight: 800; letter-spacing: 0.7px;
    color: {c1}; line-height: 1.15; margin: 0;
  }}
  .exam-series {{
    font-size: 10.2pt; font-weight: 700; color: {c2};
    margin: 1.5px 0 0; line-height: 1.2;
  }}
  .exam-paper {{
    font-size: 9.6pt; font-weight: 700; color: #0F172A;
    margin: 1px 0 0; line-height: 1.2;
  }}
  .exam-title {{
    font-size: 10.4pt; font-weight: 800; color: {c3};
    margin: 2px 0 4px; line-height: 1.2;
  }}
  .exam-meta-bar {{
    display: flex; justify-content: space-between; align-items: center;
    font-size: 8.5pt; font-weight: 700; color: {c1};
    padding-top: 3px; border-top: 1px solid #CBD5E1;
  }}

  .inst-wrap {{
    background: #F8FAFC; border: 1px solid #CBD5E1; border-left: 3.5px solid {c1};
    border-radius: 5px; padding: 4.5px 10px 4.5px; margin-bottom: 5.5px;
  }}
  .inst-hdr {{
    font-size: 8.8pt; font-weight: 800; font-style: italic; color: {c1};
    text-decoration: underline; margin-bottom: 2.5px;
    display: flex; justify-content: space-between; align-items: center;
  }}
  .inst-badge {{
    font-style: normal; text-decoration: none; font-size: 6.9pt; font-weight: 700;
    color: {c2}; background: #E0F2FE; border: 1px solid #BAE6FD;
    padding: 0.5px 6px; border-radius: 99px;
  }}
  .inst-ol {{
    margin: 0; padding-left: 16px; font-size: 7.9pt; line-height: 1.26; color: #1E293B;
  }}
  .inst-ol li {{ margin: 0.8px 0; }}

  /* --- Answer PDF Masthead --- */
  .banner-ans {{
    background: linear-gradient(135deg, {c1} 0%, {c2} 55%, {c3} 100%);
    color: #FFFFFF; border-radius: 9px; padding: 8.5px 13px; margin-bottom: 6px;
    border-bottom: 3.5px solid #F59E0B;
  }}
  .banner-top {{
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.1pt; letter-spacing: 0.4px; color: #BAE6FD; font-weight: 700; margin-bottom: 3px;
  }}
  .banner-ans h1 {{ margin: 0; font-size: 13.8pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }}
  .banner-ans p {{ margin: 2.5px 0 0; font-size: 7.9pt; color: #E0F2FE; }}
  .pill {{
    background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.42);
    padding: 1.2px 8.5px; border-radius: 999px; font-size: 6.8pt; color: #FFFFFF; font-weight: 700; white-space: nowrap;
  }}

  .kpi-row {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin-bottom: 6px; }}
  .kpi {{
    background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid {c2};
    border-radius: 6px; padding: 4.5px 7px; text-align: center;
  }}
  .kpi.em {{ border-top-color: #059669; background: #ECFDF5; }}
  .kpi.am {{ border-top-color: #D97706; background: #FFFBEB; }}
  .kpi.vi {{ border-top-color: #7C3AED; background: #F5F3FF; }}
  .kpi-lbl {{ font-size: 6.7pt; font-weight: 700; color: #475569; text-transform: uppercase; }}
  .kpi-val {{ font-size: 9.8pt; font-weight: 700; color: {c1}; margin-top: 1px; }}

  .pb {{
    display: inline-block; padding: 0.9px 5.6px; border-radius: 99px;
    font-size: 6.1pt; font-weight: 800; letter-spacing: 0.25px; vertical-align: middle; white-space: nowrap;
  }}
  .pb-mimp {{ background: #059669; color: #FFFFFF; box-shadow: 0 0 4px rgba(16,185,129,0.55); }}
  .pb-imp  {{ background: #2563EB; color: #FFFFFF; box-shadow: 0 0 4px rgba(59,130,246,0.55); }}
  .pb-pyq  {{ background: #7C3AED; color: #FFFFFF; box-shadow: 0 0 4px rgba(139,92,246,0.55); }}
  .pb-stet {{ background: #0D9488; color: #FFFFFF; box-shadow: 0 0 4px rgba(13,148,136,0.55); }}
  .pb-freq {{ background: #4F46E5; color: #FFFFFF; box-shadow: 0 0 5px rgba(79,70,229,0.60); }}
  .q-pyq-ref {{
    display: inline-block;
    background: linear-gradient(135deg, #EFF6FF 0%, #ECFEFF 100%);
    color: #0F3A68; border: 1px solid #7DD3FC;
    padding: 0.4px 5.8px; border-radius: 4px; font-size: 7.45pt; font-weight: 700;
    margin-left: 4px; white-space: nowrap;
  }}
  .pb3-wrap {{ display: inline-flex; gap: 3px; justify-content: center; align-items: center; }}
  .pb3 {{ color: #FFFFFF; font-weight: 800; font-size: 5.5pt; padding: 0.9px 3.6px; border-radius: 3px; display: inline-block; }}
  .pb3-m {{ background: #059669; }}
  .pb3-i {{ background: #2563EB; }}
  .pb3-p {{ background: #7C3AED; }}

  .tag-qno   {{ background: {c1}; color: #FFFFFF; padding: 0.9px 6.5px; border-radius: 4px; font-size: 6.65pt; font-weight: 700; }}
  .tag-mark  {{ background: #F1F5F9; color: {c1}; border: 1px solid #CBD5E1; padding: 0.7px 6px; border-radius: 4px; font-size: 6.5pt; font-weight: 700; white-space: nowrap; }}
  .tag-topic {{ background: #E0F2FE; color: #0369A1; border: 1px solid #BAE6FD; padding: 0.7px 5.5px; border-radius: 4px; font-size: 6.6pt; font-weight: 700; }}
  .tag-src   {{ background: #F3E8FF; color: #6B21A8; border: 1px solid #D8B4FE; padding: 0.7px 5.5px; border-radius: 4px; font-size: 6.55pt; font-weight: 700; }}
  .tag-e     {{ background: #DCFCE7; color: #166534; border: 1px solid #86EFAC; padding: 0.7px 5.5px; border-radius: 4px; font-size: 6.55pt; font-weight: 700; }}
  .tag-m     {{ background: #DBEAFE; color: #1E40AF; border: 1px solid #93C5FD; padding: 0.7px 5.5px; border-radius: 4px; font-size: 6.55pt; font-weight: 700; }}
  .tag-t     {{ background: #FEE2E2; color: #991B1B; border: 1px solid #FCA5A5; padding: 0.7px 5.5px; border-radius: 4px; font-size: 6.55pt; font-weight: 700; }}

  .toc-card {{
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid {c1};
    border-radius: 7px; padding: 6.5px 10px; margin-bottom: 6px;
  }}
  .toc-card h2 {{ margin: 0 0 4px; font-size: 10.2pt; color: {c1}; }}
  .cov-box {{
    background: #F8FAFC; border: 1px solid #CBD5E1; border-left: 4px solid {c2};
    border-radius: 6px; padding: 5.5px 9px; margin-bottom: 6px; font-size: 8.0pt; line-height: 1.32;
  }}
  .cov-box h3 {{ margin: 0 0 3px; font-size: 9.5pt; color: {c1}; }}

  table {{ width: 100%; border-collapse: collapse; margin: 3px 0; font-size: 7.7pt; }}
  th {{
    background: {c1}; color: #FFFFFF; padding: 2.7px 4.5px;
    text-align: center !important; vertical-align: middle !important; border: 1px solid {c1}; font-weight: 700;
  }}
  td {{
    padding: 2.2px 4.5px; border: 1px solid #CBD5E1;
    text-align: center !important; vertical-align: middle !important;
  }}
  tr:nth-child(even) td {{ background: #F8FAFC; }}
  a.toc-lnk {{ color: #1D4ED8; text-decoration: none; font-weight: 700; }}

  .sec-banner {{
    background: linear-gradient(90deg, {c1} 0%, {c2} 72%, {c3} 100%);
    color: #FFFFFF; border-radius: 7px; padding: 4.8px 10.5px; margin: 6px 0 5px;
    display: flex; justify-content: space-between; align-items: center; gap: 12px;
    page-break-after: avoid; break-after: avoid;
  }}
  .sec-banner h2 {{ margin: 0; font-size: 10.2pt; color: #FFFFFF; }}
  .sec-sub {{ font-size: 6.95pt; color: #BAE6FD; font-weight: 700; text-align: right; flex-shrink: 0; }}

  /* --- Clean Examination Question Block (Question Paper, No IMP/MIMP labels) --- */
  .qp-item {{
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 3.5px solid {c1};
    border-radius: 5px; padding: 4.5px 8.5px; margin-bottom: 4.2px; break-inside: avoid;
  }}
  .qp-row-top {{
    display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; margin-bottom: 1.8px;
  }}
  .qp-stem {{ font-size: 8.9pt; font-weight: 700; color: #0F172A; line-height: 1.29; flex: 1; }}

  /* --- Detailed Answer Card --- */
  .q-card {{
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid {c2};
    border-radius: 6px; padding: 4.6px 8.5px; margin-bottom: 4.3px; break-inside: avoid;
  }}
  .q-card.is-mimp {{ border-left-color: #059669; }}
  .q-meta {{
    display: flex; flex-wrap: wrap; gap: 4px; align-items: center;
    border-bottom: 1px solid #E2E8F0; padding-bottom: 2.0px; margin-bottom: 2.3px;
  }}
  .q-stem {{ font-size: 8.55pt; font-weight: 700; color: #0F172A; margin-bottom: 2px; }}

  pre.code-blk {{
    font-family: 'Cambria', Georgia, serif !important; font-size: 7.65pt; line-height: 1.15;
    background: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1; border-left: 3.5px solid {c2};
    border-radius: 4px; padding: 2.8px 7px; margin: 2.4px 0 2.0px; white-space: pre-wrap; font-weight: 400;
  }}
  code {{
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2.4px; border-radius: 3px; font-size: 7.6pt;
  }}

  /* Options layouts: 1-row (short A-E), 2x2 + E (medium), 1-col (long) */
  .opts-1row {{
    display: flex; flex-wrap: nowrap; justify-content: space-between; align-items: baseline;
    gap: 5px; font-size: 8.05pt; color: #1E293B; margin-top: 1.5px;
  }}
  .opts-1row .opt-item {{ white-space: nowrap; padding: 0.6px 2.5px; border-radius: 3px; }}
  .opts-1row .opt-e {{
    grid-column: auto; border-top: none; margin-top: 0; padding-top: 0.6px;
    font-size: 7.6pt; color: #475569; font-style: italic; flex-shrink: 0;
  }}

  .opts-grid {{
    display: grid; grid-template-columns: 1fr 1fr; gap: 1.6px 12px;
    font-size: 8.3pt; color: #1E293B; margin-top: 1.5px;
  }}
  .opts-grid.opts-1col {{ grid-template-columns: 1fr; }}
  .opt-item {{ padding: 0.8px 3.5px; border-radius: 3px; }}
  .opt-e {{
    grid-column: 1 / -1; color: #475569; font-style: italic; font-size: 7.9pt;
    border-top: 1px dashed #E2E8F0; margin-top: 1.0px; padding-top: 1.0px;
  }}
  .opts-ans {{ font-size: 7.7pt; color: #475569; margin: 1.8px 0 2.2px; }}
  .opts-ans .opt-e {{ font-size: 7.45pt; }}
  .opt-ok {{ background: #ECFDF5; border: 1px solid #6EE7B7; color: #065F46; font-weight: 700; }}

  .ans-bar {{
    background: #F0FDF4; border-left: 3.5px solid #059669; border-radius: 4px;
    padding: 2.6px 7px; font-size: 8.05pt; color: #1E293B; margin-top: 2px;
  }}
  .ans-lbl {{ color: #047857; font-weight: 700; }}
  .note-rule {{
    background: #FFFBEB; border: 1px solid #FDE68A; border-left: 4px solid #D97706;
    border-radius: 5px; padding: 4.5px 9px; margin-bottom: 5px; font-size: 7.8pt; color: #78350F;
  }}
  .key-tbl {{ font-size: 7.55pt; line-height: 1.15; }}
  .key-tbl th {{ padding: 2.2px 4px; background: #065F46; border-color: #065F46; }}
  .key-tbl td {{ padding: 1.7px 4px; }}
  .key-ans {{ background: #ECFDF5 !important; color: #065F46; font-weight: 800; }}
  .pb-break {{ page-break-before: always; break-before: page; }}
"""


def _unescape_if_double(s: str) -> str:
    """Undo accidental pre-HTML escaping (&amp; etc.) without breaking literal Web entity tokens like &nbsp;."""
    t = str(s)
    if "&amp;" in t:
        t = t.replace("&amp;", "&")
    if "&lt;" in t or "&gt;" in t or "&quot;" in t:
        # Unescape HTML entities when clearly used around English/code text rather than raw HTML entity lesson
        if "&nbsp;" not in t:
            t = html.unescape(t)
    return t


def _inline_bt(raw_html_escaped: str) -> str:
    return re.sub(r"`([^`\n]+)`", r"<code>\1</code>", raw_html_escaped)


def _format_opts_grid(opts: list[str], correct_idx: int | None = None, compact_ans: bool = False) -> str:
    """
    Render 5 options (A)-(E):
      - Short options (each <= 14 plain chars and sum <= 38 chars): SINGLE HORIZONTAL ROW A-E.
      - Medium options (max <= 48 plain chars): 2x2 grid (A-D) + (E) row below.
      - Long options (max > 48 plain chars): 1-column stack (A-D) + (E) row below.
    """
    plain = [o.replace("`", "").strip() for o in opts]
    max_len = max(len(p) for p in plain)
    tot_len = sum(len(p) for p in plain)
    has_nl = any("\n" in p for p in plain)

    if not has_nl and max_len <= 14 and tot_len <= 38:
        cls = "opts-1row"
    elif max_len > 54:
        cls = "opts-grid opts-1col"
    else:
        cls = "opts-grid"
    if compact_ans:
        cls += " opts-ans"

    parts = []
    for oi, opt in enumerate(opts):
        ok_cls = " opt-ok" if (correct_idx is not None and oi == correct_idx) else ""
        parts.append(
            f"<div class='opt-item{ok_cls}'><b>({LETTERS[oi]})</b> {_inline_bt(html.escape(_unescape_if_double(opt)))}</div>"
        )
    parts.append(f"<div class='opt-item opt-e'><b>(E)</b> {OPTION_E_TEXT}</div>")
    return f"<div class='{cls}'>{''.join(parts)}</div>"


def _diff_badge(diff: str) -> str:
    d = (diff or "Easy").strip().lower()
    if d in ("hard", "tough"):
        lbl = "Tough" if d == "tough" else "Hard"
        return f"<span class='tag-t'>{lbl}</span>"
    if d == "moderate":
        return "<span class='tag-m'>Moderate</span>"
    return "<span class='tag-e'>Easy</span>"


def _pyq_badge(q: dict) -> str:
    if not q.get("pyq"):
        return ""
    origin = str(q.get("pyq_origin", "")).upper()
    src_u = str(q.get("src", "")).upper()
    rep_cnt = int(q.get("pyq_rep_cnt", 1) or 1)
    badges = []
    if origin == "BOTH":
        badges.append(pb("PYQ"))
        badges.append("<span class='pb pb-stet'>STET PYQ</span>")
    elif origin == "STET" or (not origin and "STET" in src_u):
        badges.append("<span class='pb pb-stet'>STET PYQ</span>")
    else:
        badges.append(pb("PYQ"))
    if rep_cnt >= 2:
        badges.append(f"<span class='pb pb-freq'>REPEATED ×{rep_cnt}</span>")
    return " " + " ".join(badges)


def _stem_pyq_tag(q: dict) -> str:
    """Unified cool-colored exam name & year bracketed highlight appended ONLY for TRE / STET PYQs."""
    if not q.get("pyq"):
        return ""
    lbl = str(q.get("pyq_exams") or "").strip()
    if not lbl:
        s = str(q.get("src", "")).split("•")[0].strip()
        su = s.upper()
        if "BPSC" not in su and "STET" not in su and "TRE " not in su:
            return ""
        if s == "BPSC TRE 1.0 & 2.0":
            lbl = "TRE 1.0 (2023) | TRE 2.0 (2023)"
        elif s in ("BPSC TRE 1.0", "BPSC TRE 2.0", "TRE 1.0", "TRE 2.0"):
            ex_short = re.sub(r"^BPSC\s+", "", s, flags=re.I)
            lbl = f"{ex_short} (2023)"
        elif s in ("BPSC TRE 3.0", "TRE 3.0"):
            lbl = "TRE 3.0 (2024)"
        else:
            lbl = s
    lu = lbl.upper()
    if "BPSC" not in lu and "STET" not in lu and "TRE " not in lu:
        return ""
    return f" <span class='q-pyq-ref'>[{html.escape(lbl)}]</span>"


def _stamp_top_right_qp(pg: pymupdf.Page, f_bld: pymupdf.Font, label: str) -> None:
    """Stamp clean non-priority badge (e.g. Q1–Q8) in top-right corner of Question PDF."""
    r = pg.rect
    lw = f_bld.text_length(label, fontsize=8.0)
    x = r.width - 26 - lw
    y = 15
    pg.draw_rect(pymupdf.Rect(x - 6, y - 9, r.width - 22, y + 3), color=(0.06, 0.23, 0.43), width=0.7, radius=0.25)
    tw = pymupdf.TextWriter(r)
    tw.append((x, y), label, font=f_bld, fontsize=8.0)
    tw.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)


def validate_all_tests(test_specs: list[dict], check_global: bool = True) -> None:
    """Verify 10 tests x 40 MCQs: zero duplicates inside any test; zero non-PYQ duplicates across tests."""
    assert len(test_specs) == 10, f"Expected 10 tests, got {len(test_specs)}"
    seen_non_pyq: dict[str, str] = {}
    total = 0
    for ts in test_specs:
        tname = ts["test_code"]
        qs = ts["questions"]
        assert len(qs) == 40, f"{tname}: expected 40 Qs, got {len(qs)}"
        seen_in_test: dict[str, int] = {}
        for qi, q in enumerate(qs, 1):
            total += 1
            stem = " ".join(str(q["q"]).split()).strip()
            code = " ".join(str(q.get("code", "")).split()).strip()
            assert len(stem) >= 8, f"{tname} Q{qi}: empty/short stem"
            norm = re.sub(r"\W+", "", (stem + "|" + code).lower())
            if norm in seen_in_test:
                raise AssertionError(f"Duplicate question inside {tname}: Q{seen_in_test[norm]} and Q{qi}: {stem[:70]}")
            seen_in_test[norm] = qi
            if check_global and not q.get("pyq"):
                if norm in seen_non_pyq:
                    raise AssertionError(f"Duplicate non-PYQ question between {seen_non_pyq[norm]} and {tname} Q{qi}: {stem[:70]}")
                seen_non_pyq[norm] = f"{tname} Q{qi}"

            opts = [" ".join(str(o).split()).strip() for o in q["opts"]]
            assert len(opts) == 4, f"{tname} Q{qi}: expected 4 opts, got {len(opts)}"
            for oi, o in enumerate(opts):
                assert o and not BAD_OPT_RE.match(o), f"{tname} Q{qi} opt{oi}: bad option {o!r}"
            assert len(set(o.lower() for o in opts)) == 4, f"{tname} Q{qi}: duplicate options {opts}"
            assert q["ans"] in (0, 1, 2, 3), f"{tname} Q{qi}: invalid ans={q['ans']}"
            expl = " ".join(str(q["exp"]).split()).strip()
            assert len(expl) >= 12, f"{tname} Q{qi}: short explanation"
    assert total == 400, f"Expected 400 total MCQs, got {total}"


def _render_to_pdf(
    full_html: str,
    out_pdf: str,
    hdr_str: str,
    ftr_str: str,
    doc_title: str,
    chapters_meta: list[tuple[int, str, str, str, str]],
    is_question: bool = False,
) -> tuple[int, int, int]:
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True)
    os.makedirs(TEMP_DIR, exist_ok=True)
    uid = uuid.uuid4().hex[:10]
    hp = os.path.join(TEMP_DIR, f"_ts_{uid}.html")
    rp = os.path.join(TEMP_DIR, f"_ts_{uid}_raw.pdf")
    ud = os.path.join(TEMP_DIR, f"_prof_{uid}")
    os.makedirs(ud, exist_ok=True)

    with open(hp, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = _find_chrome()
    try:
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
        sec_starts: list[tuple[int, int, str, str, str]] = []
        for cid, aid, title, prio, stamp_lbl in chapters_meta:
            if aid in named:
                pg1 = int(named[aid].get("page", 0)) + 1
            elif aid.startswith("q_"):
                q_target = aid.split("_", 1)[1]
                pg1 = 1
                pat = re.compile(rf"(?m)^Q{q_target}\.")
                for pno in range(tot):
                    if pat.search(doc[pno].get_text("text")):
                        pg1 = pno + 1
                        break
            else:
                pg1 = 1
            sec_starts.append((pg1, cid, title, prio, stamp_lbl))

        toc = [[1, doc_title, 1]]
        for pg1, _, title, _, _ in sec_starts:
            toc.append([2, title, pg1])
        doc.set_toc(toc)

        for pi, pg in enumerate(doc, 1):
            r = pg.rect
            pg.draw_line((26, 20), (r.width - 26, 20), color=(0.82, 0.86, 0.92), width=0.6)
            tw_h = pymupdf.TextWriter(r)
            tw_h.append((26, 15), hdr_str, font=f_reg, fontsize=7.5)
            tw_h.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)

            if is_question:
                q_on_pg = [int(m) for m in re.findall(r"(?m)^Q(\d+)\.", pg.get_text("text"))]
                qp_lbl = f"Q{min(q_on_pg)}–Q{max(q_on_pg)}" if q_on_pg else "CS-80"
                _stamp_top_right_qp(pg, f_bld, qp_lbl)
            else:
                starts_on_pi = [(stamp_lbl, sprio) for spg, _, _, sprio, stamp_lbl in sec_starts if spg == pi]
                if starts_on_pi:
                    ch_label, ch_prio = starts_on_pi[0]
                else:
                    ch_label, ch_prio = "CH 01", "MIMP"
                    for spg, _, _, sprio, stamp_lbl in sec_starts:
                        if spg < pi:
                            ch_label, ch_prio = stamp_lbl, sprio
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

        tmp_out = out_pdf + f".{uid}.tmp.pdf"
        doc.save(tmp_out, garbage=4, deflate=True)
        doc.close()
        os.replace(tmp_out, out_pdf)

        chk = pymupdf.open(out_pdf)
        res = (len(chk), len(chk[0].get_links()), len(chk.get_toc()))
        chk.close()
        return res
    finally:
        for p in (hp, rp):
            if os.path.exists(p):
                try:
                    os.remove(p)
                except OSError:
                    pass
        shutil.rmtree(ud, ignore_errors=True)


def render_test_pair(ts: dict, q_dir: str, a_dir: str, subj_cfg: dict | None = None) -> dict:
    """
    Render matched Question (`<test_code>.pdf`) and Answer (`A_<test_code>.pdf`) PDFs
    for ANY CS-80 subject. Backward-compatible if `subj_cfg` is omitted.
    """
    cfg = subj_cfg or {
        "sid": 1,
        "folder_name": "1.Prog_and_OOP",
        "short_tag": "1. PROG & OOP",
        "subject_line": "Programming & Object-Oriented Programming",
        "test_label": "Programming & OOP Topic-Wise Test",
        "syllabus_summary": (
            "Covers official <b>BPSC TRE 4.0 (CS-80)</b> Unit 1 competencies under the revised <b>5-Option (A–E)</b> pattern: "
            "<b>Programming Fundamentals</b>, <b>C &amp; Pointers</b>, <b>C++ &amp; OOP</b>, <b>Java Core</b>, and <b>Python</b>."
        ),
    }
    sid_no = int(cfg.get("sid", 1))
    c1, c2, c3 = cfg.get("theme") or SUBJECT_THEMES.get(sid_no, ("#0F294A", "#0369A1", "#0D7377"))
    css = build_test_css(c1, c2, c3)

    code = ts["test_code"]
    tier = ts["tier"]
    tier_u = tier.upper()
    sections = ts["sections"]  # [(sid, title, prio)]
    qs = ts["questions"]

    short_tag = cfg["short_tag"]
    folder_lbl = cfg["folder_name"]
    subj_line = cfg["subject_line"]
    test_lbl = cfg["test_label"]

    e_cnt = sum(1 for q in qs if q["diff"].lower() == "easy")
    m_cnt = sum(1 for q in qs if q["diff"].lower() == "moderate")
    h_cnt = sum(1 for q in qs if q["diff"].lower() in ("tough", "hard"))
    h_lbl = "H" if tier.lower() == "hard" else "T"
    mimp_cnt = sum(1 for q in qs if q["prio"] == "MIMP")
    bpsc_cnt = sum(1 for q in qs if q.get("pyq") and (q.get("pyq_origin") in ("BPSC", "BOTH") or "BPSC" in str(q.get("src", "")).upper()))
    stet_cnt = sum(1 for q in qs if q.get("pyq") and (q.get("pyq_origin") in ("STET", "BOTH") or "STET" in str(q.get("src", "")).upper()))
    pyq_tot_cnt = sum(1 for q in qs if q.get("pyq"))

    ordered_qs: list[tuple[int, dict]] = []
    by_sec: dict[int, list[tuple[int, dict]]] = {sid: [] for sid, _, _ in sections}
    for q in qs:
        by_sec[q["sec"]].append((0, q))
    q_num = 1
    for sid, _, _ in sections:
        new_lst = []
        for _, q in by_sec[sid]:
            new_lst.append((q_num, q))
            ordered_qs.append((q_num, q))
            q_num += 1
        by_sec[sid] = new_lst

    # ---------- 1. QUESTION PAPER PDF ----------
    q_cards_html = []
    for qn, q in ordered_qs:
        clean_stem = _inline_bt(html.escape(_unescape_if_double(" ".join(q["q"].splitlines()).strip())))
        pyq_stem_pill = _stem_pyq_tag(q)
        code_blk = q.get("code", "").strip()
        code_html = f"<pre class='code-blk'>{html.escape(code_blk.strip(chr(10)))}</pre>" if code_blk else ""
        opts_html = _format_opts_grid(q["opts"])
        anchor_id = f"id='q_{qn}'" if qn in (1, 11, 21, 31) else ""
        q_cards_html.append(
            f"<div {anchor_id} class='qp-item'>"
            f"<div class='qp-row-top'>"
            f"<div class='qp-stem'><b>Q{qn}.</b> {clean_stem}{pyq_stem_pill}</div>"
            f"<span class='tag-mark'>1 Mark</span>"
            f"</div>"
            f"{code_html}"
            f"{opts_html}"
            f"</div>"
        )

    chapters_q = [
        (1, "q_1", "Questions Q1–Q10", "", "Q1–Q10"),
        (2, "q_11", "Questions Q11–Q20", "", "Q11–Q20"),
        (3, "q_21", "Questions Q21–Q30", "", "Q21–Q30"),
        (4, "q_31", "Questions Q31–Q40", "", "Q31–Q40"),
    ]

    q_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body class="qp-doc">
  <div class="exam-masthead">
    <div class="exam-org">BPSC TRE 4.0 (CS-80)</div>
    <div class="exam-series">TOPIC-WISE PRACTICE TEST • {html.escape(short_tag)}</div>
    <div class="exam-paper">Subject: Computer Science (Part III) — {html.escape(subj_line)}</div>
    <div class="exam-title">{html.escape(code)} — {html.escape(test_lbl)}</div>
    <div class="exam-meta-bar">
      <span>Questions: 40 MCQs (Options A–E)</span>
      <span>Time Allowed: 40 Minutes</span>
      <span>Maximum Marks: 40</span>
    </div>
  </div>

  <div class="inst-wrap">
    <div class="inst-hdr">
      <span>Instructions:</span>
    </div>
    <ol class="inst-ol">
      <li>This question paper contains <b>40 Multiple Choice Questions</b> (<b>Q1</b> to <b>Q40</b>) carrying <b>1 mark</b> each (<b>Maximum Marks: 40</b>; <b>Time Allowed: 40 Minutes</b>).</li>
      <li>Each question has <b>five options (A), (B), (C), (D), and (E)</b>. Select the single most appropriate answer from <b>(A)–(D)</b>; Option <b>(E)</b> denotes <i>Question Not Attempted</i>.</li>
      <li><b>Marking &amp; Negative Marking Rule:</b> Correct answer = <b>+1 mark</b>; incorrect answer (A–D) = <b>-1/3 mark</b>; darkened Option <b>(E)</b> = <b>0 marks</b> (no penalty); leaving all options blank = <b>-1/3 mark</b> deduction. Attempt all questions carefully within the allotted time.</li>
      <li><b>OMR Response &amp; Exam Discipline:</b> Darken <b>only one bubble</b> cleanly per question (multiple responses count as incorrect). Perform rough work on designated space and pay extra attention to bracketed previous-year exam references (e.g., <code>[TRE 1.0 (2023)]</code>, <code>[STET (2024, 25)]</code>) for focused revision.</li>
    </ol>
  </div>

  {''.join(q_cards_html)}
</body></html>"""

    q_pdf = os.path.join(q_dir, f"{code}.pdf")
    q_res = _render_to_pdf(
        q_html, q_pdf,
        f"BPSC TRE 4.0 (CS-80)  |  {subj_line}  |  {code} (Question Paper)",
        f"BPSC TRE 4.0 • {folder_lbl} • Question Paper ({code}) | Rajkumar Sharma",
        f"{code} — {test_lbl} (40 MCQs)",
        chapters_q,
        is_question=True,
    )

    # ---------- 2. ANSWER PDF ----------
    sec_topic_summaries = []
    toc_rows_a = [
        f"<tr><td><b>1</b></td><td style='text-align:left !important'><a class='toc-lnk' href='#sec_cov'>Syllabus Coverage &amp; Topic Distribution</a></td><td><b>5 Sections (40 Qs)</b></td><td>{pcluster()}</td></tr>",
        f"<tr><td><b>2</b></td><td style='text-align:left !important'><a class='toc-lnk' href='#sec_key'>Complete Quick Answer Key Table (Q1–Q40)</a></td><td><b>40 Keys / 40 Marks</b></td><td>{pcluster()}</td></tr>",
    ]
    chapters_a = [
        (1, "sec_cov", "CH 01. Syllabus Coverage & Topic Distribution", "MIMP", "CH 01"),
        (2, "sec_key", "CH 02. Complete Answer Key (Q1–Q40)", "MIMP", "CH 02"),
    ]

    for sid, stitle, sprio in sections:
        sub = by_sec[sid]
        q_start, q_end = sub[0][0], sub[-1][0]
        uniq_topics = []
        for _, qq in sub:
            tp = qq["topic"].replace("`", "")
            if tp not in uniq_topics:
                uniq_topics.append(tp)
        topic_preview = ", ".join(uniq_topics[:5]) + (f" (+{len(uniq_topics) - 5} more)" if len(uniq_topics) > 5 else "")
        sec_mimp = sum(1 for _, qq in sub if qq["prio"] == "MIMP")
        sec_topic_summaries.append(
            f"<tr>"
            f"<td><b>Sec {sid}</b></td>"
            f"<td style='text-align:left !important'><b>{html.escape(stitle)}</b></td>"
            f"<td style='text-align:left !important;font-size:7.0pt'>{html.escape(topic_preview)}</td>"
            f"<td><b>Q{q_start}–Q{q_end}</b> ({len(sub)})</td>"
            f"<td>{sec_mimp} MIMP / {len(sub) - sec_mimp} IMP</td>"
            f"<td>{pcluster() if sprio == 'MIMP' else pb('IMP') + ' ' + pb('PYQ')}</td>"
            f"</tr>"
        )
        aid = f"asec_{sid}"
        ch_num = sid + 2
        chapters_a.append((ch_num, aid, f"CH {ch_num:02d}. {stitle} — Explanations", sprio, f"CH {ch_num:02d}"))
        toc_rows_a.append(
            f"<tr><td><b>{ch_num}</b></td>"
            f"<td style='text-align:left !important'><a class='toc-lnk' href='#{aid}'>CH {ch_num:02d}: {html.escape(stitle)} — Explanations</a></td>"
            f"<td><b>Q{q_start}–Q{q_end}</b> ({len(sub)} Qs)</td>"
            f"<td>{pcluster() if sprio == 'MIMP' else pb('IMP') + ' ' + pb('PYQ')}</td></tr>"
        )

    key_rows_l = []
    for i in range(20):
        q1, d1 = ordered_qs[i]
        q2, d2 = ordered_qs[i + 20]
        l1 = LETTERS[d1["ans"]]
        l2 = LETTERS[d2["ans"]]
        key_rows_l.append(
            f"<tr>"
            f"<td><b>Q{q1}</b></td><td class='key-ans'>({l1})</td><td style='text-align:left !important;font-size:6.9pt'>{html.escape(d1['topic'].replace('`', ''))}</td><td>{pb(d1['prio'])}</td>"
            f"<td style='border-left:2px solid {c1}'><b>Q{q2}</b></td><td class='key-ans'>({l2})</td><td style='text-align:left !important;font-size:6.9pt'>{html.escape(d2['topic'].replace('`', ''))}</td><td>{pb(d2['prio'])}</td>"
            f"</tr>"
        )

    a_sec_html = []
    for sid, stitle, sprio in sections:
        sub = by_sec[sid]
        ch_num = sid + 2
        a_sec_html.append(
            f"<div id='asec_{sid}' class='sec-banner'>"
            f"<h2>CH {ch_num:02d}. {html.escape(stitle)} — Explanations</h2>"
            f"<span class='sec-sub'>{len(sub)} Explanations • {sprio}</span>"
            f"</div>"
        )
        for qn, q in sub:
            prio = q["prio"]
            cls_card = "q-card is-mimp" if prio == "MIMP" else "q-card"
            pyq_tag = _pyq_badge(q)
            src_lbl = html.escape(q.get("src", "NCERT / GeeksforGeeks"))
            ans_i = q["ans"]
            ans_ltr = LETTERS[ans_i]
            ans_txt = _inline_bt(html.escape(_unescape_if_double(q["opts"][ans_i])))
            exp_txt = _inline_bt(html.escape(_unescape_if_double(q["exp"])))
            short_stem = _inline_bt(html.escape(_unescape_if_double(" ".join(q["q"].splitlines()).strip())))
            pyq_stem_pill = _stem_pyq_tag(q)
            code_part = f"<pre class='code-blk'>{html.escape(q['code'].strip(chr(10)))}</pre>" if q.get("code", "").strip() else ""
            opts_match_html = _format_opts_grid(q["opts"], correct_idx=ans_i, compact_ans=True)
            a_sec_html.append(
                f"<div class='{cls_card}'>"
                f"<div class='q-meta'>"
                f"{pb(prio)}{pyq_tag}"
                f"<span class='tag-qno'>A_{code} • Q{qn}</span>"
                f"<span class='tag-topic'>{html.escape(q['topic'].replace('`', ''))}</span>"
                f"{_diff_badge(q['diff'])}"
                f"<span class='tag-src'>{src_lbl}</span>"
                f"</div>"
                f"<div class='q-stem'><b>Q{qn}.</b> {short_stem}{pyq_stem_pill}{code_part}</div>"
                f"{opts_match_html}"
                f"<div class='ans-bar'><span class='ans-lbl'>Correct Answer: ({ans_ltr}) {ans_txt}</span> — {exp_txt}</div>"
                f"</div>"
            )

    a_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
  <div class="banner-ans">
    <div class="banner-top">
      <span>BPSC TRE 4.0 (CS-80) • ANSWER KEY &amp; SOLUTIONS • {html.escape(short_tag)}</span>
      <span class="pill">MATCHES {html.escape(code)} • 40 SOLUTIONS • TOPIC-WISE</span>
    </div>
    <h1>A_{html.escape(code)} — Complete Answer Key &amp; Detailed Explanations</h1>
    <p>Exact Matching Numbering (Q1–Q40) &amp; Options (A–E) for {html.escape(code)}: Syllabus Coverage, Topic Distribution, Navigation, Key &amp; Solutions</p>
  </div>

  <div class="kpi-row">
    <div class="kpi em"><div class="kpi-lbl">Verified Keys (A–E)</div><div class="k-val">40 / 40 Keys (40 Marks)</div></div>
    <div class="kpi"><div class="kpi-lbl">Matching Question Paper</div><div class="k-val">Question/{html.escape(code)}.pdf</div></div>
    <div class="kpi am"><div class="kpi-lbl">PYQ Blend (BPSC / STET)</div><div class="k-val">{pyq_tot_cnt} PYQs ({bpsc_cnt}B · {stet_cnt}S)</div></div>
    <div class="kpi vi"><div class="kpi-lbl">Priority Breakdown</div><div class="k-val">{mimp_cnt} MIMP / {40-mimp_cnt} IMP</div></div>
  </div>

  <div class="toc-card">
    <h2>Clickable Navigation Index</h2>
    <table>
      <tr><th style="width:6%">#</th><th style="width:54%">Answer Book Section (Click to Jump)</th><th style="width:20%">Coverage</th><th style="width:20%">Priority</th></tr>
      {''.join(toc_rows_a)}
    </table>
  </div>

  <div id="sec_cov" class="sec-banner">
    <h2>CH 01. Syllabus Coverage &amp; Topic Distribution</h2>
    <span class="sec-sub">CS-80 Subject {sid_no:02d}: {html.escape(subj_line)} • 40 Marks</span>
  </div>
  <div class="cov-box">
    <h3>Syllabus Coverage ({html.escape(code)} — {html.escape(subj_line)})</h3>
    {cfg['syllabus_summary']} Every question implements the five-option <b>(A–E)</b> pattern with Option <b>(E) Question Not Attempted</b> (Balance: E:{e_cnt}, M:{m_cnt}, {h_lbl}:{h_cnt}).
  </div>
  <table>
    <tr>
      <th style="width:8%">Sec</th>
      <th style="width:25%">Syllabus Unit</th>
      <th style="width:31%">Topics Covered in {html.escape(code)}</th>
      <th style="width:12%">Questions</th>
      <th style="width:12%">Mix</th>
      <th style="width:12%">Priority</th>
    </tr>
    {''.join(sec_topic_summaries)}
    <tr style="background:#EEF2FF;font-weight:800">
      <td colspan="3" style="text-align:right !important;padding-right:8px">TOTAL SYLLABUS WEIGHTAGE:</td>
      <td>40 Qs (40 Marks)</td>
      <td>{mimp_cnt} MIMP / {40-mimp_cnt} IMP</td>
      <td>{pcluster()}</td>
    </tr>
  </table>

  <div class="pb-break"></div>
  <div id="sec_key" class="sec-banner" style="background:linear-gradient(90deg,#064E3B 0%,#059669 100%)">
    <h2>CH 02. Complete Quick Answer Key Table (Q1–Q40)</h2>
    <span class="sec-sub">Revised BPSC TRE 4.0 • Option (E) = Not Attempted (0 Marks)</span>
  </div>
  <div class="note-rule">
    <b>BPSC TRE 4.0 Scoring Key Note:</b> Correct Option <b>(A–D) = +1 Mark</b> &nbsp;|&nbsp; Wrong Option <b>(A–D) = -1/3 Mark</b> &nbsp;|&nbsp; Option <b>(E) Question Not Attempted = 0 Marks</b> &nbsp;|&nbsp; Leaving all A–E blank = <b>-1/3 Mark</b>. All valid keys in this test map within <b>(A)–(D)</b>.
  </div>
  <table class="key-tbl">
    <tr>
      <th style="width:6%">Q#</th><th style="width:6%">Key</th><th style="width:28%">Topic</th><th style="width:10%">Prio</th>
      <th style="width:6%;border-left:2px solid #FFFFFF">Q#</th><th style="width:6%">Key</th><th style="width:28%">Topic</th><th style="width:10%">Prio</th>
    </tr>
    {''.join(key_rows_l)}
  </table>

  <div class="pb-break"></div>
  {''.join(a_sec_html)}
</body></html>"""

    a_pdf = os.path.join(a_dir, f"A_{code}.pdf")
    a_res = _render_to_pdf(
        a_html, a_pdf,
        f"BPSC TRE 4.0 (CS-80)  |  {subj_line}  |  A_{code} (Answer Key & Solutions)",
        f"BPSC TRE 4.0 • {folder_lbl} • Answer Key & Solutions (A_{code}) | Rajkumar Sharma",
        f"A_{code} Answer Key & Detailed Explanations (40 Solutions)",
        chapters_a,
        is_question=False,
    )

    return {"code": code, "q": q_res, "a": a_res}


def render_all_tests(
    test_specs: list[dict],
    q_dir: str,
    a_dir: str,
    max_workers: int = 3,
    subj_cfg: dict | None = None,
) -> list[dict]:
    validate_all_tests(test_specs)
    os.makedirs(q_dir, exist_ok=True)
    os.makedirs(a_dir, exist_ok=True)
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        return list(pool.map(lambda ts: render_test_pair(ts, q_dir, a_dir, subj_cfg=subj_cfg), test_specs))
