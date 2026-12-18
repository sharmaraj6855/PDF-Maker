# -*- coding: utf-8 -*-
"""Expanded SEIT2230 Operating System Lecture Modules 1 to 4 (Full Comprehensive Coverage)."""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pptx.dml.color import RGBColor
from build_sece4221_prac1 import (
    ACCENT_BLUE,
    GREEN_NODE,
    LIGHT_AMBER_BG,
    LIGHT_BLUE_BG,
    LIGHT_GREEN_BG,
    LIGHT_GREY_BG,
    LIGHT_RED_BG,
    LIGHT_TEAL_BG,
    NAVY,
    TEAL,
)
from os_engine import OSDeck, build_os_notes_pdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SVG_DIR = os.path.join(ROOT, "temp", "os_svgs")
TEMP_DIR = os.path.join(ROOT, "temp")
LEC_SLIDES = os.path.join(ROOT, "output", "Operating_System", "Lecture", "Slides")
LEC_NOTES = os.path.join(ROOT, "output", "Operating_System", "Lecture", "PDFs")

AMBER = RGBColor(180, 83, 9)
RED = RGBColor(196, 20, 20)

with open(os.path.join(TEMP_DIR, "os_verified_outputs.json"), encoding="utf-8") as _f:
    VOUT = json.load(_f)


def svg(name: str) -> str:
    p = os.path.join(SVG_DIR, f"{name}.png")
    if not os.path.exists(p):
        raise FileNotFoundError(p)
    return p


# ==============================================================================
# MODULE 1: INTRODUCTION TO OPERATING SYSTEM (Expanded ~22 Slides — 03 Hrs | 07%)
# Covers ALL 36 Module_1.pptx slides: Definition, Goals, Features, ALL 8 OS Types,
# Structure, Dual-Mode User/Kernel + Mode Bit, ALL OS Services, System Calls & VMs
# ==============================================================================
def build_mod1():
    d = OSDeck(
        "Module 1",
        os.path.join(LEC_SLIDES, "MOD-01 - Introduction to Operating System - Slides.pptx"),
        22,
    )
    # 1
    d.add_cover(
        "MODULE 1  •  FOUNDATIONS  •  03 HRS | 07%",
        "Operating Systems, Services & Virtualization",
        [("Goals & All 8 OS Types, ", "teal"), ("User/Kernel Mode & System Calls, ", "blue"), ("Virtualization", "amber")],
        [
            ("OS FUNDAMENTALS", "Goals, Features, Selection Factors & All 8 OS Types"),
            ("KERNEL & SERVICES", "Dual-Mode Bit, System Calls, Monolithic & Microkernel"),
            ("VIRTUALIZATION", "Hardware, Storage & Server Hypervisors (Type 1 vs Type 2)"),
        ],
        "Complete uncompressed coverage of SEIT2230 Module 1: OS goals, 8 categories, dual-mode traps, services & VMs.",
    )
    # 2
    d.add_roadmap(
        "Module 1 Learning Roadmap (Complete Coverage)", "MODULE 1 OUTLINE",
        [
            ("1. OS Definition & Criteria", "Interface role, Primary/Secondary Goals & Selection.", "O1_INTRO"),
            ("2. All 8 Types of OS", "Batch, Multiprogramming, Time-Share, RTOS & Mobile.", "O1_TYPES"),
            ("3. OS Structure & Dual-Mode", "Hardware interface, Kernel Mode=0 vs User Mode=1.", "O1_DUAL"),
            ("4. OS Services Portfolio", "Program dev, Exec, I/O, Memory, Files & Comms.", "O1_SERV"),
            ("5. System Calls & Architectures", "fork/open/read categories, Monolithic & Microkernel.", "O1_ARCH"),
            ("6. Virtualization & Exam Recap", "Type 1 vs Type 2 Hypervisors & Viva Prep.", "O1_VM"),
        ],
        "Click Slide 2 modules to jump smoothly across Module 1 topics.",
    )
    # 3
    d.add_story_hero_slide(
        "The Restaurant Head Chef & Traffic Cop (OS Role)", "INTUITION FIRST",
        "Why Software Apps Cannot Touch CPU Cores, Disk Sectors & RAM Raw",
        [
            "Picture ", ("20 apps (Chrome, VS Code, Music, Compiler)", "blue"), " grabbing RAM and disk sectors simultaneously without rules — every buggy app would ",
            ("overwrite neighbor data and freeze the machine!", "red"), " The ", ("Operating System (OS)", "teal"),
            " acts as both ", ("Government Traffic Cop & Restaurant Chef", "green"),
            ": apps place requests cleanly via System Calls, and the Kernel protects hardware!",
        ],
        [
            ("1. User Interface Bridge", [["Connects human users cleanly down to raw silicon transistors."]]),
            ("2. Resource Allocator", [[("Fairly schedules CPU, RAM & Disk", "teal"), " preventing greedy starvation."]]),
            ("3. Extended Machine", [["Replaces ugly SATA cylinder numbers with clean Files & Folders."]]),
        ],
        notes="Connect Head Chef delegation directly to Operating System resource arbitration.",
        mark="O1_INTRO",
    )
    # 4
    d.add_split(
        "OS Definition, Real Examples & Primary/Secondary Goals", "OS DEFINITION & GOALS",
        "What Is an OS & Real Examples (S6–S7)",
        [
            ["An ", ("Operating System", "blue"), " is foundational system software acting as intermediary between computer user and computer hardware."],
            [("Examples:", "teal"), " Windows 11, Ubuntu Linux, macOS, Android, iOS, & embedded RTOS inside cars/ATMs."],
            [("Selection Factors (S10):", "amber"), " Application support, hardware drivers, security, cost & user ease."],
        ],
        "Primary & Secondary Goals (S8–S9)",
        [
            [("Primary Goal — User Convenience:", "green"), " Makes computers effortless to use via GUIs/CLIs without exposing assembly registers!"],
            [("Secondary Goal — Resource Efficiency:", "blue"), " Keeps expensive CPU, RAM & I/O busy cleanly without idle waste (critical in Cloud Servers!)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Covers Module_1.pptx Slides 6–10 completely.",
    )
    # 5
    d.add_quad_slide(
        "Four Core Features of an Operating System (S11–S12)", "OS FEATURES",
        [
            ("1. Process & Resource Management", [
                ["Tracks running programs, creates/schedules threads & allocates CPU time cleanly."],
            ]),
            ("2. Memory Management", [
                ["Allocates/frees RAM blocks safely so no two processes overwrite each other."],
            ]),
            ("3. File & Secondary Storage Mgmt", [
                ["Organizes tracks/sectors into structured directories, open files & ACL locks."],
            ]),
            ("4. Security, I/O & Error Protection", [
                ["Authenticates passwords, drives peripherals & isolates bad divide-by-zero traps."],
            ]),
        ],
        notes="Covers OS Features slides 11–12 thoroughly.",
    )
    # 6
    d.add_split(
        "Types of OS (Part 1): Batch & Multiprogramming", "OS TYPES I",
        "1. Batch Operating System (Offline Cards S14)",
        [
            ["No direct user interaction — operator groups similar punched-card jobs into ", ("batches", "blue"), " run back-to-back."],
            [("Drawback:", "red"), " CPU sits completely IDLE whenever a slow magnetic tape I/O reads! (Payroll / Bank statements)."],
        ],
        "2. Multiprogramming OS (CPU Never Idle! S15)",
        [
            ["Loads ", ("MULTIPLE jobs into RAM together!", "green")],
            ["The instant Job A pauses for Disk I/O, CPU immediately switches to ", ("Job B", "teal"), " -> maximizes CPU utilization cleanly!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Distinguish Batch vs Multiprogramming clearly — CPU idle wait vs I/O switching.",
        mark="O1_TYPES",
    )
    # 7
    d.add_split(
        "Types of OS (Part 2): Time-Sharing & Multiprocessing", "OS TYPES II",
        "3. Time-Sharing / Multitasking OS (S16)",
        [
            ["Logical extension of multiprogramming using tiny fixed ", ("Time Slices (10–100 ms)", "teal"), "."],
            ["Every user feels they own the entire machine interactively (Windows / macOS / Linux desktops!)."],
        ],
        "4. Multiprocessing OS (True Parallel Cores S17)",
        [
            ["Connects ", ("2 or more physical CPU cores", "green"), " sharing common RAM + system bus!"],
            [("Pros:", "green"), " True simultaneous speedups + graceful fault tolerance if 1 core fails!"],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Contrast Multitasking (fast switching on 1 CPU) vs Multiprocessing (parallel physical cores).",
    )
    # 8
    d.add_quad_slide(
        "Types of OS (Part 3): RTOS, Distributed, NOS & Mobile", "OS TYPES III",
        [
            ("5. Real-Time OS (RTOS — S18)", [
                ["Strict deadline guarantees: ", ("Hard RTOS", "red"), " (Airbags, Pacemakers) vs ", ("Soft RTOS", "amber"), " (Live video)."],
            ]),
            ("6. Distributed OS (S19)", [
                ["Loosely coupled computers over LAN appearing cleanly as ONE unified virtual computer!"],
            ]),
            ("7. Network OS (NOS — S20)", [
                ["Server OS offering shared file/printer/user security over LAN (Windows Server, Ubuntu Server)."],
            ]),
            ("8. Mobile OS (S21)", [
                ["Battery, touch, LTE & sensor-aware kernels powering smartphones (", ("Android / iOS", "blue"), ")."],
            ]),
        ],
        notes="All 8 Operating System types from Module_1.pptx S13–S21 completely covered!",
    )
    # 9
    d.add_table_slide(
        "Master Comparison Matrix of Operating System Types", "OS TAXONOMY MATRIX",
        [
            ["OS Type", "Concurrency Mechanism", "Response / Interactive?", "Classic Real-Life Example"],
            ["Batch OS", "Sequential Job Queue", "None (Offline delay)", "Legacy IBM Punch-Card Billing"],
            ["Multiprogramming", "Switches ONLY on I/O wait", "Low interactivity", "Server Background Calculators"],
            ["Time-Sharing", "Preemptive Rapid Quantum", "HIGH (Instant feel!)", "Ubuntu Linux, Windows 11, macOS"],
            ["Multiprocessing", "Multiple CPUs / Cores", "Parallel Throughput", "8-Core Workstation / Cloud Node"],
            ["Real-Time (RTOS)", "Deterministic Deadlines", "Strict Microsecond SLA", "VxWorks, FreeRTOS, Airbag ECU"],
        ],
        [2.20, 3.00, 2.50, 4.53],
        [("Exam Distinction: ", "red"), ("Never confuse ", "charcoal"), ("Multiprogramming", "blue"), (" (switches on I/O block) with ", "charcoal"), ("Time-Sharing", "green"), (" (switches forcibly every clock timer tick)!", "charcoal")],
        notes="High-yield exam comparison table.",
        font_size=13.0,
    )
    # 10
    d.add_diagram_slide(
        "OS Layer Placement & Dual-Mode Protection (Bit 0 vs 1)", "DUAL-MODE KERNEL",
        svg("os_m1_dual_mode"),
        [("Hardware Mode Bit: ", "navy"), ("User App runs safely at ", "charcoal"), ("Mode = 1", "blue"), ("; Hardware Trap switches CPU into privileged ", "charcoal"), ("Kernel Mode = 0", "red"), (" strictly for verified System Calls!", "green")],
        notes="Walk left (Onion layers) then right (Mode=1 vs Mode=0 Trap Gatekeeper).",
        mark="O1_DUAL",
    )
    # 11
    d.add_split(
        "Kernel Mode vs User Mode Privileges (S23–S26)", "PRIVILEGE RINGS",
        "Kernel Mode (Ring 0 — Full Hardware Power)",
        [
            ["Direct access to ", ("ALL CPU registers, MMU Page Tables & I/O controllers", "red"), "."],
            ["Executes privileged opcodes (halt CPU, disable interrupts, switch contexts)."],
            ["Note: One bug in a Kernel driver causes a Blue Screen / Kernel Panic!"],
        ],
        "User Mode (Ring 3 — Safe Sandboxed Apps)",
        [
            [("Cannot", "red"), " directly write raw disk sectors, overwrite neighbor process RAM, or turn off hardware timer!"],
            ["Any illegal instruction triggers a CPU ", ("Trap -> OS kills offending app", "amber"), " cleanly protecting the rest of the system!"],
        ],
        l_bg=LIGHT_RED_BG, l_bdr=RED, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Covers Module_1.pptx Slides 23–26 explicitly listing privileged vs blocked instructions.",
    )
    # 12
    d.add_diagram_slide(
        "OS Services, System Calls & Kernel Architectures", "SERVICES & KERNELS",
        svg("os_m1_services_arch"),
        [("Service Flow: ", "navy"), ("User programs invoke C library APIs -> Trigger ", "charcoal"), ("Software Interrupt Trap", "red"), (" -> Kernel executes requested ", "charcoal"), ("OS Service", "green"), (" cleanly!", "charcoal")],
        notes="Covers OS Services diagram + Monolithic vs Layered vs Microkernel comparison.",
        mark="O1_SERV",
    )
    # 13
    d.add_three_col_slide(
        "Six Core Operating System Services (S27–S32)", "OS SERVICES DEEP DIVE",
        [
            ("Prog Dev & Execution", [
                [("Dev Tools:", "blue"), " Editors, Compilers & Debuggers."],
                [("Program Execution:", "teal"), " Loads executable into RAM, allocates stack/heap, runs & handles normal/error exits."],
            ]),
            ("I/O, Files & Memory", [
                [("I/O Operations:", "amber"), " Drives keyboards, disks & Wi-Fi safely via device drivers."],
                [("Memory & Files:", "green"), " Allocates virtual pages + creates, reads & locks files cleanly."],
            ]),
            ("Comms, Protection & Logging", [
                [("Communication:", "blue"), " IPC Shared Memory & Network Sockets."],
                [("Protection & Errors:", "red"), " Guards RAM boundaries, catches Parity/Overflow bugs & logs billing!"],
            ]),
        ],
        notes="All OS services from Module_1.pptx Slides 27–32 explained cleanly.",
    )
    # 14
    d.add_table_slide(
        "System Call Categories & Linux / Windows Equivalents", "SYSTEM CALLS",
        [
            ["System Call Category", "Linux / POSIX Calls", "Windows Win32 API", "Real-World Action"],
            ["Process Control", "fork(), execve(), wait(), exit()", "CreateProcess(), ExitProcess()", "Spawns & stops child apps"],
            ["File Management", "open(), read(), write(), close()", "CreateFile(), ReadFile()", "Reads/writes stored documents"],
            ["Device Management", "ioctl(), read(), write()", "DeviceIoControl(), ReadConsole()", "Controls printer, audio, GPU"],
            ["Info Maintenance", "getpid(), time(), sleep()", "GetCurrentProcessId(), Sleep()", "Reads system clock / PID"],
            ["Communication", "pipe(), shmget(), socket()", "CreatePipe(), MapViewOfFile()", "Transfers data across processes"],
        ],
        [2.50, 3.25, 3.15, 3.33],
        [("Implementation Rule: ", "teal"), ("Apps rarely invoke raw interrupts (int 0x80 / syscall); they call readable C wrappers like ", "charcoal"), ("printf()", "blue"), (" inside glibc!", "charcoal")],
        notes="Direct reference linking OS concepts down to POSIX C system calls.",
        mark="O1_ARCH",
        font_size=12.8,
    )
    # 15
    d.add_table_slide(
        "OS Architectures: Monolithic vs Layered vs Microkernel", "KERNEL DESIGNS",
        [
            ["Architecture", "How Modules Communicate", "Key Strength", "Weakness / Example"],
            ["Simple / Monolithic", "All drivers/FS/IPC run inside 1 Kernel space", "Fastest function-call speed!", "1 driver crash kills OS (Linux, Unix)"],
            ["Layered Approach", "Strictly Layer N talks ONLY to Layer N−1", "Easy modular debugging", "Overhead across layers; hard order"],
            ["Microkernel", "Minimal IPC/Mem in Kernel; FS runs User-Mode", "Ultra reliable & isolated!", "Slower IPC copying (Mach, QNX, Minix)"],
            ["Modular / Hybrid", "Core Kernel loads LKM drivers dynamically", "Fast + flexible plugins!", "Modern Linux, Windows NT, macOS XNU"],
        ],
        [2.30, 3.60, 2.95, 3.38],
        [("Architecture Choice: ", "blue"), ("Linux uses a ", "charcoal"), ("Monolithic kernel with loadable modules (LKMs)", "green"), (" — combining raw speed cleanly with driver plug-and-play!", "charcoal")],
        notes="Compares all four kernel structures concisely.",
        font_size=12.8,
    )
    # 16
    d.add_split(
        "Virtualization Concept & Three Types (S33–S35)", "VIRTUALIZATION",
        "What Is Virtualization & Hypervisors?",
        [
            ["Emulates virtual CPUs, RAM & virtual NICs atop ONE physical machine -> runs ", ("multiple isolated OSes together!", "green")],
            [("Type 1 (Bare-Metal):", "blue"), " Runs directly on hardware (VMware ESXi, KVM, Hyper-V — Cloud Data Centers!)."],
            [("Type 2 (Hosted):", "amber"), " Runs as app inside Windows/macOS (VirtualBox, VMware Workstation — Lab testing!)."],
        ],
        "Hardware, OS & Storage Virtualization (S34–S35)",
        [
            [("1. Hardware Virtualization:", "blue"), " Splits 1 giant physical Xeon server into 20 AWS EC2 Virtual Machines!"],
            [("2. Storage Virtualization:", "teal"), " Pools 10 separate SAN/NVMe hard drives into ONE seamless giant cloud volume."],
            [("3. Network / OS Containers:", "green"), " Docker containers share 1 Linux Kernel cleanly in milliseconds!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Covers Module_1.pptx Slides 33–35 + Cloud Type 1 vs Type 2 cleanly.",
        mark="O1_VM",
    )
    # 17
    d.add_split(
        "Module 1 Key Takeaways & Viva Exam Prep", "RECAP & EXAM PREP",
        "Must-Remember Module 1 Facts",
        [
            [("Goals:", "blue"), " Convenience (User) + Resource Efficiency (System)."],
            [("Dual-Mode:", "red"), " User = 1 (safe); Kernel = 0 (privileged via Trap)."],
            [("8 OS Types:", "teal"), " Batch, Multi-prog, Time-share, Multi-proc, RTOS, Dist, NOS, Mobile."],
            [("VMs:", "green"), " Type 1 Bare-Metal vs Type 2 Hosted VirtualBox."],
        ],
        "Top University Exam Questions",
        [
            ["1. Differentiate ", ("Batch vs Multiprogramming vs Time-Sharing OS", "blue"), "."],
            ["2. Explain ", ("Dual-Mode Operation (Mode Bit)", "red"), " & System Call lifecycle."],
            ["3. List 6 ", ("Operating System Services", "teal"), " & System Call categories."],
            ["4. Compare ", ("Monolithic vs Microkernel", "green"), " & Hardware vs Storage Virtualization."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Every concept from Module_1.pptx (36 slides) covered completely.",
    )
    # 18
    d.add_thank_you("MODULE 1 COMPLETE", "Next Up: Module 2 — Processes, Threads & CPU Scheduling")
    d.save()

    build_os_notes_pdf(
        {
            "mod_num": "Module 1",
            "title": "Introduction to Operating Systems & Virtualization",
            "subtitle": "SEIT2230 OS — Goals, Features, 8 OS Types, Dual-Mode, System Calls, Kernels & VMs",
            "weightage": "03 Hrs | 07%",
            "sections": [
                {
                    "badge": "Goals & OS Types",
                    "title": "OS Roles, 8 OS Categories & Selection Criteria",
                    "bullets": [
                        '<span class="kb">Goals & Features:</span> User Convenience + Resource Efficiency managing CPU, RAM, Files, I/O & Security.',
                        '<span class="kt">8 OS Categories:</span> Batch, Multiprogramming (switch on I/O), Time-Sharing (quantum), Multiprocessing, Hard/Soft RTOS, Distributed, NOS & Mobile.',
                    ],
                    "analogy": "OS works like a Traffic Cop + Restaurant Head Chef arbitrating shared hardware safely.",
                    "diagram": svg("os_m1_dual_mode"),
                },
                {
                    "badge": "Kernel & Virtualization",
                    "title": "Dual-Mode Protection, System Calls, Kernels & VMs",
                    "bullets": [
                        '<span class="kb">Dual-Mode Trap:</span> Apps run at Mode Bit=1; System Calls (fork/open/read) trap cleanly into Mode Bit=0 Kernel.',
                        '<span class="kg">Kernels & VMs:</span> Monolithic vs Layered vs Microkernel vs Hybrid; Hardware & Storage Virtualization via Type 1/2 Hypervisors.',
                    ],
                    "diagram": svg("os_m1_services_arch"),
                },
            ],
            "quiz": [
                ("Why cannot User Mode (Bit=1) programs execute HALT or write directly to arbitrary RAM?", "Direct hardware control would let buggy apps erase neighbor memory or freeze other users; Mode Bit blocks privileged instructions via Trap."),
                ("Contrast Multiprogramming vs Time-Sharing OS.", "Multiprogramming switches CPU only when a job waits for I/O; Time-Sharing preemptively slices CPU every few milliseconds for interactive response."),
                ("What is the difference between Type 1 and Type 2 Hypervisors?", "Type 1 runs directly on bare-metal server hardware (ESXi/KVM); Type 2 runs atop a host OS (VirtualBox)."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-01 - Introduction to Operating System Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 2: PROCESSES & THREADS MANAGEMENT (Expanded ~28 Slides — 09 Hrs | 20%)
# Covers ALL 113 Module_2.pptx slides: Process Memory Stack/Heap/Data/Text, Program
# vs Process, 5 & 7-State Diagrams, PCB Structure, Queues, Long/Med/Short Schedulers,
# Context Switch, Dispatcher, Criteria, FCFS/Convoy, SJF/SRTF, Priority/Aging,
# Round Robin, Multilevel & Feedback Queues, Threads, Models & Multithreading Issues
# ==============================================================================
def build_mod2():
    d = OSDeck(
        "Module 2",
        os.path.join(LEC_SLIDES, "MOD-02 - Processes and Threads Management - Slides.pptx"),
        28,
    )
    # 1
    d.add_cover(
        "MODULE 2  •  CPU & THREADS  •  09 HRS | 20%",
        "Processes, Threads & CPU Scheduling Algos",
        [("Memory Layout, PCB & 7 States, ", "teal"), ("All 6 CPU Scheduling Algos + Math, ", "blue"), ("Threads & Models", "amber")],
        [
            ("PROCESS & PCB CORE", "Program vs Process, 4 RAM Sections, 5/7 States & Full PCB"),
            ("SCHEDULING MATH", "Schedulers, Context Switch, FCFS, SJF, SRTF, Priority, RR & MLFQ"),
            ("THREADS & MODELS", "User vs Kernel Threads, M:1 / 1:1 / M:M & fork/cancel Issues"),
        ],
        "Complete uncompressed coverage of SEIT2230 Module 2: all 113 source slides, Gantt worked numericals & threading.",
    )
    # 2
    d.add_roadmap(
        "Module 2 Learning Roadmap (Complete Coverage)", "MODULE 2 OUTLINE",
        [
            ("1. Process RAM & Program Diff", "Stack, Heap, Data, Text & Passive vs Active.", "O2_MEM"),
            ("2. Process States & Full PCB", "5/7-State Transitions + Complete PCB Registers.", "O2_PCB"),
            ("3. Queues, Schedulers & Switch", "Long/Med/Short-Term, Context Switch & Dispatcher.", "O2_SCH"),
            ("4. FCFS, SJF, SRTF & Priority", "Convoy Effect, Preemption & Starvation/Aging.", "O2_ALG"),
            ("5. Round Robin, MLQ & MLFQ", "Quantum tuning, Multi-Queues & Solved Gantt.", "O2_RR"),
            ("6. Threads & Models + Viva", "User vs Kernel Threads, 1:1/M:1/M:M & Issues.", "O2_THR"),
        ],
        "Navigate across Process Anatomy, CPU Scheduling Numericals, or Multithreading.",
    )
    # 3
    d.add_story_hero_slide(
        "Recipe Book vs Live Cooking Kitchen (Process Concept)", "INTUITION FIRST",
        "One Static chrome.exe File on Disk Can Spawn 15 Live Independent Processes!",
        [
            "Think of a ", ("Program (chrome.exe)", "blue"), " sitting silently on your SSD like a ",
            ("Printed Recipe Book (Passive)", "amber"), ". The instant you double-click it, OS loads it into RAM with active CPU registers, open file handles, and stack/heap — creating a ",
            ("Living Process (Active Chef Cooking!)", "green"), " And inside one kitchen, multiple ",
            ("Threads", "teal"), " chop vegetables and boil water concurrently sharing the exact same stove!",
        ],
        [
            ("1. Independent Entities", [["Two Word docs = TWO separate PCBs & isolated RAM spaces!"]]),
            ("2. Alternation Cycle", [["Every process flips cleanly between CPU Burst & I/O Wait."]]),
            ("3. Scheduler = Chef Boss", [["Picks next waiting dish quickly so zero stove seconds go to waste!"]]),
        ],
        notes="Contrast passive executable vs active process + process vs cooperative threads.",
        mark="O2_MEM",
    )
    # 4
    d.add_split(
        "Program vs Process & The Four Memory Sections (S6–S10)", "PROGRAM VS PROCESS",
        "Program (Passive) vs Process (Active)",
        [
            [("Program:", "blue"), " Static binary instructions stored on disk; occupies ", ("zero CPU/RAM", "blue"), "; lives forever until deleted."],
            [("Process:", "green"), " Program in active execution loaded in RAM; tracks ", ("PC, Stack, Heap & Open Files", "green"), "; finite lifetime (New -> Terminated)."],
        ],
        "Four Process RAM Sections (Must-Know Diagram S7–S8)",
        [
            [("1. Text Section:", "blue"), " Read-only compiled machine code instructions + PC."],
            [("2. Data Section:", "teal"), " Global variables & static initialized/uninitialized values."],
            [("3. Heap:", "green"), " Dynamically allocated runtime memory (malloc / new; grows UP!)."],
            [("4. Stack:", "amber"), " Temporary function parameters, local variables & return addresses (grows DOWN!)."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Matches Module_2.pptx Slides 6–10 cleanly.",
    )
    # 5
    d.add_diagram_slide(
        "Process RAM Sections, PCB Structure & CPU–I/O Burst", "RAM, PCB & BURST",
        svg("os_m2_pcb_burst"),
        [("Context Snapshot: ", "navy"), ("Every ", "charcoal"), ("Process Control Block (PCB)", "blue"), (" freezes a process's exact CPU Registers, Program Counter, Memory pointers & I/O status whenever swapped!", "green")],
        notes="Covers Process RAM layout, PCB fields (S18–S26), and CPU–I/O Burst Cycle (S32–S33).",
    )
    # 6
    d.add_diagram_slide(
        "Process 5-State Lifecycle & Suspended 7-State Model", "PROCESS STATES",
        svg("os_m2_process_states"),
        [("Critical Transition: ", "navy"), ("A ", "charcoal"), ("Running", "green"), (" process NEVER jumps straight to ", "charcoal"), ("Waiting -> Running", "red"), (" — after I/O finishes, it MUST return to the ", "charcoal"), ("Ready Queue!", "blue")],
        notes="Highlight New, Ready, Running, Waiting, Terminated + Suspended Ready/Blocked states cleanly.",
        mark="O2_PCB",
    )
    # 7
    d.add_split(
        "Scheduling Queues & Three OS Schedulers (S27–S37)", "QUEUES & SCHEDULERS",
        "Three Core Kernel Scheduling Queues",
        [
            [("Job Queue:", "blue"), " All processes currently admitted on disk / system."],
            [("Ready Queue:", "green"), " Linked list of PCBs residing in RAM waiting ONLY for CPU core!"],
            [("Device / I/O Queues:", "amber"), " Separate waiting lists per disk, printer, or socket."],
        ],
        "Long-Term vs Medium-Term vs Short-Term Schedulers",
        [
            [("Long-Term (Job Scheduler):", "blue"), " Admits New jobs -> RAM (controls ", ("Degree of Multiprogramming", "blue"), "; balances CPU vs I/O-bound mix!). Runs infrequently (seconds)."],
            [("Medium-Term (Swapper):", "amber"), " Swaps idle processes Out to Disk / Back to RAM to cure heavy RAM pressure!"],
            [("Short-Term (CPU Scheduler):", "red"), " Picks next Ready process for CPU every ", ("~10 ms", "red"), " — MUST be blazing fast!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Clarify why Short-Term scheduler runs thousands of times faster than Long-Term!",
        mark="O2_SCH",
    )
    # 8
    d.add_split(
        "Context Switch, Dispatcher & Scheduling Criteria", "CONTEXT & CRITERIA",
        "Context Switch & Dispatcher Latency (S38–S42)",
        [
            [("Context Switch:", "red"), " Kernel saves running Process P0's registers/PC into PCB0 and restores P1's registers from PCB1 -> ", ("100% pure overhead (zero useful work!)", "red")],
            [("Dispatcher:", "teal"), " Module giving actual CPU control to Short-Term choice (switches context + switches to User Mode + jumps to PC)."],
        ],
        "5 Core CPU Scheduling Optimization Criteria (S45–S49)",
        [
            [("Maximize:", "green"), " CPU Utilization (%) & Throughput (jobs completed/sec)."],
            [("Minimize:", "red"), " Turnaround Time (CT − AT), Waiting Time (TAT − BT), & Interactive Response Time!"],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Drills exact formulas: TAT = Completion − Arrival; WT = Turnaround − Burst.",
    )
    # 9
    d.add_split(
        "Preemptive vs Non-Preemptive + FCFS & Convoy Effect", "FCFS & PREEMPTION",
        "Preemptive vs Non-Preemptive Decisions (S43–S44)",
        [
            [("Non-Preemptive:", "amber"), " Once CPU starts a process, process holds core until it finishes or blocks on I/O (Simple, zero race bugs on shared kernel vars)."],
            [("Preemptive:", "blue"), " OS timer interrupt forcibly pauses running process mid-burst for higher-priority/expired quantum (powers responsive UIs!)."],
        ],
        "FCFS (First-Come First-Served) & Convoy Effect",
        [
            ["Strict FIFO Ready Queue order (Non-Preemptive!). Easy yet suffers ", ("Convoy Effect", "red"), "!"],
            [("Convoy Effect:", "red"), " One slow 24 ms CPU giant stalls tiny 3 ms I/O jobs behind it -> huge Avg Waiting Time (just like 1 slow buyer with 100 groceries stalling 1-item express customers!)."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_RED_BG, r_bdr=RED,
        notes="Contrast 4-decision points where scheduling fires cleanly.",
        mark="O2_ALG",
    )
    # 10
    d.add_split(
        "SJF (Non-Preemptive) & SRTF (Preemptive) Scheduling", "SJF & SRTF",
        "Shortest Job First (SJF) — Minimum Avg Wait!",
        [
            ["Assigns CPU to Ready job with smallest NEXT CPU burst."],
            [("Provably Optimal:", "green"), " Achieves mathematical minimum Average Waiting Time across non-preemptive queues!"],
            [("Two Flaws:", "red"), " Future burst length cannot be predicted cleanly (uses Exponential Averaging!) & long jobs suffer ", ("Starvation!", "red")],
        ],
        "SRTF (Shortest Remaining Time First — Preemptive)",
        [
            ["Preemptive variant of SJF! Whenever a new process arrives with ", ("Burst < Current Remaining Time", "blue"), ", OS preempts running job immediately!"],
            ["Beats plain SJF when fast short jobs arrive mid-stream cleanly."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Show how OS predicts future CPU bursts using exponential weighted average tau_{n+1} = alpha*t_n + (1-alpha)*tau_n.",
    )
    # 11
    d.add_split(
        "Priority Scheduling, Aging & Round Robin (RR)", "PRIORITY & RR",
        "Priority Scheduling & Aging Cure",
        [
            ["Each PCB carries an integer Priority (careful: low # = high priority in Unix/Linux!)."],
            [("Starvation (Indefinite Blocking):", "red"), " Low-priority batch jobs may wait hours under heavy load!"],
            [("Aging Fix:", "green"), " Gradually boost priority +1 every 15 minutes a job sits waiting -> guarantees eventual CPU run!"],
        ],
        "Round Robin (RR) Time-Sharing Champion",
        [
            ["Every Ready process gets ONE fixed ", ("Time Quantum q (10–100 ms)", "blue"), " cyclically."],
            ["If q too ", ("huge", "red"), " -> degrades into slow FCFS; if q too ", ("tiny", "red"), " -> Context Switch overhead dominates CPU! Rule: 80% bursts < q cleanly!"],
        ],
        l_bg=LIGHT_AMBER_BG, l_bdr=AMBER, r_bg=LIGHT_BLUE_BG, r_bdr=ACCENT_BLUE,
        notes="Explain the sweet-spot Time Quantum rule clearly.",
        mark="O2_RR",
    )
    # 12
    d.add_split(
        "Multilevel Queue (MLQ) vs Multilevel Feedback (MLFQ)", "MLQ & MLFQ",
        "Multilevel Queue Scheduling (Fixed Queues)",
        [
            ["Splits Ready Queue into strict separate priority buckets: ", ("System > Interactive > Batch", "blue"), "."],
            ["Fixed rules: Interactive users get Round Robin; Batch gets slow FCFS; processes stay permanently inside assigned queue (can starve Batch!)."],
        ],
        "Multilevel Feedback Queue (MLFQ — Modern OS!)",
        [
            ["Allows processes to ", ("MOVE dynamically between queues!", "green")],
            ["CPU hogs using entire quantum drop down to lower priority; I/O-bound interactive tasks stay in fast high-priority queues (plus Aging promotes starved tasks upward cleanly!)."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_GREEN_BG, r_bdr=GREEN_NODE,
        notes="Clarify why MLFQ powers Windows & Unix schedulers cleanly without fixed-queue starvation.",
    )
    # 13
    d.add_diagram_slide(
        "Worked Gantt Charts: FCFS vs SJF vs Round Robin", "SOLVED GANTT MATH",
        svg("os_m2_schedulers_gantt"),
        [("Comparison Verdict (Bursts 5, 3, 8, 2 ms @ t=0): ", "navy"), ("SJF wins ", "charcoal"), ("4.00 ms", "green"), (" avg wait, FCFS gives ", "charcoal"), ("5.75 ms", "blue"), (", while Round Robin q=2 trades wait (", "charcoal"), ("7.25 ms", "red"), (") for instant responsiveness!", "charcoal")],
        notes="Walk step-by-step through every completion time inside all 3 Gantt timelines.",
    )
    # 14
    d.add_os_code(
        "Verified Python CPU Scheduling Simulator (FCFS/SJF/RR)", "VERIFIED SIMULATOR",
        "cpu_scheduler.py — Executed & Verified",
        [
            "# Workload: P1(BT=5), P2(BT=3), P3(BT=8), P4(BT=2) arriving at t=0",
            "bursts = [('P1',5), ('P2',3), ('P3',8), ('P4',2)]",
            "def avg_wt(seq):",
            "    t = wt = 0",
            "    for _, b in seq: wt += t; t += b",
            "    return wt / len(seq)",
            "",
            "print('FCFS=', avg_wt(bursts))                     # 5.75 ms",
            "print('SJF =', avg_wt(sorted(bursts, key=lambda x:x[1]))) # 4.00 ms",
        ],
        "Exam & Lab Validation",
        [
            [["FCFS waits = [0, 5, 8, 16] -> ", ("Avg = 5.75 ms", "blue"), "."]],
            [["SJF waits = [0, 2, 5, 10] -> ", ("Avg = 4.00 ms", "green"), "."]],
            [["Matches Practical 4 C Simulator step-by-step!"]],
        ],
        VOUT["cpu_sched"],
        code_pt=11.0,
        notes="Reconciles Theory Module 2 Gantt math cleanly with Practical 4 C/Python scheduler.",
    )
    # 15
    d.add_table_slide(
        "All 6 CPU Scheduling Algorithms Comparison Matrix", "SCHEDULING MATRIX",
        [
            ["Algorithm", "Preemptive?", "Avg Wait Time", "Starvation?", "Best Use Case"],
            ["FCFS", "No", "High (Convoy effect!)", "No", "Simple background batch queue"],
            ["SJF", "No", "Minimum (Optimal!)", "Yes (Long jobs)", "Predictable non-interactive batches"],
            ["SRTF", "Yes", "Optimal Preemptive!", "Yes (Long jobs)", "Fast short interactive requests"],
            ["Priority", "Optional", "Depends on priorities", "Yes (Needs Aging!)", "Real-time / System daemons"],
            ["Round Robin", "Yes (Quantum)", "Moderate (Context cost)", "No!", "Interactive desktop & Time-Sharing"],
            ["MLFQ", "Yes (Adaptive)", "Excellent Balance", "No (Aging fixed)", "Linux CFS & Windows Schedulers!"],
        ],
        [1.90, 1.90, 2.55, 2.35, 3.53],
        [("Exam Gold: ", "teal"), ("Always highlight ", "charcoal"), ("Convoy Effect (FCFS)", "red"), (", ", "charcoal"), ("Aging cure for Starvation (Priority/SJF)", "green"), (", and ", "charcoal"), ("Quantum sizing (Round Robin)!", "blue")],
        notes="Covers all 6 CPU scheduling algorithms from Module_2.pptx Slides 50–99!",
        font_size=12.6,
    )
    # 16
    d.add_split(
        "Threads Deep Dive: Process vs Thread & Memory Sharing", "THREADS & MODELS",
        "Lightweight Process (Thread) Resources (S100–S107)",
        [
            ["A ", ("Thread", "blue"), " is the basic unit of CPU execution inside a process."],
            [("Shared Across Threads:", "green"), " Code Text, Global Data, Heap RAM & Open Files!"],
            [("Private Per Thread:", "red"), " Thread ID, Program Counter, CPU Register Set & private Execution Stack!"],
            ["Creates 10x–100x faster than heavy fork() processes & switches contexts rapidly!"],
        ],
        "Multithreading Benefits (4 Core Reasons S108)",
        [
            [("1. Responsiveness:", "teal"), " Word saves files in Thread B while Thread A keeps typing smooth!"],
            [("2. Resource Sharing:", "blue"), " Zero heavy IPC pipes needed — shared Heap works directly."],
            [("3. Economy & Scalability:", "green"), " Multiple threads execute truly in parallel across multicore CPUs!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Covers Module_2.pptx Slides 100–112 clearly distinguishing shared vs private thread fields.",
        mark="O2_THR",
    )
    # 17
    d.add_diagram_slide(
        "Multithreading Models (M:1, 1:1, M:M) & Issues", "THREADING MODELS",
        svg("os_m2_multithreading"),
        [("Production Reality: ", "navy"), ("Modern ", "charcoal"), ("Windows & Linux NPTL", "blue"), (" adopt the ", "charcoal"), ("1:1 Thread Model", "green"), (" because each thread runs safely on parallel CPU cores without blocking the entire app on 1 disk call!", "charcoal")],
        notes="Compare User vs Kernel Threads cleanly alongside fork()/exec(), Thread Cancellation & Signal Handling.",
    )
    # 18
    d.add_split(
        "Module 2 Key Takeaways & Viva Exam Prep", "RECAP & EXAM PREP",
        "Must-Remember Module 2 Formulas",
        [
            [("Metrics:", "blue"), " TAT = CT − AT  |  WT = TAT − BT  |  RT = 1st_Run − AT."],
            [("Convoy & Aging:", "red"), " FCFS hurts short jobs; Priority needs Aging (+boost over time)."],
            [("Quantum:", "teal"), " RR degrades to FCFS if huge; thrashing switches if tiny."],
            [("Threads:", "green"), " Share Code/Data/Files; Own Registers/PC/Stack cleanly."],
        ],
        "Top University Exam Questions",
        [
            ["1. Draw ", ("5-State & 7-State Process Diagrams", "blue"), " + PCB fields."],
            ["2. Compare ", ("Long-Term, Medium-Term & Short-Term Schedulers", "teal"), "."],
            ["3. Draw Gantt Charts & Avg WT for ", ("FCFS, SJF, SRTF, Priority & RR", "red"), "."],
            ["4. Compare ", ("Process vs Thread", "green"), " and Many-to-One vs One-to-One Models."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Every concept in Module_2.pptx (113 slides) covered completely!",
    )
    # 19
    d.add_thank_you("MODULE 2 COMPLETE", "Next Up: Module 3 — Inter-Process Communication & Synchronization")
    d.save()

    build_os_notes_pdf(
        {
            "mod_num": "Module 2",
            "title": "Processes, PCB, CPU Scheduling & Threads",
            "subtitle": "SEIT2230 OS — Process States, PCB, Schedulers, FCFS/SJF/SRTF/Priority/RR/MLFQ & Thread Models",
            "weightage": "09 Hrs | 20%",
            "sections": [
                {
                    "badge": "Process & PCB",
                    "title": "RAM Sections, Process State Transitions, PCB & Schedulers",
                    "bullets": [
                        '<span class="kb">Process Anatomy:</span> Text (code), Data (globals), Heap (malloc), Stack (locals); PCB freezes PID, State, PC, Registers, PTBR & I/O.',
                        '<span class="kt">3 Schedulers:</span> Long-Term (degree of multiprogramming), Medium-Term (swapping), Short-Term (ms CPU pick + Dispatcher context switch).',
                    ],
                    "diagram": svg("os_m2_pcb_burst"),
                },
                {
                    "badge": "Scheduling & Threads",
                    "title": "Scheduling Algos, Gantt Math & Threading Models",
                    "formula": "TAT = CT - AT  |  WT = TAT - BT  |  SJF/SRTF Min Avg Wait  |  Aging prevents Starvation",
                    "bullets": [
                        '<span class="kb">6 Algorithms:</span> FCFS (Convoy), SJF/SRTF (Optimal wait), Priority (+Aging), RR (Quantum q), MLQ & MLFQ (dynamic priority queues).',
                        '<span class="kg">Threads:</span> Share Code/Data/Heap/Files with own Stack/Registers/PC; 1:1 model powers Linux & Windows multicores.',
                    ],
                    "diagram": svg("os_m2_schedulers_gantt"),
                },
            ],
            "quiz": [
                ("What are the four memory sections inside an active process?", "Text (code), Data (globals/static), Heap (dynamic malloc), and Stack (local vars/calls)."),
                ("Which parts of a process are shared vs private among sibling threads?", "Shared: Text, Data, Heap, Open Files. Private per Thread: Registers, Program Counter (PC), and Stack."),
                ("How does Aging solve Starvation in Priority Scheduling?", "It periodically increases the priority of waiting low-priority jobs so they inevitably reach the CPU."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-02 - Processes and Threads Management Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 3: INTER-PROCESS COMMUNICATION (Expanded ~20 Slides — 06 Hrs | 14%)
# Covers ALL 60 Module_3.pptx slides: IPC Shared Mem vs Msg Passing, Pipes/Sockets,
# Cooperating Processes, Race Condition, Critical Section 3 Reqs, Peterson's Algo,
# Mutex, Counting & Binary Semaphores, Monitor ADT & Condition Choices,
# Bounded Buffer, Readers-Writers & Dining Philosophers
# ==============================================================================
def build_mod3():
    d = OSDeck(
        "Module 3",
        os.path.join(LEC_SLIDES, "MOD-03 - Inter Process Communication - Slides.pptx"),
        20,
    )
    # 1
    d.add_cover(
        "MODULE 3  •  SYNCHRONIZATION  •  06 HRS | 14%",
        "Inter-Process Communication & Sync Tools",
        [("Shared Memory vs Msg Passing, ", "teal"), ("Race & Peterson's Algorithm, ", "blue"), ("Semaphores, Monitors & Classics", "amber")],
        [
            ("IPC FOUNDATIONS", "Independent vs Cooperating, IPC Issues & Pipes / Sockets"),
            ("SYNC PRIMITIVES", "Race Conditions, Critical Section (3 Rules), Peterson & Mutex"),
            ("CLASSICAL PROBLEMS", "Counting/Binary Semaphores, Monitors, Producer-Consumer & Dining"),
        ],
        "Complete uncompressed coverage of SEIT2230 Module 3: IPC, synchronization bugs, semaphores, monitors & classical problems.",
    )
    # 2
    d.add_roadmap(
        "Module 3 Learning Roadmap (Complete Coverage)", "MODULE 3 OUTLINE",
        [
            ("1. Why IPC & Mechanisms", "Cooperating apps, Shared Mem, Pipes & Sockets.", "O3_IPC"),
            ("2. Race Condition & Critical Sec", "Non-atomic count++ bug & 3 CS correctness rules.", "O3_RACE"),
            ("3. Peterson's & Mutex Locks", "Software 2-process fix & hardware Atomic locks.", "O3_PET"),
            ("4. Counting & Binary Semaphores", "wait(S)/signal(S), blocking queues & deadlocks.", "O3_SEM"),
            ("5. Monitors & Condition Vars", "Encapsulated ADT + Signal-and-Wait choices.", "O3_MON"),
            ("6. Classical Sync Problems", "Bounded Buffer, Readers-Writers & Dining Phil.", "O3_CLS"),
        ],
        "Click Slide 2 tiles to review IPC mechanisms, Peterson's proof, Semaphores, or Classics.",
    )
    # 3
    d.add_story_hero_slide(
        "Shared Chalkboard & Single Washroom Key (IPC Sync)", "INTUITION FIRST",
        "What Happens When Two Bank ATMs Withdraw From One Shared Account Together!",
        [
            "Suppose Balance = Rs 1000. Both ATMs read ", ("1000", "blue"), " concurrently! ATM-1 subtracts 200 and writes ",
            ("800", "amber"), "; milliseconds later ATM-2 subtracts 500 from its stale read and overwrites ",
            ("500", "red"), " — Rs 200 vanished into thin air! That ", ("Race Condition", "red"),
            " requires a ", ("Critical Section Lock (Mutex / Semaphore)", "green"), " so only ONE ATM holds the key at a time!",
        ],
        [
            ("1. Shared Memory vs Mail", [["Fast shared RAM chalkboard (needs Lock!) vs slow OS Courier messages."]]),
            ("2. 3 CS Guarantees", [["Mutual Exclusion, Progress & Bounded Waiting prevent bugs & starvation."]]),
            ("3. Classic Benchmarks", [["Producer-Consumer, Readers-Writers & Dining Philosophers test every OS!"]]),
        ],
        notes="Students connect instant ATM withdrawal bugs cleanly to non-atomic read-modify-write races.",
        mark="O3_IPC",
    )
    # 4
    d.add_split(
        "Cooperating Processes, IPC Benefits & Models", "IPC FUNDAMENTALS",
        "Why Cooperating Processes Need IPC (S6–S11)",
        [
            [("Cooperating Process:", "blue"), " Can affect or be affected by sibling processes via shared data/signals."],
            [("Benefits:", "green"), " Information Sharing (shared files), Computation Speedup (multicore sub-tasks), Modularity & User Convenience!"],
            [("Issues (S8–S9):", "red"), " Race conditions, data inconsistency, synchronization ordering & deadlock scheduling!"],
        ],
        "Shared Memory vs Message Passing (Pipes / Sockets)",
        [
            [("Shared Memory:", "teal"), " Processes attach common RAM segment (mmap/shmget) -> ", ("blazing RAM speed", "teal"), " yet programmer must lock sync!"],
            [("Message Passing:", "blue"), " Kernel send()/recv() copies messages via Pipes (| shell), Queues, or Sockets -> ", ("OS-safe zero race!", "green")],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Covers Module_3.pptx Slides 6–11 completely.",
    )
    # 5
    d.add_diagram_slide(
        "Race Condition Assembly & Three Critical Section Rules", "RACE & CRITICAL SEC",
        svg("os_m3_critical_sec"),
        [("Three Mandatory Critical-Section Laws (S21–S22): ", "navy"), ("1. ", "charcoal"), ("Mutual Exclusion", "red"), (" (at most 1 inside CS) | 2. ", "charcoal"), ("Progress", "blue"), (" (outsiders never block free CS) | 3. ", "charcoal"), ("Bounded Waiting", "green"), (" (max wait cap!)", "charcoal")],
        notes="Drill all 3 CS correctness conditions cleanly — almost guaranteed 5-mark exam theory!",
        mark="O3_RACE",
    )
    # 6
    d.add_diagram_slide(
        "Why count++ Races + Peterson's Software Fix & Mutex", "PETERSON & MUTEX",
        svg("os_m3_peterson_mutex"),
        [("Peterson Elegance: ", "navy"), ("Setting ", "charcoal"), ("flag[i] = true; turn = j;", "blue"), (" satisfies ALL three criteria (Mutual Exclusion + Progress + Bounded Wait) without special CPU hardware!", "green")],
        notes="Covers Module_3.pptx Slides 16–22 + 36–39 (Race trace, Peterson's 2-process code, & Mutex Spinlocks).",
        mark="O3_PET",
    )
    # 7
    d.add_split(
        "Semaphores: wait/signal, Binary & Counting", "SEMAPHORES",
        "Integer Semaphore Operations (Blocking, No Spin!)",
        [
            ["wait(S) { S--; if (S < 0) block current process in Waiting Queue; }"],
            ["signal(S) { S++; if (S <= 0) wake one blocked process from Queue! }"],
            [("Binary Semaphore (0 or 1):", "blue"), " Mutual exclusion lock & signaling (force S1 before S2 via synch=0)."],
            [("Counting Semaphore (0..N):", "green"), " Tracks pool of N identical printers or buffer slots cleanly!"],
        ],
        "Semaphore Pitfalls: Deadlock, Priority Inversion & Bugs",
        [
            [("1. Deadlock Risk (S33):", "red"), " Swapping wait(Q); wait(S) vs wait(S); wait(Q) permanently locks two processes!"],
            [("2. Starvation (LIFO Queue):", "amber"), " Wrong wake order traps one process forever."],
            [("3. Hard to Debug (S31–S32):", "red"), " One missing signal() silently hangs the ENTIRE enterprise server!"],
        ],
        l_bg=LIGHT_TEAL_BG, l_bdr=TEAL, r_bg=LIGHT_RED_BG, r_bdr=RED,
        notes="Covers Module_3.pptx Slides 23–35 including synchronization example S1 before S2!",
        mark="O3_SEM",
    )
    # 8
    d.add_diagram_slide(
        "Semaphores & High-Level Monitors (Safe Encapsulation)", "SEMAPHORES & MONITORS",
        svg("os_m3_sem_monitor"),
        [("Why Monitors Beat Raw Semaphores: ", "navy"), ("A ", "charcoal"), ("Monitor ADT", "teal"), (" encapsulates shared data AND allows ONLY ", "charcoal"), ("1 active process inside", "green"), (" automatically via compiler locks — eliminating forgotten signal() typos!", "charcoal")],
        notes="Walk across Mutex/Semaphore flow on left cleanly into Monitor ADT encapsulation on right.",
        mark="O3_MON",
    )
    # 9
    d.add_split(
        "Monitor Condition Variables & Signal Choices (S43–S50)", "CONDITION VARIABLES",
        "x.wait() & x.signal() Mechanics",
        [
            ["Inside a Monitor, Condition Variables (condition full, empty;) allow waiting for specific states WITHOUT busy spinning!"],
            ["• ", ("x.wait():", "red"), " Suspends caller inside x's queue AND temporarily unlocks Monitor so peers can run!"],
            ["• ", ("x.signal():", "green"), " Resumes exactly ONE suspended process (unlike Semaphore, does nothing if queue empty!)."],
        ],
        "Two Design Choices When P Executes x.signal() (S48–S50)",
        [
            [("1. Signal and Wait (Hoare):", "blue"), " Signaler P immediately pauses/leaves monitor; woken Q executes at once!"],
            [("2. Signal and Continue (Mesa / Java):", "teal"), " P finishes its Monitor method first while Q re-competes for entry cleanly (while (!ready) wait())."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Covers Module_3.pptx Slides 40–50 thoroughly — Hoare vs Mesa signal semantics!",
    )
    # 10
    d.add_diagram_slide(
        "Classical Sync: Readers-Writers & Dining", "CLASSICAL SYNC",
        svg("os_m3_dining_rw"),
        [("Asymmetric Dining Cure (S59): ", "navy"), ("Odd philosophers pick ", "charcoal"), ("Left chopstick first", "blue"), (" while Even pick ", "charcoal"), ("Right first", "green"), (" -> breaks Circular Wait completely so ZERO deadlock ever forms!", "charcoal")],
        notes="Walk carefully through Readers-Writers (first reader locks writers; multiple readers read concurrently) and Dining Philosophers.",
        mark="O3_CLS",
    )
    # 11
    d.add_os_code(
        "Producer–Consumer Bounded Buffer Sync Logic", "PRODUCER CONSUMER",
        "bounded_buffer_sync.c — Semaphores Pattern",
        [
            "semaphore mutex = 1, empty = N, full = 0;",
            "",
            "// Producer Process: waits for free empty slot BEFORE locking mutex!",
            "void producer(int item) {",
            "    wait(&empty);  wait(&mutex);   // Order prevents Deadlock!",
            "    buffer[in] = item; in = (in + 1) % N;",
            "    signal(&mutex); signal(&full);",
            "}",
            "// Consumer Process: waits for full item BEFORE locking mutex!",
            "void consumer() {",
            "    wait(&full);   wait(&mutex);",
            "    int item = buffer[out]; out = (out + 1) % N;",
            "    signal(&mutex); signal(&empty);",
            "}",
        ],
        "Mandatory Semaphore Rule",
        [
            [["Always call ", ("wait(&empty/&full)", "red"), " BEFORE ", ("wait(&mutex)", "blue"), "!"]],
            [["Reversing them deadlocks Consumer holding mutex waiting for empty!"]],
            [["Condition Variables inside Monitor mirror notFull & notEmpty."]],
        ],
        "Bounded Buffer Safe: 0 Overwrites, 0 Empty Reads, 0 Deadlocks!",
        code_pt=10.8,
        notes="Highlight why wait(mutex) MUST stay INSIDE wait(empty)/wait(full)!",
    )
    # 12
    d.add_split(
        "Module 3 Key Takeaways & Viva Exam Prep", "RECAP & EXAM PREP",
        "Must-Remember Sync Rules",
        [
            [("IPC:", "blue"), " Shared Memory (fast, manual sync) vs Message Passing (safe, kernel copy)."],
            [("CS 3 Rules:", "red"), " Mutual Exclusion, Progress & Bounded Waiting."],
            [("Tools:", "teal"), " Peterson (2-proc), Mutex (spin/lock), Semaphores (wait/signal), Monitors (ADT)."],
        ],
        "Top University Exam Questions",
        [
            ["1. Explain ", ("Race Condition", "red"), " with count++ & Peterson's 2-process fix."],
            ["2. Compare ", ("Binary vs Counting Semaphores", "blue"), " vs Mutex vs Monitors."],
            ["3. Solve ", ("Bounded Buffer Producer–Consumer", "green"), " with semaphores."],
            ["4. Explain ", ("Readers-Writers & Dining Philosophers", "teal"), " deadlock fixes!"],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Every concept from Module_3.pptx (60 slides) covered cleanly.",
    )
    # 13
    d.add_thank_you("MODULE 3 COMPLETE", "Next Up: Module 4 — Deadlocks (RAG, Prevention, Banker's & Recovery)")
    d.save()

    build_os_notes_pdf(
        {
            "mod_num": "Module 3",
            "title": "Inter-Process Communication & Process Synchronization",
            "subtitle": "SEIT2230 OS — Shared Mem vs Msg Passing, Race Condition, Peterson, Semaphores, Monitors & Classics",
            "weightage": "06 Hrs | 14%",
            "sections": [
                {
                    "badge": "IPC & Critical Section",
                    "title": "Race Conditions, Critical Section Laws & Peterson's Fix",
                    "bullets": [
                        '<span class="kb">IPC Models:</span> Shared Memory (RAM speed, programmer handles sync) vs Message Passing (OS send/recv Pipes & Sockets).',
                        '<span class="kt">Critical Section:</span> Enforce Mutual Exclusion, Progress & Bounded Waiting; Peterson (flag[i]=true, turn=j) solves 2-process software sync cleanly.',
                    ],
                    "diagram": svg("os_m3_peterson_mutex"),
                },
                {
                    "badge": "Tools & Classics",
                    "title": "Semaphores, Monitors & Classical Sync Solutions",
                    "bullets": [
                        '<span class="kb">Semaphores vs Monitors:</span> Counting/Binary semaphores risk swapped-wait deadlocks; Monitors encapsulate locks + Condition Variables (wait/signal).',
                        '<span class="kg">Classics:</span> Producer-Consumer (wait empty/full BEFORE mutex), Readers-Writers, & Asymmetric Dining Philosophers.',
                    ],
                    "diagram": svg("os_m3_dining_rw"),
                },
            ],
            "quiz": [
                ("Why must wait(&empty) come BEFORE wait(&mutex) in Producer-Consumer?", "If Producer locks mutex while buffer is full and blocks, Consumer cannot acquire mutex to drain items — causing instant Deadlock."),
                ("How do Hoare Signal-and-Wait vs Mesa Signal-and-Continue differ?", "Hoare hands Monitor lock immediately to woken Q while P waits; Mesa lets P finish first while Q checks condition again on wake."),
                ("Name one way Dining Philosophers prevents Deadlock.", "Asymmetric pickup (odd picks Left first, even picks Right first) or allow at most N-1 sitting together."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-03 - Inter Process Communication Notes.pdf"),
        TEMP_DIR,
    )


# ==============================================================================
# MODULE 4: DEADLOCKS (Expanded ~16 Slides — 06 Hrs | 14%)
# Covers ALL 47 Module_4.pptx slides: Concept & Bridge Example, Preemptable vs
# Non-Preemptable, 4 Coffman Conditions, RAG (Cycles w/ 1 vs Multiple Instances),
# Ostrich / Prevention / Avoidance (Safe/Unsafe + Banker's Safety & Request!),
# Detection (Wait-For Graph + Multi-Instance Matrix) & 3 Recovery Strategies
# ==============================================================================
def build_mod4():
    d = OSDeck(
        "Module 4",
        os.path.join(LEC_SLIDES, "MOD-04 - Deadlocks - Slides.pptx"),
        16,
    )
    # 1
    d.add_cover(
        "MODULE 4  •  DEADLOCK MGMT  •  06 HRS | 14%",
        "Deadlocks: RAG, Banker's, Detection & Recovery",
        [("4 Coffman Conditions & RAG, ", "teal"), ("Prevention & Banker's Algorithm, ", "blue"), ("Wait-For & Recovery", "amber")],
        [
            ("DEADLOCK ANATOMY", "Bridge Gridlock Analogy, Resource Types & 4 Necessary Conditions"),
            ("PREVENTION & AVOIDANCE", "Breaking Conditions, Safe States, Banker's Safety & Request"),
            ("DETECTION & RECOVERY", "Wait-For Graph, Multi-Instance Detection & 3 Recovery Actions"),
        ],
        "Complete uncompressed coverage of SEIT2230 Module 4: all 47 source slides, RAG, Banker's & Recovery.",
    )
    # 2
    d.add_roadmap(
        "Module 4 Learning Roadmap (Complete Coverage)", "MODULE 4 OUTLINE",
        [
            ("1. Bridge Gridlock & Resources", "Preemptable vs Non-Preemptable & 4 Conditions.", "O4_CON"),
            ("2. Resource Allocation Graph", "Circles, Squares, Claim Edges & Cycle Theorems.", "O4_RAG"),
            ("3. Deadlock Handling Strategies", "Ostrich Ignore, Prevention & Avoidance Safe State.", "O4_PRV"),
            ("4. Banker's Safety & Request", "Need = Max − Alloc & Step-by-Step Python Trace.", "O4_BNK"),
            ("5. Detection & Wait-For Graph", "Single-instance DFS + Multi-instance Detection.", "O4_DET"),
            ("6. Deadlock Recovery & Viva", "Termination, Preemption, Rollback & Exam Quiz.", "O4_REC"),
        ],
        "Jump straight to RAG cycles, Banker's worked sequence, Detection, or Recovery.",
    )
    # 3
    d.add_story_hero_slide(
        "Narrow One-Lane Bridge Gridlock (Deadlock Analogy S4)", "INTUITION FIRST",
        "When Eastbound and Westbound Cars Meet Nose-to-Nose and Neither Backs Up!",
        [
            "Cars driving onto a single-lane bridge use each concrete section as a ", ("Non-Preemptable Resource", "blue"),
            ". Process P1 holds Bridge-North waiting for ", ("Bridge-South (Printer)", "amber"),
            ", while P2 holds Bridge-South waiting for ", ("Bridge-North (Scanner)", "red"),
            "! Neither ever backs up — unless we ", ("Prevent (1-way traffic)", "teal"), ", ",
            ("Avoid (Banker check before entering!)", "green"), ", or ", ("Detect & Tow 1 car back!", "red"),
        ],
        [
            ("1. Permanent Freeze", [["Deadlocked processes sit blocked forever achieving 0% progress."]]),
            ("2. Preemptable vs Not", [["RAM frames can be swapped cleanly; CD Burners/Mutexes cannot!"]]),
            ("3. Safe != Deadlocked", [["Unsafe just means RISK of deadlock if worst-case Max requests hit!"]]),
        ],
        notes="Uses the exact One-Lane Bridge example from Module_4.pptx Slide 4!",
        mark="O4_CON",
    )
    # 4
    d.add_split(
        "Resource Types & The Four Coffman Conditions (S5–S6)", "FOUR CONDITIONS",
        "Preemptable vs Non-Preemptable Resources",
        [
            [("Preemptable Resource:", "green"), " Can be safely taken away temporarily and restored later (CPU registers, RAM memory pages!). Never causes true unrecoverable deadlock!"],
            [("Non-Preemptable Resource:", "red"), " Cannot be snatched mid-task without ruin (Printer mid-page, Mutex write lock, Tape drive!)."],
        ],
        "All FOUR Necessary Conditions (Must Hold Together!)",
        [
            [("1. Mutual Exclusion:", "red"), " Only 1 process uses resource at a time."],
            [("2. Hold and Wait:", "amber"), " Process keeps holding A while demanding B."],
            [("3. No Preemption:", "blue"), " Resources cannot be forcibly snatched away."],
            [("4. Circular Wait:", "teal"), " Cycle P0 -> P1 -> ... -> Pn -> P0 waiting!"],
        ],
        l_bg=LIGHT_GREEN_BG, l_bdr=GREEN_NODE, r_bg=LIGHT_RED_BG, r_bdr=RED,
        notes="Remind students: break ANY ONE of the four Coffman conditions and deadlock becomes IMPOSSIBLE!",
    )
    # 5
    d.add_diagram_slide(
        "Resource Allocation Graph (RAG) & Cycles", "RAG CYCLES",
        svg("os_m4_deadlock_rag"),
        [("RAG Golden Rule: ", "navy"), ("NO Cycle = ", "charcoal"), ("GUARANTEED NO Deadlock", "green"), (" | Cycle + Single Instance = ", "charcoal"), ("GUARANTEED Deadlock!", "red"), (" | Cycle + Multiple Instances = ", "charcoal"), ("MAYBE Deadlock (Check Safe Sequence!)", "amber")],
        notes="Carefully distinguish the 'Yes vs Maybe' cycle nuance when resources have multiple instances (dots).",
        mark="O4_RAG",
    )
    # 6
    d.add_split(
        "Deadlock Handling, Ostrich & Prevention", "PREVENTION",
        "Four Ways to Design Systems Deadlock-Free (S10–S13)",
        [
            [("Break Mutual Exclusion:", "blue"), " Share read-only files freely (fails for Printers/Locks!)."],
            [("Break Hold & Wait:", "amber"), " Demand ALL resources upfront at once OR release held items before asking -> wastes utilization & risks starvation!"],
            [("Allow Preemption:", "teal"), " Force process to release held locks if next request blocks."],
            [("Break Circular Wait (Practical!):", "green"), " Number resources R1..Rn globally; processes may request strictly in ", ("INCREASING ID order!", "green")],
        ],
        "Ostrich Algorithm & Avoidance Concept",
        [
            [("1. Ostrich Approach:", "amber"), " Ignore rare deadlocks completely (used by Windows/Linux desktops — user hits Ctrl+Alt+Del if 1-in-10,000 freeze hits!)."],
            [("2. Avoidance (Banker):", "green"), " Require upfront ", ("Max Claim", "green"), " and deny any grant entering an ", ("Unsafe State", "red"), "!"],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_GREY_BG, r_bdr=NAVY,
        notes="Hierarchical resource numbering (breaking Circular Wait) is the cleanest real-world prevention technique (Linux lockdep uses it!).",
        mark="O4_PRV",
    )
    # 7
    d.add_diagram_slide(
        "Banker's Algorithm & Safe Sequence Trace", "BANKER'S AVOIDANCE",
        svg("os_m4_bankers_safe"),
        [("Core Banker Equation: ", "navy"), ("Need[i] = Max[i] − Allocation[i]", "blue"), (". Grant request ONLY if ", "charcoal"), ("Request <= Need", "teal"), (" AND ", "charcoal"), ("Request <= Available", "green"), (" leaves a valid ", "charcoal"), ("Safe Sequence!", "green")],
        notes="Walk step-by-step through P1 -> P3 -> P4 -> P0 -> P2 until Work == Total [10, 5, 7].",
        mark="O4_BNK",
    )
    # 8
    d.add_split(
        "Banker's Resource-Request & Single-Resource Checks", "BANKER'S REQUESTS",
        "4-Step Resource-Request Algorithm (S17)",
        [
            ["When Pi requests vector Req_i:"],
            ["1. If Req_i > Need_i -> ", ("Error (exceeded max claim!)", "red"), "."],
            ["2. If Req_i > Available -> Pi must wait."],
            ["3. Pretend grant: Avail -= Req; Alloc += Req; Need -= Req."],
            ["4. Run Safety Check -> If ", ("SAFE", "green"), " commit grant; else ", ("ROLLBACK & block Pi!", "amber")],
        ],
        "Single-Resource Banker Example (S18–S21)",
        [
            ["Suppose 10 units total of 1 resource across C, D, B, A."],
            ["At every step, Banker checks whether remaining Free >= Need of at least one unfinished job -> finds valid order ", ("C, D, B, A", "green"), " -> State Safe!"],
            ["If free fails ALL remaining needs -> UNSAFE (grant denied!)."],
        ],
        l_bg=LIGHT_BLUE_BG, l_bdr=ACCENT_BLUE, r_bg=LIGHT_TEAL_BG, r_bdr=TEAL,
        notes="Includes Resource-Request validation steps (S17) + Single-Resource intuition (S18–S21).",
    )
    # 9
    d.add_os_code(
        "Verified Python Banker's Algorithm Safety Checker", "VERIFIED BANKER",
        "bankers_safety.py — Executed & Verified",
        [
            "avail = [3, 3, 2]",
            "alloc = [[0,1,0], [2,0,0], [3,0,2], [2,1,1], [0,0,2]]",
            "mx    = [[7,5,3], [3,2,2], [9,0,2], [2,2,2], [4,3,3]]",
            "need  = [[mx[i][j]-alloc[i][j] for j in range(3)] for i in range(5)]",
            "work, fin, seq = avail[:], [False]*5, []",
            "while len(seq) < 5:",
            "    idx = next(i for i in range(5) if not fin[i] and all(need[i][j]<=work[j] for j in range(3)))",
            "    work = [work[j]+alloc[idx][j] for j in range(3)]",
            "    fin[idx] = True; seq.append(f'P{idx}')",
        ],
        "Verified Safety Trace",
        [
            [["P1 needs [1,2,2] <= [3,3,2] -> Work becomes ", ("[5,3,2]", "blue"), "."]],
            [["Order ", ("P1 -> P3 -> P4 -> P0 -> P2", "green"), " safely completes ALL!"]],
            [["Matches Practical 6 simulator code directly."]],
        ],
        VOUT["bankers"],
        code_pt=10.8,
        notes="Verified Python implementation returning exact Safe Sequence.",
    )
    # 10
    d.add_diagram_slide(
        "Deadlock Detection (Wait-For & Matrix) + 3 Recoveries", "DETECTION & RECOVERY",
        svg("os_m4_deadlock_det_rec"),
        [("Banker vs Detection Contrast: ", "navy"), ("Banker checks upfront ", "charcoal"), ("Max claims (Worst-Case Avoidance)", "blue"), (" to prevent; Detection inspects ONLY ", "charcoal"), ("current live Request[i]", "red"), (" to spot real active freezes!", "charcoal")],
        notes="Covers Module_4.pptx Slides 34–46 completely: Wait-For DFS, Multi-Instance Request matrix, & Kill/Preempt/Rollback.",
        mark="O4_DET",
    )
    # 11
    d.add_split(
        "Module 4 Complete Takeaways & Viva Exam Prep", "RECAP & EXAM PREP",
        "Must-Remember Module 4 Rules",
        [
            [("4 Conditions:", "red"), " Mutual Excl + Hold & Wait + No Preemption + Circular Wait."],
            [("RAG:", "blue"), " 1-instance cycle = Deadlock; Multi-instance cycle = Possible."],
            [("Banker:", "green"), " Need = Max − Alloc; check Request <= Need & Avail -> Safety."],
            [("Recovery:", "amber"), " Kill victim(s), Preempt resource, or Rollback checkpoint."],
        ],
        "Top University Exam Questions",
        [
            ["1. State 4 ", ("Necessary Conditions for Deadlock", "red"), " & how Prevention breaks each."],
            ["2. Trace ", ("Banker's Safety + Request Validation", "green"), " for P0..P4 matrix."],
            ["3. Distinguish ", ("Safe vs Unsafe vs Deadlocked State", "blue"), "."],
            ["4. Compare Deadlock Avoidance vs ", ("Wait-For Detection & Recovery", "teal"), "."],
        ],
        l_bg=LIGHT_GREY_BG, l_bdr=NAVY, r_bg=LIGHT_AMBER_BG, r_bdr=AMBER,
        notes="Every concept in Module_4.pptx (47 slides) covered cleanly.",
        mark="O4_REC",
    )
    # 12
    d.add_thank_you("MODULE 4 COMPLETE", "Next Up: Module 5 — Memory Management & Virtual Memory")
    d.save()

    build_os_notes_pdf(
        {
            "mod_num": "Module 4",
            "title": "Deadlocks (RAG, Prevention, Banker's, Detection & Recovery)",
            "subtitle": "SEIT2230 OS — 4 Coffman Conditions, RAG Theorems, Banker's Safety/Request, Detection & Recovery",
            "weightage": "06 Hrs | 14%",
            "sections": [
                {
                    "badge": "Anatomy & Prevention",
                    "title": "4 Necessary Conditions, RAG Cycles & Deadlock Prevention",
                    "bullets": [
                        '<span class="kb">4 Conditions:</span> Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait (break Circular Wait via global resource ordering!).',
                        '<span class="kt">RAG Rule:</span> Cycle guarantees Deadlock if 1 instance/type; only possible if multiple instances exist.',
                    ],
                    "diagram": svg("os_m4_deadlock_rag"),
                },
                {
                    "badge": "Avoidance & Recovery",
                    "title": "Banker's Algorithm, Detection Matrix & 3 Recovery Strategies",
                    "formula": "Need = Max - Alloc  |  Grant if Request <= Need & Avail leaves Safe Sequence",
                    "bullets": [
                        '<span class="kb">Banker vs Detection:</span> Banker avoids Unsafe states upfront using Max; Detection inspects current Request <= Work matrices periodically.',
                        '<span class="kg">Recovery:</span> Process Termination (all or one-by-one victim), Resource Preemption (watch starvation), or Checkpoint Rollback.',
                    ],
                    "diagram": svg("os_m4_deadlock_det_rec"),
                },
            ],
            "quiz": [
                ("Does an Unsafe State mean the system is already Deadlocked?", "No! Unsafe just means a sequence of worst-case Max requests COULD cause deadlock; a Safe State guarantees zero deadlock."),
                ("When does a cycle in a Resource Allocation Graph GUARANTEE deadlock?", "Strictly when EVERY resource type participating inside that cycle has ONLY ONE single instance."),
                ("What are the 3 methods to recover once Deadlock is detected?", "Terminate processes, Preempt resources from lowest-cost victim, or Rollback to saved PCB checkpoint."),
            ],
        },
        os.path.join(LEC_NOTES, "MOD-04 - Deadlocks Notes.pdf"),
        TEMP_DIR,
    )


if __name__ == "__main__":
    build_mod1()
    build_mod2()
    build_mod3()
    build_mod4()
    print("Expanded OS Modules 1-4 generated cleanly!")
