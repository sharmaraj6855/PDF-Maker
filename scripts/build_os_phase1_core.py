"""
Phase 1 Builder: Generates Folders 01 through 07 inside:
  BPSC TRE 4.0/3.Operating_Systems/Notes/
Includes complete theory, real-life analogies, Cambria SVGs, and 12 verified
CPU Scheduling numericals with programmatic Gantt charts.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import os_notes_engine as eng
import os_svgs as svgs

pb, sb = eng.pbadge, eng.sbadge

REFS_CORE = (
    "<div class='ref-strip'><strong>Verified References:</strong> "
    "<a href='https://www.geeksforgeeks.org/operating-systems/'>GeeksforGeeks OS</a> · "
    "<a href='https://www.tutorialspoint.com/operating_system/index.htm'>TutorialsPoint OS</a> · "
    "<a href='https://pages.cs.wisc.edu/~remzi/OSTEP/'>OSTEP Textbook</a> · "
    "<a href='https://www.nesoacademy.org/'>Neso Academy</a> · "
    "Silberschatz Galvin (OS Concepts)</div>"
)


def _num_sched_block(num_id: int, title: str, algo: str, procs: list[tuple[str, int, int, int]],
                     quantum: int = 2, ctx_sw: int = 0, shortcut: str = "", trap: str = "") -> str:
    res = eng.simulate_cpu_scheduling(algo, procs, quantum=quantum, ctx_sw=ctx_sw)
    in_rows = "".join(f"<tr><td>{p[0]}</td><td>{p[1]}</td><td>{p[2]}</td><td>{p[3]}</td></tr>" for p in procs)
    out_rows = "".join(
        f"<tr><td><strong>{r['pid']}</strong></td><td>{r['at']}</td><td>{r['bt']}</td>"
        f"<td>{r['ct']}</td><td><strong>{r['tat']}</strong></td><td><strong>{r['wt']}</strong></td><td>{r['rt']}</td></tr>"
        for r in res["rows"]
    )
    gantt_svg = eng.svg_gantt(res["gantt"], f"Problem {num_id}: {title} Gantt Chart")
    return f"""
  <div class='num-card'>
    <div class='sec-hdr'><h2>Solved Numerical {num_id}: {title}</h2> <div class='badges'>{pb('IMP')}</div></div>
    <div class='two-col'>
      <div>
        <table style='font-size:8pt'><tr><th>PID</th><th>AT</th><th>BT</th><th>Prio</th></tr>{in_rows}</table>
        <div class='frm-box' style='font-size:8pt'><strong>Formulas:</strong> <code>TAT = CT - AT</code> · <code>WT = TAT - BT</code> · <code>RT = FirstStart - AT</code></div>
      </div>
      <div>
        <table style='font-size:8pt'><tr><th>PID</th><th>AT</th><th>BT</th><th>CT</th><th>TAT</th><th>WT</th><th>RT</th></tr>{out_rows}</table>
      </div>
    </div>
    {gantt_svg}
    <div class='ok-box' style='font-size:8.3pt'>
      <strong>Final Verified Result:</strong> Avg TAT = <strong>{res['avg_tat']:.2f} ms</strong> · Avg WT = <strong>{res['avg_wt']:.2f} ms</strong> · Avg RT = <strong>{res['avg_rt']:.2f} ms</strong> · CPU Utilization = <strong>{res['cpu_util']:.1f}%</strong> · Throughput = <strong>{res['throughput']:.3f} proc/ms</strong>.
      {f"<br><strong>Shortcut:</strong> {shortcut}" if shortcut else ""}
      {f"<br><span style='color:#DC2626'><strong>Trap Alert:</strong> {trap}</span>" if trap else ""}
    </div>
  </div>"""


def collect_jobs() -> list[dict]:
    N = eng.NOTES_ROOT
    jobs = []

    # =========================================================================
    # 01. Introduction to Operating System (21 topics)
    # =========================================================================
    f01 = os.path.join(N, "01_Introduction_to_OS")
    jobs.append({
        "out_pdf": os.path.join(f01, "01_OS_Fundamentals_Modes_and_Booting.pdf"),
        "module_label": "01. Intro to OS", "pill": "01_Introduction_to_OS · Part 1/2",
        "doc_title": "01. Operating System Fundamentals, Dual-Mode & Booting Process",
        "subtitle": "Definition, Objectives, Resource Manager, Kernel vs Shell, User/Kernel Modes & Cold/Warm Boot",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.1 What is an Operating System? Need, Objectives &amp; Functions</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <div class='def-box'><strong>Definition:</strong> An <strong>Operating System (OS)</strong> is system software that acts as an intermediary between computer users/application programs and computer hardware. It manages hardware resources fairly and provides a convenient, safe environment to run programs.</div>
    <div class='ex-box'><strong>Real-Life Example (Traffic Police + Bank Manager):</strong> Just like a bank manager allocates tellers/counters fairly without letting customers fight over cash drawers, the OS allocates CPU time, RAM frames, and disk blocks among competing programs.</div>
    <div class='two-col'>
      <div>
        <strong>Core Objectives &amp; Roles:</strong>
        <ul class='pts'>
          <li><strong>Convenience:</strong> Hides messy hardware registers behind clean interfaces.</li>
          <li><strong>Efficiency:</strong> Keeps CPU, RAM, and I/O devices busy without starvation.</li>
          <li><strong>OS as Resource Manager:</strong> Arbitrates CPU cycles, memory space, files &amp; I/O devices cleanly.</li>
          <li><strong>OS as Control Program:</strong> Supervises execution to prevent errors and unauthorized hardware access.</li>
        </ul>
      </div>
      <div>
        <strong>6 Major Functions of OS:</strong>
        <ul class='pts'>
          <li><strong>Process Management</strong> (create, schedule, sync processes)</li>
          <li><strong>Memory Management</strong> (allocate RAM, track free frames)</li>
          <li><strong>File System Management</strong> (directories, permissions, disk blocks)</li>
          <li><strong>Device / I/O Management</strong> (drivers, buffering, spooling)</li>
          <li><strong>Protection &amp; Security</strong> (authentication, access control)</li>
          <li><strong>Error Detection &amp; Accounting</strong> (logs, resource usage)</li>
        </ul>
      </div>
    </div>
    {svgs.svg_os_layers_and_dual_mode()}
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.2 Computer System Org, Kernel vs Shell, Dual Mode &amp; Booting</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ul class='pts'>
      <li><strong>Hardware-Software Interaction &amp; Interfaces:</strong> CPUs + Device Controllers connect over a shared System Bus to RAM. Users interact via <strong>CLI Shell</strong> (e.g., Bash/PowerShell) or <strong>GUI</strong> (Windows/macOS); programs interact via the <strong>System Call Interface</strong>.</li>
      <li><strong>Kernel vs Shell:</strong> The <strong>Kernel</strong> is the resident core staying in RAM forever, directly managing hardware; the <strong>Shell</strong> is the outer command interpreter translating user commands into kernel system calls.</li>
      <li><strong>Dual-Mode Operation (Mode Bit):</strong> Hardware provides a 1-bit <strong>Mode Bit</strong> (`1 = User Mode`, `0 = Kernel/Monitor/Supervisor Mode`). Privileged instructions (`HALT`, I/O port writes, timer changes, page-table updates) run ONLY when `Mode = 0`; running one in User Mode triggers an illegal-instruction <strong>Trap</strong>!</li>
      <li><strong>Booting Process (Bootstrap → Kernel):</strong> Power On → CPU jumps to <strong>BIOS/UEFI</strong> in ROM → runs <strong>POST</strong> (Power-On Self Test) → loads MBR/GPT <strong>Bootloader</strong> (e.g., GRUB) → loads OS Kernel into RAM → spawns `init`/`systemd`. <strong>Cold Boot:</strong> Starting from complete power-OFF (clears RAM &amp; runs POST). <strong>Warm Boot:</strong> Software restart (`Ctrl+Alt+Del` / `reboot`) skipping full cold power cycle!</li>
    </ul>
  </div>{REFS_CORE}""",
    })

    jobs.append({
        "out_pdf": os.path.join(f01, "02_Interrupts_System_Calls_and_Evolution.pdf"),
        "module_label": "01. Intro to OS", "pill": "01_Introduction_to_OS · Part 2/2",
        "doc_title": "02. Interrupts, Traps, System Calls, System Programs & OS Evolution",
        "subtitle": "Hardware vs Software Interrupts, 5 Categories of System Calls, History & OS Trade-offs",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.3 Interrupts vs Traps &amp; System Calls</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <table>
      <tr><th>Concept</th><th>Origin &amp; Trigger</th><th>Examples &amp; Handling</th></tr>
      <tr><td><strong>Hardware Interrupt</strong></td><td>Asynchronous signal from external hardware device to CPU IRQ pin</td><td>Keyboard press, Disk I/O complete, Timer tick → Vector table ISR runs</td></tr>
      <tr><td><strong>Trap (Software Interrupt)</strong></td><td>Synchronous CPU-generated event during current instruction</td><td>Divide by Zero, Page Fault, Invalid Memory, or intentional `SYSCALL`</td></tr>
    </table>
    <p><strong>System Calls (5 Mandatory Categories):</strong> Programmatic gateway from User Mode to Kernel Mode via software interrupt:</p>
    <ul class='pts'>
      <li><strong>1. Process Control:</strong> `fork()`, `exec()`, `exit()`, `wait()`, `abort()` (Windows: `CreateProcess`, `ExitProcess`).</li>
      <li><strong>2. File Management:</strong> `open()`, `read()`, `write()`, `close()`, `chmod()`, `lseek()`.</li>
      <li><strong>3. Device Management:</strong> `ioctl()`, `read()`, `write()`, request/release device.</li>
      <li><strong>4. Information Maintenance:</strong> `getpid()`, `time()`, `date()`, `sleep()`, system dump.</li>
      <li><strong>5. Communications &amp; Protection:</strong> `pipe()`, `shmget()`, `socket()`, `mmap()`, `umask()`.</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>1.4 System Programs, Application Programs &amp; Evolution of OS</h2> <div class='badges'>{sb('SUP')} {pb('MED')}</div></div>
    <ul class='pts'>
      <li><strong>System vs Application Programs:</strong> System programs bridge OS calls &amp; user productivity (compilers, linkers, loaders, shells, file managers), whereas Application programs solve end-user domain tasks (browsers, spreadsheets, games).</li>
      <li><strong>Evolution Timeline:</strong> 1950s Serial (no OS, switches) → Early Batch (Resident Monitor, punch cards) → 1960s Multiprogramming &amp; Time-Sharing (CTSS, Multics, UNIX) → 1980s PC OS (MS-DOS, Mac) → 1990s–Present Multi-Core/Cloud/Mobile (Linux, Windows NT, Android, Docker).</li>
      <li><strong>Advantages / Disadvantages of OS:</strong> (+) Hardware abstraction, multitasking, security isolation, sharing; (-) RAM/CPU kernel overhead, crash halts all running apps, security attack surface if unpatched.</li>
    </ul>
    <div class='trap-box'><strong>Exam Fact:</strong> `printf()` is a C Library (User-space `libc`) function that internally invokes the `write()` OS System Call!</div>
  </div>{REFS_CORE}""",
    })

    # =========================================================================
    # 02. Types of Operating Systems (20 topics)
    # =========================================================================
    f02 = os.path.join(N, "02_Types_of_Operating_Systems")
    jobs.append({
        "out_pdf": os.path.join(f02, "01_Batch_Multiprogramming_Multitasking_and_RTOS.pdf"),
        "module_label": "02. Types of OS", "pill": "02_Types_of_Operating_Systems · Part 1/2",
        "doc_title": "01. Batch, Multiprogramming, Time-Sharing & Real-Time OS",
        "subtitle": "Core Execution Paradigms, Hard vs Soft RTOS Deadlines & Real-Life Applications",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.1 Batch, Multiprogramming, Multitasking &amp; Time-Sharing OS</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <table>
      <tr><th>OS Type</th><th>Core Mechanism &amp; Goal</th><th>Real-Life Example</th><th>Advantages / Disadvantages</th></tr>
      <tr><td><strong>Batch OS</strong></td><td>Groups similar jobs offline via operator; runs sequentially with zero user interaction</td><td>Monthly payroll check printing, bank statement batch</td><td>(+) No manual idle setup; (-) Slow debugging, CPU idle on I/O, starvation</td></tr>
      <tr><td><strong>Multiprogramming</strong></td><td>Keeps multiple jobs in RAM; switches CPU ONLY when running job waits for I/O (Max CPU Util)</td><td>Compiling code while another job prints report</td><td>(+) High CPU utilization; (-) Needs memory/CPU scheduling, no interactive guarantee</td></tr>
      <tr><td><strong>Time-Sharing / Multitasking</strong></td><td>Preemptive short time slices (quanta) so every user/task gets fast interactive response</td><td>Desktop Windows/Linux running VS Code + Browser + Music</td><td>(+) Low response time, fairness; (-) Context-switch overhead, complex security</td></tr>
    </table>
    <div class='tip-box'><strong>BPSC Key Distinction:</strong> Multiprogramming focuses on <strong>maximizing CPU utilization</strong> (non-preemptive I/O switch); Time-Sharing/Multitasking focuses on <strong>minimizing Response Time</strong> using rapid preemptive time slices!</div>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.2 Multiprocessing, Multithreading &amp; Real-Time OS (Hard vs Soft)</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ul class='pts'>
      <li><strong>Multiprocessing OS:</strong> Uses ≥2 physical CPUs/cores executing instructions truly in parallel (high throughput &amp; fault tolerance).</li>
      <li><strong>Multithreading OS:</strong> Splits a single process into lightweight execution threads sharing Code/Data/Heap.</li>
      <li><strong>Real-Time OS (RTOS):</strong> Deterministic systems where correctness depends on both logical result AND strict <strong>time deadlines</strong>:
        <ul class='pts'>
          <li><strong>Hard RTOS {pb('IMP')}:</strong> Missing a deadline is catastrophic system failure (zero virtual memory swaps allowed!). Examples: <em>Airbag controller, Missile guidance, Pacemaker, Flight control (VxWorks, QNX)</em>.</li>
          <li><strong>Soft RTOS:</strong> Occasional deadline miss degrades quality gracefully without failure. Examples: <em>Live video streaming, VR gaming, VoIP calls</em>.</li>
        </ul>
      </li>
    </ul>
  </div>{REFS_CORE}""",
    })

    jobs.append({
        "out_pdf": os.path.join(f02, "02_Distributed_Network_Embedded_Mobile_and_SMP.pdf"),
        "module_label": "02. Types of OS", "pill": "02_Types_of_Operating_Systems · Part 2/2",
        "doc_title": "02. Distributed, Network, Embedded, Mobile & SMP vs AMP Systems",
        "subtitle": "Tight vs Loose Coupling, Multi-User/Multi-Tasking Matrix & Symmetric vs Asymmetric Multiprocessing",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.3 Distributed, Network, Embedded, Mobile &amp; Multi-User OS</h2> <div class='badges'>{sb('SYLLABUS')} {pb('HIGH')}</div></div>
    <table>
      <tr><th>OS Category</th><th>Architecture &amp; Resource View</th><th>Examples &amp; Trade-offs</th></tr>
      <tr><td><strong>Distributed OS</strong></td><td>Loosely coupled autonomous nodes appearing to users as ONE single transparent machine</td><td>Amoeba, LOCUS, cloud clusters (+) Fault tolerance, scaling; (-) Complex sync/network failure</td></tr>
      <tr><td><strong>Network OS (NOS)</strong></td><td>Autonomous machines with own local OS connected to shared file/print servers</td><td>Windows Server, Novell NetWare (+) Centralized admin; (-) Less transparent than Distributed OS</td></tr>
      <tr><td><strong>Embedded / Mobile OS</strong></td><td>Power/ROM-constrained dedicated hardware vs touch/battery/sensor OS</td><td>Embedded: Microwave/Car ECU (FreeRTOS); Mobile: Android (Linux), iOS (XNU)</td></tr>
      <tr><td><strong>Single vs Multi-User / Task</strong></td><td>1 user/1 task (MS-DOS) · 1 user/multi-task (Classic desktop) · Multi-user/Multi-task (Linux/UNIX)</td><td>Multi-user requires strict UID isolation &amp; file permissions</td></tr>
    </table>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>2.4 Symmetric (SMP) vs Asymmetric (AMP) Multiprocessing</h2> <div class='badges'>{sb('SYLLABUS')} {pb('HIGH')}</div></div>
    <table>
      <tr><th>Criterion</th><th>Symmetric Multiprocessing (SMP)</th><th>Asymmetric Multiprocessing (AMP)</th></tr>
      <tr><td><strong>Control Role</strong></td><td>All CPUs are peers running a copy of OS kernel</td><td>One Master CPU assigns tasks to Worker (Slave) CPUs</td></tr>
      <tr><td><strong>Load Balancing</strong></td><td>Shared Ready Queue → automatic balance</td><td>Master bottleneck if unbalanced</td></tr>
      <tr><td><strong>Real-World Usage</strong></td><td>Modern Linux, Windows, macOS multicore CPUs</td><td>Legacy dual-CPU systems &amp; specialized embedded DSP cores</td></tr>
    </table>
  </div>{REFS_CORE}""",
    })

    # =========================================================================
    # 03. OS Structure (15 topics)
    # =========================================================================
    f03 = os.path.join(N, "03_OS_Structure")
    jobs.append({
        "out_pdf": os.path.join(f03, "01_Kernel_Architectures_API_and_Transitions.pdf"),
        "module_label": "03. OS Structure", "pill": "03_OS_Structure · Complete",
        "doc_title": "01. Operating System Architectures, APIs & Syscall Transition",
        "subtitle": "Simple, Monolithic, Layered, Microkernel, Modular, Hybrid, Virtual Machines & Win/Linux/UNIX",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>3.1 Kernel Design Architectures (Simple → Hybrid &amp; VMs)</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    {svgs.svg_kernel_architectures()}
    <table style='font-size:8.2pt'>
      <tr><th>Architecture</th><th>Design Structure</th><th>OS Examples</th><th>Pros &amp; Cons</th></tr>
      <tr><td><strong>Simple Structure</strong></td><td>No clear separation between app, BIOS &amp; drivers</td><td>MS-DOS</td><td>(+) Tiny footprint; (-) Crash anywhere freezes whole PC</td></tr>
      <tr><td><strong>Monolithic Kernel</strong></td><td>All OS services (FS, drivers, IPC, sched) in 1 kernel binary</td><td>Classic UNIX, Linux</td><td>(+) Fastest syscalls; (-) Driver bug can kernel-panic</td></tr>
      <tr><td><strong>Layered Approach</strong></td><td>Strict top-down hierarchy (`Layer N` calls only `N-1`)</td><td>THE OS, OS/2</td><td>(+) Easy debugging; (-) Slow multi-layer overhead</td></tr>
      <tr><td><strong>Microkernel</strong> {pb('IMP')}</td><td>Minimal core (IPC + basic CPU/RAM); drivers/FS run in User Space</td><td>Mach, QNX, Minix</td><td>(+) High fault isolation &amp; security; (-) High IPC overhead</td></tr>
      <tr><td><strong>Modular Kernel</strong></td><td>Core kernel loads/unloads dynamically via LKMs (`.ko`)</td><td>Modern Linux, Solaris</td><td>(+) Flexible like layered + fast direct calls like monolithic</td></tr>
      <tr><td><strong>Hybrid Kernel</strong></td><td>Combines monolithic speed + microkernel isolation</td><td>Windows NT, macOS (XNU)</td><td>(+) Balanced performance &amp; modularity</td></tr>
      <tr><td><strong>Virtual Machine</strong></td><td>Hypervisor virtualizes CPU/RAM/I/O for isolated Guest OSs</td><td>JVM, VMware, KVM</td><td>(+) Run Linux + Win on 1 box safely; (-) Host overhead</td></tr>
    </table>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>3.2 APIs, System Call Mechanism &amp; User → Kernel Mode Transition</h2> <div class='badges'>{sb('SYLLABUS')} {pb('HIGH')}</div></div>
    <ul class='pts'>
      <li><strong>Why Apps Use APIs (POSIX / Win32 / Java API) Instead of Raw Syscalls:</strong> Portability across OS versions and simpler signatures (`ReadFile()`, `open()`).</li>
      <li><strong>Exact User-to-Kernel Transition Steps:</strong> (1) App pushes args &amp; invokes library wrapper (`write()`) → (2) Wrapper puts syscall number in CPU register (`RAX/EAX`) &amp; runs `TRAP / SYSCALL` → (3) Hardware flips Mode Bit `1 → 0`, looks up Syscall Table, runs Kernel Handler → (4) Restores Mode Bit `0 → 1` &amp; returns result to app!</li>
    </ul>
  </div>{REFS_CORE}""",
    })

    # =========================================================================
    # 04. Process Management (26 topics)
    # =========================================================================
    f04 = os.path.join(N, "04_Process_Management")
    jobs.append({
        "out_pdf": os.path.join(f04, "01_Process_Lifecycle_PCB_and_Memory_Layout.pdf"),
        "module_label": "04. Process Mgmt", "pill": "04_Process_Management · Part 1/2",
        "doc_title": "01. Program vs Process, 7-State Lifecycle, PCB & Memory Layout",
        "subtitle": "New/Ready/Running/Waiting/Terminated/Suspended States, Process Control Block & Segments",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>4.1 Program vs Process, Life Cycle &amp; Suspended States</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <div class='def-box'><strong>Program vs Process:</strong> A <strong>Program</strong> is a passive executable file stored on disk (`a.exe`). A <strong>Process</strong> is an active <em>program in execution</em> with its own Program Counter, CPU registers, Stack, Heap &amp; OS resources.</div>
    <div class='ex-box'><strong>Real-Life Example:</strong> A printed recipe book is a <em>Program</em>; a chef actively following step #4 with bowls on the counter is a <em>Process</em>! Two chefs cooking the same recipe = two separate Processes running 1 Program.</div>
    {svgs.svg_process_states_and_pcb()}
    <ul class='pts'>
      <li><strong>5 Primary States:</strong> <strong>New</strong> (being created) → <strong>Ready</strong> (in RAM waiting for CPU) → <strong>Running</strong> (instructions executing) → <strong>Waiting/Blocked</strong> (waiting for I/O or signal) → <strong>Terminated</strong> (finished, PCB cleared).</li>
      <li><strong>2 Suspended States (Swap):</strong> When RAM overflows, Medium-Term Scheduler swaps processes to Disk Swap Space → <strong>Ready Suspended</strong> / <strong>Blocked Suspended</strong>!</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>4.2 Process Control Block (PCB) &amp; Memory Layout Segments</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <div class='two-col'>
      <div>
        <strong>PCB (Process Data Structure — Task Control Block):</strong>
        <ul class='pts'>
          <li>Process ID (`PID`) &amp; Parent PID (`PPID`), Process State.</li>
          <li><strong>Program Counter (PC)</strong> + CPU Registers (saved during context switch!).</li>
          <li>CPU Scheduling info (priority, queue ptrs) &amp; Memory limits/Page Table ptr.</li>
          <li>Accounting info (CPU used, limits) &amp; Open Files / I/O status table.</li>
        </ul>
      </div>
      <div>
        <strong>Process Address Space (4 Segments):</strong>
        <ul class='pts'>
          <li><strong>Text Segment:</strong> Compiled read-only machine code instructions.</li>
          <li><strong>Data Segment:</strong> Global &amp; `static` initialized + BSS uninitialized variables.</li>
          <li><strong>Heap:</strong> Dynamically allocated runtime memory (`malloc/new`, grows UP ↑).</li>
          <li><strong>Stack:</strong> Function call frames, local vars, return addresses (grows DOWN ↓).</li>
        </ul>
      </div>
    </div>
  </div>{REFS_CORE}""",
    })

    jobs.append({
        "out_pdf": os.path.join(f04, "02_Schedulers_Context_Switch_and_Fork_Exec.pdf"),
        "module_label": "04. Process Mgmt", "pill": "04_Process_Management · Part 2/2",
        "doc_title": "02. Schedulers (LTS/STS/MTS), Context Switch & UNIX fork/exec",
        "subtitle": "Scheduling Queues, Dispatcher Latency, Cooperating Processes & Parent-Child Creation Tree",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>4.3 Queues, 3 Schedulers (LTS/STS/MTS), Dispatcher &amp; Context Switch</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <table>
      <tr><th>Scheduler</th><th>Role &amp; Transitions</th><th>Speed &amp; Degree of Multiprogramming</th></tr>
      <tr><td><strong>Long-Term (Job)</strong></td><td>Picks jobs from Disk Job Pool → Ready Queue (RAM)</td><td>Runs infrequently (sec/min); <strong>controls Degree of Multiprogramming!</strong></td></tr>
      <tr><td><strong>Short-Term (CPU)</strong></td><td>Picks 1 Ready process → Running on CPU</td><td>Runs every millisecond (must be super fast!)</td></tr>
      <tr><td><strong>Medium-Term</strong></td><td>Swaps processes RAM ↔ Disk (Ready/Blocked Suspend)</td><td>Reduces multiprogramming when RAM thrashes</td></tr>
    </table>
    <ul class='pts'>
      <li><strong>Scheduling Queues:</strong> <strong>Job Queue</strong> (all processes in system) · <strong>Ready Queue</strong> (in RAM ready to execute) · <strong>Device Queue</strong> (waiting for specific I/O device).</li>
      <li><strong>Dispatcher &amp; Context Switching:</strong> Dispatcher switches context, switches to User Mode, and jumps to saved PC; delay = <strong>Dispatch Latency</strong>. <strong>Context Switch</strong> saves outgoing PCB state and loads incoming PCB state — <strong>pure CPU overhead</strong> (zero useful user work during switch)!</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>4.4 UNIX Process Creation (`fork`, `exec`, `wait`, `exit`) &amp; Hierarchies</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ul class='pts'>
      <li><strong>`fork()` System Call {pb('IMP')}:</strong> Clones calling parent into a new child process. Returns <strong>`0` to the Child</strong>, returns <strong>Child's `PID > 0` to the Parent</strong>, or `-1` on failure! Executing `n` consecutive `fork()` calls creates <strong>`2^n` total processes (`2^n - 1` children)</strong>!</li>
      <li><strong>`exec()` / `wait()` / `exit()`:</strong> `exec()` replaces process memory image with a new program (keeps same PID!); `wait()` pauses parent until child terminates (`Zombie` process = dead child before parent calls `wait()`; `Orphan` process = parent dies first, adopted by `init`/`PID 1`!); `exit()` frees resources.</li>
      <li><strong>Independent vs Cooperating:</strong> Cooperating processes share data/files and need Synchronization &amp; IPC.</li>
    </ul>
    <div class='frm-box'><strong>BPSC Repeated Question Formula:</strong> Number of new child processes created by `n` sequential `fork()` calls = <strong><code>2^n - 1</code></strong> (Total processes printing = <code>2^n</code>)!</div>
  </div>{REFS_CORE}""",
    })

    # =========================================================================
    # 05. CPU Scheduling (32 topics + 12 Verified Solved Numericals)
    # =========================================================================
    f05 = os.path.join(N, "05_CPU_Scheduling")
    jobs.append({
        "out_pdf": os.path.join(f05, "01_CPU_Scheduling_Metrics_and_NonPreemptive_Algos.pdf"),
        "module_label": "05. CPU Scheduling", "pill": "05_CPU_Scheduling · Part 1/3",
        "doc_title": "01. CPU Scheduling Metrics & Non-Preemptive Algorithms",
        "subtitle": "CPU/I/O Bursts, AT/BT/CT/TAT/WT/RT Formulas, FCFS, SJF, Priority NP, HRRN & Convoy Effect",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>5.1 CPU/I/O Burst Cycle, Criteria &amp; Exact Time Formulas</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <p>Processes alternate between <strong>CPU Bursts</strong> (computing) and <strong>I/O Bursts</strong> (waiting on disk/screen). CPU scheduling runs whenever a process switches Running→Waiting, Running→Ready (interrupt), Waiting→Ready, or Terminates.</p>
    <div class='frm-box'>
      <strong>Core Exam Formulas (MEMORIZE):</strong><br>
      • <strong>Turnaround Time (TAT)</strong> = <code>Completion Time (CT) - Arrival Time (AT)</code> &nbsp;(Optimize: Minimize)<br>
      • <strong>Waiting Time (WT)</strong> = <code>TAT - Burst Time (BT)</code> &nbsp;(Optimize: Minimize)<br>
      • <strong>Response Time (RT)</strong> = <code>First CPU Allocation Time - AT</code> &nbsp;(Critical for interactive systems!)<br>
      • <strong>CPU Utilization</strong> = `(Total Busy Time / Schedule Length) × 100%` | <strong>Throughput</strong> = `Processes Completed / Total Time`
    </div>
    <table>
      <tr><th>Algorithm</th><th>Selection Rule (Non-Preemptive)</th><th>Key Strengths, Traps &amp; Complexity</th></tr>
      <tr><td><strong>FCFS</strong> {pb('IMP')}</td><td>Earliest Arrival Time (`AT`) — FIFO Queue</td><td>Simple, zero starvation; suffers severe <strong>Convoy Effect</strong> (short jobs stuck behind long CPU hog!)</td></tr>
      <tr><td><strong>SJF (SPN)</strong> {pb('IMP')}</td><td>Smallest Burst Time (`BT`) among arrived</td><td>Provably <strong>Minimum Avg Waiting Time</strong> among non-preemptive! Risk: Starvation of long jobs + BT unknown in advance (`τ(n+1) = α·tn + (1-α)·τn`).</td></tr>
      <tr><td><strong>Priority (NP)</strong></td><td>Highest Priority (check if lower # = higher!)</td><td>Supports urgent kernel/RT tasks; causes <strong>Starvation</strong> → solved by <strong>Aging</strong>!</td></tr>
      <tr><td><strong>HRRN</strong> {pb('HIGH')}</td><td>Highest Response Ratio `R = (WT + BT) / BT`</td><td>Favors short jobs while aging waiting long jobs automatically — <strong>NO starvation!</strong></td></tr>
    </table>
  </div>""",
    })

    jobs.append({
        "out_pdf": os.path.join(f05, "02_Preemptive_RR_Multilevel_and_RTOS_Scheduling.pdf"),
        "module_label": "05. CPU Scheduling", "pill": "05_CPU_Scheduling · Part 2/3",
        "doc_title": "02. Preemptive Scheduling: SRTF, Round Robin, MLQ, MLFQ & RTOS",
        "subtitle": "Time Quantum Trade-off, Starvation vs Aging, EDF/RMS Real-Time & Master Algorithm Comparison",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>5.2 Preemptive Scheduling, Round Robin &amp; Multilevel Queues</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <ul class='pts'>
      <li><strong>SRTF (Preemptive SJF) {pb('IMP')}:</strong> Always runs the process with smallest <em>remaining</em> burst time; preempts immediately if a newly arrived process has smaller remaining time. Achieves <strong>absolute minimum avg WT</strong> across ALL algorithms!</li>
      <li><strong>Preemptive Priority:</strong> Preempts current CPU holder whenever a higher-priority job arrives (`Aging` boosts priority periodically so long/low tasks avoid <strong>Starvation</strong>!).</li>
      <li><strong>Round Robin (RR) {pb('IMP')}:</strong> Designed specifically for Time-Sharing! Every Ready process gets at most <strong>Time Quantum `q`</strong> FIFO.
        <ul class='pts'>
          <li>If `q` is <strong>too large</strong> → degenerates into <strong>FCFS</strong> (slow response!).</li>
          <li>If `q` is <strong>too small</strong> → massive <strong>Context Switch overhead</strong> ruins throughput! (Rule of thumb: `80%` CPU bursts should be `&lt; q`).</li>
        </ul>
      </li>
      <li><strong>Multilevel Queue (MLQ) vs MLFQ:</strong> MLQ separates System/Interactive/Batch into rigid queues (starvation possible); <strong>Multilevel Feedback Queue (MLFQ)</strong> moves processes between queues dynamically based on CPU burst behavior (most general OS scheduler!).</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>5.3 Real-Time Scheduling (RMS &amp; EDF) &amp; Algorithm Comparison</h2> <div class='badges'>{sb('SUP')} {pb('HIGH')}</div></div>
    <ul class='pts'>
      <li><strong>Rate Monotonic Scheduling (RMS):</strong> Static fixed-priority real-time scheduler assigning highest priority to shortest period `1/Pi`. Schedulable if utilization `U ≤ n(2^(1/n) - 1)` (~69.3% for large `n`).</li>
      <li><strong>Earliest Deadline First (EDF):</strong> Dynamic-priority scheduler choosing closest deadline; achieves up to <strong>100% CPU utilization</strong> cleanly!</li>
    </ul>
    <table style='font-size:8pt'>
      <tr><th>Algorithm</th><th>Preemptive?</th><th>Starvation?</th><th>Optimal Metric / Key Exam Fact</th></tr>
      <tr><td><strong>FCFS</strong></td><td>No</td><td>No</td><td>Simple FIFO; suffers <strong>Convoy Effect</strong></td></tr>
      <tr><td><strong>SJF / SRTF</strong></td><td>No / <strong>Yes</strong></td><td>Yes (long jobs)</td><td>Optimal minimum Avg Waiting Time!</td></tr>
      <tr><td><strong>Priority (NP / P)</strong></td><td>No / Yes</td><td>Yes → Fix: <strong>Aging</strong></td><td>Urgent tasks first; indefinite blocking fixed via Aging</td></tr>
      <tr><td><strong>Round Robin (RR)</strong></td><td>Yes (Quantum `q`)</td><td>No</td><td>Best Response Time for Time-Sharing systems</td></tr>
      <tr><td><strong>HRRN / MLFQ</strong></td><td>No / Configurable</td><td>No (Aging built-in)</td><td>HRRN uses `(W+S)/S`; MLFQ adapts to CPU vs I/O bounds</td></tr>
    </table>
  </div>""",
    })

    # 12 Verified Solved CPU Scheduling Numericals PDF!
    n_blocks = [
        _num_sched_block(1, "FCFS with Non-Zero Arrival Times", "FCFS",
                         [("P1", 0, 5, 1), ("P2", 1, 3, 2), ("P3", 2, 8, 3), ("P4", 3, 6, 4)],
                         shortcut="Sort strictly by AT; tie-break by PID order."),
        _num_sched_block(2, "FCFS Demonstrating Convoy Effect + CPU Idle Gap", "FCFS",
                         [("P1", 0, 12, 1), ("P2", 2, 2, 2), ("P3", 16, 4, 3), ("P4", 18, 2, 4)],
                         trap="Between t=14 and t=16 no job has arrived → CPU stays IDLE for 2ms!"),
        _num_sched_block(3, "Non-Preemptive SJF with Equal Burst Ties", "SJF",
                         [("P1", 0, 7, 1), ("P2", 2, 4, 2), ("P3", 4, 1, 3), ("P4", 5, 4, 4)],
                         shortcut="P2 & P4 tie at BT=4; earlier AT (P2) runs first."),
        _num_sched_block(4, "Preemptive SRTF (Shortest Remaining Time First)", "SRTF",
                         [("P1", 0, 8, 1), ("P2", 1, 4, 2), ("P3", 2, 9, 3), ("P4", 3, 5, 4)],
                         trap="At t=1, P1 has 7 left > P2(4) → P1 is preempted cleanly!"),
        _num_sched_block(5, "Non-Preemptive Priority (Lower # = Higher Priority)", "PRIORITY_NP",
                         [("P1", 0, 4, 2), ("P2", 1, 3, 1), ("P3", 2, 1, 4), ("P4", 3, 5, 2)],
                         trap="P1 & P4 tie at Priority 2; non-preemptive lets P1 finish before checking P2."),
        _num_sched_block(6, "Preemptive Priority Scheduling with Equal Priority Tie", "PRIORITY_P",
                         [("P1", 0, 5, 3), ("P2", 1, 4, 1), ("P3", 2, 2, 2), ("P4", 3, 3, 1)],
                         shortcut="P2 & P4 share Priority=1 → P2 finishes before P4 (earlier AT=1 < 3)."),
        _num_sched_block(7, "Round Robin with Quantum q = 2 ms", "RR",
                         [("P1", 0, 5, 1), ("P2", 1, 4, 2), ("P3", 2, 2, 3), ("P4", 4, 1, 4)], quantum=2,
                         trap="New arrivals entering at t=2 must enter the Ready Queue BEFORE re-queueing preempted P1!"),
        _num_sched_block(8, "Round Robin Same Input with Larger Quantum q = 4 ms", "RR",
                         [("P1", 0, 5, 1), ("P2", 1, 4, 2), ("P3", 2, 2, 3), ("P4", 4, 1, 4)], quantum=4,
                         shortcut="Notice fewer context switches when q=4 vs q=2 (Response time vs Overhead trade-off)."),
        _num_sched_block(9, "Round Robin with Context Switch Overhead (CS = 1 ms)", "RR",
                         [("P1", 0, 4, 1), ("P2", 0, 3, 2), ("P3", 0, 2, 3)], quantum=2, ctx_sw=1,
                         trap="Every switch between different PIDs consumes 1 ms CS time, inflating CT & TAT!"),
        _num_sched_block(10, "HRRN (Highest Response Ratio Next)", "HRRN",
                         [("P1", 0, 3, 1), ("P2", 2, 6, 2), ("P3", 4, 4, 3), ("P4", 6, 5, 4)],
                         shortcut="At t=9, P3 R=(5+4)/4=2.25 > P4 R=(3+5)/5=1.6 → P3 runs!"),
        _num_sched_block(11, "Equal Burst Times Comparison under SRTF (AT staggered)", "SRTF",
                         [("P1", 0, 5, 1), ("P2", 2, 5, 2), ("P3", 4, 5, 3)],
                         shortcut="When all bursts equal and AT differs, SRTF never preempts → matches FCFS!"),
        _num_sched_block(12, "Priority Scheduling with CPU Idle Period", "PRIORITY_NP",
                         [("P1", 0, 3, 2), ("P2", 6, 4, 1), ("P3", 7, 2, 3)],
                         trap="CPU idles from t=3 to t=6 until P2 arrives; Utilization = 9/12 = 75%!"),
    ]
    jobs.append({
        "out_pdf": os.path.join(f05, "03_CPU_Scheduling_12_Solved_Numericals_Handbook.pdf"),
        "module_label": "05. CPU Scheduling", "pill": "05_CPU_Scheduling · Part 3/3 (12 Solved)",
        "doc_title": "03. CPU Scheduling: 12 Verified Step-by-Step Solved Numericals",
        "subtitle": "FCFS, SJF, SRTF, Priority NP/P, RR (q=2, q=4, CS=1), HRRN, Idle Gaps & Gantt Charts",
        "body_html": "".join(n_blocks) + REFS_CORE,
    })

    # =========================================================================
    # 06. Threads & Multithreading (22 topics)
    # =========================================================================
    f06 = os.path.join(N, "06_Threads_and_Multithreading")
    jobs.append({
        "out_pdf": os.path.join(f06, "01_Threads_Models_Pthreads_Pools_and_Concurrency.pdf"),
        "module_label": "06. Threads", "pill": "06_Threads_and_Multithreading · Complete",
        "doc_title": "01. Threads, Process vs Thread, Multithreading Models & Multicore",
        "subtitle": "User vs Kernel Threads, TCB, M:1/1:1/M:N/Two-Level Models, Pthreads, Pools & Concurrency vs Parallelism",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>6.1 Thread Concept, Shared vs Private Resources &amp; TCB</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <div class='def-box'><strong>Thread:</strong> A <strong>Lightweight Process (LWP)</strong> — the smallest unit of CPU execution inside a process. Multiple threads inside one process <strong>SHARE</strong> Code, Data, Heap &amp; Open Files, while each thread keeps its <strong>OWN private Stack, Registers, and Program Counter (PC)</strong> in a <strong>Thread Control Block (TCB)</strong>!</div>
    <div class='ex-box'><strong>Real-Life Example:</strong> In MS Word, one thread reads keystrokes, a second thread formats text, and a third auto-saves to disk — all sharing the same open document in RAM!</div>
    {svgs.svg_threads_and_ipc()}
    <ul class='pts'>
      <li><strong>4 Core Benefits:</strong> Responsiveness (UI never freezes), Resource Sharing (zero IPC overhead), Economy (cheaper creation/context switch than `fork()`), Scalability across multicore CPUs.</li>
      <li><strong>User-Level vs Kernel-Level Threads:</strong> User threads are managed in user space without kernel awareness (fast create/switch, NO kernel syscalls; trap: 1 blocking syscall blocks ENTIRE process!). Kernel threads are scheduled directly by the OS across multiple cores (true parallelism, slightly slower switch).</li>
      <li><strong>4 Models:</strong> Many-to-One (blocking trap), One-to-One (Linux/Win — true multicore, limit on thread count), Many-to-Many (`M` user → `N` kernel pool), Two-Level (M:N plus bound 1:1 threads).</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>6.2 Thread Libraries, Thread Pools, Safety &amp; Concurrency vs Parallelism</h2> <div class='badges'>{sb('SUP')} {pb('HIGH')}</div></div>
    <ul class='pts'>
      <li><strong>Thread Libraries &amp; Lifecycle:</strong> <strong>POSIX Pthreads</strong> (`pthread_create`, `pthread_join`, `pthread_exit`), Win32 threads, Java Threads. States: New → Runnable → Blocked → Terminated.</li>
      <li><strong>Thread Cancellation &amp; Pools:</strong> Asynchronous (immediate unsafe terminate) vs Deferred (safe check at cancellation points). <strong>Thread Pools</strong> pre-create worker threads awaiting task queue work (prevents exhaustion, faster task start).</li>
      <li><strong>Thread Safety &amp; Multicore:</strong> Thread-safe functions use mutexes/TLS so concurrent calls never corrupt shared data. <strong>Concurrency</strong> = interleaving multiple tasks on 1+ cores (making progress); <strong>Parallelism</strong> = physically executing multiple tasks simultaneously on multiple cores!</li>
    </ul>
  </div>{REFS_CORE}""",
    })

    # =========================================================================
    # 07. Interprocess Communication (21 topics)
    # =========================================================================
    f07 = os.path.join(N, "07_Interprocess_Communication")
    jobs.append({
        "out_pdf": os.path.join(f07, "01_IPC_Shared_Memory_Message_Passing_Pipes_Sockets_RPC.pdf"),
        "module_label": "07. IPC", "pill": "07_Interprocess_Communication · Complete",
        "doc_title": "01. Interprocess Communication (IPC): Models, Pipes, Sockets & RPC",
        "subtitle": "Shared Memory vs Message Passing, Direct/Indirect Mailboxes, Blocking vs Async, Signals & Client-Server",
        "body_html": f"""
  <div class='sec-card'>
    <div class='sec-hdr'><h2>7.1 Shared Memory vs Message Passing &amp; Communication Modes</h2> <div class='badges'>{sb('SYLLABUS')} {pb('IMP')}</div></div>
    <p>Cooperating processes exchange data either by sharing a mapped RAM segment (<strong>Shared Memory</strong>) or sending kernel-mediated packets (<strong>Message Passing</strong> `send(msg)` / `receive(msg)`).</p>
    <table>
      <tr><th>IPC Feature</th><th>Shared Memory Model</th><th>Message Passing Model</th></tr>
      <tr><td><strong>Speed &amp; Syscalls</strong></td><td><strong>Fastest</strong> (memory speed after initial `shmget/mmap` setup)</td><td>Slower (system call per `send`/`receive` copy)</td></tr>
      <tr><td><strong>Synchronization</strong></td><td>Developer MUST handle race conditions (mutex/semaphores)</td><td>OS Kernel handles synchronization cleanly</td></tr>
      <tr><td><strong>Best Use Case</strong></td><td>Large data exchange on same machine</td><td>Small data &amp; <strong>Distributed/Network nodes</strong></td></tr>
    </table>
    <ul class='pts'>
      <li><strong>Direct vs Indirect Communication:</strong> Direct names peer explicitly (`send(P, msg)`); Indirect uses <strong>Mailboxes / Ports</strong> (`send(A, msg)` — decoupled many-to-many!).</li>
      <li><strong>Synchronous (Blocking) vs Asynchronous (Non-Blocking):</strong> Blocking `send()` waits until received (Rendezvous when both send &amp; receive block!); Non-blocking `send()` fires and continues immediately.</li>
    </ul>
  </div>
  <div class='sec-card'>
    <div class='sec-hdr'><h2>7.2 Pipes, Message Queues, Sockets, Signals &amp; RPC</h2> <div class='badges'>{sb('SYLLABUS')} {pb('HIGH')}</div></div>
    <ul class='pts'>
      <li><strong>Ordinary vs Named Pipes (FIFO):</strong> Ordinary pipe (`ls | grep txt`) is unidirectional byte stream ONLY between related parent/child processes; <strong>Named Pipe (`mkfifo`)</strong> lives in the filesystem so unrelated processes can communicate!</li>
      <li><strong>Message Queues &amp; Signals:</strong> POSIX/SysV Message Queues store typed structured messages; <strong>Signals</strong> (`SIGINT`, `SIGKILL`, `SIGSEGV`) notify a process asynchronously of an event (`kill -9` cannot be caught!).</li>
      <li><strong>Sockets &amp; RPC (Client-Server):</strong> <strong>Socket</strong> (`IP:Port`) enables cross-machine TCP/UDP communication. <strong>Remote Procedure Call (RPC)</strong> uses Client/Server Stubs &amp; parameter marshaling to let a program invoke a function on a remote server as if local!</li>
    </ul>
  </div>{REFS_CORE}""",
    })

    results = eng.render_batch(jobs, max_workers=4)
    for out_p, pgs in results:
        print(f"Phase 1 Built: {os.path.relpath(out_p, N)} ({pgs} pgs)")


if __name__ == "__main__":
    collect_jobs()
