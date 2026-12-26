"""Phase 3 DBMS Builder: Folder 26 (1,060 Solved Topic-Wise MCQs meeting exact JSON quotas) & Folder 27 (10 Mock Tests x 100 Qs = 1,000 Mock Qs)."""
from __future__ import annotations
import html
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dbms_notes_engine import NOTES_ROOT, render_batch, pbadge, srcbadge
from dbms_question_bank import generate_dbms_mcq_bank

EXACT_QUOTAS = {
    "Intro_Arch": 60,
    "Data_ER": 80,
    "Rel_Keys": 80,
    "RA_RC": 80,
    "SQL": 150,
    "FD": 80,
    "Norm": 120,
    "Txn": 80,
    "CC": 70,
    "Rec": 40,
    "File": 40,
    "Index_BTree": 60,
    "Hash": 40,
    "QP_Opt": 30,
    "Sec_Dist_NoSQL": 70,
}

BUCKET_LABELS = {
    "Intro_Arch": "Introduction & Architecture",
    "Data_ER": "Data Models & ER/EER Model",
    "Rel_Keys": "Relational Model & Keys",
    "RA_RC": "Relational Algebra & Calculus",
    "SQL": "Structured Query Language (SQL)",
    "FD": "Functional Dependencies & Closures",
    "Norm": "Normalization (1NF–5NF & BCNF)",
    "Txn": "Transaction Management & ACID",
    "CC": "Concurrency Control & Locks",
    "Rec": "Database Recovery & Backups",
    "File": "File Organization & Disk Storage",
    "Index_BTree": "Indexing, B-Trees & B+ Trees",
    "Hash": "Hashing & Extendible Hashing",
    "QP_Opt": "Query Processing & Optimization",
    "Sec_Dist_NoSQL": "Security, Distributed, NoSQL & OLAP",
}
LETTERS = ["A", "B", "C", "D"]


def _diff_badge(d: str) -> str:
    cls = {"Easy": "b-low", "Moderate": "b-med", "Hard": "b-high", "BPSC TRE Level": "b-imp"}.get(d, "b-med")
    return f"<span class='badge {cls}'>{html.escape(d)}</span>"


def _mcq_card(qnum: int, q: tuple, show_ans: bool = True) -> str:
    bkt, qtype, diff, prio, src, stem, opts, ans_i, expl = q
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
        <span style='font-size:7.2pt;color:#475569'>[{html.escape(BUCKET_LABELS[bkt])}]</span>
        {pbadge(prio)} {_diff_badge(diff)} {srcbadge(src)}
        <span class='badge b-sup'>{html.escape(qtype)}</span>
      </div>
      <div style='margin-bottom:2px'>{html.escape(stem)}</div>
      <div style='font-size:8.0pt;color:#1E293B'>{opt_html}</div>
      {ans_block}
    </div>"""


def build_phase3() -> list[tuple[str, int]]:
    all_qs = generate_dbms_mcq_bank(seed=2028)
    by_bkt: dict[str, list[tuple]] = defaultdict(list)
    for q in all_qs:
        by_bkt[q[0]].append(q)

    topic_pool: dict[str, list[tuple]] = {}
    remaining_by_bkt: dict[str, list[tuple]] = defaultdict(list)
    for bkt, quota in EXACT_QUOTAS.items():
        items = by_bkt[bkt]
        assert len(items) >= quota, f"Bucket {bkt} has only {len(items)} < {quota}"
        topic_pool[bkt] = items[:quota]
        remaining_by_bkt[bkt] = items[quota:]

    interleaved: list[tuple] = []
    b_keys = sorted(remaining_by_bkt.keys())
    while any(remaining_by_bkt[k] for k in b_keys):
        for k in b_keys:
            if remaining_by_bkt[k]:
                interleaved.append(remaining_by_bkt[k].pop(0))

    assert len(interleaved) >= 1000, f"Need 1000 for 10 mocks, got {len(interleaved)}"
    mock_qs = interleaved[:1000]

    seen = set()
    for bkt, lst in topic_pool.items():
        for q in lst:
            assert q[5] not in seen, f"Duplicate stem: {q[5]}"
            seen.add(q[5])
    for q in mock_qs:
        assert q[5] not in seen, f"Duplicate mock stem: {q[5]}"
        seen.add(q[5])

    topic_groups = [
        ("01_MCQs_Intro_Arch_Models_ER_140Qs.pdf", ["Intro_Arch", "Data_ER"],
         "Topic MCQs 01: Introduction, Architecture (60) & Data/ER Models (80) = 140 Qs"),
        ("02_MCQs_RelKeys_RA_RC_160Qs.pdf", ["Rel_Keys", "RA_RC"],
         "Topic MCQs 02: Relational Model & Keys (80) + Algebra & Calculus (80) = 160 Qs"),
        ("03_MCQs_SQL_Practice_150Qs.pdf", ["SQL"],
         "Topic MCQs 03: Structured Query Language SQL Verified Bank = 150 Qs"),
        ("04_MCQs_FD_and_Normalization_200Qs.pdf", ["FD", "Norm"],
         "Topic MCQs 04: Functional Dependencies (80) & Normalization (120) = 200 Qs"),
        ("05_MCQs_Txn_Concurrency_Recovery_190Qs.pdf", ["Txn", "CC", "Rec"],
         "Topic MCQs 05: Transactions (80), Concurrency (70) & Recovery (40) = 190 Qs"),
        ("06_MCQs_Files_BTree_Hashing_QP_170Qs.pdf", ["File", "Index_BTree", "Hash", "QP_Opt"],
         "Topic MCQs 06: Files (40), B/B+ Trees (60), Hashing (40) & Query Processing (30) = 170 Qs"),
        ("07_MCQs_Security_Distributed_NoSQL_Adv_70Qs.pdf", ["Sec_Dist_NoSQL"],
         "Topic MCQs 07: DB Security, Distributed DBMS, NoSQL & Warehousing = 70 Qs"),
    ]

    jobs: list[dict] = []
    f26 = os.path.join(NOTES_ROOT, "26_Practice_MCQs")
    gq = 1
    total_topic_cnt = 0
    for fname, bkts, title in topic_groups:
        blocks = []
        sub_c = 0
        for bkt in bkts:
            items = topic_pool[bkt]
            sub_c += len(items)
            total_topic_cnt += len(items)
            blocks.append(
                f"<div class='sec-card'><div class='sec-hdr'><h2>{html.escape(BUCKET_LABELS[bkt])} "
                f"({len(items)} Solved MCQs)</h2></div></div>"
            )
            for item in items:
                blocks.append(_mcq_card(gq, item, show_ans=True))
                gq += 1
        jobs.append({
            "out_pdf": os.path.join(f26, fname),
            "module_label": "FOLDER 26: TOPIC-WISE MCQ BANK",
            "pill": f"{sub_c} SOLVED MCQs",
            "doc_title": title,
            "subtitle": f"Verified BPSC TRE 4.0 DBMS Question Bank ({sub_c} questions) with Priority, Difficulty, Source & Explanations",
            "body_html": "\n".join(blocks),
        })

    # Folder 27: 10 Mock Tests x 100 Unique Qs = 1,000 Mock Qs
    f27 = os.path.join(NOTES_ROOT, "27_Mock_Tests")
    for m_idx in range(10):
        chunk = mock_qs[m_idx * 100 : (m_idx + 1) * 100]
        dist_c = defaultdict(int)
        for q in chunk:
            dist_c[q[0]] += 1
        dist_txt = " | ".join(f"{k}:{v}" for k, v in sorted(dist_c.items()))

        q_blocks, ans_rows = [], []
        for qi, q in enumerate(chunk, 1):
            q_blocks.append(_mcq_card(qi, q, show_ans=False))
            ans_rows.append(
                f"<tr><td><strong>Q{qi}</strong></td><td>{html.escape(q[0])}</td>"
                f"<td><strong>({LETTERS[q[7]]})</strong> {html.escape(str(q[6][q[7]]))}</td>"
                f"<td>{html.escape(q[8])}</td></tr>"
            )

        body = f"""
        <div class='box box-navy'>
          <h3>Mock Test {m_idx+1:02d} — BPSC TRE 4.0 DBMS 100-Question Timed Practice Test</h3>
          <table>
            <tr><th>Total Questions</th><th>Maximum Marks</th><th>Duration</th><th>Scope Coverage</th></tr>
            <tr><td><strong>100 MCQs</strong></td><td><strong>100 Marks</strong></td><td><strong>90 Minutes</strong></td><td>Conceptual + SQL + Numerical Mixed</td></tr>
          </table>
          <p style='font-size:7.6pt;margin-top:4px'><strong>Topic Breakdown:</strong> {html.escape(dist_txt)}</p>
        </div>
        {"".join(q_blocks)}
        <div style='page-break-before:always'></div>
        <div class='box box-green'>
          <h3>Performance Analysis &amp; Revision Rubric (Mock Test {m_idx+1:02d})</h3>
          <table>
            <tr><th>Score (/100)</th><th>Performance Tier</th><th>Targeted Revision Recommendation</th></tr>
            <tr><td><strong>85 – 100</strong></td><td><span style='color:#15803D;font-weight:700'>Exam Ready (Top Merit Zone)</span></td><td>Maintain speed via Ch 28–29 Formulas &amp; 30 Comparisons.</td></tr>
            <tr><td><strong>70 – 84</strong></td><td><span style='color:#0369A1;font-weight:700'>Strong Contender</span></td><td>Re-solve Normalization &amp; SQL mistakes in Ch 10 &amp; Ch 12.</td></tr>
            <tr><td><strong>50 – 69</strong></td><td><span style='color:#B45309;font-weight:700'>Moderate</span></td><td>Review Ch 24 (205 Solved Numericals) + Topic MCQs Ch 26.</td></tr>
            <tr><td><strong>Below 50</strong></td><td><span style='color:#C41414;font-weight:700'>Foundation Study Required</span></td><td>Read Ch 02–17 thoroughly before attempting next test.</td></tr>
          </table>
        </div>
        <div class='sec-card' style='break-inside:auto'>
          <div class='sec-hdr'><h2>Mock Test {m_idx+1:02d} — Separate Answer Key &amp; Detailed Solutions (Q1–Q100)</h2></div>
          <table style='font-size:7.6pt;break-inside:auto'><tr><th>Q#</th><th>Bucket</th><th>Answer</th><th>Step-by-Step Verification</th></tr>
          {"".join(ans_rows)}</table>
        </div>"""

        jobs.append({
            "out_pdf": os.path.join(f27, f"Mock_Test_{m_idx+1:02d}_100_Questions.pdf"),
            "module_label": f"FOLDER 27: MOCK TEST {m_idx+1:02d}/10",
            "pill": "100 Qs • 90 MIN",
            "doc_title": f"BPSC TRE 4.0 DBMS — Mock Test {m_idx+1:02d} (100 Questions)",
            "subtitle": "100 Unique DBMS Questions with Separate Answer Key, Explanations & Performance Rubric",
            "body_html": body,
        })

    print(f"Prepared DBMS Phase 3: Topic Pool={total_topic_cnt} Qs (Target>=1000), Mock={len(mock_qs)} Qs (10x100) -> {len(jobs)} PDFs")
    res = render_batch(jobs, max_workers=4)
    for p, pgs in res:
        print(f"DBMS Phase 3 Built: {os.path.relpath(p, NOTES_ROOT)} ({pgs} pgs)")
    return res


if __name__ == "__main__":
    build_phase3()
