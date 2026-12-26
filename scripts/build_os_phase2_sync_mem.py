"""
Phase 2 Builder: Generates Folders 08 through 13 inside:
  BPSC TRE 4.0/3.Operating_Systems/Notes/
Includes Synchronization + Semaphore traces, Deadlock + 10 verified Banker's numericals,
Memory Fit + Fragmentation numericals, Paging/TLB 15 solved numericals, Segmentation +
6 numericals, and Virtual Memory + 20 verified Page Replacement numericals.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import os_notes_engine as eng
import os_svgs as svgs

pb, sb = eng.pbadge, eng.sbadge
REFS_MEM = (
    "<div class='ref-strip'><strong>Verified References:</strong> "
    "<a href='https://www.geeksforgeeks.org/operating-systems/'>GeeksforGeeks OS</a> · "
    "<a href='https://www.tutorialspoint.com/operating_system/index.htm'>TutorialsPoint OS</a> · "
    "<a href='https://pages.cs.wisc.edu/~remzi/OSTEP/'>OSTEP</a> · "
    "Silberschatz Galvin (Ch 6–10)</div>"
)


def _banker_card(nid: int, title: str, alloc: list[list[int]], max_m: list[list[int]], avail: list[int],
                 req_pid: int | None = None, req_vec: list[int] | None = None) -> str:
    res = eng.verify_banker(alloc, max_m, avail)
    rows = []
    for i in range(len(alloc)):
        rows.append(f"<tr><td><strong>P{i}</strong></td><td>{alloc[i]}</td><td>{max_m[i]}</td><td><strong>{res['need'][i]}</strong></td></tr>")
    trace_li = "".join(f"<li>{t}</li>" for t in res["traces"]) or "<li>No process satisfied Need ≤ Work initially!</li>"
    extra = ""
    if req_pid is not None and req_vec is not None:
        need_p = res["need"][req_pid]
        if any(req_vec[j] > need_p[j] for j in range(len(avail))):
            extra = f"<div class='trap-box'><strong>Request P{req_pid}={req_vec}:</strong> Exceeds Need {need_p} → <strong>ERROR / DENIED!</strong></div>"
        elif any(req_vec[j] > avail[j] for j in range(len(avail))):
            extra = f"<div class='trap-box'><strong>Request P{req_pid}={req_vec}:</strong> Exceeds Available {avail} → <strong>P{req_pid} MUST WAIT!</strong></div>"
        else:
            na = [list(r) for r in alloc]; na[req_pid] = [na[req_pid][j] + req_vec[j] for j in range(len(avail))]
            nav = [avail[j] - req_vec[j] for j in range(len(avail))]
            r2 = eng.verify_banker(na, max_m, nav)
            if r2["safe"]:
                extra = f"<div class='ok-box'><strong>Request P{req_pid}={req_vec} Test:</strong> New Avail={nav} → SAFE! Seq: <code>{' → '.join(r2['seq'])}</code> → <strong>GRANTED!</strong></div>"
            else:
                extra = f"<div class='trap-box'><strong>Request P{req_pid}={req_vec} Test:</strong> New Avail={nav} leads to <strong>UNSAFE STATE</strong> → <strong>DENIED (P{req_pid} waits)!</strong></div>"

    state_box = (
        f"<div class='ok-box'><strong>SAFE STATE [OK]</strong> &nbsp; Safe Sequence: <code>{' → '.join(res['seq'])}</code></div>"
        if res["safe"] else
        "<div class='trap-box'><strong>UNSAFE STATE / DEADLOCK RISK [TRAP]</strong> — Not all processes can finish!</div>"
    )
    return f"""
  <div class='num-card'>
    <div class='sec-hdr'><h2>Numerical {nid}: {title}</h2> <div class='badges'>{pb('IMP')}</div></div>
    <div class='two-col'>
      <div>
        <table style='font-size:7.9pt'><tr><th>Proc</th><th>Alloc</th><th>Max</th><th>Need (Max-Alloc)</th></tr>{''.join(rows)}</table>
        <div class='frm-box' style='font-size:8pt'><strong>Initial Available:</strong> <code>{avail}</code></div>
      </div>
      <div>
        <strong>Step-by-Step Safety Execution:</strong>
        <ol class='pts' style='font-size:8pt'>{trace_li}</ol>
      </div>
    </div>
    {state_box}{extra}
  </div>"""


def _mem_fit_card(nid: int, title: str, parts: list[int], procs: list[int]) -> str:
    def run_fit(mode: str):
        rem = list(parts); alloc = []; last = 0
        for ps in procs:
            chosen = -1
            if mode == "First Fit":
                for i, r in enumerate(rem):
                    if r >= ps: chosen = i; break
            elif mode == "Best Fit":
                cands = [(r, i) for i, r in enumerate(rem) if r >= ps]
                if cands: chosen = min(cands)[1]
            elif mode == "Worst Fit":
                cands = [(r, i) for i, r in enumerate(rem) if r >= ps]
                if cands: chosen = max(cands, key=lambda x: (x[0], -x[1]))[1]
            else:  # Next Fit
                for k in range(len(rem)):
                    idx = (last + k) % len(rem)
                    if rem[idx] >= ps: chosen = idx; last = idx; break
            if chosen == -1:
                alloc.append(f"{ps}K→WAIT")
            else:
                alloc.append(f"{ps}K→Blk{chosen+1}({rem[chosen]}K, rem {rem[chosen]-ps}K)")
                rem[chosen] -= ps
        unalloc = [ps for ps, a in zip(procs, alloc) if "WAIT" in a]
        return ", ".join(alloc), sum(rem), unalloc
    r_rows = "".join(
        f"<tr><td><strong>{m}</strong></td><td>{a}</td><td>{fr}K</td><td>{'None (All Fit)' if not u else str(u)+' Blocked!'}</td></tr>"
        for m in ("First Fit", "Best Fit", "Worst Fit", "Next Fit")
        for a, fr, u in [run_fit(m)]
    )
    return f"""
  <div class='num-card'>
    <div class='sec-hdr'><h2>Memory Fit Numerical {nid}: {title}</h2> <div class='badges'>{pb('IMP')}</div></div>
    <p style='margin:2px 0;font-size:8.4pt'><strong>Partitions:</strong> <code>{parts}</code> (KB) &nbsp;|&nbsp; <strong>Requests:</strong> <code>{procs}</code> (KB)</p>
    <table style='font-size:7.8pt'><tr><th>Strategy</th><th>Placement Trace</th><th>Free Left</th><th>Waiting?</th></tr>{r_rows}</table>
  </div>"""


def _pr_card(nid: int, title: str, algo: str, ref: list[int], frames: int, note: str = "") -> str:
    res = eng.simulate_page_replacement(algo, ref, frames)
    tbl = eng.html_page_frame_table(ref, res, frames, algo)
    return f"""
  <div class='num-card'>
    <div class='sec-hdr'><h2>VM Numerical {nid}: {title} ({algo}, {frames} Frames)</h2> <div class='badges'>{pb('IMP')}</div></div>
    {tbl}
    <div class='ok-box' style='font-size:8.2pt'>
      <strong>Verified Output:</strong> Page Faults = <strong>{res['faults']}</strong> ({res['fault_ratio']*100:.1f}%) · Hits = <strong>{res['hits']}</strong> ({res['hit_ratio']*100:.1f}%).
      {f" <em>{note}</em>" if note else ""}
    </div>
  </div>"""


def collect_jobs() -> list[dict]:
    N = eng.NOTES_ROOT
    jobs = []

    # =========================================================================
    # 08. Process Synchronization (32 topics)
    # =========================================================================
    f08 = os.path.join(N, "08_Process_Synchronization")
    jobs.append({
        "out_pdf": os.path.join(f08, "01_Critical_Section_Peterson_Hardware_and_Semaphores.pdf"),
        "module_label": "08. Synchronization", "pill": "08_Process_Synchronization · Part 1/2",
        "doc_title": "01. Race Conditions, Critical Section, Peterson, Hardware & Semaphores",
        "subtitle": "Mutual Exclusion/Progress/Bounded Waiting, Test-And-Set, CAS, Mutex, Binary/Counting Semaphores & Monitors",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>8.1 Race Condition &amp; Critical Section Problem Criteria</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <div class='def-box'><strong>Race Condition:</strong> When two or more concurrent threads access and modify shared data simultaneously (e.g., `count++` compiles to Load-Inc-Store), the final result depends on interleaving order! <strong>Synchronization</strong> coordinates ordering cleanly beyond basic mutual exclusion.</div>
    <ul class='pts'>
      <li><strong>Critical Section Parts:</strong> <code>Entry Section</code> (request lock) → <code>Critical Section</code> (shared access) → <code>Exit Section</code> (release lock) → <code>Remainder Section</code>.</li>
      <li><strong>3 Mandatory Requirements {pb('IMP')}:</strong> (1) <strong>Mutual Exclusion</strong> (at most 1 process inside CS) · (2) <strong>Progress</strong> (only waiting processes inside Entry/Exit decide next entrant without infinite postponement) · (3) <strong>Bounded Waiting</strong> (strict finite limit on how many times others enter CS before a waiting process enters!).</li>
    </ul>
    {svgs.svg_sync_critical_and_classical()}
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>8.2 Peterson&apos;s Solution, Hardware Atomic Ops, Semaphores &amp; Monitors</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ul class='pts'>
      <li><strong>Peterson&apos;s 2-Process Software Solution (`flag[2]`, `turn`):</strong> Process `i` sets `flag[i]=true; turn=j; while(flag[j] && turn==j);` — satisfies ALL 3 CS rules! (Extends **Dekker&apos;s** earliest 2-process software algorithm cleanly).</li>
      <li><strong>Hardware Synchronization (Atomic Instructions):</strong> <strong>Test-And-Set (`TAS`)</strong> &amp; <strong>Compare-And-Swap (`CAS`)</strong> execute read+modify atomically without interrupts — enforce Mutual Exclusion &amp; Progress cleanly, though raw spinlocks consume busy-wait CPU and don't ensure bounded waiting without queuing!</li>
      <li><strong>Mutex Locks vs Spinlocks vs Semaphores {pb('IMP')}:</strong> <strong>Mutex</strong> has <em>strict thread ownership</em> (only locker can unlock!). <strong>Spinlock</strong> busy-waits in loop (zero context-switch cost on multicore for tiny CS). <strong>Semaphore `S`</strong> uses atomic <code>wait(P): S--; if(S&lt;0) block()</code> and <code>signal(V): S++; if(S&lt;=0) wakeup()</code>!
        <ul class='pts'>
          <li><strong>Binary Semaphore (`0` or `1`):</strong> Mutual exclusion (no strict ownership). <strong>Counting Semaphore (`-∞..+∞`):</strong> Resource pool counting; if `S = -4`, exact <strong>`4` processes are blocked</strong> in its queue!</li>
        </ul>
      </li>
      <li><strong>Monitors &amp; Priority Inversion:</strong> <strong>Monitor</strong> is a high-level OOP synchronization construct guaranteeing 1 active thread inside via Condition Variables (`wait()/signal()`). <strong>Priority Inversion:</strong> High-priority thread waits on lock held by Low-priority thread preempted by Medium-priority threads → fixed by <strong>Priority Inheritance</strong>!</li>
    </ul>
  </div>{REFS_MEM}""",
    })

    jobs.append({
        "out_pdf": os.path.join(f08, "02_Classical_Sync_Problems_and_Semaphore_Traces.pdf"),
        "module_label": "08. Synchronization", "pill": "08_Process_Synchronization · Part 2/2",
        "doc_title": "02. Classical Synchronization Problems & Semaphore Numerical Traces",
        "subtitle": "Bounded Buffer Producer-Consumer, Readers-Writers, Dining Philosophers, Sleeping Barber & 6 Traces",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>8.3 Four Classical Synchronization Problems</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <table>
      <tr><th>Classical Problem</th><th>Semaphores &amp; Initial Values</th><th>Deadlock / Starvation Trap</th></tr>
      <tr><td><strong>Producer-Consumer (Bounded Buffer)</strong> {pb('IMP')}</td><td><code>mutex=1</code>, <code>empty=N</code>, <code>full=0</code></td><td>Producer MUST run `wait(empty)` <strong>BEFORE</strong> `wait(mutex)` — reversing causes Deadlock!</td></tr>
      <tr><td><strong>Readers-Writers</strong> {pb('IMP')}</td><td><code>rw_mutex=1</code>, <code>mutex=1</code>, <code>read_cnt=0</code></td><td>1st reader locks `rw_mutex`; last unlocks. Allows parallel readers, risks writer starvation!</td></tr>
      <tr><td><strong>Dining Philosophers</strong> {pb('IMP')}</td><td><code>chopstick[5] = {{1,1,1,1,1}}</code></td><td>If all 5 grab Left chopstick simultaneously → Circular Deadlock! Fix: ≤4 seated OR odd/even pick order!</td></tr>
      <tr><td><strong>Sleeping Barber</strong></td><td><code>customers=0</code>, <code>barber=0</code>, <code>mutex=1</code></td><td>Coordinates barber sleeping when chairs empty &amp; customer leaving when waiting room full.</td></tr>
    </table>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>8.4 Solved Semaphore Value Traces &amp; Race Output Problems (6 Solved)</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ol class='pts'>
      <li><strong>Counting Semaphore Trace 1:</strong> `S = 7`. Operations: `5 P()`, `3 V()`, `4 P()`, `2 V()` → Final `S = 7 - 5 + 3 - 4 + 2 =` <strong>`3`</strong> (0 blocked).</li>
      <li><strong>Blocked Count Trace 2:</strong> `S = 5` followed by `8 P()` and `1 V()`. Final `S = 5 - 8 + 1 =` <strong>`-2`</strong> → <strong>Exact `2` processes waiting blocked in queue!</strong></li>
      <li><strong>Concurrency Bound Trace 3:</strong> Initial `S = 10` protects a 10-printer pool; `14` processes execute `wait(S)`. `10` acquire printers concurrently; `S = -4` (`4` blocked).</li>
      <li><strong>Producer-Consumer Trace 4:</strong> Buffer size `N = 5`, starts `empty=5, full=0`. After `4` Produce ops and `1` Consume op → `empty = 2, full = 3`.</li>
      <li><strong>Deadlock Order Bug Trace 5:</strong> Producer swaps lines to `wait(mutex); wait(full_or_empty)`: when buffer full (`empty=0`), Producer blocks on `empty` WHILE holding `mutex=0` → Consumer cannot acquire `mutex` → <strong>Permanent Deadlock!</strong></li>
      <li><strong>Shared Counter Interleave Trace 6:</strong> `count = 5`. Producer `count++` reads `5` (preempted), Consumer `count--` writes `4`, Producer writes `6` → Lost update! Final `count` can be **`4`, `5`, or `6`** without mutex!</li>
    </ol>
  </div>{REFS_MEM}""",
    })

    # =========================================================================
    # 09. Deadlock (30 topics + 10 Verified Banker's & RAG Numericals)
    # =========================================================================
    f09 = os.path.join(N, "09_Deadlock")
    jobs.append({
        "out_pdf": os.path.join(f09, "01_Deadlock_Conditions_RAG_Prevention_and_Recovery.pdf"),
        "module_label": "09. Deadlock", "pill": "09_Deadlock · Part 1/2",
        "doc_title": "01. Deadlock Conditions, RAG, Prevention, Avoidance & Recovery",
        "subtitle": "4 Coffman Conditions, Single/Multi-Instance RAG, Safe/Unsafe State & Deadlock vs Starvation/Livelock",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>9.1 Deadlock Definition &amp; 4 Necessary Coffman Conditions</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <div class='def-box'><strong>Deadlock:</strong> Permanent blocking of a set of processes where each process holds a resource and waits indefinitely for another resource held by a peer in the same set!</div>
    <div class='ex-box'><strong>Real-Life Example:</strong> Two cars meet nose-to-nose on a single-lane narrow bridge; neither reverses to let the other pass!</div>
    <ul class='pts'>
      <li><strong>1. Mutual Exclusion:</strong> Resource non-shareable (only 1 process uses an instance at a time).</li>
      <li><strong>2. Hold and Wait:</strong> Process holds ≥1 resource while waiting for additional resources.</li>
      <li><strong>3. No Preemption:</strong> Resources cannot be forcibly snatched; released only voluntarily.</li>
      <li><strong>4. Circular Wait:</strong> Closed chain `P0 → P1 → ... → Pn → P0` waiting for each other.</li>
    </ul>
    {svgs.svg_deadlock_rag_and_banker()}
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>9.2 Handling Strategies: Prevention, Avoidance, Detection &amp; Recovery</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <table>
      <tr><th>Strategy</th><th>Mechanism &amp; How It Works</th><th>Exam Notes &amp; Trade-offs</th></tr>
      <tr><td><strong>Prevention</strong></td><td>Disables ≥1 of the 4 Coffman conditions structurally</td><td>Break Circular Wait via strict ascending <strong>Resource Numbering</strong> (practical!)</td></tr>
      <tr><td><strong>Avoidance</strong> {pb('IMP')}</td><td>Requires `Max` claim advance info; grants only if <strong>Safe State</strong> persists</td><td><strong>Banker&apos;s Algorithm</strong>: `Unsafe` ≠ Deadlock immediately, just <em>risk</em> of deadlock!</td></tr>
      <tr><td><strong>Detection &amp; Recovery</strong></td><td>Runs RAG cycle check (single) or `O(mn^2)` vector algorithm</td><td>Recover via Process Termination (kill all or 1-by-1) or Resource Preemption + Rollback!</td></tr>
      <tr><td><strong>Ostrich Algorithm</strong></td><td>Ignore deadlock completely assuming rare occurrence</td><td>Used by Windows &amp; Linux for user processes (high speed, zero check overhead)</td></tr>
    </table>
    <div class='frm-box'><strong>Min Resources Formula Without Deadlock:</strong> With `P` processes each needing at most `K` instances of a resource: Max deadlock resources = <code>P·(K - 1)</code>; Minimum deadlock-free resources = <strong><code>P·(K - 1) + 1</code></strong>!</div>
  </div>{REFS_MEM}""",
    })

    b_cards = [
        _banker_card(1, "Standard 5-Process Banker Safety Sequence",
                     [[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]], [[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]], [3,3,2]),
        _banker_card(2, "Same System + Immediate Request P1 = [1, 0, 2]",
                     [[0,1,0],[2,0,0],[3,0,2],[2,1,1],[0,0,2]], [[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]], [3,3,2], req_pid=1, req_vec=[1,0,2]),
        _banker_card(3, "Banker Denial Check: Request P0 = [0, 2, 0] (on post-P1 state)",
                     [[0,1,0],[3,0,2],[3,0,2],[2,1,1],[0,0,2]], [[7,5,3],[3,2,2],[9,0,2],[2,2,2],[4,3,3]], [2,3,0], req_pid=0, req_vec=[0,2,0]),
        _banker_card(4, "Unsafe State / Deadlock Detection Example",
                     [[1,0,1],[2,1,0],[1,1,1]], [[3,2,2],[2,2,2],[2,2,2]], [0,1,0]),
        _banker_card(5, "4-Process System with Total Resources Vector [9, 3, 6]",
                     [[1,0,0],[6,1,2],[2,1,1],[0,0,2]], [[3,2,2],[6,1,3],[3,1,4],[4,2,2]], [0,1,1]),
        _banker_card(6, "Safe Sequence with Resource Request Grant (4 Processes)",
                     [[0,0,1,2],[1,0,0,0],[1,3,5,4],[0,6,3,2]], [[0,0,1,2],[1,7,5,0],[2,3,5,6],[0,6,5,2]], [1,5,2,0], req_pid=1, req_vec=[0,4,2,0]),
        _banker_card(7, "Unsafe Request Transition Check (Must Wait!)",
                     [[2,0,1],[1,1,0],[0,2,1]], [[4,1,2],[2,2,1],[1,3,2]], [1,0,1], req_pid=0, req_vec=[1,0,1]),
        _banker_card(8, "3-Process Balanced Safe Recovery",
                     [[2,1],[1,2],[1,0]], [[4,3],[3,3],[2,2]], [2,1]),
    ]
    n9_10 = """
  <div class='num-card'>
    <div class='sec-hdr'><h2>Numerical 9 &amp; 10: Pigeonhole Formula &amp; Multi-Instance RAG Check</h2> <div class='badges'><span class='pb pb-imp'>★ IMP</span></div></div>
    <ul class='pts'>
      <li><strong>Numerical 9 (BPSC Classic):</strong> A system has `3` processes each requiring `4` tape drives. Find the minimum drives guaranteeing zero deadlock.<br>
      <strong>Solution:</strong> Worst case each holds `K - 1 = 3` drives (`3 × 3 = 9`) and waits for 1 more → Minimum safe drives = <code>3(4 - 1) + 1 = 10 drives</code>!</li>
      <li><strong>Numerical 10 (Multi-Instance RAG Analysis):</strong> Processes `P1, P2, P3` share `R1` (2 instances) and `R2` (2 instances). Even if cycle `P1 → R1 → P2 → R2 → P1` forms, if `P3` holds the 2nd instance of `R1` and finishes cleanly, `P3` releases `R1` breaking the cycle → <strong>No Deadlock!</strong></li>
    </ul>
  </div>"""
    jobs.append({
        "out_pdf": os.path.join(f09, "02_Bankers_Algorithm_10_Solved_Numericals.pdf"),
        "module_label": "09. Deadlock", "pill": "09_Deadlock · Part 2/2 (10 Solved)",
        "doc_title": "02. Deadlock & Banker's Algorithm: 10 Verified Solved Numericals",
        "subtitle": "Need Matrix, Available Vector, Safe Sequences, Request Grant/Denial & Deadlock-Free Resource Bounds",
        "body_html": "".join(b_cards) + n9_10 + REFS_MEM,
    })

    # =========================================================================
    # 10. Memory Management (28 topics + Solved Fit & Fragmentation Numericals)
    # =========================================================================
    f10 = os.path.join(N, "10_Memory_Management")
    jobs.append({
        "out_pdf": os.path.join(f10, "01_Address_Binding_Linking_Contiguous_and_Fragmentation.pdf"),
        "module_label": "10. Memory Mgmt", "pill": "10_Memory_Management · Part 1/2",
        "doc_title": "01. Address Binding, MMU, Partitions, Fragmentation & Buddy System",
        "subtitle": "Compile/Load/Execution Binding, Static vs Dynamic Linking, Swapping, Compaction & Fit Strategies",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>10.1 Address Binding, MMU Relocation &amp; Loading/Linking</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ul class='pts'>
      <li><strong>Logical vs Physical Address {pb('IMP')}:</strong> CPU generates <strong>Logical (Virtual) Address</strong>; the hardware <strong>Memory Management Unit (MMU)</strong> adds the Base/Relocation register at runtime to compute the actual <strong>Physical RAM Address</strong> (`PA = Base + LA`, guarding `LA &lt; Limit`)!</li>
      <li><strong>3 Address Binding Times:</strong> <strong>Compile-Time</strong> (absolute fixed RAM coords, MS-DOS `.com`) · <strong>Load-Time</strong> (relocatable code bound when loaded) · <strong>Execution-Time</strong> (allows moving processes in RAM during execution — requires MMU hardware!).</li>
      <li><strong>Dynamic Loading vs Dynamic Linking:</strong> Dynamic Loading loads routines ONLY when called (saves RAM); Dynamic Linking (`.dll`/`.so`) defers library linking to execution time (allows shared libraries across processes!).</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>10.2 Contiguous Partitions, Fragmentation &amp; Buddy System</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <table>
      <tr><th>Concept</th><th>Partition Rule &amp; Issue</th><th>Exact Fragmentation Impact</th></tr>
      <tr><td><strong>Fixed Partitioning</strong></td><td>RAM divided statically into fixed-size slots</td><td>Suffers <strong>Internal Fragmentation</strong> (unused leftover space INSIDE assigned block!) + limited degree of multiprogramming</td></tr>
      <tr><td><strong>Variable Partitioning</strong></td><td>Exact requested size allocated dynamically</td><td>Zero internal frag initially; suffers <strong>External Fragmentation</strong> (enough total free RAM exists, but split into non-contiguous small holes!)</td></tr>
      <tr><td><strong>Compaction &amp; Buddy System</strong></td><td>Compaction shuffles RAM into 1 big hole (`O(RAM)` slow, needs exec-time binding); Buddy splits `2^k` blocks</td><td>Buddy System merges adjacent equal free `2^k` buddies swiftly with `O(log N)` split/coalesce</td></tr>
    </table>
    <ul class='pts'>
      <li><strong>4 Allocation Fits:</strong> <strong>First Fit</strong> (1st hole `≥ size`, fastest) · <strong>Next Fit</strong> (circular scan from last alloc) · <strong>Best Fit</strong> (smallest hole `≥ size`, leaves tiny unusable slivers!) · <strong>Worst Fit</strong> (largest hole, leaves big usable holes!).</li>
    </ul>
  </div>{REFS_MEM}""",
    })

    fit_cards = [
        _mem_fit_card(1, "Classic Exam Benchmark Comparison", [100, 500, 200, 300, 600], [212, 417, 112, 426]),
        _mem_fit_card(2, "Tight Fit vs Worst Fit Trap", [300, 600, 350, 200, 750, 125], [115, 500, 358, 200, 375]),
        _mem_fit_card(3, "Small Holes Fragmentation Test", [150, 350, 250, 400], [120, 220, 180, 160]),
    ]
    frag_nums = """
  <div class='num-card'>
    <div class='sec-hdr'><h2>Numerical 4–6: Fragmentation, Utilization &amp; Relocation Calculations</h2> <div class='badges'><span class='pb pb-imp'>★ IMP</span></div></div>
    <ol class='pts'>
      <li><strong>Internal + External Fragmentation Calculation:</strong> Partitions `[200K, 400K, 600K]`. Requests `[150K, 320K, 100K]` assigned via Fixed Best Fit → `150K→200K (50K int)`, `320K→400K (80K int)`, `100K→600K (500K int)`. Total Internal Frag = `630K`, Utilization = `570 / 1200 =` <strong>`47.5%`</strong>!</li>
      <li><strong>MMU Physical Address &amp; Trap Check:</strong> Base = `14000`, Limit = `4096`. For Logical `2500` → `2500 &lt; 4096`, `PA = 14000 + 2500 = 16500`. For Logical `4200` → `4200 ≥ 4096` → <strong>Trap: Addressing Error!</strong></li>
      <li><strong>External Fragmentation Proof:</strong> Variable memory has `3` scattered free holes `[120K, 180K, 90K]` = `390K` total free, yet a `220K` process CANNOT load → `390K` External Fragmentation (solved by <strong>Compaction</strong> or <strong>Paging</strong>!).</li>
    </ol>
  </div>"""
    jobs.append({
        "out_pdf": os.path.join(f10, "02_Memory_Allocation_Strategies_and_Numericals.pdf"),
        "module_label": "10. Memory Mgmt", "pill": "10_Memory_Management · Part 2/2",
        "doc_title": "02. Memory Allocation Strategies (First/Best/Worst/Next) & Numericals",
        "subtitle": "Comparative Placement Traces on Shared Inputs, Utilization & Fragmentation Calculations",
        "body_html": "".join(fit_cards) + frag_nums + REFS_MEM,
    })

    # =========================================================================
    # 11. Paging (24 topics + 15 Verified Solved Numericals)
    # =========================================================================
    f11 = os.path.join(N, "11_Paging")
    jobs.append({
        "out_pdf": os.path.join(f11, "01_Paging_Hardware_TLB_Multilevel_Inverted_and_Bits.pdf"),
        "module_label": "11. Paging", "pill": "11_Paging · Part 1/2",
        "doc_title": "01. Paging Hardware, TLB Effective Access Time & Page Tables",
        "subtitle": "Pages vs Frames, Page Table Bits (Valid/Dirty/Ref), Multilevel, Inverted & Hashed Page Tables",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>11.1 Paging Mechanism, TLB Cache &amp; PTE Control Bits</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <div class='def-box'><strong>Paging:</strong> Non-contiguous memory scheme dividing Physical RAM into fixed-size <strong>Frames</strong> and Logical memory into equal-size <strong>Pages</strong> (`Page Size == Frame Size = 2^d bytes`). Eliminates External Fragmentation completely (only tiny Internal Fragmentation of average `PageSize / 2` in the last page!).</div>
    {svgs.svg_paging_and_tlb()}
    <div class='two-col'>
      <div>
        <strong>Page Table Registers &amp; PTE Bits:</strong>
        <ul class='pts'>
          <li><strong>PTBR / PTLR:</strong> Base &amp; Length registers pointing to process page table in RAM.</li>
          <li><strong>Valid / Invalid Bit:</strong> `1` = page in RAM; `0` = not in RAM (triggers Page Fault!).</li>
          <li><strong>Dirty (Modified) Bit:</strong> `1` if page written in RAM → must write back to disk on eviction!</li>
          <li><strong>Reference Bit &amp; Protection Bits:</strong> Used by Clock/LRU; Read/Write/Execute access guards.</li>
        </ul>
      </div>
      <div>
        <strong>Advanced Page Table Structures:</strong>
        <ul class='pts'>
          <li><strong>Multilevel (Hierarchical) Paging:</strong> Pages the huge outer page table itself so it needn't sit contiguously in RAM!</li>
          <li><strong>Hashed Page Table:</strong> Hash page # → linked bucket list (handles sparse 64-bit address spaces).</li>
          <li><strong>Inverted Page Table {pb('IMP')}:</strong> <strong>ONE single global table</strong> with 1 entry per <em>physical RAM frame</em> (`(PID, page#)`), drastically shrinking RAM usage regardless of process count!</li>
        </ul>
      </div>
    </div>
  </div>{REFS_MEM}""",
    })

    jobs.append({
        "out_pdf": os.path.join(f11, "02_Paging_and_TLB_15_Solved_Numericals.pdf"),
        "module_label": "11. Paging", "pill": "11_Paging · Part 2/2 (15 Solved)",
        "doc_title": "02. Paging & TLB Address Translation: 15 Solved Exam Numericals",
        "subtitle": "Address Bit Splitting, Binary/Hex Translation, Page Table Size, Multilevel & TLB EAT Problems",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>11.2 15 Complete Step-by-Step Paging &amp; TLB Numericals</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ol class='pts' style='font-size:8.6pt;line-height:1.35'>
      <li><strong>Address Bits Split (1):</strong> Logical Address Space = `64 KB` (`2^16 B`), Page Size = `4 KB` (`2^12 B`), Physical RAM = `1 MB` (`2^20 B`). Pages = `2^16 / 2^12 = 16` (`4 bits` `p`); Offset = `12 bits` (`d`); Frames = `2^20 / 2^12 = 256` (`8 bits` `f`); Physical Addr = `8 + 12 = 20 bits`.</li>
      <li><strong>Direct Page Table Lookup (2):</strong> Page Size = `1024 B`, Page Table `[0→5, 1→1, 2→8, 3→2]`. Find PA for LA `2050`: `p = 2050 // 1024 = 2`, `d = 2050 % 1024 = 2`. Frame for `p=2` is `8` → `PA = 8 × 1024 + 2 =` <strong>`8194`</strong>!</li>
      <li><strong>Hex Address Translation (3):</strong> 16-bit LA `0x34A2`, Page Size `4 KB` (`12` offset bits = lower `3 hex digits`). `p = 0x3`, `d = 0x4A2`. If Frame `0x3 → 0x9`, then `PA =` <strong>`0x94A2`</strong>!</li>
      <li><strong>Binary Address Split (4):</strong> 8-bit LA `10110101` with `32-byte` (`2^5`) page size → Top `3` bits `101` = Page `5`; Lower `5` bits `10101` = Offset `21`. If frame `3` (`011`), PA = `01110101` (`117`).</li>
      <li><strong>Page Table Size (5):</strong> 32-bit VA (`4 GB`), Page Size `4 KB` (`2^12`), PTE size `4 Bytes`. Entries = `2^32 / 2^12 = 2^20 = 1M`. Table Size = `1M × 4B =` <strong>`4 MB`</strong> per process!</li>
      <li><strong>Inverted Page Table Entries (6):</strong> 64-bit VA, `8 GB` RAM (`2^33 B`), Page Size `4 KB` (`2^12`). Entries = Number of Physical Frames = `2^33 / 2^12 =` <strong>`2^21` (~2M entries total system-wide!)</strong>.</li>
      <li><strong>TLB Effective Access Time (7) {pb('IMP')}:</strong> TLB Hit `h = 80%`, TLB time `c = 20 ns`, RAM `m = 100 ns`. `EAT = 0.80(20 + 100) + 0.20(20 + 200) = 96 + 44 =` <strong>`140 ns`</strong>!</li>
      <li><strong>TLB Slowdown Ratio (8):</strong> `h = 90%`, `c = 10 ns`, `m = 90 ns`. `EAT = 0.90(100) + 0.10(190) = 90 + 19 = 109 ns`. Slowdown vs `90 ns` raw RAM = `(109 - 90)/90 = 21.1%`.</li>
      <li><strong>Zero-Cost TLB Lookup Case (9):</strong> `h = 98%`, TLB time `0 ns`, RAM `120 ns`. `EAT = 0.98(120) + 0.02(240) =` <strong>`122.4 ns`</strong>!</li>
      <li><strong>2-Level Page Table Design (10):</strong> 32-bit VA, `4 KB` (`12` offset bits), `4B` PTE. Inner table `4KB / 4B = 1024 = 2^10` entries (`10 bits`). Outer = `32 - 10 - 12 = 10 bits` (Outer size = `4 KB`!).</li>
      <li><strong>3-Level Page Table EAT (11):</strong> Without TLB: `3` table lookups + `1` data = `4m` RAM accesses. With `95%` TLB hit (`c=10ns, m=100ns`): `EAT = 0.95(110) + 0.05(10 + 400) =` <strong>`125 ns`</strong>!</li>
      <li><strong>Maximum Internal Fragmentation (12):</strong> Page size = `8 KB`. Avg internal frag per process = `4 KB`; worst-case = `8191 B` (`PageSize - 1`).</li>
      <li><strong>Optimal Page Size Formula (13):</strong> Process size `s = 128 KB`, PTE `e = 4B`. Optimal page size `p = √(2 · s · e) = √(2 · 2^17 · 4) = √(2^20) =` <strong>`1024 B (1 KB)`</strong>!</li>
      <li><strong>Physical Memory Bit Width (14):</strong> `32` frames (`5` bits) and `2 KB` page (`11` bits) → `PA = 5 + 11 =` <strong>`16 bits` (`64 KB` RAM)</strong>.</li>
      <li><strong>Frame Count from RAM &amp; Offset (15):</strong> Physical RAM `16 GB` (`2^34`), Page size `16 KB` (`2^14`) → Frames = `2^34 / 2^14 = 2^20` (`1,048,576` frames; `20` frame bits).</li>
    </ol>
  </div>{REFS_MEM}""",
    })

    # =========================================================================
    # 12. Segmentation (13 topics + solved numericals)
    # =========================================================================
    f12 = os.path.join(N, "12_Segmentation")
    jobs.append({
        "out_pdf": os.path.join(f12, "01_Segmentation_SegWithPaging_and_Numericals.pdf"),
        "module_label": "12. Segmentation", "pill": "12_Segmentation · Complete",
        "doc_title": "01. Segmentation, Segmented Paging & Solved Numericals",
        "subtitle": "User-View Segments, Segment Table Base/Limit Check, Trap Conditions & 6 Solved Numericals",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>12.1 Segmentation Hardware, Protection &amp; Paging Comparison</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <div class='def-box'><strong>Segmentation:</strong> Memory scheme matching the programmer&apos;s logical view (`main()`, `stack`, `symbol table`, `array`). Logical address = <code>&lt;segment-number s, offset d&gt;</code>. Segment Table stores <strong>Base</strong> (start physical address) &amp; <strong>Limit</strong> (segment byte length). <strong>Rule:</strong> If <code>d &lt; Limit</code> → <code>PA = Base + d</code>; else <strong>Addressing Trap (Segmentation Fault)!</strong></div>
    <table>
      <tr><th>Criterion</th><th>Paging</th><th>Segmentation</th></tr>
      <tr><td><strong>Programmer Visible?</strong></td><td>Invisible (fixed hardware sizes)</td><td>Visible (variable logical code/data/stack units)</td></tr>
      <tr><td><strong>Fragmentation</strong></td><td><strong>Internal</strong> (`Avg = PageSize/2`), zero external</td><td><strong>External</strong> (variable segment sizes), zero internal!</td></tr>
      <tr><td><strong>Table Fields</strong></td><td>Frame number + control bits (all fixed size)</td><td><strong>Base + Limit</strong> register pair per segment</td></tr>
    </table>
    <p><strong>Segmented Paging (MULTICS / x86):</strong> Combines user modularity with fixed physical frames — each segment is broken into fixed pages (`Base` points to that segment&apos;s Page Table!), eliminating External Fragmentation cleanly!</p>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>12.2 6 Solved Segmentation &amp; Segmented-Paging Numericals</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <p style='margin:2px 0;font-size:8.4pt'><strong>Given Segment Table:</strong> `S0: Base=219, Limit=600` · `S1: Base=2300, Limit=14` · `S2: Base=90, Limit=100` · `S3: Base=1327, Limit=580` · `S4: Base=1952, Limit=96`</p>
    <ol class='pts' style='font-size:8.4pt'>
      <li><strong>LA `&lt;0, 430&gt;`:</strong> `430 &lt; Limit(600)` [OK] → `PA = 219 + 430 =` <strong>`649`</strong>.</li>
      <li><strong>LA `&lt;1, 10&gt;`:</strong> `10 &lt; Limit(14)` [OK] → `PA = 2300 + 10 =` <strong>`2310`</strong>.</li>
      <li><strong>LA `&lt;2, 500&gt;`:</strong> `500 ≥ Limit(100)` [TRAP] → <strong>Illegal Address Trap (Segmentation Fault)!</strong></li>
      <li><strong>LA `&lt;3, 400&gt;`:</strong> `400 &lt; Limit(580)` [OK] → `PA = 1327 + 400 =` <strong>`1727`</strong>.</li>
      <li><strong>LA `&lt;4, 112&gt;`:</strong> `112 ≥ Limit(96)` [TRAP] → <strong>Illegal Address Trap!</strong></li>
      <li><strong>Segmented Paging Address:</strong> 32-bit VA (`4` bits segment, `16` bits page inside segment, `12` bits offset `4KB`), Seg `2` has Page Table where Page `5 → Frame 19`. LA `(s=2, p=5, d=100)` → `PA = 19 × 4096 + 100 =` <strong>`77924`</strong>!</li>
    </ol>
  </div>{REFS_MEM}""",
    })

    # =========================================================================
    # 13. Virtual Memory (32 topics + 20 Verified Page Replacement Numericals!)
    # =========================================================================
    f13 = os.path.join(N, "13_Virtual_Memory")
    jobs.append({
        "out_pdf": os.path.join(f13, "01_Virtual_Memory_Demand_Paging_Thrashing_and_COW.pdf"),
        "module_label": "13. Virtual Memory", "pill": "13_Virtual_Memory · Part 1/2",
        "doc_title": "01. Virtual Memory, Demand Paging, Page Faults, Belady & Thrashing",
        "subtitle": "Pure Demand Paging, 6-Step Page Fault Handling, EAT, Frame Allocation, Copy-on-Write & Working Set",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>13.1 Demand Paging, Page Fault Service &amp; Effective Access Time</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <div class='def-box'><strong>Virtual Memory:</strong> Separates user logical memory from physical RAM using <strong>Demand Paging</strong> — loading pages into RAM ONLY when actually accessed (<strong>Pure Demand Paging</strong> starts with 0 pages!). Enables running programs larger than physical RAM!</div>
    <ul class='pts'>
      <li><strong>6-Step Page Fault Handling {pb('IMP')}:</strong> (1) MMU sees `Valid = 0` → Traps to OS → (2) Checks PCB if address legal → (3) Finds free RAM frame (or runs <strong>Page Replacement</strong> writing dirty victim back!) → (4) Schedules Disk Read (`milliseconds`!) → (5) Updates Page Table (`Valid = 1`) → (6) Restarts exact faulting instruction!</li>
      <li><strong>Copy-on-Write (COW) &amp; Memory-Mapped Files:</strong> Parent &amp; `fork()` child share physical frames read-only until either writes (copies ONLY modified page!). `mmap()` maps disk files directly into address space.</li>
    </ul>
    <div class='frm-box'><strong>Virtual Memory EAT Formula {pb('IMP')}:</strong> <code>EAT = (1 - p) · ma + p · PFST</code> &nbsp;(where `p` = Page Fault Rate `0..1`, `ma` = RAM access time in ns, `PFST` = Page Fault Service Time in ms!).</div>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>13.2 Page Replacement Policies, Belady&apos;s Anomaly &amp; Thrashing</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <table>
      <tr><th>Algorithm</th><th>Victim Rule &amp; Stack Property?</th><th>Belady&apos;s Anomaly?</th></tr>
      <tr><td><strong>FIFO</strong></td><td>Evicts oldest loaded page (Queue). No Stack Property</td><td><strong>YES (More frames can cause MORE faults!)</strong></td></tr>
      <tr><td><strong>Optimal (Belady)</strong></td><td>Evicts page unused longest in FUTURE (Theoretical lower bound!). Stack Prop</td><td>No</td></tr>
      <tr><td><strong>LRU</strong></td><td>Evicts page unused longest in PAST (Counters/Stack). Stack Prop</td><td>No (Costly hardware!)</td></tr>
      <tr><td><strong>Clock (Second-Chance)</strong></td><td>Circular FIFO checking `Reference Bit = 1` → gives 2nd chance clearing to `0`</td><td>YES (FIFO family variant)</td></tr>
      <tr><td><strong>LFU / MFU</strong></td><td>Least / Most Frequently Used counter</td><td>Yes (frequency counters)</td></tr>
    </table>
    <ul class='pts'>
      <li><strong>Frame Allocation &amp; Replacement Scope:</strong> Equal vs Proportional (`si / S × Frames`) vs Priority; <strong>Local</strong> (replaces own frames) vs <strong>Global</strong> (can steal frames from other processes — higher throughput).</li>
      <li><strong>Thrashing &amp; Working Set Model {pb('IMP')}:</strong> When a process lacks enough frames for its active <strong>Working Set `W(t, Δ)`</strong>, it spends more time paging than executing (`CPU Utilization plummets!` → fixed by lowering multiprogramming via MTS or monitoring <strong>Page Fault Frequency PFF</strong>!).</li>
    </ul>
  </div>{REFS_MEM}""",
    })

    # 20 Verified Page Replacement + VM EAT Numericals!
    ref_belady = [1,2,3,4,1,2,5,1,2,3,4,5]
    ref_gfg = [7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1]
    ref_std = [4,7,6,1,7,6,1,2,7,2]
    pr_cards = [
        _pr_card(1, "Belady Proof Step 1 (3 Frames)", "FIFO", ref_belady, 3, "Notice 9 faults with 3 frames!"),
        _pr_card(2, "Belady Proof Step 2 (4 Frames — Anomaly!)", "FIFO", ref_belady, 4, "10 faults > 9 faults when frames increased 3→4!"),
        _pr_card(3, "Classic Exam String Comparison — FIFO", "FIFO", ref_gfg, 3),
        _pr_card(4, "Classic Exam String Comparison — Optimal", "OPTIMAL", ref_gfg, 3, "Guaranteed minimum faults (9)!"),
        _pr_card(5, "Classic Exam String Comparison — LRU", "LRU", ref_gfg, 3),
        _pr_card(6, "Classic Exam String Comparison — Clock/2nd-Chance", "CLOCK", ref_gfg, 3),
        _pr_card(7, "Short Trace FIFO (3 Frames)", "FIFO", ref_std, 3),
        _pr_card(8, "Short Trace LRU (3 Frames)", "LRU", ref_std, 3),
        _pr_card(9, "Short Trace Optimal (3 Frames)", "OPTIMAL", ref_std, 3),
        _pr_card(10, "4-Frame Comparison — FIFO", "FIFO", ref_gfg, 4),
        _pr_card(11, "4-Frame Comparison — LRU", "LRU", ref_gfg, 4),
        _pr_card(12, "4-Frame Comparison — Optimal", "OPTIMAL", ref_gfg, 4),
        _pr_card(13, "Clock Second-Chance Reference Test", "CLOCK", [2,3,2,1,5,2,4,5,3,2,5,2], 3),
        _pr_card(14, "FIFO High-Locality String", "FIFO", [1,2,1,3,1,2,1,4,1,2,1,5], 3),
        _pr_card(15, "LRU High-Locality String (Beats FIFO!)", "LRU", [1,2,1,3,1,2,1,4,1,2,1,5], 3),
    ]
    vm_eat_num = """
  <div class='num-card'>
    <div class='sec-hdr'><h2>VM Numericals 16–20: Effective Access Time, Proportional Frames &amp; Slowdown</h2> <div class='badges'><span class='pb pb-imp'>★ IMP</span></div></div>
    <ol class='pts' style='font-size:8.4pt'>
      <li><strong>VM EAT (16):</strong> `ma = 100 ns`, `PFST = 8 ms = 8,000,000 ns`, page fault rate `p = 1/1000 = 0.001`. `EAT = 0.999(100) + 0.001(8,000,000) = 99.9 + 8000 =` <strong>`8,099.9 ns (~8.1 µs, 81× slower!)`</strong></li>
      <li><strong>Dirty vs Clean PFST (17):</strong> `ma = 200 ns`, Clean PF = `8 ms`, Dirty PF (writeback first) = `20 ms`, `70%` victims dirty (`30%` clean). Effective `PFST = 0.7(20ms) + 0.3(8ms) = 16.4 ms`! For `EAT ≤ 220 ns`: `200 + p(16.4×10^6 - 200) ≤ 220` → `p ≤` <strong>`1.22 × 10^-6`</strong> (less than 1 fault per 820k accesses!).</li>
      <li><strong>Max Fault Rate for 10% Degradation (18):</strong> `ma = 100 ns`, `PFST = 25 ms = 2.5×10^7 ns`. Target `EAT ≤ 110 ns` → `p ≤ 10 / 2.5×10^7 =` <strong>`4 × 10^-7`</strong>!</li>
      <li><strong>Proportional Frame Allocation (19):</strong> `64` total frames shared by `P1 (size 10 KB)` and `P2 (127 KB)` (`S=137`). `a1 = floor(10/137 × 64) = 4` frames; `a2 = 64 - 4 = 60` frames!</li>
      <li><strong>Belady Stack Property Proof (20):</strong> On string `[1,2,3,4,1,2,5,1,2,3,4,5]` (`3 → 4` frames): `LRU` drops from `10 → 8` faults and `Optimal` drops `7 → 6`, whereas `FIFO` <em>rises</em> `9 → 10` because FIFO lacks the inclusion Stack Property!</li>
    </ol>
  </div>"""
    jobs.append({
        "out_pdf": os.path.join(f13, "02_Page_Replacement_20_Solved_Numericals.pdf"),
        "module_label": "13. Virtual Memory", "pill": "13_Virtual_Memory · Part 2/2 (20 Solved)",
        "doc_title": "02. Virtual Memory & Page Replacement: 20 Verified Solved Numericals",
        "subtitle": "Full Frame-by-Frame Tables (FIFO, LRU, Optimal, Clock), Belady's Anomaly, Hit/Fault Ratios & EAT",
        "body_html": "".join(pr_cards) + vm_eat_num + REFS_MEM,
    })

    results = eng.render_batch(jobs, max_workers=4)
    for out_p, pgs in results:
        print(f"Phase 2 Built: {os.path.relpath(out_p, N)} ({pgs} pgs)")


if __name__ == "__main__":
    collect_jobs()
