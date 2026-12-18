"""Generate 21 crisp Cambria-font SVG diagrams & 4 vector covers for SEIT2230 Operating System."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ds_svg_diagrams import render_svg_batch


def get_os_cover_svgs() -> list[tuple[str, int, int, str]]:
    """4 flat vector covers on #ffffff matching our Navy/Teal/Blue/Amber academic style."""
    covers = []
    # 1. Intro, Dual-Mode Kernel & CPU Process Scheduler Cover
    covers.append(("cover_os_intro_proc", 640, 445, """
  <rect width="640" height="445" fill="#ffffff"/>
  <!-- Outer User Apps Rings -->
  <rect x="46" y="72" width="144" height="72" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="3.2"/>
  <rect x="64" y="96" width="108" height="12" rx="4" fill="#0369a1"/>
  <rect x="64" y="116" width="76" height="10" rx="4" fill="#0d7377"/>

  <rect x="46" y="182" width="144" height="72" rx="10" fill="#ccfbf1" stroke="#0d7377" stroke-width="3.2"/>
  <rect x="64" y="206" width="108" height="12" rx="4" fill="#0d7377"/>
  <rect x="64" y="226" width="84" height="10" rx="4" fill="#0f294a"/>

  <rect x="46" y="292" width="144" height="72" rx="10" fill="#fef3c7" stroke="#d97706" stroke-width="3.2"/>
  <rect x="64" y="316" width="108" height="12" rx="4" fill="#d97706"/>
  <rect x="64" y="336" width="72" height="10" rx="4" fill="#0f294a"/>

  <!-- Syscall Arrows into Kernel Core -->
  <line x1="194" y1="108" x2="274" y2="188" stroke="#0369a1" stroke-width="3.2" marker-end="url(#arrB)"/>
  <line x1="194" y1="218" x2="268" y2="218" stroke="#0d7377" stroke-width="3.2" marker-end="url(#arrT)"/>
  <line x1="194" y1="328" x2="274" y2="248" stroke="#d97706" stroke-width="3.2" marker-end="url(#arr)"/>

  <!-- Central OS Kernel Gear/Chip -->
  <rect x="278" y="138" width="150" height="160" rx="18" fill="#0f294a" stroke="#0d7377" stroke-width="4"/>
  <circle cx="353" cy="218" r="46" fill="#0d7377" fill-opacity="0.35" stroke="#5eead4" stroke-width="3.5"/>
  <circle cx="353" cy="218" r="22" fill="#5eead4"/>
  <!-- Chip pins top/bottom -->
  <rect x="306" y="122" width="14" height="16" rx="3" fill="#0369a1"/>
  <rect x="346" y="122" width="14" height="16" rx="3" fill="#0369a1"/>
  <rect x="386" y="122" width="14" height="16" rx="3" fill="#0369a1"/>
  <rect x="306" y="298" width="14" height="16" rx="3" fill="#0369a1"/>
  <rect x="346" y="298" width="14" height="16" rx="3" fill="#0369a1"/>
  <rect x="386" y="298" width="14" height="16" rx="3" fill="#0369a1"/>

  <!-- Right Scheduler Gantt Timeline Card -->
  <line x1="432" y1="218" x2="462" y2="218" stroke="#0f294a" stroke-width="3.2" marker-end="url(#arr)"/>
  <rect x="466" y="100" width="130" height="236" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="3"/>
  <rect x="484" y="124" width="94" height="26" rx="5" fill="#0369a1"/>
  <rect x="484" y="164" width="64" height="26" rx="5" fill="#0d7377"/>
  <rect x="484" y="204" width="94" height="26" rx="5" fill="#d97706"/>
  <rect x="484" y="244" width="48" height="26" rx="5" fill="#15803d"/>
  <rect x="484" y="284" width="84" height="26" rx="5" fill="#0f294a"/>
"""))

    # 2. IPC Synchronization, Semaphores & Deadlock RAG Cover
    covers.append(("cover_os_ipc_deadlock", 640, 445, """
  <rect width="640" height="445" fill="#ffffff"/>
  <!-- Left Critical Section Shield -->
  <rect x="44" y="78" width="234" height="288" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="3.2"/>
  <circle cx="102" cy="144" r="32" fill="#0369a1"/>
  <circle cx="220" cy="144" r="32" fill="#0d7377"/>
  <path d="M136 144 L184 144" stroke="#0f294a" stroke-width="3.5" marker-end="url(#arr)"/>
  <!-- Gate Bar -->
  <rect x="74" y="206" width="174" height="30" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="2.8"/>
  <rect x="114" y="254" width="94" height="82" rx="10" fill="#0f294a"/>
  <circle cx="161" cy="294" r="18" fill="#5eead4"/>

  <!-- Right Resource Allocation Graph Cycle -->
  <rect x="330" y="78" width="266" height="288" rx="14" fill="#fff1f2" stroke="#c41414" stroke-width="3.2"/>
  <circle cx="404" cy="148" r="30" fill="#0f294a"/>
  <circle cx="524" cy="296" r="30" fill="#0369a1"/>
  <rect x="494" y="118" width="60" height="60" rx="8" fill="#ffffff" stroke="#0d7377" stroke-width="3.5"/>
  <circle cx="514" cy="148" r="7" fill="#0d7377"/><circle cx="536" cy="148" r="7" fill="#0d7377"/>
  <rect x="374" y="266" width="60" height="60" rx="8" fill="#ffffff" stroke="#c41414" stroke-width="3.5"/>
  <circle cx="404" cy="296" r="8" fill="#c41414"/>

  <line x1="436" y1="148" x2="488" y2="148" stroke="#c41414" stroke-width="3.2" marker-end="url(#arrR)"/>
  <line x1="524" y1="180" x2="524" y2="262" stroke="#0d7377" stroke-width="3.2" marker-end="url(#arrT)"/>
  <line x1="492" y1="296" x2="438" y2="296" stroke="#c41414" stroke-width="3.2" marker-end="url(#arrR)"/>
  <line x1="404" y1="264" x2="404" y2="182" stroke="#0369a1" stroke-width="3.2" marker-end="url(#arrB)"/>
"""))

    # 3. Memory Management, Paging TLB & Virtual Frames Cover
    covers.append(("cover_os_memory_vm", 640, 445, """
  <rect width="640" height="445" fill="#ffffff"/>
  <!-- Left Virtual Pages Stack -->
  <rect x="48" y="76" width="144" height="292" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="3.2"/>
  <rect x="68" y="102" width="104" height="44" rx="6" fill="#0369a1"/>
  <rect x="68" y="160" width="104" height="44" rx="6" fill="#0d7377"/>
  <rect x="68" y="218" width="104" height="44" rx="6" fill="#d97706"/>
  <rect x="68" y="276" width="104" height="44" rx="6" fill="#64748b"/>

  <!-- Middle MMU + TLB Mapping Chip -->
  <rect x="248" y="148" width="142" height="148" rx="14" fill="#0f294a" stroke="#0d7377" stroke-width="3.5"/>
  <rect x="270" y="174" width="98" height="22" rx="4" fill="#5eead4"/>
  <rect x="270" y="208" width="98" height="22" rx="4" fill="#7dd3fc"/>
  <rect x="270" y="242" width="98" height="22" rx="4" fill="#fde68a"/>
  <line x1="194" y1="124" x2="244" y2="184" stroke="#0369a1" stroke-width="3" marker-end="url(#arrB)"/>
  <line x1="194" y1="182" x2="244" y2="218" stroke="#0d7377" stroke-width="3" marker-end="url(#arrT)"/>
  <line x1="194" y1="240" x2="244" y2="252" stroke="#d97706" stroke-width="3" marker-end="url(#arr)"/>

  <!-- Right Physical RAM Frames -->
  <rect x="448" y="76" width="144" height="292" rx="12" fill="#ecfdf5" stroke="#15803d" stroke-width="3.2"/>
  <rect x="468" y="102" width="104" height="44" rx="6" fill="#d97706"/>
  <rect x="468" y="160" width="104" height="44" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>
  <rect x="468" y="218" width="104" height="44" rx="6" fill="#0369a1"/>
  <rect x="468" y="276" width="104" height="44" rx="6" fill="#0d7377"/>

  <line x1="392" y1="184" x2="444" y2="238" stroke="#0369a1" stroke-width="3" marker-end="url(#arrB)"/>
  <line x1="392" y1="218" x2="444" y2="296" stroke="#0d7377" stroke-width="3" marker-end="url(#arrT)"/>
  <line x1="392" y1="252" x2="444" y2="124" stroke="#d97706" stroke-width="3" marker-end="url(#arr)"/>
"""))

    # 4. File System Tree, Linux Terminal & Disk RAID Platter Cover
    covers.append(("cover_os_file_disk", 640, 445, """
  <rect width="640" height="445" fill="#ffffff"/>
  <!-- Left Directory Tree -->
  <rect x="46" y="74" width="248" height="296" rx="14" fill="#f8fafc" stroke="#0f294a" stroke-width="3.2"/>
  <rect x="134" y="100" width="72" height="36" rx="6" fill="#0f294a"/>
  <line x1="170" y1="136" x2="108" y2="188" stroke="#0369a1" stroke-width="3"/>
  <line x1="170" y1="136" x2="232" y2="188" stroke="#0d7377" stroke-width="3"/>
  <rect x="74" y="188" width="68" height="32" rx="6" fill="#0369a1"/>
  <rect x="198" y="188" width="68" height="32" rx="6" fill="#0d7377"/>
  <line x1="108" y1="220" x2="86" y2="274" stroke="#0369a1" stroke-width="2.5"/>
  <line x1="108" y1="220" x2="132" y2="274" stroke="#0369a1" stroke-width="2.5"/>
  <rect x="64" y="274" width="42" height="44" rx="5" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.2"/>
  <rect x="114" y="274" width="42" height="44" rx="5" fill="#ccfbf1" stroke="#0d7377" stroke-width="2.2"/>
  <rect x="200" y="274" width="64" height="44" rx="5" fill="#fef3c7" stroke="#d97706" stroke-width="2.2"/>

  <!-- Right Magnetic Disk Platter + Arm -->
  <circle cx="468" cy="222" r="122" fill="#e0f2fe" stroke="#0f294a" stroke-width="3.5"/>
  <circle cx="468" cy="222" r="88" fill="none" stroke="#0369a1" stroke-width="2.5" stroke-dasharray="10,6"/>
  <circle cx="468" cy="222" r="56" fill="none" stroke="#0d7377" stroke-width="2.5"/>
  <circle cx="468" cy="222" r="24" fill="#0f294a"/>
  <circle cx="468" cy="222" r="9" fill="#5eead4"/>
  <!-- Actuator Arm -->
  <line x1="578" y1="342" x2="488" y2="242" stroke="#d97706" stroke-width="8" stroke-linecap="round"/>
  <circle cx="578" cy="342" r="16" fill="#0f294a"/>
  <polygon points="484,234 500,240 490,252" fill="#c41414"/>
"""))
    return covers


def get_os_svg_specs() -> list[tuple[str, int, int, str]]:
    svgs = []

    # 1. Dual Mode (User vs Kernel) & System Call Trap
    svgs.append(("os_m1_dual_mode", 1080, 355, """
  <rect x="20" y="14" width="620" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="330" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Dual-Mode OS Protection: User Mode (Bit = 1) vs Kernel Mode (Bit = 0)</text>
  <rect x="44" y="62" width="572" height="92" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="70" y="90" font-size="16" font-weight="bold" fill="#0369a1">USER MODE (Mode Bit = 1) — Restricted Apps</text>
  <text x="70" y="116" font-size="14" fill="#0f294a">Chrome, VS Code, C Programs • No direct disk or RAM pointer access!</text>
  <text x="70" y="138" font-size="13" fill="#0369a1">Calls open() / read() → triggers software TRAP interrupt ↓</text>

  <rect x="44" y="206" width="572" height="114" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="70" y="234" font-size="16" font-weight="bold" fill="#15803d">KERNEL MODE (Mode Bit = 0) — Full Hardware Privilege</text>
  <text x="70" y="260" font-size="14" fill="#0f294a">Executes privileged CPU instructions, configures Page Tables &amp; I/O drivers</text>
  <text x="70" y="284" font-size="13" font-weight="bold" fill="#c41414">Restores Mode Bit = 1 right before returning safely to User Program ↑</text>

  <line x1="210" y1="154" x2="210" y2="202" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
  <text x="220" y="184" font-size="13" font-weight="bold" fill="#c41414">System Call Trap (Bit=0)</text>
  <line x1="470" y1="206" x2="470" y2="158" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  <text x="480" y="184" font-size="13" font-weight="bold" fill="#15803d">Return (Bit=1)</text>

  <rect x="660" y="14" width="400" height="326" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="860" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">Virtualization Architecture (Hypervisors)</text>
  <rect x="688" y="64" width="160" height="68" rx="8" fill="#0369a1"/><text x="768" y="94" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Guest VM 1 (Ubuntu)</text><text x="768" y="116" text-anchor="middle" font-size="12" fill="#e0f2fe">Apps + Guest Kernel</text>
  <rect x="872" y="64" width="160" height="68" rx="8" fill="#0d7377"/><text x="952" y="94" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Guest VM 2 (Win 11)</text><text x="952" y="116" text-anchor="middle" font-size="12" fill="#ccfbf1">Apps + Guest Kernel</text>
  <rect x="688" y="148" width="344" height="58" rx="8" fill="#0f294a"/><text x="860" y="176" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Hypervisor / VMM (Type 1 vs Type 2)</text><text x="860" y="196" text-anchor="middle" font-size="12" fill="#5eead4">VMware ESXi / KVM (Bare-Metal) vs VirtualBox (Hosted)</text>
  <rect x="688" y="224" width="344" height="50" rx="8" fill="#ffffff" stroke="#0f294a"/><text x="860" y="255" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">Physical Hardware (CPU, RAM, NIC, Disk)</text>
  <text x="860" y="308" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Isolates multiple VMs safely on 1 server!</text>
"""))

    # 2. OS Architecture Models (Monolithic vs Layered vs Microkernel)
    svgs.append(("os_m1_services_arch", 1080, 355, """
  <rect x="20" y="14" width="330" height="326" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="185" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">1. Monolithic Kernel (Linux)</text>
  <rect x="46" y="68" width="278" height="60" rx="8" fill="#fff" stroke="#0369a1"/><text x="185" y="103" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">User Space (Shell, Apps)</text>
  <rect x="46" y="146" width="278" height="118" rx="8" fill="#0f294a"/><text x="185" y="182" text-anchor="middle" font-size="14" font-weight="bold" fill="#5eead4">All Kernel Services Inside 1 Space</text><text x="185" y="208" text-anchor="middle" font-size="13" fill="#fff">CPU Sched + VFS + Drivers + IPC</text><text x="185" y="234" text-anchor="middle" font-size="12" fill="#fde68a">Ultra fast calls; driver bug can crash all</text>
  <rect x="46" y="276" width="278" height="44" rx="6" fill="#0369a1"/><text x="185" y="304" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Physical Hardware</text>

  <rect x="374" y="14" width="332" height="326" rx="12" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">2. Layered &amp; Hybrid OS (Windows/macOS)</text>
  <rect x="406" y="68" width="268" height="44" rx="8" fill="#fff" stroke="#0d7377"/><text x="540" y="96" text-anchor="middle" font-size="14" font-weight="bold" fill="#0d7377">Layer N: User Interface &amp; Apps</text>
  <rect x="406" y="124" width="268" height="44" rx="8" fill="#fff" stroke="#0d7377"/><text x="540" y="152" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">Layer 2: File &amp; Memory Managers</text>
  <rect x="406" y="180" width="268" height="44" rx="8" fill="#fff" stroke="#0d7377"/><text x="540" y="208" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">Layer 1: Process Scheduler &amp; HAL</text>
  <rect x="406" y="236" width="268" height="44" rx="8" fill="#0d7377"/><text x="540" y="264" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Layer 0: Hardware</text>
  <text x="540" y="308" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Layer i uses ONLY Layer (i-1) services!</text>

  <rect x="730" y="14" width="330" height="326" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="895" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">3. Microkernel (Minix / QNX)</text>
  <rect x="752" y="68" width="90" height="58" rx="6" fill="#fff" stroke="#15803d"/><text x="797" y="102" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f294a">File Srv</text>
  <rect x="850" y="68" width="90" height="58" rx="6" fill="#fff" stroke="#15803d"/><text x="895" y="102" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f294a">Drivers</text>
  <rect x="948" y="68" width="90" height="58" rx="6" fill="#fff" stroke="#15803d"/><text x="993" y="102" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f294a">Net Srv</text>
  <line x1="895" y1="126" x2="895" y2="162" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  <rect x="752" y="166" width="286" height="94" rx="8" fill="#0f294a"/><text x="895" y="198" text-anchor="middle" font-size="15" font-weight="bold" fill="#6ee7b7">Tiny Kernel (IPC + Sched Only)</text><text x="895" y="224" text-anchor="middle" font-size="13" fill="#fff">Message Passing bridges User Servers</text><text x="895" y="246" text-anchor="middle" font-size="12" fill="#fde68a">Ultra-reliable! Driver crash != OS crash</text>
  <rect x="752" y="276" width="286" height="44" rx="6" fill="#15803d"/><text x="895" y="304" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Physical Hardware</text>
"""))

    # 3. Process 5-State Transition Diagram & PCB Anatomy
    svgs.append(("os_m2_process_states", 1080, 360, """
  <rect x="20" y="14" width="690" height="332" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="365" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">5-State Process Lifecycle &amp; State Transition Diagram</text>
  <g text-anchor="middle" font-weight="bold" font-size="14">
    <ellipse cx="95" cy="146" rx="52" ry="26" fill="#0369a1"/><text x="95" y="151" fill="#fff">New</text>
    <line x1="147" y1="146" x2="195" y2="146" stroke="#0f294a" stroke-width="2.2" marker-end="url(#arr)"/>
    <text x="171" y="134" font-size="11" fill="#0369a1">Admit</text>

    <ellipse cx="265" cy="146" rx="64" ry="28" fill="#ccfbf1" stroke="#0d7377" stroke-width="2.2"/><text x="265" y="151" fill="#0d7377">Ready</text>
    <line x1="329" y1="136" x2="405" y2="136" stroke="#15803d" stroke-width="2.4" marker-end="url(#arrG)"/>
    <text x="367" y="124" font-size="11" fill="#15803d">Dispatch</text>

    <line x1="405" y1="158" x2="329" y2="158" stroke="#b45309" stroke-width="2.2" marker-end="url(#arr)"/>
    <text x="367" y="176" font-size="11" fill="#b45309">Interrupt</text>

    <ellipse cx="475" cy="146" rx="66" ry="28" fill="#15803d"/><text x="475" y="151" fill="#fff">Running</text>
    <line x1="541" y1="146" x2="585" y2="146" stroke="#c41414" stroke-width="2.2" marker-end="url(#arrR)"/>
    <text x="563" y="134" font-size="11" fill="#c41414">Exit</text>

    <ellipse cx="645" cy="146" rx="52" ry="26" fill="#c41414"/><text x="645" y="151" fill="#fff">Terminated</text>

    <line x1="475" y1="174" x2="415" y2="262" stroke="#c41414" stroke-width="2.2" marker-end="url(#arrR)"/>
    <text x="485" y="226" font-size="12" fill="#c41414">I/O or Event Wait</text>

    <ellipse cx="365" cy="288" rx="82" ry="28" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><text x="365" y="293" fill="#b45309">Waiting / Blocked</text>
    <line x1="285" y1="274" x2="265" y2="176" stroke="#0d7377" stroke-width="2.2" marker-end="url(#arrT)"/>
    <text x="218" y="232" font-size="12" fill="#0d7377">I/O Complete</text>
  </g>

  <rect x="730" y="14" width="330" height="332" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="895" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">Process Control Block (PCB)</text>
  <g font-size="13" font-weight="bold">
    <rect x="760" y="62" width="270" height="34" rx="6" fill="#0f294a"/><text x="895" y="84" text-anchor="middle" fill="#fde68a">Process State &amp; Unique PID</text>
    <rect x="760" y="104" width="270" height="34" rx="6" fill="#fff" stroke="#0369a1"/><text x="895" y="126" text-anchor="middle" fill="#0369a1">Program Counter (PC = Next Inst)</text>
    <rect x="760" y="146" width="270" height="34" rx="6" fill="#fff" stroke="#0369a1"/><text x="895" y="168" text-anchor="middle" fill="#0f294a">CPU Registers (Saved on Context Switch)</text>
    <rect x="760" y="188" width="270" height="34" rx="6" fill="#ccfbf1" stroke="#0d7377"/><text x="895" y="210" text-anchor="middle" fill="#0d7377">Scheduling Info (Priority, Queues)</text>
    <rect x="760" y="230" width="270" height="34" rx="6" fill="#fff" stroke="#0d7377"/><text x="895" y="252" text-anchor="middle" fill="#0f294a">Memory Limits (Page / Seg Table)</text>
    <rect x="760" y="272" width="270" height="34" rx="6" fill="#fee2e2" stroke="#c41414"/><text x="895" y="294" text-anchor="middle" fill="#c41414">I/O Status, Open Files &amp; Accounting</text>
  </g>
"""))

    # 4. CPU Schedulers Queue + Verified Gantt Charts Comparison
    svgs.append(("os_m2_schedulers_gantt", 1080, 360, """
  <rect x="20" y="14" width="470" height="332" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="255" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0f294a">Three OS Schedulers &amp; Degree of Multiprogramming</text>
  <rect x="44" y="64" width="422" height="78" rx="8" fill="#e0f2fe" stroke="#0369a1"/>
  <text x="60" y="90" font-size="15" font-weight="bold" fill="#0369a1">1. Long-Term (Job Scheduler): Disk → RAM</text>
  <text x="60" y="114" font-size="13" fill="#0f294a">Controls Degree of Multiprogramming (mix of I/O + CPU bound)</text>
  <rect x="44" y="156" width="422" height="78" rx="8" fill="#fef3c7" stroke="#b45309"/>
  <text x="60" y="182" font-size="15" font-weight="bold" fill="#b45309">2. Medium-Term Scheduler: Swapping Out / In</text>
  <text x="60" y="206" font-size="13" fill="#0f294a">Suspends idle jobs to disk cleanly when RAM gets overloaded!</text>
  <rect x="44" y="248" width="422" height="80" rx="8" fill="#dcfce7" stroke="#15803d"/>
  <text x="60" y="274" font-size="15" font-weight="bold" fill="#15803d">3. Short-Term (CPU Scheduler): Ready → CPU</text>
  <text x="60" y="298" font-size="13" fill="#0f294a">Runs in milliseconds! Invokes Dispatcher for fast Context Switch.</text>

  <rect x="510" y="14" width="550" height="332" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="785" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">Verified Gantt Trace: P1(0,5), P2(1,3), P3(2,8), P4(3,2)</text>
  <!-- FCFS -->
  <text x="530" y="78" font-size="14" font-weight="bold" fill="#0f294a">FCFS (Avg WT = 5.75 ms) — Convoy Delay on P4!</text>
  <rect x="530" y="88" width="120" height="34" fill="#0369a1"/><text x="590" y="110" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P1 (0-5)</text>
  <rect x="652" y="88" width="80" height="34" fill="#0d7377"/><text x="692" y="110" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P2 (5-8)</text>
  <rect x="734" y="88" width="180" height="34" fill="#b45309"/><text x="824" y="110" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P3 (8-16)</text>
  <rect x="916" y="88" width="60" height="34" fill="#c41414"/><text x="946" y="110" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">P4 (18)</text>

  <!-- SJF -->
  <text x="530" y="156" font-size="14" font-weight="bold" fill="#15803d">Non-Preemptive SJF (Minimum Avg WT = 4.00 ms!)</text>
  <rect x="530" y="166" width="120" height="34" fill="#0369a1"/><text x="590" y="188" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P1 (0-5)</text>
  <rect x="652" y="166" width="60" height="34" fill="#15803d"/><text x="682" y="188" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">P4 (7)</text>
  <rect x="714" y="166" width="80" height="34" fill="#0d7377"/><text x="754" y="188" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P2 (7-10)</text>
  <rect x="796" y="166" width="180" height="34" fill="#b45309"/><text x="886" y="188" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P3 (10-18)</text>

  <!-- RR -->
  <text x="530" y="234" font-size="14" font-weight="bold" fill="#0369a1">Round Robin (q = 2 ms, Avg WT = 7.25 ms, Fast Response!)</text>
  <rect x="530" y="244" width="62" height="34" fill="#0369a1"/><text x="561" y="266" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">P1(2)</text>
  <rect x="594" y="244" width="62" height="34" fill="#0d7377"/><text x="625" y="266" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">P2(2)</text>
  <rect x="658" y="244" width="62" height="34" fill="#b45309"/><text x="689" y="266" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">P3(2)</text>
  <rect x="722" y="244" width="62" height="34" fill="#0369a1"/><text x="753" y="266" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">P1(2)</text>
  <rect x="786" y="244" width="62" height="34" fill="#15803d"/><text x="817" y="266" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">P4(2)</text>
  <rect x="850" y="244" width="126" height="34" fill="#0f294a"/><text x="913" y="266" text-anchor="middle" font-size="12" font-weight="bold" fill="#fde68a">P2, P3, P1, P3...</text>
  <text x="785" y="318" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">SJF minimizes Avg WT; Round Robin optimizes Interactive Response Time!</text>
"""))

    # 5. Multithreading & User-to-Kernel Models
    svgs.append(("os_m2_multithreading", 1080, 355, """
  <rect x="20" y="14" width="470" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="255" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">Single- vs Multithreaded Process Memory</text>
  <rect x="44" y="64" width="422" height="92" rx="8" fill="#0f294a"/><text x="255" y="92" text-anchor="middle" font-size="15" font-weight="bold" fill="#5eead4">SHARED Across All Threads of Same Process</text><text x="255" y="120" text-anchor="middle" font-size="14" fill="#fff">Code Segment  •  Global Data  •  Heap  •  Open Files</text>
  <rect x="44" y="176" width="130" height="142" rx="8" fill="#fff" stroke="#0369a1" stroke-width="1.8"/><text x="109" y="206" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Thread 1</text><text x="109" y="238" text-anchor="middle" font-size="13" fill="#0f294a">Private PC</text><text x="109" y="262" text-anchor="middle" font-size="13" fill="#0f294a">Registers</text><text x="109" y="286" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Own Stack</text>
  <rect x="190" y="176" width="130" height="142" rx="8" fill="#fff" stroke="#0d7377" stroke-width="1.8"/><text x="255" y="206" text-anchor="middle" font-size="14" font-weight="bold" fill="#0d7377">Thread 2</text><text x="255" y="238" text-anchor="middle" font-size="13" fill="#0f294a">Private PC</text><text x="255" y="262" text-anchor="middle" font-size="13" fill="#0f294a">Registers</text><text x="255" y="286" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Own Stack</text>
  <rect x="336" y="176" width="130" height="142" rx="8" fill="#fff" stroke="#15803d" stroke-width="1.8"/><text x="401" y="206" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Thread 3</text><text x="401" y="238" text-anchor="middle" font-size="13" fill="#0f294a">Private PC</text><text x="401" y="262" text-anchor="middle" font-size="13" fill="#0f294a">Registers</text><text x="401" y="286" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Own Stack</text>

  <rect x="510" y="14" width="550" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="785" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">Three Multithreading Mapping Models (User ↔ Kernel)</text>
  <rect x="530" y="66" width="160" height="252" rx="8" fill="#fff" stroke="#0369a1"/><text x="610" y="94" text-anchor="middle" font-size="14" font-weight="bold" fill="#0369a1">Many-to-One</text><circle cx="570" cy="140" r="14" fill="#0369a1"/><circle cx="610" cy="140" r="14" fill="#0369a1"/><circle cx="650" cy="140" r="14" fill="#0369a1"/><rect x="595" y="210" width="30" height="24" fill="#0f294a"/><line x1="570" y1="154" x2="606" y2="210" stroke="#0369a1" stroke-width="2"/><line x1="610" y1="154" x2="610" y2="210" stroke="#0369a1" stroke-width="2"/><line x1="650" y1="154" x2="614" y2="210" stroke="#0369a1" stroke-width="2"/><text x="610" y="274" text-anchor="middle" font-size="12" fill="#c41414">1 blocks → all block!</text><text x="610" y="296" text-anchor="middle" font-size="12" fill="#334155">No multi-core parallel</text>

  <rect x="705" y="66" width="160" height="252" rx="8" fill="#fff" stroke="#15803d"/><text x="785" y="94" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">One-to-One</text><circle cx="745" cy="140" r="14" fill="#15803d"/><circle cx="785" cy="140" r="14" fill="#15803d"/><circle cx="825" cy="140" r="14" fill="#15803d"/><rect x="730" y="210" width="30" height="24" fill="#0f294a"/><rect x="770" y="210" width="30" height="24" fill="#0f294a"/><rect x="810" y="210" width="30" height="24" fill="#0f294a"/><line x1="745" y1="154" x2="745" y2="210" stroke="#15803d" stroke-width="2"/><line x1="785" y1="154" x2="785" y2="210" stroke="#15803d" stroke-width="2"/><line x1="825" y1="154" x2="825" y2="210" stroke="#15803d" stroke-width="2"/><text x="785" y="274" text-anchor="middle" font-size="12" fill="#15803d">True Parallelism!</text><text x="785" y="296" text-anchor="middle" font-size="12" fill="#334155">Linux &amp; Windows</text>

  <rect x="880" y="66" width="160" height="252" rx="8" fill="#fff" stroke="#b45309"/><text x="960" y="94" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">Many-to-Many</text><circle cx="915" cy="140" r="13" fill="#b45309"/><circle cx="945" cy="140" r="13" fill="#b45309"/><circle cx="975" cy="140" r="13" fill="#b45309"/><circle cx="1005" cy="140" r="13" fill="#b45309"/><rect x="920" y="210" width="28" height="24" fill="#0f294a"/><rect x="975" y="210" width="28" height="24" fill="#0f294a"/><line x1="915" y1="153" x2="934" y2="210" stroke="#b45309" stroke-width="2"/><line x1="945" y1="153" x2="985" y2="210" stroke="#b45309" stroke-width="2"/><line x1="975" y1="153" x2="936" y2="210" stroke="#b45309" stroke-width="2"/><line x1="1005" y1="153" x2="989" y2="210" stroke="#b45309" stroke-width="2"/><text x="960" y="274" text-anchor="middle" font-size="12" fill="#b45309">Flexible Pool</text><text x="960" y="296" text-anchor="middle" font-size="12" fill="#334155">Go / Solaris M:N</text>
"""))

    # 6. Race Condition & Critical Section Structure
    svgs.append(("os_m3_critical_sec", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#fff1f2" stroke="#c41414" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#c41414">Race Condition on Shared Variable (count = 5)</text>
  <rect x="44" y="64" width="462" height="196" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
  <rect x="44" y="64" width="462" height="34" rx="6" fill="#0f294a"/><text x="110" y="86" font-size="14" font-weight="bold" fill="#fde68a">Step</text><text x="255" y="86" font-size="14" font-weight="bold" fill="#5eead4">Producer (count++)</text><text x="415" y="86" font-size="14" font-weight="bold" fill="#7dd3fc">Consumer (count--)</text>
  <text x="95" y="122" font-size="13">t1</text><text x="210" y="122" font-size="13" fill="#0369a1">reg1 = count (reads 5)</text>
  <text x="95" y="148" font-size="13">t2</text><text x="210" y="148" font-size="13" fill="#0369a1">reg1 = reg1 + 1 (6)</text>
  <text x="95" y="176" font-size="13" fill="#c41414" font-weight="bold">t3</text><text x="345" y="176" font-size="13" fill="#b45309">Context Switch! reg2 = 5, reg2-- = 4</text>
  <text x="95" y="204" font-size="13">t4</text><text x="210" y="204" font-size="13">count = reg1 (6)</text>
  <text x="95" y="232" font-size="13" fill="#c41414" font-weight="bold">t5</text><text x="345" y="232" font-size="13" fill="#c41414" font-weight="bold">count = reg2 (4) ← Overwrites 6!</text>
  <text x="275" y="302" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Result depends on execution interleaving (Should be 5, got 4!)</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="805" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Critical Section 4-Part Solution &amp; 3 Criteria</text>
  <rect x="576" y="64" width="458" height="44" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="805" y="92" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">1. Entry Section (Request Permission / Lock)</text>
  <rect x="576" y="116" width="458" height="54" rx="8" fill="#fee2e2" stroke="#c41414" stroke-width="2"/><text x="805" y="140" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">2. CRITICAL SECTION (Only 1 Process Inside!)</text><text x="805" y="160" text-anchor="middle" font-size="12" fill="#0f294a">Safely modifies shared count / buffer / file</text>
  <rect x="576" y="178" width="458" height="44" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="805" y="206" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">3. Exit Section (Release Lock / Signal)</text>
  <rect x="576" y="234" width="458" height="88" rx="8" fill="#0f294a"/>
  <text x="805" y="260" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">Three Mandatory Correctness Requirements:</text>
  <text x="805" y="284" text-anchor="middle" font-size="13" fill="#fff">1. Mutual Exclusion  •  2. Progress (No deadlock)  •  3. Bounded Waiting</text>
  <text x="805" y="306" text-anchor="middle" font-size="12" fill="#5eead4">Hardware TSL / Peterson's satisfies all 3 cleanly!</text>
"""))

    # 7. Semaphores vs Monitors (Condition Variables)
    svgs.append(("os_m3_sem_monitor", 1080, 355, """
  <rect x="20" y="14" width="500" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="270" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Semaphores: wait(S) / P &amp; signal(S) / V</text>
  <rect x="44" y="64" width="452" height="114" rx="8" fill="#0f294a"/>
  <text x="270" y="92" text-anchor="middle" font-size="15" font-weight="bold" fill="#5eead4">wait(S):  S--;  if (S &lt; 0) → sleep() in Wait Queue</text>
  <text x="270" y="122" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">signal(S):  S++;  if (S &lt;= 0) → wakeup(1 waiting PCB)</text>
  <text x="270" y="152" text-anchor="middle" font-size="13" fill="#e2e8f0">Zero CPU-wasting spinlock! Uses OS kernel Sleep &amp; Wakeup queues.</text>
  <rect x="44" y="196" width="218" height="124" rx="8" fill="#ccfbf1" stroke="#0d7377"/><text x="153" y="226" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">Binary Semaphore</text><text x="153" y="254" text-anchor="middle" font-size="13" fill="#0f294a">Value strictly 0 or 1</text><text x="153" y="280" text-anchor="middle" font-size="13" font-weight="bold" fill="#0369a1">Mutual Exclusion (Mutex)</text>
  <rect x="278" y="196" width="218" height="124" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="387" y="226" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">Counting Semaphore</text><text x="387" y="254" text-anchor="middle" font-size="13" fill="#0f294a">Init = N identical printers</text><text x="387" y="280" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Producer–Consumer sync</text>

  <rect x="540" y="14" width="520" height="326" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="800" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#15803d">High-Level Monitor ADT + Condition Variables</text>
  <rect x="568" y="64" width="464" height="256" rx="10" fill="#ffffff" stroke="#0f294a" stroke-width="2"/>
  <rect x="588" y="80" width="160" height="44" rx="6" fill="#0369a1"/><text x="668" y="108" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Entry Queue (Waiters)</text>
  <line x1="748" y1="102" x2="796" y2="102" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  <rect x="800" y="80" width="210" height="72" rx="8" fill="#0f294a"/><text x="905" y="108" text-anchor="middle" font-size="14" font-weight="bold" fill="#6ee7b7">ONLY 1 Active Thread</text><text x="905" y="132" text-anchor="middle" font-size="13" fill="#fff">Inside Monitor Procedures</text>
  <rect x="588" y="170" width="422" height="76" rx="8" fill="#fef3c7" stroke="#b45309"/>
  <text x="799" y="198" text-anchor="middle" font-size="14" font-weight="bold" fill="#b45309">Condition Queues: full.wait()  &amp;  empty.signal()</text>
  <text x="799" y="224" text-anchor="middle" font-size="13" fill="#0f294a">Compiler automatically enforces mutual exclusion — prevents human lock bugs!</text>
  <text x="800" y="286" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">Java 'synchronized' &amp; Python 'threading.Condition' follow Monitor model!</text>
"""))

    # 8. Dining Philosophers & Readers-Writers IPC Problems
    svgs.append(("os_m3_dining_rw", 1080, 355, """
  <rect x="20" y="14" width="510" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="275" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Dining Philosophers Problem (Deadlock via Chopsticks)</text>
  <circle cx="265" cy="186" r="88" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>
  <text x="265" y="182" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">5 Bowl Table</text>
  <text x="265" y="204" text-anchor="middle" font-size="13" fill="#0f294a">Needs Left + Right Stick</text>
  <circle cx="265" cy="78" r="22" fill="#0369a1"/><text x="265" y="84" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P0</text>
  <circle cx="372" cy="148" r="22" fill="#0d7377"/><text x="372" y="154" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P1</text>
  <circle cx="332" cy="264" r="22" fill="#15803d"/><text x="332" y="270" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P2</text>
  <circle cx="198" cy="264" r="22" fill="#c41414"/><text x="198" y="270" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P3</text>
  <circle cx="158" cy="148" r="22" fill="#6d28d9"/><text x="158" y="154" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P4</text>
  <text x="275" y="318" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Fix: Allow max 4 seated OR Odd picks Left first, Even picks Right first!</text>

  <rect x="550" y="14" width="510" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="805" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Readers–Writers Problem Rules</text>
  <rect x="580" y="68" width="450" height="84" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>
  <text x="805" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Multiple Concurrent READERS Allowed Together!</text>
  <text x="805" y="124" text-anchor="middle" font-size="13" fill="#0f294a">First reader locks 'rw_mutex'; last reader unlocks 'rw_mutex' (using read_count)</text>
  <rect x="580" y="168" width="450" height="84" rx="8" fill="#fee2e2" stroke="#c41414" stroke-width="1.8"/>
  <text x="805" y="196" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">WRITER Requires Strict Exclusive Access!</text>
  <text x="805" y="224" text-anchor="middle" font-size="13" fill="#0f294a">Zero other readers AND zero other writers allowed during write</text>
  <rect x="580" y="266" width="450" height="52" rx="8" fill="#0f294a"/>
  <text x="805" y="298" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">Watch Starvation: Reader-preference starves Writers (fix via Fair Queue)!</text>
"""))

    # 9. Deadlock Coffman Conditions & Resource Allocation Graph (RAG)
    svgs.append(("os_m4_deadlock_rag", 1080, 355, """
  <rect x="20" y="14" width="470" height="326" rx="12" fill="#fff1f2" stroke="#c41414" stroke-width="2"/>
  <text x="255" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#c41414">4 Necessary Coffman Deadlock Conditions</text>
  <rect x="44" y="66" width="422" height="54" rx="8" fill="#fff" stroke="#c41414"/><text x="64" y="98" font-size="14" font-weight="bold" fill="#c41414">1. Mutual Exclusion:</text><text x="220" y="98" font-size="14" fill="#0f294a">Non-shareable resource (Printer)</text>
  <rect x="44" y="130" width="422" height="54" rx="8" fill="#fff" stroke="#b45309"/><text x="64" y="162" font-size="14" font-weight="bold" fill="#b45309">2. Hold &amp; Wait:</text><text x="220" y="162" font-size="14" fill="#0f294a">Hold R1 while requesting R2</text>
  <rect x="44" y="194" width="422" height="54" rx="8" fill="#fff" stroke="#0369a1"/><text x="64" y="226" font-size="14" font-weight="bold" fill="#0369a1">3. No Preemption:</text><text x="220" y="226" font-size="14" fill="#0f294a">Cannot forcibly seize held R1</text>
  <rect x="44" y="258" width="422" height="54" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="64" y="290" font-size="14" font-weight="bold" fill="#c41414">4. Circular Wait:</text><text x="220" y="290" font-size="14" fill="#0f294a">Closed chain P1 → P2 → P1</text>

  <rect x="510" y="14" width="550" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="785" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Resource Allocation Graph (RAG): Cycle Analysis</text>
  <g font-weight="bold" text-anchor="middle" font-size="14">
    <circle cx="645" cy="175" r="28" fill="#0f294a"/><text x="645" y="180" fill="#fff">P1</text>
    <circle cx="925" cy="175" r="28" fill="#0369a1"/><text x="925" y="180" fill="#fff">P2</text>
    <rect x="755" y="72" width="60" height="52" rx="6" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/><circle cx="785" cy="98" r="7" fill="#0d7377"/><text x="785" y="64" fill="#0d7377">R1</text>
    <rect x="755" y="224" width="60" height="52" rx="6" fill="#fee2e2" stroke="#c41414" stroke-width="2"/><circle cx="785" cy="250" r="7" fill="#c41414"/><text x="785" y="294" fill="#c41414">R2</text>
    <line x1="665" y1="154" x2="754" y2="108" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
    <line x1="815" y1="108" x2="904" y2="154" stroke="#0d7377" stroke-width="2.5" marker-end="url(#arrT)"/>
    <line x1="904" y1="196" x2="815" y2="242" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
    <line x1="754" y1="242" x2="665" y2="196" stroke="#0d7377" stroke-width="2.5" marker-end="url(#arrT)"/>
    <text x="688" y="114" font-size="12" fill="#c41414">Requests</text><text x="880" y="114" font-size="12" fill="#0d7377">Assigned</text>
  </g>
  <text x="785" y="322" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">1 Instance/Resource + Cycle = GUARANTEED DEADLOCK! (&gt;1 instance = May NOT!)</text>
"""))

    # 10. Banker's Algorithm Verified Trace
    svgs.append(("os_m4_bankers_safe", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Banker's Algorithm Worked Trace (3 Resources: A=10, B=5, C=7 | Avail = [3, 3, 2])</text>
  <g font-size="14" text-anchor="middle">
    <rect x="44" y="64" width="460" height="34" rx="6" fill="#0f294a"/>
    <text x="86" y="86" font-weight="bold" fill="#fde68a">Proc</text><text x="176" y="86" font-weight="bold" fill="#fff">Alloc</text><text x="276" y="86" font-weight="bold" fill="#fff">Max</text><text x="396" y="86" font-weight="bold" fill="#5eead4">Need = Max−Alloc</text>
    <rect x="44" y="100" width="460" height="34" fill="#fff" stroke="#cbd5e1"/><text x="86" y="122" font-weight="bold">P0</text><text x="176" y="122">0 1 0</text><text x="276" y="122">7 5 3</text><text x="396" y="122" fill="#c41414" font-weight="bold">7 4 3 (Wait)</text>
    <rect x="44" y="134" width="460" height="34" fill="#dcfce7" stroke="#15803d"/><text x="86" y="156" font-weight="bold" fill="#15803d">P1</text><text x="176" y="156">2 0 0</text><text x="276" y="156">3 2 2</text><text x="396" y="156" fill="#15803d" font-weight="bold">1 2 2 ≤ [3,3,2] OK</text>
    <rect x="44" y="168" width="460" height="34" fill="#fff" stroke="#cbd5e1"/><text x="86" y="190" font-weight="bold">P2</text><text x="176" y="190">3 0 2</text><text x="276" y="190">9 0 2</text><text x="396" y="190" fill="#c41414" font-weight="bold">6 0 0 (Last)</text>
    <rect x="44" y="202" width="460" height="34" fill="#dcfce7" stroke="#15803d"/><text x="86" y="224" font-weight="bold" fill="#15803d">P3</text><text x="176" y="224">2 1 1</text><text x="276" y="224">2 2 2</text><text x="396" y="224" fill="#15803d" font-weight="bold">0 1 1 ≤ [5,3,2] OK</text>
    <rect x="44" y="236" width="460" height="34" fill="#dcfce7" stroke="#15803d"/><text x="86" y="258" font-weight="bold" fill="#15803d">P4</text><text x="176" y="258">0 0 2</text><text x="276" y="258">4 3 3</text><text x="396" y="258" fill="#15803d" font-weight="bold">4 3 1 ≤ [7,4,3] OK</text>
  </g>

  <rect x="528" y="64" width="510" height="206" rx="10" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="783" y="94" text-anchor="middle" font-size="16" font-weight="bold" fill="#0d7377">Work Vector Progression Step-by-Step</text>
  <text x="550" y="124" font-size="14" fill="#0f294a">1. Pick P1: Work = [3,3,2] + Alloc[2,0,0] = [5, 3, 2]</text>
  <text x="550" y="152" font-size="14" fill="#0f294a">2. Pick P3: Work = [5,3,2] + Alloc[2,1,1] = [7, 4, 3]</text>
  <text x="550" y="180" font-size="14" fill="#0f294a">3. Pick P4: Work = [7,4,3] + Alloc[0,0,2] = [7, 4, 5]</text>
  <text x="550" y="208" font-size="14" fill="#0f294a">4. Pick P0 → [7,5,5]  •  5. Pick P2 → [10, 5, 7] (ALL Freed!)</text>
  <text x="783" y="246" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">Safe Sequence: &lt;P1 → P3 → P4 → P0 → P2&gt;</text>

  <rect x="44" y="284" width="994" height="42" rx="8" fill="#0f294a"/>
  <text x="541" y="310" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">Rule: Grant Resource Request ONLY if Request ≤ Need, Request ≤ Available, AND Safety Algorithm finds a Safe Sequence!</text>
"""))

    # 11. Contiguous Memory Allocation & Fragmentation (First, Best, Worst)
    svgs.append(("os_m5_contig_fit", 1080, 355, """
  <rect x="20" y="14" width="520" height="326" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="280" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Internal vs External Fragmentation</text>
  <rect x="46" y="68" width="220" height="250" rx="8" fill="#fff" stroke="#0369a1"/>
  <text x="156" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">Fixed Partition (Internal)</text>
  <rect x="68" y="114" width="176" height="58" fill="#0d7377"/><text x="156" y="148" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">P1 Used: 120 MB</text>
  <rect x="68" y="172" width="176" height="34" fill="#fee2e2" stroke="#c41414"/><text x="156" y="194" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">Wasted Inside: 30 MB!</text>
  <text x="156" y="246" text-anchor="middle" font-size="13" fill="#0f294a">150 MB slot given to 120 MB job;</text><text x="156" y="268" text-anchor="middle" font-size="13" fill="#c41414">30 MB unusable by others!</text>

  <rect x="292" y="68" width="224" height="250" rx="8" fill="#fff" stroke="#c41414"/>
  <text x="404" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Variable Holes (External)</text>
  <rect x="314" y="112" width="180" height="32" fill="#0f294a"/><text x="404" y="133" text-anchor="middle" font-size="13" fill="#fff">Job A (200 MB)</text>
  <rect x="314" y="146" width="180" height="30" fill="#fef3c7" stroke="#b45309"/><text x="404" y="166" text-anchor="middle" font-size="13" font-weight="bold" fill="#b45309">Free Hole 1: 150 MB</text>
  <rect x="314" y="178" width="180" height="32" fill="#0369a1"/><text x="404" y="199" text-anchor="middle" font-size="13" fill="#fff">Job B (300 MB)</text>
  <rect x="314" y="212" width="180" height="30" fill="#fef3c7" stroke="#b45309"/><text x="404" y="232" text-anchor="middle" font-size="13" font-weight="bold" fill="#b45309">Free Hole 2: 200 MB</text>
  <text x="404" y="268" text-anchor="middle" font-size="12" fill="#c41414" font-weight="bold">350 MB free total, yet a 300 MB</text><text x="404" y="290" text-anchor="middle" font-size="11.5" fill="#0f294a">job CANNOT fit! (Fix: Compaction/Paging)</text>

  <rect x="560" y="14" width="500" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="810" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0d7377">Fit Results on [100, 500, 200, 300, 600] for [212, 417, 112, 426]</text>
  <rect x="582" y="68" width="456" height="58" rx="8" fill="#fff" stroke="#0369a1"/><text x="600" y="92" font-size="14" font-weight="bold" fill="#0369a1">First-Fit (Fastest):</text><text x="600" y="114" font-size="13" fill="#0f294a">212→500, 417→600, 112→288, 426→WAIT!</text>
  <rect x="582" y="138" width="456" height="58" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2"/><text x="600" y="162" font-size="14" font-weight="bold" fill="#15803d">Best-Fit (Only one fitting ALL 4!):</text><text x="600" y="184" font-size="13" fill="#0f294a">212→300, 417→500, 112→200, 426→600 (0 Wait!)</text>
  <rect x="582" y="208" width="456" height="58" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="600" y="232" font-size="14" font-weight="bold" fill="#c41414">Worst-Fit (Largest hole):</text><text x="600" y="254" font-size="13" fill="#0f294a">212→600, 417→500, 112→388, 426→WAIT!</text>
  <text x="810" y="302" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">Next-Fit: Like First-Fit but resumes scan from last allocated block!</text>
"""))

    # 12. Paging + TLB Hardware Address Translation
    svgs.append(("os_m5_paging_tlb", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="19" font-weight="bold" fill="#0f294a">Paging Hardware with Translation Look-aside Buffer (TLB)</text>
  <rect x="48" y="128" width="90" height="62" rx="8" fill="#0f294a"/><text x="93" y="165" text-anchor="middle" font-size="16" font-weight="bold" fill="#fff">CPU</text>
  <line x1="138" y1="159" x2="188" y2="159" stroke="#0369a1" stroke-width="2.5" marker-end="url(#arrB)"/>

  <rect x="192" y="132" width="144" height="54" rx="6" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <line x1="264" y1="132" x2="264" y2="186" stroke="#0369a1" stroke-width="2"/>
  <text x="228" y="164" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">p (Page)</text>
  <text x="300" y="164" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">d (Offset)</text>

  <!-- TLB Cache -->
  <line x1="228" y1="132" x2="228" y2="86" stroke="#0d7377" stroke-width="2.2"/>
  <line x1="228" y1="86" x2="395" y2="86" stroke="#0d7377" stroke-width="2.2" marker-end="url(#arrT)"/>
  <rect x="400" y="64" width="215" height="96" rx="8" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
  <text x="507" y="92" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">TLB Fast Cache (~20ns)</text>
  <text x="507" y="118" text-anchor="middle" font-size="13" fill="#0f294a">Associative Parallel Search: p → f</text>
  <text x="507" y="142" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">TLB Hit (α) → Direct Frame f!</text>

  <!-- Page Table Fallback -->
  <line x1="228" y1="186" x2="228" y2="236" stroke="#c41414" stroke-width="2.2"/>
  <line x1="228" y1="236" x2="395" y2="236" stroke="#c41414" stroke-width="2.2" marker-end="url(#arrR)"/>
  <rect x="400" y="186" width="215" height="96" rx="8" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="507" y="214" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">Page Table in RAM (~100ns)</text>
  <text x="507" y="240" text-anchor="middle" font-size="13" fill="#0f294a">TLB Miss (1 − α) → Lookup in RAM</text>
  <text x="507" y="264" text-anchor="middle" font-size="13" fill="#c41414">2 RAM accesses total (120+100ns)</text>

  <!-- Physical Address Output -->
  <line x1="615" y1="112" x2="695" y2="148" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  <line x1="615" y1="234" x2="695" y2="176" stroke="#c41414" stroke-width="2.5" marker-end="url(#arrR)"/>
  <rect x="700" y="132" width="144" height="54" rx="6" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <line x1="772" y1="132" x2="772" y2="186" stroke="#15803d" stroke-width="2"/>
  <text x="736" y="164" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">f (Frame)</text>
  <text x="808" y="164" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">d (Same!)</text>

  <line x1="844" y1="159" x2="892" y2="159" stroke="#15803d" stroke-width="2.5" marker-end="url(#arrG)"/>
  <rect x="896" y="114" width="138" height="90" rx="8" fill="#0f294a"/><text x="965" y="152" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Physical</text><text x="965" y="176" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">RAM Memory</text>

  <rect x="48" y="294" width="986" height="34" rx="6" fill="#0f294a"/>
  <text x="541" y="316" text-anchor="middle" font-size="14" font-weight="bold" fill="#5eead4">EAT Formula = α(TLB + RAM) + (1 − α)(TLB + 2·RAM)   |   With α=0.80, TLB=20ns, RAM=100ns → EAT = 140 ns!</text>
"""))

    # 13. Segmentation + Demand Paging Page-Fault Handling
    svgs.append(("os_m5_seg_virt", 1080, 355, """
  <rect x="20" y="14" width="490" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="265" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Segmentation Hardware Check (Base + Limit)</text>
  <rect x="44" y="68" width="442" height="58" rx="8" fill="#fff" stroke="#0369a1"/><text x="265" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#0f294a">Logical Address: &lt;Segment s, Offset d&gt; e.g. &lt;2, 53&gt;</text><text x="265" y="116" text-anchor="middle" font-size="13" fill="#0369a1">Seg 2 Entry: Limit = 400, Base = 4300</text>
  <rect x="115" y="146" width="300" height="54" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="2"/><text x="265" y="178" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">Hardware Check: Is  d &lt; Limit  ? (53 &lt; 400 OK)</text>
  <line x1="205" y1="200" x2="155" y2="236" stroke="#15803d" stroke-width="2.2" marker-end="url(#arrG)"/>
  <line x1="325" y1="200" x2="375" y2="236" stroke="#c41414" stroke-width="2.2" marker-end="url(#arrR)"/>
  <rect x="44" y="240" width="212" height="76" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="150" y="270" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">YES: Physical Addr =</text><text x="150" y="296" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f294a">4300 + 53 = 4353</text>
  <rect x="274" y="240" width="212" height="76" rx="8" fill="#fee2e2" stroke="#c41414"/><text x="380" y="270" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">NO: TRAP Error!</text><text x="380" y="296" text-anchor="middle" font-size="13" fill="#0f294a">Seg Fault (Out of Bounds)</text>

  <rect x="530" y="14" width="530" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="795" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Demand Paging: Handling a Page Fault (6 Steps)</text>
  <g font-size="13" font-weight="bold">
    <rect x="556" y="64" width="478" height="36" rx="6" fill="#fff" stroke="#c41414"/><text x="795" y="87" text-anchor="middle" fill="#c41414">1. Valid-Invalid Bit = 'i' (Invalid) → Hardware Traps to OS!</text>
    <rect x="556" y="108" width="478" height="36" rx="6" fill="#fff" stroke="#0369a1"/><text x="795" y="131" text-anchor="middle" fill="#0369a1">2. OS checks PCB: Valid virtual page? (If illegal → Abort job)</text>
    <rect x="556" y="152" width="478" height="36" rx="6" fill="#fff" stroke="#0d7377"/><text x="795" y="175" text-anchor="middle" fill="#0d7377">3. Find Free Physical Frame (or run Page Replacement if full!)</text>
    <rect x="556" y="196" width="478" height="36" rx="6" fill="#fef3c7" stroke="#b45309"/><text x="795" y="219" text-anchor="middle" fill="#b45309">4. Read missing Page from Backing Disk Swap Space into Frame</text>
    <rect x="556" y="240" width="478" height="36" rx="6" fill="#dcfce7" stroke="#15803d"/><text x="795" y="263" text-anchor="middle" fill="#15803d">5. Set Page Table Entry Frame f + Valid Bit = 'v'</text>
    <rect x="556" y="284" width="478" height="36" rx="6" fill="#0f294a"/><text x="795" y="307" text-anchor="middle" fill="#5eead4">6. Restart the exact interrupted CPU instruction cleanly!</text>
  </g>
"""))

    # 14. Page Replacement Algorithms Comparison (FIFO vs LRU vs Optimal)
    svgs.append(("os_m5_page_replace", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Page Replacement (3 Frames) on String: 7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2</text>
  <rect x="44" y="68" width="316" height="194" rx="10" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
  <text x="202" y="96" text-anchor="middle" font-size="17" font-weight="bold" fill="#c41414">1. FIFO = 10 Page Faults</text>
  <text x="202" y="128" text-anchor="middle" font-size="13" fill="#0f294a">Evicts OLDEST loaded page in queue</text>
  <text x="202" y="156" text-anchor="middle" font-size="13" fill="#0f294a">Ignores how frequently a page is used!</text>
  <text x="202" y="196" text-anchor="middle" font-size="14" font-weight="bold" fill="#c41414">Suffers Belady's Anomaly!</text>
  <text x="202" y="220" text-anchor="middle" font-size="12" fill="#334155">(More frames can cause MORE faults!)</text>

  <rect x="382" y="68" width="316" height="194" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="540" y="96" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">2. LRU = 9 Page Faults</text>
  <text x="540" y="128" text-anchor="middle" font-size="13" fill="#0f294a">Looks BACKWARD in history:</text>
  <text x="540" y="156" text-anchor="middle" font-size="13" fill="#0f294a">Evicts page unused for longest time</text>
  <text x="540" y="196" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Stack Algo → Zero Belady!</text>
  <text x="540" y="220" text-anchor="middle" font-size="12" fill="#334155">Implemented via Timestamps / Clock NRU</text>

  <rect x="720" y="68" width="316" height="194" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="878" y="96" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">3. Optimal = 7 Page Faults</text>
  <text x="878" y="128" text-anchor="middle" font-size="13" fill="#0f294a">Looks FORWARD into future:</text>
  <text x="878" y="156" text-anchor="middle" font-size="13" fill="#0f294a">Evicts page needed farthest in future</text>
  <text x="878" y="196" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Theoretical Gold Benchmark!</text>
  <text x="878" y="220" text-anchor="middle" font-size="12" fill="#334155">Cannot implement live (needs future!)</text>

  <rect x="44" y="278" width="992" height="44" rx="8" fill="#0f294a"/>
  <text x="540" y="305" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">Second-Chance (Clock) approximates LRU cheaply using a 1-bit Reference Flag (R=1 → grant 2nd life, set R=0; R=0 → evict!)</text>
"""))

    # 15. Directory Organizations
    svgs.append(("os_m6_dir_structs", 1080, 355, """
  <rect x="20" y="14" width="246" height="326" rx="10" fill="#fff1f2" stroke="#c41414" stroke-width="2"/>
  <text x="143" y="42" text-anchor="middle" font-size="15" font-weight="bold" fill="#c41414">1. Single-Level</text>
  <rect x="78" y="68" width="130" height="32" rx="5" fill="#0f294a"/><text x="143" y="89" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Root Directory</text>
  <rect x="44" y="140" width="56" height="46" rx="5" fill="#fff" stroke="#c41414"/><text x="72" y="168" text-anchor="middle" font-size="12">cat</text>
  <rect x="114" y="140" width="56" height="46" rx="5" fill="#fff" stroke="#c41414"/><text x="142" y="168" text-anchor="middle" font-size="12">test</text>
  <rect x="184" y="140" width="56" height="46" rx="5" fill="#fff" stroke="#c41414"/><text x="212" y="168" text-anchor="middle" font-size="12">data</text>
  <line x1="115" y1="100" x2="72" y2="140" stroke="#c41414" stroke-width="1.8"/>
  <line x1="143" y1="100" x2="142" y2="140" stroke="#c41414" stroke-width="1.8"/>
  <line x1="170" y1="100" x2="212" y2="140" stroke="#c41414" stroke-width="1.8"/>
  <text x="143" y="246" text-anchor="middle" font-size="13" fill="#c41414" font-weight="bold">Name Collision Bug!</text>
  <text x="143" y="272" text-anchor="middle" font-size="12" fill="#334155">2 users cannot both</text><text x="143" y="290" text-anchor="middle" font-size="12" fill="#334155">name a file 'notes.txt'</text>

  <rect x="284" y="14" width="246" height="326" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="407" y="42" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">2. Two-Level (MFD/UFD)</text>
  <rect x="342" y="64" width="130" height="32" rx="5" fill="#0f294a"/><text x="407" y="85" text-anchor="middle" font-size="13" font-weight="bold" fill="#fde68a">MFD (Master)</text>
  <rect x="304" y="130" width="88" height="32" rx="5" fill="#0369a1"/><text x="348" y="151" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">UFD: Raj</text>
  <rect x="422" y="130" width="88" height="32" rx="5" fill="#0d7377"/><text x="466" y="151" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">UFD: Diya</text>
  <line x1="385" y1="96" x2="348" y2="130" stroke="#0369a1" stroke-width="2"/>
  <line x1="429" y1="96" x2="466" y2="130" stroke="#0d7377" stroke-width="2"/>
  <rect x="314" y="192" width="68" height="34" rx="4" fill="#fff" stroke="#0369a1"/><text x="348" y="213" text-anchor="middle" font-size="11">notes.txt</text>
  <rect x="432" y="192" width="68" height="34" rx="4" fill="#fff" stroke="#0d7377"/><text x="466" y="213" text-anchor="middle" font-size="11">notes.txt</text>
  <line x1="348" y1="162" x2="348" y2="192" stroke="#0369a1" stroke-width="1.8"/>
  <line x1="466" y1="162" x2="466" y2="192" stroke="#0d7377" stroke-width="1.8"/>
  <text x="407" y="268" text-anchor="middle" font-size="13" font-weight="bold" fill="#0369a1">Solves naming clash!</text><text x="407" y="290" text-anchor="middle" font-size="12" fill="#334155">Isolates users (no subdirs)</text>

  <rect x="548" y="14" width="248" height="326" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="672" y="42" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">3. Tree-Structured</text>
  <rect x="612" y="64" width="120" height="30" rx="5" fill="#15803d"/><text x="672" y="84" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">/ (Root)</text>
  <rect x="568" y="122" width="84" height="28" rx="4" fill="#0369a1"/><text x="610" y="141" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">/home</text>
  <rect x="692" y="122" width="84" height="28" rx="4" fill="#0d7377"/><text x="734" y="141" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">/etc</text>
  <line x1="650" y1="94" x2="610" y2="122" stroke="#15803d" stroke-width="2"/>
  <line x1="694" y1="94" x2="734" y2="122" stroke="#15803d" stroke-width="2"/>
  <rect x="568" y="182" width="84" height="28" rx="4" fill="#fff" stroke="#0369a1"/><text x="610" y="201" text-anchor="middle" font-size="11" font-weight="bold">/os_lab</text>
  <line x1="610" y1="150" x2="610" y2="182" stroke="#0369a1" stroke-width="1.8"/>
  <text x="672" y="254" text-anchor="middle" font-size="13" font-weight="bold" fill="#15803d">Modern Standard!</text><text x="672" y="278" text-anchor="middle" font-size="12" fill="#0f294a">Absolute ('/home/raj/a.c')</text><text x="672" y="298" text-anchor="middle" font-size="12" fill="#0f294a">vs Relative ('./a.c')</text>

  <rect x="814" y="14" width="246" height="326" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="937" y="42" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">4. Acyclic-Graph (Links)</text>
  <rect x="838" y="90" width="84" height="32" rx="5" fill="#0369a1"/><text x="880" y="111" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">Dir A</text>
  <rect x="952" y="90" width="84" height="32" rx="5" fill="#0d7377"/><text x="994" y="111" text-anchor="middle" font-size="12" font-weight="bold" fill="#fff">Dir B</text>
  <rect x="882" y="186" width="110" height="40" rx="6" fill="#0f294a"/><text x="937" y="211" text-anchor="middle" font-size="12" font-weight="bold" fill="#fde68a">Shared File</text>
  <line x1="880" y1="122" x2="920" y2="186" stroke="#b45309" stroke-width="2" marker-end="url(#arr)"/>
  <line x1="994" y1="122" x2="954" y2="186" stroke="#b45309" stroke-width="2" marker-end="url(#arr)"/>
  <text x="937" y="268" text-anchor="middle" font-size="13" font-weight="bold" fill="#b45309">Hard vs Symbolic Link</text><text x="937" y="292" text-anchor="middle" font-size="12" fill="#c41414">Must guard Dangling Pointers!</text>
"""))

    # 16. File Allocation Methods (Contiguous, Linked, Indexed)
    svgs.append(("os_m6_file_alloc", 1080, 355, """
  <rect x="20" y="14" width="330" height="326" rx="12" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
  <text x="185" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">1. Contiguous Allocation</text>
  <rect x="44" y="68" width="282" height="44" rx="6" fill="#0f294a"/><text x="185" y="95" text-anchor="middle" font-size="14" font-weight="bold" fill="#fde68a">Dir: file.txt → Start=2, Len=3</text>
  <rect x="52" y="138" width="46" height="42" fill="#cbd5e1"/><text x="75" y="164" text-anchor="middle" font-size="13">0</text>
  <rect x="104" y="138" width="46" height="42" fill="#cbd5e1"/><text x="127" y="164" text-anchor="middle" font-size="13">1</text>
  <rect x="156" y="138" width="46" height="42" fill="#0369a1"/><text x="179" y="164" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">2</text>
  <rect x="208" y="138" width="46" height="42" fill="#0369a1"/><text x="231" y="164" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">3</text>
  <rect x="260" y="138" width="46" height="42" fill="#0369a1"/><text x="283" y="164" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">4</text>
  <text x="185" y="232" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Fast Sequential + Direct Access</text>
  <text x="185" y="262" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">External Fragmentation &amp; Hard to Grow!</text>

  <rect x="374" y="14" width="332" height="326" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#b45309">2. Linked Allocation (FAT)</text>
  <rect x="398" y="68" width="284" height="44" rx="6" fill="#0f294a"/><text x="540" y="95" text-anchor="middle" font-size="14" font-weight="bold" fill="#5eead4">Dir: Start=9, End=25</text>
  <rect x="415" y="140" width="56" height="40" rx="6" fill="#b45309"/><text x="443" y="165" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Blk 9</text>
  <line x1="471" y1="160" x2="508" y2="160" stroke="#b45309" stroke-width="2.2" marker-end="url(#arr)"/>
  <rect x="512" y="140" width="56" height="40" rx="6" fill="#b45309"/><text x="540" y="165" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Blk 16</text>
  <line x1="568" y1="160" x2="605" y2="160" stroke="#b45309" stroke-width="2.2" marker-end="url(#arr)"/>
  <rect x="609" y="140" width="56" height="40" rx="6" fill="#b45309"/><text x="637" y="165" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Blk 25</text>
  <text x="540" y="232" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Zero External Frag; Easy File Growth</text>
  <text x="540" y="262" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">No Random Access (Must chase pointers!)</text>

  <rect x="730" y="14" width="330" height="326" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
  <text x="895" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#15803d">3. Indexed Allocation (i-node)</text>
  <rect x="754" y="68" width="282" height="44" rx="6" fill="#0f294a"/><text x="895" y="95" text-anchor="middle" font-size="14" font-weight="bold" fill="#6ee7b7">Dir: Index Block = 19</text>
  <rect x="768" y="136" width="88" height="86" rx="6" fill="#15803d"/><text x="812" y="164" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">Idx [19]</text><text x="812" y="186" text-anchor="middle" font-size="12" fill="#dcfce7">→ Blk 9</text><text x="812" y="204" text-anchor="middle" font-size="12" fill="#dcfce7">→ Blk 16, 1</text>
  <line x1="856" y1="164" x2="914" y2="146" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <line x1="856" y1="186" x2="914" y2="196" stroke="#15803d" stroke-width="2" marker-end="url(#arrG)"/>
  <rect x="918" y="130" width="96" height="32" rx="5" fill="#fff" stroke="#15803d"/><text x="966" y="151" text-anchor="middle" font-size="12" font-weight="bold">Data Blk 9</text>
  <rect x="918" y="178" width="96" height="32" rx="5" fill="#fff" stroke="#15803d"/><text x="966" y="199" text-anchor="middle" font-size="12" font-weight="bold">Data Blk 16</text>
  <text x="895" y="256" text-anchor="middle" font-size="14" font-weight="bold" fill="#15803d">Direct Random Access + Zero Ext Frag!</text>
  <text x="895" y="282" text-anchor="middle" font-size="12" fill="#0f294a">UNIX i-node uses Direct + Multi-Level Indirect!</text>
"""))

    # 17. File Access Methods + UNIX Permissions / ACL
    svgs.append(("os_m6_file_access_acl", 1080, 355, """
  <rect x="20" y="14" width="500" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="270" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">File Access Methods: Sequential vs Direct vs Indexed</text>
  <rect x="44" y="68" width="452" height="74" rx="8" fill="#e0f2fe" stroke="#0369a1"/>
  <text x="62" y="96" font-size="15" font-weight="bold" fill="#0369a1">1. Sequential Access (read_next / write_next)</text>
  <text x="62" y="122" font-size="13" fill="#0f294a">Tape-model pointer moves forward linearly (Compilers, Logs)</text>
  <rect x="44" y="156" width="452" height="74" rx="8" fill="#ccfbf1" stroke="#0d7377"/>
  <text x="62" y="184" font-size="15" font-weight="bold" fill="#0d7377">2. Direct / Relative Access (read n / seek(n))</text>
  <text x="62" y="210" font-size="13" fill="#0f294a">Instant random jump to block N in O(1) time (Databases, MP4 Seek)</text>
  <rect x="44" y="244" width="452" height="74" rx="8" fill="#fef3c7" stroke="#b45309"/>
  <text x="62" y="272" font-size="15" font-weight="bold" fill="#b45309">3. Indexed Sequential (ISAM)</text>
  <text x="62" y="298" font-size="13" fill="#0f294a">Binary search small Index File → jump directly to data block pointer!</text>

  <rect x="540" y="14" width="520" height="326" rx="12" fill="#0f294a" stroke="#0d7377" stroke-width="2.5"/>
  <text x="800" y="46" text-anchor="middle" font-size="18" font-weight="bold" fill="#5eead4">UNIX Protection Bits &amp; ACL ('chmod 754')</text>
  <rect x="570" y="74" width="144" height="90" rx="8" fill="#16325c" stroke="#38bdf8"/><text x="642" y="106" text-anchor="middle" font-size="15" font-weight="bold" fill="#7dd3fc">Owner (u)</text><text x="642" y="134" text-anchor="middle" font-size="22" font-weight="bold" fill="#fde68a">r w x = 7</text><text x="642" y="154" text-anchor="middle" font-size="12" fill="#e2e8f0">4 + 2 + 1</text>
  <rect x="728" y="74" width="144" height="90" rx="8" fill="#16325c" stroke="#5eead4"/><text x="800" y="106" text-anchor="middle" font-size="15" font-weight="bold" fill="#5eead4">Group (g)</text><text x="800" y="134" text-anchor="middle" font-size="22" font-weight="bold" fill="#fde68a">r - x = 5</text><text x="800" y="154" text-anchor="middle" font-size="12" fill="#e2e8f0">4 + 0 + 1</text>
  <rect x="886" y="74" width="144" height="90" rx="8" fill="#16325c" stroke="#6ee7b7"/><text x="958" y="106" text-anchor="middle" font-size="15" font-weight="bold" fill="#6ee7b7">Others (o)</text><text x="958" y="134" text-anchor="middle" font-size="22" font-weight="bold" fill="#fde68a">r - - = 4</text><text x="958" y="154" text-anchor="middle" font-size="12" fill="#e2e8f0">4 + 0 + 0</text>
  <text x="800" y="216" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">Octal Weights:  Read (r) = 4  •  Write (w) = 2  •  Execute (x) = 1</text>
  <text x="800" y="254" text-anchor="middle" font-size="14" fill="#cbd5e1">Access Control Lists (ACL) extend permissions cleanly per named user</text>
  <text x="800" y="292" text-anchor="middle" font-size="14" font-weight="bold" fill="#fda4af">Commands: 'chmod 754 app.sh'  |  'chown raj:cs app.sh'  |  'setfacl'</text>
"""))

    # 18. Physical Disk Geometry & Disk I/O Formula
    svgs.append(("os_m7_disk_struct", 1080, 355, """
  <rect x="20" y="14" width="490" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="265" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0369a1">Physical Hard Disk Drive Anatomy</text>
  <circle cx="235" cy="186" r="106" fill="#fff" stroke="#0f294a" stroke-width="3"/>
  <circle cx="235" cy="186" r="76" fill="none" stroke="#0369a1" stroke-width="2" stroke-dasharray="6,4"/>
  <circle cx="235" cy="186" r="46" fill="none" stroke="#0d7377" stroke-width="2"/>
  <circle cx="235" cy="186" r="16" fill="#0f294a"/>
  <path d="M235 186 L310 110 A106 106 0 0 1 341 186 Z" fill="#fef3c7" fill-opacity="0.7" stroke="#b45309" stroke-width="2"/>
  <line x1="415" y1="292" x2="290" y2="215" stroke="#c41414" stroke-width="6" stroke-linecap="round"/>
  <circle cx="415" cy="292" r="12" fill="#0f294a"/>
  <text x="392" y="102" font-size="13" font-weight="bold" fill="#b45309">Sector</text>
  <text x="392" y="156" font-size="13" font-weight="bold" fill="#0369a1">Track Ring</text>
  <text x="424" y="244" text-anchor="middle" font-size="13" font-weight="bold" fill="#c41414">R/W Head Arm</text>
  <text x="265" y="322" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f294a">Cylinder = Set of identical Tracks vertically across all Platters!</text>

  <rect x="530" y="14" width="530" height="326" rx="12" fill="#ecfdf5" stroke="#0d7377" stroke-width="2"/>
  <text x="795" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0d7377">Disk I/O Time &amp; Capacity Numerical Formula</text>
  <rect x="556" y="66" width="478" height="68" rx="8" fill="#0f294a"/>
  <text x="795" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Disk Access Time = Seek Time + Rotational Latency + Transfer</text>
  <text x="795" y="120" text-anchor="middle" font-size="13" fill="#5eead4">Seek = Move Arm to Track | Latency ≈ R/2 (half rotation) | Transfer = Data/Rate</text>
  <rect x="556" y="152" width="478" height="164" rx="8" fill="#fff" stroke="#0d7377"/>
  <text x="795" y="182" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">Syllabus Example: 16 Platters, 2 Surf, 2K Tracks, 1K Sec, 4KB</text>
  <text x="580" y="212" font-size="14" fill="#0f294a">• Capacity = 16 × 2 × 2K × 1K × 4KB = 256 GB cleanly</text>
  <text x="580" y="240" font-size="14" fill="#0f294a">• At 3600 RPM: 1 Rotation R = 60/3600 s = 16.67 ms</text>
  <text x="580" y="268" font-size="14" font-weight="bold" fill="#c41414">• Avg Rotational Latency = R / 2 = 8.33 ms!</text>
  <text x="580" y="296" font-size="14" font-weight="bold" fill="#15803d">• 1 Track (4 MB) in 16.67 ms → Transfer Rate = 240 MB/s</text>
"""))

    # 19. Disk Scheduling Algorithms Comparison (Verified)
    svgs.append(("os_m7_disk_sched", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="540" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">Disk Scheduling Comparison (Queue: 98, 183, 37, 122, 14, 124, 65, 67 | Head = 53 | 0..199)</text>
  <g font-size="14">
    <rect x="44" y="64" width="196" height="252" rx="10" fill="#fee2e2" stroke="#c41414" stroke-width="2"/>
    <text x="142" y="96" text-anchor="middle" font-size="16" font-weight="bold" fill="#c41414">FCFS = 640</text>
    <text x="142" y="132" text-anchor="middle" fill="#0f294a">Services in strict</text><text x="142" y="154" text-anchor="middle" fill="#0f294a">arrival queue order</text>
    <text x="142" y="200" text-anchor="middle" font-weight="bold" fill="#c41414">Wild Zig-Zag Swing!</text>
    <text x="142" y="230" text-anchor="middle" font-size="12" fill="#334155">Zero starvation</text><text x="142" y="250" text-anchor="middle" font-size="12" fill="#334155">Highest seek waste</text>

    <rect x="256" y="64" width="196" height="252" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>
    <text x="354" y="96" text-anchor="middle" font-size="16" font-weight="bold" fill="#15803d">SSTF = 236</text>
    <text x="354" y="132" text-anchor="middle" fill="#0f294a">Always picks nearest</text><text x="354" y="154" text-anchor="middle" fill="#0f294a">cylinder first (65→67)</text>
    <text x="354" y="200" text-anchor="middle" font-weight="bold" fill="#15803d">63% Less Seek!</text>
    <text x="354" y="230" text-anchor="middle" font-size="12" fill="#c41414">Warning: Can starve</text><text x="354" y="250" text-anchor="middle" font-size="12" fill="#c41414">outer edge tracks (183)</text>

    <rect x="468" y="64" width="196" height="252" rx="10" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>
    <text x="566" y="96" text-anchor="middle" font-size="16" font-weight="bold" fill="#0369a1">SCAN = 236</text>
    <text x="566" y="132" text-anchor="middle" fill="#0f294a">Elevator sweeps down</text><text x="566" y="154" text-anchor="middle" fill="#0f294a">to 0, reverses up 183</text>
    <text x="566" y="200" text-anchor="middle" font-weight="bold" fill="#0369a1">No Starvation!</text>
    <text x="566" y="230" text-anchor="middle" font-size="12" fill="#334155">Just-passed tracks wait</text><text x="566" y="250" text-anchor="middle" font-size="12" fill="#334155">for full round-trip</text>

    <rect x="680" y="64" width="196" height="252" rx="10" fill="#ccfbf1" stroke="#0d7377" stroke-width="2"/>
    <text x="778" y="96" text-anchor="middle" font-size="16" font-weight="bold" fill="#0d7377">C-SCAN = 382</text>
    <text x="778" y="132" text-anchor="middle" fill="#0f294a">Sweeps 53→199, jumps</text><text x="778" y="154" text-anchor="middle" fill="#0f294a">to 0 without serving</text>
    <text x="778" y="200" text-anchor="middle" font-weight="bold" fill="#0d7377">Uniform Wait Time!</text>
    <text x="778" y="230" text-anchor="middle" font-size="12" fill="#334155">Circular elevator</text><text x="778" y="250" text-anchor="middle" font-size="12" fill="#334155">Hits empty 199 &amp; 0 ends</text>

    <rect x="892" y="64" width="144" height="252" rx="10" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
    <text x="964" y="96" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">C-LOOK = 322</text>
    <text x="964" y="132" text-anchor="middle" font-size="13" fill="#0f294a">Stops at 183 &amp; 14</text><text x="964" y="154" text-anchor="middle" font-size="13" fill="#0f294a">(skips empty 199/0!)</text>
    <text x="964" y="200" text-anchor="middle" font-size="13" font-weight="bold" fill="#b45309">Practical Winner!</text>
    <text x="964" y="230" text-anchor="middle" font-size="12" fill="#334155">Best real-world</text><text x="964" y="250" text-anchor="middle" font-size="12" fill="#334155">fairness vs seek</text>
  </g>
"""))

    # 20. Free Space Management & RAID Levels
    svgs.append(("os_m7_raid_levels", 1080, 355, """
  <rect x="20" y="14" width="380" height="326" rx="12" fill="#eff6ff" stroke="#0369a1" stroke-width="2"/>
  <text x="210" y="42" text-anchor="middle" font-size="17" font-weight="bold" fill="#0369a1">Free Disk Space Management</text>
  <rect x="42" y="66" width="336" height="60" rx="8" fill="#fff" stroke="#0369a1"/><text x="58" y="92" font-size="14" font-weight="bold" fill="#0369a1">1. Bit Vector (Bitmap):</text><text x="58" y="114" font-size="13" fill="#0f294a">1 = Free, 0 = Used ('001100...', fast hardware scan!)</text>
  <rect x="42" y="136" width="336" height="54" rx="8" fill="#fff" stroke="#0d7377"/><text x="58" y="160" font-size="14" font-weight="bold" fill="#0d7377">2. Linked Free List:</text><text x="58" y="180" font-size="13" fill="#0f294a">Each free block points to next (no extra table space)</text>
  <rect x="42" y="200" width="336" height="54" rx="8" fill="#fff" stroke="#15803d"/><text x="58" y="224" font-size="14" font-weight="bold" fill="#15803d">3. Grouping:</text><text x="155" y="224" font-size="13" fill="#0f294a">Block holds N free addresses at once</text>
  <rect x="42" y="264" width="336" height="54" rx="8" fill="#fff" stroke="#b45309"/><text x="58" y="288" font-size="14" font-weight="bold" fill="#b45309">4. Counting:</text><text x="155" y="288" font-size="13" fill="#0f294a">(First Free Blk, Count of Contiguous Blks)</text>

  <rect x="420" y="14" width="640" height="326" rx="12" fill="#f8fafc" stroke="#0f294a" stroke-width="2"/>
  <text x="740" y="42" text-anchor="middle" font-size="18" font-weight="bold" fill="#0f294a">RAID Levels (Redundant Array of Independent Disks)</text>
  <g font-size="13">
    <rect x="444" y="66" width="286" height="76" rx="8" fill="#e0f2fe" stroke="#0369a1"/><text x="587" y="92" text-anchor="middle" font-size="15" font-weight="bold" fill="#0369a1">RAID 0 — Block Striping</text><text x="587" y="114" text-anchor="middle" fill="#0f294a">Max Speed (N×), ZERO Fault Tolerance!</text><text x="587" y="132" text-anchor="middle" fill="#c41414">1 disk dies → ALL data lost!</text>
    <rect x="750" y="66" width="286" height="76" rx="8" fill="#dcfce7" stroke="#15803d"/><text x="893" y="92" text-anchor="middle" font-size="15" font-weight="bold" fill="#15803d">RAID 1 — Disk Mirroring</text><text x="893" y="114" text-anchor="middle" fill="#0f294a">Exact 100% Copy on Twin Disks</text><text x="893" y="132" text-anchor="middle" fill="#b45309">High Read Speed, 50% Storage Cost!</text>
    <rect x="444" y="158" width="286" height="76" rx="8" fill="#ccfbf1" stroke="#0d7377"/><text x="587" y="184" text-anchor="middle" font-size="15" font-weight="bold" fill="#0d7377">RAID 5 — Distributed Parity</text><text x="587" y="206" text-anchor="middle" fill="#0f294a">Needs ≥ 3 Disks • Survives 1 Disk Loss</text><text x="587" y="224" text-anchor="middle" fill="#15803d">Cost-effective Enterprise Server Choice!</text>
    <rect x="750" y="158" width="286" height="76" rx="8" fill="#fef3c7" stroke="#b45309"/><text x="893" y="184" text-anchor="middle" font-size="15" font-weight="bold" fill="#b45309">RAID 6 — Dual Parity (P + Q)</text><text x="893" y="206" text-anchor="middle" fill="#0f294a">Needs ≥ 4 Disks • Survives 2 Disk Loss!</text><text x="893" y="224" text-anchor="middle" fill="#0369a1">Safe during slow multi-TB rebuilds!</text>
    <rect x="444" y="248" width="592" height="72" rx="8" fill="#0f294a"/><text x="740" y="276" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">RAID 10 (1 + 0: Striped Mirrors) — Database Production Gold Standard!</text><text x="740" y="300" text-anchor="middle" font-size="13" fill="#5eead4">Combines RAID 1 reliability + RAID 0 parallel IOPS speed (No parity write penalty!)</text>
  </g>
"""))

    # 21. Linux Shell Filters Pipeline (Practical 2)
    svgs.append(("os_p2_linux_pipe", 1080, 355, """
  <rect x="20" y="14" width="1040" height="326" rx="12" fill="#0f294a" stroke="#0d9488" stroke-width="2.5"/>
  <text x="540" y="46" text-anchor="middle" font-size="19" font-weight="bold" fill="#5eead4">UNIX Filter Philosophy: Chaining Tools via Pipe (|) &amp; Redirection (&gt;, &gt;&gt;)</text>
  <rect x="44" y="76" width="170" height="106" rx="10" fill="#16325c" stroke="#7dd3fc" stroke-width="2"/><text x="129" y="114" text-anchor="middle" font-size="16" font-weight="bold" fill="#7dd3fc">cat marks.csv</text><text x="129" y="142" text-anchor="middle" font-size="13" fill="#e2e8f0">Reads raw student</text><text x="129" y="162" text-anchor="middle" font-size="13" fill="#e2e8f0">file to stdout</text>
  <line x1="214" y1="129" x2="254" y2="129" stroke="#fde68a" stroke-width="3" marker-end="url(#arr)"/><text x="234" y="116" text-anchor="middle" font-size="18" font-weight="bold" fill="#fde68a">|</text>

  <rect x="258" y="76" width="180" height="106" rx="10" fill="#16325c" stroke="#6ee7b7" stroke-width="2"/><text x="348" y="114" text-anchor="middle" font-size="16" font-weight="bold" fill="#6ee7b7">grep "CSE"</text><text x="348" y="142" text-anchor="middle" font-size="13" fill="#e2e8f0">Filters rows matching</text><text x="348" y="162" text-anchor="middle" font-size="13" fill="#e2e8f0">regex pattern</text>
  <line x1="438" y1="129" x2="478" y2="129" stroke="#fde68a" stroke-width="3" marker-end="url(#arr)"/><text x="458" y="116" text-anchor="middle" font-size="18" font-weight="bold" fill="#fde68a">|</text>

  <rect x="482" y="76" width="180" height="106" rx="10" fill="#16325c" stroke="#fde68a" stroke-width="2"/><text x="572" y="114" text-anchor="middle" font-size="16" font-weight="bold" fill="#fde68a">cut / awk -F,</text><text x="572" y="142" text-anchor="middle" font-size="13" fill="#e2e8f0">Extracts columns $2</text><text x="572" y="162" text-anchor="middle" font-size="13" fill="#e2e8f0">and marks $3</text>
  <line x1="662" y1="129" x2="702" y2="129" stroke="#fde68a" stroke-width="3" marker-end="url(#arr)"/><text x="682" y="116" text-anchor="middle" font-size="18" font-weight="bold" fill="#fde68a">|</text>

  <rect x="706" y="76" width="170" height="106" rx="10" fill="#16325c" stroke="#5eead4" stroke-width="2"/><text x="791" y="114" text-anchor="middle" font-size="16" font-weight="bold" fill="#5eead4">sort -rn | head</text><text x="791" y="142" text-anchor="middle" font-size="13" fill="#e2e8f0">Sorts numeric DESC</text><text x="791" y="162" text-anchor="middle" font-size="13" fill="#e2e8f0">&amp; keeps Top-N</text>
  <line x1="876" y1="129" x2="914" y2="129" stroke="#6ee7b7" stroke-width="3" marker-end="url(#arrG)"/><text x="895" y="116" text-anchor="middle" font-size="16" font-weight="bold" fill="#6ee7b7">&gt;</text>

  <rect x="918" y="76" width="118" height="106" rx="10" fill="#134e4a" stroke="#5eead4" stroke-width="2"/><text x="977" y="118" text-anchor="middle" font-size="15" font-weight="bold" fill="#fff">top.txt</text><text x="977" y="146" text-anchor="middle" font-size="12" fill="#ccfbf1">Saved Output</text>

  <rect x="44" y="210" width="992" height="104" rx="10" fill="#16325c" stroke="#38bdf8"/>
  <text x="540" y="242" text-anchor="middle" font-size="15" font-weight="bold" fill="#fde68a">Essential Advance Filters:   grep (search)  •  sed (stream edit)  •  awk (column processor)  •  sort  •  uniq  •  wc -l  •  find</text>
  <text x="540" y="274" text-anchor="middle" font-size="14" fill="#e2e8f0">Redirection:  '&gt;' Overwrite file   |   '&gt;&gt;' Append to file   |   '2&gt;' Redirect stderr   |   '&lt;' Read file into stdin</text>
"""))
    return svgs


def build_all_os_svgs() -> dict[str, str]:
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    cover_dir = os.path.join(root, "temp", "covers")
    out_dir = os.path.join(root, "temp", "os_svgs")
    tmp_dir = os.path.join(root, "temp")
    render_svg_batch(get_os_cover_svgs(), cover_dir, tmp_dir)
    return render_svg_batch(get_os_svg_specs(), out_dir, tmp_dir)


if __name__ == "__main__":
    res = build_all_os_svgs()
    print(f"Rendered {len(res)} Cambria OS SVG PNGs cleanly -> {os.path.dirname(next(iter(res.values())))}")
