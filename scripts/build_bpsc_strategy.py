"""
Builds f:\\PDF Maker\\BPSC TRE 4.0\\Strategy\\BPSC_TRE_4.0_Strategy.pdf
Comprehensive Strategic Blueprint & Predictive Analysis based on BPSC TRE 1.0, 2.0, 3.0 & STET.
Clearly distinguishes ACTUAL PYQ DATA vs PREDICTED TRE 4.0 forecasts.
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
from bpsc_tre4_engine import BASE_CSS, TEMP_DIR, _pil_font, _uri, render_html_to_pdf

BASE_OUT = r"f:\PDF Maker\BPSC TRE 4.0"


def make_strategy_comparison_chart(out_png: str) -> str:
    """2x supersampled Actual PYQ Avg (TRE 1.0-3.0) vs Predicted TRE 4.0 Weightage chart."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    rows = [
        ("Programming (Python/C++) & OOP", 13.3, 13),
        ("Data Structures & Algorithms", 10.7, 11),
        ("Operating Systems", 8.0, 8),
        ("Computer Networks", 7.0, 7),
        ("DBMS (Design, Norm & ACID)", 5.7, 6),
        ("Structured Query Language (SQL)", 5.3, 5),
        ("Digital Logic & Num Systems", 5.0, 5),
        ("Computer Org & Architecture", 4.7, 4),
        ("Software Engineering", 4.0, 4),
        ("Data Handling (Pandas & Plot)", 3.7, 4),
        ("Theory of Computation (TOC)", 3.0, 3),
        ("Society, Law & Cyber Ethics", 2.3, 2),
        ("Web Tech / IoT & Trends (2Q ea)", 2.0, 2),
        ("AI (1.3) / ECom & MM (1.0 ea)", 1.1, 1),
    ]
    W, H = 1120 * S, (95 + len(rows) * 32) * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(15 * S, bold=True)
    f_lbl = _pil_font(11 * S, bold=True)
    f_tck = _pil_font(10 * S, bold=False)

    dr.text((W // 2, 20 * S), "ACTUAL PYQ Avg (TRE 1.0–3.0)  vs  PREDICTED TRE 4.0 Expected Questions (Out of 80)", font=f_ttl, fill="#1E1B4B", anchor="mm")
    leg = [("#1E40AF", "ACTUAL PYQ Avg (TRE 1.0–3.0 Observed)"), ("#EA580C", "PREDICTED TRE 4.0 Forecast (Expected Qs)")]
    lx = 240 * S
    for col, txt in leg:
        dr.rectangle([lx, 40 * S, lx + 14 * S, 53 * S], fill=col)
        dr.text((lx + 20 * S, 46 * S), txt, font=f_tck, fill="#1E293B", anchor="lm")
        lx += 340 * S

    x0, y0, x1, y1 = 305 * S, 64 * S, W - 45 * S, H - 32 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)
    mx = 15
    for g in range(0, mx + 1, 3):
        gx = x0 + int((g / mx) * (x1 - x0))
        dr.line([(gx, y0), (gx, y1)], fill="#E2E8F0", width=S)
        dr.text((gx, y1 + 12 * S), f"{g} Q", font=f_tck, fill="#475569", anchor="mm")

    row_h = (y1 - y0) / len(rows)
    for i, (nm, actual_avg, pred) in enumerate(rows):
        ry = y0 + i * row_h
        if i > 0:
            dr.line([(x0, ry), (x1, ry)], fill="#E2E8F0", width=S)
        dr.text((x0 - 10 * S, ry + row_h / 2), nm, font=f_lbl, fill="#0F172A", anchor="rm")
        bh = max(4 * S, int((row_h - 8 * S) / 2.2))
        ya = ry + (row_h - 2 * bh - 2 * S) / 2
        w1 = int((actual_avg / mx) * (x1 - x0))
        w2 = int((pred / mx) * (x1 - x0))
        dr.rectangle([x0, ya, x0 + w1, ya + bh], fill="#1E40AF")
        dr.text((x0 + w1 + 5 * S, ya + bh / 2), f"{actual_avg:.1f}", font=_pil_font(9 * S, bold=True), fill="#1E40AF", anchor="lm")
        dr.rectangle([x0, ya + bh + 2 * S, x0 + w2, ya + 2 * bh + 2 * S], fill="#EA580C")
        dr.text((x0 + w2 + 5 * S, ya + bh * 1.5 + 2 * S), f"{pred}Q", font=_pil_font(9 * S, bold=True), fill="#C2410C", anchor="lm")

    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def make_tier_donut_bar(out_png: str) -> str:
    """Visual Tier 1 / Tier 2 / Tier 3 80-mark Priority Allocation bar."""
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    W, H = 560 * S, 230 * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_ttl = _pil_font(13 * S, bold=True)
    f_val = _pil_font(14 * S, bold=True)
    f_lbl = _pil_font(11 * S, bold=True)

    dr.text((W // 2, 18 * S), "PREDICTED TRE 4.0: 80 Marks by Priority Tier", font=f_ttl, fill="#1E1B4B", anchor="mm")
    bars = [
        ("Tier 1\n(7 Must-Win)", 55, "#DC2626"),
        ("Tier 2\n(7 PG Diffs)", 21, "#D97706"),
        ("Tier 3\n(3 Quick-Win)", 4, "#059669"),
    ]
    x0, y0, x1, y1 = 45 * S, 44 * S, W - 25 * S, H - 44 * S
    dr.line([(x0, y1), (x1, y1)], fill="#64748B", width=2 * S)
    bw = 86 * S
    gap = (x1 - x0 - 3 * bw) / 4
    mx = 60
    for i, (lbl, val, col) in enumerate(bars):
        bx = x0 + gap + i * (bw + gap)
        bh = int((val / mx) * (y1 - y0 - 16 * S))
        dr.rectangle([bx, y1 - bh, bx + bw, y1], fill=col)
        pct = round(val / 80 * 100, 1)
        dr.text((bx + bw // 2, y1 - bh - 12 * S), f"{val}Q ({pct}%)", font=f_val, fill=col, anchor="mm")
        for li, line in enumerate(lbl.splitlines()):
            dr.text((bx + bw // 2, y1 + (13 + li * 13) * S), line, font=f_lbl, fill="#1E293B", anchor="mm")

    im.resize((560, 230), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def main():
    d_strat = os.path.join(BASE_OUT, "Strategy")
    os.makedirs(d_strat, exist_ok=True)
    out_pdf = os.path.join(d_strat, "BPSC_TRE_4.0_Strategy.pdf")

    c1 = make_strategy_comparison_chart(os.path.join(TEMP_DIR, "strat_comp.png"))
    c2 = make_tier_donut_bar(os.path.join(TEMP_DIR, "strat_tier.png"))

    extra_css = BASE_CSS + """
      .tag-act { background: #DBEAFE; color: #1E40AF; font-weight: 800; padding: 1px 6px; border-radius: 4px; font-size: 7.2pt; text-transform: uppercase; letter-spacing: 0.3px; display: inline-block; }
      .tag-pred { background: #FFEDD5; color: #C2410C; font-weight: 800; padding: 1px 6px; border-radius: 4px; font-size: 7.2pt; text-transform: uppercase; letter-spacing: 0.3px; display: inline-block; }
      .th-act { background: #1E3A8A !important; border-color: #1E3A8A !important; }
      .th-pred { background: #C2410C !important; border-color: #C2410C !important; }
      .mcq-box { background: #F8FAFC; border: 1px solid #CBD5E1; border-left: 3.5px solid #EA580C; border-radius: 6px; padding: 5px 8px; margin-bottom: 5px; font-size: 8.1pt; page-break-inside: avoid; }
      .mcq-ans { color: #065F46; font-weight: 700; margin-top: 2px; font-size: 7.8pt; }
    """

    # Topic-wise table rows sorted DESCENDING by Actual PYQ Avg Marks (TRE 1.0-3.0)
    topics = [
        ("1.Programming_and_OOP", "Programming (Python/C++) & OOP", 14, 13, 13, 13, "Tier 1", "Heavy code tracing, slicing, OOP inheritance order", "for..else traps, mutable defaults, runtime polymorphism"),
        ("2.Data_Structures_and_Algorithms", "Data Structures & Algorithms", 10, 11, 11, 11, "Tier 1", "BST traversals, Sorting worst/avg, Postfix, AVL", "AVL rotations, Recurrences, BFS vs DFS, Floyd-Warshall"),
        ("3.Operating_Systems", "Operating Systems", 8, 8, 8, 8, "Tier 1", "FCFS/SJF scheduling, Paging vs Seg, Deadlocks", "Coffman Deadlocks, Belady's FIFO Anomaly, Semaphores, DMA"),
        ("4.Computer_Networks", "Computer Networks", 7, 7, 7, 7, "Tier 1", "Ports, OSI layers, Hubs/Switch/Router, Topologies", "CIDR /n subnet host math, CSMA/CD vs CA, TCP vs UDP"),
        ("5.Database_Management_System", "DBMS (Design, Norm & ACID)", 6, 5, 6, 6, "Tier 1", "Super/Candidate/FK keys, Degree/Cardinality, 1NF-3NF", "BCNF LHS superkey proofs, Conflict Serializability, 2PL"),
        ("6.SQL", "Structured Query Language (SQL)", 5, 6, 5, 5, "Tier 1", "WHERE vs HAVING, DELETE vs TRUNCATE, LIKE wildcards", "1-indexed SUBSTR/INSTR, COUNT(*) NULLs, ROUND(-k)"),
        ("7.Digital_Logic", "Digital Logic & Number Systems", 5, 5, 5, 5, "Tier 1", "Base conversions, De Morgan, Universal gates, 3-var K-Map", "4-var K-Map, Mod-N Flip-Flops, Mux/Decoder counts"),
        ("8.Computer_Organization_and_Architecture", "Computer Org & Architecture", 5, 5, 4, 4, "Tier 2", "Bit..PB ladder, PC/IR/MAR/MDR, SRAM vs DRAM, Translators", "2^n Address space, Hamming parity bits, Cache EAT, RISC"),
        ("9.Software_Engineering", "Software Engineering", 4, 4, 4, 4, "Tier 2", "Waterfall vs Spiral vs Prototype, Black vs White testing", "McCabe V(G)=E-N+2, Cohesion vs Coupling order, SEI CMM 1-5"),
        ("10.Data_Handling_using_Pandas", "Data Handling (Pandas & Plot)", 3, 4, 4, 4, "Tier 2", "Series NaN alignment, head(), loc vs iloc slicing", "Boolean &/| masks, read_csv/to_csv flags, plt.hist bins"),
        ("11.Theory_of_Computation", "Theory of Computation (TOC)", 3, 3, 3, 3, "Tier 2", "Chomsky Hierarchy matching, DFA vs NFA power", "CFL intersection/complement non-closure, CNF steps, Halting"),
        ("12.Society_Law_and_Ethics", "Society, Law & Cyber Ethics", 3, 2, 2, 2, "Tier 3", "Footprints, Virus/Worm/Trojan, IPR terms, Plagiarism", "IT Act 2000 Sec 66C/66D, GPL Copyleft vs MIT, E-waste"),
        ("13.Web_Technologies", "Web Technologies", 2, 2, 2, 2, "Tier 2", "HTML tables/tags, XML vs HTML, HTTP GET vs POST", "CSS specificity (#id>.cls), JS === vs ==, DOM, Git/Node"),
        ("14.IoT_and_Emerging_Trends", "IoT & Emerging Technologies", 2, 2, 2, 2, "Tier 2", "SaaS/PaaS/IaaS cloud models, Big Data 5Vs, AR vs VR", "IEEE 802.15.4/Zigbee, MQTT vs CoAP, Blockchain, IoT vs WoT"),
        ("15.Artificial_Intelligence", "Artificial Intelligence", 1, 1, 2, 2, "Tier 2", "A* f(n)=g(n)+h(n), Hill Climbing traps, MYCIN", "Admissibility h<=h*, Forward vs Backward chaining, STRIPS"),
        ("16.E_Commerce", "Fundamentals of E-Commerce", 1, 1, 1, 1, "Tier 3", "B2B vs B2C vs C2C, SSL vs SET dual signature", "EDI standards (UN/EDIFACT, X12), Smart cards, DMZ"),
        ("17.Multimedia", "Multimedia Systems", 1, 1, 1, 1, "Tier 3", "JPEG vs PNG, RGB vs CMYK, Raster vs Vector", "Nyquist 44.1kHz audio, MIDI vs MP3, Morphing vs Tweening"),
    ]
    assert sum(x[2] for x in topics) == 80
    assert sum(x[3] for x in topics) == 80
    assert sum(x[4] for x in topics) == 80
    assert sum(x[5] for x in topics) == 80

    tbl_rows = []
    for i, (fdr, nm, q1, q2, q3, q4, tier, act, pred) in enumerate(topics, 1):
        avg = round((q1 + q2 + q3) / 3.0, 1)
        pct = round(q4 / 80 * 100, 1)
        tcls = "badge-hi" if tier == "Tier 1" else ("badge-md" if tier == "Tier 2" else "badge-lo")
        tbl_rows.append(
            f"<tr><td style='text-align:center;padding:1.5px 3px'>{i}</td>"
            f"<td style='padding:1.5px 4px'><strong>{nm}</strong> <code style='font-size:6.6pt'>{fdr}/</code></td>"
            f"<td style='text-align:center;padding:1.5px 3px;background:#EFF6FF'>{q1}</td>"
            f"<td style='text-align:center;padding:1.5px 3px;background:#EFF6FF'>{q2}</td>"
            f"<td style='text-align:center;padding:1.5px 3px;background:#EFF6FF'>{q3}</td>"
            f"<td style='text-align:center;padding:1.5px 3px;background:#EFF6FF;font-weight:700;color:#1E40AF'>{avg}</td>"
            f"<td style='text-align:center;padding:1.5px 3px;background:#FFF7ED;font-weight:800;color:#C2410C'>{q4} ({pct}%)</td>"
            f"<td style='text-align:center;padding:1.5px 3px'><span class='{tcls}'>{tier}</span></td>"
            f"<td style='padding:1.5px 4px;font-size:6.9pt'><span class='tag-act'>ACT:</span> {act}<br><span class='tag-pred'>PRED:</span> {pred}</td></tr>"
        )
    tbl_rows.append(
        "<tr style='background:#EEF2FF;font-weight:800'><td colspan='2' style='padding:2px 4px'>TOTAL CORE CS (PART III)</td>"
        "<td style='text-align:center;padding:2px 3px'>80</td><td style='text-align:center;padding:2px 3px'>80</td><td style='text-align:center;padding:2px 3px'>80</td>"
        "<td style='text-align:center;padding:2px 3px;color:#1E40AF'>80.0</td><td style='text-align:center;padding:2px 3px;color:#C2410C'>80 (100%)</td>"
        "<td style='text-align:center;padding:2px 3px'>All</td><td style='font-size:6.9pt;padding:2px 4px'>+ Part II GS (40Q: Math/Reason/GK/Sci/INM) = <strong>120 Merit</strong></td></tr>"
    )

    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{extra_css}</style></head><body>
  <div class="banner">
    <div class="banner-top">
      <span>BPSC TRE 4.0 PGT COMPUTER SCIENCE (CLASSES 11–12)  •  STRATEGIC COMMAND BLUEPRINT</span>
      <span class="pill">ACTUAL PYQs (1.0–3.0) vs PREDICTED TRE 4.0</span>
    </div>
    <h1>BPSC TRE 4.0 Exam Strategy, PYQ Forensic &amp; Prediction Guide</h1>
    <p>Evidence-Based Analysis separating Observed BPSC TRE 1.0 (Aug '23), 2.0 (Dec '23) &amp; 3.0 (Jul '24) Trends from Predicted TRE 4.0 Weightage, Probable Questions &amp; 60-Day Study Plan</p>
  </div>

  <div class="kpi-row">
    <div class="kpi"><div class="k-lbl"><span class="tag-act">Actual</span> Merit Split</div><div class="k-val" style="font-size:11.2pt">80 CS + 40 GS</div></div>
    <div class="kpi"><div class="k-lbl"><span class="tag-act">Actual</span> Historical UR Cutoff</div><div class="k-val" style="font-size:11.2pt">~65–75 / 120</div></div>
    <div class="kpi orange"><div class="k-lbl"><span class="tag-pred">Predicted</span> Safe Score</div><div class="k-val" style="font-size:11.2pt">75+ / 120 Marks</div></div>
    <div class="kpi green"><div class="k-lbl"><span class="tag-pred">Predicted</span> Tier-1 Share</div><div class="k-val" style="font-size:11.2pt">55 / 80 (68.8%)</div></div>
  </div>

  <div class="card">
    <h2>1. Exam Evolution &amp; Data Legend (<span class="tag-act">Actual PYQ Data</span> vs <span class="tag-pred">Predicted TRE 4.0</span>)</h2>
    <div class="two-col" style="margin-bottom:6px">
      <div class="formula-strip" style="margin:0;border-left-color:#1E40AF;background:#EFF6FF">
        <span class="tag-act">Actual Observed Trends (TRE 1.0 → 2.0 → 3.0)</span><br>
        • <strong>TRE 1.0 (Aug 2023):</strong> NCERT fundamentals + SQL/CN basics.<br>
        • <strong>TRE 2.0 (Dec 2023):</strong> Sharp jump to UG/PG depth — CPU scheduling numericals, Normalization FD checks, Row-Major arrays &amp; K-Maps.<br>
        • <strong>TRE 3.0 (Jul 2024):</strong> Analytical traps! Heavy code tracing (`for..else`, `**`), Pandas `loc`/`NaN`, 1-indexed MySQL `SUBSTR`, TOC &amp; **5-Option 'E' decoys**!
      </div>
      <div class="callout" style="margin:0">
        <span class="tag-pred">Predicted TRE 4.0 Shift &amp; Cutoff Forecast</span><br>
        • <strong>Difficulty Forecast:</strong> Moderate-High analytical focus merging <strong>NCERT Class 11–12 traps</strong> with <strong>STET Unit-I PG theory</strong> (TOC closures, AVL, BCNF, 2PL, AI/IoT).<br>
        • <strong>Merit Target:</strong> Because Part I (30Q Language) is qualifying only, final merit uses <strong>120 marks (80 CS + 40 GS)</strong>. Aim for <strong>52+ in CS</strong> &amp; <strong>24+ in GS</strong> (= <strong>76+ Safe UR</strong>).
      </div>
    </div>
    <div class="chart-grid">
      <div class="chart-wrap"><img src="{_uri(c1)}" alt="Actual vs Predicted Chart"/></div>
      <div class="chart-wrap"><img src="{_uri(c2)}" alt="Tier Breakdown Chart"/></div>
    </div>
  </div>

  <div class="card" style="page-break-before: always;">
    <h2>2. Topic-Wise Actual PYQ Marks (TRE 1.0–3.0) vs Predicted TRE 4.0 Weightage (80 Core CS)</h2>
    <table style="font-size:7.1pt;line-height:1.14">
      <tr>
        <th style="width:3%">#</th>
        <th style="width:23%">Subject &amp; Folder</th>
        <th class="th-act" style="width:5%;text-align:center">1.0</th>
        <th class="th-act" style="width:5%;text-align:center">2.0</th>
        <th class="th-act" style="width:5%;text-align:center">3.0</th>
        <th class="th-act" style="width:6%;text-align:center">Avg</th>
        <th class="th-pred" style="width:9%;text-align:center">4.0 Pred</th>
        <th style="width:7%;text-align:center">Tier</th>
        <th style="width:37%">Observed Actual Focus vs Predicted TRE 4.0 Shift</th>
      </tr>
      {''.join(tbl_rows)}
    </table>
  </div>

  <div class="card" style="page-break-before: always;">
    <h2>3. <span class="tag-act">Actual PYQ Forensic</span> Frequently Asked &amp; Repeated Concepts (TRE 1.0, 2.0 &amp; 3.0)</h2>
    <table style="font-size:8.0pt;line-height:1.3">
      <tr><th style="width:16%">Subject</th><th style="width:44%">Exact Concept Repeated Across Cycles (1.0 / 2.0 / 3.0)</th><th style="width:40%">Verified Answer Key &amp; Option D/E Trap Pattern</th></tr>
      <tr><td><strong>Programming / OOP</strong></td><td>C++ Constructor/Destructor call order in inheritance; Python `y = x` vs `y = x[:]` aliasing &amp; string/list negative slicing `[::-1]`.</td><td>Constructors run <strong>Base→Derived</strong>, Destructors <strong>Derived→Base</strong>; `is` tests `id()` while `==` tests value!</td></tr>
      <tr><td><strong>DBMS &amp; SQL</strong></td><td>Finding highest Normal Form (`2NF vs 3NF vs BCNF`); `COUNT(*)` vs `COUNT(col)` on NULL rows; `WHERE` vs `HAVING`; `DELETE` vs `TRUNCATE`.</td><td><code>COUNT(*)</code> includes NULLs; `WHERE` rejects aggregate functions! Option E traps put invalid SQL syntax alongside valid queries.</td></tr>
      <tr><td><strong>Data Structures</strong></td><td>Reconstructing tree / finding Postorder from Inorder + Preorder; Infix→Postfix conversion; Worst vs Average sorting complexity (`Quick` vs `Merge`).</td><td>QuickSort worst = <code>O(n^2)</code> (already sorted); Merge/Heap = <code>O(n log n)</code>; BST Inorder ALWAYS yields sorted ascending!</td></tr>
      <tr><td><strong>Operating Systems</strong></td><td>Average Waiting Time in FCFS/SJF; Deadlock Coffman 4 conditions &amp; Banker's safe sequence; Page replacement anomalies.</td><td>Belady's Anomaly happens ONLY in <strong>FIFO</strong>; Paging suffers Internal Frag ONLY; Segmentation suffers External!</td></tr>
      <tr><td><strong>Computer Networks</strong></td><td>OSI 7-Layer ↔ Device matching (Hub L1, Switch L2, Router L3, Gateway L7); TCP/UDP port numbers (`25 SMTP`, `110 POP3`, `53 DNS`); Mesh links.</td><td>Mesh links = <code>n(n-1)/2</code>; Option D ("More than one") tests protocols using <em>both</em> TCP &amp; UDP (like DNS 53!).</td></tr>
      <tr><td><strong>Digital Logic</strong></td><td>Decimal fractional binary (`25.625`); Minimum NAND/NOR gates for XOR; 3-var K-Map reduction; Universal Gate properties.</td><td>XOR needs <strong>4 NAND</strong> or <strong>5 NOR</strong>; 2's complement has single zero representation (`-2^(n-1)` to `+2^(n-1)-1`).</td></tr>
      <tr><td><strong>Pandas / SE / TOC</strong></td><td>Pandas `loc` vs `iloc` stop bounds; Waterfall vs Spiral Risk model; Cohesion best vs Coupling worst; Chomsky Type-3/2/1/0 machine pairing.</td><td><code>loc</code> includes stop label, <code>iloc</code> excludes; Spiral = Risk Analysis; Functional Cohesion (best), Data Coupling (best).</td></tr>
    </table>
  </div>

  <div class="two-col">
    <div class="card">
      <h2>4. High-Priority Hit List for TRE 4.0</h2>
      <ul class="pts">
        <li><span class="badge-hi">TIER 1 (55 Qs · 68.8%)</span> <strong>Must-Master Core:</strong> Programming &amp; OOP (`1.Programming_and_OOP` 13Q), DSA Trees/Sort/Stack (`2.Data_Structures_and_Algorithms` 11Q), Operating Systems Scheduling/Deadlocks/VM (`3.Operating_Systems` 8Q), CN OSI/Ports/Subnetting (`4.Computer_Networks` 7Q), DBMS Keys/BCNF/ACID + SQL Functions (`5–6` 11Q), Digital Logic K-Maps/Gates (`7` 5Q).</li>
        <li><span class="badge-md">TIER 2 (21 Qs · 26.2%)</span> <strong>Rank Boosters (PG Depth):</strong> COA Cache/Hamming (`8` 4Q), SE Testing/CMM/V(G) (`9` 4Q), Pandas `loc`/`NaN` (`10` 4Q), TOC Closures/Halting (`11` 3Q), Web CSS/JS/XML (`13` 2Q), IoT/Cloud (`14` 2Q), AI Search/Chaining (`15` 2Q).</li>
        <li><span class="badge-lo">TIER 3 (4 Qs · 5.0%)</span> <strong>Zero-Math Quick Wins:</strong> Society, Law &amp; Ethics (`12` 2Q — IT Act Sec 66C/D, GPL), E-Commerce (`16` 1Q — SET/EDI), Multimedia (`17` 1Q — Nyquist/MIDI/CMYK).</li>
      </ul>
    </div>
    <div class="card">
      <h2>5. <span class="tag-pred">Predicted TRE 4.0</span> Expected Question Patterns</h2>
      <ul class="pts">
        <li><strong>Pattern A — Code Snippet Tracing (8–10 Qs):</strong> Output traps mixing Python `2**3**2`, mutable default list `def f(x, L=[])`, or C++ virtual override dispatch.</li>
        <li><strong>Pattern B — 5-Option 'D/E' Traps (~25–30% paper!):</strong> "More than one of the above" (Option D) &amp; "None of the above" (Option E) targeting subtle boundary cases (`between`, `loc`, `BCNF`).</li>
        <li><strong>Pattern C — Direct Numericals (10–12 Qs):</strong> `/26` or `/27` Subnet hosts, 2D Array Row-Major address, Postfix eval, SJF avg waiting time, Hamming `2^r >= m+r+1`, McCabe `E-N+2`.</li>
        <li><strong>Pattern D — STET-Infused Theory (8–10 Qs):</strong> Expect more questions from STET Units 8–13 (CFL non-closure, Moore vs Mealy length, IEEE 802.15.4, STRIPS planning).</li>
      </ul>
    </div>
  </div>

  <div class="card" style="page-break-before: always;">
    <h2>6. <span class="tag-pred">Predicted TRE 4.0</span> 12 High-Probability Practice Questions (With Option D/E Traps!)</h2>
    <div class="two-col">
      <div>
        <div class="mcq-box"><strong>Q1 [Python]:</strong> Output of <code>for i in range(3): break</code> followed by <code>else: print("Done")</code>?<br>A) Done &nbsp; B) 0 Done &nbsp; C) Error &nbsp; D) More than one &nbsp; E) None of the above
          <div class="mcq-ans">Ans: (E) None of the above (Prints nothing! `else` skips when `break` triggers).</div></div>
        <div class="mcq-box"><strong>Q2 [SQL]:</strong> Given marks = `[10, NULL, 20, NULL]`, what is <code>AVG(marks), COUNT(*)</code>?<br>A) 7.5, 4 &nbsp; B) 15, 2 &nbsp; C) 15, 4 &nbsp; D) 7.5, 2 &nbsp; E) None of the above
          <div class="mcq-ans">Ans: (C) 15, 4 (`AVG` sums 30 / 2 non-NULL = 15; `COUNT(*)` counts all 4 rows!).</div></div>
        <div class="mcq-box"><strong>Q3 [Pandas]:</strong> If <code>df</code> has index <code>['a','b','c','d']</code>, rows in <code>df.loc['a':'c']</code> vs <code>df.iloc[0:2]</code>?<br>A) 3, 2 &nbsp; B) 2, 2 &nbsp; C) 3, 3 &nbsp; D) 4, 2 &nbsp; E) None of the above
          <div class="mcq-ans">Ans: (A) 3, 2 (`loc` includes `'c'` → 3 rows; `iloc[0:2]` excludes index 2 → 2 rows).</div></div>
        <div class="mcq-box"><strong>Q4 [DBMS]:</strong> Which Normal Form ALWAYS preserves dependencies AND ensures lossless join?<br>A) 1NF &nbsp; B) 2NF &nbsp; C) 3NF &nbsp; D) More than one of the above &nbsp; E) BCNF
          <div class="mcq-ans">Ans: (D) More than one (1NF, 2NF &amp; 3NF all preserve deps; BCNF can lose dep preservation!).</div></div>
        <div class="mcq-box"><strong>Q5 [CN]:</strong> Usable host IP addresses in a <code>/27</code> subnet mask?<br>A) 32 &nbsp; B) 30 &nbsp; C) 62 &nbsp; D) 14 &nbsp; E) None of the above
          <div class="mcq-ans">Ans: (B) 30 (Host bits = 32 − 27 = 5 → 2^5 − 2 = 30 usable hosts).</div></div>
        <div class="mcq-box"><strong>Q6 [OS]:</strong> Which page replacement algorithm is immune to Belady's Anomaly?<br>A) FIFO &nbsp; B) LRU &nbsp; C) Optimal &nbsp; D) More than one of the above &nbsp; E) None
          <div class="mcq-ans">Ans: (D) More than one of the above (Both LRU &amp; Optimal are stack algorithms — zero Belady!).</div></div>
      </div>
      <div>
        <div class="mcq-box"><strong>Q7 [Digital Logic]:</strong> Flip-flops needed to build a MOD-14 ripple counter?<br>A) 3 &nbsp; B) 4 &nbsp; C) 7 &nbsp; D) 14 &nbsp; E) None of the above
          <div class="mcq-ans">Ans: (B) 4 (2^3=8 &lt; 14 &lt;= 2^4=16 → needs 4 Flip-Flops).</div></div>
        <div class="mcq-box"><strong>Q8 [DSA]:</strong> Which traversal of a Binary Search Tree yields keys in ascending sorted order?<br>A) Preorder &nbsp; B) Postorder &nbsp; C) Level-order &nbsp; D) Inorder &nbsp; E) None
          <div class="mcq-ans">Ans: (D) Inorder (LNR visits Left &lt; Root &lt; Right recursively).</div></div>
        <div class="mcq-box"><strong>Q9 [TOC]:</strong> Context-Free Languages (CFL) are NOT closed under:<br>A) Union &nbsp; B) Intersection &nbsp; C) Complement &nbsp; D) More than one &nbsp; E) Kleene*
          <div class="mcq-ans">Ans: (D) More than one of the above (CFL fails BOTH Intersection AND Complement!).</div></div>
        <div class="mcq-box"><strong>Q10 [AI]:</strong> A* search (`f(n)=g(n)+h(n)`) is guaranteed Optimal when:<br>A) h(n) &gt; h*(n) &nbsp; B) h(n) &lt;= h*(n) &nbsp; C) g(n) = 0 &nbsp; D) BFS used &nbsp; E) None
          <div class="mcq-ans">Ans: (B) h(n) &lt;= h*(n) (Admissible heuristic never overestimates true goal cost!).</div></div>
        <div class="mcq-box"><strong>Q11 [SE]:</strong> Which represents the BEST module Cohesion &amp; BEST Coupling pair?<br>A) Logical, Control &nbsp; B) Coincidental, Content &nbsp; C) Functional, Data &nbsp; D) Temporal, Stamp &nbsp; E) None
          <div class="mcq-ans">Ans: (C) Functional Cohesion (High) &amp; Data Coupling (Low).</div></div>
        <div class="mcq-box"><strong>Q12 [IoT/Cloud]:</strong> Which protocol forms the physical/MAC layer standard for Zigbee?<br>A) IEEE 802.3 &nbsp; B) IEEE 802.11 &nbsp; C) IEEE 802.15.4 &nbsp; D) IEEE 802.16 &nbsp; E) None
          <div class="mcq-ans">Ans: (C) IEEE 802.15.4 (802.3 = Ethernet, 802.11 = Wi-Fi, 802.16 = WiMAX).</div></div>
      </div>
    </div>
  </div>

  <div class="card">
    <h2>7. Topic-Wise Preparation Strategy, 60-Day Study Plan &amp; Exam-Hall Execution</h2>
    <div class="two-col">
      <div>
        <h2 style="font-size:9.8pt;margin-top:0">60-Day Phased Roadmap (3 Hours/Day CS + 1 Hour GS)</h2>
        <table>
          <tr><th>Phase</th><th>Days</th><th>Subjects &amp; Focus Target</th></tr>
          <tr><td><strong>Phase 1:<br>Tier-1 Core</strong></td><td><strong>Days 1–30</strong></td><td><code>1.Programming_and_OOP</code> (8d), <code>2.Data_Structures_and_Algorithms</code> (7d), <code>3.Operating_Systems</code> (4d), <code>4.Computer_Networks</code> (4d), <code>5.Database_Management_System</code> &amp; <code>6.SQL</code> (5d), <code>7.Digital_Logic</code> (2d) → Locks ~55/80 CS marks!</td></tr>
          <tr><td><strong>Phase 2:<br>Tier 2 &amp; 3</strong></td><td><strong>Days 31–45</strong></td><td><code>8.COA</code> &amp; <code>9.SE</code> (4d), <code>10.Data_Handling_using_Pandas</code> (3d), <code>11.TOC</code> &amp; <code>13.Web</code> (3d), <code>14.IoT</code> &amp; <code>15.AI</code> (3d), Tier-3 <code>12.Ethics/16.ECom/17.Multimedia</code> (2d) → Locks remaining 25 CS marks!</td></tr>
          <tr><td><strong>Phase 3:<br>Mocks &amp; PYQ</strong></td><td><strong>Days 46–60</strong></td><td>Solve full TRE 1.0, 2.0, 3.0 &amp; STET PYQs under 150-min timer; daily 2-subject <code>_Cheat.pdf</code> drills + <strong>5-Option 'D/E' error log</strong>!</td></tr>
        </table>
      </div>
      <div>
        <h2 style="font-size:9.8pt;margin-top:0">150-Minute Exam-Hall Strategy &amp; Daily Routine</h2>
        <ul class="pts">
          <li><strong>Daily Split (4 Hrs):</strong> 90 min New Topic Notes (`*_Notes.pdf`) · 60 min Output/SQL/Numerical Drill · 45 min Part-II GS (Math/Reason/Bihar GK) · <strong>45 min Night Rapid-Fire Revision (`*_Cheat.pdf`)</strong>!</li>
          <li><strong>Part I Language (15 mins):</strong> Finish first safely — need only 9/30 (30%) qualifying marks; zero over-investment!</li>
          <li><strong>Part III Core CS (85 mins):</strong> Attempt in 2 passes — Pass 1: all direct theory &amp; formulas in 35 mins; Pass 2: code tracing, K-Map, subnetting &amp; SQL numericals in 50 mins!</li>
          <li><strong>Part II GS (40 mins + 10 min OMR Check):</strong> Prioritize Elementary Math &amp; Reasoning first (high accuracy), never leave any bubble blank (no negative marking!).</li>
          <li><strong>Option-E Protocol:</strong> Before marking A/B/C, actively test if a <em>second</em> option also holds true (→ D) or a boundary value breaks the rule (→ E)!</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="card">
    <h2>8. Final 15-Day Sprint &amp; Topic-Wise Cheat-Sheet Revision Schedule</h2>
    <table>
      <tr><th style="width:18%">Sprint Window</th><th style="width:48%">Subjects &amp; Folders to Cycle Daily</th><th style="width:34%">Targeted Action Item</th></tr>
      <tr><td><strong>Days 46–50 (Top-4 Priority)</strong></td><td><code>1.Programming_and_OOP</code>, <code>2.Data_Structures_and_Algorithms</code>, <code>3.Operating_Systems</code>, <code>4.Computer_Networks</code></td><td>Dry-run 25 code snippets, Sort/Tree Big-O, Deadlocks &amp; /27 Subnets</td></tr>
      <tr><td><strong>Days 51–55 (DB/SQL/Core)</strong></td><td><code>5.Database_Management_System</code>, <code>6.SQL</code>, <code>7.Digital_Logic</code>, <code>8.COA</code>, <code>10.Pandas</code></td><td>Revise BCNF/2PL, 15 SQL queries, K-Maps, Cache EAT &amp; `loc` vs `iloc`</td></tr>
      <tr><td><strong>Days 56–58 (Rank 9–17)</strong></td><td><code>9.SE</code>, <code>11.TOC</code>, <code>12.Ethics</code>, <code>13.Web</code>, <code>14.IoT</code>, <code>15.AI</code>, <code>16.ECom</code>, <code>17.Multimedia</code></td><td>Memorize CMM/McCabe, TOC Closure table, IT Act 2000 &amp; A*</td></tr>
      <tr><td><strong>Days 59–60 (Calm Recall)</strong></td><td><strong>ALL 17 <code>*_Cheat.pdf</code> Files + Weak Error Log</strong></td><td>Light 3-hour rapid formula scan; zero new topics before exam!</td></tr>
    </table>
  </div>
</body></html>"""

    pages = render_html_to_pdf(
        html, out_pdf,
        "BPSC TRE 4.0 PGT Computer Science  |  Strategy, PYQ Analysis (1.0–3.0) & Prediction Guide",
        "bpsc_tre4_strategy",
    )
    print(f"Built {out_pdf} ({pages} pages)")


if __name__ == "__main__":
    main()
