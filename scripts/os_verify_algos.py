"""Verify all SEIT2230 Operating System numerical examples & lab simulations via Python."""
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TEMP_DIR = os.path.join(ROOT, "temp")


def sim_cpu_scheduling():
    # Processes: (pid, arrival, burst, priority [lower=higher])
    procs = [("P1", 0, 5, 2), ("P2", 1, 3, 1), ("P3", 2, 8, 4), ("P4", 3, 2, 3)]
    # FCFS
    t = 0
    fcfs_rows = []
    for pid, at, bt, _ in procs:
        st = max(t, at)
        ct = st + bt
        tat = ct - at
        wt = tat - bt
        fcfs_rows.append((pid, ct, tat, wt))
        t = ct
    fcfs_avg_wt = sum(r[3] for r in fcfs_rows) / len(procs)

    # Non-preemptive SJF
    rem = list(procs)
    t, done, sjf_rows = 0, [], []
    while rem:
        avail = [p for p in rem if p[1] <= t]
        if not avail:
            t = min(p[1] for p in rem)
            continue
        p = min(avail, key=lambda x: (x[2], x[1]))
        rem.remove(p)
        ct = t + p[2]
        tat = ct - p[1]
        wt = tat - p[2]
        sjf_rows.append((p[0], ct, tat, wt))
        t = ct
    sjf_avg_wt = sum(r[3] for r in sjf_rows) / len(procs)

    # Round Robin (q = 2)
    q = 2
    rem_bt = {p[0]: p[2] for p in procs}
    arr = {p[0]: p[1] for p in procs}
    bt_map = {p[0]: p[2] for p in procs}
    queue = ["P1"]
    seen = {"P1"}
    t, comp = 0, {}
    order = []
    while queue:
        pid = queue.pop(0)
        run = min(q, rem_bt[pid])
        order.append(f"{pid}({run})")
        t += run
        rem_bt[pid] -= run
        for p in procs:
            if p[0] not in seen and p[1] <= t:
                queue.append(p[0]); seen.add(p[0])
        if rem_bt[pid] > 0:
            queue.append(pid)
        else:
            comp[pid] = t
    rr_wt = {pid: comp[pid] - arr[pid] - bt_map[pid] for pid in bt_map}
    rr_avg_wt = sum(rr_wt.values()) / len(procs)
    return (
        f"FCFS Avg WT = {fcfs_avg_wt:.2f} ms (CT: {', '.join(f'{r[0]}={r[1]}' for r in fcfs_rows)})\n"
        f"SJF  Avg WT = {sjf_avg_wt:.2f} ms (Order: {'->'.join(r[0] for r in sjf_rows)})\n"
        f"RR(q=2) Avg WT = {rr_avg_wt:.2f} ms ({' '.join(order[:6])}...)"
    )


def sim_memory_fit():
    blocks_init = [100, 500, 200, 300, 600]
    reqs = [212, 417, 112, 426]
    def run(mode):
        b = list(blocks_init)
        res = []
        last = 0
        for req in reqs:
            idx = -1
            if mode == "First":
                for i, cap in enumerate(b):
                    if cap >= req:
                        idx = i; break
            elif mode == "Next":
                n = len(b)
                for k in range(n):
                    i = (last + k) % n
                    if b[i] >= req:
                        idx = i; last = i; break
            elif mode == "Best":
                cand = [(cap, i) for i, cap in enumerate(b) if cap >= req]
                if cand: idx = min(cand)[1]
            elif mode == "Worst":
                cand = [(cap, i) for i, cap in enumerate(b) if cap >= req]
                if cand: idx = max(cand)[1]
            if idx == -1:
                res.append(f"{req}->Wait")
            else:
                res.append(f"{req}->B{idx+1}({b[idx]})")
                b[idx] -= req
        return f"{mode:5s}: " + ", ".join(res)
    return "\n".join(run(m) for m in ("First", "Best", "Worst", "Next"))


def sim_bankers():
    alloc = [[0,1,0], [2,0,0], [3,0,2], [2,1,1], [0,0,2]]
    mx    = [[7,5,3], [3,2,2], [9,0,2], [2,2,2], [4,3,3]]
    avail = [3, 3, 2]
    n, m = len(alloc), len(avail)
    need = [[mx[i][j] - alloc[i][j] for j in range(m)] for i in range(n)]
    work = list(avail)
    finish = [False]*n
    seq = []
    while len(seq) < n:
        progressed = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m): work[j] += alloc[i][j]
                finish[i] = True
                seq.append(f"P{i}")
                progressed = True
        if not progressed: break
    return (
        f"Need P0={need[0]}, P1={need[1]}, P2={need[2]}, P3={need[3]}, P4={need[4]}\n"
        f"Safe Sequence: <{' -> '.join(seq)}> | Final Work={work}"
    )


def sim_page_replacement():
    pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
    cap = 3
    # FIFO
    q, f_faults = [], 0
    for p in pages:
        if p not in q:
            f_faults += 1
            if len(q) == cap: q.pop(0)
            q.append(p)
    # LRU
    frames, recent, l_faults = [], {}, 0
    for idx, p in enumerate(pages):
        if p not in frames:
            l_faults += 1
            if len(frames) < cap:
                frames.append(p)
            else:
                vict = min(frames, key=lambda x: recent[x])
                frames[frames.index(vict)] = p
        recent[p] = idx
    # Optimal
    frames, o_faults = [], 0
    for idx, p in enumerate(pages):
        if p not in frames:
            o_faults += 1
            if len(frames) < cap:
                frames.append(p)
            else:
                def nxt(x):
                    return pages.index(x, idx+1) if x in pages[idx+1:] else 999
                vict = max(frames, key=nxt)
                frames[frames.index(vict)] = p
    return (
        f"Ref String (len={len(pages)}, 3 frames):\n"
        f"FIFO Faults = {f_faults} | LRU Faults = {l_faults} | Optimal Faults = {o_faults}"
    )


def sim_disk_scheduling():
    reqs = [98, 183, 37, 122, 14, 124, 65, 67]
    head = 53
    # FCFS
    cur, fcfs_mov = head, 0
    for r in reqs:
        fcfs_mov += abs(r - cur); cur = r
    # SSTF
    rem, cur, sstf_mov, s_ord = list(reqs), head, 0, []
    while rem:
        nxt = min(rem, key=lambda x: abs(x - cur))
        sstf_mov += abs(nxt - cur); cur = nxt; rem.remove(nxt); s_ord.append(nxt)
    # SCAN (moving toward 0 first, 0..199)
    left = sorted([r for r in reqs if r < head], reverse=True)
    right = sorted([r for r in reqs if r >= head])
    scan_seq = left + [0] + right
    cur, scan_mov = head, 0
    for r in scan_seq:
        scan_mov += abs(r - cur); cur = r
    # C-SCAN (moving toward 199, wrap to 0, 0..199)
    cscan_seq = sorted([r for r in reqs if r >= head]) + [199, 0] + sorted([r for r in reqs if r < head])
    cur, cscan_mov = head, 0
    for r in cscan_seq:
        cscan_mov += abs(r - cur); cur = r
    # C-LOOK (no hitting 199/0 ends)
    clook_seq = sorted([r for r in reqs if r >= head]) + sorted([r for r in reqs if r < head])
    cur, clook_mov = head, 0
    for r in clook_seq:
        clook_mov += abs(r - cur); cur = r
    return (
        f"Head=53 (0..199): FCFS={fcfs_mov} | SSTF={sstf_mov}\n"
        f"SCAN(down)={scan_mov} | C-SCAN(up)={cscan_mov} | C-LOOK={clook_mov}"
    )


def sim_shell_math():
    n = 5
    fact = 1
    for i in range(1, n + 1): fact *= i
    fib = [0, 1]
    for _ in range(n - 1): fib.append(fib[-1] + fib[-2])
    a, b = 84, 92
    return (
        f"Sum({a}+{b})={a+b} | Avg={(a+b)/2:.1f}% | Fact(5)={fact}\n"
        f"Fibonacci(6): {' '.join(str(x) for x in fib[:6])}"
    )


if __name__ == "__main__":
    os.makedirs(TEMP_DIR, exist_ok=True)
    out = {
        "cpu_sched": sim_cpu_scheduling(),
        "mem_fit": sim_memory_fit(),
        "bankers": sim_bankers(),
        "page_rep": sim_page_replacement(),
        "disk_sched": sim_disk_scheduling(),
        "shell_math": sim_shell_math(),
    }
    op = os.path.join(TEMP_DIR, "os_verified_outputs.json")
    with open(op, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2))
