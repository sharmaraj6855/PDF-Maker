# -*- coding: utf-8 -*-
"""Additional Cambria SVG Diagrams for Expanded SEIT2230 Operating System Modules 1 to 7."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ds_svg_diagrams import render_svg_batch

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DIR = os.path.join(ROOT, "temp", "os_svgs")
TMP_DIR = os.path.join(ROOT, "temp")


def get_os_ext_svgs():
    svgs = []

    # 1. MOD-02 EXT: Process Memory Space, PCB Structure & CPU-I/O Burst Cycle
    svgs.append(("os_m2_pcb_burst", 1080, 355, """
  <rect x="20" y="14" width="320" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="180" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">Process Memory Layout (RAM)</text>
  <rect x="52" y="64" width="256" height="54" rx="6" fill="#fef3c7" stroke="#b45309"/><text x="180" y="88" text-anchor="middle" font-size="13" font-weight="bold" fill="#b45309">Stack (Grows Down ↓)</text><text x="180" y="108" text-anchor="middle" font-size="11" fill="#0f294a">Local Vars, Function Frames</text>
  <rect x="52" y="124" width="256" height="44" rx="6" fill="#fff" stroke="#94a3b8" stroke-dasharray="4,3"/><text x="180" y="151" text-anchor="middle" font-size="12" fill="#64748b">Free Unallocated Gap</text>
  <rect x="52" y="174" width="256" height="50" rx="6" fill="#dcfce7" stroke="#15803d"/><text x="180" y="198" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">Heap (Grows Up ↑)</text><text x="180" y="216" text-anchor="middle" font-size="11" fill="#0f294a">Dynamic malloc() / new RAM</text>
  <rect x="52" y="230" width="256" height="44" rx="6" fill="#ccfbf1" stroke="#0d7377"/><text x="180" y="257" text-anchor="middle" font-size="13" font-weight="bold" fill="#0d7377">Data (Globals &amp; Static Vars)</text>
  <rect x="52" y="280" width="256" height="44" rx="6" fill="#0369a1"/><text x="180" y="307" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Text Section (Compiled Code)</text>

  <rect x="360" y="14" width="330" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="525" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#5eead4">Process Control Block (PCB)</text>
  <g font-size="12" font-weight="bold" text-anchor="middle">
    <rect x="384" y="64" width="282" height="38" rx="6" fill="#16325c" stroke="#38bdf8"/><text x="525" y="88" fill="#7dd3fc">PID &amp; Process State (Ready / Running)</text>
    <rect x="384" y="108" width="282" height="38" rx="6" fill="#16325c" stroke="#fde68a"/><text x="525" y="132" fill="#fde68a">Program Counter (Next Instr Address)</text>
    <rect x="384" y="152" width="282" height="38" rx="6" fill="#16325c" stroke="#6ee7b7"/><text x="525" y="176" fill="#6ee7b7">CPU Registers (AX, SP, Flags)</text>
    <rect x="384" y="196" width="282" height="38" rx="6" fill="#134e4a" stroke="#5eead4"/><text x="525" y="220" fill="#fff">Scheduling Priority &amp; Queue Pointers</text>
    <rect x="384" y="240" width="282" height="38" rx="6" fill="#16325c" stroke="#38bdf8"/><text x="525" y="264" fill="#fff">Memory Limits / Page Table (PTBR)</text>
    <rect x="384" y="284" width="282" height="38" rx="6" fill="#16325c" stroke="#fda4af"/><text x="525" y="308" fill="#fda4af">Open File Handles, I/O Devices &amp; Acct</text>
  </g>

  <rect x="710" y="14" width="350" height="326" rx="12" fill="#ecfdf5" stroke="#15803d" stroke-width="2"/>
  <text x="885" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">Alternating CPU–I/O Burst Cycle</text>
  <rect x="745" y="68" width="280" height="44" rx="6" fill="#0369a1"/><text x="885" y="95" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">CPU Burst: Compute / Add / Store</text>
  <line x1="885" y1="112" x2="885" y2="136" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>
  <rect x="745" y="138" width="280" height="44" rx="6" fill="#b45309"/><text x="885" y="165" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">I/O Burst: Wait for Disk Read / Network</text>
  <line x1="885" y1="182" x2="885" y2="206" stroke="#0f294a" stroke-width="2.5" marker-end="url(#arr)"/>
  <rect x="745" y="208" width="280" height="44" rx="6" fill="#0369a1"/><text x="885" y="235" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">CPU Burst: Parse File &amp; Print Output</text>
  <text x="885" y="282" text-anchor="middle" font-size="12" font-weight="bold" fill="#15803d">CPU-Bound: Long CPU bursts (Compilers)</text>
  <text x="885" y="306" text-anchor="middle" font-size="12" font-weight="bold" fill="#c41414">I/O-Bound: Short CPU + Frequent Disk/Net!</text>
"""))

    # 2. MOD-03 EXT: Race Condition Assembly + Peterson & Mutex Lock
    svgs.append(("os_m3_peterson_mutex", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#c41414">Why count++ Fails Without Sync (Race Condition!)</text>
  <rect x="44" y="64" width="462" height="106" rx="8" fill="#fff" stroke="#c41414"/>
  <text x="64" y="92" font-size="13" font-weight="bold" fill="#0f294a">1 line C ('count++') compiles to 3 NON-ATOMIC CPU steps:</text>
  <text x="64" y="118" font-size="13" fill="#0369a1">T1: reg1 = count (5)  |  reg1 = reg1 + 1 (6)</text>
  <text x="64" y="142" font-size="13" font-weight="bold" fill="#c41414">Context Switch!  T2 reads OLD count=5 → reg2=4 → writes 4!</text>
  <text x="64" y="162" font-size="12" fill="#15803d">T1 resumes &amp; writes reg1=6 (Final count=6 or 4 instead of 5!)</text>
  <rect x="44" y="184" width="462" height="136" rx="8" fill="#0f294a"/>
  <text x="275" y="212" text-anchor="middle" font-size="15" font-weight="bold" fill="#5eead4">Peterson's Software Solution (2 Processes Pi, Pj)</text>
  <text x="64" y="240" font-size="12" fill="#fff">flag[i] = true;  turn = j;   // Polite: let neighbor go first!</text>
  <text x="64" y="264" font-size="12" fill="#fde68a">while (flag[j] &amp;&amp; turn == j); // Wait only if peer wants &amp; has turn</text>
  <text x="64" y="288" font-size="12" fill="#6ee7b7">CRITICAL SECTION → flag[i] = false; (Meets Mutual Excl + Progress + Bounded!)</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="805" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">Mutex Lock &amp; Hardware Atomic Test-and-Set</text>
  <rect x="574" y="66" width="462" height="114" rx="8" fill="#fff" stroke="#0369a1"/>
  <text x="594" y="94" font-size="14" font-weight="bold" fill="#0369a1">Mutex Lock Structure (Boolean available = true)</text>
  <text x="594" y="120" font-size="13" fill="#0f294a">acquire() { while (!available) ; available = false; }</text>
  <text x="594" y="144" font-size="13" fill="#15803d">release() { available = true; }</text>
  <text x="594" y="168" font-size="12" fill="#c41414">Must execute atomically! Busy-wait = Spinlock (OK on multi-core).</text>
  <rect x="574" y="194" width="462" height="126" rx="8" fill="#0f294a"/>
  <text x="594" y="222" font-size="14" font-weight="bold" fill="#fde68a">IPC Methods Comparison:</text>
  <text x="594" y="250" font-size="13" fill="#fff">• Shared Memory: Fast RAM speed; needs Mutex/Semaphore!</text>
  <text x="594" y="276" font-size="13" fill="#7dd3fc">• Message Passing: OS send()/recv() Pipes &amp; Sockets (Zero sync bug!)</text>
  <text x="594" y="302" font-size="12" fill="#6ee7b7">• Bounded Buffer Sync: empty=N, full=0, mutex=1 semaphores.</text>
"""))

    # 3. MOD-04 EXT: Deadlock Detection Matrix & 3 Recovery Strategies
    svgs.append(("os_m4_deadlock_det_rec", 1080, 355, """
  <rect x="20" y="14" width="520" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="280" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">Wait-For Graph (1 Instance) &amp; Multi-Instance Detection</text>
  <rect x="44" y="66" width="472" height="114" rx="8" fill="#fff" stroke="#0369a1"/>
  <text x="64" y="94" font-size="14" font-weight="bold" fill="#0369a1">Single-Instance Deadlock Detection (Wait-For Graph)</text>
  <text x="64" y="120" font-size="13" fill="#0f294a">Collapse resource square nodes: P1 → R1 → P2 becomes edge P1 → P2</text>
  <text x="64" y="146" font-size="13" font-weight="bold" fill="#c41414">Periodic DFS check in O(n^2): Any Cycle == GUARANTEED Deadlock!</text>
  <text x="64" y="168" font-size="12" fill="#334155">Invoke only periodically (CPU overhead tradeoff vs early catch).</text>
  <rect x="44" y="192" width="472" height="128" rx="8" fill="#fef3c7" stroke="#b45309"/>
  <text x="64" y="220" font-size="14" font-weight="bold" fill="#b45309">Multiple-Instance Detection (Work = Available, Request &lt;= Work)</text>
  <text x="64" y="246" font-size="13" fill="#0f294a">1. Mark Finish[i]=false if Allocation[i] != 0.</text>
  <text x="64" y="270" font-size="13" fill="#0f294a">2. Pick i with Request[i] &lt;= Work → Work += Allocation[i], Finish[i]=true.</text>
  <text x="64" y="294" font-size="13" font-weight="bold" fill="#c41414">3. Any remaining Finish[i] == false processes ARE DEADLOCKED!</text>

  <rect x="560" y="14" width="500" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="810" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#5eead4">Three Ways to Recover From Deadlock</text>
  <rect x="584" y="68" width="452" height="72" rx="8" fill="#16325c" stroke="#fda4af"/><text x="604" y="96" font-size="14" font-weight="bold" fill="#fda4af">1. Process Termination (Kill Processes)</text><text x="604" y="122" font-size="12" fill="#fff">Abort ALL deadlocked processes OR kill ONE victim at a time!</text>
  <rect x="584" y="152" width="452" height="76" rx="8" fill="#16325c" stroke="#fde68a"/><text x="604" y="180" font-size="14" font-weight="bold" fill="#fde68a">2. Resource Preemption (Take &amp; Reassign)</text><text x="604" y="206" font-size="12" fill="#fff">Select lowest-cost victim (watch Starvation count!) and snatch lock.</text>
  <rect x="584" y="240" width="452" height="80" rx="8" fill="#134e4a" stroke="#6ee7b7"/><text x="604" y="268" font-size="14" font-weight="bold" fill="#6ee7b7">3. Checkpoint &amp; Rollback</text><text x="604" y="294" font-size="12" fill="#fff">Save PCB checkpoints periodically; roll victim safely back before lock!</text>
"""))

    # 4. MOD-05 EXT: Dynamic Relocation (Base + Limit), Loading & Swapping Math
    svgs.append(("os_m5_mmu_reloc", 1080, 355, """
  <rect x="20" y="14" width="520" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="280" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">MMU Dynamic Relocation &amp; Hardware Protection</text>
  <rect x="44" y="96" width="126" height="52" rx="8" fill="#0369a1"/><text x="107" y="126" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">CPU (Logical L)</text>
  <line x1="170" y1="122" x2="210" y2="122" stroke="#0369a1" stroke-width="2.5" marker-end="url(#arr)"/>
  <rect x="214" y="92" width="110" height="60" rx="8" fill="#fee2e2" stroke="#c41414" stroke-width="2"/><text x="269" y="118" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">L &lt; Limit?</text><text x="269" y="138" text-anchor="middle" font-size="11" fill="#0f294a">No → OS Trap!</text>
  <line x1="324" y1="122" x2="364" y2="122" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  <rect x="368" y="92" width="144" height="60" rx="8" fill="#15803d"/><text x="440" y="118" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">L + Base Addr</text><text x="440" y="138" text-anchor="middle" font-size="11" fill="#dcfce7">= Physical RAM!</text>
  <rect x="44" y="180" width="468" height="136" rx="8" fill="#e0f2fe" stroke="#0369a1"/>
  <text x="64" y="208" font-size="14" font-weight="bold" fill="#0369a1">Address Binding Times &amp; Static vs Dynamic Loading</text>
  <text x="64" y="234" font-size="13" fill="#0f294a">• Compile Time (Absolute), Load Time (Relocatable), Execution Time (MMU!)</text>
  <text x="64" y="260" font-size="13" fill="#0f294a">• Dynamic Loading: Routines stay on disk until called (saves huge RAM!)</text>
  <text x="64" y="286" font-size="13" font-weight="bold" fill="#c41414">• Dynamic Linking (DLL / .so): Shared library stays ONE copy in RAM!</text>

  <rect x="560" y="14" width="500" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="810" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#5eead4">Process Swapping &amp; Worked Disk Transfer Numerical</text>
  <rect x="584" y="72" width="452" height="92" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="810" y="102" text-anchor="middle" font-size="15" font-weight="bold" fill="#7dd3fc">RAM ↔ Fast Backing Store (Disk Swap Space)</text>
  <text x="810" y="130" text-anchor="middle" font-size="13" fill="#fff">Idle process rolls OUT to disk to free RAM, later swaps BACK IN!</text>
  <rect x="584" y="180" width="452" height="136" rx="8" fill="#134e4a" stroke="#fde68a"/>
  <text x="810" y="210" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Worked Swap Time Calculation (Module 5 S18)</text>
  <text x="810" y="238" text-anchor="middle" font-size="13" fill="#fff">Process Size = 2048 KB  |  Disk Speed = 1 MB/s (1024 KB/s)</text>
  <text x="810" y="264" text-anchor="middle" font-size="13" font-weight="bold" fill="#6ee7b7">Swap Out = 2048 / 1024 = 2s  |  Swap In = 2s</text>
  <text x="810" y="292" text-anchor="middle" font-size="14" font-weight="bold" fill="#fda4af">Total Context Swap Latency = 4.0 Seconds (+ Disk Seek!)</text>
"""))

    # 5. MOD-05 EXT: Hierarchical 2-Level, Hashed & Inverted Page Tables
    svgs.append(("os_m5_multi_inv_pt", 1080, 355, """
  <rect x="20" y="14" width="332" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="186" y="42" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">1. Two-Level Page Table (32-bit)</text>
  <rect x="44" y="70" width="284" height="54" rx="6" fill="#0369a1"/><text x="186" y="94" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">[ P1 (10b) | P2 (10b) | d (12b) ]</text><text x="186" y="114" text-anchor="middle" font-size="11" fill="#fde68a">Pages the Page Table itself!</text>
  <text x="54" y="156" font-size="13" fill="#0f294a">• P1 indexes Outer Page Directory.</text>
  <text x="54" y="182" font-size="13" fill="#0f294a">• P2 picks inner table matching hole.</text>
  <text x="54" y="212" font-size="13" font-weight="bold" fill="#15803d">• Benefit: Never stores unused MBs!</text>
  <text x="54" y="242" font-size="12" fill="#c41414">• Drawback: 3 RAM lookups without TLB!</text>

  <rect x="374" y="14" width="332" height="326" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="16" font-weight="bold" fill="#b45309">2. Hashed Page Table (&gt;32-bit)</text>
  <rect x="398" y="70" width="284" height="54" rx="6" fill="#b45309"/><text x="540" y="94" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Hash(Virtual Page p) → Bucket</text><text x="540" y="114" text-anchor="middle" font-size="11" fill="#fff">Handles huge 64-bit sparse RAM!</text>
  <text x="406" y="156" font-size="13" fill="#0f294a">• Each bucket stores Linked List of</text>
  <text x="406" y="180" font-size="13" fill="#0f294a">  (Page #, Frame #, Next Ptr) nodes.</text>
  <text x="406" y="212" font-size="13" font-weight="bold" fill="#0369a1">• Walks collision chain checking p.</text>
  <text x="406" y="242" font-size="12" fill="#15803d">• Clustered variant packs 16 pages/node!</text>

  <rect x="728" y="14" width="332" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="894" y="42" text-anchor="middle" font-size="16" font-weight="bold" fill="#5eead4">3. Inverted Page Table (Global)</text>
  <rect x="752" y="70" width="284" height="54" rx="6" fill="#134e4a" stroke="#6ee7b7"/><text x="894" y="94" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">ONE Table for ALL Processes!</text><text x="894" y="114" text-anchor="middle" font-size="11" fill="#fde68a">Indexed by Physical Frame i</text>
  <text x="760" y="156" font-size="13" fill="#fff">• Entry i stores (PID, Page #) pair.</text>
  <text x="760" y="184" font-size="13" fill="#6ee7b7">• Shrinks table RAM from GB → MBs!</text>
  <text x="760" y="212" font-size="12" fill="#fda4af">• Slow linear search fixed via Hash + TLB.</text>
  <text x="760" y="242" font-size="12" fill="#fde68a">• Harder to share memory frames cleanly.</text>
"""))

    # 6. MOD-05 EXT: Second Chance (Clock), NRU & Thrashing / Locality
    svgs.append(("os_m5_nru_clock_thrash", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Second-Chance (Clock) &amp; NRU Page Replacement</text>
  <rect x="44" y="66" width="462" height="114" rx="8" fill="#e0f2fe" stroke="#0369a1"/>
  <text x="64" y="94" font-size="14" font-weight="bold" fill="#0369a1">Second-Chance / Clock Algorithm (Smart FIFO)</text>
  <text x="64" y="120" font-size="13" fill="#0f294a">Checks Reference bit R of oldest FIFO page:</text>
  <text x="64" y="144" font-size="13" fill="#15803d" font-weight="bold">• If R == 0 → Evict immediately!  • If R == 1 → Clear R=0 &amp; Give 2nd Chance!</text>
  <rect x="44" y="194" width="462" height="126" rx="8" fill="#fef3c7" stroke="#b45309"/>
  <text x="64" y="222" font-size="14" font-weight="bold" fill="#b45309">NRU (Not Recently Used) — Uses R &amp; M (Modified) Bits</text>
  <text x="64" y="248" font-size="12" fill="#0f294a">• Class 0 (R=0, M=0) Evict FIRST!  • Class 1 (R=0, M=1 Clean Needed)</text>
  <text x="64" y="272" font-size="12" fill="#0f294a">• Class 2 (R=1, M=0 Used recently) • Class 3 (R=1, M=1 Evict LAST!)</text>
  <text x="64" y="298" font-size="12" font-weight="bold" fill="#0d7377">Periodic clock tick resets R=0 cleanly while keeping Dirty bit M intact!</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="805" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#5eead4">Thrashing Collapse &amp; Principle of Locality</text>
  <rect x="574" y="68" width="462" height="114" rx="8" fill="#16325c" stroke="#fda4af"/>
  <text x="805" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#fda4af">What Causes Thrashing? (CPU Utilization Collapses!)</text>
  <text x="594" y="124" font-size="13" fill="#fff">Too many processes → Insufficient RAM frames → Constant Page Faults!</text>
  <text x="594" y="148" font-size="13" fill="#fde68a">Process spends MORE time swapping disk pages than running CPU!</text>
  <rect x="574" y="196" width="462" height="122" rx="8" fill="#134e4a" stroke="#6ee7b7"/>
  <text x="805" y="224" text-anchor="middle" font-size="15" font-weight="bold" fill="#6ee7b7">Fix: Working-Set Model &amp; Locality of Reference</text>
  <text x="594" y="252" font-size="13" fill="#fff">• Temporal Locality: Loops reuse exact same instruction/vars shortly!</text>
  <text x="594" y="278" font-size="13" fill="#7dd3fc">• Spatial Locality: Arrays read contiguous nearby RAM elements!</text>
"""))

    # 7. MOD-06 EXT: File Attributes, Operations & Access Structures
    svgs.append(("os_m6_file_types_struct", 1080, 355, """
  <rect x="20" y="14" width="520" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="280" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">Open-File Management, Locking &amp; 3 File Structures</text>
  <rect x="44" y="66" width="472" height="114" rx="8" fill="#fff" stroke="#0d7377"/>
  <text x="64" y="94" font-size="14" font-weight="bold" fill="#0369a1">OS Open-File Table Entries &amp; File Locking</text>
  <text x="64" y="120" font-size="13" fill="#0f294a">Tracks File Pointer (offset), Open Count, Disk Location &amp; Access Rights.</text>
  <text x="64" y="146" font-size="13" fill="#15803d" font-weight="bold">• Shared Lock (Reader) vs Exclusive Lock (Writer — prevents data tears!)</text>
  <rect x="44" y="192" width="472" height="128" rx="8" fill="#fff" stroke="#0f294a"/>
  <text x="64" y="220" font-size="14" font-weight="bold" fill="#0f294a">Three Internal File Structures (S15–S16)</text>
  <text x="64" y="246" font-size="13" fill="#0369a1">1. Unstructured Byte Sequence (UNIX / Linux &amp; Windows flexibility!)</text>
  <text x="64" y="270" font-size="13" fill="#0d7377">2. Fixed-Length Record Sequence (Legacy cards &amp; database rows)</text>
  <text x="64" y="294" font-size="13" fill="#b45309">3. Complex B-Tree / Indexed Key Structure (Mainframe ISAM / PDF)</text>

  <rect x="560" y="14" width="500" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="810" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">File Access Methods: Sequential, Direct &amp; Indexed</text>
  <rect x="584" y="66" width="452" height="72" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="604" y="94" font-size="14" font-weight="bold" fill="#0369a1">1. Sequential Access (read_next / write_next)</text><text x="604" y="118" font-size="12" fill="#0f294a">Simple tape-style scan in strict order; slow to jump to record #900.</text>
  <rect x="584" y="150" width="452" height="74" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="604" y="178" font-size="14" font-weight="bold" fill="#15803d">2. Direct / Relative Access (seek(block_n))</text><text x="604" y="202" font-size="12" fill="#0f294a">Jumps straight to any fixed block in O(1) — essential for SQL Databases!</text>
  <rect x="584" y="236" width="452" height="84" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="604" y="264" font-size="14" font-weight="bold" fill="#b45309">3. Indexed Sequential (ISAM &amp; Multi-Level Index)</text><text x="604" y="290" font-size="12" fill="#0f294a">Master index in RAM points to Secondary disk index → instant key jump!</text>
"""))

    # 8. MOD-07 EXT: Disk Capacity, Transfer Time & Scheduling Comparison
    svgs.append(("os_m7_disk_math", 1080, 355, """
  <rect x="20" y="14" width="540" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="290" y="44" text-anchor="middle" font-size="17" font-weight="bold" fill="#5eead4">Solved Disk Capacity &amp; Transfer Time (Mod 7 S7–S10)</text>
  <rect x="44" y="68" width="492" height="58" rx="8" fill="#16325c" stroke="#38bdf8"/>
  <text x="290" y="94" text-anchor="middle" font-size="13" font-weight="bold" fill="#7dd3fc">Specs: 16 Platters x 2 Surfaces x 2K Tracks x 1K Sectors x 4 KB</text>
  <text x="290" y="116" text-anchor="middle" font-size="12" fill="#fff">Avg Seek = 30 ms  |  Rotation = 3600 RPM (60 rev/s → 16.67 ms/rot)</text>
  <rect x="44" y="138" width="492" height="58" rx="8" fill="#16325c" stroke="#6ee7b7"/>
  <text x="64" y="164" font-size="14" font-weight="bold" fill="#6ee7b7">1. Capacity = 16 x 2 x 2K x 1K x 4 KB = 256 GB!</text>
  <text x="64" y="186" font-size="12" fill="#fff">1 Track Size = 1024 Sectors x 4 KB = 4 MB transferred per rotation!</text>
  <rect x="44" y="208" width="492" height="112" rx="8" fill="#134e4a" stroke="#fde68a"/>
  <text x="64" y="236" font-size="14" font-weight="bold" fill="#fde68a">2. Effective Data Transfer Rate &amp; Avg Access:</text>
  <text x="64" y="262" font-size="13" fill="#fff">4 MB in (1/60) sec → Transfer Rate = 4 x 60 = 240 MB/s!</text>
  <text x="64" y="288" font-size="13" fill="#5eead4">Avg Rotational Latency = 0.5 x 16.67 ms = 8.33 ms (Total ~38.4 ms)</text>

  <rect x="580" y="14" width="480" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="820" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Disk Scheduling Selection Rules (S23)</text>
  <rect x="604" y="66" width="432" height="56" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="622" y="92" font-size="13" font-weight="bold" fill="#c41414">FCFS (640 cyl): Fair, zero starvation, wild swings!</text><text x="622" y="112" font-size="12" fill="#0f294a">Only OK for very light workloads.</text>
  <rect x="604" y="132" width="432" height="56" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="622" y="158" font-size="13" font-weight="bold" fill="#b45309">SSTF (236 cyl): Very fast avg seek — can STARVE!</text><text x="622" y="178" font-size="12" fill="#0f294a">Greedy nearest track ignores far edge cylinders.</text>
  <rect x="604" y="198" width="432" height="120" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>
  <text x="622" y="226" font-size="14" font-weight="bold" fill="#15803d">SCAN (Elevator) / C-SCAN / C-LOOK Champions!</text>
  <text x="622" y="252" font-size="12" fill="#0f294a">• SCAN sweeps 0 ↔ 199 (zero starvation!)</text>
  <text x="622" y="274" font-size="12" fill="#0f294a">• C-SCAN fixes uneven edge waits (uniform latency!)</text>
  <text x="622" y="296" font-size="12" fill="#0369a1" font-weight="bold">• LOOK / C-LOOK skips empty edge cylinders cleanly!</text>
"""))

    return svgs


if __name__ == "__main__":
    p = render_svg_batch(get_os_ext_svgs(), OUT_DIR, TMP_DIR)
    print(f"Rendered {len(p)} Extra OS Cambria SVG PNGs cleanly -> {OUT_DIR}")
