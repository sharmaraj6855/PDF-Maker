"""Phase 5 OS Builder: Topic-Wise 540+ Solved MCQs, 200 Mixed Practice, and 10 Full-Length Mock Tests (500 Qs)."""
from __future__ import annotations
import html
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from os_notes_engine import NOTES_ROOT, render_batch, pbadge, srcbadge
from os_question_bank import generate_parameterized_questions

TOPIC_NAMES = {
    "01": "Introduction to Operating Systems",
    "02": "Types of Operating Systems",
    "03": "Operating System Structure",
    "04": "Process Management",
    "05": "CPU Scheduling & Algorithms",
    "06": "Threads & Multithreading",
    "07": "Interprocess Communication (IPC)",
    "08": "Process Synchronization & Semaphores",
    "09": "Deadlock & Banker's Algorithm",
    "10": "Memory Management & Contiguous Allocation",
    "11": "Paging & TLB Architecture",
    "12": "Segmentation & Segmented Paging",
    "13": "Virtual Memory & Page Replacement",
    "14": "File System Management & Inodes",
    "15": "Disk Scheduling, Latency & RAID",
    "16": "I/O Management, Polling, Interrupts & DMA",
    "17": "Protection & Operating System Security",
    "18": "Distributed Operating Systems",
    "19": "Virtualization, Containers & Modern OS",
    "20": "Linux & UNIX Commands and Permissions",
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


def build_phase5() -> list[tuple[str, int]]:
    all_qs = generate_parameterized_questions(seed=2026)

    # Partition cleanly by topic so EVERY topic contributes fairly without overlap
    by_topic: dict[str, list[tuple]] = defaultdict(list)
    for q in all_qs:
        by_topic[q[0]].append(q)

    # Allocate 540 Topic-Wise MCQs, 200 Mixed Practice Qs, and 500 Mock Test Qs (= 1,240 disjoint Qs)
    # First take up to topic caps for Topic-Wise PDFs so small conceptual topics stay rich in both Topic & Mock pools
    topic_pool: list[tuple] = []
    remaining_pool: list[tuple] = []
    caps = {
        "01": 8, "02": 7, "03": 6, "04": 26, "05": 80, "06": 5, "07": 5,
        "08": 26, "09": 26, "10": 32, "11": 75, "12": 32, "13": 75, "14": 40,
        "15": 65, "16": 4, "17": 5, "18": 3, "19": 3, "20": 32,
    }
    for tid in sorted(TOPIC_NAMES.keys()):
        items = by_topic[tid]
        c = min(caps[tid], len(items))
        topic_pool.extend(items[:c])
        remaining_pool.extend(items[c:])

    # Ensure Topic Pool >= 540 (top up from remaining high-count numerical topics if needed)
    if len(topic_pool) < 540:
        need = 540 - len(topic_pool)
        topic_pool.extend(remaining_pool[:need])
        remaining_pool = remaining_pool[need:]

    # Round-robin interleave remaining_pool across topics for Mixed (200) and Mock Tests (500)
    rem_by_topic: dict[str, list[tuple]] = defaultdict(list)
    for q in remaining_pool:
        rem_by_topic[q[0]].append(q)
    interleaved: list[tuple] = []
    t_keys = sorted(rem_by_topic.keys())
    while any(rem_by_topic[k] for k in t_keys):
        for k in t_keys:
            if rem_by_topic[k]:
                interleaved.append(rem_by_topic[k].pop(0))

    assert len(interleaved) >= 700, f"Need 700 remaining Qs for Mixed+Mocks, got {len(interleaved)}"
    mixed_qs = interleaved[:200]
    mock_qs_pool = interleaved[200:700]

    # Assert ZERO duplicate stems across Topic (540+), Mixed (200), Mock (500)
    seen = set()
    for grp in (topic_pool, mixed_qs, mock_qs_pool):
        for q in grp:
            assert q[5] not in seen, f"Duplicate stem: {q[5]}"
            seen.add(q[5])

    # Group Topic Pool into 6 Topic-Wise Solved MCQ PDFs
    topic_groups = [
        ("01_MCQs_Topics_01_to_04_Intro_Types_Structure_Process.pdf", ["01", "02", "03", "04"],
         "Topic-Wise Solved MCQs: OS Intro, Types, Architecture & Processes"),
        ("02_MCQs_Topics_05_to_07_CPU_Scheduling_Threads_IPC.pdf", ["05", "06", "07"],
         "Topic-Wise Solved MCQs: CPU Scheduling, Threads & IPC"),
        ("03_MCQs_Topics_08_to_09_Sync_Semaphores_Deadlock.pdf", ["08", "09"],
         "Topic-Wise Solved MCQs: Process Synchronization, Semaphores & Deadlock"),
        ("04_MCQs_Topics_10_to_13_Memory_Paging_Seg_VM.pdf", ["10", "11", "12", "13"],
         "Topic-Wise Solved MCQs: Memory Management, Paging, Segmentation & Virtual Memory"),
        ("05_MCQs_Topics_14_to_16_Files_Disk_RAID_IO.pdf", ["14", "15", "16"],
         "Topic-Wise Solved MCQs: File Systems, Inodes, Disk Scheduling, RAID & I/O"),
        ("06_MCQs_Topics_17_to_20_Security_Distributed_Virt_Linux.pdf", ["17", "18", "19", "20"],
         "Topic-Wise Solved MCQs: Security, Distributed OS, Virtualization & Linux CLI"),
    ]

    jobs: list[dict] = []
    f24 = os.path.join(NOTES_ROOT, "24_Topic_Wise_MCQ")
    by_t_topic_pool: dict[str, list[tuple]] = defaultdict(list)
    for q in topic_pool:
        by_t_topic_pool[q[0]].append(q)

    global_t_q = 1
    for fname, tids, title in topic_groups:
        blocks = []
        sub_count = 0
        for tid in tids:
            t_items = by_t_topic_pool[tid]
            sub_count += len(t_items)
            blocks.append(
                f"<div class='sec-card'><div class='sec-hdr'><h2>Topic {tid}: {html.escape(TOPIC_NAMES[tid])} "
                f"({len(t_items)} Solved MCQs)</h2></div></div>"
            )
            for item in t_items:
                blocks.append(_mcq_card(global_t_q, item, show_ans=True))
                global_t_q += 1
        jobs.append({
            "out_pdf": os.path.join(f24, fname),
            "module_label": "FOLDER 24: TOPIC-WISE MCQ BANK",
            "pill": f"{sub_count} SOLVED MCQs",
            "doc_title": title,
            "subtitle": f"Verified BPSC TRE 4.0 Question Bank ({sub_count} questions) with Difficulty, Priority, Source Tags & Explanations",
            "body_html": "\n".join(blocks),
        })

    # File 07: 200 Mixed Practice Questions (clean Question section + Separate Answer Key)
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
        "<div class='box box-navy'><h3>Exam Practice Instructions</h3>"
        "<p style='font-size:8.5pt'>Attempt all <strong>200 Mixed Practice Questions</strong> covering every Operating System unit "
        "without checking the answer key first. Recommended pace: <strong>150 minutes</strong> across 4 blocks of 50 questions.</p></div>"
        + "\n".join(m_q_blocks)
        + "<div style='page-break-before:always'></div>"
        + "<div class='sec-card'><div class='sec-hdr'><h2>200 Mixed Practice Questions — Verified Answer Key &amp; Explanations</h2></div>"
        + "<table><tr><th>Q#</th><th>Topic</th><th>Correct Option</th><th>Explanation</th></tr>"
        + "".join(m_key_rows)
        + "</table></div>"
    )
    jobs.append({
        "out_pdf": os.path.join(f24, "07_200_Mixed_Practice_Questions_with_Solutions.pdf"),
        "module_label": "FOLDER 24: MIXED PRACTICE SET",
        "pill": "200 MIXED Qs + KEY",
        "doc_title": "200 Mixed OS Practice Questions (Full Syllabus Drill)",
        "subtitle": "Cross-topic Exam Readiness Drill with Verified Mathematical & Conceptual Solutions Key",
        "body_html": mixed_html,
    })

    # Folder 25: 10 Full-Length Mock Tests x 50 Questions = 500 Mock Questions
    f25 = os.path.join(NOTES_ROOT, "25_Full_Length_Mock_Tests")
    for m_idx in range(10):
        chunk = mock_qs_pool[m_idx * 50 : (m_idx + 1) * 50]
        # Count topic coverage inside this mock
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
          <h3>Mock Test {m_idx+1:02d} — BPSC TRE 4.0 Computer Science Exam Instructions</h3>
          <table>
            <tr><th>Total Questions</th><th>Maximum Marks</th><th>Target Time</th><th>Negative Marking</th></tr>
            <tr><td><strong>50 MCQs</strong></td><td><strong>50 Marks</strong> (1 Mark / Q)</td><td><strong>45 Minutes</strong></td><td><strong>None (0.00)</strong></td></tr>
          </table>
          <p style='font-size:8.0pt;margin-top:4px'><strong>Topic Blueprint in Test {m_idx+1:02d}:</strong> {html.escape(dist_txt)}</p>
        </div>
        {"".join(q_blocks)}
        <div style='page-break-before:always'></div>
        <div class='box box-green'>
          <h3>Score Analysis &amp; Self-Evaluation Rubric (Mock Test {m_idx+1:02d})</h3>
          <table>
            <tr><th>Your Score (/50)</th><th>Performance Band</th><th>Recommended Action</th></tr>
            <tr><td><strong>42 – 50</strong></td><td><span style='color:#15803D;font-weight:700'>Exam Ready (Top Merit Zone)</span></td><td>Revise Formula Sheet daily &amp; preserve accuracy under 40-min pace.</td></tr>
            <tr><td><strong>34 – 41</strong></td><td><span style='color:#0369A1;font-weight:700'>Strong Contender</span></td><td>Re-solve missed numericals (CPU Scheduling / Paging / Disk) in Folder 22.</td></tr>
            <tr><td><strong>25 – 33</strong></td><td><span style='color:#B45309;font-weight:700'>Moderate — Needs Target Practice</span></td><td>Complete Topic MCQs in Folder 24 for weak units before next mock test.</td></tr>
            <tr><td><strong>Below 25</strong></td><td><span style='color:#C41414;font-weight:700'>Foundation Revision Required</span></td><td>Study Folders 04, 05, 08, 09, 11, 13, 15 notes thoroughly first.</td></tr>
          </table>
        </div>
        <div class='sec-card'>
          <div class='sec-hdr'><h2>Mock Test {m_idx+1:02d} — Separate Answer Key &amp; Detailed Solutions</h2></div>
          <table><tr><th>Q#</th><th>Topic</th><th>Answer</th><th>Step-by-Step Verification</th></tr>
          {"".join(ans_rows)}</table>
        </div>"""

        jobs.append({
            "out_pdf": os.path.join(f25, f"Mock_Test_{m_idx+1:02d}_50_Questions.pdf"),
            "module_label": f"FOLDER 25: FULL-LENGTH MOCK TEST {m_idx+1:02d}/10",
            "pill": "50 Qs • 45 MIN",
            "doc_title": f"BPSC TRE 4.0 Operating System — Mock Test {m_idx+1:02d}",
            "subtitle": "50 Unique Exam-Pattern Questions with Separate Answer Key, Explanations & Self-Evaluation Rubric",
            "body_html": body,
        })

    print(f"Prepared Phase 5: Topic Pool={len(topic_pool)} Qs, Mixed={len(mixed_qs)} Qs, Mock={len(mock_qs_pool)} Qs -> {len(jobs)} PDFs")
    res = render_batch(jobs, max_workers=4)
    for p, pgs in res:
        print(f"Phase 5 Built: {os.path.relpath(p, NOTES_ROOT)} ({pgs} pgs)")
    return res


if __name__ == "__main__":
    build_phase5()
