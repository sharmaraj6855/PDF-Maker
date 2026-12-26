"""
Master Builder for BPSC TRE 4.0 Society, Law and Ethics (12.Society_Law_and_Ethics/):
Outputs strictly inside f:/PDF Maker/BPSC TRE 4.0/12.Society_Law_and_Ethics/
  1. Ethics_Notes.pdf  (Compact ~23-24 full pages: Page-1 2-Column Clickable Portal TOC +
                        Modules 01-09 [1p each] + Module 10 Exam Prep [CH 10 Master Matrices,
                        CH 11 30 Solved Case Drills, CH 12 Verified PYQs & Source Refs,
                        CH 13 100 Topic MCQs, CH 14 2 Full Mock Tests [100 Qs + Keys]])
  2. Ethics_Cheat.pdf  (Strictly 2 full A4 pages Rapid-Revision Cheat Book covering M01-M10 + SVGs)
"""
from __future__ import annotations

import html
import os
import shutil
import sys
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bpsc_notes_standard import (
    CAMBRIA_BLD,
    CAMBRIA_REG,
    TocLink,
    TocModule,
    TocSpec,
    build_portal_toc_pdf,
    splice_portal_and_bookmarks,
)
from build_ethics_modules import build_ethics_module_jobs
from ethics_notes_engine import (
    ETHICS_DIR,
    TEMP_DIR,
    _stamp_top_right,
    pbadge as pb,
    pcluster,
    render_batch,
    srcbadge,
)
from ethics_question_bank import generate_ethics_case_drills, generate_ethics_mcq_suite
from ethics_svgs import (
    svg_dpdp_2023_flow,
    svg_egov_and_ethical_ai,
    svg_ipr_and_foss,
    svg_it_act_framework,
)

LETTERS = ["A", "B", "C", "D"]


def _find_y(doc: pymupdf.Document, page_1based: int, *needles: str, fallback: float = 0.0) -> float:
    pg = doc[page_1based - 1]
    lowered = [n.lower() for n in needles]
    for blk in pg.get_text("dict").get("blocks", []):
        if blk.get("type") != 0:
            continue
        for ln in blk.get("lines", []):
            y0 = ln["bbox"][1]
            if y0 < 95.0:
                continue
            txt = "".join(s["text"] for s in ln["spans"]).strip().lower()
            if any(n in txt for n in lowered):
                return max(0.0, round(y0 - 16.0, 1))
    return fallback


def _mcq_cards(items: list[tuple], start_q: int = 1, show_expl: bool = True) -> str:
    cards = []
    for offset, q in enumerate(items):
        qn = start_q + offset
        bkt, _, diff, prio, src, stem, opts, ans_i, expl = q
        src_h = f"{srcbadge(src)} " if ("TRE" in src.upper() or "NCERT" in src.upper() or "PYQ" in src.upper()) else f"<span style='font-size:6.8pt;color:#475569'>[Practice · {html.escape(diff)}]</span> "
        opt_s = " &nbsp; ".join(f"<b>{LETTERS[k]})</b> {html.escape(str(opts[k]))}" for k in range(4))
        ans_h = (
            f"<div class='mcq-ans'>[OK] {LETTERS[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>— {html.escape(expl)}</span></div>"
        ) if show_expl else ""
        cards.append(
            f"<div class='mcq-card'>"
            f"<div style='margin-bottom:1.1px'><strong>Q{qn}.</strong> {pb(prio)} {src_h}"
            f"<span style='font-size:6.6pt;color:#0369A1'>({html.escape(bkt)})</span><br>"
            f"{html.escape(stem)}</div>"
            f"<div style='color:#1E293B'>{opt_s}</div>{ans_h}</div>"
        )
    return "".join(cards)


def _exam_prep_jobs() -> list[tuple[str, str, dict]]:
    drills = generate_ethics_case_drills()
    topic_100, mock1_50, mock2_50 = generate_ethics_mcq_suite()
    jobs: list[tuple[str, str, dict]] = []

    # ── CH 10: Master Laws, Durations, Penalties, Syllabus Map & Exam Traps ─────
    ch10_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.1 Master Legal &amp; IPR Statutory Matrix (India) + DPDP Penalty Ceilings</h2>
    <div class="hdr-badges">{pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Statute / Rule</th><th>Enactment &amp; Authority</th><th>Core High-Yield Provisions &amp; Numbers</th><th>Priority</th></tr>
    <tr><td><b>IT Act, 2000 (Amend. 2008)</b></td><td>MeitY / IndiaCode (Oct 2000)</td><td>Sec 3 (PKI Digital Sign), 3A (eSign), 10A (E-Contracts), <b>43/66</b> (Hacking), <b>65</b> (Source), <b>66B</b> (Stolen), <b>66C</b> (ID Theft), <b>66D</b> (Personation), <b>66E</b> (Privacy), <b>66F</b> (Terror -> Life), <b>67/67B</b> (Obscene/CSAM), <b>70B</b> (CERT-In 6-hr report), <b>79</b> (Safe Harbour). <b>66A Struck Down (2015)</b>!</td><td>{pcluster()}</td></tr>
    <tr><td><b>DPDP Act, 2023</b></td><td>DPBI / TDSAT Appeal</td><td>Child <b>&lt;18 yrs</b> (Parental consent, no tracking); Max Fines: No Safeguards <b>Rs.250Cr</b>, No Breach Notice / Child Breach <b>Rs.200Cr</b>, SDF (DPO/DPIA) <b>Rs.150Cr</b>, Other <b>Rs.50Cr</b>, Principal Duty <b>Rs.10k</b>.</td><td>{pcluster()}</td></tr>
    <tr><td><b>Copyright / Patent / TM / Design</b></td><td>1957 / 1970 / 1999 / 2000 Acts</td><td>Copyright (books/code): <b>Life+60 Yrs</b> | Patent (invention, excl. Sec 3(k) pure algo): <b>20 Yrs</b> | Trademark (logos): <b>10 Yrs forever renew</b> | Design: <b>10+5 Yrs</b> | Trade Secret: &infin;.</td><td>{pcluster()}</td></tr>
    <tr><td><b>RTI Act, 2005 &amp; E-Waste 2022</b></td><td>PIO / CPCB (EPR)</td><td>RTI Reply: <b>30 Days</b> standard, <b>48 Hours</b> life/liberty | E-Waste Hazards: <b>Lead (Pb), Mercury (Hg), Cadmium (Cd), PVC Dioxins</b>; EPR on producers; 3R hierarchy.</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card">
  <div class="sec-hdr">
    <h2>10.2 Official Syllabus Alignment, Legal vs. Ethical Matrix &amp; Top Exam Traps</h2>
    <div class="hdr-badges">{pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Distinction Pair</th><th>Core Ethical / Technical Concept</th><th>Strict Legal / License Boundary</th><th>Priority</th></tr>
    <tr><td><b>Plagiarism vs. Infringement</b></td><td>Plagiarism = Ethical credit theft (even public domain)</td><td>Infringement = Legal violation of active Copyright/Patent</td><td>{pcluster()}</td></tr>
    <tr><td><b>GPL vs. MIT / Apache 2.0</b></td><td>GNU GPL = Strong Copyleft (derivatives MUST stay GPL)</td><td>MIT / BSD / Apache 2.0 = Permissive (proprietary forks OK)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Freeware vs. Shareware vs. FOSS</b></td><td>Freeware = zero cost closed; Shareware = expiring trial</td><td>FOSS = Source code open + 4 user freedoms</td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 43 vs. Sec 66 &amp; Sec 66C vs. 66D</b></td><td>Sec 43 = civil damages; Sec 66C = stolen ID/password</td><td>Sec 66 = dishonest Sec 43 crime; Sec 66D = fake persona</td><td>{pcluster()}</td></tr>
    <tr><td><b>Virus vs. Worm vs. Trojan</b></td><td>Virus needs host/click; Trojan hides safe (no clone)</td><td>Worm self-replicates autonomously over network!</td><td>{pcluster()}</td></tr>
  </table>
  <div class="grid2" style="margin-top:3px">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Syllabus vs. Supplementary Coverage</h3>
      <ul class="pts">
        <li><b>[SYLLABUS — Official TRE/STET]:</b> Active/Passive Footprints, Netiquettes, IPR &amp; Infringement, FOSS Licenses (GPL/MIT/Apache/CC), Malware/Cybercrime, IT Act 2000, E-Waste &amp; Ergonomics (M01–M08).</li>
        <li><b>[SUPPLEMENTARY — Modern Depth]:</b> DPDP Act 2023 fine schedule, AI Ethics/XAI, Deepfakes, CCPA Dark Patterns, IoT &amp; Green Cloud (M04, M09).</li>
      </ul>
    </div>
    <div class="box box-amber" style="margin-bottom:0">
      <h3>Top Exam Traps (Avoid 5-Option Errors!)</h3>
      <ul class="pts">
        <li><b>Trap 1:</b> Marking Sec 66A as valid today (struck down in <i>Shreya Singhal 2015</i>!).</li>
        <li><b>Trap 2:</b> Confusing GPL Copyleft with MIT/Apache Permissive reuse rules.</li>
        <li><b>Trap 3:</b> Mixing up Patent (20 yrs), Trademark (10 yrs renew), Copyright (Life+60).</li>
        <li><b>Trap 4:</b> Mixing 30-day normal RTI SLA with 48-hour life/liberty SLA.</li>
        <li><b>Trap 5:</b> Assuming CC BY-SA &amp; ND can combine (contradictory clauses!).</li>
      </ul>
    </div>
  </div>
</div>"""
    jobs.append(("10. Master Matrix & Syllabus Map", "CH10_Master", {
        "out_pdf": os.path.join(TEMP_DIR, "ch10.pdf"), "module_label": "MODULE 10 • EXAM PREP — MASTER MATRICES",
        "doc_title": "Chapter 10: Master Legal Matrix, Distinctions & Exam Traps",
        "subtitle": "IT Act 2000, DPDP 2023, IPR Terms, Legal-vs-Ethical Boundaries & Official Syllabus Map",
        "header_short": "BPSC TRE 4.0  |  Society, Law & Ethics  |  CH 10: Master Legal Matrix",
        "pill": "HIGH-YIELD REVISION", "ch_tag": "CH 10", "ch_prio": "MIMP", "body_html": ch10_html,
    }))

    # ── CH 11: 30 Solved Case Studies & Scenario Legal Drills ──────────────────
    cards11 = []
    curr_mod = ""
    grp_names = {
        "M03 IT Act": "Group A: IT Act 2000/2008 Sections & Safe Harbour Drills (Q1–Q10)",
        "M04 Privacy": "Group B: DPDP Act 2023 & Data Protection Drills (Q11–Q15)",
        "M06 IPR": "Group C: IPR, Plagiarism, FOSS Copyleft vs Permissive & CC Drills (Q16–Q20)",
        "M05 Malware": "Group D: Malware, Cybercrime, Digital Footprints, E-Waste & Health (Q21–Q25)",
        "M08 E-Gov": "Group E: E-Governance, RTI 2005, WCAG Accessibility & AI Ethics (Q26–Q30)",
    }
    for num, mod_tag, prio, prompt, sol in drills:
        bar_key = mod_tag if mod_tag in grp_names else (
            "M06 IPR" if num == 16 else ("M05 Malware" if num == 21 else ("M08 E-Gov" if num == 26 else ""))
        )
        if bar_key and bar_key != curr_mod:
            curr_mod = bar_key
            cards11.append(f"<div class='grp-bar'>{html.escape(grp_names[bar_key])}</div>")
        cards11.append(
            f"<div class='num-card'>"
            f"<div style='margin-bottom:1.5px'><strong>Case {num}.</strong> {pb(prio)} "
            f"<span style='font-size:6.8pt;color:#6D28D9;font-weight:700'>[{html.escape(mod_tag)}]</span><br>"
            f"<b>Prompt:</b> {html.escape(prompt)}</div>"
            f"<div style='color:#0F294A'><b>Resolution:</b> {html.escape(sol)}</div></div>"
        )
    ch11_html = f"<div class='num-2col'>{''.join(cards11)}</div>"
    jobs.append(("11. 30 Solved Case Drills", "CH11_Drills", {
        "out_pdf": os.path.join(TEMP_DIR, "ch11.pdf"), "module_label": "MODULE 10 • EXAM PREP — 30 CASE DRILLS",
        "doc_title": "Chapter 11: 30 Solved Cyber Law, IPR, DPDP & Ethics Case Studies",
        "subtitle": "Scenario-to-Section Mapping Drills covering IT Act, DPDP Penalties, FOSS, E-Waste & E-Gov",
        "header_short": "BPSC TRE 4.0  |  Society, Law & Ethics  |  CH 11: 30 Solved Case Drills",
        "pill": "30 SOLVED CASES", "ch_tag": "CH 11", "ch_prio": "IMP", "body_html": ch11_html,
    }))

    # ── CH 12: Verified PYQs, Checklists & Authentic References ────────────────
    ch12_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>12.1 Verified Previous-Year Focus Concepts (BPSC TRE / STET / NCERT / Competitive)</h2>
    <div class="hdr-badges">{pb('PYQ')} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Exam / Phase Tag</th><th>Verified High-Frequency Concept Tested</th><th>Key Formula / Trigger Rule</th><th>Priority</th></tr>
    <tr><td><b>BPSC TRE 1.0 (2023)</b></td><td>Active vs Passive Digital Footprints &amp; Malware (Worm vs Trojan)</td><td>Intentional posts = Active; Cookies/IP = Passive; Self-replicating net = Worm</td><td>{pcluster()}</td></tr>
    <tr><td><b>BPSC TRE 2.0 (2023)</b></td><td>FOSS Licenses (GNU GPL Copyleft vs MIT/Apache) &amp; Phishing</td><td>GPL forces derivative code open; MIT/Apache allow closed reuse</td><td>{pcluster()}</td></tr>
    <tr><td><b>BPSC TRE 3.0 (2024)</b></td><td>IT Act 2000 Sec 66C/66D, Creative Commons NC, E-Waste Toxins</td><td>66C = ID Theft; 66D = Personation; E-Waste = Lead, Mercury, Cadmium</td><td>{pcluster()}</td></tr>
    <tr><td><b>NCERT / Competitive</b></td><td>Plagiarism vs Copyright Infringement &amp; IPR Indian Durations</td><td>Plagiarism = Ethical theft; Infringement = Legal; Patent = 20y, TM = 10y, © = L+60</td><td>{pcluster()}</td></tr>
  </table>
  <div class="tip-box"><b>Zero-Fabrication Notice:</b> Official `BPSC TRE 4.0` marks analysis tags exact historical recurring themes from TRE 1.0–3.0 (`Master_Syllabus.pdf` &amp; `BPSC_TRE_4.0_Strategy.pdf`). All full-length Mock &amp; Chapter MCQs labeled `[Practice]` are original exam-pattern questions constructed to cover 100% of the syllabus.</div>
</div>

<div class="grid2">
  <div class="box box-green" style="margin-bottom:0">
    <h3>12.2 Last-Minute 10-Point Revision Checklist</h3>
    <ol class="pts">
      <li>IT Act <b>Sec 66C</b> (ID theft) vs <b>66D</b> (personation) vs <b>66F</b> (life terror).</li>
      <li><b>Sec 66A</b> struck down in <i>Shreya Singhal (2015)</i> — no longer law!</li>
      <li><b>DPDP 2023:</b> Child &lt;18, Safeguard breach <b>Rs.250Cr</b>, Notify/Child <b>Rs.200Cr</b>.</li>
      <li><b>Copyright Life+60</b> | <b>Patent 20y</b> | <b>Trademark 10y renew</b> | Design 10+5.</li>
      <li><b>GPL = Copyleft</b> (viral open); <b>MIT/BSD/Apache = Permissive</b> (proprietary OK).</li>
      <li><b>CC clauses:</b> BY, SA, NC, ND (SA &amp; ND are mutually incompatible).</li>
      <li><b>Malware:</b> Virus (host+click) | Worm (auto net clone) | Trojan (disguised, no clone).</li>
      <li><b>E-Waste Toxins:</b> Lead (Pb), Mercury (Hg), Cadmium (Cd), PVC Dioxins; <b>3R</b> &amp; EPR.</li>
      <li><b>RTI 2005:</b> 30 days normal, <b>48 hrs life &amp; liberty</b>; G2C/G2B/G2G/G2E.</li>
      <li><b>Helpline 1930</b> (Financial fraud) + <b>WCAG POUR</b> + <b>20-20-20</b> eye rule.</li>
    </ol>
  </div>
  <div class="box box-blue" style="margin-bottom:0">
    <h3>12.3 Authentic Indian Legal &amp; Educational References</h3>
    <ul class="pts">
      <li><b>India Code (IT Act, 2000 &amp; DPDP Act, 2023):</b> indiacode.nic.in</li>
      <li><b>MeitY Cyber Laws &amp; Digital India:</b> meity.gov.in | digitalindia.gov.in</li>
      <li><b>CERT-In Cybersecurity Advisories:</b> cert-in.org.in (Sec 70B 6-hr Mandate)</li>
      <li><b>PRS Legislative Research (DPDP Summary):</b> prsindia.org</li>
      <li><b>National Cybercrime Reporting Portal:</b> cybercrime.gov.in (Helpline 1930)</li>
      <li><b>NCERT Class XI–XII Informatics / CS (Societal Impacts):</b> ncert.nic.in</li>
      <li><b>GeeksforGeeks &amp; TutorialsPoint (Cyber Ethics / IPR):</b> geeksforgeeks.org</li>
      <li><b>W3C WCAG Web Accessibility Guidelines:</b> w3.org/WAI (POUR Standard)</li>
    </ul>
  </div>
</div>"""
    jobs.append(("12. Verified PYQs & References", "CH12_PYQ_Refs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch12.pdf"), "module_label": "MODULE 10 • EXAM PREP — PYQ & REFERENCES",
        "doc_title": "Chapter 12: Verified PYQ Map, Last-Minute Checklist & References",
        "subtitle": "BPSC TRE 1.0–3.0 Verified Focus, 10-Point Rapid Checklist & Official Legal Portals",
        "header_short": "BPSC TRE 4.0  |  Society, Law & Ethics  |  CH 12: PYQs & References",
        "pill": "PYQ VERIFIED • REFS", "ch_tag": "CH 12", "ch_prio": "PYQ", "body_html": ch12_html,
    }))

    # ── CH 13: 100 Unique Topic-Wise Solved MCQs ───────────────────────────────
    sec_blocks = []
    curr_mod_tag = ""
    mod_titles = {
        "M01": "M01: Society, Technology, Digital Footprints & Digital Divide",
        "M02": "M02: Cyber Ethics, Computer Ethics, Plagiarism & Software Piracy",
        "M03": "M03: Cyber Laws & Indian IT Act, 2000 (Amended 2008)",
        "M04": "M04: Privacy, Right to Privacy (Art. 21) & DPDP Act, 2023",
        "M05": "M05: Cybercrime, Malware, Social Engineering & Forensics",
        "M06": "M06: Intellectual Property Rights, FOSS Licenses & Creative Commons",
        "M07": "M07: Professional Ethics, WCAG Accessibility & Green Computing (E-Waste)",
        "M08": "M08: E-Governance Models, Digital India, UPI & RTI Act, 2005",
        "M09": "M09: Emerging Ethical Issues (AI Bias, Deepfakes, Big Data 5Vs, IoT)",
    }
    buf = []
    q_counter = 1
    for q in topic_100:
        mtag = q[1]
        if mtag != curr_mod_tag:
            if buf:
                sec_blocks.append(f"<div class='grp-bar'>{html.escape(mod_titles.get(curr_mod_tag, curr_mod_tag))}</div>" + _mcq_cards(buf, q_counter - len(buf), True))
                buf = []
            curr_mod_tag = mtag
        buf.append(q)
        q_counter += 1
    if buf:
        sec_blocks.append(f"<div class='grp-bar'>{html.escape(mod_titles.get(curr_mod_tag, curr_mod_tag))}</div>" + _mcq_cards(buf, q_counter - len(buf), True))
    ch13_html = (
        "<style>.mcq-card{padding:3.2px 6px;margin-bottom:3px;font-size:7.4pt;line-height:1.19}.mcq-ans{font-size:7.15pt}</style>"
        f"<div class='mcq-2col'>{''.join(sec_blocks)}</div>"
    )
    jobs.append(("13. 100 Topic-Wise MCQs", "CH13_MCQs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch13.pdf"), "module_label": "MODULE 10 • EXAM PREP — 100 TOPIC MCQS",
        "doc_title": "Chapter 13: 100 Topic-Wise Solved MCQs (40% Easy · 40% Mod · 20% Hard)",
        "subtitle": "Complete 100-Question Question Bank covering Modules 01–09 with Step-by-Step Explanations",
        "header_short": "BPSC TRE 4.0  |  Society, Law & Ethics  |  CH 13: 100 Topic MCQs",
        "pill": "100 SOLVED MCQS", "ch_tag": "CH 13", "ch_prio": "MIMP", "body_html": ch13_html,
    }))

    # ── CH 14: 2 Full-Length Mock Tests (50 Qs each = 100 Exam MCQs) ───────────
    def _mock_page(mock_items: list[tuple], title: str) -> str:
        cards = _mcq_cards(mock_items, start_q=1, show_expl=False)
        ans_cells = []
        for idx, q in enumerate(mock_items, 1):
            ans_i = q[7]
            ans_txt = str(q[6][ans_i])
            if len(ans_txt) > 25:
                ans_txt = ans_txt[:25].rsplit(" ", 1)[0] + "..."
            ans_cells.append(f"<div class='ans-cell'>Q{idx}: {LETTERS[ans_i]} ({html.escape(ans_txt)})</div>")
        return (
            f"<div class='grp-bar'>{html.escape(title)}</div>"
            f"<div class='mcq-2col'>{cards}</div>"
            f"<div class='grp-bar' style='margin-top:6px'>Answer Key — {html.escape(title)}</div>"
            f"<div class='ans-grid'>{''.join(ans_cells)}</div>"
        )

    ch14_html = (
        _mock_page(mock1_50, "Mock Test 01 (50 Exam-Level Questions — Full Syllabus)")
        + "<div style='page-break-before:always'></div>"
        + _mock_page(mock2_50, "Mock Test 02 (50 Exam-Level Questions — Full Syllabus)")
    )
    jobs.append(("14. 2 Full Mock Tests (100 Qs)", "CH14_Mocks", {
        "out_pdf": os.path.join(TEMP_DIR, "ch14.pdf"), "module_label": "MODULE 10 • EXAM PREP — 2 MOCK TESTS",
        "doc_title": "Chapter 14: 2 Full-Length BPSC TRE 4.0 Mock Tests (100 Qs + Keys)",
        "subtitle": "Two 50-Question Timed Simulated Papers + Complete End-of-Test Verified Answer Keys",
        "header_short": "BPSC TRE 4.0  |  Society, Law & Ethics  |  CH 14: Mock Tests & Keys",
        "pill": "2 x 50 MOCK TESTS", "ch_tag": "CH 14", "ch_prio": "MIMP", "body_html": ch14_html,
    }))
    return jobs


def _build_cheat_pdf(out_cheat_pdf: str) -> None:
    """Render strictly 2 full A4 pages Rapid Revision Cheat Book covering M01-M09 + SVGs + Top MCQs."""
    cheat_css_override = """
    <style>
      body { font-size: 7.45pt; line-height: 1.18; }
      .banner { padding: 5.5px 10px; margin-bottom: 4px; }
      .banner h1 { font-size: 13.0pt; }
      .banner p { font-size: 7.3pt; }
      .sec-card { padding: 3.4px 6.2px; margin-bottom: 3.5px; }
      .sec-hdr h2 { font-size: 8.85pt; }
      table { font-size: 6.75pt; margin: 1.8px 0; }
      th, td { padding: 1.6px 3.2px; }
      ul.pts { margin: 1px 0 1.5px 13px; }
      ul.pts li { margin-bottom: 0.9px; }
      .grid2 { gap: 4.5px; margin-bottom: 3.5px; }
      .box { padding: 3.5px 5.5px; margin-bottom: 3px; }
      .box h3 { font-size: 8.0pt; margin-bottom: 1.5px; }
      .svg-box { padding: 1.5px; margin: 1.8px 0; }
      .mcq-card { padding: 2.5px 5px; margin-bottom: 2.6px; font-size: 6.75pt; line-height: 1.15; }
      .mcq-ans { font-size: 6.55pt; }
    </style>"""

    p1_html = f"""{cheat_css_override}
<div class="grid2">
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M01: Society, Footprints &amp; Divide</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>Digital vs Knowledge Society:</b> Cloud/mobile connectivity vs ICT-driven info economy.</li>
      <li><b>Active Footprint:</b> Intentional posts, forms, emails, likes. <b>Passive Footprint:</b> IP logs, cookies, GPS ("Digital Tattoo").</li>
      <li><b>Digital Divide &amp; Netiquette:</b> Access/skill gap (BharatNet, PMGDISHA); no ALL CAPS shouting; WCAG alt-text inclusion.</li>
    </ul>
  </div>
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M02: Cyber Ethics, Plagiarism &amp; Piracy</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>Plagiarism:</b> Ethical failure of uncredited work (Direct, Paraphrasing, Mosaic, Self-plagiarism).</li>
      <li><b>Copyright Infringement / Piracy:</b> Legal copying violation (Softlifting = 1 key/N PCs; Hard-disk loading = dealer pre-install).</li>
      <li><b>FOSS Ethics:</b> Always preserve attribution &amp; LICENSE; prioritize public welfare over release shortcuts.</li>
    </ul>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr"><h2>M03: Indian IT Act 2000 (Amend. 2008) — Complete Quick-Section Architecture</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_it_act_framework()}</div>
  <table>
    <tr><th>Section</th><th>Offence / Scope</th><th>Penalty / Exam Trigger</th><th>Priority</th></tr>
    <tr><td><b>Sec 3 / 3A / 10A</b></td><td>PKI Digital Sign / Tech-neutral eSign (Aadhaar) / E-Contracts</td><td>Legal validity (Excludes Will, POA, Trust, Property)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 43 / 65 / 66</b></td><td>Civil damages / Source tampering (3y, 2L) / Dishonest hacking</td><td>Sec 66 criminalizes dishonest Sec 43 acts (3y, 5L)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 66A (Struck Down)</b></td><td>Offensive messages clause</td><td><b>Struck down in Shreya Singhal v. UOI (SC 2015)</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 66B / 66C / 66D</b></td><td>Stolen device (3y,1L) / <b>Identity Theft</b> (66C) / <b>Personation</b> (66D)</td><td><b>66C = Stolen password/ID | 66D = Fake Phishing Persona</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>Sec 66E / 66F / 67-67B / 70B / 79</b></td><td>Privacy (3y,2L) / <b>Cyber Terror (Life!)</b> / Obscene &amp; CSAM / CERT-In / Safe Harbour</td><td>CERT-In <b>6-hr breach report</b>; Sec 79 requires IT Rules 2021 due diligence</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>M04: Right to Privacy (Puttaswamy Art. 21) &amp; DPDP Act, 2023</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_dpdp_2023_flow()}</div>
  <ul class="pts">
    <li><b>SPDI (Sec 43A):</b> Passwords, financial/bank data, medical, biometrics. <b>Puttaswamy 2017:</b> Legality + Legitimate Aim + Proportionality.</li>
    <li><b>DPDP Penalties:</b> No Safeguards <b>Rs.250Cr</b> · No Breach Notice / Child (&lt;18) Tracking <b>Rs.200Cr</b> · SDF Breach <b>Rs.150Cr</b> · Other <b>Rs.50Cr</b> · False User Complaint <b>Rs.10k</b> (Appeal: <b>TDSAT</b>).</li>
  </ul>
</div>"""

    p2_html = f"""{cheat_css_override}
<div class="sec-card">
  <div class="sec-hdr"><h2>M05 &amp; M06: Malware, Cybercrime (1930 Helpline), IPR Durations &amp; FOSS Licensing</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_ipr_and_foss()}</div>
  <div class="grid2" style="margin-bottom:2px">
    <div class="box box-navy" style="margin-bottom:0">
      <h3>Malware, Attacks &amp; Ethical Hacking</h3>
      <ul class="pts">
        <li><b>Virus</b> (host file + user click) vs <b>Worm</b> (auto net self-clone) vs <b>Trojan</b> (disguised, NO self-clone).</li>
        <li><b>Ransomware:</b> Encrypts files for ransom. <b>Phishing/Vishing/Smishing/Whaling:</b> Spoofed Web/Voice/SMS/CEO.</li>
        <li><b>Social Engg:</b> Pretexting, Baiting (USB), Tailgating, Shoulder Surfing. Call <b>1930</b> / SHA-256 forensics.</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>IPR Terms &amp; FOSS Licensing Traps</h3>
      <ul class="pts">
        <li><b>Copyright</b> (Code/Books: <b>Life+60y</b>) | <b>Patent</b> (Invention: <b>20y</b>) | <b>TM</b> (Logo: <b>10y renew</b>) | Design (10+5y).</li>
        <li><b>GNU GPL (Copyleft):</b> Derivatives MUST remain open-source GPL!</li>
        <li><b>MIT / BSD / Apache 2.0 (Permissive):</b> Allow proprietary forks. <b>CC:</b> BY, NC, ND, SA (no ND+SA!).</li>
      </ul>
    </div>
  </div>
</div>

<div class="grid2">
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M07: Workplace, WCAG &amp; E-Waste</h2>{pb('IMP')}</div>
    <ul class="pts">
      <li><b>ACM/IEEE:</b> Public welfare 1st; disclose Conflicts of Interest.</li>
      <li><b>WCAG POUR:</b> Perceivable, Operable, Understandable, Robust.</li>
      <li><b>Ergonomics:</b> <b>20-20-20</b> eye rule; neutral wrist avoids <b>Carpal Tunnel (RSI)</b>.</li>
      <li><b>E-Waste Toxins:</b> <b>Lead (Pb), Mercury (Hg), Cadmium (Cd), PVC Dioxins</b>; <b>3R</b> (Reduce-Reuse-Recycle), <b>EPR 2022</b>, RoHS, Energy Star.</li>
    </ul>
  </div>
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M08 &amp; M09: E-Gov, RTI &amp; AI Ethics</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>E-Gov (SMART):</b> <b>G2C</b> (DigiLocker/UMANG) · <b>G2B</b> (GeM/GSTN) · <b>G2G</b> (e-Office) · <b>G2E</b> (iGOT/eHRMS).</li>
      <li><b>Digital India (9 Pillars):</b> JAM Trinity, <b>Aadhaar VID</b>, NPCI (UPI/BHIM/AePS).</li>
      <li><b>RTI Act 2005:</b> <b>30 Days</b> normal | <b>48 Hours</b> life &amp; liberty.</li>
      <li><b>Emerging:</b> Deepfakes, AI Bias/XAI, Big Data <b>5Vs</b>, IoT security, CCPA Dark Patterns ban.</li>
    </ul>
  </div>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>Top 6 High-Yield Verified Concept &amp; Section MCQs (Quick Self-Test)</h2>{pb('PYQ')}</div>
  <div class="mcq-2col">
    <div class="mcq-card"><b>Q1.</b> {pb('MIMP')} {srcbadge('BPSC TRE 3.0 Concept')} Stealing another's password/e-signature vs fake online profile cheating?<br><b>A) 66C &amp; 66D</b> &nbsp; B) 65 &amp; 79 &nbsp; C) 66A &amp; 10A &nbsp; D) 43 &amp; 67B<div class="mcq-ans">[OK] A) Sec 66C = Identity Theft; Sec 66D = Cheating by Personation.</div></div>
    <div class="mcq-card"><b>Q2.</b> {pb('MIMP')} {srcbadge('BPSC TRE 2.0 Concept')} Which FOSS license REQUIRES derivative distributed code to stay open-source?<br>A) MIT &nbsp; B) Apache 2.0 &nbsp; <b>C) GNU GPL (Copyleft)</b> &nbsp; D) BSD<div class="mcq-ans">[OK] C) GNU GPL enforces Copyleft; MIT/BSD/Apache allow closed forks.</div></div>
    <div class="mcq-card"><b>Q3.</b> {pb('MIMP')} {srcbadge('BPSC TRE 1.0 Concept')} Self-replicating network malware vs disguised non-cloning malware?<br><b>A) Worm vs Trojan Horse</b> &nbsp; B) Virus vs Worm &nbsp; C) Ransomware vs Adware &nbsp; D) Cookie vs Phish<div class="mcq-ans">[OK] A) Worms auto-replicate across networks; Trojans hide without cloning.</div></div>
    <div class="mcq-card"><b>Q4.</b> {pb('MIMP')} Max DPDP Act 2023 penalty ceiling for failing reasonable data security safeguards?<br>A) Rs.50 Cr &nbsp; B) Rs.150 Cr &nbsp; C) Rs.200 Cr &nbsp; <b>D) Up to Rs.250 Crore</b><div class="mcq-ans">[OK] D) Safeguard breach = Rs.250 Cr; Breach notice / Child = Rs.200 Cr.</div></div>
    <div class="mcq-card"><b>Q5.</b> {pb('IMP')} Standard Indian statutory terms for Patent, Trademark &amp; Copyright respectively:<br><b>A) 20y, 10y (renew), Life+60y</b> &nbsp; B) 10y, 20y, 5y &nbsp; C) 60y, 10y, 20y &nbsp; D) All 20y<div class="mcq-ans">[OK] A) Patents 1970 (20y), TM 1999 (10y forever), Copyright 1957 (Life+60).</div></div>
    <div class="mcq-card"><b>Q6.</b> {pb('MIMP')} RTI Act 2005 reply SLA (normal vs life/liberty) &amp; toxic heavy metals in e-waste?<br><b>A) 30d / 48h &amp; Pb, Hg, Cd</b> &nbsp; B) 7d / 1h &amp; Na, Ca &nbsp; C) 90d / 30d &amp; He &nbsp; D) None<div class="mcq-ans">[OK] A) 30 days normal, 48 hrs urgent; E-waste leaches Lead, Mercury, Cadmium.</div></div>
  </div>
</div>"""

    c_p1 = os.path.join(TEMP_DIR, "cheat_p1.pdf")
    c_p2 = os.path.join(TEMP_DIR, "cheat_p2.pdf")
    hdr = "BPSC TRE 4.0  |  Society, Law & Ethics — Rapid Revision Cheat Book"
    render_batch([
        {
            "out_pdf": c_p1, "module_label": "RAPID REVISION CHEAT BOOK • PART 1 (M01–M04)",
            "doc_title": "Society, Law & Ethics — 2-Page Master Cheat Sheet",
            "subtitle": "Digital Footprints, Computer Ethics, Indian IT Act 2000 (Sec 3–79) & DPDP Act 2023",
            "pill": "PAGE 1 OF 2 • QUICK REV", "ch_tag": "CH 01", "ch_prio": "MIMP",
            "header_short": hdr, "body_html": p1_html,
        },
        {
            "out_pdf": c_p2, "module_label": "RAPID REVISION CHEAT BOOK • PART 2 (M05–M09 & PYQs)",
            "doc_title": "Malware, IPR, FOSS, E-Waste, E-Governance & Top Exam MCQs",
            "subtitle": "Virus/Worm/Trojan, Copyright/Patent/TM, GPL vs MIT, WCAG, RTI 2005 & Verified Quick-Checks",
            "pill": "PAGE 2 OF 2 • QUICK REV", "ch_tag": "CH 02", "ch_prio": "MIMP",
            "header_short": hdr, "body_html": p2_html,
        },
    ], max_workers=2)

    merged = pymupdf.open()
    for path in (c_p1, c_p2):
        with pymupdf.open(path) as d:
            assert len(d) == 1, f"Cheat page {path} overflowed to {len(d)} pages!"
            merged.insert_pdf(d)

    f_reg = pymupdf.Font(fontfile=CAMBRIA_REG)
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    for pi, pg in enumerate(merged, 1):
        r = pg.rect
        if pi > 1:
            sh = pg.new_shape()
            sh.draw_rect(pymupdf.Rect(30.0, 2.0, 424.0, 25.0))
            sh.finish(fill=(1.0, 1.0, 1.0), color=None)
            sh.commit(overlay=True)
            pg.draw_line((32, 26), (r.width - 32, 26), color=(0.82, 0.86, 0.92), width=0.6)
            tw_h = pymupdf.TextWriter(r)
            tw_h.append((32, 19.5), hdr[:85], font=f_reg, fontsize=7.6)
            tw_h.write_text(pg, color=(0.35, 0.42, 0.52), overlay=True)
        _stamp_top_right(pg, f_bld, f"CH 0{pi}", "MIMP")
        sh_bot = pg.new_shape()
        sh_bot.draw_rect(pymupdf.Rect(420.0, r.height - 25.0, r.width - 28.0, r.height - 4.0))
        sh_bot.finish(fill=(1.0, 1.0, 1.0), color=None)
        sh_bot.commit(overlay=True)
        p_str = f"Page {pi} of 2"
        pw = f_bld.text_length(p_str, fontsize=7.8)
        tw_p = pymupdf.TextWriter(r)
        tw_p.append((r.width - 32 - pw, r.height - 14), p_str, font=f_bld, fontsize=7.8)
        tw_p.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)

    merged.set_toc([
        [1, "Part 1: Society, Ethics, IT Act 2000 & DPDP Act 2023", 1],
        [1, "Part 2: Malware, IPR, FOSS, E-Waste, E-Governance & Top MCQs", 2],
    ])
    tmp_c = out_cheat_pdf + ".tmp.pdf"
    merged.save(tmp_c, garbage=4, deflate=True)
    merged.close()
    os.replace(tmp_c, out_cheat_pdf)


def main() -> None:
    os.makedirs(ETHICS_DIR, exist_ok=True)
    if os.path.exists(TEMP_DIR):
        shutil.rmtree(TEMP_DIR, ignore_errors=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    mod_jobs = build_ethics_module_jobs()
    prep_jobs = _exam_prep_jobs()
    all_specs = mod_jobs + prep_jobs
    render_res = render_batch([j[2] for j in all_specs], max_workers=4)

    part_pages: list[tuple[str, str, str, int, int]] = []
    merged_body = pymupdf.open()
    # Reserve index 0 for the Page-1 Clickable Portal (replaced by splice_portal_and_bookmarks)
    merged_body.new_page()
    for (toc_title, key, spec_dict), (pdf_path, npg) in zip(all_specs, render_res):
        if key.startswith("M0") and npg != 1:
            raise RuntimeError(f"Module {key} rendered to {npg} pages instead of 1 page!")
        start_page_1based = 1 + len(merged_body)
        with pymupdf.open(pdf_path) as d:
            merged_body.insert_pdf(d)
        part_pages.append((toc_title, key, spec_dict["out_pdf"], start_page_1based, npg))

    body_tmp = os.path.join(TEMP_DIR, "ethics_body_tmp.pdf")
    merged_body.save(body_tmp, garbage=4, deflate=True)
    merged_body.close()

    total_pages = 1 + sum(x[4] for x in part_pages)
    bdoc = pymupdf.open(body_tmp)

    def b_y(p_final: int, *needles: str, fallback: float = 0.0) -> float:
        return _find_y(bdoc, p_final, *needles, fallback=fallback)

    p_map = {x[1]: x[3] for x in part_pages}

    left_mods = [
        TocModule("01. Society & Technology", "1p", [
            TocLink("Society, IT Role & Digital Footprints", p_map["M01_Society"], 0.0),
            TocLink("Active vs Passive Footprints & Netiquettes", p_map["M01_Society"], b_y(p_map["M01_Society"], "1.2 digital"), True),
            TocLink("Digital Divide, Inclusion & Accessibility", p_map["M01_Society"], b_y(p_map["M01_Society"], "1.3 digital"), True),
        ], "left"),
        TocModule("02. Cyber & Computer Ethics", "1p", [
            TocLink("Professional IT Responsibility & Decisions", p_map["M02_Ethics"], 0.0),
            TocLink("Plagiarism, Piracy & Infringement", p_map["M02_Ethics"], b_y(p_map["M02_Ethics"], "2.2 intellectual"), True),
            TocLink("Open-Source & Responsible Tech Use", p_map["M02_Ethics"], b_y(p_map["M02_Ethics"], "2.3 open-source"), True),
        ], "left"),
        TocModule("03. Cyber Laws & IT Act 2000", "1p", [
            TocLink("Sec 3/3A/10A & IT Act Architecture", p_map["M03_ITAct"], 0.0),
            TocLink("Sec 43–79, 66C/66D, 66A Struck Down", p_map["M03_ITAct"], b_y(p_map["M03_ITAct"], "3.2 key cyber"), True),
        ], "left"),
        TocModule("04. Privacy & DPDP Act 2023", "1p", [
            TocLink("Puttaswamy (Art. 21), SPDI & Data Principles", p_map["M04_Privacy"], 0.0),
            TocLink("DPDP Stakeholders & Rs.250Cr Penalty Matrix", p_map["M04_Privacy"], b_y(p_map["M04_Privacy"], "4.2 digital personal"), True),
        ], "left"),
        TocModule("05. Cybercrime & Security Ethics", "1p", [
            TocLink("Virus vs Worm vs Trojan, Phishing & 1930", p_map["M05_Cybercrime"], 0.0),
            TocLink("Hacker Hats, Social Engg & Forensics", p_map["M05_Cybercrime"], b_y(p_map["M05_Cybercrime"], "5.2 social engineering"), True),
        ], "left"),
        TocModule("06. IPR & Software Licensing", "1p", [
            TocLink("Copyright, Patent, TM, Design & Secrets", p_map["M06_IPR"], 0.0),
            TocLink("GPL Copyleft vs MIT/Apache & CC", p_map["M06_IPR"], b_y(p_map["M06_IPR"], "6.2 software licensing"), True),
        ], "left"),
    ]
    right_mods = [
        TocModule("07. Workplace, WCAG & E-Waste", "1p", [
            TocLink("ACM/IEEE Ethics, WCAG POUR & Ergonomics", p_map["M07_Workplace"], 0.0),
            TocLink("Responsible AI & E-Waste (Pb/Hg/Cd/EPR)", p_map["M07_Workplace"], b_y(p_map["M07_Workplace"], "7.2 responsible ai"), True),
        ], "right"),
        TocModule("08. E-Governance & Digital Rights", "1p", [
            TocLink("SMART E-Gov: G2C, G2B, G2G & G2E", p_map["M08_EGov"], 0.0),
            TocLink("Digital India, Aadhaar, UPI & RTI 2005", p_map["M08_EGov"], b_y(p_map["M08_EGov"], "8.2 digital india"), True),
        ], "right"),
        TocModule("09. Emerging Ethical Issues", "1p", [
            TocLink("AI Bias, XAI, Deepfakes & Surveillance", p_map["M09_Emerging"], 0.0),
            TocLink("Big Data 5Vs, IoT, Trolley & Dark Patterns", p_map["M09_Emerging"], b_y(p_map["M09_Emerging"], "9.2 big data"), True),
        ], "right"),
        TocModule("10. Exam Prep & 200-MCQ Suite", f"{total_pages - p_map['CH10_Master'] + 1}p", [
            TocLink("CH 10: Master Legal Matrix & Traps", p_map["CH10_Master"], 0.0),
            TocLink("CH 11: 30 Solved Case & Section Drills", p_map["CH11_Drills"], 0.0),
            TocLink("CH 12: Verified PYQs, Checklist & Refs", p_map["CH12_PYQ_Refs"], 0.0),
            TocLink("CH 13: 100 Topic-Wise Solved MCQs", p_map["CH13_MCQs"], 0.0),
            TocLink("CH 14: 2 Full Mock Tests (100 Qs + Keys)", p_map["CH14_Mocks"], 0.0),
        ], "right"),
    ]

    spec = TocSpec(
        subject_tag="SUBJECT PRIORITY #12  •  SOCIETY, LAW & CYBER ETHICS",
        priority_label="TIER 3 • 2–3/80 Qs TRE & STET",
        doc_title="BPSC TRE 4.0 — Society, Law & Ethics Complete Study Material",
        subtitle="Indian IT Act 2000, DPDP Act 2023, IPR/FOSS Licensing, Cybercrime, E-Waste, E-Governance & 200 MCQs",
        summary_title="VERIFIED SYLLABUS SCOPE & COMPLETE EXAM ROADMAP",
        summary_body=(
            "Covers 100% of BPSC TRE & Bihar STET Cyber Ethics topics in easy English: Digital Footprints, "
            "IT Act Sec 3–79 (with 66A Shreya Singhal 2015 alert), DPDP Act 2023 penalty schedule, Copyright/Patent/TM, "
            "GPL Copyleft vs MIT/Apache, E-Waste Lead/Hg/Cd, G2C–G2E & RTI SLA, plus 30 Solved Cases & 200 MCQs."
        ),
        footer_subject="Society, Law & Ethics",
        left_modules=left_mods,
        right_modules=right_mods,
        card_font_pt=7.25,
        compact=False,
    )

    toc_pdf = os.path.join(TEMP_DIR, "ethics_portal_toc.pdf")
    build_portal_toc_pdf(spec, total_pages=total_pages, out_toc_pdf=toc_pdf, top_right_tag="CH 01 • MIMP")

    bookmarks: list[list] = [[1, "Syllabus Portal & Clickable Navigation", 1]]
    for title, key, _, p_start, _ in part_pages:
        bookmarks.append([1, title, p_start])
    for mod in left_mods + right_mods:
        for lk in mod.links:
            if lk.is_subtopic:
                bookmarks.append([2, lk.label, lk.page_1based])

    bdoc.close()

    out_notes = os.path.join(ETHICS_DIR, "Ethics_Notes.pdf")
    stats = splice_portal_and_bookmarks(body_tmp, toc_pdf, bookmarks, out_pdf=out_notes)

    out_cheat = os.path.join(ETHICS_DIR, "Ethics_Cheat.pdf")
    _build_cheat_pdf(out_cheat)

    shutil.rmtree(TEMP_DIR, ignore_errors=True)
    print(f"DONE Ethics_Notes -> {out_notes}: {stats}")
    with pymupdf.open(out_cheat) as cd:
        print(f"DONE Ethics_Cheat -> {out_cheat}: pages={len(cd)}, toc={len(cd.get_toc())}")


if __name__ == "__main__":
    main()
