"""
Master Builder for BPSC TRE 4.0 Fundamentals of E-Commerce (16.E_Commerce/):
Outputs strictly inside f:/PDF Maker/BPSC TRE 4.0/16.E_Commerce/
  1. ECom_Notes.pdf  (Compact ~26-28 full pages: Page-1 2-Column Clickable Portal TOC +
                      Modules 01-10 [1p each] + Exam Prep [CH 11 Master Matrices,
                      CH 12 30 Solved Protocol/Payment/Tax/Match Drills, CH 13 Verified PYQs & Refs,
                      CH 14 100 Topic MCQs, CH 15 2 Full Mock Tests [100 Qs + Keys]])
  2. ECom_Cheat.pdf  (Strictly 2 full A4 pages Rapid-Revision Cheat Book covering M01-M10 + SVGs + MCQs)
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
from build_ecom_modules import build_ecom_module_jobs
from ecom_notes_engine import (
    ECOM_DIR,
    TEMP_DIR,
    _stamp_top_right,
    pbadge as pb,
    pcluster,
    render_batch,
    srcbadge,
)
from ecom_question_bank import generate_ecom_drills, generate_ecom_mcq_suite
from ecom_svgs import (
    svg_ecom_models_matrix,
    svg_edi_and_protocols,
    svg_payment_gateway_flow,
    svg_ssl_vs_set_security,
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
        src_h = (
            f"{srcbadge(src)} "
            if ("TRE" in src.upper() or "STET" in src.upper() or "PYQ" in src.upper())
            else f"<span style='font-size:6.7pt;color:#475569'>[Practice · {html.escape(diff)}]</span> "
        )
        opt_s = " &nbsp; ".join(f"<b>{LETTERS[k]})</b> {html.escape(str(opts[k]))}" for k in range(4))
        ans_h = (
            f"<div class='mcq-ans'>[OK] {LETTERS[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>— {html.escape(expl)}</span></div>"
        ) if show_expl else ""
        cards.append(
            f"<div class='mcq-card'>"
            f"<div style='margin-bottom:1px'><strong>Q{qn}.</strong> {pb(prio)} {src_h}"
            f"<span style='font-size:6.5pt;color:#0369A1'>({html.escape(bkt)})</span><br>"
            f"{html.escape(stem)}</div>"
            f"<div style='color:#1E293B'>{opt_s}</div>{ans_h}</div>"
        )
    return "".join(cards)


def _exam_prep_jobs() -> list[tuple[str, str, dict]]:
    drills = generate_ecom_drills()
    topic_100, mock1_50, mock2_50 = generate_ecom_mcq_suite()
    jobs: list[tuple[str, str, dict]] = []

    # ── CH 11: Master Reference, Full Forms, Ports, Acts & Exam Traps ──────────
    ch11_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>11.1 Master E-Commerce Reference: Models, Protocols, Payments &amp; Indian Laws</h2>
    <div class="hdr-badges">{pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Domain</th><th>Must-Memorize Full Forms / Values</th><th>Critical Exam Rule / Limit</th><th>Priority</th></tr>
    <tr><td><b>Models &amp; Volume</b></td><td>`B2B`, `B2C`, `C2C`, `C2B`, `D2C`, `B2G`, `B2E`, `ONDC`</td><td><b>B2B = ~80% revenue</b> (`IndiaMART`); `OLX/eBay` = C2C; `boAt` = D2C</td><td>{pcluster()}</td></tr>
    <tr><td><b>Framework &amp; EDI</b></td><td>`I-way`, `ISOC`, `IETF`, `ICANN`, `EDI`, `VAN`, `AS2`, `EFT`</td><td><b>ANSI X12</b> (US) · <b>UN/EDIFACT</b> (Global) · AS2 runs EDI over HTTPS</td><td>{pcluster()}</td></tr>
    <tr><td><b>Internet Ports</b></td><td>`HTTP: 80` · `HTTPS: 443` · `FTP: 20/21` · `SMTP: 25/587` · `DNS: 53`</td><td>HTTPS = HTTP + TLS + X.509 CA Cert; JSON faster than XML in REST APIs</td><td>{pcluster()}</td></tr>
    <tr><td><b>RBI / NPCI Rails</b></td><td>`UPI`, `IMPS`, `NEFT`, `RTGS`, `EMV`, `VPA`, `PPI`, `COD`</td><td><b>RTGS Min Rs 2L</b> · <b>IMPS Cap Rs 5L</b> · UPI `1L` (`5L` tax/IPO) · NEFT 48 batches/day</td><td>{pcluster()}</td></tr>
    <tr><td><b>Security &amp; Keys</b></td><td>Symmetric `N(N-1)/2` vs Asymmetric `2N`; `PKI`, `CA`, `DMZ`, `SET`</td><td><b>SET Dual Signature</b> hides Card from Merchant &amp; Order from Bank (`SSL` does NOT!)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Indian E-Com Laws</b></td><td>`IT Act 2000` (2008), `CPA Rules 2020`, `DPDP 2023`, `CGST Sec 52`</td><td>`Sec 10A` e-contracts · `Sec 66C` ID Theft · `48h/1mo` grievance · `0.5%` TCS</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="grid2">
  <div class="box box-navy" style="margin-bottom:0">
    <h3>11.2 High-Yield E-Commerce KPIs &amp; Abbreviations</h3>
    <ul class="pts">
      <li><b>Conversion Rate:</b> `(Completed Orders / Total Visits) * 100`</li>
      <li><b>Cart Abandonment Rate:</b> `(Carts - Paid Orders) / Carts * 100`</li>
      <li><b>AOV &amp; CAC/CLV:</b> `AOV = Revenue / Orders`; healthy store `CLV &gt;= 3 * CAC`</li>
      <li><b>Core Full Forms:</b> <b>EDI</b> (Electronic Data Interchange), <b>SET</b> (Secure Electronic Transaction), <b>PKI</b> (Public Key Infrastructure), <b>BOPIS</b> (Buy Online Pick-up In Store), <b>CRM/SCM/ORM</b>.</li>
    </ul>
  </div>
  <div class="box box-amber" style="margin-bottom:0">
    <h3>11.3 Top 5 E-Commerce BPSC Exam Traps</h3>
    <ul class="pts">
      <li><b>Trap 1 (`SSL vs SET`):</b> Only <b>SET</b> hides card no. from merchant via Dual Signature!</li>
      <li><b>Trap 2 (`E-Com vs E-Bus`):</b> E-Commerce (`transactions`) is a <b>subset</b> of E-Business!</li>
      <li><b>Trap 3 (`SEO vs SEM`):</b> SEO = free organic rank; SEM = paid search ads (`PPC`).</li>
      <li><b>Trap 4 (`RTGS vs IMPS`):</b> RTGS needs min `Rs 2L`; IMPS caps at `Rs 5L` instant.</li>
      <li><b>Trap 5 (`Digital Sig`):</b> Sign with Sender's <b>Private</b> key; verify with <b>Public</b> key!</li>
    </ul>
  </div>
</div>"""
    jobs.append(("11. Master Matrix, Ports & Traps", "CH11_Master", {
        "out_pdf": os.path.join(TEMP_DIR, "ch11.pdf"), "module_label": "MODULE 11 • EXAM PREP — MASTER MATRICES",
        "doc_title": "Chapter 11: Master Reference — Full Forms, Limits, Laws & Traps",
        "subtitle": "Models, ANSI X12/EDIFACT, Port Numbers, RBI/NPCI Limits, SET vs SSL & IT Act Sections",
        "header_short": "BPSC TRE 4.0  |  E-Commerce  |  CH 11: Master Matrix & Limits",
        "pill": "HIGH-YIELD REVISION", "ch_tag": "CH 11", "ch_prio": "MIMP", "body_html": ch11_html,
    }))

    # ── CH 12: 30 Solved Protocol, Payment, Key Math, Tax & Match Drills ──────
    grp_blocks = []
    grp_buf = []
    curr_grp = ""
    grp_names = {
        "M02 Models": "Group A: Business Models, Framework, 3-Tier, Ports & EDI (Q1–Q6)",
        "M05 NEFT/RTGS": "Group B: Electronic Payments, RBI/NPCI Limits, Gateways & Tokens (Q7–Q12)",
        "M06 Keys Math": "Group C: Key Formula Math, SSL vs SET Dual Signature, PKI & DMZ (Q13–Q18)",
        "M08 Funnel Math": "Group D: Conversion/Cart Math, SCM/CRM, GST TCS & Indian Laws (Q19–Q24)",
        "M04 XML/JSON": "Group E: Statement Verification, Omnichannel & Match-Pairs (Q25–Q30)",
    }
    for num, mod_tag, prio, prompt, sol in drills:
        if mod_tag in grp_names and mod_tag != curr_grp:
            if grp_buf:
                grp_blocks.append(f"<div class='grp-bar'>{html.escape(grp_names[curr_grp])}</div><div class='num-grid'>{''.join(grp_buf)}</div>")
                grp_buf = []
            curr_grp = mod_tag
        grp_buf.append(
            f"<div class='num-card'>"
            f"<div style='margin-bottom:1.1px'><strong>Drill {num}.</strong> {pb(prio)} "
            f"<span style='font-size:6.55pt;color:#6D28D9;font-weight:700'>[{html.escape(mod_tag)}]</span><br>"
            f"<b>Prompt:</b> {html.escape(prompt)}</div>"
            f"<div style='color:#0F294A'><b>Solution:</b> {html.escape(sol)}</div></div>"
        )
    if grp_buf:
        grp_blocks.append(f"<div class='grp-bar'>{html.escape(grp_names[curr_grp])}</div><div class='num-grid'>{''.join(grp_buf)}</div>")
    ch12_html = "".join(grp_blocks)
    jobs.append(("12. 30 Solved Practical & Match Drills", "CH12_Drills", {
        "out_pdf": os.path.join(TEMP_DIR, "ch12.pdf"), "module_label": "MODULE 11 • EXAM PREP — 30 SOLVED DRILLS",
        "doc_title": "Chapter 12: 30 Solved Payment, Security, Funnel & Law Drills",
        "subtitle": "Worked Numericals, Key Count Math, RTGS/IMPS Limits, GST TCS & Statement/Match Drills",
        "header_short": "BPSC TRE 4.0  |  E-Commerce  |  CH 12: 30 Solved Drills",
        "pill": "30 SOLVED DRILLS", "ch_tag": "CH 12", "ch_prio": "IMP", "body_html": ch12_html,
    }))

    # ── CH 13: Verified PYQ Focus, 10-Point Checklist & Official Sources ───────
    ch13_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>13.1 Verified Previous-Year Focus Concepts (BPSC TRE 1.0–3.0 &amp; STET Unit 14)</h2>
    <div class="hdr-badges">{pb('PYQ')} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Exam Cycle / Area</th><th>Verified High-Frequency E-Commerce Focus</th><th>Winning Answer / Technical Rule</th><th>Priority</th></tr>
    <tr><td><b>BPSC TRE 1.0 (Security)</b></td><td>SSL/TLS vs SET in Card Checkouts &amp; Firewall DMZ Filtering</td><td><b>SET Dual Signature</b> hides card from merchant &amp; order from bank; DMZ isolates public web</td><td>{pcluster()}</td></tr>
    <tr><td><b>BPSC TRE 2.0 (Models)</b></td><td>Classification of OLX/eBay (`C2C`) vs Amazon (`B2C`) vs IndiaMART (`B2B`)</td><td><b>B2B holds ~80% revenue</b>; `C2C` = peer resale; `C2B` = freelancer/reverse bids</td><td>{pcluster()}</td></tr>
    <tr><td><b>BPSC TRE 3.0 &amp; STET</b></td><td>EDI Definitions/Transport (`VAN/AS2`), Smart Cards (`EMV`) &amp; IT Act 2000</td><td><b>ANSI X12</b> (US) &amp; <b>UN/EDIFACT</b> (Global); IT Act `Sec 10A` e-contracts, `Sec 66C` ID Theft</td><td>{pcluster()}</td></tr>
    <tr><td><b>STET Framework &amp; I-Way</b></td><td>Kalakota-Whinston Pillars, NSFNET/ISOC/ICANN, Chaum Blind Signatures</td><td>NSFNET opened commercial web 1990s; Blind Sig enables untraceable Digital Cash tokens</td><td>{pcluster()}</td></tr>
  </table>
  <div class="tip-box"><b>Zero-Fabrication Notice:</b> Verified PYQ focus patterns reflect authentic topics documented in `Master_Syllabus.pdf` &amp; `BPSC_TRE_4.0_Strategy.pdf`. Legal &amp; payment specs align with India Code, MeitY, RBI, NPCI, and DoCA disclosures; questions labeled `[Practice]` are original exam-pattern drills.</div>
</div>

<div class="grid2">
  <div class="box box-green" style="margin-bottom:0">
    <h3>13.2 Last-Minute 10-Point Exam Checklist</h3>
    <ol class="pts">
      <li><b>E-Business &gt; E-Commerce:</b> Internal ERP/SCM + external transactions.</li>
      <li><b>B2B (~80% vol):</b> IndiaMART; <b>B2C:</b> Flipkart; <b>C2C:</b> OLX; <b>D2C:</b> boAt; <b>G2C:</b> IRCTC.</li>
      <li><b>Mercantile Phases:</b> Pre-Purchase -&gt; Purchase Consummation -&gt; Post-Purchase.</li>
      <li><b>Framework:</b> I-way, Multimedia, HTTP/EDI Messaging, Security/Pay Services; 3-Tier.</li>
      <li><b>EDI:</b> Zero re-keying; ANSI X12 (US), UN/EDIFACT (Global), VAN / AS2; Digital Library.</li>
      <li><b>Payments:</b> UPI (`1L`), IMPS (`5L`), NEFT (`48/day`, no min), RTGS (min `2L`), EMV, Chaum e-Cash.</li>
      <li><b>Security:</b> Symm `N(N-1)/2`, Asym `2N`, Digital Sig (`E_Priv(Hash)`), <b>SET Dual Sig</b>, DMZ.</li>
      <li><b>SCM &amp; CRM:</b> Bullwhip mitigation (EDI), Reverse Logistics returns, Operational vs Analytical.</li>
      <li><b>Marketing &amp; Ops:</b> SEO (free) vs SEM (paid), Cart Abandonment fixes, AOV, Conversion %.</li>
      <li><b>Indian Laws:</b> IT Act `2000` (`4, 5, 10A, 66C/D, 79`), CPA Rules `2020`, DPDP `2023`, GST TCS.</li>
    </ol>
  </div>
  <div class="box box-blue" style="margin-bottom:0">
    <h3>13.3 Authoritative Government &amp; Technical References</h3>
    <ul class="pts">
      <li><b>India Code (IT Act 2000 &amp; CPA 2019):</b> indiacode.nic.in</li>
      <li><b>MeitY (DPDP Act 2023 &amp; Cyber Rules):</b> meity.gov.in</li>
      <li><b>RBI &amp; NPCI (RTGS/NEFT/UPI/IMPS Docs):</b> rbi.org.in · npci.org.in</li>
      <li><b>Department of Consumer Affairs (E-Com Rules 2020):</b> consumeraffairs.nic.in</li>
      <li><b>GeeksforGeeks E-Commerce &amp; Protocols Notes:</b> geeksforgeeks.org</li>
      <li><b>TutorialsPoint &amp; W3Schools Web/XML/JSON:</b> tutorialspoint.com · w3schools.com</li>
      <li><b>Programiz Computer Networks &amp; Crypto Guides:</b> programiz.com</li>
      <li><b>Official BPSC &amp; Bihar STET Computer Science Syllabus:</b> bpsc.bihar.gov.in</li>
    </ul>
  </div>
</div>"""
    jobs.append(("13. Verified PYQs & References", "CH13_PYQ_Refs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch13.pdf"), "module_label": "MODULE 11 • EXAM PREP — PYQ & REFERENCES",
        "doc_title": "Chapter 13: Verified PYQ Focus, 10-Point Checklist & References",
        "subtitle": "BPSC TRE/STET Unit 14 Alignment, MeitY/RBI/NPCI/India Code Verification & Revision Checklist",
        "header_short": "BPSC TRE 4.0  |  E-Commerce  |  CH 13: PYQs & References",
        "pill": "PYQ VERIFIED • REFS", "ch_tag": "CH 13", "ch_prio": "PYQ", "body_html": ch13_html,
    }))

    # ── CH 14: 100 Unique Topic-Wise Solved MCQs ───────────────────────────────
    sec_blocks = []
    curr_mod_tag = ""
    mod_titles = {
        "M01": "M01: Introduction, History, Characteristics & E-Commerce vs E-Business",
        "M02": "M02: Business Models (B2B/B2C/C2C/D2C/G2C), Mercantile Process & Revenue",
        "M03": "M03: Kalakota-Whinston Framework, I-Way, Governance & 3-Tier Architecture",
        "M04": "M04: Infrastructure, HTTP/HTTPS/FTP/SMTP, EDI (X12/EDIFACT) & XML/JSON APIs",
        "M05": "M05: Electronic Payment Systems (UPI, NEFT, RTGS, IMPS, Smart Cards, e-Cash)",
        "M06": "M06: E-Commerce Security, PKI Digital Signatures, SSL vs SET & DMZ Firewalls",
        "M07": "M07: E-Commerce Applications, E-Procurement, SCM, CRM & Reverse Logistics",
        "M08": "M08: Digital Marketing (SEO/SEM/Affiliate), Cart Abandonment & Fulfilment",
        "M09": "M09: Legal Framework (IT Act 2000, CPA Rules 2020, DPDP 2023, GST & IPR)",
        "M10": "M10: M-Commerce, LBS, Social/Voice Commerce, AI, Cloud & Blockchain",
    }
    buf = []
    q_counter = 1
    for q in topic_100:
        mtag = q[1]
        if mtag != curr_mod_tag:
            if buf:
                sec_blocks.append(f"<div class='grp-bar'>{html.escape(mod_titles.get(curr_mod_tag, curr_mod_tag))}</div><div class='mcq-2col'>" + _mcq_cards(buf, q_counter - len(buf), True) + "</div>")
                buf = []
            curr_mod_tag = mtag
        buf.append(q)
        q_counter += 1
    if buf:
        sec_blocks.append(f"<div class='grp-bar'>{html.escape(mod_titles.get(curr_mod_tag, curr_mod_tag))}</div><div class='mcq-2col'>" + _mcq_cards(buf, q_counter - len(buf), True) + "</div>")
    ch14_html = (
        "<style>.mcq-card{padding:2.9px 5.8px;margin-bottom:2.7px;font-size:7.3pt;line-height:1.17}.mcq-ans{font-size:7.05pt}</style>"
        f"{''.join(sec_blocks)}"
    )
    jobs.append(("14. 100 Topic-Wise MCQs", "CH14_MCQs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch14.pdf"), "module_label": "MODULE 11 • EXAM PREP — 100 TOPIC MCQS",
        "doc_title": "Chapter 14: 100 Topic-Wise Solved MCQs (Easy · Mod · Hard)",
        "subtitle": "Complete 100-Question Question Bank covering Modules 01–10 with Explanations",
        "header_short": "BPSC TRE 4.0  |  E-Commerce  |  CH 14: 100 Topic MCQs",
        "pill": "100 SOLVED MCQS", "ch_tag": "CH 14", "ch_prio": "MIMP", "body_html": ch14_html,
    }))

    # ── CH 15: 2 Full-Length Mock Tests (50 Qs each = 100 Exam MCQs) ───────────
    def _mock_page(mock_items: list[tuple], title: str) -> str:
        cards = _mcq_cards(mock_items, start_q=1, show_expl=False)
        ans_cells = []
        for idx, q in enumerate(mock_items, 1):
            ans_i = q[7]
            ans_txt = str(q[6][ans_i]).replace("`", "")
            if len(ans_txt) > 25:
                ans_txt = ans_txt[:25].rsplit(" ", 1)[0] + "..."
            ans_cells.append(f"<div class='ans-cell'>Q{idx}: {LETTERS[ans_i]} ({html.escape(ans_txt)})</div>")
        return (
            f"<div class='grp-bar'>{html.escape(title)}</div>"
            f"<div class='mcq-2col'>{cards}</div>"
            f"<div class='grp-bar' style='margin-top:6px'>Answer Key — {html.escape(title)}</div>"
            f"<div class='ans-grid'>{''.join(ans_cells)}</div>"
        )

    ch15_html = (
        "<style>.mcq-card{padding:2.2px 4.8px;margin-bottom:1.9px;font-size:6.85pt;line-height:1.12}.ans-grid{gap:2.4px;margin-top:3px;font-size:6.7pt}.ans-cell{padding:1.6px 3px}.grp-bar{margin:2px 0;font-size:8.0pt;padding:2px 7px}</style>"
        + _mock_page(mock1_50, "Mock Test 01 (50 Exam-Level Questions — Full E-Commerce Syllabus)")
        + "<div style='page-break-before:always'></div>"
        + _mock_page(mock2_50, "Mock Test 02 (50 Exam-Level Questions — Full E-Commerce Syllabus)")
    )
    jobs.append(("15. 2 Full Mock Tests (100 Qs)", "CH15_Mocks", {
        "out_pdf": os.path.join(TEMP_DIR, "ch15.pdf"), "module_label": "MODULE 11 • EXAM PREP — 2 MOCK TESTS",
        "doc_title": "Chapter 15: 2 Full-Length Mock Tests (100 Qs + Keys)",
        "subtitle": "Two 50-Question Timed Simulated Papers + Balanced 5-Column Answer Keys",
        "header_short": "BPSC TRE 4.0  |  E-Commerce  |  CH 15: Mock Tests & Keys",
        "pill": "2 x 50 MOCK TESTS", "ch_tag": "CH 15", "ch_prio": "MIMP", "body_html": ch15_html,
    }))
    return jobs


def _build_cheat_pdf(out_cheat_pdf: str) -> None:
    """Render strictly 2 full A4 pages Rapid Revision Cheat Sheet covering M01-M11 + SVGs + Top MCQs."""
    cheat_css_override = """
    <style>
      body { font-size: 7.45pt; line-height: 1.16; }
      .banner { padding: 5px 11px; margin-bottom: 3.5px; }
      .banner h1 { font-size: 12.6pt; }
      .banner p { font-size: 7.15pt; }
      .sec-card { padding: 3.2px 6.0px; margin-bottom: 3.2px; }
      .sec-hdr h2 { font-size: 8.5pt; }
      table { font-size: 6.65pt; margin: 1.5px 0; }
      th, td { padding: 1.45px 3.0px; }
      ul.pts { margin: 1.0px 0 1.2px 12px; }
      ul.pts li { margin-bottom: 0.75px; }
      .grid2 { gap: 4.2px; margin-bottom: 3.2px; }
      .box { padding: 3.0px 5.0px; margin-bottom: 2.2px; }
      .box h3 { font-size: 7.8pt; margin-bottom: 1.2px; }
      .svg-box { padding: 1px; margin: 1.2px 0; }
      .mcq-card { padding: 2.4px 5.0px; margin-bottom: 2.3px; font-size: 6.65pt; line-height: 1.13; }
      .mcq-ans { font-size: 6.45pt; }
    </style>"""

    p1_html = f"""{cheat_css_override}
<div class="grid2">
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M01 &amp; M02: Foundations, Models &amp; Revenue</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>E-Commerce &lt; E-Business:</b> E-Com = external online transactions; E-Bus = full ERP/SCM/HR/CRM.</li>
      <li><b>7 Traits:</b> Ubiquity, Global reach, Universal stds (`TCP/IP`), Richness, Interactivity, Info density, Personalization.</li>
      <li><b>Models:</b> <b>B2B (~80% vol, IndiaMART)</b> · B2C (Amazon) · C2C (OLX/eBay) · C2B (Upwork) · D2C (boAt) · G2C (IRCTC) · B2G (GeM).</li>
      <li><b>Mercantile &amp; Revenue:</b> Pre-Purchase -&gt; Consummation -&gt; Post-Purchase; Marketplace vs Inventory (FDI), Freemium, Dropship.</li>
    </ul>
  </div>
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M03 &amp; M04: Framework, 3-Tier &amp; Protocols</h2>{pb('MIMP')}</div>
    <table>
      <tr><th>Layer / Proto</th><th>Port / Standard</th><th>Role in E-Commerce</th></tr>
      <tr><td><b>Kalakota 4 Layers</b></td><td>I-Way/MM/Msg/Pay</td><td>Policy &amp; Stds govern; <b>ISOC/IETF/ICANN</b>, NSFNET</td></tr>
      <tr><td><b>HTTP / HTTPS / DNS</b></td><td>`80` / `443` / `53`</td><td>Web, TLS X.509 checkout, Domain -&gt; IP</td></tr>
      <tr><td><b>FTP / SMTP / API</b></td><td>`20-21` / `25-587`</td><td>Files, Order emails; <b>JSON</b> lighter than XML</td></tr>
      <tr><td><b>EDI + Corp Library</b></td><td><b>ANSI X12 / EDIFACT</b></td><td>Paperless ERP-ERP PO/Invoice via VAN/AS2</td></tr>
    </table>
    <ul class="pts">
      <li><b>3-Tier Web Architecture:</b> Browser UI -&gt; App Logic Server (`Cart/REST`) -&gt; ACID SQL + Cache.</li>
    </ul>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr"><h2>M05: Payment Gateway, UPI/NEFT/RTGS/IMPS &amp; Digital Cash</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_payment_gateway_flow()}</div>
  <ul class="pts">
    <li><b>Rails:</b> <b>UPI</b> (`1L`, 5L tax, VPA/QR, UPI Lite) · <b>IMPS</b> (Instant `5L`) · <b>NEFT</b> (24x7, 48 batches, no min) · <b>RTGS</b> (Real-Time, <b>Min `Rs 2L`</b>).</li>
    <li><b>Instruments:</b> Smart Card (`EMV` IC chip offline balance) · Chaum e-Cash (`Blind Signature`) · COD high RTO · Auth before `T+1` Settle.</li>
  </ul>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>M06: PKI Digital Signatures, SSL vs SET Dual Signature &amp; DMZ</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_ssl_vs_set_security()}</div>
  <ul class="pts">
    <li><b>Keys Math &amp; Threats:</b> Symm `N(N-1)/2` (`AES`, no non-repud) vs Asym `2N` (`RSA`); Phishing/Smishing/Vishing/MitM/PCI-DSS.</li>
  </ul>
</div>"""

    p2_html = f"""{cheat_css_override}
<div class="sec-card">
  <div class="sec-hdr"><h2>M04 &amp; M02 Visual Ref: Models + EDI Automated Exchange</h2>{pb('IMP')}</div>
  <div class="svg-box">{svg_edi_and_protocols()}</div>
  <table>
    <tr><th>Domain / Statute</th><th>Core Technical Rule / Section</th><th>Key Exam Distinction</th><th>Priority</th></tr>
    <tr><td><b>M07 Apps, SCM &amp; CRM</b></td><td>E-Retailing, E-Gov, E-Procurement (3-way match), Reverse Auction</td><td>EDI cuts <b>Bullwhip Effect</b>; Reverse Logistics = returns; Op vs Analytical CRM</td><td>{pcluster()}</td></tr>
    <tr><td><b>M08 Marketing &amp; Ops</b></td><td><b>SEO</b> (Organic free) vs <b>SEM</b> (Paid PPC); Affiliate (`CPA`); Funnel</td><td>`Conv% = Orders/Visits*100` · `Abandon% = 1 - Paid/Carts` · Last-mile = costliest</td><td>{pcluster()}</td></tr>
    <tr><td><b>M09 IT Act 2000 &amp; Laws</b></td><td>`Sec 4/5` (E-Rec/Sig), <b>`10A`</b> (E-Contract), <b>`66C`</b> (ID Theft), `79` (Safe Harbour)</td><td><b>CPA Rules 2020:</b> Country of origin, `48h/1mo` redress, no Dark Patterns; <b>DPDP 2023</b></td><td>{pcluster()}</td></tr>
    <tr><td><b>M09 GST &amp; Contracts</b></td><td><b>CGST Sec 52 TCS</b> (`0.5%` ECO), Clickwrap vs Browsewrap vs Shrinkwrap</td><td>Clickwrap (`I Agree`) strongest; Cybersquatting = trademark domain abuse</td><td>{pb('IMP')}</td></tr>
    <tr><td><b>M10 M-Com &amp; Trends</b></td><td><b>M-Commerce</b> (LBS Geofence, UPI Biometric), Social, Voice, <b>BOPIS</b></td><td>Omnichannel = synced app/web/store (`BOPIS`); Cloud auto-scale; Blockchain SC</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>Top 6 Verified High-Yield Concept &amp; Numerical Exam MCQs</h2>{pb('PYQ')}</div>
  <div class="mcq-2col">
    <div class="mcq-card"><b>Q1.</b> {pb('MIMP')} {srcbadge('BPSC TRE PYQ')} Which card payment protocol uses Dual Signatures so the Merchant CANNOT read customer card digits?<br>A) SSL/TLS &nbsp; <b>B) SET (Secure Electronic Transaction)</b> &nbsp; C) FTP &nbsp; D) HTTP<div class="mcq-ans">[OK] B) SET hashes PI &amp; OI separately ensuring mutual privacy between Merchant &amp; Bank.</div></div>
    <div class="mcq-card"><b>Q2.</b> {pb('MIMP')} {srcbadge('BPSC TRE PYQ')} Classification of `OLX / eBay`, `Amazon`, `IndiaMART`, and `boAt` respectively:<br><b>A) C2C, B2C, B2B, D2C</b> &nbsp; B) B2B, C2C, D2C, B2C &nbsp; C) G2C, B2B, B2C, C2C &nbsp; D) B2E only<div class="mcq-ans">[OK] A) B2B generates ~80% of all E-Commerce transaction value globally.</div></div>
    <div class="mcq-card"><b>Q3.</b> {pb('MIMP')} {srcbadge('STET / EDI')} Two leading international vs North American EDI syntax standards:<br>A) XML &amp; CSS &nbsp; <b>B) UN/EDIFACT (Global) &amp; ANSI X12 (US)</b> &nbsp; C) SMTP &amp; DNS &nbsp; D) HTML5<div class="mcq-ans">[OK] B) Automates ERP-to-ERP PO &amp; Invoice flow over VAN or AS2 (HTTPS).</div></div>
    <div class="mcq-card"><b>Q4.</b> {pb('MIMP')} {srcbadge('RBI Limits')} Minimum RTGS transfer vs Maximum IMPS single-tx cap &amp; key count for N=10 symmetric pairs:<br><b>A) RTGS Rs 2L, IMPS Rs 5L, 45 keys</b> &nbsp; B) RTGS Rs 100, IMPS 1L &nbsp; C) 20 keys &nbsp; D) 100 keys<div class="mcq-ans">[OK] A) Symm pairwise keys = N(N-1)/2 = 10*9/2 = 45 (Asymmetric PKI = 2N = 20).</div></div>
    <div class="mcq-card"><b>Q5.</b> {pb('MIMP')} {srcbadge('Indian Laws')} IT Act 2000 section validating E-Contracts &amp; CPA Rules 2020 grievance ack window:<br><b>A) Sec 10A &amp; 48 hours (resolve 1 month)</b> &nbsp; B) Sec 66C &amp; 1 year &nbsp; C) Sec 4 &amp; 90 days &nbsp; D) Sec 80<div class="mcq-ans">[OK] A) Sec 10A enforces e-contracts; Sec 66C penalizes identity theft; DPDP 2023 governs consent.</div></div>
    <div class="mcq-card"><b>Q6.</b> {pb('IMP')} {srcbadge('KPI Math')} 4,000 carts -> 1,000 paid orders (Rs 12L total). Compute Cart Abandonment % &amp; AOV:<br><b>A) 75% Abandonment &amp; Rs 1,200 AOV</b> &nbsp; B) 25% &amp; Rs 300 &nbsp; C) 50% &amp; Rs 2,000 &nbsp; D) 80% &amp; Rs 400<div class="mcq-ans">[OK] A) (4000-1000)/4000 = 75%; AOV = 12,00,000 / 1,000 = Rs 1,200.</div></div>
  </div>
</div>"""

    c_p1 = os.path.join(TEMP_DIR, "cheat_p1.pdf")
    c_p2 = os.path.join(TEMP_DIR, "cheat_p2.pdf")
    hdr = "BPSC TRE 4.0  |  Fundamentals of E-Commerce — Rapid Revision Cheat Book"
    render_batch([
        {
            "out_pdf": c_p1, "module_label": "RAPID REVISION CHEAT BOOK • PART 1 (M01–M06)",
            "doc_title": "Fundamentals of E-Commerce — 2-Page Master Cheat Sheet",
            "subtitle": "Models (B2B/B2C/C2C/D2C), Kalakota 4-Layer Framework, EDI/Ports, UPI/NEFT/RTGS/IMPS & SSL vs SET",
            "pill": "PAGE 1 OF 2 • QUICK REV", "ch_tag": "CH 01", "ch_prio": "MIMP",
            "header_short": hdr, "body_html": p1_html,
        },
        {
            "out_pdf": c_p2, "module_label": "RAPID REVISION CHEAT BOOK • PART 2 (M07–M11 & PYQs)",
            "doc_title": "EDI Flow, SCM/CRM, SEO/SEM, Indian Laws (IT/CPA/DPDP), Trends & MCQs",
            "subtitle": "EDI VAN/AS2, Bullwhip & Funnel KPIs, Sec 10A/66C, CGST TCS, M-Commerce BOPIS & Top MCQs",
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
        [1, "Part 1: Models, Framework, Protocols, Payments (UPI/RTGS) & Security (SSL vs SET)", 1],
        [1, "Part 2: EDI Flow, SCM/CRM, Marketing Funnel, Indian Laws, Trends & Top MCQs", 2],
    ])
    tmp_c = out_cheat_pdf + ".tmp.pdf"
    merged.save(tmp_c, garbage=4, deflate=True)
    merged.close()
    os.replace(tmp_c, out_cheat_pdf)


def main() -> None:
    os.makedirs(ECOM_DIR, exist_ok=True)
    if os.path.exists(TEMP_DIR):
        shutil.rmtree(TEMP_DIR, ignore_errors=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    mod_jobs = build_ecom_module_jobs()
    prep_jobs = _exam_prep_jobs()
    all_specs = mod_jobs + prep_jobs
    render_res = render_batch([j[2] for j in all_specs], max_workers=4)

    part_pages: list[tuple[str, str, str, int, int]] = []
    merged_body = pymupdf.open()
    merged_body.new_page()  # Reserve index 0 for Page-1 Clickable Portal
    for (toc_title, key, spec_dict), (pdf_path, npg) in zip(all_specs, render_res):
        if key.startswith("M") and int(key[1:3]) <= 10 and npg != 1:
            raise RuntimeError(f"Module {key} rendered to {npg} pages instead of 1 page!")
        start_page_1based = 1 + len(merged_body)
        with pymupdf.open(pdf_path) as d:
            merged_body.insert_pdf(d)
        part_pages.append((toc_title, key, spec_dict["out_pdf"], start_page_1based, npg))

    body_tmp = os.path.join(TEMP_DIR, "ecom_body_tmp.pdf")
    merged_body.save(body_tmp, garbage=4, deflate=True)
    merged_body.close()

    total_pages = 1 + sum(x[4] for x in part_pages)
    bdoc = pymupdf.open(body_tmp)

    def b_y(p_final: int, *needles: str, fallback: float = 0.0) -> float:
        return _find_y(bdoc, p_final, *needles, fallback=fallback)

    p_map = {x[1]: x[3] for x in part_pages}

    left_mods = [
        TocModule("01. Intro to E-Commerce", "1p", [
            TocLink("Evolution, 7 Traits & India ONDC", p_map["M01_Intro"], 0.0),
            TocLink("Traditional vs E-Com vs E-Business", p_map["M01_Intro"], b_y(p_map["M01_Intro"], "1.2 traditional"), True),
        ], "left"),
        TocModule("02. Business & Revenue Models", "1p", [
            TocLink("B2B/B2C/C2C/C2B/D2C/G2C & Mercantile", p_map["M02_Models"], 0.0),
            TocLink("Marketplace vs Inventory & Freemium", p_map["M02_Models"], b_y(p_map["M02_Models"], "2.2 platform"), True),
        ], "left"),
        TocModule("03. Framework & Architecture", "1p", [
            TocLink("Kalakota 4 Layers, I-Way & 3-Tier Web", p_map["M03_Framework"], 0.0),
            TocLink("Web Servers, ACID SQL & Scaling", p_map["M03_Framework"], b_y(p_map["M03_Framework"], "3.2 web servers"), True),
        ], "left"),
        TocModule("04. Infrastructure, Protocols & EDI", "1p", [
            TocLink("HTTP/HTTPS/FTP/SMTP & ANSI X12/EDIFACT", p_map["M04_Infra"], 0.0),
            TocLink("Intranet/Extranet, APIs & Digital Library", p_map["M04_Infra"], b_y(p_map["M04_Infra"], "4.2 intranet"), True),
        ], "left"),
        TocModule("05. Electronic Payment Systems", "1p", [
            TocLink("UPI, IMPS, NEFT, RTGS & Gateway Flow", p_map["M05_Payments"], 0.0),
            TocLink("Smart Cards, Chaum e-Cash, Auth & COD", p_map["M05_Payments"], b_y(p_map["M05_Payments"], "5.2 cards"), True),
        ], "left"),
        TocModule("06. E-Commerce Security & SET", "1p", [
            TocLink("Sym/Asym PKI, Digital Sig & SSL vs SET", p_map["M06_Security"], 0.0),
            TocLink("Phishing/MitM, DMZ Firewalls & PCI-DSS", p_map["M06_Security"], b_y(p_map["M06_Security"], "6.2 cyber"), True),
        ], "left"),
    ]
    right_mods = [
        TocModule("07. Apps, SCM, CRM & Fulfilment", "1p", [
            TocLink("E-Retailing, E-Auction, E-Gov & GeM", p_map["M07_Apps"], 0.0),
            TocLink("SCM Bullwhip, CRM & Reverse Logistics", p_map["M07_Apps"], b_y(p_map["M07_Apps"], "7.2 supply"), True),
        ], "right"),
        TocModule("08. Marketing & Business Ops", "1p", [
            TocLink("SEO/SEM, Affiliate, Email & Funnel", p_map["M08_Marketing"], 0.0),
            TocLink("Cart Abandonment, Last-Mile & ORM", p_map["M08_Marketing"], b_y(p_map["M08_Marketing"], "8.2 personalization"), True),
        ], "right"),
        TocModule("09. Legal, Tax & Ethics (India)", "1p", [
            TocLink("IT Act 2000, CPA 2020, DPDP 2023 & TCS", p_map["M09_Legal"], 0.0),
            TocLink("Clickwrap/Browsewrap & IPR Issues", p_map["M09_Legal"], b_y(p_map["M09_Legal"], "9.2 types"), True),
        ], "right"),
        TocModule("10. M-Commerce & Emerging Trends", "1p", [
            TocLink("M-Commerce, LBS & Omnichannel (BOPIS)", p_map["M10_Trends"], 0.0),
            TocLink("Social/Voice, AI, Cloud & Blockchain", p_map["M10_Trends"], b_y(p_map["M10_Trends"], "10.2 social"), True),
        ], "right"),
        TocModule("11. Exam Prep & 200-MCQ Suite", f"{total_pages - p_map['CH11_Master'] + 1}p", [
            TocLink("CH 11: Master Ports, Limits, Laws & Traps", p_map["CH11_Master"], 0.0),
            TocLink("CH 12: 30 Solved Protocol/Pay/KPI Drills", p_map["CH12_Drills"], 0.0),
            TocLink("CH 13: Verified PYQs, Checklist & Refs", p_map["CH13_PYQ_Refs"], 0.0),
            TocLink("CH 14: 100 Topic-Wise Solved MCQs", p_map["CH14_MCQs"], 0.0),
            TocLink("CH 15: 2 Full Mock Tests (100 Qs + Keys)", p_map["CH15_Mocks"], 0.0),
        ], "right"),
    ]

    spec = TocSpec(
        subject_tag="SUBJECT PRIORITY #16  •  FUNDAMENTALS OF E-COMMERCE",
        priority_label="TIER 3 • TRE & STET UNIT 14",
        doc_title="BPSC TRE 4.0 — E-Commerce Complete Study Material",
        subtitle="Models (B2B/B2C/C2C/D2C), Framework/3-Tier, EDI/Protocols, UPI/RTGS/Gateway, SSL vs SET & Indian Laws",
        summary_title="VERIFIED SYLLABUS SCOPE & COMPLETE EXAM ROADMAP",
        summary_body=(
            "Covers all 11 E-Commerce Modules: Evolution & India ONDC, B2B/B2C/C2C/D2C/Mercantile Models, "
            "Kalakota 4-Layer I-Way & 3-Tier, HTTP/HTTPS/EDI (X12/EDIFACT), UPI/IMPS/NEFT/RTGS/Smart Cards, "
            "PKI/SSL vs SET Dual Signature/DMZ, SCM/CRM, SEO/SEM, IT Act 2000/CPA 2020/DPDP 2023 & 200 MCQs."
        ),
        footer_subject="Fundamentals of E-Commerce",
        left_modules=left_mods,
        right_modules=right_mods,
        card_font_pt=6.85,
        compact=True,
    )

    toc_pdf = os.path.join(TEMP_DIR, "ecom_portal_toc.pdf")
    build_portal_toc_pdf(spec, total_pages=total_pages, out_toc_pdf=toc_pdf, top_right_tag="CH 01 • MIMP")

    bookmarks: list[list] = [[1, "Syllabus Portal & Clickable Navigation", 1]]
    for title, key, _, p_start, _ in part_pages:
        bookmarks.append([1, title, p_start])
    for mod in left_mods + right_mods:
        for lk in mod.links:
            if lk.is_subtopic:
                bookmarks.append([2, lk.label, lk.page_1based])

    bdoc.close()

    out_notes = os.path.join(ECOM_DIR, "ECom_Notes.pdf")
    stats = splice_portal_and_bookmarks(body_tmp, toc_pdf, bookmarks, out_pdf=out_notes)

    # Stamp true global 'Page X of N' across Pages 2..N of final consolidated PDF
    f_bld = pymupdf.Font(fontfile=CAMBRIA_BLD)
    ndoc = pymupdf.open(out_notes)
    ntot = len(ndoc)
    for pi in range(2, ntot + 1):
        pg = ndoc[pi - 1]
        r = pg.rect
        sh_bot = pg.new_shape()
        sh_bot.draw_rect(pymupdf.Rect(465.0, r.height - 24.5, r.width - 28.0, r.height - 4.0))
        sh_bot.finish(fill=(1.0, 1.0, 1.0), color=None)
        sh_bot.commit(overlay=True)
        p_str = f"Page {pi} of {ntot}"
        pw = f_bld.text_length(p_str, fontsize=7.8)
        tw_p = pymupdf.TextWriter(r)
        tw_p.append((r.width - 32 - pw, r.height - 14), p_str, font=f_bld, fontsize=7.8)
        tw_p.write_text(pg, color=(0.06, 0.16, 0.29), overlay=True)
    tmp_g = out_notes + ".globalpg.tmp.pdf"
    ndoc.save(tmp_g, garbage=4, deflate=True)
    ndoc.close()
    os.replace(tmp_g, out_notes)

    out_cheat = os.path.join(ECOM_DIR, "ECom_Cheat.pdf")
    _build_cheat_pdf(out_cheat)

    shutil.rmtree(TEMP_DIR, ignore_errors=True)
    print(f"DONE ECom_Notes -> {out_notes}: {stats}")
    with pymupdf.open(out_cheat) as cd:
        print(f"DONE ECom_Cheat -> {out_cheat}: pages={len(cd)}, toc={len(cd.get_toc())}")


if __name__ == "__main__":
    main()
