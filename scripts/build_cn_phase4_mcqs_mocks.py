"""Phase 4 CN Builder: Folder 24 (550+ Topic-Wise Solved MCQs + 200 Mixed Practice) & Folder 25 (10 Mock Tests x 50 Qs = 500 Qs)."""
from __future__ import annotations
import html
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cn_notes_engine import NOTES_ROOT, render_batch, pbadge, srcbadge
from cn_question_bank import generate_cn_mcq_bank

TOPIC_NAMES = {
    "01": "Introduction to Computer Networks",
    "02": "Network Topologies",
    "03": "OSI Reference Model",
    "04": "TCP/IP Reference Model",
    "05": "Physical Layer",
    "06": "Data Link Layer & Error/Flow Control",
    "07": "Medium Access Control (ALOHA/CSMA/CDMA)",
    "08": "Ethernet & LAN Technologies",
    "09": "Network Layer (IPv4, Subnetting, CIDR, IPv6)",
    "10": "Routing Algorithms & Protocols (RIP/OSPF/BGP)",
    "11": "Transport Layer (TCP & UDP)",
    "12": "Congestion Control & Traffic Shaping",
    "13": "Application Layer & Ports",
    "14": "Network Security & Cryptography",
    "15": "Wireless & Mobile Networks",
    "16": "Network Devices & Domains",
    "17": "Network Performance & QoS",
    "18": "Network Standards & Header Sizes",
    "19": "Emerging Networking (SDN/IoT/Edge)",
    "20": "Network Troubleshooting CLI & Wireshark",
}
LETTERS = ["A", "B", "C", "D"]


def _diff_badge(d: str) -> str:
    cls = {"Basic": "b-low", "Intermediate": "b-med", "Advanced": "b-high", "BPSC TRE Level": "b-imp"}.get(d, "b-med")
    return f"<span class='badge {cls}'>{html.escape(d)}</span>"


def _mcq_card(qnum: int, q: tuple, show_ans: bool = True) -> str:
    tid, qtype, diff, prio, src, stem, opts, ans_i, expl = q
    opt_html = "".join(
        f"<span style='display:inline-block;width:48.5%;margin:1px 1% 1px 0;vertical-align:top'>"
        f"<strong>({LETTERS[k]})</strong> {html.escape(str(opts[k]))}</span>"
        for k in range(4)
    )
    ans_block = ""
    if show_ans:
        ans_block = (
            f"<div class='mcq-ans'>Ans: ({LETTERS[ans_i]}) {html.escape(str(opts[ans_i]))} "
            f"<span style='font-weight:400;color:#334155'>— {html.escape(expl)}</span></div>"
        )
    return f"""<div class='mcq'>
      <div style='margin-bottom:2px'>
        <strong>Q{qnum}.</strong>
        <span style='font-size:7.2pt;color:#475569'>[Topic {tid}: {html.escape(TOPIC_NAMES[tid])}]</span>
        {pbadge(prio)} {_diff_badge(diff)} {srcbadge(src)}
        <span class='badge b-sup'>{html.escape(qtype)}</span>
      </div>
      <div style='margin-bottom:2px'>{html.escape(stem)}</div>
      <div style='font-size:8.0pt;color:#1E293B'>{opt_html}</div>
      {ans_block}
    </div>"""


def build_phase4() -> list[tuple[str, int]]:
    all_qs = generate_cn_mcq_bank(seed=2027)
    by_topic: dict[str, list[tuple]] = defaultdict(list)
    for q in all_qs:
        by_topic[q[0]].append(q)

    # Disjoint partition: >=550 Topic Solved MCQs, 200 Mixed Practice, 500 Mock Questions (total >= 1250)
    topic_pool: list[tuple] = []
    remaining_pool: list[tuple] = []
    caps = {
        "01": 5, "02": 22, "03": 4, "04": 3, "05": 60, "06": 75, "07": 36,
        "08": 4, "09": 120, "10": 22, "11": 28, "12": 45, "13": 14, "14": 40,
        "15": 3, "16": 26, "17": 26, "18": 14, "19": 3, "20": 4,
    }
    for tid in sorted(TOPIC_NAMES.keys()):
        items = by_topic[tid]
        c = min(caps[tid], len(items))
        topic_pool.extend(items[:c])
        remaining_pool.extend(items[c:])

    if len(topic_pool) < 550:
        need = 550 - len(topic_pool)
        topic_pool.extend(remaining_pool[:need])
        remaining_pool = remaining_pool[need:]

    rem_by_topic: dict[str, list[tuple]] = defaultdict(list)
    for q in remaining_pool:
        rem_by_topic[q[0]].append(q)
    interleaved: list[tuple] = []
    t_keys = sorted(rem_by_topic.keys())
    while any(rem_by_topic[k] for k in t_keys):
        for k in t_keys:
            if rem_by_topic[k]:
                interleaved.append(rem_by_topic[k].pop(0))

    assert len(interleaved) >= 700, f"Need 700 for Mixed+Mocks, got {len(interleaved)}"
    mixed_qs = interleaved[:200]
    mock_qs = interleaved[200:700]

    seen = set()
    for grp in (topic_pool, mixed_qs, mock_qs):
        for q in grp:
            assert q[5] not in seen, f"Duplicate stem: {q[5]}"
            seen.add(q[5])

    topic_groups = [
        ("01_MCQs_Topics_01_to_05_Intro_Topologies_OSI_TCPIP_Physical.pdf", ["01", "02", "03", "04", "05"],
         "Topic-Wise Solved MCQs: Intro, Topologies, OSI, TCP/IP & Physical Layer"),
        ("02_MCQs_Topics_06_to_08_DLL_CRC_Hamming_MAC_Ethernet.pdf", ["06", "07", "08"],
         "Topic-Wise Solved MCQs: Data Link, CRC/Hamming, ARQ, ALOHA/CSMA & Ethernet"),
        ("03_MCQs_Topics_09_to_10_IPv4_Subnetting_Frag_Routing.pdf", ["09", "10"],
         "Topic-Wise Solved MCQs: IPv4 Addressing, Subnetting, CIDR, Fragmentation & Routing"),
        ("04_MCQs_Topics_11_to_13_Transport_Congestion_Application.pdf", ["11", "12", "13"],
         "Topic-Wise Solved MCQs: TCP/UDP, BDP, Congestion Control & Application Protocols"),
        ("05_MCQs_Topics_14_to_17_Security_Wireless_Devices_Performance.pdf", ["14", "15", "16", "17"],
         "Topic-Wise Solved MCQs: Security (RSA/DH), Wireless, Devices/Domains & Performance"),
        ("06_MCQs_Topics_18_to_20_Standards_Emerging_Troubleshooting.pdf", ["18", "19", "20"],
         "Topic-Wise Solved MCQs: Standards/Ports, SDN/IoT & Troubleshooting CLI"),
    ]

    jobs: list[dict] = []
    f24 = os.path.join(NOTES_ROOT, "24_Topic_Wise_MCQ")
    by_t_tp: dict[str, list[tuple]] = defaultdict(list)
    for q in topic_pool:
        by_t_tp[q[0]].append(q)

    gq = 1
    for fname, tids, title in topic_groups:
        blocks = []
        sub_c = 0
        for tid in tids:
            t_items = by_t_tp[tid]
            sub_c += len(t_items)
            blocks.append(
                f"<div class='sec-card'><div class='sec-hdr'><h2>Topic {tid}: {html.escape(TOPIC_NAMES[tid])} "
                f"({len(t_items)} Solved MCQs)</h2></div></div>"
            )
            for item in t_items:
                blocks.append(_mcq_card(gq, item, show_ans=True))
                gq += 1
        jobs.append({
            "out_pdf": os.path.join(f24, fname),
            "module_label": "FOLDER 24: TOPIC-WISE MCQ BANK",
            "pill": f"{sub_c} SOLVED MCQs",
            "doc_title": title,
            "subtitle": f"Verified BPSC TRE 4.0 Question Bank ({sub_c} questions) with Priority, Difficulty, Source & Explanations",
            "body_html": "\n".join(blocks),
        })

    # Mixed Practice 200 Questions
    m_q_blocks = []
    m_key_rows = []
    for idx, q in enumerate(mixed_qs, 1):
        m_q_blocks.append(_mcq_card(idx, q, show_ans=False))
        m_key_rows.append(
            f"<tr><td><strong>Q{idx}</strong></td><td>Topic {q[0]}</td>"
            f"<td><strong>({LETTERS[q[7]]})</strong> {html.escape(str(q[6][q[7]]))}</td>"
            f"<td>{html.escape(q[8])}</td></tr>"
        )
    mixed_html = (
        "<div class='box box-navy'><h3>Mixed Practice Test Instructions</h3>"
        "<p style='font-size:8.5pt'>Attempt all <strong>200 Mixed CN Questions</strong> across all units before inspecting the Separate Answer Key. Suggested pace: 150 minutes.</p></div>"
        + "\n".join(m_q_blocks)
        + "<div style='page-break-before:always'></div>"
        + "<div class='sec-card' style='break-inside:auto'><div class='sec-hdr'><h2>200 Mixed Practice Questions — Verified Answer Key</h2></div>"
        + "<table style='break-inside:auto'><tr><th>Q#</th><th>Topic</th><th>Answer</th><th>Explanation</th></tr>"
        + "".join(m_key_rows)
        + "</table></div>"
    )
    jobs.append({
        "out_pdf": os.path.join(f24, "07_200_Mixed_Practice_Questions_with_Solutions.pdf"),
        "module_label": "FOLDER 24: MIXED PRACTICE SET",
        "pill": "200 MIXED Qs + KEY",
        "doc_title": "200 Mixed Computer Networks Practice Questions (Full Syllabus Drill)",
        "subtitle": "Balanced Cross-Topic Drill with Verified Answer Key & Explanations",
        "body_html": mixed_html,
    })

    # Folder 25: 10 Full-Length Mock Tests x 50 Qs
    f25 = os.path.join(NOTES_ROOT, "25_Full_Length_Mock_Tests")
    for m_idx in range(10):
        chunk = mock_qs[m_idx * 50 : (m_idx + 1) * 50]
        t_counts = defaultdict(int)
        for q in chunk:
            t_counts[q[0]] += 1
        dist_txt = ", ".join(f"T{k}:{v}" for k, v in sorted(t_counts.items()))

        q_blocks = []
        ans_rows = []
        for qi, q in enumerate(chunk, 1):
            q_blocks.append(_mcq_card(qi, q, show_ans=False))
            ans_rows.append(
                f"<tr><td><strong>Q{qi}</strong></td><td>T{q[0]}</td>"
                f"<td><strong>({LETTERS[q[7]]})</strong> {html.escape(str(q[6][q[7]]))}</td>"
                f"<td>{html.escape(q[8])}</td></tr>"
            )

        body = f"""
        <div class='box box-navy'>
          <h3>Mock Test {m_idx+1:02d} — BPSC TRE 4.0 Computer Networks Exam Instructions</h3>
          <table>
            <tr><th>Total Questions</th><th>Maximum Marks</th><th>Suggested Time</th><th>Pattern Note</th></tr>
            <tr><td><strong>50 MCQs</strong></td><td><strong>50 Marks</strong></td><td><strong>45 Minutes</strong></td><td>Conceptual + Numerical Practice Set</td></tr>
          </table>
          <p style='font-size:8.0pt;margin-top:4px'><strong>Topic Distribution in Test {m_idx+1:02d}:</strong> {html.escape(dist_txt)}</p>
        </div>
        {"".join(q_blocks)}
        <div style='page-break-before:always'></div>
        <div class='box box-green'>
          <h3>Score Analysis &amp; Self-Evaluation Table (Mock Test {m_idx+1:02d})</h3>
          <table>
            <tr><th>Your Score (/50)</th><th>Readiness Tier</th><th>Recommended Action</th></tr>
            <tr><td><strong>42 – 50</strong></td><td><span style='color:#15803D;font-weight:700'>Exam Ready (Top Merit Zone)</span></td><td>Maintain speed via Formula Sheet &amp; Port Handbook.</td></tr>
            <tr><td><strong>34 – 41</strong></td><td><span style='color:#0369A1;font-weight:700'>Strong Contender</span></td><td>Drill missed Subnetting/CRC/TCP numericals in Folder 22.</td></tr>
            <tr><td><strong>25 – 33</strong></td><td><span style='color:#B45309;font-weight:700'>Moderate</span></td><td>Review Folders 05, 06, 09, 11, 16 + Topic MCQs in Folder 24.</td></tr>
            <tr><td><strong>Below 25</strong></td><td><span style='color:#C41414;font-weight:700'>Foundation Revision Required</span></td><td>Read core modules 01–21 thoroughly before next timed mock.</td></tr>
          </table>
        </div>
        <div class='sec-card' style='break-inside:auto'>
          <div class='sec-hdr'><h2>Mock Test {m_idx+1:02d} — Separate Answer Key &amp; Detailed Solutions</h2></div>
          <table style='break-inside:auto'><tr><th>Q#</th><th>Topic</th><th>Answer</th><th>Step-by-Step Verification</th></tr>
          {"".join(ans_rows)}</table>
        </div>"""

        jobs.append({
            "out_pdf": os.path.join(f25, f"Mock_Test_{m_idx+1:02d}_50_Questions.pdf"),
            "module_label": f"FOLDER 25: MOCK TEST {m_idx+1:02d}/10",
            "pill": "50 Qs • 45 MIN",
            "doc_title": f"BPSC TRE 4.0 Computer Networks — Mock Test {m_idx+1:02d}",
            "subtitle": "50 Unique Exam-Oriented Questions with Separate Answer Key, Explanations & Score Rubric",
            "body_html": body,
        })

    print(f"Prepared CN Phase 4: Topic Pool={len(topic_pool)} Qs, Mixed={len(mixed_qs)} Qs, Mock={len(mock_qs)} Qs -> {len(jobs)} PDFs")
    res = render_batch(jobs, max_workers=4)
    for p, pgs in res:
        print(f"CN Phase 4 Built: {os.path.relpath(p, NOTES_ROOT)} ({pgs} pgs)")
    return res


if __name__ == "__main__":
    build_phase4()
