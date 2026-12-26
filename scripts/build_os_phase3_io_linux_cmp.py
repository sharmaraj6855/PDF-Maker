"""
Phase 3 Builder: Generates Folders 14 through 21 inside:
  BPSC TRE 4.0/3.Operating_Systems/Notes/
Covers File Systems + Inode/Bitmap numericals, Disk Scheduling (15 verified solved numericals
with programmatic track SVGs) + RAID, I/O Mgmt, Protection & Security, Distributed OS,
Virtualization/Containers/Mobile OS, Linux/UNIX commands, and all 32 Important Comparisons.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import os_notes_engine as eng
import os_svgs as svgs

pb, sb = eng.pbadge, eng.sbadge
REFS_IO = (
    "<div class='ref-strip'><strong>Verified References:</strong> "
    "<a href='https://www.geeksforgeeks.org/operating-systems/'>GeeksforGeeks OS</a> · "
    "<a href='https://www.tutorialspoint.com/operating_system/index.htm'>TutorialsPoint OS</a> · "
    "<a href='https://www.javatpoint.com/os-tutorial'>Javatpoint OS</a> · "
    "<a href='https://pages.cs.wisc.edu/~remzi/OSTEP/'>OSTEP</a> · "
    "Tanenbaum (Modern Operating Systems)</div>"
)


def _disk_card(nid: int, title: str, algo: str, reqs: list[int], head: int, disk_max: int = 199,
               direction: str = "right", rpm: int = 0) -> str:
    res = eng.simulate_disk_scheduling(algo, reqs, head, disk_max=disk_max, direction=direction)
    svg = eng.svg_disk_track(res["seq"], disk_max, f"Num {nid}: {title} (Total Seek = {res['total']} cyl)")
    mv_expr = " + ".join(str(m) for m in res["moves"])
    extra = ""
    if rpm > 0:
        rot_ms = (0.5 * 60000.0) / rpm
        extra = f" | Avg Rotational Latency (`{rpm}` RPM) = `0.5 × 60/{rpm}` = <strong>{rot_ms:.2f} ms</strong>"
    return f"""
  <div class='num-card'>
    <div class='sec-hdr'><h2>Disk Numerical {nid}: {title}</h2> <div class='badges'>{pb('IMP')}</div></div>
    <p style='margin:2px 0;font-size:8.2pt'><strong>Queue:</strong> <code>{reqs}</code> · <strong>Head:</strong> <code>{head}</code> · <strong>Range:</strong> `0..{disk_max}` · <strong>Dir:</strong> `{direction}`</p>
    {svg}
    <div class='ok-box' style='font-size:8pt'>
      <strong>Order:</strong> <code>{' → '.join(map(str, res['seq']))}</code><br>
      <strong>Head Movement:</strong> `{mv_expr}` = <strong>{res['total']} cylinders</strong> (Avg = <strong>{res['avg']:.2f}</strong>/req){extra}
    </div>
  </div>"""


def collect_jobs() -> list[dict]:
    N = eng.NOTES_ROOT
    jobs = []

    # =========================================================================
    # 14. File System Management (39 topics + Solved File/Inode/Bitmap Numericals)
    # =========================================================================
    f14 = os.path.join(N, "14_File_System_Management")
    jobs.append({
        "out_pdf": os.path.join(f14, "01_Files_Directories_Allocation_Inodes_and_FS_Numericals.pdf"),
        "module_label": "14. File Systems", "pill": "14_File_System_Management · Complete",
        "doc_title": "01. File Systems, Directories, Allocation, Free Space, Inodes & Numericals",
        "subtitle": "Access Methods, Directory Graphs, Contiguous/Linked/FAT/Indexed, Bitmap, Links & 8 Solved Numericals",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>14.1 File Concept, Access Methods, Directories &amp; Links</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ul class='pts'>
      <li><strong>File Attributes &amp; Ops:</strong> Name, identifier, type, location, size, protection, timestamps in <strong>File Control Block (FCB)</strong> / UNIX <strong>Inode</strong>. Ops: Create, Write, Read, Reposition (`lseek`), Delete, Truncate.</li>
      <li><strong>Access Methods:</strong> <strong>Sequential</strong> (tape/log) · <strong>Direct / Relative</strong> (`read(block N)` O(1), DBs) · <strong>Indexed</strong> (index lookup + block).</li>
      <li><strong>5 Directory Structures:</strong> Single-level (naming collision!) → Two-level (per-user isolation) → <strong>Tree-Structured</strong> (standard folders, absolute `/a/b` vs relative `../b`) → <strong>Acyclic-Graph</strong> (shared files via links!) → General Graph (needs Garbage Collection / ref-count cycle check!).</li>
      <li><strong>Hard Link vs Symbolic (Soft) Link:</strong> Hard link shares exact <em>same Inode #</em> (cannot cross filesystems/dirs; file persists until link count = 0); Symbolic link is a separate inode storing path string (becomes <em>dangling</em> if target deleted!).</li>
      <li><strong>File Systems &amp; Journaling:</strong> <strong>FAT32</strong> (4GB max file limit), <strong>NTFS</strong> (Windows ACLs + MFT journaling), <strong>ext4</strong> (Linux journaling prevents corruption on crash by logging metadata writes first!), Mounting attaches partition FS onto directory mount-point (`/` or `/mnt`).</li>
    </ul>
    {svgs.svg_files_inode_and_disk()}
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>14.2 Allocation Methods, Free-Space Management &amp; 8 Solved Numericals</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ul class='pts'>
      <li><strong>Free-Space Methods:</strong> <strong>Bit Vector (Bitmap)</strong> (`1 bit/block`, fast hardware scan for contiguous blocks) · <strong>Linked List</strong> (no extra RAM, slow traversal) · <strong>Grouping</strong> (1st free block stores addresses of `n` free blocks) · <strong>Counting</strong> `(first_block, count)` pairs.</li>
      <li><strong>Solved Numericals (1–8):</strong>
        <ol class='pts'>
          <li><strong>Bitmap Size (1):</strong> Disk = `40 GB` (`40 × 2^30 B`), Block = `4 KB` (`2^12 B`). Blocks = `10 × 2^20` (`10M`). Bitmap = `10M bits / 8 =` <strong>`1.25 MB`</strong> (`320` blocks of `4 KB`!).</li>
          <li><strong>UNIX Inode Max File Size (2) {pb('IMP')}:</strong> Block = `4 KB` (`4096 B`), Pointer = `4 B` → Pointers/block = `4096 / 4 = 1024 = 2^10`. Inode has `12` Direct + `1` Single + `1` Double + `1` Triple Indirect pointers.<br>
          Total Data Blocks = `12 + 2^10 + (2^10)^2 + (2^10)^3 = 12 + 1024 + 1,048,576 + 1,073,741,824 ≈ 2^30`.<br>
          Max File Size ≈ `2^30 × 4 KB =` <strong>`~4 TB` (exact `4,398,050,750,464 B`)</strong>!</li>
          <li><strong>Internal Fragmentation in File (3):</strong> Cluster/Block = `4 KB`, file size = `13 KB`. Needs `ceil(13/4) = 4` blocks (`16 KB`) → Internal Frag = `16 - 13 =` <strong>`3 KB`</strong>!</li>
          <li><strong>Linked Allocation Overhead (4):</strong> `512 B` sector uses `4 B` for next pointer → usable data = `508 B/sector`. A `10,000 B` file needs `ceil(10000/508) =` <strong>`20` blocks</strong>!</li>
          <li><strong>Indexed Block Limit (5):</strong> `2 KB` index block with `8 B` disk pointers → `2048 / 8 = 256` data blocks × `2 KB` = <strong>`512 KB`</strong> max single-level indexed file!</li>
          <li><strong>FAT Table Size (6):</strong> `64 GB` disk, `32 KB` cluster → `2^36 / 2^15 = 2^21` (`2M`) clusters × `4B` FAT32 entry = <strong>`8 MB`</strong>!</li>
          <li><strong>Block Pointer Minimum Bits (7):</strong> `256 GB` disk, `4 KB` block → `2^26` blocks → requires minimum <strong>`26 bits` (4 Bytes)</strong> per block pointer.</li>
          <li><strong>Contiguous Insertion Move Cost (8):</strong> File occupies blocks `5..14` (`10` blocks). Inserting 1 block at index 0 shifts or reallocates all 10 (`O(N)`) unless moved to a larger `11`-block hole!</li>
        </ol>
      </li>
    </ul>
  </div>{REFS_IO}""",
    })

    # =========================================================================
    # 15. Disk Management, Scheduling & RAID (33 topics + 15 Verified Numericals)
    # =========================================================================
    f15 = os.path.join(N, "15_Disk_Management_and_Scheduling")
    jobs.append({
        "out_pdf": os.path.join(f15, "01_Disk_Structure_Scheduling_SSD_and_RAID.pdf"),
        "module_label": "15. Disk & RAID", "pill": "15_Disk_Management_and_Scheduling · Part 1/2",
        "doc_title": "01. Disk Geometry, Formatting, SSD vs HDD & RAID Levels (0–10)",
        "subtitle": "Seek Time, Rotational Latency, Transfer Time, FCFS/SSTF/SCAN/C-SCAN/LOOK/C-LOOK & RAID Capacity",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>15.1 Magnetic Disk Access Time, Formatting, SSDs &amp; Disk Algorithms</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <p>Magnetic disks organize data into concentric <strong>Tracks</strong> per <strong>Platter</strong>, split into <strong>Sectors</strong>; aligned tracks vertically across all platters form a <strong>Cylinder</strong>.</p>
    <div class='frm-box'>
      <strong>Disk Access Time Formula {pb('IMP')}:</strong> <code>Access Time = Seek Time + Avg Rotational Latency + Transfer Time</code><br>
      • <strong>Avg Rotational Latency</strong> = <code>0.5 × (60 / RPM) seconds</code> (half full spin!) | <strong>Transfer Time</strong> = `Bytes / Transfer Rate`
    </div>
    <table>
      <tr><th>Algorithm</th><th>Movement Strategy</th><th>Strengths &amp; Starvation Risk</th></tr>
      <tr><td><strong>FCFS</strong></td><td>Serves queue in exact arrival order</td><td>Fair, zero starvation; huge zig-zag seek time!</td></tr>
      <tr><td><strong>SSTF</strong> {pb('IMP')}</td><td>Picks closest cylinder from current head</td><td>Near-optimal seek; <strong>causes Starvation of extreme outer tracks!</strong></td></tr>
      <tr><td><strong>SCAN (Elevator)</strong></td><td>Sweeps to disk boundary (`0` or `max`), then reverses</td><td>Zero starvation; double sweeps favor middle tracks</td></tr>
      <tr><td><strong>C-SCAN</strong></td><td>Sweeps one direction to `max`, jumps back to `0`</td><td>Provides uniform wait time across all cylinders!</td></tr>
      <tr><td><strong>LOOK / C-LOOK</strong></td><td>Like SCAN/C-SCAN, reverses at <em>last request</em> (skips empty ends!)</td><td>Faster than SCAN/C-SCAN (avoids wasted travel to `0`/`199`)</td></tr>
    </table>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>15.2 Formatting, Bad Blocks, HDD vs SSD &amp; RAID Levels (0–10)</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ul class='pts'>
      <li><strong>Formatting &amp; Boot Block:</strong> Low-level physical formatting creates sectors/ECC → Partitioning creates volumes → Logical formatting writes File System metadata (`MBR` + `Boot Block` point to OS kernel). Bad blocks remapped to spare sectors.</li>
      <li><strong>HDD vs SSD:</strong> <strong>HDD</strong> uses mechanical spinning platters (`~5–10 ms` seek, cheap GB/$); <strong>SSD</strong> uses NAND Flash (`<0.1 ms` access, zero moving parts, silent, wear-leveling controller needed!).</li>
      <li><strong>RAID Levels {pb('IMP')}:</strong> <strong>RAID 0</strong> (Striping, fastest, zero fault tolerance) · <strong>RAID 1</strong> (Mirroring, `50%` capacity, survives 1 drive fail) · <strong>RAID 2/3/4</strong> (Bit/Byte Hamming/Dedicated parity bottleneck) · <strong>RAID 5</strong> (Distributed Parity, min `3` disks, survives 1 fail, `(N-1)/N` cap) · <strong>RAID 6</strong> (Dual Parity `P+Q`, survives `2` simultaneous fails, `(N-2)/N`) · <strong>RAID 10</strong> (`1+0` Stripe of Mirrors, highest speed + safety!).</li>
    </ul>
  </div>{REFS_IO}""",
    })

    q1 = [98, 183, 37, 122, 14, 124, 65, 67]
    q2 = [82, 170, 43, 140, 24, 16, 190]
    d_cards = [
        _disk_card(1, "Classic Queue 1 — FCFS", "FCFS", q1, 53, 199, "right"),
        _disk_card(2, "Classic Queue 1 — SSTF (Beats FCFS)", "SSTF", q1, 53, 199, "right"),
        _disk_card(3, "Classic Queue 1 — SCAN (Moving Left to 0)", "SCAN", q1, 53, 199, "left"),
        _disk_card(4, "Classic Queue 1 — C-SCAN (Right to 199 then 0)", "C-SCAN", q1, 53, 199, "right"),
        _disk_card(5, "Classic Queue 1 — LOOK (Moving Right)", "LOOK", q1, 53, 199, "right"),
        _disk_card(6, "Classic Queue 1 — C-LOOK (Moving Right)", "C-LOOK", q1, 53, 199, "right"),
        _disk_card(7, "Queue 2 — FCFS vs Seek Latency (7200 RPM)", "FCFS", q2, 50, 199, "right", rpm=7200),
        _disk_card(8, "Queue 2 — SSTF Comparison", "SSTF", q2, 50, 199, "right"),
        _disk_card(9, "Queue 2 — SCAN Moving Right (Hits 199)", "SCAN", q2, 50, 199, "right"),
        _disk_card(10, "Queue 2 — C-SCAN Moving Right", "C-SCAN", q2, 50, 199, "right"),
        _disk_card(11, "Queue 2 — LOOK Moving Right", "LOOK", q2, 50, 199, "right"),
        _disk_card(12, "Queue 2 — C-LOOK Moving Left", "C-LOOK", q2, 50, 199, "left"),
    ]
    d13_15 = """
  <div class='num-card'>
    <div class='sec-hdr'><h2>Disk Numericals 13–15: Access Time, Rotational Latency &amp; RAID Usable Capacity</h2> <div class='badges'><span class='pb pb-imp'>★ IMP</span></div></div>
    <ol class='pts' style='font-size:8.4pt'>
      <li><strong>Disk Access Time Calculation (13):</strong> Seek = `6 ms`, Speed = `10,000 RPM`, Transfer rate = `20 MB/s`, Reading `4 KB` sector.
      Rotational time = `60s / 10000 = 6 ms` → Avg Rotational Latency = `0.5 × 6 = 3 ms`. Transfer = `4 KB / 20 MB/s ≈ 0.2 ms`. Total Access Time = `6 + 3 + 0.2 =` <strong>`9.2 ms`</strong>!</li>
      <li><strong>RAID 5 vs RAID 6 Usable Capacity (14):</strong> `6` disks of `4 TB` each (`24 TB` raw).
      <strong>RAID 5:</strong> `(6 - 1) × 4 TB =` <strong>`20 TB`</strong> (survives 1 drive loss). <strong>RAID 6:</strong> `(6 - 2) × 4 TB =` <strong>`16 TB`</strong> (survives 2 simultaneous drive losses)!</li>
      <li><strong>Boundary vs Reverse Direction Check (15):</strong> Queue `[10, 22, 20, 2, 40, 6, 38]` on tracks `0..49`, Head=`20`, moving toward `0` under <strong>SCAN</strong>: serves `20→10→6→2→0` (`20` steps) + `0→22→38→40` (`40` steps) = <strong>`60` cylinders</strong>!</li>
    </ol>
  </div>"""
    jobs.append({
        "out_pdf": os.path.join(f15, "02_Disk_Scheduling_15_Solved_Numericals.pdf"),
        "module_label": "15. Disk & RAID", "pill": "15_Disk_Management_and_Scheduling · Part 2/2 (15 Solved)",
        "doc_title": "02. Disk Scheduling & RAID: 15 Verified Step-by-Step Numericals",
        "subtitle": "FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK Track Diagrams, Access Time & RAID Capacity Calculations",
        "body_html": "".join(d_cards) + d13_15 + REFS_IO,
    })

    # =========================================================================
    # 16. I/O Management (25 topics)
    # =========================================================================
    f16 = os.path.join(N, "16_IO_Management")
    jobs.append({
        "out_pdf": os.path.join(f16, "01_IO_Hardware_DMA_Polling_Interrupts_and_Spooling.pdf"),
        "module_label": "16. I/O Management", "pill": "16_IO_Management · Complete",
        "doc_title": "01. I/O Management: Controllers, Polling, Interrupts, DMA & Spooling",
        "subtitle": "Memory-Mapped vs Port I/O, Blocking/Async I/O, Buffering, Caching, Spooling & Software Layers",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>16.1 Polling vs Interrupt-Driven I/O vs DMA &amp; Addressing</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <table>
      <tr><th>I/O Method</th><th>CPU Involvement</th><th>Efficiency &amp; Best Use Case</th></tr>
      <tr><td><strong>Programmed I/O (Polling)</strong></td><td>CPU busy-waits in loop checking device status register</td><td>Simple; wastes huge CPU cycles on slow I/O</td></tr>
      <tr><td><strong>Interrupt-Driven I/O</strong></td><td>CPU runs other processes; Device asserts IRQ when ready</td><td>Interrupt per byte is fine for keyboard, slow for disks!</td></tr>
      <tr><td><strong>DMA (Direct Memory Access)</strong> {pb('IMP')}</td><td>DMA Controller transfers entire block <strong>Device ↔ RAM directly</strong>; 1 interrupt at end!</td><td>High-speed Disk / NIC transfers (CPU steals brief bus cycles cleanly)</td></tr>
    </table>
    <ul class='pts'>
      <li><strong>Memory-Mapped I/O vs Port-Mapped (Isolated) I/O:</strong> Memory-mapped places device registers in normal RAM address space (uses standard `MOV/LDR`); Port I/O uses dedicated CPU pins &amp; `IN`/`OUT` opcodes.</li>
      <li><strong>Blocking vs Non-Blocking vs Async I/O:</strong> Blocking suspends caller until I/O done; Non-blocking returns available bytes immediately; Asynchronous starts I/O &amp; notifies via callback/signal upon completion.</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>16.2 Buffering, Caching, Spooling &amp; I/O Software Layers</h2> <div class='badges'>{sb('SYLLABUS')} {pb('HIGH')}</div></div>
    <ul class='pts'>
      <li><strong>Buffering (Single / Double / Circular):</strong> RAM staging smoothing speed mismatch between producer/consumer (e.g., Disk vs CPU) or copy semantics. Double buffering lets DMA fill Buffer B while CPU reads Buffer A!</li>
      <li><strong>Caching vs Spooling {pb('IMP')}:</strong> <strong>Cache</strong> keeps fast duplicate copy of hot data in faster memory; <strong>Spooling</strong> (Simultaneous Peripheral Operation On-Line) queues independent print/output files on Disk so slow non-shareable devices (Printers!) serve jobs sequentially without blocking processes!</li>
      <li><strong>4 I/O Layers:</strong> Interrupt Handlers → Device Drivers → Device-Independent OS Subsystem → User-Space I/O Libraries.</li>
    </ul>
  </div>{REFS_IO}""",
    })

    # =========================================================================
    # 17. Protection & Security (28 topics)
    # =========================================================================
    f17 = os.path.join(N, "17_Protection_and_Security")
    jobs.append({
        "out_pdf": os.path.join(f17, "01_Protection_Access_Matrix_Authentication_and_Malware.pdf"),
        "module_label": "17. Protection & Sec", "pill": "17_Protection_and_Security · Complete",
        "doc_title": "01. OS Protection, Access Matrix, DAC/MAC/RBAC & System Threats",
        "subtitle": "ACL vs Capability List, Least Privilege, Auth/Authz, Malware Taxonomy, Buffer Overflow & Auditing",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>17.1 Protection vs Security, Domains, Access Matrix &amp; Models</h2> <div class='badges'>{sb('SYLLABUS')} {pb('HIGH')}</div></div>
    <div class='def-box'><strong>Protection (Internal):</strong> Controls what authorized local processes/users can touch inside the OS. <strong>Security (External + Internal):</strong> Defends the system against malicious external attackers, eavesdropping &amp; malware.</div>
    <ul class='pts'>
      <li><strong>Principle of Least Privilege:</strong> Grant every user/program the minimum access needed to finish its task (limits blast radius!).</li>
      <li><strong>Access Matrix Implementation:</strong> Rows = Domains/Users; Cols = Objects/Files.
        <strong>ACL (Access Control List)</strong> stores per-object column `(User, Rights)`; <strong>Capability List</strong> stores per-domain row `(Object, Rights)` unforgeable tokens!</li>
      <li><strong>Access Models:</strong> <strong>DAC</strong> (owner sets permissions, `chmod`) · <strong>MAC</strong> (strict OS security labels Top-Secret/Confidential, SELinux) · <strong>RBAC</strong> (permissions tied to organizational Roles).</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>17.2 Authentication, Privilege Escalation, Malware &amp; Defenses</h2> <div class='badges'>{sb('SUP')} {pb('HIGH')}</div></div>
    <ul class='pts'>
      <li><strong>Authentication (Who you are) vs Authorization (What you can do):</strong> Passwords (salted hashes), MFA (know/have/are), Biometrics; followed by ACL/RBAC enforcement + Audit logging.</li>
      <li><strong>Malware Taxonomy {pb('IMP')}:</strong> <strong>Virus</strong> (needs host file, spreads on execution) · <strong>Worm</strong> (self-replicating standalone over network!) · <strong>Trojan Horse</strong> (disguised useful app with hidden backdoor) · <strong>Rootkit</strong> (hides deep in kernel/boot) · <strong>Ransomware</strong> (encrypts files demanding ransom).</li>
      <li><strong>Attacks &amp; Defenses:</strong> <strong>Buffer Overflow</strong> overwrites stack return address via unchecked `strcpy/gets` (fixed via ASLR, NX/DEP bit, Stack Canaries!); <strong>DoS / DDoS</strong> floods resources; <strong>Privilege Escalation</strong> exploits OS flaws to jump User→Root. Symmetric (`AES`) vs Asymmetric (`RSA`) encryption protects data at rest &amp; transit.</li>
    </ul>
  </div>{REFS_IO}""",
    })

    # =========================================================================
    # 18. Distributed Operating Systems (20 topics)
    # =========================================================================
    f18 = os.path.join(N, "18_Distributed_Operating_Systems")
    jobs.append({
        "out_pdf": os.path.join(f18, "01_Distributed_OS_RPC_Lamport_Clocks_and_Fault_Tolerance.pdf"),
        "module_label": "18. Distributed OS", "pill": "18_Distributed_Operating_Systems · Complete",
        "doc_title": "01. Distributed OS, Client-Server/P2P, RPC, Lamport Clocks & Fault Tolerance",
        "subtitle": "DOS vs NOS, Distributed File Systems, Load Balancing, Logical Clocks, Replication & Transparency",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>18.1 Distributed vs Network OS, Topologies &amp; Transparency</h2> <div class='badges'>{sb('SUP')} {pb('MED')}</div></div>
    <ul class='pts'>
      <li><strong>Distributed OS (Single System Image) vs Network OS:</strong> DOS tightly coordinates autonomous nodes behind <strong>8 Transparencies</strong> (Access, Location, Migration, Replication, Concurrency, Failure, Scaling) so users see ONE system; NOS keeps explicit server names (`\\\\Server\\Share`).</li>
      <li><strong>Client-Server vs Peer-to-Peer (P2P):</strong> Client-Server centralizes data/auth on dedicated servers; P2P nodes act symmetrically as both client &amp; server (zero single bottleneck!).</li>
      <li><strong>RPC &amp; Distributed File Systems (NFS / HDFS):</strong> RPC hides socket marshaling; DFS caches remote chunks with stateful/stateless file servers. Load balancing migrates tasks dynamically across idle cluster nodes.</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>18.2 Lamport Logical Clocks, Mutual Exclusion, Deadlocks &amp; Fault Tolerance</h2> <div class='badges'>{sb('SUP')} {pb('MED')}</div></div>
    <ul class='pts'>
      <li><strong>No Global Physical Clock → Lamport Timestamps (`C`):</strong> Event `a → b` ("happens-before") implies `C(a) &lt; C(b)`. Rules: Local event increments `C += 1`; Message carries `t`, receiver updates `C = max(C, t) + 1`!</li>
      <li><strong>Distributed Mutual Exclusion &amp; Deadlock:</strong> Token-based (Token Ring) vs Non-Token (Ricart-Agrawala `2(N-1)` messages); Distributed Deadlock needs Global Wait-For Graph (central coordinator or Chandy-Misra-Haas probes!).</li>
      <li><strong>Fault Tolerance &amp; Replication:</strong> Data replicated across racks/zones (`Primary-Backup` or `Paxos/Raft` quorum) ensures availability despite node crashes.</li>
    </ul>
  </div>{REFS_IO}""",
    })

    # =========================================================================
    # 19. Virtualization & Modern OS (19 topics)
    # =========================================================================
    f19 = os.path.join(N, "19_Virtualization_and_Modern_OS")
    jobs.append({
        "out_pdf": os.path.join(f19, "01_Virtualization_Hypervisors_Containers_Cloud_and_Mobile_OS.pdf"),
        "module_label": "19. Virtualization", "pill": "19_Virtualization_and_Modern_OS · Complete",
        "doc_title": "01. Virtualization, Type 1/2 Hypervisors, Docker Containers & Modern OS",
        "subtitle": "Full vs Paravirtualization, Hardware VT-x, Containers vs VMs, Cloud, Android, iOS, Linux & Windows",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>19.1 Hypervisors (Type 1 vs Type 2) &amp; Virtualization Techniques</h2> <div class='badges'>{sb('SYLLABUS')} {pb('HIGH')}</div></div>
    {svgs.svg_vm_vs_container()}
    <ul class='pts'>
      <li><strong>Host vs Guest OS &amp; Hypervisor (VMM):</strong> Host OS runs on physical machine; Guest OS runs isolated inside a Virtual Machine (VM) managed by the <strong>Hypervisor</strong>.</li>
      <li><strong>Type 1 (Bare-Metal) vs Type 2 (Hosted):</strong> Type 1 runs directly on CPU/HW (VMware ESXi, KVM, Hyper-V, Xen — cloud servers!); Type 2 runs as an app on Host OS (VirtualBox, VMware Workstation).</li>
      <li><strong>Full vs Paravirtualization vs Hardware-Assisted:</strong> Full uses binary translation for unmodified Guest OS; Paravirtualization modifies Guest OS with <em>hypercalls</em> (faster!); Hardware-assisted uses Intel VT-x / AMD-V CPU extensions!</li>
      <li><strong>Containers (Docker) vs VMs {pb('IMP')}:</strong> VMs package a full Guest OS (`GBs`, slow boot); <strong>Containers share the Host OS Kernel</strong> using Linux <code>namespaces</code> (isolation) &amp; <code>cgroups</code> (CPU/RAM limits) → `MBs`, milliseconds startup, Cloud-native standard!</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>19.2 Mobile &amp; Modern Open-Source / Desktop OS Overview</h2> <div class='badges'>{sb('SUP')} {pb('MED')}</div></div>
    <ul class='pts'>
      <li><strong>Android OS:</strong> Built on modified <strong>Linux Kernel</strong> + ART/Dalvik runtime + Java/Kotlin framework (open-source AOSP, Sandboxed app UIDs).</li>
      <li><strong>iOS:</strong> Apple <strong>XNU Hybrid Kernel</strong> (Mach + FreeBSD), Cocoa Touch, strict hardware-enforced app sandboxing &amp; code signing.</li>
      <li><strong>Linux vs Windows vs UNIX:</strong> <strong>UNIX</strong> (AT&amp;T origin, POSIX standard) · <strong>Linux</strong> (open-source GPL monolithic-modular kernel powering >90% cloud servers) · <strong>Windows NT</strong> (hybrid kernel, NTFS, Registry, GUI-first).</li>
    </ul>
  </div>{REFS_IO}""",
    })

    # =========================================================================
    # 20. Linux & UNIX Commands (22 topics)
    # =========================================================================
    f20 = os.path.join(N, "20_Linux_and_UNIX_Commands")
    jobs.append({
        "out_pdf": os.path.join(f20, "01_Linux_Hierarchy_Commands_Permissions_Processes_and_Shell.pdf"),
        "module_label": "20. Linux & UNIX", "pill": "20_Linux_and_UNIX_Commands · Complete",
        "doc_title": "01. Linux/UNIX Commands, File Permissions (chmod), Pipes & Shell Basics",
        "subtitle": "Directory Tree, pwd/ls/cd/cp/mv/rm/grep/find/wc, Numeric chmod 755, ps/top/kill & Redirection",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>20.1 Linux Architecture, FHS Tree &amp; Essential Daily Commands</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <p>Linux hierarchy roots everything under <strong>`/`</strong> (`/bin` binaries, `/etc` configs, `/home` users, `/var` logs, `/dev` device files, `/proc` virtual process info). Paths: <strong>Absolute</strong> starts at `/` (`/etc/passwd`); <strong>Relative</strong> uses CWD (`./a.sh`, `../dir`).</p>
    <table style='font-size:8pt'>
      <tr><th>Command</th><th>Purpose &amp; Common Exam Flags</th><th>Example Usage</th></tr>
      <tr><td><code>pwd / cd / ls</code></td><td>Print working dir / Change dir / List files (`-la` hidden + long details)</td><td>`ls -la /home`</td></tr>
      <tr><td><code>mkdir / rmdir / touch / cat</code></td><td>Create/remove empty dir · create empty file / view contents</td><td>`mkdir -p a/b && touch x.txt`</td></tr>
      <tr><td><code>cp / mv / rm</code></td><td>Copy (`-r` dir) / Move or Rename / Delete (`-rf` force recursive!)</td><td>`mv old.txt new.txt`</td></tr>
      <tr><td><code>head / tail / sort / wc</code></td><td>Top 10 / Last 10 lines (`-n 5`) / Sort lines (`-r -n`) / Count lines/words/bytes (`-l -w -c`)</td><td>`wc -l data.txt`</td></tr>
      <tr><td><code>grep / find</code></td><td>Search text regex inside files (`-i` ignore case, `-n` line#) / Locate files by name/size</td><td>`grep -in "error" app.log`</td></tr>
    </table>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>20.2 Permissions (`chmod`/`chown`), Process Control, Pipes &amp; Scripting</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ul class='pts'>
      <li><strong>Numeric &amp; Symbolic Permissions {pb('IMP')}:</strong> Triplets `(Owner, Group, Others)` using `r = 4`, `w = 2`, `x = 1`. Example: <code>chmod 755 app.sh</code> sets `rwxr-xr-x` (`7=4+2+1`, `5=4+0+1`); `chmod u+x file` adds owner execute; `chown user:grp file` transfers ownership!</li>
      <li><strong>Process Management &amp; Background Jobs:</strong> `ps aux` (snapshot processes), `top`/`htop` (live CPU/RAM), `cmd &amp;` (background job), `jobs`/`fg`/`bg`, `kill -9 PID` (`SIGKILL` force terminate), `kill -15 PID` (`SIGTERM` clean exit).</li>
      <li><strong>Pipes &amp; Redirection:</strong> `&gt;` overwrite stdout, `&gt;&gt;` append stdout, `&lt;` stdin, `2&gt;` stderr, `|` pipes stdout → next stdin (`ps aux | grep python`).</li>
      <li><strong>Shell Scripting, Env Vars &amp; Admin:</strong> Shebang `#!/bin/bash`, `$PATH`, `$HOME`, `export VAR=val`, `useradd` / `usermod -aG` / `passwd` / `df -h` / `free -m`.</li>
    </ul>
  </div>{REFS_IO}""",
    })

    # =========================================================================
    # 21. Important Comparisons & Differences (All 32 Pairs!)
    # =========================================================================
    f21 = os.path.join(N, "21_Important_Comparisons")
    c_pairs = [
        ("1. Program vs Process", "IMP", "Passive binary stored on disk (`a.exe`)", "Active running entity with PCB, Stack, Heap, PC"),
        ("2. Process vs Thread", "IMP", "Own separate RAM space; heavy IPC & context switch", "Lightweight unit sharing Code/Data/Files; own Stack/Regs/PC"),
        ("3. User Mode vs Kernel Mode", "IMP", "Mode Bit=1; restricted hardware access (safe apps)", "Mode Bit=0; unrestricted privileged CPU/I/O execution"),
        ("4. Kernel vs Shell", "IMP", "Core OS engine resident in RAM managing HW directly", "Command interpreter translating user text → syscalls"),
        ("5. Multiprogramming vs Multitasking", "IMP", "CPU switches only on I/O wait (Max CPU Util)", "Preemptive tiny time slices (Min Response Time)"),
        ("6. Multiprocessing vs Multithreading", "HIGH", "≥2 physical CPUs executing truly in parallel", "Multiple execution threads inside 1 process"),
        ("7. Batch vs Time-Sharing OS", "HIGH", "Zero live user interaction; offline queue", "Interactive live multi-user terminal switching"),
        ("8. Hard vs Soft Real-Time OS", "IMP", "Missed deadline = catastrophic failure (Airbag)", "Missed deadline degrades QoS tolerably (Streaming)"),
        ("9. Monolithic vs Microkernel", "IMP", "All OS services in 1 fast kernel (Linux)", "Only IPC/CPU in kernel; drivers in user space (Mach/QNX)"),
        ("10. Preemptive vs Non-Preemptive", "IMP", "OS can forcibly interrupt running process (SRTF/RR)", "Process holds CPU until exit or I/O block (FCFS/SJF)"),
        ("11. Long-Term vs Short-Term Sched", "IMP", "Disk → Ready RAM (slow, controls Multiprogramming)", "Ready RAM → CPU (runs milliseconds fast)"),
        ("12. Semaphore vs Mutex", "IMP", "Signaling counter (any thread calls signal)", "Locking object with strict ownership (locker unlocks)"),
        ("13. Binary vs Counting Semaphore", "HIGH", "Values {0, 1} (mutual exclusion / signaling)", "Values (-∞..+∞) counting multi-instance pools"),
        ("14. Deadlock vs Starvation", "IMP", "Infinite circular wait; zero progress by anyone", "Indefinite delay from unfair priority scheduling (Aging fixes!)"),
        ("15. Prevention vs Avoidance", "IMP", "Statically breaks 1 of 4 Coffman rules", "Dynamically inspects Max claims for Safe State (Banker)"),
        ("16. Safe vs Unsafe State", "IMP", "Guaranteed ≥1 Safe Sequence finishing all procs", "Deadlock POSSIBLE (not necessarily deadlocked right now!)"),
        ("17. Paging vs Segmentation", "IMP", "Fixed pages; invisible; Internal Frag only", "Variable user logical units; External Frag"),
        ("18. Internal vs External Frag", "IMP", "Unused space INSIDE allocated block (Paging/Fixed)", "Unused gaps BETWEEN allocated blocks (Segmentation/Var)"),
        ("19. Logical vs Physical Addr", "IMP", "CPU-generated virtual addr (`p, d` or base+off)", "Actual RAM hardware location translated by MMU"),
        ("20. Static vs Dynamic Linking", "MED", "Libraries copied inside `.exe` at compile time", "Shared `.dll`/`.so` linked at runtime (saves RAM!)"),
        ("21. FIFO vs LRU vs Optimal", "IMP", "FIFO has Belady Anomaly | Optimal needs future", "LRU practical + Stack Prop (zero Belady Anomaly!)"),
        ("22. Demand Paging vs Virtual Mem", "HIGH", "Specific lazy page-loading technique", "Broader illusion of huge logical RAM exceeding physical RAM"),
        ("23. Local vs Global Replacement", "MED", "Replaces ONLY owning process frames (predictable)", "Steals frames across processes (higher total throughput)"),
        ("24. HDD vs SSD", "HIGH", "Mechanical magnetic platter (~8ms seek, cheap/GB)", "NAND Flash electronic chips (<0.1ms, no moving parts)"),
        ("25. Buffering vs Caching vs Spooling", "IMP", "Speed-smoothing stage | Fast hot data copy", "Disk-queueing slow I/O devices (e.g. Print Queue)"),
        ("26. Shared Mem vs Message Passing", "IMP", "Fast RAM speed; app manages sync", "Kernel copies packets; safe across network nodes"),
        ("27. User vs Kernel Threads", "HIGH", "Fast switch; 1 block stalls all; no multicore", "OS scheduled per core; slightly heavier context switch"),
        ("28. Contig vs Linked vs Indexed", "IMP", "Contig=fast+ExtFrag | Linked=noExt+noRandom", "Indexed=direct random access + zero ExtFrag (inode!)"),
        ("29. FCFS vs SJF vs RR", "IMP", "FCFS=Convoy | SJF=Min Avg WT (starves)", "RR=Best Response Time (q tuning needed)"),
        ("30. Distributed vs Network OS", "MED", "Transparent Single System Image across nodes", "Independent hosts explicitly sharing server files"),
        ("31. VM vs Container (Docker)", "IMP", "Full Guest OS + Hypervisor (GBs, slow boot)", "Shares Host Kernel via namespaces/cgroups (MBs, ms boot)"),
        ("32. Hard vs Symbolic Link", "HIGH", "Same Inode #; survives deletion of 1st name", "Separate shortcut path file; breaks if target moved"),
    ]
    half = len(c_pairs) // 2
    def _mk_tbl(sub):
        return "<table style='font-size:8.2pt'><tr><th style='width:24%'>Comparison Pair</th><th style='width:38%'>Concept A</th><th style='width:38%'>Concept B</th></tr>" + "".join(
            f"<tr><td><strong>{k}</strong> {pb(l)}</td><td>{a}</td><td>{b}</td></tr>" for k, l, a, b in sub
        ) + "</table>"
    jobs.append({
        "out_pdf": os.path.join(f21, "01_Important_OS_Comparisons_Parts_1_to_16.pdf"),
        "module_label": "21. Comparisons", "pill": "21_Important_Comparisons · Part 1/2",
        "doc_title": "01. Operating System Comparisons Matrix (Pairs 1–16)",
        "subtitle": "Process/Thread, Modes, Kernels, Schedulers, Sync, Deadlock & Safe/Unsafe States",
        "body_html": f"<div class='sec-card'>{_mk_tbl(c_pairs[:half])}</div>" + REFS_IO,
    })
    jobs.append({
        "out_pdf": os.path.join(f21, "02_Important_OS_Comparisons_Parts_17_to_32.pdf"),
        "module_label": "21. Comparisons", "pill": "21_Important_Comparisons · Part 2/2",
        "doc_title": "02. Operating System Comparisons Matrix (Pairs 17–32)",
        "subtitle": "Paging/Segmentation, Fragmentation, Virtual Memory, File/Disk/RAID, IPC, VMs & Links",
        "body_html": f"<div class='sec-card'>{_mk_tbl(c_pairs[half:])}</div>" + REFS_IO,
    })

    results = eng.render_batch(jobs, max_workers=4)
    for out_p, pgs in results:
        print(f"Phase 3 Built: {os.path.relpath(out_p, N)} ({pgs} pgs)")


if __name__ == "__main__":
    collect_jobs()
