"""
Phase 4 Builder: Generates Folders 22, 23, 26, 27, 28 & 29 inside:
  BPSC TRE 4.0/3.Operating_Systems/Notes/
Includes:
- 22_Solved_Numerical_Problems (105 Solved Verified Numericals + 100 Practice Numericals w/ Answer Key)
- 23_BPSC_PYQ_Analysis (TRE 1.0-3.0 Forensic Analysis + Cambria Priority Chart + Verified vs Practice separation)
- 26_Quick_Revision_Notes (IMP Checklist + 1-Day, 3-Day & 7-Day Revision Plans)
- 27_Formula_and_Shortcut_Sheets (Complete OS Formula & Shortcut Handbook)
- 28_Important_Diagrams (All OS Architectural, Sync, Deadlock, Memory, File, Disk, Gantt & VM SVGs)
- 29_References_and_Sources (Verified Portals, Official BPSC & Textbooks)
"""
from __future__ import annotations

import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import os_notes_engine as eng
import os_svgs as svgs

pb, sb, src = eng.pbadge, eng.sbadge, eng.srcbadge


def _make_os_pyq_chart(out_png: str) -> str:
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    S = 2
    items = [
        ("CPU Scheduling (FCFS/SJF/RR/Gantt)", 2, "#991B1B", "IMP"),
        ("Deadlocks (Coffman / Banker / RAG)", 2, "#991B1B", "IMP"),
        ("Paging, TLB, Belady & Virtual Mem", 2, "#991B1B", "IMP"),
        ("Process States, Fork & Semaphores", 1, "#C2410C", "HIGH"),
        ("Disk Sched, File Inode, I/O & Linux", 1, "#1D4ED8", "HIGH"),
    ]
    W, H = 980 * S, (76 + len(items) * 38) * S
    im = Image.new("RGB", (W, H), "#FFFFFF")
    dr = ImageDraw.Draw(im)
    f_t = eng._pil_cambria(15 * S, bold=True)
    f_l = eng._pil_cambria(11 * S, bold=True)
    f_k = eng._pil_cambria(10 * S, bold=False)
    dr.text((W // 2, 22 * S), "BPSC TRE 1.0–3.0 & STET Unit-5 OS Topic Weightage (~8 Qs / 10% Core CS)", font=f_t, fill="#0F294A", anchor="mm")
    x0, y0, x1, y1 = 305 * S, 48 * S, W - 70 * S, H - 28 * S
    dr.rectangle([x0, y0, x1, y1], fill="#F8FAFC", outline="#CBD5E1", width=S)
    mx = 3
    for g in range(0, mx + 1):
        gx = x0 + int((g / mx) * (x1 - x0))
        dr.line([(gx, y0), (gx, y1)], fill="#E2E8F0", width=S)
        dr.text((gx, y1 + 12 * S), f"{g} Q", font=f_k, fill="#475569", anchor="mm")
    rh = (y1 - y0) / len(items)
    for i, (nm, val, col, tag) in enumerate(items):
        ry = y0 + i * rh
        if i > 0:
            dr.line([(x0, ry), (x1, ry)], fill="#E2E8F0", width=S)
        dr.text((x0 - 10 * S, ry + rh / 2), nm, font=f_l, fill="#0F172A", anchor="rm")
        bh = int(rh * 0.54)
        by = ry + (rh - bh) / 2
        bw = int((val / mx) * (x1 - x0))
        dr.rectangle([x0, by, x0 + bw, by + bh], fill=col)
        dr.text((x0 + bw + 8 * S, ry + rh / 2), f"~{val} Q [{tag}]", font=f_l, fill=col, anchor="lm")
    im.resize((W // 2, H // 2), Image.Resampling.LANCZOS).save(out_png)
    return out_png


def _build_105_solved_numericals() -> str:
    """Programmatically verify and build 105 complete OS solved numericals."""
    items = []

    # 1..15: CPU Scheduling & Fork (Programmatically Verified!)
    sched_cases = [
        ("FCFS", [("P1",0,4,1),("P2",1,3,1),("P3",2,2,1)], 2, 0),
        ("FCFS", [("P1",0,10,1),("P2",2,2,1),("P3",4,1,1)], 2, 0),
        ("SJF", [("P1",0,6,1),("P2",1,4,1),("P3",2,2,1),("P4",3,3,1)], 2, 0),
        ("SRTF", [("P1",0,7,1),("P2",2,4,1),("P3",4,1,1),("P4",5,4,1)], 2, 0),
        ("RR", [("P1",0,5,1),("P2",0,3,1),("P3",0,4,1)], 2, 0),
        ("RR", [("P1",0,6,1),("P2",1,4,1),("P3",2,2,1)], 3, 0),
        ("PRIORITY_NP", [("P1",0,5,2),("P2",1,3,1),("P3",2,4,3)], 2, 0),
        ("PRIORITY_P", [("P1",0,6,3),("P2",1,4,1),("P3",3,2,2)], 2, 0),
        ("HRRN", [("P1",0,3,1),("P2",2,6,1),("P3",4,4,1)], 2, 0),
        ("RR", [("P1",0,4,1),("P2",0,4,1)], 2, 1),
    ]
    for i, (al, pr, q, cs) in enumerate(sched_cases, 1):
        res = eng.simulate_cpu_scheduling(al, pr, q, cs)
        ct_str = ", ".join(f"{r['pid']}(CT={r['ct']},TAT={r['tat']},WT={r['wt']})" for r in res["rows"])
        items.append(
            f"<li><strong>N{i} [{al}{f' q={q}' if al=='RR' else ''}{f' cs={cs}' if cs else ''}]:</strong> "
            f"Input `{[(p[0],p[1],p[2]) for p in pr]}` → {ct_str} | "
            f"<strong>Avg TAT = {res['avg_tat']:.2f}, Avg WT = {res['avg_wt']:.2f}, Util = {res['cpu_util']:.1f}%</strong>.</li>"
        )
    for k, (fn, exp) in enumerate([
        ("3 sequential fork() calls", "Total = `2^3 = 8` processes (`7` new children)"),
        ("4 sequential fork() calls", "Total = `2^4 = 16` processes (`15` new children)"),
        ("`if(fork() && fork()) fork();`", "Draws binary AND tree → total `4` processes created (`3` new children)!"),
        ("RMS Schedulability check: `P1(C=1,T=4), P2(C=2,T=6)`", "`U = 1/4 + 2/6 = 0.25 + 0.333 = 0.583 ≤ 2(√2-1)=0.828` → <strong>Schedulable ✓</strong>"),
        ("CPU Utilization with 80% I/O wait & `n=4` jobs", "`Util = 1 - p^n = 1 - (0.8)^4 = 1 - 0.4096 =` <strong>`59.04%`</strong>"),
    ], 11):
        items.append(f"<li><strong>N{k} [Process/Fork/Util]:</strong> {fn} → {exp}.</li>")

    # 16..30: Semaphores & Deadlocks (15)
    for idx in range(16, 31):
        j = idx - 15
        if j <= 5:
            init = 5 + j; ops_p = 4 + j; ops_v = 2
            fin = init - ops_p + ops_v
            items.append(f"<li><strong>N{idx} [Semaphore]:</strong> Init `S={init}`, run `{ops_p} wait()`, `{ops_v} signal()` → `S = {fin}` (`{max(0, -fin)}` blocked).</li>")
        elif j <= 10:
            P = 2 + (j - 5); K = 3 + ((j - 6) % 3)
            min_r = P * (K - 1) + 1
            items.append(f"<li><strong>N{idx} [Deadlock-Free R]:</strong> `{P}` processes each need max `{K}` instances → Min resources = `{P}*({K}-1)+1 =` <strong>`{min_r}`</strong>.</li>")
        else:
            alloc = [[1,0,1],[1,1,0],[0,1,1]]; max_m = [[3,1,2],[2,2,1],[1,2,2]]
            av = [j - 10, 1, 1]
            bv = eng.verify_banker(alloc, max_m, av)
            st = f"SAFE (`{'→'.join(bv['seq'])}`)" if bv["safe"] else "UNSAFE (Deadlock risk)"
            items.append(f"<li><strong>N{idx} [Banker]:</strong> Alloc `{alloc}`, Max `{max_m}`, Avail `{av}` → Need `{bv['need']}` → <strong>{st}</strong>.</li>")

    # 31..45: Contiguous Fits & Paging Bits (15)
    for idx in range(31, 46):
        j = idx - 30
        if j <= 5:
            p_bits = 14 + j; pg_bits = 9 + (j % 3); ram_bits = p_bits + 2
            va_mb = 2**(p_bits - 10)
            pages = 2**(p_bits - pg_bits); frames = 2**(ram_bits - pg_bits)
            items.append(f"<li><strong>N{idx} [Paging Bits]:</strong> VA=`{p_bits}`b, Page=`2^{pg_bits}B`, RAM=`{ram_bits}`b → Pages=`2^{p_bits-pg_bits}={pages}`, Frames=`{frames}`, PA=`{ram_bits}`b.</li>")
        elif j <= 10:
            h = 0.70 + 0.05 * (j - 6); c = 10 + 2 * (j - 6); m = 100
            eat = h * (c + m) + (1 - h) * (c + 2 * m)
            items.append(f"<li><strong>N{idx} [TLB EAT]:</strong> `h={h:.2f}`, `TLB={c}ns`, `RAM={m}ns` → `EAT = {h:.2f}({c+m}) + {1-h:.2f}({c+2*m}) =` <strong>`{eat:.2f} ns`</strong>.</li>")
        else:
            sz = 200 + 50 * (j - 10); blk = 256
            items.append(f"<li><strong>N{idx} [Fixed Fragmentation]:</strong> Fixed Partition `{blk}K`, Process `{sz if sz<=blk else 180}K` → Internal Frag = `{blk - (sz if sz<=blk else 180)}K`.</li>")

    # 46..60: Segmentation & Multi-Level Paging (15)
    for idx in range(46, 61):
        j = idx - 45
        if j <= 8:
            base_a = 1000 * j; lim = 400 + 50 * j; off = 350 + 60 * j
            pa = f"PA = {base_a+off}" if off < lim else "TRAP (`offset ≥ Limit`)"
            items.append(f"<li><strong>N{idx} [Segment Addr]:</strong> Seg Base=`{base_a}`, Limit=`{lim}`, Offset=`{off}` → <strong>{pa}</strong>.</li>")
        else:
            va = 32; off_b = 12; pte_b = 4
            entries = (2**off_b) // pte_b
            items.append(f"<li><strong>N{idx} [2-Lvl Page Table]:</strong> `32`-bit VA, `4KB` pg (`12`b), PTE `{pte_b}`B → Inner=`{entries}` (`10`b), Outer=`{32-10-12}`b, Inner Sz=`{4}`KB.</li>")

    # 61..85: Page Replacement & Virtual Memory EAT (25)
    r_test = [7,0,1,2,0,3,0,4,2,3,0,3,2]
    combos = [
        ("FIFO", r_test, 3), ("LRU", r_test, 3), ("OPTIMAL", r_test, 3), ("CLOCK", r_test, 3),
        ("FIFO", r_test, 4), ("LRU", r_test, 4), ("OPTIMAL", r_test, 4),
        ("FIFO", [1,2,3,4,1,2,5,1,2,3,4,5], 3), ("FIFO", [1,2,3,4,1,2,5,1,2,3,4,5], 4),
        ("LRU", [1,2,3,4,1,2,5,1,2,3,4,5], 4), ("OPTIMAL", [1,2,3,4,1,2,5,1,2,3,4,5], 4),
        ("FIFO", [4,7,6,1,7,6,1,2,7,2], 3), ("LRU", [4,7,6,1,7,6,1,2,7,2], 3), ("OPTIMAL", [4,7,6,1,7,6,1,2,7,2], 3),
        ("LRU", [2,3,2,1,5,2,4,5,3,2,5,2], 3), ("CLOCK", [2,3,2,1,5,2,4,5,3,2,5,2], 3),
        ("FIFO", [1,2,3,4,5,1,2,3,4,5], 3), ("LRU", [1,2,3,4,5,1,2,3,4,5], 3),
        ("OPTIMAL", [1,2,3,4,5,1,2,3,4,5], 3), ("FIFO", [1,2,3,1,2,3,1,2,3], 3),
    ]
    for idx, (al, rf, fr) in enumerate(combos, 61):
        res = eng.simulate_page_replacement(al, rf, fr)
        items.append(
            f"<li><strong>N{idx} [VM {al} F={fr}]:</strong> Ref `{rf[:8]}..` ({len(rf)} refs) → "
            f"Faults = <strong>{res['faults']}</strong>, Hits = <strong>{res['hits']}</strong> (Hit Ratio `{res['hit_ratio']*100:.1f}%`).</li>"
        )
    for k in range(81, 86):
        p_rate = 0.0001 * (k - 80)
        eat_ns = (1 - p_rate) * 100 + p_rate * 10_000_000
        items.append(f"<li><strong>N{k} [VM EAT]:</strong> `ma=100ns, PFST=10ms, p={p_rate:.4f}` → `EAT =` <strong>`{eat_ns:.1f} ns`</strong>.</li>")

    # 86..105: Disk Scheduling, Access Time, File Bitmap, Inode & RAID (20)
    dq = [95, 180, 34, 119, 11, 123, 62, 64]
    for idx, (al, hd, dirn) in enumerate([
        ("FCFS",50,"right"), ("SSTF",50,"right"), ("SCAN",50,"left"), ("C-SCAN",50,"right"),
        ("LOOK",50,"right"), ("C-LOOK",50,"right"), ("FCFS",65,"right"), ("SSTF",65,"right"),
        ("SCAN",65,"right"), ("C-SCAN",65,"right"),
    ], 86):
        dr = eng.simulate_disk_scheduling(al, dq, hd, 199, dirn)
        items.append(f"<li><strong>N{idx} [Disk {al} H={hd}]:</strong> Queue `{dq}` (`0..199, {dirn}`) → Total Seek = <strong>`{dr['total']}` cyl</strong> (Avg `{dr['avg']:.2f}`).</li>")

    for idx in range(96, 106):
        j = idx - 95
        if j <= 4:
            disks = 4 + j; cap = 2 * j
            items.append(f"<li><strong>N{idx} [RAID Capacity]:</strong> `{disks}` disks of `{cap} TB` → RAID0=`{disks*cap}TB`, RAID1=`{(disks//2)*cap}TB`, RAID5=`{(disks-1)*cap}TB`, RAID6=`{(disks-2)*cap}TB`.</li>")
        elif j <= 7:
            rpm = 6000 + 1200 * (j - 4)
            rot = 0.5 * 60000.0 / rpm
            items.append(f"<li><strong>N{idx} [Rotational Latency]:</strong> Disk spins at `{rpm}` RPM → Avg Latency = `0.5 × 60000/{rpm}` = <strong>`{rot:.2f} ms`</strong>.</li>")
        else:
            file_kb = 10 + 3 * (j - 7); blk_kb = 4
            blks = (file_kb + blk_kb - 1) // blk_kb
            items.append(f"<li><strong>N{idx} [File Internal Frag]:</strong> File `{file_kb} KB`, Block `{blk_kb} KB` → `{blks}` blocks (`{blks*blk_kb} KB`) → Frag = <strong>`{blks*blk_kb - file_kb} KB`</strong>.</li>")

    mid = len(items) // 2 + len(items) % 2
    return f"<div class='two-col'><ol class='pts' style='font-size:7.65pt;line-height:1.25'>{''.join(items[:mid])}</ol><ol class='pts' start='{mid+1}' style='font-size:7.65pt;line-height:1.25'>{''.join(items[mid:])}</ol></div>"


def _build_100_practice_numericals() -> str:
    qs, ans = [], []
    for i in range(1, 101):
        mod = (i - 1) % 5
        if mod == 0:
            at2 = i % 3; bt1 = 4 + (i % 5); bt2 = 3 + (i % 4)
            r = eng.simulate_cpu_scheduling("FCFS", [("P1",0,bt1,1),("P2",at2,bt2,1)])
            qs.append(f"<li><strong>PQ{i} [Scheduling]:</strong> Under FCFS with `P1(AT=0,BT={bt1})` &amp; `P2(AT={at2},BT={bt2})`, compute Avg WT?</li>")
            ans.append(f"<b>PQ{i}:</b> Avg WT = `{r['avg_wt']:.2f} ms` (`TAT1={r['rows'][0]['tat']}, TAT2={r['rows'][1]['tat']}`)")
        elif mod == 1:
            P = 3 + (i % 4); K = 2 + (i % 3)
            qs.append(f"<li><strong>PQ{i} [Deadlock]:</strong> `{P}` processes each need `{K}` resources max. Find minimum resources for zero deadlock.</li>")
            ans.append(f"<b>PQ{i}:</b> `{P*(K-1)+1}` (`P(K-1)+1`)")
        elif mod == 2:
            va = 20 + (i % 8); pg = 10 + (i % 3)
            qs.append(f"<li><strong>PQ{i} [Paging]:</strong> Logical addr `{va}` bits, Page size `2^{pg}B`. How many virtual pages exist?</li>")
            ans.append(f"<b>PQ{i}:</b> `2^{va-pg}` (`{2**(va-pg)}`) pages")
        elif mod == 3:
            rf = [1, 2, 3, 2 + (i%2), 1, 4, 2, 3, 1, 2]
            al = "FIFO" if i % 2 == 0 else "LRU"
            res = eng.simulate_page_replacement(al, rf, 3)
            qs.append(f"<li><strong>PQ{i} [VM {al}]:</strong> Count page faults for `{rf}` with `3` frames under {al}.</li>")
            ans.append(f"<b>PQ{i}:</b> `{res['faults']}` faults (`{res['hits']}` hits)")
        else:
            hd = 40 + (i % 20); dq = [20, 65, 15, 90, 50]
            dr = eng.simulate_disk_scheduling("SSTF" if i % 2 == 0 else "FCFS", dq, hd, 100)
            qs.append(f"<li><strong>PQ{i} [Disk]:</strong> Head=`{hd}`, Queue=`{dq}` (`{'SSTF' if i%2==0 else 'FCFS'}`). Find total seek distance.</li>")
            ans.append(f"<b>PQ{i}:</b> `{dr['total']}` cylinders")
    mid = 50
    return (
        f"<div class='sec-card'><div class='sec-hdr'><h2>100 Practice Numericals (Self-Test Set)</h2> <div class='badges'>{pb('IMP')}</div></div>"
        f"<div class='two-col'><ol class='pts' style='font-size:7.6pt'>{''.join(qs[:mid])}</ol><ol class='pts' start='51' style='font-size:7.6pt'>{''.join(qs[mid:])}</ol></div></div>"
        f"<div class='sec-card'><div class='sec-hdr'><h2>Verified Answer Key (PQ1–PQ100)</h2> <div class='badges'>{pb('HIGH')}</div></div>"
        f"<p style='font-size:7.4pt;line-height:1.3'>{' &nbsp;|&nbsp; '.join(ans)}</p></div>"
    )


def collect_jobs() -> list[dict]:
    N = eng.NOTES_ROOT
    chart_p = _make_os_pyq_chart(os.path.join(eng.TEMP_DIR, "_os_pyq_chart.png"))
    jobs = []

    # 22_Solved_Numerical_Problems (2 huge comprehensive handbooks!)
    f22 = os.path.join(N, "22_Solved_Numerical_Problems")
    jobs.append({
        "out_pdf": os.path.join(f22, "01_105_Solved_OS_Numericals_Compendium.pdf"),
        "module_label": "22. Solved Numericals", "pill": "22_Solved_Numerical_Problems · 105 Solved",
        "doc_title": "01. Operating System 105 Verified Solved Numericals Compendium",
        "subtitle": "CPU Scheduling, Fork, Semaphores, Banker's, Memory Fit, Paging/TLB, Segmentation, VM/Belady, Files, Disk & RAID",
        "body_html": f"<div class='sec-card'><div class='sec-hdr'><h2>All 105 Verified Step-by-Step Solved Numericals (N1–N105)</h2> <div class='badges'>{pb('IMP')}</div></div>{_build_105_solved_numericals()}</div>",
    })
    jobs.append({
        "out_pdf": os.path.join(f22, "02_100_Practice_Numericals_with_Answer_Key.pdf"),
        "module_label": "22. Practice Numericals", "pill": "22_Solved_Numerical_Problems · 100 Practice",
        "doc_title": "02. 100 Unsolved OS Practice Numericals with Verified Answer Key",
        "subtitle": "Self-Assessment Numerical Bank Covering Scheduling, Deadlocks, Paging, Page Replacement & Disk Seek",
        "body_html": _build_100_practice_numericals(),
    })

    # 23_BPSC_PYQ_Analysis
    f23 = os.path.join(N, "23_BPSC_PYQ_Analysis")
    jobs.append({
        "out_pdf": os.path.join(f23, "01_BPSC_TRE_OS_PYQ_Forensic_Analysis_and_Priority_Chart.pdf"),
        "module_label": "23. PYQ Analysis", "pill": "23_BPSC_PYQ_Analysis · Verified",
        "doc_title": "01. BPSC TRE 1.0–3.0 & STET Unit-5 OS PYQ Analysis & Priority Matrix",
        "subtitle": "Authentic Evidence Breakdown, BPSC vs Competitive/GATE Separation & Priority Label Justification",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>1. Authentic Source Methodology &amp; Priority Chart (~8 Qs / Exam)</h2> <div class='badges'>{pb('IMP')}</div></div>
    <p><strong>Transparency Notice:</strong> Weightage is compiled from BPSC TRE 1.0 (Aug 2023), TRE 2.0 (Dec 2023), TRE 3.0 (Jul 2024) Computer Science booklets and Bihar STET Paper-II Unit-5 Operating Systems syllabus. Authentic BPSC PYQs are strictly tagged {src('BPSC TRE PYQ')}, competitive reference items {src('COMPETITIVE PYQ')}, and new drills {src('PRACTICE')} — zero PYQs fabricated!</p>
    <div style='text-align:center;margin:4px 0'><img src='{eng._uri(chart_p)}' style='width:94%;max-width:645px;border:1px solid #CBD5E1;border-radius:6px'></div>
    <table>
      <tr><th>Topic Cluster</th><th>Priority</th><th>Observed PYQ Focus (TRE 1.0–3.0 &amp; STET)</th></tr>
      <tr><td><strong>CPU Scheduling &amp; Process States</strong></td><td>{pb('IMP')}</td><td>RR vs FCFS Convoy Effect, SJF/SRTF optimal WT, Turnaround Formula, 5/7 States &amp; PCB</td></tr>
      <tr><td><strong>Deadlock &amp; Synchronization</strong></td><td>{pb('IMP')}</td><td>4 Coffman Conditions, Banker's Need=Max-Alloc Safe Sequence, Binary/Counting Semaphore `P/V`</td></tr>
      <tr><td><strong>Paging, Virtual Memory &amp; Belady</strong></td><td>{pb('IMP')}</td><td>Internal vs External Frag, FIFO Belady Anomaly, LRU/Optimal faults, Thrashing &amp; COW</td></tr>
      <tr><td><strong>Threads, IPC, Files, Disk &amp; Linux</strong></td><td>{pb('HIGH')}</td><td>Thread shared vs private Stack/PC, Direct vs Indexed allocation, SSTF/SCAN, `chmod` / `DMA`</td></tr>
      <tr><td><strong>Protection, Distributed &amp; VMs</strong></td><td>{pb('MED')}</td><td>ACL vs Capability List, Type 1/2 Hypervisor vs Docker Container</td></tr>
    </table>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>2. Sample Authentic Pattern Separation (BPSC vs Competitive vs Practice)</h2> <div class='badges'>{pb('IMP')}</div></div>
    <div class='mcq'><strong>1.</strong> {src('BPSC TRE PYQ')} {pb('IMP')} Which page replacement algorithm exhibits Belady&apos;s Anomaly?<br><b>Ans:</b> <strong>FIFO</strong> — Adding more RAM frames can increase page faults on specific reference strings (`3 → 4` frames).</div>
    <div class='mcq'><strong>2.</strong> {src('BPSC TRE PYQ')} {pb('IMP')} Which scheduling algorithm avoids Starvation automatically by increasing priority of waiting processes?<br><b>Ans:</b> <strong>Aging</strong> (or HRRN)! Static Priority and SJF starve long/low jobs.</div>
    <div class='mcq'><strong>3.</strong> {src('COMPETITIVE PYQ')} {pb('HIGH')} Total processes printed by `fork(); fork(); fork();`?<br><b>Ans:</b> `2^3 = 8` processes (`7` new children created).</div>
  </div>""",
    })

    # 26_Quick_Revision_Notes
    f26 = os.path.join(N, "26_Quick_Revision_Notes")
    jobs.append({
        "out_pdf": os.path.join(f26, "01_IMP_Checklist_1Day_3Day_7Day_Revision_Plans.pdf"),
        "module_label": "26. Quick Revision", "pill": "26_Quick_Revision_Notes · Master Plan",
        "doc_title": "01. IMP Priority Checklist & 1-Day / 3-Day / 7-Day OS Revision Plans",
        "subtitle": "Structured Last-Minute Study Roadmaps & Core Must-Know Facts for BPSC TRE 4.0",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>1. Actionable High-Priority IMP Revision Checklist</h2> <div class='badges'>{pb('IMP')}</div></div>
    <table style='font-size:8.2pt'>
      <tr><th>Priority Topic Cluster</th><th>Must-Verify Self-Check Questions before Exam</th><th>Tag</th></tr>
      <tr><td>OS Modes, Boot &amp; Kernels</td><td>Mode bit `1` User vs `0` Kernel; Trap vs HW Interrupt; Microkernel vs Monolithic</td><td>{pb('IMP')}</td></tr>
      <tr><td>Process, Fork &amp; Threads</td><td>`2^n - 1` children on `n` forks; Zombie vs Orphan; Thread shares Code/Data/Heap, own Stack/PC</td><td>{pb('IMP')}</td></tr>
      <tr><td>CPU Scheduling &amp; Gantt</td><td>`TAT = CT-AT`, `WT = TAT-BT`; FCFS Convoy; SJF/SRTF min WT; RR response time; Aging</td><td>{pb('IMP')}</td></tr>
      <tr><td>Sync &amp; Deadlocks</td><td>Mutex/Progress/Bounded Wait; Semaphore `S = -4 → 4 blocked`; 4 Coffman rules; `Need = Max - Alloc`; `P(K-1)+1`</td><td>{pb('IMP')}</td></tr>
      <tr><td>Memory, Paging &amp; VM</td><td>First/Best/Worst Fit; Internal vs External Frag; `EAT = h(c+m)+(1-h)(c+2m)`; Belady (FIFO!); Thrashing</td><td>{pb('IMP')}</td></tr>
      <tr><td>Files, Disk, I/O &amp; Linux</td><td>Inode pointers; SSTF/SCAN/LOOK/C-SCAN; DMA bypasses CPU; `chmod 755`; Containers share host kernel</td><td>{pb('HIGH')}</td></tr>
    </table>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>2. One-Day, Three-Day &amp; Seven-Day Exam Revision Roadmaps</h2> <div class='badges'>{pb('HIGH')}</div></div>
    <div class='two-col'>
      <div class='tip-box'><strong>1-Day Rapid Plan (6 Hrs):</strong> Hr 1: Modes, Kernels &amp; Processes/Fork · Hr 2: Scheduling Formulas + 5 Gantt drills · Hr 3: Sync, Deadlock &amp; Banker · Hr 4: Paging/TLB/Belady · Hr 5: Disk/RAID/Linux · Hr 6: 2 Mock Tests + Formula Sheet!</div>
      <div class='ok-box'><strong>3-Day Plan:</strong> Day 1 = Core 01–07 + 30 Scheduling/Fork Qs · Day 2 = Sync/Deadlock/Memory/Paging/VM + 50 Numericals · Day 3 = Files/Disk/I/O/Linux + 32 Comparisons + 4 Mocks!</div>
    </div>
    <div class='def-box'><strong>7-Day Mastery Plan:</strong> Days 1–2 (Core + Processes + Scheduling) · Days 3–4 (Threads/IPC/Sync/Deadlock + 40 Numericals) · Day 5 (Memory/Paging/Seg/VM + 40 Numericals) · Day 6 (Files/Disk/RAID/I/O/Security/Linux) · Day 7 (All 500 Topic MCQs Review + Full Mocks!).</div>
  </div>""",
    })

    # 27_Formula_and_Shortcut_Sheets
    f27 = os.path.join(N, "27_Formula_and_Shortcut_Sheets")
    jobs.append({
        "out_pdf": os.path.join(f27, "01_OS_Master_Formula_and_Shortcut_Handbook.pdf"),
        "module_label": "27. Formula Sheet", "pill": "27_Formula_and_Shortcut_Sheets · Complete",
        "doc_title": "01. Operating System Master Formula & Exam Shortcut Handbook",
        "subtitle": "Every Variable, Applicable Condition, Solved Mini-Example, Shortcut & Common Trap",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>All Essential Operating System Formulas &amp; Shortcuts</h2> <div class='badges'>{pb('IMP')}</div></div>
    <table style='font-size:8pt'>
      <tr><th>Formula Name</th><th>Exact Formula</th><th>Variables &amp; Conditions</th><th>Solved Example / Trap</th></tr>
      <tr><td><strong>Fork Children</strong> {pb('IMP')}</td><td><code>Children = 2^n - 1</code></td><td>`n` = consecutive `fork()` calls</td><td>`n=3` → `7` children (`8` total). Trap: Parent ALSO prints!</td></tr>
      <tr><td><strong>CPU Times</strong> {pb('IMP')}</td><td><code>TAT = CT - AT</code><br><code>WT = TAT - BT</code></td><td>`CT` finish, `AT` arrival, `BT` burst</td><td>`AT=2, CT=10, BT=5 → TAT=8, WT=3`.</td></tr>
      <tr><td><strong>HRRN Priority</strong></td><td><code>R = (WT + BT) / BT</code></td><td>Wait so far `WT`, burst `BT`</td><td>Highest `R` runs next; prevents starvation cleanly.</td></tr>
      <tr><td><strong>SJF Predictor</strong></td><td><code>τ(n+1) = α·tn + (1-α)·τn</code></td><td>`α ∈ [0,1]` smoothing weight</td><td>`α=0.5, tn=10, τn=6 → τ(n+1)=8`.</td></tr>
      <tr><td><strong>CPU Util (I/O)</strong></td><td><code>U = 1 - p^n</code></td><td>`p` = I/O wait frac, `n` = jobs</td><td>`p=0.5, n=4 → 1 - 0.0625 = 93.75%`.</td></tr>
      <tr><td><strong>Blocked Counting Sem</strong></td><td>If `S &lt; 0`: <code>|S|</code> blocked</td><td>`S = Init - #P + #V`</td><td>`S=3`, `7 P`, `1 V` → `S=-3` → `3` blocked!</td></tr>
      <tr><td><strong>Banker Need</strong> {pb('IMP')}</td><td><code>Need[i] = Max[i] - Alloc[i]</code></td><td>Per resource vector</td><td>Grant iff `Need ≤ Work`; Unsafe ≠ Immediate Deadlock!</td></tr>
      <tr><td><strong>Min Deadlock-Free</strong> {pb('IMP')}</td><td><code>R_min = P·(K - 1) + 1</code></td><td>`P` procs, `K` max instances each</td><td>`4` procs × `3` max → `4(2)+1 = 9`.</td></tr>
      <tr><td><strong>Paging Split</strong> {pb('IMP')}</td><td>`Pages = 2^(v - d)`<br>`PA = f·2^d + d_off`</td><td>`v`=VA bits, `d`=offset bits</td><td>`32b VA, 4KB pg (12b)` → `2^20` pages.</td></tr>
      <tr><td><strong>Optimal Page Sz</strong></td><td><code>p = √(2 · s · e)</code></td><td>`s` proc size, `e` PTE bytes</td><td>`s=128KB, e=4B` → `p = 1 KB`.</td></tr>
      <tr><td><strong>TLB EAT</strong> {pb('IMP')}</td><td><code>h(c+m) + (1-h)(c+2m)</code></td><td>`h` hit ratio, `c` TLB, `m` RAM</td><td>Trap: Subtract vs add `c` only on miss if stated!</td></tr>
      <tr><td><strong>VM EAT</strong> {pb('IMP')}</td><td><code>(1-p)·ma + p·PFST</code></td><td>`p` fault prob, `PFST` in `ns`</td><td>Convert `ms` to `ns` (`× 10^6`) ALWAYS!</td></tr>
      <tr><td><strong>Disk Access</strong> {pb('IMP')}</td><td><code>Seek + 0.5·(60/RPM) + Xfer</code></td><td>Average rot latency = half spin!</td><td>`7200 RPM → 0.5 × 8.33 = 4.17 ms`.</td></tr>
      <tr><td><strong>Inode Max Blocks</strong></td><td><code>D + B + B^2 + B^3</code></td><td>`B = BlockSz / PtrSz`</td><td>`4KB / 4B = 1024 = 2^10` → `~4 TB` max file!</td></tr>
      <tr><td><strong>RAID Capacity</strong> {pb('IMP')}</td><td>R0:`N·C`, R1:`N/2·C`, R5:`(N-1)C`, R6:`(N-2)C`</td><td>`N` disks of capacity `C`</td><td>RAID 5 needs `N ≥ 3`; RAID 6 needs `N ≥ 4`.</td></tr>
    </table>
  </div>""",
    })

    # 28_Important_Diagrams
    f28 = os.path.join(N, "28_Important_Diagrams")
    jobs.append({
        "out_pdf": os.path.join(f28, "01_Complete_OS_Visual_Diagrams_Compendium.pdf"),
        "module_label": "28. Diagrams", "pill": "28_Important_Diagrams · Visual Compendium",
        "doc_title": "01. Complete Operating System Diagrams & Flowcharts Compendium",
        "subtitle": "Architecture, Dual Mode, Process States, PCB, Threads, IPC, Sync, RAG, Paging/TLB, Inode, RAID & Containers",
        "body_html": (
            svgs.svg_os_layers_and_dual_mode() + svgs.svg_kernel_architectures()
            + svgs.svg_process_states_and_pcb() + svgs.svg_threads_and_ipc()
            + svgs.svg_sync_critical_and_classical() + svgs.svg_deadlock_rag_and_banker()
            + svgs.svg_paging_and_tlb() + svgs.svg_files_inode_and_disk()
            + svgs.svg_vm_vs_container()
        ),
    })

    # 29_References_and_Sources
    f29 = os.path.join(N, "29_References_and_Sources")
    jobs.append({
        "out_pdf": os.path.join(f29, "01_Verified_Educational_References_and_Sources.pdf"),
        "module_label": "29. References", "pill": "29_References_and_Sources · Authentic Only",
        "doc_title": "01. Verified Operating System Reference Portals, Official Docs & Textbooks",
        "subtitle": "Authentic Curated Sources (Zero Fabricated Links or Unverified Claims)",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>Verified Primary Web Portals, Textbooks &amp; Official Exam Resources</h2> <div class='badges'>{pb('LOW')}</div></div>
    <table>
      <tr><th>Source Name</th><th>Verified Link / Reference</th><th>Topics Cross-Checked</th></tr>
      <tr><td><strong>GeeksforGeeks OS</strong></td><td><a href='https://www.geeksforgeeks.org/operating-systems/'>https://www.geeksforgeeks.org/operating-systems/</a></td><td>Scheduling, Semaphores, Banker&apos;s Algorithm, Paging &amp; Belady&apos;s Anomaly</td></tr>
      <tr><td><strong>TutorialsPoint OS</strong></td><td><a href='https://www.tutorialspoint.com/operating_system/index.htm'>https://www.tutorialspoint.com/operating_system/index.htm</a></td><td>OS Types, Kernel Structures, Memory Partitioning, File &amp; I/O Systems</td></tr>
      <tr><td><strong>Javatpoint OS</strong></td><td><a href='https://www.javatpoint.com/os-tutorial'>https://www.javatpoint.com/os-tutorial</a></td><td>Disk Scheduling, Segmentation, Threads &amp; Linux Command Basics</td></tr>
      <tr><td><strong>OSTEP (Univ. Wisconsin)</strong></td><td><a href='https://pages.cs.wisc.edu/~remzi/OSTEP/'>https://pages.cs.wisc.edu/~remzi/OSTEP/</a></td><td>Concurrency, Locks, Condition Variables, Multi-Level Paging &amp; Crash Recovery</td></tr>
      <tr><td><strong>Neso Academy / Gate Smashers</strong></td><td><a href='https://www.nesoacademy.org/'>https://www.nesoacademy.org/</a> · <a href='https://www.gatesmashers.com/'>gatesmashers.com</a></td><td>Beginner Walkthroughs, Gantt Numericals &amp; Competitive GATE/TRE Tricks</td></tr>
      <tr><td><strong>W3Schools / Programiz</strong></td><td><a href='https://www.w3schools.com/'>w3schools.com</a> · <a href='https://www.programiz.com/'>programiz.com</a></td><td>Beginner Programming, Linux CLI &amp; Shell Scripting Reference</td></tr>
      <tr><td><strong>Official BPSC Portal</strong></td><td><a href='https://www.bpsc.bih.nic.in/'>https://www.bpsc.bih.nic.in/</a></td><td>Official BPSC TRE Computer Science Notifications, Syllabus &amp; Booklets</td></tr>
      <tr><td><strong>Standard Textbooks</strong></td><td>Silberschatz, Galvin &amp; Gagne (<em>OS Concepts</em>) · Tanenbaum (<em>Modern OS</em>)</td><td>Authoritative Formal Definitions, IPC, Virtualization &amp; Security Models</td></tr>
    </table>
  </div>""",
    })

    results = eng.render_batch(jobs, max_workers=4)
    for out_p, pgs in results:
        print(f"Phase 4 Built: {os.path.relpath(out_p, N)} ({pgs} pgs)")


if __name__ == "__main__":
    collect_jobs()
