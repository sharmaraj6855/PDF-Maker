"""
Unified Engine for BPSC TRE 4.0 Part II (General Studies-40) Practice Model Papers.
Builds complete 40-question exam papers organized topic-wise into 7 Sections (A..G):
  - Page 1: Clickable Exam Dashboard, Section Weightage Matrix, Instructions & Jump Links
  - Part I (Pages 2..K): 40 MCQs (5 options A..E) organized by Section A..G WITHOUT answers
  - Part II (Fresh Page..End): Quick 40-Q Answer Key Matrix + Detailed Step-by-Step Explanations
Enforces BPSC TRE 4.0 Standard:
  - Exclusive Cambria typography, centered tables, MIMP (#059669)/IMP (#2563EB)/PYQ (#7C3AED) glow badges
  - Transparent top-right headers (PORTAL • MIMP, SEC X • PRIO, ANS KEY • PYQ)
  - Nested 3-level PDF bookmarks + LINK_GOTO internal links + Rajkumar Sharma footer
"""
from __future__ import annotations

import html
import os
import re
import subprocess
from pathlib import Path

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PART1_ROOT = os.path.join(ROOT, "BPSC TRE 4.0", "Part I (Language Qualifying -30)")
PART2_ROOT = os.path.join(ROOT, "BPSC TRE 4.0", "Part II (General Studies-40)")
MODEL_PAPER_ROOT = os.path.join(ROOT, "BPSC TRE 4.0", "Part III (Computer Science-80)", "Model_Paper")
TEMP_DIR = os.path.join(ROOT, "temp", "gs_model_papers")
CAMBRIA_REG = r"C:\Windows\Fonts\cambria.ttc"
CAMBRIA_BLD = r"C:\Windows\Fonts\cambriab.ttf"

import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_cheat_engine import _find_chrome, _stamp_top_right, _uri, pb, pcluster

LETTERS = ["A", "B", "C", "D", "E"]


def _fmt(s: str) -> str:
    """Safely format clean inline expressions without backticks."""
    return s.replace("`", "")


MP_CSS = """
  @page { size: A4; margin: 12.2mm 10.5mm 12.5mm 10.5mm; }
  * { box-sizing: border-box; }
  body {
    font-family: 'Cambria', 'Nirmala UI', Georgia, serif;
    font-size: 9.2pt; line-height: 1.34; color: #1E293B; margin: 0; padding: 0;
  }

  .banner {
    background: linear-gradient(135deg, #0F294A 0%, #0369A1 58%, #0D7377 100%);
    color: #FFFFFF; border-radius: 9px; padding: 10px 15px; margin-bottom: 7px;
    border-bottom: 3.5px solid #F59E0B;
  }
  .banner-top {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 7.3pt; letter-spacing: 0.35px; color: #BAE6FD; font-weight: 700; margin-bottom: 3px;
  }
  .banner h1 { margin: 0; font-size: 14.8pt; color: #FFFFFF; line-height: 1.15; font-weight: 700; }
  .banner p { margin: 3px 0 0; font-size: 8.2pt; color: #E0F2FE; }
  .pill {
    background: rgba(255,255,255,0.18); border: 1px solid rgba(255,255,255,0.42);
    padding: 1.5px 9px; border-radius: 999px; font-size: 6.95pt; color: #FFFFFF; font-weight: 700; white-space: nowrap;
  }

  .kpi-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; margin-bottom: 7px; }
  .kpi {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0369A1;
    border-radius: 6px; padding: 5.5px 8px; text-align: center;
  }
  .kpi.em { border-top-color: #059669; background: #ECFDF5; }
  .kpi.vi { border-top-color: #7C3AED; background: #F5F3FF; }
  .kpi.am { border-top-color: #D97706; background: #FFFBEB; }
  .kpi-lbl { font-size: 7.0pt; font-weight: 700; color: #475569; text-transform: uppercase; }
  .kpi-val { font-size: 10.6pt; font-weight: 700; color: #0F294A; margin-top: 1px; }

  .pb {
    display: inline-block; padding: 1px 5.8px; border-radius: 99px;
    font-size: 6.35pt; font-weight: 800; letter-spacing: 0.25px; vertical-align: middle; white-space: nowrap;
  }
  .pb-mimp { background: #059669; color: #FFFFFF; box-shadow: 0 0 4px rgba(16,185,129,0.55); }
  .pb-imp  { background: #2563EB; color: #FFFFFF; box-shadow: 0 0 4px rgba(59,130,246,0.55); }
  .pb-pyq  { background: #7C3AED; color: #FFFFFF; box-shadow: 0 0 4px rgba(139,92,246,0.55); }
  .tbadge  { background: #E0F2FE; color: #0369A1; border: 1px solid #BAE6FD; padding: 0.5px 5px; border-radius: 3px; font-size: 6.6pt; font-weight: 700; }
  .tag-exp { background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; padding: 0.5px 5px; border-radius: 3px; font-size: 6.6pt; font-weight: 700; }

  .pb3-wrap { display: inline-flex; gap: 3px; justify-content: center; align-items: center; }
  .pb3 { color: #FFFFFF; font-weight: 800; font-size: 5.5pt; padding: 1px 3.8px; border-radius: 3px; display: inline-block; }
  .pb3-m { background: #059669; } .pb3-i { background: #2563EB; } .pb3-p { background: #7C3AED; }

  .portal-card {
    background: #FFFFFF; border: 1px solid #CBD5E1; border-left: 4px solid #0F294A;
    border-radius: 7px; padding: 7px 10px; margin-bottom: 7px; break-inside: avoid;
  }
  .portal-card h2 { margin: 0 0 4px; font-size: 10.2pt; color: #0F294A; }

  .info-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; margin-bottom: 7px; }
  .info-box {
    background: #F8FAFC; border: 1px solid #CBD5E1; border-top: 3px solid #0D7377;
    border-radius: 6px; padding: 6px 9px; font-size: 8.3pt;
  }
  .info-box.amb { background: #FFFBEB; border-color: #FDE68A; border-top-color: #D97706; }
  .info-box h3 { margin: 0 0 3px; font-size: 9.0pt; color: #0F294A; border-bottom: 1px solid #E2E8F0; padding-bottom: 2px; }
  .info-box ul { margin: 2px 0 0 15px; padding: 0; }
  .info-box li { margin-bottom: 2px; }

  .jump-bar {
    background: #EFF6FF; border: 1px solid #BFDBFE; border-left: 4px solid #1D4ED8;
    border-radius: 6px; padding: 5.5px 9px; font-size: 8.2pt; display: flex; flex-wrap: wrap; gap: 5px 8px; align-items: center;
  }
  .jump-bar a {
    color: #1D4ED8; text-decoration: none; font-weight: 700; background: #FFFFFF;
    border: 1px solid #93C5FD; border-radius: 4px; padding: 1.5px 6px; font-size: 7.6pt;
  }

  table { width: 100%; border-collapse: collapse; margin: 4px 0; font-size: 8.15pt; break-inside: avoid; }
  th { background: #0F294A; color: #FFFFFF; padding: 3.5px 5px; text-align: center !important; vertical-align: middle !important; border: 1px solid #0F294A; font-weight: 700; }
  td { padding: 3.2px 5px; border: 1px solid #CBD5E1; text-align: center !important; vertical-align: middle !important; }
  tr:nth-child(even) td { background: #F8FAFC; }
  td a { color: #1D4ED8; font-weight: 700; text-decoration: none; }

  .sec-hdr {
    background: linear-gradient(90deg, #0F294A 0%, #0369A1 72%, #0D7377 100%);
    color: #FFFFFF; border-radius: 6px; padding: 4.5px 10px; margin: 5px 0 4px;
    border-bottom: 2.5px solid #F59E0B; display: flex; justify-content: space-between; align-items: center;
    break-after: avoid;
  }
  .sec-hdr h2 { margin: 0; font-size: 10.3pt; color: #FFFFFF; font-weight: 700; }
  .sec-hdr .sec-meta { font-size: 7.2pt; color: #E0F2FE; font-weight: 700; }

  .ans-banner {
    background: linear-gradient(135deg, #064E3B 0%, #047857 58%, #0F766E 100%);
    color: #FFFFFF; border-radius: 8px; padding: 7.5px 13px; margin-bottom: 6px;
    border-bottom: 3.5px solid #F59E0B; break-after: avoid;
  }
  .ans-banner h1 { margin: 0; font-size: 12.2pt; color: #FFFFFF; white-space: nowrap; }
  .ans-banner p { margin: 2px 0 0; font-size: 7.9pt; color: #D1FAE5; }

  .q-2col { column-count: 2; column-gap: 9px; }
  .q-card {
    border: 1px solid #CBD5E1; border-left: 3.5px solid #0369A1; border-radius: 5.5px;
    padding: 5.0px 7.5px; margin-bottom: 5.0px; break-inside: avoid; background: #FFFFFF;
    font-size: 8.35pt; line-height: 1.28;
  }
  .q-card.q-pyq {
    background: #F5F3FF; border: 1px solid #C4B5FD; border-left: 4.2px solid #7C3AED;
  }
  .pyq-ref {
    display: inline-block; background: #E0E7FF; color: #3730A3; border: 1px solid #A5B4FC;
    border-radius: 4px; padding: 0.4px 5px; font-size: 7.2pt; font-weight: 800; margin-left: 4px;
    white-space: nowrap; vertical-align: baseline;
  }
  .q-top { display: flex; justify-content: space-between; align-items: center; gap: 4px; margin-bottom: 2.5px; }
  .q-stem { font-weight: 700; color: #0F172A; margin-bottom: 3px; }
  .q-opts { color: #1E293B; font-size: 8.05pt; line-height: 1.32; }
  .opt-row { margin-bottom: 1.2px; }

  .exp-card {
    border: 1px solid #A7F3D0; border-left: 3.5px solid #059669; border-radius: 5.5px;
    padding: 3.6px 7.0px; margin-bottom: 3.6px; break-inside: avoid; background: #F0FDF4;
    font-size: 7.85pt; line-height: 1.23;
  }
  .exp-head { font-weight: 700; color: #065F46; margin-bottom: 1.5px; }
  .exp-body { color: #1E293B; }

  .key-pill {
    display: inline-block; background: #059669; color: #FFFFFF; font-weight: 800;
    padding: 0.5px 6px; border-radius: 4px; font-size: 7.7pt;
  }
  .expr {
    font-family: 'Cambria', Georgia, serif !important; font-weight: 700; color: #9F1239;
    background: #EFF6FF; border: 1px solid #DBEAFE; padding: 0 2.5px; border-radius: 3px; font-size: 7.8pt;
  }
  .pass-box {
    background: #EFF6FF; border: 1px solid #BFDBFE; border-left: 4px solid #1D4ED8;
    border-radius: 6px; padding: 6px 10px; margin: 4px 0 6px; font-size: 8.3pt; line-height: 1.38;
    color: #0F172A; break-inside: avoid;
  }
  .pb-break { page-break-before: always; break-before: page; }
"""


def render_model_paper_pdf(paper_spec: dict) -> dict:
    """
    paper_spec = {
      'paper_no': 1,
      'out_name': 'Model_Paper_01.pdf',
      'title': 'BPSC TRE 4.0 Part II — Model Practice Paper 01',
      'subtitle': 'Full-Length 40-Question Diagnostic Test: Math, Science, INM, Geography, Polity, Reasoning & Bihar/Current GK',
      'theme_focus': 'Core NCERT/SCERT Syllabus Foundations & Verified Pattern Traps',
      'sections': [
        {
          'code': 'A',
          'name': 'Elementary Mathematics & Quantitative Aptitude',
          'short': 'Sec A: Math (Q1-8)',
          'prio': 'MIMP',
          'focus': 'Number System, Percentage, Profit/Loss, Work, Algebra, Mensuration',
          'questions': [
            (q_no, prio, topic, stem, [optA, optB, optC, 'More than one of the above', 'None of the above'], ans_idx, explanation),
            ...
          ]
        }, ...
      ]
    }
    """
    os.makedirs(TEMP_DIR, exist_ok=True)
    out_dir = paper_spec.get("out_dir") or os.path.join(MODEL_PAPER_ROOT, "Part II")
    os.makedirs(out_dir, exist_ok=True)
    pno = paper_spec["paper_no"]
    out_pdf = os.path.join(out_dir, paper_spec["out_name"])
    num_qs = paper_spec.get("num_qs", 40)
    part_tag = paper_spec.get("part_tag", "Part II")

    # Inject verified BPSC TRE 1.0-3.0 PYQs cleanly into matching sections
    try:
        from model_paper_pyq_data import PYQ_INJECT
    except Exception:
        PYQ_INJECT = {}

    inj_key = ("Part III CS" if part_tag.startswith("Part III") else part_tag, pno)
    inj_list = PYQ_INJECT.get(inj_key, [])
    cs_dom_to_sec = {"PROG": "A", "DSA": "B", "OS": "C", "CN": "D", "DBMS": "E", "SQL": "E", "DL": "F", "COA": "F", "MISC": "H"}
    sec_by_code = {s["code"]: list(s["questions"]) for s in paper_spec["sections"]}
    used_slots = {code: set() for code in sec_by_code}

    for dom, pitem in inj_list:
        target_code = cs_dom_to_sec.get(dom, dom)
        if target_code not in sec_by_code:
            continue
        qlist = sec_by_code[target_code]
        # Pick the first unused non-PYQ slot in target_code (preferring last or non-passage slot)
        chosen = None
        for idx in range(len(qlist)):
            if idx not in used_slots[target_code]:
                chosen = idx
                break
        if chosen is not None:
            used_slots[target_code].add(chosen)
            old_qn, old_prio, old_topic, _st, _op, _ai, _ex = qlist[chosen][:7]
            qlist[chosen] = (
                old_qn,
                "IMP" if old_prio != "MIMP" else "MIMP",
                old_topic,
                pitem["stem"],
                pitem["opts"],
                pitem["ans_idx"],
                pitem["expl"],
                pitem["label"],
            )
    footer_subject = paper_spec.get("footer_subject", f"Part II Model Paper {pno:02d}")
    banner_top_left = paper_spec.get(
        "banner_top_left",
        f"BPSC TRE 4.0 (PART II • GENERAL STUDIES — 40 MARKS)  |  PRACTICE MODEL PAPER {pno:02d}",
    )
    banner_pill = paper_spec.get("banner_pill", "40 QUESTIONS • 40 MARKS • 45 MINUTES")
    pass_label = paper_spec.get("pass_label", "Reading Passage")

    all_qs = []
    sec_rows_html = []
    jump_links_html = []
    part1_blocks = []
    part2_blocks = []

    for s in paper_spec["sections"]:
        qs = sec_by_code.get(s["code"], s["questions"])
        q_start, q_end = qs[0][0], qs[-1][0]
        cnt = len(qs)
        all_qs.extend([(s["code"], s["name"], q) for q in qs])
        sec_id = f"sec_{s['code']}"
        ans_sec_id = f"ans_{s['code']}"

        sec_rows_html.append(
            f"<tr>"
            f"<td><b>Section {s['code']}</b></td>"
            f"<td><a href='#{sec_id}'>{html.escape(s['name'])}</a></td>"
            f"<td>Q{q_start} – Q{q_end} ({cnt} Qs)</td>"
            f"<td>{cnt} Marks</td>"
            f"<td>{html.escape(s['focus'])}</td>"
            f"<td>{pcluster()}</td>"
            f"</tr>"
        )
        jump_links_html.append(f"<a href='#{sec_id}'>{html.escape(s['short'])}</a>")

        # Question cards WITHOUT answers alongside them!
        q_cards = []
        for qtuple in qs:
            qn, qprio, qtopic, stem, opts, _ai, _expl = qtuple[:7]
            pyq_ref = qtuple[7] if len(qtuple) > 7 else ""
            opt_html = "".join(
                f"<div class='opt-row'><b>({LETTERS[k]})</b> {html.escape(str(opts[k]))}</div>"
                for k in range(len(opts))
            )
            card_cls = "q-card q-pyq" if pyq_ref else "q-card"
            badges_html = f"{pb('PYQ')} {pb('IMP')}" if pyq_ref else (f"{pb('MIMP')} {pb('IMP')}" if qprio == "MIMP" else pb("IMP"))
            ref_html = f" <span class='pyq-ref'>[{html.escape(pyq_ref)}]</span>" if pyq_ref else ""
            q_cards.append(
                f"<div class='{card_cls}'>"
                f"<div class='q-top'><span><b>Q{qn}.</b> {badges_html} <span class='tbadge'>{html.escape(qtopic)}</span></span>"
                f"<span class='tag-exp'>1 Mark</span></div>"
                f"<div class='q-stem'>{_fmt(stem)}{ref_html}</div>"
                f"<div class='q-opts'>{opt_html}</div>"
                f"</div>"
            )
        pass_html = f"<div class='pass-box'><b>{html.escape(pass_label)}:</b> {_fmt(s['passage'])}</div>" if s.get("passage") else ""
        part1_blocks.append(
            f"<div id='{sec_id}' class='sec-hdr'>"
            f"<div><h2>SECTION {s['code']}: {html.escape(s['name'].upper())}</h2>"
            f"<div class='sec-meta'>Questions Q{q_start} to Q{q_end}  •  {cnt} Questions  •  {html.escape(s['focus'])}</div></div>"
            f"<div>{pb(s['prio'])}</div></div>"
            f"{pass_html}"
            f"<div class='q-2col'>{''.join(q_cards)}</div>"
        )

        # Explanation cards for Answer Key section
        e_cards = []
        for qtuple in qs:
            qn, qprio, qtopic, _stem, opts, ai, expl = qtuple[:7]
            pyq_ref = qtuple[7] if len(qtuple) > 7 else ""
            badges_html = f"{pb('PYQ')} {pb('IMP')}" if pyq_ref else (f"{pb('MIMP')} {pb('IMP')}" if qprio == "MIMP" else pb("IMP"))
            ref_html = f" <span class='pyq-ref'>[{html.escape(pyq_ref)}]</span>" if pyq_ref else ""
            e_cards.append(
                f"<div class='exp-card'>"
                f"<div class='exp-head'>Q{qn}. &nbsp;<span class='key-pill'>({LETTERS[ai]}) {html.escape(str(opts[ai]))}</span> "
                f"&nbsp;{badges_html} <span class='tbadge'>{html.escape(qtopic)}</span>{ref_html}</div>"
                f"<div class='exp-body'>{_fmt(expl)}</div>"
                f"</div>"
            )
        part2_blocks.append(
            f"<div id='{ans_sec_id}' class='sec-hdr'>"
            f"<div><h2>ANSWERS &amp; EXPLANATIONS — SECTION {s['code']}: {html.escape(s['name'])}</h2>"
            f"<div class='sec-meta'>Q{q_start} – Q{q_end} Step-by-Step Solutions</div></div>"
            f"<div>{pb('PYQ')}</div></div>"
            f"<div class='q-2col'>{''.join(e_cards)}</div>"
        )

    assert len(all_qs) == num_qs, f"Paper {pno} has {len(all_qs)} questions, expected {num_qs}!"

    # Build Quick Answer Key Table (10 rows x cols_pairs)
    cols_pairs = 3 if num_qs == 30 else 4
    rows_per_col = (num_qs + cols_pairs - 1) // cols_pairs
    key_rows = []
    for r_i in range(rows_per_col):
        cells = []
        for c_i in range(cols_pairs):
            idx = c_i * rows_per_col + r_i
            if idx < num_qs:
                _sc, _sn, qtuple = all_qs[idx]
                qn, _, _, _, _, ai, _ = qtuple[:7]
                cells.append(f"<td><b>Q{qn}</b></td><td><span class='key-pill'>({LETTERS[ai]})</span></td>")
            else:
                cells.append("<td></td><td></td>")
        key_rows.append(f"<tr>{''.join(cells)}</tr>")
    th_pair = "<th>Q#</th><th>Ans</th>" * cols_pairs
    key_table_html = f"<table><thead><tr>{th_pair}</tr></thead><tbody>" + "".join(key_rows) + "</tbody></table>"

    kpis = paper_spec.get("kpi_cards") or [
        ("em", "Total Questions", "40 MCQs (Q1–Q40)"),
        ("", "BPSC Option Pattern", "5 Choices (A)–(E)"),
        ("vi", "Topic Sections", "7 Syllabus Parts"),
        ("am", "Negative Marking", "None (0 Penalty)"),
    ]
    kpi_html = "".join(
        f"<div class='kpi {c}'><div class='kpi-lbl'>{html.escape(l)}</div><div class='kpi-val'>{html.escape(v)}</div></div>"
        for c, l, v in kpis
    )

    default_inst = [
        f"Attempt all <b>{num_qs} questions</b> before checking Part II Answer Key.",
        "Questions are organized topic-wise across <b>all Sections</b> with <b>no answers shown</b> in Part I.",
        "Check Options <b>(D) More than one of the above</b> &amp; <b>(E) None of the above</b> carefully.",
        f"<b>Focus Theme:</b> {html.escape(paper_spec['theme_focus'])}.",
    ]
    inst_lis = "".join(f"<li>{x}</li>" for x in paper_spec.get("inst_bullets", default_inst))
    default_rubric = [
        "<b>35 – 40 / 40:</b> Merit Top-Band Ready for BPSC TRE 4.0 Part II.",
        "<b>29 – 34 / 40:</b> Strong Foundation; review (D)/(E) traps in Answer Key.",
        "<b>22 – 28 / 40:</b> Revise weak section Notes &amp; 5-page Cheat Sheets before retesting.",
        "<b>Below 22:</b> Prioritize High-Weightage Math, Science &amp; INM Notes first.",
    ]
    rubric_lis = "".join(f"<li>{x}</li>" for x in paper_spec.get("rubric_bullets", default_rubric))
    ans_banner_title = paper_spec.get(
        "ans_banner_title",
        f"PART II: OFFICIAL-STYLE ANSWER KEY &amp; DETAILED EXPLANATIONS (MODEL PAPER {pno:02d})",
    )
    ans_banner_sub = paper_spec.get(
        "ans_banner_sub",
        f"Verify your {num_qs}-question score against the quick grid below, then study every step-by-step concept.",
    )

    jump_links_html.append("<a href='#ans_key_top' style='background:#ECFDF5;border-color:#059669;color:#065F46;'>Jump to Answer Key &rarr;</a>")

    full_html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{MP_CSS}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>{html.escape(banner_top_left)}</span>
      <span class="pill">{html.escape(banner_pill)}</span>
    </div>
    <h1>{html.escape(paper_spec['title'])}</h1>
    <p>{html.escape(paper_spec['subtitle'])}</p>
  </div>

  <div class="kpi-row">{kpi_html}</div>

  <div class="portal-card">
    <h2>Section-Wise Test Blueprint &amp; Clickable Exam Navigation</h2>
    <table>
      <thead>
        <tr>
          <th style="width:11%">Section</th>
          <th style="width:27%">Topic Domain (Click to Jump)</th>
          <th style="width:14%">Q. Range</th>
          <th style="width:9%">Marks</th>
          <th style="width:25%">Expected Syllabus Coverage</th>
          <th style="width:14%">Priority</th>
        </tr>
      </thead>
      <tbody>
        {''.join(sec_rows_html)}
        <tr>
          <td colspan="2"><a href="#ans_key_top"><b>Part II: Separate Answer Key &amp; Detailed Explanations</b></a></td>
          <td><b>Q1 – Q{num_qs}</b></td>
          <td><b>{num_qs}</b></td>
          <td>Quick Key Grid + Step-by-Step Explanations</td>
          <td>{pcluster()}</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="info-grid">
    <div class="info-box">
      <h3>Candidate Instructions &amp; 5-Option Strategy</h3>
      <ul>{inst_lis}</ul>
    </div>
    <div class="info-box amb">
      <h3>Self-Evaluation Score Card &amp; Revision Rubric</h3>
      <ul>{rubric_lis}</ul>
    </div>
  </div>

  <div class="jump-bar">
    <b>Quick Section Jump:</b> {' '.join(jump_links_html)}
  </div>

  <div id="part1_questions" class="pb-break">
    {''.join(part1_blocks)}
  </div>

  <div id="ans_key_top" class="pb-break">
    <div class="ans-banner">
      <h1>{ans_banner_title}</h1>
      <p>{html.escape(ans_banner_sub)}</p>
    </div>
    <div class="portal-card">
      <h2>Quick Scoring Grid — Model Paper {pno:02d} (All {num_qs} Questions)</h2>
      {key_table_html}
    </div>
    {''.join(part2_blocks)}
  </div>
</body></html>"""

    html_p = os.path.join(TEMP_DIR, f"mp_{pno:02d}.html")
    raw_p = os.path.join(TEMP_DIR, f"mp_{pno:02d}_raw.pdf")
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(full_html)

    chrome = _find_chrome()
    subprocess.run(
        [
            chrome, "--headless", "--disable-gpu", "--no-sandbox",
            "--no-pdf-header-footer", f"--print-to-pdf={raw_p}", _uri(html_p),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    doc = pymupdf.open(raw_p)
    tot = len(doc)
    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG) if os.path.exists(CAMBRIA_REG) else pymupdf.Font("helv")
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD) if os.path.exists(CAMBRIA_BLD) else pymupdf.Font("hebo")

    # Find exact target coordinates for sections + answer key
    sec_targets = {}
    for s in paper_spec["sections"]:
        needle = f"SECTION {s['code']}:".lower()
        found_p, found_y = 2, 0.0
        for pi in range(2, tot + 1):
            for blk in doc[pi - 1].get_text("dict").get("blocks", []):
                if blk.get("type") != 0:
                    continue
                for ln in blk.get("lines", []):
                    txt = "".join(sp["text"] for sp in ln["spans"]).strip().lower()
                    if needle in txt and "answers" not in txt:
                        found_p = pi
                        found_y = max(0.0, round(ln["bbox"][1] - 18.0, 1))
                        break
                if found_y > 0 or found_p == pi and needle in doc[pi - 1].get_text().lower():
                    break
            if found_y > 0:
                break
        sec_targets[s["code"]] = (found_p, found_y)

    ans_top_p, ans_top_y = tot, 0.0
    for pi in range(2, tot + 1):
        if "Quick Scoring Grid" in doc[pi - 1].get_text():
            ans_top_p = pi
            ans_top_y = 0.0
            break

    ans_sec_targets = {}
    for s in paper_spec["sections"]:
        needle = f"EXPLANATIONS — SECTION {s['code']}:".lower()
        fp, fy = ans_top_p, 0.0
        for pi in range(ans_top_p, tot + 1):
            for blk in doc[pi - 1].get_text("dict").get("blocks", []):
                if blk.get("type") != 0:
                    continue
                for ln in blk.get("lines", []):
                    txt = "".join(sp["text"] for sp in ln["spans"]).strip().lower()
                    if needle in txt:
                        fp = pi
                        fy = max(0.0, round(ln["bbox"][1] - 16.0, 1))
                        break
                if fy > 0:
                    break
            if fy > 0:
                break
        ans_sec_targets[s["code"]] = (fp, fy)

    # Convert HTML URI links on Page 1 to real LINK_GOTO
    p1 = doc[0]
    for lk in list(p1.get_links()):
        uri = lk.get("uri", "")
        target = None
        for s in paper_spec["sections"]:
            if uri.endswith(f"#sec_{s['code']}"):
                target = sec_targets[s["code"]]
                break
        if target is None and uri.endswith("#ans_key_top"):
            target = (ans_top_p, ans_top_y)
        if target is not None:
            tp1, ty = target
            p1.delete_link(lk)
            p1.insert_link({
                "kind": pymupdf.LINK_GOTO,
                "from": lk["from"],
                "page": tp1 - 1,
                "to": pymupdf.Point(0.0, ty),
            })

    # Attach 3-level Bookmarks
    part1_start = min(p for p, _ in sec_targets.values())
    bookmarks = [
        [1, f"Model Paper {pno:02d} — Dashboard & Blueprint", 1],
        [1, f"Part I: Practice Question Paper (Q1-Q{num_qs})", part1_start],
    ]
    for s in paper_spec["sections"]:
        sp, _ = sec_targets[s["code"]]
        bookmarks.append([2, f"Section {s['code']}: {s['name']} (Q{s['questions'][0][0]}-Q{s['questions'][-1][0]})", sp])
    bookmarks.append([1, f"Part II: Answer Key & Explanations (Q1-Q{num_qs})", ans_top_p])
    for s in paper_spec["sections"]:
        ap, _ = ans_sec_targets[s["code"]]
        bookmarks.append([2, f"Solutions — Section {s['code']}: {s['name']}", ap])
    doc.set_toc(bookmarks)

    # Stamp consistent headers, top-right section pills & Rajkumar Sharma footers
    for pi in range(1, tot + 1):
        pg = doc[pi - 1]
        r = pg.rect
        pg.clean_contents()

        if pi == 1:
            _stamp_top_right(pg, f_bld, f"MOCK {pno:02d}", "MIMP")
        else:
            sh = pg.new_shape()
            sh.draw_line((28, 22), (r.width - 28, 22))
            sh.finish(color=(0.82, 0.86, 0.92), width=0.6)
            sh.commit(overlay=True)

            tw = pymupdf.TextWriter(r)
            mode_txt = "Answer Key & Explanations" if pi >= ans_top_p else "Practice Question Paper (No Answers)"
            tw.append((28, 17), f"BPSC TRE 4.0 {part_tag}  |  Model Paper {pno:02d} — {mode_txt}", font=f_reg, fontsize=7.5)
            tw.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)

            if pi >= ans_top_p:
                _stamp_top_right(pg, f_bld, "ANS KEY", "PYQ")
            else:
                # Pick first section starting on pi, else the active section carried over from earlier page
                on_page = [s for s in paper_spec["sections"] if sec_targets[s["code"]][0] == pi]
                if on_page:
                    active_code, active_prio = on_page[0]["code"], on_page[0]["prio"]
                else:
                    active_code, active_prio = "A", "MIMP"
                    for s in paper_spec["sections"]:
                        if sec_targets[s["code"]][0] < pi:
                            active_code = s["code"]
                            active_prio = s["prio"]
                _stamp_top_right(pg, f_bld, f"SEC {active_code}", active_prio)

        sh2 = pg.new_shape()
        sh2.draw_line((28, r.height - 24), (r.width - 28, r.height - 24))
        sh2.finish(color=(0.78, 0.83, 0.90), width=0.7)
        sh2.commit(overlay=True)

        tw_f = pymupdf.TextWriter(r)
        tw_f.append((28, r.height - 13), f"BPSC TRE 4.0 Computer Science  |  {footer_subject}  |  Rajkumar Sharma", font=f_reg, fontsize=7.7)
        tw_f.write_text(pg, color=(0.30, 0.36, 0.46), overlay=True)

        tw_p = pymupdf.TextWriter(r)
        pstr = f"Page {pi} of {tot}"
        pw = f_bld.text_length(pstr, fontsize=7.7)
        tw_p.append((r.width - 28 - pw, r.height - 13), pstr, font=f_bld, fontsize=7.7)
        tw_p.write_text(pg, color=(0.06, 0.14, 0.36), overlay=True)

    tmp_out = out_pdf + ".tmp.pdf"
    doc.save(tmp_out, garbage=4, deflate=True)
    doc.close()
    os.replace(tmp_out, out_pdf)

    for p in (html_p, raw_p):
        if os.path.exists(p):
            os.remove(p)

    chk = pymupdf.open(out_pdf)
    sp = [(i, len(p.get_text().strip())) for i, p in enumerate(chk, 1) if len(p.get_text().strip()) < 650]
    res = {
        "file": paper_spec["out_name"],
        "pages": len(chk),
        "toc": len(chk.get_toc()),
        "p1_links": len(chk[0].get_links()),
        "sparse": sp,
        "bt": sum(p.get_text().count(chr(96)) for p in chk),
        "sizeMB": round(os.path.getsize(out_pdf) / 1048576.0, 2),
    }
    chk.close()
    return res
