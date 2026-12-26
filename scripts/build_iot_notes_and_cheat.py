"""
Master Builder for BPSC TRE 4.0 IoT & Emerging Engineering Trends (14.IoT_and_Emerging_Trends/):
Outputs strictly inside f:/PDF Maker/BPSC TRE 4.0/14.IoT_and_Emerging_Trends/
  1. IoT_Notes.pdf  (Compact ~31-32 full pages: Page-1 2-Column Clickable Portal TOC +
                     Modules 01-13 [1p each] + Module 14 Exam Prep [CH 14 Master Matrices,
                     CH 15 30 Solved Protocol/Concept/Match Drills, CH 16 Verified PYQs & Refs,
                     CH 17 100 Topic MCQs, CH 18 2 Full Mock Tests [100 Qs + Keys]])
  2. IoT_Cheat.pdf  (Strictly 2 full A4 pages Rapid-Revision Cheat Book covering M01-M14 + SVGs)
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
from build_iot_modules import build_iot_module_jobs
from iot_notes_engine import (
    IOT_DIR,
    TEMP_DIR,
    _stamp_top_right,
    pbadge as pb,
    pcluster,
    render_batch,
    srcbadge,
)
from iot_question_bank import generate_iot_mcq_suite, generate_iot_solved_drills
from iot_svgs import (
    svg_blockchain_chain,
    svg_cloud_models_and_5vs,
    svg_iot_5layer_arch,
    svg_zigbee_protocol_stack,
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
        src_h = f"{srcbadge(src)} " if ("TRE" in src.upper() or "STET" in src.upper() or "IEEE" in src.upper() or "ZIGBEE" in src.upper()) else f"<span style='font-size:6.7pt;color:#475569'>[Practice · {html.escape(diff)}]</span> "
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
    drills = generate_iot_solved_drills()
    topic_100, mock1_50, mock2_50 = generate_iot_mcq_suite()
    jobs: list[tuple[str, str, dict]] = []

    # ── CH 14: Master Protocol/Cloud/Blockchain/XR Matrices & Full Forms ───────
    ch14_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>14.1 Master IoT, Cloud, AI, Blockchain &amp; XR Comparison Matrix</h2>
    <div class="hdr-badges">{pb('MIMP')} {pb('PYQ')}</div>
  </div>
  <table>
    <tr><th>Contrast Pair</th><th>Key Technical Distinction &amp; Numbers</th><th>Exam Trigger</th><th>Priority</th></tr>
    <tr><td><b>Zigbee / 802.15.4</b></td><td>PHY+MAC = IEEE 802.15.4 (`250 kbps` @ 2.4GHz, 16 ch; 40/20 sub-GHz)</td><td>NWK+APL (`APS`+`ZDO`) = Zigbee; Star/Tree/Mesh</td><td>{pcluster()}</td></tr>
    <tr><td><b>MQTT vs CoAP</b></td><td>MQTT = TCP Broker Pub/Sub (QoS 0/1/2) · CoAP = UDP REST + DTLS</td><td>MQTT Port `1883/8883`; CoAP Port `5683`</td><td>{pcluster()}</td></tr>
    <tr><td><b>IoT vs WoT &amp; IIoT</b></td><td>IoT = device net; WoT = Web layer (`HTML + HTTP`); IIoT = OT safety + <b>ARMET</b></td><td>4 Pillars: `M2M, RFID, WSN, SCADA`; DNA: `Device-Connect-Manage`</td><td>{pcluster()}</td></tr>
    <tr><td><b>IaaS vs PaaS vs SaaS</b></td><td>IaaS (VM/EC2) · PaaS (App Engine/Code) · SaaS (Gmail/Docs); + <b>Grid vs Cloud</b></td><td>Grid = 1 huge HPC task; Cloud = multi-tenant utility VMs</td><td>{pcluster()}</td></tr>
    <tr><td><b>Big Data 5 Vs &amp; ML</b></td><td>Volume, Velocity, Variety, Veracity, Value | `DL &lt; ML &lt; AI`</td><td>Supervised (labels), Unsupervised (clusters), RL (rewards)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Blockchain &amp; XR</b></td><td>`SHA-256` + `Prev Hash` (Genesis #0), PoW vs PoS, Smart Contracts</td><td>VR (100% virtual) · AR (overlay) · MR (anchored) in <b>XR</b></td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="grid2">
  <div class="box box-navy" style="margin-bottom:0">
    <h3>14.2 Must-Know Exam Full Forms</h3>
    <ul class="pts">
      <li><b>MQTT:</b> Message Queuing Telemetry Transport · <b>CoAP:</b> Constrained Application Protocol</li>
      <li><b>WSN / M2M:</b> Wireless Sensor Network / Machine-to-Machine</li>
      <li><b>SCADA:</b> Supervisory Control and Data Acquisition · <b>RFID:</b> Radio Frequency ID</li>
      <li><b>APS / ZDO:</b> Application Support Sublayer / Zigbee Device Objects</li>
      <li><b>BACnet / 6LoWPAN:</b> Building Automation &amp; Control Nets / IPv6 Low-Power WPAN</li>
      <li><b>SLAM / Cobot / XR:</b> Simultaneous Localization &amp; Mapping / Collab Robot / Extended Reality</li>
    </ul>
  </div>
  <div class="box box-amber" style="margin-bottom:0">
    <h3>14.3 Top 5 Exam Traps (BPSC TRE &amp; STET)</h3>
    <ul class="pts">
      <li><b>Trap 1:</b> Marking CoAP as TCP — <b>CoAP uses UDP</b> (4-byte header + DTLS)!</li>
      <li><b>Trap 2:</b> Thinking Zigbee End Devices route mesh packets — <b>they sleep &amp; NEVER route!</b></li>
      <li><b>Trap 3:</b> Mixing up 3-Layer vs 5-Layer IoT (5-Layer inserts Processing/Middleware + Business).</li>
      <li><b>Trap 4:</b> Confusing IaaS OS responsibility (in IaaS, <b>Customer patches Guest OS!</b>).</li>
      <li><b>Trap 5:</b> Assuming AR blocks the real world (VR blocks reality; AR/MR keep real view!).</li>
    </ul>
  </div>
</div>"""
    jobs.append(("14. Master Matrix & Full Forms", "CH14_Master", {
        "out_pdf": os.path.join(TEMP_DIR, "ch14.pdf"), "module_label": "MODULE 14 • EXAM PREP — MASTER MATRICES",
        "doc_title": "Chapter 14: Master IoT, Cloud, AI & Blockchain Matrices",
        "subtitle": "Protocol Benchmarks, 4 Pillars & DNA, Cloud/Grid, 5Vs, AR/VR/MR & High-Yield Traps",
        "header_short": "BPSC TRE 4.0  |  IoT & Trends  |  CH 14: Master Matrix",
        "pill": "HIGH-YIELD REVISION", "ch_tag": "CH 14", "ch_prio": "MIMP", "body_html": ch14_html,
    }))

    # ── CH 15: 30 Solved Concept, Protocol, Statement & Match Drills ───────────
    cards15 = []
    curr_grp = ""
    grp_names = {
        "M02 IoT DNA": "Group A: IoT Pillars, DCM DNA, 5-Layer Arch & Middleware Drills (Q1–Q5)",
        "M04 Zigbee": "Group B: Zigbee/802.15.4 Stack, Protocols, WoT, ARMET & Smart Grid (Q6–Q10)",
        "M08 Smart India": "Group C: Smart India, AI/ML/NLP & Big Data 5Vs Classification (Q11–Q15)",
        "M11 Cloud Models": "Group D: Cloud/Grid, Blockchain PoW/PoS, AR/VR/MR & Robotics (Q16–Q22)",
        "Statement": "Group E: Statement-Based & Match-the-Following Synthesis Drills (Q23–Q30)",
    }
    for num, mod_tag, prio, prompt, sol in drills:
        if mod_tag in grp_names and mod_tag != curr_grp:
            curr_grp = mod_tag
            cards15.append(f"<div class='grp-bar'>{html.escape(grp_names[mod_tag])}</div>")
        cards15.append(
            f"<div class='num-card'>"
            f"<div style='margin-bottom:1.2px'><strong>Drill {num}.</strong> {pb(prio)} "
            f"<span style='font-size:6.6pt;color:#6D28D9;font-weight:700'>[{html.escape(mod_tag)}]</span><br>"
            f"<b>Prompt:</b> {html.escape(prompt)}</div>"
            f"<div style='color:#0F294A'><b>Resolution:</b> {html.escape(sol)}</div></div>"
        )
    ch15_html = f"<div class='num-2col'>{''.join(cards15)}</div>"
    jobs.append(("15. 30 Solved Concept & Match Drills", "CH15_Drills", {
        "out_pdf": os.path.join(TEMP_DIR, "ch15.pdf"), "module_label": "MODULE 14 • EXAM PREP — 30 SOLVED DRILLS",
        "doc_title": "Chapter 15: 30 Solved Statement, Match-Pairs & Protocol Drills",
        "subtitle": "Structured Problem Solving across IEEE 802.15.4/Zigbee, WoT, ARMET, Cloud/Grid & Blockchain",
        "header_short": "BPSC TRE 4.0  |  IoT & Trends  |  CH 15: 30 Solved Drills",
        "pill": "30 SOLVED DRILLS", "ch_tag": "CH 15", "ch_prio": "IMP", "body_html": ch15_html,
    }))

    # ── CH 16: Verified PYQs, Revision Checklist & Authentic Technical Refs ────
    ch16_html = f"""
<div class="sec-card">
  <div class="sec-hdr">
    <h2>16.1 Verified Previous-Year Focus Concepts (BPSC TRE / Bihar STET Unit-12)</h2>
    <div class="hdr-badges">{pb('PYQ')} {pb('MIMP')}</div>
  </div>
  <table>
    <tr><th>Exam / Standard</th><th>Verified High-Yield Topic Focus</th><th>Exact Core Trigger Rule</th><th>Priority</th></tr>
    <tr><td><b>BPSC TRE (Emerging Tech)</b></td><td>Cloud Models (`IaaS/PaaS/SaaS`), Big Data `5 Vs`, Blockchain &amp; AR/VR</td><td>EC2=IaaS, AppEngine=PaaS, Gmail=SaaS; 5Vs + DL &sub; ML &sub; AI</td><td>{pcluster()}</td></tr>
    <tr><td><b>BPSC STET (Unit 12 IoT)</b></td><td>Four Pillars, IoT DNA (DCM), Web 3.0 View, 3/5-Layer Arch, ARMET</td><td>M2M/RFID/WSN/SCADA; Perception-&gt;Network-&gt;Middleware-&gt;App-&gt;Business</td><td>{pcluster()}</td></tr>
    <tr><td><b>IEEE / OASIS / IETF</b></td><td>IEEE 802.15.4 PHY/MAC (`250 kbps`), Zigbee `NWK/APS`, MQTT vs CoAP</td><td>Zigbee uses 802.15.4 bottom 2 layers; MQTT = TCP Pub/Sub; CoAP = UDP REST</td><td>{pcluster()}</td></tr>
    <tr><td><b>WoT &amp; Industrial</b></td><td>IoT vs WoT (`HTML + HTTP`), BACnet, Modbus, KNX, SCADA</td><td>WoT exposes devices as standard HTTP/JSON REST web resources</td><td>{pcluster()}</td></tr>
  </table>
  <div class="tip-box"><b>Zero-Fabrication Notice:</b> Recurring exam priorities align strictly with official `Master_Syllabus.pdf` &amp; `BPSC_TRE_4.0_Strategy.pdf`. All technical specifications align with IEEE, IETF, OASIS, and NIST publications; Mock &amp; Chapter questions labeled `[Practice]` are original full-syllabus drills.</div>
</div>

<div class="grid2">
  <div class="box box-green" style="margin-bottom:0">
    <h3>16.2 Last-Minute 10-Point Exam Checklist</h3>
    <ol class="pts">
      <li><b>4 Pillars:</b> M2M, RFID, WSN, SCADA | <b>IoT DNA:</b> Device, Connect, Manage.</li>
      <li><b>5-Layer IoT:</b> Perception, Network, Processing/Middleware, Application, Business.</li>
      <li><b>Zigbee:</b> IEEE 802.15.4 PHY+MAC (`2.4GHz 250kbps`, `CSMA/CA`), Star/Tree/Mesh, `APS`/`ZDO`.</li>
      <li><b>MQTT vs CoAP:</b> TCP Broker Pub/Sub (`1883`) vs UDP REST Req/Resp (`5683`, DTLS).</li>
      <li><b>Buildings/Factory:</b> BACnet (HVAC), Modbus (PLC), KNX (Home/Bldg), SCADA (ICS).</li>
      <li><b>WoT vs IoT:</b> WoT uses <b>HTML + HTTP</b> (2 Web Pillars) via Smart Gateway.</li>
      <li><b>ARMET IIoT:</b> Deductive synthesis + middleware runtime monitor vs False Data Injection.</li>
      <li><b>Cloud &amp; Big Data:</b> IaaS/PaaS/SaaS, Public/Private/Hybrid/Community, Grid vs Cloud, 5Vs.</li>
      <li><b>AI/Blockchain:</b> `DL &lt; ML &lt; AI` (nested), Sup/Unsup/RL; Genesis #0, `Prev Hash`, PoW vs PoS.</li>
      <li><b>XR &amp; Robotics:</b> VR (full virtual), AR (overlay), MR (anchored), Sensors+Controller+Actuators.</li>
    </ol>
  </div>
  <div class="box box-blue" style="margin-bottom:0">
    <h3>16.3 Authoritative Technical &amp; Academic References</h3>
    <ul class="pts">
      <li><b>IEEE 802.15.4 LR-WPAN Standard:</b> standards.ieee.org</li>
      <li><b>IETF IoT Standards (CoAP RFC 7252 / 6LoWPAN):</b> datatracker.ietf.org</li>
      <li><b>OASIS MQTT v5.0 Specification:</b> docs.oasis-open.org/mqtt</li>
      <li><b>NIST Cloud Computing Definition (SP 800-145):</b> csrc.nist.gov</li>
      <li><b>Connectivity Standards Alliance (Zigbee):</b> csa-iot.org</li>
      <li><b>GeeksforGeeks IoT, Cloud, Blockchain &amp; ML Guides:</b> geeksforgeeks.org</li>
      <li><b>TutorialsPoint &amp; W3Schools Cloud/AI Notes:</b> tutorialspoint.com</li>
      <li><b>Official BPSC &amp; Bihar STET Computer Science Syllabus:</b> bpsc.bihar.gov.in</li>
    </ul>
  </div>
</div>"""
    jobs.append(("16. Verified PYQs & References", "CH16_PYQ_Refs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch16.pdf"), "module_label": "MODULE 14 • EXAM PREP — PYQ & REFERENCES",
        "doc_title": "Chapter 16: Verified PYQ Map, Revision Checklist & References",
        "subtitle": "BPSC TRE/STET Unit-12 Alignment, 10-Point Revision Checklist & IEEE/IETF/NIST Sources",
        "header_short": "BPSC TRE 4.0  |  IoT & Trends  |  CH 16: PYQs & References",
        "pill": "PYQ VERIFIED • REFS", "ch_tag": "CH 16", "ch_prio": "PYQ", "body_html": ch16_html,
    }))

    # ── CH 17: 100 Unique Topic-Wise Solved MCQs ───────────────────────────────
    sec_blocks = []
    curr_mod_tag = ""
    mod_titles = {
        "M01": "M01: Emerging Engineering Trends & Industry 4.0",
        "M02": "M02: IoT Fundamentals, Four Pillars, DCM DNA & Web 3.0 View",
        "M03": "M03: IoT 3/5-Layer Architecture, Middleware & Security",
        "M04": "M04: IoT Protocols (IEEE 802.15.4, Zigbee, MQTT, CoAP, BACnet, Modbus)",
        "M05": "M05: Web of Things (WoT) & Cloud of Things (CoT)",
        "M06": "M06: Industrial IoT (IIoT), Industry 4.0 & ARMET Security",
        "M07": "M07: IoT Resource Management, Clustering & Smart Grid",
        "M08": "M08: Smart Cities, Agriculture, Healthcare & Disaster Applications",
        "M09": "M09: Artificial Intelligence, Machine Learning, Deep Learning & NLP",
        "M10": "M10: Big Data 5 Vs & Data Analytics Architecture",
        "M11": "M11: Cloud Service Models (IaaS/PaaS/SaaS), Deployments & Grid",
        "M12": "M12: Blockchain, Hashing, PoW/PoS & Smart Contracts",
        "M13": "M13: Immersive Experience (AR/VR/MR/XR) & Robotics",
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
    ch17_html = (
        "<style>.mcq-card{padding:2.9px 5.8px;margin-bottom:2.7px;font-size:7.3pt;line-height:1.17}.mcq-ans{font-size:7.05pt}</style>"
        f"{''.join(sec_blocks)}"
    )
    jobs.append(("17. 100 Topic-Wise MCQs", "CH17_MCQs", {
        "out_pdf": os.path.join(TEMP_DIR, "ch17.pdf"), "module_label": "MODULE 14 • EXAM PREP — 100 TOPIC MCQS",
        "doc_title": "Chapter 17: 100 Topic-Wise Solved MCQs (Easy · Mod · Hard)",
        "subtitle": "Complete 100-Question Bank across Modules 01–13 with Explanations",
        "header_short": "BPSC TRE 4.0  |  IoT & Trends  |  CH 17: 100 Topic MCQs",
        "pill": "100 SOLVED MCQS", "ch_tag": "CH 17", "ch_prio": "MIMP", "body_html": ch17_html,
    }))

    # ── CH 18: 2 Full-Length Mock Tests (50 Qs each = 100 Exam MCQs) ───────────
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

    ch18_html = (
        _mock_page(mock1_50, "Mock Test 01 (50 Exam-Level Questions — Full IoT & Trends Syllabus)")
        + "<div style='page-break-before:always'></div>"
        + _mock_page(mock2_50, "Mock Test 02 (50 Exam-Level Questions — Full IoT & Trends Syllabus)")
    )
    jobs.append(("18. 2 Full Mock Tests (100 Qs)", "CH18_Mocks", {
        "out_pdf": os.path.join(TEMP_DIR, "ch18.pdf"), "module_label": "MODULE 14 • EXAM PREP — 2 MOCK TESTS",
        "doc_title": "Chapter 18: 2 Full-Length Mock Tests (100 Qs + Keys)",
        "subtitle": "Two 50-Question Timed Simulated Papers + Verified 5-Column Answer Keys",
        "header_short": "BPSC TRE 4.0  |  IoT & Trends  |  CH 18: Mock Tests & Keys",
        "pill": "2 x 50 MOCK TESTS", "ch_tag": "CH 18", "ch_prio": "MIMP", "body_html": ch18_html,
    }))
    return jobs


def _build_cheat_pdf(out_cheat_pdf: str) -> None:
    """Render strictly 2 full A4 pages Rapid Revision Cheat Sheet covering M01-M14 + SVGs + Top MCQs."""
    cheat_css_override = """
    <style>
      body { font-size: 7.1pt; line-height: 1.14; }
      .banner { padding: 4.8px 10px; margin-bottom: 3.2px; }
      .banner h1 { font-size: 12.4pt; }
      .banner p { font-size: 7.0pt; }
      .sec-card { padding: 2.8px 5.5px; margin-bottom: 2.8px; }
      .sec-hdr h2 { font-size: 8.35pt; }
      table { font-size: 6.45pt; margin: 1.4px 0; }
      th, td { padding: 1.3px 2.8px; }
      ul.pts { margin: 1px 0 1.2px 12px; }
      ul.pts li { margin-bottom: 0.65px; }
      .grid2 { gap: 4px; margin-bottom: 2.8px; }
      .box { padding: 2.8px 4.8px; margin-bottom: 2.2px; }
      .box h3 { font-size: 7.65pt; margin-bottom: 1px; }
      .svg-box { padding: 1px; margin: 1.2px 0; }
      .mcq-card { padding: 2.1px 4.6px; margin-bottom: 2.2px; font-size: 6.45pt; line-height: 1.12; }
      .mcq-ans { font-size: 6.3pt; }
    </style>"""

    p1_html = f"""{cheat_css_override}
<div class="grid2">
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M01 &amp; M02: Industry 4.0, IoT Pillars &amp; DNA</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>Industry 1.0–4.0:</b> Steam -&gt; Electricity -&gt; PLC -&gt; <b>CPS + IIoT + AI + Digital Twin</b>.</li>
      <li><b>Sensors vs Actuators:</b> Read physical signal vs execute motion/valve.</li>
      <li><b>4 Pillars:</b> <b>M2M</b> (Devices), <b>RFID</b> (Objects), <b>WSN</b> (Transducers), <b>SCADA</b> (Controllers).</li>
      <li><b>DNA (DCM):</b> Device · Connect · Manage | <b>Web 3.0 View</b> + <b>Toolkit Approach</b>.</li>
    </ul>
  </div>
  <div class="sec-card" style="margin-bottom:0">
    <div class="sec-hdr"><h2>M05–M08: WoT, CoT, ARMET &amp; Smart Tech</h2>{pb('MIMP')}</div>
    <ul class="pts">
      <li><b>IoT vs WoT:</b> Device net vs Web App (<b>Two Pillars: HTML + HTTP</b>; Smart Gateway).</li>
      <li><b>Cloud of Things + SOA:</b> AWS/Azure IoT Hub + Mobile Cloud Offloading.</li>
      <li><b>IIoT &amp; ARMET:</b> Deterministic OT safety; Deductive design + middleware runtime monitor vs <b>FDI</b>.</li>
      <li><b>Apps &amp; Grid:</b> WSN Clustering, Smart Grid (AMI), EV OCPP, FASTag RFID, ICCCs.</li>
    </ul>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr"><h2>M03: 3-Layer &amp; 5-Layer IoT Architecture &amp; Middleware Functions</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_iot_5layer_arch()}</div>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>M04: IEEE 802.15.4, Zigbee (NWK/APS/ZDO), MQTT/CoAP &amp; Industrial Protocols</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_zigbee_protocol_stack()}</div>
  <table>
    <tr><th>Protocol</th><th>Transport / Port / Spec</th><th>Topology / Key Behavior / Security</th><th>Priority</th></tr>
    <tr><td><b>Zigbee / 802.15.4</b></td><td>PHY+MAC (`CSMA/CA`): 2.4GHz `250kbps` (16ch), 915 `40`, 868 `20`</td><td>Star/Tree/Mesh; Coordinator(1), Router, End Device(no route); AES-128</td><td>{pcluster()}</td></tr>
    <tr><td><b>MQTT vs CoAP</b></td><td>MQTT: <b>TCP</b> Broker (`1883/8883` TLS) · CoAP: <b>UDP</b> (`5683` DTLS)</td><td>MQTT: Pub/Sub (`QoS 0/1/2`) · CoAP: REST GET/POST/PUT/DELETE</td><td>{pcluster()}</td></tr>
    <tr><td><b>BACnet/Modbus/KNX</b></td><td>BACnet (HVAC) · Modbus (Serial/TCP PLC) · KNX (Home/Bldg)</td><td>Bridged via gateways into SCADA &amp; 6LoWPAN (IPv6 over 802.15.4)</td><td>{pcluster()}</td></tr>
  </table>
</div>"""

    p2_html = f"""{cheat_css_override}
<div class="sec-card">
  <div class="sec-hdr"><h2>M09–M11: Cloud Models (IaaS/PaaS/SaaS), Big Data 5Vs, Grid &amp; AI/ML/DL</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_cloud_models_and_5vs()}</div>
  <div class="grid2" style="margin-bottom:1px">
    <div class="box box-blue" style="margin-bottom:0">
      <h3>DL &lt; ML &lt; AI (Nested Hierarchy) &amp; NLP</h3>
      <ul class="pts">
        <li><b>Supervised:</b> Labeled data (Classif / Reg). <b>Unsupervised:</b> Unlabeled (`k-Means`). <b>RL:</b> Trial-reward policy.</li>
        <li><b>ANN / DL:</b> Input -&gt; Multi Hidden -&gt; Output (`ReLU`); <b>NLP</b> = translation, sentiment, speech; <b>AIoT</b> = TinyML edge smarts.</li>
      </ul>
    </div>
    <div class="box box-teal" style="margin-bottom:0">
      <h3>Grid vs Cloud &amp; NIST Deployments</h3>
      <ul class="pts">
        <li><b>Deployments:</b> Public, Private, Hybrid (private+burst), Community (consortium).</li>
        <li><b>Grid vs Cloud:</b> Collaborative HPC cluster for 1 huge job vs Multi-tenant elastic on-demand VMs/Storage.</li>
      </ul>
    </div>
  </div>
</div>

<div class="sec-card">
  <div class="sec-hdr"><h2>M12 &amp; M13: Blockchain Architecture, AR/VR/MR (XR) &amp; Robotics</h2>{pb('MIMP')}</div>
  <div class="svg-box">{svg_blockchain_chain()}</div>
  <table>
    <tr><th>Domain / Concept</th><th>Exact Definition &amp; Key Distinction</th><th>Priority</th></tr>
    <tr><td><b>VR vs AR vs MR (XR)</b></td><td><b>VR:</b> 100% isolated virtual world · <b>AR:</b> Digital overlay on real camera · <b>MR:</b> Spatially anchored/occluded holograms (`HoloLens`)</td><td>{pcluster()}</td></tr>
    <tr><td><b>Robotics &amp; Full Forms</b></td><td><b>Sensors</b> (LiDAR/IMU) + <b>Controller</b> + <b>Actuators</b>; Cobots &amp; AMRs (`SLAM`, `6-DOF`); `APS`, `ZDO`, `AMI`, `SCADA`, `FDI`</td><td>{pcluster()}</td></tr>
  </table>
</div>

<div class="sec-card" style="margin-bottom:0">
  <div class="sec-hdr"><h2>Top 6 High-Yield Verified Concept &amp; Protocol Exam MCQs</h2>{pb('PYQ')}</div>
  <div class="mcq-2col">
    <div class="mcq-card"><b>Q1.</b> {pb('MIMP')} {srcbadge('IEEE Spec')} Bottom two OSI layers beneath Zigbee (`2.4GHz = 250kbps`)?<br><b>A) IEEE 802.15.4</b> &nbsp; B) IEEE 802.11ax &nbsp; C) IEEE 802.3 &nbsp; D) HTTP/2<div class="mcq-ans">[OK] A) IEEE 802.15.4 defines PHY + MAC (CSMA/CA); Zigbee defines NWK + APL (APS/ZDO).</div></div>
    <div class="mcq-card"><b>Q2.</b> {pb('MIMP')} {srcbadge('BPSC TRE')} Transport &amp; messaging pattern for MQTT vs CoAP respectively?<br><b>A) TCP Pub/Sub vs UDP REST</b> &nbsp; B) UDP vs FTP &nbsp; C) Both TCP &nbsp; D) SMTP vs SQL<div class="mcq-ans">[OK] A) MQTT Broker runs on TCP (`1883`); CoAP runs lightweight REST over UDP (`5683` DTLS).</div></div>
    <div class="mcq-card"><b>Q3.</b> {pb('MIMP')} {srcbadge('STET U12')} Identify the Four Pillars of IoT &amp; Web of Things Two Pillars:<br><b>A) M2M/RFID/WSN/SCADA &amp; HTML/HTTP</b> &nbsp; B) SaaS/PaaS &amp; CSS &nbsp; C) PoW/PoS &nbsp; D) VR/AR<div class="mcq-ans">[OK] A) 4 IoT Pillars = M2M, RFID, WSN, SCADA; WoT reuses HTML + HTTP!</div></div>
    <div class="mcq-card"><b>Q4.</b> {pb('MIMP')} {srcbadge('Cloud')} AWS EC2 vs Heroku vs Gmail cloud service models respectively?<br><b>A) IaaS · PaaS · SaaS</b> &nbsp; B) SaaS · IaaS · PaaS &nbsp; C) PaaS · SaaS · Grid &nbsp; D) Only Grid<div class="mcq-ans">[OK] A) Infra (EC2) = IaaS; App platform (Heroku) = PaaS; Turnkey app (Gmail) = SaaS.</div></div>
    <div class="mcq-card"><b>Q5.</b> {pb('MIMP')} {srcbadge('Big Data & AI')} Which Big Data V checks trustworthiness &amp; what nests inside what?<br><b>A) Veracity &amp; DL inside ML inside AI</b> &nbsp; B) Volume &amp; AI inside DL &nbsp; C) Velocity &nbsp; D) Variety<div class="mcq-ans">[OK] A) Veracity = data accuracy/noise; Deep Learning is subset of ML inside AI.</div></div>
    <div class="mcq-card"><b>Q6.</b> {pb('MIMP')} {srcbadge('IIoT & DLT')} What prevents Blockchain history tampering &amp; what detects IIoT FDI?<br><b>A) SHA-256 Prev Hash &amp; ARMET Monitor</b> &nbsp; B) Plaintext SQL &nbsp; C) Unsecured Wi-Fi &nbsp; D) HTML<div class="mcq-ans">[OK] A) Hash chaining secures blocks; ARMET middleware runtime monitoring catches False Data Injection.</div></div>
  </div>
</div>"""

    c_p1 = os.path.join(TEMP_DIR, "cheat_p1.pdf")
    c_p2 = os.path.join(TEMP_DIR, "cheat_p2.pdf")
    hdr = "BPSC TRE 4.0  |  IoT & Emerging Trends — Rapid Revision Cheat Book"
    render_batch([
        {
            "out_pdf": c_p1, "module_label": "RAPID REVISION CHEAT BOOK • PART 1 (M01–M08)",
            "doc_title": "IoT & Emerging Trends — 2-Page Master Cheat Sheet",
            "subtitle": "Industry 4.0, 4 Pillars & DNA, 5-Layer IoT SVG, Zigbee/802.15.4 SVG, MQTT/CoAP, WoT & ARMET",
            "pill": "PAGE 1 OF 2 • QUICK REV", "ch_tag": "CH 01", "ch_prio": "MIMP",
            "header_short": hdr, "body_html": p1_html,
        },
        {
            "out_pdf": c_p2, "module_label": "RAPID REVISION CHEAT BOOK • PART 2 (M09–M14 & PYQs)",
            "doc_title": "Cloud, Big Data 5Vs, AI/ML/DL, Blockchain, AR/VR/MR & MCQs",
            "subtitle": "IaaS/PaaS/SaaS + 5Vs SVG, Grid vs Cloud, Blockchain SVG, XR Continuum & Top Verified MCQs",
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
        [1, "Part 1: IoT Pillars, 5-Layer Arch, Zigbee/802.15.4, Protocols, WoT & ARMET", 1],
        [1, "Part 2: Cloud, Big Data 5Vs, AI/ML/NLP, Blockchain, XR, Robotics & Top MCQs", 2],
    ])
    tmp_c = out_cheat_pdf + ".tmp.pdf"
    merged.save(tmp_c, garbage=4, deflate=True)
    merged.close()
    os.replace(tmp_c, out_cheat_pdf)


def main() -> None:
    os.makedirs(IOT_DIR, exist_ok=True)
    if os.path.exists(TEMP_DIR):
        shutil.rmtree(TEMP_DIR, ignore_errors=True)
    os.makedirs(TEMP_DIR, exist_ok=True)

    mod_jobs = build_iot_module_jobs()
    prep_jobs = _exam_prep_jobs()
    all_specs = mod_jobs + prep_jobs
    render_res = render_batch([j[2] for j in all_specs], max_workers=4)

    part_pages: list[tuple[str, str, str, int, int]] = []
    merged_body = pymupdf.open()
    merged_body.new_page()  # Reserve index 0 for Page-1 Clickable Portal
    for (toc_title, key, spec_dict), (pdf_path, npg) in zip(all_specs, render_res):
        if key.startswith("M") and int(key[1:3]) <= 13 and npg != 1:
            raise RuntimeError(f"Module {key} rendered to {npg} pages instead of 1 page!")
        start_page_1based = 1 + len(merged_body)
        with pymupdf.open(pdf_path) as d:
            merged_body.insert_pdf(d)
        part_pages.append((toc_title, key, spec_dict["out_pdf"], start_page_1based, npg))

    body_tmp = os.path.join(TEMP_DIR, "iot_body_tmp.pdf")
    merged_body.save(body_tmp, garbage=4, deflate=True)
    merged_body.close()

    total_pages = 1 + sum(x[4] for x in part_pages)
    bdoc = pymupdf.open(body_tmp)

    def b_y(p_final: int, *needles: str, fallback: float = 0.0) -> float:
        return _find_y(bdoc, p_final, *needles, fallback=fallback)

    p_map = {x[1]: x[3] for x in part_pages}

    left_mods = [
        TocModule("01. Emerging Engineering Trends", "1p", [
            TocLink("Industry 1.0–4.0, CS Role & Digital Transf", p_map["M01_Trends"], 0.0),
        ], "left"),
        TocModule("02. IoT Fundamentals & DNA", "1p", [
            TocLink("Sensors/Actuators, 4 Pillars & DCM DNA", p_map["M02_IoTFund"], 0.0),
            TocLink("Web 3.0 View & Toolkit Approach", p_map["M02_IoTFund"], b_y(p_map["M02_IoTFund"], "2.2 web 3.0"), True),
        ], "left"),
        TocModule("03. IoT Arch & Middleware", "1p", [
            TocLink("3-Layer & 5-Layer IoT Architectures", p_map["M03_Arch"], 0.0),
            TocLink("Middleware Functions & Interoperability", p_map["M03_Arch"], b_y(p_map["M03_Arch"], "3.2 role"), True),
        ], "left"),
        TocModule("04. IoT Protocols & Zigbee", "1p", [
            TocLink("IEEE 802.15.4, Zigbee (NWK/APS/ZDO)", p_map["M04_Protocols"], 0.0),
            TocLink("MQTT, CoAP, BACnet, Modbus, KNX & RFID", p_map["M04_Protocols"], b_y(p_map["M04_Protocols"], "4.2 iot, m2m"), True),
        ], "left"),
        TocModule("05. Web & Cloud of Things", "1p", [
            TocLink("IoT vs WoT & Two Pillars of Web", p_map["M05_WoT_Cloud"], 0.0),
            TocLink("Multitier WoT, CoT, SOA & Mobile Cloud", p_map["M05_WoT_Cloud"], b_y(p_map["M05_WoT_Cloud"], "5.2 unified"), True),
        ], "left"),
        TocModule("06. IIoT, Industry 4.0 & ARMET", "1p", [
            TocLink("IoT vs IIoT & Industrie 4.0 Features", p_map["M06_IIoT"], 0.0),
            TocLink("4 Security Layers & ARMET Runtime", p_map["M06_IIoT"], b_y(p_map["M06_IIoT"], "6.2 iiot security"), True),
        ], "left"),
        TocModule("07. Resource Mgmt & Smart Grid", "1p", [
            TocLink("Clustering, Agents, Smart Grid & EV", p_map["M07_Resource"], 0.0),
        ], "left"),
    ]
    right_mods = [
        TocModule("08. Smart IoT Applications", "1p", [
            TocLink("Smart Cities, Agri, Health, FASTag", p_map["M08_Apps"], 0.0),
        ], "right"),
        TocModule("09. AI, ML, Deep Learning & NLP", "1p", [
            TocLink("DL inside ML inside AI, Sup/Unsup/RL & ANN", p_map["M09_AI_ML"], 0.0),
            TocLink("NLP Applications & AIoT Automation", p_map["M09_AI_ML"], b_y(p_map["M09_AI_ML"], "9.2 natural language"), True),
        ], "right"),
        TocModule("10. Big Data & 5Vs Analytics", "1p", [
            TocLink("5 Vs, Structured vs Unstruct & Streaming", p_map["M10_BigData"], 0.0),
        ], "right"),
        TocModule("11. Cloud & Grid Computing", "1p", [
            TocLink("NIST Features, IaaS/PaaS/SaaS & Deploy", p_map["M11_Cloud"], 0.0),
            TocLink("Grid Architecture vs Cloud Computing", p_map["M11_Cloud"], b_y(p_map["M11_Cloud"], "11.2 grid computing"), True),
        ], "right"),
        TocModule("12. Blockchain & DLT", "1p", [
            TocLink("Hash Chaining, PoW vs PoS & Smart Contr", p_map["M12_Blockchain"], 0.0),
        ], "right"),
        TocModule("13. Immersive XR & Robotics", "1p", [
            TocLink("VR vs AR vs MR (XR) & AI Robotics/SLAM", p_map["M13_XR_Robotics"], 0.0),
        ], "right"),
        TocModule("14. Exam Prep & 200-MCQ Suite", f"{total_pages - p_map['CH14_Master'] + 1}p", [
            TocLink("CH 14: Master Matrix, Full Forms & Traps", p_map["CH14_Master"], 0.0),
            TocLink("CH 15: 30 Solved Statement/Match Drills", p_map["CH15_Drills"], 0.0),
            TocLink("CH 16: Verified PYQs, Checklist & Refs", p_map["CH16_PYQ_Refs"], 0.0),
            TocLink("CH 17: 100 Topic-Wise Solved MCQs", p_map["CH17_MCQs"], 0.0),
            TocLink("CH 18: 2 Full Mock Tests (100 Qs + Keys)", p_map["CH18_Mocks"], 0.0),
        ], "right"),
    ]

    spec = TocSpec(
        subject_tag="SUBJECT PRIORITY #14  •  IoT & EMERGING ENGINEERING TRENDS",
        priority_label="TIER 3 • 2/80 Qs TRE & STET U12",
        doc_title="BPSC TRE 4.0 — IoT & Emerging Trends Complete Study Material",
        subtitle="IoT 5-Layer/Zigbee 802.15.4, WoT, ARMET, Cloud/Grid, Big Data 5Vs, AI/ML/DL, Blockchain & XR",
        summary_title="VERIFIED SYLLABUS SCOPE & COMPLETE EXAM ROADMAP",
        summary_body=(
            "Covers 100% of Modules 01–14: Four Pillars (M2M/RFID/WSN/SCADA), DCM DNA, Web 3.0 View, "
            "Zigbee/802.15.4/MQTT/CoAP/BACnet/Modbus/KNX, IoT vs WoT, IIoT ARMET, Cloud (IaaS/PaaS/SaaS) vs Grid, "
            "Big Data 5Vs, AI/ML/NLP, Blockchain PoW/PoS, AR/VR/MR & Robotics, plus 30 Solved Drills & 200 MCQs."
        ),
        footer_subject="IoT & Emerging Trends",
        left_modules=left_mods,
        right_modules=right_mods,
        card_font_pt=6.85,
        compact=True,
    )

    toc_pdf = os.path.join(TEMP_DIR, "iot_portal_toc.pdf")
    build_portal_toc_pdf(spec, total_pages=total_pages, out_toc_pdf=toc_pdf, top_right_tag="CH 01 • MIMP")

    bookmarks: list[list] = [[1, "Syllabus Portal & Clickable Navigation", 1]]
    for title, key, _, p_start, _ in part_pages:
        bookmarks.append([1, title, p_start])
    for mod in left_mods + right_mods:
        for lk in mod.links:
            if lk.is_subtopic:
                bookmarks.append([2, lk.label, lk.page_1based])

    bdoc.close()

    out_notes = os.path.join(IOT_DIR, "IoT_Notes.pdf")
    stats = splice_portal_and_bookmarks(body_tmp, toc_pdf, bookmarks, out_pdf=out_notes)

    out_cheat = os.path.join(IOT_DIR, "IoT_Cheat.pdf")
    _build_cheat_pdf(out_cheat)

    shutil.rmtree(TEMP_DIR, ignore_errors=True)
    print(f"DONE IoT_Notes -> {out_notes}: {stats}")
    with pymupdf.open(out_cheat) as cd:
        print(f"DONE IoT_Cheat -> {out_cheat}: pages={len(cd)}, toc={len(cd.get_toc())}")


if __name__ == "__main__":
    main()
